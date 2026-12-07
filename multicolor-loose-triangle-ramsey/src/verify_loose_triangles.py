#!/usr/bin/env python3
"""Exact rational/integer verification suite for multicolor loose triangle Ramsey bounds.

Checks:
  Pass 1: Exact Fraction verification of (1 + 1/(r-1))^(r-1) < 3 (r=2..200),
          all five rational certificates (A = 30, 10, 5, 4, 3) for (E1)-(E4b)
          plus Lemma 5.1 one-step ratio monotonicity, spot-checks up to r=300,
          and asymptotic (2 + eps)k certificates for eps in {1, 1/2, 1/4, 1/10}.
  Pass 2: Sharpness of Lemma 2.1 on K_{3r-4}^{(r)} vs K_{3r-3}^{(r)} (r=3,4)
          and exact peeling simulation on 200 pseudo-random C_3^r-free hypergraphs.
  Pass 3: Star-plus-clique lower bound R_k(C_3^r) >= k + 3r - 4 (r=3..6, k=2..5)
          and exact algebraic/binomial inequalities of Lemma 2.3 and Propositions 3.1 & 4.1.

Design constraints: exact int and fractions.Fraction only (no floats, no '/', no assert).
"""

from fractions import Fraction
import itertools
import math
import random
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION FAILURE: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def frac_div(a, b):
    """Exact Fraction quotient a / b without using the '/' operator."""
    check(b != 0, "Division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


# ---------------------------------------------------------------------------
# Pass 1: Exact rational certificates for (E1)-(E4b) and Lemma 5.1
# ---------------------------------------------------------------------------

def verify_E_at_r(A, r, alpha, beta, rho):
    """Verify (E1), (E2), (E3), (E4a), (E4b) at a specific integer r using exact Fractions."""
    one_minus_inv_A = Fraction(A.numerator - A.denominator, A.numerator)
    A_minus_1 = A - Fraction(1, 1)

    # (E1): (A - 1) * (1 - 1/A)^(r - 1) > r * alpha^r
    lhs1 = A_minus_1 * (one_minus_inv_A ** (r - 1))
    rhs1 = Fraction(r, 1) * (alpha ** r)
    if not (lhs1 > rhs1):
        return False, f"E1 failed at A={A}, r={r}"

    # (E2): 36 * r * (2r - 3) * beta^r < alpha^r
    lhs2 = Fraction(36 * r * (2 * r - 3), 1) * (beta ** r)
    rhs2 = alpha ** r
    if not (lhs2 < rhs2):
        return False, f"E2 failed at A={A}, r={r}"

    # (E3): 12 * r^2 * (r - 1) * (2r - 3) < 2^(r - 3) * alpha^r
    lhs3 = Fraction(12 * r * r * (r - 1) * (2 * r - 3), 1)
    rhs3 = Fraction(1 << (r - 3), 1) * (alpha ** r)
    if not (lhs3 < rhs3):
        return False, f"E3 failed at A={A}, r={r}"

    # (E4a): (r - 1) * rho^(r - 2) <= beta^r
    lhs4a = Fraction(r - 1, 1) * (rho ** (r - 2))
    rhs4a = beta ** r
    if not (lhs4a <= rhs4a):
        return False, f"E4a failed at A={A}, r={r}"

    # (E4b): (r + 2) * (1 - rho)^(r - 2) < alpha^r
    lhs4b = Fraction(r + 2, 1) * ((Fraction(1, 1) - rho) ** (r - 2))
    rhs4b = alpha ** r
    if not (lhs4b < rhs4b):
        return False, f"E4b failed at A={A}, r={r}"

    return True, "ok"


def verify_certificate(A, r0, alpha, beta, rho, label):
    """Verify Lemma 5.1 conditions (1) and (2) plus spot-checks for all r >= r0."""
    one = Fraction(1, 1)
    one_minus_inv_A = Fraction(A.numerator - A.denominator, A.numerator)
    check(Fraction(0, 1) < rho < beta < alpha < one_minus_inv_A,
          f"{label}: parameter ordering invalid")

    lam1 = frac_div(one_minus_inv_A, alpha)
    lam2 = frac_div(alpha, beta)
    lam3 = Fraction(2, 1) * alpha
    lam4a = frac_div(beta, rho)
    lam4b = frac_div(alpha, one - rho)

    check(lam1 > one and lam2 > one and lam3 > one and lam4a > one and lam4b > one,
          f"{label}: growth ratio <= 1")

    ok, msg = verify_E_at_r(A, r0, alpha, beta, rho)
    check(ok, f"{label}: base case {msg}")

    # Verify all five 1-step ratio conditions of Lemma 5.1 at r = r0
    check(Fraction(r0 + 1, r0) <= lam1, f"{label}: ratio 1 failed")
    check(Fraction((r0 + 1) * (2 * r0 - 1), r0 * (2 * r0 - 3)) <= lam2, f"{label}: ratio 2 failed")
    check(Fraction((r0 + 1) * (r0 + 1) * r0 * (2 * r0 - 1),
                   r0 * r0 * (r0 - 1) * (2 * r0 - 3)) <= lam3, f"{label}: ratio 3 failed")
    check(Fraction(r0, r0 - 1) <= lam4a, f"{label}: ratio 4a failed")
    check(Fraction(r0 + 3, r0 + 2) <= lam4b, f"{label}: ratio 4b failed")

    # Direct spot-checks across r0..r0+25 and large r
    spot_rs = list(range(r0, r0 + 26)) + [r for r in (100, 150, 200, 300) if r >= r0]
    for r in spot_rs:
        ok_r, msg_r = verify_E_at_r(A, r, alpha, beta, rho)
        check(ok_r, f"{label}: spot-check {msg_r}")
    return len(spot_rs)


def pass1_certificates():
    # 1a. Verify (1 + 1/(r-1))^(r-1) < 3 directly for 2 <= r <= 200
    for r in range(2, 201):
        val = Fraction(r, r - 1) ** (r - 1)
        check(val < Fraction(3, 1), f"(1+1/(r-1))^(r-1) >= 3 at r={r}")

    # 1b. Verify the five headline rational certificates of Theorems 1 & 2
    certs = [
        (Fraction(30, 1), 31, Fraction(93, 100), Fraction(23, 100), Fraction(9, 50), "Thm1 A=30, r>=31"),
        (Fraction(10, 1), 36, Fraction(43, 50), Fraction(29, 100), Fraction(6, 25), "Thm2 A=10, r>=36"),
        (Fraction(5, 1), 50, Fraction(19, 25), Fraction(9, 25), Fraction(31, 100), "Thm2 A=5, r>=50"),
        (Fraction(4, 1), 62, Fraction(71, 100), Fraction(39, 100), Fraction(7, 20), "Thm2 A=4, r>=62"),
        (Fraction(3, 1), 95, Fraction(16, 25), Fraction(43, 100), Fraction(2, 5), "Thm2 A=3, r>=95"),
    ]
    total_spots = 0
    for A, r0, alpha, beta, rho, label in certs:
        total_spots += verify_certificate(A, r0, alpha, beta, rho, label)

    # 1c. Verify Theorem 2 asymptotic (2 + eps)k construction for explicit rational eps values
    asymp_cases = [
        (Fraction(1, 1), 600),
        (Fraction(1, 2), 900),
        (Fraction(1, 4), 1600),
        (Fraction(1, 10), 4000),
    ]
    for eps, r0 in asymp_cases:
        A = Fraction(2, 1) + eps
        delta = frac_div(eps, Fraction(8, 1) * A)
        half = Fraction(1, 2)
        alpha = half + Fraction(3, 1) * delta
        beta = half + Fraction(2, 1) * delta
        rho = half + delta
        # Verify base + ratio monotonicity at r0 (no extra high-r power loops needed since r0 is large)
        one = Fraction(1, 1)
        one_minus_inv_A = Fraction(A.numerator - A.denominator, A.numerator)
        check(Fraction(0, 1) < rho < beta < alpha < one_minus_inv_A, f"Asymp ordering eps={eps}")
        ok, msg = verify_E_at_r(A, r0, alpha, beta, rho)
        check(ok, f"Asymp eps={eps} at r0={r0}: {msg}")
        lam1 = frac_div(one_minus_inv_A, alpha)
        lam2 = frac_div(alpha, beta)
        lam3 = Fraction(2, 1) * alpha
        lam4a = frac_div(beta, rho)
        lam4b = frac_div(alpha, one - rho)
        check(Fraction(r0 + 1, r0) <= lam1, f"Asymp ratio 1 eps={eps}")
        check(Fraction((r0 + 1) * (2 * r0 - 1), r0 * (2 * r0 - 3)) <= lam2, f"Asymp ratio 2 eps={eps}")
        check(Fraction((r0 + 1) * (r0 + 1) * r0 * (2 * r0 - 1),
                       r0 * r0 * (r0 - 1) * (2 * r0 - 3)) <= lam3, f"Asymp ratio 3 eps={eps}")
        check(Fraction(r0, r0 - 1) <= lam4a, f"Asymp ratio 4a eps={eps}")
        check(Fraction(r0 + 3, r0 + 2) <= lam4b, f"Asymp ratio 4b eps={eps}")

    print(
        f"PASS 1 (Certificates & Lemma 5.1): (1+1/(r-1))^(r-1)<3 verified (r=2..200); "
        f"5 headline certificates ({total_spots} exact r checks) and {len(asymp_cases)} "
        f"asymptotic (2+eps)k certificates verified."
    )


# ---------------------------------------------------------------------------
# Pass 2: Sharpness & finite peeling checks of Lemma 2.1
# ---------------------------------------------------------------------------

def has_loose_triangle(edges):
    """Exact check whether an r-graph edge list contains a loose triangle C_3^r."""
    edge_sets = [frozenset(e) for e in edges]
    m = len(edge_sets)
    for i in range(m):
        e1 = edge_sets[i]
        for j in range(i + 1, m):
            e2 = edge_sets[j]
            if len(e1 & e2) != 1:
                continue
            for k in range(j + 1, m):
                e3 = edge_sets[k]
                if len(e1 & e3) == 1 and len(e2 & e3) == 1 and len(e1 & e2 & e3) == 0:
                    return True
    return False


def peel_to_full_core(edges, r, d_min):
    """Peel sub-edges of codegree < d_min until remaining hypergraph is d_min-full."""
    cur = set(edges)
    while cur:
        counts = {}
        inc = {}
        for e in cur:
            for s in itertools.combinations(e, r - 1):
                counts[s] = counts.get(s, 0) + 1
                if s not in inc:
                    inc[s] = []
                inc[s].append(e)
        low = [s for s, c in counts.items() if c < d_min]
        if not low:
            break
        s0 = low[0]
        for e in inc[s0]:
            cur.discard(e)
    return cur


def shadow_of(edges, r):
    sh = set()
    for e in edges:
        for s in itertools.combinations(e, r - 1):
            sh.add(s)
    return sh


def pass2_lemma21():
    # 2a. Sharpness of (2r-2)-fullness on K_{3r-4}^{(r)} vs K_{3r-3}^{(r)} for r=3, 4
    for r in (3, 4):
        n_free = 3 * r - 4
        edges_free = list(itertools.combinations(range(n_free), r))
        check(not has_loose_triangle(edges_free), f"K_{n_free}^({r}) should be C3-free")
        # Every (r-1)-set has codegree 2r-3
        sh_free = shadow_of(edges_free, r)
        check(len(sh_free) == math.comb(n_free, r - 1), "Shadow size mismatch")
        core_free = peel_to_full_core(edges_free, r, 2 * r - 3)
        check(len(core_free) == len(edges_free), f"K_{n_free}^({r}) should be (2r-3)-full")
        core_empty = peel_to_full_core(edges_free, r, 2 * r - 2)
        check(len(core_empty) == 0, f"K_{n_free}^({r}) cannot have nonempty (2r-2)-full core")
        check((2 * r - 3) * len(sh_free) >= len(edges_free), "Shadow bound failed on K_{3r-4}")

        n_hit = 3 * r - 3
        edges_hit = list(itertools.combinations(range(n_hit), r))
        check(has_loose_triangle(edges_hit), f"K_{n_hit}^({r}) must contain C3")
        core_hit = peel_to_full_core(edges_hit, r, 2 * r - 2)
        check(len(core_hit) == len(edges_hit), f"K_{n_hit}^({r}) must be (2r-2)-full")

    # 2b. Simulate 200 deterministic pseudo-random maximal C_3^r-free hypergraphs (r=3, 4)
    rng = random.Random(20261203)
    runs = 0
    for r, n in ((3, 8), (3, 9), (4, 10), (4, 11)):
        all_edges = list(itertools.combinations(range(n), r))
        for _ in range(50):
            perm = list(all_edges)
            rng.shuffle(perm)
            # Greedily add edges keeping C_3^r-free
            kept = []
            kept_sets = []
            for e in perm:
                es = frozenset(e)
                # Check if es closes a loose triangle with two edges in kept_sets
                hit1 = [idx for idx, f in enumerate(kept_sets) if len(es & f) == 1]
                forms_c3 = False
                for a_i in range(len(hit1)):
                    f1 = kept_sets[hit1[a_i]]
                    for b_i in range(a_i + 1, len(hit1)):
                        f2 = kept_sets[hit1[b_i]]
                        if len(f1 & f2) == 1 and len(es & f1 & f2) == 0:
                            forms_c3 = True
                            break
                    if forms_c3:
                        break
                if not forms_c3:
                    kept.append(e)
                    kept_sets.append(es)
            sh = shadow_of(kept, r)
            check((2 * r - 3) * len(sh) >= len(kept),
                  f"Shadow bound failed on random C3-free ({r},{n})")
            core = peel_to_full_core(kept, r, 2 * r - 2)
            check(len(core) == 0,
                  f"Nonempty (2r-2)-full core in C3-free ({r},{n})")
            runs += 1

    print(
        f"PASS 2 (Lemma 2.1): (2r-2)-fullness sharpness verified on K_{{3r-4}} vs K_{{3r-3}} "
        f"(r=3,4); {runs} greedy maximal C_3^r-free hypergraphs verified."
    )


# ---------------------------------------------------------------------------
# Pass 3: Star-plus-clique lower bound & exact algebraic identities
# ---------------------------------------------------------------------------

def pass3_lower_bound_and_algebra():
    # 3a. Verify star-plus-clique k-coloring of K_{k + 3r - 5}^{(r)} for r=3..6, k=2..5
    lb_cases = 0
    exact_c3_cases = 0
    for r in range(3, 7):
        for k in range(2, 6):
            n = k + 3 * r - 5
            # Color edge e by min(e) if min(e) < k - 1, else color k - 1
            colors = [[] for _ in range(k)]
            total_edges = 0
            for e in itertools.combinations(range(n), r):
                m_v = e[0]
                c = m_v if m_v < k - 1 else (k - 1)
                colors[c].append(e)
                total_edges += 1
            check(total_edges == math.comb(n, r), "Edge count mismatch")

            # Colors 0..k-2 are stars centered at c (every edge contains c => no C_3^r)
            for c in range(k - 1):
                for e in colors[c]:
                    check(c in e, f"Color {c} not a star at r={r}, k={k}")
            # Color k-1 lies on vertices {k-1, ..., n-1}, count = 3r - 4 < 3r - 3 => no C_3^r
            rem_verts = set()
            for e in colors[k - 1]:
                rem_verts.update(e)
            check(len(rem_verts) <= 3 * r - 4,
                  f"Last color uses {len(rem_verts)} > 3r-4 vertices at r={r}, k={k}")

            # Exact C_3^r search on small instances
            if total_edges <= 150:
                for c in range(k):
                    check(not has_loose_triangle(colors[c]),
                          f"Exact C_3^r search found triangle at r={r}, k={k}, c={c}")
                exact_c3_cases += 1
            lb_cases += 1

    # 3b. Verify exact algebraic inequalities used in Lemma 2.3 and Propositions 3.1 & 4.1
    alg_checks = 0
    # Binomial ratio: C(x, s-1) / C(y, s-1) <= (x/y)^(s-1) for s-1 <= x <= y
    for s in range(2, 10):
        for y in range(s, 25):
            cy = math.comb(y, s - 1)
            for x in range(s - 1, y + 1):
                cx = math.comb(x, s - 1)
                check(cx * (y ** (s - 1)) <= cy * (x ** (s - 1)),
                      f"Binomial ratio failed for s={s}, x={x}, y={y}")
                alg_checks += 1
    # Rational bounds: (n-1)/(n(r-1)) >= 1/r and (n-2)/((n-1)(r-2)) >= 1/(r-1) for all n >= r >= 4
    for r in range(4, 50):
        for n in range(r, r + 30):
            check(Fraction(n - 1, n * (r - 1)) >= Fraction(1, r),
                  f"Deg bound 1 failed at r={r}, n={n}")
            check(Fraction(n - 2, (n - 1) * (r - 2)) >= Fraction(1, r - 1),
                  f"Deg bound 2 failed at r={r}, n={n}")
            alg_checks += 2

    print(
        f"PASS 3 (Lower Bound & Algebra): {lb_cases} star-plus-clique colorings "
        f"({exact_c3_cases} with exact C_3^r search) and {alg_checks} exact "
        f"binomial/rational inequalities verified."
    )


def main():
    pass1_certificates()
    pass2_lemma21()
    pass3_lower_bound_and_algebra()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
