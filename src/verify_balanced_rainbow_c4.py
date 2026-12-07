#!/usr/bin/env python3
"""Exact-integer, zero-float verifier for rainbow C_4 in balanced colorings (Erdos #811).

Uses only Python standard library modules (`itertools`, `sys`), exact integer
arithmetic (zero floats, zero true-division `/` operators, zero `assert` statements),
and deterministic inputs.
"""

import itertools
import sys


def require(cond, msg):
    if not cond:
        sys.stderr.write("VERIFICATION FAILURE: " + msg + "\n")
        sys.exit(1)


def matmul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mat_trace(A):
    return sum(A[i][i] for i in range(len(A)))


def frob2(A):
    n = len(A)
    return sum(A[i][j] * A[i][j] for i in range(n) for j in range(n))


def compute_S4(mats):
    m = len(mats)
    total = 0
    for a, b, c, d in itertools.combinations(range(m), 4):
        AB = matmul(mats[a], mats[b])
        CD = matmul(mats[c], mats[d])
        DC = matmul(mats[d], mats[c])
        AC = matmul(mats[a], mats[c])
        BD = matmul(mats[b], mats[d])
        total += mat_trace(matmul(AB, CD)) + mat_trace(matmul(AB, DC)) + mat_trace(matmul(AC, BD))
    return total


def det_sym_zero_sum_matrices(m, n):
    """Build deterministic non-commuting symmetric integer matrices summing to 0."""
    state = 1234567 + 97 * m + 13 * n
    mats = []
    for _ in range(m - 1):
        M = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                state = (1103515245 * state + 12345) & 0x7FFFFFFF
                val = ((state >> 16) % 7) - 3
                M[i][j] = val
                M[j][i] = val
        mats.append(M)
    last = [[-sum(M[i][j] for M in mats) for j in range(n)] for i in range(n)]
    mats.append(last)
    return mats


