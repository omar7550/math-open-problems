"""Exact integer verification suite for NAC-colouring growth rate bounds.

Verifies all six computational and algebraic components using exact arbitrary-precision
integer arithmetic only (zero floating-point operations, zero true division, zero
third-party imports, zero assert statements).
"""


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION FAILED: " + msg)


def ipow(base, exp):
    if exp < 0:
        raise RuntimeError("Negative exponent in ipow")
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res = res * b
        b = b * b
        e = e >> 1
    return res


# ---------------------------------------------------------------------------
# Exact 2-variable integer polynomial arithmetic: dict[(i, j)] -> int coeff
# ---------------------------------------------------------------------------
def poly_clean(p):
    out = {}
    for k, v in p.items():
        if v != 0:
            out[k] = v
    return out


def poly_add(a, b):
    res = dict(a)
    for k, v in b.items():
        nv = res.get(k, 0) + v
        if nv == 0:
            if k in res:
                del res[k]
        else:
            res[k] = nv
    return res


def poly_sub(a, b):
    res = dict(a)
    for k, v in b.items():
        nv = res.get(k, 0) - v
        if nv == 0:
            if k in res:
                del res[k]
        else:
            res[k] = nv
    return res


def poly_mul(a, b):
    res = {}
    for (i1, j1), v1 in a.items():
        for (i2, j2), v2 in b.items():
            k = (i1 + i2, j1 + j2)
            nv = res.get(k, 0) + v1 * v2
            if nv == 0:
                if k in res:
                    del res[k]
            else:
                res[k] = nv
    return res


def poly_const(c):
    if c == 0:
        return {}
    return {(0, 0): c}


