#!/usr/bin/env python3
"""Separately written local checks (reads the JSON certificates only as data).
Usage: local_checks.py BUNDLE_DIR"""
import json
import os
import sys
from itertools import combinations, product

import numpy as np

BUNDLE = sys.argv[1]
out = {}

# ---------- 1. m = 7: all 2^21 symmetric Seidel matrices, no normalisation ----------
m = 7
pairs = [(i, j) for i in range(m) for j in range(i + 1, m)]
N = 1 << len(pairs)
surv = 0
chunk = 1 << 17
for start in range(0, N, chunk):
    idx = np.arange(start, min(N, start + chunk), dtype=np.int64)
    M = np.zeros((len(idx), m, m), dtype=np.int16)
    for b, (i, j) in enumerate(pairs):
        s = 1 - 2 * ((idx >> b) & 1).astype(np.int16)
        M[:, i, j] = s
        M[:, j, i] = s
    M2 = np.einsum("nij,njk->nik", M, M)
    off = ~np.eye(m, dtype=bool)
    ok = np.all(np.abs(M2[:, off]) == 1, axis=1)
    surv += int(ok.sum())
out["m7_all_2^21_symmetric_seidel_survivors"] = surv

# normalised count claimed by the bundle (row 0 all +1, degree condition)
cnt = 0
for bits in product((0, 1), repeat=15):
    A = np.zeros((6, 6), dtype=int)
    for b, (i, j) in zip(bits, [(i, j) for i in range(6) for j in range(i + 1, 6)]):
        A[i, j] = A[j, i] = b
    if all(d in (2, 3) for d in A.sum(1)):
        cnt += 1
out["m7_normalised_graphs_with_degrees_2_or_3"] = cnt

# ---------- 2. m = 1 mod 4: such matrices DO exist (Paley cores) ----------
def paley_core(q):
    # q prime or 9; returns symmetric Seidel matrix Q with Q^2 = qI - J (q = 1 mod 4)
    if q == 9:
        el = [(a, b) for a in range(3) for b in range(3)]
        mul = lambda x, y: ((x[0] * y[0] - x[1] * y[1]) % 3, (x[0] * y[1] + x[1] * y[0]) % 3)
        sq = {mul(x, x) for x in el if x != (0, 0)}
        sub = lambda x, y: ((x[0] - y[0]) % 3, (x[1] - y[1]) % 3)
        return np.array([[0 if x == y else (1 if sub(x, y) in sq else -1) for y in el] for x in el])
    sq = {(x * x) % q for x in range(1, q)}
    return np.array([[0 if x == y else (1 if (x - y) % q in sq else -1) for y in range(q)] for x in range(q)])

for q in (5, 9, 13):
    Q = paley_core(q)
    Q2 = Q @ Q
    off = ~np.eye(q, dtype=bool)
    out[f"paley_core_{q}_symmetric_offdiag_M2_in_pm1"] = bool((Q == Q.T).all() and np.all(np.abs(Q2[off]) == 1))

# ---------- 3. T(4) (octahedron): a signing with S^2 = 4I exists ----------
v4 = list(combinations(range(4), 2))
E4 = [(i, j) for i in range(6) for j in range(i + 1, 6) if len(set(v4[i]) & set(v4[j])) == 1]
found = None
for bits in product((1, -1), repeat=len(E4)):
    S = np.zeros((6, 6), dtype=int)
    for s, (i, j) in zip(bits, E4):
        S[i, j] = S[j, i] = s
    if (S @ S == 4 * np.eye(6, dtype=int)).all():
        found = S.tolist()
        break
out["T4_signing_with_S2_eq_4I_exists"] = found is not None

# ---------- 4. Chang graphs: SRG parameters, invariants, non-isomorphism ----------
def tri(n):
    vs = list(combinations(range(n), 2))
    A = np.array([[1 if len(set(a) & set(b)) == 1 else 0 for b in vs] for a in vs])
    return vs, A

def switch(A, S):
    A = A.copy()
    n = len(A)
    for i in range(n):
        for j in range(n):
            if i != j and ((i in S) != (j in S)):
                A[i, j] = 1 - A[i, j]
    return A

vs, T8 = tri(8)
ix = {v: i for i, v in enumerate(vs)}
e = lambda a, b: ix[(min(a, b), max(a, b))]
graphs = {
    "T8": T8,
    "chang_matching": switch(T8, {e(0, 1), e(2, 3), e(4, 5), e(6, 7)}),
    "chang_C8": switch(T8, {e(i, (i + 1) % 8) for i in range(8)}),
    "chang_C3C5": switch(T8, {e(0, 1), e(1, 2), e(0, 2), e(3, 4), e(4, 5), e(5, 6), e(6, 7), e(3, 7)}),
}

def srg_params(A):
    n = len(A)
    k = set(A.sum(1).tolist())
    A2 = A @ A
    lam = {int(A2[i, j]) for i in range(n) for j in range(n) if i != j and A[i, j]}
    mu = {int(A2[i, j]) for i in range(n) for j in range(n) if i != j and not A[i, j]}
    return (n, k, lam, mu)

def clique_counts(A):
    n = len(A)
    nb = [set(np.nonzero(A[i])[0].tolist()) for i in range(n)]
    counts = {}
    def ext(cl, cand):
        counts[len(cl)] = counts.get(len(cl), 0) + 1
        for w in sorted(cand):
            if w > cl[-1]:
                ext(cl + [w], cand & nb[w])
    for i in range(n):
        ext([i], nb[i])
    return dict(sorted(counts.items()))

