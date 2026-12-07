#!/usr/bin/env python3
"""Census of Aut(Hoffman-Singleton) (all 252,000 elements, exact).

For every automorphism g: order, cycle type, number of fixed points,
a1(g) = #{v : g(v) adjacent to v}.  For elements of prime order: the subgraph
induced on the fixed points.  Extra checks used by the symmetry analysis:
  * no elementary abelian subgroup of order 8 whose 7 involutions all fix 10 points
  * (fix, a1(g), a1(g^2)) for elements of order 5
Usage: aut_census.py out/hosi_z7.edges out/zeta_z7.perm
No bare assert (safe under python3 -O).
"""
import sys
import os
from collections import Counter
from math import gcd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hs_common as hc


def die(msg):
    print("CENSUS FAIL:", msg)
    sys.exit(1)


def main():
    edges = [tuple(map(int, l.split())) for l in open(sys.argv[1]) if l.strip()]
    zeta = list(map(int, open(sys.argv[2]).read().split()))
    n = 50
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    if not hc.is_srg_50_7_0_1(adj):
        die("input is not srg(50,7,0,1)")
    alpha = [7 * (v // 7) + (v % 7 + 1) % 7 if v < 49 else 49 for v in range(n)]
    nb49 = sorted(adj[49])
    nb0 = sorted(adj[0])
    init = {49: 0}
    for a, b in zip(nb49, nb0):
        init[a] = b
    mv = hc.extend(adj, adj, init)
    gens = [alpha, zeta, mv]
    for g in gens:
        if g is None or not hc.is_aut(adj, g):
            die("generator is not an automorphism")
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
                h = s.translate(tab)          # h[i] = g[s[i]]
                if h not in seen:
                    seen.add(h)
                    nf.append(h)
        frontier = nf
    print("group order:", len(seen))
    if len(seen) != 252000:
        die("expected |Aut| = 252000")
    adjb = [bytes(1 if w in adj[v] else 0 for w in range(n)) for v in range(n)]

    def info(g):
        seenv = [False] * n
        ct = []
        for v in range(n):
            if not seenv[v]:
                l = 0
                w = v
                while not seenv[w]:
                    seenv[w] = True
                    w = g[w]
                    l += 1
                ct.append(l)
        o = 1
        for l in ct:
            o = o * l // gcd(o, l)
        fix = sum(1 for l in ct if l == 1)
        a1 = sum(1 for v in range(n) if adjb[v][g[v]])
        return o, tuple(sorted(Counter(ct).items())), fix, a1

    table = Counter()
    fixsub = Counter()
    ord5 = Counter()
    inv10 = []
    for g in seen:
        o, ct, fix, a1 = info(g)
        table[(o, ct, fix, a1)] += 1
        if o in (2, 3, 5, 7):
            F = [v for v in range(n) if g[v] == v]
            ne = sum(1 for i in range(len(F)) for j in range(i + 1, len(F)) if adjb[F[i]][F[j]])
            degs = tuple(sorted(sum(1 for w in F if adjb[v][w]) for v in F))
            fixsub[(o, fix, ne, degs)] += 1
        if o == 5:
            g2 = g.translate(g + pad)
            a12 = sum(1 for v in range(n) if adjb[v][g2[v]])
            ord5[(fix, a1, a12)] += 1
        if o == 2 and fix == 10:
            inv10.append(g)
    print("\n(order, cycle type, fixed points, a1) : count")
    for k in sorted(table):
        print("  ", k, ":", table[k])
    print("\nprime order: (order, #fixed, #edges among fixed, degree sequence of fixed subgraph) : count")
    for k in sorted(fixsub):
        print("  ", k, ":", fixsub[k])
    print("\norder 5: (fixed, a1(g), a1(g^2)) : count")
    for k in sorted(ord5):
        print("  ", k, ":", ord5[k])
    # facts used in the report
    facts = []
    facts.append(("orders occurring", sorted(set(k[0] for k in table))))
    for p in (2, 3, 5, 7):
        facts.append(("order %d: fixed-point counts" % p, sorted(set(k[2] for k in table if k[0] == p))))
    facts.append(("max fixed points of a non-identity element",
                  max(k[2] for k in table if k[0] != 1)))
    print()
    for a, b in facts:
        print("FACT %s: %s" % (a, b))
    # elementary abelian 2^3 with all seven involutions fixing 10 points
    S10 = set(inv10)
    inv10.sort()
    found = 0
    klein = 0
    comm = {}
    for a in inv10:
        ta = a + pad
        lst = []
        for b in inv10:
            if b != a:
                ab = b.translate(ta)
                if ab == a.translate(b + pad) and ab in S10:
                    lst.append(b)
        comm[a] = lst
    for a in inv10:
        ta = a + pad
        for b in comm[a]:
            if b <= a:
                continue
            klein += 1
            ab = b.translate(ta)
            for c in comm[a]:
                if c in (b, ab) or c <= b:
                    continue
                if c in comm[b] and c in comm[ab]:
                    abc = c.translate(ab + pad)
                    if abc in S10:
                        found += 1
    print("FACT involutions with 10 fixed points: %d; Klein four-groups all of whose involutions fix 10 points (counted once per ordered generating pair a<b): %d" % (len(inv10), klein))
    print("FACT elementary abelian 2^3 with all seven involutions fixing 10 points: %s" % ("NONE" if found == 0 else "%d found" % found))


if __name__ == "__main__":
    main()
