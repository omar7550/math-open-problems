#!/usr/bin/env python3
"""Exact zero-float verification for multicolor homomorphic Turan-Ramsey lower bounds
and the exponential refutation of Conlon-Fox-Wigderson Conjecture 5.3 on multicolor
book size Ramsey numbers.

Pure Python standard library only. Uses exact integer and Fraction arithmetic
throughout (no floating-point operations, no `/` division operator, no `assert`).
"""

from fractions import Fraction
import math


def check(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION FAILED: " + msg)


# ---------------------------------------------------------------------------
# 1. Exact verification of Theorem 1 peeling + max-cut coloring algorithm
#    on concrete dense/sparse host graphs (confirming zero monochromatic H)
# ---------------------------------------------------------------------------
def build_c5_2coloring_k5():
    """Standard 2-coloring of K_5 into two C_5's (no monochromatic K_3)."""
    col = [[0] * 5 for _ in range(5)]
    for i in range(5):
        for j in range(i + 1, 5):
            d = min((j - i) % 5, (i - j) % 5)
            c = 1 if d == 1 else 2
            col[i][j] = col[j][i] = c
    return col


def has_clique(adj, k):
    """Exact backtracking test for existence of K_k in undirected graph adj (list of bitmasks)."""
    n = len(adj)
    def bt(cand_mask, need):
        if need == 0:
            return True
        if cand_mask.bit_count() < need:
            return False
        m = cand_mask
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            if bt(m & adj[v], need - 1):
                return True
        return False
    return bt((1 << n) - 1, k)


def verify_k5_2coloring_and_homomorphic_separation():
    print("[1/6] Verifying homomorphic Ramsey separation r_hom(C_5; 2) = 5 < 6 <= r(K_3; 2) and Schur construction s(c)...")
    # 1a. K_5 2-coloring into two C_5's has no monochromatic K_3 (so r(K_3; 2) >= 6)
    col5 = build_c5_2coloring_k5()
    for c in (1, 2):
        adj = [0] * 5
        for i in range(5):
            for j in range(5):
                if col5[i][j] == c:
                    adj[i] |= (1 << j)
        check(not has_clique(adj, 3), f"K_5 coloring has monochromatic K_3 in color {c}")

    # 1b. Exhaustively check all 2^{10} = 1024 2-colorings of K_5 contain a monochromatic K_3 or C_5
    #     (proving r_hom(C_5; 2) <= 5), while K_4 = P_4 U P_4 is bipartite in both colors (proving >= 5).
    edges5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    check(len(edges5) == 10, "K_5 has 10 edges")
    def has_odd_cycle_k5(adj):
        # On 5 vertices, non-bipartite <=> contains K_3 or C_5!
        # Check 2-colorability by BFS/DFS
        color = [-1] * 5
        for start in range(5):
            if color[start] != -1:
                continue
            color[start] = 0
            stack = [start]
            while stack:
                u = stack.pop()
                m = adj[u]
                while m:
                    lsb = m & -m
                    v = lsb.bit_length() - 1
                    m ^= lsb
                    if color[v] == -1:
                        color[v] = 1 - color[u]
                        stack.append(v)
                    elif color[v] == color[u]:
                        return True
        return False

    for mask in range(1 << 10):
        adj1 = [0] * 5
        adj2 = [0] * 5
        for idx, (u, v) in enumerate(edges5):
            if (mask >> idx) & 1:
                adj1[u] |= (1 << v)
                adj1[v] |= (1 << u)
            else:
                adj2[u] |= (1 << v)
                adj2[v] |= (1 << u)
        check(has_odd_cycle_k5(adj1) or has_odd_cycle_k5(adj2),
              f"K_5 2-coloring {mask} has both colors bipartite")

    # Verify K_4 = P_4 U P_4 decomposition into two bipartite graphs
    p4_edges = {(0, 1), (1, 2), (2, 3)}
    adj1 = [0] * 4
    adj2 = [0] * 4
    for i in range(4):
        for j in range(i + 1, 4):
            if (i, j) in p4_edges:
                adj1[i] |= (1 << j); adj1[j] |= (1 << i)
            else:
                adj2[i] |= (1 << j); adj2[j] |= (1 << i)
    # Check both are bipartite on 4 vertices
    for adj in (adj1, adj2):
        # 2-coloring check
        col = [-1] * 4
        bipartite = True
        for st in range(4):
            if col[st] != -1:
                continue
            col[st] = 0
            stk = [st]
            while stk:
                u = stk.pop()
                m = adj[u]
                while m:
                    lsb = m & -m
                    v = lsb.bit_length() - 1
                    m ^= lsb
                    if col[v] == -1:
                        col[v] = 1 - col[u]
                        stk.append(v)
                    elif col[v] == col[u]:
                        bipartite = False
        check(bipartite, "K_4 decomposition color not bipartite")

    # 1c. Verify explicit Schur sum-free construction lengths s(c) = (3^c - 1)//2 for c = 1..5
    #     and check sum-freeness exhaustively for c = 1..4.
    S_sets = [None] * 6
    S_sets[1] = [1]  # 1-indexed colors for {1..s(1)}
    check(len(S_sets[1]) == (3 ** 1 - 1) // 2, "Schur size mismatch at c=1")
    for c in range(2, 6):
        prev = S_sets[c - 1]
        s_prev = len(prev)
        s_new = 3 * s_prev + 1
        cur = [0] * s_new
        for x in range(1, s_prev + 1):
            cur[x - 1] = prev[x - 1]
            cur[2 * s_prev + 1 + x - 1] = prev[x - 1]
        for x in range(s_prev + 1, 2 * s_prev + 2):
            cur[x - 1] = c
        check(len(cur) == (3 ** c - 1) // 2, f"Schur size mismatch at c={c}")
        S_sets[c] = cur
    for c in range(1, 5):
        cur = S_sets[c]
        s_cur = len(cur)
        for x in range(1, s_cur + 1):
            cx = cur[x - 1]
            for y in range(x, s_cur - x + 1):
                if cur[y - 1] == cx:
                    check(cur[x + y - 1] != cx,
                          f"Schur coloring not sum-free at c={c}: {x}+{y}={x+y}")

    # Verify exponential separation ratio (3^c + 3) > 2*(2^c + 1) for all c >= 3
    for c in range(3, 50):
        check(3 ** c + 3 > 2 * (2 ** c + 1), f"Schur vs 2^c+1 failed at c={c}")
    print("    Verified r_hom(C_5; 2) = 5 < 6 <= r(K_3; 2) (all 1024 K_5 colorings + C_5 U C_5) and Schur s(c) = (3^c-1)/2 (c=1..5, sum-free c=1..4): PASS.")


# ---------------------------------------------------------------------------
# 2. Constructive verification of Theorem 1 peeling + max-cut coloring on
#    concrete graphs for q = 3, H = B_2^(2) (v=4, m=3, Delta=3, R=r(K_3;2)-1=5)
# ---------------------------------------------------------------------------
def run_theorem1_coloring(n_verts, edges, m, delta, R, k_colors_matrix):
    """Run the exact Theorem 1 peeling + local-max-cut algorithm and verify
    the resulting q-coloring avoids color-q H (by |V_s|<=m or maxdeg<delta)
    and maps every color c in 1..q-1 homomorphically into k_colors_matrix."""
    adj = [set() for _ in range(n_verts)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    rem = set(range(n_verts))
    order = []
    D = []
    while rem:
        best_v = max(rem, key=lambda v: (len(adj[v] & rem), -v))
        deg = len(adj[best_v] & rem)
        order.append(best_v)
        D.append(deg)
        rem.remove(best_v)

    def get_D(idx_1based):
        return D[idx_1based - 1] if idx_1based <= n_verts else 0

    # Find smallest j* in 1..R-1 with D(j* m) < (R - j*) * delta
    j_star = None
    for j in range(1, R):
        if get_D(j * m) < (R - j) * delta:
            j_star = j
            break
    check(j_star is not None, "j* must exist when e(G) < C(R,2)*delta*m")

    parts = [set() for _ in range(R)]
    for j in range(1, j_star + 1):
        lo = (j - 1) * m
        hi = min(j * m, n_verts)
        for idx in range(lo, hi):
            parts[j - 1].add(order[idx])
        check(len(parts[j - 1]) <= m, "peeled part size must be <= m")

    tail = order[j_star * m:]
    # Put all tail vertices initially in part j_star, then improve cut greedily until locally optimal
    part_of = {}
    for v in tail:
        part_of[v] = j_star
        parts[j_star].add(v)
    tail_set = set(tail)
    improved = True
    while improved:
        improved = False
        for v in tail:
            cur_p = part_of[v]
            nbrs_tail = adj[v] & tail_set
            # Count internal neighbors in each candidate part j_star..R-1
            best_p = cur_p
            best_in = len(nbrs_tail & parts[cur_p])
            for cand_p in range(j_star, R):
                cnt = len(nbrs_tail & parts[cand_p])
                if cnt < best_in:
                    best_in = cnt
                    best_p = cand_p
            if best_p != cur_p:
                parts[cur_p].remove(v)
                parts[best_p].add(v)
                part_of[v] = best_p
                improved = True

    # Verify every part s >= j_star has max degree < delta!
    for s in range(j_star, R):
        for v in parts[s]:
            deg_in = len(adj[v] & parts[s])
            check(deg_in < delta, f"internal degree {deg_in} >= {delta} in part {s}")

    # Assign full vertex->part map and check color-q (internal) and colors 1..q-1 (between parts)
    v2p = {}
    for s in range(R):
        for v in parts[s]:
            v2p[v] = s
    check(len(v2p) == n_verts, "partition must cover all vertices")

    # Check that for each color c in 1..q-1, the edges of color c contain no K_3 (for K_5 coloring)!
    adj_c = {1: [0] * n_verts, 2: [0] * n_verts}
    for u, v in edges:
        pu, pv = v2p[u], v2p[v]
        if pu != pv:
            c = k_colors_matrix[pu][pv]
            adj_c[c][u] |= (1 << v)
            adj_c[c][v] |= (1 << u)
    return parts, adj_c, j_star, tail


def verify_theorem1_instances():
    print("[2/6] Verifying Theorem 1 peeling + max-cut coloring algorithm on adversarial test graphs...")
    col5 = build_c5_2coloring_k5()
    # Parameters: q = 3, H = B_2^(2) (4 vertices, m=3, delta=3, omega=3, R=r(K_3;2)-1=5)
    # Threshold: C(5, 2) * 3 * 3 = 10 * 9 = 90 edges.
    # Test 1: Clique K_13 (78 edges < 90) + 11 extra edges to a star vertex (89 edges = threshold - 1).
    edges_a = [(i, j) for i in range(13) for j in range(i + 1, 13)]
    for j in range(11):
        edges_a.append((13, j))
    check(len(edges_a) == 89, "Test A must have 89 edges")
    _, adj_c, _, _ = run_theorem1_coloring(14, edges_a, m=3, delta=3, R=5, k_colors_matrix=col5)
    for c in (1, 2):
        check(not has_clique(adj_c[c], 3), f"Test A has K_3 in color {c}")

    # Test 2: Complete bipartite K_{9, 9} (81 edges) + 8 edges inside left part (89 edges = threshold - 1).
    edges_b = [(i, 9 + j) for i in range(9) for j in range(9)] + [(i, i + 1) for i in range(8)]
    check(len(edges_b) == 89, "Test B must have 89 edges")
    _, adj_c, _, _ = run_theorem1_coloring(18, edges_b, m=3, delta=3, R=5, k_colors_matrix=col5)
    for c in (1, 2):
        check(not has_clique(adj_c[c], 3), f"Test B has K_3 in color {c}")

    # Test 3a: Genuine N < j* m (U = empty) with j* = 1: K_2 (N = 2 < 3 = 1 * 3).
    edges_c1 = [(0, 1)]
    parts_c1, adj_c1, j_star_c1, tail_c1 = run_theorem1_coloring(
        2, edges_c1, m=3, delta=3, R=5, k_colors_matrix=col5
    )
    check(j_star_c1 == 1 and 2 < j_star_c1 * 3 and len(tail_c1) == 0,
          f"Test C1 did not exercise j*=1, N<j*m, U=empty: j*={j_star_c1}, tail={len(tail_c1)}")
    for s in range(j_star_c1, 5):
        check(len(parts_c1[s]) == 0, "Test C1 tail parts must be empty")
    for c in (1, 2):
        check(not has_clique(adj_c1[c], 3), f"Test C1 has K_3 in color {c}")

    # Test 3b: Genuine N < j* m (U = empty) with j* = 2:
    # Connected 14-vertex graph with omega=chi=3, delta=3, m=13, R=5 (threshold 390); G = K_25 (300 < 390 edges).
    edges_c2 = [(i, j) for i in range(25) for j in range(i + 1, 25)]
    check(len(edges_c2) == 300 and 300 < math.comb(5, 2) * 3 * 13, "Test C2 edge count check failed")
    parts_c2, adj_c2, j_star_c2, tail_c2 = run_theorem1_coloring(
        25, edges_c2, m=13, delta=3, R=5, k_colors_matrix=col5
    )
    check(j_star_c2 == 2 and 25 < j_star_c2 * 13 and len(tail_c2) == 0,
          f"Test C2 did not exercise j*=2, N<j*m, U=empty: j*={j_star_c2}, tail={len(tail_c2)}")
    for s in range(j_star_c2, 5):
        check(len(parts_c2[s]) == 0, "Test C2 tail parts must be empty")
    for c in (1, 2):
        check(not has_clique(adj_c2[c], 3), f"Test C2 has K_3 in color {c}")
    print("    All 4 adversarial Theorem 1 test graphs (two tight 89=threshold-1 & two genuine N<j*m, U=empty): PASS.")


# ---------------------------------------------------------------------------
# 3. Exact integer proof of r(K_t; 2) - 1 >= 2^{t/2} for all t >= 3
# ---------------------------------------------------------------------------
def verify_erdos_1947_exact():
    print("[3/6] Verifying exact integer Erdős (1947) certificate r(K_t; 2) - 1 >= 2^{t/2} for all t >= 3...")
    # Base cases t=3 (r=6, 5^2=25 > 8=2^3), t=4 (r=18, 17^2=289 > 16=2^4)
    check(5 * 5 > (1 << 3), "t=3 base failed")
    check(17 * 17 > (1 << 4), "t=4 base failed")
    # For t >= 5, verify N = ceil(2^{t/2}) <= (7/6) * 2^{t/2}:
    # - at t = 5, ceil(sqrt(32)) = 6 and (6 * 6)^2 = 1296 <= 1568 = 49 * 32;
    # - for t >= 6, 2^t >= 64 >= 36 implies 2^{t/2} >= 6, so 2^{t/2} + 1 <= (7/6) * 2^{t/2}.
    check(36 * 36 <= 49 * 32, "t=5 ceiling factor failed")
    check(64 >= 36, "t>=6 ceiling factor failed")
    # Now check Erdos union bound at N = ceil(2^{t/2}):
    #   2 * C(N, t) * 2^{-t(t-1)/2} < (2 * N^t / t!) * 2^{-t^2/2 + t/2} <= (7/6)^t * 2^{1 + t/2} / t!
    # Square both sides at t = 5:
    #   ((7/6)^5 * 2^{1 + 5/2} / 120)^2 = (7^10 * 2^7) / (6^10 * 120^2) < 1.
    lhs5 = (7 ** 10) * (1 << 7)
    rhs5 = (6 ** 10) * (120 ** 2)
    check(lhs5 == 36156831872 and rhs5 == 870712934400, "t=5 printed exact integers mismatch")
    check(lhs5 < rhs5, f"t=5 union bound failed: {lhs5} >= {rhs5}")
    # Step ratio from t to t+1 (t >= 5): (7*sqrt(2) / (6*(t+1)))^2 = 98 / (36*(t+1)^2) <= 98 / (36*36) < 1.
    check(98 < 36 * 36, "step ratio >= 1")
    # Also verify exact 2 * C(ceil(2^{t/2}), t) < 2^{t(t-1)/2} directly for 3 <= t <= 40.
    for t in range(3, 41):
        pw = 1 << t
        s = math.isqrt(pw)
        N = s if s * s == pw else s + 1
        check(2 * math.comb(N, t) < (1 << (t * (t - 1) // 2)), f"direct Erdos check failed at t={t}")
    print("    Verified r(K_t; 2) - 1 >= ceil(2^{t/2}) >= 2^{t/2} for all t >= 3 (analytic + direct t=3..40): PASS.")


# ---------------------------------------------------------------------------
# 4. Exact integer threshold certificates for refuting CFW Conjecture 5.3
#    (elementary q >= 19 and Wigderson q >= 11)
# ---------------------------------------------------------------------------
def verify_refutation_thresholds():
    print("[4/6] Verifying exact integer threshold certificates for q >= 19 (elementary) and q >= 11 (Wigderson)...")
    # 4a. Elementary threshold: 2^{floor((q-1)/2)} > q^2 for all q >= 19!
    # Base cases q = 19, 20:
    check((1 << 9) > 19 * 19, "q=19 elementary threshold failed")
    check((1 << 9) > 20 * 20, "q=20 elementary threshold failed")
    # Induction step q -> q+2: LHS doubles (*2), RHS multiplies by ((q+2)/q)^2 <= (21/19)^2 < 2!
    check(21 * 21 < 2 * 19 * 19, "q -> q+2 induction step failed")
    for q in range(3, 19):
        check((1 << ((q - 1) // 2)) <= q * q, f"unexpected elementary beat below 19 at q={q}")
    for q in range(19, 200):
        check((1 << ((q - 1) // 2)) > q * q, f"elementary beat failed at q={q}")

    # 4b. Wigderson threshold: 2^{(3q-5)/8} > q  <=>  2^{3q-5} > q^8 for all q >= 11!
    check((1 << (3 * 11 - 5)) > (11 ** 8), "q=11 Wigderson threshold failed")
    # Induction step q -> q+1: LHS multiplies by 8, RHS multiplies by ((q+1)/q)^8 <= (12/11)^8 < 8!
    check((12 ** 8) < 8 * (11 ** 8), "q -> q+1 Wigderson induction step failed")
    for q in range(3, 11):
        check((1 << (3 * q - 5)) <= (q ** 8), f"unexpected Wigderson beat below 11 at q={q}")
    for q in range(11, 200):
        check((1 << (3 * q - 5)) > (q ** 8), f"Wigderson beat failed at q={q}")

    # 4c. Check Schur 6-color base 1073^{1/6} > 3.199 (from S(6) >= 536 => 2*S(6)+1 = 1073):
    check((2 * 536 + 1) * (1000 ** 6) > (3199 ** 6), "1073^{1/6} > 3.199 failed")

    # 4d. Check 5/18 factor for C(r-1, 2) / r^2 when r >= 6:
    for r in range(6, 500):
        check(Fraction((r - 1) * (r - 2), 2 * r * r) >= Fraction(5, 18), f"5/18 factor failed at r={r}")
    print("    Verified exact integer thresholds (q >= 19 elementary, q >= 11 Wigderson, 1073^{1/6} > 3.199, 5/18 ratio): PASS.")


# ---------------------------------------------------------------------------
# 5. Exact verification of Theorem 3(1) book-host spine barrier coloring
# ---------------------------------------------------------------------------
def verify_book_host_barrier():
    print("[5/6] Verifying Theorem 3(1) book-host spine barrier coloring on B_N^(K)...")
    # Test q = 3, k = 3, n = 2:
    # r(K_3; 2) = 6 => R' = 5 parts in spine, each of size n + k - 1 = 4 => K = 20!
    # Pick large N = 15 pages in independent set (total 35 vertices in B_15^(20))!
    # Coloring:
    #   - inside each V_s (s=0..4, size 4): color 3
    #   - between V_s, V_t (s!=t): col5[s][t] in {1, 2} (triangle-free!)
    #   - between spine (0..19) and pages (20..34): color 1
    col5 = build_c5_2coloring_k5()
    K = 20
    N = 15
    total = K + N
    adj = {1: [0] * total, 2: [0] * total, 3: [0] * total}
    for u in range(K):
        pu = u // 4
        for v in range(u + 1, K):
            pv = v // 4
            c = 3 if pu == pv else col5[pu][pv]
            adj[c][u] |= (1 << v)
            adj[c][v] |= (1 << u)
    for u in range(K):
        for w in range(K, total):
            adj[1][u] |= (1 << w)
            adj[1][w] |= (1 << u)
    # Verify NO K_4 (hence no B_2^(3) since omega(B_2^(3)) = 4) in colors 1 and 2!
    check(not has_clique(adj[1], 4), "Book-host barrier has K_4 in color 1")
    check(not has_clique(adj[2], 4), "Book-host barrier has K_4 in color 2")
    # Verify color 3 consists of 5 disjoint K_4's (max component size 4 < 5 = |V(B_2^(3))|), so no B_2^(3):
    visited = [False] * total
    max_comp = 0
    for start in range(total):
        if visited[start]:
            continue
        visited[start] = True
        stk = [start]
        comp = []
        while stk:
            u = stk.pop()
            comp.append(u)
            m = adj[3][u]
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                m ^= lsb
                if not visited[v]:
                    visited[v] = True
                    stk.append(v)
        if len(comp) > max_comp:
            max_comp = len(comp)
        if start < K:
            check(len(comp) == 4, f"color 3 spine component size {len(comp)} != 4")
        else:
            check(len(comp) == 1, f"color 3 page component size {len(comp)} != 1")
    check(max_comp == 4 and max_comp < 5, f"color 3 max component size {max_comp} >= 5")
    print("    Verified B_15^(20) 3-coloring avoids B_2^(3) (colors 1,2 K_4-free; color 3 max component 4 < 5): PASS.")


# ---------------------------------------------------------------------------
# 6. Exact verification of Theorem 3(2) multinomial book Ramsey recurrence
# ---------------------------------------------------------------------------
def verify_multinomial_book_recurrence():
    print("[6/6] Verifying exact multinomial recurrence for r(B_n^(k_1), ..., B_n^(k_q))...")
    # Exact recurrence f(k_1, ..., k_q):
    #   f = n if any k_c == 0
    #   f(k_1, ..., k_q) = 2 + sum_{c=1}^q (f(..., k_c - 1, ...) - 1)  (equivalently g = f - 1 satisfies g = 1 + sum g_c)
    # Check closed-form bound:
    #   f(k_1, ..., k_q) <= (n - 1 + 1/(q-1)) * multinom(k_1..k_q) + 1 - 1/(q-1)
    # and clean integer bound f(k_1, ..., k_q) <= n * multinom(k_1..k_q) for all q >= 2, n >= 1, k_c >= 1!
    for q in (2, 3, 4):
        kmax = 5 if q == 2 else (4 if q == 3 else 3)
        for n in (1, 2, 5, 10):
            memo = {}
            def solve_f(tup):
                if tup in memo:
                    return memo[tup]
                if 0 in tup:
                    memo[tup] = n
                    return n
                val = 2 + sum(solve_f(tup[:c] + (tup[c] - 1,) + tup[c + 1:]) - 1 for c in range(q))
                memo[tup] = val
                return val

            # Enumerate all tuples in [0..kmax]^q
            def gen(prefix):
                if len(prefix) == q:
                    yield prefix
                    return
                for x in range(kmax + 1):
                    yield from gen(prefix + (x,))

            for tup in gen(()):
                fv = solve_f(tup)
                # Compute exact multinomial coefficient
                s = sum(tup)
                mult = math.factorial(s)
                for x in tup:
                    mult //= math.factorial(x)
                # Check exact shifted-homogeneous upper bound:
                # f - 1 + 1/(q-1) <= (n - 1 + 1/(q-1)) * mult
                lhs = Fraction(fv - 1, 1) + Fraction(1, q - 1)
                rhs = (Fraction(n - 1, 1) + Fraction(1, q - 1)) * mult
                check(lhs <= rhs, f"shifted multinomial bound failed at q={q}, n={n}, tup={tup}")
                # Check clean integer bound f <= n * mult (when all k_c >= 1, or even all tup!)
                check(fv <= n * mult, f"integer multinomial bound failed at q={q}, n={n}, tup={tup}")
    print("    Verified exact multinomial recurrence and closed-form upper bounds for q = 2, 3, 4: PASS.")


def main():
    verify_k5_2coloring_and_homomorphic_separation()
    verify_theorem1_instances()
    verify_erdos_1947_exact()
    verify_refutation_thresholds()
    verify_book_host_barrier()
    verify_multinomial_book_recurrence()
    print("ALL 6 VERIFICATION SUITES PASSED.")


if __name__ == "__main__":
    main()
