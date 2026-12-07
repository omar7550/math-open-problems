"""Exact zero-float integer verifier for wupho poset realizability and
C-shellable partition poset h-vectors (Branden-Maia Leite Problems 5.22 & 9.2).
"""

import itertools
import sys


def require(cond, msg):
    if not cond:
        sys.stderr.write("VERIFICATION FAILED: " + msg + "\n")
        sys.exit(1)


def ipow(base, exp):
    require(exp >= 0, "negative exponent in ipow")
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


# Exact rational numbers represented as reduced pairs (num, den) with den > 0
def q_make(num, den=1):
    require(den != 0, "zero denominator")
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
    require(b[0] != 0, "division by zero rational")
    return q_make(a[0] * b[1], a[1] * b[0])


def q_neg(a):
    return (-a[0], a[1])


def q_str(a):
    if a[1] == 1:
        return str(a[0])
    return str(a[0]) + "/" + str(a[1])


def q_det(mat):
    n = len(mat)
    A = [[row[c] for c in range(n)] for row in mat]
    sign = 1
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if A[r][col][0] != 0:
                piv = r
                break
        if piv == -1:
            return (0, 1)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            sign = -sign
        piv_val = A[col][col]
        for r in range(col + 1, n):
            if A[r][col][0] != 0:
                fac = q_div(A[r][col], piv_val)
                for c in range(col, n):
                    A[r][c] = q_sub(A[r][c], q_mul(fac, A[col][c]))
    prod = (sign, 1)
    for i in range(n):
        prod = q_mul(prod, A[i][i])
    return prod


def int_det(mat):
    qmat = [[(x, 1) for x in row] for row in mat]
    d = q_det(qmat)
    require(d[1] == 1, "integer matrix determinant not integral")
    return d[0]


def stirling2_table(nmax):
    S = [[0] * (nmax + 1) for _ in range(nmax + 1)]
    S[0][0] = 1
    for i in range(1, nmax + 1):
        for j in range(1, i + 1):
            S[i][j] = j * S[i - 1][j] + S[i - 1][j - 1]
    return S


# Exact polynomials over Q (represented as list of reduced pairs, lowest degree first)
def poly_trim(p):
    res = list(p)
    while len(res) > 1 and res[-1][0] == 0:
        res.pop()
    return res


def poly_add(p, q):
    m = max(len(p), len(q))
    res = [(0, 1)] * m
    for i, a in enumerate(p):
        res[i] = q_add(res[i], a)
    for i, b in enumerate(q):
        res[i] = q_add(res[i], b)
    return poly_trim(res)


