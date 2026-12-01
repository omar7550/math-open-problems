#!/usr/bin/env python3
"""Sweep finite abelian and small non-abelian Cayley mixed graphs across all open
entries of arXiv:2610.14110v1 using ./cayley_search, verifying every witness
with both verifier.py and verify_witness_bruteforce.py.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from verifier import verify_mixed_graph
from verify_witness_bruteforce import check_graph


def factorize(n: int) -> Dict[int, int]:
    res: Dict[int, int] = {}
    d = 2
    x = n
    while d * d <= x:
        while x % d == 0:
            res[d] = res.get(d, 0) + 1
            x //= d
        d += 1
    if x > 1:
        res[x] = res.get(x, 0) + 1
    return res


def partitions(k: int, max_part: Optional[int] = None) -> List[Tuple[int, ...]]:
    if max_part is None:
        max_part = k
    if k == 0:
        return [()]
    out = []
    for p in range(min(k, max_part), 0, -1):
        for tail in partitions(k - p, p):
            out.append((p,) + tail)
    return out


def abelian_groups_of_order(n: int) -> List[Tuple[str, List[List[int]]]]:
    fac = factorize(n)
    prime_choices = []
    for p, e in sorted(fac.items()):
        choices = []
        for part in partitions(e):
            mods = [p**a for a in part]
            choices.append(mods)
        prime_choices.append(choices)

    groups: List[Tuple[str, List[List[int]]]] = []
    for combo in itertools.product(*prime_choices):
        # Convert elementary divisors into invariant factors (or keep product).
        mods = [m for grp in combo for m in grp]
        # Combine coprime cyclic factors? Even simpler: direct product works identically!
        # Put cyclic group Z_n first by sorting by number of factors.
        elems = list(itertools.product(*(range(m) for m in mods)))
        idx = {el: i for i, el in enumerate(elems)}
        mul = [
            [idx[tuple((a[k] + b[k]) % mods[k] for k in range(len(mods)))] for b in elems]
            for a in elems
        ]
        # Simplify name for cyclic group.
        name = "x".join(f"Z{m}" for m in sorted(mods, reverse=True))
        if all(len(grp) == 1 for grp in combo):
            name = f"Z{n}"
        groups.append((name, mul))
    # Sort so Z_n comes first, then fewest factors.
    groups.sort(key=lambda g: (g[0] != f"Z{n}", g[0].count("x"), g[0]))
    return groups


def direct_product(
    name1: str, mul1: List[List[int]], name2: str, mul2: List[List[int]]
) -> Tuple[str, List[List[int]]]:
    n1, n2 = len(mul1), len(mul2)
    n = n1 * n2
    mul = [[0] * n for _ in range(n)]
    for i1 in range(n1):
        for i2 in range(n2):
            u = i1 * n2 + i2
            for j1 in range(n1):
                for j2 in range(n2):
                    mul[u][j1 * n2 + j2] = mul1[i1][j1] * n2 + mul2[i2][j2]
    return f"{name1}x{name2}", mul


def cyclic_mul(m: int) -> List[List[int]]:
    return [[(i + j) % m for j in range(m)] for i in range(m)]


def dihedral_mul(m: int) -> List[List[int]]:
    # Order 2m: elements (a, b) with a in Z_m, b in Z_2; (a, b)(c, d) = (a + (-1)^b c, b + d).
    n = 2 * m
    mul = [[0] * n for _ in range(n)]
    for b in range(2):
        for a in range(m):
            u = b * m + a
            for d in range(2):
                for c in range(m):
                    v = d * m + c
                    na = (a + c) % m if b == 0 else (a - c) % m
                    nb = (b + d) % 2
                    mul[u][v] = nb * m + na
    return mul


def dicyclic_mul(m: int) -> List[List[int]]:
    # Order 4m: <a, x | a^{2m}=1, x^2=a^m, x a x^{-1} = a^{-1}>
    # Elements: a^k (0..2m-1) and a^k x (2m..4m-1).
    two_m = 2 * m
    n = 4 * m
    mul = [[0] * n for _ in range(n)]
    for b in range(2):
        for a in range(two_m):
            u = b * two_m + a
            for d in range(2):
                for c in range(two_m):
                    v = d * two_m + c
                    if b == 0 and d == 0:
                        na, nb = (a + c) % two_m, 0
                    elif b == 0 and d == 1:
                        na, nb = (a + c) % two_m, 1
                    elif b == 1 and d == 0:
                        na, nb = (a - c) % two_m, 1
                    else:
                        na, nb = (a - c + m) % two_m, 0
                    mul[u][v] = nb * two_m + na
    return mul


def semidirect_mul(a: int, b: int, k: int) -> List[List[int]]:
    # Z_a \rtimes_k Z_b: (x1, y1)(x2, y2) = (x1 + k^{y1} x2 mod a, y1 + y2 mod b).
    n = a * b
    pows = [pow(k, y, a) for y in range(b)]
    mul = [[0] * n for _ in range(n)]
    for y1 in range(b):
        for x1 in range(a):
            u = y1 * a + x1
            for y2 in range(b):
                for x2 in range(a):
                    v = y2 * a + x2
                    nx = (x1 + pows[y1] * x2) % a
                    ny = (y1 + y2) % b
                    mul[u][v] = ny * a + nx
    return mul


def perm_group_mul(perms: List[Tuple[int, ...]]) -> List[List[int]]:
    # Ensure identity is index 0.
    deg = len(perms[0])
    ident = tuple(range(deg))
    perms = [ident] + [p for p in perms if p != ident]
    idx = {p: i for i, p in enumerate(perms)}
    n = len(perms)
    mul = [[0] * n for _ in range(n)]
    for i, p in enumerate(perms):
        for j, q in enumerate(perms):
            prod = tuple(p[q[t]] for t in range(deg))
            mul[i][j] = idx[prod]
    return mul


def parity(p: Tuple[int, ...]) -> int:
    inv = 0
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]:
                inv += 1
    return inv % 2


_SMALL_NONABELIAN_CACHE: Dict[str, List[List[int]]] = {}


def get_named_group(name: str) -> List[List[int]]:
    if name in _SMALL_NONABELIAN_CACHE:
        return _SMALL_NONABELIAN_CACHE[name]
    if name == "A4":
        ps = [p for p in itertools.permutations(range(4)) if parity(p) == 0]
        m = perm_group_mul(ps)
    elif name == "S4":
        ps = list(itertools.permutations(range(4)))
        m = perm_group_mul(ps)
    elif name == "A5":
        ps = [p for p in itertools.permutations(range(5)) if parity(p) == 0]
        m = perm_group_mul(ps)
    else:
        raise ValueError(name)
    _SMALL_NONABELIAN_CACHE[name] = m
    return m


def nonabelian_groups_of_order(n: int) -> List[Tuple[str, List[List[int]]]]:
    out: List[Tuple[str, List[List[int]]]] = []
    if n % 2 == 0 and n >= 6:
        out.append((f"D{n//2}", dihedral_mul(n // 2)))
    if n % 4 == 0 and n >= 8:
        out.append((f"Dic{n//4}", dicyclic_mul(n // 4)))
    # Non-trivial semidirect products Z_a \rtimes_k Z_b (distinct k up to order).
    seen_sdp = set()
    for a in range(3, n):
        if n % a != 0:
            continue
        b = n // a
        if b < 2:
            continue
        # Skip D_{n/2} already added.
        for k in range(2, a):
            if math.gcd(k, a) == 1 and pow(k, b, a) == 1:
                if b == 2 and k == a - 1:
                    continue
                # Avoid too many redundant k values by keeping one representative per subgroup order.
                ord_k = 1
                cur = k
                while cur != 1:
                    cur = (cur * k) % a
                    ord_k += 1
                sig = (a, b, ord_k, k % 7)
                if sig in seen_sdp:
                    continue
                seen_sdp.add(sig)
                out.append((f"Z{a}:k{k}_Z{b}", semidirect_mul(a, b, k)))
                if len(out) >= 12:
                    break
        if len(out) >= 12:
            break
    # Small direct products with A4, S4, A5, Q8.
    for base_name, base_ord in (("A4", 12), ("S4", 24), ("A5", 60)):
        if n % base_ord == 0:
            q = n // base_ord
            base_mul = get_named_group(base_name)
            if q == 1:
                out.append((base_name, base_mul))
            else:
                out.append(direct_product(base_name, base_mul, f"Z{q}", cyclic_mul(q)))
    if n % 8 == 0 and n > 8:
        q = n // 8
        out.append(direct_product("Q8", dicyclic_mul(2), f"Z{q}", cyclic_mul(q)))
    if n % 6 == 0 and n > 6:
        q = n // 6
        out.append(direct_product("S3", dihedral_mul(3), f"Z{q}", cyclic_mul(q)))
    return out


def cayley_to_graph(
    n: int,
    r: int,
    z: int,
    g_actual: int,
    group_name: str,
    mul: List[List[int]],
    se: Sequence[int],
    sa: Sequence[int],
) -> Dict[str, object]:
    edge_set = set()
    arc_set = set()
    for u in range(n):
        for s in se:
            v = mul[u][s]
            edge_set.add((min(u, v), max(u, v)))
        for s in sa:
            v = mul[u][s]
            arc_set.add((u, v))
    return {
        "n": n,
        "r": r,
        "z": z,
        "g": g_actual,
        "construction": f"Cayley({group_name}; SE={list(se)}, SA={list(sa)})",
        "group": group_name,
        "SE": list(se),
        "SA": list(sa),
        "edges": [list(e) for e in sorted(edge_set)],
        "arcs": [list(a) for a in sorted(arc_set)],
    }


def run_one_group(
    bin_path: str, n: int, r: int, z: int, g: int, mul: List[List[int]], max_iters: int = 800
) -> Optional[Tuple[int, List[int], List[int]]]:
    lines = [f"{n} {r} {z} {g} {max_iters}"]
    for row in mul:
        lines.append(" ".join(str(x) for x in row))
    payload = "\n".join(lines) + "\n"
    try:
        proc = subprocess.run(
            [bin_path], input=payload, text=True, capture_output=True, timeout=5
        )
    except subprocess.TimeoutExpired:
        return None
    out = proc.stdout.strip()
    if out.startswith("SAT "):
        parts = dict(tok.split("=", 1) for tok in out.split()[1:])
        g_act = int(parts["girth"])
        se = [int(x) for x in parts["SE"].split(",") if x]
        sa = [int(x) for x in parts["SA"].split(",") if x]
        return g_act, se, sa
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Sweep Cayley mixed graphs across open entries.")
    parser.add_argument("--inventory", type=Path, required=True)
    parser.add_argument("--cayley-bin", default="./cayley_search")
    parser.add_argument("--certs-dir", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, required=True)
    parser.add_argument("--max-n", type=int, default=65)
    parser.add_argument("--include-nonabelian", action="store_true")
    parser.add_argument("--only-g", type=int, default=None)
    args = parser.parse_args()

    inv = json.loads(args.inventory.read_text(encoding="utf-8"))
    settled_prev = {(2, 3, 5), (1, 6, 5), (2, 3, 6)}
    targets = [
        e for e in inv
        if e["order_open"]
        and (e["r"], e["z"], e["g"]) not in settled_prev
        and (args.only_g is None or e["g"] == args.only_g)
        and e["paper_n"] <= args.max_n
    ]
    targets.sort(key=lambda e: (e["paper_n"], e["g"], e["r"], e["z"]))

    args.certs_dir.mkdir(parents=True, exist_ok=True)
    hits: List[Dict[str, object]] = []
    t0 = time.monotonic()

    group_cache_ab: Dict[int, List[Tuple[str, List[List[int]]]]] = {}
    group_cache_na: Dict[int, List[Tuple[str, List[List[int]]]]] = {}

    for e in targets:
        r, z, g = int(e["r"]), int(e["z"]), int(e["g"])
        lb = int(e["paper_n"])
        if g == 4 and r <= 2 * z - 2 and (r, z) != (1, 2):
            lb = max(lb, 3 * r + 2 * z + 2)
        ub = int(e["ub"]) if e["ub"] is not None else min(args.max_n + 1, lb + 18)
        search_hi = min(ub - 1, args.max_n, lb + 16)
        if r % 2 == 1 and lb % 2 == 1:
            lb += 1
        if lb > search_hi:
            continue

        found_entry = None
        for n in range(lb, search_hi + 1):
            if r % 2 == 1 and n % 2 == 1:
                continue
            if n not in group_cache_ab:
                group_cache_ab[n] = abelian_groups_of_order(n)
            groups = list(group_cache_ab[n])
            if args.include_nonabelian:
                if n not in group_cache_na:
                    group_cache_na[n] = nonabelian_groups_of_order(n)
                groups.extend(group_cache_na[n])

            for gname, mul in groups:
                res = run_one_group(args.cayley_bin, n, r, z, g, mul)
                if res is None:
                    continue
                g_act, se, sa = res
                if g_act != g:
                    # Wait: girth > g is also interesting, note it, but require exact g for an (r,z,g)-graph!
                    continue
                graph = cayley_to_graph(n, r, z, g_act, gname, mul, se, sa)
                # Verify with both verifiers!
                info = verify_mixed_graph(n, graph["edges"], graph["arcs"], r=r, z=z, g=g, exact_girth=True)
                with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tf:
                    json.dump(graph, tf)
                    tpath = Path(tf.name)
                try:
                    check_graph(tpath, r=r, z=z, g=g)
                finally:
                    tpath.unlink(missing_ok=True)

                cert_path = args.certs_dir / f"cayley_{r}_{z}_{g}_n{n}.json"
                cert_path.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")
                meets_lb = (n == lb)
                found_entry = {
                    "r": r, "z": z, "g": g,
                    "paper_n": int(e["paper_n"]),
                    "effective_lb": lb,
                    "printed_ub": e["ub"],
                    "cayley_n": n,
                    "group": gname,
                    "SE": se,
                    "SA": sa,
                    "girth_verified": info["girth"],
                    "meets_lb": meets_lb,
                    "improves_ub": (e["ub"] is None or n < int(e["ub"])),
                    "cert_file": cert_path.name,
                }
                hits.append(found_entry)
                tag = "MEETS_LB!!" if meets_lb else "IMPROVES_UB"
                print(
                    f"[{tag}] ({r},{z},{g}): n={n} (paper_lb={e['paper_n']}, eff_lb={lb}, old_ub={e['ub']}) "
                    f"group={gname} SE={se} SA={sa}",
                    flush=True,
                )
                break
            if found_entry is not None:
                break

    out = {
        "targets_scanned": len(targets),
        "max_n": args.max_n,
        "include_nonabelian": args.include_nonabelian,
        "elapsed_sec": round(time.monotonic() - t0, 3),
        "num_hits": len(hits),
        "hits": hits,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"DONE Cayley sweep: scanned={len(targets)}, hits={len(hits)}, elapsed={out['elapsed_sec']}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
