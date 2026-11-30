#!/usr/bin/env python3
"""Decode a SAT model for my_cnf.py and check S^2 = kI + lS in exact integers.
Usage: check_model.py CNF.edges MODELFILE L"""
import sys

edges = [tuple(map(int, line.split())) for line in open(sys.argv[1])]
toks = open(sys.argv[2]).read().split()
lits = [int(t) for t in toks if t.lstrip("-").isdigit()]
model = {abs(l): l > 0 for l in lits if l != 0}
L = int(sys.argv[3])
verts = sorted({(a, b) for (a, b, c, d) in edges} | {(c, d) for (a, b, c, d) in edges})
idx = {v: i for i, v in enumerate(verts)}
n = len(verts)
S = [[0] * n for _ in range(n)]
for i, (a, b, c, d) in enumerate(edges):
    s = -1 if model[i + 1] else 1
    S[idx[(a, b)]][idx[(c, d)]] = S[idx[(c, d)]][idx[(a, b)]] = s
k = sum(abs(x) for x in S[0])
ok = True
for i in range(n):
    for j in range(n):
        s2 = sum(S[i][t] * S[t][j] for t in range(n))
        if s2 != (k if i == j else L * S[i][j]):
            ok = False
print("n", n, "k", k, "S symmetric", all(S[i][j] == S[j][i] for i in range(n) for j in range(n)),
      "S^2 == kI + LS:", ok)
# compare with the ordered-pairs signing: S_{ab,cd} = +1 iff a==c or b==d (a<b, c<d)
# up to switching: check whether D S D equals it for some diagonal D (propagate from vertex 0)
OP = [[0] * n for _ in range(n)]
for (a, b) in verts:
    for (c, d) in verts:
        if len({a, b} & {c, d}) == 1:
            OP[idx[(a, b)]][idx[(c, d)]] = 1 if (a == c or b == d) else -1
d = [0] * n
d[0] = 1
stack = [0]
while stack:
    u = stack.pop()
    for w in range(n):
        if S[u][w] and not d[w]:
            d[w] = d[u] * S[u][w] * OP[u][w]
            stack.append(w)
same = all(d[i] * S[i][j] * d[j] == OP[i][j] for i in range(n) for j in range(n))
print("switching-equivalent to the ordered-pairs signing:", same)
