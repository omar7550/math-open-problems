#!/usr/bin/env python3
"""Helper script checking the properties of zeta used in step 2 of Theorem A.

Verifies that zeta (zeta_z7.perm, written by src/packings/hs_common.py) is an automorphism
of H0 (hosi_z7.edges) that normalises <alpha>, alpha:(r,x)->(r,x+1), with multiplier a
primitive root mod 7.  Run from a working directory containing out/hosi_z7.edges and
out/zeta_z7.perm (or pass the directory as argv[1], defaulting to "out").
"""
import os
import sys

outdir = sys.argv[1] if len(sys.argv) > 1 else "out"
E = [tuple(map(int, l.split())) for l in open(os.path.join(outdir, "hosi_z7.edges")) if l.strip()]
S = set(frozenset(e) for e in E)
z = list(map(int, open(os.path.join(outdir, "zeta_z7.perm")).read().split()))
alpha = [7 * (v // 7) + (v % 7 + 1) % 7 if v < 49 else 49 for v in range(50)]
print("zeta is a permutation of 0..49:", sorted(z) == list(range(50)))
print("zeta maps H0 onto H0:", all(frozenset((z[u], z[v])) in S for u, v in E))
inv = [0] * 50
for i, j in enumerate(z):
    inv[j] = i
conj = [z[alpha[inv[v]]] for v in range(50)]          # zeta alpha zeta^-1
pw = alpha[:]
for m in range(1, 7):
    if conj == pw:
        print("zeta alpha zeta^-1 = alpha^%d" % m)
    pw = [alpha[x] for x in pw]
print("rows of zeta:", [z[7 * r] // 7 for r in range(7)], " zeta(inf) =", z[49])
mult = set()
for r in range(7):
    for x in range(7):
        a, b = z[7 * r + x], z[7 * r + (x + 1) % 7]
        mult.add(((b % 7) - (a % 7)) % 7)
print("multiplier(s) of zeta on every row:", sorted(mult))
