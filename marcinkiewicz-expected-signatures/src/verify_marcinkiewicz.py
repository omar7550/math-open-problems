"""Exact integer verification suite for:
'Unitary-Coupled Spectral Obstructions and the Marcinkiewicz Conjecture
for Expected Signatures'.

Uses only pure built-in Python integers (zero imports, zero floating-point
arithmetic, zero true-division operators, and zero assert statements).
"""


def fail(msg):
    raise RuntimeError("VERIFICATION FAILED: " + msg)


# ---------------------------------------------------------------------------
# Exact integer and Gaussian-integer (re, im) matrix utilities
# ---------------------------------------------------------------------------

def gi_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gi_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def gi_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gi_conj(a):
    return (a[0], -a[1])


def mat_zero_int(n):
    return [[0 for _ in range(n)] for _ in range(n)]


def mat_id_int(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def mat_add_int(A, B):
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]


def mat_sub_int(A, B):
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]


def mat_scale_int(c, A):
    n = len(A)
    return [[c * A[i][j] for j in range(n)] for i in range(n)]


def mat_mul_int(A, B):
    n = len(A)
    C = mat_zero_int(n)
    for i in range(n):
        row_i = A[i]
        res_i = C[i]
        for k in range(n):
            aik = row_i[k]
            if aik:
                row_k = B[k]
                for j in range(n):
                    res_i[j] += aik * row_k[j]
    return C


def mat_comm_int(A, B):
    return mat_sub_int(mat_mul_int(A, B), mat_mul_int(B, A))


def mat_trace_int(A):
    return sum(A[i][i] for i in range(len(A)))


def mat_zero_gi(n):
    return [[(0, 0) for _ in range(n)] for _ in range(n)]


def mat_id_gi(n):
    return [[(1, 0) if i == j else (0, 0) for j in range(n)] for i in range(n)]


def mat_add_gi(A, B):
    n = len(A)
    return [[gi_add(A[i][j], B[i][j]) for j in range(n)] for i in range(n)]


def mat_sub_gi(A, B):
    n = len(A)
    return [[gi_sub(A[i][j], B[i][j]) for j in range(n)] for i in range(n)]


def mat_scale_gi(c, A):
    n = len(A)
    return [[gi_mul(c, A[i][j]) for j in range(n)] for i in range(n)]


def mat_mul_gi(A, B):
    n = len(A)
    C = mat_zero_gi(n)
    for i in range(n):
        for k in range(n):
            aik = A[i][k]
            if aik != (0, 0):
                for j in range(n):
                    C[i][j] = gi_add(C[i][j], gi_mul(aik, B[k][j]))
    return C


def mat_comm_gi(A, B):
    return mat_sub_gi(mat_mul_gi(A, B), mat_mul_gi(B, A))


def mat_adj_gi(A):
    n = len(A)
    return [[gi_conj(A[j][i]) for j in range(n)] for i in range(n)]


def kron_int(A, B):
    na = len(A)
    nb = len(B)
    C = mat_zero_int(na * nb)
    for ia in range(na):
        for ja in range(na):
            a = A[ia][ja]
            if a:
                for ib in range(nb):
                    for jb in range(nb):
                        C[ia * nb + ib][ja * nb + jb] = a * B[ib][jb]
    return C


def factorial(n):
    res = 1
    for k in range(2, n + 1):
        res *= k
    return res


def comb(n, k):
    if k < 0 or k > n:
        return 0
    return factorial(n) // (factorial(k) * factorial(n - k))


def permutations(seq):
    items = list(seq)
    if len(items) <= 1:
        yield tuple(items)
        return
    for i in range(len(items)):
        head = items[i]
        rest = items[:i] + items[i + 1:]
        for p in permutations(rest):
            yield (head,) + p


# ---------------------------------------------------------------------------
# Suite 1: Cyclic-Shift Non-Nilpotency Lemma (Lemma 2.2)
# ---------------------------------------------------------------------------

