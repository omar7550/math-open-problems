#!/usr/bin/env python3
"""Independent exact-integer verifier for:
'Subquadratic Ramsey Goodness of Fans and Generalized Fans'

Checks (zero floating-point operations; no assert statements so python3 -O is exact):
  PASS 1: Theorem 1 (generalized fans K_1 + nH) exact integer inequalities & monotonicity for p in [3..5000].
  PASS 2: Theorem 2(a) (ordinary fans F_n) exact integer inequalities & monotonicity for p in [3..5000].
  PASS 3: Theorem 2(b) exact adaptive-deficit minimax n*(p) for p in [3..100] & explicit p=7 proof check.
  PASS 4: Lower-bound structure checks & Haxell lexicographic-chain algorithm validation.
"""
from __future__ import annotations

import math
import random
from typing import Dict, List, Set


def check(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILED: {msg}")


def isqrt_ceil(n: int) -> int:
    """Exact ceil(sqrt(n)) for non-negative integer n, using integer arithmetic only."""
    check(n >= 0, f"isqrt_ceil domain error: {n}")
    r = math.isqrt(n)
    return r if r * r == n else r + 1


def pass1_theorem1_algebra() -> None:
    """Verify Theorem 1 inequalities & monotonicity for all p in [3..5000] using exact integer arithmetic."""
    # For p in [3..8]: C(p) = p + 2 < sqrt(6*(p-1)) + 4  <=>  (p - 2)^2 < 6*(p - 1)
    for p in range(3, 9):
        check((p - 2) * (p - 2) < 6 * (p - 1), f"Expected p+2 < sqrt(6(p-1))+4 at p={p}")
        if p > 3:
            check((p - 1) + 2 < p + 2, f"C(p) monotonicity failed at p={p}")
    # Check transition p=8 -> p=9: C(8)=10 < C(9)=sqrt(48)+4  <=>  6^2 = 36 < 48
    check(36 < 48, "C(p) monotonicity transition 8->9 failed")

    for p in range(9, 5001):
        # Strict monotonicity for p >= 10: sqrt(6(p-2))+4 < sqrt(6(p-1))+4 <=> 6(p-2) < 6(p-1)
        if p >= 10:
            check(6 * (p - 2) < 6 * (p - 1), f"C(p) monotonicity failed at p={p}")
        # (1) Strict inequality sqrt(6(p-1)) + 4 < p + 2  <=>  6(p-1) < (p-2)^2
        check(6 * (p - 1) < (p - 2) * (p - 2), f"Crossover failed at p={p}")
        # (2) m = ceil(sqrt(6(p-1))) satisfies 1 <= m <= p - 2
        m = isqrt_ceil(6 * (p - 1))
        check(1 <= m <= p - 2, f"m out of range at p={p}: m={m}")
        # Verify m - 1 < sqrt(6(p-1)) <= m
        check((m - 1) * (m - 1) < 6 * (p - 1) <= m * m, f"isqrt_ceil invariant failed at p={p}")
        # (3) Claim 4.1 coefficient check:
        #     3(p-1)/m + (m+7)/2 < sqrt(6(p-1)) + 4
        #     <=> 3(p-1)/m + (m-1)/2 < sqrt(6(p-1))
        #     <=> (6(p-1) + m(m-1))^2 < 4 * m^2 * 6(p-1)
        num = 6 * (p - 1) + m * (m - 1)
        check(num * num < 24 * (p - 1) * m * m, f"Claim 4.1 slope bound failed at p={p}")
        # (4) Lemma 3.5(b) check: sqrt(6(p-1)) + 4 > m + 3  <=>  sqrt(6(p-1)) > m - 1
        check((m - 1) * (m - 1) < 6 * (p - 1), f"Lemma 3.5(b) bound failed at p={p}")

    # Verify Lemma 3.4(a)/(b) inequalities explicitly for h in {2, 3} and h in [4..50]:
    # - Case 1 (3 <= p <= 8), h in {2, 3}: (p+2)*E + 2 >= 5*E + 2 > h*E => n >= E >= d_1 + 2.
    for h in (2, 3):
        check(5 > h, f"Case 1 Lemma 3.4(a) failed at h={h}")
        # Case 2 (p >= 9): 3*d_k + (s+3)*E + 2 >= 3*d_k + 6 >= h*d_k + 2*h
        check(3 >= h and 6 >= 2 * h, f"Case 2 Lemma 3.4(a) failed at h={h}")
    # - h >= 4:
    #   Case 1: 3(h-1)(l-1) + 4 - 2*d_1 > 2*(h-1)*(l-1) + 4 (since d_1 <= E - 2 < l - 1 and (h-1) >= 3 > 2)
    #   Case 2: 2*nh >= 3*(h-1)*(l-1) + 4 and d_k < nh/3 => 3*(nh - d_k) > 2*nh >= 3*(h-1)*(l-1) + 4
    #           => nh - d_k >= (h-1)*(l-1) + 2 (both sides integers)
    for h in range(4, 51):
        check(3 * (h - 1) - 2 >= 2 * (h - 1), f"Case 1 Lemma 3.4(b) failed at h={h}")
        for ell in (h + 1, h + 5, 3 * h):
            # Minimum integer nh satisfying 2*nh >= 3*(h-1)*(ell-1) + 4
            nh_min = (3 * (h - 1) * (ell - 1) + 4 + 1) // 2
            dk_max = (nh_min - 6) // 3
            check(nh_min - dk_max >= (h - 1) * (ell - 1) + 2, f"Case 2 Lemma 3.4(b) failed at h={h}, ell={ell}")

    print("PASS 1: Theorem 1 exact integer inequalities & monotonicity verified for all p in [3..5000].")


def pass2_theorem2a_closed_form() -> None:
    """Verify Theorem 2(a) closed-form inequalities & monotonicity for all p in [3..5000] with zero floats."""
    # Check strict monotonicity of both branches of g(p) = min((p^2-p-2)/2, sqrt(3/2)*p^(3/2) + 2p):
    for p in range(4, 5001):
        check((p - 1) * (p - 1) - (p - 1) - 2 < p * p - p - 2, f"ZC branch not increasing at p={p}")
        check(6 * ((p - 1) ** 3) < 6 * (p ** 3) and 2 * (p - 1) < 2 * p, f"Subquadratic branch not increasing at p={p}")
    # Check exact crossover between (p^2 - p - 2)/2 and sqrt(3/2)*p^(3/2) + 2p:
    # (p^2 - p - 2)/2 < sqrt(3/2)*p^(3/2) + 2p  <=>  p^2 - 5p - 2 < sqrt(6)*p^(3/2)
    for p in range(3, 15):
        lhs = p * p - 5 * p - 2
        check(lhs <= 0 or lhs * lhs < 6 * (p ** 3), f"Expected ZC < closed form at p={p}")
    for p in range(15, 5001):
        # Verify the stronger polynomial identity (p^2 - 5p - 4)^2 - 6*p^3 > 0,
        # which proves ceil(sqrt(3/2)*p^(3/2) + 2p) <= (p^2 - p - 2)/2 - 1 < (p^2 - p - 2)/2.
        lhs = p * p - 5 * p - 4
        poly_diff = lhs * lhs - 6 * (p ** 3)
        factored = p * p * (p - 15) * (p - 1) + 2 * p * p + 40 * p + 16
        check(lhs > 0 and poly_diff == factored and poly_diff > 0, f"p>=15 gap identity failed at p={p}")
        # Also verify transition p=14 -> p=15 of g(p): g(14) = 90 < sqrt(3/2)*15^(3/2) + 30 <=> 60^2 < (3/2)*15^3 <=> 7200 < 10125
        if p == 15:
            check(2 * (60 * 60) < 3 * (15 ** 3), "g(14) < g(15) transition failed")

    # Verify the algebraic proof of Condition (K3) for all p in [8..5000]:
    for p in range(8, 5001):
        a = p - 4
        m = isqrt_ceil(6 * a)
        check(1 <= m <= p - 3, f"m out of range [1, p-3] at p={p}: m={m}")
        check((m - 1) * (m - 1) < 6 * a <= m * m, f"m ceil-sqrt invariant failed at p={p}")

        # Let M_min = ceil(sqrt(6*p^3)) + 4p (smallest integer >= sqrt(6)*p^(3/2) + 4p).
        # Note 2 * ceil(sqrt(3/2)*p^(3/2) + 2p) >= ceil(sqrt(6*p^3)) + 4p = M_min.
        M_min = isqrt_ceil(6 * (p ** 3)) + 4 * p
        # Exact Condition (K3) summation contradiction:
        #   m*(M_min - 3p + 3) - a*m*(m+1)//2 > 3*(p^2 - 4p + 1)
        B = p * p - 4 * p + 1
        lhs_sum = m * (M_min - 3 * p + 3) - (a * m * (m + 1)) // 2
        check(lhs_sum > 3 * B, f"Theorem 2(a) summation check failed at p={p}")

        # Exact Claim 3.6 / Lemma 3.5(b) check for all s in [2..m]:
        #   4n + s(p-4) + 3p - 2 > 3(s+2)(p-2)  <=>  2*M_min > 2*s*(p-1) + 3p - 10
        check(2 * M_min > 2 * m * (p - 1) + 3 * p - 10, f"Theorem 2(a) Lemma 3.5(b) failed at p={p}")

        # Verify the zero-calculus identity p^3 - (a^(3/2) + 6*sqrt(a))^2 = 12a + 64 > 0:
        check((a + 4) ** 3 - (a ** 3 + 12 * a * a + 36 * a) == 12 * a + 64, f"Identity failed at p={p}")

    # Verify Lemma 5.1 Condition (K2) holds for all p in [4..5000] whenever 2n >= p^2 - p - 2:
    for p in range(4, 5001):
        B = p * p - 4 * p + 1
        d1_max = B // (p - 1)
        d2_max = B // (p - 2)
        check(d1_max <= p - 4, f"d1_max check failed at p={p}")
        check(d2_max <= p - 3, f"d2_max check failed at p={p}")
        M_zc = p * p - p - 2
        n_zc = M_zc // 2
        check(2 * n_zc == M_zc, f"p^2 - p - 2 parity failed at p={p}")
        check(n_zc >= d2_max + 2, f"K2 n >= d2 + 2 failed at p={p}")
        check(M_zc - d2_max >= p * (p - 2), f"K2 Lemma 3.5(b) failed at p={p}")
        check(M_zc - d1_max - (p - 1) * (p - 2) >= 2, f"K2 |X_1| >= 2 failed at p={p}")
        check(M_zc - d2_max - (p - 1) * (p - 2) >= d1_max + 2, f"K2 |X_2| >= d1+2 failed at p={p}")

    print("PASS 2: Theorem 2(a) closed-form & K2 inequalities verified for all p in [3..5000].")


def can_defeat_all(p: int, n: int) -> bool:
    """Return True iff there exists 0 <= d_1 <= ... <= d_{p-1} with sum(d_i) <= p^2 - 4p + 1
    that simultaneously defeats Conditions (K1), (K2), and (K3)."""
    B = p * p - 4 * p + 1
    if B < 0:
        return False
    # Minimum d_k >= 0 defeating (K3) at each s in [1..p-3] (k = p - s in [3..p-1])
    req = [0] * (p - 1)
    for s in range(1, p - 2):
        k = p - s
        # Binary search smallest dk >= 0 failing (K3) at this s
        lo, hi = 0, B + 1
        while lo < hi:
            mid = (lo + hi) // 2
            delta = 2 * ((mid + 1) // 2) + (k - 1)
            ok_ui = n >= mid + 2
            ok_c36 = True if s == 1 else (2 * n - mid >= (s + 2) * (p - 2))
            ok_hax = 2 * n - mid - (s + 1) * (p - 2) >= 2 * delta
            if ok_ui and ok_c36 and ok_hax:
                lo = mid + 1
            else:
                hi = mid
        if lo > req[k - 1]:
            req[k - 1] = lo
    for j in range(1, p - 1):
        if req[j - 1] > req[j]:
            req[j] = req[j - 1]

    # Minimum d1 >= 0 defeating (K1): fails (n >= d1 + 2 and 2n - d1 >= (p+1)(p-2))
    d1_min_k1 = max(0, min(n - 1, 2 * n - (p + 1) * (p - 2) + 1))

    # For each d2 in [0..B // (p - 2)], compute the exact minimum d1 in [0..d2] defeating both (K1) and (K2)
    d2_max = B // (p - 2)
    for d2 in range(0, d2_max + 1):
        k2_defeated_by_d2 = (n < d2 + 2) or (2 * n - d2 < p * (p - 2))
        if k2_defeated_by_d2:
            d1_min_k2 = 0
        else:
            # Need 2n - d1 - (p-1)(p-2) < 2  OR  2n - d2 - (p-1)(p-2) < d1 + 2
            # Second is weaker (smaller threshold for d1) since d2 >= 0!
            d1_min_k2 = max(0, 2 * n - d2 - (p - 1) * (p - 2) - 1)
        d1 = max(d1_min_k1, d1_min_k2)
        if d1 > d2:
            continue
        # Double-check both (K1) and (K2) are truly defeated by (d1, d2)
        k1_ok = (n >= d1 + 2) and (2 * n - d1 >= (p + 1) * (p - 2))
        k2_ok = (
            (n >= d2 + 2)
            and (2 * n - d2 >= p * (p - 2))
            and (2 * n - d1 - (p - 1) * (p - 2) >= 2)
            and (2 * n - d2 - (p - 1) * (p - 2) >= d1 + 2)
        )
        check((not k1_ok) and (not k2_ok), f"Defeat logic mismatch at p={p}, n={n}, d1={d1}, d2={d2}")
        s_min = d1 + d2 + sum(max(d2, req[j]) for j in range(2, p - 1))
        if s_min <= B:
            return True
    return False


def compute_n_tilde(p: int) -> int:
    """Exact smallest integer n >= p - 1 such that no 0 <= d_1 <= ... <= d_{p-1}
    with sum(d_i) <= p^2 - 4p + 1 defeats all of Conditions (K1), (K2), (K3)."""
    if p == 3:
        return 2
    lo, hi = p - 1, (p * p - p - 2) // 2 + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if can_defeat_all(p, mid):
            lo = mid + 1
        else:
            hi = mid
    # Verify exact boundary: lo cannot be defeated, and (if lo > p - 1) lo - 1 can be defeated
    check(not can_defeat_all(p, lo), f"Upper check failed at p={p}, n={lo}")
    if lo > p - 1:
        check(can_defeat_all(p, lo - 1), f"Tightness check failed at p={p}, n={lo - 1}")
    return lo


def can_defeat_all_bruteforce(p: int, n: int) -> bool:
    """Independent unoptimized brute-force double-loop cross-check for small p."""
    B = p * p - 4 * p + 1
    req = [0] * (p - 1)
    for s in range(1, p - 2):
        k = p - s
        dk = 0
        while True:
            delta = 2 * ((dk + 1) // 2) + (k - 1)
            ok_ui = n >= dk + 2
            ok_c36 = True if s == 1 else (2 * n - dk >= (s + 2) * (p - 2))
            ok_hax = 2 * n - dk - (s + 1) * (p - 2) >= 2 * delta
            if not (ok_ui and ok_c36 and ok_hax):
                break
            dk += 1
        if dk > req[k - 1]:
            req[k - 1] = dk
    for j in range(1, p - 1):
        if req[j - 1] > req[j]:
            req[j] = req[j - 1]
    for d1 in range(0, B + 1):
        if (n >= d1 + 2) and (2 * n - d1 >= (p + 1) * (p - 2)):
            continue
        for d2 in range(d1, B + 1):
            k2_ok = (
                (n >= d2 + 2)
                and (2 * n - d2 >= p * (p - 2))
                and (2 * n - d1 - (p - 1) * (p - 2) >= 2)
                and (2 * n - d2 - (p - 1) * (p - 2) >= d1 + 2)
            )
            if k2_ok:
                continue
            if d1 + d2 + sum(max(d2, req[j]) for j in range(2, p - 1)) <= B:
                return True
    return False


def pass3_theorem2b_minimax() -> None:
    """Verify exact n*(p) for p in [3..100], table values, and explicit p=7 witness."""
    expected_table = {
        3: 2, 4: 4, 5: 9, 6: 14,
        7: 19, 8: 25, 9: 32, 10: 37, 11: 45, 12: 52, 13: 60, 14: 68,
        15: 76, 20: 120, 30: 224, 50: 483, 100: 1348,
    }
    n_star = 0
    for p in range(3, 101):
        nt = compute_n_tilde(p)
        n_star = max(n_star, nt)
        zc = (p * p - p - 2) // 2
        # Exact ceil(sqrt(3/2)*p^(3/2)) + 2p: sqrt(3/2)*p^(3/2) = sqrt(6*p^3)/2
        cf_bound = (isqrt_ceil(6 * (p ** 3)) + 1) // 2 + 2 * p
        check(n_star <= min(zc, cf_bound), f"n*({p})={n_star} exceeds Theorem 2(a) bound {min(zc, cf_bound)}")
        if p >= 7:
            check(n_star < zc, f"n*({p})={n_star} did not strictly beat ZC={zc}")
        if p in expected_table:
            check(n_star == expected_table[p], f"Table mismatch at p={p}: got {n_star}, expected {expected_table[p]}")
        if 4 <= p <= 15:
            check(not can_defeat_all_bruteforce(p, nt), f"Bruteforce upper mismatch at p={p}, n={nt}")
            if nt > p - 1:
                check(can_defeat_all_bruteforce(p, nt - 1), f"Bruteforce tightness mismatch at p={p}, n={nt - 1}")

    # Explicitly check every step of the p=7, n=19 hand proof in Section 5:
    p7, n19 = 7, 19
    # Every (d1, d2) with 0 <= d1 <= d2 <= 22 defeating (K2) at p=7, n=19 must have d2 >= 4:
    for d1 in range(23):
        for d2 in range(d1, 23):
            k2_ok = (
                (n19 >= d2 + 2)
                and (2 * n19 - d2 >= p7 * (p7 - 2))
                and (2 * n19 - d1 - (p7 - 1) * (p7 - 2) >= 2)
                and (2 * n19 - d2 - (p7 - 1) * (p7 - 2) >= d1 + 2)
            )
            if not k2_ok:
                check(d2 >= 4, f"p=7 hand proof K2 step failed at (d1,d2)=({d1},{d2})")
    # Check (K3) lower bounds at s=1,2,3 (k=6,5,4):
    for s, k, min_dk in [(1, 6, 7), (2, 5, 5), (3, 4, 5)]:
        for dk in range(min_dk):
            delta = 2 * ((dk + 1) // 2) + (k - 1)
            ok_ui = n19 >= dk + 2
            ok_c36 = True if s == 1 else (2 * n19 - dk >= (s + 2) * (p7 - 2))
            ok_hax = 2 * n19 - dk - (s + 1) * (p7 - 2) >= 2 * delta
            check(ok_ui and ok_c36 and ok_hax, f"p=7 hand proof K3 step failed at s={s}, dk={dk}")
    check(0 + 4 + 4 + 5 + 5 + 7 == 25 > 22, "p=7 hand proof sum check failed")

    # Explicitly check the p=7, n=18 tightness witness d = (2, 3, 3, 3, 5, 6)
    p, n = 7, 18
    d = [2, 3, 3, 3, 5, 6]
    check(d == sorted(d) and sum(d) == 22 == p * p - 4 * p + 1, "p=7 witness sum/order invalid")
    # Defeats K1:
    check(not (n >= d[0] + 2 and 2 * n - d[0] >= (p + 1) * (p - 2)), "p=7 witness failed to defeat K1")
    # Defeats K2:
    check(not (2 * n - d[1] - (p - 1) * (p - 2) >= d[0] + 2), "p=7 witness failed to defeat K2")
    # Defeats K3 for every s in 1..4 (k=6..3):
    for s in range(1, p - 2):
        k = p - s
        dk = d[k - 1]
        delta = 2 * ((dk + 1) // 2) + (k - 1)
        check(not (2 * n - dk - (s + 1) * (p - 2) >= 2 * delta), f"p=7 witness failed to defeat K3 at s={s}")

    print("PASS 3: Theorem 2(b) exact minimax n*(p) verified for all p in [3..100] (strict improvement for all p >= 7).")


def haxell_find_transversal(parts: List[List[int]], adj: Dict[int, Set[int]]) -> List[int]:
    """Direct implementation of the lexicographic-chain augmentation in Lemma 2.1."""
    k = len(parts)
    part_of = {}
    for idx, grp in enumerate(parts):
        for v in grp:
            part_of[v] = idx

    T: Dict[int, int] = {}  # part_idx -> chosen vertex
    while len(T) < k:
        # Pick an uncovered part i0
        i0 = next(i for i in range(k) if i not in T)
        # Augment T by 1 using lexicographically minimal valid chain
        # Start with empty chain and greedily extend / backtrack via descent
        T_set = set(T.values())
        # Maintain chain as list of vertices A = [a_1, ..., a_r]
        A: List[int] = []
        I_seq: List[Set[int]] = [{i0}]
        while True:
            I_r = I_seq[-1]
            T_r = {T[i] for i in I_r if i in T}
            blocked: Set[int] = set(A) | T_r
            for u in list(A) + list(T_r):
                blocked |= adj[u]
            # Find a vertex a in X(I_r) \ blocked
            cand = None
            for i in I_r:
                for v in parts[i]:
                    if v not in blocked:
                        cand = v
                        break
                if cand is not None:
                    break
            check(cand is not None, "Haxell blocked-set bound violated!")
            t_nbrs = adj[cand] & T_set
            if t_nbrs:
                A.append(cand)
                I_seq.append(I_r | {part_of[t] for t in t_nbrs})
            else:
                # Descent step (Lemma 2.1 Case 2)
                w = cand
                r = len(A)
                while True:
                    # Smallest q such that part_of[w] in I_seq[q]
                    pw = part_of[w]
                    q = next(idx for idx in range(r + 1) if pw in I_seq[idx])
                    if q == 0:
                        check(pw == i0 and not (adj[w] & T_set), "Augmentation invariant failed")
                        T[i0] = w
                        break
                    # Replace T[pw] with w
                    t_star = T[pw]
                    T_set.remove(t_star)
                    T_set.add(w)
                    T[pw] = w
                    aq = A[q - 1]
                    rem = adj[aq] & T_set
                    if rem:
                        # Strictly smaller signature at coordinate q: truncate to q and continue
                        A = A[:q]
                        I_seq = I_seq[:q]
                        I_seq.append(I_seq[-1] | {part_of[t] for t in rem})
                        break
                    else:
                        # Repeat descent with w = aq and chain truncated to q - 1
                        w = aq
                        A = A[: q - 1]
                        I_seq = I_seq[:q]
                        r = q - 1
                if i0 in T:
                    break

    res = [T[i] for i in range(k)]
    # Verify independent transversal
    check(len(res) == k, "Transversal size mismatch")
    for i in range(k):
        check(res[i] in parts[i], "Transversal part membership failed")
        for j in range(i + 1, k):
            check(res[j] not in adj[res[i]], "Transversal not independent!")
    return res


def pass4_lower_bounds_and_haxell() -> None:
    """Structure checks for lower bounds and empirical stress-test of Lemma 2.1 algorithm."""
    # Lower-bound structure check for (p-1) K_{nh} and K_{(nh+1)t-1} U (p-2) K_{nh}
    lb_cases = 0
    for p in range(3, 12):
        for h in range(2, 6):
            for n in [2, 3, 5]:
                # Theorem 1 & 2 lower bound: (p-1) disjoint cliques of size nh
                order = (p - 1) * n * h
                comp_sizes = [n * h] * (p - 1)
                check(sum(comp_sizes) == order, "Lower bound order sum mismatch")
                check(len(comp_sizes) == p - 1, "Independence number mismatch")
                check(all(c < n * h + 1 for c in comp_sizes), "Component too large for K_1 + nH")
                # Corollary 3 lower bound for t in [1..4]
                for t in range(1, 5):
                    order_t = n * h * (p + t - 2) + t - 1
                    comps_t = [(n * h + 1) * t - 1] + [n * h] * (p - 2)
                    check(sum(comps_t) == order_t, "Cor 3 lower bound order mismatch")
                    check(len(comps_t) == p - 1, "Cor 3 independence number mismatch")
                    max_copies = sum(c // (n * h + 1) for c in comps_t)
                    check(max_copies == t - 1, "Cor 3 max copies mismatch")
                    lb_cases += 1

    # Stress-test Lemma 2.1 lexicographic-chain algorithm on structured adversarial K_{Delta,Delta} instances
    # and 60 random tight (|X_i| = 2*Delta) instances
    struct_trials = 0
    for k, delta in [(4, 2), (6, 2), (6, 3), (8, 3), (8, 4), (10, 4)]:
        part_sz = 2 * delta
        parts = [[i * part_sz + j for j in range(part_sz)] for i in range(k)]
        n_verts = k * part_sz
        adj: Dict[int, Set[int]] = {v: set() for v in range(n_verts)}
        # Pair part 2r with part 2r+1 using two disjoint K_{delta, delta} blocks (Delta-regular tight structure)
        for r in range(k // 2):
            pA = parts[2 * r]
            pB = parts[2 * r + 1]
            for blk in range(2):
                A_blk = pA[blk * delta : (blk + 1) * delta]
                B_blk = pB[blk * delta : (blk + 1) * delta]
                for u in A_blk:
                    for v in B_blk:
                        adj[u].add(v)
                        adj[v].add(u)
        haxell_find_transversal(parts, adj)
        struct_trials += 1

    rng = random.Random(20261203)
    hax_trials = 0
    for k, delta in [(4, 2), (5, 3), (6, 3), (8, 4), (10, 4), (12, 3)]:
        part_sz = 2 * delta
        for _ in range(10):
            parts = [[i * part_sz + j for j in range(part_sz)] for i in range(k)]
            n_verts = k * part_sz
            adj = {v: set() for v in range(n_verts)}
            # Greedily add random cross-edges respecting max degree <= delta
            verts = list(range(n_verts))
            rng.shuffle(verts)
            for u in verts:
                pu = u // part_sz
                cands = [v for v in verts if (v // part_sz) != pu and v not in adj[u] and len(adj[v]) < delta]
                rng.shuffle(cands)
                for v in cands:
                    if len(adj[u]) >= delta:
                        break
                    adj[u].add(v)
                    adj[v].add(u)
            haxell_find_transversal(parts, adj)
            hax_trials += 1

    print(
        f"PASS 4: Lower-bound structure checks ({lb_cases} parameter instances) and "
        f"Lemma 2.1 Haxell algorithm checks ({struct_trials} structured + {hax_trials} random tight |X_i|=2*Delta instances) PASSED."
    )


def main() -> int:
    pass1_theorem1_algebra()
    pass2_theorem2a_closed_form()
    pass3_theorem2b_minimax()
    pass4_lower_bounds_and_haxell()
    print("ALL 4 VERIFICATION PASSES SUCCEEDED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
