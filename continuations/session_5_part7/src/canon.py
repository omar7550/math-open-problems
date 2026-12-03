#!/usr/bin/env python3
"""Canonical labeling of mixed graphs via nauty's labelg on digraph6 format.

Bijection between mixed graphs (no loops, no parallel edges/arcs, no
antiparallel arcs) and simple digraphs D(G):
  - Undirected edge u - v  <==>  symmetric pair of arcs (u, v) and (v, u) in D(G).
  - Directed arc u -> v    <==>  asymmetric arc (u, v) in D(G) (with (v, u) absent).

Two mixed graphs G1, G2 are isomorphic iff D(G1) and D(G2) are isomorphic as
digraphs. Hence nauty's canonical digraph6 string of D(G) is a complete
isomorphism invariant for G.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Iterable, List, Sequence, Tuple


def to_digraph6(
    n: int,
    edges: Sequence[Tuple[int, int]],
    arcs: Sequence[Tuple[int, int]],
) -> str:
    if not (0 <= n <= 62):
        raise ValueError(f"Only 0 <= n <= 62 supported here, got {n}")
    mat = [[0] * n for _ in range(n)]
    for u, v in edges:
        mat[u][v] = 1
        mat[v][u] = 1
    for u, v in arcs:
        mat[u][v] = 1

    bits: List[int] = []
    for i in range(n):
        bits.extend(mat[i])
    while len(bits) % 6 != 0:
        bits.append(0)

    chars = ["&", chr(n + 63)]
    for k in range(0, len(bits), 6):
        val = 0
        for b in bits[k : k + 6]:
            val = (val << 1) | b
        chars.append(chr(val + 63))
    return "".join(chars)


def canonicalize_digraph6(d6_lines: Iterable[str], labelg_bin: str = "labelg") -> List[str]:
    exe = shutil.which(labelg_bin)
    if exe is None:
        raise FileNotFoundError(f"Could not find {labelg_bin} in PATH")
    payload = "\n".join(d6_lines) + "\n"
    proc = subprocess.run(
        [exe, "-q"],
        input=payload,
        text=True,
        capture_output=True,
        check=True,
    )
    return [line.strip() for line in proc.stdout.splitlines() if line.strip()]


def canonical_key(
    n: int,
    edges: Sequence[Tuple[int, int]],
    arcs: Sequence[Tuple[int, int]],
    labelg_bin: str = "labelg",
) -> str:
    d6 = to_digraph6(n, edges, arcs)
    res = canonicalize_digraph6([d6], labelg_bin=labelg_bin)
    assert len(res) == 1
    return res[0]


def main() -> int:
    for arg in sys.argv[1:]:
        p = Path(arg)
        data = json.loads(p.read_text(encoding="utf-8"))
        key = canonical_key(data["n"], data["edges"], data["arcs"])
        print(f"{p.name}\t{key}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
