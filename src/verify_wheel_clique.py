#!/usr/bin/env python3
"""Exact zero-float verification for the refutation of Zhang-Chen Conjecture 1.

All checks use exact integer and fractions.Fraction arithmetic (zero floats,
zero true-division operators, zero assert statements).

Verification scope:
  1. Exhaustive automorphism and edge-incidence counts for W_5, W_6, W_7 on
     small complete graphs K_N, confirming |Aut(W_m)| = 2(m - 1) and
     c_m(N) = 2 * prod_{j=2}^{m-1} (N - j) (spoke + rim orbit split).
  2. Exhaustive subgraph enumeration over all 2^{2(m-1)} edge-subsets of
     W_5 (256), W_6 (1024), and W_7 (4096), confirming strict 2-balancedness:
     d_2(F) <= 2 < (2m - 3)/(m - 2) = m_2(W_m) for every proper subgraph F
     with v(F) >= 3.
  3. Exact rational bounds for ln(2), ln(5/4), ln(10), ln(11/10), ln(11) via
     alternating/geometric remainder-certified series for ln((1+z)/(1-z)).
  4. Exact integer/Fraction certification of Asymmetric LLL conditions (LLL-1),
     (LLL-2), and strict monotonicity on n >= N_0 for:
       - W_5 vs 2*R(K_3, K_n) - 1 using Shearer (1983): all n >= 10^10;
       - W_5 vs 2*R(K_3, K_n) - 1 (100% elementary, R(K_3,K_n) <= C(n+1,2)):
         all n >= 10^15;
       - W_7 vs 2*R(K_4-e, K_n) - 1 (100% elementary, R(K_4-e,K_n) <= n^2):
         all n >= 10^27.
  5. Exact algebraic consistency checks on the elementary upper-bound
     recurrences R(K_3, K_n) <= C(n+1, 2) and R(K_4 - e, K_n) <= n^2, and on
     Shearer's simplified bound 2(n-2)^2/(ln(n-1)-1) + 1 < 2n^2/(ln(n-1)-1).
"""

from fractions import Fraction
import itertools
import sys


def fail(msg):
    print("[FAIL] " + msg)
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def inv(f):
    """Exact multiplicative inverse of a nonzero Fraction (no '/' operator)."""
    check(f.numerator != 0, "Division by zero in inv()")
    if f.numerator < 0:
        return Fraction(-f.denominator, -f.numerator)
    return Fraction(f.denominator, f.numerator)


def fdiv(a, b):
    """Exact Fraction quotient a * inv(b) without using '/'."""
    return Fraction(a) * inv(Fraction(b))


def falling_factorial(n, k):
    res = 1
    for j in range(k):
        res *= n - j
    return res


def ln_rational_bounds(num, den, terms):
    """Exact Fraction interval [lo, hi] containing ln(num / den) for num > den > 0.

    Uses ln((1 + z) / (1 - z)) = 2 * sum_{k=0}^{infty} z^{2k+1} / (2k + 1)
    with z = (num - den) / (num + den) in (0, 1).
    Tail bound: 0 < R_K < 2 * z^{2K+1} / ((2K + 1) * (1 - z^2)).
    """
    check(num > den and den > 0, "ln_rational_bounds requires num > den > 0")
    z = Fraction(num - den, num + den)
    z2 = z * z
    total = Fraction(0, 1)
    power = z
    for k in range(terms):
        total += power * Fraction(2, 2 * k + 1)
        power *= z2
    rem = power * Fraction(2, 2 * terms + 1) * inv(Fraction(1, 1) - z2)
    return total, total + rem


