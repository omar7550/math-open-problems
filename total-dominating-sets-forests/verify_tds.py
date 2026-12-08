"""Exact-integer verifier for minimum total dominating sets in forests.

Zero imports, zero floating-point arithmetic, zero division operators, and zero
assert statements. Every graph invariant, tree enumeration, and rational-power
inequality is checked in exact arbitrary-precision integer arithmetic.
"""


def fail(msg):
    raise SystemExit("FAIL: " + msg)


def check(cond, msg):
    if not cond:
        fail(msg)


def tree_tds_dp(n, adj):
    """Exact four-state tree DP using O(n) arithmetic operations; returns (gamma_t, Gamma_t)."""
    parent = [-1] * n
    order = []
    stack = [0]
    parent[0] = -2
    while stack:
        u = stack.pop()
        order.append(u)
        for v in adj[u]:
            if parent[v] == -1:
                parent[v] = u
                stack.append(v)
    check(len(order) == n, "Graph is not connected")
    edge_sum = 0
    for u in range(n):
        edge_sum += len(adj[u])
    check(edge_sum == 2 * (n - 1), "Graph is not a tree")

    inf = n + 10
    dp = [None] * n
    # State indices at vertex u:
    # 0: u in D, at least one child in D
    # 1: u in D, no child in D (requires parent in D)
    # 2: u not in D, at least one child in D
    # 3: u not in D, no child in D (requires parent in D)
    for idx in range(n - 1, -1, -1):
        u = order[idx]
        s0_g, s0_c = inf, 0
        s1_g, s1_c = 1, 1
        s2_g, s2_c = inf, 0
        s3_g, s3_c = 0, 1
        for v in adj[u]:
            if parent[v] != u:
                continue
            (c0_g, c0_c), (c1_g, c1_c), (c2_g, c2_c), (c3_g, c3_c) = dp[v]

            if c0_g < c1_g:
                vin_g, vin_c = c0_g, c0_c
            elif c1_g < c0_g:
                vin_g, vin_c = c1_g, c1_c
            else:
                vin_g, vin_c = c0_g, c0_c + c1_c

            if c2_g < c3_g:
                vout_g, vout_c = c2_g, c2_c
            elif c3_g < c2_g:
                vout_g, vout_c = c3_g, c3_c
            else:
                vout_g, vout_c = c2_g, c2_c + c3_c

            ns0_g, ns0_c = inf, 0
            for ag, ac, bg, bc in (
                (s0_g, s0_c, vin_g, vin_c),
                (s0_g, s0_c, vout_g, vout_c),
                (s1_g, s1_c, vin_g, vin_c),
            ):
                if ag < inf and bg < inf:
                    g = ag + bg
                    c = ac * bc
                    if g < ns0_g:
                        ns0_g, ns0_c = g, c
                    elif g == ns0_g:
                        ns0_c += c

            if s1_g < inf and vout_g < inf:
                ns1_g, ns1_c = s1_g + vout_g, s1_c * vout_c
            else:
                ns1_g, ns1_c = inf, 0

            ns2_g, ns2_c = inf, 0
            for ag, ac, bg, bc in (
                (s2_g, s2_c, c0_g, c0_c),
                (s2_g, s2_c, c2_g, c2_c),
                (s3_g, s3_c, c0_g, c0_c),
            ):
                if ag < inf and bg < inf:
                    g = ag + bg
                    c = ac * bc
                    if g < ns2_g:
                        ns2_g, ns2_c = g, c
                    elif g == ns2_g:
                        ns2_c += c

            if s3_g < inf and c2_g < inf:
                ns3_g, ns3_c = s3_g + c2_g, s3_c * c2_c
            else:
                ns3_g, ns3_c = inf, 0

            s0_g, s0_c = ns0_g, ns0_c
            s1_g, s1_c = ns1_g, ns1_c
            s2_g, s2_c = ns2_g, ns2_c
            s3_g, s3_c = ns3_g, ns3_c
        dp[u] = ((s0_g, s0_c), (s1_g, s1_c), (s2_g, s2_c), (s3_g, s3_c))

    (r0_g, r0_c), _, (r2_g, r2_c), _ = dp[0]
    if r0_g < r2_g:
        return r0_g, r0_c
    if r2_g < r0_g:
        return r2_g, r2_c
    return r0_g, r0_c + r2_c