# ---------------------------------------------------------------------------
# Exact integer Bareiss determinant (fraction-free Gaussian elimination)
# ---------------------------------------------------------------------------
def det_bareiss(mat):
    n = len(mat)
    if n == 0:
        return 1
    M = [list(row) for row in mat]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        pivot_row = -1
        for r in range(k, n):
            if M[r][k] != 0:
                pivot_row = r
                break
        if pivot_row == -1:
            return 0
        if pivot_row != k:
            M[k], M[pivot_row] = M[pivot_row], M[k]
            sign = -sign
        pivot = M[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = M[i][j] * pivot - M[i][k] * M[k][j]
                q = num // prev_pivot
                require(q * prev_pivot == num, "Bareiss division not exact")
                M[i][j] = q
            M[i][k] = 0
        prev_pivot = pivot
    return sign * M[n - 1][n - 1]


def laplacian_matrix(n, edges):
    L = [[0] * n for _ in range(n)]
    for u, v in edges:
        L[u][u] += 1
        L[v][v] += 1
        L[u][v] -= 1
        L[v][u] -= 1
    return L


def det_10L_plus_I(n, edges):
    L = laplacian_matrix(n, edges)
    M = [[10 * L[i][j] + (1 if i == j else 0) for j in range(n)] for i in range(n)]
    return det_bareiss(M)


def spanning_trees_exact(n, edges):
    if n <= 1:
        return 1
    L = laplacian_matrix(n, edges)
    minor = [row[: n - 1] for row in L[: n - 1]]
    return det_bareiss(minor)


# ---------------------------------------------------------------------------
# Exact Laman (2,3)-tightness pebble game and NAC-colouring utilities
# ---------------------------------------------------------------------------
def is_simple_graph(n, edges):
    seen = set()
    for u, v in edges:
        if u < 0 or u >= n or v < 0 or v >= n or u == v:
            return False
        e = (u, v) if u < v else (v, u)
        if e in seen:
            return False
        seen.add(e)
    return True


def is_laman(n, edges):
    if n < 2 or len(edges) != 2 * n - 3:
        return False
    if not is_simple_graph(n, edges):
        return False
    peb = [2] * n
    dag = [[] for _ in range(n)]

    def find_peb(start, avoid):
        vis = {start, avoid}
        parent = {}
        stack = [start]
        while stack:
            u = stack.pop()
            if u != start and peb[u] > 0:
                cur = u
                while cur != start:
                    p = parent[cur]
                    dag[p].remove(cur)
                    dag[cur].append(p)
                    cur = p
                peb[u] -= 1
                peb[start] += 1
                return True
            for w in dag[u]:
                if w not in vis:
                    vis.add(w)
                    parent[w] = u
                    stack.append(w)
        return False

    for u, v in edges:
        while peb[u] + peb[v] < 4:
            if peb[u] < 2 and find_peb(u, v):
                continue
            if peb[v] < 2 and find_peb(v, u):
                continue
            return False
        if peb[u] > 0:
            peb[u] -= 1
            dag[u].append(v)
        else:
            peb[v] -= 1
            dag[v].append(u)
    return True


def verify_nac_and_comps(n, col_edges):
    par = [list(range(n)), list(range(n))]

    def find(c, x):
        p = par[c]
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    has_r = False
    has_b = False
    for u, v, col in col_edges:
        if col == 0:
            has_r = True
        else:
            has_b = True
        ru = find(col, u)
        rv = find(col, v)
        if ru != rv:
            par[col][ru] = rv
    if not (has_r and has_b):
        return False, None, None
    for u, v, col in col_edges:
        if find(1 - col, u) == find(1 - col, v):
            return False, None, None
    R = [find(0, i) for i in range(n)]
    B = [find(1, i) for i in range(n)]
    return True, R, B


def count_nac_exact(n, edges):
    m = len(edges)
    if m == 0:
        return 0
    comp = [list(range(n)), list(range(n))]
    members = [[[i] for i in range(n)], [[i] for i in range(n)]]
    other_edges_at = [[[] for _ in range(n)], [[] for _ in range(n)]]
    ans = [0]

    def dfs(idx):
        if idx == m:
            ans[0] += 1
            return
        u, v = edges[idx]
        for c in (0, 1):
            if idx == 0 and c == 1:
                continue
            oc = 1 - c
            if comp[oc][u] == comp[oc][v]:
                continue
            ru = comp[c][u]
            rv = comp[c][v]
            if ru == rv:
                other_edges_at[c][u].append(v)
                other_edges_at[c][v].append(u)
                dfs(idx + 1)
                other_edges_at[c][u].pop()
                other_edges_at[c][v].pop()
            else:
                if len(members[c][ru]) > len(members[c][rv]):
                    ru, rv = rv, ru
                ok = True
                for x in members[c][ru]:
                    for y in other_edges_at[oc][x]:
                        if comp[c][y] == rv:
                            ok = False
                            break
                    if not ok:
                        break
                if not ok:
                    continue
                moved = members[c][ru]
                for x in moved:
                    comp[c][x] = rv
                members[c][rv].extend(moved)
                other_edges_at[c][u].append(v)
                other_edges_at[c][v].append(u)
                dfs(idx + 1)
                other_edges_at[c][u].pop()
                other_edges_at[c][v].pop()
                del members[c][rv][-len(moved):]
                for x in moved:
                    comp[c][x] = ru

    dfs(0)
    return ans[0] - 1


def build_base_H0(m):
    edges = [(0, 1, 0)]
    nxt = 2
    u = 0
    v = 1
    pairs = []
    for _ in range(m):
        a, b, c, d = nxt, nxt + 1, nxt + 2, nxt + 3
        nxt += 4
        edges.extend([
            (u, a, 0), (v, a, 0),
            (b, c, 0), (c, d, 0), (d, b, 0),
            (u, b, 1), (v, c, 1), (a, d, 1),
        ])
        e, f, g, h = nxt, nxt + 1, nxt + 2, nxt + 3
        nxt += 4
        edges.extend([
            (a, e, 1), (d, e, 1),
            (f, g, 1), (g, h, 1), (h, f, 1),
            (a, f, 0), (d, g, 0), (e, h, 0),
        ])
        x, y, p, q = nxt, nxt + 1, nxt + 2, nxt + 3
        nxt += 4
        edges.extend([
            (x, p, 0), (x, q, 0), (y, p, 0), (y, q, 0),
            (x, h, 1), (y, h, 1), (e, p, 1), (e, q, 1),
        ])
        pairs.append((x, y))
        u, v = b, c
    return nxt, edges, pairs


# ---------------------------------------------------------------------------
# Suite 1: Exact Polynomial & Rational Identities for Theorem 1
# ---------------------------------------------------------------------------
def suite_1_theorem1_algebra():
    U = {(1, 0): 1}
    T = {(0, 1): 1}
    ONE = {(0, 0): 1}

    d0 = poly_add(poly_const(3), U)
    d0_m1 = poly_add(poly_const(2), U)
    one_p_t = poly_add(ONE, T)
    one_p_t2 = poly_mul(one_p_t, one_p_t)
    s0 = poly_add(d0, T)
    s0_2 = poly_mul(s0, s0)
    D2 = poly_sub(s0_2, d0)

    # Identity 1A: 2(1+t)(s0^2 - d0) - s0(d0 + 5t)
    lhs_1a = poly_sub(
        poly_mul(poly_const(2), poly_mul(one_p_t, D2)),
        poly_mul(s0, poly_add(d0, poly_mul(poly_const(5), T))),
    )
    expected_1a = {
        (0, 0): 3, (0, 1): 6, (0, 2): 9, (0, 3): 2,
        (1, 0): 4, (1, 1): 8, (1, 2): 4,
        (2, 0): 1, (2, 1): 2,
    }
    require(lhs_1a == expected_1a, "Identity 1A mismatch")
    for c in lhs_1a.values():
        require(c > 0, "Identity 1A has non-positive coeff")

    # Identity 1B: 2(1+t)^3 * (2(r-1)D2 - (r+1)B1)
    term1 = poly_mul(poly_const(4), poly_mul(d0_m1, poly_mul(one_p_t2, D2)))
    B1_scaled = poly_add(
        poly_add(
            poly_mul(poly_const(3), one_p_t2),
            poly_mul(poly_const(2), poly_mul(one_p_t2, poly_mul(s0, d0_m1))),
        ),
        poly_add(poly_mul(poly_const(-4), poly_mul(one_p_t, s0)), s0_2),
    )
    r_p1_scaled = poly_add(poly_add(d0, poly_mul(poly_const(2), T)), ONE)
    lhs_1b = poly_sub(term1, poly_mul(r_p1_scaled, B1_scaled))
    expected_1b = {
        (0, 1): 24, (0, 2): 24, (0, 3): 8,
        (1, 0): 4, (1, 1): 40, (1, 2): 32, (1, 3): 8,
        (2, 0): 4, (2, 1): 22, (2, 2): 14, (2, 3): 2,
        (3, 0): 1, (3, 1): 4, (3, 2): 2,
    }
    require(lhs_1b == expected_1b, "Identity 1B mismatch")
    for c in lhs_1b.values():
        require(c > 0, "Identity 1B has non-positive coeff")

    # Direct global concavity check at (d0=4, t=1/10):
    # A = 615/427, B = 1681/4270, s_peak = 615/854 < 11/10, N(11/10) = -827/42700 < 0
    require(615 * 10 < 11 * 854, "s_peak check failed")
    n_num = -121 * 427 + 615 * 11 * 10 - 1681 * 10
    require(n_num == -827, "N(11/10) numerator mismatch")

    # Exact e < 11/4 (via 87/32 < 11/4) and e^(17/16) < 3 (via 11^17 < 3^16 * 4^17)
    require(87 * 4 < 11 * 32, "87/32 < 11/4 failed")
    require(ipow(11, 17) < ipow(3, 16) * ipow(4, 17), "11^17 < 3^16 * 4^17 failed")

    # Exact Psi(0) < 0 helper: e^3 < 3^3 = 27 < 49 = 7^2
    require(ipow(3, 3) < ipow(7, 2), "3^3 < 7^2 failed")

    # Small-n Cayley check for Corollary 1 (tau(G) <= (2*sqrt(3))^n) for 1 <= n <= 5
    for n in range(1, 6):
        cayley = 1 if n <= 2 else ipow(n, n - 2)
        require(cayley * cayley <= ipow(12, n), "Small-n Cayley bound failed")

    print("[PASS] Suite 1: Theorem 1 positive-coefficient polynomial identities, concavity, and exact constants")


# ---------------------------------------------------------------------------
# Suite 2: Exact Integer Bounds for Theorem 2 (Sub-4^n NAC Upper Bounds)
# ---------------------------------------------------------------------------
def suite_2_theorem2_bounds():
    # (d0 = 4, t = 1/10, delta = 3/100):
    # Case 2 base <= Case 1 base = 2^(97/50)  <=>  1281^50 < 2^291 * 5^97
    require(ipow(1281, 50) < ipow(2, 291) * ipow(5, 97), "Case 2 vs Case 1 at d0=4 failed")
    # Case 1 base 2^(97/50) < 38371/10000 = 3.8371  <=>  2^97 * 10000^50 < 38371^50
    require(ipow(2, 97) * ipow(10000, 50) < ipow(38371, 50), "2^(97/50) < 3.8371 failed")
    # Lower bracket 3837/1000 < 2^(97/50)  <=>  3837^50 < 2^97 * 1000^50
    require(ipow(3837, 50) < ipow(2, 97) * ipow(1000, 50), "3.837 < 2^(97/50) failed")

    # Tighter rational delta = 11/365 at t = 1/10 directly certifies both bases < 3.8364 = 9591/2500:
    # Case 1: 4^(354/365) < 9591/2500 <=> 4^354 * 2500^365 < 9591^365
    # Case 2: 10^(11/365) * sqrt(1281)/10 < 9591/2500 <=> 1281^365 * 2500^730 < 10^708 * 9591^730
    require(ipow(4, 354) * ipow(2500, 365) < ipow(9591, 365), "delta=11/365 Case 1 < 3.8364 failed")
    require(ipow(1281, 365) * ipow(2500, 730) < ipow(10, 708) * ipow(9591, 730), "delta=11/365 Case 2 < 3.8364 failed")

    # General average degree d0 = 9/2 (m <= (9/4)n), t = 1/100, delta = 1/1200:
    # s0 = 451/100, D2 = s0^2 - 9/2 = 158401/10000
    require(451 * 451 - 45000 == 158401, "D2 at d0=9/2, t=1/100 mismatch")
    # Case 2 <= Case 1: 100^(1/1200) * sqrt(158401)/100 < 4^(1199/1200) <=> 158401^600 < 400^1199
    require(ipow(158401, 600) < ipow(400, 1199), "d0=9/2 Case 2 vs Case 1 failed")
    # Case 1 < 3.996 = 999/250 <=> 4^1199 * 250^1200 < 999^1200
    require(ipow(4, 1199) * ipow(250, 1200) < ipow(999, 1200), "d0=9/2 Case 1 < 3.996 failed")

    print("[PASS] Suite 2: Theorem 2 exact integer inequalities (c < 3.8364 at d0=4, c < 3.996 at d0=9/2)")


# ---------------------------------------------------------------------------
# Suite 3: Exact Matrix-Forest Determinants & Exhaustive Forest Identity
# ---------------------------------------------------------------------------
def exhaustive_forest_poly_at_10(n, edges):
    # Computes sum_{F forest} 10^(n - c(F)) * prod_{C in comp(F)} |V(C)|
    # which equals det(10*L(G) + I) by the Matrix-Forest Theorem!
    m = len(edges)
    total = 0
    for mask in range(1 << m):
        par = list(range(n))
        sz = [1] * n
        acyclic = True
        edge_cnt = 0
        for i in range(m):
            if (mask >> i) & 1:
                edge_cnt += 1
                u, v = edges[i]
                ru = u
                while par[ru] != ru:
                    ru = par[ru]
                rv = v
                while par[rv] != rv:
                    rv = par[rv]
                if ru == rv:
                    acyclic = False
                    break
                par[ru] = rv
                sz[rv] += sz[ru]
        if not acyclic:
            continue
        prod_sz = 1
        for i in range(n):
            if par[i] == i:
                prod_sz *= sz[i]
        total += ipow(10, edge_cnt) * prod_sz
    return total


def suite_3_matrix_forest_concrete():
    k4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    prism = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]
    k33 = [(i, 3 + j) for i in range(3) for j in range(3)]
    q3 = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
    q3_diag = q3 + [(0, 6)]
    k26 = [(i, 2 + j) for i in range(2) for j in range(6)]
    c10_12 = [(i, (i + 1) % 10) for i in range(10)] + [(i, (i + 2) % 10) for i in range(10)]
    c12_13 = [(i, (i + 1) % 12) for i in range(12)] + [(i, (i + 3) % 12) for i in range(12)]
    # Clinch et al. (2026) Fig. 18-vertex minimally rigid graph
    clinch18 = [
        (0, 1), (0, 5), (0, 9), (1, 2), (1, 4), (1, 6), (1, 10), (1, 11), (1, 12),
        (1, 14), (1, 16), (2, 3), (2, 5), (3, 4), (3, 8), (3, 11), (4, 5), (5, 6),
        (5, 10), (5, 11), (5, 12), (5, 14), (5, 16), (6, 7), (7, 8), (8, 9), (8, 13),
        (8, 15), (8, 17), (9, 10), (12, 13), (14, 15), (16, 17),
    ]
    n_h1, col_h1, _ = build_base_H0(1)
    h1 = [(u, v) for u, v, _ in col_h1]

    graphs = [
        ("K4", 4, k4),
        ("3-prism", 6, prism),
        ("K3,3", 6, k33),
        ("Q3", 8, q3),
        ("Q3+diag", 8, q3_diag),
        ("K2,6", 8, k26),
        ("C10(1,2)", 10, c10_12),
        ("C12(1,3)", 12, c12_13),
        ("H0(1)", n_h1, h1),
        ("Clinch18", 18, clinch18),
    ]

    for name, n, edges in graphs:
        require(is_simple_graph(n, edges), name + " not simple")
        require(len(edges) <= 2 * n, name + " exceeds 2n edges")
        d10 = det_10L_plus_I(n, edges)
        tau = spanning_trees_exact(n, edges)
        require(d10 > 0 and tau > 0, name + " non-positive det/tau")
        # Exact inequality: det(10*L + I)^2 <= 1281^n
        require(d10 * d10 <= ipow(1281, n), name + " violated det(L+I/10) bound")
        # Exact inequality: tau(G)^2 <= 12^n
        require(tau * tau <= ipow(12, n), name + " violated tau(G) <= (2*sqrt(3))^n")

    # Exhaustive Matrix-Forest identity check on K4, 3-prism, K3,3
    for name, n, edges in [("K4", 4, k4), ("3-prism", 6, prism), ("K3,3", 6, k33)]:
        d10 = det_10L_plus_I(n, edges)
        exh = exhaustive_forest_poly_at_10(n, edges)
        require(d10 == exh, name + " Matrix-Forest identity mismatch")

    # Exact NAC counts vs Theorem 2 upper bound (2*nnac <= 3 * 2^(97n/50))
    for name, n, edges, expected_nnac in [
        ("3-prism", 6, prism, 1),
        ("K3,3", 6, k33, 15),
        ("Q3+diag", 8, q3_diag, 63),
    ]:
        require(is_laman(n, edges), name + " not Laman")
        got = count_nac_exact(n, edges)
        require(got == expected_nnac, name + " nnac mismatch")
        # Check (2*got)^50 <= 3^50 * 2^(97*n)
        require(ipow(2 * got, 50) <= ipow(3, 50) * ipow(2, 97 * n), name + " exceeded upper bound")

    print("[PASS] Suite 3: Matrix-Forest determinant identity, tau(G) <= (2*sqrt(3))^n on 10 graphs, and exact NAC checks on 3 Laman graphs")


