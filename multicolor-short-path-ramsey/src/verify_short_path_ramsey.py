"""Standalone exact integer verifier for multicolor short-path Ramsey numbers.

Verifies:
1. Kopylov deficit inequalities and uniqueness algebra for all t in [5, 100] (k = t - 1 in [4, 99]),
   plus verification over all 9,949 simple graphs with >= 9 edges among all 2^15 = 32,768 simple
   graphs on 6 vertices (graphs with <= 8 edges cannot attain >= 9 edges), confirming that
   K_5 u K_1 is the unique extremal P_6-free graph (ex(6, P_6) = 10) and ex_conn(6, P_6) = 9.
2. Exact Faudree-Schelp edge-defect identity and upper-vs-lower bound tables for t in [5, 20]
   across all residue classes mod (t - 1), explicitly enforcing both k | v and g | v for the
   RGDD hub-join lower bound and verifying that g | v holds automatically in all four exact
   interior (gap=0) pairs (P_5, 2), (P_6, 2), (P_6, 3), (P_8, 2).
3. Explicit P_6-free colorings for R_6(P_6) = 26 (AG(2,5) on K_25), R_7(P_6) = 28 (K_27),
   R_9(P_6) = 36 (RTD(5,7) lifting K_7 on K_35), and explicit P_8-free coloring for
   R_9(P_8) = 53 (AG(2,7) + K_3 join empty_49 on K_52), verified with exact edge-partition
   and independent longest-path checks.
4. Exact longest-path order h + (h + 1)g in K_h join (u K_g) on concrete small instances.
5. Exact divisibility and regular-leave component checks for all RGDD, RTD, and Keevash
   Theorem 7.9 constructions across both parities of k in [4, 30].
6. Exhaustive 3x3 contingency-table proof that four K_5-factors cover at most 102 < 105
   edges of K_15.

Uses only Python standard library exact integer arithmetic (zero floats, zero asserts,
zero true-division operators).
"""

import math
import sys


def fail(msg):
    sys.stderr.write("[FAIL] " + msg + "\n")
    sys.exit(1)


def comb2(n):
    if n < 2:
        return 0
    return (n * (n - 1)) // 2


def ex_path(n, k):
    """Exact Faudree-Schelp (1975) Turan number ex(n, P_{k+1})."""
    q, s = divmod(n, k)
    return q * comb2(k) + comb2(s)


def has_path_of_order(adj, n, target_len):
    """Exact bitmask backtracking check: does simple graph (adj, n) contain P_{target_len}?"""
    if target_len <= 0:
        return True
    if target_len == 1:
        return n >= 1
    if target_len > n:
        return False

    # Memoize failed states (visited_mask, current_v) for speed on denser graphs
    dead = set()

    def dfs(u, visited, count):
        if count == target_len:
            return True
        state = (visited, u)
        if state in dead:
            return False
        rem = adj[u] & (~visited)
        while rem:
            lsb = rem & (-rem)
            v = lsb.bit_length() - 1
            if dfs(v, visited | lsb, count + 1):
                return True
            rem ^= lsb
        dead.add(state)
        return False

    for start in range(n):
        if dfs(start, 1 << start, 1):
            return True
    return False


def is_connected(adj, n):
    if n <= 1:
        return True
    seen = 1
    stack = [0]
    while stack:
        u = stack.pop()
        nxt = adj[u] & (~seen)
        while nxt:
            lsb = nxt & (-nxt)
            v = lsb.bit_length() - 1
            seen |= lsb
            stack.append(v)
            nxt ^= lsb
    return seen == (1 << n) - 1


def connected_components(adj, n):
    comps = []
    seen = 0
    for start in range(n):
        if (seen >> start) & 1:
            continue
        comp = [start]
        seen |= 1 << start
        stack = [start]
        while stack:
            u = stack.pop()
            nxt = adj[u] & (~seen)
            while nxt:
                lsb = nxt & (-nxt)
                v = lsb.bit_length() - 1
                seen |= lsb
                comp.append(v)
                stack.append(v)
                nxt ^= lsb
        comps.append(comp)
    return comps


