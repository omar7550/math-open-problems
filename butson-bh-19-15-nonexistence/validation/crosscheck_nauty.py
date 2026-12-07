#!/usr/bin/env python3
"""
crosscheck_nauty.py

T2: Cross-check all 1,232 stabiliser orders (1,220 seeds + 12 unique 19-row classes,
and all 24 raw entries in step3_representatives.txt) against nauty (via pynauty)
on a directed coloured 3-cycle graph encoding of Gamma = V rtimes S_19.

Uses exact deterministic Schreier-Sims on the automorphism generators returned by
pynauty.autgrp so the group order is an exact integer (avoiding IEEE-754 double
rounding on large stabilisers such as 19!).

Run with:
  uv run --no-project --with pynauty python crosscheck_nauty.py \
      --seeds ../audit/step3_seeds.txt \
      --reps ../audit/step3_representatives.txt \
      --nonauty-json stabilisers.json
"""

import argparse
from collections import deque
import json
import math
import re
import time

import pynauty

N = 19


def compose(a, b):
    """Return a o b, i.e. (a o b)[x] = a[b[x]]."""
    return tuple(a[x] for x in b)


def invert(p):
    inv = [0] * len(p)
    for i, v in enumerate(p):
        inv[v] = i
    return tuple(inv)


def is_identity(p):
    for i, v in enumerate(p):
        if i != v:
            return False
    return True


def exact_group_order_schreier_sims(n, gens_list):
    """
    Exact order of the permutation group <gens_list> <= S_n via deterministic
    Schreier-Sims. Each generator is a list/tuple of length n with g[x] = image of x.
    """
    gens = [tuple(g) for g in gens_list if not is_identity(g)]
    if not gens:
        return 1

    ident = tuple(range(n))
    base = []
    S = []       # S[i] = list of strong generators at level i
    T = []       # T[i] = dict { point y -> u in G^(i) with u[base[i]] = y }

    def rebuild_orbit(level):
        b = base[level]
        trans = {b: ident}
        q = deque([b])
        while q:
            y = q.popleft()
            u = trans[y]
            for s in S[level]:
                ny = s[y]
                if ny not in trans:
                    trans[ny] = compose(s, u)
                    q.append(ny)
        T[level] = trans

    def sift(g):
        for i, b in enumerate(base):
            y = g[b]
            if y not in T[i]:
                return i, g
            g = compose(invert(T[i][y]), g)
        return len(base), g

    def add_generator(g, max_level=None):
        lvl, rem = sift(g)
        if is_identity(rem):
            return False
        if lvl == len(base):
            # Extend base with first moved point of rem
            pt = next(x for x, v in enumerate(rem) if x != v)
            base.append(pt)
            S.append([])
            T.append({pt: ident})
        if max_level is None:
            max_level = lvl
        for i in range(lvl + 1):
            S[i].append(rem)
            rebuild_orbit(i)
        return True

    for g in gens:
        add_generator(g)

    # Close under Schreier generators from bottom level up
    i = len(base) - 1
    while i >= 0:
        changed = False
        # Snapshot orbit and generators at level i
        orbit_items = list(T[i].items())
        gens_i = list(S[i])
        for y, u in orbit_items:
            for s in gens_i:
                su = compose(s, u)
                ny = s[y]
                schreier_gen = compose(invert(T[i][ny]), su)
                if not is_identity(schreier_gen):
                    lvl, rem = sift(schreier_gen)
                    if not is_identity(rem):
                        if lvl == len(base):
                            pt = next(x for x, v in enumerate(rem) if x != v)
                            base.append(pt)
                            S.append([])
                            T.append({pt: ident})
                        for j in range(i + 1, lvl + 1):
                            S[j].append(rem)
                            rebuild_orbit(j)
                        i = len(base) - 1
                        changed = True
                        break
            if changed:
                break
        if not changed:
            i -= 1

    order = 1
    for trans in T:
        order *= len(trans)
    return order


def nauty_stab_order(rows):
    """
    Build directed coloured graph G(X) on k + 57 vertices:
      - 0..k-1: row vertices (colour 0)
      - k + 3*j + s (j=0..18, s=0..2): column-symbol vertices (colour 1)
      - directed 3-cycles C_{j,0} -> C_{j,1} -> C_{j,2} -> C_{j,0}
      - directed edges R_i -> C_{j, rows[i][j]}
    Return (exact_order, float_approx).
    """
    k = len(rows)
    nverts = k + 3 * N
    adj = {}
    for i in range(k):
        adj[i] = [k + 3 * j + rows[i][j] for j in range(N)]
    for j in range(N):
        base = k + 3 * j
        adj[base + 0] = [base + 1]
        adj[base + 1] = [base + 2]
        adj[base + 2] = [base + 0]

    g = pynauty.Graph(
        number_of_vertices=nverts,
        directed=True,
        adjacency_dict=adj,
        vertex_coloring=[set(range(k)), set(range(k, nverts))],
    )
    gens, grpsize1, grpsize2, _orbits, _numorbits = pynauty.autgrp(g)
    exact_ord = exact_group_order_schreier_sims(nverts, gens)
    float_approx = grpsize1 * (10.0 ** grpsize2)
    rel_err = abs(exact_ord - float_approx) / max(1.0, float(exact_ord))
    if rel_err > 1e-10:
        raise RuntimeError(
            f"Schreier-Sims order {exact_ord} disagrees with pynauty float {float_approx} (rel_err={rel_err})"
        )
    return exact_ord


