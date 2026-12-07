"""Zero-float, exact verifier for multicolor girth-5 and linear Berge-C4 3-uniform Ramsey numbers.

Verifies:
1. Trace-form projective 3-space L subset P(Sym_3(F_q)) for odd prime powers q in {3, 5, 7, 9}
   (including non-prime characteristic-3 field F_9):
   - Non-singularity of every nonzero form in the pencil L^perp = span(Q_1, Q_2).
   - Uniqueness of the rank-1 projective matrix [r_0 r_0^T] in L.
   - Exact singular count |L cap D| = q^2 + 1 and |L setminus D| = q^3 + q.
   - Exact 1-to-1 kernel bijection [u] -> [M_u] from AG(2, q) onto rank-2 matrices in L cap D.
   - Exact plane-cubic zero count |H_{x, y} cap D| <= 3(q + 1) across all pairs {x, y} in AG(2, q).
2. Exhaustive girth-5 certification for q in {3, 5, 7}:
   - Every H_{AG}(M) for M in L setminus D is verified directly to have zero Berge C_2, C_3, C_4
     (linearity + C_4-freeness of shadow graph + no Berge C_3).
   - Exact residual maximum codegree Delta_2(R) <= 6q - 1 across all pairs in AG(2, q).
3. Exact rational certification of the Asymmetric Lovasz Local Lemma (Lemma 4.1):
   - Verifies the exact rational tail bound 78824/129195 < 693/1000 < ln(2) for all q >= 5,
     plus exact per-q Fraction checks for every odd prime power q in [5, 1000].
4. Exact integer verification of the Reiman upper bound (Theorem 1(1)) for all 1 <= k <= 5000.
"""

from fractions import Fraction


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILED: {msg}")