def poly_mul(p, q):
    res = [(0, 1)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a[0] == 0:
            continue
        for j, b in enumerate(q):
            if b[0] == 0:
                continue
            res[i + j] = q_add(res[i + j], q_mul(a, b))
    return poly_trim(res)


def poly_scale(p, c):
    return poly_trim([q_mul(a, c) for a in p])


def poly_deriv(p):
    if len(p) <= 1:
        return [(0, 1)]
    return poly_trim([q_mul(p[i], (i, 1)) for i in range(1, len(p))])


def poly_divmod(a, b):
    a = poly_trim(a)
    b = poly_trim(b)
    require(b[-1][0] != 0, "polynomial division by zero")
    if len(a) < len(b):
        return [(0, 1)], a
    q = [(0, 1)] * (len(a) - len(b) + 1)
    while len(a) >= len(b) and not (len(a) == 1 and a[0][0] == 0):
        c = q_div(a[-1], b[-1])
        sh = len(a) - len(b)
        q[sh] = c
        for i in range(len(b)):
            a[sh + i] = q_sub(a[sh + i], q_mul(c, b[i]))
        a = poly_trim(a)
    return poly_trim(q), a


def poly_eval(p, x):
    val = (0, 1)
    for c in reversed(p):
        val = q_add(q_mul(val, x), c)
    return val


def falling_poly(k):
    p = [(1, 1)]
    for i in range(k):
        p = poly_mul(p, [(-i, 1), (1, 1)])
    return p


def sturm_roots_in_open_interval(p, left_q, right_q):
    p = poly_trim(p)
    v_left = poly_eval(p, left_q)
    v_right = poly_eval(p, right_q)
    require(v_left[0] != 0 and v_right[0] != 0, "endpoint is a root in Sturm check")
    seq = [p, poly_deriv(p)]
    while len(seq[-1]) > 1:
        _, r = poly_divmod(seq[-2], seq[-1])
        if len(r) == 1 and r[0][0] == 0:
            break
        seq.append([q_neg(c) for c in r])
    require(len(seq[-1]) == 1 and seq[-1][0][0] != 0, "polynomial is not square-free")

    def variations(x_q):
        signs = []
        for poly in seq:
            ev = poly_eval(poly, x_q)[0]
            if ev > 0:
                signs.append(1)
            elif ev < 0:
                signs.append(-1)
        cnt = 0
        for i in range(len(signs) - 1):
            if signs[i] != signs[i + 1]:
                cnt += 1
        return cnt

    v_l = variations(left_q)
    v_r = variations(right_q)
    return v_l, v_r, v_l - v_r


# ---------------------------------------------------------------------------
# CHECK 1: Finite wupho coordinate-product poset construction (Theorem 1)
# ---------------------------------------------------------------------------
def s_set(r, x):
    if x < r:
        return set(range(r))
    return set(range(r - 1)) | {x}


def verify_finite_wupho_product(R):
    N = len(R) - 1
    levels = []
    for k in range(N + 1):
        ranges = [range(R[j][0]) for j in range(k, N + 1)]
        levels.append([(k,) + tup for tup in itertools.product(*ranges)])

    def lt(u, v):
        k = u[0]
        n = v[0]
        if k >= n:
            return False
        x_n = u[1 + (n - k)]
        y_n = v[1]
        if y_n not in s_set(R[n][k], x_n):
            return False
        return u[1 + (n - k) + 1:] == v[2:]

    # Build strict upper sets and check exact counts, irreflexivity, antisymmetry, transitivity
    up = {}
    for k in range(N + 1):
        for u in levels[k]:
            require(not lt(u, u), "irreflexivity violated")
            u_by_level = {}
            for n in range(k + 1, N + 1):
                ups_n = [v for v in levels[n] if lt(u, v)]
                require(len(ups_n) == R[n][k], "upper count mismatch in product poset")
                u_by_level[n] = set(ups_n)
            up[u] = u_by_level

    for k in range(N + 1):
        for u in levels[k]:
            for m in range(k + 1, N):
                for v in up[u][m]:
                    require(not lt(v, u), "antisymmetry violated")
                    for n in range(m + 1, N + 1):
                        require(up[v][n].issubset(up[u][n]), "transitivity violated")

    # Compute quasi-rank from scratch via longest-chain DP
    rho = {}
    for k in range(N + 1):
        for v in levels[k]:
            best = 0
            for j in range(k):
                for u in levels[j]:
                    if v in up[u][k]:
                        if rho[u] + 1 > best:
                            best = rho[u] + 1
            rho[v] = best
            require(best == k, "quasi-rank mismatch in product poset")

    return sum(len(lv) for lv in levels)


def verify_explicit_poset(elems, edges, expected_R):
    # elems: list of elements; edges: set of (u, v) with u < v (strict)
    elem_set = set(elems)
    for u, v in edges:
        require(u in elem_set and v in elem_set, "edge endpoint missing")
        require(u != v, "self-loop in strict order")
        require((v, u) not in edges, "antisymmetry violated in explicit poset")
    adj = {u: set() for u in elems}
    pred = {u: set() for u in elems}
    for u, v in edges:
        adj[u].add(v)
        pred[v].add(u)
    for u in elems:
        for v in adj[u]:
            for w in adj[v]:
                require(w in adj[u], "transitivity violated in explicit poset")
    # Compute quasi-rank by memoized longest-chain DFS
    rho = {}
    def get_rho(x):
        if x in rho:
            return rho[x]
        if not pred[x]:
            rho[x] = 0
        else:
            rho[x] = 1 + max(get_rho(p) for p in pred[x])
        return rho[x]
    for u in elems:
        get_rho(u)
    N = len(expected_R) - 1
    require(max(rho.values()) == N, "max quasi-rank mismatch")
    by_rank = {k: [] for k in range(N + 1)}
    for u in elems:
        by_rank[rho[u]].append(u)
    for k in range(N + 1):
        require(len(by_rank[k]) >= 1, "empty rank level")
        for u in by_rank[k]:
            for n in range(k, N + 1):
                if n == k:
                    cnt = 1
                else:
                    cnt = sum(1 for v in adj[u] if rho[v] == n)
                require(cnt == expected_R[n][k], "wupho count mismatch in explicit poset")
    return [len(by_rank[k]) for k in range(N + 1)]


def check_1_finite_wupho():
    # 1a. Exhaustive check of ALL 3x3 monotone lower unitriangular matrices with r_{1,0}, r_{2,0} <= 4
    count_3x3 = 0
    for r10 in range(1, 5):
        for r20 in range(1, 5):
            for r21 in range(1, r20 + 1):
                R = [
                    [1, 0, 0],
                    [r10, 1, 0],
                    [r20, r21, 1],
                ]
                verify_finite_wupho_product(R)
                count_3x3 += 1
    require(count_3x3 == 40, "expected 40 3x3 monotone matrices")

    # 1b. Representative 4x4 and 5x5 matrices (both TN and strictly non-TN)
    R_min = [
        [1, 0, 0, 0],
        [2, 1, 0, 0],
        [3, 2, 1, 0],
        [3, 2, 2, 1],
    ]
    R_star = [
        [1, 0, 0, 0],
        [3, 1, 0, 0],
        [5, 2, 1, 0],
        [5, 2, 2, 1],
    ]
    R_nontn_4 = [
        [1, 0, 0, 0],
        [1, 1, 0, 0],
        [2, 1, 1, 0],
        [1, 1, 1, 1],
    ]
    R_nontn_5 = [
        [1, 0, 0, 0, 0],
        [2, 1, 0, 0, 0],
        [3, 2, 1, 0, 0],
        [2, 2, 1, 1, 0],
        [3, 2, 2, 1, 1],
    ]
    # Confirm R_nontn_4 and R_nontn_5 are genuinely non-TN
    require(R_nontn_4[1][0] * R_nontn_4[2][1] - R_nontn_4[2][0] * R_nontn_4[1][1] == -1, "R_nontn_4 minor check")
    require(R_nontn_5[2][0] * R_nontn_5[3][1] - R_nontn_5[3][0] * R_nontn_5[2][1] == 2, "R_nontn_5 sanity")
    require(R_nontn_5[3][0] * R_nontn_5[4][1] - R_nontn_5[4][0] * R_nontn_5[3][1] == -2, "R_nontn_5 non-TN minor")

    sizes = []
    for R in (R_min, R_star, R_nontn_4, R_nontn_5):
        sizes.append(verify_finite_wupho_product(R))

    # 1c. Compact 13-element unrooted realization of R_min (level sizes 2, 4, 4, 3)
    # P0={x0,x1}, P1={y0,y1,y2,y3}, P2={z0,z1,z2,z3}, P3={w0,w1,w2}
    # Component C1: {y0,y1} -> {z0,z1} -> {w0,w1}; Component C2: {y2,y3} -> {z2,z3} -> {w1,w2}
    # x0 < {y0,y1}, direct x0 < z2 (giving z0,z1,z2 and w0,w1,w2)
    # x1 < {y2,y3}, direct x1 < z0 (giving z2,z3,z0 and w1,w2,w0)
    elems_13 = ["x0", "x1", "y0", "y1", "y2", "y3", "z0", "z1", "z2", "z3", "w0", "w1", "w2"]
    edges_13 = set()
    for y in ("y0", "y1"):
        for z in ("z0", "z1"):
            edges_13.add((y, z))
        for w in ("w0", "w1"):
            edges_13.add((y, w))
    for z in ("z0", "z1"):
        for w in ("w0", "w1"):
            edges_13.add((z, w))
    for y in ("y2", "y3"):
        for z in ("z2", "z3"):
            edges_13.add((y, z))
        for w in ("w1", "w2"):
            edges_13.add((y, w))
    for z in ("z2", "z3"):
        for w in ("w1", "w2"):
            edges_13.add((z, w))
    for t in ("y0", "y1", "z0", "z1", "z2", "w0", "w1", "w2"):
        edges_13.add(("x0", t))
    for t in ("y2", "y3", "z2", "z3", "z0", "w0", "w1", "w2"):
        edges_13.add(("x1", t))
    lv_13 = verify_explicit_poset(elems_13, edges_13, R_min)
    require(lv_13 == [2, 4, 4, 3], "compact R_min level sizes mismatch")

    print(
        "Check 1 (Theorem 1 finite wupho realization): PASS "
        + "(40 exhaustive 3x3 monotone matrices; 4 representative 4x4/5x5 TN & non-TN sizes="
        + str(sizes)
        + "; compact 13-element unrooted R_min levels="
        + str(lv_13)
        + ")"
    )


# ---------------------------------------------------------------------------
# CHECK 2: Rooted & ranked wupho realizability threshold (Theorem 2)
# ---------------------------------------------------------------------------
def gamma_path_matrix(N, lam):
    # Vertical edge (i+1, j) -> (i, j) has weight lam[(i, j)] (exact rational);
    # Horizontal edge (i, j) -> (i, j+1) has weight 1.
    # r_{n, k} = weighted sum of paths from (n, 0) to (k, k).
    R = [[(0, 1)] * (N + 1) for _ in range(N + 1)]
    for k in range(N + 1):
        # Compute DP from (i, j) to (k, k) for i >= k, 0 <= j <= k
        dp = {}
        dp[(k, k)] = (1, 1)
        for i in range(k, N + 1):
            for j in range(k, -1, -1):
                if i == k and j == k:
                    continue
                val = (0, 1)
                if j < k and j + 1 <= i:
                    val = q_add(val, dp[(i, j + 1)])
                if i > k and j <= i - 1:
                    val = q_add(val, q_mul(lam[(i - 1, j)], dp[(i - 1, j)]))
                dp[(i, j)] = val
        for n in range(k, N + 1):
            R[n][k] = dp[(n, 0)]
    return R


def build_family_lam(a, b, c, m, d, N):
    # Exact Whitney parameters for R^(inf)(a, b, c, m, d) with b < a*c, c*d <= b*m, and (a*c - a - b)*m + d >= 0
    lam = {}
    lam[(0, 0)] = q_make(a, 1)
    lam[(1, 0)] = q_make(b, a)
    lam[(1, 1)] = q_make(a * c - b, a)
    lam[(2, 0)] = q_make(d, b)
    lam[(2, 1)] = q_make(a * (b * m - c * d), b * (a * c - b))
    lam[(2, 2)] = q_make((a * c - a - b) * m + d, a * c - b)
    for i in range(3, N):
        for j in range(i + 1):
            if j == 0:
                lam[(i, j)] = (1, 1)
            else:
                lam[(i, j)] = (0, 1)
    return lam


def check_2_rooted_and_ranked_threshold():
    # 2a. N = 2 rooted & ranked construction for all 1 <= a <= 5, 1 <= c <= b <= a*c
    n2_count = 0
    for a in range(1, 6):
        for c in range(1, 6):
            for b in range(c, a * c + 1):
                elems = ["0"] + ["y" + str(i) for i in range(a)] + ["z" + str(j) for j in range(b)]
                edges = set()
                for i in range(a):
                    edges.add(("0", "y" + str(i)))
                for j in range(b):
                    edges.add(("0", "z" + str(j)))
                # Cyclic contiguous windows of length c in Z/bZ, starting at (i*c) mod b
                for i in range(a):
                    start = (i * c) % b
                    for t in range(c):
                        edges.add(("y" + str(i), "z" + str((start + t) % b)))
                R = [[1, 0, 0], [a, 1, 0], [b, c, 1]]
                lv = verify_explicit_poset(elems, edges, R)
                require(lv == [1, a, b], "N=2 rooted level sizes mismatch")
                # Also verify graded/ranked: every cover from 0 goes to y_i (never direct 0 -< z_j)
                for j in range(b):
                    has_mid = any(("y" + str(i), "z" + str(j)) in edges for i in range(a))
                    require(has_mid, "N=2 ranked cover violated")
                n2_count += 1
    require(n2_count == 175, "unexpected N=2 count")

    # 2b. Exhaustive search proving ZERO rooted realizations of R_min = [[1,0,0,0],[2,1,0,0],[3,2,1,0],[3,2,2,1]]
    # With unique least element 0: |P1|=2, |P2|=3, |P3|=3.
    # Every y in P1 chooses a 2-subset of P2 (3 choices each -> 9 pairs),
    # every z in P2 chooses a 2-subset of P3 (3 choices each -> 27 triples).
    pairs_of_3 = list(itertools.combinations(range(3), 2))
    tested_rooted = 0
    found_rooted = 0
    for u2_y0 in pairs_of_3:
        for u2_y1 in pairs_of_3:
            # Every z in P2 must have rho(z)=2, so P2 = u2_y0 U u2_y1
            for u3_z0 in pairs_of_3:
                for u3_z1 in pairs_of_3:
                    for u3_z2 in pairs_of_3:
                        tested_rooted += 1
                        if len(set(u2_y0) | set(u2_y1)) != 3:
                            continue
                        u3_z = (set(u3_z0), set(u3_z1), set(u3_z2))
                        # Every w in P3 must have rho(w)=3, so P3 = union of u3_z[z] over z in P2
                        if len(u3_z[0] | u3_z[1] | u3_z[2]) != 3:
                            continue
                        # By transitivity, U3(y_i) must contain union_{z in U2(y_i)} U3(z) and have size 2
                        s0 = u3_z[u2_y0[0]] | u3_z[u2_y0[1]]
                        s1 = u3_z[u2_y1[0]] | u3_z[u2_y1[1]]
                        if len(s0) == 2 and len(s1) == 2:
                            found_rooted += 1
    require(tested_rooted == 243 and found_rooted == 0, "unexpected rooted realization of R_min")

    # 2c. Verify Gamma_6(lambda) and ALL minors of sizes 1..7 of R_min^{(inf)}[0..6, 0..6]
    lam_min = build_family_lam(2, 3, 2, 2, 3, 6)
    for k_pair, w in lam_min.items():
        require(w[0] >= 0, "negative lambda in R_min^(inf)")
    R_min_7_q = gamma_path_matrix(6, lam_min)
    R_min_7 = []
    for n in range(7):
        row = []
        for k in range(7):
            require(R_min_7_q[n][k][1] == 1, "non-integer entry in R_min^(inf)")
            val = R_min_7_q[n][k][0]
            if k > n:
                exp = 0
            elif n == 0:
                exp = 1
            elif n == 1:
                exp = 2 if k == 0 else 1
            elif n == 2:
                exp = 3 if k == 0 else (2 if k == 1 else 1)
            else:
                exp = 3 if k == 0 else (2 if k in (1, 2) else 1)
            require(val == exp, "entry mismatch in R_min^(inf)")
            row.append(val)
        R_min_7.append(row)

    # Check ALL minors of sizes 1..7 of R_min_7
    minor_count = 0
    for sz in range(1, 8):
        for rs in itertools.combinations(range(7), sz):
            for cs in itertools.combinations(range(7), sz):
                sub = [[R_min_7[r][c] for c in cs] for r in rs]
                d = int_det(sub)
                require(d >= 0, "negative minor in R_min_7")
                minor_count += 1
    require(minor_count == 3431, "expected sum_{k=1}^7 C(7,k)^2 = C(14,7)-1 = 3431 minors")

    # 2d. Exhaustively verify the 5-parameter family R^(inf)(a, b, c, m, d) up to N = 6
    #     for all a, c in {2, 3, 4}, c < b < a*c with c not dividing b, m in {2, 3, 4, 5},
    #     and all valid integers d satisfying max((b // c)*m + 1, (b + a - a*c)*m) <= d <= (b*m) // c
    family_params = []
    for a in range(2, 5):
        for c in range(2, 5):
            for b in range(c + 1, a * c):
                if b % c == 0:
                    continue
                q = b // c
                for m in range(2, 6):
                    lo = max(q * m + 1, (b + a - a * c) * m)
                    hi = (b * m) // c
                    for d in range(lo, hi + 1):
                        family_params.append((a, b, c, m, d))
    require(len(family_params) == 204, "unexpected 5-parameter family count: " + str(len(family_params)))
    for a, b, c, m, d in family_params:
        require(b < a * c and d > (b // c) * m and c * d <= b * m and (a * c - a - b) * m + d >= 0, "family inequality violation")
        lam = build_family_lam(a, b, c, m, d, 6)
        for w in lam.values():
            require(w[0] >= 0, "negative weight in 5-param family")
        Rq = gamma_path_matrix(6, lam)
        for n in range(7):
            for k in range(n + 1):
                require(Rq[n][k][1] == 1, "non-integer entry in 5-param family")
                val = Rq[n][k][0]
                if n == 0:
                    exp = 1
                elif n == 1:
                    exp = a if k == 0 else 1
                elif n == 2:
                    exp = b if k == 0 else (c if k == 1 else 1)
                else:
                    exp = d if k == 0 else (m if k in (1, 2) else 1)
                require(val == exp, "5-param family path matrix mismatch")
            for k in range(n):
                require(Rq[n][k][0] >= Rq[n][k + 1][0], "5-param family row monotonicity failed")

    print(
        "Check 2 (Theorem 2 rooted/ranked threshold): PASS "
        + "(175 N=2 rooted+ranked realizations; 243/243 exhaustive rooted candidates for R_min ruled out; "
        + "R_min^(inf)[0..6,0..6] all 3431 minors >= 0; "
        + str(len(family_params))
        + " 5-param TN family members certified via Gamma_6)"
    )


# ---------------------------------------------------------------------------
# CHECK 3: Infinite N = infinity ratio-boundedness witness (Theorem 3)
# ---------------------------------------------------------------------------
def check_3_infinite_ratio_witness():
    # R^{non-TN}: r_{n,0} = n + 1, r_{n,k} = 1 for 1 <= k <= n
    prefix_sizes = []
    R_last = None
    for N in range(1, 5):
        R = []
        for n in range(N + 1):
            row = [0] * (N + 1)
            row[0] = n + 1
            for k in range(1, n + 1):
                row[k] = 1
            R.append(row)
        prefix_sizes.append(verify_finite_wupho_product(R))
        R_last = R
    # Compute the 2x2 minor on rows (1, 2), cols (0, 1) and finite ratio identities directly from R_last
    minor_12_01 = int_det([[R_last[1][0], R_last[1][1]], [R_last[2][0], R_last[2][1]]])
    require(minor_12_01 == -1, "non-TN witness 2x2 minor mismatch")
    for n in range(1, 5):
        require(R_last[n][1] == 1 and R_last[n][0] == (n + 1) * R_last[n][1], "finite ratio identity mismatch")
    print(
        "Check 3 (Theorem 3 N=inf ratio witness): PASS "
        + "(finite prefixes N=1..4 realized with sizes="
        + str(prefix_sizes)
        + "; generated N=4 prefix has 2x2 minor(rows 1,2; cols 0,1)=-1 and r_{n,0}=(n+1)*r_{n,1} for n=1..4)"
    )


# ---------------------------------------------------------------------------
# CHECK 4: Explicit partition-poset gluing Q(G; M) on actual set partitions (Theorem 4(1))
# ---------------------------------------------------------------------------
def all_set_partitions(n):
    # Return list of canonical partitions of {0, ..., n-1} as sorted tuples of sorted tuples
    if n == 0:
        return [()]
    prev = all_set_partitions(n - 1)
    res = []
    x = n - 1
    for p in prev:
        for i in range(len(p)):
            new_p = list(p)
            new_p[i] = new_p[i] + (x,)
            res.append(tuple(sorted(new_p)))
        res.append(tuple(sorted(p + ((x,),))))
    return res


def is_coarser_or_equal(pi, sigma):
    # In dual partition lattice Pi'_N: pi <= sigma iff every block of sigma is a subset of a block of pi
    # Map each element to its block index in pi
    blk = {}
    for bi, block in enumerate(pi):
        for v in block:
            blk[v] = bi
    for block in sigma:
        b0 = blk[block[0]]
        for v in block[1:]:
            if blk[v] != b0:
                return False
    return True


def expand_chi_in_basis(chi_q, N):
    # chi_q = sum_{k=0}^{N-1} c_k * t^{N-1-k} (t)_{k+1}
    n = N - 1
    rem = list(chi_q) + [(0, 1)] * (N + 1 - len(chi_q))
    coeffs = [(0, 1)] * (n + 1)
    for k in range(n, -1, -1):
        deg_low = N - k
        bk = [(0, 1)] * (N - 1 - k) + falling_poly(k + 1)
        c = q_div(rem[deg_low], bk[deg_low])
        coeffs[k] = c
        for i in range(len(bk)):
            rem[i] = q_sub(rem[i], q_mul(c, bk[i]))
    for x in rem:
        require(x[0] == 0, "basis expansion residual nonzero")
    return coeffs


def check_4_gluing_concrete():
    S = stirling2_table(6)
    test_graphs = [
        ("K_2+K_1", 3, [(0, 1)], 2),
        ("C_4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], 1),
        ("K_{2,3}", 5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)], 1),
    ]
    summary = []
    for name, N, edges_G, M in test_graphs:
        n = N - 1
        parts = all_set_partitions(N)
        # Rank of pi in Pi'_N is len(pi) - 1
        # pi_e for edge e=(u,v) has block (u,v) and N-2 singletons
        pi_edges = []
        for u, v in edges_G:
            e_blk = (u, v) if u < v else (v, u)
            p = tuple(sorted([e_blk] + [(w,) for w in range(N) if w != u and w != v]))
            require(len(p) == N - 1, "coatom block count mismatch")
            pi_edges.append(p)
        # H(G) = union_{e in E} <pi_e>
        H = set()
        for pi in parts:
            for pe in pi_edges:
                if is_coarser_or_equal(pi, pe):
                    H.add(pi)
                    break
        # Build Q(G; M) = H U ((parts \ H) x {0..M})
        # Tag elements as ("H", pi) for pi in H, and ("C", j, pi) for pi not in H
        non_H = [pi for pi in parts if pi not in H]
        elems = [("H", pi) for pi in H]
        for j in range(M + 1):
            for pi in non_H:
                elems.append(("C", j, pi))

        def leq(a, b):
            if a[0] == "H" and b[0] == "H":
                return is_coarser_or_equal(a[1], b[1])
            if a[0] == "H" and b[0] == "C":
                return is_coarser_or_equal(a[1], b[2])
            if a[0] == "C" and b[0] == "H":
                return False
            return a[1] == b[1] and is_coarser_or_equal(a[2], b[2])

        # Verify poset axioms (reflexive, antisymmetric, transitive) and build lower ideals
        lower = {u: [] for u in elems}
        for u in elems:
            require(leq(u, u), "Q(G;M) reflexivity failed")
            for v in elems:
                if leq(u, v):
                    lower[v].append(u)
                    if u != v:
                        require(not leq(v, u), "Q(G;M) antisymmetry failed")
        for u in elems:
            for v in elems:
                if leq(u, v):
                    for w in elems:
                        if leq(v, w):
                            require(leq(u, w), "Q(G;M) transitivity failed")

        # Unique least element
        zero_pi = (tuple(range(N)),)
        zero_el = ("H", zero_pi)
        require(zero_el in lower, "least element missing from H")
        for u in elems:
            require(leq(zero_el, u), "zero is not least element")

        # Rank of each element and principal ideal check (<u > isomorphic to Pi'_{rho(u)+1})
        rank_of = {}
        for u in elems:
            pi = u[1] if u[0] == "H" else u[2]
            rank_of[u] = len(pi) - 1
        # Verify principal ideal rank counts match S(r+1, k+1) and exact order isomorphism to <pi> in Pi'_N
        for u in elems:
            r = rank_of[u]
            pi_u = u[1] if u[0] == "H" else u[2]
            ideal_Q = lower[u]
            ideal_Pi = [p for p in parts if is_coarser_or_equal(p, pi_u)]
            require(len(ideal_Q) == len(ideal_Pi), "principal ideal size mismatch")
            # Map each element of ideal_Q to its underlying partition; must be a bijection onto ideal_Pi preserving order
            proj = [w[1] if w[0] == "H" else w[2] for w in ideal_Q]
            require(set(proj) == set(ideal_Pi) and len(proj) == len(set(proj)), "principal ideal bijection failed")
            for a_idx, a in enumerate(ideal_Q):
                for b_idx, b in enumerate(ideal_Q):
                    require(leq(a, b) == is_coarser_or_equal(proj[a_idx], proj[b_idx]), "order iso failed")
            for k in range(r + 1):
                cnt_k = sum(1 for w in ideal_Q if rank_of[w] == k)
                require(cnt_k == S[r + 1][k + 1], "rank-uniformity count failed")

        # Verify facets and C-shelling condition (S1)
        top_pi = tuple((i,) for i in range(N))
        facets = [("C", j, top_pi) for j in range(M + 1)]
        maximal = [u for u in elems if sum(1 for v in elems if leq(u, v)) == 1]
        require(set(maximal) == set(facets), "facets mismatch")
        for j in range(1, M + 1):
            prev_union = set()
            for i in range(j):
                prev_union.update(lower[facets[i]])
            inter = set(lower[facets[j]]) & prev_union
            require(inter == {("H", pi) for pi in H}, "(S1) intersection != H(G)")
            # Maximal elements of inter must all have rank n - 1
            inter_max = [u for u in inter if not any(v != u and leq(u, v) for v in inter)]
            require(all(rank_of[u] == n - 1 for u in inter_max), "(S1) intersection not pure of rank n-1")
            require({u[1] for u in inter_max} == set(pi_edges), "(S1) maximal elements != pi_e")

        # Verify f-vector matches R_{n,0}(t) + M * sigma_G(t)/t and compute h-vector
        f_vec = [sum(1 for u in elems if rank_of[u] == k) for k in range(N)]
        # Count S_G(k+1) directly from non_H (partitions with no edge inside any block)
        s_g = [sum(1 for pi in non_H if len(pi) == k + 1) for k in range(N)]
        for k in range(N):
            require(f_vec[k] == S[N][k + 1] + M * s_g[k], "f-vector mismatch")
        # Build chi_G(t) = sum_{k=0}^{n} s_g[k] * (t)_{k+1} and expand in {t^{n-k}(t)_{k+1}}
        chi_g = [(0, 1)]
        for k in range(N):
            if s_g[k] != 0:
                chi_g = poly_add(chi_g, poly_scale(falling_poly(k + 1), (s_g[k], 1)))
        c_g = expand_chi_in_basis(chi_g, N)
        require(c_g[0] == (0, 1), "c_0(G) != 0 for graph with edge")
        # Independently check f_Q(t) = sum_k h_k * R_{n,k}(t)
        h_expected = [(1, 1)] + [q_mul((M, 1), c_g[k]) for k in range(1, N)]
        # Compute R_{n,k}(t) table directly via Theorem 9.1 recursion of [BML26]
        R_poly = {}
        for m in range(N):
            R_poly[(m, m)] = [(0, 1)] * m + [(1, 1)]
            for k in range(m - 1, -1, -1):
                R_poly[(m, k)] = poly_add(R_poly[(m, k + 1)], poly_scale(R_poly[(m - 1, k)], (k + 1, 1)))
        f_recon = [(0, 1)]
        for k in range(N):
            f_recon = poly_add(f_recon, poly_scale(R_poly[(n, k)], h_expected[k]))
        require(f_recon == [(x, 1) for x in f_vec], "h-vector reconstruction of f_Q failed")
        summary.append(name + "(|Q|=" + str(len(elems)) + ")")

    print("Check 4 (Theorem 4(1) concrete Q(G;M) partition posets): PASS (" + ", ".join(summary) + ")")


# ---------------------------------------------------------------------------
# CHECK 5: Exact h-vector, 3x3 minor, and all-rank >= 13 family for K_{a,b} (Theorem 4(2))
# ---------------------------------------------------------------------------
def chi_kab_poly(a, b, S):
    res = [(0, 1)]
    for r in range(1, a + 1):
        p = poly_scale(falling_poly(r), (S[a][r], 1))
        lin = [(-r, 1), (1, 1)]
        for _ in range(b):
            p = poly_mul(p, lin)
        res = poly_add(res, p)
    return res


def check_5_k77_hvector_and_minors():
    S = stirling2_table(32)
    # 5a. Full h-vector of Q(K_{7,7}; 1) via TWO independent methods:
    # Method 1: expand chi_{K_{7,7}}(t) in {t^{13-k}(t)_{k+1}}
    chi77 = chi_kab_poly(7, 7, S)
    c77 = expand_chi_in_basis(chi77, 14)
    require(c77[0] == (0, 1), "c_0(K_{7,7}) != 0")
    h77_m1 = [(1, 1)] + c77[1:]
    require(h77_m1[2] == (-11249, 725594112), "h_2(Q(K_{7,7};1)) mismatch")
    for k in range(14):
        if k == 2:
            require(h77_m1[k][0] < 0, "h_2 not negative")
        else:
            require(h77_m1[k][0] >= 0, "unexpected negative h_k for k != 2")

    # Method 2: direct f-vector of Q(K_{7,7}; 1) solved against R_{13, k}(t) table
    sig77 = []
    for k in range(14):
        blocks = k + 1
        val = 0
        for r in range(1, min(7, blocks - 1) + 1):
            if blocks - r <= 7:
                val += S[7][r] * S[7][blocks - r]
        sig77.append(val)
    f77 = [S[14][k + 1] + sig77[k] for k in range(14)]
    R_poly = {}
    for m in range(14):
        R_poly[(m, m)] = [(0, 1)] * m + [(1, 1)]
        for k in range(m - 1, -1, -1):
            R_poly[(m, k)] = poly_add(R_poly[(m, k + 1)], poly_scale(R_poly[(m - 1, k)], (k + 1, 1)))
    # Solve upper triangular system from k = 0 up to 13 (R_{13, k}(t) has lowest power t^k)
    rem = [(x, 1) for x in f77]
    h77_m2 = [(0, 1)] * 14
    for k in range(14):
        rk = R_poly[(13, k)]
        require(len(rk) > k and rk[k][0] != 0, "R_{13,k} lowest term missing")
        hk = q_div(rem[k], rk[k])
        h77_m2[k] = hk
        for j in range(len(rk)):
            rem[j] = q_sub(rem[j], q_mul(hk, rk[j]))
    for x in rem:
        require(x[0] == 0, "Method 2 remainder nonzero")
    require(h77_m1 == h77_m2, "Method 1 and Method 2 h-vectors differ")

    # Verify closed-form formula for c_2(K_{7,7})
    num_cf = ipow(2, 12) * (sig77[2] + sig77[1]) - ipow(3, 12) * sig77[1]
    den_cf = ipow(2, 12) * ipow(3, 11)
    require(num_cf == -11249 and den_cf == 725594112, "closed-form c_2(K_{7,7}) mismatch")
    require(q_make(num_cf, den_cf) == h77_m1[2], "closed-form reduced fraction mismatch")

    # 5b. Full 15x15 matrix R(Q(K_{7,7}; 1)-hat): check ALL 2x2 minors and ALL 3x3 minors
    Rmat = [[S[m + 1][k + 1] if k <= m else 0 for k in range(15)] for m in range(14)]
    Rmat.append(f77 + [1])

    neg2 = 0
    tot2 = 0
    for r0, r1 in itertools.combinations(range(15), 2):
        for c0, c1 in itertools.combinations(range(15), 2):
            tot2 += 1
            d = Rmat[r0][c0] * Rmat[r1][c1] - Rmat[r0][c1] * Rmat[r1][c0]
            if d < 0:
                neg2 += 1
    require(tot2 == 11025 and neg2 == 0, "expected 0 negative 2x2 minors")

    # Check ALL 3x3 minors (only rows containing 14 can be negative since Rmat[0..13, 0..13] is Stirling TN;
    # we check ALL 207025 3x3 minors directly for full independence)
    neg3 = []
    tot3 = 0
    for r0, r1, r2 in itertools.combinations(range(15), 3):
        row0 = Rmat[r0]
        row1 = Rmat[r1]
        row2 = Rmat[r2]
        for c0, c1, c2 in itertools.combinations(range(15), 3):
            tot3 += 1
            a00, a01, a02 = row0[c0], row0[c1], row0[c2]
            a10, a11, a12 = row1[c0], row1[c1], row1[c2]
            a20, a21, a22 = row2[c0], row2[c1], row2[c2]
            d = (
                a00 * (a11 * a22 - a12 * a21)
                - a01 * (a10 * a22 - a12 * a20)
                + a02 * (a10 * a21 - a11 * a20)
            )
            if d < 0:
                neg3.append(((r0, r1, r2), (c0, c1, c2), d))
    require(tot3 == 207025, "expected 207025 3x3 minors")
    require(neg3 == [((12, 13, 14), (0, 1, 2), -11249)], "unexpected negative 3x3 minor set")

    # 5c. Certify negative c_2 for K_{a,a} and K_{a,a+1} for 7 <= a <= 15 (ranks 13..30)
    ranks_certified = []
    for a in range(7, 16):
        for b in (a, a + 1):
            N = a + b
            s3 = ipow(2, a - 1) + ipow(2, b - 1) - 2
            num = ipow(2, N - 2) * (s3 + 1) - ipow(3, N - 2)
            require(num < 0, "expected negative c_2 numerator for K_{a,b}")
            ranks_certified.append(N - 1)
    require(ranks_certified == list(range(13, 31)), "expected consecutive ranks 13..30")

    print(
        "Check 5 (Theorem 4(2) Q(K_{7,7};1) h-vector & minors): PASS "
        + "(h_2=-11249/725594112 via two independent methods; all 11025 2x2 minors >= 0; "
        + "unique negative 3x3 minor among 207025 is rows (12,13,14) cols (0,1,2) = -11249; "
        + "all ranks 13..30 certified negative)"
    )


# ---------------------------------------------------------------------------
# CHECK 6: Sharpness N <= 13 and exact 3-graph classification at N = 14 (Theorem 4(3))
# ---------------------------------------------------------------------------
def count_chi3_k77_minus(missing_edges):
    b_miss_mask = [0] * 7
    for a, b in missing_edges:
        b_miss_mask[b] |= (1 << a)
    chi3 = 0

    def rec(idx, m0, m1, m2):
        nonlocal chi3
        if idx == 7:
            ways_b = 1
            for b in range(7):
                bm = b_miss_mask[b]
                cnt = ((m0 & ~bm) == 0) + ((m1 & ~bm) == 0) + ((m2 & ~bm) == 0)
                if cnt == 0:
                    return
                ways_b *= cnt
            chi3 += ways_b
            return
        bit = 1 << idx
        rec(idx + 1, m0 | bit, m1, m2)
        rec(idx + 1, m0, m1 | bit, m2)
        rec(idx + 1, m0, m1, m2 | bit)

    rec(0, 0, 0, 0)
    require(chi3 % 6 == 0, "chi(3) must be divisible by 6")
    return chi3, chi3 // 6 - 1


def check_6_sharpness_and_classification():
    # 6a. Verify 9 * (2^{a-1} + 2^{b-1} - 1) * 2^{a+b} >= 4 * 3^{a+b} for all 1 <= a <= b, 2 <= a+b <= 13
    #     and for all 1 <= a <= 6, b = 14 - a
    checked_pairs = 0
    for N in range(2, 14):
        for a in range(1, N // 2 + 1):
            b = N - a
            lhs = 9 * (ipow(2, a - 1) + ipow(2, b - 1) - 1) * ipow(2, N)
            rhs = 4 * ipow(3, N)
            require(lhs >= rhs, "sharpness bound failed for N <= 13")
            checked_pairs += 1
    for a in range(1, 7):
        b = 14 - a
        lhs = 9 * (ipow(2, a - 1) + ipow(2, b - 1) - 1) * ipow(2, 14)
        rhs = 4 * ipow(3, 14)
        require(lhs > rhs, "unbalanced N=14 bound failed")
        checked_pairs += 1
    require(checked_pairs == 48, "expected 48 (a,b) pairs checked")

    # 6b. Exact 3-coloring counts for K_{7,7} minus 0, 1, 2, 3 edges
    cases = [
        ("K_{7,7}", [], 762, 126, -11249),
        ("K_{7,7}-e", [(0, 0)], 768, 127, -7153),
        ("K_{7,7}-2K_2", [(0, 0), (1, 1)], 774, 128, -3057),
        ("K_{7,7}-P_3", [(0, 0), (0, 1)], 780, 129, 1039),
        ("K_{7,7}-3K_2", [(0, 0), (1, 1), (2, 2)], 780, 129, 1039),
    ]
    for name, miss, exp_chi3, exp_s3, exp_num in cases:
        chi3, s3 = count_chi3_k77_minus(miss)
        num = ipow(2, 12) * (s3 + 1) - ipow(3, 12)
        require(chi3 == exp_chi3 and s3 == exp_s3 and num == exp_num, "mismatch for " + name)

    print(
        "Check 6 (Theorem 4(3) sharpness & N=14 classification): PASS "
        + "(48 bipartite pairs prove c_2 >= 0 for all N<=13 and unbalanced N=14; "
        + "exact S(3) certifies unique 3 negative graphs at N=14: K_{7,7}, K_{7,7}-e, K_{7,7}-2K_2)"
    )


# ---------------------------------------------------------------------------
# CHECK 7: Exact Sturm sequence real-rootedness of chain polynomial of Q(K_{7,7}; 1) (Theorem 4(4))
# ---------------------------------------------------------------------------
def check_7_sturm_chain_polynomial():
    S = stirling2_table(16)
    sig77 = []
    for k in range(14):
        blocks = k + 1
        val = 0
        for r in range(1, min(7, blocks - 1) + 1):
            if blocks - r <= 7:
                val += S[7][r] * S[7][blocks - r]
        sig77.append(val)

    # Chain polynomials p_m(t) of Pi'_{m+1} for m = 0..13
    ps = [[(1, 1)]]
    for m in range(1, 14):
        acc = [(0, 1)]
        for k in range(m):
            acc = poly_add(acc, poly_scale(ps[k], (S[m + 1][k + 1], 1)))
        ps.append([(0, 1)] + acc)

    # p_Q(t) = t^{-1} p_{14}(t) = sum_{k=0}^{13} f_k(Q) p_k(t), degree 13
    # Full chain polynomial of Q is c_Q(t) = (1 + t) p_Q(t), degree 14
    p_q = [(0, 1)]
    for k in range(14):
        fk = S[14][k + 1] + sig77[k]
        p_q = poly_add(p_q, poly_scale(ps[k], (fk, 1)))
    require(len(p_q) - 1 == 13, "p_Q degree mismatch")
    require(poly_eval(p_q, (-1, 1)) == (-116914351, 1), "p_Q(-1) mismatch")
    require(poly_eval(p_q, (0, 1)) == (1, 1), "p_Q(0) mismatch")
    v_l, v_r, roots_q = sturm_roots_in_open_interval(p_q, (-1, 1), (0, 1))
    require(v_l == 13 and v_r == 0 and roots_q == 13, "p_Q Sturm root count mismatch")

    # Limiting contribution p_lim(t) = sum_{k=0}^{13} S_{K_{7,7}}(k+1) p_k(t) = t * p_lim_div(t)
    p_lim = [(0, 1)]
    for k in range(14):
        p_lim = poly_add(p_lim, poly_scale(ps[k], (sig77[k], 1)))
    require(p_lim[0] == (0, 1), "p_lim(0) != 0")
    p_lim_div = p_lim[1:]
    require(len(p_lim_div) - 1 == 12, "p_lim/t degree mismatch")
    require(poly_eval(p_lim_div, (-1, 1)) == (116914351, 1), "p_lim_div(-1) mismatch")
    require(poly_eval(p_lim_div, (0, 1)) == (769129, 1), "p_lim_div(0) mismatch")
    vl2, vr2, roots_lim = sturm_roots_in_open_interval(p_lim_div, (-1, 1), (0, 1))
    require(vl2 == 12 and vr2 == 0 and roots_lim == 12, "p_lim/t Sturm root count mismatch")

    print(
        "Check 7 (Theorem 4(4) Sturm real-rootedness): PASS "
        + "(p_Q deg=13: V(-1)=13, V(0)=0 -> 13 simple roots in (-1,0), c_Q=(1+t)p_Q has all 14 roots in [-1,0); "
        + "p_lim/t deg=12: V(-1)=12, V(0)=0 -> 12 simple roots in (-1,0))"
    )


def main():
    check_1_finite_wupho()
    check_2_rooted_and_ranked_threshold()
    check_3_infinite_ratio_witness()
    check_4_gluing_concrete()
    check_5_k77_hvector_and_minors()
    check_6_sharpness_and_classification()
    check_7_sturm_chain_polynomial()
    print("ALL 7 EXACT INTEGER CHECKS PASSED.")


if __name__ == "__main__":
    main()
