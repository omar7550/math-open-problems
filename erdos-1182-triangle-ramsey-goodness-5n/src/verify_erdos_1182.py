#!/usr/bin/env python3
"""Exact zero-float verifier for the upper bound F(n) <= 5n - 1 (Erdos Problem #1182).

Uses only Python standard-library exact integer arithmetic (zero floats, zero true
division '/', zero assertions) to certify:
  1. Balanced C_5 blow-up structure, triangle-freeness, and W_j = V_{2j mod 5}
     complement-adjacency relabeling, plus the coarse threshold arithmetic at
     n = 19660 vs. 19661 and exhaustive capacity verification for 1 <= n <= 25000
     (universal n >= 19661 capacity bound is proved analytically in PAPER.md, Section 2).
  2. Exact combinatorial identities: 6-partition canonical-swap count, Euler Beta
     integral identity, binomial collapse of the swap generating polynomial, and
     elementary factorial integral bounds.
  3. Soundness invariants of scaled-integer interval arithmetic (S = 10^12) for ln
     and exp.
  4. Explicit lower-bound witness showing the unconstrained d = 10 first-moment
     exponent is strictly positive (> +0.0029), demonstrating why canonical
     tie-breaking is necessary.
  5. Global branch-and-bound certification over the enlarged fundamental domain
     Delta^+ = {a in [0, 2/5 + 1/32768]^5 : sum a_i = 1, a_0 >= a_j, a_1 >= a_4}
     that sup_{t in [0, 1]} sup_{(e, s)} Psi_t(a; e, s) <= -1/200 = -0.005 for d = 10.
"""

import sys

SCALE = 10**12
DEN = 5 * (1 << 16)          # 327680; 2/5 = 131072 / 327680
CAP = 2 * (1 << 16) + 10     # 2/5 + 1/32768 = 131082 / 327680 (covers all n >= 19661)
TARGET_UB = -5 * (10**9)     # -0.005 * SCALE = (-1/200) * SCALE
T_DEN = 1024                 # dyadic grid denominator for t in [0, 1]
DEGREE = 10


def fail(msg):
    sys.stderr.write("VERIFICATION FAILED: " + msg + "\n")
    sys.exit(1)


def floor_div(a, b):
    if b <= 0:
        fail("floor_div requires positive denominator")
    return a // b


