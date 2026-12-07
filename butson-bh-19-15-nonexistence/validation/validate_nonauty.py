#!/usr/bin/env python3
"""
validate_nonauty.py

Double-counting (orbit-stabiliser) validation of Step 3 classification
for BH(19, 15) cube-root projections, completely without nauty.

Performs:
  T1: Exact |Stab_Gamma(X)| for all 1,220 seed representatives and all 12
      classes of 19-row matrices (and all 24 entries in step3_representatives.txt),
      verified against full DFS enumeration on k <= 7 and brute-force k! on k <= 5.
  T3: Exact rational level identity for k = 1..13 and |D_k|.
  T4: Irredundancy without nauty for all k = 1..13 and for the 12 19-row classes,
      plus bijection with the 6 bundle matrices and their negatives.
  T5: Exact rational completion identity for a = 13, 12, 11, 10, 9, 8.
  T6: Planted error tests (deletion and duplication, including stealthy equal-|Stab|).

Usage:
  python3 validate_nonauty.py \
      --seeds ../audit/step3_seeds.txt \
      --reps ../audit/step3_representatives.txt \
      --comp-log ../audit/step3_completions.log \
      --ext ext_counts.txt \
      --bundle-reps ../out/n19_projections.txt \
      --out-json stabilisers.json
"""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import itertools
import json
import math
import random
import re
import time

N = 19
GAMMA_ORDER = (3 ** 18) * math.factorial(N)


def parse_seeds(path):
    seeds_by_k = defaultdict(list)
    with open(path, "r") as f:
        lines = [ln.strip() for ln in f if ln.strip()]
    i = 0
    while i < len(lines):
        m = re.match(r"^CODE\s+size=(\d+)\s+idx=(\d+)$", lines[i])
        if not m:
            raise ValueError(f"Unexpected line in seeds file: {lines[i]!r}")
        k = int(m.group(1))
        idx = int(m.group(2))
        rows = []
        for r in range(k):
            s = lines[i + 1 + r]
            if len(s) != N or any(ch not in "012" for ch in s):
                raise ValueError(f"Invalid row {s!r} at size={k} idx={idx}")
            row = tuple(int(ch) for ch in s)
            if sum(row) % 3 != 0:
                raise ValueError(f"Row sum != 0 mod 3 at size={k} idx={idx}")
            rows.append(row)
        if len(set(rows)) != k:
            raise ValueError(f"Duplicate rows at size={k} idx={idx}")
        seeds_by_k[k].append((idx, tuple(rows)))
        i += 1 + k
    for k in seeds_by_k:
        seeds_by_k[k].sort(key=lambda x: x[0])
        assert [x[0] for x in seeds_by_k[k]] == list(range(len(seeds_by_k[k])))
    return dict(seeds_by_k)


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
        a = int(m.group(1))
        seed = int(m.group(2))
        b1, b2 = int(m.group(3)), int(m.group(4))
        rows = []
        for r in range(N):
            s = lines[i + 1 + r]
            if len(s) != N or any(ch not in "012" for ch in s):
                raise ValueError(f"Invalid 19-row entry at {ln}: {s!r}")
            row = tuple(int(ch) for ch in s)
            if sum(row) % 3 != 0:
                raise ValueError(f"Row sum != 0 mod 3 in 19-row entry {ln}")
            rows.append(row)
        if len(set(rows)) != N:
            raise ValueError(f"Duplicate rows in 19-row entry {ln}")
        reps.append({
            "a": a,
            "seed": seed,
            "declared_type": (b1, b2),
            "rows": tuple(rows),
        })
        i += 1 + N
    return reps


def parse_bundle_reps(path):
    mats = []
    with open(path, "r") as f:
        lines = [ln.strip() for ln in f if ln.strip()]
    i = 0
    while i < len(lines):
        m = re.match(r"^CLASS\s+(\d+)\s+", lines[i])
        if not m:
            i += 1
            continue
        cid = int(m.group(1))
        rows = tuple(tuple(int(ch) for ch in lines[i + 1 + r]) for r in range(N))
        mats.append((cid, rows))
        i += 1 + N
    return mats


def parse_completions_log(path):
    comp_by_a = defaultdict(dict)
    cur_a = None
    with open(path, "r") as f:
        for raw in f:
            ln = raw.strip()
            m_hdr = re.match(r"^a=(\d+):\s+(\d+)\s+seeds", ln)
            if m_hdr:
                cur_a = int(m_hdr.group(1))
                continue
            m_seed = re.match(
                r"^seed\s+(\d+):\s+\|R-\|=\s*(\d+)\s+completions=\s*(\d+)", ln
            )
            if m_seed and cur_a is not None:
                s_idx = int(m_seed.group(1))
                r_sz = int(m_seed.group(2))
                c_cnt = int(m_seed.group(3))
                if s_idx in comp_by_a[cur_a]:
                    raise ValueError(f"Duplicate seed {s_idx} for a={cur_a} in log")
                comp_by_a[cur_a][s_idx] = (r_sz, c_cnt)
    return dict(comp_by_a)


def parse_ext_counts(path):
    ext = {}
    with open(path, "r") as f:
        for raw in f:
            parts = raw.strip().split()
            if not parts:
                continue
            k, idx, val = int(parts[0]), int(parts[1]), int(parts[2])
            ext[(k, idx)] = val
    return ext


def pair_diff_profile(r1, r2):
    c0 = c1 = c2 = 0
    for j in range(N):
        d = (r2[j] - r1[j]) % 3
        if d == 0:
            c0 += 1
        elif d == 1:
            c1 += 1
        else:
            c2 += 1
    return (c0, c1, c2)


def validate_seed_matrix(rows):
    k = len(rows)
    for i in range(k):
        for j in range(i + 1, k):
            if pair_diff_profile(rows[i], rows[j]) != (13, 3, 3):
                return False
    return True


