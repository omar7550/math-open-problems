"""Exact integer verification suite for wupho poset realizability.

Zero external imports, zero floating-point arithmetic, zero floating-point
division (/) operators, and zero assert statements (all checks raise
RuntimeError on failure).
"""


def check(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION FAILURE: " + msg)


def combinations(seq, k):
    n = len(seq)
    if k == 0:
        return [()]
    if k > n:
        return []
    out = []
    idx = list(range(k))
    while True:
        out.append(tuple(seq[i] for i in idx))
        pos = k - 1
        while pos >= 0 and idx[pos] == pos + n - k:
            pos -= 1
        if pos < 0:
            break
        idx[pos] += 1
        for j in range(pos + 1, k):
            idx[j] = idx[j - 1] + 1
    return out


def cartesian_product(lists):
    result = [()]
    for lst in lists:
        nxt = []
        for prefix in result:
            for item in lst:
                nxt.append(prefix + (item,))
        result = nxt
    return result


def det_int(mat):
    """Exact integer determinant by fraction-free Bareiss elimination."""
    n = len(mat)
    if n == 0:
        return 1
    if n == 1:
        return mat[0][0]
    a = [list(row) for row in mat]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        pivot_row = k
        while pivot_row < n and a[pivot_row][k] == 0:
            pivot_row += 1
        if pivot_row == n:
            return 0
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * pivot - a[i][k] * a[k][j]
                check(num % prev_pivot == 0, "Bareiss exact division failed")
                a[i][j] = num // prev_pivot
            a[i][k] = 0
        prev_pivot = pivot
    return sign * a[n - 1][n - 1]


def verify_poset_and_wupho(R, elems, lt, require_least=False, require_graded=False):
    """Verify poset axioms, compute quasi-rank from scratch, and check R_bar(P) == R."""
    N = len(R) - 1
    elem_set = set(elems)
    check(len(elem_set) == len(elems), "Duplicate elements in poset")

    # 1. Irreflexivity, antisymmetry, transitivity
    for u in elems:
        check(u not in lt[u], "Poset is not irreflexive")
        for v in lt[u]:
            check(v in elem_set, "Relation points outside ground set")
            check(u not in lt[v], "Poset is not antisymmetric")
            for w in lt[v]:
                check(w in lt[u], "Poset is not transitive")

    # 2. Compute quasi-rank rho(x) = max chain length ending at x directly from scratch
    preds = {u: [] for u in elems}
    for u in elems:
        for v in lt[u]:
            preds[v].append(u)

    rho = {}
    remaining = set(elems)
    while remaining:
        progressed = False
        for u in list(remaining):
            if all(p in rho for p in preds[u]):
                if not preds[u]:
                    rho[u] = 0
                else:
                    rho[u] = 1 + max(rho[p] for p in preds[u])
                remaining.remove(u)
                progressed = True
        check(progressed, "Cycle detected while computing quasi-rank")

    check(max(rho.values()) == N, "Quasi-rank mismatch with matrix size")

    # 3. Check every level 0..N is nonempty and check wupho matrix entries
    levels = [[] for _ in range(N + 1)]
    for u in elems:
        levels[rho[u]].append(u)
    for k in range(N + 1):
        check(len(levels[k]) > 0, "Empty quasi-rank level")

    if require_least:
        check(len(levels[0]) == 1, "Expected unique least element")
        z0 = levels[0][0]
        for u in elems:
            if u != z0:
                check(u in lt[z0], "Unique minimal element is not a least element")

    if require_graded:
        for u in elems:
            for v in lt[u]:
                # Check if v covers u (no w with u < w < v)
                is_cover = True
                for w in lt[u]:
                    if v in lt[w]:
                        is_cover = False
                        break
                if is_cover:
                    check(rho[v] == rho[u] + 1, "Poset is not graded at a covering relation")

    for k in range(N + 1):
        for u in levels[k]:
            for n in range(N + 1):
                if n < k:
                    check(R[n][k] == 0, "Matrix is not lower triangular")
                elif n == k:
                    check(R[n][k] == 1, "Matrix is not unitriangular")
                else:
                    cnt = 0
                    for v in lt[u]:
                        if rho[v] == n:
                            cnt += 1
                    check(cnt == R[n][k], "Wupho count mismatch")

    return [len(lvl) for lvl in levels]


def build_wupho_theorem_1_2(R):
    """Streamlined Theorem 1.2 inductive construction for any finite lower unitriangular
    row-monotone nonnegative integer matrix R of size (N+1) x (N+1)."""
    N = len(R) - 1
    if N == 0:
        return [(0,)], {(0,): set()}

    R_sub = [row[1:] for row in R[1:]]
    Q_elems, Q_lt = build_wupho_theorem_1_2(R_sub)

    # Compute quasi-ranks in Q and shift by +1 so levels are 1..N
    preds = {u: [] for u in Q_elems}
    for u in Q_elems:
        for v in Q_lt[u]:
            preds[v].append(u)
    rho_Q = {}
    rem = set(Q_elems)
    while rem:
        for u in list(rem):
            if all(p in rho_Q for p in preds[u]):
                rho_Q[u] = 0 if not preds[u] else 1 + max(rho_Q[p] for p in preds[u])
                rem.remove(u)

    Q_by_lvl = {k: [u for u in Q_elems if rho_Q[u] == k - 1] for k in range(1, N + 1)}

    # For each q1 in Q_1, pick a chain q1 < q2 < ... < qN with qk in Q_k
    chains = {}
    for q1 in Q_by_lvl[1]:
        ch = [q1]
        cur = q1
        for k in range(2, N + 1):
            nxt = None
            for cand in Q_by_lvl[k]:
                if cand in Q_lt[cur]:
                    nxt = cand
                    break
            check(nxt is not None, "Failed to extend chain in Q")
            ch.append(nxt)
            cur = nxt
        chains[q1] = tuple(ch)

    # Cloning multiplicities: d_1 = R[1][0], d_m = (R[m][0] - R[m][1]) + 1 for m >= 2
    d = {1: R[1][0]}
    check(d[1] >= 1, "Matrix violates row monotonicity at (1,0)")
    for m in range(2, N + 1):
        d[m] = (R[m][0] - R[m][1]) + 1
        check(d[m] >= 1, "Matrix violates row monotonicity")

    Qhat_by_lvl = {}
    for k in range(1, N + 1):
        ranges = [list(range(d[j])) for j in range(k, N + 1)]
        tuples_k = cartesian_product(ranges)
        Qhat_by_lvl[k] = [(k, q, cs) for q in Q_by_lvl[k] for cs in tuples_k]

    # Streamlined P_0 indexed by (0, q1, (c_2, ..., c_N))
    tail_ranges = [list(range(d[j])) for j in range(2, N + 1)]
    tail_tuples = cartesian_product(tail_ranges)
    P0 = [(0, q1, cs) for q1 in Q_by_lvl[1] for cs in tail_tuples]

    P_elems = list(P0)
    for k in range(1, N + 1):
        P_elems.extend(Qhat_by_lvl[k])
    P_lt = {u: set() for u in P_elems}

    # Relations within Q_hat
    for k in range(1, N):
        for u in Qhat_by_lvl[k]:
            _, qk, csk = u
            for n in range(k + 1, N + 1):
                suf = csk[n - k:]
                for v in Qhat_by_lvl[n]:
                    _, qn, csn = v
                    if qn in Q_lt[qk] and csn == suf:
                        P_lt[u].add(v)

    # Relations from P_0 to Q_hat
    for p in P0:
        _, q1, tail = p  # tail = (c_2, ..., c_N)
        ch = chains[q1]
        # Level 1: all (1, q1, (c1', c_2, ..., c_N))
        for c1p in range(d[1]):
            P_lt[p].add((1, q1, (c1p,) + tail))
        # Levels k >= 2
        for k in range(2, N + 1):
            suf_k = tail[k - 2:]  # (c_k, ..., c_N)
            for u in Q_by_lvl[k]:
                if u in Q_lt[q1]:
                    P_lt[p].add((k, u, suf_k))
            qk = ch[k - 1]
            ck = suf_k[0]
            rest = suf_k[1:]
            for t in range(1, d[k]):
                ckp = (ck + t) % d[k]
                P_lt[p].add((k, qk, (ckp,) + rest))

    return P_elems, P_lt


def build_n2_graded_least(a, b, c):
    """Explicit Proposition 4.1 graded wupho poset with least element 0_hat for N=2."""
    check(a >= 1 and b >= 1 and b <= c <= a * b, "Invalid N=2 parameters")
    z0 = (0, 0)
    lvl1 = [(1, i) for i in range(a)]
    lvl2 = [(2, j) for j in range(c)]
    elems = [z0] + lvl1 + lvl2
    lt = {u: set() for u in elems}
    for x in lvl1:
        lt[z0].add(x)
    for y in lvl2:
        lt[z0].add(y)
    # Assign to x_i the cyclic window of b consecutive elements of Z_c starting at (i*b) mod c
    for i in range(a):
        start = (i * b) % c
        for t in range(b):
            j = (start + t) % c
            lt[(1, i)].add((2, j))
    return elems, lt


def matrix_Ab(b):
    return [
        [1, 0, 0, 0],
        [2, 1, 0, 0],
        [2 * b - 1, b, 1, 0],
        [2 * b * b - b + 1, b * b + 1, b * b, 1],
    ]


def build_minimal_Ab_poset(b):
    """Explicit 2-minimal-element wupho poset of size 2b^2 + 4b + 8 realizing A(b)."""
    check(b >= 2, "Requires b >= 2")
    M2 = 2 * b - 1
    M3 = b * b + 2
    delta = b * b - b - 1  # (2b^2 - b + 1) - (b^2 + 2)
    check(1 <= delta <= M3, "Delta out of range")

    elems = []
    for copy in (0, 1):
        elems.append((0, copy, 0))
        for i in range(2):
            elems.append((1, copy, i))
        for j in range(M2):
            elems.append((2, copy, j))
        for w in range(M3):
            elems.append((3, copy, w))

    lt = {u: set() for u in elems}
    for copy in (0, 1):
        z = (0, copy, 0)
        x0 = (1, copy, 0)
        x1 = (1, copy, 1)
        lt[z].add(x0)
        lt[z].add(x1)
        # Level 1 -> Level 2: x0 < y_0..y_{b-1}, x1 < y_{b-1}..y_{2b-2}
        for j in range(b):
            lt[x0].add((2, copy, j))
        for j in range(b - 1, M2):
            lt[x1].add((2, copy, j))
        # Level 2 -> Level 3:
        #   y_0..y_{b-2} < w_0..w_{b^2-1}
        #   y_{b-1}      < w_1..w_{b^2}
        #   y_b..y_{2b-2}< w_2..w_{b^2+1}
        for j in range(b - 1):
            for w in range(b * b):
                lt[(2, copy, j)].add((3, copy, w))
        for w in range(1, b * b + 1):
            lt[(2, copy, b - 1)].add((3, copy, w))
        for j in range(b, M2):
            for w in range(2, b * b + 2):
                lt[(2, copy, j)].add((3, copy, w))
        # Transitive closure within copy:
        for j in range(M2):
            lt[z].add((2, copy, j))
        for w in range(b * b + 1):
            lt[x0].add((3, copy, w))
        for w in range(1, b * b + 2):
            lt[x1].add((3, copy, w))
        for w in range(M3):
            lt[z].add((3, copy, w))
        # Direct bypass edges from z in copy to delta rank-3 elements in 1 - copy
        other = 1 - copy
        for w in range(delta):
            lt[z].add((3, other, w))

    return elems, lt


def mat_mul(X, Y):
    n = len(X)
    return [
        [sum(X[i][k] * Y[k][j] for k in range(n)) for j in range(n)]
        for i in range(n)
    ]


def build_R_prefix(A, m):
    sz = 3 * m + 1
    R = [[1 if i == j else 0 for j in range(sz)] for i in range(sz)]
    for blk in range(m):
        M = [[1 if i == j else 0 for j in range(sz)] for i in range(sz)]
        off = 3 * blk
        for i in range(4):
            for j in range(4):
                M[off + i][off + j] = A[i][j]
        R = mat_mul(M, R)
    return R


def check_all_minors_tn(M):
    n = len(M)
    total = 0
    for k in range(1, n + 1):
        row_combs = combinations(list(range(n)), k)
        col_combs = combinations(list(range(n)), k)
        for rows in row_combs:
            for cols in col_combs:
                sub = [[M[r][c] for c in cols] for r in rows]
                d = det_int(sub)
                check(d >= 0, "Negative minor found in TN check")
                total += 1
    return total


def has_negative_minor(M):
    n = len(M)
    for k in range(1, n + 1):
        row_combs = combinations(list(range(n)), k)
        col_combs = combinations(list(range(n)), k)
        for rows in row_combs:
            for cols in col_combs:
                sub = [[M[r][c] for c in cols] for r in rows]
                if det_int(sub) < 0:
                    return True
    return False


def suite_1_theorem_1_2():
    cases = [
        ("N=0 trivial", [[1]], True),
        ("N=1 TN", [[1, 0], [3, 1]], True),
        ("N=2 non-TN", [[1, 0, 0], [1, 1, 0], [3, 1, 1]], False),
        ("N=2 TN", [[1, 0, 0], [2, 1, 0], [3, 2, 1]], True),
        ("N=3 TN A(2)", matrix_Ab(2), True),
        ("N=3 non-TN", [[1, 0, 0, 0], [1, 1, 0, 0], [2, 1, 1, 0], [4, 3, 2, 1]], False),
        ("N=3 flat-row TN", [[1, 0, 0, 0], [2, 1, 0, 0], [2, 2, 1, 0], [2, 2, 2, 1]], True),
        (
            "N=4 nontrivial TN",
            [
                [1, 0, 0, 0, 0],
                [2, 1, 0, 0, 0],
                [3, 2, 1, 0, 0],
                [7, 5, 4, 1, 0],
                [14, 10, 8, 2, 1],
            ],
            True,
        ),
    ]
    for name, R, expect_tn in cases:
        if expect_tn:
            check_all_minors_tn(R)
        else:
            check(has_negative_minor(R), "Expected negative minor in non-TN test case")
        elems, lt = build_wupho_theorem_1_2(R)
        lvls = verify_poset_and_wupho(R, elems, lt)
        print("  [Suite 1] PASS %-20s |P|=%-6d levels=%s" % (name, len(elems), lvls))


def suite_2_n2_graded_least():
    count = 0
    for a in range(1, 6):
        for b in range(1, 6):
            for c in range(b, a * b + 1):
                R = [[1, 0, 0], [a, 1, 0], [c, b, 1]]
                elems, lt = build_n2_graded_least(a, b, c)
                lvls = verify_poset_and_wupho(
                    R, elems, lt, require_least=True, require_graded=True
                )
                check(lvls == [1, a, c], "Unexpected level sizes in N=2 construction")
                count += 1
    print("  [Suite 2] PASS all %d graded least-element N=2 realizations (1<=a,b<=5)" % count)


def suite_3_theorem_1_4_and_sharpness():
    for b in range(2, 9):
        Ab = matrix_Ab(b)
        minors = check_all_minors_tn(Ab)
        check(minors == 69, "Expected 69 minors for 4x4 matrix")
        # Check strict row monotonicity below diagonal
        for n in range(1, 4):
            for k in range(n):
                check(Ab[n][k] > Ab[n][k + 1], "Expected strict row decrease")
        # Check algebraic obstruction: f > min(a, floor(c/b))*d + a*(e - d)
        a, c, d, e, f = Ab[1][0], Ab[2][0], Ab[3][2], Ab[3][1], Ab[3][0]
        F_bound = min(a, c // b) * d + a * (e - d)
        check(F_bound == b * b + 2, "F(b) formula mismatch")
        check(f == 2 * b * b - b + 1, "f(b) formula mismatch")
        check(f - F_bound == b * b - b - 1, "Gap formula mismatch")
        check(f > F_bound, "Obstruction failed")
        # Check exact 3x3 nontrivial minor equals b^2 - b - 1
        sub3 = [[Ab[r][col] for col in (0, 1, 2)] for r in (1, 2, 3)]
        check(det_int(sub3) == b * b - b - 1, "3x3 minor formula mismatch")

    # Verify sharp 2-minimal-element realizations for b = 2, 3, 4, 5
    for b in (2, 3, 4, 5):
        Ab = matrix_Ab(b)
        elems, lt = build_minimal_Ab_poset(b)
        lvls = verify_poset_and_wupho(Ab, elems, lt, require_least=False, require_graded=False)
        expected_lvls = [2, 4, 4 * b - 2, 2 * b * b + 4]
        check(lvls == expected_lvls, "Sharp witness level sizes mismatch")
        check(len(elems) == 2 * b * b + 4 * b + 8, "Sharp witness total size mismatch")
        # Verify the poset is genuinely non-graded (direct cover from rank 0 to rank 3)
        z0 = (0, 0, 0)
        w_bypass = (3, 1, 0)
        check(w_bypass in lt[z0], "Bypass edge missing")
        for mid in lt[z0]:
            check(w_bypass not in lt[mid], "Bypass edge is not a covering relation")
    print("  [Suite 3] PASS A(b) TN (b=2..8) and sharp 2-minimal-element witnesses (b=2..5)")


def suite_4_theorem_1_5_infinite_obstruction():
    for b in (2, 3):
        Ab = matrix_Ab(b)
        R2 = build_R_prefix(Ab, 2)
        minors = check_all_minors_tn(R2)
        check(minors == 3431, "Expected 3431 minors for 7x7 matrix")

        for m in (1, 2, 3, 4):
            Rm = build_R_prefix(Ab, m)
            sz = 3 * m + 1
            # Verify closed-form formula and strict row monotonicity
            for n in range(sz):
                for k in range(n + 1):
                    if n == k:
                        expected = 1
                    else:
                        q1, r1 = n // 3, n % 3
                        q2, r2 = k // 3, k % 3
                        if q1 == q2:
                            expected = Ab[r1][r2]
                        else:
                            expected = Ab[r1][0] * (Ab[3][0] ** (q1 - q2 - 1)) * Ab[3][r2]
                    check(Rm[n][k] == expected, "Closed-form entry mismatch in R^(m)")
                for k in range(n):
                    check(Rm[n][k] > Rm[n][k + 1], "Strict row monotonicity failed in R^(m)")
            check(Rm[3 * m][0] == Ab[3][0] ** m, "Bottom-left entry mismatch")

        # Verify exponential growth of minimal-element lower bound ceil((G(b)/F(b))^m)
        G_b = 2 * b * b - b + 1
        F_b = b * b + 2
        for m in range(1, 13):
            num = G_b ** m
            den = F_b ** m
            lb = (num + den - 1) // den
            check((lb - 1) * den < num <= lb * den, "Exact ceiling check failed")
        # For b=2, verify (7/6)^m exceeds 10 at m=15, 100 at m=30, 1000 at m=45
        if b == 2:
            check(7 ** 15 > 10 * (6 ** 15) and 7 ** 14 < 10 * (6 ** 14), "Threshold 10 mismatch")
            check(7 ** 30 > 100 * (6 ** 30) and 7 ** 29 < 100 * (6 ** 29), "Threshold 100 mismatch")
            check(7 ** 45 > 1000 * (6 ** 45) and 7 ** 44 < 1000 * (6 ** 44), "Threshold 1000 mismatch")
    print("  [Suite 4] PASS R_inf(b) TN (7x7: 3431 minors), closed form, monotonicity, exponential |P_0|")


def suite_5_exhaustive_n3_obstruction():
    """Exhaustively check every bipartite configuration between X={0,1} and Y={0,1,2}
    with |Y(x)|=2 to confirm intersection graph is always connected (kappa=1)."""
    subsets_2 = combinations([0, 1, 2], 2)
    checked = 0
    for s0 in subsets_2:
        for s1 in subsets_2:
            inter = set(s0) & set(s1)
            check(len(inter) >= 1, "Found disjoint 2-subsets in a 3-set")
            checked += 1
    check(checked == 9, "Expected 9 pairs of 2-subsets")
    print("  [Suite 5] PASS exhaustive N=3 intersection check (%d pairs, all overlap)" % checked)


def main():
    print("Running exact-integer verification suite for wupho poset realizability...")
    suite_1_theorem_1_2()
    suite_2_n2_graded_least()
    suite_3_theorem_1_4_and_sharpness()
    suite_4_theorem_1_5_infinite_obstruction()
    suite_5_exhaustive_n3_obstruction()
    print("ALL 5 VERIFICATION SUITES PASSED.")


if __name__ == "__main__":
    main()
