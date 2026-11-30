#!/usr/bin/env python3
"""Independent check of Step 4 (lifting over GF(5)).
usage: step4_audit.py PROJECTIONS CERTS_1TO5.json CERTS_CLASS6.json OUT_CNF [THEIR_ORDER_CHECK]
Own construction of the 531 x 342 system, own rank computation, own certificate verifier,
own derivation of the class 6 reduction, own exhaustive search, own CNF encoding."""
import sys, json, itertools, random, time
import numpy as np
P, N = 5, 19
NV = 18 * N
INV = {1: 1, 2: 3, 3: 2, 4: 4}

def read_reps(path):
    mats = []
    for line in open(path):
        s = line.strip()
        if s.startswith('CLASS'): mats.append([])
        elif len(s) == N and set(s) <= set('012'): mats[-1].append([int(c) for c in s])
    return mats

def var(i, k): return (i - 1) * N + k

def build(A):
    rows = []
    for i in range(1, N):                      # 18 row-sum equations first (order used by the certificates)
        v = np.zeros(NV, dtype=np.int64); v[(i - 1) * N:i * N] = 1; rows.append(v)
    for i in range(N):
        for j in range(i + 1, N):
            for r in range(3):
                v = np.zeros(NV, dtype=np.int64)
                for k in range(N):
                    if (A[j][k] - A[i][k]) % 3 == r:
                        if i > 0: v[var(i, k)] += 1
                        v[var(j, k)] -= 1
                rows.append(v % P)
    return np.array(rows) % P

def rref(M):
    M = M.copy() % P; piv = []; r = 0
    for c in range(M.shape[1]):
        if r == M.shape[0]: break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0: continue
        p = r + nz[0]
        if p != r: M[[r, p]] = M[[p, r]]
        M[r] = (M[r] * INV[int(M[r, c])]) % P
        for i in np.nonzero(M[:, c])[0]:
            if i != r: M[i] = (M[i] - M[i, c] * M[r]) % P
        piv.append(c); r += 1
    return M[:r], piv

def nullspace(R, piv, n):
    ps = set(piv); basis = []
    for f in range(n):
        if f in ps: continue
        v = np.zeros(n, dtype=np.int64); v[f] = 1
        for row, c in zip(R, piv): v[c] = (-row[f]) % P
        basis.append(v)
    return np.array(basis).reshape(-1, n)

def profile(A, i, j):
    c = [0, 0, 0]
    for k in range(N): c[(A[j][k] - A[i][k]) % 3] += 1
    return tuple(c)

reps = read_reps(sys.argv[1])
certs15 = json.load(open(sys.argv[2])); certs6 = json.load(open(sys.argv[3]))
claimed_rank = [318, 338, 326, 330, 330, 304]
print("== ranks, obstructions and certificates")
keep = {}
for ci, A in enumerate(reps):
    assert len(A) == N
    E = build(A); assert E.shape == (531, NV)
    R, piv = rref(E); rank = len(piv)
    Nb = nullspace(R, piv, NV); assert not ((E @ Nb.T) % P).any() and len(Nb) == NV - rank
    keep[ci] = (E, R, piv, Nb)
    def col(i, k): return Nb[:, var(i, k)] if i > 0 else np.zeros(len(Nb), dtype=np.int64)
    def forced(i, j, k): return not ((col(i, k) - col(j, k)) % P).any()
    nplus = nminus = 0; obstructed = []
    for i in range(N):
        for j in range(i + 1, N):
            pr = profile(A, i, j)
            groups = {r: [k for k in range(N) if (A[j][k] - A[i][k]) % 3 == r] for r in range(3)}
            if pr == (13, 3, 3):
                nplus += 1; f = sum(forced(i, j, k) for k in groups[0])
                if 13 - f < 8: obstructed.append((i, j, 0, f))
            elif pr == (3, 8, 8):
                nminus += 1
                for r in (1, 2):
                    f = sum(forced(i, j, k) for k in groups[r])
                    if 8 - f < 4: obstructed.append((i, j, r, f))
            else: raise SystemExit("bad profile")
    print(f"class {ci+1}: rank {rank} (bundle {claimed_rank[ci]}) nullity {NV-rank}; +10 pairs {nplus}, -5 pairs {nminus}; "
          f"row pairs obstructed by my own row-space test: {len(obstructed)}")
    if ci < 5:
        c = certs15[ci]; assert c['class_id'] == ci + 1
        i, j = c['obstruction']['pair']; fz = c['obstruction']['forced_zero_cols']
        pr = profile(A, i, j); ok = True; signs = set()
        I0 = [k for k in range(N) if (A[j][k] - A[i][k]) % 3 == 0]
        for k in fz:
            y = np.array(c['dual_certs'][str(k)], dtype=np.int64); assert len(y) == 531 and y.min() >= 0 and y.max() < P
            w = np.zeros(NV, dtype=np.int64)
            if i > 0: w[var(i, k)] += 1
            w[var(j, k)] -= 1
            lhs = (y @ E) % P
            if (lhs == w % P).all(): signs.add('+')
            elif (lhs == (-w) % P).all(): signs.add('-')
            else: ok = False
            if k not in I0: ok = False
        mine = [k for k in I0 if forced(i, j, k)]
        print(f"   certified pair ({i},{j}) profile {pr}; {len(fz)} dual certificates, all verified: {ok} (sign {signs}); "
              f"forced-zero columns in I0 by my own test: {len(mine)} of {len(I0)}; nonzeros possible <= {13-len(mine)} < 8: {13-len(mine) < 8}")