def build_cyclic_matrices(d, word):
    m = len(word)
    n = 2 * m
    doubled = list(word) + list(word)
    mats = [mat_zero_int(n) for _ in range(d)]
    for k in range(n):
        mats[doubled[k]][k][(k + 1) % n] = 1
    return mats


def eval_nc_poly(poly_terms, mats):
    n = len(mats[0])
    total = mat_zero_int(n)
    for word, coeff in poly_terms.items():
        prod = mat_id_int(n)
        for ch in word:
            prod = mat_mul_int(prod, mats[ch])
        total = mat_add_int(total, mat_scale_int(coeff, prod))
    return total


def verify_suite_1_cyclic_shift():
    # Each entry: (name, d, word_dict, chosen_word)
    cases = [
        (
            "[e1, e2]",
            2,
            {(0, 1): 1, (1, 0): -1},
            (0, 1),
        ),
        (
            "[e1, [e1, e2]]",
            2,
            {(0, 0, 1): 1, (0, 1, 0): -2, (1, 0, 0): 1},
            (0, 0, 1),
        ),
        (
            "ad_{e1}^3(e2)",
            2,
            {(0, 0, 0, 1): 1, (0, 0, 1, 0): -3, (0, 1, 0, 0): 3, (1, 0, 0, 0): -1},
            (0, 0, 0, 1),
        ),
        (
            "[e1, e2]^2",
            2,
            {(0, 1, 0, 1): 1, (0, 1, 1, 0): -1, (1, 0, 0, 1): -1, (1, 0, 1, 0): 1},
            (0, 1, 0, 1),
        ),
        (
            "[e1, [e2, e3]] + 2[e2, [e3, e1]]",
            3,
            {
                (0, 1, 2): 1, (0, 2, 1): 1, (1, 2, 0): 1,
                (2, 1, 0): 1, (1, 0, 2): -2, (2, 0, 1): -2,
            },
            (0, 1, 2),
        ),
    ]

    for name, d, poly, w0 in cases:
        m = len(w0)
        mats = build_cyclic_matrices(d, w0)
        M = eval_nc_poly(poly, mats)
        tr1 = mat_trace_int(M)
        tr2 = mat_trace_int(mat_mul_int(M, M))
        expected_tr2 = 0
        for s in range(m):
            shift = w0[s:] + w0[:s]
            c = poly.get(shift, 0)
            expected_tr2 += 2 * c * c
        if tr1 != 0:
            fail("Suite 1: Tr(N0(Q)) != 0 for " + name)
        if tr2 != expected_tr2 or tr2 <= 0:
            fail("Suite 1: Tr(N0(Q)^2) mismatch for " + name)
    print("Suite 1 PASS: Cyclic-Shift Non-Nilpotency Lemma verified on 5 noncommutative polynomials.")


# ---------------------------------------------------------------------------
# Suite 2: Exact PBW Shift Identity (Lemma 2.1) & D_{N_alpha} = D_N
# ---------------------------------------------------------------------------

def sym_sum_int(factors):
    # Returns k! * Xi(factors[0] \odot ... \odot factors[k-1]) in exact integers
    k = len(factors)
    n = len(factors[0])
    total = mat_zero_int(n)
    for perm in permutations(range(k)):
        prod = mat_id_int(n)
        for idx in perm:
            prod = mat_mul_int(prod, factors[idx])
        total = mat_add_int(total, prod)
    return total


