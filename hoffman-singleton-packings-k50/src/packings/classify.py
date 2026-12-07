#!/usr/bin/env python3
"""Classify all cyclic chains found by `z7fam cyclic` (lines 'CHAIN L=.. beta: m=. s=....... t=.......').
For each beta with L>=5 build the 6 copies beta^k(H0), check pairwise disjointness exactly,
and compute invariants of the 7-regular leftover graph.  usage: classify.py hosi_z7.edges z7_cyclic.log
"""
import sys
import re
from collections import Counter


def main():
    fe, flog = sys.argv[1], sys.argv[2]
    H0 = [tuple(map(int, l.split())) for l in open(fe)]
    inv = Counter()
    examples = {}
    n = 0
    for line in open(flog):
        mo = re.match(r"CHAIN L=(\d) .*beta: m=(\d) s=(\d{7}) t=(\d{7})", line)
        if not mo or int(mo.group(1)) < 5:
            continue
        m = int(mo.group(2))
        s = [int(c) for c in mo.group(3)]
        t = [int(c) for c in mo.group(4)]
        beta = [0] * 50
        for r in range(7):
            for x in range(7):
                beta[7 * r + x] = 7 * s[r] + (m * x + t[r]) % 7
        beta[49] = 49
        used = set()
        cur = list(H0)
        ok = True
        for k in range(6):
            for (u, v) in cur:
                e = (min(u, v), max(u, v))
                if e in used:
                    ok = False
                used.add(e)
            cur = [(beta[u], beta[v]) for (u, v) in cur]
        if not ok or len(used) != 1050:
            print("NOT A PACKING:", line.strip())
            continue
        adj = [set() for _ in range(50)]
        for u in range(50):
            for v in range(u + 1, 50):
                if (u, v) not in used:
                    adj[u].add(v)
                    adj[v].add(u)
        c3 = sum(1 for u in range(50) for v in adj[u] if v > u for w in adj[v] if w > v and w in adj[u])
        c4 = sum(len(adj[u] & adj[w]) * (len(adj[u] & adj[w]) - 1) // 2 for u in range(50) for w in range(u + 1, 50)) // 2
        seen = [False] * 50
        cyc = []
        for i in range(50):
            if not seen[i]:
                L = 0
                j = i
                while not seen[j]:
                    seen[j] = True
                    j = beta[j]
                    L += 1
                cyc.append(L)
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
        key = (tuple(sorted(cyc, reverse=True)), c3, c4, tuple(sorted([comp.count(c) for c in range(nc)], reverse=True)))
        inv[key] += 1
        examples.setdefault(key, line.strip())
        n += 1
    print("verified 6-packings from cyclic chains:", n)
    for key, c in sorted(inv.items()):
        print("  beta cycle type %s | leftover C3=%d C4=%d components %s | count %d | e.g. %s" % (key[0], key[1], key[2], key[3], c, examples[key]))


if __name__ == "__main__":
    main()
