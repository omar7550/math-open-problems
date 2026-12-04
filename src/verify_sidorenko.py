#!/usr/bin/env python3
"""
Exact zero-floating-point verification script for:
"On Sidorenko's Triangle-Graph Ramsey Conjecture: Join Closure,
Complete Multipartite Graphs, Andrasfai Hosts, and Dense Regimes"

Uses only the Python standard library with exact integer and Fraction arithmetic
(no floating-point literals, no true-division operators, no assert statements).
"""

from fractions import Fraction
from itertools import combinations, permutations
import math
import random
import sys


def fail(message: str) -> None:
    raise RuntimeError(f"VERIFICATION FAILED: {message}")


def check(condition: bool, message: str) -> None:
    if not condition:
        fail(message)


def exp_taylor_lower(q: Fraction, terms: int) -> Fraction:
    """Strict lower bound on exp(q) for q > 0 via truncated Taylor series."""
    total = Fraction(0, 1)
    term = Fraction(1, 1)
    for k in range(terms):
        total += term
        term = term * q * Fraction(1, k + 1)
    return total


def ln_rational_bounds(n: int, terms: int = 16) -> tuple[Fraction, Fraction]:
    """
    Return exact rational bounds (lo, hi) with lo < ln(n) < hi for integer n >= 2.

    Uses ln(n) = sum_{k=1}^{n-1} ln((k + 1) / k) and for each u = 1 / (2k + 1),
    ln((k + 1) / k) = 2 * sum_{j=0}^{infty} u^{2j+1} / (2j + 1).
    """
    check(n >= 2, f"ln_rational_bounds requires n >= 2, got {n}")
    lo = Fraction(0, 1)
    hi = Fraction(0, 1)
    for k in range(1, n):
        u = Fraction(1, 2 * k + 1)
        u2 = u * u
        partial = Fraction(0, 1)
        pow_u = u
        for j in range(terms):
            partial += pow_u * Fraction(1, 2 * j + 1)
            pow_u *= u2
        # Remainder sum_{j=terms}^{infty} u^{2j+1}/(2j+1) < pow_u / ((2*terms+1)*(1 - u^2))
        rem_upper = pow_u * Fraction(1, 2 * terms + 1) * Fraction(1, 1 - u2)
        lo += 2 * partial
        hi += 2 * (partial + rem_upper)
    check(lo < hi, f"Invalid ln bracket for n={n}")
    return lo, hi


