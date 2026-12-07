#!/usr/bin/env python3
"""Adjacency matrices of the strongly regular graphs srg(45,12,3,3) (E. Spence's list of
all 78) as symmetric 2-(45,12,3) designs: A^2 = 9I + 3J.
usage: srg_to_designs.py SRG_FILE OUT_JSONL"""
import json
import re
import sys

rows, out = [], []
for line in open(sys.argv[1]):
    s = line.strip()
    if re.fullmatch(r"[01]{45}", s):
        rows.append(s)
        if len(rows) == 45:
            out.append(rows)
            rows = []
assert not rows
with open(sys.argv[2], "w") as f:
    for n, M in enumerate(out):
        A = [[int(c) for c in r] for r in M]
        assert all(A[i][j] == A[j][i] for i in range(45) for j in range(45)) and all(A[i][i] == 0 for i in range(45))
        assert all(sum(r) == 12 for r in A)
        assert all(sum(x * y for x, y in zip(A[i], A[j])) == 3 for i in range(45) for j in range(i + 1, 45))
        f.write(json.dumps({"id": "srg45_%02d" % (n + 1), "rows": M, "k": 12, "lam": 3}) + "\n")
print(len(out), "graphs written as 2-(45,12,3) designs")
