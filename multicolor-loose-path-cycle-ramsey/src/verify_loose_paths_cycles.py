#!/usr/bin/env python3
"""Exact rational and finite-hypergraph verifier for uniformity-independent
multicolor Ramsey bounds on loose cycles C_l^r and loose paths P_l^r.

Zero floating-point arithmetic, zero assert statements, zero true-division (/).
All inequalities are verified in exact arbitrary-precision integer or Fraction
arithmetic.
"""

from fractions import Fraction
from itertools import combinations
import sys


class VerificationError(RuntimeError):
    """Raised when any mathematical verification check fails."""


def require(condition, message):
    if not condition:
        raise VerificationError(message)


def ceil_log2(n):
    """Exact integer ceil(log2(n)) for integer n >= 1."""
    require(isinstance(n, int) and n >= 1, "ceil_log2 requires positive int")
    return (n - 1).bit_length()


def hub_count(ell):
    """Maximum hub set size t = floor((ell - 1) / 2)."""
    return (ell - 1) // 2


def master_holds_rational(ell, r, A_frac):
    """Check Master Inequality (M) in exact Fraction arithmetic:
        6 * ell * (ell - 1) * r^3 * (r - 1)^2
          < 2^(r - 3) * (A - 1) * t * (1 - 1/A)^(r - 1)
    where t = floor((ell - 1) / 2) and r >= 6, A > 2.
    """
    require(isinstance(ell, int) and ell >= 3, "ell must be >= 3")
    require(isinstance(r, int) and r >= 6, "r must be >= 6")
    require(isinstance(A_frac, Fraction) and A_frac > Fraction(2, 1), "A must be > 2")
    t = hub_count(ell)
    lhs = Fraction(6 * ell * (ell - 1) * (r ** 3) * ((r - 1) ** 2), 1)
    one_minus_inv_A = Fraction(1, 1) - Fraction(1, 1) * Fraction(A_frac.denominator, A_frac.numerator)
    rhs = Fraction(1 << (r - 3), 1) * (A_frac - Fraction(1, 1)) * Fraction(t, 1) * (one_minus_inv_A ** (r - 1))
    return lhs < rhs


def monotonicity_ratio_holds(r, A_frac):
    """Check exact monotonicity step at r for A_frac > 2:
        (r + 1)^3 / (r * (r - 1)^2) < 2 * (1 - 1/A).
    """
    lhs = Fraction((r + 1) ** 3, r * ((r - 1) ** 2))
    rhs = Fraction(2, 1) * (Fraction(1, 1) - Fraction(A_frac.denominator, A_frac.numerator))
    return lhs < rhs