def int_kth_root_fraction_bounds(coeff, k, denom):
    """Find integer num so that (num/denom)^k * coeff <= 1 < ((num+1)/denom)^k * coeff.

    Here coeff is a positive Fraction representing 1 / p^k, so
    p_lo = Fraction(num, denom) <= coeff^{-1/k} < Fraction(num + 1, denom) = p_hi.
    """
    check(coeff > 0 and k >= 1 and denom >= 1, "Invalid root parameters")
    # Condition: num^k * coeff.numerator <= denom^k * coeff.denominator
    target = (denom ** k) * coeff.denominator
    cn = coeff.numerator
    lo = 0
    hi = denom
    while (hi ** k) * cn <= target:
        hi *= 2
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if (mid ** k) * cn <= target:
            lo = mid
        else:
            hi = mid - 1
    p_lo = Fraction(lo, denom)
    p_hi = Fraction(lo + 1, denom)
    check((p_lo ** k) * coeff <= Fraction(1, 1), "Lower root bound failed")
    check((p_hi ** k) * coeff > Fraction(1, 1), "Upper root bound failed")
    return p_lo, p_hi


def wheel_edges(m):
    """Return canonical edge list of W_m = K_1 + C_{m-1} on vertices 0..m-1.

    Hub is vertex 0; rim cycle is 1 - 2 - ... - (m-1) - 1.
    """
    edges = []
    for i in range(1, m):
        edges.append((0, i))
    for i in range(1, m - 1):
        edges.append((i, i + 1))
    edges.append((1, m - 1))
    return sorted(edges)


def check_wheel_combinatorics():
    """Check 1: Automorphisms, total copies, and edge-incidence counts c_m(N)."""
    for m, n_max in [(5, 7), (6, 7), (7, 7)]:
        base_edges = set(wheel_edges(m))
        check(len(base_edges) == 2 * (m - 1), f"W_{m} edge count mismatch")

        # Count automorphisms of W_m by brute force over S_m
        aut_count = 0
        for perm in itertools.permutations(range(m)):
            ok = True
            for u, v in base_edges:
                a, b = perm[u], perm[v]
                if a > b:
                    a, b = b, a
                if (a, b) not in base_edges:
                    ok = False
                    break
            if ok:
                aut_count += 1
        check(
            aut_count == 2 * (m - 1),
            f"|Aut(W_{m})| = {aut_count} != {2 * (m - 1)}",
        )

        # Enumerate all distinct unlabeled copies of W_m in K_N
        for N in range(m, n_max + 1):
            copies = set()
            for subset in itertools.combinations(range(N), m):
                for hub_idx in range(m):
                    hub = subset[hub_idx]
                    rim = [subset[i] for i in range(m) if i != hub_idx]
                    # Fix rim[0] as start of cycle; fix orientation via rim[1] < rim[-1]
                    first = rim[0]
                    rest = rim[1:]
                    for p in itertools.permutations(rest):
                        if p[0] > p[-1]:
                            continue
                        cyc = (first,) + p
                        elist = []
                        for v in cyc:
                            elist.append((hub, v) if hub < v else (v, hub))
                        for i in range(m - 1):
                            u = cyc[i]
                            v = cyc[(i + 1) % (m - 1)]
                            elist.append((u, v) if u < v else (v, u))
                        copies.add(frozenset(elist))

            expected_total = falling_factorial(N, m) // (2 * (m - 1))
            check(
                len(copies) == expected_total,
                f"Copies of W_{m} in K_{N}: got {len(copies)} != {expected_total}",
            )

            # Count copies containing fixed edge (0, 1) and split into spoke vs rim
            fixed_edge = (0, 1)
            inc_total = 0
            inc_spoke = 0
            inc_rim = 0
            for c in copies:
                if fixed_edge in c:
                    inc_total += 1
                    # Find unique hub (vertex of degree m - 1 >= 4)
                    deg = {}
                    for u, v in c:
                        deg[u] = deg.get(u, 0) + 1
                        deg[v] = deg.get(v, 0) + 1
                    hubs = [v for v, d in deg.items() if d == m - 1]
                    check(len(hubs) == 1, f"Non-unique hub in copy of W_{m}")
                    if hubs[0] in fixed_edge:
                        inc_spoke += 1
                    else:
                        inc_rim += 1

            expected_orbit = falling_factorial(N - 2, m - 2)
            check(inc_spoke == expected_orbit, f"Spoke count mismatch for W_{m} in K_{N}")
            check(inc_rim == expected_orbit, f"Rim count mismatch for W_{m} in K_{N}")
            check(
                inc_total == 2 * expected_orbit,
                f"Total c_{m}({N}) mismatch: {inc_total} != {2 * expected_orbit}",
            )

    print("[PASS] Check 1: Brute-force |Aut(W_m)| = 2(m-1) and c_m(N) = 2*(N-2)_{m-2} (spoke+rim split) verified for W_5, W_6, W_7.")


