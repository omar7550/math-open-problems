#!/usr/bin/env python3
"""Exact integer constructions of classical SRGs and rank-3 graphs for Parts A and B."""
from itertools import combinations

def check_srg(A):
    """Exact verification that A is an SRG adjacency matrix; returns (v, k, lam, mu) or None."""
    n = len(A)
    for i in range(n):
        if len(A[i]) != n or A[i][i] != 0:
            return None
        for j in range(i + 1, n):
            if A[i][j] not in (0, 1) or A[i][j] != A[j][i]:
                return None
    degs = {sum(row) for row in A}
    if len(degs) != 1:
        return None
    k = degs.pop()
    masks = [sum((1 << j) for j, x in enumerate(row) if x) for row in A]
    lams, mus = set(), set()
    for i in range(n):
        mi = masks[i]
        for j in range(i + 1, n):
            cn = (mi & masks[j]).bit_count()
            (lams if A[i][j] else mus).add(cn)
            if len(lams) > 1 or len(mus) > 1:
                return None
    if len(lams) == 1 and len(mus) == 1:
        return (n, k, lams.pop(), mus.pop())
    return None

def complement(A):
    n = len(A)
    return [[0 if i == j else 1 - A[i][j] for j in range(n)] for i in range(n)]

def matmul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

def kron(A, B):
    na, nb = len(A), len(B)
    n = na * nb
    M = [[0] * n for _ in range(n)]
    for i in range(na):
        for j in range(na):
            a = A[i][j]
            if a == 0:
                continue
            for r in range(nb):
                for c in range(nb):
                    M[i * nb + r][j * nb + c] = a * B[r][c]
    return M

def make_triangular(n):
    verts = list(combinations(range(n), 2))
    v = len(verts)
    A = [[0] * v for _ in range(v)]
    for i in range(v):
        for j in range(i + 1, v):
            if len(set(verts[i]) & set(verts[j])) == 1:
                A[i][j] = A[j][i] = 1
    return A, verts

def make_rook(n):
    v = n * n
    A = [[0] * v for _ in range(v)]
    for i in range(v):
        r1, c1 = divmod(i, n)
        for j in range(i + 1, v):
            r2, c2 = divmod(j, n)
            if r1 == r2 or c1 == c2:
                A[i][j] = A[j][i] = 1
    return A

def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

def paley_conference_prime(p):
    """Order p+1 Paley conference matrix (symmetric if p=1 mod 4, skew if p=3 mod 4)."""
    n = p + 1
    C = [[0] * n for _ in range(n)]
    sym = (p % 4 == 1)
    for i in range(1, n):
        C[0][i] = 1
        C[i][0] = 1 if sym else -1
    for i in range(p):
        for j in range(p):
            if i != j:
                C[i + 1][j + 1] = legendre(i - j, p)
    return C

def paley_conference_f9():
    """Order 10 symmetric Paley conference matrix over F_9 = F_3[i]."""
    elems = [(a, b) for a in range(3) for b in range(3)]
    mul = lambda x, y: ((x[0] * y[0] - x[1] * y[1]) % 3, (x[0] * y[1] + x[1] * y[0]) % 3)
    sub = lambda x, y: ((x[0] - y[0]) % 3, (x[1] - y[1]) % 3)
    squares = {mul(x, x) for x in elems if x != (0, 0)}
    C = [[0] * 10 for _ in range(10)]
    for i in range(1, 10):
        C[0][i] = C[i][0] = 1
    for i, x in enumerate(elems):
        for j, y in enumerate(elems):
            if i != j:
                C[i + 1][j + 1] = 1 if sub(x, y) in squares else -1
    return C