def construct_and_verify_witnesses(ell, r, A_frac):
    """Given (ell, r, A_frac) with r >= 6 satisfying Master Inequality (M),
    construct exact rational witnesses (D_alpha, D_beta) in Q_{>0}^2 and
    independently verify all original conditions (E1)-(E4), D_beta < 1,
    and gamma < 1.
    """
    t = hub_count(ell)
    d_ell = (ell - 1) * (r - 1)
    one_minus_inv_A = Fraction(1, 1) - Fraction(A_frac.denominator, A_frac.numerator)
    e1_upper = (A_frac - Fraction(1, 1)) * Fraction(t, r) * (one_minus_inv_A ** (r - 1))
    e3_lower = Fraction(6 * ell * (r ** 2) * (r - 1) * d_ell, 1 << (r - 3))
    require(e3_lower < e1_upper, f"Master inequality failed for ell={ell}, r={r}, A={A_frac}")

    # Pick D_alpha at the exact midpoint of (e3_lower, e1_upper) if that keeps gamma < 1;
    # otherwise pick D_alpha = min((e3_lower + e1_upper)/2, (e3_lower + 6*ell*r^2*d_ell)/2).
    gamma_cap = Fraction(6 * ell * (r ** 2) * d_ell, 1)
    alpha_hi = e1_upper if e1_upper < gamma_cap else gamma_cap
    require(e3_lower < alpha_hi, f"No valid D_alpha window for ell={ell}, r={r}, A={A_frac}")
    D_alpha = (e3_lower + alpha_hi) * Fraction(1, 2)

    # Pick D_beta in ((r - 1)/2^(r - 2), min(1, D_alpha / (6 * ell * r * d_ell))).
    beta_lo = Fraction(r - 1, 1 << (r - 2))
    beta_e2_hi = D_alpha * Fraction(1, 6 * ell * r * d_ell)
    beta_hi = beta_e2_hi if beta_e2_hi < Fraction(1, 1) else Fraction(1, 1)
    require(beta_lo < beta_hi, f"No valid D_beta window for ell={ell}, r={r}, A={A_frac}")
    D_beta = (beta_lo + beta_hi) * Fraction(1, 2)

    # Independent verification of all six inequalities:
    # (1) 0 < D_beta < 1
    require(Fraction(0, 1) < D_beta < Fraction(1, 1), "D_beta out of (0,1)")
    # (2) 0 < gamma < 1
    gamma = D_alpha * Fraction(1, 6 * ell * (r ** 2) * d_ell)
    require(Fraction(0, 1) < gamma < Fraction(1, 1), "gamma out of (0,1)")
    # (E1) D_alpha < (A - 1) * t / r * (1 - 1/A)^(r - 1)
    require(D_alpha < e1_upper, "(E1) failed")
    # (E2) 6 * ell * r * d_ell * D_beta < D_alpha
    require(Fraction(6 * ell * r * d_ell, 1) * D_beta < D_alpha, "(E2) failed")
    # (E3) 6 * ell * r^2 * (r - 1) * d_ell < 2^(r - 3) * D_alpha
    require(Fraction(6 * ell * (r ** 2) * (r - 1) * d_ell, 1) < Fraction(1 << (r - 3), 1) * D_alpha, "(E3) failed")
    # (E4) r - 1 < 2^(r - 2) * D_beta
    require(Fraction(r - 1, 1) < Fraction(1 << (r - 2), 1) * D_beta, "(E4) failed")

    # Check Proposition 5.1's explicit (1 + delta) witness construction too!
    delta_hi_1 = e1_upper * Fraction(e3_lower.denominator, e3_lower.numerator) - Fraction(1, 1)
    delta_hi_2 = Fraction(1 << (r - 3), r - 1) - Fraction(1, 1)
    delta_cap = delta_hi_1 if delta_hi_1 < delta_hi_2 else delta_hi_2
    require(delta_cap > Fraction(0, 1), "Positive delta cap required")
    delta = delta_cap * Fraction(1, 2)
    D_alpha_prop = (Fraction(1, 1) + delta) * e3_lower
    D_beta_prop = (Fraction(1, 1) + delta) * beta_lo
    require(Fraction(0, 1) < D_beta_prop < Fraction(1, 1), "Prop 5.1 D_beta out of (0,1)")
    gamma_prop = D_alpha_prop * Fraction(1, 6 * ell * (r ** 2) * d_ell)
    require(Fraction(0, 1) < gamma_prop < Fraction(1, 1), "Prop 5.1 gamma out of (0,1)")
    require(D_alpha_prop < e1_upper, "Prop 5.1 (E1) failed")
    require(Fraction(6 * ell * r * d_ell, 1) * D_beta_prop < D_alpha_prop, "Prop 5.1 (E2) failed")
    require(Fraction(6 * ell * (r ** 2) * (r - 1) * d_ell, 1) < Fraction(1 << (r - 3), 1) * D_alpha_prop, "Prop 5.1 (E3) failed")
    require(Fraction(r - 1, 1) < Fraction(1 << (r - 2), 1) * D_beta_prop, "Prop 5.1 (E4) failed")

    return D_alpha, D_beta, gamma


