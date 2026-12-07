#!/usr/bin/env python3
"""Conjugacy classes of subgroups of order 5 in Aut(H0) (H0 = Hoffman-Singleton in Z_7 coordinates).

usage: order5.py out/hosi_z7.edges out/zeta_z7.perm out/order5_reps.json
Prints, per class: number of subgroups, (fixed points, a1(g), a1(g^2)) of a generator, and writes
one generator per class.  No bare assert.
"""
import sys
import os
import json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hs_common as hc


def main():
    edges = [tuple(map(int, l.split())) for l in open(sys.argv[1]) if l.strip()]
    zeta = list(map(int, open(sys.argv[2]).read().split()))
    n = 50
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    alpha = [7 * (v // 7) + (v % 7 + 1) % 7 if v < 49 else 49 for v in range(n)]
    init = {49: 0}
    for a, b in zip(sorted(adj[49]), sorted(adj[0])):
        init[a] = b
    mv = hc.extend(adj, adj, init)
    gens = [alpha, zeta, mv]
    for g in gens:
        if g is None or not hc.is_aut(adj, g):
            raise SystemExit("generator is not an automorphism")
    idb = bytes(range(n))
    pad = bytes(256 - n)
    gb = [bytes(g) for g in gens]
    seen = {idb}
    frontier = [idb]
    while frontier:
        nf = []
        for g in frontier:
            tab = g + pad
            for s in gb:
                h = s.translate(tab)
                if h not in seen:
                    seen.add(h)
                    nf.append(h)
        frontier = nf
    if len(seen) != 252000:
        raise SystemExit("expected 252000 automorphisms")

    def mul(a, b):            # (a*b)[i] = a[b[i]]
        return b.translate(a + pad)

    def inv(a):
        r = bytearray(n)
        for i in range(n):
            r[a[i]] = i
        return bytes(r)

    subs = {}
    for g in seen:
        if g == idb:
            continue
        g2 = mul(g, g)
        g4 = mul(g2, g2)
        if mul(g4, g) != idb:
            continue
        key = min(g, g2, mul(g2, g), g4)
        subs[key] = True
    keys = sorted(subs)
    print("subgroups of order 5:", len(keys))
    cls = {}
    ginv = [inv(s) for s in gb]

    def canon(g):
        g2 = mul(g, g)
        return min(g, g2, mul(g2, g), mul(g2, g2))

    left = set(keys)
    reps = []
    while left:
        start = min(left)
        comp = {start}
        fr = [start]
        while fr:
            nf = []
            for g in fr:
                for s, si in zip(gb, ginv):
                    h = canon(mul(mul(s, g), si))
                    if h not in comp:
                        comp.add(h)
                        nf.append(h)
            fr = nf
        left -= comp
        g = start
        g2 = mul(g, g)
        fix = sum(1 for v in range(n) if g[v] == v)
        a1 = sum(1 for v in range(n) if g[v] in adj[v])
        a12 = sum(1 for v in range(n) if g2[v] in adj[v])
        print("class: %d subgroups, generator type (fixed, a1(g), a1(g^2)) = (%d, %d, %d), normaliser order %d"
              % (len(comp), fix, a1, a12, 252000 // len(comp)))
        reps.append({"type": [fix, a1, a12], "size": len(comp), "g": list(g)})
    json.dump(reps, open(sys.argv[3], "w"))
    print("classes:", len(reps))


if __name__ == "__main__":
    main()