def component_has_path(adj, comp, target_len):
    m = len(comp)
    if m < target_len:
        return False
    idx = {}
    for i, v in enumerate(comp):
        idx[v] = i
    sub_adj = [0] * m
    for i, u in enumerate(comp):
        mask = adj[u]
        for j, v in enumerate(comp):
            if (mask >> v) & 1:
                sub_adj[i] |= 1 << j
    return has_path_of_order(sub_adj, m, target_len)


def verify_kopylov_deficit_and_n6_exhaustive():
    # 1a. Exact algebraic check of Kopylov reduction identity & strict deficit inequality for k in [4, 99]
    for k in range(4, 100):
        b_max = (k - 1) // 2
        # Check reduction identity h(s+1, k+2, b+1) - s == h(s, k, b)
        for b in (1, b_max):
            for s in range(k + 1, 3 * k + 11):
                lhs = comb2((k + 2) - (b + 1)) + (b + 1) * ((s + 1) - (k + 2) + (b + 1)) - s
                rhs = comb2(k - b) + b * (s - k + b)
                if lhs != rhs:
                    fail(f"Kopylov reduction identity failed at k={k}, b={b}, s={s}")
                # Check 2 * deficit = (k - 1) * s - 2 * h(s, k, b) > k - 1
                two_def = (k - 1) * s - 2 * rhs
                if two_def <= k - 1:
                    fail(f"Kopylov deficit not > (k-1)/2 at k={k}, b={b}, s={s}: {two_def} <= {k-1}")
            # Slope in s of 2 * deficit is (k - 1) - 2 * b >= 0 for all s >= k + 1
            if (k - 1) - 2 * b < 0:
                fail(f"Negative slope for k={k}, b={b}")

        # Check intermediate component sizes 2 <= s <= k - 2: 2 * deficit = s * (k - s) > k - 1
        for s in range(2, k - 1):
            two_def = s * (k - s)
            if two_def <= k - 1:
                fail(f"Small-clique deficit failed at k={k}, s={s}")

    # 1b. Exhaustive check over ALL 2^15 = 32,768 simple graphs on 6 vertices for P_6
    # (graphs with < 9 edges cannot beat ex_conn(6, P_6) = 9 or ex(6, P_6) = 10; we verify all graphs with >= 9 edges)
    n = 6
    pairs = []
    for i in range(n):
        for j in range(i + 1, n):
            pairs.append((i, j))
    total_graphs = 1 << len(pairs)
    max_p6_free_edges = -1
    extremal_p6_free_count = 0
    extremal_non_k5k1 = 0
    max_conn_p6_free_edges = -1
    checked_ge9 = 0

    for mask in range(total_graphs):
        edge_cnt = bin(mask).count("1")
        if edge_cnt < 9:
            continue
        checked_ge9 += 1
        adj = [0] * n
        tmp = mask
        while tmp:
            lsb = tmp & (-tmp)
            eidx = lsb.bit_length() - 1
            u, v = pairs[eidx]
            adj[u] |= 1 << v
            adj[v] |= 1 << u
            tmp ^= lsb

        if has_path_of_order(adj, n, 6):
            continue
        if edge_cnt > max_p6_free_edges:
            max_p6_free_edges = edge_cnt
            extremal_p6_free_count = 1
            extremal_non_k5k1 = 0
        elif edge_cnt == max_p6_free_edges:
            extremal_p6_free_count += 1
        if edge_cnt == 10:
            degs = sorted(bin(a).count("1") for a in adj)
            if degs != [0, 4, 4, 4, 4, 4]:
                extremal_non_k5k1 += 1
        if is_connected(adj, n):
            if edge_cnt > max_conn_p6_free_edges:
                max_conn_p6_free_edges = edge_cnt

    # C(15,9)+C(15,10)+...+C(15,15) = 5005+3003+1365+455+105+15+1 = 9949
    if checked_ge9 != 9949:
        fail(f"Expected 9949 graphs with >= 9 edges on 6 vertices, checked {checked_ge9}")

    if max_p6_free_edges != 10:
        fail(f"Expected ex(6, P_6) = 10, got {max_p6_free_edges}")
    if extremal_p6_free_count != 6 or extremal_non_k5k1 != 0:
        fail(
            f"Expected exactly 6 labeled K_5 u K_1 extremal P_6-free graphs on 6 vertices, "
            f"got count={extremal_p6_free_count}, non_k5k1={extremal_non_k5k1}"
        )
    if max_conn_p6_free_edges != 9:
        fail(f"Expected max connected P_6-free edges on 6 vertices = 9, got {max_conn_p6_free_edges}")

    print(
        "[PASS] Check 1: Kopylov deficit algebra verified for all t in [5, 100]; "
        "exact check over all 9,949 graphs with >= 9 edges (out of 32,768 on n=6) confirms "
        "ex(6, P_6)=10 with unique extremal K_5 u K_1 (6 labeled copies) and ex_conn(6, P_6)=9."
    )


