#!/usr/bin/env python3
"""Parity solution space and search-profile estimate for the complement of PG(4,2) (data/d31.jsonl), the (31,16,8)
design of D6: dimension of the solution space in the tree gauge and, for the greedy row order from root 0, the
estimated numbers of partial solutions and candidates per level.  Run from the repository root."""
import json, sys, math
sys.path.insert(0, "src")
from bw_sat import spanning_tree
d = json.loads(open("data/d31.jsonl").readline())
rows = d["rows"]; v = len(rows); lam = d["lam"]; r = lam // 2
D = [[int(ch) for ch in x] for x in rows]
idx = {}
for i in range(v):
    for c in range(v):
        if D[i][c]: idx[i, c] = len(idx)
def space(root):
    eqs = []
    for i in range(v):
        for j in range(i + 1, v):
            m = 0
            for c in range(v):
                if D[i][c] and D[j][c]: m ^= (1 << idx[i, c]) ^ (1 << idx[j, c])
            eqs.append([m, r % 2])
    for c in range(v):
        for c2 in range(c + 1, v):
            m = 0
            for i in range(v):
                if D[i][c] and D[i][c2]: m ^= (1 << idx[i, c]) ^ (1 << idx[i, c2])
            eqs.append([m, r % 2])
    for ic in spanning_tree(D, root): eqs.append([1 << idx[ic], 0])
    piv = {}
    for m, rr in eqs:
        while m:
            hb = m.bit_length() - 1
            if hb in piv: m ^= piv[hb][0]; rr ^= piv[hb][1]
            else: piv[hb] = [m, rr]; break
        else:
            if rr: raise SystemExit("inconsistent")
    for hb in sorted(piv):
        m, rr = piv[hb]
        for hb2 in piv:
            if hb2 > hb and (piv[hb2][0] >> hb) & 1: piv[hb2][0] ^= m; piv[hb2][1] ^= rr
    free = [x for x in range(len(idx)) if x not in piv]
    basis = []
    for fr in free:
        vec = 1 << fr
        for hb, (m, rr) in piv.items():
            if (m >> fr) & 1: vec |= 1 << hb
        basis.append(vec)
    return basis
def rank(vecs):
    piv = {}; rk = 0
    for m in vecs:
        while m:
            hb = m.bit_length() - 1
            if hb in piv: m ^= piv[hb]
            else: piv[hb] = m; rk += 1; break
    return rk
basis = space(0)
print("v", v, "cells", len(idx), "parity solution space dimension beyond the gauge:", len(basis))
rowmask = [sum(1 << idx[i, c] for c in range(v) if D[i][c]) for i in range(v)]
order = [0]; mask = rowmask[0]; dims = [0]
P = math.log2(math.comb(lam, r) / 2 ** (lam - 1))
while len(order) < v:
    best = None
    for i in range(v):
        if i in order: continue
        dd = rank([b & (mask | rowmask[i]) for b in basis])
        if best is None or dd < best[0]: best = (dd, i)
    order.append(best[1]); mask |= rowmask[best[1]]; dims.append(best[0])
surv = [dims[t] + P * (t * (t + 1) / 2) for t in range(v)]
gen = [dims[t] + P * (t * (t - 1) / 2) for t in range(v)]
print("order", order); print("dims", dims)
print("log2 survivors", [round(x, 1) for x in surv])
print("log2 candidates", [round(x, 1) for x in gen])
