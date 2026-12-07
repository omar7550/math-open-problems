"""Exact-integer verification suite for weighted Erdos-Graham irrationality thresholds.

Pure standard Python with zero imports, zero floating-point arithmetic, zero true
division, and zero assert statements. Certifies Lemmas 1-2 and Theorems 1-4 across
six independent computational suites.
"""


def check(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION FAILED: " + msg)


def int_pow(base, exp):
    check(exp >= 0, "int_pow requires non-negative exponent")
    result = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            result *= b
        b *= b
        e >>= 1
    return result


def suffix_max(w):
    d = len(w)
    check(d >= 1 and w[d - 1] >= 1, "invalid weight tuple")
    m = [0] * d
    cur = 0
    i = d - 1
    while i >= 0:
        if w[i] > cur:
            cur = w[i]
        m[i] = cur
        i -= 1
    return m


def record_from_right(w):
    d = len(w)
    recs = []
    cur = -1
    i = d - 1
    while i >= 0:
        if w[i] > cur:
            recs.append(i)
            cur = w[i]
        i -= 1
    recs.reverse()
    return recs


def poly_coeffs_P_exact(w):
    d = len(w)
    m = suffix_max(w)
    coeffs = [0] * (d + 1)
    for j in range(d):
        coeffs[j + 1] += w[j]
        coeffs[j] -= w[j]
    coeffs[d - 1] -= m[d - 1]
    for r in range(d - 1):
        coeffs[r] -= (m[r] - m[r + 1])
    return coeffs


def poly_coeffs_P_B(w):
    d = len(w)
    big_w = max(w)
    coeffs = [0] * (d + 1)
    for j in range(d):
        coeffs[j + 1] += w[j]
        coeffs[j] -= w[j]
    coeffs[d - 1] -= big_w
    return coeffs


def poly_coeffs_P_tilde(w):
    d = len(w)
    coeffs = [0] * (d + 1)
    for j in range(d):
        coeffs[j + 1] += w[j]
        coeffs[j] -= w[j]
    coeffs[d - 1] -= 1
    return coeffs


def eval_poly_scaled(coeffs, p, q):
    """Exact integer value q^deg * poly(p/q), where deg = len(coeffs) - 1."""
    deg = len(coeffs) - 1
    total = 0
    for j in range(deg + 1):
        c = coeffs[j]
        if c != 0:
            total += c * int_pow(p, j) * int_pow(q, deg - j)
    return total


def eval_poly_deriv_scaled(coeffs, p, q):
    """Exact integer value q^(deg - 1) * poly'(p/q)."""
    deg = len(coeffs) - 1
    total = 0
    for j in range(1, deg + 1):
        c = coeffs[j]
        if c != 0:
            total += j * c * int_pow(p, j - 1) * int_pow(q, deg - j)
    return total


def eval_P_exact_scaled(w, p, q):
    return eval_poly_scaled(poly_coeffs_P_exact(w), p, q)


def eval_P_B_scaled(w, p, q):
    return eval_poly_scaled(poly_coeffs_P_B(w), p, q)


def eval_P_tilde_scaled(w, p, q):
    return eval_poly_scaled(poly_coeffs_P_tilde(w), p, q)


def eval_S_scaled(w, r, p, q):
    """Exact integer value q^(d - 1 - r) * S_{w,r}(p/q)."""
    d = len(w)
    m = suffix_max(w)
    deg = d - 1 - r
    total = 0
    for j in range(r, d):
        if w[j] != 0:
            total += w[j] * int_pow(p, j - r) * int_pow(q, d - 1 - j)
    for j in range(r + 1, d):
        if m[j] != 0:
            total -= m[j] * int_pow(p, j - 1 - r) * int_pow(q, d - j)
    check(deg >= 0, "negative degree in eval_S_scaled")
    return total


def eval_record_rhs_scaled(w, p, q):
    """Exact integer value q^d * RHS of Lemma 1(2) record-from-the-right identity."""
    d = len(w)
    recs = record_from_right(w)
    rec_set = set(recs)
    total = 0
    for j in range(d):
        if j not in rec_set and w[j] != 0:
            total += w[j] * (p - q) * int_pow(p, j) * int_pow(q, d - 1 - j)
    m1 = recs[0]
    total += w[m1] * (p - 2 * q) * int_pow(p, m1) * int_pow(q, d - 1 - m1)
    for i in range(1, len(recs)):
        mi = recs[i]
        mprev = recs[i - 1]
        term = (p - 2 * q) * int_pow(p, mi) * int_pow(q, d - 1 - mi)
        term += int_pow(p, mprev) * int_pow(q, d - mprev)
        total += w[mi] * term
    return total


def generate_deterministic_tuples():
    """Generate 220 deterministic weight tuples across d = 1..10."""
    tuples = []
    seen = set()

    def add_w(w):
        if w not in seen:
            seen.add(w)
            tuples.append(w)

    # All d=1..3 with small weights + structured families up to d=10
    for w0 in range(1, 7):
        add_w((w0,))
    for w0 in range(0, 6):
        for w1 in range(1, 5):
            add_w((w0, w1))
    for w0 in range(0, 4):
        for w1 in range(0, 4):
            for w2 in range(1, 4):
                add_w((w0, w1, w2))
    # Monotone, peaks, gaps, and high-weight tuples for d = 4..10
    for d in range(4, 11):
        add_w(tuple([1] * d))
        add_w(tuple([0] * (d - 1) + [1]))
        add_w(tuple([0] * (d - 1) + [3]))
        add_w(tuple([2] * (d - 1) + [1]))
        add_w(tuple([5] * (d - 1) + [1]))
        add_w(tuple([d - j for j in range(d)]))
        add_w(tuple([j + 1 for j in range(d)]))
        add_w(tuple([3 if j % 2 == 0 else 0 for j in range(d - 1)] + [1]))
        add_w(tuple([0 if j % 2 == 0 else 4 for j in range(d - 1)] + [2]))
        add_w(tuple([4 if j < d // 2 else 0 for j in range(d - 1)] + [1]))
        add_w(tuple([7 if j == 0 else (3 if j == d // 2 else 0) for j in range(d - 1)] + [2]))
        add_w(tuple([(j * 3 + 2) % 5 for j in range(d - 1)] + [1]))
        add_w(tuple([(j * 5 + 1) % 7 for j in range(d - 1)] + [2]))
        add_w(tuple([(j * 7 + 3) % 6 for j in range(d - 1)] + [3]))
        add_w(tuple([10 if j == 1 else (5 if j == d - 2 else 1) for j in range(d - 1)] + [2]))
        add_w(tuple([6 if j < 2 else 0 for j in range(d - 1)] + [1]))
        add_w(tuple([0 if j < d - 3 else 5 for j in range(d - 1)] + [2]))
        add_w(tuple([8 if j == 0 else 1 for j in range(d - 1)] + [3]))
        add_w(tuple([9 if j == d - 2 else 0 for j in range(d - 1)] + [1]))
        add_w(tuple([2 if j < d - 1 else 5 for j in range(d)]))
        add_w(tuple([4 if j == 0 else (2 if j == d - 2 else 0) for j in range(d - 1)] + [1]))
        add_w(tuple([(j + 2) % 4 for j in range(d - 1)] + [2]))

    check(len(tuples) >= 220, "expected at least 220 tuples")
    return tuples[:220]


def suite_1_lemmas():
    """Suite 1: Lemmas 1 and 2 (divisibility, record-from-right, Lyapunov identity)."""
    tuples = generate_deterministic_tuples()
    check(len(tuples) == 220, "tuple count must equal 220")

    # 1A. Exact divisibility x_n | D_N^{exact} and step bound D_{N+1} <= a_{N+1}^{M_0} D_N
    seqs = [
        [2 + k for k in range(1, 16)],
        [int_pow(2, k) + 3 for k in range(1, 16)],
        [3 + k * k for k in range(1, 16)],
    ]
    # Stratified sample covering every length d = 1..10
    strat_tuples = [tuples[i] for i in range(0, len(tuples), 4)]
    div_checks = 0
    for w in strat_tuples:
        d = len(w)
        m = suffix_max(w)
        for a in seqs:
            # 1-indexed via a[k - 1]
            prev_d_val = None
            for big_n in range(d, 13):
                d_val = 1
                for k in range(1, big_n - d + 2):
                    d_val *= int_pow(a[k - 1], m[0])
                for r in range(1, d):
                    d_val *= int_pow(a[big_n - d + 1 + r - 1], m[r])
                for n in range(d, big_n + 1):
                    x_n = 1
                    for j in range(d):
                        x_n *= int_pow(a[n - d + 1 + j - 1], w[j])
                    check(d_val % x_n == 0, "x_n must divide D_N^exact")
                    div_checks += 1
                if prev_d_val is not None:
                    check(
                        d_val <= int_pow(a[big_n - 1], m[0]) * prev_d_val,
                        "step bound violated",
                    )
                prev_d_val = d_val

    # 1B. Record-from-the-right identity (3), P(2) >= 0, S_r(2) >= M_r, P_exact - P_B (4)
    test_rats = [(1, 1), (6, 5), (3, 2), (2, 1), (5, 2)]
    poly_checks = 0
    for w in tuples:
        d = len(w)
        m = suffix_max(w)
        big_w = m[0]
        is_degen = True
        for j in range(d - 1):
            if w[j] != 0:
                is_degen = False
        for p, q in test_rats:
            pe = eval_P_exact_scaled(w, p, q)
            rhs = eval_record_rhs_scaled(w, p, q)
            check(pe == rhs, "record-from-right identity failed")

            pb = eval_P_B_scaled(w, p, q)
            diff_rhs = 0
            for r in range(d - 1):
                diff_rhs += (
                    (m[r] - m[r + 1])
                    * (int_pow(p, d - 1) * q - int_pow(p, r) * int_pow(q, d - r))
                )
            check(pe - pb == diff_rhs, "P_exact - P_B identity failed")
            if p > q:
                if w[d - 1] < big_w:
                    check(pe > pb, "strict P_exact > P_B failed")
                else:
                    check(pe == pb, "equality P_exact == P_B failed")
            poly_checks += 1

        check(eval_P_exact_scaled(w, 1, 1) == -big_w, "P_exact(1) != -M_0")
        pe2 = eval_P_exact_scaled(w, 2, 1)
        if is_degen:
            check(pe2 == 0, "degenerate tuple must give P_exact(2) == 0")
        else:
            check(pe2 > 0, "non-degenerate tuple must give P_exact(2) > 0")
        check(eval_P_exact_scaled(w, 5, 2) > 0, "P_exact(5/2) must be > 0")
        for r in range(d):
            check(eval_S_scaled(w, r, 2, 1) >= m[r], "S_{w,r}(2) < M_r")
            check(eval_S_scaled(w, r, 5, 2) > 0, "S_{w,r}(5/2) <= 0")

    # 1C. Lemma 2: exact Lyapunov identity (6) and Lemma 2(2c) across all d = 1..10
    lyap_checks = 0
    u_seqs = [
        [k + 1 for k in range(1, 16)],
        [k * k + 3 for k in range(1, 16)],
        [int_pow(2, k) + k for k in range(1, 16)],
    ]
    for w in strat_tuples:
        d = len(w)
        m = suffix_max(w)
        for p, q in [(3, 2), (2, 1), (5, 2)]:
            # Compute scaled s_r_common = q^(d-1) * S_{w,r}(p/q)
            s_common = [eval_S_scaled(w, r, p, q) * int_pow(q, r) for r in range(d)]
            pe_scaled = eval_P_exact_scaled(w, p, q)  # q^d * P_exact(p/q)
            for u in u_seqs:
                # 1-indexed u_k = u[k - 1]
                pref = [0]
                for val in u:
                    pref.append(pref[-1] + val)
                for big_n in range(d, 13):
                    # T_N_scaled = q^(d-1) * T_N(p/q)
                    t_n = s_common[0] * pref[big_n - d + 1]
                    for r in range(1, d):
                        t_n += s_common[r] * u[big_n - d + 1 + r - 1]
                    t_n1 = s_common[0] * pref[big_n + 1 - d + 1]
                    for r in range(1, d):
                        t_n1 += s_common[r] * u[big_n + 1 - d + 1 + r - 1]
                    # q^d * (T_{N+1} - (p/q) T_N) = q * t_n1 - p * t_n
                    lhs = q * t_n1 - p * t_n
                    # log x_{N+1} - log D_N^{exact}
                    log_x = 0
                    for j in range(d):
                        log_x += w[j] * u[big_n + 1 - d + 1 + j - 1]
                    log_d = m[0] * pref[big_n - d + 1]
                    for r in range(1, d):
                        log_d += m[r] * u[big_n - d + 1 + r - 1]
                    rhs = int_pow(q, d) * (log_x - log_d) - pe_scaled * pref[big_n - d + 1]
                    check(lhs == rhs, "Lyapunov identity (6) failed")
                    lyap_checks += 1

                    # Check Lemma 2(2c) whenever P_exact >= 0, all s_r > 0, and T_{N+1} >= x T_N
                    if pe_scaled >= 0 and min(s_common) > 0 and lhs >= 0:
                        s_max = max(s_common)  # q^(d-1) * s_max(x)
                        # kappa(x) = min(1, w_{d-1} / (x * s_max(x)))
                        #          = min(1, w_{d-1} * q^d / (p * s_max))
                        # Check log_x >= kappa * T_{N+1} = kappa * t_n1 / q^(d-1)
                        # Case 1: kappa == 1 iff w_{d-1} * q^d >= p * s_max
                        w_last_scaled = w[d - 1] * int_pow(q, d)
                        denom_kappa = p * s_max
                        if w_last_scaled >= denom_kappa:
                            check(
                                log_x * int_pow(q, d - 1) >= t_n1,
                                "Lemma 2(2c) failed (kappa=1)",
                            )
                        else:
                            # log_x >= (w_{d-1} * q^d / (p * s_max)) * (t_n1 / q^(d-1))
                            #        = (w_{d-1} * q * t_n1) / (p * s_max)
                            check(
                                log_x * p * s_max >= w[d - 1] * q * t_n1,
                                "Lemma 2(2c) failed (kappa<1)",
                            )

    print(
        "Suite 1 PASS: 220 tuples,",
        div_checks,
        "divisibility checks,",
        poly_checks,
        "polynomial checks,",
        lyap_checks,
        "Lyapunov checks.",
    )


def bisect_unique_root(eval_fn, w, lo_num, hi_num, den):
    """Exact integer bisection finding [k/den, (k+1)/den] containing the root."""
    check(eval_fn(w, lo_num, den) < 0, "bisect lo must be negative")
    check(eval_fn(w, hi_num, den) > 0, "bisect hi must be positive")
    lo = lo_num
    hi = hi_num
    while hi - lo > 1:
        mid = (lo + hi) >> 1
        val = eval_fn(w, mid, den)
        if val <= 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


def suite_2_classification_and_table():
    """Suite 2: Theorem 2(1)-(2), Table 1 exact brackets, derivative identity (11), d<=5 positivity."""
    # 2A. Non-increasing identity (10) and S_{w,r} >= w_r
    noninc_tuples = [
        (2, 1),
        (3, 1),
        (10, 1),
        (2, 1, 1),
        (2, 2, 1),
        (3, 2, 1),
        (5, 4, 3, 2, 1),
        (7, 7, 3, 3, 1, 1),
    ]
    for w in noninc_tuples:
        d = len(w)
        for p, q in [(1, 1), (3, 2), (7, 4), (2, 1)]:
            pe = eval_P_exact_scaled(w, p, q)
            rhs = (p - 2 * q) * w[0] * int_pow(q, d - 1)
            for j in range(1, d):
                rhs += (
                    (p - q) * (p - q) * w[j] * int_pow(p, j - 1) * int_pow(q, d - 1 - j)
                )
            check(pe == rhs, "non-increasing identity (10) failed")
            for r in range(d):
                sr = eval_S_scaled(w, r, p, q)
                check(sr >= w[r] * int_pow(q, d - 1 - r), "non-increasing S_r < w_r")

    # 2B. Exact algebraic closed forms & exact rational brackets for every row of Table 1
    # Verify closed-form minimal polynomials for exact entries in Table 1:
    # (2,1): P_tilde = x^2 - 2, P_exact = x^2 - 3, P_B = x^2 - x - 2
    check(poly_coeffs_P_tilde((2, 1)) == [-2, 0, 1], "(2,1) P_tilde")
    check(poly_coeffs_P_exact((2, 1)) == [-3, 0, 1], "(2,1) P_exact")
    check(poly_coeffs_P_B((2, 1)) == [-2, -1, 1], "(2,1) P_B")
    # (3,1): P_tilde = x^2 + x - 3, P_exact = x^2 + x - 5, P_B = x^2 - x - 3
    check(poly_coeffs_P_tilde((3, 1)) == [-3, 1, 1], "(3,1) P_tilde")
    check(poly_coeffs_P_exact((3, 1)) == [-5, 1, 1], "(3,1) P_exact")
    check(poly_coeffs_P_B((3, 1)) == [-3, -1, 1], "(3,1) P_B")
    # (10,1): P_tilde = x^2 + 8x - 10, P_exact = x^2 + 8x - 19, P_B = x^2 - x - 10
    check(poly_coeffs_P_tilde((10, 1)) == [-10, 8, 1], "(10,1) P_tilde")
    check(poly_coeffs_P_exact((10, 1)) == [-19, 8, 1], "(10,1) P_exact")
    check(poly_coeffs_P_B((10, 1)) == [-10, -1, 1], "(10,1) P_B")
    # (2,1,1): P_B(2) = 0
    check(eval_P_B_scaled((2, 1, 1), 2, 1) == 0, "(2,1,1) c_w == 2")
    # (2,2,1): P_tilde = x^3 - 2
    check(poly_coeffs_P_tilde((2, 2, 1)) == [-2, 0, 0, 1], "(2,2,1) P_tilde")
    # (3,2,1): P_exact = x^3 - 4
    check(poly_coeffs_P_exact((3, 2, 1)) == [-4, 0, 0, 1], "(3,2,1) P_exact")

    # Exact decimal bracket checks for all 9 rows of Table 1:
    # (w, den, tilde_lo, tilde_hi, cstar_lo, cstar_hi, cb_lo, cb_hi, check_cstar_by_Pexact)
    table_rows = [
        ((2, 1), 10000, 14142, 14143, 17320, 17321, 20000, 20000, True),
        ((3, 1), 10000, 13027, 13028, 17912, 17913, 23027, 23028, True),
        ((10, 1), 10000, 10990, 10991, 19160, 19161, 37015, 37016, True),
        ((2, 1, 1), 10000, 13532, 13533, 15747, 15748, 20000, 20000, True),
        ((2, 2, 1), 10000, 12599, 12600, 15213, 15214, 16956, 16957, True),
        ((3, 2, 1), 10000, 12134, 12135, 15874, 15875, 21745, 21746, True),
        ((3, 3, 3, 0, 0, 1), 10000, 11722, 11723, 16180, 16181, 37955, 37956, False),
        ((10000, 10000, 1), 100000, 100004, 100006, 161800, 161801, 2188289, 2188290, True),
        ((10000, 10000, 10000, 1), 100000, 100003, 100004, 146555, 146556, 1025969, 1025970, True),
    ]
    for w, den, t_lo, t_hi, s_lo, s_hi, b_lo, b_hi, use_pe in table_rows:
        check(eval_P_tilde_scaled(w, t_lo, den) < 0, "Table 1 P_tilde lo failed")
        check(eval_P_tilde_scaled(w, t_hi, den) > 0, "Table 1 P_tilde hi failed")
        if b_lo == b_hi:
            check(eval_P_B_scaled(w, b_lo, den) == 0, "Table 1 P_B exact root failed")
        else:
            check(eval_P_B_scaled(w, b_lo, den) < 0, "Table 1 P_B lo failed")
            check(eval_P_B_scaled(w, b_hi, den) > 0, "Table 1 P_B hi failed")
        if use_pe:
            check(eval_P_exact_scaled(w, s_lo, den) < 0, "Table 1 P_exact lo failed")
            check(eval_P_exact_scaled(w, s_hi, den) > 0, "Table 1 P_exact hi failed")
            for r in range(len(w)):
                check(eval_S_scaled(w, r, s_lo, den) > 0, "Table 1 S_r(lo) <= 0")
                check(eval_S_scaled(w, r, s_hi, den) > 0, "Table 1 S_r(hi) <= 0")
        else:
            # For (3,3,3,0,0,1), c_w^* = phi, so S_{w,3}(s_lo) < 0 < S_{w,3}(s_hi)
            check(eval_S_scaled(w, 3, s_lo, den) < 0, "Table 1 (3,3,3,0,0,1) S_3 lo")
            check(eval_S_scaled(w, 3, s_hi, den) > 0, "Table 1 (3,3,3,0,0,1) S_3 hi")
        check(s_hi < 2 * den, "Table 1 c_w^* < 2 failed")
        check(s_hi < b_lo, "Table 1 c_w^* < c_w failed")

    # 2C. Exact derivative identity (11) across all 220 tuples (d = 1..10)
    deriv_checks = 0
    sample_tuples = generate_deterministic_tuples()
    for w in sample_tuples:
        d = len(w)
        coeffs = poly_coeffs_P_exact(w)
        for p, q in [(1, 1), (3, 2), (7, 4), (2, 1), (9, 4)]:
            # q^(d-1) * P'(p/q)
            lhs = eval_poly_deriv_scaled(coeffs, p, q)
            # q^d * P'(p/q) == q * (q^(d-1) S_0) + (p - q) * sum_{r=1}^{d-1} (q^(d-1-r) S_r) * p^(r-1) * q
            rhs_q = q * eval_S_scaled(w, 0, p, q)
            for r in range(1, d):
                rhs_q += (
                    (p - q)
                    * eval_S_scaled(w, r, p, q)
                    * int_pow(p, r - 1)
                    * q
                )
            check(q * lhs == rhs_q, "derivative identity (11) failed")
            deriv_checks += 1

    # 2D. Universal suffix positivity for d = 1..5 on exact root brackets
    d5_tuples = []
    # Exhaustive for d=1..4 with w_j in {0,1,2} (w_{d-1} in {1,2})
    for w0 in (1, 2):
        d5_tuples.append((w0,))
    for w0 in (0, 1, 2):
        for w1 in (1, 2):
            d5_tuples.append((w0, w1))
    for w0 in (0, 1, 2):
        for w1 in (0, 1, 2):
            for w2 in (1, 2):
                d5_tuples.append((w0, w1, w2))
    for w0 in (0, 1, 2):
        for w1 in (0, 1, 2):
            for w2 in (0, 1, 2):
                for w3 in (1, 2):
                    d5_tuples.append((w0, w1, w2, w3))
    # Exhaustive for d=5 with w_j in {0,1,2} (w_4 in {1,2}) -> 3^4 * 2 = 162 tuples
    for w0 in (0, 1, 2):
        for w1 in (0, 1, 2):
            for w2 in (0, 1, 2):
                for w3 in (0, 1, 2):
                    for w4 in (1, 2):
                        d5_tuples.append((w0, w1, w2, w3, w4))
    # Adversarial extreme d=5 boundary tuples (trying to minimize S_{w,2})
    d5_tuples.extend([
        (100, 100, 0, 0, 1),
        (1000, 1000, 0, 0, 1),
        (50, 1, 0, 0, 1),
        (10, 10, 0, 1, 2),
        (0, 100, 0, 0, 1),
        (100, 0, 0, 0, 1),
        (5, 5, 0, 0, 2),
        (10, 10, 0, 0, 3),
    ])

    den = 10000
    for w in d5_tuples:
        d = len(w)
        if eval_P_exact_scaled(w, 2, 1) == 0:
            # Degenerate tuple: exact root is 2
            for r in range(d):
                check(eval_S_scaled(w, r, 2, 1) > 0, "d<=5 degenerate S_r(2) <= 0")
        else:
            lo, hi = bisect_unique_root(eval_P_exact_scaled, w, den, 2 * den, den)
            for r in range(d):
                # At hi (where P_exact(hi/den) > 0), S_{w,r} must be strictly positive
                check(eval_S_scaled(w, r, hi, den) > 0, "d<=5 S_r(hi) <= 0")
                # Also check at lo for all non-extreme tuples (actually even at lo, verify tight enough)
                if eval_S_scaled(w, r, lo, den) <= 0:
                    # Refine bracket by factor 1000 to verify S_r > 0 near exact root
                    lo2, hi2 = bisect_unique_root(
                        eval_P_exact_scaled, w, lo * 1000, hi * 1000, den * 1000
                    )
                    check(eval_S_scaled(w, r, lo2, den * 1000) > 0, "d<=5 refined S_r(lo2) <= 0")
                    check(eval_S_scaled(w, r, hi2, den * 1000) > 0, "d<=5 refined S_r(hi2) <= 0")

    print(
        "Suite 2 PASS: 9 Table 1 rows,",
        deriv_checks,
        "derivative identity checks,",
        len(d5_tuples),
        "d<=5 positivity checks.",
    )


def suite_3_d6_and_multiroot():
    """Suite 3: Theorem 2(3) — d=6 sharpness witness and d=101 three-root witness."""
    # 3A. d = 6 sharpness witness w = (3, 3, 3, 0, 0, 1)
    w6 = (3, 3, 3, 0, 0, 1)
    coeffs6 = poly_coeffs_P_exact(w6)
    check(coeffs6 == [-3, 0, -2, 3, 0, -2, 1], "w6 exact polynomial coefficients mismatch")

    # Exact rational values cited in Theorem 2(3a) proof
    check(eval_P_exact_scaled(w6, 8, 5) == -411, "f(8/5) != -411/15625")
    check(int_pow(5, 6) == 15625, "5^6 != 15625")
    check(eval_P_exact_scaled(w6, 161, 100) == 116793944761, "f(161/100) mismatch")
    # f'(161/100) = 73022229903 / (5 * 10^9) = 146044459806 / 10^10
    fp_scaled = eval_poly_deriv_scaled(coeffs6, 161, 100)
    check(fp_scaled == 73022229903 * 2, "f'(161/100) mismatch")
    check(fp_scaled > 0, "f'(161/100) must be > 0")

    # 161/100 < phi < 162/100
    check(161 * 161 - 161 * 100 - 100 * 100 == -179, "161/100 < phi check")
    check(162 * 162 - 162 * 100 - 100 * 100 == 44, "phi < 162/100 check")

    # S_{w6, 3}(x) = x^2 - x - 1 < 0 at 161/100; all S_{w6, r}(162/100) > 0
    check(eval_S_scaled(w6, 3, 161, 100) == -179, "S_{w6,3}(161/100) mismatch")
    check(eval_S_scaled(w6, 3, 161, 100) < 0, "S_{w6,3}(161/100) must be < 0")
    check(eval_P_exact_scaled(w6, 162, 100) > 0, "P_exact(162/100) <= 0")
    for r in range(6):
        check(eval_S_scaled(w6, r, 162, 100) > 0, "S_{w6,r}(162/100) <= 0")
    check(eval_P_B_scaled(w6, 37955, 10000) < 0, "P_B(3.7955) >= 0")
    check(eval_P_B_scaled(w6, 37956, 10000) > 0, "P_B(3.7956) <= 0")

    # 3B. d = 101 three-root witness w101 = (10^9 x 51, 0 x 49, 1)
    big_w = int_pow(10, 9)
    w101 = tuple([big_w] * 51 + [0] * 49 + [1])
    check(len(w101) == 101, "w101 length must be 101")

    def eval_w101_formula_scaled(p, q):
        # q^101 * [ 10^9 (x^51 - x^50 - 1) + x^50 + (x - 2) x^100 ]
        term1 = big_w * (
            int_pow(p, 51) * int_pow(q, 50)
            - int_pow(p, 50) * int_pow(q, 51)
            - int_pow(q, 101)
        )
        term2 = int_pow(p, 50) * int_pow(q, 51)
        term3 = (p - 2 * q) * int_pow(p, 100)
        return term1 + term2 + term3

    v1 = eval_P_exact_scaled(w101, 1, 1)
    v13 = eval_P_exact_scaled(w101, 13, 10)
    v17 = eval_P_exact_scaled(w101, 17, 10)
    v2 = eval_P_exact_scaled(w101, 2, 1)

    check(v1 == eval_w101_formula_scaled(1, 1), "w101 formula mismatch at 1")
    check(v13 == eval_w101_formula_scaled(13, 10), "w101 formula mismatch at 13/10")
    check(v17 == eval_w101_formula_scaled(17, 10), "w101 formula mismatch at 17/10")
    check(v2 == eval_w101_formula_scaled(2, 1), "w101 formula mismatch at 2")

    check(v1 == -big_w and v1 < 0, "P_exact(1) >= 0")
    check(v13 > 0, "P_exact(13/10) <= 0")
    check(v17 < 0, "P_exact(17/10) >= 0")
    check(v2 > 0, "P_exact(2) <= 0")

    print(
        "Suite 3 PASS: d=6 witness (3,3,3,0,0,1) certified (f(8/5)=-411/15625, "
        "f(161/100)>0, f'(161/100)>0, S_3<0); d=101 four-point sign alternation (-,+,-,+) certified."
    )


def suite_4_unbounded_separation():
    """Suite 4: Theorem 2(4) — exact polynomial formulas & unbounded separation at W = 10^4."""
    formula_checks = 0
    for d in range(2, 7):
        for big_w in (1, 2, 5, 10, 100, 10000):
            w = tuple([big_w] * (d - 1) + [1])
            for p, q in [(1, 1), (3, 2), (2, 1), (5, 2)]:
                # Check P_B(x) = x^d - x^{d-1} - W
                pb = eval_P_B_scaled(w, p, q)
                pb_rhs = int_pow(p, d) - int_pow(p, d - 1) * q - big_w * int_pow(q, d)
                check(pb == pb_rhs, "P_{w_W} formula failed")
                # Check P_exact(x)
                pe = eval_P_exact_scaled(w, p, q)
                if d == 2:
                    pe_rhs = big_w * (p - 2 * q) * q + (p - q) * (p - q)
                else:
                    pe_rhs = (
                        big_w
                        * (
                            int_pow(p, d - 1) * q
                            - int_pow(p, d - 2) * q * q
                            - int_pow(q, d)
                        )
                        + (p - q) * (p - q) * int_pow(p, d - 2)
                    )
                check(pe == pe_rhs, "P_{w_W}^exact formula failed")
                formula_checks += 1

    # Certify tight brackets at W = 10^4 for d = 2, 3, 4:
    # d = 2: psi_1 = 2; c^* in (1.9998, 2.0), c_w > 100 = W^(1/2)
    w2 = (10000, 1)
    check(eval_P_exact_scaled(w2, 19998, 10000) < 0, "w2 c* lo")
    check(eval_P_exact_scaled(w2, 2, 1) > 0, "w2 c* < 2")
    check(eval_P_B_scaled(w2, 100, 1) < 0, "w2 c_w > 100")

    # d = 3: psi_2 = phi in (16180/10000, 16181/10000); c^* in (16180/10000, 16181/10000), c_w > 21.8828 > 10000^(1/3)
    w3 = (10000, 10000, 1)
    # Check psi_2 = phi bracket: x^2 - x - 1
    check(16180 * 16180 - 16180 * 10000 - 10000 * 10000 < 0, "phi lo")
    check(16181 * 16181 - 16181 * 10000 - 10000 * 10000 > 0, "phi hi")
    check(eval_P_exact_scaled(w3, 16180, 10000) < 0, "w3 c* lo")
    check(eval_P_exact_scaled(w3, 16181, 10000) > 0, "w3 c* hi")
    # Strict upper bound c* < phi: check at 161802/100000 < phi
    check(161802 * 161802 - 161802 * 100000 - 100000 * 100000 < 0, "1.61802 < phi")
    check(eval_P_exact_scaled(w3, 161802, 100000) > 0, "w3 c* < 1.61802 < phi")
    check(eval_P_B_scaled(w3, 218828, 10000) < 0, "w3 c_w > 21.8828")
    check(int_pow(218828, 3) > 10000 * int_pow(10000, 3), "21.8828 > 10000^(1/3)")

    # d = 4: psi_3 root of x^3 - x^2 - 1 = 0 in (14655/10000, 14656/10000)
    w4 = (10000, 10000, 10000, 1)
    check(int_pow(14655, 3) - int_pow(14655, 2) * 10000 - int_pow(10000, 3) < 0, "psi_3 lo")
    check(int_pow(14656, 3) - int_pow(14656, 2) * 10000 - int_pow(10000, 3) > 0, "psi_3 hi")
    check(eval_P_exact_scaled(w4, 14655, 10000) < 0, "w4 c* lo")
    check(eval_P_exact_scaled(w4, 14656, 10000) > 0, "w4 c* hi")
    # Strict upper bound c* < psi_3: check at 146557/100000 < psi_3
    check(
        int_pow(146557, 3) - int_pow(146557, 2) * 100000 - int_pow(100000, 3) < 0,
        "1.46557 < psi_3",
    )
    check(eval_P_exact_scaled(w4, 146557, 100000) > 0, "w4 c* < 1.46557 < psi_3")
    check(eval_P_B_scaled(w4, 102596, 10000) < 0, "w4 c_w > 10.2596")
    check(int_pow(102596, 4) > 10000 * int_pow(10000, 4), "10.2596 > 10000^(1/4)")

    print(
        "Suite 4 PASS:",
        formula_checks,
        "exact polynomial checks; W=10^4 unbounded separation certified for d=2,3,4.",
    )


def suite_5_hausdorff_phase_transition():
    """Suite 5: Theorem 3 — P_tilde(c) > 0, s_w(c) < 1, and exact integer cylinder-cover decay."""
    # Benchmark (w, c_p, c_q, s_num, s_den, k1, k2) where C_1 = 2^k1, C_2 = 2^k2
    # so log(C_2)/log(C_1) = k2/k1 is exact!
    # Requirement: s_w(c) < s_num/s_den < 1 and k2/k1 < (s_num/s_den) / s_w(c).
    cases = [
        ((2,), 8, 5, 19, 20, 100, 101),         # tilde = 3/2 = 1.5, c = 1.6, s_w(1.6) = 5/6 < 19/20
        ((2, 1), 3, 2, 19, 20, 100, 101),       # tilde = sqrt(2) ~ 1.414, c = 1.5, s_w(1.5) = 6/7 < 19/20
        ((3, 1), 7, 5, 19, 20, 100, 101),       # tilde ~ 1.303, c = 1.4, s_w(1.4) = 35/44 < 19/20
        ((2, 2, 1), 7, 5, 9, 10, 100, 101),     # tilde ~ 1.260, c = 1.4
        ((3, 2, 1), 13, 10, 9, 10, 100, 101),   # tilde ~ 1.213, c = 1.3
        ((3, 3, 3, 0, 0, 1), 6, 5, 19, 20, 100, 101),  # tilde ~ 1.172, c = 1.2
    ]

    for w, cp, cq, s_num, s_den, k1, k2 in cases:
        d = len(w)
        # 1. Check P_tilde(c) > 0
        pt = eval_P_tilde_scaled(w, cp, cq)
        check(pt > 0, "P_tilde(c) must be > 0 for c > tilde_c")

        # 2. Exact rational s_w(c) = c^(d-1) / ((c-1) * B_w(c))
        #    Multiply num and den by q^d:
        #    num_sw = p^(d-1) * q
        #    den_sw = (p - q) * sum_{j=0}^{d-1} w_j * p^j * q^(d-1-j)
        b_scaled = 0
        for j in range(d):
            if w[j] != 0:
                b_scaled += w[j] * int_pow(cp, j) * int_pow(cq, d - 1 - j)
        num_sw = int_pow(cp, d - 1) * cq
        den_sw = (cp - cq) * b_scaled
        check(den_sw - num_sw == pt, "den_sw - num_sw must equal P_tilde_scaled")
        check(0 < num_sw < den_sw, "s_w(c) must lie in (0, 1)")

        # 3. Check s_w(c) < s = s_num / s_den < 1
        check(0 < s_num < s_den, "s must lie in (0, 1)")
        check(num_sw * s_den < s_num * den_sw, "must have s_w(c) < s")

        # 4. Check bracketed exponent in Theorem 3 proof is strictly negative:
        #    k2 / (c - 1) - s * (B_w(c) / c^(d-1)) * k1 < 0
        #    <=> k2 / (c - 1) < (s_num / s_den) * (den_sw / ((c - 1) * num_sw)) * k1
        #    <=> k2 * s_den * num_sw < k1 * s_num * den_sw
        gap_num = k1 * s_num * den_sw - k2 * s_den * num_sw
        check(gap_num > 0, "Hausdorff cylinder-cover exponent must be strictly negative")

        # 5. Certify strict decay of the exact base-2 exponent of N_N * delta_N^s:
        #    log_2(N_N * delta_N^s) <= s + c^(N+1) * (-gap_num / ((c-1) * s_den * num_sw / ...))
        #    More directly, compute exact scaled exponent E_N = log_2(N_N * delta_N^s) - s
        #    multiplied by D_exp = (cp - cq) * s_den * int_pow(cp, d - 1) * int_pow(cq, big_n):
        #    In fact, since log_2(C_2) = k2 and log_2(C_1) = k1:
        #    exp_coeff = k2/(c-1) - s * (B_w(c)/c^(d-1)) * k1
        #              = (k2 * s_den * num_sw - k1 * s_num * den_sw) / (s_den * (c-1) * num_sw / q) ...
        #    Compute directly:
        #    k2 / ((cp - cq)/cq) - (s_num/s_den) * (b_scaled / (cp^(d-1))) * k1
        #    Common denominator: (cp - cq) * s_den * cp^(d-1)
        #    Numerator: k2 * cq * s_den * cp^(d-1) - k1 * s_num * (cp - cq) * b_scaled
        #             = k2 * s_den * num_sw - k1 * s_num * den_sw = -gap_num < 0!
        common_den = (cp - cq) * s_den * int_pow(cp, d - 1)
        # Find N where c^(N+1) * gap_num / common_den > 101 (so N_N * delta_N^s < 2^(s - 101) < 2^(-100))
        reached = False
        for big_n in range(d + 1, 80):
            lhs_decay = int_pow(cp, big_n + 1) * gap_num
            rhs_scale = int_pow(cq, big_n + 1) * common_den
            check(cp > cq, "c must exceed 1")
            if lhs_decay > 101 * rhs_scale:
                reached = True
                break
        check(reached, "cylinder cover bound failed to drop below 2^-100")

    print(
        "Suite 5 PASS:",
        len(cases),
        "Hausdorff phase-transition benchmarks certified (s_w(c) < 1 and exact cover decay < 2^-100).",
    )


def suite_6_lucas_chebyshev():
    """Suite 6: Theorem 4(2) — Lucas-Chebyshev recurrence and exact telescoping rational sum."""
    checks_done = 0
    for m in (3, 4, 5, 7, 10):
        y = [m]
        for _ in range(7):
            y_prev = y[-1]
            y_next = y_prev * y_prev - 2
            check(y_next > y_prev, "y_n must be strictly increasing")
            check(
                y_next * y_next - 4 == y_prev * y_prev * (y_prev * y_prev - 4),
                "Lucas-Chebyshev identity y_{n+1}^2 - 4 == y_n^2(y_n^2 - 4) failed",
            )
            y.append(y_next)

        # Accumulate exact rational partial sum num/den = sum_{k=0}^{N-1} 4^k / y_k^2
        # and verify num/den == 1/(m^2 - 4) - 4^N / (y_N^2 - 4) by exact cross-multiplication
        ps_num = 0
        ps_den = 1
        m2_minus_4 = m * m - 4
        for big_n in range(1, 8):
            term_num = int_pow(4, big_n - 1)
            term_den = y[big_n - 1] * y[big_n - 1]
            ps_num = ps_num * term_den + term_num * ps_den
            ps_den = ps_den * term_den

            # RHS = 1 / (m^2 - 4) - 4^N / (y_N^2 - 4)
            #     = ((y_N^2 - 4) - 4^N * (m^2 - 4)) / ((m^2 - 4) * (y_N^2 - 4))
            yn2_minus_4 = y[big_n] * y[big_n] - 4
            rhs_num = yn2_minus_4 - int_pow(4, big_n) * m2_minus_4
            rhs_den = m2_minus_4 * yn2_minus_4
            check(
                ps_num * rhs_den == rhs_num * ps_den,
                "Lucas-Chebyshev telescoping identity failed",
            )
            checks_done += 1

    print(
        "Suite 6 PASS: 5 base values m in {3,4,5,7,10},",
        checks_done,
        "exact telescoping rational identities certified.",
    )


def main():
    suite_1_lemmas()
    suite_2_classification_and_table()
    suite_3_d6_and_multiroot()
    suite_4_unbounded_separation()
    suite_5_hausdorff_phase_transition()
    suite_6_lucas_chebyshev()
    print("ALL 6 SUITES PASSED.")


main()