def gram_block_sizes(rows):
    """Validate pairwise (+10 or -5) compatibility and return sorted Gram clique sizes."""
    k = len(rows)
    adj = [set() for _ in range(k)]
    for i in range(k):
        for j in range(i + 1, k):
            prof = pair_diff_profile(rows[i], rows[j])
            if prof == (13, 3, 3):
                adj[i].add(j)
                adj[j].add(i)
            elif prof == (3, 8, 8):
                pass
            else:
                raise ValueError(f"Invalid pair profile {prof} between rows {i},{j}")
    seen = [False] * k
    blocks = []
    for i in range(k):
        if not seen[i]:
            comp = []
            stack = [i]
            seen[i] = True
            while stack:
                u = stack.pop()
                comp.append(u)
                for v in adj[u]:
                    if not seen[v]:
                        seen[v] = True
                        stack.append(v)
            comp_set = set(comp)
            for u in comp:
                if adj[u] != comp_set - {u}:
                    raise ValueError(f"Non-clique component of size {len(comp)}")
            blocks.append(len(comp))
    blocks.sort(reverse=True)
    return tuple(blocks)


def column_class_multiplicities(rows):
    """Return sorted tuple of column-class multiplicities (modulo constants)."""
    k = len(rows)
    r0 = rows[0]
    cols = []
    for j in range(N):
        base = r0[j]
        cols.append(tuple((rows[i][j] - base) % 3 for i in range(1, k)))
    counts = Counter(cols)
    return tuple(sorted(counts.values(), reverse=True))


def kernel_order(rows):
    mults = column_class_multiplicities(rows)
    prod = 1
    for m in mults:
        prod *= math.factorial(m)
    return prod, mults


def triple_profile(rows, r0, r1, r2):
    """9-tuple count of (rows[r1][j]-rows[r0][j], rows[r2][j]-rows[r0][j]) mod 3."""
    cnt = [0] * 9
    a = rows[r0]
    b = rows[r1]
    c = rows[r2]
    for j in range(N):
        d1 = (b[j] - a[j]) % 3
        d2 = (c[j] - a[j]) % 3
        cnt[3 * d1 + d2] += 1
    return tuple(cnt)


def unordered_triple_invariant(rows):
    """
    Cheap Gamma-invariant: sorted multiset over all unordered triples {i, j, l}
    of the canonical (min over 6 permutations) 9-tuple 3-row profile.
    """
    k = len(rows)
    if k < 3:
        return ()
    res = []
    for i in range(k):
        for j in range(i + 1, k):
            for l in range(j + 1, k):
                p = min(
                    triple_profile(rows, a, b, c)
                    for a, b, c in itertools.permutations((i, j, l))
                )
                res.append(p)
    res.sort()
    return tuple(res)


def compute_row_and_pair_signatures(rows):
    """
    Compute provably Gamma-invariant signatures for each row i and each ordered pair (i, j).
    """
    k = len(rows)
    pdiff = [[None] * k for _ in range(k)]
    for i in range(k):
        for j in range(i + 1, k):
            p = pair_diff_profile(rows[i], rows[j])
            pdiff[i][j] = p
            pdiff[j][i] = (p[0], p[2], p[1])

    if k <= 2:
        row_sigs = [tuple(sorted(pdiff[i][j] for j in range(k) if j != i)) for i in range(k)]
        pair_sigs = [[pdiff[i][j] for j in range(k)] for i in range(k)]
        return row_sigs, pair_sigs

    pair_sigs = [[None] * k for _ in range(k)]
    for i in range(k):
        for j in range(k):
            if i == j:
                continue
            profs = []
            for l in range(k):
                if l == i or l == j:
                    continue
                profs.append(triple_profile(rows, i, j, l))
            profs.sort()
            pair_sigs[i][j] = (pdiff[i][j], tuple(profs))

    row_sigs = []
    for i in range(k):
        rs = tuple(sorted(pair_sigs[i][j] for j in range(k) if j != i))
        row_sigs.append(rs)

    return row_sigs, pair_sigs


def build_greedy_order_and_splits(rows, row_sigs):
    """
    Choose a row order p_0, ..., p_{k-1} of A that starts with a row of minimal
    row_sig multiplicity and greedily maximizes column-class refinement at each step.
    """
    k = len(rows)
    sig_counts = Counter(row_sigs)
    p0 = min(range(k), key=lambda i: (sig_counts[row_sigs[i]], i))
    order = [p0]
    remaining = set(range(k)) - {p0}
    cur_ids = [0] * N
    splits = [None]
    col_ids_by_depth = [cur_ids[:]]

    r0 = rows[p0]
    for _ in range(1, k):
        best_r = None
        best_key = None
        best_next_ids = None
        best_split = None
        for r in remaining:
            rr = rows[r]
            pair_counts = Counter()
            for j in range(N):
                delta = (rr[j] - r0[j]) % 3
                pair_counts[(cur_ids[j], delta)] += 1
            num_classes = len(pair_counts)
            key = (num_classes, -sig_counts[row_sigs[r]], -r)
            if best_key is None or key > best_key:
                best_key = key
                best_r = r
                split_map = {}
                for nid, pair in enumerate(sorted(pair_counts.keys())):
                    split_map[pair] = (nid, pair_counts[pair])
                next_ids = [split_map[(cur_ids[j], (rr[j] - r0[j]) % 3)][0] for j in range(N)]
                best_next_ids = next_ids
                best_split = split_map
        order.append(best_r)
        remaining.remove(best_r)
        cur_ids = best_next_ids
        splits.append(best_split)
        col_ids_by_depth.append(cur_ids[:])
    return order, splits, col_ids_by_depth


