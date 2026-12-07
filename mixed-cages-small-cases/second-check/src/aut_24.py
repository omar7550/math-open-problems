#!/usr/bin/env python3
"""aut_24.py CERTS_DIR -- automorphism group orders and vertex-orbit counts of the 24
graphs, computed with the audit's own individualisation-refinement search (the
number of leaves of the search tree that give the canonical matrix is |Aut|; two
vertices are in one orbit iff they occupy the same position in two such leaves)."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mc_graph as mg

def aut_info(G):
    R = mg.relation(G)
    n = len(R)
    best = [None]
    leaves = []
    def rec(col):
        col = mg._refine(R, col)
        cells = {}
        for v, c in enumerate(col):
            cells.setdefault(c, []).append(v)
        target = None
        for c in sorted(cells):
            if len(cells[c]) > 1 and (target is None or len(cells[c]) < len(cells[target])):
                target = c
        if target is None:
            pos = [0] * n
            for v, c in enumerate(col):
                pos[c] = v
            s = "".join(str(R[pos[i]][pos[j]]) for i in range(n) for j in range(n))
            if best[0] is None or s < best[0]:
                best[0] = s
                del leaves[:]
            if s == best[0]:
                leaves.append(tuple(pos))
            return
        for v in cells[target]:
            rec([2 * c + (1 if (c == target and w != v) else 0) for w, c in enumerate(col)])
    rec([0] * n)
    # orbits: union positions across canonical leaves
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    base = leaves[0]
    for lf in leaves[1:]:
        for a, b in zip(base, lf):
            parent[find(a)] = find(b)
    return len(leaves), len(set(find(x) for x in range(n)))

C = sys.argv[1]
t = time.time()
d = json.load(open(os.path.join(C, "mixed_2_3_5_n24_found24.json")))
orders = []
for i, G in enumerate(d["graphs"]):
    a, o = aut_info(G)
    orders.append(a)
    print("graph %2d: |Aut| = %5d, vertex orbits = %d  [%.0fs]" % (i, a, o, time.time() - t), flush=True)
print("orders of the first 23:", sorted(set(orders[:23])))
print("order of the 24th:", orders[23])
for name in ("mixed_2_3_5_n24_circulant.json", "mixed_2_3_5_n24_witness1.json", "mixed_2_3_5_n24_witness2.json"):
    G = json.load(open(os.path.join(C, name)))
    a, o = aut_info(G)
    print("%s: |Aut| = %d, vertex orbits = %d" % (name, a, o), flush=True)