def verify_edge_defect_and_tables():
    # 2a. Exact Faudree-Schelp edge-defect identity
    for k in range(4, 20):
        for rho in range(k):
            for mult in (2, 10, 50):
                r = mult * k + rho
                for c in range(-2, k + 1):
                    n = (k - 1) * r - c
                    if n < 1:
                        continue
                    s = n % k
                    lhs = 2 * comb2(n) - 2 * r * ex_path(n, k)
                    rhs = r * (s * (k - s) - (k - 1) * (c + 1)) + c * (c + 1)
                    if lhs != rhs:
                        fail(f"Edge-defect identity failed at k={k}, r={r}, c={c}: {lhs} != {rhs}")

    # 2b. Verify R_r(P_8) <= 6r - 1 holds for ALL r >= 1 with r == 2 or 3 mod 7 (exact margin +1)
    for r in range(1, 501):
        if r % 7 in (2, 3):
            n = 6 * r - 1
            diff = comb2(n) - r * ex_path(n, 7)
            if diff != 1:
                fail(f"Expected margin +1 for P_8 at r={r}, n={n}, got {diff}")

    # 2c. Upper-vs-lower bound table for t in [5, 20], enforcing BOTH k | v and g | v
    exact_interior = []
    non_auto_cells_t5_10 = {}
    for t in range(5, 21):
        k = t - 1
        for rho in range(k):
            # Pick a concrete large r == rho (mod k) that also satisfies g | v when rho != 1
            if rho == 1:
                r = 200 * k + 1
                g_sel = 1
                step = 1
                auto_div = True
            else:
                g_sel = (rho - 1) % k
                if g_sel == 0:
                    g_sel = k - 1
                step = g_sel // math.gcd(g_sel, k - 1)
                auto_div = (k % step == 0) and ((rho - 1) % step == 0)
                # Find r >= 200*k with r == rho (mod k) and r == 1 (mod step)
                r = None
                for cand in range(200 * k + rho, 200 * k + rho + k * step + 1, k):
                    if (cand - 1) % step == 0:
                        r = cand
                        break
                if r is None:
                    fail(f"No admissible r satisfying r=={rho} mod {k} and r==1 mod {step}")

            if t <= 10 and not auto_div:
                # Minimal extra modulus beyond r == rho (mod k): step // gcd(k, step)
                extra_mod = step // math.gcd(k, step)
                non_auto_cells_t5_10[(t, rho)] = (g_sel, step, extra_mod)

            base = (k - 1) * r
            ub = None
            for n in range(base - 2 * k, base + 5):
                lhs = r * ex_path(n, k)
                rhs = comb2(n)
                if lhs < rhs:
                    ub = n
                    break
                if lhs == rhs and (n % k == 1) and ((n - 1) % (k - 1) != 0):
                    ub = n
                    break
            if ub is None:
                fail(f"No upper bound found for t={t}, rho={rho}")

            best_lb_n = 0
            if ((k - 1) * r + 1) % k == 0:
                best_lb_n = (k - 1) * r + 1
            for g in range(1, k):
                v = (k - 1) * (r - 1) + g
                if v % k != 0 or v % g != 0:
                    continue
                if ((v - g) % (k - 1)) != 0 or ((v - g) // (k - 1)) != r - 1:
                    fail(f"Parallel class check failed at t={t}, rho={rho}, g={g}")
                max_h = (k - g) // (g + 1)
                if v + max_h > best_lb_n:
                    best_lb_n = v + max_h
            lb = best_lb_n + 1
            gap = ub - lb
            if gap < 0:
                fail(f"Impossible negative gap at t={t}, rho={rho}: ub={ub}, lb={lb}")
            if rho in (0, 1, k - 1):
                if gap != 0:
                    fail(f"Expected gap=0 at boundary residue t={t}, rho={rho}, got gap={gap}")
                exp_off = 1 if rho == 0 else (2 if rho == 1 else 0)
                if ub - base != exp_off:
                    fail(f"Unexpected boundary offset at t={t}, rho={rho}: {ub - base} != {exp_off}")
            else:
                if gap == 0:
                    if not auto_div:
                        fail(f"Interior gap=0 pair ({t}, {rho}) is not automatic for g | v")
                    exact_interior.append((t, rho, ub - base))
            if t == 6 and gap != 0:
                fail(f"Expected gap=0 for admissible P_6 residues, failed at rho={rho}")
            if t in (7, 8) and gap > 1:
                fail(f"Expected gap <= 1 for admissible P_{t}, got {gap} at rho={rho}")
            if t in (9, 10) and gap > 2:
                fail(f"Expected gap <= 2 for admissible P_{t}, got {gap} at rho={rho}")

    expected_interior = [(5, 2, 0), (6, 2, 0), (6, 3, 0), (8, 2, -1)]
    if exact_interior != expected_interior:
        fail(f"Exact interior pairs mismatch: got {exact_interior}, expected {expected_interior}")

    expected_non_auto = {
        (6, 4): (3, 3, 3),
        (7, 5): (4, 4, 2),
        (8, 5): (4, 2, 2),
        (8, 6): (5, 5, 5),
        (9, 4): (3, 3, 3),
        (9, 6): (5, 5, 5),
        (9, 7): (6, 6, 3),
        (10, 6): (5, 5, 5),
        (10, 8): (7, 7, 7),
    }
    if non_auto_cells_t5_10 != expected_non_auto:
        fail(f"Non-automatic Table 1 cells mismatch: got {non_auto_cells_t5_10}")

    print(
        "[PASS] Check 2: Exact edge-defect identity verified for all t in [5, 20]; "
        "P_8 margin +1 verified for all r <= 500 with r = 2, 3 (mod 7); "
        "Table 1 bounds verified with both k | v and g | v enforced (9 sub-congruence cells in t in [5, 10]); "
        "exact interior (gap=0) pairs in t in [5, 20] are automatically divisible: (P_5,2), (P_6,2), (P_6,3), (P_8,2)."
    )


def build_ag2_coloring(p):
    """Build exact AG(2, p) edge-coloring of K_{p^2} into p+1 parallel classes of K_p-factors."""
    n = p * p
    num_colors = p + 1
    adj_colors = [[0] * n for _ in range(num_colors)]
    # Vertex (x, y) -> x * p + y
    # Color m in {0..p-1}: lines y = m*x + b (mod p)
    for m in range(p):
        for b in range(p):
            line = [x * p + ((m * x + b) % p) for x in range(p)]
            for i in range(p):
                for j in range(i + 1, p):
                    u, v = line[i], line[j]
                    adj_colors[m][u] |= 1 << v
                    adj_colors[m][v] |= 1 << u
    # Color p: vertical lines x = const
    for x in range(p):
        line = [x * p + y for y in range(p)]
        for i in range(p):
            for j in range(i + 1, p):
                u, v = line[i], line[j]
                adj_colors[p][u] |= 1 << v
                adj_colors[p][v] |= 1 << u
    return adj_colors


def check_exact_edge_partition(adj_colors, n, label):
    """Verify adj_colors is an exact partition of E(K_n) with symmetric loopless graphs."""
    num_colors = len(adj_colors)
    union_adj = [0] * n
    total_edges = 0
    for c in range(num_colors):
        adj = adj_colors[c]
        if len(adj) != n:
            fail(f"{label}: wrong adj length for color {c}")
        for u in range(n):
            if (adj[u] >> u) & 1:
                fail(f"{label}: self-loop at vertex {u}, color {c}")
            if union_adj[u] & adj[u]:
                fail(f"{label}: overlapping edge at vertex {u}, color {c}")
            union_adj[u] |= adj[u]
            for v in range(u + 1, n):
                uv = (adj[u] >> v) & 1
                vu = (adj[v] >> u) & 1
                if uv != vu:
                    fail(f"{label}: asymmetric edge ({u}, {v}) in color {c}")
                if uv:
                    total_edges += 1
    full_mask = (1 << n) - 1
    for u in range(n):
        if union_adj[u] != (full_mask ^ (1 << u)):
            fail(f"{label}: missing edge at vertex {u}")
    if total_edges != comb2(n):
        fail(f"{label}: edge count {total_edges} != {comb2(n)}")


def verify_explicit_colorings():
    # 3a. R_6(P_6) = 26 via AG(2, 5) on K_25
    ag5 = build_ag2_coloring(5)
    check_exact_edge_partition(ag5, 25, "R_6(P_6) AG(2,5)")
    for c in range(6):
        comps = connected_components(ag5[c], 25)
        if sorted(len(comp) for comp in comps) != [5, 5, 5, 5, 5]:
            fail(f"AG(2,5) color {c} is not a K_5-factor")
        if has_path_of_order(ag5[c], 25, 6):
            fail(f"AG(2,5) color {c} contains P_6")

    # 3b. R_7(P_6) = 28 via AG(2, 5) + K_2 join empty_25 on K_27
    n27 = 27
    col27 = [ag5[c] + [0, 0] for c in range(6)]
    hub_adj = [0] * n27
    # Hubs are vertices 25 and 26
    hub_adj[25] |= 1 << 26
    hub_adj[26] |= 1 << 25
    for v in range(25):
        hub_adj[25] |= 1 << v
        hub_adj[v] |= 1 << 25
        hub_adj[26] |= 1 << v
        hub_adj[v] |= 1 << 26
    col27.append(hub_adj)
    check_exact_edge_partition(col27, n27, "R_7(P_6) K_27")
    for c in range(6):
        comps = connected_components(col27[c], n27)
        if sorted(len(comp) for comp in comps) != [1, 1, 5, 5, 5, 5, 5]:
            fail(f"K_27 color {c} component sizes wrong")
        if has_path_of_order(col27[c], n27, 6):
            fail(f"K_27 color {c} contains P_6")
    if has_path_of_order(col27[6], n27, 6):
        fail("K_27 hub color 6 contains P_6")
    if not has_path_of_order(col27[6], n27, 5):
        fail("K_27 hub color 6 should contain P_5")
    # Upper bound check at n = 28
    if not (7 * ex_path(28, 5) < comb2(28)):
        fail("Upper bound check failed for R_7(P_6) <= 28")

    # 3c. R_9(P_6) = 36 via RTD(5, 7) lifting K_7 = (K_5 u K_2) U K_{5,2} on K_35
    n35 = 35
    col35 = [[0] * n35 for _ in range(9)]
    # Vertex (g, y) -> g * 7 + y for g in 0..4, y in 0..6
    # Colors 0..6: parallel classes c in F_7, blocks {(g, (c*g + b) % 7) : g in 0..4}
    for c in range(7):
        for b in range(7):
            block = [g * 7 + ((c * g + b) % 7) for g in range(5)]
            for i in range(5):
                for j in range(i + 1, 5):
                    u, v = block[i], block[j]
                    col35[c][u] |= 1 << v
                    col35[c][v] |= 1 << u
    # Colors 7 and 8: inside each group g in 0..4, color 7 = K_5 on {0..4} u K_2 on {5,6}, color 8 = K_{5,2}
    for g in range(5):
        base = g * 7
        for i in range(5):
            for j in range(i + 1, 5):
                u, v = base + i, base + j
                col35[7][u] |= 1 << v
                col35[7][v] |= 1 << u
        u, v = base + 5, base + 6
        col35[7][u] |= 1 << v
        col35[7][v] |= 1 << u
        for i in range(5):
            for j in (5, 6):
                u, v = base + i, base + j
                col35[8][u] |= 1 << v
                col35[8][v] |= 1 << u
    check_exact_edge_partition(col35, n35, "R_9(P_6) K_35")
    for c in range(9):
        comps = connected_components(col35[c], n35)
        for comp in comps:
            if component_has_path(col35[c], comp, 6):
                fail(f"K_35 color {c} contains P_6 in component {comp}")
    # Upper bound check at n = 36 (uniqueness tie-break)
    if 9 * ex_path(36, 5) != comb2(36) or (36 % 5 != 1) or ((36 - 1) % 4 == 0):
        fail("Upper bound check failed for R_9(P_6) <= 36")

    # 3d. R_9(P_8) = 53 via AG(2, 7) + K_3 join empty_49 on K_52
    ag7 = build_ag2_coloring(7)
    check_exact_edge_partition(ag7, 49, "AG(2,7)")
    n52 = 52
    col52 = [ag7[c] + [0, 0, 0] for c in range(8)]
    hub52 = [0] * n52
    hubs = (49, 50, 51)
    for i in range(3):
        for j in range(i + 1, 3):
            hub52[hubs[i]] |= 1 << hubs[j]
            hub52[hubs[j]] |= 1 << hubs[i]
    for h in hubs:
        for v in range(49):
            hub52[h] |= 1 << v
            hub52[v] |= 1 << h
    col52.append(hub52)
    check_exact_edge_partition(col52, n52, "R_9(P_8) K_52")
    for c in range(8):
        comps = connected_components(col52[c], n52)
        if sorted(len(comp) for comp in comps) != [1, 1, 1, 7, 7, 7, 7, 7, 7, 7]:
            fail(f"K_52 color {c} component sizes wrong")
    # Verify color 8 is exact K_3 join empty_49 (every non-hub has degree 3 and neighborhood == {49, 50, 51})
    full_mask_52 = (1 << 52) - 1
    hub_mask = (1 << 49) | (1 << 50) | (1 << 51)
    for v in range(49):
        if col52[8][v] != hub_mask:
            fail(f"K_52 hub color 8 non-hub vertex {v} has wrong neighborhood")
    for h in hubs:
        if col52[8][h] != (full_mask_52 ^ (1 << h)):
            fail(f"K_52 hub color 8 hub vertex {h} is not universal")
    # Also run direct exhaustive path check on K_3 join empty_8 (representative hub-join order 11)
    adj_k3_e8 = [0] * 11
    for i in range(3):
        for j in range(i + 1, 3):
            adj_k3_e8[i] |= 1 << j
            adj_k3_e8[j] |= 1 << i
    for h in range(3):
        for v in range(3, 11):
            adj_k3_e8[h] |= 1 << v
            adj_k3_e8[v] |= 1 << h
    if has_path_of_order(adj_k3_e8, 11, 8) or not has_path_of_order(adj_k3_e8, 11, 7):
        fail("Direct check on K_3 join empty_8 failed")
    # Upper bound check at n = 53
    if comb2(53) - 9 * ex_path(53, 7) != 1:
        fail("Upper bound check failed for R_9(P_8) <= 53")

    print(
        "[PASS] Check 3: Explicit colorings verified: R_6(P_6)=26 (K_25, 300 edges), "
        "R_7(P_6)=28 (K_27, 351 edges), R_9(P_6)=36 (K_35, 595 edges), "
        "and R_9(P_8)=53 (K_52, 1326 edges; exact upper-bound margin +1)."
    )


def verify_hub_join_lemma():
    cases = [
        (1, 2, 2),
        (1, 2, 3),
        (2, 1, 3),
        (2, 1, 4),
        (3, 1, 4),
        (3, 1, 5),
        (1, 3, 2),
        (1, 3, 3),
        (2, 2, 3),
    ]
    for h, g, u in cases:
        n = h + u * g
        adj = [0] * n
        # Hubs: 0..h-1
        for i in range(h):
            for j in range(i + 1, h):
                adj[i] |= 1 << j
                adj[j] |= 1 << i
        # Cliques: u copies of K_g
        for blk in range(u):
            base = h + blk * g
            for i in range(g):
                for j in range(i + 1, g):
                    adj[base + i] |= 1 << (base + j)
                    adj[base + j] |= 1 << (base + i)
        # Join hubs to all clique vertices
        for i in range(h):
            for v in range(h, n):
                adj[i] |= 1 << v
                adj[v] |= 1 << i
        expected_lp = h + (h + 1) * g
        if not has_path_of_order(adj, n, expected_lp):
            fail(f"K_{h} join ({u} K_{g}) missing path of order {expected_lp}")
        if has_path_of_order(adj, n, expected_lp + 1):
            fail(f"K_{h} join ({u} K_{g}) unexpectedly has path of order {expected_lp + 1}")
    print(f"[PASS] Check 4: Hub-join longest-path Lemma verified exhaustively on {len(cases)} instances.")


def verify_design_and_keevash_leaves():
    # 5a. Verify RGDD divisibility for general k in [4, 30]
    for k in range(4, 31):
        # r == 0 mod k: RGDD((k-1)^r, k) -> g = k-1, u = r
        for m in range(1, 10):
            r = m * k
            g, u = k - 1, r
            if (g * u) % k != 0 or (g * (u - 1)) % (k - 1) != 0:
                fail(f"RGDD((k-1)^r, k) divisibility failed at k={k}, r={r}")
            if (g * (u - 1)) // (k - 1) != r - 1:
                fail(f"RGDD((k-1)^r, k) parallel class count wrong at k={k}, r={r}")

        # r == -1 mod k and (k-2) | ((k-1)r - 1): RGDD((k-2)^u, k)
        found_sol = False
        for r in range(k - 1, 5 * k * (k - 2) + 1, k):
            v = (k - 1) * r - 1
            if v % (k - 2) == 0:
                found_sol = True
                u = v // (k - 2)
                g = k - 2
                if (g * u) % k != 0 or (g * (u - 1)) % (k - 1) != 0:
                    fail(f"RGDD((k-2)^u, k) divisibility failed at k={k}, r={r}")
                if (g * (u - 1)) // (k - 1) != r - 1:
                    fail(f"RGDD((k-2)^u, k) parallel class count wrong at k={k}, r={r}")
        if not found_sol:
            fail(f"No admissible r == -1 mod {k} with (k-2) | ((k-1)r - 1)")

        # Keevash (k-3)-regular leave decomposition for all sufficiently large r == -1 mod k
        # Check component graphs explicitly:
        # Odd k: K_{k-2} and K_{k-1} \ M (perfect matching)
        # Even k: K_{k-2} and K_k \ C_k (Hamiltonian cycle)
        if k % 2 == 1:
            c1, c2 = k - 2, k - 1
            # Build K_{k-1} \ M and verify simple, (k-3)-regular, order k-1 <= k
            m = k - 1
            adj = [0] * m
            for i in range(m):
                for j in range(i + 1, m):
                    if j == i + 1 and i % 2 == 0:
                        continue
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i
            for i in range(m):
                if bin(adj[i]).count("1") != k - 3:
                    fail(f"K_{m} \\ M not ({k-3})-regular at k={k}")
        else:
            c1, c2 = k - 2, k
            # Build K_k \ C_k and verify simple, (k-3)-regular, order k <= k
            m = k
            adj = [0] * m
            for i in range(m):
                for j in range(i + 1, m):
                    if (j - i) == 1 or (i == 0 and j == m - 1):
                        continue
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i
            for i in range(m):
                if bin(adj[i]).count("1") != k - 3:
                    fail(f"K_{m} \\ C_{m} not ({k-3})-regular at k={k}")

        # Verify every v = (k-1)r - 1 >= k^2 with r == -1 mod k is a nonnegative int comb of (c1, c2)
        # and satisfies Keevash Theorem 7.9 divisibility: k | v, (k-1) | (v - k + 2), C(k,2) | e(G)
        checked_v = 0
        for r in range(2 * k - 1, 2 * k + 60 * k, k):
            v = (k - 1) * r - 1
            if v < k * k:
                continue
            if v % k != 0:
                fail(f"Keevash k | v failed at k={k}, r={r}")
            deg_g = v - 1 - (k - 3)
            if deg_g % (k - 1) != 0 or deg_g // (k - 1) != r - 1:
                fail(f"Keevash degree divisibility failed at k={k}, r={r}")
            e_g = (v * deg_g) // 2
            if (v * deg_g) % 2 != 0 or e_g % comb2(k) != 0:
                fail(f"Keevash edge divisibility failed at k={k}, r={r}")
            # Find a, b >= 0 with a*c1 + b*c2 == v
            ok = False
            for b in range(c1):
                rem = v - b * c2
                if rem >= 0 and rem % c1 == 0:
                    ok = True
                    break
            if not ok:
                fail(f"Leave decomposition failed at k={k}, v={v} using ({c1}, {c2})")
            checked_v += 1
        if checked_v < 50:
            fail(f"Too few Keevash v checks for k={k}")

    # 5b. P_6 specific RGDD checks: r == 3 mod 5 (RGDD(2^{2r-1}, 5)), r == 4 mod 5 with 3|v or 7|v
    for r in range(8, 200, 5):  # r == 3 mod 5
        v = 4 * r - 2
        g, u = 2, 2 * r - 1
        if g * u != v or v % 5 != 0 or (g * (u - 1)) % 4 != 0 or (g * (u - 1)) // 4 != r - 1:
            fail(f"P_6 r==3 mod 5 RGDD failed at r={r}")

    for r in range(9, 400, 5):  # r == 4 mod 5
        v = 4 * r - 1
        if v % 3 == 0:
            u = v // 3
            if (3 * u) % 5 != 0 or (3 * (u - 1)) % 4 != 0 or (3 * (u - 1)) // 4 != r - 1:
                fail(f"P_6 r==4 mod 5 (3|v) RGDD failed at r={r}")
        if v % 7 == 0:
            u = v // 7
            if (7 * u) % 5 != 0 or (7 * (u - 1)) % 4 != 0 or (7 * (u - 1)) // 4 != r - 2:
                fail(f"P_6 r==4 mod 5 (7|v) RGDD failed at r={r}")

    print(
        "[PASS] Check 5: RGDD divisibility, regular-leave graph constructions, and Keevash Theorem 7.9 "
        "divisibility verified for all k in [4, 30] and all P_6 residue constructions."
    )


def verify_k15_obstruction():
    # Enumerate ALL 3x3 nonnegative integer matrices with all row sums and column sums equal to 5
    min_overlap = None
    matrix_count = 0
    for a00 in range(6):
        for a01 in range(6 - a00):
            a02 = 5 - a00 - a01
            for a10 in range(6 - a00):
                a20 = 5 - a00 - a10
                for a11 in range(min(6 - a10, 6 - a01)):
                    a12 = 5 - a10 - a11
                    a21 = 5 - a01 - a11
                    a22 = 5 - a20 - a21
                    if a12 < 0 or a21 < 0 or a22 < 0:
                        continue
                    if a02 + a12 + a22 != 5:
                        continue
                    matrix_count += 1
                    ov = (
                        comb2(a00) + comb2(a01) + comb2(a02)
                        + comb2(a10) + comb2(a11) + comb2(a12)
                        + comb2(a20) + comb2(a21) + comb2(a22)
                    )
                    if min_overlap is None or ov < min_overlap:
                        min_overlap = ov
    if min_overlap != 6:
        fail(f"Expected minimum pairwise overlap 6 for two K_5-factors on K_15, got {min_overlap}")
    # With 4 factors: sum c(e) = 120, sum C(c(e), 2) >= 6 * 6 = 36
    # Since n_2 + 3 n_3 + 6 n_4 <= 2 (n_2 + 2 n_3 + 3 n_4) = 2 (120 - U), U <= 120 - 18 = 102 < 105
    max_covered = 120 - (6 * min_overlap) // 2
    if max_covered != 102 or max_covered >= comb2(15):
        fail(f"K_15 obstruction bound failed: max_covered={max_covered}")

    print(
        f"[PASS] Check 6: Exhaustive check over all {matrix_count} 3x3 contingency tables (row/col sum 5) "
        f"confirms min pairwise overlap = {min_overlap}, so four K_5-factors cover at most {max_covered} < 105 edges of K_15."
    )


def main():
    verify_kopylov_deficit_and_n6_exhaustive()
    verify_edge_defect_and_tables()
    verify_explicit_colorings()
    verify_hub_join_lemma()
    verify_design_and_keevash_leaves()
    verify_k15_obstruction()
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