def row_twisted_conference_cover(C1, C2, C2_prime):
    """Construct S(C1, C2, C2') on Comp(L_2(n)):
    B_{0, j} = C1[0,j]*C2, B_{j, 0} = C1[j,0]*C2 (j >= 1);
    B_{i, j} = C1[i,j]*C2' (1 <= i != j <= n-1).
    Works whenever C1, C2, C2' are conference matrices of order n with the same symmetry sign."""
    n = len(C1)
    S = [[0] * (n * n) for _ in range(n * n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            M = C2 if (i == 0 or j == 0) else C2_prime
            c = C1[i][j]
            for r in range(n):
                for col in range(n):
                    S[i * n + r][j * n + col] = c * M[r][col]
    return S

def make_no_minus_6_2_comp():
    """Complement of NO^-(6,2) = SRG(36, 20, 10, 12): 36 non-isotropic points of Q^- on F_2^6,
    adjacent iff non-orthogonal under the associated symplectic form."""
    def symp6(x, y):
        return (((x >> 0) & 1) & ((y >> 1) & 1)) ^ (((x >> 1) & 1) & ((y >> 0) & 1)) ^ \
               (((x >> 2) & 1) & ((y >> 3) & 1)) ^ (((x >> 3) & 1) & ((y >> 2) & 1)) ^ \
               (((x >> 4) & 1) & ((y >> 5) & 1)) ^ (((x >> 5) & 1) & ((y >> 4) & 1))
    def qm6(x):
        x4, x5 = (x >> 4) & 1, (x >> 5) & 1
        return (((x >> 0) & 1) & ((x >> 1) & 1)) ^ (((x >> 2) & 1) & ((x >> 3) & 1)) ^ x4 ^ (x4 & x5) ^ x5
    pts = [x for x in range(1, 64) if qm6(x) == 1]
    assert len(pts) == 36
    return [[1 if (i != j and symp6(pts[i], pts[j]) == 1) else 0 for j in range(36)] for i in range(36)]

def make_q4_3_comp():
    """Complement of parabolic quadric Q(4,3) = SRG(40, 27, 18, 18) in PG(4,3)."""
    qpts = []
    for a in range(3):
        for b in range(3):
            for c in range(3):
                for d in range(3):
                    for e in range(3):
                        if (a, b, c, d, e) == (0, 0, 0, 0, 0):
                            continue
                        if (a or b or c or d or e) == 1 and (a * a + b * c + d * e) % 3 == 0:
                            qpts.append((a, b, c, d, e))
    assert len(qpts) == 40
    Q4_3 = [[1 if (i != j and (2 * qpts[i][0] * qpts[j][0] + qpts[i][1] * qpts[j][2] +
                               qpts[i][2] * qpts[j][1] + qpts[i][3] * qpts[j][4] +
                               qpts[i][4] * qpts[j][3]) % 3 == 0) else 0
             for j in range(40)] for i in range(40)]
    return complement(Q4_3)

def make_h3_4_comp():
    """Complement of Hermitian GQ(4,2) = H(3,4) = SRG(45, 32, 22, 24) in PG(3,4)."""
    add4 = [[i ^ j for j in range(4)] for i in range(4)]
    mul4 = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
    sq4 = [0, 1, 3, 2]
    hpts = []
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    if (a, b, c, d) == (0, 0, 0, 0) or (a or b or c or d) != 1:
                        continue
                    if sum(1 for x in (a, b, c, d) if x != 0) % 2 == 0:
                        hpts.append((a, b, c, d))
    assert len(hpts) == 45
    def herm(x, y):
        s = 0
        for i in range(4):
            s = add4[s][mul4[x[i]][sq4[y[i]]]]
        return s
    H3_4 = [[1 if (i != j and herm(hpts[i], hpts[j]) == 0) else 0 for j in range(45)] for i in range(45)]
    return complement(H3_4)

def make_gewirtz_comp():
    """Complement of the unique Gewirtz graph = SRG(56, 45, 36, 36) via 56 hyperovals in PG(2,4)."""
    add = [[i ^ j for j in range(4)] for i in range(4)]
    mul = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
    pts = [(x, y, z) for x in range(4) for y in range(4) for z in range(4)
           if (x, y, z) != (0, 0, 0) and (x or y or z) == 1]
    p2i = {p: i for i, p in enumerate(pts)}
    lines = [frozenset(i for i, (x, y, z) in enumerate(pts)
                       if add[add[mul[a][x]][mul[b][y]]][mul[c][z]] == 0)
             for a, b, c in pts]
    base4 = {pts.index(p) for p in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]}
    secants = set().union(*(L for L in lines if len(L & base4) >= 2))
    h0 = frozenset(base4 | {i for i in range(21) if i not in secants})
    def apply_mat(M, pt):
        x, y, z = pt
        nx = add[add[mul[M[0][0]][x]][mul[M[0][1]][y]]][mul[M[0][2]][z]]
        ny = add[add[mul[M[1][0]][x]][mul[M[1][1]][y]]][mul[M[1][2]][z]]
        nz = add[add[mul[M[2][0]][x]][mul[M[2][1]][y]]][mul[M[2][2]][z]]
        inv = {1: 1, 2: 3, 3: 2}[nx or ny or nz]
        return (mul[nx][inv], mul[ny][inv], mul[nz][inv])
    gens = [
        [[1, 1, 0], [0, 1, 0], [0, 0, 1]], [[1, 2, 0], [0, 1, 0], [0, 0, 1]],
        [[1, 0, 0], [1, 1, 0], [0, 0, 1]], [[1, 0, 0], [0, 1, 1], [0, 0, 1]],
        [[0, 1, 0], [0, 0, 1], [1, 0, 0]], [[2, 0, 0], [0, 3, 0], [0, 0, 1]],
    ]
    perm_gens = [[p2i[apply_mat(M, p)] for p in pts] for M in gens]
    orbit = {h0}
    q = [h0]
    while q:
        h = q.pop()
        for pg in perm_gens:
            nh = frozenset(pg[x] for x in h)
            if nh not in orbit:
                orbit.add(nh)
                q.append(nh)
    hyps = sorted(orbit, key=lambda b: sorted(b))
    assert len(hyps) == 56
    Gew = [[1 if (i != j and hyps[i].isdisjoint(hyps[j])) else 0 for j in range(56)] for i in range(56)]
    return complement(Gew)

def make_vo_minus_6_2():
    """VO^-(6, 2) = SRG(64, 27, 10, 12) on F_2^6."""
    def qm6(x):
        x4, x5 = (x >> 4) & 1, (x >> 5) & 1
        return (((x >> 0) & 1) & ((x >> 1) & 1)) ^ (((x >> 2) & 1) & ((x >> 3) & 1)) ^ x4 ^ (x4 & x5) ^ x5
    return [[1 if (i != j and qm6(i ^ j) == 0) else 0 for j in range(64)] for i in range(64)]

def make_vo_plus_6_2_comp():
    """Complement of VO^+(6, 2) = SRG(64, 28, 12, 12) on F_2^6."""
    def qp6(x):
        return (((x >> 0) & 1) & ((x >> 1) & 1)) ^ (((x >> 2) & 1) & ((x >> 3) & 1)) ^ (((x >> 4) & 1) & ((x >> 5) & 1))
    return [[1 if (i != j and qp6(i ^ j) == 1) else 0 for j in range(64)] for i in range(64)]

def make_vo_minus_6_2_comp():
    """Complement of VO^-(6, 2) = SRG(64, 36, 20, 20) on F_2^6."""
    return complement(make_vo_minus_6_2())