# ---------------------------------------------------------------------------
# Suite 4: Base Graph H_0(m) Laman Rigidity & Pairwise-Distinct Component Check
# ---------------------------------------------------------------------------
def suite_4_base_graph_H0():
    for m in (1, 2, 3, 4, 5, 6, 7, 8):
        n, col_edges, pairs = build_base_H0(m)
        plain = [(u, v) for u, v, _ in col_edges]
        require(n == 12 * m + 2, "H0 vertex count mismatch")
        require(len(plain) == 24 * m + 1, "H0 edge count mismatch")
        require(len(plain) == 2 * n - 3, "H0 2n-3 mismatch")
        require(is_laman(n, plain), "H0 failed Laman check")
        ok_nac, R, B = verify_nac_and_comps(n, col_edges)
        require(ok_nac, "H0 colouring c0 failed NAC check")
        edge_set = {(u, v) if u < v else (v, u) for u, v in plain}
        R_ids = []
        B_ids = []
        for x, y in pairs:
            e = (x, y) if x < y else (y, x)
            require(e not in edge_set, "H0 base pair is adjacent")
            require(R[x] == R[y] and B[x] == B[y], "H0 base pair not in same R & B comp")
            R_ids.append(R[x])
            B_ids.append(B[x])
        require(len(set(R_ids)) == m, "H0 Red components not pairwise distinct")
        require(len(set(B_ids)) == m, "H0 Blue components not pairwise distinct")

    print("[PASS] Suite 4: Base graph H_0(m) Laman rigidity, NAC validity, and private (R_i, B_i) pairs for m=1..8")