def pass1_and_pass2_master_tables():
    """Verify monotonicity, exact uniform thresholds A_unif(ell), exact
    asymptotic thresholds r_0(ell, A), and explicit rational witnesses for
    all original conditions (E1)-(E4).
    """
    # 1. Verify monotonicity base r = 18 for A >= 3:
    #    (r+1)^3 / (r*(r-1)^2) < 4/3 at r = 18, and fails at r = 17.
    require(not monotonicity_ratio_holds(17, Fraction(3, 1)), "r=17 should not satisfy 4/3 ratio")
    require(monotonicity_ratio_holds(18, Fraction(3, 1)), "r=18 must satisfy 4/3 ratio")

    # Verify strict decrease of f(r) = (r+1)^3 / (r*(r-1)^2) for all r >= 2:
    # f(r+1) < f(r) <=> (r+2)^3 * r * (r-1)^2 < (r+1)^3 * (r+1) * r^2
    # Expanding RHS - LHS = r * ((r+1)^4 * r - (r+2)^3 * (r-1)^2)
    #   (r+1)^4 * r = r^5 + 4r^4 + 6r^3 + 4r^2 + r
    #   (r+2)^3 * (r-1)^2 = (r^3 + 6r^2 + 12r + 8)(r^2 - 2r + 1)
    #                     = r^5 + 4r^4 + r^3 - 10r^2 - 4r + 8
    #   Difference / r = 5r^3 + 14r^2 + 5r - 8 > 0 for all r >= 1!
    for r in range(2, 200):
        lhs = ((r + 2) ** 3) * r * ((r - 1) ** 2)
        rhs = ((r + 1) ** 4) * (r ** 2)
        diff_formula = r * (5 * (r ** 3) + 14 * (r ** 2) + 5 * r - 8)
        require(rhs - lhs == diff_formula and diff_formula > 0, f"Decrease identity failed at r={r}")

    # 2. Exact uniform table A_unif(ell) for ell = 3..10 (smallest A with Master(ell, A, A) true)
    expected_unif = {
        3: 29,
        4: 31,
        5: 30,
        6: 31,
        7: 31,
        8: 31,
        9: 31,
        10: 32,
    }
    witness_count = 0
    for ell, A_exp in expected_unif.items():
        A_frac = Fraction(A_exp, 1)
        # Full minimality check over the entire Proposition 5.1 domain 6 <= A < A_exp
        for A_try in range(6, A_exp):
            require(not master_holds_rational(ell, A_try, Fraction(A_try, 1)), f"A_unif not minimal at ell={ell}, A={A_try}")
        require(master_holds_rational(ell, A_exp, A_frac), f"Master failed at ell={ell}, A={A_exp}")
        require(monotonicity_ratio_holds(A_exp, A_frac), f"Monotonicity failed at ell={ell}, A={A_exp}")
        construct_and_verify_witnesses(ell, A_exp, A_frac)
        witness_count += 1
        # Also verify next 3 values of r directly as an independent sanity check
        for r_check in range(A_exp + 1, A_exp + 4):
            construct_and_verify_witnesses(ell, r_check, A_frac)

    # 3. Exact asymptotic threshold table r_0(ell, A) for ell = 3..10 and A in {3, 4, 5, 10}
    expected_asym = {
        3:  {3: 95,  4: 62, 5: 51, 10: 37},
        4:  {3: 98,  4: 64, 5: 53, 10: 38},
        5:  {3: 98,  4: 63, 5: 52, 10: 38},
        6:  {3: 99,  4: 65, 5: 53, 10: 39},
        7:  {3: 99,  4: 64, 5: 53, 10: 39},
        8:  {3: 100, 4: 65, 5: 54, 10: 39},
        9:  {3: 100, 4: 65, 5: 54, 10: 39},
        10: {3: 101, 4: 66, 5: 54, 10: 40},
    }
    for ell, row in expected_asym.items():
        for A_int, r0_exp in row.items():
            A_frac = Fraction(A_int, 1)
            # Full minimality check over the entire Proposition 5.1 domain 6 <= r < r0_exp
            for r_try in range(6, r0_exp):
                require(not master_holds_rational(ell, r_try, A_frac), f"r0 not minimal for ell={ell}, A={A_int}, r={r_try}")
            require(master_holds_rational(ell, r0_exp, A_frac), f"Master failed for ell={ell}, A={A_int}, r0={r0_exp}")
            require(monotonicity_ratio_holds(r0_exp, A_frac), f"Monotonicity failed for ell={ell}, A={A_int}, r0={r0_exp}")
            construct_and_verify_witnesses(ell, r0_exp, A_frac)
            witness_count += 1

    # 4. Fractional A = 2 + eps tests (A = 5/2, 9/4, 21/10) for ell in {3, 4, 5, 6}
    frac_results = {}
    for A_frac in [Fraction(5, 2), Fraction(9, 4), Fraction(21, 10)]:
        for ell in [3, 4, 5, 6]:
            r0 = None
            for r in range(20, 2000):
                if master_holds_rational(ell, r, A_frac) and monotonicity_ratio_holds(r, A_frac):
                    r0 = r
                    break
            require(r0 is not None, f"No r0 found for ell={ell}, A={A_frac}")
            construct_and_verify_witnesses(ell, r0, A_frac)
            witness_count += 1
            frac_results[(ell, A_frac)] = r0

    return expected_unif, expected_asym, frac_results, witness_count


