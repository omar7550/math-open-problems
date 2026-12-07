#!/usr/bin/env python3
"""Exact-integer verification suite for:
  Breaking the 2/3 Barrier and Tightening Sum-Difference Exponents
  for Leaf-to-Leaf Path Lengths in 1-3 Trees.

Pure Python, zero imports, zero floating-point arithmetic, zero true division,
zero assert statements; runs identically under python3 -I -B and python3 -I -B -O.
"""


def fail(msg):
    raise RuntimeError("VERIFICATION FAILURE: " + msg)


def check(cond, msg):
    if not cond:
        fail(msg)


def binom(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def sumset(A, B):
    return {a + b for a in A for b in B}


def diffset(A, B):
    return {a - b for a in A for b in B}


def lcg_next(state):
    return (1103515245 * state + 12345) & 0x7FFFFFFF


def floor_log2(x):
    check(x >= 1, "floor_log2 requires x >= 1")
    return x.bit_length() - 1


def ceil_div(a, b):
    check(b > 0, "ceil_div requires b > 0")
    return (a + b - 1) // b


def int_pow(base, exp):
    check(exp >= 0, "int_pow requires non-negative exponent")
    res = 1
    cur = base
    e = exp
    while e > 0:
        if e & 1:
            res *= cur
        cur *= cur
        e >>= 1
    return res


# ==============================================================================
# SUITE 1: Lemma 1 (Petridis's Lemma, Ruzsa's Triangle Inequality, Three-Block)
# ==============================================================================
def verify_suite1():
    """Verify Lemma 1, exact Petridis minimizer, and Ruzsa map injectivity."""
    structured = [
        ({0, 1, 2, 3}, {0, 2, 4}, {1, 3, 5}, {0, 1, 4, 6}),
        ({1, 2, 5, 7}, {-5, -4, -1, 1}, {1, 2, 5, 7}, {-5, -4, -1, 1}),
        ({0, 1, 2, 6, 9}, {0, 1, 2, 6, 9}, {-9, -8, -7, -3, 0}, {0, 1, 2, 6, 9}),
        ({0, 1, 4, 6}, {0, 1, 4, 6}, {0, 1, 4, 6}, {0, 1, 4, 6}),
        ({0, 2, 5, 11, 17}, {1, 3, 8, 12}, {0, 4, 9, 15}, {2, 6, 7, 13}),
        ({0}, {1, 5, 9}, {2, 3, 7, 11}, {4}),
        ({0, 1, 2, 3, 4, 5}, {0, 3, 6, 9}, {1, 4, 7, 10}, {0, 2, 4, 6}),
        ({0, 1, 3, 9}, {0, 1, 3, 9}, {0, 1, 3, 9}, {0, 1, 3, 9}),
    ]

    state = 20261207
    random_tuples = []
    for _ in range(300):
        sets = []
        for _s in range(4):
            state = lcg_next(state)
            sz = 1 + (state % 7)
            cur = set()
            for _k in range(sz):
                state = lcg_next(state)
                cur.add((state % 25) - 10)
            sets.append(cur)
        random_tuples.append(tuple(sets))

    all_cases = structured + random_tuples
    for idx, (X1, X2, Y2, Y3) in enumerate(all_cases):
        S12 = sumset(X1, Y2)
        S13 = sumset(X1, Y3)
        S23 = sumset(X2, Y3)
        D22 = diffset(Y2, X2)

        # 1. Main three-block inequality
        lhs = len(X1) * len(Y3) * len(D22)
        rhs = len(S12) * len(S13) * len(S23)
        check(lhs <= rhs, f"Suite 1 case {idx}: three-block inequality failed")

        # 2. Exact Petridis minimizer U subset X1 (for |X1| <= 10)
        if len(X1) <= 10:
            X1_list = sorted(X1)
            m = len(X1_list)
            best_U = None
            best_num = 1
            best_den = 0
            for mask in range(1, 1 << m):
                U = {X1_list[i] for i in range(m) if (mask >> i) & 1}
                num = len(sumset(U, Y2))
                den = len(U)
                if best_U is None or num * best_den < best_num * den:
                    best_U = U
                    best_num = num
                    best_den = den
            # Check |U + Y2 + Y3| * |U| <= |U + Y2| * |U + Y3|
            UY2 = sumset(best_U, Y2)
            UY2Y3 = sumset(UY2, Y3)
            UY3 = sumset(best_U, Y3)
            check(
                len(UY2Y3) * len(best_U) <= len(UY2) * len(UY3),
                f"Suite 1 case {idx}: Petridis inequality failed",
            )
            # Check |Y2 + Y3| * |X1| <= |X1 + Y2| * |X1 + Y3|
            Y2Y3 = sumset(Y2, Y3)
            check(
                len(Y2Y3) * len(X1) <= len(S12) * len(S13),
                f"Suite 1 case {idx}: Step 1 consequence failed",
            )

        # 3. Exact injectivity of Ruzsa map Phi: (Y2 - X2) x Y3 -> (Y2 + Y3) x (X2 + Y3)
        rep = {}
        for y in sorted(Y2):
            for x in sorted(X2):
                d = y - x
                if d not in rep:
                    rep[d] = (y, x)
        images = set()
        Y2Y3 = sumset(Y2, Y3)
        for d, (yd, xd) in rep.items():
            for z in Y3:
                pair = (yd + z, xd + z)
                check(pair[0] in Y2Y3 and pair[1] in S23, "Suite 1: Phi codomain")
                check(pair not in images, "Suite 1: Phi injectivity failed")
                images.add(pair)
        check(
            len(images) == len(D22) * len(Y3) and len(images) <= len(Y2Y3) * len(S23),
            f"Suite 1 case {idx}: Ruzsa triangle inequality failed",
        )

    print(f"SUITE 1 (Lemma 1 Petridis-Ruzsa 3-block inequality): PASS ({len(all_cases)} cases verified)")


# ==============================================================================
# SUITE 2: Theorem 1 (Block overlap <= 4, Telescoping & Unbounded bounds)
# ==============================================================================
def compute_Sa(seq):
    n = len(seq)
    S = set()
    for i in range(n):
        ai_mi = seq[i] - (i + 1)
        for j in range(i + 1, n):
            S.add(ai_mi + seq[j] + (j + 1))
    return S


def build_periodic_seq_from_uv(U, V, m, n):
    rep = {}
    for u in U:
        for v in V:
            d = u - v
            if 1 <= d <= m and d not in rep:
                rep[d] = u + v
    check(len(rep) == m, f"U - V failed to cover [1, {m}]")
    base = [rep[i] for i in range(1, m + 1)]
    return [base[idx % m] for idx in range(n)]


def verify_suite2():
    """Verify Theorem 1(1)-(2) proofs, block overlaps, telescoping, and constants."""
    # Exact integer checks for numerical constants used in Theorem 1 proofs:
    check(2 * 36 < 12 ** 3, "Suite 2: 72 < 12^3 failed")
    check(12 * (18 ** 2) < 25 ** 3, "Suite 2: 3888 < 25^3 failed")
    check(12 * (22 ** 2) < 18 ** 3, "Suite 2: 5808 < 18^3 failed")
    # 96 * e < 300: using e < 272/100 (since sum_{k=0}^7 1/k! = 13700/5040 < 2.7183 < 2.72)
    check(96 * 272 < 300 * 100, "Suite 2: 96 * 2.72 < 300 failed")
    # ln(2) > 693/1000, so 8*ln(2)/81 > 1/15 (120*693 > 81*1000) and ln(2)/15 > 1/22 (693*22 > 15*1000)
    check(120 * 693 > 81 * 1000, "Suite 2: 8*ln(2)/81 > 1/15 failed")
    check(693 * 22 > 15 * 1000, "Suite 2: ln(2)/15 > 1/22 failed")

    # Test Theorem 1(1) (unbounded sequences): exact odd-index dyadic pigeonhole check
    unbounded_seqs = [
        [1 << (i % 25) for i in range(60)],
        [(i * i * 7 + 3 * i) % 100000 for i in range(80)],
        [1000000000 - i * i for i in range(70)],
        [0 if i % 2 == 0 else 10 ** 8 for i in range(90)],
        [((i * 17) ^ (i * 31)) * 1000 for i in range(100)],
    ]
    for idx, seq in enumerate(unbounded_seqs):
        n = len(seq)
        S = compute_Sa(seq)
        K = 2 * floor_log2(n) + 3
        L = n // K
        check(L >= 1, "Suite 2 unbounded: L >= 1")
        X = []
        Y = []
        for t in range(K):
            lo = t * L
            hi = lo + L
            Xt = {seq[i] - (i + 1) for i in range(lo, hi)}
            Yt = {seq[i] + (i + 1) for i in range(lo, hi)}
            check(len(diffset(Yt, Xt)) >= L, "Suite 2 unbounded: |Yt - Xt| >= L")
            X.append(Xt)
            Y.append(Yt)
        # Find two odd indices (0-based even: 0, 2, 4, ... correspond to 1-based odd 1, 3, 5, ...)
        buckets = {}
        found = None
        for t in range(0, K, 2):
            b = floor_log2(len(X[t]))
            if b in buckets:
                found = (buckets[b], buckets[b] + 1, t)
                break
            buckets[b] = t
        check(found is not None, f"Suite 2 unbounded case {idx}: pigeonhole failed")
        t1, t2, t3 = found
        check(t1 < t2 < t3, "Suite 2 unbounded: t1 < t2 < t3")
        check(2 * len(X[t1]) * len(Y[t3]) > L, "Suite 2 unbounded: 2|Xt1||Yt3| > L")
        check(2 * (len(S) ** 3) > L * L, f"Suite 2 unbounded case {idx}: 2|S|^3 > L^2")

    # Test Theorem 1(2) (bounded sequences): block overlap <= 4 and exact Case 1 / Case 2 execution
    # Base-13 [DKMMZ26] sets: U = {1,2,5,7}+3 = {4,5,8,10}, V = {-5,-4,-1,1}+2 = {-3,-2,1,3}
    # Check: U-V = [1, 13], U+V subset [1, 13]
    U13 = {4, 5, 8, 10}
    V13 = {-3, -2, 1, 3}
    # Base-19 literal C=1 sets (k=1 shifted): A = {0,1,2,6,9}
    # U19 = A + 5 = {5,6,7,11,14}, V19 = A - 5 = {-5,-4,-3,1,4}; U19 - V19 = [1, 19], U19 + V19 subset [0, 18]
    U19 = {5, 6, 7, 11, 14}
    V19 = {-5, -4, -3, 1, 4}

    bounded_tests = [
        ("alt-01 M=1", [i % 2 for i in range(48)], 1),
        ("mod3 M=2", [i % 3 for i in range(60)], 2),
        ("const-0 M=3", [0] * 72, 3),
        ("sawtooth M=5", [i % 6 for i in range(120)], 5),
        ("ramp-down M=5", [5 - (i % 6) for i in range(120)], 5),
        ("triangle M=8", [min(i % 16, 16 - (i % 16)) for i in range(192)], 8),
        ("periodic-13 M=13", build_periodic_seq_from_uv(U13, V13, 13, 180), 13),
        ("periodic-19 M=19", build_periodic_seq_from_uv(U19, V19, 19, 260), 19),
    ]
    # Add deterministic pseudorandom bounded sequence
    st = 9876543
    rseq = []
    for _ in range(150):
        st = lcg_next(st)
        rseq.append(st % 11)
    bounded_tests.append(("pseudorandom M=10", rseq, 10))

    for name, seq, M in bounded_tests:
        n = len(seq)
        check(all(0 <= x <= M for x in seq), f"{name}: sequence out of [0, M]")
        S = compute_Sa(seq)
        T = n // M
        check(T >= 12, f"{name}: T >= 12")
        X = []
        Y = []
        for t in range(T):
            lo = t * M
            hi = lo + M
            Xt = {seq[i] - (i + 1) for i in range(lo, hi)}
            Yt = {seq[i] + (i + 1) for i in range(lo, hi)}
            check(len(diffset(Yt, Xt)) >= M, f"{name}: |Yt-Xt| >= M")
            X.append(Xt)
            Y.append(Yt)

        # Verify S_d overlap multiplicity <= 4
        Sd = []
        for d in range(1, T):
            lo_val = (d - 1) * M + 1
            hi_val = (d + 3) * M - 1
            sd_set = {x for x in S if lo_val <= x <= hi_val}
            Sd.append(sd_set)
        sum_sd = sum(len(sd) for sd in Sd)
        check(sum_sd <= 4 * len(S), f"{name}: sum |S_d| <= 4|S| failed")

        # Verify X_{t1} + Y_{t2} subset S_{t2 - t1}
        for t1 in range(T):
            for t2 in range(t1 + 1, T):
                d = t2 - t1
                ss = sumset(X[t1], Y[t2])
                check(ss.issubset(Sd[d - 1]), f"{name}: X_t1 + Y_t2 not in S_d")

        # Execute Case 1 / Case 2 with K = 1 (since M <= 20 < e^9)
        q = T // 6
        J = range(q, 5 * q)  # 0-based indices for blocks q+1 .. 5q
        case1 = any((len(X[t]) ** 3 >= M * M) or (len(Y[t]) ** 3 >= M * M) for t in J)
        if case1:
            check(4 * len(S) * 4 * len(S) * 4 * len(S) >= (q ** 3) * M * M, f"{name}: Case 1")
        else:
            K = 1
            A = (2 * q - 1) // K
            check(A >= q // K, f"{name}: A >= q/K")
            for a in range(1, A + 1):
                # 0-based block indices for 1-based r_j = (q + 1) + 2*a*j in J = [q + 1, 5q]:
                r_pts = [q + 2 * a * j for j in range(K + 1)]
                check(q <= r_pts[0] and r_pts[-1] <= 5 * q - 2, f"{name}: r_0..r_K inside J")
                # Check telescoping product > M^{-1/3} => (|X_{r0}|/|X_{rK}|)^3 > 1/M
                check((len(X[r_pts[0]]) ** 3) * M > (len(X[r_pts[-1]]) ** 3), f"{name}: telescope")
                found_j = False
                for j in range(K):
                    t1 = r_pts[j]
                    t2 = t1 + a
                    t3 = r_pts[j + 1]
                    if int_pow(len(X[t1]), 3 * K) * M > int_pow(len(X[t3]), 3 * K):
                        found_j = True
                        lhs_pow = int_pow((len(Sd[a - 1]) ** 2) * len(Sd[2 * a - 1]), 3 * K)
                        rhs_pow = int_pow(M, 6 * K - 1)
                        check(lhs_pow > rhs_pow, f"{name}: exact Case 2 power bound")
                        break
                check(found_j, f"{name}: j* exists")

    # Exercise ALL THREE T < 12K subcases of Theorem 1(2), including both K = 1 and K = 2:
    # (a) n <= 300: n = 60, M = 10, K = 1, T = 6 < 12
    seq_a = [i % 11 for i in range(60)]
    S_a = compute_Sa(seq_a)
    check(len(S_a) >= 1 and ((300 * 1 * len(S_a)) ** 3) * 10 >= 60 ** 3, "Suite 2: T<12K subcase (a)")

    # (b) n > 300 and M >= n (tested at both K = 1 and K = 2):
    seq_b1 = [(i * 37) % 401 for i in range(350)]
    S_b1 = compute_Sa(seq_b1)
    check(350 > 300 and 400 >= 350 and 350 // 400 == 0, "Suite 2: subcase (b) K=1 params")
    check(((300 * 1 * len(S_b1)) ** 3) * 400 >= 350 ** 3, "Suite 2: T<12K subcase (b) K=1")
    check(((12 * len(S_b1)) ** 3) * ((floor_log2(2 * 350) + 1) ** 2) >= 350 ** 2, "Suite 2: (b) K=1 unbounded")

    seq_b2 = [(i * 97) % 9001 for i in range(350)]
    S_b2 = compute_Sa(seq_b2)
    # K = 2 since e^9 < 8104 < 9000 < e^18
    check(350 > 300 and 9000 > 8103 and 9000 >= 350, "Suite 2: subcase (b) K=2 params")
    check(((300 * 2 * len(S_b2)) ** 3) * 9000 >= 350 ** 3, "Suite 2: T<12K subcase (b) K=2")

    # (c) n > 300 and 1 <= T < 12K:
    #     - K = 1: n = 400, M = 100, T = 4 in [1, 11]
    seq_c1 = [(i * 23) % 101 for i in range(400)]
    S_c1 = compute_Sa(seq_c1)
    check(400 > 300 and 1 <= 400 // 100 < 12 and 400 < 100000 and floor_log2(2 * 400) + 1 <= 18, "Suite 2: (c) K=1 params")
    check(((300 * 1 * len(S_c1)) ** 3) * 100 >= 400 ** 3, "Suite 2: T<12K subcase (c) K=1")

    #     - K = 2: M = 8281 = 91^2 (> 8103 > e^9, so K = 2), n = 10000 (T = 1 in [1, 23])
    #       Verify both the exact K >= 2 proof inequalities and the actual sequence bound!
    M_k2 = 91 * 91
    K_k2 = 2
    n_c2 = 10000
    check(M_k2 > 8103 and 1 <= n_c2 // M_k2 < 12 * K_k2, "Suite 2: (c) K=2 params")
    # Proof check: (12 K)^2 < M_k2 (so 12 K < M^{1/2} and n < 12 K M < M^{3/2})
    check((12 * K_k2) ** 2 < M_k2 and n_c2 < 12 * K_k2 * M_k2, "Suite 2: (c) K=2 M^{3/2} bound")
    check(n_c2 ** 2 < M_k2 ** 3, "Suite 2: (c) K=2 n < M^{3/2}")

    # Now verify the FULL K = 2, T = 24 >= 12K Case 2 telescoping proof on the periodic r = 91
    # block-sawtooth sequence of period M = 91^2 = 8281 (length n = 24 * 8281 = 198744):
    #   For 1 <= i <= r^2, write i - 1 = u*r + v (0 <= u, v < r) and a_i = (u + 1)*r - v in [1, r^2].
    #   Then a_i + i = (2*u + 1)*r + 1 (r values) and a_i - i = r - 1 - 2*v (r values).
    # First cross-check the exact block-decomposed S(a) formula against brute-force compute_Sa for r = 3, 4, 5!
    def sawtooth_period(r_val):
        out = []
        for u in range(r_val):
            for v in range(r_val):
                out.append((u + 1) * r_val - v)
        return out

    def sawtooth_exact_Sa(r_val, T_blocks):
        M_val = r_val * r_val
        X1 = {r_val - 1 - 2 * v for v in range(r_val)}
        Y1 = {(2 * u + 1) * r_val + 1 for u in range(r_val)}
        # Same-block pairs (u1, v1) < (u2, v2): either u1 < u2 (any v1, u2 >= 1) or u1 == u2 and v1 < v2
        same_block = set()
        for v1 in range(r_val):
            x_val = r_val - 1 - 2 * v1
            for u2 in range(1, r_val):
                same_block.add(x_val + (2 * u2 + 1) * r_val + 1)
            if v1 < r_val - 1:
                same_block.add(x_val + r_val + 1)
        cross_base = sumset(X1, Y1)
        S_all = set(same_block)
        for d in range(1, T_blocks):
            shift = d * M_val
            for val in cross_base:
                S_all.add(val + shift)
        return X1, Y1, cross_base, S_all

    for r_chk in (3, 4, 5):
        per = sawtooth_period(r_chk)
        full_seq = per * 3
        _, _, _, S_fast = sawtooth_exact_Sa(r_chk, 3)
        S_brute = compute_Sa(full_seq)
        check(S_fast == S_brute, f"Suite 2: sawtooth exact S(a) mismatch at r={r_chk}")

    # Also verify subcase (c) K=2 using the first M = 8281 entries of any 10000-term periodic
    # extension as a valid lower-bound witness |S(a)| >= |S(a_{1..8281})| = |S_1block|:
    _, _, _, S_1block = sawtooth_exact_Sa(91, 1)
    check(
        ((300 * K_k2 * len(S_1block)) ** 3) * M_k2 >= n_c2 ** 3,
        "Suite 2: (c) K=2 lower-bound witness |S_1block| satisfies Theorem 1(2) bound",
    )

    # Full K = 2, T = 24 >= 12K Case 2 telescoping verification at M = 8281 = 91^2, n = 198744!
    T_k2 = 24
    q_k2 = T_k2 // 6
    check(T_k2 >= 12 * K_k2 and q_k2 == 4 and q_k2 >= 2 * K_k2, "Suite 2: K=2 T, q checks")
    X1_k2, Y1_k2, cross_k2, S_k2 = sawtooth_exact_Sa(91, T_k2)
    check(len(X1_k2) == 91 and len(Y1_k2) == 91, "Suite 2: K=2 |X_t| = |Y_t| = 91")
    check(91 ** 3 < M_k2 * M_k2 and 91 ** 3 > M_k2, "Suite 2: K=2 strictly in Case 2 (M^{1/3} < |X_t| < M^{2/3})")
    # Check |S_d| overlap <= 4|S(a)| and X_{t1} + Y_{t2} subset S_{t2 - t1}
    Sd_k2 = []
    for d in range(1, T_k2):
        lo_val = (d - 1) * M_k2 + 1
        hi_val = (d + 3) * M_k2 - 1
        sd_set = {x for x in S_k2 if lo_val <= x <= hi_val}
        # Verify cross_k2 + d*M_k2 subset sd_set
        shift = d * M_k2
        for val in cross_k2:
            check(lo_val <= val + shift <= hi_val and (val + shift) in sd_set, "Suite 2: K=2 X+Y in S_d")
        Sd_k2.append(sd_set)
    check(sum(len(sd) for sd in Sd_k2) <= 4 * len(S_k2), "Suite 2: K=2 sum |S_d| <= 4|S|")
    A_k2 = (2 * q_k2 - 1) // K_k2
    check(A_k2 == 3 and A_k2 >= q_k2 // K_k2, "Suite 2: K=2 A >= q/K")
    # Explicit 1-based block indices in middle range J = [q + 1, 5q] = [5, 20]:
    for a in range(1, A_k2 + 1):
        r_pts_1based = [(q_k2 + 1) + 2 * a * j for j in range(K_k2 + 1)]
        check(
            len(r_pts_1based) == 3
            and q_k2 + 1 <= r_pts_1based[0]
            and r_pts_1based[-1] <= 5 * q_k2 - 1,
            "Suite 2: K=2 1-based r_0, r_1, r_2 inside J = [q+1, 5q]",
        )
        for j in range(K_k2):
            t1_1b = r_pts_1based[j]
            t2_1b = t1_1b + a
            t3_1b = r_pts_1based[j + 1]
            check(
                q_k2 + 1 <= t1_1b < t2_1b < t3_1b <= 5 * q_k2 - 1,
                "Suite 2: K=2 1-based triple (t1, t2, t3) inside J",
            )
        # All |X_t| = 91, so telescoping ratio is 1 > M^{-1/3}, and j* = 0 satisfies the exact power bound!
        check(int_pow(91, 3 * K_k2) * M_k2 > int_pow(91, 3 * K_k2), "Suite 2: K=2 telescoping step")
        lhs_pow = int_pow((len(Sd_k2[a - 1]) ** 2) * len(Sd_k2[2 * a - 1]), 3 * K_k2)
        rhs_pow = int_pow(M_k2, 6 * K_k2 - 1)
        check(lhs_pow > rhs_pow, f"Suite 2: K=2 Case 2 power bound at a={a}")
    # Also verify the final Theorem 1(2) inequality at K = 2, n = 24 * 8281:
    n_k2 = T_k2 * M_k2
    check(((300 * K_k2 * len(S_k2)) ** 3) * M_k2 >= n_k2 ** 3, "Suite 2: K=2 final bound")

    print(
        f"SUITE 2 (Theorem 1 block overlap <= 4, K=1 & K=2 telescoping, T<12K & unbounded): PASS "
        f"({len(unbounded_seqs)} unbounded + {len(bounded_tests)} K=1 bounded + K=2 M=8281 + 3 T<12K subcases)"
    )


# ==============================================================================
# SUITE 3: Theorem 2 (Explicit 1-3 Trees, BFS Leaf Distances & Lemma 6)
# ==============================================================================
def build_13_tree(a_period, n_target):
    """Build the [DKMMZ26, Section 3.1] 1-3 tree T_n((a_i)) on n_target (even) vertices.
    Returns (adj, leaves, spine_nodes, sub_leaves) where adj is adjacency list.
    """
    check(n_target >= 4 and n_target % 2 == 0, "1-3 tree requires even n >= 4")
    m = len(a_period)
    # Find smallest t >= 1 with 2 + sum_{i=1}^t 2^{a'_i} >= n_target
    t = 0
    total = 2
    depths = []
    while total < n_target:
        d = a_period[t % m]
        depths.append(d)
        total += 1 << d
        t += 1

    adj = []

    def add_node():
        adj.append([])
        return len(adj) - 1

    def add_edge(u, v):
        adj[u].append(v)
        adj[v].append(u)

    # Spine v_0, v_1, ..., v_{t+1}
    spine = [add_node() for _ in range(t + 2)]
    for i in range(t + 1):
        add_edge(spine[i], spine[i + 1])

    # Helper to attach a full binary tree of size 2^d - 1 rooted at a child of v_i
    # Wait: a perfect binary tree of depth d from v_i has root r_i (depth 1 from v_i)
    # and 2^{d-1} leaves at depth d from v_i, total 2^d - 1 vertices; plus v_i itself gives 2^d vertices!
    sub_leaves = []

    def attach_binary_tree_with_leaves(parent, num_leaves):
        """Attach a full binary tree with num_leaves leaves as a child of parent.
        Total new vertices added = 2 * num_leaves - 1 (so with parent: 2 * num_leaves).
        All leaves are at depth floor(log2(num_leaves))+1 or ceil(log2(num_leaves))+1 from parent.
        """
        root = add_node()
        add_edge(parent, root)
        if num_leaves == 1:
            return [root]
        # Build BFS full binary tree with exactly num_leaves leaves (and num_leaves - 1 internal nodes)
        cur_leaves = [root]
        while len(cur_leaves) < num_leaves:
            u = cur_leaves.pop(0)
            c1 = add_node()
            c2 = add_node()
            add_edge(u, c1)
            add_edge(u, c2)
            cur_leaves.append(c1)
            cur_leaves.append(c2)
        return cur_leaves

    for i in range(t - 1):
        num_leaves = 1 << (depths[i] - 1)
        lvs = attach_binary_tree_with_leaves(spine[i + 1], num_leaves)
        sub_leaves.append(lvs)

    # Final subtree T_t has remaining vertices so total is exactly n_target
    rem_verts = n_target - len(adj)
    check(rem_verts >= 1 and rem_verts % 2 == 1, "remaining vertices for T_t must be odd >= 1")
    last_leaves = (rem_verts + 1) // 2
    lvs = attach_binary_tree_with_leaves(spine[t], last_leaves)
    sub_leaves.append(lvs)

    check(len(adj) == n_target, f"tree size mismatch: {len(adj)} != {n_target}")
    leaves = []
    for u in range(n_target):
        deg = len(adj[u])
        check(deg == 1 or deg == 3, f"vertex {u} has degree {deg}, not in {{1, 3}}")
        if deg == 1:
            leaves.append(u)
    return adj, leaves, spine, sub_leaves


def bfs_distances(adj, start):
    n = len(adj)
    dist = [-1] * n
    dist[start] = 0
    queue = [start]
    head = 0
    while head < len(queue):
        u = queue[head]
        head += 1
        du = dist[u]
        for w in adj[u]:
            if dist[w] == -1:
                dist[w] = du + 1
                queue.append(w)
    return dist


def verify_suite3():
    """Verify Theorem 2: explicit 1-3 trees, BFS leaf-to-leaf distances, and Lemma 6."""
    # 1. Verify [DKMMZ26, Theorem 5(ii)] single-leaf barrier trees and compare single-leaf vs multi-leaf!
    tree_configs = []
    for r in (2, 3):
        m_len = r * r
        seq = [((i + r - 1) // r) * r - ((i - 1) % r) for i in range(1, m_len + 1)]
        # Make depths modest so full tree fits in small vertex count
        tree_configs.append((f"DKMMZ-Thm5ii r={r}", seq, 300 if r == 2 else 600))

    # Also test periodic sequence from base-13 shifted to small depths in [1, 5]
    small_seq = [1, 2, 1, 3, 2, 4, 1, 2, 3, 1, 2, 1]
    tree_configs.append(("modest-periodic", small_seq, 200))

    for name, a_seq, n_verts in tree_configs:
        adj, leaves, spine, sub_leaves = build_13_tree(a_seq, n_verts)
        # Compute all-pairs leaf-to-leaf distances
        all_dists = set()
        max_single_leaf = 0
        for u in leaves:
            dmap = bfs_distances(adj, u)
            u_dists = {dmap[v] for v in leaves}
            if len(u_dists) > max_single_leaf:
                max_single_leaf = len(u_dists)
            all_dists |= u_dists
        # Check that picking one leaf x_i from each complete subtree T_i (i < t) gives exact S(a)
        t_full = len(sub_leaves) - 1
        if t_full >= 2:
            reps = [sub_leaves[i][0] for i in range(t_full)]
            a_vals = [a_seq[i % len(a_seq)] for i in range(t_full)]
            expected_Sa = compute_Sa(a_vals)
            actual_rep_dists = set()
            for i in range(t_full):
                dmap = bfs_distances(adj, reps[i])
                for j in range(i + 1, t_full):
                    d_ij = dmap[reps[j]]
                    check(
                        d_ij == a_vals[i] + a_vals[j] + (j - i),
                        f"{name}: exact leaf distance formula mismatch",
                    )
                    actual_rep_dists.add(d_ij)
            check(actual_rep_dists == expected_Sa, f"{name}: S(a) mismatch")
            check(expected_Sa.issubset(all_dists), f"{name}: S(a) subset of tree lengths")
            check(len(all_dists) > max_single_leaf, f"{name}: strict multi-leaf > single-leaf failed")
            if name == "modest-periodic":
                check(
                    len(expected_Sa) > max_single_leaf,
                    f"{name}: expected |S(a)| > max_single_leaf separation",
                )

    # 2. Verify Lemma 6 (rooted binary tree with L leaves at common depth a) directly
    for depth in range(1, 7):
        # Full binary tree of depth `depth` has 2^depth leaves at depth `depth`
        # Build rooted binary tree of depth `depth` and test subsets of leaves
        # In a rooted binary tree, distance between leaves i, j (0 <= i, j < 2^depth) is 2 * (depth - lcp(i, j))
        num_lvs = 1 << depth
        # Test full set and several subsets of equal-depth leaves
        subsets = [list(range(num_lvs))]
        if num_lvs >= 4:
            subsets.append(list(range(0, num_lvs, 2)))
            subsets.append(list(range(num_lvs // 2 + 1)))
        for S_lvs in subsets:
            L = len(S_lvs)
            best_wit = 0
            for u in S_lvs:
                dists = {0}
                for v in S_lvs:
                    if u != v:
                        # highest differing bit
                        diff_bit = (u ^ v).bit_length()
                        dists.add(2 * diff_bit)
                if len(dists) > best_wit:
                    best_wit = len(dists)
            # Lemma 6 Case 1: best_wit >= log_2(L) + 1 <=> 2^(best_wit - 1) >= L
            check((1 << (best_wit - 1)) >= L, f"Suite 3 Lemma 6 failed at depth={depth}, L={L}")

    # 3. Verify Theorem 2 exact even/odd diameter vertex bound for all N = 6 .. 199:
    #    For D_max = (N - 1) // 2:
    #      if D = 2*s is even: max vertices = 3 * 2^s - 2
    #      if D = 2*s + 1 is odd: max vertices = 4 * 2^s - 2
    #    Check exact max_v <= 3 * 2^{D/2} - 2 and max_v^2 < 2^N (so max_v < 2^{N/2})!
    for N in range(6, 200):
        D_max = (N - 1) // 2
        s = D_max // 2
        if D_max % 2 == 0:
            max_v = 3 * (1 << s) - 2
        else:
            max_v = 4 * (1 << s) - 2
        # Check (max_v + 2)^2 <= 9 * 2^{D_max} and max_v^2 < 2^N
        check((max_v + 2) * (max_v + 2) <= 9 * (1 << D_max), f"Suite 3 bound 1 failed at N={N}")
        check(max_v * max_v < (1 << N), f"Suite 3 bound 2 (max_v < 2^(N/2)) failed at N={N}")

    print(
        f"SUITE 3 (Theorem 2 explicit 1-3 trees, BFS distances & Lemma 6): PASS "
        f"({len(tree_configs)} trees + binary depths 1..6 + N=6..199 even/odd diameter checks)"
    )


# ==============================================================================
# SUITE 4: Lemmas 2, 3, 4 (Signed-Digit Base-B, Linear Hash, Greedy Cover, Prop 10)
# ==============================================================================
def verify_signed_digit(B, U0, V0, k_max):
    check(all(0 <= u < B for u in U0), f"B={B}: U0 out of [0, B-1]")
    check(all(0 <= v < B for v in V0), f"B={B}: V0 out of [0, B-1]")
    D0 = diffset(U0, V0)
    check(0 in D0 and 1 in D0, f"B={B}: {{0, 1}} not in U0 - V0")
    mod_cov = {d % B for d in D0}
    check(len(mod_cov) == B, f"B={B}: U0 - V0 does not cover Z_B")

    S0 = sumset(U0, V0)
    Uk = {0}
    Vk = {0}
    last_res = None
    for k in range(1, k_max + 1):
        Uk = {x * B + u for x in Uk for u in U0}
        Vk = {y * B + v for y in Vk for v in V0}
        if k >= 2:
            m = int_pow(B, k - 1)
            Uk1 = {x + 1 for x in Uk}
            Vk1 = {y + 1 for y in Vk}
            Dk = diffset(Uk1, Vk1)
            Sk = sumset(Uk1, Vk1)
            # Check [0, m] subset Uk - Vk (and hence [1, m] subset Uk1 - Vk1)
            for z in range(0, m + 1):
                check(z in Dk, f"B={B}, k={k}: missing {z} in Uk1 - Vk1")
            check(min(Sk) >= 1 and max(Sk) <= 2 * B * m, f"B={B}, k={k}: Sk range")
            check(len(Sk) <= int_pow(len(S0), k), f"B={B}, k={k}: |Sk| <= |S0|^k")
            last_res = (Uk1, Vk1, m, 2 * B)
    check(last_res is not None, f"B={B}: k_max must be >= 2")
    return last_res


def verify_suite4():
    """Verify Lemmas 2, 3, 4 on concrete instances."""
    # 1. Verify Lemma 3 signed-digit coverage across multiple bases
    signed_cases = [
        (5, {0, 1, 2, 4}, {0, 1, 3}, 2),
        (7, {0, 1, 3}, {0, 1, 3}, 3),
        (13, {0, 1, 3, 9}, {0, 1, 3, 9}, 2),
        (19, {0, 1, 2, 6, 9}, {0, 1, 2, 6, 9}, 2),
        (21, {0, 1, 4, 14, 16}, {0, 1, 4, 14, 16}, 2),
        (31, {0, 1, 3, 8, 12, 18}, {0, 1, 3, 8, 12, 18}, 2),
    ]
    for B, U0, V0, km in signed_cases:
        verify_signed_digit(B, U0, V0, km)

    # 2. Execute the FULL Lemma 4 pipeline (Cartesian lift, prime p, non-proportionality over F_p,
    #    linear hash with |S0| > p/2, deterministic greedy cover in <= floor(log2 p) + 1 steps,
    #    exact |U0 + V0| <= (2t + 2) |A + B|^{s-1}, and Lemma 3 interval coverage!)
    # Take A = B = {0, 1, 3} (|A-B| = 7, |A+B| = 6), s = 3 => D_s = {1} x (A-B)^2 has size 49, R = 3!
    # Pick prime p = 19 (note 2*R + 2 = 8 < 49/4 = 12.25 < 19 < 49/2 = 24.5!)
    A_base = (0, 1, 3)
    B_base = (0, 1, 3)
    D_base = sorted(diffset(A_base, B_base))
    S_base = sumset(A_base, B_base)
    p = 19
    R = max(abs(z) for z in D_base)
    N = len(D_base)
    s = 3
    check(2 * R + 2 < p and 4 * p > int_pow(N, s - 1) and 2 * p < int_pow(N, s - 1), "Suite 4: Bertrand p range")

    As = [(1, a1, a2) for a1 in A_base for a2 in A_base]
    Bs = [(0, b1, b2) for b1 in B_base for b2 in B_base]
    Ds = [(1, d1, d2) for d1 in D_base for d2 in D_base]
    check(len(Ds) == int_pow(N, s - 1), "Suite 4: |Ds| = N^(s-1)")

    # Verify NO TWO distinct vectors in Ds are proportional over F_p
    norm_reps = set()
    for v in Ds:
        # Since v[0] = 1, dividing by v[0] mod p is just (v0%p, v1%p, v2%p)
        key = (v[0] % p, v[1] % p, v[2] % p)
        check(key not in norm_reps, "Suite 4: proportional pair found in Ds mod p")
        norm_reps.add(key)

    # Verify exact expectation E[|phi_c(Ds)|] > p/2 by searching explicit c* in F_p^3
    c_star = None
    for c1 in range(1, p):
        for c2 in range(1, p):
            S0 = {(1 + c1 * d1 + c2 * d2) % p for (_, d1, d2) in Ds}
            if 2 * len(S0) > p:
                c_star = (1, c1, c2)
                break
        if c_star is not None:
            break
    check(c_star is not None, "Suite 4: linear hash c* with |S0| > p/2 not found")

    A0p = {(c_star[0] * x[0] + c_star[1] * x[1] + c_star[2] * x[2]) % p for x in As}
    B0p = {(c_star[0] * y[0] + c_star[1] * y[1] + c_star[2] * y[2]) % p for y in Bs}
    b_star = min(B0p)
    A0 = {(a - b_star) % p for a in A0p}
    B0 = {(b - b_star) % p for b in B0p}
    check(0 in B0, "Suite 4: 0 in B0")
    S0 = {(a - b) % p for a in A0 for b in B0}
    check(2 * len(S0) > p, "Suite 4: |S0| > p/2")

    # Deterministic greedy shift covering
    rem = set(range(p))
    shifts = []
    while rem:
        best_g = 0
        best_hit = -1
        for g in range(p):
            hit = len(rem & {(d + g) % p for d in S0})
            if hit > best_hit:
                best_hit = hit
                best_g = g
        check(2 * best_hit > len(rem), "Suite 4: greedy step halves remaining")
        shifts.append(best_g)
        rem -= {(d + best_g) % p for d in S0}
    t_shifts = len(shifts)
    check(t_shifts <= floor_log2(p) + 1, "Suite 4: t <= floor(log2 p) + 1")

    U0 = {0, 1}
    for g in shifts:
        for a in A0:
            U0.add((a + g) % p)
    V0 = set(B0)
    check(len(sumset(U0, V0)) <= (2 * t_shifts + 2) * int_pow(len(S_base), s - 1), "Suite 4: |U0+V0| bound")

    # Feed (U0, V0) directly into Lemma 3 (k = 2)
    verify_signed_digit(p, U0, V0, 2)

    # 3. Verify Lemma 2(1)-(2) directly:
    # (a) Non-vacuous C = 2, m = 13 pair with |U + V| = 10 < 13!
    #     Shift U13 = {4,5,8,10}, V13 = {-3,-2,1,3} both by +6 => U = {10,11,14,16}, V = {3,4,7,9}.
    #     Then U - V = [1, 13], U + V subset [13, 25] subset [1, 2*13] (C = 2), |U + V| = 10 < 13!
    U_c2 = {10, 11, 14, 16}
    V_c2 = {3, 4, 7, 9}
    m_c2 = 13
    C_c2 = 2
    check(set(range(1, m_c2 + 1)).issubset(diffset(U_c2, V_c2)), "Suite 4 Lemma 2a: [1,13] in U-V")
    UV_c2 = sumset(U_c2, V_c2)
    check(len(UV_c2) == 10 and min(UV_c2) >= 1 and max(UV_c2) <= C_c2 * m_c2, "Suite 4 Lemma 2a: U+V")
    # Non-vacuous M_cut = 1000: all inter-subtree distances <= M_cut lie in A = 2(U+V) + m*[0, ceil(M/m)]
    # Check |A| <= 10 * (77 + 1) = 780 < 1000 (strictly non-vacuous!)
    M_big = 1000
    seq_c2 = build_periodic_seq_from_uv(U_c2, V_c2, m_c2, M_big)
    A_set = {2 * s + ell * m_c2 for s in UV_c2 for ell in range(ceil_div(M_big, m_c2) + 1)}
    check(len(A_set) < M_big, "Suite 4 Lemma 2a: non-vacuous |A| < M_big")
    # Verify every pair 1 <= I < J <= M_big with a_I + a_J + (J - I) <= M_big lands inside A_set
    # (sample all pairs with J <= 200 to keep runtime tiny while checking all residue classes)
    S_c2_200 = compute_Sa(seq_c2[:200])
    S_c2_le = {x for x in S_c2_200 if x <= M_big}
    check(S_c2_le.issubset(A_set), "Suite 4 Lemma 2a: S(a) subset A_set")
    check(len(S_c2_200) <= len(UV_c2) * (ceil_div(200, m_c2) + 1), "Suite 4 Lemma 2(1) non-vacuous")

    # (b) Explicit BFS verification of ALL FOUR structural case inclusions in Lemma 2(2)
    #     on a concrete 1-3 tree with a genuinely truncated final subtree T_t (r >= 1 with
    #     leaves at BOTH depths a_t - r and a_t - r - 1):
    #     With U_small = {1, 2, 4}, V_small = {0, 1}, m_s = 3, C_s = 2:
    #       a_1 = 1, a_2 = 2, a_3 = 5 (period sum 2^1 + 2^2 + 2^5 = 38).
    #     Choosing n_target = 208 gives t = 18 (a_18 = 5) with 5 leaves in T_18 at depths {3, 4},
    #     so r = 1 >= 1 and both a_t - r = 4 and a_t - r - 1 = 3 >= 1 occur!
    U_small = {1, 2, 4}
    V_small = {0, 1}
    m_s = 3
    C_s = 2
    check({1, 2, 3}.issubset(diffset(U_small, V_small)), "Suite 4 Lemma 2b: [1,3] in U-V")
    UV_sum = sumset(U_small, V_small)
    check(min(UV_sum) >= 1 and max(UV_sum) <= C_s * m_s, "Suite 4 Lemma 2b: U+V in [1, Cm]")
    seq_L2 = build_periodic_seq_from_uv(U_small, V_small, m_s, 30)
    adj_L2, lvs_L2, spine_L2, sub_L2 = build_13_tree(seq_L2[:m_s], 208)
    t_sub = len(sub_L2)
    check(t_sub == 18, f"Suite 4 Lemma 2b: expected t=18, got {t_sub}")
    # Verify T_t is genuinely truncated with r >= 1 and leaves at BOTH a_t - r and a_t - r - 1:
    a_t = seq_L2[(t_sub - 1) % m_s]
    dm_vt = bfs_distances(adj_L2, spine_L2[t_sub])
    tt_depths = {dm_vt[v] for v in sub_L2[t_sub - 1]}
    check(len(tt_depths) == 2 and max(tt_depths) - min(tt_depths) == 1, "Suite 4 Lemma 2b: T_t two consecutive depths")
    r_trunc = a_t - max(tt_depths)
    check(r_trunc >= 1 and min(tt_depths) == a_t - r_trunc - 1 and min(tt_depths) >= 1, "Suite 4 Lemma 2b: r >= 1")

    M_cut = 30
    q_max = ceil_div(M_cut, m_s)
    A_small = {2 * s + ell * m_s for s in UV_sum for ell in range(q_max + 1)}
    A_trunc = {x - r_trunc for x in A_small} | {x - r_trunc - 1 for x in A_small}
    U_set_v0 = {2 * u + ell * m_s for u in U_small for ell in range(q_max + 1)}
    rt = (t_sub + 1) % m_s
    V_set_vt1 = {rt + 2 * v + ell * m_s for v in V_small for ell in range(q_max + 1)}

    # Case 1: Same subtree T_i (1 <= i <= t): all distances <= 2 * C_s * m_s
    for idx_i, lvs_i in enumerate(sub_L2):
        for u in lvs_i:
            dm = bfs_distances(adj_L2, u)
            for v in lvs_i:
                check(dm[v] <= 2 * C_s * m_s, "Suite 4 Lemma 2b: same-subtree <= 2Cm")

    # Case 2: Different complete subtrees 1 <= I < J < t: distance <= M_cut lies in A_small
    for I_idx in range(t_sub - 1):
        dm = bfs_distances(adj_L2, sub_L2[I_idx][0])
        for J_idx in range(I_idx + 1, t_sub - 1):
            d_val = dm[sub_L2[J_idx][0]]
            if d_val <= M_cut:
                check((J_idx - I_idx) < M_cut, "Suite 4 Lemma 2b: J - I < M_cut")
                check(d_val in A_small, "Suite 4 Lemma 2b: inter-subtree in A")

    # Case 3: One leaf in complete T_I (1 <= I < t), one leaf v in truncated T_t:
    #         verify t - I < M_cut from the actual truncated distance and d_T(u, v) in (A - r) U (A - r - 1)!
    checked_trunc_pairs = 0
    for I_idx in range(t_sub - 1):
        dm = bfs_distances(adj_L2, sub_L2[I_idx][0])
        for v_leaf in sub_L2[t_sub - 1]:
            d_val = dm[v_leaf]
            if d_val <= M_cut:
                check((t_sub - 1 - I_idx) < M_cut, "Suite 4 Lemma 2b: t - I < M_cut")
                check(d_val in A_trunc, "Suite 4 Lemma 2b: T_I to truncated T_t not in (A - r) U (A - r - 1)")
                checked_trunc_pairs += 1
    check(checked_trunc_pairs > 0, "Suite 4 Lemma 2b: expected at least one T_I-to-T_t pair <= M_cut")

    # Case 4: Spine endpoints v_0 and v_{t+1} (including v_0 to v_{t+1} and T_t, plus T_J and T_I)
    dm_v0 = bfs_distances(adj_L2, spine_L2[0])
    v0_special = {dm_v0[spine_L2[-1]]} | {dm_v0[v] for v in sub_L2[t_sub - 1]}
    check(len(v0_special) <= 3, "Suite 4 Lemma 2b: v_0 to v_{t+1} and T_t gives <= 3 lengths")
    for J_idx in range(t_sub - 1):
        d_val = dm_v0[sub_L2[J_idx][0]]
        if d_val <= M_cut:
            check(d_val in U_set_v0, "Suite 4 Lemma 2b: v0 distance in 2U + m*ell")
    dm_vt1 = bfs_distances(adj_L2, spine_L2[-1])
    vt1_tt = {dm_vt1[v] for v in sub_L2[t_sub - 1]}
    check(len(vt1_tt) <= 2, "Suite 4 Lemma 2b: v_{t+1} to T_t gives <= 2 lengths")
    for I_idx in range(t_sub - 1):
        d_val = dm_vt1[sub_L2[I_idx][0]]
        if d_val <= M_cut:
            check(d_val in V_set_vt1, "Suite 4 Lemma 2b: vt+1 distance in rt + 2V + m*ell")

    # (c) Exact-integer verification of the full Lemma 2(2) cardinality hypothesis m^{1 - beta} >= 4
    #     on the base-19 literal C = 1 construction at k = 6 (m = 19^6, |U_6 + V_6| = 14^6 = m^beta):
    #     Here m^{2 - beta} = m^2 / |U_6 + V_6| is exact, so M = floor(m^{2 - beta}) = (m * m) // uv_sz!
    m_hyp = 19 ** 6
    uv_hyp = 14 ** 6
    C_hyp = 1
    check(4 * uv_hyp <= m_hyp, "Suite 4 Lemma 2c: m^{1 - beta} >= 4 failed at base-19 k=6")
    M_hyp = (m_hyp * m_hyp) // uv_hyp
    check(2 * M_hyp * uv_hyp >= m_hyp * m_hyp, "Suite 4 Lemma 2c: M >= (1/2) m^{2 - beta}")
    A_card_ub = uv_hyp * (ceil_div(M_hyp, m_hyp) + 1)
    check(A_card_ub <= 2 * m_hyp, "Suite 4 Lemma 2c: |A| <= 2m")
    total_card_ub = 2 * C_hyp * m_hyp + 2 * m_hyp + 4 * m_hyp + (2 * m_hyp + 3) + (2 * m_hyp + 2)
    check(total_card_ub == (2 * C_hyp + 10) * m_hyp + 5 <= (2 * C_hyp + 11) * m_hyp, "Suite 4 Lemma 2c: total <= (2C+11)m")

    print(
        f"SUITE 4 (Lemmas 2-4 signed-digit, linear hash p={p}, greedy cover t={t_shifts}, "
        f"Gen Prop 10 BFS+trunc r={r_trunc} & m^(1-beta)>=4): PASS"
    )


# ==============================================================================
# SUITE 5: Theorem 3 (Hennecart-Robert-Yudin Simplex & Exact Pell Certificates)
# ==============================================================================
def gen_simplex(d, r):
    if d == 1:
        return [(x,) for x in range(r + 1)]
    out = []
    for x in range(r + 1):
        for rest in gen_simplex(d - 1, r - x):
            out.append((x,) + rest)
    return out


def dp_simplex_diff(d, r):
    """Exact count of |A_{d, r} - A_{d, r}| via integer DP."""
    dp = [[0] * (r + 1) for _ in range(r + 1)]
    dp[0][0] = 1
    for _ in range(d):
        ndp = [[0] * (r + 1) for _ in range(r + 1)]
        for p in range(r + 1):
            row_p = dp[p]
            for n in range(r + 1):
                v = row_p[n]
                if v == 0:
                    continue
                ndp[p][n] += v
                for a in range(1, r - p + 1):
                    ndp[p + a][n] += v
                for b in range(1, r - n + 1):
                    ndp[p][n + b] += v
        dp = ndp
    return sum(sum(row) for row in dp)


def mul_z_sqrt2(x, y):
    """Exact multiplication in Z[sqrt(2)]: (a + b*sqrt(2)) * (c + d*sqrt(2))."""
    a, b = x
    c, d = y
    return (a * c + 2 * b * d, a * d + b * c)


def pow_z_sqrt2(base, exp):
    res = (1, 0)
    cur = base
    e = exp
    while e > 0:
        if e & 1:
            res = mul_z_sqrt2(res, cur)
        cur = mul_z_sqrt2(cur, cur)
        e >>= 1
    return res


def verify_suite5():
    """Verify HRY simplex cardinalities and exact Z[sqrt(2)] Pell certificates."""
    # 1. Cross-check exact DP against brute-force enumeration for d = 2, 4, 6 (r = d/2)
    for d in (2, 4, 6):
        r = d // 2
        A = gen_simplex(d, r)
        check(len(A) == binom(r + d, d), f"Suite 5 d={d}: |A| mismatch")
        # Brute-force A + A and A - A
        S_set = set()
        D_set = set()
        for x in A:
            for y in A:
                S_set.add(tuple(x[i] + y[i] for i in range(d)))
                D_set.add(tuple(x[i] - y[i] for i in range(d)))
        check(len(S_set) == binom(2 * d, d), f"Suite 5 d={d}: |A+A| != binom(2d, d)")
        dp_val = dp_simplex_diff(d, r)
        check(len(D_set) == dp_val, f"Suite 5 d={d}: brute |A-A| != DP")

    # 2. Exact DP for d = 2, 4, ..., 16 and verify diagonal composition lower bound
    #    sum_{j,k} d!/(j!k!(d-j-k)!) binom(r-1,j-1) binom(r-1,k-1) <= |A_{d,r} - A_{d,r}|
    for d in (2, 4, 6, 8, 10, 12, 14, 16):
        r = d // 2
        sum_sz = binom(2 * d, d)
        diff_sz = dp_simplex_diff(d, r)
        check(sum_sz < (1 << (2 * d)), f"Suite 5 d={d}: binom(2d,d) < 4^d")
        # Exact diagonal-term lower bound check
        diag_sum = 0
        for j in range(1, r + 1):
            for k in range(1, r + 1):
                if j + k <= d:
                    mult = binom(d, j) * binom(d - j, k)
                    diag_sum += mult * binom(r - 1, j - 1) * binom(r - 1, k - 1)
        check(diag_sum <= diff_sz, f"Suite 5 d={d}: composition lower bound exceeded |A-A|")
        if d == 12:
            check(sum_sz == 2704156 and diff_sz == 62165039, "Suite 5 d=12 exact counts")
            check(sum_sz ** 100 < diff_sz ** 83, "Suite 5 d=12: beta < 0.83 failed")
        if d == 16:
            check(sum_sz ** 100 < diff_sz ** 82, "Suite 5 d=16: beta < 0.82 failed")

    # 3. Exact Z[sqrt(2)] Pell certificate for beta_HRY = ln(2) / ln(1 + sqrt(2)):
    #    (1 + sqrt(2))^{2k} = (3 + 2*sqrt(2))^k = P_k + Q_k*sqrt(2) with P_k^2 - 2*Q_k^2 = 1.
    #    Hence 2*P_k - 1 < (3 + 2*sqrt(2))^k < 2*P_k!
    #    Certify 78643/100000 < beta_HRY < 78644/100000 via
    #    (3 + 2*sqrt(2))^{78643} < 2^{200000} < (3 + 2*sqrt(2))^{78644}.
    P_lo, Q_lo = pow_z_sqrt2((3, 2), 78643)
    P_hi, Q_hi = pow_z_sqrt2((3, 2), 78644)
    check(P_lo * P_lo - 2 * Q_lo * Q_lo == 1, "Suite 5: Pell norm at k=78643")
    check(P_hi * P_hi - 2 * Q_hi * Q_hi == 1, "Suite 5: Pell norm at k=78644")
    pow2 = 1 << 200000
    check(2 * P_lo <= pow2, "Suite 5: lower Pell bound for beta_HRY failed")
    check(pow2 <= 2 * P_hi - 1, "Suite 5: upper Pell bound for beta_HRY failed")
    # Deduce 82401/100000 < 1 / (2 - beta_HRY) < 82403/100000 in exact integers:
    # 2 - 78643/100000 = 121357/100000; 2 - 78644/100000 = 121356/100000
    check(82401 * 121357 < 100000 * 100000, "Suite 5: 0.82401 < 100000/121357")
    check(100000 * 100000 < 82403 * 121356, "Suite 5: 100000/121356 < 0.82403")

    print(
        "SUITE 5 (Theorem 3 HRY simplex exact counts d=2..16 & Z[sqrt(2)] Pell certificates): PASS"
    )


# ==============================================================================
# SUITE 6: Theorem 4 (Diameter Rigidity, Base-19 Literal C=1 & Singer Base-57)
# ==============================================================================
def verify_suite6():
    """Verify Theorem 4: diameter rigidity, base-19 literal C=1, and Singer PG(2,7)."""
    # 1. TRUE exhaustive Diameter Rigidity verification for m = 2, 3, 4, 5, 6:
    #    First prove by exhaustion over ALL nonempty U subset [1, m], V subset [-m, m] for m = 2, 3, 4
    #    that U + V subset [1, m] subset U - V forces min(V) = -r, max(V) = r, min(U) = r + 1, max(U) = m - r,
    #    U - V == [1, m], and diam(U) + diam(V) == m - 1; then check all valid endpoint slices for m = 5, 6!
    checked_rigid = 0
    for m in (2, 3, 4):
        target_interval = set(range(1, m + 1))
        # Note any (U, V) with U+V subset [1,m] and [1,m] subset U-V has:
        #   min(V)+max(V) <= (max(U)+max(V)) - (max(U)-min(V)) <= m - m = 0,
        #   min(V)+max(V) >= (min(U)+min(V)) - (min(U)-max(V)) >= 1 - 1 = 0 => min(V) = -max(V) in [-m, 0]
        #   and min(U) >= 1, max(U) <= m!
        # Enumerate ALL nonempty U subset [1, m] and ALL nonempty V subset [-(m-1)//2, (m-1)//2]
        r_lim = (m - 1) // 2
        v_dom = list(range(-r_lim, r_lim + 1))
        u_dom = list(range(1, m + 1))
        for umask in range(1, 1 << len(u_dom)):
            U = {u_dom[i] for i in range(len(u_dom)) if (umask >> i) & 1}
            for vmask in range(1, 1 << len(v_dom)):
                V = {v_dom[i] for i in range(len(v_dom)) if (vmask >> i) & 1}
                S = sumset(U, V)
                if not S.issubset(target_interval):
                    continue
                D = diffset(U, V)
                if not target_interval.issubset(D):
                    continue
                checked_rigid += 1
                check(D == target_interval, f"Suite 6 m={m}: U - V != [1, m]")
                check(
                    (max(U) - min(U)) + (max(V) - min(V)) == m - 1,
                    f"Suite 6 m={m}: diam(U) + diam(V) != m - 1",
                )
    for m in (5, 6, 7):
        target_interval = set(range(1, m + 1))
        for r in range(0, (m - 1) // 2 + 1):
            # min(V) = -r, max(V) = r, min(U) = r + 1, max(U) = m - r
            u_inner = list(range(r + 2, m - r))
            v_inner = list(range(-r + 1, r))
            for umask in range(1 << len(u_inner)):
                U = {r + 1, m - r} | {u_inner[i] for i in range(len(u_inner)) if (umask >> i) & 1}
                for vmask in range(1 << len(v_inner)):
                    V = {-r, r} | {v_inner[i] for i in range(len(v_inner)) if (vmask >> i) & 1}
                    S = sumset(U, V)
                    if not S.issubset(target_interval):
                        continue
                    D = diffset(U, V)
                    if not target_interval.issubset(D):
                        continue
                    checked_rigid += 1
                    check(D == target_interval, f"Suite 6 m={m}: U - V != [1, m]")
                    check(
                        (max(U) - min(U)) + (max(V) - min(V)) == m - 1,
                        f"Suite 6 m={m}: diam(U) + diam(V) != m - 1",
                    )
    check(checked_rigid > 0, "Suite 6: no rigid pairs found")

    # 2. Explicit literal C=1 base-19 construction: A = {0, 1, 2, 6, 9}
    A19 = {0, 1, 2, 6, 9}
    X19 = set(A19)
    Y19 = {a - 9 for a in A19}
    D19 = diffset(X19, Y19)
    S19 = sumset(A19, A19)
    check(D19 == set(range(19)), "Suite 6: X19 - Y19 != [0, 18]")
    check(len(S19) == 14 and min(S19) == 0 and max(S19) == 18, "Suite 6: A19 + A19 check")

    # Exhaustive check at k = 2 (m = 19^2 = 361): literal U_2 - V_2 = [1, 361], U_2 + V_2 subset [1, 361]
    shift2 = (19 * 19 - 1) // 4
    check(shift2 * 4 == 19 * 19 - 1, "Suite 6: 4 | (19^2 - 1)")
    U2 = {x0 + 19 * x1 + shift2 + 1 for x0 in X19 for x1 in X19}
    V2 = {y0 + 19 * y1 + shift2 for y0 in Y19 for y1 in Y19}
    D2 = diffset(U2, V2)
    S2 = sumset(U2, V2)
    check(D2 == set(range(1, 362)), "Suite 6: U2 - V2 != [1, 361]")
    check(S2.issubset(set(range(1, 362))), "Suite 6: U2 + V2 not subset [1, 361]")
    check(len(S2) == 196, "Suite 6: |U2 + V2| != 14^2 = 196")

    # Exact integer power certificates: ln(14)/ln(19) < 897/1000 < ln(10)/ln(13)
    check(14 ** 1000 < 19 ** 897, "Suite 6: 14^1000 < 19^897 failed")
    check(10 ** 1000 > 13 ** 897, "Suite 6: 10^1000 > 13^897 failed")
    # Also certify 0.9059 < 1/(2 - beta_19) < 0.9061 via 14^10000 < 19^8963 and 14^10000 > 19^8962
    check(14 ** 10000 < 19 ** 8963, "Suite 6: beta_19 < 0.8963")
    check(14 ** 10000 > 19 ** 8962, "Suite 6: beta_19 > 0.8962")
    check(9059 * 11038 < 10000 * 10000, "Suite 6: 0.9059 < 10000/11038")
    check(10000 * 10000 < 9061 * 11037, "Suite 6: 10000/11037 < 0.9061")

    # Verify [DKMMZ26] baseline X = {1,2,5,7}, Y = {-5,-4,-1,1}
    X13 = {1, 2, 5, 7}
    Y13 = {-5, -4, -1, 1}
    check(diffset(X13, Y13) == set(range(13)), "Suite 6: [DKMMZ26] X13 - Y13 != [0, 12]")
    check(len(sumset(X13, Y13)) == 10, "Suite 6: [DKMMZ26] |X13 + Y13| != 10")

    # 3. Deterministic Singer PG(2, 7) construction at B = 57
    A57 = {0, 1, 3, 13, 32, 36, 43, 52}
    check(len(A57) == 8, "Suite 6: |A57| == 8")
    D57_mod = {(a - b) % 57 for a in A57 for b in A57}
    check(len(D57_mod) == 57, "Suite 6: A57 - A57 mod 57 != Z_57")
    D57_Z = diffset(A57, A57)
    check(0 in D57_Z and 1 in D57_Z, "Suite 6: {0, 1} in A57 - A57")
    S57 = sumset(A57, A57)
    check(len(S57) == 36, "Suite 6: |A57 + A57| != 36")

    # Verify k = 2 signed-digit coverage for B = 57
    verify_signed_digit(57, A57, A57, 2)

    # Exact integer power certificates: ln(36)/ln(57) < 8864/10000 < 887/1000, and 1/(2-beta_57) < 0.8980 < 0.90
    check(36 ** 1000 < 57 ** 887, "Suite 6: 36^1000 < 57^887 failed")
    check(36 ** 10000 < 57 ** 8864, "Suite 6: beta_57 < 0.8864")
    check(36 ** 10000 > 57 ** 8863, "Suite 6: beta_57 > 0.8863")
    check(10000 * 10000 < 8980 * 11136, "Suite 6: 10000/11136 < 0.8980")

    print(
        f"SUITE 6 (Theorem 4 diameter rigidity, base-19 literal C=1 & Singer PG(2,7) base-57): PASS "
        f"({checked_rigid} rigidity checks + k=2 exact witnesses)"
    )


def main():
    verify_suite1()
    verify_suite2()
    verify_suite3()
    verify_suite4()
    verify_suite5()
    verify_suite6()
    print("ALL 6 VERIFICATION SUITES PASSED.")


if __name__ == "__main__":
    main()