def pass1_join_closure() -> None:
    """Pass 1: Theorem 1 (join closure) and Corollary 1.1 (complete multipartite)."""
    kst_checked = 0
    for m in range(2, 41):
        for t in range(2, m + 1):
            max_ep = (m * (m - t)) // 2
            for ep in range(0, max_ep + 1):
                e = t * m + ep
                N = t + m + e
                M = m + ep
                lhs = N * math.comb(e, t)
                rhs = (M - 1) * math.comb(N, t)
                check(lhs > rhs, f"KST failed at t={t}, m={m}, e'={ep}: {lhs} <= {rhs}")
                kst_checked += 1

    # Check exact algebraic identities in Subcase 2a (t=2) and Subcase 2b (3 <= t <= m <= 60)
    alg_checked = 0
    for m in range(3, 61):
        # t = 2 identity check
        for ep in range(0, (m * (m - 2)) // 2 + 1):
            e = 2 * m + ep
            N = 2 + m + e
            M = m + ep
            diff_t2 = e * (e - 1) - (M - 1) * (N - 1)
            check(diff_t2 == m * m + m + 1 - M, f"t=2 identity mismatch at m={m}, ep={ep}")
            check(diff_t2 > 0, f"t=2 positivity failed at m={m}, ep={ep}")

        for t in range(3, m + 1):
            # Step A: P(0) > 0 and P(x_max) > 0 in exact Fraction arithmetic
            x_max = Fraction(m * (m - t), 2)
            for label, x in (("0", Fraction(0, 1)), ("x_max", x_max)):
                e_val = t * m + x
                N_val = e_val + m + t
                M_val = m + x
                P_val = (m + 1) * (e_val - t + 1) * (N_val - t + 1) - (m + t) * N_val * M_val
                check(P_val > 0, f"P({label}) <= 0 at t={t}, m={m}: {P_val}")

            # Verify exact identities used for P(0) and P(x_max)
            e0 = t * m
            N0 = (t + 1) * m + t
            M0 = m
            P0_direct = (m + 1) * (e0 - t + 1) * (N0 - t + 1) - (m + t) * N0 * M0
            bracket_0 = (m * m - m - 1) * ((t + 1) * m + 1) - m * (m + t)
            bracket_expanded = (t + 1) * m ** 3 - (t + 1) * m ** 2 - (2 * t + 2) * m - 1
            bracket_factored = (t + 1) * m * (m - 2) * (m + 1) - 1
            check(
                bracket_0 == bracket_expanded == bracket_factored and bracket_factored > 0,
                f"P(0) bracket identity failed at t={t}, m={m}",
            )
            P0_factored = (t - 1) * bracket_0
            check(P0_direct == P0_factored and P0_direct > 0, f"P(0) identity failed at t={t}, m={m}")

            ex = Fraction(m * (m + t), 2)
            Nx = Fraction((m + 2) * (m + t), 2)
            Mx = Fraction(m * (m - t + 2), 2)
            check((m + 1) * ex - (m + t) * Mx == (t - 1) * ex, f"x_max identity 1 failed at t={t}, m={m}")
            check(Nx + ex == (m + 1) * (m + t), f"x_max identity 2 failed at t={t}, m={m}")
            Px_direct = (m + 1) * (ex - t + 1) * (Nx - t + 1) - (m + t) * Nx * Mx
            Px_factored = (t - 1) * (ex * Nx - (m + 1) * (Nx + ex) + (m + 1) * (t - 1))
            check(Px_direct == Px_factored and Px_direct > 0, f"P(x_max) identity failed at t={t}, m={m}")

            # Step B: verify inequality (4) and exact rational identities for t=3, 4, 5, and t>=6
            lhs_4 = Fraction(2, m * (m - t + 2)) + Fraction(2 * t * (t - 1) * (t - 2), 3 * (m + 1) ** 3)
            rhs_4 = Fraction(2 * t * (t - 1), m * (m + 2) * (m + t - 2))
            check(lhs_4 > rhs_4, f"Inequality (4) failed at t={t}, m={m}")
            if t == 3:
                diff_r = Fraction(2, m * (m - 1)) - Fraction(12, m * (m + 2) * (m + 1))
                form_r = Fraction(2 * (m * m - 3 * m + 8), m * (m - 1) * (m + 1) * (m + 2))
                check(diff_r == form_r and diff_r > 0, f"t=3 rational identity failed at m={m}")
            elif t == 4:
                diff_r = Fraction(2, m * (m - 2)) - Fraction(24, m * (m + 2) ** 2)
                form_r = Fraction(2 * ((m - 4) ** 2 + 12), m * (m - 2) * (m + 2) ** 2)
                check(diff_r == form_r and diff_r > 0, f"t=4 rational identity failed at m={m}")
            elif t == 5:
                diff_r = Fraction(2, m * (m - 3)) - Fraction(40, m * (m + 2) * (m + 3))
                form_r = Fraction(2 * (m * m - 15 * m + 66), m * (m - 3) * (m + 2) * (m + 3))
                check(diff_r == form_r and diff_r > 0, f"t=5 rational identity failed at m={m}")
            else:
                diff_r = Fraction(4, 3 * (m + 1) ** 3) - Fraction(1, m * (m + 2) * (m + 4))
                form_r = Fraction(
                    m ** 3 + 15 * m ** 2 + 23 * m - 3,
                    3 * (m + 1) ** 3 * m * (m + 2) * (m + 4),
                )
                check(diff_r == form_r and diff_r > 0, f"t>=6 rational identity failed at m={m}")
            alg_checked += 1

    # Corollary 1.1: verify edge-cap condition 2*e(K_{a_2,...,a_r}) <= m*(m - a_1) for a_1 >= 2
    mp_total = 0
    mp_cap_checked = 0
    for r in range(2, 6):
        # Generate all non-decreasing r-tuples in {1, ..., 8}
        def gen_tuples(length: int, start: int, prefix: list[int]):
            if length == 0:
                yield tuple(prefix)
                return
            for val in range(start, 9):
                prefix.append(val)
                yield from gen_tuples(length - 1, val, prefix)
                prefix.pop()

        for parts in gen_tuples(r, 1, []):
            a1 = parts[0]
            rest = parts[1:]
            m = sum(rest)
            two_e_prime = m * m - sum(a * a for a in rest)
            mp_total += 1
            if a1 >= 2:
                check(a1 <= m, f"Multipartite a1 > m for {parts}")
                check(two_e_prime <= m * (m - a1), f"Multipartite cap failed for {parts}")
                mp_cap_checked += 1

    check(mp_total == 1278 and mp_cap_checked == 784, f"Unexpected multipartite counts: {mp_total}, {mp_cap_checked}")
    print(
        f"PASS 1 OK: {kst_checked} exact KST inequalities, "
        f"{alg_checked} analytic step checks, {mp_cap_checked}/{mp_total} complete multipartite edge-cap checks (a1>=2)."
    )


def pass2_andrasfai_hosts() -> None:
    """Pass 2: Theorem 2 (universal Andrasfai hosts F_d and high-Delta bounds)."""
    # Structural checks for F_d, d = 1..12
    for d in range(1, 13):
        order = 3 * d - 1
        adj = [set() for _ in range(order)]
        for i in range(order):
            for step in range(d, 2 * d):
                adj[i].add((i + step) % order)

        # Verify symmetric, d-regular, triangle-free
        for i in range(order):
            check(i not in adj[i], f"Self-loop in F_{d} at {i}")
            check(len(adj[i]) == d, f"F_{d} not {d}-regular at {i}: deg={len(adj[i])}")
            for j in adj[i]:
                check(i in adj[j], f"F_{d} not symmetric at ({i}, {j})")
                if j > i:
                    check(adj[i].isdisjoint(adj[j]), f"Triangle in F_{d} on edge ({i}, {j})")

        # Verify every cyclic interval I_r of length d is independent
        for r in range(order):
            interval = [(r + q) % order for q in range(d)]
            for idx1 in range(d):
                for idx2 in range(idx1 + 1, d):
                    check(
                        interval[idx2] not in adj[interval[idx1]],
                        f"I_{r} not independent in F_{d}",
                    )

        # Verify R = {d, ..., 2d - 2} is independent and 4-set partition is exact for all 0 <= j <= d - 2
        R_idx = list(range(d, 2 * d - 1))
        for idx1 in range(len(R_idx)):
            for idx2 in range(idx1 + 1, len(R_idx)):
                check(R_idx[idx2] not in adj[R_idx[idx1]], f"R not independent in F_{d}")

        for j in range(0, d - 1):
            Aj_idx = list(range(j + 1, d))
            # Check {d + j} is non-adjacent in F_d to every element of Aj_idx
            for q in Aj_idx:
                check(q not in adj[d + j], f"F_{d} edge between d+j={d+j} and q={q}")
            pref_idx = list(range(d, d + j))
            Idj_idx = [(d + j + q) % order for q in range(d)]
            I2dj_idx = [(2 * d + j + q) % order for q in range(d)]
            combined = Aj_idx + pref_idx + Idj_idx + I2dj_idx
            check(
                len(combined) == order and len(set(combined)) == order,
                f"4-set partition failed for F_{d}, j={j}",
            )

    # Execute the constructive nested embedding on 600 deterministic instances across d = 1..12
    rng = random.Random(20261203)
    embedded_count = 0
    for d in range(1, 13):
        order = 3 * d - 1

        def is_edge_Fd(a: int, b: int) -> bool:
            diff = (a - b) % order
            return d <= diff <= 2 * d - 1

        for trial in range(50):
            n = rng.randint(4, 24)
            max_e = (n * (n - 1)) // 2
            if trial % 5 == 0:
                e = n  # edge-tight e = n
            elif trial % 5 == 1:
                e = min(max_e, n + 2)
            elif trial % 5 == 2:
                e = min(max_e, 2 * n)
            elif trial % 5 == 3:
                e = max_e  # complete graph
            else:
                e = rng.randint(n, max_e)

            all_pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
            if trial % 7 == 0 and n >= 6 and e == n:
                # Explicitly include disconnected graphs (e.g. two cycles)
                c1 = n // 2
                G_edges = [(i, (i + 1) % c1) for i in range(c1)]
                c2 = n - c1
                G_edges += [(c1 + i, c1 + (i + 1) % c2) for i in range(c2)]
            else:
                G_edges = rng.sample(all_pairs, e)

            adj_G = [set() for _ in range(n)]
            for u, v in G_edges:
                adj_G[u].add(v)
                adj_G[v].add(u)

            N = n + e
            if trial % 4 == 0:
                # Balanced blow-up
                q_bal, r_bal = divmod(N, order)
                t_weights = [q_bal + (1 if i < r_bal else 0) for i in range(order)]
            elif trial % 4 == 1:
                # Heavily skewed weights concentrated on a few classes
                t_weights = [0] * order
                chosen = rng.sample(range(order), min(order, max(2, d)))
                cuts = sorted([0] + [rng.randint(0, N) for _ in range(len(chosen) - 1)] + [N])
                for idx_c, cls in enumerate(chosen):
                    t_weights[cls] = cuts[idx_c + 1] - cuts[idx_c]
            else:
                cuts = sorted([0] + [rng.randint(0, N) for _ in range(order - 1)] + [N])
                t_weights = [cuts[i + 1] - cuts[i] for i in range(order)]

            check(sum(t_weights) == N, "Weight sum mismatch")
            interval_sums = [sum(t_weights[(r + q) % order] for q in range(d)) for r in range(order)]
            best_r = max(range(order), key=lambda r: interval_sums[r])
            t_rot = [t_weights[(best_r + q) % order] for q in range(order)]

            buckets = []
            vid = 0
            for q in range(order):
                buckets.append(list(range(vid, vid + t_rot[q])))
                vid += t_rot[q]
            class_of = {}
            for q in range(order):
                for hv in buckets[q]:
                    class_of[hv] = q

            alpha = sum(t_rot[:d])
            phi = {}
            if alpha >= n:
                I0_verts = [hv for q in range(d) for hv in buckets[q]]
                for u in range(n):
                    phi[u] = I0_verts[u]
            else:
                s = n - alpha
                acc = 0
                k = 0
                for cand_k in range(d - 1):
                    acc += t_rot[d + cand_k]
                    if acc >= s:
                        k = cand_k
                        break
                else:
                    fail(f"|R| < s for d={d}, n={n}, e={e}")

                P = [sum(t_rot[d : d + j]) for j in range(k + 1)]
                s_layers = [t_rot[d + j] for j in range(k)] + [s - P[k]]
                check(sum(s_layers) == s, "s_layers sum mismatch")

                order_G = sorted(range(n), key=lambda u: len(adj_G[u]))
                X_layers: list[list[int]] = [[] for _ in range(k + 1)]
                cursor = 0
                for j in range(k, -1, -1):
                    X_layers[j] = order_G[cursor : cursor + s_layers[j]]
                    cursor += s_layers[j]
                X_set = set(order_G[:s])

                for j in range(k + 1):
                    check(len(X_layers[j]) <= len(buckets[d + j]), "Bucket overflow in R")
                    for u, hv in zip(X_layers[j], buckets[d + j]):
                        phi[u] = hv

                assigned_G = set(X_set)
                U_layers: list[list[int]] = [[] for _ in range(k + 1)]
                for j in range(k, -1, -1):
                    nbrs = set()
                    for u in X_layers[j]:
                        for w in adj_G[u]:
                            if w not in assigned_G:
                                nbrs.add(w)
                    U_layers[j] = list(nbrs)
                    assigned_G.update(nbrs)
                U_rest = [u for u in range(n) if u not in assigned_G]

                used_H = set()
                for j in range(k, -1, -1):
                    Aj_pool = [hv for q in range(j + 1, d) for hv in buckets[q] if hv not in used_H]
                    check(len(U_layers[j]) <= len(Aj_pool), f"Pool shortfall at d={d}, j={j}")
                    for u, hv in zip(U_layers[j], Aj_pool):
                        phi[u] = hv
                        used_H.add(hv)

                I0_rem = [hv for q in range(d) for hv in buckets[q] if hv not in used_H]
                check(len(U_rest) == len(I0_rem), "I0 remainder size mismatch")
                for u, hv in zip(U_rest, I0_rem):
                    phi[u] = hv
                    used_H.add(hv)

            # Verify phi is injective and embeds G into complement(H)
            check(len(phi) == n and len(set(phi.values())) == n, "phi not injective")
            for u, v in G_edges:
                cu = class_of[phi[u]]
                cv = class_of[phi[v]]
                check(not is_edge_Fd(cu, cv), f"Edge collision in F_{d}: classes ({cu}, {cv})")
            embedded_count += 1

    # Check Theorem 2(3) high-Delta arithmetic threshold across 3 <= n <= 60
    delta_checked = 0
    for n in range(3, 61):
        for e in range(n, min(3 * n, (n * (n - 1)) // 2) + 1):
            for Delta in range(2, n):
                if 58 * Delta > 39 * e - 19 * n + 29:
                    lb = min(e, n - e + 2 * Delta - 1)
                    check(29 * lb > 10 * (n + e), f"High-Delta bound failed at n={n}, e={e}, Delta={Delta}")
                    delta_checked += 1

    print(
        f"PASS 2 OK: F_1..F_12 verified, {embedded_count} constructive embeddings verified, "
        f"{delta_checked} high-Delta threshold checks."
    )


def pass3_small_orders_and_lemma22() -> None:
    """Pass 3: Lemma 2.2 quadratic check and Theorem 3 exhaustive n <= 6 verification."""
    # Lemma 2.2 Case 2 quadratic check for 4 <= n <= 200
    quad_checked = 0
    for n in range(4, 201):
        delta_lo = (n + 2) // 2  # ceil((n + 1) / 2)
        for delta in range(delta_lo, n - 1):
            # 2 * Q(delta) = (n * delta + 2) * (n - delta) - 2 * (n - 1)^2
            two_Q = (n * delta + 2) * (n - delta) - 2 * (n - 1) * (n - 1)
            check(two_Q > 0, f"Lemma 2.2 quadratic failed at n={n}, delta={delta}: 2Q={two_Q}")
            quad_checked += 1

    # Verify C_13(1, 5) is 4-regular, triangle-free, and has alpha = 4
    N13 = 13
    paley_adj = [set() for _ in range(N13)]
    for i in range(N13):
        for step in (1, 5, 8, 12):
            paley_adj[i].add((i + step) % N13)
    for i in range(N13):
        check(len(paley_adj[i]) == 4, f"C_13(1,5) not 4-regular at {i}")
        for j in paley_adj[i]:
            if j > i:
                check(paley_adj[i].isdisjoint(paley_adj[j]), f"Triangle in C_13(1,5) on ({i}, {j})")

    ind5_count = 0
    for sub in combinations(range(N13), 5):
        if all(sub[b] not in paley_adj[sub[a]] for a in range(5) for b in range(a + 1, 5)):
            ind5_count += 1
    check(ind5_count == 0, f"C_13(1,5) has independent set of size 5 (count={ind5_count})")
    # Witness an independent set of size 4: {0, 2, 4, 6}? Check (0,2)=2,(0,4)=4,(0,6)=6,(2,4)=2,(2,6)=4,(4,6)=2
    ind4_witness = (0, 2, 4, 6)
    check(
        all(ind4_witness[b] not in paley_adj[ind4_witness[a]] for a in range(4) for b in range(a + 1, 4)),
        "Independent set witness of size 4 failed",
    )

    # Exhaustively enumerate all C(15, 7) = 6435 labeled (6, 7)-graphs
    pairs6 = list(combinations(range(6), 2))
    total_67 = 0
    mindeg2_count = 0
    connected_mindeg2 = 0
    iso_classes: set[tuple[tuple[int, int], ...]] = set()

    def canonical_form(edges: tuple[tuple[int, int], ...]) -> tuple[tuple[int, int], ...]:
        best = None
        for p in permutations(range(6)):
            mapped = tuple(sorted((min(p[u], p[v]), max(p[u], p[v])) for u, v in edges))
            if best is None or mapped < best:
                best = mapped
        check(best is not None, "Canonical form failed")
        return best

    for edges in combinations(pairs6, 7):
        total_67 += 1
        adj6 = [set() for _ in range(6)]
        for u, v in edges:
            adj6[u].add(v)
            adj6[v].add(u)
        if min(len(adj6[v]) for v in range(6)) < 2:
            continue
        mindeg2_count += 1
        seen = {0}
        stack = [0]
        while stack:
            cur = stack.pop()
            for nxt in adj6[cur]:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        check(len(seen) == 6, "Unexpected disconnected (6,7)-graph with delta >= 2")
        connected_mindeg2 += 1
        iso_classes.add(canonical_form(edges))

    check(total_67 == 6435, f"Expected 6435 (6,7)-graphs, got {total_67}")
    check(mindeg2_count == 990 and connected_mindeg2 == 990, f"Expected 990 delta>=2 graphs, got {mindeg2_count}")
    check(len(iso_classes) == 5, f"Expected 5 isomorphism classes, got {len(iso_classes)}")

    # Verify the exact 5 explicit graphs and embeddings listed in PAPER.md Section 5
    paper_graphs = [
        ("G1", ((0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (3, 5), (4, 5)), (0, 2, 4, 3, 6, 9)),
        ("G2", ((0, 1), (0, 2), (0, 3), (1, 2), (1, 4), (3, 5), (4, 5)), (0, 2, 4, 3, 5, 1)),
        ("G3", ((0, 1), (0, 2), (0, 3), (1, 2), (3, 4), (3, 5), (4, 5)), (0, 2, 4, 3, 1, 5)),
        ("G4", ((0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (2, 4), (3, 5)), (0, 2, 3, 4, 5, 6)),
        ("G5", ((0, 1), (0, 2), (0, 3), (1, 4), (2, 4), (3, 5), (4, 5)), (0, 2, 3, 4, 5, 1)),
    ]
    paper_canons = set()
    for name, edges, phi in paper_graphs:
        check(len(edges) == 7, f"{name} does not have 7 edges")
        check(len(phi) == 6 and len(set(phi)) == 6, f"{name} embedding not injective")
        check(all(0 <= v < N13 for v in phi), f"{name} embedding out of range")
        for u, v in edges:
            check(phi[v] not in paley_adj[phi[u]], f"{name} edge ({u},{v}) collides in C_13(1,5)")
        paper_canons.add(canonical_form(edges))

    check(paper_canons == iso_classes, "Paper's 5 graphs do not match exhaustive isomorphism classes")
    print(
        f"PASS 3 OK: {quad_checked} Lemma 2.2 checks, C_13(1,5) verified (alpha=4), "
        f"all {total_67} (6,7)-graphs enumerated ({connected_mindeg2} with delta>=2, 5 classes, all 5 embedded)."
    )


def pass4_dense_regimes() -> None:
    """Pass 4: Theorem 4 (dense general graphs via Shearer and dense bipartite graphs)."""
    # Exact rational Taylor checks used in Theorem 4(2)
    e3_lb = exp_taylor_lower(Fraction(3, 1), 15)
    check(e3_lb > 20, f"Expected exp(3) > 20, got lb={e3_lb}")

    e315_lb = exp_taylor_lower(Fraction(63, 20), 6)  # sum_{k=0}^{5} (63/20)^k / k!
    check(e315_lb == Fraction(2688942881, 128000000) and e315_lb > 21, f"Expected truncated exp(63/20) > 21, got {e315_lb}")

    e1_lb = exp_taylor_lower(Fraction(1, 1), 8)
    check(e1_lb > Fraction(19, 17), f"Expected e > 19/17, got lb={e1_lb}")

    # Verify Theorem 4(1) Shearer threshold lies strictly below C(n, 2) for all 4 <= n <= 100
    shearer_checked = 0
    for n in range(4, 101):
        d = n - 2
        ln_lo, _ = ln_rational_bounds(d, terms=14)
        # Lower bound on f(d) = (d * ln(d) - d + 1) / (d - 1)^2
        fd_lo = (d * ln_lo - d + 1) * Fraction(1, (d - 1) ** 2)
        check(fd_lo > 0, f"Shearer f({d}) lower bound non-positive")
        thresh_ub = Fraction(d, 1) * Fraction(1, fd_lo) - n
        max_edges = Fraction(n * (n - 1), 2)
        check(thresh_ub < max_edges, f"Shearer threshold >= C(n,2) at n={n}: {thresh_ub} >= {max_edges}")
        shearer_checked += 1

    # Verify Theorem 4(2) exact integer KST inequality for 21 <= a <= b <= 50
    bip_checked = 0
    for a in range(21, 51):
        ln_lo, ln_hi = ln_rational_bounds(a, terms=16)
        check(ln_lo > 3, f"Expected ln({a}) > 3, got lo={ln_lo}")
        for b in range(a, 51):
            # Compute the exact integer ceiling e = ceil(3*a*b / ln(a)) using rational brackets ln_lo < ln(a) < ln_hi:
            # ceil(3*a*b / ln_hi) <= ceil(3*a*b / ln(a)) <= ceil(3*a*b / ln_lo).
            num_ratio = Fraction(3 * a * b, 1) * Fraction(1, ln_hi)
            e_cand = (num_ratio.numerator + num_ratio.denominator - 1) // num_ratio.denominator
            # Verify the rational bracket pins down the exact integer ceiling (fall back to ln_lo if needed).
            if e_cand * ln_lo < 3 * a * b:
                num_ratio_lo = Fraction(3 * a * b, 1) * Fraction(1, ln_lo)
                e_cand = (num_ratio_lo.numerator + num_ratio_lo.denominator - 1) // num_ratio_lo.denominator
            check(e_cand <= a * b, f"Threshold exceeds ab at a={a}, b={b}")
            N = a + b + e_cand
            lhs = N * math.comb(e_cand, a)
            rhs = (b - 1) * math.comb(N, a)
            check(lhs > rhs, f"Bipartite KST failed at a={a}, b={b}, e={e_cand}")
            bip_checked += 1

    print(
        f"PASS 4 OK: rational Taylor bounds verified, {shearer_checked} Shearer thresholds (< C(n,2)), "
        f"{bip_checked} dense bipartite KST inequalities verified."
    )


def main() -> int:
    pass1_join_closure()
    pass2_andrasfai_hosts()
    pass3_small_orders_and_lemma22()
    pass4_dense_regimes()
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