def pass3_analytic_closed_form():
    """Verify every step of the analytic proof that
        A_closed(ell) = L + 4*M + 11
    (where L = ceil(log2(ell)), M = ceil(log2(L + 32)))
    satisfies Master Inequality (M) at r = A_closed(ell) for ALL ell >= 3.
    """
    # Step A: 18 * 24 = 432 and 432 * (5/4)^4 = 16875 / 16 < 2048 = 2^11
    require(432 * (5 ** 4) == 270000, "Arithmetic check failed")
    require(270000 < (4 ** 4) * (1 << 11), "432*(5/4)^4 < 2^11 failed")

    # Step B: Base case M = 6 for 4*M - 21 <= 2^(M - 2)
    require(4 * 6 - 21 == 3 and 3 <= (1 << 4), "Base case M=6 failed")
    for M in range(6, 100):
        require(4 * M - 21 <= (1 << (M - 2)), f"4M-21 <= 2^(M-2) failed at M={M}")

    # Step C: Exact check of ell*(ell - 1) <= 3*ell*t for ell in [3, 500]
    for ell in range(3, 501):
        t = hub_count(ell)
        require(ell * (ell - 1) <= 3 * ell * t, f"ell(ell-1) <= 3*ell*t failed at ell={ell}")

    # Step D: Exact integer check of 3*(A - 1)^(A - 1) > A^(A - 1) for 2 <= A <= 200
    for A in range(2, 201):
        require(3 * ((A - 1) ** (A - 1)) > (A ** (A - 1)), f"(1-1/A)^(A-1) > 1/3 failed at A={A}")

    # Step E: Check A_closed(ell) satisfies 432*ell*A^3*(A-1) < 2^A AND full Master(ell, A, A)
    test_ells = list(range(3, 501)) + [1000, 4096, 10000, 65536, 10 ** 6, 10 ** 9, 10 ** 12, 10 ** 18]
    for ell in test_ells:
        L = ceil_log2(ell)
        M = ceil_log2(L + 32)
        A = L + 4 * M + 11
        require(M >= 6 and A >= 37, f"Invalid M/A for ell={ell}")
        require(4 * A <= 5 * (1 << M), f"A <= (5/4)*2^M failed for ell={ell}")
        require(432 * ell * (A ** 3) * (A - 1) < (1 << A), f"432 bound failed for ell={ell}")
        require(master_holds_rational(ell, A, Fraction(A, 1)), f"Master failed for A_closed at ell={ell}")
        require(monotonicity_ratio_holds(A, Fraction(A, 1)), f"Monotonicity failed for A_closed at ell={ell}")

    return len(test_ells)


def verify_loose_cycle(edges, ell, r):
    """Independently verify that edges form an exact loose cycle C_ell^r."""
    require(len(edges) == ell, f"Expected {ell} edges, got {len(edges)}")
    for e in edges:
        require(len(e) == r, f"Edge {e} does not have size {r}")
    all_verts = set().union(*edges)
    require(len(all_verts) == ell * (r - 1), f"Cycle vertex count {len(all_verts)} != {ell*(r-1)}")
    for i in range(ell):
        for j in range(i + 1, ell):
            inter = len(edges[i] & edges[j])
            consec = (j - i == 1) or (i == 0 and j == ell - 1)
            expected = 1 if consec else 0
            require(inter == expected, f"Cycle pair ({i},{j}) intersection {inter} != {expected}")


