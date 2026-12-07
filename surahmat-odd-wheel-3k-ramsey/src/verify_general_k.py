#!/usr/bin/env python3
"""
Standalone zero-float, zero-assert verification suite for:
  Theorem 1: R(C_{3k}, W_{2k+1}) = 6k - 1 for all integers k >= 6.
  Theorem 2: R(C_{3k-1}, W_{2k+1}) = 6k - 3 for all odd integers k >= 7.

Checks (all pure integer arithmetic / exact finite enumeration; no assert):
  PASS 1: Lower-bound structure checks on 2K_{3k-1} (k = 6..20) and 2K_{3k-2} (odd k = 7..19).
  PASS 2: Lemma 2.1(2) explicit blue C_{2k} cycles (blue P_3 and blue 2K_2) for k = 3..50.
  PASS 3: Lemma 2.2(1)-(2) panconnectedness of K_m - e (m = 5..12) and circulant hub-join greedy walk.
  PASS 4: Lemma 2.3 tight boundary: all 32,768 labeled 6-vertex graphs (delta >= 3 => P_>=4 between all pairs).
  PASS 5: Lemma 2.4 (D = 1 Hamilton-path & U_2 claims) exhaustive check on k = 5, 6, 7 (44 sets).
  PASS 6: Lemma 2.5(1)-(2) (D = 2 disjoint-shift & 2a=3 parity bounds) exhaustive check on L = 16, 22, 12, 18 (748 sets).
  PASS 7: Step 2 (s >= 2, |B| >= 2k - 1) and Step 3 cut-parameter arithmetic for k in [6, 100] (Thm 1) and odd k in [7, 99] (Thm 2).
"""

from __future__ import annotations


