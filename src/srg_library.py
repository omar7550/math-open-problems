#!/usr/bin/env python3
"""Exact integer constructions of SRGs and signed matrices for controls, T(8), and stretch cases."""
from itertools import combinations

def check_srg(A):
    """Verify A is the adjacency matrix of an SRG and return (v, k, lam, mu), else None."""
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
    lams, mus = set(), set()
    for i in range(n):
        for j in range(i + 1, n):
            cn = sum(A[i][w] & A[j][w] for w in range(n))
            (lams if A[i][j] else mus).add(cn)
    if len(lams) == 1 and len(mus) == 1:
        return (n, k, lams.pop(), mus.pop())
    return None

def complement(A):
    n = len(A)
    return [[0 if i == j else 1 - A[i][j] for j in range(n)] for i in range(n)]

def matmul(A, B):
    n = len(A)
    m = len(B[0])
    p = len(B)
    return [[sum(A[i][k] * B[k][j] for k in range(p)) for j in range(m)] for i in range(n)]

def transpose(A):
    n = len(A)
    m = len(A[0])
    return [[A[j][i] for j in range(n)] for i in range(m)]

def seidel_switch(A, subset):
    n = len(A)
    s = set(subset)
    B = [row[:] for row in A]
    for i in range(n):
        for j in range(i + 1, n):
            if (i in s) != (j in s):
                B[i][j] = B[j][i] = 1 - B[i][j]
    return B

def make_clebsch():
    """Clebsch graph SRG(16,5,0,2): folded 5-cube on F_2^4."""
    gens = {1, 2, 4, 8, 15}
    return [[1 if (i ^ j) in gens else 0 for j in range(16)] for i in range(16)]

def make_rook(n):
    """Rook graph L_2(n) = K_n square K_n = SRG(n^2, 2(n-1), n-2, 2)."""
    v = n * n
    A = [[0] * v for _ in range(v)]
    for i in range(v):
        r1, c1 = divmod(i, n)
        for j in range(i + 1, v):
            r2, c2 = divmod(j, n)
            if r1 == r2 or c1 == c2:
                A[i][j] = A[j][i] = 1
    return A

def make_shrikhande():
    """Shrikhande graph SRG(16,6,2,2): Cayley(Z_4 x Z_4, {+-(1,0), +-(0,1), +-(1,1)})."""
    gens = {(1, 0), (3, 0), (0, 1), (0, 3), (1, 1), (3, 3)}
    A = [[0] * 16 for _ in range(16)]
    for i in range(16):
        r1, c1 = divmod(i, 4)
        for j in range(i + 1, 16):
            r2, c2 = divmod(j, 4)
            if ((r1 - r2) % 4, (c1 - c2) % 4) in gens:
                A[i][j] = A[j][i] = 1
    return A

def make_triangular(n):
    """Triangular graph T(n) = L(K_n) = SRG(n(n-1)/2, 2(n-2), n-2, 4)."""
    verts = list(combinations(range(n), 2))
    v = len(verts)
    A = [[0] * v for _ in range(v)]
    for i in range(v):
        for j in range(i + 1, v):
            if len(set(verts[i]) & set(verts[j])) == 1:
                A[i][j] = A[j][i] = 1
    return A, verts

def make_chang_graphs():
    """The three Chang graphs SRG(28,12,6,4), obtained by Seidel switching T(8) on
    (1) a 4-edge matching, (2) an 8-cycle, (3) a disjoint C_3 + C_5 in K_8."""
    T8, verts = make_triangular(8)
    v2i = {e: idx for idx, e in enumerate(verts)}
    s1 = [v2i[(0, 1)], v2i[(2, 3)], v2i[(4, 5)], v2i[(6, 7)]]
    s2 = [v2i[(min(i, (i + 1) % 8), max(i, (i + 1) % 8))] for i in range(8)]
    s3 = [v2i[(0, 1)], v2i[(1, 2)], v2i[(0, 2)],
          v2i[(3, 4)], v2i[(4, 5)], v2i[(5, 6)], v2i[(6, 7)], v2i[(3, 7)]]
    return [
        ("Chang_1_4matching", seidel_switch(T8, s1)),
        ("Chang_2_C8", seidel_switch(T8, s2)),
        ("Chang_3_C3_C5", seidel_switch(T8, s3)),
    ]

def make_t8_51_signing():
    """Known symmetric signing S of T(8) from Section 2.4 of arXiv:2610.05420
    (ordered pairs cover), satisfying S^2 = 12 I + 4 S (lambda_1=5, lambda_2=1)."""
    _, verts = make_triangular(8)
    S = [[0] * 28 for _ in range(28)]
    for i, (a, b) in enumerate(verts):
        for j, (c, d) in enumerate(verts):
            if i == j:
                continue
            if len({a, b} & {c, d}) == 1:
                S[i][j] = 1 if (a == c or b == d) else -1
    return S

