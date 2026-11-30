#!/usr/bin/env python3
"""Independent exact check of a claimed cover, written separately from the encoder.
It reads only an explicit edge list (first line 'V E', then 'u v' lines, 0-based) and,
optionally, the base design and the fibre size, and uses no group code.

Checks (integers only, no assert statements):
  A. simple graph, V as expected, every degree equal to K;
  B. bipartite, with the two sides of equal size (2-colouring by BFS);
  C. any two distinct vertices have at most one common neighbour (no 4-cycles;
     for the point side this is 'two points on at most one line');
  D. girth exactly 6: BFS from every vertex gives the length of a shortest cycle,
     and an explicit 6-cycle is re-checked edge by edge;
  E. (if M is given) on each side non-adjacency-at-distance-2 ('non-collinear or
     equal') is an equivalence relation whose classes all have size M;
  F. (if a design file is given) the quotient by fibres {i*M .. i*M+M-1} is the design:
     vertex i*M+a on side one is joined to exactly one vertex of fibre c on side two
     when D[i][c] = 1 and to none when D[i][c] = 0.
usage: verify_cover.py edges.txt K V [M [design.json]]
       design.json: {"rows": ["0101..", ...]}
Exit status 0 iff every check passes.
"""
import json
import sys
from collections import deque


def fail(msg):
    print("FAIL:", msg)
    sys.exit(1)


def main(argv):
    path, K, VEXP = argv[1], int(argv[2]), int(argv[3])
    M = int(argv[4]) if len(argv) > 4 else None
    design = json.load(open(argv[5]))["rows"] if len(argv) > 5 else None
    with open(path) as f:
        V, E = map(int, f.readline().split())
        edges = [tuple(map(int, line.split())) for line in f if line.strip()]
    if V != VEXP:
        fail("V = %d, expected %d" % (V, VEXP))
    if len(edges) != E:
        fail("edge count mismatch")
    adj = [set() for _ in range(V)]
    for u, w in edges:
        if not (0 <= u < V and 0 <= w < V):
            fail("vertex out of range")
        if u == w:
            fail("loop")
        if w in adj[u]:
            fail("repeated edge")
        adj[u].add(w)
        adj[w].add(u)
    # A
    for u in range(V):
        if len(adj[u]) != K:
            fail("vertex %d has degree %d" % (u, len(adj[u])))
    if 2 * E != K * V:
        fail("handshake count")
    # B
    colour = [-1] * V
    comps = 0
    for s in range(V):
        if colour[s] >= 0:
            continue
        comps += 1
        colour[s] = 0
        q = deque([s])
        while q:
            x = q.popleft()
            for y in adj[x]:
                if colour[y] < 0:
                    colour[y] = 1 - colour[x]
                    q.append(y)
                elif colour[y] == colour[x]:
                    fail("not bipartite")
    side0 = [u for u in range(V) if colour[u] == 0]
    if comps == 1 and 2 * len(side0) != V:
        fail("sides of unequal size")
    # C
    max_common = 0
    for u in range(V):
        cnt = {}
        for w in adj[u]:
            for x in adj[w]:
                if x != u:
                    cnt[x] = cnt.get(x, 0) + 1
        if cnt:
            mc = max(cnt.values())
            if mc > max_common:
                max_common = mc
    if max_common > 1:
        fail("two vertices with %d common neighbours (a 4-cycle)" % max_common)
    # D
    girth = None
    for s in range(V):
        dist = [-1] * V
        par = [-1] * V
        dist[s] = 0
        q = deque([s])
        while q:
            x = q.popleft()
            if girth is not None and 2 * dist[x] >= girth:
                break
            for y in adj[x]:
                if dist[y] < 0:
                    dist[y] = dist[x] + 1
                    par[y] = x
                    q.append(y)
                elif y != par[x]:
                    L = dist[x] + dist[y] + 1
                    if girth is None or L < girth:
                        girth = L
    if girth != 6:
        fail("girth is %s, not 6" % girth)
    hexagon = None
    for a in range(V):
        na = sorted(adj[a])
        for b in na:
            for c in adj[b]:
                if c == a:
                    continue
                for d in adj[c]:
                    if d == b:
                        continue
                    for e in adj[d]:
                        if e == c or e == a:
                            continue
                        common = (adj[e] & adj[a]) - {b, d}
                        if common:
                            hexagon = [a, b, c, d, e, min(common)]
                            break
                    if hexagon:
                        break
                if hexagon:
                    break
            if hexagon:
                break
        if hexagon:
            break
    if hexagon is None or len(set(hexagon)) != 6:
        fail("no explicit 6-cycle found")
    for t in range(6):
        if hexagon[(t + 1) % 6] not in adj[hexagon[t]]:
            fail("explicit 6-cycle has a missing edge")
    msg = "V=%d E=%d regular=%d bipartite sides=%d+%d components=%d max_common_neighbours=%d girth=%d hexagon=%s" % (
        V, E, K, len(side0), V - len(side0), comps, max_common, girth, hexagon)
    # E
    if M is not None:
        for u in range(V):
            reach = set()
            for w in adj[u]:
                reach |= adj[w]
            same_side = [x for x in range(V) if colour[x] == colour[u]] if comps == 1 else None
            if same_side is None:
                fail("graph is disconnected; class check needs a connected graph")
            cls = set(same_side) - reach
            cls.add(u)
            if len(cls) != M:
                fail("vertex %d has a non-collinearity class of size %d, expected %d" % (u, len(cls), M))
            for x in cls:
                rx = set()
                for w in adj[x]:
                    rx |= adj[w]
                cx = set(same_side) - rx
                cx.add(x)
                if cx != cls:
                    fail("non-collinearity is not transitive at %d, %d" % (u, x))
        msg += " classes_of_size=%d" % M
    # F
    if design is not None and M is not None:
        v = len(design)
        if 2 * v * M != V:
            fail("design size does not match")
        for i in range(v):
            for a in range(M):
                u = i * M + a
                hit = [0] * v
                for w in adj[u]:
                    if w < v * M:
                        fail("edge inside the point side")
                    hit[(w - v * M) // M] += 1
                for c in range(v):
                    if hit[c] != int(design[i][c]):
                        fail("fibre quotient differs from the design at (%d,%d)" % (i, c))
        msg += " quotient=design"
    print(msg)
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
