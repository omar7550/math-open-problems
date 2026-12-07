#!/usr/bin/env python3
"""Independent re-check (numpy, meet in the middle) of the pattern-level result of z7pattern.c.

Seven alpha-invariant copies g_i(H0), g_i:(r,x)->(s_i(r), x+t_i(r)), copy 0 = H0, copy i has
infinity-row s_i(0) = i.  Necessary for a decomposition: for every pair of rows {u,v} the copies
use 7 pair-orbits in total, i.e. sum_i M0[s_i^-1 u][s_i^-1 v] = 7.
This script counts the 6-tuples (s_1..s_6) satisfying these 21 equations (heptagon conditions are
NOT imposed here, so the count is an upper bound for the count of z7pattern.c).
s_i is taken with s_i(1) < s_i(2); the script checks that swapping rows 1,2 of H0 leaves every
contribution unchanged, which justifies that reduction.

usage: z7pattern_check.py out/hosi_z7.edges
"""
import sys
import itertools
import numpy as np


def main():
    E = [tuple(map(int, l.split())) for l in open(sys.argv[1]) if l.strip()]
    M0 = [[set() for _ in range(7)] for _ in range(7)]
    for u, v in E:
        if u == 49 or v == 49:
            continue
        r, x, s, y = u // 7, u % 7, v // 7, v % 7
        if r != s:
            M0[r][s].add((y - x) % 7)
            M0[s][r].add((x - y) % 7)
    M = np.array([[len(M0[a][b]) for b in range(7)] for a in range(7)], dtype=np.int64)
    pidx = {}
    for a in range(7):
        for b in range(a + 1, 7):
            pidx[(a, b)] = pidx[(b, a)] = len(pidx) // 2

    def contrib(s):
        c = [0] * 21
        for a in range(7):
            for b in range(a + 1, 7):
                c[pidx[(s[a], s[b])]] += int(M[a][b])
        return c

    # justification of the s(1)<s(2) reduction
    bad = 0
    for s in itertools.permutations(range(7)):
        t = list(s)
        t[1], t[2] = t[2], t[1]
        if contrib(s) != contrib(t):
            bad += 1
    print("permutations whose contribution changes when rows 1,2 of H0 are swapped:", bad)
    if bad:
        sys.exit("reduction not justified")
    T = 7 - np.array(contrib(tuple(range(7))), dtype=np.int64)
    C = {}
    for i in range(1, 7):
        lst = [s for s in itertools.permutations(range(7)) if s[0] == i and s[1] < s[2]]
        C[i] = np.array([contrib(s) for s in lst], dtype=np.int64)
        print("copy %d: %d candidates" % (i, len(lst)))
    w = (np.uint64(1) << (np.arange(21, dtype=np.uint64) * np.uint64(3)))

    def side(i, j, k):
        A = C[i][:, None, :] + C[j][None, :, :]
        ok = np.all(A <= T, axis=2)
        S2 = A[ok]
        keys = []
        for st in range(0, len(S2), 2000):
            B = S2[st:st + 2000, None, :] + C[k][None, :, :]
            okb = np.all(B <= T, axis=2)
            keys.append((B[okb].astype(np.uint64) * w).sum(axis=1))
        keys = np.concatenate(keys) if keys else np.zeros(0, dtype=np.uint64)
        print("copies (%d,%d,%d): %d valid pairs, %d valid triples" % (i, j, k, len(S2), len(keys)))
        return keys

    L = side(1, 2, 3)
    R = side(4, 5, 6)
    keyT = np.uint64(int((T.astype(np.uint64) * w).sum()))
    need = keyT - L          # coordinatewise T - L, no borrows because L <= T in every coordinate
    Ru = np.unique(R)
    hits = int(np.isin(need, Ru).sum())
    print("left triples whose complement is a right triple:", hits)
    print("PATTERN-LEVEL SOLUTIONS OF THE 21 ROW-PAIR EQUATIONS (no heptagon conditions):", "0" if hits == 0 else ">0")


if __name__ == "__main__":
    main()