# ---------------------------------------------------------------------------
# Suite 5: Brute-Force Gadget Enumeration vs 3x3 Transfer Matrices & Parallel Copies
# ---------------------------------------------------------------------------
def count_preserving_extensions(n0, col_edges0, R0, B0, gadget_verts, gadget_edges, root_v=None):
    N = n0 + gadget_verts
    m = len(gadget_edges)
    base_R_cnt = len(set(R0))
    base_B_cnt = len(set(B0))
    counts = [0, 0, 0]
    total = 0
    for mask in range(1 << m):
        par0 = list(R0) + list(range(n0, N))
        par1 = list(B0) + list(range(n0, N))
        par = [par0, par1]

        def find(c, x):
            p = par[c]
            while p[x] != x:
                p[x] = p[p[x]]
                x = p[x]
            return x

        for i in range(m):
            u, v = gadget_edges[i]
            c = (mask >> i) & 1
            ru = find(c, u)
            rv = find(c, v)
            if ru != rv:
                par[c][ru] = rv
        ok = True
        for u, v, col in col_edges0:
            if find(1 - col, u) == find(1 - col, v):
                ok = False
                break
        if not ok:
            continue
        for i in range(m):
            u, v = gadget_edges[i]
            col = (mask >> i) & 1
            if find(1 - col, u) == find(1 - col, v):
                ok = False
                break
        if not ok:
            continue
        r_reps = {find(0, x) for x in range(n0)}
        b_reps = {find(1, x) for x in range(n0)}
        if len(r_reps) != base_R_cnt or len(b_reps) != base_B_cnt:
            continue
        total += 1
        if root_v is not None:
            r_in = find(0, root_v) in r_reps
            b_in = find(1, root_v) in b_reps
            if r_in and b_in:
                counts[0] += 1
            elif r_in or b_in:
                counts[1] += 1
            else:
                counts[2] += 1
    return total, counts