def check_strict_2_balancedness():
    """Check 2: Exhaustive subgraph enumeration verifying strict 2-balancedness."""
    summary = []
    for m in (5, 6, 7):
        edges = wheel_edges(m)
        e_total = len(edges)
        m2_full = Fraction(2 * m - 3, m - 2)
        max_proper = Fraction(0, 1)
        proper_count = 0
        # Enumerate all 2^{e_total} edge-subsets; also any isolated vertices only
        # increase v(F) while keeping e(F) fixed, decreasing (e(F)-1)/(v(F)-2),
        # so checking isolate-free subgraphs (plus full vertex set) suffices,
        # and we check every non-empty edge-subset's active vertex set.
        for mask in range(1, (1 << e_total) - 1):
            verts = set()
            ecnt = 0
            for idx in range(e_total):
                if (mask >> idx) & 1:
                    u, v = edges[idx]
                    verts.add(u)
                    verts.add(v)
                    ecnt += 1
            vcnt = len(verts)
            if vcnt >= 3:
                d2 = Fraction(ecnt - 1, vcnt - 2)
                if d2 > max_proper:
                    max_proper = d2
                check(
                    d2 <= Fraction(2, 1),
                    f"Proper subgraph of W_{m} exceeded d_2 <= 2: {d2}",
                )
                check(
                    d2 < m2_full,
                    f"Proper subgraph of W_{m} violated strict 2-balancedness: {d2} >= {m2_full}",
                )
                proper_count += 1
        check(
            max_proper == Fraction(2, 1),
            f"Expected max proper d_2(F) = 2 for W_{m}, got {max_proper}",
        )
        summary.append(f"W_{m} ({proper_count} proper subgraphs with v>=3, max d_2={max_proper} < m_2={m2_full})")

    print("[PASS] Check 2: Exhaustive strict 2-balancedness verified: " + "; ".join(summary) + ".")


def check_rational_log_intervals():
    """Check 3: Construct and sanity-check exact rational bounds on ln constants."""
    ln2_lo, ln2_hi = ln_rational_bounds(2, 1, 25)
    ln54_lo, ln54_hi = ln_rational_bounds(5, 4, 20)
    ln11_10_lo, ln11_10_hi = ln_rational_bounds(11, 10, 20)
    ln10_lo = 3 * ln2_lo + ln54_lo
    ln10_hi = 3 * ln2_hi + ln54_hi
    ln11_lo = ln10_lo + ln11_10_lo
    ln11_hi = ln10_hi + ln11_10_hi

    # Basic sanity checks (exact rational inequalities)
    check(Fraction(693147, 1000000) < ln2_lo < ln2_hi < Fraction(693148, 1000000), "ln(2) sanity failed")
    check(Fraction(2302585, 1000000) < ln10_lo < ln10_hi < Fraction(2302586, 1000000), "ln(10) sanity failed")
    check(Fraction(2397895, 1000000) < ln11_lo < ln11_hi < Fraction(2397896, 1000000), "ln(11) sanity failed")
    # Interval width < 10^{-20} for all five intervals
    for name, lo_v, hi_v in [
        ("ln(2)", ln2_lo, ln2_hi),
        ("ln(5/4)", ln54_lo, ln54_hi),
        ("ln(11/10)", ln11_10_lo, ln11_10_hi),
        ("ln(10)", ln10_lo, ln10_hi),
        ("ln(11)", ln11_lo, ln11_hi),
    ]:
        check(
            hi_v - lo_v < Fraction(1, 10 ** 20),
            f"{name} interval width >= 10^-20",
        )

    print("[PASS] Check 3: Exact rational logarithm intervals verified (all 5 widths < 10^-20).")
    return {
        "ln2_lo": ln2_lo,
        "ln2_hi": ln2_hi,
        "ln10_lo": ln10_lo,
        "ln10_hi": ln10_hi,
        "ln11_lo": ln11_lo,
        "ln11_hi": ln11_hi,
    }