class FiniteField:
    """Exact finite field F_q (prime p, or F_9 = F_3[i]/(i^2 + 1))."""

    def __init__(self, q: int) -> None:
        self.q = q
        if q in (3, 5, 7):
            self.zero = 0
            self.one = 1
            self.two = 2 % q
            self.add = [[(a + b) % q for b in range(q)] for a in range(q)]
            self.sub = [[(a - b) % q for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % q for b in range(q)] for a in range(q)]
            self.inv = [0] + [pow(a, q - 2, q) for a in range(1, q)]
            self.neg = [(-a) % q for a in range(q)]
        elif q == 9:
            elems = [(a, b) for a in range(3) for b in range(3)]
            idx = {v: k for k, v in enumerate(elems)}
            self.zero = idx[(0, 0)]
            self.one = idx[(1, 0)]
            self.two = idx[(2, 0)]
            self.add = [
                [idx[((a1 + a2) % 3, (b1 + b2) % 3)] for a2, b2 in elems]
                for a1, b1 in elems
            ]
            self.sub = [
                [idx[((a1 - a2) % 3, (b1 - b2) % 3)] for a2, b2 in elems]
                for a1, b1 in elems
            ]
            self.mul = [
                [
                    idx[((a1 * a2 - b1 * b2) % 3, (a1 * b2 + b1 * a2) % 3)]
                    for a2, b2 in elems
                ]
                for a1, b1 in elems
            ]
            self.inv = [self.zero] * 9
            for x in range(9):
                if x == self.zero:
                    continue
                for y in range(9):
                    if self.mul[x][y] == self.one:
                        self.inv[x] = y
                        break
                require(self.inv[x] != self.zero or x == self.zero, "inverse missing in F_9")
            self.neg = [self.sub[self.zero][x] for x in range(9)]
        else:
            raise ValueError(f"Unsupported field order q={q}")

    def det3(self, M: tuple[tuple[int, int, int], ...]) -> int:
        a, s, m = self.add, self.sub, self.mul
        t1 = m[M[0][0]][s[m[M[1][1]][M[2][2]]][m[M[1][2]][M[2][1]]]]
        t2 = m[M[0][1]][s[m[M[1][0]][M[2][2]]][m[M[1][2]][M[2][0]]]]
        t3 = m[M[0][2]][s[m[M[1][0]][M[2][1]]][m[M[1][1]][M[2][0]]]]
        return a[s[t1][t2]][t3]

    def rank_sym3(self, M: tuple[tuple[int, int, int], ...]) -> int:
        if self.det3(M) != self.zero:
            return 3
        s, m = self.sub, self.mul
        for r1 in range(3):
            for r2 in range(r1 + 1, 3):
                for c1 in range(3):
                    for c2 in range(c1 + 1, 3):
                        minor = s[m[M[r1][c1]][M[r2][c2]]][m[M[r1][c2]][M[r2][c1]]]
                        if minor != self.zero:
                            return 2
        for i in range(3):
            for j in range(3):
                if M[i][j] != self.zero:
                    return 1
        return 0

    def mat_mul3(
        self,
        A: list[list[int]],
        B: list[list[int]],
    ) -> list[list[int]]:
        a, m = self.add, self.mul
        C = [[self.zero] * 3 for _ in range(3)]
        for i in range(3):
            for j in range(3):
                val = self.zero
                for k in range(3):
                    val = a[val][m[A[i][k]][B[k][j]]]
                C[i][j] = val
        return C

    def quad_eval(
        self,
        u: tuple[int, int, int],
        M: tuple[tuple[int, int, int], ...],
        v: tuple[int, int, int],
    ) -> int:
        a, m = self.add, self.mul
        val = self.zero
        for i in range(3):
            for j in range(3):
                val = a[val][m[u[i]][m[M[i][j]][v[j]]]]
        return val

    def mat_vec3(
        self,
        M: tuple[tuple[int, int, int], ...],
        u: tuple[int, int, int],
    ) -> tuple[int, int, int]:
        a, m = self.add, self.mul
        out = []
        for i in range(3):
            val = self.zero
            for j in range(3):
                val = a[val][m[M[i][j]][u[j]]]
            out.append(val)
        return (out[0], out[1], out[2])

    def dot3(self, u: tuple[int, int, int], v: tuple[int, int, int]) -> int:
        a, m = self.add, self.mul
        return a[a[m[u[0]][v[0]]][m[u[1]][v[1]]]][m[u[2]][v[2]]]


