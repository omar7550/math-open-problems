#!/usr/bin/env python3
"""CNF generator: colour the edges of a host graph on {0..49} with ncol colours so that every
colour class is 7-regular with no triangle and no 4-cycle (hence a Hoffman-Singleton graph when
the class spans 50 vertices), optionally invariant under a group acting on vertices and colours.

usage: mkcnf.py spec.json out.cnf out.map
spec:
  ncol   : number of free colours (0..ncol-1)
  gens   : [{"v": [50 ints], "c": [ncol ints]}, ...]   group generators (vertex perm, colour perm);
           g maps (colour c, edge uv) to (colour c[c], edge v[u]v[v])
  host   : [[u,v],...] edges to be coloured (default: all 1225); every vertex must have
           host-degree 7*ncol, so "<= 7 per colour" is the same as "exactly 7"
  units  : [[c,u,v,val],...]  forced literals
  mu     : true adds the (implied) clauses "every two vertices are adjacent or have a common
           neighbour" for every colour class
  partial: true lets host edges stay uncoloured (the host degree is then unrestricted); with
           ncol = 1 the models are exactly the Hoffman-Singleton subgraphs of the host
Variables = group orbits on (colour, edge).  No bare assert (safe under python3 -O).
"""
import sys
import json


def die(msg):
    print("MKCNF FAIL:", msg)
    sys.exit(1)


class CNF:
    def __init__(self, nv):
        self.nv = nv
        self.cl = set()

    def new(self):
        self.nv += 1
        return self.nv

    def add(self, lits):
        # lits may contain True / False constants
        out = set()
        for l in lits:
            if l is True:
                return
            if l is False:
                continue
            if -l in out:
                return
            out.add(l)
        self.cl.add(tuple(sorted(out)))

    def exactly(self, xs, k):
        """Exactly k of the literals xs (repeats count with multiplicity): unary counter with
        full equivalences  s[i][j] <-> s[i-1][j] or (x_i and s[i-1][j-1])."""
        n = len(xs)
        if k > n:
            self.add([])
            return
        prev = [True] + [False] * (k + 1)          # s[0][j], j = 0..k+1
        for i in range(1, n + 1):
            x = xs[i - 1]
            cur = [True]
            for j in range(1, k + 2):
                if j > i:
                    cur.append(False)
                    continue
                a, b = prev[j], prev[j - 1]
                s = self.new()
                na = (not a) if isinstance(a, bool) else -a
                nb = (not b) if isinstance(b, bool) else -b
                self.add([na, s])
                self.add([-x, nb, s])
                self.add([-s, a, x])
                self.add([-s, a, b])
                cur.append(s)
            prev = cur
        self.add([prev[k]])
        nk1 = prev[k + 1]
        self.add([(not nk1) if isinstance(nk1, bool) else -nk1])


