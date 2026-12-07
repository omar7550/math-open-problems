#!/usr/bin/env python3
"""check_ub_sources.py BUNDLE -- recompute, for every ledger row, the best upper bound that the
literature tables of arXiv:2610.14110v1 (Tables 1, 2) give, and the bound of
Jajcayova-Jajcay-Kiss-Porupsanszki, Ann. Comb. (2025), Section 2 / Corollary 2.2
(n(r,z;g) <= g*m for any (r,g)-graph of order m >= z), which those tables do not list."""
import json, sys
bundle = sys.argv[1]
L = json.load(open(bundle + "/out/summary_ledger.json"))["entries"]
CAGE = {(3,5):10,(3,6):14,(3,7):24,(3,8):30,(3,9):58,(3,10):70,(4,5):19,(4,6):26,(4,7):67,(4,8):80,
        (5,5):30,(5,6):42,(6,5):40,(6,6):62,(7,5):50,(7,6):90}
def cage(r, g):
    if r == 2: return g
    if g == 3: return r + 1
    if g == 4: return 2 * r
    return CAGE.get((r, g))
def isprime(p): return p > 1 and all(p % d for d in range(2, int(p**0.5) + 1))
def ispp(q):
    for p in range(2, q + 1):
        if isprime(p):
            x = p
            while x < q: x *= p
            if x == q: return True
    return False
SPECIFIC = {(3,1,5):24,(4,1,5):34,(5,1,5):50,(4,1,6):48,(5,1,6):72,(3,1,7):60,(3,1,8):76,(2,2,5):19,(2,2,6):27,(3,1,6):30,(3,10,5):50}
def table_bounds(r, z, g):
    c = {}
    if g == 3: c["dp4"] = r + 2*z + 1
    if g == 4: c["jj1/T2.2"] = 2*r + 4*z
    if r == 1: c["dp2/dp3"] = z*(g-1)+2 if z % 2 == 0 else (z+1)*(g-1)
    if r == 1 and z >= 2: c["jj2/jj3"] = z*g if z % 2 == 0 else (z+1)*g
    if r >= 2 and cage(r, g) and 1 <= z <= cage(r, g): c["adg3"] = g * cage(r, g)
    if g == 5 and z != 2:
        ps = [p for p in range(4*z+1, 5*z+1) if isprime(p)]
        if ps and 1 <= r <= ps[0]: c["adg2 p=%d" % ps[0]] = 2 * ps[0] * r
    if r == 2:
        if z <= g: c["e3"] = g*g
        if g % 2 == 0 and z <= g//2: c["e4"] = g*g - g
        if z == 2: c["e5"] = ((g+1)//2) * ((3*g)//2)
    if g == 6:
        q = r - 1 + 2*z
        if ispp(q) and q >= 2*z + 4: c["jj4 q=%d" % q] = 2*(q*q+q+1)
        if ispp(r) and z == r // 4 and z >= 1: c["am2"] = 4*r*r - 4
    if g == 8:
        q = r - 1 + 2*z
        if ispp(q) and q >= 2*z + 6: c["jj5"] = 2*(q**3+q*q+q+1)
    if g == 5 and ispp(r):
        if r > 7 and 1 <= z <= (r-2)//4: c["jjkp1"] = 2*r*r - 2
        if z >= 1 and 2 <= r - 4*z <= 6: c["am1"] = 2*r*r - 2
    if (r, z, g) in SPECIFIC: c["specific"] = SPECIFIC[(r, z, g)]
    return c
def jjkp_general(r, z, g):
    """g*m, m = least order >= z of an r-regular graph of girth EXACTLY g (literal reading),
    and the same with girth >= g allowed (the construction works unchanged); r = 2 and
    (r, g) = (3, 4), (4, 4) only, where the orders are easy."""
    if r == 2:
        exact = g if z <= g else max(z, 2*g)
        atleast = max(z, g)
        return g * exact, g * atleast
    if (r, g) == (3, 4):
        m = max(6, z + (z % 2)); return 4*m, 4*m
    if (r, g) == (4, 4):
        m = 8 if z <= 8 else max(10, z); return 4*m, 4*m     # no 4-regular triangle-free graph on 9 vertices
    return None, None
bad, better = [], []
for e in L:
    r, z, g = e["r"], e["z"], e["g"]
    c = table_bounds(r, z, g)
    best = min(c.values()) if c else None
    if best != e["paper_ub"]:
        bad.append(((r, z, g), "ledger %s (%s)" % (e["paper_ub"], e["paper_ub_src"]), "recomputed %s" % best, c))
    lit, ext = jjkp_general(r, z, g)
    if lit is not None and (lit < e["paper_ub"] or ext < e["paper_ub"]):
        better.append(((r, z, g), "ledger prior UB %d" % e["paper_ub"], "JJKP25 literal %d" % lit, "same construction, girth >= g base graph %d" % ext,
                       "bundle final UB %s" % e["final_ub"], e["outcome"]))
print("rows whose paper_ub differs from the recomputed best bound of Tables 1-2:", len(bad))
for b in bad: print("  ", b)
print("rows where the published lexicographic-product bound (JJKP25, Section 2 / Cor. 2.2) is below the ledger's prior UB:", len(better))
for b in better: print("  ", b)