def local_invariant(A):
    # multiset over vertices of the sorted spectrum of the local graph (rounded)
    n = len(A)
    res = []
    for i in range(n):
        nb = np.nonzero(A[i])[0]
        L = A[np.ix_(nb, nb)]
        res.append(tuple(np.round(np.linalg.eigvalsh(L), 6).tolist()))
    from collections import Counter
    return sorted(Counter(res).values())

inv = {}
for name, A in graphs.items():
    p = srg_params(A)
    cc = clique_counts(A)
    li = local_invariant(A)
    inv[name] = (str(cc), str(li))
    out[f"{name}_srg_params"] = [p[0], sorted(p[1]), sorted(p[2]), sorted(p[3])]
    out[f"{name}_clique_counts_by_size"] = cc
    out[f"{name}_local_graph_spectrum_class_sizes"] = li
out["four_graphs_pairwise_distinct_invariants"] = len(set(inv.values())) == 4

# ---------- 5. Kronecker covers C (x) C: own Paley conference matrices + bundle certs ----------
def conference(n):
    q = n - 1
    if q == 9:
        Q = paley_core(9)
        sym = True
    else:
        sq = {(x * x) % q for x in range(1, q)}
        Q = np.array([[0 if x == y else (1 if (x - y) % q in sq else -1) for y in range(q)] for x in range(q)])
        sym = (q % 4 == 1)
    C = np.zeros((n, n), dtype=int)
    C[0, 1:] = 1
    C[1:, 0] = 1 if sym else -1
    C[1:, 1:] = Q
    assert (C @ C.T == (n - 1) * np.eye(n, dtype=int)).all()
    return C

def scheme_check(S):
    """Build the four relations of the double cover from S and check that
    A_1 A_1 lies in span{A_0..A_4} with constant coefficients, and that all
    products A_i A_j do (full Bose-Mesner closure)."""
    v = len(S)
    Ap = (S == 1).astype(int)
    Am = (S == -1).astype(int)
    A = Ap + Am
    I = np.eye(v, dtype=int)
    J = np.ones((v, v), dtype=int)
    A1 = np.block([[Ap, Am], [Am, Ap]])
    A3 = np.block([[Am, Ap], [Ap, Am]])
    A2 = np.block([[J - I - A, J - I - A], [J - I - A, J - I - A]])
    A4 = np.block([[0 * I, I], [I, 0 * I]])
    A0 = np.eye(2 * v, dtype=int)
    rel = [A0, A1, A2, A3, A4]
    assert (sum(rel) == 1).all()
    lab = sum(i * R for i, R in enumerate(rel))
    for i in range(5):
        for j in range(5):
            P = rel[i] @ rel[j]
            for kk in range(5):
                vals = set(P[lab == kk].tolist())
                if len(vals) != 1:
                    return False
    return True

for n in (4, 6, 8, 10):
    C = conference(n)
    S = np.kron(C, C)
    v = n * n
    rook = np.array([[1 if (a != b and (a // n == b // n or a % n == b % n)) else 0 for b in range(v)] for a in range(v)])
    comp = 1 - rook - np.eye(v, dtype=int)
    r = {
        "C_symmetric": bool((C == C.T).all()),
        "C_skew": bool((C == -C.T).all()),
        "S_symmetric": bool((S == S.T).all()),
        "abs_S_is_complement_of_L2(n)": bool((np.abs(S) == comp).all()),
        "S2_eq_(n-1)^2_I": bool((S @ S == (n - 1) ** 2 * np.eye(v, dtype=int)).all()),
        "four_class_scheme_closed": scheme_check(S),
    }
    out[f"kron_n{n}"] = r

for n in (6, 8, 10):
    path = os.path.join(BUNDLE, "certs", f"Comp_L2_{n}_kron_signing.json")
    d = json.load(open(path))
    key = [k for k in d if isinstance(d[k], list) and len(d[k]) == n * n]
    S = np.array(d[key[0]]) if key else None
    v = n * n
    rook = np.array([[1 if (a != b and (a // n == b // n or a % n == b % n)) else 0 for b in range(v)] for a in range(v)])
    comp = 1 - rook - np.eye(v, dtype=int)
    if S is None:
        out[f"bundle_cert_n{n}"] = "could not locate matrix; keys=" + ",".join(d.keys())
        continue
    # the labelling of vertices in the cert may differ; check intrinsic properties
    out[f"bundle_cert_n{n}"] = {
        "key": key[0],
        "symmetric": bool((S == S.T).all()),
        "entries_in_0pm1": bool(np.isin(S, [-1, 0, 1]).all()),
        "zero_diag": bool((np.diag(S) == 0).all()),
        "abs_S_equals_complement_L2(n)_in_row_major_labelling": bool((np.abs(S) == comp).all()),
        "abs_S_srg_params": [list(map(sorted, srg_params(np.abs(S))[1:]))],
        "S2_eq_kI": bool((S @ S == (n - 1) ** 2 * np.eye(v, dtype=int)).all()),
        "four_class_scheme_closed": scheme_check(S),
    }

print(json.dumps(out, indent=1, default=str))
