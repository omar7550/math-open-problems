#!/usr/bin/env python3
"""Construct explicit (2, z, 5)-mixed graph on 25 vertices for 1 <= z <= 5.

Construction (matching [adg3] / [e3], Araujo-Pardo et al. 2022 / Exoo 2023):
Vertices are (i, j) in Z_5 x Z_5, indexed as 5*i + j (0..24).
  - Edges: (i, j) - (i, (j+1) mod 5)  [5 disjoint undirected 5-cycles, degree r=2]
  - Arcs:  (i, j) -> ((i+1) mod 5, (j+a) mod 5) for a in {0, ..., z-1}
           [z out-arcs and z in-arcs per vertex]
Because i, i+1, i-1 are distinct mod 5, N(x), N+(x), N-(x) are pairwise disjoint.
Any cycle either stays in one fiber (length >= 5 since each fiber is C_5) or uses
at least one arc (advancing i by +1 mod 5 per arc, hence requiring >= 5 arcs).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, List


def build_25_vertex_graph(z: int = 3) -> Dict[str, object]:
    if not (1 <= z <= 5):
        raise ValueError(f"z must be in 1..5, got {z}")
    n = 25
    edges: List[List[int]] = []
    arcs: List[List[int]] = []
    for i in range(5):
        for j in range(5):
            u = 5 * i + j
            v = 5 * i + ((j + 1) % 5)
            edges.append([min(u, v), max(u, v)])
            for a in range(z):
                w = 5 * ((i + 1) % 5) + ((j + a) % 5)
                arcs.append([u, w])
    edges.sort()
    arcs.sort()
    return {
        "n": n,
        "r": 2,
        "z": z,
        "g": 5,
        "construction": "Z_5 x Z_5: C_5 fibers with z forward shift arcs i -> i+1 (mod 5)",
        "edges": edges,
        "arcs": arcs,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate explicit 25-vertex (2,z,5)-mixed graph.")
    parser.add_argument("--z", type=int, default=3)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    g = build_25_vertex_graph(args.z)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(g, indent=2), encoding="utf-8")
    print(f"Wrote {args.out}: n={g['n']}, edges={len(g['edges'])}, arcs={len(g['arcs'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