print("== class 6 reduction")
A = reps[5]; E, R, piv, Nb = keep[5]
print("  rows 0..5 zero on columns 0..8:", all(A[i][k] == 0 for i in range(6) for k in range(9)))
print("  pairs among rows 0..5 all of profile (13,3,3):", all(profile(A, i, j) == (13, 3, 3) for i in range(6) for j in range(i + 1, 6)))
ok = True
for i in range(1, 6):
    for k in range(9, 19):
        y = np.array(certs6['forced_zero_certs'][f"b[{i},{k}]"], dtype=np.int64)
        w = np.zeros(NV, dtype=np.int64); w[var(i, k)] = 1
        if not ((y @ E) % P == w).all(): ok = False
        if Nb[:, var(i, k)].any(): ok = False
print("  50 forced-zero certificates verified, and forced by my own null space:", ok, " (count in file:", len(certs6['forced_zero_certs']), ")")
coords = [var(i, k) for i in range(1, 6) for k in range(9)]
S = Nb[:, coords]; Rs, ps = rref(S)
W = nullspace(Rs, ps, 45)
print("  projection of the solution space on b[1..5][0..8]: dimension", len(ps), "; implied relations:", len(W))
ok = True; T = []
for c in certs6['lin25_certs']:
    y = np.array(c['dual_y'], dtype=np.int64); w = np.zeros(NV, dtype=np.int64); t45 = np.zeros(45, dtype=np.int64)
    for (r, k, co) in c['terms']:
        assert 1 <= r <= 5 and 0 <= k <= 8
        w[var(r, k)] = co % P; t45[(r - 1) * 9 + k] = co % P
    if not ((y @ E) % P == w).all(): ok = False
    T.append(t45)
T = np.array(T)
rT = len(rref(T)[1]); rW = len(rref(W)[1]); rTW = len(rref(np.vstack([T, W]))[1])
print(f"  25 relation certificates verified: {ok}; rank of the bundle's relations {rT}, of mine {rW}, of both together {rTW} (equal spans: {rT == rW == rTW})")

target = np.array([0, 1, 1, 2, 2, 3, 3, 4, 4])
V = np.array(sorted(set(itertools.permutations([0, 1, 1, 2, 2, 3, 3, 4, 4]))), dtype=np.int64)
print("  vectors of F_5^9 with multiset {0,1,1,2,2,3,3,4,4}:", len(V))