def tree_tds_bruteforce(n, adj):
    """Exhaustive 2^n enumeration of all subsets for independent DP cross-check."""
    best_g = n + 1
    cnt = 0
    for mask in range(1, 1 << n):
        ok = True
        for u in range(n):
            has_nb = False
            for v in adj[u]:
                if (mask >> v) & 1:
                    has_nb = True
                    break
            if not has_nb:
                ok = False
                break
        if ok:
            sz = 0
            tmp = mask
            while tmp:
                tmp &= tmp - 1
                sz += 1
            if sz < best_g:
                best_g = sz
                cnt = 1
            elif sz == best_g:
                cnt += 1
    return best_g, cnt


def add_vertex(adj):
    adj.append([])
    return len(adj) - 1


def add_edge(adj, u, v):
    adj[u].append(v)
    adj[v].append(u)


def attach_legs(adj, hub, l, m):
    for _ in range(l):
        w = add_vertex(adj)
        v = add_vertex(adj)
        add_edge(adj, hub, w)
        add_edge(adj, w, v)
        for _ in range(m):
            leaf = add_vertex(adj)
            add_edge(adj, v, leaf)


def build_G(k, l, m):
    adj = []
    y = add_vertex(adj)
    for _ in range(k):
        x = add_vertex(adj)
        add_edge(adj, y, x)
        attach_legs(adj, x, l, m)
    return adj


def build_D(l1, l2, m):
    adj = []
    x1 = add_vertex(adj)
    y1 = add_vertex(adj)
    y2 = add_vertex(adj)
    x2 = add_vertex(adj)
    add_edge(adj, x1, y1)
    add_edge(adj, y1, y2)
    add_edge(adj, y2, x2)
    attach_legs(adj, x1, l1, m)
    attach_legs(adj, x2, l2, m)
    return adj


def build_CN(N, l, m):
    adj = []
    prev_x2 = -1
    for _ in range(N):
        x1 = add_vertex(adj)
        y1 = add_vertex(adj)
        y2 = add_vertex(adj)
        x2 = add_vertex(adj)
        add_edge(adj, x1, y1)
        add_edge(adj, y1, y2)
        add_edge(adj, y2, x2)
        attach_legs(adj, x1, l, m)
        attach_legs(adj, x2, l, m)
        if prev_x2 != -1:
            add_edge(adj, prev_x2, x1)
        prev_x2 = x2
    return adj


def build_dary_tree(d, depth, l1, l2, l_leaf, m):
    adj = []

    def build_subtree(cur_depth):
        x1 = add_vertex(adj)
        y1 = add_vertex(adj)
        y2 = add_vertex(adj)
        x2 = add_vertex(adj)
        add_edge(adj, x1, y1)
        add_edge(adj, y1, y2)
        add_edge(adj, y2, x2)
        attach_legs(adj, x1, l1, m)
        if cur_depth == 0:
            attach_legs(adj, x2, l_leaf, m)
        else:
            attach_legs(adj, x2, l2, m)
            for _ in range(d):
                child_x1 = build_subtree(cur_depth - 1)
                add_edge(adj, x2, child_x1)
        return x1

    build_subtree(depth)
    return adj


def lam_gt_rational(n, g, G, P, Q):
    """Exact test of lambda(F) > P / Q without floats or division."""
    two_n_minus_g = 2 * n - g
    check(two_n_minus_g > 0, "Invalid tree parameters: 2n - g <= 0")
    return (G * G) * (g ** g) * ((Q * Q) ** g) > (two_n_minus_g ** g) * ((P * P) ** g)


