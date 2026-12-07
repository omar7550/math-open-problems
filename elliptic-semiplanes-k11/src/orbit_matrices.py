#!/usr/bin/env python3
"""Enumerate b x b orbit matrices (nonnegative integers, all row and column sums k)
up to row permutations, column permutations and transposition (duality), keeping
only those that pass the counting conditions for a group of order m with `inv`
involutions:
  rows:    sum_j A_ij (A_ij - 1) <= m - 1 - inv,   sum_j A_ij A_i'j <= m  (i != i')
  columns: the same with rows and columns exchanged.
(Each ordered same-orbit difference s t^-1 is a non-identity non-involution and
occurs at most once; each cross-orbit difference occurs at most once.)"""
import itertools
import sys


def compositions(k, b, cap):
    if b == 1:
        if k <= cap:
            yield (k,)
        return
    for a in range(min(k, cap), -1, -1):
        for rest in compositions(k - a, b - 1, cap):
            yield (a,) + rest


def canon(A):
    b = len(A)
    best = None
    for M in (A, [list(r) for r in zip(*A)]):
        for perm in itertools.permutations(range(b)):
            rows = sorted((tuple(r[p] for p in perm) for r in M), reverse=True)
            t = tuple(rows)
            if best is None or t > best:
                best = t
    return best


def enumerate_matrices(b, k, m, inv):
    same_cap = m - 1 - inv
    rows_ok = [r for r in compositions(k, b, min(k, m)) if sum(a * (a - 1) for a in r) <= same_cap]
    out = set()

    def rec(chosen, colsum):
        if len(chosen) == b:
            if any(c != k for c in colsum):
                return
            cols = list(zip(*chosen))
            if any(sum(a * (a - 1) for a in c) > same_cap for c in cols):
                return
            for c1, c2 in itertools.combinations(cols, 2):
                if sum(x * y for x, y in zip(c1, c2)) > m:
                    return
            out.add(canon([list(r) for r in chosen]))
            return
        left = b - len(chosen)
        for r in rows_ok:
            if chosen and r > chosen[-1]:
                continue  # rows in non-increasing lex order (row permutations are a symmetry)
            if any(colsum[j] + r[j] > k for j in range(b)):
                continue
            if any(sum(x * y for x, y in zip(r, r2)) > m for r2 in chosen):
                continue
            # remaining rows must be able to fill columns: each column needs k - colsum - r <= (left-1)*k
            rec(chosen + [r], [colsum[j] + r[j] for j in range(b)])

    rec([], [0] * b)
    return sorted(out, reverse=True)


if __name__ == "__main__":
    b, k, m, inv = map(int, sys.argv[1:5])
    Ms = enumerate_matrices(b, k, m, inv)
    print(len(Ms))
    for M in Ms[:50]:
        print([list(r) for r in M])