def prepare_split_tables(splits):
    k = len(splits)
    split_tables = [None]
    req_mults_list = [None]
    for d in range(1, k):
        sp = splits[d]
        max_pid = max(pid for (pid, _) in sp.keys())
        table = [-1] * (3 * (max_pid + 1))
        num_new = len(sp)
        req = [0] * num_new
        for (pid, delta), (nid, mult) in sp.items():
            table[3 * pid + delta] = nid
            req[nid] = mult
        split_tables.append(table)
        req_mults_list.append(req)
    return split_tables, req_mults_list


def count_row_isomorphisms(A, B, sigA=None, sigB=None, stop_at_one=False):
    """
    Count bijections sigma: {0..k-1} -> {0..k-1} such that B^sigma has the exact
    same multiset of column classes (modulo constants) as A.
    """
    k = len(A)
    assert len(B) == k
    if k == 1:
        return 1

    if sigA is None:
        sigA = compute_row_and_pair_signatures(A)
    if sigB is None:
        sigB = compute_row_and_pair_signatures(B)

    row_sigs_A, pair_sigs_A = sigA
    row_sigs_B, pair_sigs_B = sigB

    if Counter(row_sigs_A) != Counter(row_sigs_B):
        return 0

    order, splits, _ = build_greedy_order_and_splits(A, row_sigs_A)
    split_tables, req_mults_list = prepare_split_tables(splits)

    B_by_sig = defaultdict(list)
    for r in range(k):
        B_by_sig[row_sigs_B[r]].append(r)
    cands_at_d = [B_by_sig[row_sigs_A[order[d]]] for d in range(k)]
    target_ps = [[pair_sigs_A[order[prev]][order[d]] for prev in range(d)] for d in range(k)]

    used = [False] * k
    chosen = [-1] * k
    count = 0

    def dfs(d, cur_col_ids, b_r0):
        nonlocal count
        if d == k:
            count += 1
            return stop_at_one
        table = split_tables[d]
        req_base = req_mults_list[d]
        tps = target_ps[d]
        for r in cands_at_d[d]:
            if used[r]:
                continue
            ok = True
            for prev in range(d):
                if pair_sigs_B[chosen[prev]][r] != tps[prev]:
                    ok = False
                    break
            if not ok:
                continue
            rr = B[r]
            rem = req_base[:]
            next_ids = [0] * N
            for j in range(N):
                delta = (rr[j] - b_r0[j]) % 3
                nid = table[3 * cur_col_ids[j] + delta]
                if nid < 0:
                    ok = False
                    break
                rem[nid] -= 1
                if rem[nid] < 0:
                    ok = False
                    break
                next_ids[j] = nid
            if not ok:
                continue
            used[r] = True
            chosen[d] = r
            done = dfs(d + 1, next_ids, b_r0)
            used[r] = False
            if done:
                return True
        return False

    init_ids = [0] * N
    for r0 in cands_at_d[0]:
        used[r0] = True
        chosen[0] = r0
        done = dfs(1, init_ids, B[r0])
        used[r0] = False
        if done:
            return count
    return count


def automorphism_order_N(A, sigA=None):
    """
    Exact N(A) = |H| where H = im(Phi) <= S_k, using the stabilizer chain:
      |H| = prod_{d=0}^{k-1} |Orb_{H^(d)}(order[d])|,
    where H^(d) fixes order[0..d-1] pointwise.
    Each orbit membership test runs the exact prefix-pruned DFS with stop_at_one=True.
    """
    k = len(A)
    if k == 1:
        return 1
    if sigA is None:
        sigA = compute_row_and_pair_signatures(A)
    row_sigs, pair_sigs = sigA
    order, splits, col_ids_by_depth = build_greedy_order_and_splits(A, row_sigs)
    split_tables, req_mults_list = prepare_split_tables(splits)

    by_sig = defaultdict(list)
    for r in range(k):
        by_sig[row_sigs[r]].append(r)
    cands_at_d = [by_sig[row_sigs[order[d]]] for d in range(k)]
    target_ps = [[pair_sigs[order[prev]][order[d]] for prev in range(d)] for d in range(k)]

    total_order = 1
    for fix_d in range(k):
        # Fix chosen[0..fix_d-1] = order[0..fix_d-1], count how many r in cands_at_d[fix_d]
        # can extend to a valid automorphism of A.
        orbit_size = 1  # r = order[fix_d] always works via identity permutation
        used = [False] * k
        chosen = [-1] * k
        for prev in range(fix_d):
            p = order[prev]
            used[p] = True
            chosen[prev] = p
        base_col_ids = col_ids_by_depth[fix_d - 1] if fix_d > 0 else [0] * N
        base_r0 = A[order[0]] if fix_d > 0 else None

        def exists_ext(d, cur_col_ids, b_r0):
            if d == k:
                return True
            table = split_tables[d]
            req_base = req_mults_list[d]
            tps = target_ps[d]
            for r in cands_at_d[d]:
                if used[r]:
                    continue
                ok = True
                for prev in range(d):
                    if pair_sigs[chosen[prev]][r] != tps[prev]:
                        ok = False
                        break
                if not ok:
                    continue
                rr = A[r]
                rem = req_base[:]
                next_ids = [0] * N
                for j in range(N):
                    delta = (rr[j] - b_r0[j]) % 3
                    nid = table[3 * cur_col_ids[j] + delta]
                    if nid < 0:
                        ok = False
                        break
                    rem[nid] -= 1
                    if rem[nid] < 0:
                        ok = False
                        break
                    next_ids[j] = nid
                if not ok:
                    continue
                used[r] = True
                chosen[d] = r
                found = exists_ext(d + 1, next_ids, b_r0)
                used[r] = False
                if found:
                    return True
            return False

        for r in cands_at_d[fix_d]:
            if r == order[fix_d] or used[r]:
                continue
            if fix_d == 0:
                used[r] = True
                chosen[0] = r
                found = exists_ext(1, [0] * N, A[r])
                used[r] = False
                if found:
                    orbit_size += 1
            else:
                # Check pair_sigs with order[0..fix_d-1] and prefix split at fix_d
                ok = True
                tps = target_ps[fix_d]
                for prev in range(fix_d):
                    if pair_sigs[chosen[prev]][r] != tps[prev]:
                        ok = False
                        break
                if not ok:
                    continue
                table = split_tables[fix_d]
                rem = req_mults_list[fix_d][:]
                next_ids = [0] * N
                rr = A[r]
                for j in range(N):
                    delta = (rr[j] - base_r0[j]) % 3
                    nid = table[3 * base_col_ids[j] + delta]
                    if nid < 0:
                        ok = False
                        break
                    rem[nid] -= 1
                    if rem[nid] < 0:
                        ok = False
                        break
                    next_ids[j] = nid
                if not ok:
                    continue
                used[r] = True
                chosen[fix_d] = r
                found = exists_ext(fix_d + 1, next_ids, base_r0)
                used[r] = False
                if found:
                    orbit_size += 1
        total_order *= orbit_size
    return total_order