def build_trace_space(F: FiniteField) -> dict[str, object]:
    q = F.q
    a, s, m, neg = F.add, F.sub, F.mul, F.neg
    # Find irreducible cubic t^3 + c1*t + c0 over F_q
    irred = None
    for c1 in range(q):
        for c0 in range(q):
            if c0 == F.zero:
                continue
            ok = True
            for x in range(q):
                x2 = m[x][x]
                x3 = m[x2][x]
                val = a[a[x3][m[c1][x]]][c0]
                if val == F.zero:
                    ok = False
                    break
            if ok:
                irred = (c1, c0)
                break
        if irred is not None:
            break
    require(irred is not None, f"no irreducible cubic found over F_{q}")
    c1, c0 = irred

    # Companion matrix of t in basis (1, t, t^2)
    Mt = [
        [F.zero, F.zero, neg[c0]],
        [F.one, F.zero, neg[c1]],
        [F.zero, F.one, F.zero],
    ]
    I3 = [
        [F.one, F.zero, F.zero],
        [F.zero, F.one, F.zero],
        [F.zero, F.zero, F.one],
    ]
    pows = [I3]
    for _ in range(6):
        pows.append(F.mat_mul3(pows[-1], Mt))
    tr = [a[a[P[0][0]][P[1][1]]][P[2][2]] for P in pows]

    Q1 = tuple(tuple(tr[i + j] for j in range(3)) for i in range(3))
    Q2 = tuple(tuple(tr[i + j + 1] for j in range(3)) for i in range(3))

    # Check Lemma 3.1(1): every nonzero combination in span(Q1, Q2) is non-singular
    nonzero_pencil = 0
    for lam in range(q):
        for mu in range(q):
            if lam == F.zero and mu == F.zero:
                continue
            nonzero_pencil += 1
            M = tuple(
                tuple(a[m[lam][Q1[i][j]]][m[mu][Q2[i][j]]] for j in range(3))
                for i in range(3)
            )
            require(F.det3(M) != F.zero, f"singular matrix in pencil for q={q}")
    require(nonzero_pencil == q * q - 1, "pencil count mismatch")

    # Basis of L = {M symmetric : Tr(M Q1) = Tr(M Q2) = 0}
    def lin_eq(Q: tuple[tuple[int, int, int], ...]) -> list[int]:
        return [
            Q[0][0],
            Q[1][1],
            Q[2][2],
            m[F.two][Q[0][1]],
            m[F.two][Q[0][2]],
            m[F.two][Q[1][2]],
        ]

    rows = [lin_eq(Q1), lin_eq(Q2)]
    pivs: list[int] = []
    r = 0
    for col in range(6):
        piv = None
        for i in range(r, 2):
            if rows[i][col] != F.zero:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv_p = F.inv[rows[r][col]]
        rows[r] = [m[x][inv_p] for x in rows[r]]
        for i in range(2):
            if i != r and rows[i][col] != F.zero:
                fac = rows[i][col]
                rows[i] = [s[rows[i][j]][m[fac][rows[r][j]]] for j in range(6)]
        pivs.append(col)
        r += 1
    require(len(pivs) == 2, f"expected rank 2 constraint matrix for q={q}")
    free_cols = [c for c in range(6) if c not in pivs]
    basis: list[list[int]] = []
    for fc in free_cols:
        vec = [F.zero] * 6
        vec[fc] = F.one
        for i, pc in enumerate(pivs):
            vec[pc] = neg[rows[i][fc]]
        basis.append(vec)
    require(len(basis) == 4, "expected 4D space L")

    # Enumerate PG(2, q) and P^3(F_q)
    pg2: list[tuple[int, int, int]] = []
    for x in range(q):
        for y in range(q):
            pg2.append((F.one, x, y))
    for y in range(q):
        pg2.append((F.zero, F.one, y))
    pg2.append((F.zero, F.zero, F.one))
    require(len(pg2) == q * q + q + 1, "PG(2,q) size mismatch")

    p3: list[tuple[int, int, int, int]] = []
    for x in range(q):
        for y in range(q):
            for z in range(q):
                p3.append((F.one, x, y, z))
    for y in range(q):
        for z in range(q):
            p3.append((F.zero, F.one, y, z))
    for z in range(q):
        p3.append((F.zero, F.zero, F.one, z))
    p3.append((F.zero, F.zero, F.zero, F.one))
    require(len(p3) == q * q * q + q * q + q + 1, "P^3 size mismatch")

    # Unique rank-1 point [r_0 r_0^T] in L
    r1_pts = [
        u
        for u in pg2
        if F.quad_eval(u, Q1, u) == F.zero and F.quad_eval(u, Q2, u) == F.zero
    ]
    require(len(r1_pts) == 1, f"expected unique rank-1 point in L for q={q}, got {len(r1_pts)}")
    r0 = r1_pts[0]
    ag2 = [u for u in pg2 if F.dot3(r0, u) != F.zero]
    line_inf = [u for u in pg2 if F.dot3(r0, u) == F.zero]
    require(len(ag2) == q * q and len(line_inf) == q + 1, "AG(2,q) split mismatch")

    # Build all matrices in L and classify rank
    def to_mat(v: list[int]) -> tuple[tuple[int, int, int], ...]:
        return ((v[0], v[3], v[4]), (v[3], v[1], v[5]), (v[4], v[5], v[2]))

    nonsing: list[tuple[tuple[int, int, int], ...]] = []
    sing_rank1: list[tuple[tuple[int, int, int], ...]] = []
    sing_rank2: list[tuple[tuple[int, int, int], ...]] = []
    for c_tuple in p3:
        vec = [F.zero] * 6
        for k in range(6):
            val = F.zero
            for bi in range(4):
                val = a[val][m[c_tuple[bi]][basis[bi][k]]]
            vec[k] = val
        M = to_mat(vec)
        rk = F.rank_sym3(M)
        if rk == 3:
            nonsing.append(M)
        elif rk == 2:
            sing_rank2.append(M)
        elif rk == 1:
            sing_rank1.append(M)
        else:
            raise RuntimeError("zero matrix in projective space L")

    require(len(sing_rank1) == 1, f"expected 1 rank-1 matrix in L for q={q}")
    require(len(sing_rank2) == q * q, f"expected q^2 rank-2 matrices in L for q={q}")
    require(len(nonsing) == q * q * q + q, f"expected q^3+q non-singular matrices in L for q={q}")

    # Verify kernel bijection on AG(2, q) and uniqueness on all of PG(2, q)
    zero3 = (F.zero, F.zero, F.zero)
    M_r1 = sing_rank1[0]
    for u in line_inf:
        require(F.mat_vec3(M_r1, u) == zero3, "rank-1 matrix must annihilate r0^perp")
        # Must not be annihilated by any rank-2 matrix
        for M2 in sing_rank2:
            require(F.mat_vec3(M2, u) != zero3, "r0^perp point annihilated by rank-2 matrix")

    ker_map: dict[tuple[int, int, int], int] = {}
    for idx_m, M2 in enumerate(sing_rank2):
        kers = [u for u in ag2 if F.mat_vec3(M2, u) == zero3]
        require(len(kers) == 1, f"rank-2 matrix kernel not unique in AG(2,{q})")
        u = kers[0]
        require(u not in ker_map, f"two rank-2 matrices share kernel in AG(2,{q})")
        ker_map[u] = idx_m
    require(len(ker_map) == q * q, f"kernel map not surjective on AG(2,{q})")

    # Verify plane-cubic bound |H_{x, y} cap D| <= 3(q + 1) across ALL pairs {x, y} in AG(2, q)
    sing_all = sing_rank1 + sing_rank2
    max_plane_sing = 0
    M_ag = len(ag2)
    for i in range(M_ag):
        ui = ag2[i]
        for j in range(i + 1, M_ag):
            uj = ag2[j]
            cnt = 0
            for M_s in sing_all:
                if F.quad_eval(ui, M_s, uj) == F.zero:
                    cnt += 1
            if cnt > max_plane_sing:
                max_plane_sing = cnt
    require(
        max_plane_sing <= 3 * (q + 1),
        f"plane-cubic bound failed for q={q}: {max_plane_sing} > {3*(q+1)}",
    )

    return {
        "q": q,
        "pg2": pg2,
        "ag2": ag2,
        "nonsing": nonsing,
        "sing_rank1": sing_rank1,
        "sing_rank2": sing_rank2,
        "max_plane_sing": max_plane_sing,
    }


