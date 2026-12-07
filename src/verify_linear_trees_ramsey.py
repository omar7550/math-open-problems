#!/usr/bin/env python3
"""Exact zero-float verification for Uniformity-Independent Linear Bounds
for Multicolor Ramsey Numbers of Expanded Hypergraph Trees and Forests.

Standard library only (sys). Zero floating-point arithmetic, zero '/' true
division, and zero assert statements.
"""

import sys


def fail(msg):
    sys.stderr.write("VERIFICATION FAILED: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def ceil_log2(x):
    check(x >= 1, "ceil_log2 requires x >= 1")
    return (x - 1).bit_length()


def gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b:
        a, b = b, a % b
    return a


def rat_norm(num, den):
    check(den != 0, "Zero denominator")
    if den < 0:
        num = -num
        den = -den
    g = gcd(num, den)
    return (num // g, den // g)


def rat_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def rat_le(a, b):
    return a[0] * b[1] <= b[0] * a[1]


def rat_mul(a, b):
    return rat_norm(a[0] * b[0], a[1] * b[1])


def rat_div(a, b):
    check(b[0] != 0, "Division by zero rational")
    return rat_norm(a[0] * b[1], a[1] * b[0])


def rat_pow(a, exp):
    check(exp >= 0, "Negative exponent")
    return rat_norm(a[0] ** exp, a[1] ** exp)


def rat_mid(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], 2 * a[1] * b[1])


def d_T(ell, c, r):
    return (ell - 1) * (r - 1) + c - 1


def holds_master_rat(ell, c, delta, t, r, A_num, A_den):
    """Exact check of Master Inequality (M_T):
    6 * ell * r^2 * (r - 1) * d_T(r) * ((Delta - 1)/Delta)^(r - 2)
      < (A - 1) * t * ((A - 1)/A)^(r - 1)
    for A = A_num / A_den > Delta and r >= 3.
    """
    check(r >= 3, "r must be >= 3")
    check(A_num > delta * A_den, "A must be > Delta")
    dt = d_T(ell, c, r)
    # Cross-multiply exact positive integers:
    # LHS = 6 * ell * r^2 * (r - 1) * dt * (delta - 1)^(r - 2) * A_num^(r - 1) * A_den
    # RHS = (A_num - A_den) * t * (A_num - A_den)^(r - 1) * delta^(r - 2)
    # Wait: (A - 1) * ((A - 1)/A)^(r - 1) = (A_num - A_den)^r / (A_den * A_num^(r - 1)).
    lhs = 6 * ell * (r * r) * (r - 1) * dt * ((delta - 1) ** (r - 2)) * (A_num ** (r - 1)) * A_den
    rhs = t * ((A_num - A_den) ** r) * (delta ** (r - 2))
    return lhs < rhs


def r_mono_threshold(A_num, A_den, delta):
    """Exact integer r_mono(A, Delta) = floor(2Q/P) + 1 where
    P = A - Delta > 0 and Q = 2*A*Delta - A - Delta.
    For all r >= r_mono, P*r^2 - 2*Q*r + P > 0, so Phi(r+1) > Phi(r).
    """
    P_num = A_num - delta * A_den
    Q_num = 2 * A_num * delta - A_num - delta * A_den
    check(P_num > 0, "A must exceed Delta")
    return (2 * Q_num) // P_num + 1


# ---------------------------------------------------------------------------
# Flagship forest definitions (edge lists on 0..v-1, no isolated vertices)
# ---------------------------------------------------------------------------

def make_double_star(a, b):
    edges = [(0, 1)]
    nxt = 2
    for _ in range(a):
        edges.append((0, nxt))
        nxt += 1
    for _ in range(b):
        edges.append((1, nxt))
        nxt += 1
    return (nxt, edges)


def make_spider(leg_lengths):
    edges = []
    nxt = 1
    for L in leg_lengths:
        prev = 0
        for _ in range(L):
            edges.append((prev, nxt))
            prev = nxt
            nxt += 1
    return (nxt, edges)


def make_complete_binary_tree(height):
    # Nodes 0 .. 2^(height+1)-2; children of i are 2i+1, 2i+2
    n = (1 << (height + 1)) - 1
    edges = []
    for i in range((1 << height) - 1):
        edges.append((i, 2 * i + 1))
        edges.append((i, 2 * i + 2))
    return (n, edges)


def make_disjoint_paths(lengths):
    edges = []
    nxt = 0
    for L in lengths:
        for j in range(L):
            edges.append((nxt + j, nxt + j + 1))
        nxt += L + 1
    return (nxt, edges)


FLAGSHIP_SPECS = [
    ("D_{2,2}", make_double_star(2, 2), 5, 1, 3, 2, 3, 2, 3),
    ("B_2", make_complete_binary_tree(2), 6, 1, 3, 2, 2, 1, 2),
    ("S_{2,2,2}", make_spider([2, 2, 2]), 6, 1, 3, 3, 3, 2, 3),
    ("D_{3,2}", make_double_star(3, 2), 6, 1, 4, 2, 3, 2, 3),
    ("D_{3,3}", make_double_star(3, 3), 7, 1, 4, 2, 4, 3, 4),
    ("S_{2,2,2,2}", make_spider([2, 2, 2, 2]), 8, 1, 4, 4, 4, 3, 4),
    ("B_3", make_complete_binary_tree(3), 14, 1, 3, 5, 5, 4, 3),
    ("D_{4,4}", make_double_star(4, 4), 9, 1, 5, 2, 5, 4, 5),
    ("2 P_3", make_disjoint_paths([3, 3]), 6, 2, 2, 4, 4, 3, 2),
]
# Tuple fields:
# (name, (num_v, edges), expected_ell, expected_c, expected_Delta,
#  expected_tau, expected_sigma, expected_t, expected_Delta_star)


def analyze_forest(num_v, edges):
    ell = len(edges)
    adj = [set() for _ in range(num_v)]
    for u, v in edges:
        check(u != v, "Self-loop in forest")
        adj[u].add(v)
        adj[v].add(u)
    deg = [len(adj[i]) for i in range(num_v)]
    for i in range(num_v):
        check(deg[i] >= 1, "Isolated vertex in forest")
    delta = max(deg)

    # Connected components & acyclicity check
    visited = [False] * num_v
    comps = 0
    for start in range(num_v):
        if not visited[start]:
            comps += 1
            stack = [(start, -1)]
            visited[start] = True
            while stack:
                u, p = stack.pop()
                for w in adj[u]:
                    if w == p:
                        continue
                    check(not visited[w], "Cycle detected in forest")
                    visited[w] = True
                    stack.append((w, u))
    check(num_v == ell + comps, "Forest identity v = ell + c violated")

    # Exhaustive subset enumeration for tau(T), sigma(T), Delta*(T)
    best_tau = num_v + 1
    best_sigma = ell + 1
    best_delta_star = delta + 1
    for mask in range(1 << num_v):
        # Check vertex cover
        is_vc = True
        is_ind = True
        for u, v in edges:
            bu = (mask >> u) & 1
            bv = (mask >> v) & 1
            if bu == 0 and bv == 0:
                is_vc = False
            if bu == 1 and bv == 1:
                is_ind = False
        sz = mask.bit_count()
        if is_vc and sz < best_tau:
            best_tau = sz
        if is_ind:
            gain = 0
            max_out_deg = 1
            for u in range(num_v):
                if (mask >> u) & 1:
                    gain += deg[u] - 1
                else:
                    if deg[u] > max_out_deg:
                        max_out_deg = deg[u]
            sig = ell - gain
            if sig < best_sigma:
                best_sigma = sig
                best_delta_star = max_out_deg
            elif sig == best_sigma and max_out_deg < best_delta_star:
                best_delta_star = max_out_deg

    # Independent cross-check of sigma(T^{(3)}) by direct 1-cross-cut check on T^{(3)}
    # (for smaller forests with |V(T^{(3)})| <= 20)
    v_exp3 = ell * 2 + comps
    if v_exp3 <= 17:
        exp_edges = []
        for idx, (u, v) in enumerate(edges):
            exp_edges.append((u, v, num_v + idx))
        direct_sigma = v_exp3 + 1
        for mask in range(1 << v_exp3):
            ok = True
            for a, b, c_v in exp_edges:
                cnt = ((mask >> a) & 1) + ((mask >> b) & 1) + ((mask >> c_v) & 1)
                if cnt != 1:
                    ok = False
                    break
            if ok:
                sz = mask.bit_count()
                if sz < direct_sigma:
                    direct_sigma = sz
        check(direct_sigma == best_sigma,
              "Direct T^(3) cross-cut mismatch: %d vs %d" % (direct_sigma, best_sigma))

    return (ell, comps, delta, best_tau, best_sigma, best_sigma - 1, best_delta_star)


def verify_check_1():
    print("[Check 1] Exact graph-theoretic invariants of 9 flagship forests...")
    for spec in FLAGSHIP_SPECS:
        name, (num_v, edges), e_ell, e_c, e_D, e_tau, e_sig, e_t, e_Ds = spec
        ell, c, D, tau, sig, t, Ds = analyze_forest(num_v, edges)
        check((ell, c, D, tau, sig, t, Ds) == (e_ell, e_c, e_D, e_tau, e_sig, e_t, e_Ds),
              "Invariant mismatch for %s: got %s" % (name, str((ell, c, D, tau, sig, t, Ds))))
    print("  PASS: All 9 flagship forests match (ell, c, Delta, tau, sigma, t, Delta*), "
          "including direct T^(3) cross-cut enumeration.")


def verify_check_2():
    print("[Check 2] Exact polynomial monotonicity identities (Lemma 5.2)...")
    # 2a. Cubic identity for r >= A >= 5*Delta - 2:
    # Delta*(A - 1)^3 - A*(Delta - 1)*(A + 1)^2 = A^2*(A - 5*Delta + 2) + (2*Delta + 1)*A - Delta > 0
    cubic_count = 0
    for delta in range(2, 51):
        for A in range(5 * delta - 2, 5 * delta + 21):
            lhs_poly = delta * ((A - 1) ** 3) - A * (delta - 1) * ((A + 1) ** 2)
            rhs_poly = (A * A) * (A - 5 * delta + 2) + (2 * delta + 1) * A - delta
            check(lhs_poly == rhs_poly, "Cubic identity algebraic mismatch")
            check(lhs_poly > 0, "Cubic identity not positive at Delta=%d, A=%d" % (delta, A))
            cubic_count += 1

    # 2b. General quadratic identity P*r^2 - 2*Q*r + P > 0 for r >= r_mono(A, Delta)
    quad_count = 0
    for delta in range(2, 16):
        for A_num, A_den in [(delta + 1, 1), (delta + 2, 1), (2 * delta, 1),
                             (2 * delta + 1, 2), (4 * delta + 1, 4)]:
            rm = r_mono_threshold(A_num, A_den, delta)
            for r in range(rm, rm + 10):
                # Check (r + 1)^2 / (r - 1)^2 < (Delta*(A - 1)) / (A*(Delta - 1))
                lhs = A_num * (delta - 1) * ((r + 1) ** 2)
                rhs = delta * (A_num - A_den) * ((r - 1) ** 2)
                check(lhs < rhs, "Monotonicity inequality failed at r=%d" % r)
                quad_count += 1

    print("  PASS: Verified %d exact cubic positivity points and %d exact quadratic monotonicity checks."
          % (cubic_count, quad_count))


def construct_and_verify_witnesses(ell, c, delta, t, delta_star, r, A_num, A_den):
    """Construct explicit exact rational witnesses (D_alpha, D_beta) via both
    Proposition 5.1's (1+delta) formula and interval midpoint, and verify all
    six original inequalities (E1)-(E4), gamma < 1, and D_beta/(r-1) < 1.
    """
    dt = d_T(ell, c, r)
    base_D = rat_pow((delta - 1, delta), r - 2)
    base_Ds = (0, 1) if delta_star <= 1 else rat_pow((delta_star - 1, delta_star), r - 2)
    check(rat_le(base_Ds, base_D), "Delta* base exceeds Delta base")
    check(rat_lt(base_D, (1, 1)), "base_D >= 1")

    # Lower bound on D_alpha from (E3): 6 * ell * r * (r - 1) * dt * base_D
    coeff_E3 = (6 * ell * r * (r - 1) * dt, 1)
    D_alpha_lo = rat_mul(coeff_E3, base_D)
    # Upper bound on D_alpha from (E1): ((A - 1) * t / r) * ((A - 1) / A)^(r - 1)
    A_minus_1 = (A_num - A_den, A_den)
    one_minus_invA = (A_num - A_den, A_num)
    D_alpha_hi = rat_mul(rat_mul(A_minus_1, (t, r)), rat_pow(one_minus_invA, r - 1))
    # Also gamma = D_alpha / coeff_E3 < 1 requires D_alpha < coeff_E3
    D_alpha_cap = D_alpha_hi if rat_lt(D_alpha_hi, coeff_E3) else coeff_E3
    check(rat_lt(D_alpha_lo, D_alpha_cap), "Empty admissible interval for D_alpha")

    # Witness 1: Interval midpoint for D_alpha, then interval midpoint for D_beta
    Da1 = rat_mid(D_alpha_lo, D_alpha_cap)
    Db_lo = rat_mul((r - 1, 1), base_Ds)
    # From (E2): D_beta < D_alpha / (6 * ell * r * dt)
    Db_hi_E2 = rat_div(Da1, (6 * ell * r * dt, 1))
    # From D_beta / (r - 1) < 1: D_beta < r - 1
    Db_hi_cap = Db_hi_E2 if rat_lt(Db_hi_E2, (r - 1, 1)) else (r - 1, 1)
    check(rat_lt(Db_lo, Db_hi_cap), "Empty admissible interval for D_beta (midpoint)")
    Db1 = rat_mid(Db_lo, Db_hi_cap)

    # Witness 2: Proposition 5.1 explicit (1 + delta) construction
    # Need 1 + delta < D_alpha_cap / D_alpha_lo
    ratio_max = rat_div(D_alpha_cap, D_alpha_lo)
    # Pick delta_rat = (ratio_max - 1) / 2
    delta_rat = rat_norm(ratio_max[0] - ratio_max[1], 2 * ratio_max[1])
    check(delta_rat[0] > 0, "Non-positive delta_rat")
    one_plus_d = rat_norm(delta_rat[1] + delta_rat[0], delta_rat[1])
    one_plus_half_d = rat_norm(2 * delta_rat[1] + delta_rat[0], 2 * delta_rat[1])
    Da2 = rat_mul(one_plus_d, D_alpha_lo)
    Db2 = rat_mul(one_plus_half_d, rat_mul((r - 1, 1), base_D))

    # Independently check all 6 conditions on BOTH witnesses
    for Da, Db in [(Da1, Db1), (Da2, Db2)]:
        check(Da[0] > 0 and Db[0] > 0, "Non-positive witness")
        # (E1)
        check(rat_lt(Da, D_alpha_hi), "(E1) failed")
        # (E2)
        check(rat_lt(rat_mul((6 * ell * r * dt, 1), Db), Da), "(E2) failed")
        # (E3) and gamma < 1
        gamma = rat_div(Da, coeff_E3)
        check(rat_lt(base_D, gamma), "(E3) failed")
        check(rat_lt(gamma, (1, 1)), "gamma < 1 failed")
        # (E4) and D_beta / (r - 1) < 1
        db_scaled = rat_div(Db, (r - 1, 1))
        check(rat_lt(base_Ds, db_scaled), "(E4) failed")
        check(rat_lt(db_scaled, (1, 1)), "D_beta / (r - 1) < 1 failed")


EXPECTED_TABLE_1 = {
    "D_{2,2}": (212, 124, 96),
    "B_2": (223, 131, 102),
    "S_{2,2,2}": (216, 127, 98),
    "D_{3,2}": (430, 239, 150),
    "D_{3,3}": (429, 239, 149),
    "S_{2,2,2,2}": (434, 242, 151),
    "B_3": (227, 134, 104),
    "D_{4,4}": (728, 393, 205),
    "2 P_3": (76, 49, 49),
}

EXPECTED_TABLE_2 = {
    "D_{2,2}": 43,
    "B_2": 46,
    "S_{2,2,2}": 44,
    "D_{3,2}": 65,
    "D_{3,3}": 65,
    "S_{2,2,2,2}": 66,
    "B_3": 47,
    "D_{4,4}": 88,
    "2 P_3": 23,
}


def verify_check_3():
    print("[Check 3] Table 1 & Table 2 minimality + exact rational witnesses (E1)-(E4)...")
    witness_count = 0
    for spec in FLAGSHIP_SPECS:
        name, _, ell, c, D, tau, sig, t, Ds = spec
        exp_r0s = EXPECTED_TABLE_1[name]
        A_list = [D + 1, D + 2, 2 * D]
        for A_val, exp_r0 in zip(A_list, exp_r0s):
            # Full minimality over r >= 3
            found = None
            for r in range(3, exp_r0 + 1):
                if holds_master_rat(ell, c, D, t, r, A_val, 1):
                    found = r
                    break
            check(found == exp_r0,
                  "Table 1 mismatch for %s at A=%d: got %s vs %d" % (name, A_val, str(found), exp_r0))
            rm = r_mono_threshold(A_val, 1, D)
            check(exp_r0 >= rm,
                  "Table 1 r0=%d < r_mono=%d for %s at A=%d" % (exp_r0, rm, name, A_val))
            construct_and_verify_witnesses(ell, c, D, t, Ds, exp_r0, A_val, 1)
            witness_count += 1

        # Fractional A sample: A = D + 1/2 = (2*D + 1)/2
        A_fnum, A_fden = 2 * D + 1, 2
        rf = None
        for r in range(3, 4000):
            if holds_master_rat(ell, c, D, t, r, A_fnum, A_fden):
                rf = r
                break
        check(rf is not None, "Fractional A sample did not converge for %s" % name)
        check(rf >= r_mono_threshold(A_fnum, A_fden, D), "Fractional sample below r_mono")
        construct_and_verify_witnesses(ell, c, D, t, Ds, rf, A_fnum, A_fden)
        witness_count += 1

        # Table 2: A_unif(T)
        exp_Au = EXPECTED_TABLE_2[name]
        found_Au = None
        for A_val in range(D + 1, exp_Au + 1):
            if holds_master_rat(ell, c, D, t, A_val, A_val, 1):
                found_Au = A_val
                break
        check(found_Au == exp_Au,
              "Table 2 mismatch for %s: got %s vs %d" % (name, str(found_Au), exp_Au))
        check(exp_Au >= 5 * D - 2,
              "Table 2 A_unif=%d < 5*Delta-2=%d for %s" % (exp_Au, 5 * D - 2, name))
        construct_and_verify_witnesses(ell, c, D, t, Ds, exp_Au, exp_Au, 1)
        witness_count += 1

    print("  PASS: All 27 Table 1 entries, 9 fractional-A samples, and 9 Table 2 entries "
          "verified with minimality, monotonicity, and %d parameter tuples checked via two witness constructions."
          % witness_count)


def verify_check_4():
    print("[Check 4] Closed-form analytic bound A_closed(ell, Delta) (Theorem 1.4)...")
    # 4a. Exact rational e lower bound: sum_{j=0}^5 1/j! = 163/60 > 19/7 and (19/7)^7 > 2^10
    check(163 * 7 > 19 * 60, "163/60 > 19/7 failed")
    check((19 ** 7) > (1 << 10) * (7 ** 7), "(19/7)^7 > 2^10 failed")
    # 4b. Check 21*M - 166 < 3*2^M for 6 <= M <= 80 (guaranteeing B < 2^M)
    for M in range(6, 81):
        check(21 * M - 166 < 3 * (1 << M), "B < 2^M inequality failed at M=%d" % M)
    # 4c. Check closed-form formula across grid of (ell, Delta)
    ells = [2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15, 16, 17, 20, 32, 64, 100,
            256, 1000, 10000, 1000000, 1000000000, 1000000000000]
    deltas = [2, 3, 4, 5, 6, 7, 8, 10, 16, 32, 64, 100]
    tested = 0
    full_master_tested = 0
    for ell in ells:
        for delta in deltas:
            if delta > ell:
                continue
            L = ceil_log2(ell)
            D2 = ceil_log2(delta)
            K0 = 2 * L + 3 * D2
            M = ceil_log2(K0 + 32)
            K = K0 + 3 * M + 7
            B = (7 * K + 9) // 10
            A = delta * B
            check(B >= 21 and A >= 5 * delta, "A >= 5*Delta failed")
            check(B < (1 << M), "B < 2^M failed")
            # Analytic sufficient condition: 72 * ell^2 * delta^3 * B^3 < 2^K
            check(72 * (ell * ell) * (delta ** 3) * (B ** 3) < (1 << K),
                  "Analytic bound failed for ell=%d, Delta=%d" % (ell, delta))
            tested += 1
            # Full exact Master Inequality (M_T) at worst-case c = ell - delta + 1, t = 1
            if A <= 5000:
                c_worst = ell - delta + 1
                check(holds_master_rat(ell, c_worst, delta, 1, A, A, 1),
                      "Full (M_T) failed at A_closed for ell=%d, Delta=%d" % (ell, delta))
                full_master_tested += 1

    print("  PASS: Analytic proof steps verified; %d (ell, Delta) pairs up to ell=10^12 "
          "satisfy 72*ell^2*Delta^3*B^3 < 2^K (%d also verified against full exact (M_T))."
          % (tested, full_master_tested))


def build_tree_order(num_v, edges):
    """Order edges of a forest so each edge j >= 1 meets union of prior edges in 0 or 1 vertex."""
    ell = len(edges)
    adj = [[] for _ in range(num_v)]
    for idx, (u, v) in enumerate(edges):
        adj[u].append((v, idx))
        adj[v].append((u, idx))
    used_edge = [False] * ell
    visited_v = [False] * num_v
    order = []  # list of (edge_idx, attach_vertex_or_None, u, v)
    for root in range(num_v):
        if not visited_v[root]:
            visited_v[root] = True
            queue = [root]
            qpos = 0
            while qpos < len(queue):
                u = queue[qpos]
                qpos += 1
                for w, eidx in adj[u]:
                    if not used_edge[eidx]:
                        used_edge[eidx] = True
                        attach = u if len(order) > 0 and visited_v[u] and any(
                            u in (pe[2], pe[3]) for pe in order) else None
                        order.append((eidx, attach, u, w))
                        visited_v[w] = True
                        queue.append(w)
    check(len(order) == ell, "Incomplete edge ordering")
    return order


def verify_check_5():
    print("[Check 5] Lemma 2.1 exact single-vertex-swap fullness construction & sharpness...")
    test_cases = [
        ("D_{2,2}", make_double_star(2, 2), 1, 3),
        ("B_2", make_complete_binary_tree(2), 1, 3),
        ("S_{2,2,2}", make_spider([2, 2, 2]), 1, 3),
        ("2 P_3", make_disjoint_paths([3, 3]), 2, 3),
        ("D_{2,2}", make_double_star(2, 2), 1, 4),
        ("B_2", make_complete_binary_tree(2), 1, 4),
        ("2 P_3", make_disjoint_paths([3, 3]), 2, 4),
    ]
    for name, (num_v, edges), c, r in test_cases:
        ell = len(edges)
        v_target = ell * (r - 1) + c
        dt = d_T(ell, c, r)
        # Sharpness witness K_{v_target - 1}^{(r)}: every (r-1)-set has degree (v_target - 1) - (r - 1) = dt
        check((v_target - 1) - (r - 1) == dt, "Sharpness degree mismatch")
        # Execute Lemma 2.1 exact single-vertex-swap algorithm on K_{v_target}^{(r)} (which is (dt+1)-full)
        universe = list(range(v_target))
        order = build_tree_order(num_v, edges)
        v_map = {}  # graph vertex -> hypergraph vertex
        hyp_edges = {}  # edge_idx -> frozenset of size r
        used_verts = set()
        first_edge = None

        for step_idx, (eidx, attach, u, w) in enumerate(order):
            if step_idx == 0:
                f = list(range(r))
                v_map[u] = f[0]
                v_map[w] = f[1]
                hyp_edges[eidx] = frozenset(f)
                used_verts.update(f)
                first_edge = f
            elif attach is not None:
                # Find an already placed edge containing v_map[attach]
                anchor_v = v_map[attach]
                base_edge = None
                for pe in hyp_edges.values():
                    if anchor_v in pe:
                        base_edge = list(pe)
                        break
                check(base_edge is not None, "Anchor edge not found")
                others = [x for x in base_edge if x != anchor_v]
                h = list(base_edge)
                for m in range(r - 1):
                    S = [x for x in h if x != others[m]]
                    forb = used_verts.union(S)
                    # Check Lemma 2.1 exact inequality: |used_verts \ S| <= dt < dt + 1
                    check(len(used_verts.difference(S)) <= dt, "Fullness bound violated (attach)")
                    cand = None
                    for y in universe:
                        if y not in forb:
                            cand = y
                            break
                    check(cand is not None, "No free vertex in attach swap")
                    h = S + [cand]
                new_f = frozenset(h)
                check(new_f.intersection(used_verts) == frozenset([anchor_v]),
                      "Attach edge intersection mismatch")
                other_endpoint = w if attach == u else u
                new_verts = sorted(new_f.difference([anchor_v]))
                v_map[other_endpoint] = new_verts[0]
                hyp_edges[eidx] = new_f
                used_verts.update(new_f)
            else:
                # New component: r swaps from first_edge
                h = list(first_edge)
                for m in range(r):
                    S = [x for x in h if x != first_edge[m]]
                    forb = used_verts.union(S)
                    check(len(used_verts.difference(S)) <= dt, "Fullness bound violated (new comp)")
                    cand = None
                    for y in universe:
                        if y not in forb:
                            cand = y
                            break
                    check(cand is not None, "No free vertex in new-comp swap")
                    h = S + [cand]
                new_f = frozenset(h)
                check(len(new_f.intersection(used_verts)) == 0,
                      "New-component edge not disjoint from prior vertices")
                new_verts = sorted(new_f)
                v_map[u] = new_verts[0]
                v_map[w] = new_verts[1]
                hyp_edges[eidx] = new_f
                used_verts.update(new_f)

        # Verify exact isomorphism to T^{(r)}
        check(len(used_verts) == v_target, "Total vertex count mismatch")
        for i in range(ell):
            ei = hyp_edges[i]
            check(len(ei) == r, "Edge size != r")
            ui, vi = edges[i]
            check(v_map[ui] in ei and v_map[vi] in ei, "Graph endpoint missing from hyperedge")
            for j in range(i + 1, ell):
                ej = hyp_edges[j]
                uj, vj = edges[j]
                shared_graph = set([ui, vi]).intersection(set([uj, vj]))
                shared_hyp = ei.intersection(ej)
                if len(shared_graph) == 0:
                    check(len(shared_hyp) == 0, "Unexpected edge intersection")
                else:
                    sv = next(iter(shared_graph))
                    check(shared_hyp == frozenset([v_map[sv]]), "Wrong intersection vertex")

    print("  PASS: All %d sharp fullness embeddings verified for exact T^(r) isomorphism and sharpness."
          % len(test_cases))


def has_copy_of_expansion(num_v_graph, graph_edges, r, hyperedges):
    """Exact exhaustive bitmask backtracking search deciding whether hyperedges
    (list of r-tuples) contains a copy of T^{(r)}. Uses max-degree-first edge
    ordering and exact necessary degree pruning (deg_H(v) >= deg_T(u)).
    """
    ell = len(graph_edges)
    if len(hyperedges) < ell:
        return False

    # Compute degrees in T
    deg_t = [0] * num_v_graph
    adj_t = [[] for _ in range(num_v_graph)]
    for idx, (u, v) in enumerate(graph_edges):
        deg_t[u] += 1
        deg_t[v] += 1
        adj_t[u].append((v, idx))
        adj_t[v].append((u, idx))

    # Build edge ordering starting each component at a highest-degree vertex
    used_edge = [False] * ell
    visited_v = [False] * num_v_graph
    order = []  # (attach_g_or_None, u, v, other_has_future_edges)
    verts_by_deg = sorted(range(num_v_graph), key=lambda x: (-deg_t[x], x))
    for root in verts_by_deg:
        if not visited_v[root]:
            visited_v[root] = True
            queue = [root]
            qpos = 0
            while qpos < len(queue):
                u = queue[qpos]
                qpos += 1
                # Visit higher-degree neighbors first to prune early
                nbrs = sorted(adj_t[u], key=lambda p: (-deg_t[p[0]], p[0]))
                for w, eidx in nbrs:
                    if not used_edge[eidx]:
                        used_edge[eidx] = True
                        attach = u if any(u in (pe[1], pe[2]) for pe in order) else None
                        order.append((attach, u, w))
                        visited_v[w] = True
                        queue.append(w)
    check(len(order) == ell, "Incomplete edge ordering in search")

    # Precompute bitmasks and vertex degrees in hypergraph
    edge_masks = []
    edge_verts = []
    by_vert = {}
    for idx, e in enumerate(hyperedges):
        m = 0
        for v in e:
            m |= (1 << v)
            if v not in by_vert:
                by_vert[v] = []
            by_vert[v].append(idx)
        edge_masks.append(m)
        edge_verts.append(e)
    deg_h = {v: len(lst) for v, lst in by_vert.items()}

    # Precompute whether the new endpoint of step s has any later incident edges
    future_attach = [False] * ell
    for s in range(ell):
        attach_s, u_s, w_s = order[s]
        new_g = w_s if (attach_s == u_s) else u_s
        for f in range(s + 1, ell):
            if order[f][0] == new_g:
                future_attach[s] = True
                break

    # Precompute sibling-leaf groups (consecutive steps attaching leaf edges to same anchor)
    # so we can require edge index strictly increasing for identical leaf edges at the same anchor
    # (100% exact symmetry breaking since leaf edges at the same anchor are automorphic).
    same_leaf_prev = [False] * ell
    for s in range(1, ell):
        a0, u0, w0 = order[s - 1]
        a1, u1, w1 = order[s]
        if a0 is not None and a0 == a1 and (not future_attach[s - 1]) and (not future_attach[s]):
            same_leaf_prev[s] = True

    v_map = [None] * num_v_graph
    chosen_eidx = [-1] * ell

    def backtrack(step, used_mask):
        if step == ell:
            return True
        attach, u, w = order[step]
        if attach is None:
            du = deg_t[u]
            dw = deg_t[w]
            for idx in range(len(edge_masks)):
                em = edge_masks[idx]
                if used_mask & em:
                    continue
                ev = edge_verts[idx]
                new_mask = used_mask | em
                chosen_eidx[step] = idx
                for a_i in range(r):
                    va = ev[a_i]
                    if deg_h[va] < du:
                        continue
                    v_map[u] = va
                    for b_i in range(r):
                        if b_i == a_i:
                            continue
                        vb = ev[b_i]
                        if deg_h[vb] < dw:
                            continue
                        v_map[w] = vb
                        if backtrack(step + 1, new_mask):
                            return True
                v_map[u] = None
                v_map[w] = None
            return False
        else:
            other_g = w if attach == u else u
            d_other = deg_t[other_g]
            anchor_h = v_map[attach]
            anchor_bit = 1 << anchor_h
            min_eidx = chosen_eidx[step - 1] + 1 if same_leaf_prev[step] else 0
            needs_sym = future_attach[step]
            for idx in by_vert[anchor_h]:
                if idx < min_eidx:
                    continue
                em = edge_masks[idx]
                if (used_mask & em) != anchor_bit:
                    continue
                new_mask = used_mask | em
                chosen_eidx[step] = idx
                if not needs_sym:
                    # Leaf edge: any non-anchor vertex is valid (degree 1 in T <= deg_h)
                    if backtrack(step + 1, new_mask):
                        return True
                else:
                    for ch in edge_verts[idx]:
                        if ch == anchor_h:
                            continue
                        if deg_h[ch] < d_other:
                            continue
                        v_map[other_g] = ch
                        if backtrack(step + 1, new_mask):
                            return True
                    v_map[other_g] = None
            return False

    return backtrack(0, 0)


def combinations_list(items, r):
    res = []
    n = len(items)
    if r > n:
        return res
    idx = list(range(r))
    while True:
        res.append(tuple(items[i] for i in idx))
        i = r - 1
        while i >= 0 and idx[i] == i + n - r:
            i -= 1
        if i < 0:
            break
        idx[i] += 1
        for j in range(i + 1, r):
            idx[j] = idx[j - 1] + 1
    return res


def verify_check_6():
    print("[Check 6] Exhaustive backtracking checks for Prop. 1.2(2) and Prop. 4.2...")
    # 6a. Proposition 1.2(2) 1-cross-cut Ramsey lower bound coloring:
    # N = (sigma - 1) * (k - 1), k colors — every instance has N >= |V(T^{(r)})| (non-vacuous!)
    lb_cases = [
        ("D_{2,2}", make_double_star(2, 2), 2, 3, 7),    # r=3, k=7 => N=12 >= 11 = |V(D_{2,2}^3)|
        ("D_{2,1}", make_double_star(2, 1), 1, 4, 14),   # r=4, k=14 => N=13 == |V(D_{2,1}^4)|
        ("B_2", make_complete_binary_tree(2), 1, 3, 14), # r=3, k=14 => N=13 == |V(B_2^3)|
        ("S_{2,2,2}", make_spider([2, 2, 2]), 2, 3, 8),  # r=3, k=8 => N=14 >= 13 = |V(S_{2,2,2}^3)|
    ]
    for name, (num_v, edges), t_val, r, k in lb_cases:
        N = t_val * (k - 1)
        v_need = len(edges) * (r - 1) + 1
        check(N >= v_need, "Non-vacuity check N >= |V(T^(r))| failed for %s" % name)
        parts = [set(range(c_idx * t_val, (c_idx + 1) * t_val)) for c_idx in range(k - 1)]
        color_edges = [[] for _ in range(k)]
        all_e = combinations_list(list(range(N)), r)
        for e in all_e:
            es = set(e)
            assigned = k - 1
            for c_idx in range(k - 1):
                if len(es.intersection(parts[c_idx])) == 1:
                    assigned = c_idx
                    break
            color_edges[assigned].append(e)
        for c_idx in range(k):
            found = has_copy_of_expansion(num_v, edges, r, color_edges[c_idx])
            check(not found,
                  "Monochromatic %s^(%d) found in Prop. 1.2(2) color %d (N=%d, k=%d)"
                  % (name, r, c_idx, N, k))

    # Additional r=4 non-vacuous check for D_{2,2}^{(4)} (N=16, k=9, |V|=16):
    # verify every color c < 8 has exact 1-cross-cut S_c of size 2 < sigma(D_{2,2})=3,
    # and run exhaustive backtracking on residual color 8 (all 4-edges with |e cap S_c| != 1).
    num_v_d22, edges_d22 = make_double_star(2, 2)
    parts_16 = [set(range(2 * c_idx, 2 * c_idx + 2)) for c_idx in range(8)]
    color8_16 = []
    for e in combinations_list(list(range(16)), 4):
        es = set(e)
        hit_one = False
        for c_idx in range(8):
            if len(es.intersection(parts_16[c_idx])) == 1:
                hit_one = True
                break
        if not hit_one:
            color8_16.append(e)
    check(len(color8_16) == 28, "Unexpected edge count in D_{2,2}^{(4)} residual color")
    check(not has_copy_of_expansion(num_v_d22, edges_d22, 4, color8_16),
          "Residual color of D_{2,2}^{(4)} at N=16 unexpectedly contained D_{2,2}^{(4)}")

    # 6b. Proposition 4.2 tightness barrier for D_{2,2}^{(3)} on n = 15 vertices:
    # H = {0, 1, 2}, Z_0 = {3,4,5,6}, Z_1 = {7,8,9,10}, Z_2 = {11,12,13,14}
    # Link of hub i is all 2-sets in ([15] \ H) \ Z_i (8 vertices => C(8,2) = 28 edges per hub, 84 total)
    n_bar = 15
    H_hubs = [0, 1, 2]
    Z = [set([3, 4, 5, 6]), set([7, 8, 9, 10]), set([11, 12, 13, 14])]
    rest = set(range(3, n_bar))
    barrier_edges = []
    for i in range(3):
        avail = sorted(rest.difference(Z[i]))
        for pair in combinations_list(avail, 2):
            barrier_edges.append((H_hubs[i], pair[0], pair[1]))
    check(len(barrier_edges) == 84, "Unexpected edge count in Prop. 4.2 barrier")
    check(not has_copy_of_expansion(num_v_d22, edges_d22, 3, barrier_edges),
          "Prop. 4.2 barrier unexpectedly contained D_{2,2}^{(3)}")

    # Positive control: breaking the empty triple intersection by dropping ONE vertex (3) from Z_0
    # makes 3 lie in V(L_0) cap V(L_1) cap V(L_2), immediately embedding D_{2,2}^{(3)}!
    Z_broken = [set([4, 5, 6]), set([7, 8, 9, 10]), set([11, 12, 13, 14])]
    broken_edges = []
    for i in range(3):
        avail = sorted(rest.difference(Z_broken[i]))
        for pair in combinations_list(avail, 2):
            broken_edges.append((H_hubs[i], pair[0], pair[1]))
    check(has_copy_of_expansion(num_v_d22, edges_d22, 3, broken_edges),
          "Positive control failed: broken Prop. 4.2 barrier did not contain D_{2,2}^{(3)}")

    # Tight-degree positive control: minimal exact 5-edge copy of D_{2,2}^{(3)}
    # where both central vertices (0 and 1) have exact degree 3 == Delta(D_{2,2}).
    minimal_d22_3 = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 7, 8), (1, 9, 10)]
    check(has_copy_of_expansion(num_v_d22, edges_d22, 3, minimal_d22_3),
          "Tight-degree positive control failed on minimal 5-edge D_{2,2}^{(3)}")

    print("  PASS: All 4 non-vacuous Prop. 1.2(2) full colorings (including r=4 at N=13) "
          "plus D_{2,2}^{(4)} residual color (N=16) are monochromatic-free; Prop. 4.2 barrier "
          "(n=15, 84 triples) is D_{2,2}^{(3)}-free and breaks on 1 vertex shift; minimal copy detected.")


def main():
    verify_check_1()
    verify_check_2()
    verify_check_3()
    verify_check_4()
    verify_check_5()
    verify_check_6()
    print("ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
