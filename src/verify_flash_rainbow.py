"""Exact zero-float integer verification for tournament flashes and rainbows.

Certifies:
1. Exhaustive classification of all labeled 4-vertex (64 tournaments, 4 classes)
   and 5-vertex (1024 tournaments, 12 classes) tournaments for (2, 3)-walk-valid
   and (2, 3)-path-valid edge-colorings via canonical color-partition backtracking.
2. Explicit strongly connected (l, 3)-valid tournaments S_l of order l^2 - 2 and
   non-transitive extremal extensions T*_l of order l^2 for l = 3..10, checking
   tournament axioms, exact strong connectivity (and source/sink structure of T*_l),
   two-colorability (zero 3-rainbows), exact acyclicity of each color class, and
   exact maximum monochromatic walk length equal to l - 1.
3. Exact integer Erdos-Moser existence and Theorem 3 upper-bound certifications for
   explicit parameter tuples (l, k, n, tau_max) at k = 3, 4, 5 showing n < l^(k-1)
   with both n*(n-1)*...*(n-tau_max) < 2^((tau_max+1)*tau_max//2) and
   B(l, k; tau_max) < n.
4. Exact integer verification of the sharpened recurrence Corollary 3.2 versus
   the GIMSS24 Theorem 1.8 bound for concrete (l, k) pairs.
"""

import itertools
import sys


def require(cond, msg):
    if not cond:
        sys.stderr.write("VERIFICATION FAILURE: " + msg + "\n")
        sys.exit(1)


def ipow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def isqrt_ceil(m):
    require(m >= 0, "isqrt_ceil requires non-negative integer")
    if m == 0:
        return 0
    lo = 1
    hi = m
    while lo < hi:
        mid = (lo + hi) // 2
        if mid * mid >= m:
            hi = mid
        else:
            lo = mid + 1
    require(lo * lo >= m and (lo - 1) * (lo - 1) < m, "isqrt_ceil invariant failed")
    return lo


def canonical_tournaments(n):
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
    m = len(edges)
    perms = list(itertools.permutations(range(n)))
    counts = {}
    reps = {}
    total_labeled = 1 << m
    for mask in range(total_labeled):
        adj = [[0] * n for _ in range(n)]
        for idx, (i, j) in enumerate(edges):
            if (mask >> idx) & 1:
                adj[i][j] = 1
            else:
                adj[j][i] = 1
        best = None
        for p in perms:
            code = tuple(adj[p[i]][p[j]] for i, j in edges)
            if best is None or code < best:
                best = code
        if best not in counts:
            counts[best] = 1
            reps[best] = adj
        else:
            counts[best] += 1
    ordered_keys = sorted(counts.keys())
    result = [(reps[k], counts[k]) for k in ordered_keys]
    require(sum(mult for _, mult in result) == total_labeled, "labeled tournament count mismatch")
    return result


def verify_2_3_coloring(n, adj, col, path_mode):
    # Independently verify a candidate coloring has no 2-flash and no 3-rainbow walk/path.
    for i in range(n):
        require(adj[i][i] == 0, "self-loop in tournament")
        for j in range(i + 1, n):
            require(adj[i][j] + adj[j][i] == 1, "not a tournament")
    for u in range(n):
        for v in range(n):
            if adj[u][v]:
                c1 = col[u][v]
                require(c1 >= 0, "uncolored edge")
                for w in range(n):
                    if adj[v][w]:
                        c2 = col[v][w]
                        require(c2 != c1, "2-flash detected in witness")
                        for x in range(n):
                            if adj[w][x]:
                                c3 = col[w][x]
                                if c3 != c1 and c3 != c2:
                                    if not path_mode:
                                        require(False, "3-rainbow walk detected in witness")
                                    if len({u, v, w, x}) == 4:
                                        require(False, "3-rainbow path detected in witness")


