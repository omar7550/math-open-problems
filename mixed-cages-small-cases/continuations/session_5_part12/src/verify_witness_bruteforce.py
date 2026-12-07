#!/usr/bin/env python3
"""Separately written brute-force verifier for mixed (r, z, g)-graphs.

Uses explicit adjacency matrices and exhaustive simple-path DFS for cycles of
length 3..g, with zero code shared with encoder.py or verifier.py.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def check_graph(path: Path, r: int, z: int, g: int) -> None:
    obj = json.loads(path.read_text(encoding="utf-8"))
    n = obj["n"]
    E = [[0] * n for _ in range(n)]
    A = [[0] * n for _ in range(n)]

    for u, v in obj["edges"]:
        assert 0 <= u < n and 0 <= v < n and u != v, f"Bad edge {(u, v)}"
        assert E[u][v] == 0 and E[v][u] == 0, f"Duplicate edge {(u, v)}"
        E[u][v] = E[v][u] = 1

    for u, v in obj["arcs"]:
        assert 0 <= u < n and 0 <= v < n and u != v, f"Bad arc {(u, v)}"
        assert A[u][v] == 0, f"Duplicate arc {(u, v)}"
        A[u][v] = 1

    # Disjointness: for every unordered pair {u, v}, E[u][v] + A[u][v] + A[v][u] <= 1.
    for u in range(n):
        assert E[u][u] == 0 and A[u][u] == 0, f"Loop at {u}"
        for v in range(u + 1, n):
            tot = E[u][v] + A[u][v] + A[v][u]
            assert tot <= 1, f"Disjointness failed on ({u}, {v}): E={E[u][v]}, Auv={A[u][v]}, Avu={A[v][u]}"

    # Regularity.
    for u in range(n):
        ed = sum(E[u][v] for v in range(n))
        od = sum(A[u][v] for v in range(n))
        idg = sum(A[v][u] for v in range(n))
        assert ed == r, f"Vertex {u}: edge degree {ed} != {r}"
        assert od == z, f"Vertex {u}: out-degree {od} != {z}"
        assert idg == z, f"Vertex {u}: in-degree {idg} != {z}"

    # Step adjacency list: u -> v if E[u][v] == 1 or A[u][v] == 1.
    step = [[v for v in range(n) if E[u][v] or A[u][v]] for u in range(n)]

    # Exhaustive simple cycle search for lengths 3 .. g.
    found_by_len = {}
    for L in range(3, g + 1):
        witness = None

        def dfs(start: int, cur: int, depth: int, visited: int, path: list[int]) -> bool:
            nonlocal witness
            if depth == L - 1:
                if E[cur][start] or A[cur][start]:
                    witness = list(path)
                    return True
                return False
            for nxt in step[cur]:
                if nxt <= start:
                    continue
                if visited & (1 << nxt):
                    continue
                path.append(nxt)
                if dfs(start, nxt, depth + 1, visited | (1 << nxt), path):
                    return True
                path.pop()
            return False

        for s in range(n):
            if dfs(s, s, 0, 1 << s, [s]):
                break
        found_by_len[L] = witness

    for L in range(3, g):
        assert found_by_len[L] is None, f"Forbidden {L}-cycle found: {found_by_len[L]}"
    assert found_by_len[g] is not None, f"No {g}-cycle found (girth > {g})"

    print(
        f"BRUTEFORCE PASS: {path.name} is a valid ({r},{z},{g})-mixed graph on n={n} vertices "
        f"(edges={len(obj['edges'])}, arcs={len(obj['arcs'])}, "
        f"no cycles of length 3..{g-1}, {g}-cycle witness={found_by_len[g]})"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("graph_json", type=Path)
    parser.add_argument("--r", type=int, required=True)
    parser.add_argument("--z", type=int, required=True)
    parser.add_argument("--g", type=int, required=True)
    args = parser.parse_args()
    check_graph(args.graph_json, args.r, args.z, args.g)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