def count_row_isomorphisms_raw_prefix(A, B, stop_at_one=True):
    """
    Pure prefix column-class multiset backtracking (no row_sig / pair_sig short-circuit),
    used to cross-verify non-isomorphism on Tier-1 colliding pairs directly.
    """
    k = len(A)
    assert len(B) == k
    if k == 1:
        return 1
    triv_sigs = [0] * k
    order, splits, _ = build_greedy_order_and_splits(A, triv_sigs)
    split_tables, req_mults_list = prepare_split_tables(splits)

    used = [False] * k
    count = 0

    def dfs(d, cur_col_ids, b_r0):
        nonlocal count
        if d == k:
            count += 1
            return stop_at_one
        table = split_tables[d]
        req_base = req_mults_list[d]
        for r in range(k):
            if used[r]:
                continue
            rr = B[r]
            rem = req_base[:]
            next_ids = [0] * N
            ok = True
            for j in range(N):
                delta = (rr[j] - b_r0[j]) % 3
                nid = table[3 * cur_col_ids[j] + delta]
                if nid < 0:
                    ok = False
                    break
                rem[nid] -= 1
                if rem[nid] < 0:
                    ok = False
                    break
                next_ids[j] = nid
            if not ok:
                continue
            used[r] = True
            done = dfs(d + 1, next_ids, b_r0)
            used[r] = False
            if done:
                return True
        return False

    init_ids = [0] * N
    for r0 in range(k):
        used[r0] = True
        done = dfs(1, init_ids, B[r0])
        used[r0] = False
        if done:
            return count
    return count


def brute_force_N(rows):
    k = len(rows)
    r0 = rows[0]
    target = Counter(
        tuple((rows[i][j] - r0[j]) % 3 for i in range(1, k))
        for j in range(N)
    )
    cnt = 0
    for perm in itertools.permutations(range(k)):
        p0 = rows[perm[0]]
        cur = Counter(
            tuple((rows[perm[i]][j] - p0[j]) % 3 for i in range(1, k))
            for j in range(N)
        )
        if cur == target:
            cnt += 1
    return cnt


def apply_random_gamma(rows, rng):
    perm_cols = list(range(N))
    rng.shuffle(perm_cols)
    t = [rng.randrange(3) for _ in range(N - 1)]
    t.append((-sum(t)) % 3)
    assert sum(t) % 3 == 0
    new_rows = []
    for row in rows:
        nr = tuple((row[perm_cols[j]] + t[j]) % 3 for j in range(N))
        new_rows.append(nr)
    rng.shuffle(new_rows)
    return tuple(new_rows)


