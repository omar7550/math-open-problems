#!/usr/bin/env python3
"""Exact integer and rational verification suite for distance characteristic
polynomial peak bounds on trees and block graphs.

Zero external imports, zero floating-point operations, zero true-division
operators (all rational arithmetic uses exact integer pairs reduced by Euclid's
algorithm).
"""


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b:
        a, b = b, a % b
    return a


def q_make(num, den=1):
    if den == 0:
        raise ValueError("zero denominator")
    if den < 0:
        num = -num
        den = -den
    if num == 0:
        return (0, 1)
    g = igcd(num, den)
    return (num // g, den // g)


def q_add(a, b):
    return q_make(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a, b):
    return q_make(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a, b):
    return q_make(a[0] * b[0], a[1] * b[1])


def q_div(a, b):
    if b[0] == 0:
        raise ValueError("division by zero fraction")
    return q_make(a[0] * b[1], a[1] * b[0])


def q_cmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def q_mat_inv_trace(mat):
    """Exact trace of M^{-1} for a nonsingular rational matrix M via Gauss-Jordan."""
    n = len(mat)
    aug = []
    for i in range(n):
        row = list(mat[i]) + [(1, 1) if i == j else (0, 1) for j in range(n)]
        aug.append(row)
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if aug[r][col][0] != 0:
                piv = r
                break
        if piv < 0:
            raise ValueError("singular matrix")
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        for j in range(col, 2 * n):
            aug[col][j] = q_div(aug[col][j], pv)
        for r in range(n):
            if r != col and aug[r][col][0] != 0:
                fac = aug[r][col]
                for j in range(col, 2 * n):
                    aug[r][j] = q_sub(aug[r][j], q_mul(fac, aug[col][j]))
    tr = (0, 1)
    for i in range(n):
        tr = q_add(tr, aug[i][n + i])
    return tr


def mat_mul_int(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(n):
            aik = Ai[k]
            if aik:
                Bk = B[k]
                for j in range(n):
                    Ci[j] += aik * Bk[j]
    return C


def charpoly_faddeev(D):
    """Exact integer coefficients [c_0, c_1, ..., c_n] of det(D - xI) = sum c_k x^k.

    Uses Faddeev-LeVerrier to compute det(xI - D) = sum p_k x^k, then converts
    to c_k = (-1)^n p_k so det(D - xI) = (-1)^n det(xI - D).
    """
    n = len(D)
    p = [0] * (n + 1)
    p[n] = 1
    B = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        M = mat_mul_int(D, B)
        tr = 0
        for i in range(n):
            tr += M[i][i]
        if tr % k != 0:
            raise ValueError("Faddeev-LeVerrier non-integer coefficient")
        ck = -(tr // k)
        p[n - k] = ck
        if k < n:
            B = [row[:] for row in M]
            for i in range(n):
                B[i][i] += ck
    sign = -1 if (n % 2 == 1) else 1
    return [sign * x for x in p]


def blocks_to_adj(n, blocks):
    adj = [set() for _ in range(n)]
    for blk in blocks:
        for i in range(len(blk)):
            u = blk[i]
            for j in range(i + 1, len(blk)):
                v = blk[j]
                adj[u].add(v)
                adj[v].add(u)
    return [sorted(s) for s in adj]


def distance_matrix(n, adj):
    D = [[0] * n for _ in range(n)]
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        q = [s]
        head = 0
        while head < len(q):
            u = q[head]
            head += 1
            du = dist[u] + 1
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = du
                    q.append(w)
        if -1 in dist:
            raise ValueError("graph is not connected")
        D[s] = dist
    return D


def block_laplacian_q(n, blocks):
    L = [[(0, 1) for _ in range(n)] for _ in range(n)]
    for blk in blocks:
        m = len(blk)
        diag_add = q_make(m - 1, m)
        off_sub = q_make(-1, m)
        for u in blk:
            L[u][u] = q_add(L[u][u], diag_add)
            for v in blk:
                if u != v:
                    L[u][v] = q_add(L[u][v], off_sub)
    return L


def tree_laplacian_q(n, edges, c_q):
    L = [[(0, 1) for _ in range(n)] for _ in range(n)]
    neg_c = (-c_q[0], c_q[1])
    for u, v in edges:
        L[u][u] = q_add(L[u][u], c_q)
        L[v][v] = q_add(L[v][v], c_q)
        L[u][v] = q_add(L[u][v], neg_c)
        L[v][u] = q_add(L[v][u], neg_c)
    return L


def add_identity_q(M):
    n = len(M)
    R = [row[:] for row in M]
    for i in range(n):
        R[i][i] = q_add(R[i][i], (1, 1))
    return R


def ceil_one_minus_inv_sqrt(n, m):
    """Exact integer ceil((1 - 1/sqrt(m)) * n) for integers n >= 1, m in {3, 5}.

    Since m is non-square, (1 - 1/sqrt(m)) * n is irrational, so k = ceil(...)
    is the unique integer satisfying k - 1 < (1 - 1/sqrt(m)) * n < k,
    i.e., n - k < n / sqrt(m) < n - k + 1,
    equivalently m * (n - k)^2 < n^2 < m * (n - k + 1)^2 (with n - k >= 0).
    """
    k = 0
    while k < n and m * (n - k) * (n - k) > n * n:
        k += 1
    if not (m * (n - k) * (n - k) < n * n < m * (n - k + 1) * (n - k + 1)):
        raise ValueError("ceiling computation failed")
    return k


def find_peaks(seq):
    """Return all indices achieving the maximum value, and verify unimodality."""
    m = max(seq)
    peaks = [i for i, v in enumerate(seq) if v == m]
    # Check unimodality: non-decreasing up to peaks[0], non-increasing after peaks[-1]
    for i in range(peaks[0]):
        if seq[i] > seq[i + 1]:
            raise ValueError("sequence not unimodal (left)")
    for i in range(peaks[0], peaks[-1]):
        if seq[i] != m:
            raise ValueError("sequence has non-contiguous peaks")
    for i in range(peaks[-1], len(seq) - 1):
        if seq[i] < seq[i + 1]:
            raise ValueError("sequence not unimodal (right)")
    return peaks


def prufer_to_edges(code):
    n = len(code) + 2
    deg = [1] * n
    for x in code:
        deg[x] += 1
    edges = []
    for x in code:
        for v in range(n):
            if deg[v] == 1:
                edges.append((v, x))
                deg[v] -= 1
                deg[x] -= 1
                break
    rem = [v for v in range(n) if deg[v] == 1]
    edges.append((rem[0], rem[1]))
    return edges


def tree_canonical_form(n, edges):
    """AHU canonical encoding of an unrooted tree for deduplication."""
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    # Find center(s) by iterative leaf peeling
    deg = [len(adj[i]) for i in range(n)]
    rem = set(range(n))
    while len(rem) > 2:
        leaves = [v for v in rem if deg[v] <= 1]
        for v in leaves:
            rem.remove(v)
            for w in adj[v]:
                deg[w] -= 1
    centers = sorted(rem)

    def encode(u, p):
        kids = []
        for w in adj[u]:
            if w != p:
                kids.append(encode(w, u))
        kids.sort()
        return "(" + "".join(kids) + ")"

    return min(encode(c, -1) for c in centers)


def nonisomorphic_trees(n):
    """Generate all non-isomorphic trees on n vertices (exact, for n <= 8)."""
    if n == 2:
        return [[(0, 1)]]
    if n <= 7:
        seen = {}
        total = n ** (n - 2)
        for idx in range(total):
            code = []
            x = idx
            for _ in range(n - 2):
                code.append(x % n)
                x //= n
            edges = prufer_to_edges(code)
            key = tree_canonical_form(n, edges)
            if key not in seen:
                seen[key] = edges
        return list(seen.values())
    # For n = 8, grow from all non-isomorphic trees on n - 1 = 7 vertices
    prev = nonisomorphic_trees(n - 1)
    seen = {}
    for edges in prev:
        for u in range(n - 1):
            new_edges = edges + [(u, n - 1)]
            key = tree_canonical_form(n, new_edges)
            if key not in seen:
                seen[key] = new_edges
    return list(seen.values())


# ---------------------------------------------------------------------------
# Check 1: Exact Bapat-Sivasubramanian inverse formula D(G)(L(G) - tau tau^T / alpha) = -I
# ---------------------------------------------------------------------------
def check_1_bapat_sivasubramanian():
    cases = [
        ("K_3", 3, [[0, 1, 2]]),
        ("P_4", 4, [[0, 1], [1, 2], [2, 3]]),
        ("K_{1,4}", 5, [[0, 1], [0, 2], [0, 3], [0, 4]]),
        ("K_4", 4, [[0, 1, 2, 3]]),
        ("W(3,2)", 5, [[0, 1, 2], [0, 3, 4]]),
        ("W(4,3)", 10, [[0, 1, 2, 3], [0, 4, 5, 6], [0, 7, 8, 9]]),
        ("B(3,2)", 7, [[0, 1, 2], [2, 3], [3, 4], [4, 5, 6]]),
        ("L(4,3)", 7, [[0, 1, 2, 3], [3, 4], [4, 5], [5, 6]]),
        ("nonuniform_1", 8, [[0, 1, 2, 3], [3, 4, 5], [5, 6], [2, 7]]),
        ("nonuniform_2", 9, [[0, 1, 2], [2, 3, 4, 5], [5, 6, 7], [4, 8]]),
        ("clique_path_3x3", 7, [[0, 1, 2], [2, 3, 4], [4, 5, 6]]),
        ("corona_K3_K3", 9, [[0, 1, 2], [0, 3, 4], [1, 5, 6], [2, 7, 8]]),
    ]
    for name, n, blocks in cases:
        adj = blocks_to_adj(n, blocks)
        D = distance_matrix(n, adj)
        L = block_laplacian_q(n, blocks)
        alpha = (0, 1)
        tau = [(1, 1)] * n
        for blk in blocks:
            m = len(blk)
            w = q_make(m - 1, m)
            alpha = q_add(alpha, w)
            for v in blk:
                tau[v] = q_sub(tau[v], w)
        # Verify sum(tau) == 1
        sum_tau = (0, 1)
        for t in tau:
            sum_tau = q_add(sum_tau, t)
        if sum_tau != (1, 1):
            raise RuntimeError(f"Check 1 failed sum(tau)=1 on {name}")
        # Verify D * L == 1 * tau^T - I and D * tau == alpha * 1 and D * (L - tau tau^T / alpha) == -I
        M = [[(0, 1) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                rank1 = q_div(q_mul(tau[i], tau[j]), alpha)
                M[i][j] = q_sub(L[i][j], rank1)
        for i in range(n):
            dtau = (0, 1)
            for k in range(n):
                dtau = q_add(dtau, q_mul((D[i][k], 1), tau[k]))
            if dtau != alpha:
                raise RuntimeError(f"Check 1 failed D*tau=alpha*1 on {name}")
            for j in range(n):
                dl = (0, 1)
                dm = (0, 1)
                for k in range(n):
                    dk = (D[i][k], 1)
                    dl = q_add(dl, q_mul(dk, L[k][j]))
                    dm = q_add(dm, q_mul(dk, M[k][j]))
                exp_dl = q_sub(tau[j], (1, 1)) if i == j else tau[j]
                exp_dm = (-1, 1) if i == j else (0, 1)
                if dl != exp_dl:
                    raise RuntimeError(f"Check 1 failed D*L identity on {name}")
                if dm != exp_dm:
                    raise RuntimeError(f"Check 1 failed inverse identity on {name}")
    print(f"CHECK 1 PASS: Bapat-Sivasubramanian identities verified exactly on {len(cases)} block graphs.")


# ---------------------------------------------------------------------------
# Check 2: Exact Fibonacci-Lucas and Chebyshev path resolvent trace identities
# ---------------------------------------------------------------------------
def check_2_path_resolvent_identities():
    # Fibonacci F_k and Lucas L_k
    F = [0, 1]
    L_seq = [2, 1]
    for _ in range(30):
        F.append(F[-1] + F[-2])
        L_seq.append(L_seq[-1] + L_seq[-2])
    # Chebyshev-type sequences for cosh(theta)=2: C_k = cosh(k*theta), S_k = sinh(k*theta)/sqrt(3)
    # C_0=1, C_1=2, C_{k+1} = 4*C_k - C_{k-1}; S_0=0, S_1=1, S_{k+1} = 4*S_k - S_{k-1}
    # Identity: C_n^2 - 3*S_n^2 = 1, so C_n / S_n > sqrt(3) strictly!
    C = [1, 2]
    S = [0, 1]
    for _ in range(15):
        C.append(4 * C[-1] - C[-2])
        S.append(4 * S[-1] - S[-2])

    for n in range(2, 13):
        edges = [(i, i + 1) for i in range(n - 1)]
        # c = 1: tr((I + L(P_n))^{-1}) = (n * L_{2n} + 2 * F_{2n}) / (5 * F_{2n})
        M1 = add_identity_q(tree_laplacian_q(n, edges, (1, 1)))
        tr1 = q_mat_inv_trace(M1)
        exp1 = q_make(n * L_seq[2 * n] + 2 * F[2 * n], 5 * F[2 * n])
        if tr1 != exp1:
            raise RuntimeError(f"Check 2 failed c=1 path identity at n={n}: {tr1} != {exp1}")
        # Verify strict inequality L_{2n}^2 - 5 * F_{2n}^2 == 4 > 0
        if L_seq[2 * n] * L_seq[2 * n] - 5 * F[2 * n] * F[2 * n] != 4:
            raise RuntimeError(f"Check 2 failed Lucas-Fibonacci Cassini identity at n={n}")

        # c = 1/2: tr((I + (1/2) L(P_n))^{-1}) = 1/3 + n * C_n / (3 * S_n)
        M2 = add_identity_q(tree_laplacian_q(n, edges, (1, 2)))
        tr2 = q_mat_inv_trace(M2)
        exp2 = q_make(S[n] + n * C[n], 3 * S[n])
        if tr2 != exp2:
            raise RuntimeError(f"Check 2 failed c=1/2 path identity at n={n}: {tr2} != {exp2}")
        # Verify strict inequality C_n^2 - 3 * S_n^2 == 1 > 0
        if C[n] * C[n] - 3 * S[n] * S[n] != 1:
            raise RuntimeError(f"Check 2 failed Pell identity at n={n}")
    print("CHECK 2 PASS: Exact path resolvent identities verified for c=1 and c=1/2 on P_2..P_12.")


# ---------------------------------------------------------------------------
# Check 3: Exact symbolic polynomial verification for t=3 and t=4 block collapse
# ---------------------------------------------------------------------------
def poly_add(a, b):
    m = max(len(a), len(b))
    out = [(0, 1)] * m
    for i in range(len(a)):
        out[i] = q_add(out[i], a[i])
    for i in range(len(b)):
        out[i] = q_add(out[i], b[i])
    return out


def poly_sub(a, b):
    return poly_add(a, [(-x[0], x[1]) for x in b])


def poly_mul(a, b):
    out = [(0, 1)] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        for j in range(len(b)):
            out[i + j] = q_add(out[i + j], q_mul(a[i], b[j]))
    return out


def check_3_block_collapse_polynomials():
    # Verify exact identities:
    # t = 3: 3*(F_Gp(S) - F_Gmax(S)) == (12 + 28*S + 17*S^2 + 3*S^3) / (2*(5 + 3*S)*(2 + S)*(3 + 2*S))
    # t = 4: 3*(F_Gp(S) - F_Gmax(S)) == (8 + 12*S + 3*S^2) / ((2 + S)*(8 + 5*S))
    expected = {
        3: ([(12, 1), (28, 1), (17, 1), (3, 1)],
            poly_mul([(2, 1)], poly_mul([(5, 1), (3, 1)], poly_mul([(2, 1), (1, 1)], [(3, 1), (2, 1)])))),
        4: ([(8, 1), (12, 1), (3, 1)],
            poly_mul([(2, 1), (1, 1)], [(8, 1), (5, 1)])),
    }
    for t in (3, 4):
        Dp = [q_make(t + 2, 3), (1, 1)]
        num_Gp = poly_add(poly_mul([(2 * t - 1, 1)], Dp), [(2, 1)])
        den_Gp = Dp

        d = [(2, 1), (1, 1)]
        d2 = poly_mul(d, d)
        num_U = poly_add(poly_mul([q_make(t - 1, 2)], d), [(1, 1)])
        num_V = poly_add(poly_mul([q_make(t - 1, 4)], d2), [(1, 1)])
        num_tU = poly_sub(poly_mul([(t, 1)], d), num_U)
        num_UV = poly_add(poly_mul(num_U, d), num_V)
        num_G = poly_add(poly_mul(poly_add(poly_mul([(t, 1)], d), num_U), num_tU), num_UV)
        den_G = poly_mul(d, num_tU)

        num_diff = poly_sub(poly_mul(num_Gp, den_G), poly_mul(num_G, den_Gp))
        den_diff = poly_mul(den_Gp, den_G)

        exp_num, exp_den = expected[t]
        # Verify cross-multiplication num_diff * exp_den == exp_num * den_diff identically
        lhs = poly_mul(num_diff, exp_den)
        rhs = poly_mul(exp_num, den_diff)
        # Trim trailing zeros
        while len(lhs) > 1 and lhs[-1] == (0, 1):
            lhs.pop()
        while len(rhs) > 1 and rhs[-1] == (0, 1):
            rhs.pop()
        if lhs != rhs:
            raise RuntimeError(f"Check 3 polynomial mismatch at t={t}")
        # Verify all expected numerator and denominator coefficients are strictly positive
        for c in exp_num + exp_den:
            if c[0] <= 0 or c[1] <= 0:
                raise RuntimeError(f"Check 3 non-positive coefficient at t={t}")
    print("CHECK 3 PASS: Exact t=3 cubic and t=4 quadratic collapse identities verified with strictly positive coefficients.")


# ---------------------------------------------------------------------------
# Check 4: Exhaustive verification on ALL non-isomorphic trees for 3 <= n <= 8
# ---------------------------------------------------------------------------
def check_4_exhaustive_trees():
    expected_counts = {3: 1, 4: 2, 5: 3, 6: 6, 7: 11, 8: 23}
    total_trees = 0
    for n in range(3, 9):
        trees = nonisomorphic_trees(n)
        if len(trees) != expected_counts[n]:
            raise RuntimeError(f"Check 4 wrong tree count at n={n}: {len(trees)}")
        path_edges = [(i, i + 1) for i in range(n - 1)]
        star_edges = [(0, i) for i in range(1, n)]
        tr_p_1 = q_mat_inv_trace(add_identity_q(tree_laplacian_q(n, path_edges, (1, 1))))
        tr_s_1 = q_mat_inv_trace(add_identity_q(tree_laplacian_q(n, star_edges, (1, 1))))
        tr_p_half = q_mat_inv_trace(add_identity_q(tree_laplacian_q(n, path_edges, (1, 2))))
        tr_s_half = q_mat_inv_trace(add_identity_q(tree_laplacian_q(n, star_edges, (1, 2))))

        ub_norm = ceil_one_minus_inv_sqrt(n, 5)
        lb_norm = (n // 2) - 2
        ub_unnorm_tree = ceil_one_minus_inv_sqrt(n, 3)
        lb_unnorm = (n // 3) - 2

        for edges in trees:
            total_trees += 1
            blocks = [[u, v] for u, v in edges]
            adj = blocks_to_adj(n, blocks)
            D = distance_matrix(n, adj)
            c = charpoly_faddeev(D)
            sign = 1 if ((n - 1) % 2 == 0) else -1
            abs_c = [sign * c[k] for k in range(n - 1)]
            for val in abs_c:
                if val <= 0:
                    raise RuntimeError(f"Check 4 non-positive coefficient at n={n}")
            # Normalized coefficients d_k = (-1)^{n-1} c_k / 2^{n-k-2}
            d_seq = []
            for k in range(n - 1):
                pw = 1 << (n - k - 2)
                if abs_c[k] % pw != 0:
                    raise RuntimeError(f"Check 4 divisibility failed at n={n}, k={k}")
                d_seq.append(abs_c[k] // pw)
            peaks_norm = find_peaks(d_seq)
            for pk in peaks_norm:
                if not (lb_norm <= pk <= ub_norm):
                    raise RuntimeError(f"Check 4 Theorem 1.1 bound failed at n={n}, pk={pk}")
            peaks_unnorm = find_peaks(abs_c)
            for pk in peaks_unnorm:
                if not (lb_unnorm <= pk <= ub_unnorm_tree):
                    raise RuntimeError(f"Check 4 Theorem 1.2(b) bound failed at n={n}, pk={pk}")
            # Resolvent extremality for c=1 and c=1/2
            tr_1 = q_mat_inv_trace(add_identity_q(tree_laplacian_q(n, edges, (1, 1))))
            tr_half = q_mat_inv_trace(add_identity_q(tree_laplacian_q(n, edges, (1, 2))))
            if q_cmp(tr_p_1, tr_1) > 0 or q_cmp(tr_1, tr_s_1) > 0:
                raise RuntimeError(f"Check 4 Theorem 1.4 c=1 failed at n={n}")
            if q_cmp(tr_p_half, tr_half) > 0 or q_cmp(tr_half, tr_s_half) > 0:
                raise RuntimeError(f"Check 4 Theorem 1.4 c=1/2 failed at n={n}")
    print(f"CHECK 4 PASS: All {total_trees} non-isomorphic trees on 3 <= n <= 8 verified for Theorems 1.1, 1.2(b), and 1.4.")


# ---------------------------------------------------------------------------
# Check 5: Structured and non-uniform block graphs up to n = 21
# ---------------------------------------------------------------------------
def build_block_graph_suite():
    suite = []
    # Cliques K_3..K_14
    for n in range(3, 15):
        suite.append((f"K_{n}", n, [list(range(n))]))
    # Stars K_{1,n-1} for n=3..16
    for n in range(3, 17):
        suite.append((f"K_{{1,{n-1}}}", n, [[0, i] for i in range(1, n)]))
    # Paths P_4..P_18 (P_3 is isomorphic to K_{1,2}, already included above)
    for n in range(4, 19):
        suite.append((f"P_{n}", n, [[i, i + 1] for i in range(n - 1)]))
    # Windmills W(t, k): k cliques of size t sharing vertex 0
    for t in (3, 4, 5):
        for k in (2, 3, 4):
            n = 1 + k * (t - 1)
            blocks = []
            nxt = 1
            for _ in range(k):
                blk = [0] + list(range(nxt, nxt + t - 1))
                nxt += t - 1
                blocks.append(blk)
            suite.append((f"W({t},{k})", n, blocks))
    # Barbells B(t, ell): two K_t connected by path of length ell
    for t in (3, 4, 5):
        for ell in (1, 2, 4, 6):
            n = 2 * t + ell - 1
            blocks = [list(range(t))]
            cur = t - 1
            nxt = t
            for _ in range(ell):
                blocks.append([cur, nxt])
                cur = nxt
                nxt += 1
            blocks.append([cur] + list(range(nxt, nxt + t - 1)))
            suite.append((f"B({t},{ell})", n, blocks))
    # Lollipops L(t, ell): K_t with attached path of length ell
    for t in (3, 4, 5, 6):
        for ell in (1, 3, 6):
            n = t + ell
            blocks = [list(range(t))]
            cur = t - 1
            for step in range(ell):
                blocks.append([cur, t + step])
                cur = t + step
            suite.append((f"L({t},{ell})", n, blocks))
    # Clique paths: m >= 3 cliques of size t chained in a path (m = 2 is W(t,2))
    for t in (3, 4, 5):
        for m in (3, 4, 5):
            n = 1 + m * (t - 1)
            blocks = []
            cur = 0
            nxt = 1
            for _ in range(m):
                blk = [cur] + list(range(nxt, nxt + t - 1))
                blocks.append(blk)
                cur = nxt + t - 2
                nxt += t - 1
            suite.append((f"CP({t},{m})", n, blocks))
    # Non-uniform block graphs (mixed clique sizes + branches)
    suite.append(("Mix_1", 10, [[0, 1, 2, 3], [3, 4, 5], [5, 6], [6, 7], [2, 8, 9]]))
    suite.append(("Mix_2", 12, [[0, 1, 2, 3, 4], [4, 5, 6], [6, 7, 8, 9], [1, 10], [2, 11]]))
    suite.append(("Mix_3", 15, [[0, 1, 2], [0, 3, 4, 5], [0, 6, 7, 8, 9], [5, 10, 11], [9, 12], [12, 13, 14]]))
    suite.append(("Mix_4", 18, [[0, 1, 2, 3], [3, 4, 5, 6], [6, 7, 8, 9], [9, 10, 11, 12], [12, 13, 14, 15], [3, 16], [9, 17]]))
    suite.append(("Mix_5", 20, [[0, 1, 2, 3, 4, 5], [5, 6], [6, 7], [7, 8, 9, 10], [10, 11], [11, 12], [12, 13, 14, 15, 16], [16, 17], [17, 18], [18, 19]]))
    return suite


def check_5_block_graphs():
    suite = build_block_graph_suite()
    for name, n, blocks in suite:
        adj = blocks_to_adj(n, blocks)
        D = distance_matrix(n, adj)
        c = charpoly_faddeev(D)
        sign = 1 if ((n - 1) % 2 == 0) else -1
        abs_c = [sign * c[k] for k in range(n - 1)]
        for val in abs_c:
            if val <= 0:
                raise RuntimeError(f"Check 5 non-positive coefficient on {name}")
        peaks = find_peaks(abs_c)
        lb = (n // 3) - 2
        ub = n // 2
        for pk in peaks:
            if not (lb <= pk <= ub):
                raise RuntimeError(f"Check 5 Theorem 1.2(a) failed on {name}: n={n}, pk={pk}")
        # Verify Theorem 1.5 star upper bound on tr((I + L(G))^{-1})
        L = block_laplacian_q(n, blocks)
        tr_G = q_mat_inv_trace(add_identity_q(L))
        # Star formula: (2n - 1)/3 + 2/(n + 2)
        tr_star = q_add(q_make(2 * n - 1, 3), q_make(2, n + 2))
        cmp_val = q_cmp(tr_G, tr_star)
        is_star = name.startswith("K_{1,")
        if is_star:
            if cmp_val != 0:
                raise RuntimeError(f"Check 5 star equality failed on {name}")
        else:
            if cmp_val >= 0:
                raise RuntimeError(f"Check 5 strict star inequality failed on {name}: {tr_G} >= {tr_star}")
    max_n = max(n for _, n, _ in suite)
    if max_n != 21:
        raise RuntimeError(f"Check 5 unexpected max_n={max_n}")
    print(f"CHECK 5 PASS: {len(suite)} pairwise non-isomorphic block graphs (up to n={max_n}) verified for Theorems 1.2(a) and 1.5.")


# ---------------------------------------------------------------------------
# Check 6: Direct GTS and t-block-collapse monotonicity spot-checks
# ---------------------------------------------------------------------------
def check_6_monotonicity_spot_checks():
    # GTS along paths of length ell = 1, 2, 3, 4 for both c = 1 and c = 1/2
    gts_count = 0
    for ell in (1, 2, 3, 4):
        # Path 0 - 1 - ... - ell; H_x = K_{1,2} attached at 0; H_y = P_3 attached at ell
        base_path = [(i, i + 1) for i in range(ell)]
        nxt = ell + 1
        hx = [(0, nxt), (0, nxt + 1)]
        nxt += 2
        hy_before = [(ell, nxt), (nxt, nxt + 1)]
        hy_after = [(0, nxt), (nxt, nxt + 1)]
        n = nxt + 2
        edges_before = base_path + hx + hy_before
        edges_after = base_path + hx + hy_after
        for c_q in ((1, 1), (1, 2)):
            tr_b = q_mat_inv_trace(add_identity_q(tree_laplacian_q(n, edges_before, c_q)))
            tr_a = q_mat_inv_trace(add_identity_q(tree_laplacian_q(n, edges_after, c_q)))
            if q_cmp(tr_a, tr_b) <= 0:
                raise RuntimeError(f"Check 6 GTS monotonicity failed at ell={ell}, c={c_q}")
            gts_count += 1

    # t-block collapse for t = 3, 4, 5, 6 with nontrivial attachments
    collapse_count = 0
    for t in (3, 4, 5, 6):
        # Block B = [0, 1, ..., t-1]; attach K_3 at 0, edge at 1, K_4 at 2
        blocks_before = [list(range(t))]
        nxt = t
        blocks_before.append([0, nxt, nxt + 1])
        nxt += 2
        blocks_before.append([1, nxt])
        nxt += 1
        blocks_before.append([2, nxt, nxt + 1, nxt + 2])
        nxt += 3
        n = nxt
        # Collapse B into vertex 0 plus t-1 pendant leaves 1..t-1; reattach all subgraphs at 0
        blocks_after = [[0, i] for i in range(1, t)]
        blocks_after.append([0, t, t + 1])
        blocks_after.append([0, t + 2])
        blocks_after.append([0, t + 3, t + 4, t + 5])
        tr_b = q_mat_inv_trace(add_identity_q(block_laplacian_q(n, blocks_before)))
        tr_a = q_mat_inv_trace(add_identity_q(block_laplacian_q(n, blocks_after)))
        if q_cmp(tr_a, tr_b) <= 0:
            raise RuntimeError(f"Check 6 block-collapse monotonicity failed at t={t}")
        collapse_count += 1
    print(f"CHECK 6 PASS: {gts_count} GTS transitions and {collapse_count} t-block collapses verified strictly monotone.")


def main():
    check_1_bapat_sivasubramanian()
    check_2_path_resolvent_identities()
    check_3_block_collapse_polynomials()
    check_4_exhaustive_trees()
    check_5_block_graphs()
    check_6_monotonicity_spot_checks()
    print("ALL 6 EXACT VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