def parse_seeds(path):
    seeds = []
    with open(path, "r") as f:
        lines = [ln.strip() for ln in f if ln.strip()]
    i = 0
    while i < len(lines):
        m = re.match(r"^CODE\s+size=(\d+)\s+idx=(\d+)$", lines[i])
        if not m:
            raise ValueError(f"Unexpected line: {lines[i]!r}")
        k, idx = int(m.group(1)), int(m.group(2))
        rows = tuple(tuple(int(ch) for ch in lines[i + 1 + r]) for r in range(k))
        seeds.append((k, idx, rows))
        i += 1 + k
    return seeds


def parse_representatives(path):
    reps = []
    with open(path, "r") as f:
        lines = [ln.strip() for ln in f if ln.strip()]
    i = 0
    while i < len(lines):
        ln = lines[i]
        m = re.match(r"^REP\s+a=(\d+)\s+seed=(\d+)\s+type=\((\d+),(\d+)\)$", ln)
        if not m:
            i += 1
            continue
        rows = tuple(tuple(int(ch) for ch in lines[i + 1 + r]) for r in range(N))
        reps.append({
            "a": int(m.group(1)),
            "seed": int(m.group(2)),
            "rows": rows,
        })
        i += 1 + N
    return reps


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", required=True)
    ap.add_argument("--reps", required=True)
    ap.add_argument("--nonauty-json", required=True)
    args = ap.parse_args()

    t0 = time.time()
    with open(args.nonauty_json, "r") as f:
        nonauty = json.load(f)

    seeds = parse_seeds(args.seeds)
    raw_reps = parse_representatives(args.reps)
    print(f"Cross-checking against pynauty ({pynauty._nauty_version})...")

    seed_agree = 0
    seed_mismatch = 0
    for k, idx, rows in seeds:
        nauty_ord = nauty_stab_order(rows)
        t1_ord = nonauty["seed_stabs"][f"{k}:{idx}"]
        if nauty_ord == t1_ord:
            seed_agree += 1
        else:
            seed_mismatch += 1
            print(f"MISMATCH seed k={k} idx={idx}: nonauty={t1_ord}, nauty={nauty_ord}")

    # Check all 24 raw 19-row reps AND the 12 unique class reps
    raw_agree = 0
    raw_mismatch = 0
    for idx_r, rep in enumerate(raw_reps):
        nauty_ord = nauty_stab_order(rep["rows"])
        t1_ord = nonauty["raw_19_stabs"][idx_r]["stab"]
        if nauty_ord == t1_ord:
            raw_agree += 1
        else:
            raw_mismatch += 1
            print(f"MISMATCH raw 19-row #{idx_r}: nonauty={t1_ord}, nauty={nauty_ord}")

    unique_agree = 0
    unique_mismatch = 0
    for u in nonauty["unique_19_classes"]:
        idx_r = u["first_raw_idx"]
        nauty_ord = nauty_stab_order(raw_reps[idx_r]["rows"])
        if nauty_ord == u["stab"]:
            unique_agree += 1
        else:
            unique_mismatch += 1
            print(f"MISMATCH unique 19-row class {u['class_id']}: nonauty={u['stab']}, nauty={nauty_ord}")

    total_1232_agree = seed_agree + unique_agree
    total_1232_mismatch = seed_mismatch + unique_mismatch
    print(f"Seeds (1,220):           {seed_agree} / {len(seeds)} exact integer matches (mismatches: {seed_mismatch})")
    print(f"Unique 19-row (12):      {unique_agree} / {len(nonauty['unique_19_classes'])} exact integer matches (mismatches: {unique_mismatch})")
    print(f"Raw 19-row entries (24): {raw_agree} / {len(raw_reps)} exact integer matches (mismatches: {raw_mismatch})")
    print(f"TOTAL T2 (1,232 objects): {total_1232_agree} / 1232 exact integer matches (mismatches: {total_1232_mismatch})")
    print(f"Elapsed: {time.time() - t0:.2f}s")
    if total_1232_mismatch > 0 or raw_mismatch > 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