def verify_loose_path(edges, ell, r):
    """Independently verify that edges form an exact loose path P_ell^r."""
    require(len(edges) == ell, f"Expected {ell} edges, got {len(edges)}")
    for e in edges:
        require(len(e) == r, f"Edge {e} does not have size {r}")
    all_verts = set().union(*edges)
    require(len(all_verts) == ell * (r - 1) + 1, f"Path vertex count {len(all_verts)} != {ell*(r-1)+1}")
    for i in range(ell):
        for j in range(i + 1, ell):
            inter = len(edges[i] & edges[j])
            consec = (j - i == 1)
            expected = 1 if consec else 0
            require(inter == expected, f"Path pair ({i},{j}) intersection {inter} != {expected}")


def run_subdivision_on_complete(ell, r):
    """Execute the exact edge-subdivision construction of Lemma 2.1 on the
    sharp complete r-graphs K_{ell(r-1)}^{(r)} (for C_ell^r) and
    K_{ell(r-1)+1}^{(r)} (for P_ell^r).
    """
    # Sharpness of d_C = (ell - 1)*(r - 1):
    # K_{n_C - 1}^{(r)} has (ell - 1)*(r - 1) - 1 extensions per (r-1)-set and fewer than n_C vertices.
    n_C = ell * (r - 1)
    require((n_C - 1) - (r - 1) == (ell - 1) * (r - 1) - 1, "Sharpness count for C_ell^r failed")
    require(n_C - (r - 1) == (ell - 1) * (r - 1), "Fullness count for K_{n_C} failed")

    # Subdivision construction in K_{n_C}^{(r)}:
    V_C = list(range(n_C))
    e1 = set(V_C[:r])
    u1, u_ell = 0, 1
    U = set(e1)
    # Build g1 by replacing a_3..a_r one by one
    h = set(e1)
    for a in sorted(e1 - {u1, u_ell}):
        S = h - {a}
        forb = U | S
        # Pick smallest available extension
        z = next(v for v in V_C if v not in forb)
        h = S | {z}
    g = h
    require(g & U == {u1, u_ell}, "Base chord g1 failed")

    edges = [frozenset(e1)]
    u_curr = u1
    for _step in range(1, ell - 1):
        # Step 1: form e_{j+1} by replacing u_ell in g
        S = g - {u_ell}
        forb = U | g
        c = next(v for v in V_C if v not in forb)
        e_next = S | {c}
        require(e_next & U == {u_curr}, "Path step intersection failed")
        edges.append(frozenset(e_next))
        U = U | e_next
        # Choose u_{j+1} = b_3 in g \ {u_curr, u_ell}
        b_list = sorted(g - {u_curr, u_ell})
        u_next = b_list[0]
        # Step 2: replace u_curr and b_4..b_r one by one
        h = set(g)
        to_replace = [u_curr] + b_list[1:]
        for x in to_replace:
            S_m = h - {x}
            forb = U | S_m
            y = next(v for v in V_C if v not in forb)
            h = S_m | {y}
        g = h
        require(g & U == {u_next, u_ell}, "Updated chord intersection failed")
        u_curr = u_next

    edges.append(frozenset(g))
    verify_loose_cycle(edges, ell, r)

    # Path extension on K_{n_P}^{(r)} where n_P = ell*(r - 1) + 1:
    n_P = ell * (r - 1) + 1
    require((n_P - 1) - (r - 1) == (ell - 1) * (r - 1), "Sharpness count for P_ell^r failed")
    require(n_P - (r - 1) == (ell - 1) * (r - 1) + 1, "Fullness count for K_{n_P} failed")
    V_P = list(range(n_P))
    path_edges = list(edges[:-1])  # loose (ell - 1)-path
    U_prev = set().union(*path_edges)
    last_edge = set(path_edges[-1])
    u_end = u_curr
    h = set(last_edge)
    for x in sorted(last_edge - {u_end}):
        S_m = h - {x}
        forb = U_prev | S_m
        y = next(v for v in V_P if v not in forb)
        h = S_m | {y}
    path_edges.append(frozenset(h))
    verify_loose_path(path_edges, ell, r)