def check_girth5_and_residual(F: FiniteField, data: dict[str, object]) -> tuple[int, int, int]:
    """Exhaustively certify girth >= 5 of every H_{AG}(M) and compute exact Delta_2(R)."""
    q = F.q
    ag2: list[tuple[int, int, int]] = data["ag2"]  # type: ignore[assignment]
    nonsing: list[tuple[tuple[int, int, int], ...]] = data["nonsing"]  # type: ignore[assignment]
    N = len(ag2)
    covered: set[tuple[int, int, int]] = set()

    for M in nonsing:
        Mu = [F.mat_vec3(M, u) for u in ag2]
        orth_adj: list[list[int]] = [[] for _ in range(N)]
        orth_mask = [0] * N
        for i in range(N):
            for j in range(i + 1, N):
                if F.dot3(ag2[i], Mu[j]) == F.zero:
                    orth_adj[i].append(j)
                    orth_adj[j].append(i)
                    orth_mask[i] |= 1 << j
                    orth_mask[j] |= 1 << i

        edges: list[tuple[int, int, int]] = []
        pair_seen: set[tuple[int, int]] = set()
        sh_mask = [0] * N
        for i in range(N):
            for j in orth_adj[i]:
                if j <= i:
                    continue
                common = orth_mask[i] & orth_mask[j]
                # Every k > j in common gives an edge (i, j, k)
                # Linearity check: at most 1 common orthogonal vertex for (i, j)
                require(common.bit_count() <= 1, f"B(C_2) violation in H_AG(M) for q={q}")
                if common:
                    k = common.bit_length() - 1
                    if k > j:
                        edges.append((i, j, k))
                        covered.add((i, j, k))
                        for u, v in ((i, j), (i, k), (j, k)):
                            require((u, v) not in pair_seen, f"B(C_2) pair reuse for q={q}")
                            pair_seen.add((u, v))
                            sh_mask[u] |= 1 << v
                            sh_mask[v] |= 1 << u

        # Verify shadow graph has zero C_4 (rules out B(C_4) directly) and
        # every triangle in shadow graph IS a single hyperedge of H_{AG}(M) (rules out B(C_3))!
        edge_set = set(edges)
        for u in range(N):
            mu = sh_mask[u]
            for v in range(u + 1, N):
                cm = mu & sh_mask[v]
                if (mu >> v) & 1:
                    # u-v is in shadow: common neighbors in shadow must be ONLY the 3rd vertex of its hyperedge
                    require(cm.bit_count() == 1, f"B(C_3) or C_4 violation on shadow edge for q={q}")
                    w = cm.bit_length() - 1
                    tri = tuple(sorted((u, v, w)))
                    require(tri in edge_set, f"B(C_3) triangle not a single hyperedge for q={q}")
                else:
                    # u-v not in shadow: >= 2 common shadow neighbors would form a C_4
                    require(cm.bit_count() <= 1, f"shadow C_4 (B(C_4)) violation for q={q}")

    # Compute exact residual codegree Delta_2(R) across all triples of AG(2, q)
    codeg: dict[tuple[int, int], int] = {}
    residual_edges = 0
    for i in range(N):
        for j in range(i + 1, N):
            for k in range(j + 1, N):
                if (i, j, k) not in covered:
                    residual_edges += 1
                    for u, v in ((i, j), (i, k), (j, k)):
                        codeg[(u, v)] = codeg.get((u, v), 0) + 1
    max_codeg = max(codeg.values()) if codeg else 0
    require(max_codeg <= 6 * q - 1, f"Delta_2(R)={max_codeg} > {6*q-1} for q={q}")
    return len(covered), residual_edges, max_codeg


