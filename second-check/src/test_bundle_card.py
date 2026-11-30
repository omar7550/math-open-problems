#!/usr/bin/env python3
"""exhaustive test of the audited encoder's cardinality encodings (seq and tot)
and of its lex comparator.  usage: test_bundle_card.py BUNDLE_SRC_DIR"""
import itertools, sys
sys.path.insert(0, sys.argv[1])
import encoder as benc

def sat_horn(clauses, m, x):
    T = set()
    changed = True
    while changed:
        changed = False
        for cl in clauses:
            pos, fire, satisfied = None, True, False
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

for method in ("seq", "tot"):
    bad = tests = 0
    for m in range(1, 10):
        for k in range(0, m + 1):
            b = benc.CNFBuilder()
            b.num_vars = m
            b.add_exact_k(list(range(1, m + 1)), k, method=method)
            for x in itertools.product([False, True], repeat=m):
                tests += 1
                if sat_horn(b.clauses, m, x) != (sum(x) == k):
                    bad += 1
    print("audited exact-k (%s): %d assignments, %d mismatches" % (method, tests, bad))
bad = tests = 0
for m in range(1, 7):
    b = benc.CNFBuilder()
    b.num_vars = 2 * m
    a, c = list(range(1, m + 1)), list(range(m + 1, 2 * m + 1))
    b.add_lex_geq(a, c)
    for x in itertools.product([False, True], repeat=2 * m):
        tests += 1
        if sat_horn(b.clauses, 2 * m, x) != (tuple(x[:m]) >= tuple(x[m:])):
            bad += 1
print("audited lex_geq: %d assignments, %d mismatches" % (tests, bad))