def make_kps_fig5_matrix():
    """Transcribed 28x28 matrix W from Figure 5 of Kharaghani, Pender, and Suda
    (arXiv:2202.01369): an srg-balanced (non-symmetric) signing of T(8)."""
    rows_str = [
        "0000000000000000111111111111",
        "0011110110011000--0000110000",
        "010-10110101010010-000-01000",
        "01100--0--0011000-10000-1000",
        "01-00-11001-0010-00-00100100",
        "010110-01010-0100101000-0-00",
        "001-1-000--00-1000-10000-100",
        "01-0-0001--10001-00010-00010",
        "01010-0-01-0-00-0-00100100-0",
        "001-001-1010010100101000-0-0",
        "0000111---00001-000-10000-10",
        "01-0100-00001--110000-10000-",
        "010-0100100-0---0-00010-0001",
        "001100100-0--0-100-00-001001",
        "000011-000---101000-0100010-",
        "00000001--11---00000110000--",
        "1110-00-0001000001---1100000",
        "110-0100-000-000-011--010000",
        "10-100100-0001001-01-100-000",
        "1000-1-0001000101--01-000100",
        "100000011--0000-111-0-0000-0",
        "10000000000-11---1-11000000-",
        "1--0100-00010000-000000-11-1",
        "1-0-0-001000-0000-0000101-1-",
        "1011001001000-00001000--011-",
        "10001--0001000-0000-00-1-011",
        "10000001-1-000010000101---01",
        "10000000000-1-11000001-11--0",
    ]
    assert len(rows_str) == 28
    W = []
    for s in rows_str:
        assert len(s) == 28
        W.append([1 if ch == "1" else (-1 if ch == "-" else 0) for ch in s])
    return W

def find_t8_isomorphism(A):
    """If A is isomorphic to T(8), find an explicit bijection phi: {0..27} -> 2-subsets of {0..7}
    by extracting the 8 maximal 7-cliques (each vertex lies in exactly two 7-cliques)."""
    n = len(A)
    assert n == 28
    # Every edge {u,v} in T(8) has 6 common neighbors, 5 of which form a K_5 completing the unique K_7 on {u,v}.
    cliques = set()
    for i in range(n):
        for j in range(i + 1, n):
            if A[i][j]:
                cns = [w for w in range(n) if A[i][w] and A[j][w]]
                if len(cns) != 6:
                    return None
                # Among the 6 common neighbors, 5 have degree 4 inside cns and 1 has degree 0 inside cns
                in_k5 = [w for w in cns if sum(A[w][u] for u in cns) == 4]
                if len(in_k5) != 5:
                    return None
                clq = frozenset([i, j] + in_k5)
                if len(clq) != 7:
                    return None
                cliques.add(clq)
    cliques = sorted(cliques, key=lambda c: sorted(c))
    if len(cliques) != 8:
        return None
    # Each vertex must lie in exactly 2 of the 8 cliques
    phi = []
    for v in range(n):
        owners = tuple(ci for ci, c in enumerate(cliques) if v in c)
        if len(owners) != 2:
            return None
        phi.append(owners)
    if len(set(phi)) != 28:
        return None
    # Verify exact adjacency preservation
    for i in range(n):
        for j in range(n):
            exp = 1 if (i != j and len(set(phi[i]) & set(phi[j])) == 1) else 0
            if A[i][j] != exp:
                return None
    return phi

def make_higman_sims_and_gewirtz():
    """Construct the unique Higman-Sims SRG(100,22,0,6) and Gewirtz SRG(56,10,0,2)
    via PG(2,4) and an SL(3,4)-orbit of 56 hyperovals forming S(3,6,22)."""
    add = [[i ^ j for j in range(4)] for i in range(4)]
    mul = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
    pts = [(x, y, z) for x in range(4) for y in range(4) for z in range(4)
           if (x, y, z) != (0, 0, 0) and (x or y or z) == 1]
    assert len(pts) == 21
    lines = [frozenset(i for i, (x, y, z) in enumerate(pts)
                       if add[add[mul[a][x]][mul[b][y]]][mul[c][z]] == 0)
             for a, b, c in pts]
    base4 = {pts.index(p) for p in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]}
    secants = set().union(*(L for L in lines if len(L & base4) >= 2))
    h0 = frozenset(base4 | {i for i in range(21) if i not in secants})
    assert len(h0) == 6
    p2i = {p: i for i, p in enumerate(pts)}
    def apply_mat(M, pt):
        x, y, z = pt
        nx = add[add[mul[M[0][0]][x]][mul[M[0][1]][y]]][mul[M[0][2]][z]]
        ny = add[add[mul[M[1][0]][x]][mul[M[1][1]][y]]][mul[M[1][2]][z]]
        nz = add[add[mul[M[2][0]][x]][mul[M[2][1]][y]]][mul[M[2][2]][z]]
        inv = {1: 1, 2: 3, 3: 2}[nx or ny or nz]
        return (mul[nx][inv], mul[ny][inv], mul[nz][inv])
    gens = [
        [[1, 1, 0], [0, 1, 0], [0, 0, 1]],
        [[1, 2, 0], [0, 1, 0], [0, 0, 1]],
        [[1, 0, 0], [1, 1, 0], [0, 0, 1]],
        [[1, 0, 0], [0, 1, 1], [0, 0, 1]],
        [[0, 1, 0], [0, 0, 1], [1, 0, 0]],
        [[2, 0, 0], [0, 3, 0], [0, 0, 1]],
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
    assert len(orbit) == 56
    blocks = [L | {21} for L in lines] + sorted(orbit, key=lambda b: sorted(b))
    HS = [[0] * 100 for _ in range(100)]
    for p in range(22):
        HS[0][1 + p] = HS[1 + p][0] = 1
    for bi, B in enumerate(blocks):
        for p in B:
            HS[1 + p][23 + bi] = HS[23 + bi][1 + p] = 1
        for bj in range(bi + 1, 77):
            if B.isdisjoint(blocks[bj]):
                HS[23 + bi][23 + bj] = HS[23 + bj][23 + bi] = 1
    Gew = [[HS[44 + i][44 + j] for j in range(56)] for i in range(56)]
    assert check_srg(HS) == (100, 22, 0, 6)
    assert check_srg(Gew) == (56, 10, 0, 2)
    return HS, Gew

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
