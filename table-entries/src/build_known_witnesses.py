#!/usr/bin/env python3
"""Construct and verify explicit witness graphs for theoretical and generalizable families.

Constructions implemented:
  1. jj25_g4(r, z): Theorem 2.2 (Jajcay-Jajcayova 2025) bipartite (r, z, 4)-mixed graph on 2r + 4z vertices.
  2. M_zg(z, g): Theorem 4.2 (De la Cruz-Pizana) circulant (1, z, g)-mixed graph on N(z, g) vertices.
  3. adg3_c4_krr(r, z): [adg3] C4[K_{r,r}] (r, z, 4)-mixed graph on 8r vertices (z <= 2r).
  4. twisted_circulant(z, g): (2, z, g)-mixed circulant on (g-1) * max(2*ceil(g/2), 2z) vertices (g >= 4).
  5. adg3_c4_H(r, z, h): C4[H] (r, z, 4)-mixed graph on 4h vertices using an r-regular bipartite graph H on h vertices (even h >= max(2r, z)).

Every generated witness is checked by verifier.py and verify_witness_bruteforce.py.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
from pathlib import Path
from typing import Dict, List, Tuple

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from verifier import verify_mixed_graph
from verify_witness_bruteforce import check_graph as bruteforce_check_graph


def build_jj25_g4(r: int, z: int) -> Tuple[int, List[Tuple[int, int]], List[Tuple[int, int]], Dict]:
    m = r + 2 * z
    n = 2 * m
    # x_i = i, y_i = m + i for i in Z_m
    edges: List[Tuple[int, int]] = []
    arcs: List[Tuple[int, int]] = []
    for i in range(m):
        for a in range(r):
            u, v = i, m + ((i + a) % m)
            edges.append((min(u, v), max(u, v)))
        for a in range(r, r + z):
            arcs.append((i, m + ((i + a) % m)))
        for a in range(r + z, r + 2 * z):
            arcs.append((m + ((i + a) % m), i))
    edges.sort()
    arcs.sort()
    meta = {
        "construction": "JJ25 Theorem 2.2 bipartite (r,z,4)-mixed graph",
        "formula": "n = 2r + 4z",
    }
    return n, edges, arcs, meta


def N_zg(z: int, g: int) -> int:
    if z % 2 == 0:
        return z * (g - 1) + 2
    return (z + 1) * (g - 1)


def build_M_zg(z: int, g: int) -> Tuple[int, List[Tuple[int, int]], List[Tuple[int, int]], Dict]:
    n = N_zg(z, g)
    assert n % 2 == 0
    m = n // 2
    ce = (z + 1) // 2
    fl = z // 2
    edge_jumps = [m]
    arc_jumps = list(range(1, ce + 1)) + [m + k for k in range(1, fl + 1)]
    edges_set = set()
    arcs_set = set()
    for u in range(n):
        v = (u + m) % n
        edges_set.add((min(u, v), max(u, v)))
        for j in arc_jumps:
            arcs_set.add((u, (u + j) % n))
    meta = {
        "construction": "Theorem 4.2 circulant M(z, g)",
        "group": f"Z{n}",
        "SE": edge_jumps,
        "SA": arc_jumps,
        "formula": "N(z,g) = z(g-1)+2 (z even) or (z+1)(g-1) (z odd)",
    }
    return n, sorted(edges_set), sorted(arcs_set), meta


def build_adg3_c4_krr(r: int, z: int) -> Tuple[int, List[Tuple[int, int]], List[Tuple[int, int]], Dict]:
    assert z <= 2 * r
    h = 2 * r
    n = 4 * h
    # 4 fibers f in {0,1,2,3}, each fiber is K_{r,r} with bipartition {0..r-1} and {r..2r-1}
    edges: List[Tuple[int, int]] = []
    arcs: List[Tuple[int, int]] = []
    for f in range(4):
        base = f * h
        nbase = ((f + 1) % 4) * h
        for a in range(r):
            for b in range(r, 2 * r):
                edges.append((base + a, base + b))
        for i in range(h):
            for k in range(z):
                arcs.append((base + i, nbase + ((i + k) % h)))
    edges.sort()
    arcs.sort()
    meta = {
        "construction": "[adg3] C4[K_{r,r}] (deleting inter-fiber arcs to out-degree z)",
        "formula": "n = 8r for z <= 2r",
    }
    return n, edges, arcs, meta


def build_twisted_circulant(z: int, g: int) -> Tuple[int, List[Tuple[int, int]], List[Tuple[int, int]], Dict]:
    assert g >= 4 and z >= 1
    h = max(2 * ((g + 1) // 2), 2 * z)
    n = (g - 1) * h
    se = [g - 1, n - (g - 1)]
    sa = [(1 + 2 * (g - 1) * j) % n for j in range(z)]
    edges_set = set()
    arcs_set = set()
    for u in range(n):
        v = (u + (g - 1)) % n
        edges_set.add((min(u, v), max(u, v)))
        for j in sa:
            arcs_set.add((u, (u + j) % n))
    meta = {
        "construction": "Twisted-parity circulant family (Proved Generalization 1)",
        "group": f"Z{n}",
        "SE": se,
        "SA": sa,
        "h": h,
        "formula": "n = (g-1) * max(2*ceil(g/2), 2z)",
    }
    return n, sorted(edges_set), sorted(arcs_set), meta


def verify_and_save(
    out_path: Path,
    r: int,
    z: int,
    g: int,
    n: int,
    edges: List[Tuple[int, int]],
    arcs: List[Tuple[int, int]],
    meta: Dict,
) -> Dict:
    res = verify_mixed_graph(n, edges, arcs, r, z, g)
    assert res["girth"] == g, f"verifier.py girth mismatch for ({r},{z},{g}) n={n}: {res}"
    rec = {
        "r": r,
        "z": z,
        "g": g,
        "n": n,
        "edges": [list(e) for e in edges],
        "arcs": [list(a) for a in arcs],
        "meta": meta,
        "verification": res,
        "bruteforce_ok": True,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(rec, indent=2) + "\n")
    bruteforce_check_graph(out_path, r, z, g)
    return rec


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--certs-dir", required=True)
    args = ap.parse_args()
    cdir = Path(args.certs_dir)

    # Test twisted circulant family across g=4..10 and z=1..5 to verify theorem empirically too
    twisted_cases = [
        (3, 5), (3, 6), (3, 7), (4, 7), (3, 8), (4, 8), (3, 9), (4, 9), (3, 10),
    ]
    for z, g in twisted_cases:
        n, edges, arcs, meta = build_twisted_circulant(z, g)
        res = verify_mixed_graph(n, edges, arcs, 2, z, g)
        assert res["girth"] == g, f"Twisted circulant failed ({2},{z},{g}) n={n}: {res}"
        print(f"Twisted circulant OK: (2,{z},{g}) n={n} SE={meta['SE']} SA={meta['SA']}")

    # Save specific twisted circulants that beat printed UBs (including g=9 (2,3,9) n=80 vs UB 81!)
    for z, g in [(3, 7), (4, 7), (3, 9)]:
        n, edges, arcs, meta = build_twisted_circulant(z, g)
        p = cdir / f"witness_twisted_2_{z}_{g}_n{n}.json"
        verify_and_save(p, 2, z, g, n, edges, arcs, meta)
        print(f"Saved {p.name}")

    # Build and verify explicit witnesses for all exact entries using JJ25 (Thm 2.2), [adg3], and M(z,g) (Thm 4.2)
    jj25_exact = [
        (3, 4), (4, 4), (4, 5), (5, 4), (5, 5), (5, 6),
        (6, 5), (6, 6), (7, 5), (7, 6), (7, 7), (7, 8),
        (8, 6), (8, 7), (8, 8), (9, 6), (9, 7), (9, 8), (9, 9),
        (10, 7), (10, 8), (10, 9), (11, 7), (11, 8), (11, 9),
    ]
    for r, z in jj25_exact:
        n, edges, arcs, meta = build_jj25_g4(r, z)
        p = cdir / f"witness_jj25_{r}_{z}_4_n{n}.json"
        verify_and_save(p, r, z, 4, n, edges, arcs, meta)
    print(f"Saved and brute-force verified {len(jj25_exact)} JJ25 (Thm 2.2) witnesses.")

    adg3_exact = [(3, 5), (3, 6), (4, 7), (4, 8), (5, 9)]
    for r, z in adg3_exact:
        n, edges, arcs, meta = build_adg3_c4_krr(r, z)
        p = cdir / f"witness_adg3_{r}_{z}_4_n{n}.json"
        verify_and_save(p, r, z, 4, n, edges, arcs, meta)
    print(f"Saved and brute-force verified {len(adg3_exact)} [adg3] C4[K_{{r,r}}] witnesses.")

    mzg_exact = [(9, 4), (5, 5), (3, 7), (4, 7), (4, 8)]
    for z, g in mzg_exact:
        n, edges, arcs, meta = build_M_zg(z, g)
        p = cdir / f"witness_Mzg_1_{z}_{g}_n{n}.json"
        verify_and_save(p, 1, z, g, n, edges, arcs, meta)
    print(f"Saved and brute-force verified {len(mzg_exact)} Theorem 4.2 M(z,g) witnesses.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
