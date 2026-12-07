#!/usr/bin/env python3
"""Independent exact verifier for a packing of Hoffman-Singleton copies in K_50.

Input file: first line k, then k lines each with 350 integers (175 edges u v).
Lines starting with '#' are ignored.  Safe under python3 -O (no bare assert).
Checks, for each copy: 175 distinct edges on {0..49}, simple, 7-regular,
no C3, no C4 (via lambda=0, mu=1 common-neighbour counts AND a direct cycle
count), and an explicit isomorphism from the Robertson Hoffman-Singleton graph.
Then checks pairwise edge-disjointness and the size of the union.
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hs_common as hc


def fail(msg):
    print("VERIFY FAIL:", msg)
    sys.exit(1)


def count_c3_c4(adj):
    n = len(adj)
    c3 = 0
    for u in range(n):
        for v in adj[u]:
            if v > u:
                for w in adj[v]:
                    if w > v and w in adj[u]:
                        c3 += 1
    # 4-cycles: sum over unordered pairs {u,w} of C(common,2), each cycle counted twice
    c4x2 = 0
    for u in range(n):
        for w in range(u + 1, n):
            c = len(adj[u] & adj[w])
            c4x2 += c * (c - 1) // 2
    if c4x2 % 2:
        fail("odd 4-cycle double count")
    return c3, c4x2 // 2


def main():
    fn = sys.argv[1]
    lines = [l for l in open(fn).read().splitlines() if l.strip() and not l.startswith("#")]
    k = int(lines[0])
    if len(lines) < 1 + k:
        fail("not enough copies in file")
    base = hc.robertson()
    if not hc.is_srg_50_7_0_1(base):
        fail("reference Robertson graph is not srg(50,7,0,1)")
    copies = []
    for c in range(k):
        nums = list(map(int, lines[1 + c].split()))
        if len(nums) != 350:
            fail("copy %d: expected 350 integers, got %d" % (c, len(nums)))
        es = set()
        adj = [set() for _ in range(50)]
        for i in range(175):
            u, v = nums[2 * i], nums[2 * i + 1]
            if not (0 <= u < 50 and 0 <= v < 50) or u == v:
                fail("copy %d: bad edge %d %d" % (c, u, v))
            e = (min(u, v), max(u, v))
            if e in es:
                fail("copy %d: repeated edge %s" % (c, e))
            es.add(e)
            adj[u].add(v)
            adj[v].add(u)
        if len(es) != 175:
            fail("copy %d: %d edges" % (c, len(es)))
        for v in range(50):
            if len(adj[v]) != 7:
                fail("copy %d: vertex %d has degree %d" % (c, v, len(adj[v])))
        c3, c4 = count_c3_c4(adj)
        if c3 != 0 or c4 != 0:
            fail("copy %d: C3=%d C4=%d" % (c, c3, c4))
        if not hc.is_srg_50_7_0_1(adj):
            fail("copy %d: not srg(50,7,0,1)" % c)
        iso = hc.find_isomorphism(base, adj)
        if iso is None:
            fail("copy %d: no isomorphism from Robertson HoSi found" % c)
        if sorted(iso) != list(range(50)):
            fail("copy %d: isomorphism is not a bijection" % c)
        img = set()
        for u in range(50):
            for v in base[u]:
                if u < v:
                    a, b = iso[u], iso[v]
                    img.add((min(a, b), max(a, b)))
        if img != es:
            fail("copy %d: isomorphism image does not equal the edge set" % c)
        copies.append(es)
        print("copy %d: 175 edges, 7-regular, C3=0, C4=0, srg(50,7,0,1), explicit isomorphism OK" % c)
    union = set()
    for i in range(k):
        for j in range(i + 1, k):
            inter = copies[i] & copies[j]
            if inter:
                fail("copies %d and %d share %d edges" % (i, j, len(inter)))
        union |= copies[i]
    if len(union) != 175 * k:
        fail("union has %d edges, expected %d" % (len(union), 175 * k))
    print("VERIFY OK: %d pairwise edge-disjoint Hoffman-Singleton copies in K_50, union = %d edges (K_50 has 1225)" % (k, len(union)))
    if k == 7 and len(union) == 1225:
        print("FULL DECOMPOSITION OF K_50")


if __name__ == "__main__":
    main()
