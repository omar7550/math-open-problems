#!/usr/bin/env python3
"""Separately written CNF generator (written without reusing any primary code).

Encoding: one Boolean variable per edge of the graph (True = sign -1).
For every vertex pair {x,y} (adjacent or not) with common neighbours w_1..w_c,
enumerate every assignment of the 2c (+1 if adjacent) relevant edge variables,
compute (S^2)_{xy} = sum_w S_{xw} S_{wy} as an integer, compare with the
target k*delta + l*S_{xy} (delta = 0 off the diagonal), and add one clause
forbidding each assignment that misses the target.  No auxiliary variables,
no cardinality encodings: the clause set is the constraint S^2 = kI + lS
written out by brute force.

Usage: my_cnf.py GRAPH L OUT.cnf [--tree] [--block MODELFILE]
GRAPH in {T8, chang1, chang2, chang3}; L = lambda1 - lambda2.
"""
import sys
from itertools import combinations, product


def triangular(n):
    verts = list(combinations(range(n), 2))
    # deliberately use a different vertex order from the bundle: sort by (b, a)
    verts.sort(key=lambda e: (e[1], e[0]))
    adj = {v: set() for v in verts}
    for u in verts:
        for v in verts:
            if u != v and len(set(u) & set(v)) == 1:
                adj[u].add(v)
    return verts, adj


def switch(verts, adj, subset):
    s = set(subset)
    new = {v: set(adj[v]) for v in verts}
    for u in verts:
        for v in verts:
            if u != v and ((u in s) != (v in s)):
                if v in adj[u]:
                    new[u].discard(v)
                else:
                    new[u].add(v)
    return new


def graph(name):
    verts, adj = triangular(8)
    if name == "T8":
        return verts, adj
    e = lambda a, b: (min(a, b), max(a, b))
    if name == "chang1":
        sub = [e(0, 1), e(2, 3), e(4, 5), e(6, 7)]
    elif name == "chang2":
        sub = [e(i, (i + 1) % 8) for i in range(8)]
    elif name == "chang3":
        sub = [e(0, 1), e(1, 2), e(0, 2), e(3, 4), e(4, 5), e(5, 6), e(6, 7), e(3, 7)]
    else:
        raise SystemExit("unknown graph")
    return verts, switch(verts, adj, sub)


def main():
    name, L, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    tree = "--tree" in sys.argv
    block = None
    if "--block" in sys.argv:
        block = sys.argv[sys.argv.index("--block") + 1]
    verts, adj = graph(name)
    k = len(adj[verts[0]])
    assert all(len(adj[v]) == k for v in verts)
    idx = {v: i for i, v in enumerate(verts)}
    edges = sorted({(min(idx[u], idx[v]), max(idx[u], idx[v])) for u in verts for v in adj[u]})
    var = {e: i + 1 for i, e in enumerate(edges)}
    ev = lambda a, b: var[(min(a, b), max(a, b))]
    n = len(verts)
    A = [[0] * n for _ in range(n)]
    for (a, b) in edges:
        A[a][b] = A[b][a] = 1
    clauses = []
    for x in range(n):
        for y in range(x + 1, n):
            ws = [w for w in range(n) if A[x][w] and A[y][w]]
            rel = []
            for w in ws:
                rel += [ev(x, w), ev(w, y)]
            if A[x][y]:
                rel.append(ev(x, y))
            for bits in product((0, 1), repeat=len(rel)):
                sgn = [(-1 if b else 1) for b in bits]
                s2 = sum(sgn[2 * i] * sgn[2 * i + 1] for i in range(len(ws)))
                target = L * sgn[-1] if A[x][y] else 0
                if s2 != target:
                    clauses.append([(-v if b else v) for v, b in zip(rel, bits)])
    if tree:
        # BFS spanning tree from vertex 0, fixed to sign +1 (variable False)
        seen, q = {0}, [0]
        while q:
            u = q.pop(0)
            for w in range(n):
                if A[u][w] and w not in seen:
                    seen.add(w)
                    q.append(w)
                    clauses.append([-ev(u, w)])
        assert len(seen) == n
    if block:
        lits = [int(t) for t in open(block).read().split() if t not in ("v", "s", "SATISFIABLE")]
        model = {abs(l): l > 0 for l in lits if l != 0}
        clauses.append([(-v if model[v] else v) for v in range(1, len(edges) + 1)])
    with open(out, "w") as f:
        f.write(f"p cnf {len(edges)} {len(clauses)}\n")
        for c in clauses:
            f.write(" ".join(map(str, c)) + " 0\n")
    # also dump the edge list so a model can be decoded
    with open(out + ".edges", "w") as f:
        for (a, b) in edges:
            f.write(f"{verts[a][0]} {verts[a][1]} {verts[b][0]} {verts[b][1]}\n")
    print(name, "L=", L, "k=", k, "vars", len(edges), "clauses", len(clauses))


if __name__ == "__main__":
    main()