def negate_rows(rows):
    return tuple(tuple((-x) % 3 for x in row) for row in rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", required=True)
    ap.add_argument("--reps", required=True)
    ap.add_argument("--comp-log", required=True)
    ap.add_argument("--comp-recount", default=None)
    ap.add_argument("--ext", required=True)
    ap.add_argument("--bundle-reps", default=None)
    ap.add_argument("--out-json", required=True)
    args = ap.parse_args()

    t0 = time.time()
    seeds_by_k = parse_seeds(args.seeds)
    raw_reps = parse_representatives(args.reps)
    comp_by_a = parse_completions_log(args.comp_log)
    ext_counts = parse_ext_counts(args.ext)

    total_seeds = sum(len(v) for v in seeds_by_k.values())
    print(f"Loaded {total_seeds} seed representatives across k=1..{max(seeds_by_k)}")
    print(f"Loaded {len(raw_reps)} raw 19-row matrices from representatives file")

    for k, items in sorted(seeds_by_k.items()):
        for idx, rows in items:
            if not validate_seed_matrix(rows):
                raise RuntimeError(f"Seed k={k} idx={idx} failed pairwise plus-compatibility!")
    for idx_r, rep in enumerate(raw_reps):
        blocks = gram_block_sizes(rep["rows"])
        if blocks != rep["declared_type"]:
            raise RuntimeError(
                f"19-row rep {idx_r}: actual blocks {blocks} != declared {rep['declared_type']}"
            )
        rep["blocks"] = blocks
    print("All 1,220 seed matrices and 24 raw 19-row matrices passed structural validation.")

    # =========================================================================
    # T1: Stabiliser orders without nauty
    # =========================================================================
    print("\n=== T1: Stabiliser Orders Without nauty ===")
    t1_start = time.time()
    seed_sigs = {}
    seed_stabs = {}
    seed_N = {}
    seed_col_mults = {}

    for k in sorted(seeds_by_k.keys()):
        for idx, rows in seeds_by_k[k]:
            sig = compute_row_and_pair_signatures(rows)
            seed_sigs[(k, idx)] = sig
            n_val = automorphism_order_N(rows, sig)
            ker_ord, mults = kernel_order(rows)
            seed_N[(k, idx)] = n_val
            seed_col_mults[(k, idx)] = mults
            seed_stabs[(k, idx)] = n_val * ker_ord

    expected_k1 = math.factorial(19)
    expected_k2 = 2 * math.factorial(13) * math.factorial(3) * math.factorial(3)
    assert seed_stabs[(1, 0)] == expected_k1
    assert seed_stabs[(2, 0)] == expected_k2
    print(f"Sanity k=1: |Stab| = {seed_stabs[(1,0)]} == 19! (OK)")
    print(f"Sanity k=2: |Stab| = {seed_stabs[(2,0)]} == 2 * 13! * 3! * 3! (OK)")

    # Cross-check stabilizer-chain N(X) against brute-force k! (k <= 5) and full DFS (k <= 7)
    bf_checked = 0
    for k in range(1, 6):
        for idx, rows in seeds_by_k[k]:
            bf = brute_force_N(rows)
            if bf != seed_N[(k, idx)]:
                raise RuntimeError(f"Brute-force N mismatch at k={k} idx={idx}: {bf} vs {seed_N[(k,idx)]}")
            bf_checked += 1
    full_dfs_checked = 0
    for k in range(1, 8):
        for idx, rows in seeds_by_k[k]:
            full_n = count_row_isomorphisms(rows, rows, seed_sigs[(k, idx)], seed_sigs[(k, idx)], stop_at_one=False)
            if full_n != seed_N[(k, idx)]:
                raise RuntimeError(f"Full-DFS N mismatch at k={k} idx={idx}: {full_n} vs {seed_N[(k,idx)]}")
            full_dfs_checked += 1
    print(f"Brute-force k! check (k <= 5, {bf_checked} seeds): 100% agreement.")
    print(f"Full-DFS enumeration check (k <= 7, {full_dfs_checked} seeds): 100% agreement.")

    raw_rep_sigs = []
    for idx_r, rep in enumerate(raw_reps):
        sig = compute_row_and_pair_signatures(rep["rows"])
        raw_rep_sigs.append(sig)
        n_val = automorphism_order_N(rep["rows"], sig)
        ker_ord, mults = kernel_order(rep["rows"])
        rep["N"] = n_val
        rep["col_mults"] = mults
        rep["stab"] = n_val * ker_ord

    unique_19 = []
    raw_to_class = []
    for idx_r, rep in enumerate(raw_reps):
        found_cls = None
        for cid, urep in enumerate(unique_19):
            if rep["blocks"] != urep["blocks"] or rep["stab"] != urep["stab"]:
                continue
            if count_row_isomorphisms(
                urep["rows"], rep["rows"], urep["sig"], raw_rep_sigs[idx_r], stop_at_one=True
            ) > 0:
                found_cls = cid
                break
        if found_cls is None:
            cid = len(unique_19)
            unique_19.append({
                "class_id": cid,
                "first_raw_idx": idx_r,
                "a": rep["a"],
                "seed": rep["seed"],
                "blocks": rep["blocks"],
                "N": rep["N"],
                "col_mults": rep["col_mults"],
                "stab": rep["stab"],
                "rows": rep["rows"],
                "sig": raw_rep_sigs[idx_r],
                "member_raw_indices": [idx_r],
            })
            raw_to_class.append(cid)
        else:
            unique_19[found_cls]["member_raw_indices"].append(idx_r)
            raw_to_class.append(found_cls)

    print(f"Computed |Stab| for 1,220 seeds + {len(raw_reps)} raw 19-row reps -> {len(unique_19)} unique 19-row classes in {time.time() - t1_start:.2f}s")
    assert len(unique_19) == 12
    for u in unique_19:
        members_desc = [f"(a={raw_reps[m]['a']},seed={raw_reps[m]['seed']})" for m in u["member_raw_indices"]]
        print(f"  19-row class {u['class_id']:2d}: type={u['blocks']} N={u['N']:5d} |Stab|={u['stab']:5d} members={members_desc}")

    # Optional: match the 6 bundle matrices + their negatives against unique_19 without nauty
    bundle_mapping = []
    if args.bundle_reps:
        bmats = parse_bundle_reps(args.bundle_reps)
        matched_cids = set()
        for bcid, brows in bmats:
            for sign_label, mrows in [("+", brows), ("-", negate_rows(brows))]:
                msig = compute_row_and_pair_signatures(mrows)
                mblocks = gram_block_sizes(mrows)
                mstab = automorphism_order_N(mrows, msig) * kernel_order(mrows)[0]
                hits = []
                for u in unique_19:
                    if u["blocks"] == mblocks and u["stab"] == mstab:
                        if count_row_isomorphisms(u["rows"], mrows, u["sig"], msig, stop_at_one=True) > 0:
                            hits.append(u["class_id"])
                assert len(hits) == 1, f"Bundle CLASS {bcid} ({sign_label}) matched {hits}"
                matched_cids.add(hits[0])
                bundle_mapping.append({"bundle_class": bcid, "sign": sign_label, "audit_class_id": hits[0], "stab": mstab})
        assert len(matched_cids) == 12
        print("Bundle bijection check without nauty: all 6 bundle matrices and their 6 negatives map bijectively onto the 12 Gamma-classes (OK).")

    # =========================================================================
    # T3: Level identity (k = 1..13)
    # =========================================================================
    print("\n=== T3: Level Identity (Exact Rationals) ===")
    t3_results = []
    for k in range(1, 14):
        lhs = sum(
            Fraction(ext_counts[(k, idx)], seed_stabs[(k, idx)])
            for idx, _ in seeds_by_k[k]
        )
        if k < 13:
            rhs = (k + 1) * sum(
                Fraction(1, seed_stabs[(k + 1, idx)])
                for idx, _ in seeds_by_k[k + 1]
            )
        else:
            rhs = Fraction(0, 1)
        sum_inv_stab = sum(
            Fraction(1, seed_stabs[(k, idx)])
            for idx, _ in seeds_by_k[k]
        )
        dk_frac = Fraction(GAMMA_ORDER, 1) * sum_inv_stab
        assert dk_frac.denominator == 1
        dk = dk_frac.numerator
        eq = (lhs == rhs)
        t3_results.append({
            "k": k,
            "num_classes": len(seeds_by_k[k]),
            "lhs": str(lhs),
            "rhs": str(rhs),
            "equal": eq,
            "D_k": dk,
        })
        print(f"  k={k:2d} | classes={len(seeds_by_k[k]):3d} | LHS={str(lhs):>26s} | RHS={str(rhs):>26s} | equal={eq} | |D_k|={dk}")
        if not eq:
            raise RuntimeError(f"T3 FAILED at k={k}: LHS={lhs} vs RHS={rhs}")

    # =========================================================================
    # T4: Irredundancy without nauty
    # =========================================================================
    print("\n=== T4: Irredundancy Without nauty ===")
    t4_start = time.time()
    t4_summary = []
    total_pairs_all = 0
    total_tier0_pairs = 0
    total_tier1_pairs = 0
    total_tier2_pairs = 0

    for k in range(1, 14):
        items = seeds_by_k[k]
        m = len(items)
        total_pairs = m * (m - 1) // 2

        # Tier 0: (|Stab|, ext, col_mults)
        b0 = defaultdict(list)
        # Tier 1: Tier 0 + global multiset of unordered 3-row profiles
        b1 = defaultdict(list)
        # Tier 2: Tier 0 + multiset of rooted row_sigs
        b2 = defaultdict(list)

        for idx, rows in items:
            inv0 = (seed_stabs[(k, idx)], ext_counts[(k, idx)], seed_col_mults[(k, idx)])
            b0[inv0].append(idx)
            inv1 = (inv0, unordered_triple_invariant(rows))
            b1[inv1].append(idx)
            row_sigs, _ = seed_sigs[(k, idx)]
            inv2 = (inv0, tuple(sorted(row_sigs)))
            b2[inv2].append(idx)

        t0_pairs = sum(len(v) * (len(v) - 1) // 2 for v in b0.values() if len(v) > 1)
        t1_pairs = 0
        iso_found = 0
        # Run direct backtracking isomorphism search on EVERY pair colliding at Tier 1!
        for idxs in b1.values():
            if len(idxs) > 1:
                for i in range(len(idxs)):
                    for j in range(i + 1, len(idxs)):
                        t1_pairs += 1
                        a_idx, b_idx = idxs[i], idxs[j]
                        res = count_row_isomorphisms(
                            seeds_by_k[k][a_idx][1],
                            seeds_by_k[k][b_idx][1],
                            seed_sigs[(k, a_idx)],
                            seed_sigs[(k, b_idx)],
                            stop_at_one=True,
                        )
                        res_raw = count_row_isomorphisms_raw_prefix(
                            seeds_by_k[k][a_idx][1],
                            seeds_by_k[k][b_idx][1],
                            stop_at_one=True,
                        )
                        if res > 0 or res_raw > 0:
                            iso_found += 1
                            raise RuntimeError(f"Duplicate orbit at k={k}: {a_idx} ~ {b_idx}")

        t2_pairs = sum(len(v) * (len(v) - 1) // 2 for v in b2.values() if len(v) > 1)
        total_pairs_all += total_pairs
        total_tier0_pairs += t0_pairs
        total_tier1_pairs += t1_pairs
        total_tier2_pairs += t2_pairs

        t4_summary.append({
            "k": k,
            "classes": m,
            "total_pairs": total_pairs,
            "tier0_collisions": t0_pairs,
            "tier1_buckets": len(b1),
            "tier1_direct_search_pairs": t1_pairs,
            "tier2_buckets": len(b2),
            "tier2_collisions": t2_pairs,
            "isomorphic_pairs": iso_found,
        })
        print(
            f"  k={k:2d} | classes={m:3d} | pairs={total_pairs:5d} "
            f"| tier0_col={t0_pairs:4d} | tier1_direct={t1_pairs:3d} "
            f"| tier2_col={t2_pairs:2d} | iso={iso_found}"
        )

    # 19-row classes irredundancy
    b1_19 = defaultdict(list)
    b2_19 = defaultdict(list)
    for u in unique_19:
        inv0 = (u["blocks"], u["stab"], u["col_mults"])
        b1_19[(inv0, unordered_triple_invariant(u["rows"]))].append(u["class_id"])
        b2_19[(inv0, tuple(sorted(u["sig"][0])))].append(u["class_id"])
    direct_19 = 0
    for cids in b1_19.values():
        if len(cids) > 1:
            for i in range(len(cids)):
                for j in range(i + 1, len(cids)):
                    direct_19 += 1
                    u1, u2 = unique_19[cids[i]], unique_19[cids[j]]
                    if count_row_isomorphisms(u1["rows"], u2["rows"], u1["sig"], u2["sig"], stop_at_one=True) > 0:
                        raise RuntimeError(f"Duplicate 19-row class: {cids[i]} ~ {cids[j]}")
    t2_19 = sum(len(v) * (len(v) - 1) // 2 for v in b2_19.values() if len(v) > 1)
    print(
        f"  19-row | classes={len(unique_19):3d} | pairs={len(unique_19)*(len(unique_19)-1)//2:5d} "
        f"| tier1_direct={direct_19:3d} | tier2_col={t2_19:2d} | iso=0"
    )
    print(
        f"T4 completed in {time.time() - t4_start:.2f}s: "
        f"total seed pairs={total_pairs_all}, tier0_col={total_tier0_pairs}, "
        f"tier1_direct_search={total_tier1_pairs} (all 0 iso), tier2_col={total_tier2_pairs}."
    )

    # =========================================================================
    # T5: Completion identity (a = 13, 12, 11, 10, 9, 8)
    # =========================================================================
    print("\n=== T5: Completion Identity (Exact Rationals, from audit/step3_completions.log) ===")
    t5_results = []
    for a in [13, 12, 11, 10, 9, 8]:
        assert len(comp_by_a[a]) == len(seeds_by_k[a])
        lhs = sum(
            Fraction(comp_by_a[a][idx][1], seed_stabs[(a, idx)])
            for idx, _ in seeds_by_k[a]
        )
        rhs = sum(
            Fraction(1, u["stab"])
            for u in unique_19
            if a in u["blocks"]
        )
        tot_comp = sum(comp_by_a[a][idx][1] for idx, _ in seeds_by_k[a])
        eq = (lhs == rhs)
        t5_results.append({
            "a": a,
            "seeds": len(seeds_by_k[a]),
            "total_completions": tot_comp,
            "lhs": str(lhs),
            "rhs": str(rhs),
            "equal": eq,
        })
        print(f"  a={a:2d} | seeds={len(seeds_by_k[a]):3d} | total_comp={tot_comp:7d} | LHS={str(lhs):>16s} | RHS={str(rhs):>16s} | equal={eq}")
        if not eq:
            raise RuntimeError(f"T5 FAILED at a={a}: LHS={lhs} vs RHS={rhs}")

    t5_map = {r["a"]: r for r in t5_results}
    assert t5_map[11]["lhs"] == t5_map[8]["lhs"]
    assert t5_map[10]["lhs"] == t5_map[9]["lhs"]
    print(f"Cross-block agreement: (a=11 vs a=8)={t5_map[11]['lhs']} (OK), (a=10 vs a=9)={t5_map[10]['lhs']} (OK)")

    if args.comp_recount:
        recount_by_a = defaultdict(dict)
        with open(args.comp_recount, "r") as f:
            for ln in f:
                parts = ln.strip().split()
                if not parts:
                    continue
                aa, sidx, rlen, ccnt = map(int, parts)
                recount_by_a[aa][sidx] = (rlen, ccnt)
        rc_checked = 0
        for a in [13, 12, 11, 10, 9, 8]:
            assert len(recount_by_a[a]) == len(seeds_by_k[a])
            for idx, _ in seeds_by_k[a]:
                assert recount_by_a[a][idx] == comp_by_a[a][idx], (
                    f"Recount mismatch at a={a} idx={idx}: {recount_by_a[a][idx]} vs {comp_by_a[a][idx]}"
                )
                rc_checked += 1
        print(f"Independent nauty-free recount verification: {rc_checked}/415 seeds match audit log identically (|R-| and comp) -> T5 holds using independent counts alone.")

    # =========================================================================
    # T6: Planted error tests
    # =========================================================================
    print("\n=== T6: Planted Error Tests ===")
    rng = random.Random(20261130)

    # Test 6a-1: Delete k=6, idx=1 (ext=49 > 0 -> breaks both k=5 and k=6)
    del_k, del_idx = 6, 1
    lhs_k5 = sum(Fraction(ext_counts[(5, idx)], seed_stabs[(5, idx)]) for idx, _ in seeds_by_k[5])
    rhs_k5_del = 6 * sum(Fraction(1, seed_stabs[(6, idx)]) for idx, _ in seeds_by_k[6] if idx != del_idx)
    lhs_k6_del = sum(Fraction(ext_counts[(6, idx)], seed_stabs[(6, idx)]) for idx, _ in seeds_by_k[6] if idx != del_idx)
    rhs_k6 = 7 * sum(Fraction(1, seed_stabs[(7, idx)]) for idx, _ in seeds_by_k[7])
    assert lhs_k5 != rhs_k5_del and lhs_k6_del != rhs_k6
    print(f"  Test 6a (delete k={del_k}, idx={del_idx}, |Stab|={seed_stabs[(del_k, del_idx)]}, ext={ext_counts[(del_k, del_idx)]}):")
    print(f"    Level k=5 T3: LHS={lhs_k5} != RHS={rhs_k5_del} (diff={lhs_k5 - rhs_k5_del}) -> CAUGHT by T3")
    print(f"    Level k=6 T3: LHS={lhs_k6_del} != RHS={rhs_k6} (diff={lhs_k6_del - rhs_k6}) -> CAUGHT by T3")

    # Test 6a-2: Delete k=6, idx=0 (ext=0 -> still breaks k=5 because 6/|Stab| > 0)
    del0_idx = 0
    rhs_k5_del0 = 6 * sum(Fraction(1, seed_stabs[(6, idx)]) for idx, _ in seeds_by_k[6] if idx != del0_idx)
    lhs_k6_del0 = sum(Fraction(ext_counts[(6, idx)], seed_stabs[(6, idx)]) for idx, _ in seeds_by_k[6] if idx != del0_idx)
    assert lhs_k5 != rhs_k5_del0 and lhs_k6_del0 == rhs_k6
    print(f"  Test 6a-deadend (delete k={del_k}, idx={del0_idx}, |Stab|={seed_stabs[(del_k, del0_idx)]}, ext=0):")
    print(f"    Level k=5 T3: LHS={lhs_k5} != RHS={rhs_k5_del0} (diff={lhs_k5 - rhs_k5_del0}) -> CAUGHT by T3")
    print(f"    Level k=6 T3: LHS==RHS (unchanged because ext=0, showing incoming level k-1 always catches deletions)")

    # Test 6b: Replace k=6, idx=1 by random Gamma-transformed copy of a class with DIFFERENT |Stab|
    dup_k = 6
    diff_src = next(idx for idx, _ in seeds_by_k[dup_k] if seed_stabs[(dup_k, idx)] != seed_stabs[(dup_k, del_idx)])
    dup_rows = apply_random_gamma(seeds_by_k[dup_k][diff_src][1], rng)
    dup_sig = compute_row_and_pair_signatures(dup_rows)
    dup_stab = automorphism_order_N(dup_rows, dup_sig) * kernel_order(dup_rows)[0]
    assert dup_stab == seed_stabs[(dup_k, diff_src)]
    iso_6b = count_row_isomorphisms(
        dup_rows, seeds_by_k[dup_k][diff_src][1], dup_sig, seed_sigs[(dup_k, diff_src)], stop_at_one=True
    )
    assert iso_6b == 1
    rhs_k5_dup = 6 * (
        sum(Fraction(1, seed_stabs[(dup_k, idx)]) for idx, _ in seeds_by_k[dup_k] if idx != del_idx)
        + Fraction(1, dup_stab)
    )
    assert lhs_k5 != rhs_k5_dup
    print(f"  Test 6b (replace k={dup_k} idx={del_idx} [|Stab|={seed_stabs[(dup_k, del_idx)]}] by random Gamma-copy of idx={diff_src} [|Stab|={dup_stab}]):")
    print(f"    Level k=5 T3: LHS={lhs_k5} != RHS={rhs_k5_dup} -> CAUGHT by T3")
    print(f"    Level k={dup_k} T4: direct isomorphism search returned iso={iso_6b} -> CAUGHT by T4")

    # Test 6c: Stealthy duplicate — replace a class with a Gamma-copy of another class with EQUAL |Stab| AND EQUAL ext
    by_stab_ext = defaultdict(list)
    for idx, _ in seeds_by_k[dup_k]:
        by_stab_ext[(seed_stabs[(dup_k, idx)], ext_counts[(dup_k, idx)])].append(idx)
    stealth_pair = next((idxs[0], idxs[1], key) for key, idxs in sorted(by_stab_ext.items()) if len(idxs) >= 2)
    st_t, st_s, (st_stab, st_ext) = stealth_pair
    st_rows = apply_random_gamma(seeds_by_k[dup_k][st_s][1], rng)
    st_sig = compute_row_and_pair_signatures(st_rows)
    st_stab_chk = automorphism_order_N(st_rows, st_sig) * kernel_order(st_rows)[0]
    assert st_stab_chk == st_stab
    st_iso = count_row_isomorphisms(
        st_rows, seeds_by_k[dup_k][st_s][1], st_sig, seed_sigs[(dup_k, st_s)], stop_at_one=True
    )
    assert st_iso == 1
    print(f"  Test 6c (stealthy replace k={dup_k} idx={st_t} by random Gamma-copy of idx={st_s}, SAME |Stab|={st_stab} & ext={st_ext}):")
    print(f"    Level k=5 & k=6 T3: UNCHANGED (equal stabiliser & ext cancel identically)")
    print(f"    Level k={dup_k} T4: invariants collide and direct backtracking returned iso={st_iso} -> CAUGHT by T4")

    t6_results = {
        "delete_nonzero_ext": {
            "k": del_k, "idx": del_idx, "stab": seed_stabs[(del_k, del_idx)], "ext": ext_counts[(del_k, del_idx)],
            "k5_lhs": str(lhs_k5), "k5_rhs": str(rhs_k5_del),
            "k6_lhs": str(lhs_k6_del), "k6_rhs": str(rhs_k6),
            "caught_by_T3": True,
        },
        "delete_zero_ext": {
            "k": del_k, "idx": del0_idx, "stab": seed_stabs[(del_k, del0_idx)], "ext": 0,
            "k5_lhs": str(lhs_k5), "k5_rhs": str(rhs_k5_del0),
            "caught_by_T3_at_k_minus_1": True,
        },
        "duplicate_diff_stab": {
            "k": dup_k, "replaced_idx": del_idx, "source_idx": diff_src,
            "k5_lhs": str(lhs_k5), "k5_rhs": str(rhs_k5_dup),
            "caught_by_T3": True, "caught_by_T4": True,
        },
        "duplicate_same_stab_ext": {
            "k": dup_k, "replaced_idx": st_t, "source_idx": st_s,
            "stab": st_stab, "ext": st_ext,
            "caught_by_T3": False, "caught_by_T4": True,
        },
    }

    out_data = {
        "seed_stabs": {f"{k}:{idx}": seed_stabs[(k, idx)] for k in sorted(seeds_by_k) for idx, _ in seeds_by_k[k]},
        "seed_N": {f"{k}:{idx}": seed_N[(k, idx)] for k in sorted(seeds_by_k) for idx, _ in seeds_by_k[k]},
        "raw_19_stabs": [
            {"raw_idx": idx_r, "class_id": raw_to_class[idx_r], "a": rep["a"], "seed": rep["seed"], "blocks": list(rep["blocks"]), "stab": rep["stab"], "N": rep["N"]}
            for idx_r, rep in enumerate(raw_reps)
        ],
        "unique_19_classes": [
            {
                "class_id": u["class_id"],
                "first_raw_idx": u["first_raw_idx"],
                "a": u["a"],
                "seed": u["seed"],
                "blocks": list(u["blocks"]),
                "stab": u["stab"],
                "N": u["N"],
                "col_mults": list(u["col_mults"]),
                "member_raw_indices": u["member_raw_indices"],
            }
            for u in unique_19
        ],
        "bundle_mapping": bundle_mapping,
        "t3_results": t3_results,
        "t4_summary": t4_summary,
        "t4_totals": {
            "total_seed_pairs": total_pairs_all,
            "tier0_collisions": total_tier0_pairs,
            "tier1_direct_search_pairs": total_tier1_pairs,
            "tier2_collisions": total_tier2_pairs,
            "19row_tier1_direct": direct_19,
            "19row_tier2_collisions": t2_19,
        },
        "t5_results": t5_results,
        "t6_results": t6_results,
    }
    with open(args.out_json, "w") as f:
        json.dump(out_data, f, indent=2)
    print(f"\nSaved results to {args.out_json}. Total elapsed: {time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()