def search(Wm, order):
    """rows are processed in the given order; counts[t] = number of (t+1)-tuples that are valid, pairwise
    valid in differences and satisfy every relation implied on those rows; returns the full solutions"""
    nr = len(order); nc = 9 * nr
    colperm = [b * 9 + k for b in reversed(order) for k in range(9)]
    cons = [np.zeros((0, nc), dtype=np.int64) for _ in range(nr)]
    if len(Wm):
        Rw, pv = rref(np.array(Wm)[:, colperm])
        full = np.zeros_like(Rw); full[:, colperm] = Rw
        lvl = {b: t for t, b in enumerate(order)}
        tmp = [[] for _ in range(nr)]
        for row, pc in zip(full, pv):
            t = lvl[colperm[pc] // 9]
            for b2 in range(nr):
                if lvl[b2] > t: assert not row[b2 * 9:(b2 + 1) * 9].any()
            tmp[t].append(row)
        cons = [np.array(x, dtype=np.int64).reshape(-1, nc) for x in tmp]
    L = [(V @ cons[t][:, order[t] * 9:(order[t] + 1) * 9].T) % P for t in range(nr)]
    counts = [0] * nr; chosen = []; sols = []
    def rec(t):
        C = cons[t]
        if len(C):
            rhs = np.zeros(len(C), dtype=np.int64)
            for s in range(t): rhs += C[:, order[s] * 9:(order[s] + 1) * 9] @ chosen[s]
            cand = V[(L[t] == ((-rhs) % P)).all(axis=1)]
        else: cand = V
        for s in range(t):
            if len(cand) == 0: break
            cand = cand[(np.sort((cand - chosen[s]) % P, axis=1) == target).all(axis=1)]
        counts[t] += len(cand)
        if t == nr - 1:
            for x in cand:
                full_sol = [None] * nr
                for s in range(t): full_sol[order[s]] = chosen[s].copy()
                full_sol[order[t]] = x.copy(); sols.append(np.concatenate(full_sol))
            return
        for x in cand:
            chosen.append(x); rec(t + 1); chosen.pop()
    rec(0)
    return counts, [len(c) for c in cons], sols

# planted instances.  No vector y has y - m*x valid for all m = 0..4 (checked below), so a planted 5-row
# instance of that shape does not exist; the search code is exercised on a planted 4-row instance
# (x, 2x, 3x, 4x in shuffled order, with 22 random relations through it).
random.seed(1)
xv = V[random.randrange(len(V))]
cand = V
for m in range(1, 5): cand = cand[(np.sort((cand - m * xv) % P, axis=1) == target).all(axis=1)]
print("  vectors y with y - m*x valid for m = 0..4 (x fixed; all x are equivalent under coordinate permutations):", len(cand))
rows4 = [(m * xv) % P for m in (3, 1, 4, 2)]; plant = np.concatenate(rows4)
Wp = []
while len(Wp) < 22:
    w = np.array([random.randrange(P) for _ in range(36)], dtype=np.int64)
    j = next(t for t in range(36) if plant[t]); w[j] = (w[j] - int(w @ plant) * INV[int(plant[j])]) % P
    assert (w @ plant) % P == 0
    if len(rref(np.array(Wp + [w]))[1]) == len(Wp) + 1: Wp.append(w)
for order in ([0, 1, 2, 3], [2, 0, 3, 1]):
    cp, dp, sp = search(Wp, order)
    okp = all(not ((np.array(Wp) @ s_) % P).any() for s_ in sp)
    print(f"  planted 4-row test, order {order}: relations per level {dp}, tuple counts {cp}, solutions {len(sp)}, all satisfy the relations: {okp}, "
          f"planted point found: {any((s_ == plant).all() for s_ in sp)}", flush=True)

t0 = time.time(); four = None
for order in ([0, 1, 2, 3, 4], [1, 2, 3, 0, 4], [4, 3, 2, 1, 0]):
    c, d, s_ = search(W, order)
    print(f"  exhaustive search, rows in order {[o+1 for o in order]}: relations per level {d}; valid 1-,2-,3-,4-,5-tuples {c}; solutions {len(s_)}  [{time.time()-t0:.0f}s]", flush=True)
for b in range(5):
    order = [b] + [x for x in range(5) if x != b]
    colperm = [bb * 9 + k for bb in reversed(order) for k in range(9)]
    Rw, pv = rref(W[:, colperm]); full = np.zeros_like(Rw); full[:, colperm] = Rw
    C = np.array([row for row, pc in zip(full, pv) if colperm[pc] // 9 == b]).reshape(-1, 45)[:, b * 9:(b + 1) * 9]
    print(f"  row {b+1} alone: {len(C)} implied relations, valid vectors: {int((~((V @ C.T) % P).any(axis=1)).sum()) if len(C) else len(V)}")

# side remark of the report: adding the 342 column equations does not change the ranks
print("== ranks with the 342 column-difference equations added")
for ci, A in enumerate(reps):
    E = keep[ci][0]; extra = []
    for c1 in range(N):
        for c2 in range(c1 + 1, N):
            S = [np.zeros(NV, dtype=np.int64) for _ in range(3)]
            for i in range(1, N):
                r = (A[i][c2] - A[i][c1]) % 3
                S[r][var(i, c1)] += 1; S[r][var(i, c2)] -= 1
            extra.append((S[0] - S[1]) % P); extra.append((S[1] - S[2]) % P)
    print(f"  class {ci+1}: rank rows only {len(keep[ci][2])}, with {len(extra)} column equations {len(rref(np.vstack([E, np.array(extra)]))[1])}", flush=True)

# own CNF encoding
class CNF:
    def __init__(s): s.n = 0; s.cl = []
    def onehot(s):
        v = list(range(s.n + 1, s.n + 6)); s.n += 5; s.cl.append(v[:])
        for a, b in itertools.combinations(v, 2): s.cl.append([-a, -b])
        return v
def encode(Wm, nr=5):
    c = CNF(); x = [[c.onehot() for k in range(9)] for i in range(nr)]
    def card(vecs):
        for val, cap in ((0, 1), (1, 2), (2, 2), (3, 2), (4, 2)):
            for sub in itertools.combinations([v[val] for v in vecs], cap + 1): c.cl.append([-l for l in sub])
    for i in range(nr): card(x[i])
    for i in range(nr):
        for j in range(i + 1, nr):
            ds = []
            for k in range(9):
                d = c.onehot()
                for a in range(5):
                    for b in range(5): c.cl.append([-x[i][k][a], -x[j][k][b], d[(a - b) % 5]])
                ds.append(d)
            card(ds)
    for w in Wm:
        acc = None
        for pos in range(9 * nr):
            co = int(w[pos]) % P
            if not co: continue
            xv = x[pos // 9][pos % 9]
            if acc is None:
                acc = [None] * 5
                for a in range(5): acc[(co * a) % 5] = xv[a]
            else:
                nxt = c.onehot()
                for s0 in range(5):
                    for a in range(5): c.cl.append([-acc[s0], -xv[a], nxt[(s0 + co * a) % 5]])
                acc = nxt
        for v in range(1, 5): c.cl.append([-acc[v]])
    return c
def write(c, path):
    with open(path, 'w') as f:
        f.write(f"p cnf {c.n} {len(c.cl)}\n")
        for cl in c.cl: f.write(' '.join(map(str, cl)) + ' 0\n')
c = encode(W); write(c, sys.argv[4]); print(f"  own CNF for class 6: {c.n} variables, {len(c.cl)} clauses -> {sys.argv[4]}")
# satisfiable companion instance for the encoder: rows 1..4 with the relations implied on those rows
order = [0, 1, 2, 3, 4]
colperm = [bb * 9 + k for bb in reversed(order) for k in range(9)]
Rw, pv = rref(W[:, colperm]); full = np.zeros_like(Rw); full[:, colperm] = Rw
sel = [row for row, pc in zip(full, pv) if colperm[pc] // 9 < 4]
assert all(not row[36:].any() for row in sel)
W4 = np.array([row[:36] for row in sel])
c4, d4, s4 = search(W4, [0, 1, 2, 3])
c = encode(W4, 4); write(c, sys.argv[4].replace('.cnf', '_rows1to4.cnf'))
print(f"  own CNF for the sub-problem on rows 1..4 ({len(W4)} implied relations; exhaustive search finds {len(s4)} solutions, tuple counts {c4}): {c.n} variables, {len(c.cl)} clauses")
json.dump({'W_rows1to5': W.tolist(), 'W_rows1to4': W4.tolist()}, open(sys.argv[4].replace('.cnf', '_relations.json'), 'w'))
