#!/usr/bin/env python3
"""families.py -- computer test of the families of Section 4 of RESEARCH_REPORT.md,
with a girth routine written for this audit (no code of the bundle is used).

girth: for every start s, breadth-first search over states (vertex, previous vertex)
of walks that never backtrack; the first return to s gives the shortest closed
non-backtracking walk from s.  Such a walk contains a cycle no longer than itself and
every cycle is such a walk, so the minimum over s is the girth."""
import itertools, json, sys
from math import gcd


def circulant(n, SU, SD):
    """mixed Cayley graph on Z_n: edges x - x+s (s in SU, SU = -SU), arcs x -> x+s (s in SD).
    Returns (ok, message, step, back) ; step[x] = out-steps (edges and arcs)."""
    SU = sorted({s % n for s in SU})
    SD = sorted({s % n for s in SD})
    if 0 in SU or 0 in SD:
        return None, "zero generator"
    if any((-s) % n not in SU for s in SU):
        return None, "SU not symmetric"
    if set(SU) & set(SD) or set(SU) & {(-s) % n for s in SD}:
        return None, "edge and arc on one pair"
    if set(SD) & {(-s) % n for s in SD}:
        return None, "antiparallel arcs"
    return (SU, SD), "ok"


def girth_cayley(n, SU, SD, limit=10**9):
    """exact girth of the mixed circulant (vertex transitive: start 0 suffices)."""
    # state = (vertex, last step s, kind) ; backtracking only possible on an edge: s then -s
    frontier = {(s % n, s % n, 'e') for s in SU} | {(s % n, s % n, 'a') for s in SD}
    seen = set(frontier)
    L = 1
    while frontier and L < limit:
        nxt = set()
        L += 1
        for (v, s, kind) in frontier:
            for t in SU:
                if kind == 'e' and (s + t) % n == 0:
                    continue
                w = (v + t) % n
                if w == 0:
                    return L
                st = (w, t, 'e')
                if st not in seen:
                    seen.add(st); nxt.add(st)
            for t in SD:
                w = (v + t) % n
                if w == 0:
                    return L
                st = (w, t, 'a')
                if st not in seen:
                    seen.add(st); nxt.add(st)
        frontier = nxt
    return None


def test(name, n, SU, SD, r, z, g):
    gens, msg = circulant(n, SU, SD)
    if gens is None:
        return (name, n, r, z, g, "INVALID: " + msg)
    SUs, SDs = gens
    if len(SUs) != r or len(SDs) != z:
        return (name, n, r, z, g, "DEGREE: |SU|=%d |SD|=%d" % (len(SUs), len(SDs)))
    gi = girth_cayley(n, SUs, SDs)
    return (name, n, r, z, g, "ok" if gi == g else "GIRTH %s" % gi)


out = {"fail": [], "counts": {}}

# ---- Theorem 4.1: Z_n, n = 3m^2+3m+1, SU = {+-1}, SD = {3m+1, 3m+2}; claim (2,2,2m+1)
res = [test("T4.1 m=%d" % m, 3*m*m+3*m+1, [1, -1], [3*m+1, 3*m+2], 2, 2, 2*m+1) for m in range(1, 41)]
out["counts"]["T4.1 m=1..40"] = sum(x[-1] == "ok" for x in res), len(res)
out["fail"] += [x for x in res if x[-1] != "ok"]

# ---- "Generalization to arbitrary z" below Theorem 4.1 (stated without proof):
#      n = (z+1)m^2+(z+1)m+1, SD = {(z+1)m+1, ..., (z+1)m+z}; claim (2,z,2m+1)
res = []
for zz in range(2, 9):
    for m in range(1, 13):
        n = (zz+1)*m*m + (zz+1)*m + 1
        res.append(test("T4.1gen z=%d m=%d" % (zz, m), n, [1, -1], [(zz+1)*m + i for i in range(1, zz+1)], 2, zz, 2*m+1))