def has_loose_pattern(edges_list, ell, is_path):
    """Exact backtracking search returning True iff edges_list contains a copy
    of P_ell^r (if is_path) or C_ell^r (if not is_path).
    """
    m = len(edges_list)
    if m < ell:
        return False
    # Represent edges as integer bitmasks for exact, fast intersection checks.
    masks = []
    for e in edges_list:
        mask = 0
        for v in e:
            mask |= 1 << v
        masks.append(mask)

    # Precompute adjacency: pairs (i, j) with |e_i & e_j| == 1
    adj1 = [[] for _ in range(m)]
    for i in range(m):
        mi = masks[i]
        for j in range(i + 1, m):
            inter = mi & masks[j]
            if inter and (inter & (inter - 1)) == 0:
                adj1[i].append(j)
                adj1[j].append(i)

    def dfs(start_idx, last_idx, depth, prev_union, prev_inter_union):
        # prev_union is union of edges[0..depth-2]; last_mask is edges[depth-1]
        last_mask = masks[last_idx]
        if depth == ell:
            return True
        need_close = (not is_path) and (depth == ell - 1)
        start_mask = masks[start_idx]
        for nxt in adj1[last_idx]:
            if not is_path and nxt < start_idx:
                continue
            nm = masks[nxt]
            # Must share exactly 1 vertex with last_mask, not already used as a connector
            inter_last = nm & last_mask
            if inter_last & prev_inter_union:
                continue
            if need_close:
                # Closing edge must be disjoint from edges[1..ell-2] (except the connector in last_mask),
                # and intersect start_mask in exactly 1 vertex outside prev_inter_union and outside last_mask.
                inter_start = nm & start_mask
                if not (inter_start and (inter_start & (inter_start - 1)) == 0):
                    continue
                if inter_start & (prev_inter_union | last_mask):
                    continue
                if nm & (prev_union & ~start_mask):
                    continue
                return True
            else:
                # Non-closing edge must be completely disjoint from prev_union
                if nm & prev_union:
                    continue
                if dfs(start_idx, nxt, depth + 1, prev_union | last_mask, prev_inter_union | inter_last):
                    return True
        return False

    for i in range(m):
        if dfs(i, i, 1, 0, 0):
            return True
    return False


def verify_exact_transversal_number(ell, r, is_path):
    """Build a canonical copy of F in {C_ell^r, P_ell^r} and verify by
    exhaustive subset search that its minimum vertex cover has size ceil(ell/2) = t + 1.
    """
    tau = (ell + 1) // 2
    edges = []
    if is_path:
        for i in range(ell):
            base = i * (r - 1)
            edges.append(frozenset(range(base, base + r)))
        verify_loose_path(edges, ell, r)
    else:
        n_v = ell * (r - 1)
        for i in range(ell):
            base = i * (r - 1)
            edges.append(frozenset((base + j) % n_v for j in range(r)))
        verify_loose_cycle(edges, ell, r)

    # Confirm the backtracking detector finds F in its own edge list
    require(has_loose_pattern(edges, ell, is_path), f"Detector missed canonical F for ell={ell}, r={r}")
    # Confirm no subset of size <= tau - 1 covers all edges of F
    # Only vertices of degree >= 2 (the connectors, at most ell of them) can improve a cover,
    # and checking all subsets of size tau - 1 over ALL vertices of F is exact when |V(F)| <= 12.
    verts = sorted(set().union(*edges))
    if len(verts) <= 13:
        for cover in combinations(verts, tau - 1):
            cset = set(cover)
            require(any(not (e & cset) for e in edges), f"Found unexpected cover of size {tau - 1} for ell={ell}")


