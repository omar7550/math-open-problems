#!/usr/bin/env python3
"""Classify the 'EXT total=..' lines written by `z7fam extend` (chain prefix + extra copies).
Each line gives beta and the extra normaliser elements; the packing is
  H0, beta H0, .., beta^minL H0  +  extra copies.
Rebuilds every packing as explicit edge sets, re-checks pairwise disjointness exactly, and groups
the packings by invariants of the 7-regular leftover graph.
usage: classify_ext.py hosi_z7.edges minL log [log ...]
"""
import sys
import re
from collections import Counter


def perm_of(m, s, t):
    p = [0] * 50
    for r in range(7):
        for x in range(7):
            p[7 * r + x] = 7 * int(s[r]) + (int(m) * x + int(t[r])) % 7
    p[49] = 49
    return p


def main():
    fe, minL = sys.argv[1], int(sys.argv[2])
    H0 = [tuple(map(int, l.split())) for l in open(fe)]
    H0 = [(min(u, v), max(u, v)) for (u, v) in H0]
    pat = re.compile(r"m=(\d) s=(\d{7}) t=(\d{7})")
    inv = Counter()
    ex = {}
    distinct = set()
    bad = 0
    nlines = 0
    for fn in sys.argv[3:]:
        for line in open(fn):
            if not line.startswith("EXT total="):
                continue
            nlines += 1
            total = int(line.split()[1].split("=")[1])
            els = pat.findall(line)
            beta = perm_of(*els[0])
            copies = []
            cur = list(H0)
            for _ in range(minL + 1):
                copies.append(frozenset((min(u, v), max(u, v)) for (u, v) in cur))
                cur = [(beta[u], beta[v]) for (u, v) in cur]
            for e in els[1:]:
                p = perm_of(*e)
                copies.append(frozenset((min(p[u], p[v]), max(p[u], p[v])) for (u, v) in H0))
            used = set()
            ok = len(copies) == total
            for c in copies:
                if len(c) != 175 or (used & c):
                    ok = False
                used |= c
            if not ok or len(used) != 175 * total:
                bad += 1
                continue
            distinct.add(frozenset(copies))
            adj = [set() for _ in range(50)]
            for u in range(50):
                for v in range(u + 1, 50):
                    if (u, v) not in used:
                        adj[u].add(v)
                        adj[v].add(u)
            c3 = sum(1 for u in range(50) for v in adj[u] if v > u for w in adj[v] if w > v and w in adj[u])
            c4 = sum(len(adj[u] & adj[w]) * (len(adj[u] & adj[w]) - 1) // 2 for u in range(50) for w in range(u + 1, 50)) // 2
            comp = [-1] * 50
            nc = 0
            for i in range(50):
                if comp[i] < 0:
                    st = [i]
                    comp[i] = nc
                    while st:
                        a = st.pop()
                        for b in adj[a]:
                            if comp[b] < 0:
                                comp[b] = nc
                                st.append(b)
                    nc += 1
            key = (total, c3, c4, tuple(sorted([comp.count(c) for c in range(nc)], reverse=True)))
            inv[key] += 1
            ex.setdefault(key, line.strip())
    print("EXT lines: %d, rebuilt and exactly re-verified as packings: %d, failed: %d" % (nlines, nlines - bad, bad))
    print("distinct packings (as sets of copies, all containing H0): %d" % len(distinct))
    for key, c in sorted(inv.items()):
        print("  total=%d leftover C3=%d C4=%d components %s : %d lines | e.g. %s" % (key[0], key[1], key[2], key[3], c, ex[key]))


if __name__ == "__main__":
    main()