def icbrt_ceil(n: int) -> int:
    lo = 0
    hi = 1
    while hi * hi * hi < n:
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if mid * mid * mid >= n:
            hi = mid
        else:
            lo = mid + 1
    return lo


def is_prime_power(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    temp = n
    p = None
    while d * d <= temp:
        if temp % d == 0:
            p = d
            while temp % d == 0:
                temp //= d
            break
        d += 1
    if p is None:
        return True
    return temp == 1


def verify_lll_exact() -> tuple[Fraction, Fraction, int]:
    """Exact rational verification of Lemma 4.1 (Asymmetric LLL for all q >= 5)."""
    # 1. Certify the universal algebraic tail bound for ALL q >= 5:
    # K_2(5) >= 1924 since 45^3 * 5^7 = 7119140625 > 1923^3 = 7111119167
    require(45**3 * 5**7 > 1923**3, "K_2(5) lower bound failed")
    K5 = icbrt_ceil(45**3 * 5**7)
    require(K5 == 1924, f"expected K_2(5)=1924, got {K5}")
    require(Fraction(K5 - 2, K5) >= Fraction(99, 100), "99/100 denominator bound failed")
    require(8**3 < 5**4, "5^(4/3) > 8 check failed")
    require(29**3 < 25 * 10**3, "5^(2/3) > 29/10 check failed")

    universal_ub = Fraction(100, 99) * (
        Fraction(144, 45 * 8)
        + Fraction(864 * 10, 2025 * 29)
        + Fraction(5184, 91125)
    )
    require(universal_ub == Fraction(78824, 129195), f"unexpected rational sum {universal_ub}")
    # Certify ln(2) > 693/1000 via exact alternating Taylor partial sum:
    # ln(2) = sum_{m>=1} (-1)^(m+1)/m = sum_{m>=1} 1/(2m(2m-1)) > partial sum up to m=400
    # Even faster: ln(2) = 2 * sum_{j>=0} (1/3)^(2j+1) / (2j+1)
    ln2_lb = Fraction(0)
    for j in range(6):
        ln2_lb += Fraction(2, (2 * j + 1) * (3 ** (2 * j + 1)))
    require(ln2_lb > Fraction(693, 1000), "ln(2) > 693/1000 failed")
    require(universal_ub < Fraction(693, 1000), "universal LLL bound >= 693/1000")

    # 2. Exact per-q check for every odd prime power q in [5, 1000]
    worst_s = Fraction(0)
    checked = 0
    for q in range(5, 1001, 2):
        if not is_prime_power(q):
            continue
        checked += 1
        K2 = icbrt_ceil((45**3) * (q**7))
        Delta = 6 * q - 1
        N = q * q
        d2 = 3 * (Delta - 1)
        d3 = 3 * (N - 2) * Delta * Delta
        d4 = 3 * (N - 2) * (N - 3) * Delta * Delta * Delta
        s_q = (
            Fraction(8 * d2, K2 - 2)
            + Fraction(8 * d3, K2 * K2 - 2)
            + Fraction(8 * d4, K2 * K2 * K2 - 2)
        )
        require(s_q < Fraction(693, 1000), f"LLL failed at q={q}: {s_q}")
        if s_q > worst_s:
            worst_s = s_q

    return universal_ub, worst_s, checked


def verify_reiman_upper_bound() -> tuple[int, int]:
    """Exact integer verification of Theorem 1(1): R_3(G_4; k) <= floor(k^(2/3) + k^(1/3)) + 2."""
    # Exact check: for k = 1..5000, find largest integer N >= 3 with
    # 2*(N-1)*(N-2) <= k*(1 + sqrt(4N-3)), and verify N + 1 <= floor(k^(2/3) + k^(1/3)) + 2.
    # To check N <= floor(k^(2/3) + k^(1/3)) + 1 without floats:
    # Let x = k^(1/3). In the proof, for k >= 2, u = sqrt(N - 3/4) < x + 1/2,
    # so N < x^2 + x + 1. Since floor(x^2 + x) >= floor(x^2) + floor(x),
    # we check directly via exact integer inequalities on u_0 = x + 1/2:
    # f(u) = (u - 1/2)(u^2 - 5/4) <= k  <=>  4(N-1)(N-2) <= 2k(1 + sqrt(4N-3)).
    checked = 0
    max_N_5000 = 0
    for k in range(1, 5001):
        checked += 1
        # Binary search largest integer N >= 3 satisfying Reiman inequality
        lo, hi = 3, 4
        while True:
            lhs = 2 * (hi - 1) * (hi - 2)
            if lhs > k and (lhs - k) * (lhs - k) > k * k * (4 * hi - 3):
                break
            lo = hi
            hi *= 2
        while lo < hi:
            mid = (lo + hi + 1) // 2
            lhs = 2 * (mid - 1) * (mid - 2)
            if lhs <= k or (lhs - k) * (lhs - k) <= k * k * (4 * mid - 3):
                lo = mid
            else:
                hi = mid - 1
        N_max = lo
        if k == 5000:
            max_N_5000 = N_max
        # Verify exact algebraic inequality N_max <= floor(k^(2/3) + k^(1/3)) + 1
        # Note: N_max - 1 <= k^(2/3) + k^(1/3) <=> M := N_max - 1 satisfies M <= x^2 + x (x = k^(1/3))
        # Since M >= 2, x^2 + x >= M <=> (2x + 1)^2 >= 4M + 1 <=> 2x >= sqrt(4M + 1) - 1
        # <=> (2x + 1)^2 >= 4M + 1. Equivalently, let t = 4M + 1; need 2*k^(1/3) + 1 >= sqrt(t).
        # Or simpler: verify directly that N_max + 1 <= floor(k^(2/3) + k^(1/3)) + 2,
        # which is equivalent to (N_max - 1) <= k^(2/3) + k^(1/3).
        # Let M = N_max - 1; if M <= 0 trivially true; else need M - x <= x^2, i.e.,
        # (M - x)^3 <= k^2? Even simpler: let s = floor(k^(2/3) + k^(1/3)) computed via exact cubes!
        # Let a = floor(k^(1/3)), b = floor(k^(2/3)): we know k^(1/3) >= a and k^(2/3) >= b,
        # and to find exact floor(k^(2/3) + k^(1/3)): test integer m against k^(2/3) + k^(1/3)
        # using u = k^(1/3): u^2 + u >= m  <=>  4u^2 + 4u + 1 >= 4m + 1  <=>  (2u + 1)^2 >= 4m + 1
        # <=>  2u >= sqrt(4m + 1) - 1. For exact integer test of m <= u^2 + u:
        # u is root of u^3 = k, and P(u) = u^2 + u - m has only one positive root r = (sqrt(4m+1)-1)/2.
        # So m <= u^2 + u  <=>  r <= u  <=>  r^3 <= k  <=>  (sqrt(4m+1) - 1)^3 <= 8k
        # <=>  (4m + 4)*sqrt(4m + 1) <= 8k + 12m + 4!
        # CHECK ALGEBRA: (s - 1)^3 = s^3 - 3s^2 + 3s - 1 = s(s^2 + 3) - (3s^2 + 1).
        # With s^2 = 4m + 1: s(4m + 4) - (12m + 4) <= 8k  <=>  (4m + 4)*sqrt(4m + 1) <= 8k + 12m + 4!
        M = N_max - 1
        if M > 0:
            rhs_sq = (8 * k + 12 * M + 4) ** 2
            lhs_sq = ((4 * M + 4) ** 2) * (4 * M + 1)
            require(lhs_sq <= rhs_sq, f"Reiman floor bound failed at k={k}, N_max={N_max}")
    return checked, max_N_5000


def main() -> None:
    print("=== Verification: Multicolor Girth-5 & Linear Berge-C4 3-Uniform Ramsey Numbers ===")
    for q in (3, 5, 7, 9):
        F = FiniteField(q)
        data = build_trace_space(F)
        line = (
            f"F_{q}: |PG|={len(data['pg2'])}, |AG|={len(data['ag2'])}, "
            f"|L|={len(data['nonsing']) + len(data['sing_rank1']) + len(data['sing_rank2'])}, "
            f"|L cap D|={len(data['sing_rank1']) + len(data['sing_rank2'])}, "
            f"|L\\D|={len(data['nonsing'])}, max|H_xy cap D|={data['max_plane_sing']}<={3*(q+1)}"
        )
        if q in (3, 5, 7):
            cov, res, mcd = check_girth5_and_residual(F, data)
            line += f", covered={cov}, residual={res}, Delta_2(R)={mcd}<={6*q-1}, girth5=ALL_PASS"
        print(line)

    ub, worst_s, q_cnt = verify_lll_exact()
    print(
        f"LLL_EXACT: universal_ub={ub} (< 693/1000), "
        f"worst_prime_power_q5_1000={worst_s} (checked {q_cnt} odd prime powers in [5, 1000])"
    )

    k_cnt, n5000 = verify_reiman_upper_bound()
    print(f"REIMAN_UB: verified all 1 <= k <= {k_cnt} (at k=5000: N_max={n5000}, R_ub={n5000 + 1})")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