def ceil_div(a, b):
    if b <= 0:
        fail("ceil_div requires positive denominator")
    return -((-a) // b)


def int_gcd(a, b):
    a = abs(a)
    b = abs(b)
    while b:
        a, b = b, a % b
    return a


def int_lcm(a, b):
    return (a // int_gcd(a, b)) * b


def int_comb(n, k):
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


def int_fact(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def format_scaled_upper(val, scale=SCALE, digits=8):
    """Format an exact ceiling decimal string for val / scale with `digits` places."""
    ten_d = 10**digits
    scaled_up = ceil_div(val * ten_d, scale)
    sign = "-" if scaled_up < 0 else ""
    mag = -scaled_up if scaled_up < 0 else scaled_up
    whole = mag // ten_d
    frac = mag % ten_d
    return f"{sign}{whole}.{frac:0{digits}d}"


def format_scaled_lower(val, scale=SCALE, digits=8):
    """Format an exact floor decimal string for val / scale with `digits` places."""
    ten_d = 10**digits
    scaled_dn = floor_div(val * ten_d, scale)
    sign = "-" if scaled_dn < 0 else ""
    mag = -scaled_dn if scaled_dn < 0 else scaled_dn
    whole = mag // ten_d
    frac = mag % ten_d
    return f"{sign}{whole}.{frac:0{digits}d}"


def ln_1p_series_bounds(t_num, t_den, terms=9):
    """Exact bounds [lo, hi] for SCALE * ln((t_den + t_num) / (t_den - t_num)),
    requiring t_den > 0 and |t_num| <= t_den // 5.
    """
    if t_den <= 0 or 5 * abs(t_num) > t_den:
        fail("ln_1p_series_bounds argument out of range")
    lo = 0
    hi = 0
    p_num = t_num
    p_den = t_den
    t2_num = t_num * t_num
    t2_den = t_den * t_den
    for k in range(terms):
        odd = 2 * k + 1
        num = 2 * SCALE * p_num
        den = odd * p_den
        lo += floor_div(num, den)
        hi += ceil_div(num, den)
        p_num *= t2_num
        p_den *= t2_den
    # Exact geometric tail bound: |R| <= 2 * |t|^(2*terms+1) / ((2*terms+1)*(1 - t^2))
    tail_hi = ceil_div(
        2 * SCALE * abs(p_num) * t2_den,
        (2 * terms + 1) * p_den * (t2_den - t2_num),
    )
    if t_num > 0:
        hi += tail_hi
    elif t_num < 0:
        lo -= tail_hi
    return lo, hi


# Exact certified bounds for SCALE * ln(2) via 2 = (3/2) * (4/3), t = 1/5 and 1/7.
_L1_LO, _L1_HI = ln_1p_series_bounds(1, 5, terms=14)
_L2_LO, _L2_HI = ln_1p_series_bounds(1, 7, terms=14)
LN2_LO = _L1_LO + _L2_LO
LN2_HI = _L1_HI + _L2_HI


def ln_ratio_bounds(p, q):
    """Exact bounds [lo, hi] for SCALE * ln(p / q) for positive integers p, q."""
    if p <= 0 or q <= 0:
        fail("ln_ratio_bounds requires positive integers")
    if p == q:
        return 0, 0
    k = p.bit_length() - q.bit_length()
    if k >= 0:
        pp = p
        qq = q << k
    else:
        pp = p << (-k)
        qq = q
    while 3 * pp < 2 * qq:
        pp <<= 1
        k -= 1
    while 3 * pp > 4 * qq:
        qq <<= 1
        k += 1
    # Now pp / qq in [2/3, 4/3], so (pp - qq)/(pp + qq) in [-1/5, 1/7]
    r_lo, r_hi = ln_1p_series_bounds(pp - qq, pp + qq, terms=9)
    if k >= 0:
        return k * LN2_LO + r_lo, k * LN2_HI + r_hi
    return k * LN2_HI + r_lo, k * LN2_LO + r_hi


def exp_nonneg_bounds(c_lo, c_hi):
    """Exact bounds [lo, hi] for SCALE * exp(c / SCALE) for 0 <= c_lo <= c_hi."""
    if c_lo < 0 or c_hi < c_lo:
        fail("exp_nonneg_bounds requires 0 <= c_lo <= c_hi")
    m = 0
    while c_hi > (SCALE >> 1):
        c_lo = floor_div(c_lo, 2)
        c_hi = ceil_div(c_hi, 2)
        m += 1
    # Taylor sum_{k=0}^{14} x^k / k! with exact remainder <= 2 * x^15 / 15! on [0, 1/2]
    lo = SCALE
    hi = SCALE
    t_lo = SCALE
    t_hi = SCALE
    fact = 1
    for k in range(1, 15):
        fact *= k
        t_lo = floor_div(t_lo * c_lo, SCALE)
        t_hi = ceil_div(t_hi * c_hi, SCALE)
        lo += floor_div(t_lo, fact)
        hi += ceil_div(t_hi, fact)
    fact *= 15
    t_hi = ceil_div(t_hi * c_hi, SCALE)
    hi += ceil_div(2 * t_hi, fact)
    for _ in range(m):
        lo = floor_div(lo * lo, SCALE)
        hi = ceil_div(hi * hi, SCALE)
    return lo, hi


def check_c5_blowup_and_capacity():
    """Check 1: C_5 triangle-freeness, W_j relabeling, n=19661 threshold, and 1..25000 cap."""
    c5_edges = set()
    for i in range(5):
        a, b = i, (i + 1) % 5
        c5_edges.add((min(a, b), max(a, b)))
    for i in range(5):
        for j in range(i + 1, 5):
            for k in range(j + 1, 5):
                if (i, j) in c5_edges and (j, k) in c5_edges and (i, k) in c5_edges:
                    fail("C_5 is not triangle-free")

    # Relabeling W_j = V_{2j mod 5}
    perm = [(2 * j) % 5 for j in range(5)]
    if sorted(perm) != [0, 1, 2, 3, 4]:
        fail("W_j = V_{2j mod 5} is not a permutation")
    for j in range(5):
        # Adjacent in W-order (j, j+1) must be NON-edge of C_5 (hence edge of complement)
        u, v = perm[j], perm[(j + 1) % 5]
        if (min(u, v), max(u, v)) in c5_edges:
            fail("Adjacent W-parts mapped to an edge of C_5")
        # Distance-2 in W-order (j, j+2) must be an edge of C_5 (hence forbidden in complement)
        u2, v2 = perm[j], perm[(j + 2) % 5]
        if (min(u2, v2), max(u2, v2)) not in c5_edges:
            fail("Non-adjacent W-parts did not map to an edge of C_5")

    # Capacity check: ceil((2n - 1) / 5) <= (2/5 + 1/32768) * n = (CAP / DEN) * n for n >= 19661
    # Check exact residue classes mod 5 algebraically:
    # ceil((2n-1)/5) = (2n + r_n) // 5 where max r_n is 3 (at 2n-1 = 5q+1, i.e., n = 5m+1).
    # (2n + 3)/5 <= (2/5 + 1/32768) n <=> 3/5 <= n/32768 <=> 5n >= 98304 <=> n >= 19661.
    if 5 * 19660 >= 3 * 32768 or 5 * 19661 < 3 * 32768:
        fail("n0 = 19661 threshold arithmetic mismatch")
    for n in range(1, 25001):
        base = (2 * n - 1) // 5
        rem = (2 * n - 1) % 5
        sizes = [base + (1 if j < rem else 0) for j in range(5)]
        if sum(sizes) != 2 * n - 1:
            fail(f"Balanced blow-up sum mismatch at n={n}")
        max_k = max(sizes)
        if max_k > (2 * n + 3) // 5:
            fail(f"max_k > (2n+3)//5 at n={n}")
        if n >= 19661 and max_k * DEN > CAP * n:
            fail(f"Enlarged cap violated at n={n}")
    print("CHECK 1 PASS: C_5 triangle-free, W_j = V_{2j mod 5}, threshold n=19661, and n=1..25000 capacity verified.")


def check_combinatorial_identities():
    """Check 2: 6-partition count, Euler Beta integral, binomial collapse, factorial bounds."""
    # 2a. Direct brute-force check of 6-partition canonical swap count on small tuples
    def brute_canonical_count(sizes, m0, m1):
        n = sum(sizes)
        n0, n1, n2, n3, n4 = sizes
        # Count partitions (A0..A4) and subsets S0 <= A0 (|S0|=m0), S1 <= A1 (|S1|=m1)
        # with max(S0) < min(S1)
        elems = list(range(n))
        total = 0

        def choose_subsets(pool, k):
            if k == 0:
                yield ()
                return
            if k > len(pool):
                return
            for idx in range(len(pool) - k + 1):
                first = pool[idx]
                for rest in choose_subsets(pool[idx + 1:], k - 1):
                    yield (first,) + rest

        # Choose A0, then A1, then A2, then A3 (A4 fixed); count valid (S0, S1)
        for a0 in choose_subsets(elems, n0):
            rem1 = [x for x in elems if x not in a0]
            for a1 in choose_subsets(rem1, n1):
                # Count pairs (S0, S1) with max(S0) < min(S1)
                pair_cnt = 0
                for s0 in choose_subsets(a0, m0):
                    max_s0 = s0[-1] if m0 > 0 else -1
                    eligible_a1 = [x for x in a1 if x > max_s0]
                    pair_cnt += int_comb(len(eligible_a1), m1)
                if pair_cnt > 0:
                    # Remaining ways to partition n - n0 - n1 into (n2, n3, n4)
                    rest_ways = (
                        int_fact(n2 + n3 + n4)
                        // (int_fact(n2) * int_fact(n3) * int_fact(n4))
                    )
                    total += pair_cnt * rest_ways
        return total

    cases_6part = [
        ((2, 2, 1, 0, 0), 1, 1),
        ((3, 2, 1, 0, 0), 2, 1),
        ((2, 3, 1, 1, 0), 1, 2),
        ((3, 3, 1, 0, 0), 2, 2),
        ((3, 2, 1, 0, 0), 0, 2),
        ((3, 2, 1, 0, 0), 3, 0),
    ]
    for sizes, m0, m1 in cases_6part:
        n = sum(sizes)
        n0, n1, n2, n3, n4 = sizes
        lhs = brute_canonical_count(sizes, m0, m1) * int_comb(m0 + m1, m0)
        multinom = int_fact(n) // (
            int_fact(n0) * int_fact(n1) * int_fact(n2) * int_fact(n3) * int_fact(n4)
        )
        rhs = multinom * int_comb(n0, m0) * int_comb(n1, m1)
        if lhs != rhs:
            fail(f"6-partition identity mismatch on {sizes}, m0={m0}, m1={m1}: {lhs} != {rhs}")

    # 2b. Exact Euler Beta integral identity for 0 <= m0, m1 <= 12
    for m0 in range(13):
        for m1 in range(13):
            # Compute sum_{j=0}^{m1} (-1)^j * C(m1, j) / (m0 + j + 1) over common denom L
            L = 1
            for j in range(m1 + 1):
                L = int_lcm(L, m0 + j + 1)
            num = 0
            for j in range(m1 + 1):
                term = int_comb(m1, j) * (L // (m0 + j + 1))
                if j % 2 == 1:
                    num -= term
                else:
                    num += term
            # Must equal 1 / ((m0 + m1 + 1) * C(m0 + m1, m0))
            expected_den = (m0 + m1 + 1) * int_comb(m0 + m1, m0)
            if num * expected_den != L:
                fail(f"Beta integral identity failed at m0={m0}, m1={m1}")

    # 2c. Exact multivariate polynomial binomial collapse for d in {3, 4}, n0 in {1, 2, 3}
    def poly_mul(p1, p2):
        out = {}
        for k1, v1 in p1.items():
            for k2, v2 in p2.items():
                k = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2], k1[3] + k2[3])
                nv = out.get(k, 0) + v1 * v2
                if nv == 0:
                    if k in out:
                        del out[k]
                else:
                    out[k] = nv
        return out

    def poly_add(p1, p2, scale2=1):
        out = dict(p1)
        for k, v in p2.items():
            nv = out.get(k, 0) + scale2 * v
            if nv == 0:
                if k in out:
                    del out[k]
            else:
                out[k] = nv
        return out

    def poly_pow(p, e):
        res = {(0, 0, 0, 0): 1}
        base = p
        while e > 0:
            if e & 1:
                res = poly_mul(res, base)
            base = poly_mul(base, base)
            e >>= 1
        return res

    # Variables: (u, v, w, t)
    u_p = {(1, 0, 0, 0): 1}
    v_p = {(0, 1, 0, 0): 1}
    w_p = {(0, 0, 1, 0): 1}
    t_p = {(0, 0, 0, 1): 1}
    uvw = poly_add(poly_add(u_p, v_p), w_p)
    vw = poly_add(v_p, w_p)
    for d_test in (3, 4):
        uvw_d = poly_pow(uvw, d_test)
        vw_d = poly_pow(vw, d_test)
        diff_d = poly_add(uvw_d, vw_d, -1)
        # Q0 = (u+v+w)^d - (1-t)(v+w)^d = t*(v+w)^d + ((u+v+w)^d - (v+w)^d)
        q0_poly = poly_add(poly_mul(t_p, vw_d), diff_d)
        for n0_test in (1, 2, 3):
            lhs = {}
            for m0 in range(n0_test + 1):
                c = int_comb(n0_test, m0)
                term = poly_mul(
                    poly_pow(poly_mul(t_p, vw_d), m0),
                    poly_pow(diff_d, n0_test - m0),
                )
                lhs = poly_add(lhs, term, c)
            rhs = poly_pow(q0_poly, n0_test)
            if lhs != rhs:
                fail(f"Binomial collapse failed for d={d_test}, n0={n0_test}")

    # 2d. Elementary factorial integral bounds for m = 1..200 (certified interval bounds;
    # upper bound attains equality at m = 1):
    # m ln m - m <= ln(m!) <= m ln m - m + 1 + ln m
    log_fact_lo = 0
    log_fact_hi = 0
    for m in range(1, 201):
        lm_lo, lm_hi = ln_ratio_bounds(m, 1)
        log_fact_lo += lm_lo
        log_fact_hi += lm_hi
        # Lower bound: m * ln(m) - m <= ln(m!) (upper endpoint of LHS <= lower endpoint of RHS)
        lb_hi = m * lm_hi - m * SCALE
        if lb_hi > log_fact_lo:
            fail(f"Factorial lower bound failed at m={m}: {lb_hi} > {log_fact_lo}")
        # Upper bound: ln(m!) <= (m + 1) * ln(m) - (m - 1) (upper endpoint of LHS <= lower endpoint of RHS)
        ub_lo = (m + 1) * lm_lo - (m - 1) * SCALE
        if log_fact_hi > ub_lo:
            fail(f"Factorial upper bound failed at m={m}: {log_fact_hi} > {ub_lo}")

    print(
        "CHECK 2 PASS: 6-partition count (6 brute-force cases), Euler Beta integral "
        "(169 pairs), binomial collapse (6 cases), and factorial bounds (m=1..200) verified."
    )


def check_interval_primitives():
    """Check 3: Soundness self-checks on scaled-integer ln and exp primitives."""
    if LN2_LO >= LN2_HI or LN2_HI - LN2_LO > 40:
        fail("LN2 interval width out of range")
    # ln(1) = 0
    if ln_ratio_bounds(1, 1) != (0, 0):
        fail("ln(1) != (0, 0)")
    # ln(a/b) + ln(b/a) brackets 0
    for a, b in ((1, 5), (2, 5), (131082, 327680), (17, 100003), (999999, 7)):
        lo1, hi1 = ln_ratio_bounds(a, b)
        lo2, hi2 = ln_ratio_bounds(b, a)
        if lo1 > hi1 or lo2 > hi2 or lo1 + lo2 > 0 or hi1 + hi2 < 0:
            fail(f"ln inversion failed for {a}/{b}")
    # ln(a*b / (c*d)) overlaps ln(a/c) + ln(b/d)
    for a, b, c, d in ((3, 7, 5, 11), (131072, 999, 327680, 1000)):
        lo_p, hi_p = ln_ratio_bounds(a * b, c * d)
        lo_a, hi_a = ln_ratio_bounds(a, c)
        lo_b, hi_b = ln_ratio_bounds(b, d)
        if hi_p < lo_a + lo_b or lo_p > hi_a + hi_b:
            fail("ln product law failed")
    # exp(ln(p/q)) brackets p/q for p >= q > 0
    for p, q in ((1, 1), (3, 2), (2, 1), (5, 2), (4, 1), (10, 1)):
        l_lo, l_hi = ln_ratio_bounds(p, q)
        if l_lo < 0:
            l_lo = 0
        e_lo, e_hi = exp_nonneg_bounds(l_lo, l_hi)
        # Check e_lo / SCALE <= p / q <= e_hi / SCALE
        if e_lo * q > p * SCALE or e_hi * q < p * SCALE:
            fail(f"exp(ln({p}/{q})) did not bracket {p}/{q}")
    print(f"CHECK 3 PASS: Interval primitives verified (LN2 width = {LN2_HI - LN2_LO} / 10^12).")


def check_unconstrained_d10_positive():
    """Check 4: Certify strictly positive unconstrained exponent at d = 10."""
    # Exact rational point a = (4000, 4000, 1900, 0, 100) / 10000
    # Feasible exact flows (e0..e4, s0..s4) / 10000 with e_{i-1} + s_i + e_i = a_i:
    # e4 = 96, e0 = 1682, e1 = 1044, e2 = 0, e3 = 0
    # s0 = 4000 - 96 - 1682 = 2222
    # s1 = 4000 - 1682 - 1044 = 1274
    # s2 = 1900 - 1044 - 0 = 856
    # s3 = 0
    # s4 = 100 - 0 - 96 = 4
    Q = 10000
    a = [4000, 4000, 1900, 0, 100]
    e = [1682, 1044, 0, 0, 96]
    s = [2222, 1274, 856, 0, 4]
    if sum(a) != Q:
        fail("Witness a does not sum to 1")
    for i in range(5):
        if a[i] * 5 > 2 * Q:
            fail("Witness a exceeds 2/5")
        if e[(i - 1) % 5] + s[i] + e[i] != a[i]:
            fail("Witness flow conservation failed")
    # Lower bound on Psi_un,10(a; e, s) = 9 sum a_i ln a_i - 10 sum e_i ln e_i - 5 sum s_i ln s_i
    val_lo = 0
    for i in range(5):
        if a[i] > 0:
            l_lo, _ = ln_ratio_bounds(a[i], Q)
            val_lo += floor_div(9 * a[i] * l_lo, Q)
        if e[i] > 0:
            _, l_hi = ln_ratio_bounds(e[i], Q)
            val_lo -= ceil_div(10 * e[i] * l_hi, Q)
        if s[i] > 0:
            _, l_hi = ln_ratio_bounds(s[i], Q)
            val_lo -= ceil_div(5 * s[i] * l_hi, Q)
    if val_lo <= 29 * (10**8):  # must exceed +0.0029
        fail(f"Unconstrained d=10 witness not > +0.0029: {val_lo}")
    print(
        f"CHECK 4 PASS: Unconstrained d=10 witness at a=(2/5, 2/5, 19/100, 0, 1/100) "
        f"certified >= +{format_scaled_lower(val_lo)} > 0."
    )


# Cache ln_ratio_bounds(ai, DEN) for speed (pure deterministic memoization)
_LNA_HI_CACHE = {}


def get_lna_hi(ai):
    res = _LNA_HI_CACHE.get(ai)
    if res is None:
        _, res = ln_ratio_bounds(ai, DEN)
        _LNA_HI_CACHE[ai] = res
    return res


def box_vertices(L, U):
    """Return all extreme points of prod [L_i, U_i] cap {sum v_i = DEN}."""
    verts = []
    seen = set()
    for free in range(5):
        for mask in range(16):
            v = [0, 0, 0, 0, 0]
            s = 0
            bit = 0
            for j in range(5):
                if j == free:
                    continue
                val = U[j] if (mask & (1 << bit)) else L[j]
                v[j] = val
                s += val
                bit += 1
            rem = DEN - s
            if L[free] <= rem <= U[free]:
                v[free] = rem
                t = (v[0], v[1], v[2], v[3], v[4])
                if t not in seen:
                    seen.add(t)
                    verts.append(t)
    return verts


def eval_box_t_upper(verts, center, tL, tU):
    """Exact scaled-integer upper bound on sup_{a in box cap simplex} sup_{t in [tL, tU]/T_DEN}
    sup_{(e, s)} Psi_t(a; e, s).
    Note: 0 <= tL < tU <= T_DEN guarantees gamma0 = (T_DEN - tU) / T_DEN in [0, 1)
    and gamma1 = tL / T_DEN in [0, 1).
    """
    d = DEGREE
    if not (0 <= tL < tU <= T_DEN):
        fail("Invalid t-interval: require 0 <= tL < tU <= T_DEN")
    g0_num = T_DEN - tU
    g1_num = tL

    # Pure integer witness finder (x, p0*, p1*). Soundness does NOT depend on witness
    # optimality: ANY positive integers x and rationals p0*, p1* in (0, 1) give a valid bound.
    W = 10**9
    Q = 10000
    Qd = Q**d
    x = [max((ai * W) // DEN, 1000) for ai in center]
    c_e = [0, 0, 0, 0, 0]
    p0_num = Q // 10
    p1_num = Q // 4
    n_outer = 1 if (g0_num == 0 and g1_num == 0) else 3
    for _ in range(n_outer):
        exp_c = []
        for j in range(5):
            if c_e[j] == 0:
                exp_c.append(W)
            else:
                cs = c_e[j] * (SCALE // W)
                _, eh = exp_nonneg_bounds(cs, cs)
                exp_c.append(max(eh // (SCALE // W), W))
        for _ in range(20):
            nx = [0, 0, 0, 0, 0]
            for i in range(5):
                im = (i - 1) % 5
                ip = (i + 1) % 5
                denom = x[i] + (exp_c[im] * x[im]) // W + (exp_c[i] * x[ip]) // W
                if denom <= 0:
                    denom = 1
                num = (center[i] * W) // DEN
                nx[i] = max((num * W) // denom, 1) if num > 0 else 1
            tot = nx[0] + nx[1] + nx[2] + nx[3] + nx[4]
            x = [max((v * W) // tot, 1) for v in nx]
        if g0_num == 0 and g1_num == 0:
            break
        Z = 0
        e_num = [0, 0, 0, 0, 0]
        for j in range(5):
            jp = (j + 1) % 5
            s_term = (x[j] * x[j]) // W
            e_term = (((exp_c[j] * x[j]) // W) * x[jp]) // W
            e_num[j] = e_term
            Z += s_term + 2 * e_term
        if Z <= 0:
            Z = 1
        c_e = [0, 0, 0, 0, 0]
        if g0_num > 0 and center[0] > 0:
            p0_num = (e_num[4] * DEN * Q) // (Z * center[0])
            if p0_num < 1:
                p0_num = 1
            if p0_num > Q - 1:
                p0_num = Q - 1
            q0 = Q - p0_num
            q0d1 = q0 ** (d - 1)
            c_e[4] = (g0_num * q0d1 * Q * W) // (T_DEN * Qd - g0_num * q0d1 * q0)
        if g1_num > 0 and center[1] > 0:
            p1_num = (e_num[1] * DEN * Q) // (Z * center[1])
            if p1_num < 1:
                p1_num = 1
            if p1_num > Q - 1:
                p1_num = Q - 1
            q1 = Q - p1_num
            q1d1 = q1 ** (d - 1)
            c_e[1] = (g1_num * q1d1 * Q * W) // (T_DEN * Qd - g1_num * q1d1 * q1)

    if g0_num > 0 or g1_num > 0:
        exp_c = []
        for j in range(5):
            if c_e[j] == 0:
                exp_c.append(W)
            else:
                cs = c_e[j] * (SCALE // W)
                _, eh = exp_nonneg_bounds(cs, cs)
                exp_c.append(max(eh // (SCALE // W), W))
        for _ in range(20):
            nx = [0, 0, 0, 0, 0]
            for i in range(5):
                im = (i - 1) % 5
                ip = (i + 1) % 5
                denom = x[i] + (exp_c[im] * x[im]) // W + (exp_c[i] * x[ip]) // W
                if denom <= 0:
                    denom = 1
                num = (center[i] * W) // DEN
                nx[i] = max((num * W) // denom, 1) if num > 0 else 1
            tot = nx[0] + nx[1] + nx[2] + nx[3] + nx[4]
            x = [max((v * W) // tot, 1) for v in nx]

    # Exact certified evaluation of U_{x, p*; gamma0, gamma1}(v) over all extreme points v
    alpha_hi = [0, 0, 0, 0, 0]
    c_lo = [0, 0, 0, 0, 0]
    c_hi = [0, 0, 0, 0, 0]
    if g0_num > 0:
        q0 = Q - p0_num
        q0d1 = q0 ** (d - 1)
        q0d = q0d1 * q0
        den0 = T_DEN * Qd - g0_num * q0d
        if den0 <= 0:
            fail("Non-positive denominator den0")
        _, g_hi = ln_ratio_bounds(den0, T_DEN * Qd)
        pg_lo = floor_div(SCALE * d * g0_num * p0_num * q0d1, den0)
        alpha_hi[0] = g_hi - pg_lo
        c_lo[4] = floor_div(SCALE * g0_num * q0d1 * Q, den0)
        c_hi[4] = ceil_div(SCALE * g0_num * q0d1 * Q, den0)
    if g1_num > 0:
        q1 = Q - p1_num
        q1d1 = q1 ** (d - 1)
        q1d = q1d1 * q1
        den1 = T_DEN * Qd - g1_num * q1d
        if den1 <= 0:
            fail("Non-positive denominator den1")
        _, g_hi = ln_ratio_bounds(den1, T_DEN * Qd)
        pg_lo = floor_div(SCALE * d * g1_num * p1_num * q1d1, den1)
        alpha_hi[1] = g_hi - pg_lo
        c_lo[1] = floor_div(SCALE * g1_num * q1d1 * Q, den1)
        c_hi[1] = ceil_div(SCALE * g1_num * q1d1 * Q, den1)

    Z_hi = 0
    for i in range(5):
        if x[i] <= 0:
            fail("Non-positive dual witness coordinate x[i]")
        ip = (i + 1) % 5
        if c_hi[i] == 0:
            exp_hi = SCALE
        else:
            _, exp_hi = exp_nonneg_bounds(c_lo[i], c_hi[i])
        Z_hi += SCALE * x[i] * x[i] + 2 * exp_hi * x[i] * x[ip]
    _, lnZ_hi = ln_ratio_bounds(Z_hi, SCALE)
    const_hi = ceil_div(d * lnZ_hi, 2)
    lnx_lo = [ln_ratio_bounds(xi, 1)[0] for xi in x]
    coeff = [alpha_hi[i] - d * lnx_lo[i] for i in range(5)]

    if not verts:
        fail("eval_box_t_upper requires nonempty vertex list")
    worst = None
    for v in verts:
        val_hi = const_hi
        for i in range(5):
            ai = v[i]
            if ai == 0:
                continue
            lna_hi = get_lna_hi(ai)
            t1 = ceil_div((d - 1) * ai * lna_hi, DEN)
            t2 = ceil_div(ai * coeff[i], DEN)
            val_hi += t1 + t2
        if worst is None or val_hi > worst:
            worst = val_hi
    return worst


def certify_box(L, U):
    """Attempt to certify box (L, U) <= TARGET_UB across all t in [0, 1].
    Returns (ub_or_None, used_swap, t_intervals_count).
    """
    verts = box_vertices(L, U)
    if not verts:
        return None, 0, 0
    nv = len(verts)
    center = [sum(v[i] for v in verts) // nv for i in range(5)]

    # Step A: try unconstrained (gamma0 = gamma1 = 0) first
    ub0 = eval_box_t_upper(verts, center, 0, T_DEN)
    if ub0 <= TARGET_UB:
        return ub0, 0, 1
    # If wide box is far above 0 (+0.025), split a-box instead of bisecting t
    if ub0 >= 25 * (10**9):
        return ub0, 0, 0

    # Step B: adaptive exact partition of [0, T_DEN] using canonical swap Beta integral
    t_stack = [(0, T_DEN)]
    worst_t = -(10**30)
    t_evals = 0
    t_leaves = 0
    t_covered = 0
    while t_stack:
        tL, tU = t_stack.pop()
        ub = eval_box_t_upper(verts, center, tL, tU)
        t_evals += 1
        if ub <= TARGET_UB:
            t_leaves += 1
            t_covered += tU - tL
            if ub > worst_t:
                worst_t = ub
        else:
            if tU - tL <= 1 or t_evals > 24:
                return ub, 1, 0
            mid = (tL + tU) // 2
            t_stack.append((tL, mid))
            t_stack.append((mid, tU))
    if t_covered != T_DEN:
        fail("t-interval partition coverage mismatch")
    return worst_t, 1, t_leaves


def certify_global_d10():
    """Check 5: Global branch-and-bound certification over Delta^+ for d = 10."""
    init_L = [DEN // 5, 0, 0, 0, 0]
    init_U = [CAP, CAP, CAP, CAP, CAP]
    stack = [(init_L, init_U)]
    certified = 0
    swap_boxes = 0
    total_t_evals = 0
    pruned = 0
    worst_cert = -(10**30)
    max_boxes = 25000

    while stack:
        L, U = stack.pop()
        L = [L[0], L[1], L[2], L[3], L[4]]
        U = [U[0], U[1], U[2], U[3], U[4]]
        changed = True
        empty = False
        while changed:
            changed = False
            # Symmetry tightening: a_j <= a_0 (j=1..4) and a_4 <= a_1
            for j in range(1, 5):
                if U[j] > U[0]:
                    U[j] = U[0]
                    changed = True
                if L[0] < L[j]:
                    L[0] = L[j]
                    changed = True
            if U[4] > U[1]:
                U[4] = U[1]
                changed = True
            if L[1] < L[4]:
                L[1] = L[4]
                changed = True
            # Simplex sum tightening: sum a_i = DEN
            sumL = L[0] + L[1] + L[2] + L[3] + L[4]
            sumU = U[0] + U[1] + U[2] + U[3] + U[4]
            if sumL > DEN or sumU < DEN:
                empty = True
                break
            for i in range(5):
                nU = DEN - (sumL - L[i])
                nL = DEN - (sumU - U[i])
                if nU < U[i]:
                    U[i] = nU
                    changed = True
                if nL > L[i]:
                    L[i] = nL
                    changed = True
                if L[i] > U[i]:
                    empty = True
                    break
            if empty:
                break
        if empty:
            pruned += 1
            continue

        ub, used_swap, t_cnt = certify_box(L, U)
        if ub is None:
            pruned += 1
            continue
        if ub <= TARGET_UB:
            certified += 1
            swap_boxes += used_swap
            total_t_evals += t_cnt
            if ub > worst_cert:
                worst_cert = ub
        else:
            widths = [U[i] - L[i] for i in range(5)]
            dim = 0
            best_w = widths[0]
            for i in range(1, 5):
                if widths[i] > best_w:
                    best_w = widths[i]
                    dim = i
            if best_w <= 1 or certified + len(stack) > max_boxes:
                fail(
                    f"Uncertified box L={L} U={U} ub={format_scaled_upper(ub)}"
                )
            mid = (L[dim] + U[dim]) // 2
            L1 = [L[0], L[1], L[2], L[3], L[4]]
            U1 = [U[0], U[1], U[2], U[3], U[4]]
            U1[dim] = mid
            L2 = [L[0], L[1], L[2], L[3], L[4]]
            U2 = [U[0], U[1], U[2], U[3], U[4]]
            L2[dim] = mid
            stack.append((L1, U1))
            stack.append((L2, U2))

    if worst_cert > TARGET_UB:
        fail("Global worst upper bound exceeded TARGET_UB")
    print(
        f"CHECK 5 PASS: Global d=10 certification complete over Delta^+ "
        f"(cap = {CAP}/{DEN} = 2/5 + 1/32768, covering all n >= 19661)."
    )
    print(
        f"  certified_boxes={certified} (unconstrained={certified - swap_boxes}, "
        f"canonical_swap={swap_boxes}), pruned_empty={pruned}, uncertified=0"
    )
    print(
        f"  total_certified_t_subintervals={total_t_evals}, "
        f"worst_upper_bound={format_scaled_upper(worst_cert)} <= -0.00500000"
    )


def main():
    check_c5_blowup_and_capacity()
    check_combinatorial_identities()
    check_interval_primitives()
    check_unconstrained_d10_positive()
    certify_global_d10()
    print(
        "ALL CHECKS PASSED: Global d=10 exponent <= -1/200 on Delta^+ and all finite checks certified."
    )


if __name__ == "__main__":
    main()
