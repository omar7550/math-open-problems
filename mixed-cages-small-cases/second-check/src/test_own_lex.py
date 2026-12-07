#!/usr/bin/env python3
"""test of the audit encoder's lex-leader clauses: for vertex involutions pi on
n = 3 (all assignments) and n = 4 (random sample), the clauses written by
Formula.lex_leq_involution are satisfiable in the auxiliary variables iff
V <=_lex V o pi, V being the primary variables in the order of Formula.var_order."""
import io, itertools, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mc_encoder import Formula

def sat_horn(clauses, primary, val):
    T = set(); changed = True
    while changed:
        changed = False
        for cl in clauses:
            pos, fire, sat = None, True, False
            for l in cl:
                v = abs(l)
                if v <= primary:
                    if (l > 0) == val[v]:
                        sat = True; break
                elif l > 0:
                    assert pos is None
                    pos = v
                    if v in T:
                        sat = True; break
                elif v not in T:
                    fire = False
            if sat or not fire:
                continue
            if pos is None:
                return False
            T.add(pos); changed = True
    return True

def run(n, m, assignments):
    out = io.StringIO()
    F = Formula(n, 0, 0, 3, out)
    F.lex_leq_involution(m); F.flush()
    clauses = [[int(t) for t in line.split()[:-1]] for line in out.getvalue().splitlines()]
    pi = lambda x: m.get(x, x)
    order = F.var_order()
    bad = 0
    for val in assignments(F.n_primary):
        V = [val[F.var_of(t)] for t in order]
        W = [val[F.var_of((t[0], pi(t[1]), pi(t[2])))] for t in order]
        if sat_horn(clauses, F.n_primary, val) != (V <= W):
            bad += 1
    return bad

def all_assign(k):
    for bits in itertools.product([False, True], repeat=k):
        yield (None,) + bits
random.seed(7)
def rnd_assign(k, cnt=20000):
    def gen(kk):
        for _ in range(cnt):
            yield (None,) + tuple(random.random() < 0.5 for _ in range(kk))
    return gen
tot = 0
for m in ({0: 1, 1: 0}, {1: 2, 2: 1}, {0: 2, 2: 0}):
    b = run(3, m, all_assign); tot += b
    print("n=3 involution %s: 512 assignments, %d mismatches" % (m, b))
for m in ({2: 3, 3: 2}, {0: 1, 1: 0, 2: 3, 3: 2}, {0: 3, 3: 0}):
    b = run(4, m, rnd_assign(18)); tot += b
    print("n=4 involution %s: 20000 random assignments, %d mismatches" % (m, b))
print("total mismatches:", tot)