def verify_suite_2_pbw_and_invariance():
    # Part 2A: Exact integer PBW shift identity for Xi(e1^2 \odot e2 \odot [e1, e2])
    # Here m = 4, so 4! = 24 clears all denominators in every binomial term.
    N1 = [[1, 2, -1], [0, -1, 3], [2, 1, 0]]
    N2 = [[-2, 1, 0], [3, 0, -1], [1, -2, 2]]
    H = mat_comm_int(N1, N2)
    I3 = mat_id_int(3)

    for u1, u2 in [(1, -2), (-3, 4), (5, 7)]:
        M1 = mat_add_int(N1, mat_scale_int(u1, I3))
        M2 = mat_add_int(N2, mat_scale_int(u2, I3))
        if mat_comm_int(M1, M2) != H:
            fail("Suite 2A: Commutator not shift-invariant")
        lhs = sym_sum_int([M1, M1, M2, H])  # equals 24 * Xi(M1^2 M2 H)
        rhs = mat_zero_int(3)
        for j1 in range(3):
            for j2 in range(2):
                rem = [N1] * (2 - j1) + [N2] * (1 - j2) + [H]
                r = len(rem)
                scale = comb(2, j1) * comb(1, j2) * (u1 ** j1) * (u2 ** j2) * (24 // factorial(r))
                rhs = mat_add_int(rhs, mat_scale_int(scale, sym_sum_int(rem)))
        if lhs != rhs:
            fail("Suite 2A: PBW shift binomial expansion mismatch")

    # Part 2B: Exact Gaussian-integer invariance D_{N_alpha}(e_j)(T) == D_N(e_j)(T)
    Ng = [
        [(1, 2), (-1, 1), (0, -3)],
        [(2, -1), (3, 0), (1, 2)],
        [(-2, 0), (0, 1), (1, -1)],
    ]
    Tg = [
        [(2, 1), (0, -1), (3, 2)],
        [(-1, 3), (4, 0), (-2, 1)],
        [(1, -2), (2, 2), (0, 3)],
    ]
    I3g = mat_id_gi(3)
    for alpha in (-7, 3, 11):
        Ng_shift = mat_add_gi(Ng, mat_scale_gi((0, alpha), I3g))
        d_orig = mat_add_gi(mat_mul_gi(Ng, Tg), mat_mul_gi(Tg, mat_adj_gi(Ng)))
        d_shift = mat_add_gi(mat_mul_gi(Ng_shift, Tg), mat_mul_gi(Tg, mat_adj_gi(Ng_shift)))
        if d_orig != d_shift:
            fail("Suite 2B: D_{N_alpha} != D_N invariance failed")

    print("Suite 2 PASS: Exact PBW shift identity and D_{N_alpha} = D_N invariance verified.")


# ---------------------------------------------------------------------------
# Suite 3: Open Benchmark A = e1^2 - e2^2 [e1, e2]^2 (Example 6.1)
# ---------------------------------------------------------------------------

def verify_suite_3_benchmark_witness():
    N1 = [[0, 1], [0, 0]]
    N2 = [[0, 0], [1, 0]]
    I2 = mat_id_int(2)
    H = mat_comm_int(N1, N2)
    if H != [[1, 0], [0, -1]]:
        fail("Suite 3: [N1, N2] != diag(1, -1)")
    H2 = mat_mul_int(H, H)
    if H2 != I2:
        fail("Suite 3: [N1, N2]^2 != I2")
    if mat_mul_int(N1, N1) != mat_zero_int(2) or mat_mul_int(N2, N2) != mat_zero_int(2):
        fail("Suite 3: N1^2 or N2^2 != 0")

    # Verify Gaussian-integer shifted evaluation N_{(0,t)}(A) = t^2 I_2 - 2 i t N2
    N1g = [[(0, 0), (1, 0)], [(0, 0), (0, 0)]]
    N2g = [[(0, 0), (0, 0)], [(1, 0), (0, 0)]]
    I2g = mat_id_gi(2)
    for t in (1, 2, 5, 10):
        N2_shift = mat_add_gi(N2g, mat_scale_gi((0, t), I2g))
        Hg = mat_comm_gi(N1g, N2_shift)
        Hg2 = mat_mul_gi(Hg, Hg)
        A_eval = mat_sub_gi(mat_mul_gi(N1g, N1g), mat_mul_gi(mat_mul_gi(N2_shift, N2_shift), Hg2))
        expected = mat_sub_gi(mat_scale_gi((t * t, 0), I2g), mat_scale_gi((0, 2 * t), N2g))
        if A_eval != expected:
            fail("Suite 3: N_{(0,t)}(A) mismatch for t=" + str(t))
        # Verify directly that (A_eval - t^2 I)^2 == 0 and Tr(A_eval) == 2 t^2,
        # establishing t^2 as the unique eigenvalue (algebraic multiplicity 2).
        shifted_back = mat_sub_gi(A_eval, mat_scale_gi((t * t, 0), I2g))
        if mat_mul_gi(shifted_back, shifted_back) != mat_zero_gi(2):
            fail("Suite 3: (N_{(0,t)}(A) - t^2 I)^2 != 0")
        if gi_add(A_eval[0][0], A_eval[1][1]) != (2 * t * t, 0):
            fail("Suite 3: Tr(N_{(0,t)}(A)) != 2 t^2")

    # Verify exact 4x4 superoperator D_N(A) on vec(T) = (t11, t12, t21, t22)
    # Since N1, N2 are real, D_N(e_j) = N_j \otimes I_2 + I_2 \otimes N_j (in row-major vec).
    D1 = mat_add_int(kron_int(N1, I2), kron_int(I2, N1))
    D2 = mat_add_int(kron_int(N2, I2), kron_int(I2, N2))
    DH = mat_comm_int(D1, D2)
    D_e1sq = mat_mul_int(D1, D1)
    D_term2 = mat_mul_int(mat_mul_int(D2, D2), mat_mul_int(DH, DH))
    DA = mat_sub_int(D_e1sq, D_term2)

    expected_DA = [
        [0, 0, 0, 2],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [-8, 0, 0, 0],
    ]
    if DA != expected_DA:
        fail("Suite 3: D_N(A) matrix mismatch")
    DA2 = mat_mul_int(DA, DA)
    expected_DA2 = [
        [-16, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, -16],
    ]
    if DA2 != expected_DA2:
        fail("Suite 3: D_N(A)^2 mismatch")

    # Exact integer alternating-series certification of the rational bound
    # 2*cos(4) - (3/2)*sin(4) < -14156/93555 < 0 (Example 6.1) AND < -17/100 < 0!
    # Terms of cos(4) and -sin(4) strictly decrease in magnitude for k >= 2
    # (4^2 / ((2k+1)(2k+2)) <= 16/30 < 1 and 4^2 / ((2k+2)(2k+3)) <= 16/42 < 1).
    # First check exact truncation at k=6 for cos(4) and k=5 for -sin(4) -> -14156/93555:
    DEN12 = factorial(12)
    U_cos6_num = 0
    for k in range(7):
        sign = 1 if (k % 2 == 0) else -1
        U_cos6_num += sign * (4 ** (2 * k)) * (DEN12 // factorial(2 * k))
    U_negsin5_num = 0
    for k in range(6):
        sign = -1 if (k % 2 == 0) else 1
        U_negsin5_num += sign * (4 ** (2 * k + 1)) * (DEN12 // factorial(2 * k + 1))
    # Verify 2 * (U_cos6_num / DEN12) + (3/2) * (U_negsin5_num / DEN12) == -14156 / 93555
    # Cross-multiply by 2 * 93555 * DEN12:
    if (4 * U_cos6_num + 3 * U_negsin5_num) * 93555 != -14156 * 2 * DEN12:
        fail("Suite 3: Exact rational upper bound -14156/93555 mismatch")

    # Tighter check at k=16 for cos(4) and k=15 for -sin(4): certifies < -17/100 < 0
    DEN = factorial(32)
    U_cos_num = 0
    for k in range(17):  # k = 0..16 (ends on + term)
        sign = 1 if (k % 2 == 0) else -1
        U_cos_num += sign * (4 ** (2 * k)) * (DEN // factorial(2 * k))

    U_negsin_num = 0
    for k in range(16):  # k = 0..15 (ends on + term for -sin(4))
        sign = -1 if (k % 2 == 0) else 1
        U_negsin_num += sign * (4 ** (2 * k + 1)) * (DEN // factorial(2 * k + 1))

    # Certify 2 * (2*cos(4) - (3/2)*sin(4)) = 4*cos(4) + 3*(-sin(4)) < -34/100!
    # Multiply both sides by 100 * DEN:
    lhs_scaled = 100 * (4 * U_cos_num + 3 * U_negsin_num)
    rhs_scaled = -34 * DEN
    if not (lhs_scaled < rhs_scaled):
        fail("Suite 3: Exact integer certification of 2*cos(4) - (3/2)*sin(4) < -17/100 failed")

    print("Suite 3 PASS: Open benchmark A = e1^2 - e2^2[e1,e2]^2 witness & exact bounds -14156/93555 and -17/100 certified.")


# ---------------------------------------------------------------------------
# Suite 4: Exact Spin-j Commutation Relations & Contraction Scaling (Lemma 5.1)
# ---------------------------------------------------------------------------

def build_chevalley_spin_j(j):
    # Exact Gaussian-integer spin-j matrices in the Chevalley basis (similar to Hermitian spin-j):
    # Jz |m> = m |m>, Jp |m> = (j(j+1) - m(m+1)) |m+1>, Jm |m> = |m-1>.
    # Then [Jp, Jm] = 2 Jz, [Jz, Jp] = Jp, [Jz, Jm] = -Jm.
    # Define X2 = 2 Jx = Jp + Jm (real int) and Y2 = 2 Jy = -i (Jp - Jm) (purely imag int).
    # Then [X2, Y2] = 4 i Jz = 2 i Z2, [Y2, Jz] = i X2 (so [Y2, Z2] = 2 i X2), and [Z2, X2] = 2 i Y2.
    dim = 2 * j + 1
    ms = [j - idx for idx in range(dim)]  # m = j, j-1, ..., -j
    Jz = mat_zero_gi(dim)
    Jp = mat_zero_gi(dim)
    Jm = mat_zero_gi(dim)
    for idx, m in enumerate(ms):
        Jz[idx][idx] = (m, 0)
        if idx > 0:
            # |m> -> |m+1> is index idx -> idx-1
            Jp[idx - 1][idx] = (j * (j + 1) - m * (m + 1), 0)
        if idx + 1 < dim:
            # |m> -> |m-1> is index idx -> idx+1
            Jm[idx + 1][idx] = (1, 0)
    X2 = mat_add_gi(Jp, Jm)                      # 2 Jx
    Y2 = mat_scale_gi((0, -1), mat_sub_gi(Jp, Jm))  # 2 Jy
    Z2 = mat_scale_gi((2, 0), Jz)                # 2 Jz
    return X2, Y2, Z2


def verify_suite_4_spin_j():
    for j in range(1, 6):
        X2, Y2, Z2 = build_chevalley_spin_j(j)
        # Check [X2, Y2] = 2 i Z2, [Y2, Z2] = 2 i X2, [Z2, X2] = 2 i Y2
        if mat_comm_gi(X2, Y2) != mat_scale_gi((0, 2), Z2):
            fail("Suite 4: [2Jx, 2Jy] != 4i Jz for j=" + str(j))
        if mat_comm_gi(Y2, Z2) != mat_scale_gi((0, 2), X2):
            fail("Suite 4: [2Jy, 2Jz] != 4i Jx for j=" + str(j))
        if mat_comm_gi(Z2, X2) != mat_scale_gi((0, 2), Y2):
            fail("Suite 4: [2Jz, 2Jx] != 4i Jy for j=" + str(j))

        # Check right-normed brackets under unnormalized U-type generators:
        # U_raw(v1) = i X2 (= 2 i Jx), U_raw(v2) = -i Y2 (= -2 i Jy)
        # Note U^{(j)}(v_a) = (1 / (2 sqrt(j))) U_raw(v_a), so a step-r bracket scales by (2 sqrt(j))^{-r}!
        U1 = mat_scale_gi((0, 1), X2)
        U2 = mat_scale_gi((0, -1), Y2)
        h2 = mat_comm_gi(U1, U2)  # expected 2 i Z2 = 4 i Jz -> after (2 sqrt j)^{-2} = i Jz / j
        if h2 != mat_scale_gi((0, 2), Z2):
            fail("Suite 4: [U1, U2] mismatch for j=" + str(j))
        h3 = mat_comm_gi(U1, h2)  # [i X2, 2 i Z2] = -2 [X2, Z2] = +4 i Y2 -> norm 4 * 2j / (8 j^{3/2}) = j^{-1/2}
        if h3 != mat_scale_gi((0, 4), Y2):
            fail("Suite 4: ad_{U1}^2(U2) mismatch for j=" + str(j))
        h4 = mat_comm_gi(U1, h3)  # [i X2, 4 i Y2] = -4 (2 i Z2) = -8 i Z2 -> norm j^{-1}
        if h4 != mat_scale_gi((0, -8), Z2):
            fail("Suite 4: ad_{U1}^3(U2) mismatch for j=" + str(j))
        h5 = mat_comm_gi(U1, h4)  # [i X2, -8 i Z2] = 8 [X2, Z2] = -16 i Y2 -> norm j^{-3/2}
        if h5 != mat_scale_gi((0, -16), Y2):
            fail("Suite 4: ad_{U1}^4(U2) mismatch for j=" + str(j))
        h6 = mat_comm_gi(U1, h5)  # [i X2, -16 i Y2] = 32 i Z2 -> norm j^{-2}
        if h6 != mat_scale_gi((0, 32), Z2):
            fail("Suite 4: ad_{U1}^5(U2) mismatch for j=" + str(j))

    print("Suite 4 PASS: Exact spin-j Chevalley commutation & step r=2..6 contraction identities verified for j=1..5.")


# ---------------------------------------------------------------------------
# Suite 5: Exact Uniform Moment Identity (Lemma 5.3) & Exhaustive Partitions (Corollaries 1.4-1.5)
# ---------------------------------------------------------------------------

def gen_partitions(n, min_part=1):
    if n == 0:
        yield ()
        return
    for p in range(min_part, n + 1):
        for rest in gen_partitions(n - p, p):
            yield (p,) + rest


def verify_suite_5_moments_and_partitions():
    # Part 5A: Exact integer verification of eq. (5.2):
    # E[(c X + i s Y)^{2r}] = sum_{m=0}^r (-1)^m C(2r, 2m) c^{2r-2m} s^{2m} / ((2r-2m+1)(2m+1))
    #                       = Im((c + i s)^{2r+2}) / ((2r+1)(2r+2) c s)
    # Test on Pythagorean triples (c, s) = (a/h, b/h), multiplying both sides by (2r+2)! * a * b * h^{2r}.
    triples = [(3, 4, 5), (5, 12, 13), (8, 15, 17)]
    for a, b, h in triples:
        for r in range(1, 5):
            # On LHS, denominator of term m is (2r-2m+1)(2m+1) * h^{2r}, dividing (2r+2)! * h^{2r}.
            fact = factorial(2 * r + 2)
            lhs_num = 0
            for m in range(r + 1):
                sign = 1 if (m % 2 == 0) else -1
                denom_m = (2 * r - 2 * m + 1) * (2 * m + 1)
                term = sign * comb(2 * r, 2 * m) * (a ** (2 * r - 2 * m)) * (b ** (2 * m)) * (fact // denom_m)
                lhs_num += term
            lhs_scaled = lhs_num * a * b

            # Compute Im((a + i b)^{2r+2}) exactly in Gaussian integers.
            # RHS = Im((a + i b)^{2r+2}) / (h^{2r} * (2r+1)(2r+2) * a * b),
            # so multiplying by (2r+2)! * a * b * h^{2r} gives Im(...) * (2r+2)! / ((2r+1)(2r+2)).
            z = (a, b)
            zpow = (1, 0)
            for _ in range(2 * r + 2):
                zpow = gi_mul(zpow, z)
            im_part = zpow[1]
            rhs_scaled = im_part * (fact // ((2 * r + 1) * (2 * r + 2)))
            if lhs_scaled != rhs_scaled:
                fail("Suite 5A: Exact uniform moment identity mismatch for r=" + str(r))

    # Part 5B: Exhaustive partition verification for Corollaries 1.4 (deg <= 6) and 1.5 (top deg <= 8)
    # Independently specified Table 1 catalog of all PBW-degree >= 3 partitions for tensor degree D <= 6:
    expected_table1 = [
        (3, (1, 1, 1), "Thm 1.2(i)"),
        (4, (1, 1, 1, 1), "Thm 1.2(i)"),
        (4, (1, 1, 2), "Thm 1.2(ii)"),
        (5, (1, 1, 1, 1, 1), "Thm 1.2(i)"),
        (5, (1, 1, 1, 2), "Thm 1.2(i)"),
        (5, (1, 1, 3), "Thm 1.2(ii)"),
        (5, (1, 2, 2), "Thm 1.2(iv)"),
        (6, (1, 1, 1, 1, 1, 1), "Thm 1.2(i)"),
        (6, (1, 1, 1, 1, 2), "Thm 1.2(i)"),
        (6, (1, 1, 1, 3), "Thm 1.2(i)"),
        (6, (1, 1, 2, 2), "Thm 1.2(ii)"),
        (6, (1, 1, 4), "Thm 1.2(ii)"),
        (6, (1, 2, 3), "Thm 1.2(iv)"),
        (6, (2, 2, 2), "Thm 1.3(b)"),
    ]

    eliminated_deg6 = []
    for D in range(1, 7):
        for part in gen_partitions(D, 1):
            m = len(part)
            if m < 3:
                continue
            beta_len = sum(1 for x in part if x == 1)
            rem_deg = sum(x for x in part if x >= 2)
            if beta_len >= 3:
                reason = "Thm 1.2(i)"
            elif beta_len == 2:
                reason = "Thm 1.2(ii)"
            elif beta_len == 1:
                if not (2 * rem_deg > 6):
                    fail("Suite 5B: |beta|=1 failed half-degree bound at " + str(part))
                reason = "Thm 1.2(iv)"
            else:
                if part != (2, 2, 2):
                    fail("Suite 5B: Unexpected |beta|=0 partition for D<=6: " + str(part))
                reason = "Thm 1.3(b)"
            eliminated_deg6.append((D, part, reason))

    if eliminated_deg6 != expected_table1:
        fail("Suite 5B: Generated PBW-degree >= 3 partition catalog does not match Table 1")

    # Verify Corollary 1.5: for D in {7, 8}, zero partitions into parts >= 3 have m >= 3
    for D in (7, 8):
        for part in gen_partitions(D, 3):
            if len(part) >= 3:
                fail("Suite 5B: Found PBW-degree >= 3 partition of D=" + str(D) + " in L_{>=3}: " + str(part))

    print("Suite 5 PASS: Exact uniform moment identity (12 cases) and all 14 PBW-degree >= 3 partitions for D<=6 + D in {7,8} verified.")


def main():
    verify_suite_1_cyclic_shift()
    verify_suite_2_pbw_and_invariance()
    verify_suite_3_benchmark_witness()
    verify_suite_4_spin_j()
    verify_suite_5_moments_and_partitions()
    print("ALL 5 VERIFICATION SUITES PASSED (EXACT INTEGER ARITHMETIC).")


if __name__ == "__main__":
    main()