def check_universal_sos_identity():
    """Check 1: Theorem 1 exact SOS identity on non-commuting integer matrices and sharpness vectors."""
    results = []
    for m in range(4, 9):
        n = 4
        Es = det_sym_zero_sum_matrices(m, n)
        for i in range(n):
            for j in range(n):
                require(sum(E[i][j] for E in Es) == 0, f"Zero-sum failed at m={m}")
        E2 = [matmul(E, E) for E in Es]
        S = [[sum(M[i][j] for M in E2) for j in range(n)] for i in range(n)]
        P4 = sum(mat_trace(matmul(M, M)) for M in E2)
        Q22 = sum(mat_trace(matmul(E2[i], E2[j])) for i in range(m) for j in range(i + 1, m))
        A_alt = sum(
            mat_trace(matmul(matmul(Es[i], Es[j]), matmul(Es[i], Es[j])))
            for i in range(m)
            for j in range(i + 1, m)
        )
        S4 = compute_S4(Es)
        # Lemma 2.1 check:
        require(frob2(S) == P4 + 2 * Q22, f"||S||_F^2 mismatch at m={m}")
        require(8 * S4 == 4 * Q22 + 2 * A_alt - 3 * P4, f"Lemma 2.1 mismatch at m={m}")

        # Theorem 1 check:
        lhs = (m - 1) * (m - 2) * (16 * (m * m - 3 * m + 3) * S4 + 6 * (m - 2) * (m - 3) * P4)
        sum_phi = 0
        sum_psi = 0
        for i in range(m):
            for j in range(i + 1, m):
                EiEj = matmul(Es[i], Es[j])
                EjEi = matmul(Es[j], Es[i])
                Xij = [[EiEj[r][c] + EjEi[r][c] for c in range(n)] for r in range(n)]
                Cij = [[EiEj[r][c] - EjEi[r][c] for c in range(n)] for r in range(n)]
                Mij = [
                    [
                        (m - 1) * (m - 2) * Xij[r][c]
                        + 2 * (m - 1) * (E2[i][r][c] + E2[j][r][c])
                        - 2 * S[r][c]
                        for c in range(n)
                    ]
                    for r in range(n)
                ]
                sum_phi += frob2(Mij)
                sum_psi += frob2(Cij)
        rhs = 3 * sum_phi + m * (m - 1) * (m - 2) * (m - 3) * sum_psi
        require(sum_psi > 0, f"Test matrices unexpectedly commuted at m={m}")
        require(lhs == rhs and lhs >= 0, f"Theorem 1 SOS mismatch at m={m}: {lhs} != {rhs}")
        results.append((m, sum_psi, lhs))

    # Sharpness vector (m - 1, -1, ..., -1) for m = 4..30:
    for m in range(4, 31):
        xs = [m - 1] + [-1] * (m - 1)
        require(sum(xs) == 0, f"Sharpness vector sum nonzero at m={m}")
        p4 = sum(x ** 4 for x in xs)
        e4 = (
            ((m - 1) * (m - 2) * (m - 3) * (m - 4)) // 24
            - (m - 1) * (((m - 1) * (m - 2) * (m - 3)) // 6)
        )
        s4 = 3 * e4
        lhs = 16 * (m * m - 3 * m + 3) * s4 + 6 * (m - 2) * (m - 3) * p4
        require(lhs == 0, f"Sharpness equality failed at m={m}: got {lhs}")
    return results


def verify_balanced_coloring(n, m, color_fn, label):
    require((n - 1) % m == 0, f"{label}: m does not divide n-1")
    d = (n - 1) // m
    A = [[[0] * n for _ in range(n)] for _ in range(m)]
    deg = [[0] * m for _ in range(n)]
    for u in range(n):
        for v in range(u + 1, n):
            c = color_fn(u, v)
            require(0 <= c < m, f"{label}: invalid color {c}")
            A[c][u][v] = 1
            A[c][v][u] = 1
            deg[u][c] += 1
            deg[v][c] += 1
    for u in range(n):
        for c in range(m):
            require(deg[u][c] == d, f"{label}: unbalanced degree at u={u}, c={c}")

    # Direct combinatorial count of unordered rainbow C_4's:
    direct = 0
    for a, b, c, e in itertools.combinations(range(n), 4):
        for cyc in ((a, b, c, e), (a, b, e, c), (a, c, b, e)):
            cols = set()
            for idx in range(4):
                u = cyc[idx]
                v = cyc[(idx + 1) % 4]
                if u > v:
                    u, v = v, u
                cols.add(color_fn(u, v))
            if len(cols) == 4:
                direct += 1

    Z = compute_S4(A)
    require(Z == direct, f"{label}: Z={Z} != direct={direct}")

    # Exact integer scaled centered matrices F_c = m * E_c = m * A_c - (J - I):
    F = [
        [[m * A[c][i][j] - (0 if i == j else 1) for j in range(n)] for i in range(n)]
        for c in range(m)
    ]
    for c in range(m):
        for i in range(n):
            require(sum(F[c][i]) == 0, f"{label}: F_c * 1 != 0")
    for i in range(n):
        for j in range(n):
            require(sum(F[c][i][j] for c in range(m)) == 0, f"{label}: sum F_c != 0")

    F2 = [matmul(X, X) for X in F]
    F3 = [matmul(F2[c], F[c]) for c in range(m)]
    F4 = [matmul(F2[c], F2[c]) for c in range(m)]
    tr2 = sum(mat_trace(X) for X in F2)
    tr3 = sum(mat_trace(X) for X in F3)
    tr4 = sum(mat_trace(X) for X in F4)
    require(tr2 == m * (m - 1) * n * (n - 1), f"{label}: Tr(F^2) mismatch")

    S4_F = compute_S4(F)
    c4 = (m * (m - 1) * (m - 2) * (m - 3)) // 24
    term2_num = 3 * (m - 2) * (m - 3) * tr2
    require(term2_num % 4 == 0, f"{label}: unexpected non-integer 2-E term")
    rhs = (
        3 * c4 * ((m * d) ** 4)
        + S4_F
        - (m - 3) * tr3
        - (term2_num // 4)
        + 3 * c4 * (n - 1)
    )
    require((m ** 4) * Z == rhs, f"{label}: Lemma 3.2(3) expansion mismatch")

    sos_slack = 16 * (m * m - 3 * m + 3) * S4_F + 6 * (m - 2) * (m - 3) * tr4
    require(sos_slack >= 0, f"{label}: negative SOS slack")

    comm_sum = 0
    for i in range(m):
        for j in range(i + 1, m):
            FiFj = matmul(F[i], F[j])
            FjFi = matmul(F[j], F[i])
            Cij = [[FiFj[r][c] - FjFi[r][c] for c in range(n)] for r in range(n)]
            comm_sum += frob2(Cij)
    return (label, n, m, d, Z, sos_slack, comm_sum)


def check_balanced_colorings():
    """Check 2: Six explicit balanced colorings including AG(2,3) on K_9."""
    rows = []

    # 1. AG(2,3) on K_9 (m=4, d=2):
    def ag23(u, v):
        x1, y1 = divmod(u, 3)
        x2, y2 = divmod(v, 3)
        dx = (x2 - x1) % 3
        dy = (y2 - y1) % 3
        if dx == 0:
            return 3
        inv_dx = 1 if dx == 1 else 2
        return (dy * inv_dx) % 3

    r_ag = verify_balanced_coloring(9, 4, ag23, "AG(2,3) on K_9")
    require(r_ag[4] == 0 and r_ag[5] == 0 and r_ag[6] == 0, "AG(2,3) must have Z=0, SOS=0, comm=0")
    rows.append(r_ag)

    # 2. Cyclotomic 4-coloring of K_17 (generator 3 mod 17):
    dlog17 = {}
    val = 1
    for k in range(16):
        dlog17[val] = k
        val = (val * 3) % 17
    rows.append(verify_balanced_coloring(17, 4, lambda u, v: dlog17[(v - u) % 17] % 4, "Cyclotomic K_17"))

    # 3. 1-factorization of K_6 (m=5, d=1):
    def f1_k6(u, v):
        if v == 5:
            return u
        return ((u + v) * 3) % 5  # (u + v) / 2 mod 5

    r_k6 = verify_balanced_coloring(6, 5, f1_k6, "1-factorization K_6")
    require(r_k6[4] == 15, f"Expected 15 rainbow C_4 in K_6 1-factorization, got {r_k6[4]}")
    rows.append(r_k6)

    # 4. Cyclotomic 5-coloring of K_11 (generator 2 mod 11):
    dlog11 = {}
    val = 1
    for k in range(10):
        dlog11[val] = k
        val = (val * 2) % 11
    rows.append(verify_balanced_coloring(11, 5, lambda u, v: dlog11[(v - u) % 11] % 5, "Cyclotomic K_11"))

    # 5. Cyclotomic 6-coloring of K_13 (generator 2 mod 13):
    dlog13 = {}
    val = 1
    for k in range(12):
        dlog13[val] = k
        val = (val * 2) % 13
    rows.append(verify_balanced_coloring(13, 6, lambda u, v: dlog13[(v - u) % 13] % 6, "Cyclotomic K_13"))

    # 6. 1-factorization of K_8 (m=7, d=1):
    def f1_k8(u, v):
        if v == 7:
            return u
        return ((u + v) * 4) % 7  # (u + v) / 2 mod 7

    rows.append(verify_balanced_coloring(8, 7, f1_k8, "1-factorization K_8"))
    return rows


def poly_mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def poly_add(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def poly_pow(p, k):
    r = [1]
    for _ in range(k):
        r = poly_mul(r, p)
    return r


def eval_R_direct(m, d):
    A = m * m - 3 * m + 3
    return (
        (m ** 3) * (m - 2) * A * (d ** 3)
        - 3 * (m - 2) * ((m * d + 1) ** 3)
        - 8 * A * ((m * d + 1) ** 2)
        - 6 * (m - 2) * A * (m * d + 1)
        + (m - 2) * A
    )


def eval_R_coeffs(m):
    A = m * m - 3 * m + 3
    c3 = (m ** 4) * (m - 2) * (m - 3)
    b2 = (m ** 2) * (8 * m * m - 15 * m + 6)
    b1 = m * (9 * (m - 2) + (6 * m + 4) * A)
    b0 = 3 * (m - 2) + (5 * m - 2) * A
    return c3, b2, b1, b0


def check_polynomial_positivity():
    """Check 3: Theorem 2 polynomial R(m, d) coefficients, base values, and R(7 + u, 1) expansion."""
    for m in range(4, 61):
        c3, b2, b1, b0 = eval_R_coeffs(m)
        require(c3 > 0 and b2 > 0 and b1 > 0 and b0 > 0, f"Non-positive coeff in R at m={m}")
        for d in range(1, 6):
            lhs = eval_R_direct(m, d)
            rhs = c3 * (d ** 3) - b2 * (d ** 2) - b1 * d - b0
            require(lhs == rhs, f"R(m, d) expansion mismatch at m={m}, d={d}")

    r44 = eval_R_direct(4, 4)
    r52 = eval_R_direct(5, 2)
    r62 = eval_R_direct(6, 2)
    r71 = eval_R_direct(7, 1)
    require(r44 == 10268 and r52 == 11902 and r62 == 83928 and r71 == 22328, "Base R values mismatch")

    # Compute exact polynomial R(7 + u, 1) in u = m - 7:
    m_u = [7, 1]
    m2_u = [5, 1]
    m3_u = [4, 1]
    A_u = poly_add(poly_add(poly_pow(m_u, 2), [-3 * x for x in m_u]), [3])
    c3_u = poly_mul(poly_mul(poly_pow(m_u, 4), m2_u), m3_u)
    b2_u = poly_mul(
        poly_pow(m_u, 2),
        poly_add(poly_add([8 * x for x in poly_pow(m_u, 2)], [-15 * x for x in m_u]), [6]),
    )
    b1_u = poly_mul(
        m_u,
        poly_add([9 * x for x in m2_u], poly_mul(poly_add([6 * x for x in m_u], [4]), A_u)),
    )
    b0_u = poly_add([3 * x for x in m2_u], poly_mul(poly_add([5 * x for x in m_u], [-2]), A_u))
    R1_u = poly_add(c3_u, [-x for x in poly_add(poly_add(b2_u, b1_u), b0_u)])
    expected_u = [22328, 33295, 17013, 4210, 552, 37, 1]
    require(R1_u == expected_u, f"R(7 + u, 1) mismatch: {R1_u}")
    require(all(c > 0 for c in R1_u), "Non-positive coefficient in R(7 + u, 1)")

    for m in range(7, 61):
        u = m - 7
        poly_val = sum(R1_u[k] * (u ** k) for k in range(len(R1_u)))
        require(poly_val == eval_R_direct(m, 1) and poly_val > 0, f"R(m, 1) mismatch at m={m}")

    # Verify exact m=4 lower bound at n=17: (4*3*1 / (8*16*7)) * 10268 == 7701 / 56
    require(4 * 3 * 1 * r44 * 56 == 8 * 16 * 7 * 7701, "n=17 exact bound 7701/56 mismatch")
    return (r44, r52, r62, r71, R1_u)


def canonical_graph(v, edges):
    best = None
    for perm in itertools.permutations(range(v)):
        mapped = tuple(sorted((min(perm[a], perm[b]), max(perm[a], perm[b])) for a, b in edges))
        if best is None or mapped < best:
            best = mapped
    return best


def two_core_signature(v, edges):
    adj = [set() for _ in range(v)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    alive = set(range(v))
    changed = True
    while changed:
        changed = False
        for u in list(alive):
            if len(adj[u] & alive) <= 1:
                alive.remove(u)
                changed = True
    core_edges = [(a, b) for a, b in edges if a in alive and b in alive]
    return (len(alive), len(core_edges))


def check_m_le_4_classification():
    """Check 4: Exhaustive enumeration of all graphs without isolated vertices with 1 <= m <= 4 edges."""
    counts = {}
    core_totals = {(0, 0): 0, (3, 3): 0, (4, 4): 0}
    for m in (1, 2, 3, 4):
        seen = {}
        for v in range(2, 2 * m + 1):
            all_e = list(itertools.combinations(range(v), 2))
            if len(all_e) < m:
                continue
            for edges in itertools.combinations(all_e, m):
                used = set()
                for a, b in edges:
                    used.add(a)
                    used.add(b)
                if len(used) < v:
                    continue
                can = canonical_graph(v, edges)
                if can not in seen:
                    sig = two_core_signature(v, edges)
                    require(sig in core_totals, f"Unexpected 2-core {sig} at m={m}")
                    seen[can] = sig
        counts[m] = len(seen)
        for sig in seen.values():
            core_totals[sig] += 1
    require(counts == {1: 1, 2: 2, 3: 5, 4: 11}, f"Graph counts mismatch: {counts}")
    require(core_totals == {(0, 0): 15, (3, 3): 3, (4, 4): 1}, f"Core breakdown mismatch: {core_totals}")
    return counts, core_totals


def check_nonuniform_regular():
    """Check 5: Theorem 4 benchmark density tuples and explicit non-uniform regular 4-coloring of K_13."""
    # Exact integer check of 28 * p0*p1*p2*p3 > sum p_c^3 * (1 - p_c), clearing common denominator D^4:
    benchmarks = [
        ((1, 1, 1, 1), 4),
        ((2, 2, 1, 1), 6),
        ((3, 3, 2, 2), 10),
        ((141, 53, 53, 53), 300),
    ]
    for nums, D in benchmarks:
        require(sum(nums) == D, f"Density tuple does not sum to {D}: {nums}")
        lhs = 28 * nums[0] * nums[1] * nums[2] * nums[3]
        rhs = sum((a ** 3) * (D - a) for a in nums)
        require(lhs > rhs, f"Non-uniform positivity failed for {nums}/{D}: {lhs} <= {rhs}")

    # Explicit non-uniform regular 4-coloring of K_13 with degrees (4, 4, 2, 2), p = (1/3, 1/3, 1/6, 1/6):
    n = 13
    m = 4
    dlog13 = {}
    val = 1
    for k in range(12):
        dlog13[val] = k
        val = (val * 2) % 13

    def color_k13_nonunif(u, v):
        r = dlog13[(v - u) % 13] % 6
        if r in (0, 1):
            return 0
        if r in (2, 3):
            return 1
        if r == 4:
            return 2
        return 3

    expected_degs = (4, 4, 2, 2)
    A = [[[0] * n for _ in range(n)] for _ in range(m)]
    deg = [[0] * m for _ in range(n)]
    for u in range(n):
        for v in range(u + 1, n):
            c = color_k13_nonunif(u, v)
            A[c][u][v] = 1
            A[c][v][u] = 1
            deg[u][c] += 1
            deg[v][c] += 1
    for u in range(n):
        for c in range(m):
            require(deg[u][c] == expected_degs[c], f"Non-uniform degree mismatch at u={u}, c={c}")

    # Direct rainbow C_4 count vs Z^(4):
    direct = 0
    for a, b, c, e in itertools.combinations(range(n), 4):
        for cyc in ((a, b, c, e), (a, b, e, c), (a, c, b, e)):
            cols = set()
            for idx in range(4):
                u = cyc[idx]
                v = cyc[(idx + 1) % 4]
                if u > v:
                    u, v = v, u
                cols.add(color_k13_nonunif(u, v))
            if len(cols) == 4:
                direct += 1
    Z = compute_S4(A)
    require(Z == direct and Z > 0, f"K_13 non-uniform Z={Z} != direct={direct}")

    # Verify exact integer scaled centered matrices G_c = 12 * E_c = 12 * A_c - d_c * (J - I)
    # and verify G_c == 12 * P (A_c + p_c I) P via 13 * G_c == (13 I - J)(12 A_c + d_c I)(13 I - J) / 13:
    G = [
        [[12 * A[c][i][j] - (0 if i == j else expected_degs[c]) for j in range(n)] for i in range(n)]
        for c in range(m)
    ]
    P_scaled = [[(13 if i == j else 0) - 1 for j in range(n)] for i in range(n)]
    for c in range(m):
        # Zero row sums & exact Tr(G_c^2) = 144 * p_c*(1-p_c)*n*(n-1) = d_c * (12 - d_c) * n * (n - 1):
        for i in range(n):
            require(sum(G[c][i]) == 0, f"G_{c} * 1 != 0")
        M_inner = [[12 * A[c][i][j] + (expected_degs[c] if i == j else 0) for j in range(n)] for i in range(n)]
        proj = matmul(matmul(P_scaled, M_inner), P_scaled)
        for i in range(n):
            for j in range(n):
                require(proj[i][j] == 169 * G[c][i][j], f"Projection identity failed at c={c}")
        tr2 = mat_trace(matmul(G[c], G[c]))
        require(tr2 == expected_degs[c] * (12 - expected_degs[c]) * n * (n - 1), f"Non-uniform Tr(G^2) mismatch at c={c}")
    for i in range(n):
        for j in range(n):
            require(sum(G[c][i][j] for c in range(m)) == 0, "sum G_c != 0")
    return len(benchmarks), Z


def main():
    sos_rows = check_universal_sos_identity()
    bal_rows = check_balanced_colorings()
    r44, r52, r62, r71, R1_u = check_polynomial_positivity()
    counts, cores = check_m_le_4_classification()
    n_bench, z_k13_nu = check_nonuniform_regular()

    print("CHECK 1 (Theorem 1 universal non-commutative SOS identity m=4..8 & sharpness m=4..30): PASS")
    for m, comm, lhs in sos_rows:
        print(f"  m={m}: sum||[E_i,E_j]||_F^2={comm}, LHS=RHS={lhs}")
    print("CHECK 2 (Lemmas 3.1-3.2 & Theorem 2 explicit balanced colorings, incl. AG(2,3) K_9): PASS")
    for label, n, m, d, Z, slack, comm in bal_rows:
        print(f"  {label} (n={n}, m={m}, d={d}): N_rb(C4)=Z={Z}, SOS_slack={slack}, comm_sum={comm}")
    print(
        f"CHECK 3 (Theorem 2 exact polynomial R(m,d) & R(7+u,1)={R1_u}, m=4..60): PASS "
        f"(R(4,4)={r44}, R(5,2)={r52}, R(6,2)={r62}, R(7,1)={r71})"
    )
    print(
        f"CHECK 4 (Corollary 3.1 exhaustive m<=4 graph classification: counts={counts}, 2-cores={cores}): PASS"
    )
    print(
        f"CHECK 5 (Theorem 4 non-uniform regular 4-colorings: {n_bench} benchmark tuples, "
        f"K_13 deg=(4,4,2,2) N_rb(C4)=Z={z_k13_nu}): PASS"
    )
    print("ALL FINITE CHECKS PASSED")


if __name__ == "__main__":
    main()