def find_2_3_coloring(n, adj, path_mode):
    dir_edges = [(i, j) for i in range(n) for j in range(n) if adj[i][j]]
    m = len(dir_edges)
    col = [[-1] * n for _ in range(n)]
    in_cols = [set() for _ in range(n)]
    out_cols = [set() for _ in range(n)]

    def creates_3rainbow(u, v, c):
        # Case 1: u -> v -> w -> x
        for w in range(n):
            if adj[v][w] and col[v][w] != -1:
                c2 = col[v][w]
                if c2 == c:
                    continue
                if path_mode and (w == u or w == v):
                    continue
                for x in range(n):
                    if adj[w][x] and col[w][x] != -1:
                        c3 = col[w][x]
                        if c3 != c and c3 != c2:
                            if not path_mode or (x != u and x != v and x != w):
                                return True
        # Case 2: x -> u -> v -> w
        for x in range(n):
            if adj[x][u] and col[x][u] != -1:
                c1 = col[x][u]
                if c1 == c:
                    continue
                if path_mode and (x == u or x == v):
                    continue
                for w in range(n):
                    if adj[v][w] and col[v][w] != -1:
                        c3 = col[v][w]
                        if c3 != c and c3 != c1:
                            if not path_mode or (w != x and w != u and w != v):
                                return True
        # Case 3: x -> y -> u -> v
        for y in range(n):
            if adj[y][u] and col[y][u] != -1:
                c2 = col[y][u]
                if c2 == c:
                    continue
                if path_mode and (y == u or y == v):
                    continue
                for x in range(n):
                    if adj[x][y] and col[x][y] != -1:
                        c1 = col[x][y]
                        if c1 != c and c1 != c2:
                            if not path_mode or (x != y and x != u and x != v):
                                return True
        return False

    def backtrack(idx, next_c):
        if idx == m:
            return True
        u, v = dir_edges[idx]
        for c in range(next_c + 1):
            if c in in_cols[u] or c in out_cols[v]:
                continue
            if creates_3rainbow(u, v, c):
                continue
            col[u][v] = c
            added_out = c not in out_cols[u]
            added_in = c not in in_cols[v]
            out_cols[u].add(c)
            in_cols[v].add(c)
            if backtrack(idx + 1, next_c + (1 if c == next_c else 0)):
                return True
            col[u][v] = -1
            if added_out:
                out_cols[u].remove(c)
            if added_in:
                in_cols[v].remove(c)
        return False

    if backtrack(0, 0):
        verify_2_3_coloring(n, adj, col, path_mode)
        return col
    return None


def check_exhaustive_small():
    # n = 4: 64 labeled tournaments, 4 isomorphism classes
    classes4 = canonical_tournaments(4)
    require(len(classes4) == 4, "expected 4 isomorphism classes on 4 vertices")
    walk_classes4 = 0
    walk_labeled4 = 0
    path_classes4 = 0
    path_labeled4 = 0
    outdeg_list4 = []
    for adj, mult in classes4:
        degs = tuple(sorted(sum(row) for row in adj))
        w_col = find_2_3_coloring(4, adj, False)
        p_col = find_2_3_coloring(4, adj, True)
        if w_col is not None:
            walk_classes4 += 1
            walk_labeled4 += mult
            require(degs == (0, 1, 2, 3), "non-transitive 4-tournament passed (2,3)-walk check")
        else:
            require(degs != (0, 1, 2, 3), "transitive 4-tournament failed (2,3)-walk check")
        require(p_col is not None, "4-vertex tournament failed (2,3)-path check")
        path_classes4 += 1
        path_labeled4 += mult
        outdeg_list4.append((degs, mult))
    require(
        sorted(outdeg_list4)
        == [((0, 1, 2, 3), 24), ((0, 2, 2, 2), 8), ((1, 1, 1, 3), 8), ((1, 1, 2, 2), 24)],
        "unexpected n=4 outdegree-sequence distribution",
    )
    require(walk_classes4 == 1 and walk_labeled4 == 24, "unexpected n=4 walk count")
    require(path_classes4 == 4 and path_labeled4 == 64, "unexpected n=4 path count")

    # n = 5: 1024 labeled tournaments, 12 isomorphism classes
    classes5 = canonical_tournaments(5)
    require(len(classes5) == 12, "expected 12 isomorphism classes on 5 vertices")
    walk_classes5 = 0
    path_classes5 = 0
    for adj, mult in classes5:
        w_col = find_2_3_coloring(5, adj, False)
        p_col = find_2_3_coloring(5, adj, True)
        if w_col is not None:
            walk_classes5 += 1
        if p_col is not None:
            path_classes5 += 1
    require(walk_classes5 == 0, "found unexpected (2,3)-walk-valid 5-tournament")
    require(path_classes5 == 0, "found unexpected (2,3)-path-valid 5-tournament")

    print(
        f"EXHAUSTIVE_N4: classes=4 labeled=64 walk_valid_classes={walk_classes4} "
        f"walk_valid_labeled={walk_labeled4} path_valid_classes={path_classes4} "
        f"path_valid_labeled={path_labeled4}"
    )
    print(
        f"EXHAUSTIVE_N5: classes=12 labeled=1024 walk_valid_classes={walk_classes5} "
        f"path_valid_classes={path_classes5}"
    )