def check(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILED: {msg}")


def pass1_lower_bounds() -> None:
    # 2K_{n-1} on 2n-2 vertices has no red C_n (max component size n-1) and
    # its complement K_{n-1, n-1} is bipartite (hence triangle-free, no W_{2k+1}).
    for k in range(6, 21):
        n = 3 * k
        m = n - 1
        # Verify 2K_m explicitly: component sizes m < n; complement is bipartite (2-colorable)
        check(2 * m == 6 * k - 2, f"2K_{m} order mismatch for k={k}")
        check(m < n, f"component can contain C_{n}")
        # Check every edge of complement crosses between {0..m-1} and {m..2m-1} -> no triangle -> no W_{2k+1}
        color = [0] * m + [1] * m
        for u in range(2 * m):
            for v in range(u + 1, 2 * m):
                is_red = (u < m and v < m) or (u >= m and v >= m)
                if not is_red:
                    check(color[u] != color[v], "blue edge inside part")
    for k in range(7, 20, 2):
        n = 3 * k - 1
        m = n - 1
        check(2 * m == 6 * k - 4, f"2K_{m} order mismatch for odd k={k}")
        check(m < n, f"component can contain C_{n}")
        color = [0] * m + [1] * m
        for u in range(2 * m):
            for v in range(u + 1, 2 * m):
                is_red = (u < m and v < m) or (u >= m and v >= m)
                if not is_red:
                    check(color[u] != color[v], "blue edge inside part")
    print("PASS 1: Lower-bound structure checks on 2K_{3k-1} (k=6..20) and 2K_{3k-2} (odd k=7..19) verified.")


def pass2_lemma21_blue_cycles() -> None:
    for k in range(3, 51):
        A = [f"a_{i}" for i in range(1, k)]      # k-1 vertices
        B = [f"b_{i}" for i in range(1, k + 2)]  # k+1 vertices
        Aset, Bset = set(A), set(B)

        # Case 1: blue P_3 = b_1 - b_2 - b_3
        blue_B_p3 = {("b_1", "b_2"), ("b_2", "b_1"), ("b_2", "b_3"), ("b_3", "b_2")}
        cyc1 = []
        for i in range(1, k - 1):
            cyc1.append(f"a_{i}")
            cyc1.append(f"b_{i + 3}")
        cyc1.extend([f"a_{k - 1}", "b_1", "b_2", "b_3"])
        check(len(cyc1) == 2 * k, f"P_3 cycle wrong length for k={k}")
        check(len(set(cyc1)) == 2 * k, f"P_3 cycle duplicate vertex for k={k}")
        for idx in range(2 * k):
            u, v = cyc1[idx], cyc1[(idx + 1) % (2 * k)]
            valid = ((u in Aset and v in Bset) or (u in Bset and v in Aset) or (u, v) in blue_B_p3)
            check(valid, f"P_3 cycle non-blue edge ({u},{v}) at k={k}")

        # Case 2: blue 2K_2 = {b_1 b_2, b_3 b_4}
        blue_B_2k2 = {("b_1", "b_2"), ("b_2", "b_1"), ("b_3", "b_4"), ("b_4", "b_3")}
        cyc2 = ["a_1", "b_1", "b_2", "a_2", "b_3", "b_4"]
        for i in range(3, k):
            cyc2.append(f"a_{i}")
            cyc2.append(f"b_{i + 2}")
        check(len(cyc2) == 2 * k, f"2K_2 cycle wrong length for k={k}")
        check(len(set(cyc2)) == 2 * k, f"2K_2 cycle duplicate vertex for k={k}")
        for idx in range(2 * k):
            u, v = cyc2[idx], cyc2[(idx + 1) % (2 * k)]
            valid = ((u in Aset and v in Bset) or (u in Bset and v in Aset) or (u, v) in blue_B_2k2)
            check(valid, f"2K_2 cycle non-blue edge ({u},{v}) at k={k}")
    print("PASS 2: Lemma 2.1(2) explicit blue C_{2k} cycles verified for all k = 3..50 (P_3 & 2K_2).")


def has_path_of_order(adj: list[int], start: int, target: int, order: int) -> bool:
    if order == 2:
        return bool((adj[start] >> target) & 1)
    # DFS with bitmask
    def dfs(u: int, mask: int, rem: int) -> bool:
        if rem == 1:
            return bool((adj[u] >> target) & 1)
        cand = adj[u] & ~mask & ~(1 << target)
        while cand:
            lb = cand & -cand
            nxt = lb.bit_length() - 1
            if dfs(nxt, mask | lb, rem - 1):
                return True
            cand ^= lb
        return False
    return dfs(start, 1 << start, order - 1)


def pass3_lemma22_paths() -> None:
    # (1) K_m - e panconnected for m = 5..12 (all pairs u, v and all orders 3..m)
    for m in range(5, 13):
        full = (1 << m) - 1
        adj = [full ^ (1 << i) for i in range(m)]
        # Delete edge (0, 1)
        adj[0] ^= (1 << 1)
        adj[1] ^= (1 << 0)
        # Check representative pair orbits: (0,1), (0,2), (2,3)
        for u, v in [(0, 1), (0, 2), (2, 3)]:
            for order in range(3, m + 1):
                check(has_path_of_order(adj, u, v, order), f"K_{m}-e missing P_{order} between ({u},{v})")
    # Also confirm K_4 - e fails P_4 for (2,3) when e=(0,1)
    adj4 = [((1 << 4) - 1) ^ (1 << i) for i in range(4)]
    adj4[0] ^= (1 << 1)
    adj4[1] ^= (1 << 0)
    check(not has_path_of_order(adj4, 2, 3, 4), "K_4 - e should fail P_4 between non-incident pair")

    # (2) Greedy-walk hub-join check on explicit d_Q-regular / extremal Q graphs
    for q in range(4, 15):
        for d_q in range(0, q):
            if (q * d_q) % 2 == 1:
                continue
            # Build circulant d_q-regular graph on Q = {0..q-1}
            adj_q = [set() for _ in range(q)]
            for i in range(q):
                for step in range(1, d_q // 2 + 1):
                    adj_q[i].add((i + step) % q)
                    adj_q[i].add((i - step) % q)
                if d_q % 2 == 1:
                    adj_q[i].add((i + q // 2) % q)
            check(all(len(adj_q[i]) == d_q for i in range(q)), "circulant degree mismatch")
            max_ell = max(3, min(q + 1, d_q + 2))
            for ell in range(3, max_ell + 1):
                b1, b2 = 0, q // 2
                if ell == 3:
                    path = [b1, "v", b2]
                else:
                    r = ell - 2
                    p = [b1]
                    used = {b1, b2}
                    for _ in range(r - 1):
                        nxts = [w for w in adj_q[p[-1]] if w not in used]
                        check(len(nxts) >= 1, f"greedy stuck at q={q}, d_q={d_q}, ell={ell}")
                        p.append(nxts[0])
                        used.add(nxts[0])
                    path = p + ["v", b2]
                check(len(path) == ell and len(set(path)) == ell, "invalid hub-join path")
    print("PASS 3: Lemma 2.2(1) (K_m-e, m=5..12) and Lemma 2.2(2) hub-join greedy walk verified.")


def pass4_lemma23_boundary() -> None:
    # Check ALL 2^15 = 32,768 labeled 6-vertex graphs: every graph with delta >= 3
    # has a path of order >= 4 between every pair of distinct vertices.
    edges = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    valid_cnt = 0
    for bits in range(1 << 15):
        adj = [0] * 6
        for idx, (u, v) in enumerate(edges):
            if (bits >> idx) & 1:
                adj[u] |= (1 << v)
                adj[v] |= (1 << u)
        if any(a.bit_count() < 3 for a in adj):
            continue
        valid_cnt += 1
        for u in range(6):
            for v in range(u + 1, 6):
                ok = (
                    has_path_of_order(adj, u, v, 4)
                    or has_path_of_order(adj, u, v, 5)
                    or has_path_of_order(adj, u, v, 6)
                )
                check(ok, f"6-vertex delta>=3 graph {bits} missing P_>=4 between ({u},{v})")
    check(valid_cnt > 0, "no valid 6v graphs found")
    print(f"PASS 4: Lemma 2.3 tight boundary verified across all 32,768 6-vertex graphs ({valid_cnt} with delta>=3, 0 failures).")


def pass5_lemma24_d1() -> None:
    # Exhaustive check of Lemma 2.4 core combinatorial claims on C_L (L = 3k - 3) for k = 5, 6, 7
    # (up to rotational symmetry fixing 0 in E): every independent set E of size k + 1 on C_L
    # has |U| >= k + 1, |U_2| >= 1, and for a witness u in U_2 and every w in U \ {u}, the
    # explicit Hamilton path P_L uses chord uw and joins two distinct vertices of E.
    total_sets = 0
    for k in [5, 6, 7]:
        L = 3 * k - 3
        M = k + 1
        sols = []
        def bt(idx: int, cur: list[int]) -> None:
            if len(cur) == M:
                sols.append(tuple(cur))
                return
            if L - idx < M - len(cur):
                return
            for v in range(idx, L):
                if ((v - 1) % L not in cur) and ((v + 1) % L not in cur):
                    cur.append(v)
                    bt(v + 1, cur)
                    cur.pop()
        bt(1, [0])
        for E in sols:
            Eset = set(E)
            total_sets += 1
            U = {((e + 1) % L) for e in E} | {((e - 1) % L) for e in E}
            U2 = {((e + 1) % L) for e in E} & {((e - 1) % L) for e in E}
            check(len(U) >= k + 1, f"Lemma 2.4 |U| < k+1 for k={k}, E={E}")
            check(len(U2) >= 1, f"Lemma 2.4 U_2 empty for k={k}, E={E}")
            u = next(iter(U2))
            for w in U:
                if w == u:
                    continue
                check(w not in {(u - 1) % L, u, (u + 1) % L}, "w adjacent to u")
                if (w - 1) % L in Eset:
                    path = []
                    cur = (u - 1) % L
                    while True:
                        path.append(cur)
                        if cur == w:
                            break
                        cur = (cur - 1) % L
                    cur = u
                    while True:
                        path.append(cur)
                        if cur == (w - 1) % L:
                            break
                        cur = (cur + 1) % L
                    check(len(path) == L and len(set(path)) == L, "invalid D=1 Hamilton path (E+1)")
                    check(path[0] in Eset and path[-1] in Eset and path[0] != path[-1], "bad endpoints")
                else:
                    check((w + 1) % L in Eset, "w not in E+1 or E-1")
                    path = []
                    cur = (u + 1) % L
                    while True:
                        path.append(cur)
                        if cur == w:
                            break
                        cur = (cur + 1) % L
                    cur = u
                    while True:
                        path.append(cur)
                        if cur == (w + 1) % L:
                            break
                        cur = (cur - 1) % L
                    check(len(path) == L and len(set(path)) == L, "invalid D=1 Hamilton path (E-1)")
                    check(path[0] in Eset and path[-1] in Eset and path[0] != path[-1], "bad endpoints")
    print(f"PASS 5: Lemma 2.4 (D=1 Hamilton-path & U_2 claims) exhaustively verified across {total_sets} sets (k=5,6,7).")


def pass6_lemma25_d2() -> None:
    # Exhaustive check of Lemma 2.5(1) (L = 3k-2, M = k+1 for k=6, 8; using E+1 and E-1 only)
    # and Lemma 2.5(2) (L = 3k-3, M = k for k=5, 7; also explicitly verifying the gap-parity
    # witness c_{e*+2} when u-1 or u+1 is in E) with explicit P_{L-1} path verification.
    def check_instance(L: int, M: int, need_forb: int, use_gap_parity: bool, label: str) -> int:
        sols = []
        def bt(idx: int, cur: list[int]) -> None:
            if len(cur) == M:
                sols.append(tuple(cur))
                return
            if L - idx < M - len(cur):
                return
            for v in range(idx, L):
                if ((v - 2) % L not in cur) and ((v + 2) % L not in cur):
                    cur.append(v)
                    bt(v + 1, cur)
                    cur.pop()
        bt(1, [0])  # fix 0 in E by rotational symmetry
        for E in sols:
            Eset = set(E)
            E_plus = {(e + 1) % L for e in E}
            E_minus = {(e - 1) % L for e in E}
            check(len(E_plus & E_minus) == 0, f"{label}: shifts not disjoint")
            U2 = [u for u in range(L) if u not in Eset and (u - 2) % L in Eset and (u + 2) % L in Eset]
            check(len(U2) >= 1, f"{label}: U_2 empty for E={E}")
            u = U2[0]
            forb = {u}
            for j in range(L):
                if j in {u, (u - 1) % L, (u + 1) % L}:
                    continue
                if j in E_plus:
                    p = []
                    cur = (u - 2) % L
                    while True:
                        p.append(cur)
                        if cur == j:
                            break
                        cur = (cur - 1) % L
                    cur = u
                    while True:
                        p.append(cur)
                        if cur == (j - 1) % L:
                            break
                        cur = (cur + 1) % L
                    check(len(p) == L - 1 and len(set(p)) == L - 1, f"{label}: bad E+1 P_{{L-1}}")
                    check(p[0] in Eset and p[-1] in Eset and p[0] != p[-1], f"{label}: bad E+1 endpoints")
                    forb.add(j)
                if j in E_minus:
                    p = []
                    cur = (u + 2) % L
                    while True:
                        p.append(cur)
                        if cur == j:
                            break
                        cur = (cur + 1) % L
                    cur = u
                    while True:
                        p.append(cur)
                        if cur == (j + 1) % L:
                            break
                        cur = (cur - 1) % L
                    check(len(p) == L - 1 and len(set(p)) == L - 1, f"{label}: bad E-1 P_{{L-1}}")
                    check(p[0] in Eset and p[-1] in Eset and p[0] != p[-1], f"{label}: bad E-1 endpoints")
                    forb.add(j)
            if use_gap_parity and (((u - 1) % L in Eset) or ((u + 1) % L in Eset)):
                # Explicitly verify existence of a gap >= 4 and its extra forbidden witness c_{e*+2} (or c_{e*-2})
                sorted_E = sorted(E)
                gaps = [((sorted_E[(i + 1) % M] - sorted_E[i]) % L, sorted_E[i]) for i in range(M)]
                big_gaps = [e0 for g, e0 in gaps if g >= 4]
                check(len(big_gaps) >= 1, f"{label}: no gap >= 4 for E={E}")
                if (u - 1) % L in Eset:
                    w = (big_gaps[0] + 2) % L
                    check(w not in E_plus and w not in E_minus, f"{label}: gap witness in E+-1")
                    check(w not in {(u - 1) % L, u, (u + 1) % L, (u + 2) % L}, f"{label}: gap witness excluded")
                    p = []
                    cur = (u - 1) % L
                    while True:
                        p.append(cur)
                        if cur == w:
                            break
                        cur = (cur - 1) % L
                    cur = u
                    while True:
                        p.append(cur)
                        if cur == (w - 2) % L:
                            break
                        cur = (cur + 1) % L
                    check(len(p) == L - 1 and len(set(p)) == L - 1, f"{label}: bad E+2 P_{{L-1}}")
                    check(p[0] in Eset and p[-1] in Eset and p[0] != p[-1], f"{label}: bad E+2 endpoints")
                    forb.add(w)
                else:
                    # Reflection case: u+1 in E, use left-adjacent gap end e1 where (e1 - e0) >= 4 -> witness e1 - 2
                    e_right = [(sorted_E[(i + 1) % M]) for i in range(M) if ((sorted_E[(i + 1) % M] - sorted_E[i]) % L) >= 4][0]
                    w = (e_right - 2) % L
                    check(w not in E_plus and w not in E_minus, f"{label}: reflected gap witness in E+-1")
                    check(w not in {(u - 2) % L, (u - 1) % L, u, (u + 1) % L}, f"{label}: reflected gap witness excluded")
                    p = []
                    cur = (u + 1) % L
                    while True:
                        p.append(cur)
                        if cur == w:
                            break
                        cur = (cur + 1) % L
                    cur = u
                    while True:
                        p.append(cur)
                        if cur == (w + 2) % L:
                            break
                        cur = (cur - 1) % L
                    check(len(p) == L - 1 and len(set(p)) == L - 1, f"{label}: bad E-2 P_{{L-1}}")
                    check(p[0] in Eset and p[-1] in Eset and p[0] != p[-1], f"{label}: bad E-2 endpoints")
                    forb.add(w)
            check(len(forb) >= need_forb, f"{label}: only {len(forb)} < {need_forb} forbidden for E={E}")
        return len(sols)

    c1 = check_instance(16, 7, 12, False, "Lemma2.5(1) k=6")
    c2 = check_instance(22, 9, 16, False, "Lemma2.5(1) k=8")
    c3 = check_instance(12, 5, 9, True, "Lemma2.5(2) k=5")
    c4 = check_instance(18, 7, 13, True, "Lemma2.5(2) k=7")
    print(f"PASS 6: Lemma 2.5(1)-(2) exhaustively verified with explicit P_{{L-1}} paths & gap-parity witnesses ({c1}+{c2}+{c3}+{c4} sets, 0 failures).")


def verify_lemma26_tuple(k: int, n: int, A: int, B: int, S: int, kap: int) -> None:
    check(A >= 2 * k - 3, f"A too small: {A}")
    if k == 6 or n == 3 * k - 1:
        check(A >= 2 * k - 2, f"A < 2k-2 at k={k}, n={n}")
    check(B >= k + 1, f"B too small: {B}")
    check(A + B >= n + k - 2, f"A+B too small")
    if n == 3 * k - 1:
        check(A + B >= n + k - 1, f"A+B < n+k-1 for n=3k-1")
    m = min(A, B, kap)
    check(2 * m - S >= 3, f"2m - S < 3: {2*m - S}")
    greedy_max = max(3, B - k + 1)

    if A >= 2 * k + 2:
        check(A - k >= (A + 2 + 1) // 2, "A not panconnected")
        ell_B = max(3, n - 2 - A)
        ell_A = n - 2 - ell_B
        check(3 <= ell_B <= greedy_max, "Case 1 ell_B out of range")
        check(3 <= ell_A <= A, "Case 1 ell_A out of range")
    elif A == 2 * k + 1:
        ell_A = 2 * k + 1
        ell_B = n - 2 - ell_A
        check(3 <= ell_B <= greedy_max, "Case 2 ell_B out of range")
    elif A == 2 * k:
        ell_B1 = n - 2 - 2 * k
        check(3 <= ell_B1 <= greedy_max, "Case 3a ell_B out of range")
        # Case 3b: G[B] panconnected (m >= 5), l_A in [k+1, 2k]
        check(B >= 5, "Case 3b B < 5")
        check(3 <= n - 2 - 2 * k and n - 2 - (k + 1) <= B, "Case 3b interval fails")
    elif A == 2 * k - 1:
        ell_B1 = n - 2 - (2 * k - 1)
        check(3 <= ell_B1 <= greedy_max, "Case 4a ell_B out of range")
        # Case 4b: G[B] panconnected, Lemma 2.3 gives l_A in [k-1, 2k-1]
        d = k - 1
        check(d >= 4 and A <= 2 * d + 3, "Case 4b Lemma 2.3 hyp fails")
        check(3 <= n - 2 - A and n - 2 - d <= B, "Case 4b interval fails")
    else:
        check(A in (2 * k - 3, 2 * k - 2), f"unexpected A={A}")
        # Case 5a: G[A] in {K_A, K_A-e}
        check(A >= 5, "Case 5a A < 5")
        ell_B1 = n - 2 - A
        check(3 <= ell_B1 <= greedy_max, "Case 5a ell_B out of range")
        # Case 5b: G[B] panconnected (delta >= B-k+1 >= (B+2)/2), Lemma 2.3 on A
        check(B >= 2 * k and B - k + 1 >= (B + 2 + 1) // 2, "Case 5b B not panconnected")
        d = A - k
        check(d >= 4 and A <= 2 * d + 3, "Case 5b Lemma 2.3 hyp fails")
        check(3 <= n - 2 - A and n - 2 - d <= B, "Case 5b interval fails")


def pass7_all_parameters() -> None:
    tuples_checked = 0
    # Theorem 1: all k in [6, 100]
    for k in range(6, 101):
        n = 3 * k
        N = 6 * k - 1
        d = 2 * k
        kap = k + 2
        # Step 2 check
        for s in range(2, k + 2):
            tot = N - s
            for B in range(2 * k - 1, tot // 2 + 1):
                A = tot - B
                if A >= n:
                    continue
                check(A >= 2 * k + 2, f"Thm1 Step2 A < 2k+2 at k={k}, s={s}, A={A}")
                if B <= 2 * k + 1:
                    check(A >= 3 * k - 3 and 3 * k - 5 >= 3, "Thm1 Step2 small-B fail")
        # Step 3 check
        L = 3 * k - 2 if k % 2 == 0 else 3 * k - 3
        T = (4 * k - 2) - L
        for Zc in range(k + 1):
            for Zx in range(k - Zc + 1):
                S = T + Zc + Zx
                if S < kap:
                    continue
                A = L - Zc
                B = 1 + d - Zx
                tuples_checked += 1
                if B == k + 1:
                    check(Zc == 0 and A == L >= 3 * k - 3 >= 2 * k + 2, "Thm1 Subcase 1 hyp")
                    check(S - k + 1 <= k + 2, "Thm1 Subcase 1 cut size")
                else:
                    verify_lemma26_tuple(k, n, A, B, S, kap)

    # Theorem 2: all odd k in [7, 99]
    for k in range(7, 100, 2):
        n = 3 * k - 1
        N = 6 * k - 3
        d = 2 * k - 1
        kap = k + 1
        # Step 2 check
        for s in range(2, k + 1):
            tot = N - s
            for B in range(2 * k - 1, tot // 2 + 1):
                A = tot - B
                if A >= n:
                    continue
                check(A >= 2 * k + 2, f"Thm2 Step2 A < 2k+2 at k={k}, s={s}, A={A}")
                if B <= 2 * k + 1:
                    check(A >= 3 * k - 4 and 3 * k - 6 >= 3, "Thm2 Step2 small-B fail")
        # Step 3 check
        L = 3 * k - 3
        T = k
        for Zc in range(k):
            for Zx in range(k - 1 - Zc + 1):
                S = T + Zc + Zx
                if S < kap:
                    continue
                A = L - Zc
                B = 1 + d - Zx
                tuples_checked += 1
                verify_lemma26_tuple(k, n, A, B, S, kap)

    print(f"PASS 7: Verified all {tuples_checked} Step 3 cut-parameter tuples (and Step 2 splits with s>=2, |B|>=2k-1) for Thm 1 (k=6..100) and Thm 2 (odd k=7..99).")


def main() -> None:
    pass1_lower_bounds()
    pass2_lemma21_blue_cycles()
    pass3_lemma22_paths()
    pass4_lemma23_boundary()
    pass5_lemma24_d1()
    pass6_lemma25_d2()
    pass7_all_parameters()
    print("\nALL PYTHON VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
