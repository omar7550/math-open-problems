#!/usr/bin/env python3
"""Independent exact check of an explicit graph given as an edge list file:
first line 'V E', then E lines 'u v' (0-based).  Checks: simple, undirected,
V <= VMAX, every degree == K, zero 3-, 4- and 5-cycles (counted from exact
integer matrix powers / common-neighbour counts), exact girth by BFS from every
vertex, an explicit shortest cycle re-checked edge by edge, bipartiteness.
No assert statements (safe under python3 -O).  Exit 0 iff all checks pass.
usage: verify_graph.py edges.txt K VMAX"""
import sys
from collections import deque


def fail(msg):
    print("FAIL:", msg)
    sys.exit(1)


def main(path, K, VMAX):
    with open(path) as f:
        V, E = map(int, f.readline().split())
        edges = [tuple(map(int, line.split())) for line in f if line.strip()]
    if len(edges) != E:
        fail(f"edge count {len(edges)} != {E}")
    if V > VMAX:
        fail(f"V = {V} > {VMAX}")
    adj = [set() for _ in range(V)]
    for u, v in edges:
        if not (0 <= u < V and 0 <= v < V):
            fail(f"vertex out of range in edge {u} {v}")
        if u == v:
            fail(f"loop at {u}")
        if v in adj[u]:
            fail(f"multi-edge {u} {v}")
        adj[u].add(v)
        adj[v].add(u)
    degs = [len(a) for a in adj]
    if any(d != K for d in degs):
        fail(f"degrees not all {K}: min {min(degs)} max {max(degs)}")
    if 2 * E != K * V:
        fail("handshake mismatch")
    # common-neighbour matrix A^2 (exact integers)
    nb = [sorted(a) for a in adj]
    A2 = [[0] * V for _ in range(V)]
    for w in range(V):
        for u in nb[w]:
            row = A2[u]
            for v in nb[w]:
                row[v] += 1
    tri6 = 0  # trace(A^3) = sum_u sum_{v in N(u)} A2[u][v]
    c4 = 0
    for u in range(V):
        for v in nb[u]:
            tri6 += A2[u][v]
        for v in range(u + 1, V):
            c = A2[u][v]
            c4 += c * (c - 1) // 2
    triangles = tri6 // 6
    four_cycles = c4 // 2
    # A^3 diagonal and trace(A^5) = sum_{u,v} A2[u][v] * A3[u][v]; A3 = A2 * A
    A3 = [[0] * V for _ in range(V)]
    for u in range(V):
        r2 = A2[u]
        r3 = A3[u]
        for w in range(V):
            c = r2[w]
            if c:
                for v in nb[w]:
                    r3[v] += c
    trA3 = sum(A3[u][u] for u in range(V))
    trA5 = sum(A2[u][v] * A3[u][v] for u in range(V) for v in range(V))
    # number of 5-cycles = (tr A^5 - 5 tr A^3 - 5 sum_i (d_i - 2) (A^3)_ii) / 10
    num5 = trA5 - 5 * trA3 - 5 * sum((degs[i] - 2) * A3[i][i] for i in range(V))
    if num5 % 10 != 0:
        fail("5-cycle formula not integral")
    five_cycles = num5 // 10
    # exact girth by BFS from every vertex, with witness
    girth = None
    witness = None
    for s in range(V):
        dist = [-1] * V
        par = [-1] * V
        dist[s] = 0
        q = deque([s])
        while q:
            x = q.popleft()
            for y in adj[x]:
                if dist[y] < 0:
                    dist[y] = dist[x] + 1
                    par[y] = x
                    q.append(y)
                elif y != par[x]:
                    L = dist[x] + dist[y] + 1
                    if girth is None or L < girth:
                        # reconstruct cycle s..x + y..s
                        p1 = [x]
                        while p1[-1] != s:
                            p1.append(par[p1[-1]])
                        p2 = [y]
                        while p2[-1] != s:
                            p2.append(par[p2[-1]])
                        if len(set(p1[:-1]) & set(p2[:-1])) == 0:
                            girth = L
                            witness = list(reversed(p1)) + p2[:-1]
    if witness is None:
        fail("no cycle found")
    # re-check witness cycle
    if len(witness) != girth or len(set(witness)) != girth:
        fail("witness cycle malformed")
    for t in range(girth):
        if witness[(t + 1) % girth] not in adj[witness[t]]:
            fail("witness edge missing")
    # bipartite?
    col = [-1] * V
    bip = True
    for s in range(V):
        if col[s] < 0:
            col[s] = 0
            q = deque([s])
            while q:
                x = q.popleft()
                for y in adj[x]:
                    if col[y] < 0:
                        col[y] = 1 - col[x]
                        q.append(y)
                    elif col[y] == col[x]:
                        bip = False
    print(f"{path}: V={V} E={E} K-regular={K} triangles={triangles} 4-cycles={four_cycles} "
          f"5-cycles={five_cycles} girth={girth} witness={witness} bipartite={bip}")
    if triangles or four_cycles or five_cycles:
        fail("short cycles present")
    if girth != 6:
        fail(f"girth {girth} != 6")
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3])))