def mat_vec3(M, v):
    return [M[i][0] * v[0] + M[i][1] * v[1] + M[i][2] * v[2] for i in range(3)]


def mat_mul3(A, B):
    return [
        [sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)]
        for i in range(3)
    ]


def suite_5_gadget_bruteforce():
    MB = [[2, 1, 0], [0, 2, 4], [0, 0, 0]]
    MP = [[2, 1, 0], [4, 4, 4], [0, 2, 4]]
    eB = [1, 0, 0]
    eP = [0, 2, 0]

    n0, col0, pairs = build_base_H0(4)
    ok_nac, R0, B0 = verify_nac_and_comps(n0, col0)
    require(ok_nac, "H0(4) NAC failed")
    plain0 = [(u, v) for u, v, _ in col0]

    # 1. B(B): 1 vertex, 2 edges
    v1 = n0
    g_BB = [(v1, pairs[0][0]), (v1, pairs[1][0])]
    tot, cnt = count_preserving_extensions(n0, col0, R0, B0, 1, g_BB, v1)
    require(cnt == mat_vec3(MB, eB) and tot == 2, "B(B) mismatch")
    require(is_laman(n0 + 1, plain0 + g_BB), "H0+B(B) not Laman")

    # 2. B(P): 2 vertices, 4 edges
    u0, v1 = n0, n0 + 1
    g_BP = [(u0, pairs[0][0]), (u0, pairs[0][1]), (v1, u0), (v1, pairs[1][0])]
    tot, cnt = count_preserving_extensions(n0, col0, R0, B0, 2, g_BP, v1)
    require(cnt == mat_vec3(MB, eP) and tot == 6, "B(P) mismatch")

    # 3. P(B): 2 vertices, 4 edges
    u1, v1 = n0, n0 + 1
    g_PB = [(u1, pairs[1][0]), (u1, pairs[1][1]), (v1, u1), (v1, pairs[0][0])]
    tot, cnt = count_preserving_extensions(n0, col0, R0, B0, 2, g_PB, v1)
    require(cnt == mat_vec3(MP, eB) and tot == 6, "P(B) mismatch")

    # 4. P(P): 3 vertices, 6 edges
    u0, u1, v1 = n0, n0 + 1, n0 + 2
    g_PP = [(u0, pairs[0][0]), (u0, pairs[0][1]), (u1, pairs[1][0]), (u1, pairs[1][1]), (v1, u1), (v1, u0)]
    tot, cnt = count_preserving_extensions(n0, col0, R0, B0, 3, g_PP, v1)
    require(cnt == mat_vec3(MP, eP) and tot == 14, "P(P) mismatch")

    # 5. B(P(P)): 4 vertices, 8 edges
    u0, u1, v1, v2 = n0, n0 + 1, n0 + 2, n0 + 3
    g_BPP_leaf = g_PP + [(v2, v1), (v2, pairs[2][0])]
    tot, cnt = count_preserving_extensions(n0, col0, R0, B0, 4, g_BPP_leaf, v2)
    require(cnt == mat_vec3(MB, mat_vec3(MP, eP)) and tot == 44, "B(P(P)) mismatch")

    # 6. B(P(P(B))): 5 vertices, 10 edges -> [40, 80, 0], sum = 120
    u1, v1, u2, v2, v3 = n0, n0 + 1, n0 + 2, n0 + 3, n0 + 4
    g_BPP_B = [
        (u1, pairs[1][0]), (u1, pairs[1][1]), (v1, u1), (v1, pairs[0][0]),
        (u2, pairs[2][0]), (u2, pairs[2][1]), (v2, u2), (v2, v1),
        (v3, v2), (v3, pairs[3][0]),
    ]
    tot, cnt = count_preserving_extensions(n0, col0, R0, B0, 5, g_BPP_B, v3)
    M_BPP = mat_mul3(MB, mat_mul3(MP, MP))
    require(cnt == mat_vec3(M_BPP, eB) and cnt == [40, 80, 0] and tot == 120, "BPP(B) mismatch")
    require(is_laman(n0 + 5, plain0 + g_BPP_B), "H0+BPP(B) not Laman")

    # 7. B(P(P(P))): 6 vertices, 12 edges -> [80, 240, 0], sum = 320
    u0, u1, v1, u2, v2, v3 = n0, n0 + 1, n0 + 2, n0 + 3, n0 + 4, n0 + 5
    g_BPP_P = [
        (u0, pairs[0][0]), (u0, pairs[0][1]),
        (u1, pairs[1][0]), (u1, pairs[1][1]), (v1, u1), (v1, u0),
        (u2, pairs[2][0]), (u2, pairs[2][1]), (v2, u2), (v2, v1),
        (v3, v2), (v3, pairs[3][0]),
    ]
    tot, cnt = count_preserving_extensions(n0, col0, R0, B0, 6, g_BPP_P, v3)
    require(cnt == mat_vec3(M_BPP, eP) and cnt == [80, 240, 0] and tot == 320, "BPP(P) mismatch")
    require(is_laman(n0 + 6, plain0 + g_BPP_P), "H0+BPP(P) not Laman")

    # 8. Parallel-copy multiplicativity on H0(2) + K copies of 2-vertex B(P) (K = 1, 2, 3)
    n2, col2, p2 = build_base_H0(2)
    _, R2, B2 = verify_nac_and_comps(n2, col2)
    plain2 = [(u, v) for u, v, _ in col2]
    for K in (1, 2, 3):
        g_par = []
        for k in range(K):
            uk = n2 + 2 * k
            vk = n2 + 2 * k + 1
            g_par.extend([(uk, p2[0][0]), (uk, p2[0][1]), (vk, uk), (vk, p2[1][0])])
        tot, _ = count_preserving_extensions(n2, col2, R2, B2, 2 * K, g_par)
        require(tot == ipow(6, K), "Parallel copy multiplicativity failed")
        require(is_laman(n2 + 2 * K, plain2 + g_par), "Parallel copy graph not Laman")

    print("[PASS] Suite 5: Exhaustive brute-force verification of MB, MP, M_BPP, and parallel-copy multiplicativity")