out["counts"]["T4.1 generalization z=2..8, m=1..12"] = sum(x[-1] == "ok" for x in res), len(res)
out["T4.1gen_fail"] = [x for x in res if x[-1] != "ok"]

# ---- Theorem 4.2: g >= 4, z >= 1, h' = max(2*ceil(g/2), 2z), n = (g-1)h',
#      SU = {+-(g-1)}, SD = {1 + 2(g-1)j : 0 <= j < z}; claim (2,z,g)
res = []
for g in range(4, 16):
    for zz in range(1, 13):
        hp = max(2*((g+1)//2), 2*zz)
        n = (g-1)*hp
        res.append(test("T4.2 g=%d z=%d" % (g, zz), n, [g-1, -(g-1)], [1 + 2*(g-1)*j for j in range(zz)], 2, zz, g))
out["counts"]["T4.2 g=4..15, z=1..12"] = sum(x[-1] == "ok" for x in res), len(res)
out["fail"] += [x for x in res if x[-1] != "ok"]
# is the hypothesis h' >= 2*ceil(g/2) needed?  smaller even h' for odd g
res = []
for g in range(5, 14, 2):
    for zz in range(1, (g+1)//2 + 1):
        for hp in range(max(4, 2*zz), g+1, 2):
            res.append(test("T4.2small g=%d z=%d h'=%d" % (g, zz, hp), (g-1)*hp, [g-1, -(g-1)], [1 + 2*(g-1)*j for j in range(zz)], 2, zz, g))
out["T4.2_smaller_h_results"] = [x for x in res if x[-1] == "ok"]

# ---- Theorem 4.3: n = 4h, SU a symmetric subset of {4t} with Cay(Z_h, SU/4) triangle free,
#      SD = {4j+1 : 0 <= j < h}; claim (r, h, 4)
def triangle_free(h, T):
    T = set(T)
    return not any((a + b + c) % h == 0 for a in T for b in T for c in T)
res = []
n_sets = 0
for h in range(4, 15):
    half = [t for t in range(1, h) if t <= (h - t) % h or 2*t % h == 0]
    reps = sorted({min(t, h - t) for t in range(1, h)})
    for k in range(1, len(reps) + 1):
        for comb in itertools.combinations(reps, k):
            T = set()
            for t in comb:
                T.add(t); T.add(h - t)
            if not triangle_free(h, T):
                continue
            n_sets += 1
            res.append(test("T4.3 h=%d T=%s" % (h, sorted(T)), 4*h, [4*t for t in T], [4*j+1 for j in range(h)], len(T), h, 4))
out["counts"]["T4.3 h=4..14, all triangle-free symmetric T, full SD"] = sum(x[-1] == "ok" for x in res), len(res)
out["fail"] += [x for x in res if x[-1] != "ok"]
# which r are reachable for each h (the report says 'any r <= h/2' for even h)
reach = {}
for x in res:
    h = x[1] // 4
    reach.setdefault(h, set()).add(x[2])
out["T4.3 reachable r by h"] = {h: sorted(v) for h, v in reach.items()}
# the report lists (3,9,4) <= 36 as a consequence 'setting h = z': needs r = 3 on h = 9
out["T4.3 r=3 possible with h=9"] = 3 in reach.get(9, set())

# ---- the lexicographic product C_g[C_m] (Exoo Thm 5 with a longer cycle): Z_{gm}, SU = {+-g}, SD = {gj+1}
res = []
for g in range(4, 10):
    for m in range(g, 2*g + 3):
        res.append(test("lex g=%d m=%d" % (g, m), g*m, [g, -g], [g*j + 1 for j in range(m)], 2, m, g))
out["counts"]["lexicographic product C_g[C_m], g=4..9, m=g..2g+2: (2,m,g) on g*m"] = sum(x[-1] == "ok" for x in res), len(res)
out["fail"] += [x for x in res if x[-1] != "ok"]

print(json.dumps(out, indent=1, default=str))
