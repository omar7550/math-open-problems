#!/usr/bin/env python3
"""Write dreadnaut input for the double cover hat-Gamma of S = C (x) C (own Paley
conference matrices), n = 4, 6, 8, 10.  Usage: kron_dreadnaut.py OUTDIR"""
import os
import sys


def paley_core(q):
    if q == 9:
        el = [(a, b) for a in range(3) for b in range(3)]
        mul = lambda x, y: ((x[0] * y[0] - x[1] * y[1]) % 3, (x[0] * y[1] + x[1] * y[0]) % 3)
        sq = {mul(x, x) for x in el if x != (0, 0)}
        sub = lambda x, y: ((x[0] - y[0]) % 3, (x[1] - y[1]) % 3)
        return [[0 if x == y else (1 if sub(x, y) in sq else -1) for y in el] for x in el]
    sq = {(x * x) % q for x in range(1, q)}
    return [[0 if x == y else (1 if (x - y) % q in sq else -1) for y in range(q)] for x in range(q)]


def conference(n):
    q = n - 1
    Q = paley_core(q)
    sym = (q % 4 == 1)
    C = [[0] * n for _ in range(n)]
    for i in range(1, n):
        C[0][i] = 1
        C[i][0] = 1 if sym else -1
        for j in range(1, n):
            C[i][j] = Q[i - 1][j - 1]
    return C


for n in (4, 6, 8, 10):
    C = conference(n)
    v = n * n
    S = [[C[a // n][b // n] * C[a % n][b % n] for b in range(v)] for a in range(v)]
    # hat-Gamma on (x, i), i in {0,1}: (x,i)~(y,i) if S=+1, (x,i)~(y,1-i) if S=-1
    adj = [[] for _ in range(2 * v)]
    for x in range(v):
        for y in range(v):
            if S[x][y] == 1:
                adj[x].append(y)
                adj[v + x].append(v + y)
            elif S[x][y] == -1:
                adj[x].append(v + y)
                adj[v + x].append(y)
    with open(os.path.join(sys.argv[1], f"kron{n}.dre"), "w") as f:
        f.write(f"n={2 * v} g\n")
        for x in range(2 * v):
            f.write(f"{x}: " + " ".join(map(str, adj[x])) + ";\n")
        f.write("x\nq\n")