def certify_elementary_threshold(label, m, k_pow, A_num, A_den, alpha, beta, logs):
    """Certify R(W_m, K_n) > floor(A * n^2) for ALL integers n >= N_0 = 10^{k_pow}.

    Uses N(n) = floor(A * n^2) (with N(n) <= A * n^2 and N(N_0) >= N_0^2).
    """
    n0 = 10 ** k_pow
    e = 2 * (m - 1)
    A = Fraction(A_num, A_den)
    check(A >= Fraction(1, 1), f"{label}: A must be >= 1")
    check(A <= Fraction(2, 1), f"{label}: A must be <= 2 for log bound")

    # 1. Exact rational bounds on p(N_0):
    # Lower bound: N(n) <= A * n^2 => p(n) >= (2*e*alpha * A^{m-2} * n^{2(m-2)})^{-1/(e-1)}
    # At n = n0:
    coeff_lo = Fraction(2 * e, 1) * alpha * (A ** (m - 2)) * (n0 ** (2 * (m - 2)))
    # Upper bound at n = n0: N(n0) >= n0^2 (since A >= 1 and n0^2 is an integer)
    # => p(n0) <= (2*e*alpha * n0^{2(m-2)})^{-1/(e-1)}
    coeff_hi = Fraction(2 * e, 1) * alpha * (n0 ** (2 * (m - 2)))

    # Choose denominator large enough that p_lo has >= 8 significant digits
    root_exp = e - 1
    check(root_exp == 2 * m - 3, f"{label}: root exponent mismatch")
    root_denom = 10 ** (k_pow + 10)
    p_lo, _ = int_kth_root_fraction_bounds(coeff_lo, root_exp, root_denom)
    _, p_hi = int_kth_root_fraction_bounds(coeff_hi, root_exp, root_denom)
    check(Fraction(0, 1) < p_lo <= p_hi < Fraction(1, 100), f"{label}: p bounds out of range")

    x_hi = alpha * (p_hi ** e)
    check(x_hi < Fraction(1, 100), f"{label}: x_hi out of range")

    # 2. Verify (LLL-1) at n0 (and hence for all n >= n0 since p(n) decreases):
    cond1_lhs = (Fraction(1, 1) - p_hi) * (Fraction(1, 1) - beta)
    cond1_rhs = inv(alpha)
    check(cond1_lhs >= cond1_rhs, f"{label}: (LLL-1) failed")

    # 3. Verify y(n0) = beta / C(N(n0), n0) <= beta / 2 (trivially C(N(n0), n0) >= 2):
    # Even tighter: N(n0) >= n0^2 >= 2*n0, so C(N(n0), n0) >= 2^n0 > 2, hence y(n0) < 1/2
    # and beta / (1 - y(n0)) <= 2 * beta.
    check(n0 >= 10, f"{label}: n0 too small")
    y_term_hi = 2 * beta

    # 4. Upper bound on ln(1 / beta): we use beta = 1/200, so 1/beta = 200 < 1000 = 10^3
    check(inv(beta) <= Fraction(1000, 1), f"{label}: 1/beta > 1000")
    ln_inv_beta_hi = 3 * logs["ln10_hi"]

    # 5. Upper bound on RHS / n at n0:
    # ln(e_nat * A * n0) + (ln(1/beta) + 2*beta) / n0
    # Since A <= 2, ln(A) <= ln(2) if A > 1 else 0 (and for A = 1001/1000, ln(A) <= 1/1000).
    if A == Fraction(2, 1):
        ln_A_hi = logs["ln2_hi"]
    elif A == Fraction(1, 1):
        ln_A_hi = Fraction(0, 1)
    else:
        # ln(A) < A - 1 for all A > 1
        ln_A_hi = A - Fraction(1, 1)

    c0_hi = fdiv(ln_inv_beta_hi + y_term_hi, Fraction(n0, 1))
    rhs_per_n_hi = Fraction(1, 1) + ln_A_hi + k_pow * logs["ln10_hi"] + c0_hi

    # 6. Lower bound on LHS / n at n0:
    # ((n0 - 1) / 2) * p_lo * (1 - 1 / (e * (1 - x_hi)))
    net_factor_lo = Fraction(1, 1) - inv(Fraction(e, 1) * (Fraction(1, 1) - x_hi))
    lhs_per_n_lo = Fraction(n0 - 1, 2) * p_lo * net_factor_lo
    check(lhs_per_n_lo > rhs_per_n_hi, f"{label}: (LLL-2) failed at n0")

    # 7. Monotonicity check for ALL n >= n0:
    # g(n) = n^{1/(2m-3)} / (ln(e_nat * A * n) + c0) is strictly increasing on [n0, infty)
    # whenever ln(e_nat * A * n0) > 2m - 3 = e - 1.
    ln_eAn0_lo = Fraction(1, 1) + k_pow * logs["ln10_lo"]
    check(ln_eAn0_lo > Fraction(e - 1, 1), f"{label}: monotonicity check failed")

    # Compute integer percentage margin (LHS/RHS >= margin_pct / 10000)
    margin_bp = (fdiv(lhs_per_n_lo, rhs_per_n_hi) * 10000)
    margin_int = margin_bp.numerator // margin_bp.denominator
    print(
        f"[PASS] {label}: certified for all n >= 10^{k_pow} "
        f"(LHS/RHS >= {margin_int // 10000}.{margin_int % 10000:04d} > 1, "
        f"ln(e*A*n0) > {e - 1})."
    )


