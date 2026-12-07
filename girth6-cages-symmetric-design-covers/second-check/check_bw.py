#!/usr/bin/env python3
"""Separately written checker for the two explicit balanced weighing matrices.
usage: check_bw.py REPO_DIR"""
import json, sys, os
root = sys.argv[1]

def check(name, rows, signs, v, k, lam):
    D = [[int(ch) for ch in r] for r in rows]
    assert len(D) == v and all(len(r) == v for r in D)
    ok_design = all(sum(r) == k for r in D) and all(sum(D[i][c] for i in range(v)) == k for c in range(v))
    ok_design &= all(sum(D[i][c] & D[j][c] for c in range(v)) == lam for i in range(v) for j in range(i + 1, v))
    ok_design &= all(sum(D[i][c] & D[i][e] for i in range(v)) == lam for c in range(v) for e in range(c + 1, v))
    M = [[0] * v for _ in range(v)]
    nsig = 0
    for key, val in signs.items():
        i, c = map(int, key.split(","))
        assert D[i][c] == 1, "sign on a non-incidence"
        assert val in (0, 1)
        M[i][c] = -1 if val else 1
        nsig += 1
    full = nsig == v * k and all((M[i][c] != 0) == (D[i][c] == 1) for i in range(v) for c in range(v))
    rr = all(sum(M[i][c] * M[j][c] for c in range(v)) == (k if i == j else 0) for i in range(v) for j in range(v))
    cc = all(sum(M[i][c] * M[i][e] for i in range(v)) == (k if c == e else 0) for c in range(v) for e in range(v))
    neg = sum(1 for i in range(v) for c in range(v) if M[i][c] == -1)
    sym = all(M[i][c] == M[c][i] for i in range(v) for c in range(v))
    skew = all(M[i][c] == -M[c][i] for i in range(v) for c in range(v))
    print("%-10s (%d,%d,%d)  support is a symmetric design: %s  signs on every incidence: %s  M M^T = kI: %s  M^T M = kI: %s  (-1 entries: %d, symmetric: %s, skew: %s)"
          % (name, v, k, lam, ok_design, full, rr, cc, neg, sym, skew))
    return ok_design and full and rr and cc

res = []
# PG(3,3) -> (40,13,4)
d40 = {}
for line in open(os.path.join(root, "data", "d40.jsonl")):
    r = json.loads(line); d40[r["name"]] = r
cms_sign = None
for line in open(os.path.join(root, "out", "cms_d40.jsonl")):
    r = json.loads(line)
    if r.get("verdict") == "SAT" and r.get("mode") == "bal:Z2":
        cms_sign = r["signing"]
        res.append(check(r["design"], d40[r["design"]]["rows"], cms_sign, 40, 13, 4))
# Cross-check self-contained copy in data/d40_signed0.jsonl
r40 = json.loads(open(os.path.join(root, "data", "d40_signed0.jsonl")).readline())
assert r40["rows"] == d40["PG33"]["rows"] and r40["z2"] == cms_sign, "data/d40_signed0.jsonl mismatch"
# PG(4,2) complement -> (31,16,8)
r31 = json.loads(open(os.path.join(root, "data", "d31_signed0.jsonl")).readline())
res.append(check(r31["name"], r31["rows"], r31["z2"], 31, 16, 8))

ok = len(res) == 2 and all(res)
print("ALL OK" if ok else "FAILURE")
sys.exit(0 if ok else 1)
