#!/usr/bin/env python3
"""Standalone verifier for (r, z, g)-mixed graphs directly from the definition.

Definition (De la Cruz and Pizana, arXiv:2610.14110v1, Section 2):
- Mixed graph G = (V, E, A) on V = {0, ..., n-1} with undirected edges E and
  directed arcs A, no loops, and at most one edge or arc between any two
  distinct vertices (N(x), N+(x), N-(x) pairwise disjoint for every x).
- (r, z)-regular: |N(x)| = r, |N+(x)| = z, |N-(x)| = z for all x in V.
- A t-cycle (t >= 3) is a sequence (x_0, ..., x_{t-1}, x_0) of t pairwise
  distinct vertices where for every i, either {x_i, x_{i+1}} in E or
  (x_i, x_{i+1}) in A.
- Girth g(G) is the minimum length of a cycle in G.
"""

from __future__ import annotations

import argparse
import collections
import json
import sys
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Set, Tuple


def load_graph(path: Path) -> Tuple[int, List[Tuple[int, int]], List[Tuple[int, int]]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    n = int(data["n"])
    edges = [(int(u), int(v)) for u, v in data["edges"]]
    arcs = [(int(u), int(v)) for u, v in data["arcs"]]
    return n, edges, arcs


def verify_mixed_graph(
    n: int,
    edges: Sequence[Tuple[int, int]],
    arcs: Sequence[Tuple[int, int]],
    r: Optional[int] = None,
    z: Optional[int] = None,
    g: Optional[int] = None,
    exact_girth: bool = True,
) -> Dict[str, object]:
    if n <= 0:
        raise ValueError(f"n must be positive, got {n}")

    edge_set: Set[Tuple[int, int]] = set()
    for u, v in edges:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError(f"Edge ({u}, {v}) out of vertex range 0..{n-1}")
        if u == v:
            raise ValueError(f"Loop edge ({u}, {v}) forbidden")
        key = (u, v) if u < v else (v, u)
        if key in edge_set:
            raise ValueError(f"Duplicate edge {key}")
        edge_set.add(key)

    arc_set: Set[Tuple[int, int]] = set()
    for u, v in arcs:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError(f"Arc ({u}, {v}) out of vertex range 0..{n-1}")
        if u == v:
            raise ValueError(f"Loop arc ({u}, {v}) forbidden")
        if (u, v) in arc_set:
            raise ValueError(f"Duplicate arc ({u}, {v})")
        if (v, u) in arc_set:
            raise ValueError(f"Antiparallel arcs ({u}, {v}) and ({v}, {u}) forbidden")
        key = (u, v) if u < v else (v, u)
        if key in edge_set:
            raise ValueError(f"Pair {key} has both an edge and an arc")
        arc_set.add((u, v))

    # Build neighborhoods and step adjacency (u ~> v iff u-v or u->v).
    undir_adj: List[Set[int]] = [set() for _ in range(n)]
    out_adj: List[Set[int]] = [set() for _ in range(n)]
    in_adj: List[Set[int]] = [set() for _ in range(n)]
    step_adj: List[Set[int]] = [set() for _ in range(n)]

    for u, v in edge_set:
        undir_adj[u].add(v)
        undir_adj[v].add(u)
        step_adj[u].add(v)
        step_adj[v].add(u)

    for u, v in arc_set:
        out_adj[u].add(v)
        in_adj[v].add(u)
        step_adj[u].add(v)

    # Disjoint condition check directly on neighborhood sets.
    for x in range(n):
        if undir_adj[x] & out_adj[x]:
            raise ValueError(f"Vertex {x}: N(x) and N+(x) not disjoint")
        if undir_adj[x] & in_adj[x]:
            raise ValueError(f"Vertex {x}: N(x) and N-(x) not disjoint")
        if out_adj[x] & in_adj[x]:
            raise ValueError(f"Vertex {x}: N+(x) and N-(x) not disjoint")

    degs = sorted({len(undir_adj[x]) for x in range(n)})
    out_degs = sorted({len(out_adj[x]) for x in range(n)})
    in_degs = sorted({len(in_adj[x]) for x in range(n)})

    if r is not None:
        for x in range(n):
            if len(undir_adj[x]) != r:
                raise ValueError(f"Vertex {x} has edge-degree {len(undir_adj[x])} != {r}")
    if z is not None:
        for x in range(n):
            if len(out_adj[x]) != z:
                raise ValueError(f"Vertex {x} has out-degree {len(out_adj[x])} != {z}")
            if len(in_adj[x]) != z:
                raise ValueError(f"Vertex {x} has in-degree {len(in_adj[x])} != {z}")

    # Direct explicit enumeration check for 3-cycles and 4-cycles (when g >= 4 / g >= 5).
    # A 3-cycle is (a, b, c) distinct with a ~> b ~> c ~> a.
    if g is not None and g >= 4:
        for a in range(n):
            for b in step_adj[a]:
                if b <= a:
                    continue
                for c in step_adj[b]:
                    if c <= a or c == b:
                        continue
                    if a in step_adj[c]:
                        raise ValueError(f"Found forbidden 3-cycle: ({a}, {b}, {c}, {a})")

    if g is not None and g >= 5:
        for a in range(n):
            for b in step_adj[a]:
                if b <= a:
                    continue
                for c in step_adj[b]:
                    if c <= a or c == b:
                        continue
                    for d in step_adj[c]:
                        if d <= a or d == b or d == c:
                            continue
                        if a in step_adj[d]:
                            raise ValueError(
                                f"Found forbidden 4-cycle: ({a}, {b}, {c}, {d}, {a})"
                            )

    # Exact girth via shortest closed non-backtracking walk of length >= 3.
    # For every starting step (s, t) with s ~> t, BFS over directed step states
    # (u, v) forbidding immediate reversal (v, u). The minimum-length closed
    # non-backtracking walk of length >= 3 is provably a simple cycle.
    best_len: Optional[int] = None
    best_cycle: Optional[List[int]] = None

    for s in range(n):
        for t in sorted(step_adj[s]):
            # Distance to state (u, v) = length of non-backtracking walk from s
            # starting with s -> t and ending with u -> v.
            dist: Dict[Tuple[int, int], int] = {(s, t): 1}
            parent: Dict[Tuple[int, int], Optional[Tuple[int, int]]] = {(s, t): None}
            q: collections.deque[Tuple[int, int]] = collections.deque([(s, t)])
            found = False
            while q:
                u, v = q.popleft()
                d = dist[(u, v)]
                if best_len is not None and d + 1 >= best_len:
                    break
                for w in step_adj[v]:
                    if w == u:
                        # Immediate backtrack along an undirected edge.
                        continue
                    if w == s:
                        if v == t:
                            # Backtracks along the initial edge (s, t) at s.
                            continue
                        # Closed non-backtracking walk of length d + 1 >= 3.
                        cand_len = d + 1
                        if best_len is None or cand_len < best_len:
                            # Reconstruct cycle vertices.
                            cyc_rev = [v, u]
                            cur = parent[(u, v)]
                            while cur is not None:
                                cyc_rev.append(cur[0])
                                cur = parent[cur]
                            cyc = list(reversed(cyc_rev))
                            # cyc starts with s and ends with v, and v ~> s.
                            best_len = cand_len
                            best_cycle = cyc
                        found = True
                        break
                    nxt = (v, w)
                    if nxt not in dist:
                        dist[nxt] = d + 1
                        parent[nxt] = (u, v)
                        q.append(nxt)
                if found:
                    break

    # Independently validate the witness cycle directly from the definition.
    if best_cycle is not None:
        if len(best_cycle) != best_len:
            raise AssertionError("Internal error: witness cycle length mismatch")
        if len(set(best_cycle)) != len(best_cycle):
            raise AssertionError(f"Internal error: non-simple witness cycle {best_cycle}")
        for i in range(len(best_cycle)):
            x = best_cycle[i]
            y = best_cycle[(i + 1) % len(best_cycle)]
            key = (x, y) if x < y else (y, x)
            if key not in edge_set and (x, y) not in arc_set:
                raise AssertionError(f"Internal error: invalid step ({x}, {y}) in witness")

    if g is not None:
        if best_len is None:
            raise ValueError(f"Graph is acyclic (infinite girth), expected girth {g}")
        if exact_girth and best_len != g:
            raise ValueError(f"Computed girth {best_len} != expected {g} (witness: {best_cycle})")
        if not exact_girth and best_len < g:
            raise ValueError(f"Computed girth {best_len} < required {g} (witness: {best_cycle})")

    return {
        "n": n,
        "num_edges": len(edge_set),
        "num_arcs": len(arc_set),
        "edge_degrees": degs,
        "out_degrees": out_degs,
        "in_degrees": in_degs,
        "girth": best_len,
        "witness_cycle": best_cycle,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify an (r, z, g)-mixed graph JSON file.")
    parser.add_argument("graph_json", type=Path)
    parser.add_argument("--r", type=int, default=None)
    parser.add_argument("--z", type=int, default=None)
    parser.add_argument("--g", type=int, default=None)
    parser.add_argument(
        "--min-girth-only",
        action="store_true",
        help="Require girth >= g rather than exact girth == g",
    )
    args = parser.parse_args()

    try:
        n, edges, arcs = load_graph(args.graph_json)
        info = verify_mixed_graph(
            n,
            edges,
            arcs,
            r=args.r,
            z=args.z,
            g=args.g,
            exact_girth=not args.min_girth_only,
        )
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1

    print(f"PASS: {json.dumps(info, sort_keys=True)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