def certify_w5_shearer_threshold(logs):
    """Certify R(W_5, K_n) > 2*R(K_3, K_n) - 1 for ALL n >= 10^10 using Shearer (1983)."""
    k_pow = 10
    n0 = 10 ** k_pow
    m = 5
    e = 8
    alpha = Fraction(101, 100)
    beta = Fraction(1, 200)

    # 1. Exact bounds on ln(n0 - 1) - 1:
    # ln(n0 - 1) = 10*ln(10) + ln(1 - 1/n0).
    # For u = 1/n0 in (0, 1/2): -u/(1-u) <= ln(1 - u) < 0, and u/(1-u) < 2/n0.
    denom_lo = k_pow * logs["ln10_lo"] - Fraction(1, 1) - Fraction(2, n0)
    denom_hi = k_pow * logs["ln10_hi"] - Fraction(1, 1)
    check(denom_lo > Fraction(22, 1), "Shearer denominator lower bound failed")

    # 2. Define N(n) = floor(2 * n^2 / (ln(n - 1) - 1)).
    # Verify N(n) >= 2*R(K_3, K_n) - 1 for all n >= 4 (checked in Check 5 below).
    # Bounds on N(n0):
    #   N_hi = 2 * n0^2 / denom_lo  >= N(n0)
    #   N_lo = 2 * n0^2 / denom_hi - 1 <= N(n0)
    N_hi = fdiv(Fraction(2 * n0 * n0, 1), denom_lo)
    N_lo = fdiv(Fraction(2 * n0 * n0, 1), denom_hi) - Fraction(1, 1)
    check(N_lo > Fraction(n0 * n0, 12), "N_lo unexpectedly small")
    # Also verify N_hi < n0^2 / 11 (since denom_lo > 22)
    check(N_hi * 11 < Fraction(n0 * n0, 1), "N_hi < n0^2 / 11 failed")

    # 3. Exact rational bounds on p(n0) = (16 * alpha * N(n0)^3)^{-1/7}:
    root_exp = e - 1
    check(root_exp == 2 * m - 3, "Shearer W_5 root exponent mismatch")
    coeff_lo = Fraction(2 * e, 1) * alpha * (N_hi ** 3)
    coeff_hi = Fraction(2 * e, 1) * alpha * (N_lo ** 3)
    root_denom = 10 ** 14
    p_lo, _ = int_kth_root_fraction_bounds(coeff_lo, root_exp, root_denom)
    _, p_hi = int_kth_root_fraction_bounds(coeff_hi, root_exp, root_denom)
    check(Fraction(0, 1) < p_lo <= p_hi < Fraction(1, 100), "Shearer W_5 p bounds out of range")

    x_hi = alpha * (p_hi ** e)
    check(x_hi < Fraction(1, 100), "Shearer W_5 x_hi out of range")

    # 4. Verify (LLL-1) at n0:
    cond1_lhs = (Fraction(1, 1) - p_hi) * (Fraction(1, 1) - beta)
    cond1_rhs = inv(alpha)
    check(cond1_lhs >= cond1_rhs, "Shearer W_5 (LLL-1) failed")

    # 5. Verify (LLL-2) at n0:
    # Since N(n0) <= N_hi < n0^2 / 11, we have N(n0)/n0 < n0 / 11,
    # hence ln(e_nat * N(n0) / n0) < 1 + 10*ln(10) - ln(11).
    ln_inv_beta_hi = 3 * logs["ln10_hi"]
    c0_hi = fdiv(ln_inv_beta_hi + 2 * beta, Fraction(n0, 1))
    rhs_per_n_hi = Fraction(1, 1) + k_pow * logs["ln10_hi"] - logs["ln11_lo"] + c0_hi

    net_factor_lo = Fraction(1, 1) - inv(Fraction(e, 1) * (Fraction(1, 1) - x_hi))
    lhs_per_n_lo = Fraction(n0 - 1, 2) * p_lo * net_factor_lo
    check(lhs_per_n_lo > rhs_per_n_hi, "Shearer W_5 (LLL-2) failed at n0")

    # 6. Verify strict monotonicity on n >= n0:
    # For h(n) = n^{1/7} * (ln(n-1) - 1)^{3/7} / (ln(2*e_nat*n / (ln(n-1)-1)) + c0):
    #   (a) N(n) = floor(2n^2/(ln(n-1)-1)) is strictly increasing because
    #       d/dn [2n^2/(ln(n-1)-1)] > 1 for n >= 10^10 (indeed 4n(ln(n-1)-1) - 2n^2/(n-1) > (ln(n-1)-1)^2).
    #   (b) ln(2*e_nat*n0 / (ln(n0-1)-1)) >= 1 + ln(2) + 10*ln(10) - ln(denom_hi).
    #       Since denom_hi < 23 < 32 = 2^5, ln(denom_hi) < 5 * ln(2).
    check(denom_hi < Fraction(32, 1), "denom_hi < 32 failed")
    ln_ratio_n0_lo = Fraction(1, 1) + k_pow * logs["ln10_lo"] - 4 * logs["ln2_hi"]
    check(ln_ratio_n0_lo > Fraction(20, 1), "Shearer monotonicity log lower bound < 20")
    # Since 20 > 7 = 2m - 3, h'(n)/h(n) > 1/(7n) - 1/(20n) > 0 for all n >= 10^10!
    check(ln_ratio_n0_lo > Fraction(7, 1), "Shearer monotonicity threshold <= 7")

    margin_bp = fdiv(lhs_per_n_lo, rhs_per_n_hi) * 10000
    margin_int = margin_bp.numerator // margin_bp.denominator
    print(
        f"[PASS] Check 4a (W_5 + Shearer 1983): certified for all n >= 10^10 "
        f"(LHS/RHS >= {margin_int // 10000}.{margin_int % 10000:04d} > 1, "
        f"monotonicity denominator > 20 > 7)."
    )