def lam_lt_rational(n, g, G, P, Q):
    """Exact test of lambda(F) < P / Q without floats or division."""
    two_n_minus_g = 2 * n - g
    check(two_n_minus_g > 0, "Invalid tree parameters: 2n - g <= 0")
    return (G * G) * (g ** g) * ((Q * Q) ** g) < (two_n_minus_g ** g) * ((P * P) ** g)


def canonical_rooted_code(adj, root, parent):
    """AHU canonical string encoding of a rooted tree for exact isomorphism checks."""
    child_codes = []
    for v in adj[root]:
        if v != parent:
            child_codes.append(canonical_rooted_code(adj, v, root))
    child_codes.sort()
    return "(" + "".join(child_codes) + ")"


def canonical_free_code(adj):
    """Canonical encoding of an unrooted tree via its 1 or 2 centers."""
    n = len(adj)
    deg = [len(adj[u]) for u in range(n)]
    rem = n
    leaves = [u for u in range(n) if deg[u] <= 1]
    while rem > 2:
        rem -= len(leaves)
        nxt = []
        for u in leaves:
            deg[u] = 0
            for v in adj[u]:
                if deg[v] > 0:
                    deg[v] -= 1
                    if deg[v] == 1:
                        nxt.append(v)
        leaves = nxt
    codes = [canonical_rooted_code(adj, c, -1) for c in leaves]
    codes.sort()
    return "|".join(codes)