def build_grid_tournament(ell, include_corners):
    if include_corners:
        verts = [(x, y) for x in range(ell) for y in range(ell)]
    else:
        verts = [
            (x, y)
            for x in range(ell)
            for y in range(ell)
            if (x, y) != (0, 0) and (x, y) != (ell - 1, ell - 1)
        ]
    n = len(verts)
    adj = [[0] * n for _ in range(n)]
    col = [[0] * n for _ in range(n)]
    for i in range(n):
        x1, y1 = verts[i]
        for j in range(i + 1, n):
            x2, y2 = verts[j]
            if x1 < x2 or (x1 == x2 and y1 < y2):
                a, b = i, j
            else:
                a, b = j, i
            xa, ya = verts[a]
            xb, yb = verts[b]
            if xa == xb:
                adj[a][b] = 1
                col[a][b] = 2
            elif ya <= yb:
                adj[a][b] = 1
                col[a][b] = 1
            else:
                if ya == ell - 1 and yb == 0:
                    adj[a][b] = 1
                    col[a][b] = 1
                else:
                    adj[b][a] = 1
                    col[b][a] = 2
    return verts, adj, col


def check_monochromatic_longest_walk(n, adj, col, color_id):
    # Verify color_id subgraph is acyclic via Kahn's algorithm and compute exact longest walk length.
    indeg = [0] * n
    out_nbrs = [[] for _ in range(n)]
    for u in range(n):
        for v in range(n):
            if adj[u][v] and col[u][v] == color_id:
                out_nbrs[u].append(v)
                indeg[v] += 1
    queue = [v for v in range(n) if indeg[v] == 0]
    order = []
    head = 0
    while head < len(queue):
        u = queue[head]
        head += 1
        order.append(u)
        for v in out_nbrs[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                queue.append(v)
    require(len(order) == n, f"monochromatic cycle detected in color {color_id}")
    dp = [0] * n
    for u in order:
        for v in out_nbrs[u]:
            if dp[u] + 1 > dp[v]:
                dp[v] = dp[u] + 1
    return max(dp) if dp else 0


def bfs_distances(n, adj, start, reverse):
    dist = [-1] * n
    dist[start] = 0
    queue = [start]
    head = 0
    while head < len(queue):
        u = queue[head]
        head += 1
        for v in range(n):
            edge = adj[v][u] if reverse else adj[u][v]
            if edge and dist[v] == -1:
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist


def check_strong_family():
    for ell in range(3, 11):
        # 1. Strongly connected S_ell of order ell^2 - 2
        verts, adj, col = build_grid_tournament(ell, include_corners=False)
        n = len(verts)
        require(n == ell * ell - 2, f"unexpected |S_{ell}|")
        colors_seen = set()
        for i in range(n):
            require(adj[i][i] == 0, "self-loop in S_ell")
            for j in range(i + 1, n):
                require(adj[i][j] + adj[j][i] == 1, "not a tournament in S_ell")
            for j in range(n):
                if adj[i][j]:
                    c = col[i][j]
                    colors_seen.add(c)
                    if c == 1:
                        require(verts[i][0] < verts[j][0], "color-1 monotonicity failed")
                    elif c == 2:
                        require(verts[i][1] < verts[j][1], "color-2 monotonicity failed")
                    else:
                        require(False, "unexpected color in S_ell")
        require(colors_seen == {1, 2}, "S_ell must use exactly 2 colors")
        max1 = check_monochromatic_longest_walk(n, adj, col, 1)
        max2 = check_monochromatic_longest_walk(n, adj, col, 2)
        require(max1 == ell - 1 and max2 == ell - 1, f"expected longest flash {ell - 1} in S_{ell}")

        hub = verts.index((ell - 1, 0))
        d_fwd = bfs_distances(n, adj, hub, reverse=False)
        d_bwd = bfs_distances(n, adj, hub, reverse=True)
        require(min(d_fwd) >= 0 and min(d_bwd) >= 0, f"S_{ell} is not strongly connected")
        require(max(d_fwd) <= 3 and max(d_bwd) <= 2, f"hub distance bound exceeded in S_{ell}")

        # 2. Source-and-sink extension T*_ell of order ell^2
        verts2, adj2, col2 = build_grid_tournament(ell, include_corners=True)
        n2 = len(verts2)
        require(n2 == ell * ell, f"unexpected |T*_{ell}|")
        colors_seen2 = set()
        for i in range(n2):
            require(adj2[i][i] == 0, "self-loop in T*_ell")
            for j in range(i + 1, n2):
                require(adj2[i][j] + adj2[j][i] == 1, "not a tournament in T*_ell")
            for j in range(n2):
                if adj2[i][j]:
                    c = col2[i][j]
                    colors_seen2.add(c)
                    if c == 1:
                        require(verts2[i][0] < verts2[j][0], "color-1 monotonicity failed in T*_ell")
                    elif c == 2:
                        require(verts2[i][1] < verts2[j][1], "color-2 monotonicity failed in T*_ell")
                    else:
                        require(False, "unexpected color in T*_ell")
        require(colors_seen2 == {1, 2}, "T*_ell must use exactly 2 colors")
        src = verts2.index((0, 0))
        snk = verts2.index((ell - 1, ell - 1))
        require(sum(adj2[src]) == n2 - 1, f"(0,0) not global source in T*_{ell}")
        require(sum(adj2[snk]) == 0, f"(ell-1,ell-1) not global sink in T*_{ell}")
        m1 = check_monochromatic_longest_walk(n2, adj2, col2, 1)
        m2 = check_monochromatic_longest_walk(n2, adj2, col2, 2)
        require(m1 == ell - 1 and m2 == ell - 1, f"expected longest flash {ell - 1} in T*_{ell}")

        print(
            f"STRONG_FAMILY ell={ell}: |S_ell|={n} strong=True max_bwd={max(d_bwd)} "
            f"max_fwd={max(d_fwd)} max_flashes=({max1},{max2}) |T*_ell|={n2} "
            f"source_outdeg={sum(adj2[src])} sink_outdeg={sum(adj2[snk])}"
        )


def falling_factorial(n, r):
    res = 1
    for i in range(r):
        res *= n - i
    return res


def bound_theorem3_exact_int(ell, k, tau_max):
    require(k >= 3 and ell >= 2 and tau_max >= 1, "invalid parameters for Theorem 3 bound")
    a = (ell + 4) * tau_max + 2
    if k == 3:
        return a
    L_int = ell + 2 * isqrt_ceil(ell - 1)
    for j in range(4, k + 1):
        a = 2 * a + (1 << (2 * (j - 1))) + (1 + (4 * j - 7) * tau_max) * ipow(L_int, j - 2)
    return a


def check_erdos_moser_witnesses():
    # Exact integer witnesses proving existence of tournaments of order n < ell^(k-1)
    # with tr(T_n) <= tau_max and B_int(ell, k; tau_max) < n (hence forcing an ell-flash or k-rainbow).
    witnesses = [
        (3, 25, 554, 19),
        (3, 30, 649, 19),
        (3, 50, 1137, 21),
        (3, 100, 2395, 23),
        (4, 600, 213430217, 56),
        (4, 1000, 602393613, 59),
        (4, 2000, 2481333373, 63),
        (5, 1500, 4298552832249, 84),
        (5, 3000, 35630856841849, 91),
    ]
    for k, ell, n, tau_max in witnesses:
        tau = tau_max + 1
        target = ipow(ell, k - 1)
        require(n < target, f"witness n={n} not < {ell}^{k - 1}")
        lhs = falling_factorial(n, tau)
        rhs = 1 << ((tau * (tau - 1)) // 2)
        require(lhs < rhs, f"Erdos-Moser union bound failed for (k={k}, ell={ell}, n={n}, tau={tau})")
        bnd = bound_theorem3_exact_int(ell, k, tau_max)
        require(bnd < n, f"Theorem 3 bound {bnd} not < n={n}")
        # Also confirm the closed-form bound from Theorem 3(b) dominates the recursive bound
        L_int = ell + 2 * isqrt_ceil(ell - 1)
        # Closed form: (L_int / (L_int - 2)) * (1 + (4*k - 7)*tau_max) * L_int^(k-2) + 2 * 4^(k-1)
        # Check exact integer inequality: (L_int - 2) * bnd <= L_int * (1 + (4*k - 7)*tau_max) * L_int^(k-2) + (L_int - 2) * 2 * 4^(k-1)
        cf_num = L_int * (1 + (4 * k - 7) * tau_max) * ipow(L_int, k - 2) + (L_int - 2) * (1 << (2 * k - 1))
        require((L_int - 2) * bnd <= cf_num, "closed-form domination failed")
        print(
            f"EM_WITNESS k={k} ell={ell}: n={n} < ell^(k-1)={target} "
            f"tau_max={tau_max} B_rec={bnd} EM_strict=True"
        )


def check_sharpened_recurrence():
    # Verify Corollary 3.2 strict improvement over GIMSS24 Theorem 1.8 using exact integer squares:
    # Let M = ell + 2*sqrt(ell) (upper bound in GIMSS24 Thm 1.8 is M^k / ell = (1 + 2/sqrt(ell))^k * ell^(k-1))
    # and L = ell + 2*sqrt(ell - 1) < M.
    # For concrete square values ell = s^2 (s >= 2), sqrt(ell) = s is exact and L_int = ell + 2*s = M is exact!
    # Even using M = ell + 2*s > L, Corollary 3.2 gives:
    #   a_3 = ell^2,  a_k = 2 * a_{k-1} + M^{k-1}  (upper-bounding L by M)
    # while GIMSS24 Theorem 1.8 gives:
    #   G_k = M^k // ell  (exact integer when s | ell, since M = s*(s+2) and ell = s^2 -> M^k / s^2 = s^(k-2) * (s+2)^k).
    for s in [2, 3, 4, 5, 10]:
        ell = s * s
        require(isqrt_ceil(ell - 1) == s, "unexpected isqrt_ceil for square ell")
        M = ell + 2 * s
        a = ell * ell
        for k in range(3, 8):
            if k > 3:
                a = 2 * a + ipow(M, k - 1)
            # Exact closed form: (M - 2) * a == M^k - 2^(k-3) * (M^3 - (M - 2) * ell^2)
            lhs_cf = (M - 2) * a
            rhs_cf = ipow(M, k) - (1 << (k - 3)) * (ipow(M, 3) - (M - 2) * ell * ell)
            require(lhs_cf == rhs_cf, f"Corollary 3.2 closed-form mismatch at s={s}, k={k}")
            # GIMSS24 Theorem 1.8 bound: (1 + 2/s)^k * s^(2k-2) = (s + 2)^k * s^(k - 2)
            gimss = ipow(s + 2, k) * ipow(s, k - 2)
            require(a < gimss, f"Corollary 3.2 did not strictly improve GIMSS24 at ell={ell}, k={k}")
        print(f"RECURRENCE_IMPROVEMENT ell={ell} (s={s}): k=3..7 exact_closed_form=True strictly_beats_GIMSS24=True")


def main():
    check_exhaustive_small()
    check_strong_family()
    check_erdos_moser_witnesses()
    check_sharpened_recurrence()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
