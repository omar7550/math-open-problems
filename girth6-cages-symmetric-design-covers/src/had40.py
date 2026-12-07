#!/usr/bin/env python3
"""Symmetric 2-(39,19,9) designs from the Hadamard matrix H_2 (x) H_20 (H_20 = Paley type I, q = 19).
For a choice of row r and column c the matrix is normalised (row r and column c all +1), row r and
column c are deleted, and the +1 entries are the incidences.  Every output is checked to be a design.
usage: had40.py OUT.jsonl"""
import json
import sys

from designs import check_design


def paley20():
    q = 19
    qr = {(x * x) % q for x in range(1, q)}

    def chi(a):
        a %= q
        return 0 if a == 0 else (1 if a in qr else -1)
    n = q + 1
    S = [[0] * n for _ in range(n)]
    for j in range(1, n):
        S[0][j] = 1
        S[j][0] = -1
    for i in range(q):
        for j in range(q):
            S[i + 1][j + 1] = chi(j - i)
    H = [[S[i][j] + (1 if i == j else 0) for j in range(n)] for i in range(n)]
    return H


def main():
    H20 = paley20()
    n = 20
    for i in range(n):
        for j in range(n):
            if sum(H20[i][t] * H20[j][t] for t in range(n)) != (n if i == j else 0):
                raise SystemExit("H20 is not Hadamard")
    H = [[H20[i % n][j % n] * (-1 if (i >= n and j >= n) else 1) for j in range(2 * n)] for i in range(2 * n)]
    N = 2 * n
    out = open(sys.argv[1], "w")
    cnt = 0
    for r in (0, 1, 20, 21):
        for c in (0, 1, 20, 21):
            M = [row[:] for row in H]
            for j in range(N):
                if M[r][j] == -1:
                    for i in range(N):
                        M[i][j] = -M[i][j]
            for i in range(N):
                if M[i][c] == -1:
                    M[i] = [-x for x in M[i]]
            rows = ["".join("1" if M[i][j] == 1 else "0" for j in range(N) if j != c) for i in range(N) if i != r]
            if not check_design(rows, 19, 9):
                raise SystemExit("not a (39,19,9) design")
            out.write(json.dumps({"name": "had40_r%d_c%d" % (r, c), "v": 39, "k": 19, "lam": 9, "rows": rows}) + "\n")
            cnt += 1
    print("had40:", cnt, "designs written")


if __name__ == "__main__":
    main()
