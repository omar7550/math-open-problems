"""Exact-integer verification suite for volume sampling vs. optimal CSSP.

Verifies Theorems 1--4 and their supporting algebraic identities, witnesses,
and polynomial positivity certificates using purely exact integer, rational-pair,
and Q(sqrt(5)) arithmetic (zero imports, zero floats, zero true-division `/`
operators, zero assert statements).
"""


def _fail(msg):
    raise RuntimeError("VERIFICATION FAILURE: " + msg)


def _gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def _comb(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    i = 1
    while i <= k:
        num = num * (n - k + i)
        den = den * i
        i += 1
    return num // den


def _combinations(items, k):
    n = len(items)
    if k == 0:
        return [()]
    if k > n or k < 0:
        return []
    out = []

    def rec(start, cur):
        if len(cur) == k:
            out.append(tuple(cur))
            return
        limit = n - (k - len(cur)) + 1
        i = start
        while i < limit:
            cur.append(items[i])
            rec(i + 1, cur)
            cur.pop()
            i += 1

    rec(0, [])
    return out


# ---------------------------------------------------------------------------
# Exact rational arithmetic: pairs (num, den) with den > 0 and gcd(|num|,den)=1
# ---------------------------------------------------------------------------

def q_norm(num, den):
    if den == 0:
        _fail("Zero denominator in rational number")
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = _gcd(num, den)
    return (num // g, den // g)


def q_int(n):
    return (n, 1)


def q_add(a, b):
    return q_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_norm(a[0] * b[0], a[1] * b[1])


def q_div(a, b):
    if b[0] == 0:
        _fail("Division by zero rational")
    return q_norm(a[0] * b[1], a[1] * b[0])


def q_eq(a, b):
    return a[0] * b[1] == b[0] * a[1]


def q_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def q_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def q_ge(a, b):
    return a[0] * b[1] >= b[0] * a[1]


# ---------------------------------------------------------------------------
# Exact rational linear algebra: matrix multiply, trace, determinant, inverse
# ---------------------------------------------------------------------------

def mat_mul(A, B):
    r = len(A)
    m = len(B)
    c = len(B[0])
    out = []
    i = 0
    while i < r:
        row = []
        j = 0
        while j < c:
            s = (0, 1)
            t = 0
            while t < m:
                s = q_add(s, q_mul(A[i][t], B[t][j]))
                t += 1
            row.append(s)
            j += 1
        out.append(row)
        i += 1
    return out


def mat_transpose(A):
    r = len(A)
    c = len(A[0])
    out = []
    j = 0
    while j < c:
        row = []
        i = 0
        while i < r:
            row.append(A[i][j])
            i += 1
        out.append(row)
        j += 1
    return out


def mat_trace(A):
    s = (0, 1)
    i = 0
    while i < len(A):
        s = q_add(s, A[i][i])
        i += 1
    return s


def mat_submatrix(A, rows, cols):
    out = []
    for r in rows:
        row = []
        for c in cols:
            row.append(A[r][c])
        out.append(row)
    return out


def mat_det(M):
    n = len(M)
    if n == 0:
        return (1, 1)
    A = [row[:] for row in M]
    sign = 1
    col = 0
    while col < n:
        piv = col
        while piv < n and A[piv][col][0] == 0:
            piv += 1
        if piv == n:
            return (0, 1)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            sign = -sign
        pv = A[col][col]
        row = col + 1
        while row < n:
            if A[row][col][0] != 0:
                fac = q_div(A[row][col], pv)
                j = col
                while j < n:
                    A[row][j] = q_sub(A[row][j], q_mul(fac, A[col][j]))
                    j += 1
            row += 1
        col += 1
    prod = (sign, 1)
    i = 0
    while i < n:
        prod = q_mul(prod, A[i][i])
        i += 1
    return prod


def mat_inv(M):
    n = len(M)
    A = []
    i = 0
    while i < n:
        row = M[i][:]
        j = 0
        while j < n:
            row.append((1, 1) if i == j else (0, 1))
            j += 1
        A.append(row)
        i += 1
    col = 0
    while col < n:
        piv = col
        while piv < n and A[piv][col][0] == 0:
            piv += 1
        if piv == n:
            _fail("Singular matrix in mat_inv")
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        j = 0
        while j < 2 * n:
            A[col][j] = q_div(A[col][j], pv)
            j += 1
        row = 0
        while row < n:
            if row != col and A[row][col][0] != 0:
                fac = A[row][col]
                j = 0
                while j < 2 * n:
                    A[row][j] = q_sub(A[row][j], q_mul(fac, A[col][j]))
                    j += 1
            row += 1
        col += 1
    return [A[r][n:] for r in range(n)]


def elem_sym_q(vals):
    poly = [(1, 1)]
    for v in vals:
        nxt = [(0, 1)] * (len(poly) + 1)
        i = 0
        while i < len(poly):
            nxt[i] = q_add(nxt[i], poly[i])
            nxt[i + 1] = q_add(nxt[i + 1], q_mul(poly[i], v))
            i += 1
        poly = nxt
    return poly


def y_k_exact(lam_q, k):
    e = elem_sym_q(lam_q)
    return q_mul(q_int(k + 1), q_div(e[k + 1], e[k]))


def nystrom_err_exact(K, K2, trK, idx):
    sub = mat_submatrix(K, idx, idx)
    sub2 = mat_submatrix(K2, idx, idx)
    sub_inv = mat_inv(sub)
    return q_sub(trK, mat_trace(mat_mul(sub_inv, sub2)))


def rational_householder(u):
    # Q = I - 2 u u^T / (u^T u)
    n = len(u)
    norm2 = 0
    for x in u:
        norm2 += x * x
    if norm2 == 0:
        _fail("Zero Householder vector")
    Q = []
    i = 0
    while i < n:
        row = []
        j = 0
        while j < n:
            num = (norm2 if i == j else 0) - 2 * u[i] * u[j]
            row.append(q_norm(num, norm2))
            j += 1
        Q.append(row)
        i += 1
    return Q


def hadamard_4():
    H = [
        [1, 1, 1, 1],
        [1, -1, 1, -1],
        [1, 1, -1, -1],
        [1, -1, -1, 1],
    ]
    return [[q_norm(x, 2) for x in row] for row in H]


def conjugate_diag(V, lam_q):
    n = len(lam_q)
    D = [[lam_q[i] if i == j else (0, 1) for j in range(n)] for i in range(n)]
    return mat_mul(mat_mul(mat_transpose(V), D), V)


# ---------------------------------------------------------------------------
# Exact Q(sqrt(5)) arithmetic: triples (a, b, d) representing (a + b*sqrt(5))/d
# ---------------------------------------------------------------------------

def s5_norm(a, b, d):
    if d == 0:
        _fail("Zero denominator in Q(sqrt(5))")
    if d < 0:
        a, b, d = -a, -b, -d
    if a == 0 and b == 0:
        return (0, 0, 1)
    g = _gcd(_gcd(a, b), d)
    return (a // g, b // g, d // g)


def s5_add(x, y):
    return s5_norm(x[0] * y[2] + y[0] * x[2], x[1] * y[2] + y[1] * x[2], x[2] * y[2])


def s5_sub(x, y):
    return s5_norm(x[0] * y[2] - y[0] * x[2], x[1] * y[2] - y[1] * x[2], x[2] * y[2])


def s5_mul(x, y):
    a = x[0] * y[0] + 5 * x[1] * y[1]
    b = x[0] * y[1] + x[1] * y[0]
    return s5_norm(a, b, x[2] * y[2])


def s5_inv(x):
    # (d * (a - b sqrt(5))) / (a^2 - 5 b^2)
    denom = x[0] * x[0] - 5 * x[1] * x[1]
    if denom == 0:
        _fail("Division by zero in Q(sqrt(5))")
    return s5_norm(x[0] * x[2], -x[1] * x[2], denom)


def s5_div(x, y):
    return s5_mul(x, s5_inv(y))


def s5_eq(x, y):
    return x[0] * y[2] == y[0] * x[2] and x[1] * y[2] == y[1] * x[2]


# ---------------------------------------------------------------------------
# Suite 1: Theorem 1 (k=1, k=n-1, rank-1 & corank-1 spikes)
# ---------------------------------------------------------------------------

def verify_suite_1():
    # 1A. k=1 and k=n-1 exact equality on Hadamard H_4 for arbitrary 4-spectra
    V4 = hadamard_4()
    test_spectra = [
        [1, 2, 5, 17],
        [3, 7, 11, 29],
        [1, 10, 100, 1000],
    ]
    for spec in test_spectra:
        lam_q = [q_int(x) for x in spec]
        K = conjugate_diag(V4, lam_q)
        K2 = mat_mul(K, K)
        trK = mat_trace(K)
        y1 = y_k_exact(lam_q, 1)
        y3 = y_k_exact(lam_q, 3)
        # Check k=1: every singleton has error exactly y_1(lambda)
        for j in range(4):
            e1 = nystrom_err_exact(K, K2, trK, (j,))
            if not q_eq(e1, y1):
                _fail("Suite 1A: k=1 Hadamard equality failed")
        # Check k=3 (n-1): every 3-subset has error exactly y_3(lambda)
        for idx in _combinations([0, 1, 2, 3], 3):
            e3 = nystrom_err_exact(K, K2, trK, idx)
            if not q_eq(e3, y3):
                _fail("Suite 1A: k=n-1 Hadamard equality failed")
        # Also verify Lemma 1(b): E_K(I) = Tr((L_{J,J})^{-1}) for all k=2 subsets
        L = mat_inv(K)
        for idx in _combinations([0, 1, 2, 3], 2):
            comp = tuple(i for i in range(4) if i not in idx)
            e_dir = nystrom_err_exact(K, K2, trK, idx)
            e_inv = mat_trace(mat_inv(mat_submatrix(L, comp, comp)))
            if not q_eq(e_dir, e_inv):
                _fail("Suite 1A: Lemma 1(b) Schur-complement identity failed")

    # 1B. Rank-1 and corank-1 spikes: S_n-invariant matrix achieves exact y_k for ALL k
    for n in [4, 5]:
        for Lam, mu in [(25, 1), (1, 19), (100, 3)]:
            # K = mu I + (Lam - mu)/n * 1 1^T has spectrum (Lam, mu, ..., mu)
            K = []
            for i in range(n):
                row = []
                for j in range(n):
                    val = q_add(q_int(mu) if i == j else (0, 1), q_norm(Lam - mu, n))
                    row.append(val)
                K.append(row)
            K2 = mat_mul(K, K)
            trK = mat_trace(K)
            lam_q = [q_int(Lam)] + [q_int(mu)] * (n - 1)
            for k in range(1, n):
                yk = y_k_exact(lam_q, k)
                for idx in _combinations(list(range(n)), k):
                    ek = nystrom_err_exact(K, K2, trK, idx)
                    if not q_eq(ek, yk):
                        _fail("Suite 1B: rank-1/corank-1 spike equality failed")
    return "Suite 1 (Theorem 1 equality regimes & Lemma 1): PASS"


# ---------------------------------------------------------------------------
# Suite 2: Theorem 2 (Block Schur-Horn + binomial Bernstein positivity)
# ---------------------------------------------------------------------------

def verify_suite_2():
    # 2A. Exact integer verification of binomial positivity in Lemma 4 (Step 4)
    # for all 0 <= r <= 25, 1 <= m <= 25, 0 <= j <= m
    checked_triples = 0
    for r in range(0, 26):
        for m in range(1, 26):
            def A_c(j):
                return _comb(r + 1, r - j) * _comb(m - 1, j)

            def B_c(j):
                return _comb(r + 1, r + 1 - j) * _comb(m - 1, j)

            def C_c(j):
                return _comb(r + 1, r + 2 - j) * _comb(m - 1, j)

            for j in range(0, m + 1):
                # (i) 2*a1 - Q(0) - ((r+1)/(r+2)) Q(1) = m A + m(m-1) c A - (r+1) B
                rem_j = m * A_c(j) + m * (m - 1) * A_c(j - 1) - (r + 1) * B_c(j)
                if rem_j < 0:
                    _fail("Suite 2A: 2*a1 remainder negative")
                # (ii) Q(1)/(r+2)
                q1_j = (
                    m * (A_c(j) + B_c(j))
                    + m * (m - 1) * (A_c(j - 1) + B_c(j - 1))
                    - (r + 1 + m) * (B_c(j) + C_c(j))
                )
                if q1_j < 0:
                    _fail("Suite 2A: Q(1) coefficient negative")
                # (iii) Q(0) for r >= 1, m >= 3
                if r >= 1 and m >= 3:
                    q0_j = (
                        m * (r + 2) * A_c(j)
                        + m * (m - 1) * (r + 1) * A_c(j - 1)
                        - (r + 1 + m) * (r + 1) * B_c(j)
                    )
                    if q0_j < 0:
                        _fail("Suite 2A: Q(0) coefficient negative for r>=1, m>=3")
                checked_triples += 1

    # 2B. Constructive block Schur-Horn matrix K = K_1 + diag(lam_{k+2..n})
    # using H_4 for k=3 (k+1=4) and n in {5, 6}
    V4 = hadamard_4()
    for spec in [
        [100, 100, 100, 10, 5],
        [50, 20, 15, 10, 8, 2],
        [1000, 1000, 1000, 1, 1, 1],
    ]:
        n = len(spec)
        k = 3
        lam_q = [q_int(x) for x in spec]
        K1 = conjugate_diag(V4, lam_q[:4])
        # Build block diagonal K = K1 (+) diag(lam_q[4:])
        K = [[(0, 1) for _ in range(n)] for _ in range(n)]
        for i in range(4):
            for j in range(4):
                K[i][j] = K1[i][j]
        for i in range(4, n):
            K[i][i] = lam_q[i]
        K2 = mat_mul(K, K)
        trK = mat_trace(K)
        # Theoretical B(lam, k) = (k+1)/sum_{i=1}^{k+1} lam_i^{-1} + sum_{j=k+2}^n lam_j
        inv_sum = (0, 1)
        for i in range(k + 1):
            inv_sum = q_add(inv_sum, q_div((1, 1), lam_q[i]))
        mu_star = q_div(q_int(k + 1), inv_sum)
        tail = (0, 1)
        for j in range(k + 1, n):
            tail = q_add(tail, lam_q[j])
        B_val = q_add(mu_star, tail)
        yk = y_k_exact(lam_q, k)
        rhs = q_mul(q_norm(n, (k + 1) * (n - k)), yk)
        # Check B_val >= (n / ((k+1)(n-k))) y_k
        if not q_ge(B_val, rhs):
            _fail("Suite 2B: Lemma 4 inequality failed")
        # Check min_{|I|=k} E_K(I) == B_val exactly
        min_err = None
        for idx in _combinations(list(range(n)), k):
            e = nystrom_err_exact(K, K2, trK, idx)
            if min_err is None or q_lt(e, min_err):
                min_err = e
        if not q_eq(min_err, B_val):
            _fail("Suite 2B: block Schur-Horn minimum did not equal B(lambda, k)")

    return "Suite 2 (Theorem 2 block Schur-Horn & " + str(checked_triples) + " exact binomial certificates): PASS"


# ---------------------------------------------------------------------------
# Suite 3: Theorem 3 (Golden-ratio M(4,2)=3+sqrt(5), MaxVol+1-swap, simplex)
# ---------------------------------------------------------------------------

def verify_suite_3():
    # 3A. Exact Q(sqrt(5)) verification of the golden-ratio lower-bound witness W*
    # for M(4,2) >= 3 + sqrt(5). While off-diagonal entries like <w_1, w_2> = c/phi
    # involve sqrt(sqrt(5) - 2), the diagonal entries p_i = ||w_i||^2 and all squared
    # pairwise inner products <w_i, w_j>^2 lie strictly inside Q(sqrt(5)), so every
    # 2x2 Gram trace p_i + p_j and determinant p_i p_j - <w_i, w_j>^2 is exact in Q(sqrt(5)).
    #   w1=(c, 1/sqrt(2)), w2=(1/phi, 0), w3=(-c, 1/sqrt(2)), w4=(1/phi, 0)
    #   with c^2 = (sqrt(5) - 2)/2, 1/phi^2 = (3 - sqrt(5))/2.
    #   p_1 = p_3 = 1/phi = (-1 + sqrt(5))/2, p_2 = p_4 = 1/phi^2 = (3 - sqrt(5))/2
    #   <w_1, w_3> = -c^2 + 1/2 = (3 - sqrt(5))/2, <w_2, w_4> = 1/phi^2
    #   <w_1, w_2>^2 = <w_1, w_4>^2 = <w_3, w_2>^2 = <w_3, w_4>^2 = c^2 / phi^2
    #   (W*^T W*)_{11} = 2 c^2 + 2 / phi^2 = 1, (W*^T W*)_{22} = 1, (W*^T W*)_{12} = 0.
    c2 = s5_norm(-2, 1, 2)          # (sqrt(5) - 2) / 2
    inv_phi = s5_norm(-1, 1, 2)     # (sqrt(5) - 1) / 2
    inv_phi2 = s5_norm(3, -1, 2)    # (3 - sqrt(5)) / 2
    one = s5_norm(1, 0, 1)
    half = s5_norm(1, 0, 2)
    zero = s5_norm(0, 0, 1)
    target_M = s5_norm(3, 1, 1)     # 3 + sqrt(5)

    # Verify (W*)^T W* = I_2
    wt_w_11 = s5_add(s5_mul(s5_norm(2, 0, 1), c2), s5_mul(s5_norm(2, 0, 1), inv_phi2))
    if not s5_eq(wt_w_11, one):
        _fail("Suite 3A: (W*)^T W* diagonal (1,1) != 1")
    # Verify p_1 = c^2 + 1/2 == 1/phi
    if not s5_eq(s5_add(c2, half), inv_phi):
        _fail("Suite 3A: p_1 != 1/phi")
    # Verify (1/phi)^2 == 1/phi^2
    if not s5_eq(s5_mul(inv_phi, inv_phi), inv_phi2):
        _fail("Suite 3A: (1/phi)^2 mismatch")

    p = [inv_phi, inv_phi2, inv_phi, inv_phi2]
    # Squared inner products <w_i, w_j>^2 in Q(sqrt(5))
    # <w_1, w_3> = -c^2 + 1/2
    ip13 = s5_sub(half, c2)
    ip_sq = {
        (0, 2): s5_mul(ip13, ip13),
        (1, 3): s5_mul(inv_phi2, inv_phi2),
        (0, 1): s5_mul(c2, inv_phi2),
        (0, 3): s5_mul(c2, inv_phi2),
        (1, 2): s5_mul(c2, inv_phi2),
        (2, 3): s5_mul(c2, inv_phi2),
    }
    det_sum = zero
    for (i, j), g2 in ip_sq.items():
        d_ij = s5_sub(s5_mul(p[i], p[j]), g2)
        det_sum = s5_add(det_sum, d_ij)
        if (i, j) == (1, 3):
            if not s5_eq(d_ij, zero):
                _fail("Suite 3A: det(G_{1,3}) != 0")
        else:
            tr_inv = s5_div(s5_add(p[i], p[j]), d_ij)
            if not s5_eq(tr_inv, target_M):
                _fail("Suite 3A: Tr(G_{ij}^{-1}) != 3 + sqrt(5)")
    if not s5_eq(det_sum, one):
        _fail("Suite 3A: Cauchy-Binet determinant sum != 1")

    # Also verify exact finite-Lambda formula at Lambda = 100 on W* in Q(sqrt(5)):
    # err(I) = sum_{a=1}^2 Lam / (1 + (Lam-1) s_a) = Lam * (2 + (Lam-1) Tr(G)) / (1 + (Lam-1) Tr(G) + (Lam-1)^2 det(G))
    Lam = s5_norm(100, 0, 1)
    t = s5_norm(99, 0, 1)
    t2 = s5_mul(t, t)
    two = s5_norm(2, 0, 1)
    for (i, j), g2 in ip_sq.items():
        trG = s5_add(p[i], p[j])
        detG = s5_sub(s5_mul(p[i], p[j]), g2)
        num = s5_mul(Lam, s5_add(two, s5_mul(t, trG)))
        den = s5_add(s5_add(one, s5_mul(t, trG)), s5_mul(t2, detG))
        err_lam = s5_div(num, den)
        # Verify err_lam < 3 + sqrt(5) for all 5 nonsingular pairs (monotonicity in Lambda)
        if (i, j) != (1, 3):
            diff = s5_sub(target_M, err_lam)
            # diff = (a + b sqrt(5))/d > 0 iff (a > 0 and (b >= 0 or a^2 > 5 b^2)) or (b > 0 and 5 b^2 > a^2)
            a, b, _ = diff
            pos = (a >= 0 and b >= 0 and (a > 0 or b > 0)) or (a > 0 and b < 0 and a * a > 5 * b * b) or (a < 0 and b > 0 and 5 * b * b > a * a)
            if not pos:
                _fail("Suite 3A: finite-Lambda error did not stay below 3 + sqrt(5)")

    # 3A-bis. Independent exact rational verification of the finite-Lambda identity (5)
    # against direct Nystrom residuals on a rational rank-2 projector P = W W^T in St(2,4)
    # that includes singular 2x2 submatrices (pairs (0,1) and (2,3) have det = 0).
    # P = block_diag((1/2) J_2, (1/2) J_2) satisfies P^2 = P = P^T, Tr(P) = 2.
    P_rat = [
        [q_norm(1, 2), q_norm(1, 2), (0, 1), (0, 1)],
        [q_norm(1, 2), q_norm(1, 2), (0, 1), (0, 1)],
        [(0, 1), (0, 1), q_norm(1, 2), q_norm(1, 2)],
        [(0, 1), (0, 1), q_norm(1, 2), q_norm(1, 2)],
    ]
    for Lam_int in [1, 7, 100]:
        t_q = q_int(Lam_int - 1)
        Lam_q = q_int(Lam_int)
        K_lam = [
            [q_add((1, 1) if i == j else (0, 1), q_mul(t_q, P_rat[i][j])) for j in range(4)]
            for i in range(4)
        ]
        K2_lam = mat_mul(K_lam, K_lam)
        trK_lam = mat_trace(K_lam)
        for idx in _combinations([0, 1, 2, 3], 2):
            e_dir = nystrom_err_exact(K_lam, K2_lam, trK_lam, idx)
            # Formula (5) for n=4, k=2: Lam * (2 + t Tr(P_{I,I})) / (1 + t Tr(P_{I,I}) + t^2 det(P_{I,I}))
            Psub = mat_submatrix(P_rat, idx, idx)
            trP = mat_trace(Psub)
            detP = mat_det(Psub)
            num_f = q_mul(Lam_q, q_add(q_int(2), q_mul(t_q, trP)))
            den_f = q_add(q_add((1, 1), q_mul(t_q, trP)), q_mul(q_mul(t_q, t_q), detP))
            e_form = q_div(num_f, den_f)
            if not q_eq(e_dir, e_form):
                _fail("Suite 3A-bis: finite-Lambda formula (5) mismatch against direct Nystrom residual")

    # 3B. Exact integer verification of Theorem 3(b) polynomial bounds for 2 <= k, m <= 25
    for k in range(2, 26):
        for m in range(2, 26):
            B_lin = 6 * k * m - 5 * k - 5 * m + 6
            C_con = k * m * (k - 1) * (m - 1)
            if not (B_lin < 6 * k * m):
                _fail("Suite 3B: B_lin >= 6km")
            # 36 * P((k-1)(m-1)/6) > 0
            u = (k - 1) * (m - 1)
            p_low_36 = u * u - 6 * B_lin * u + 36 * C_con
            if not (p_low_36 > 0):
                _fail("Suite 3B: P((k-1)(m-1)/6) <= 0")
            # P((k-1)(m-1)) < 0
            p_high = u * u - B_lin * u + C_con
            if not (p_high < 0):
                _fail("Suite 3B: P((k-1)(m-1)) >= 0")
            # Derivative numerator of h(delta): C_con - km(B_lin - km) < 0
            h_num = C_con - k * m * (B_lin - k * m)
            if h_num != -k * m * (4 * u + 1) or not (h_num < 0):
                _fail("Suite 3B: h'(delta) numerator identity failed")

    # 3C. Exact rational verification of Lemma 5 (1-swap identity) on explicit rational B
    B_rat = [
        [q_norm(1, 2), q_norm(-2, 3), q_norm(1, 4)],
        [q_norm(3, 5), q_norm(1, 2), q_norm(-1, 3)],
    ]
    m_b, k_b = 2, 3
    C_mat = [[(1, 1) if i == j else (0, 1) for j in range(k_b)] for i in range(k_b)] + B_rat
    Phi0 = mat_trace(mat_mul(mat_transpose(C_mat), C_mat))
    BBtB = mat_mul(mat_mul(B_rat, mat_transpose(B_rat)), B_rat)
    for i in range(m_b):
        for j in range(k_b):
            bij = B_rat[i][j]
            idx = list(range(k_b))
            idx[j] = k_b + i
            Csub = [C_mat[r] for r in idx]
            Cnew = mat_mul(C_mat, mat_inv(Csub))
            Phi1 = mat_trace(mat_mul(mat_transpose(Cnew), Cnew))
            lhs = q_mul(q_mul(bij, bij), q_sub(Phi1, Phi0))
            col_sq = (1, 1)
            for r in range(m_b):
                col_sq = q_add(col_sq, q_mul(B_rat[r][j], B_rat[r][j]))
            row_sq = (1, 1)
            for c in range(k_b):
                row_sq = q_add(row_sq, q_mul(B_rat[i][c], B_rat[i][c]))
            rhs = q_add(
                q_sub(q_mul(q_int(-2), q_mul(bij, bij)), q_mul(q_int(2), q_mul(bij, BBtB[i][j]))),
                q_mul(col_sq, row_sq),
            )
            if not q_eq(lhs, rhs):
                _fail("Suite 3C: Lemma 5 1-swap identity mismatch")

    # 3D. Exact rational verification of Theorem 3(c) repeated regular simplex:
    # W_I W_I^T = (1/r)(I_k - (1/(k+1)) 1 1^T) has exact inverse trace 2 r k!
    for k, r in [(2, 2), (2, 3), (3, 2), (4, 2)]:
        G = []
        for i in range(k):
            row = []
            for j in range(k):
                val = q_norm((k + 1) if i == j else 0, r * (k + 1))
                val = q_sub(val, q_norm(1, r * (k + 1)))
                row.append(val)
            G.append(row)
        tr_inv = mat_trace(mat_inv(G))
        if not q_eq(tr_inv, q_int(2 * r * k)):
            _fail("Suite 3D: repeated simplex inverse trace != 2rk")

    return "Suite 3 (Theorem 3 golden-ratio M(4,2), MaxVol+1-swap certificates, repeated simplex): PASS"


# ---------------------------------------------------------------------------
# Suite 4: Theorem 4 (Exact k-DPP variance, Frobenius error, universal bound)
# ---------------------------------------------------------------------------

def verify_suite_4():
    test_cases = [
        (4, 1, [10, 4, 2, 1], [1, 2, -1, 3]),
        (4, 2, [10, 4, 2, 1], [1, 2, -1, 3]),
        (4, 2, [50, 50, 1, 1], [2, -1, 3, 1]),
        (4, 3, [10, 4, 2, 1], [1, 2, -1, 3]),
        (5, 2, [12, 7, 3, 2, 1], [1, -2, 1, 3, -1]),
        (5, 3, [12, 7, 3, 2, 1], [1, -2, 1, 3, -1]),
    ]
    for n, k, spec, u_vec in test_cases:
        lam_q = [q_int(x) for x in spec]
        e = elem_sym_q(lam_q)
        ek = e[k]
        ek1 = e[k + 1]
        ek2 = e[k + 2] if k + 2 <= n else (0, 1)
        yk = y_k_exact(lam_q, k)
        trK_spec = e[1]

        # Closed-form diagonal benchmarks
        frob_diag = q_div(q_sub(q_mul(e[1], ek1), q_mul(q_int(k + 2), ek2)), ek)
        var_diag = q_sub(
            q_div(q_add(q_mul(e[1], ek1), q_mul(q_int(k * (k + 2)), ek2)), ek),
            q_mul(yk, yk),
        )
        # Universal upper bound: y_k * (Tr(K) - y_k) / (k + 1)
        var_univ = q_div(q_mul(yk, q_sub(trK_spec, yk)), q_int(k + 1))
        if not q_le(var_diag, var_univ):
            _fail("Suite 4: universal variance bound violated")

        # Verify on BOTH diagonal K_diag and rotated non-diagonal K_rot = Q^T diag(lam) Q
        Q_rot = rational_householder(u_vec)
        I_n = [[(1, 1) if i == j else (0, 1) for j in range(n)] for i in range(n)]
        for is_diag, V in [(True, I_n), (False, Q_rot)]:
            K = conjugate_diag(V, lam_q)
            K2 = mat_mul(K, K)
            K3 = mat_mul(K2, K)
            trK = mat_trace(K)

            Z = (0, 1)
            sum_e1 = (0, 1)
            sum_e2 = (0, 1)
            sum_frob = (0, 1)
            sum_def = (0, 1)

            for idx in _combinations(list(range(n)), k):
                sub = mat_submatrix(K, idx, idx)
                d = mat_det(sub)
                sub_inv = mat_inv(sub)
                sub2 = mat_submatrix(K2, idx, idx)
                sub3 = mat_submatrix(K3, idx, idx)

                Kinv_K2 = mat_mul(sub_inv, sub2)
                Kinv_K3 = mat_mul(sub_inv, sub3)
                err = q_sub(trK, mat_trace(Kinv_K2))

                # Exact Frobenius norm squared of R_I = K - K_{:,I} K_{I,I}^{-1} K_{I,:}
                K_col = mat_submatrix(K, list(range(n)), idx)
                K_row = mat_submatrix(K, idx, list(range(n)))
                approx = mat_mul(mat_mul(K_col, sub_inv), K_row)
                frob2 = (0, 1)
                for a in range(n):
                    for b in range(n):
                        diff = q_sub(K[a][b], approx[a][b])
                        frob2 = q_add(frob2, q_mul(diff, diff))

                # Deficit ||P_{I^perp} K P_I||_F^2 = Tr(K_{I,I}^{-1} (K^3)_{I,I}) - Tr((K_{I,I}^{-1} (K^2)_{I,I})^2)
                deficit = q_sub(mat_trace(Kinv_K3), mat_trace(mat_mul(Kinv_K2, Kinv_K2)))
                if q_lt(deficit, (0, 1)):
                    _fail("Suite 4: negative projection deficit")

                Z = q_add(Z, d)
                sum_e1 = q_add(sum_e1, q_mul(d, err))
                sum_e2 = q_add(sum_e2, q_mul(d, q_mul(err, err)))
                sum_frob = q_add(sum_frob, q_mul(d, frob2))
                sum_def = q_add(sum_def, q_mul(d, deficit))

            if not q_eq(Z, ek):
                _fail("Suite 4: partition function Z != e_k(lambda)")
            E1 = q_div(sum_e1, Z)
            if not q_eq(E1, yk):
                _fail("Suite 4: E[err] != y_k(lambda)")
            E_frob = q_div(sum_frob, Z)
            E_def = q_div(sum_def, Z)
            Var_exact = q_sub(q_div(sum_e2, Z), q_mul(E1, E1))

            if not q_eq(E_frob, q_sub(frob_diag, E_def)):
                _fail("Suite 4: Theorem 4(a) exact Frobenius identity failed")
            if not q_eq(Var_exact, q_sub(var_diag, E_def)):
                _fail("Suite 4: Theorem 4(b) exact variance identity failed")
            if is_diag:
                if not q_eq(E_def, (0, 1)):
                    _fail("Suite 4: diagonal matrix should have zero deficit")
            else:
                if not q_lt((0, 1), E_def):
                    _fail("Suite 4: non-diagonal matrix should have strictly positive deficit")

    return "Suite 4 (Theorem 4 exact variance, Frobenius identity, diagonal maximality): PASS"


def main():
    results = [
        verify_suite_1(),
        verify_suite_2(),
        verify_suite_3(),
        verify_suite_4(),
    ]
    for line in results:
        print(line)
    print("ALL VERIFICATION SUITES PASSED (EXACT ARITHMETIC, ZERO FLOATS).")


if __name__ == "__main__":
    main()