def main():
    spec = json.load(open(sys.argv[1]))
    n = 50
    ncol = spec["ncol"]
    host = spec.get("host")
    if host is None:
        host = [[u, v] for u in range(n) for v in range(u + 1, n)]
    edges = sorted(set((min(u, v), max(u, v)) for u, v in host))
    m = len(edges)
    eid = {e: i for i, e in enumerate(edges)}
    nb = [[] for _ in range(n)]
    for u, v in edges:
        nb[u].append(v)
        nb[v].append(u)
    partial = bool(spec.get("partial"))      # partial: host edges may stay uncoloured
    for v in range(n):
        if not partial and len(nb[v]) != 7 * ncol:
            die("vertex %d has host degree %d, expected %d" % (v, len(nb[v]), 7 * ncol))
    parent = list(range(ncol * m))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    cparent = list(range(ncol))

    def cfind(x):
        while cparent[x] != x:
            cparent[x] = cparent[cparent[x]]
            x = cparent[x]
        return x

    for g in spec.get("gens", []):
        vp, cp = g["v"], g["c"]
        if sorted(vp) != list(range(n)) or sorted(cp) != list(range(ncol)):
            die("generator is not a permutation")
        for c in range(ncol):
            a, b = cfind(c), cfind(cp[c])
            if a != b:
                cparent[a] = b
            for i, (u, v) in enumerate(edges):
                x, y = vp[u], vp[v]
                f = (min(x, y), max(x, y))
                if f not in eid:
                    die("host is not invariant under a generator")
                a, b = find(c * m + i), find(cp[c] * m + eid[f])
                if a != b:
                    parent[a] = b
    ids = {}
    var = [[0] * m for _ in range(ncol)]
    for c in range(ncol):
        for i in range(m):
            r = find(c * m + i)
            if r not in ids:
                ids[r] = len(ids) + 1
            var[c][i] = ids[r]
    cnf = CNF(len(ids))
    nprim = len(ids)
    V = [[[0] * n for _ in range(n)] for _ in range(ncol)]
    for c in range(ncol):
        for i, (u, v) in enumerate(edges):
            V[c][u][v] = V[c][v][u] = var[c][i]
    # every edge exactly one colour
    for i in range(m):
        lits = [var[c][i] for c in range(ncol)]
        if not partial:
            cnf.add(lits)
        for a in range(ncol):
            for b in range(a + 1, ncol):
                if lits[a] == lits[b]:
                    cnf.add([-lits[a]])
                else:
                    cnf.add([-lits[a], -lits[b]])
    creps = sorted(set(cfind(c) for c in range(ncol)))
    adjs = [set(x) for x in nb]
    # triangles and 4-cycles of the host
    tris = []
    for a in range(n):
        for b in nb[a]:
            if b > a:
                for c in nb[b]:
                    if c > b and c in adjs[a]:
                        tris.append((a, b, c))
    quads = []
    for a in range(n):
        hi = [x for x in nb[a] if x > a]
        for c in range(a + 1, n):
            com = [x for x in hi if x in adjs[c]]
            for i in range(len(com)):
                for j in range(i + 1, len(com)):
                    quads.append((a, com[i], c, com[j]))
    seen_deg = set()
    for c in creps:
        Vc = V[c]
        for v in range(n):
            xs = tuple(sorted(Vc[v][w] for w in nb[v]))
            if xs in seen_deg:
                continue
            seen_deg.add(xs)
            cnf.exactly(list(xs), 7)
        for a, b, d in tris:
            cnf.add([-Vc[a][b], -Vc[b][d], -Vc[a][d]])
        for a, b, d, e in quads:
            cnf.add([-Vc[a][b], -Vc[b][d], -Vc[d][e], -Vc[e][a]])
    nmu = 0
    if spec.get("mu"):
        # redundant (implied for a 7-regular girth-5 graph on 50 vertices): every pair of
        # vertices is adjacent or has a common neighbour in each colour class
        ycache = {}
        for c in creps:
            Vc = V[c]
            for u in range(n):
                for v in range(u + 1, n):
                    ys = []
                    for w in nb[u]:
                        if w in adjs[v]:
                            a, b = Vc[u][w], Vc[v][w]
                            key = (min(a, b), max(a, b))
                            y = ycache.get(key)
                            if y is None:
                                y = cnf.new()
                                ycache[key] = y
                                cnf.add([-y, a])
                                cnf.add([-y, b])
                            ys.append(y)
                    if v in adjs[u]:
                        ys.append(Vc[u][v])
                    cnf.add(ys)
                    nmu += 1
    for c, u, v, val in spec.get("units", []):
        e = (min(u, v), max(u, v))
        if e not in eid:
            die("unit on a non-host edge")
        x = var[c][eid[e]]
        cnf.add([x if val else -x])
    with open(sys.argv[2], "w") as f:
        f.write("p cnf %d %d\n" % (cnf.nv, len(cnf.cl)))
        for cl in cnf.cl:
            f.write(" ".join(map(str, cl)) + " 0\n")
    json.dump({"ncol": ncol, "edges": edges, "var": var, "nprim": nprim}, open(sys.argv[3], "w"))
    print("cnf: %d primary vars, %d total vars, %d clauses, host edges %d, triangles %d, 4-cycles %d, colour reps %s"
          % (nprim, cnf.nv, len(cnf.cl), m, len(tris), len(quads), creps))


if __name__ == "__main__":
    main()