def verify_all_unlabeled_trees_upto_19():
    """Exact centroid-decomposition enumeration of all 522,958 unlabeled trees on 2 <= n <= 19.

    Certifies:
    - Exact per-order counts match OEIS A000081 (rooted, 1 <= s <= 9) and OEIS A000055 (free, 2 <= n <= 19).
    - Zero trees of order 2 <= n <= 18 satisfy lambda(T) > 1.
    - Exactly one tree of order n = 19 satisfies lambda(T) > 1, and it is isomorphic to D(2,3;1).
    """
    inf = 100
    init_dp = ((inf, 0), (1, 1), (inf, 0), (0, 1))

    def combine_two(A, B):
        (s0_g, s0_c), (s1_g, s1_c), (s2_g, s2_c), (s3_g, s3_c) = A
        (c0_g, c0_c), (c1_g, c1_c), (c2_g, c2_c), (c3_g, c3_c) = B

        if c0_g < c1_g:
            vin_g, vin_c = c0_g, c0_c
        elif c1_g < c0_g:
            vin_g, vin_c = c1_g, c1_c
        else:
            vin_g, vin_c = c0_g, c0_c + c1_c

        if c2_g < c3_g:
            vout_g, vout_c = c2_g, c2_c
        elif c3_g < c2_g:
            vout_g, vout_c = c3_g, c3_c
        else:
            vout_g, vout_c = c2_g, c2_c + c3_c

        ns0_g, ns0_c = inf, 0
        for ag, ac, bg, bc in (
            (s0_g, s0_c, vin_g, vin_c),
            (s0_g, s0_c, vout_g, vout_c),
            (s1_g, s1_c, vin_g, vin_c),
        ):
            if ag < inf and bg < inf:
                g = ag + bg
                c = ac * bc
                if g < ns0_g:
                    ns0_g, ns0_c = g, c
                elif g == ns0_g:
                    ns0_c += c

        if s1_g < inf and vout_g < inf:
            ns1_g, ns1_c = s1_g + vout_g, s1_c * vout_c
        else:
            ns1_g, ns1_c = inf, 0

        ns2_g, ns2_c = inf, 0
        for ag, ac, bg, bc in (
            (s2_g, s2_c, c0_g, c0_c),
            (s2_g, s2_c, c2_g, c2_c),
            (s3_g, s3_c, c0_g, c0_c),
        ):
            if ag < inf and bg < inf:
                g = ag + bg
                c = ac * bc
                if g < ns2_g:
                    ns2_g, ns2_c = g, c
                elif g == ns2_g:
                    ns2_c += c

        if s3_g < inf and c2_g < inf:
            ns3_g, ns3_c = s3_g + c2_g, s3_c * c2_c
        else:
            ns3_g, ns3_c = inf, 0

        return ((ns0_g, ns0_c), (ns1_g, ns1_c), (ns2_g, ns2_c), (ns3_g, ns3_c))

    def eval_root(A):
        (r0_g, r0_c), _, (r2_g, r2_c), _ = A
        if r0_g < r2_g:
            return r0_g, r0_c
        if r2_g < r0_g:
            return r2_g, r2_c
        return r0_g, r0_c + r2_c

    def eval_edge(A, B):
        bg, bc = inf, 0
        for i, j in ((0, 0), (0, 1), (1, 0), (1, 1), (0, 2), (0, 3), (2, 0), (3, 0), (2, 2)):
            ag, ac = A[i]
            cg, cc = B[j]
            if ag < inf and cg < inf:
                g = ag + cg
                c = ac * cc
                if g < bg:
                    bg, bc = g, c
                elif g == bg:
                    bc += c
        return bg, bc

    # Build all canonical rooted trees of size 1 <= s <= 9 with their DP states and child lists.
    rooted_dp = [[] for _ in range(10)]
    rooted_children = [[] for _ in range(10)]
    rooted_dp[1] = [init_dp]
    rooted_children[1] = [()]

    for s in range(2, 10):
        dps = []
        kids = []

        def gen_rooted(rem, max_sz, max_idx, cur_dp, cur_kids):
            if rem == 0:
                dps.append(cur_dp)
                kids.append(cur_kids)
                return
            sz_hi = rem if rem < max_sz else max_sz
            for sz in range(sz_hi, 0, -1):
                lst = rooted_dp[sz]
                idx_hi = max_idx if sz == max_sz else len(lst) - 1
                for idx in range(idx_hi, -1, -1):
                    gen_rooted(rem - sz, sz, idx, combine_two(cur_dp, lst[idx]), cur_kids + ((sz, idx),))

        gen_rooted(s - 1, s - 1, len(rooted_dp[s - 1]) - 1, init_dp, ())
        rooted_dp[s] = dps
        rooted_children[s] = kids

    expected_a000081 = [1, 1, 2, 4, 9, 20, 48, 115, 286]
    actual_a000081 = [len(rooted_dp[s]) for s in range(1, 10)]
    check(actual_a000081 == expected_a000081, "Rooted tree counts mismatch OEIS A000081")

    def materialize_rooted(adj, sz, idx):
        u = add_vertex(adj)
        for c_sz, c_idx in rooted_children[sz][idx]:
            c = materialize_rooted(adj, c_sz, c_idx)
            add_edge(adj, u, c)
        return u

    # Cross-check combine_two / eval_root / eval_edge against tree_tds_dp on small trees.
    for s in range(2, 7):
        for idx in range(len(rooted_dp[s])):
            adj = []
            materialize_rooted(adj, s, idx)
            check(eval_root(rooted_dp[s][idx]) == tree_tds_dp(len(adj), adj), "Rooted DP cross-check failed")
    for idx1 in range(len(rooted_dp[4])):
        for idx2 in range(idx1, len(rooted_dp[4])):
            adj = []
            r1 = materialize_rooted(adj, 4, idx1)
            r2 = materialize_rooted(adj, 4, idx2)
            add_edge(adj, r1, r2)
            check(
                eval_edge(rooted_dp[4][idx1], rooted_dp[4][idx2]) == tree_tds_dp(len(adj), adj),
                "Bicentroid edge DP cross-check failed",
            )

    expected_a000055 = {
        2: 1,
        3: 1,
        4: 2,
        5: 3,
        6: 6,
        7: 11,
        8: 23,
        9: 47,
        10: 106,
        11: 235,
        12: 551,
        13: 1301,
        14: 3159,
        15: 7741,
        16: 19320,
        17: 48629,
        18: 123867,
        19: 317955,
    }

    total_trees = 0
    counterexamples = []

    for n in range(2, 20):
        cnt = [0]
        max_sub = (n - 1) >> 1

        def gen_unicentroid(rem, max_sz, max_idx, cur_dp, cur_kids):
            if rem == 0:
                cnt[0] += 1
                g, G = eval_root(cur_dp)
                if (G * G) * (g ** g) > ((2 * n - g) ** g):
                    counterexamples.append((n, "uni", g, G, cur_kids))
                return
            sz_hi = rem if rem < max_sz else max_sz
            for sz in range(sz_hi, 0, -1):
                lst = rooted_dp[sz]
                idx_hi = max_idx if sz == max_sz else len(lst) - 1
                for idx in range(idx_hi, -1, -1):
                    gen_unicentroid(
                        rem - sz,
                        sz,
                        idx,
                        combine_two(cur_dp, lst[idx]),
                        cur_kids + ((sz, idx),),
                    )

        gen_unicentroid(n - 1, max_sub, len(rooted_dp[max_sub]) - 1, init_dp, ())

        if (n & 1) == 0:
            half = n >> 1
            lst = rooted_dp[half]
            L = len(lst)
            for i in range(L):
                Ai = lst[i]
                for j in range(i, L):
                    cnt[0] += 1
                    g, G = eval_edge(Ai, lst[j])
                    if (G * G) * (g ** g) > ((2 * n - g) ** g):
                        counterexamples.append((n, "bi", g, G, ((half, i), (half, j))))

        check(cnt[0] == expected_a000055[n], "Free tree count mismatch at n=%d" % n)
        total_trees += cnt[0]

    check(total_trees == 522958, "Total unlabeled tree count mismatch")
    check(len(counterexamples) == 1, "Expected exactly 1 counterexample up to n=19, got %d" % len(counterexamples))
    ce_n, ce_kind, ce_g, ce_G, ce_kids = counterexamples[0]
    check((ce_n, ce_kind, ce_g, ce_G) == (19, "uni", 12, 105), "Unexpected counterexample invariants")

    # Materialize the unique n=19 counterexample and certify exact graph isomorphism with D(2,3;1).
    ce_adj = []
    root = add_vertex(ce_adj)
    for c_sz, c_idx in ce_kids:
        c = materialize_rooted(ce_adj, c_sz, c_idx)
        add_edge(ce_adj, root, c)
    check(len(ce_adj) == 19, "Materialized counterexample order mismatch")
    check(tree_tds_dp(19, ce_adj) == (12, 105), "Materialized counterexample DP mismatch")
    d23_adj = build_D(2, 3, 1)
    check(
        canonical_free_code(ce_adj) == canonical_free_code(d23_adj),
        "Unique n=19 counterexample is not isomorphic to D(2,3;1)",
    )
    return total_trees