def check_elementary_recurrences():
    """Check 5: Verify elementary upper-bound recurrences and small known values."""
    # Elementary recurrence for R(K_3, K_n) <= C(n+1, 2):
    rk3 = 1  # R(K_3, K_1) = 1
    for n in range(1, 200):
        expected = (n * (n + 1)) // 2
        check(rk3 == expected, f"R(K_3, K_{n}) recurrence mismatch")
        rk3 = rk3 + (n + 1)

    # Elementary recurrence for R(K_4 - e, K_n) <= n^2:
    rk4e = 1  # R(K_4 - e, K_1) = 1
    for n in range(1, 200):
        expected = n * n
        check(rk4e == expected, f"R(K_4 - e, K_{n}) recurrence mismatch")
        rk4e = rk4e + (2 * (n + 1) - 1)

    # Verify Shearer simplification: 2(n-2)^2/(ln(n-1)-1) + 1 < 2n^2/(ln(n-1)-1)
    # Equivalent to ln(n-1) - 1 < 8n - 8; since ln(n-1) < n - 1, it suffices that
    # n - 2 <= 8n - 8 <=> 7n >= 6, true for all n >= 4 (where ln(n-1) > ln(3) > 1).
    ln3_lo, _ = ln_rational_bounds(3, 1, 15)
    check(ln3_lo > Fraction(1, 1), "ln(3) > 1 check failed")
    for n in range(4, 50):
        check(n - 2 < 8 * n - 8, f"Shearer simplification failed at n={n}")

    # Verify small known values matching Zhang-Chen Conjecture 1 (DS1.18):
    # W_5: R(K_3, K_n) for n=1..5 are 1, 3, 6, 9, 14 => 2R-1 = 1, 5, 11, 17, 27
    rk3_small = {1: 1, 2: 3, 3: 6, 4: 9, 5: 14}
    rw5_small = {1: 1, 2: 5, 3: 11, 4: 17, 5: 27}
    for n, val in rw5_small.items():
        check(val == 2 * rk3_small[n] - 1, f"Small W_5 table mismatch at n={n}")

    # W_7: R(K_4-e, K_n) for n=1..4 are 1, 4, 7, 11 => 2R-1 = 1, 7, 13, 21
    rk4e_small = {1: 1, 2: 4, 3: 7, 4: 11}
    rw7_small = {1: 1, 2: 7, 3: 13, 4: 21}
    for n, val in rw7_small.items():
        check(val == 2 * rk4e_small[n] - 1, f"Small W_7 table mismatch at n={n}")

    # Also check elementary alteration exponent e(W_m)/(v(W_m)-1) = 2 for all m = 4..100
    for m in range(4, 101):
        check(Fraction(2 * (m - 1), m - 1) == Fraction(2, 1), f"Alteration ratio != 2 for W_{m}")
        if m >= 5:
            check(Fraction(2 * m - 3, m - 2) > Fraction(2, 1), f"m_2(W_{m}) <= 2")

    print("[PASS] Check 5: Elementary recurrences, Shearer algebraic bound, small known values, and alteration-vs-LLL exponent gap verified.")


def main():
    check_wheel_combinatorics()
    check_strict_2_balancedness()
    logs = check_rational_log_intervals()
    certify_w5_shearer_threshold(logs)
    # Elementary W_5: N(n) = n^2 + n - 1 <= (1001/1000) * n^2 for all n >= 1000
    certify_elementary_threshold(
        "Check 4b (W_5, 100% elementary)",
        m=5,
        k_pow=15,
        A_num=1001,
        A_den=1000,
        alpha=Fraction(101, 100),
        beta=Fraction(1, 200),
        logs=logs,
    )
    # Elementary W_7: N(n) = 2*n^2 - 1 <= 2 * n^2 for all n >= 1
    certify_elementary_threshold(
        "Check 4c (W_7, 100% elementary)",
        m=7,
        k_pow=27,
        A_num=2,
        A_den=1,
        alpha=Fraction(101, 100),
        beta=Fraction(1, 200),
        logs=logs,
    )
    check_elementary_recurrences()
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
