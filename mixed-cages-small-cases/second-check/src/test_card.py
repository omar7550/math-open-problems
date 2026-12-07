#!/usr/bin/env python3
"""exhaustive test of the cardinality encoding of mc_encoder.py: for every
assignment of m inputs, the clauses of exactly(lits,k) are satisfiable in the
auxiliary variables iff exactly k inputs are true.  After substituting the inputs
all clauses are Horn in the auxiliaries, so forward chaining decides it."""
import io, itertools, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mc_encoder import Formula

def sat_horn(clauses, m, x):
    T = set()
    changed = True
    while changed:
        changed = False
        for cl in clauses:
            pos = None
            fire = True
            satisfied = False
            for l in cl:
                v = abs(l)
                if v <= m:
                    if (l > 0) == x[v - 1]:
                        satisfied = True
                        break
                elif l > 0:
                    assert pos is None, "not Horn"
                    pos = v
                    if v in T:
                        satisfied = True
                        break
                elif v not in T:
                    fire = False
            if satisfied or not fire:
                continue
            if pos is None:
                return False
            T.add(pos)
            changed = True
    return True

bad = 0
tests = 0
for m in range(1, 9):
    for k in range(0, m + 1):
        F = Formula.__new__(Formula)
        F.nv, F.nc, F.buf, F.out = m, 0, [], io.StringIO()
        F.exactly(list(range(1, m + 1)), k)
        clauses = [[int(t) for t in line.split()[:-1]] for line in F.buf]
        for x in itertools.product([False, True], repeat=m):
            tests += 1
            if sat_horn(clauses, m, x) != (sum(x) == k):
                bad += 1
print("cardinality encoding: %d assignments tested, %d mismatches" % (tests, bad))