def main():
    # 1. Cross-check DP against brute-force enumeration on small trees.
    bf_cases = [
        ("G(1,1,1)", build_G(1, 1, 1)),
        ("G(2,1,1)", build_G(2, 1, 1)),
        ("D(1,1;1)", build_D(1, 1, 1)),
        ("D(1,2;1)", build_D(1, 2, 1)),
        ("D(2,2;1)", build_D(2, 2, 1)),
    ]
    for name, adj in bf_cases:
        n = len(adj)
        g_dp, G_dp = tree_tds_dp(n, adj)
        g_bf, G_bf = tree_tds_bruteforce(n, adj)
        check((g_dp, G_dp) == (g_bf, G_bf), "DP vs brute-force mismatch on " + name)
    print("PASS [1/7]: Tree DP matches brute-force subset enumeration on all 5 small test trees.")

    # 2. Verify Petr-Portier-Versteegen benchmarks G(3,16,3) and unique F' maximizer G(5,28,6).
    for (k, l, m) in ((3, 16, 3), (5, 28, 6)):
        adj = build_G(k, l, m)
        n = len(adj)
        g, G = tree_tds_dp(n, adj)
        exp_n = k * l * m + 2 * k * l + k + 1
        exp_g = 2 * k * l + 1
        exp_G = k * (((m + 1) ** l - m ** l) ** k)
        check(n == exp_n and g == exp_g and G == exp_G, "Formula mismatch on G(%d,%d,%d)" % (k, l, m))

    n_g5 = 1126
    g_g5 = 281
    G_g5 = 5 * ((7 ** 28 - 6 ** 28) ** 5)
    check(lam_gt_rational(n_g5, g_g5, G_g5, 100101, 100000), "G(5,28,6) failed lower bound 1.00101")
    check(lam_lt_rational(n_g5, g_g5, G_g5, 100102, 100000), "G(5,28,6) failed upper bound 1.00102")
    print("PASS [2/7]: Exact DP verifies G(3,16,3) and G(5,28,6) with 1.00101 < lam(G(5,28,6)) < 1.00102.")

    # 3. Exhaustive exact-integer proof over the analytically certified finite box
    #    3 <= k <= 36, 1 <= l <= 54, 2 <= m <= 24 that G(5,28,6) is the UNIQUE maximizer.
    P = 100101
    Q = 100000
    P2 = P * P
    Q2 = Q * Q
    checked = 0
    exceeded = []
    for k in range(3, 37):
        for m in range(2, 25):
            p_m1 = m + 1
            p_m = m
            for l in range(1, 55):
                checked += 1
                g = 2 * k * l + 1
                two_n_minus_g = 2 * k * l * (m + 1) + 2 * k + 1
                diff = p_m1 - p_m
                G2 = (k * k) * (diff ** (2 * k))
                lhs1 = G2 * (g ** g)
                rhs1 = two_n_minus_g ** g
                if lhs1 > rhs1:
                    if lhs1 * (Q2 ** g) >= rhs1 * (P2 ** g):
                        exceeded.append((k, l, m))
                p_m1 *= m + 1
                p_m *= m
    check(checked == 34 * 23 * 54, "Unexpected finite box size")
    check(exceeded == [(5, 28, 6)], "Unexpected maximizers in finite box: " + str(exceeded))
    print(
        "PASS [3/7]: Exhaustive exact-integer check of all %d triples in [3..36]x[1..54]x[2..24] confirms G(5,28,6) is unique >= 1.00101."
        % checked
    )

    # 4. Verify double-hub trees D(2,3;1) (19 vertices), D(3,3;1) (22 vertices), and D(4,4;1) (28 vertices).
    d_cases = [
        (2, 3, 1, 19, 12, 105, 100123, 100000),
        (3, 3, 1, 22, 14, 225, 100581, 100000),
        (4, 4, 1, 28, 18, 961, 100797, 100000),
    ]
    for l1, l2, m, exp_n, exp_g, exp_G, P_lb, Q_lb in d_cases:
        adj = build_D(l1, l2, m)
        n = len(adj)
        g, G = tree_tds_dp(n, adj)
        form_G = (2 * ((m + 1) ** l1) - (m ** l1)) * (2 * ((m + 1) ** l2) - (m ** l2))
        check(n == exp_n and g == exp_g and G == exp_G and G == form_G, "Mismatch on D(%d,%d;%d)" % (l1, l2, m))
        check(lam_gt_rational(n, g, G, P_lb, Q_lb), "Lower bound failed on D(%d,%d;%d)" % (l1, l2, m))
    check(105 * (6 ** 6) > 13 ** 6, "Direct integer check for D(2,3;1) failed")
    check(961 * (9 ** 9) > 19 ** 9, "Direct integer check for D(4,4;1) failed")
    print(
        "PASS [4/7]: Exact DP verifies D(2,3;1) (n=19, lam>1.00123), D(3,3;1) (n=22, lam>1.00581), D(4,4;1) (n=28, lam>1.00797)."
    )

    # 5. Verify hub-to-hub chains C_N(3, 1) for N = 1..6 via exact DP, exact recurrence, and asymptotic limit > 1.01037.
    A = 8
    B = 7
    s_prev = A + B
    s_curr = A * A + 3 * A * B
    s_seq = [s_prev, s_curr]
    for _ in range(4):
        s_next = 2 * A * s_curr - A * (A - B) * s_prev
        s_seq.append(s_next)
        s_prev, s_curr = s_curr, s_next

    for N in range(1, 7):
        adj = build_CN(N, 3, 1)
        n = len(adj)
        g, G = tree_tds_dp(n, adj)
        check(n == 22 * N and g == 14 * N and G == s_seq[N - 1] * s_seq[N - 1], "Mismatch on C_%d(3,1)" % N)
    check(lam_gt_rational(44, 28, s_seq[1] * s_seq[1], 100801, 100000), "C_2(3,1) bound failed")
    check(lam_gt_rational(132, 84, s_seq[5] * s_seq[5], 100958, 100000), "C_6(3,1) bound failed")

    # Exact integer certificate for asymptotic limit (8 + sqrt(56))^(1/7) * (15/7)^(-1/2) > 101037 / 100000:
    # Equivalent to (120 + 16*sqrt(56)) * 7^7 * Q^14 > 15^7 * P^14.
    P_lim = 101037
    Q_lim = 100000
    rhs_diff = (15 ** 7) * (P_lim ** 14) - 120 * (7 ** 7) * (Q_lim ** 14)
    check(rhs_diff > 0, "Sign check failed for asymptotic limit")
    check(256 * 56 * ((7 ** 7) * (Q_lim ** 14)) ** 2 > rhs_diff * rhs_diff, "Asymptotic chain limit > 1.01037 failed")
    print("PASS [5/7]: Exact DP verifies C_1(3,1)..C_6(3,1) recurrence S_N^2 and limit > 1.01037.")

    # 6. Verify 4-ary P4-block trees T_{4,D} (l1=3, l2=0, l_leaf=4, m=1):
    #    full exact DP on T_{4,1} (n=113), T_{4,2} (n=465), T_{4,3} (n=1873), plus exact recurrence to D=5.
    A1, B1 = 8, 7
    A2, B2 = 1, 0
    Al, Bl = 16, 15
    d = 4
    b_yes = A1 + A1
    b_no = A1 + B1
    a0, a1 = Bl, Al
    num_int = 0
    num_leaf = 1
    for depth in range(1, 6):
        nb_yes = A1 * (b_no ** d) + A1 * (b_yes ** d)
        nb_no = A1 * (b_no ** d) + B1 * (b_yes ** d)
        b_yes, b_no = nb_yes, nb_no

        tot = (a0 + a1) ** d
        all_1 = a1 ** d
        na1 = A2 * tot
        na0 = A2 * (tot - all_1) + B2 * all_1
        a0, a1 = na0, na1

        num_int += num_leaf
        num_leaf *= d
        N_blk = num_int + num_leaf
        total_legs = N_blk * 3 + num_leaf * 4
        n_t = 4 * N_blk + 3 * total_legs
        g_t = 2 * N_blk + 2 * total_legs
        G_t = (a0 + a1) * b_no
        if depth <= 3:
            adj = build_dary_tree(d, depth, 3, 0, 4, 1)
            check(len(adj) == n_t, "Order mismatch on T_{4,%d}" % depth)
            g_dp, G_dp = tree_tds_dp(n_t, adj)
            check(g_dp == g_t and G_dp == G_t, "DP mismatch on T_{4,%d}" % depth)
        if depth == 3:
            check(lam_gt_rational(n_t, g_t, G_t, 101044, 100000), "T_{4,3} bound > 1.01044 failed")
        if depth == 5:
            check(lam_gt_rational(n_t, g_t, G_t, 101049, 100000), "T_{4,5} bound > 1.01049 failed")
    print(
        "PASS [6/7]: Exact DP verifies T_{4,1}..T_{4,3} (n=1873, lam>1.01044) and recurrence verifies T_{4,5} (lam>1.01049)."
    )

    # 7. Exhaustive exact-integer enumeration of all 522,958 unlabeled trees on 2 <= n <= 19.
    total_free = verify_all_unlabeled_trees_upto_19()
    print(
        "PASS [7/7]: Exhaustive exact-integer check of all %d unlabeled trees on 2 <= n <= 19 (OEIS A000055) certifies D(2,3;1) is the unique counterexample with lambda(T) > 1."
        % total_free
    )
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