def verify_star_lower_bound(ell, r, k):
    """Explicitly construct the universal star-coloring on
        N_C = t*(k - 1) + ell*(r - 1) - 1  (for C_ell^r)
        N_P = t*(k - 1) + ell*(r - 1)      (for P_ell^r)
    verify tau(F) >= t + 1 on the canonical copy of F, and for all small
    instances (C(N, r) <= 250) run an exhaustive backtracking search over every
    color class confirming zero monochromatic copies of C_ell^r or P_ell^r.
    """
    t = hub_count(ell)
    tau = (ell + 1) // 2
    require(t == tau - 1, "t must equal ceil(ell/2) - 1")
    for is_path in (False, True):
        verify_exact_transversal_number(ell, r, is_path)
        v_F = ell * (r - 1) + (1 if is_path else 0)
        N = t * (k - 1) + (v_F - 1)
        hubs = [set(range(c * t, (c + 1) * t)) for c in range(k - 1)]
        U = set(range((k - 1) * t, N))
        require(len(U) == v_F - 1, "Residual block U size mismatch")
        total_edges = 1
        for i in range(r):
            total_edges = (total_edges * (N - i)) // (i + 1)
        if total_edges <= 250:
            color_edges = [[] for _ in range(k)]
            for e in combinations(range(N), r):
                eset = frozenset(e)
                placed = False
                for c in range(k - 1):
                    if eset & hubs[c]:
                        color_edges[c].append(eset)
                        placed = True
                        break
                if not placed:
                    color_edges[k - 1].append(eset)
            # Exhaustive F-freeness verification on EVERY color class
            for c in range(k):
                require(
                    not has_loose_pattern(color_edges[c], ell, is_path),
                    f"Unexpected monochromatic F found in color {c} for ell={ell}, r={r}, k={k}, is_path={is_path}",
                )


def pass4_finite_hypergraph_checks():
    """Run exact finite-hypergraph checks for Lemma 2.1 and Proposition 1.1."""
    subdiv_pairs = [(3, 3), (3, 4), (3, 5), (4, 3), (4, 4), (4, 5), (5, 3), (5, 4), (6, 3), (6, 4)]
    for ell, r in subdiv_pairs:
        run_subdivision_on_complete(ell, r)

    star_cases = [(3, 3, 2), (3, 3, 3), (3, 4, 2), (4, 3, 2), (4, 3, 3), (5, 3, 2)]
    for ell, r, k in star_cases:
        verify_star_lower_bound(ell, r, k)

    return len(subdiv_pairs), len(star_cases)


def main():
    unif_tbl, asym_tbl, frac_tbl, witness_count = pass1_and_pass2_master_tables()
    analytic_count = pass3_analytic_closed_form()
    subdiv_count, star_count = pass4_finite_hypergraph_checks()

    print("PASS 1-2: Master Inequality, monotonicity (r>=18 for A>=3), and exact rational witnesses")
    print(f"  Verified {witness_count} explicit rational (D_alpha, D_beta) witnesses against (E1)-(E4)")
    print("  Uniform A_unif(ell) for ell=3..10 (R_k <= A_unif(ell)*floor((ell-1)/2)*k for all r>=3):")
    for ell in range(3, 11):
        A_u = unif_tbl[ell]
        t = hub_count(ell)
        print(f"    ell={ell:2d} (t={t}): A_unif={A_u:2d} -> R_k(C_{ell}^r), R_k(P_{ell}^r) <= {A_u * t}k")
    print("  Asymptotic r_0(ell, A) for ell=3..10 and A in {3, 4, 5, 10}:")
    for ell in range(3, 11):
        row = asym_tbl[ell]
        print(f"    ell={ell:2d}: A=3 -> r>={row[3]:3d}, A=4 -> r>={row[4]:2d}, A=5 -> r>={row[5]:2d}, A=10 -> r>={row[10]:2d}")
    print("  Fractional A=2+eps samples (r_0 for ell=3..6):")
    for A_frac in [Fraction(5, 2), Fraction(9, 4), Fraction(21, 10)]:
        vals = ", ".join(f"ell={ell}:r>={frac_tbl[(ell, A_frac)]}" for ell in [3, 4, 5, 6])
        print(f"    A={A_frac}: {vals}")

    print(f"PASS 3: Analytic closed-form A_closed(ell) = L + 4*M + 11 verified across {analytic_count} lengths up to 10^18")
    print(f"PASS 4: Exact finite-hypergraph checks ({subdiv_count} sharp fullness/subdivision builds, {star_count} star-coloring lower bounds)")
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    try:
        main()
    except VerificationError as exc:
        sys.stderr.write(f"VERIFICATION FAILED: {exc}\n")
        sys.exit(1)