# ---------------------------------------------------------------------------
# Suite 6: Exact Algebraic Lower Bound (80 + 40*sqrt(3))^(1/5) > 2.72145
# ---------------------------------------------------------------------------
def zsqrt3_mul(x, y):
    # (a + b*sqrt(3)) * (c + d*sqrt(3)) = (ac + 3bd) + (ad + bc)*sqrt(3)
    return (x[0] * y[0] + 3 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def zsqrt3_pow(x, exp):
    res = (1, 0)
    b = x
    e = exp
    while e > 0:
        if e & 1:
            res = zsqrt3_mul(res, b)
        b = zsqrt3_mul(b, b)
        e = e >> 1
    return res


def suite_6_theorem3_algebra():
    MB = [[2, 1, 0], [0, 2, 4], [0, 0, 0]]
    MP = [[2, 1, 0], [4, 4, 4], [0, 2, 4]]
    M_BPP = mat_mul3(MB, mat_mul3(MP, MP))
    expected_M = [[40, 40, 40], [80, 120, 160], [0, 0, 0]]
    require(M_BPP == expected_M, "M_BPP matrix mismatch")

    # Top-left 2x2 block A = [[40, 40], [80, 120]]
    A = [[40, 40], [80, 120]]
    # Verify Cayley-Hamilton: A^2 = 160*A - 1600*I
    A2 = [[A[i][0] * A[0][j] + A[i][1] * A[1][j] for j in range(2)] for i in range(2)]
    rhs = [[160 * A[i][j] - (1600 if i == j else 0) for j in range(2)] for i in range(2)]
    require(A2 == rhs, "Cayley-Hamilton A^2 = 160*A - 1600*I failed")

    # Verify exact sequence S_r = [1, 1] * A^r * [1, 0]^T against exact Z[sqrt(3)] Binet formula:
    # 6 * S_r = (3 + sqrt(3)) * (80 + 40*sqrt(3))^r + (3 - sqrt(3)) * (80 - 40*sqrt(3))^r
    lam_p = (80, 40)
    lam_m = (80, -40)
    S_list = [1]
    v = [1, 0]
    for r in range(1, 16):
        v = [A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1]]
        Sr = v[0] + v[1]
        S_list.append(Sr)
        if r >= 2:
            require(Sr == 160 * S_list[r - 1] - 1600 * S_list[r - 2], "Linear recurrence failed")
        t1 = zsqrt3_mul((3, 1), zsqrt3_pow(lam_p, r))
        t2 = zsqrt3_mul((3, -1), zsqrt3_pow(lam_m, r))
        require(t1[1] + t2[1] == 0, "Irrational part did not cancel")
        require(t1[0] + t2[0] == 6 * Sr, "Exact Binet formula mismatch")
        # Also verify S_r > (3/4) * (80 + 40*sqrt(3))^r  <=>  (4*S_r - 3*p_r) > 3*q_r*sqrt(3)
        pr, qr = zsqrt3_pow(lam_p, r)
        lhs_d = 4 * Sr - 3 * pr
        require(lhs_d > 0 and lhs_d * lhs_d > 27 * qr * qr, "Lower bound S_r > (3/4)*lam_p^r failed")

    # Concrete r=6 witness beats 2.70: S_6 = 8,728,576,000,000 and S_6 * 10^30 > 27^30
    require(S_list[6] == 8728576000000, "S_6 value mismatch")
    require(S_list[6] * ipow(10, 30) > ipow(27, 30), "S_6^(1/30) > 2.70 failed")

    # Exact integer bracket: 2.72145 < (80 + 40*sqrt(3))^(1/5) < 2.72146
    d_lo = ipow(272145, 5) - 80 * ipow(10, 25)
    require(d_lo > 0 and 4800 * ipow(10, 50) > d_lo * d_lo, "Lower bracket 2.72145 failed")
    d_hi = ipow(272146, 5) - 80 * ipow(10, 25)
    require(d_hi > 0 and 4800 * ipow(10, 50) < d_hi * d_hi, "Upper bracket 2.72146 failed")

    # Also verify exact algebraic rates for companion constructions:
    # 1) B(P): sqrt(6) > 2.4494 -> 6 * 10000^2 > 24494^2
    require(6 * ipow(10000, 2) > ipow(24494, 2), "sqrt(6) > 2.4494 failed")
    # 2) P^infty: MP has eigenvalue 5 + sqrt(5) (check det(MP - (5+sqrt(5))I) = 0 on (x-2)(x^2-8x+8) - 4(x-4)?)
    # Check characteristic polynomial of MP = [[2,1,0],[4,4,4],[0,2,4]]:
    # det(xI - MP) = (x-2)((x-4)^2 - 8) - 4(x-4) = (x-2)(x^2 - 8x + 8) - 4x + 16 = x^3 - 10x^2 + 20x = x(x^2 - 10x + 20)!
    # Roots: 0, 5 + sqrt(5), 5 - sqrt(5)!
    MP2 = mat_mul3(MP, MP)
    MP3 = mat_mul3(MP2, MP)
    for i in range(3):
        for j in range(3):
            require(MP3[i][j] - 10 * MP2[i][j] + 20 * MP[i][j] == 0, "MP char poly failed")
    # 3) (BP)^infty: M_BP = MB * MP = [[8,6,4],[8,16,24],[0,0,0]], top-left 2x2 has tr=24, det=80 -> roots 20 and 4!
    M_BP = mat_mul3(MB, MP)
    require(M_BP == [[8, 6, 4], [8, 16, 24], [0, 0, 0]], "M_BP mismatch")
    require(8 + 16 == 24 and 8 * 16 - 6 * 8 == 80 and 20 * 4 == 80 and 20 + 4 == 24, "M_BP eigenvalues mismatch")
    require(20 * ipow(10000, 3) > ipow(27144, 3), "20^(1/3) > 2.7144 failed")

    print("[PASS] Suite 6: Exact M_BPP algebra, Z[sqrt(3)] Binet formula, and 2.72145 < (80+40*sqrt(3))^(1/5) < 2.72146")


def main():
    suite_1_theorem1_algebra()
    suite_2_theorem2_bounds()
    suite_3_matrix_forest_concrete()
    suite_4_base_graph_H0()
    suite_5_gadget_bruteforce()
    suite_6_theorem3_algebra()
    print("ALL 6 VERIFICATION SUITES PASSED!")


if __name__ == "__main__":
    main()
