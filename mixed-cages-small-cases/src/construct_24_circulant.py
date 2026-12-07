#!/usr/bin/env python3
"""Construct the explicit circulant (2, 3, 5)-mixed graph on 24 vertices:
    C_24(+/-4; 1, 9, 17).

Vertices are Z_24 = {0, ..., 23}:
  - Undirected edges: x - (x + 4 mod 24)  [four disjoint 6-cycles, degree r=2]
  - Directed arcs:    x -> (x + d mod 24) for d in {1, 9, 17}  [z=3 out/in]

Elementary girth proof:
  1. Disjointness: edges have jump 0 (mod 4), out-arcs have jump 1 (mod 4),
     in-arcs have jump 3 (mod 4), so N(x), N+(x), N-(x) are pairwise disjoint.
  2. Every cycle must traverse a multiple of 4 arcs (mod 4 invariant).
  3. With 0 arcs, the shortest cycle in the +/-4 subgraph has length 24/4 = 6.
  4. With 4 arcs and 0 edges (length 4), each arc jump is congruent to 1 (mod 8),
     so the sum of 4 arc jumps is congruent to 4 (mod 8), never 0 (mod 24).
  5. Length 5 is achieved by (0 -> 1 -> 2 -> 3 -> 4 - 0).
Hence this graph is a (2, 3, 5)-mixed graph on 24 vertices (vertex-transitive,
|Aut| = 10,368).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, List


def build_circulant_24() -> Dict[str, object]:
    n = 24
    edges: List[List[int]] = []
    arcs: List[List[int]] = []
    for x in range(n):
        y = (x + 4) % n
        edges.append([min(x, y), max(x, y)])
        for d in (1, 9, 17):
            arcs.append([x, (x + d) % n])
    edges.sort()
    arcs.sort()
    return {
        "n": n,
        "r": 2,
        "z": 3,
        "g": 5,
        "construction": "Circulant C_24(+/-4; 1, 9, 17) on Z_24",
        "edges": edges,
        "arcs": arcs,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate circulant (2,3,5)-mixed graph on 24 vertices.")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    g = build_circulant_24()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(g, indent=2), encoding="utf-8")
    print(f"Wrote {args.out}: n={g['n']}, edges={len(g['edges'])}, arcs={len(g['arcs'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
