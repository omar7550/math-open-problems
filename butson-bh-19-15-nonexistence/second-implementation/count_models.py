#!/usr/bin/env python3
"""Count the models of the rows 1..4 sub-problem CNF, projected on the 180 cell variables, with blocking
clauses, and check every model against the multiset conditions and the relations.
usage: count_models.py CNF RELATIONS.json SOLVER TMPFILE"""
import sys, json, subprocess, os
cnf, rel, solver, tmp = sys.argv[1:5]
W4 = json.load(open(rel))['W_rows1to4']
lines = open(cnf).read().split('\n'); nv = int(lines[0].split()[2]); body = [l for l in lines[1:] if l]
T = [0, 1, 1, 2, 2, 3, 3, 4, 4]
seen = set()
while True:
    with open(tmp, 'w') as f: f.write(f"p cnf {nv} {len(body)}\n" + '\n'.join(body) + '\n')
    r = subprocess.run([solver, '-q', tmp], capture_output=True, text=True)
    if r.returncode == 20: break
    assert r.returncode == 10, r.returncode
    true = set()
    for line in r.stdout.split('\n'):
        if line.startswith('v '): true |= {int(t) for t in line.split()[1:] if int(t) > 0}
    b = []
    for cell in range(36):
        vals = [v for v in range(5) if 1 + cell * 5 + v in true]; assert len(vals) == 1; b.append(vals[0])
    rows = [b[t * 9:(t + 1) * 9] for t in range(4)]
    assert all(sorted(x) == T for x in rows)
    assert all(sorted((x - y) % 5 for x, y in zip(rows[i], rows[j])) == T for i in range(4) for j in range(i + 1, 4))
    assert all(sum(w * x for w, x in zip(wr, b)) % 5 == 0 for wr in W4)
    assert tuple(b) not in seen; seen.add(tuple(b))
    body.append(' '.join(str(-(1 + cell * 5 + b[cell])) for cell in range(36)) + ' 0')
print("models of the rows 1..4 sub-problem, projected on the cell variables:", len(seen), "- every model satisfies the multiset conditions and the relations")
os.remove(tmp)
