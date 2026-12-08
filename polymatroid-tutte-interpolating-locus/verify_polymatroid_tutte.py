"""Exact zero-import verifier for polymatroid Tutte polynomial interpolation for t < 1.

Uses only built-in Python integer arithmetic (no imports, no floating point, no `/`).
"""

def require(cond, msg="verification failed"):
    if not cond:
        raise RuntimeError(msg)


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b:
        a, b = b, a % b
    return a


def rat(n, d=1):
    require(d != 0)
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = igcd(n, d)
    return (n // g, d // g)


def radd(x, y):
    return rat(x[0] * y[1] + y[0] * x[1], x[1] * y[1])


def rsub(x, y):
    return rat(x[0] * y[1] - y[0] * x[1], x[1] * y[1])


def rmul(x, y):
    return rat(x[0] * y[0], x[1] * y[1])


def rpow(x, e):
    res = (1, 1)
    base = x
    k = e
    while k > 0:
        if k & 1:
            res = rmul(res, base)
        base = rmul(base, base)
        k >>= 1
    return res


def comb(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= (n - k + i)
        den *= i
    return num // den


def poly_add_biv(a, b):
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, 0) + v
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def poly_mul_biv(a, b):
    out = {}
    for (i1, j1), v1 in a.items():
        for (i2, j2), v2 in b.items():
            k = (i1 + i2, j1 + j2)
            out[k] = out.get(k, 0) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def poly_add_uni(a, b):
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, 0) + v
        if nv == 0:
            if k in out:
                del out[k]
        else:
            out[k] = nv
    return out


def poly_mul_uni(a, b):
    out = {}
    for i, v1 in a.items():
        for j, v2 in b.items():
            out[i + j] = out.get(i + j, 0) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def poly_eval_uni_rat(p, x):
    res = (0, 1)
    for deg, coef in p.items():
        res = radd(res, rmul((coef, 1), rpow(x, deg)))
    return res


def poly_sign_uni_rat(p, x):
    v = poly_eval_uni_rat(p, x)
    if v[0] > 0:
        return 1
    if v[0] < 0:
        return -1
    return 0


def poly_divides_Z(d_poly, p_poly):
    """Return True iff integer polynomial d_poly divides p_poly in Q[y]."""
    if not p_poly:
        return True
    deg_d = max(d_poly.keys())
    lead_d = d_poly[deg_d]
    rem = {k: (v, 1) for k, v in p_poly.items()}
    while rem:
        deg_r = max(rem.keys())
        if deg_r < deg_d:
            return False
        shift = deg_r - deg_d
        lead_r = rem[deg_r]
        factor = rat(lead_r[0], lead_r[1] * lead_d)
        for k, v in d_poly.items():
            pos = k + shift
            cur = rem.get(pos, (0, 1))
            nv = rsub(cur, rmul(factor, (v, 1)))
            if nv[0] == 0:
                if pos in rem:
                    del rem[pos]
            else:
                rem[pos] = nv
    return True


def compute_J_from_bases(bases, n):
    """Direct Bernardi-Kalman-Postnikov activity definition of J_P(x, y)."""
    bset = set(bases)
    J = {}
    lin = {(1, 0): 1, (0, 1): 1, (0, 0): -1}
    lin_pows = [{(0, 0): 1}]
    for _ in range(n):
        lin_pows.append(poly_mul_biv(lin_pows[-1], lin))

    for a in bases:
        int_act = set()
        ext_act = set()
        for i in range(n):
            ia = True
            for j in range(i):
                b = list(a)
                b[i] -= 1
                b[j] += 1
                if tuple(b) in bset:
                    ia = False
                    break
            if ia:
                int_act.add(i)
            ea = True
            for j in range(i):
                b = list(a)
                b[i] += 1
                b[j] -= 1
                if tuple(b) in bset:
                    ea = False
                    break
            if ea:
                ext_act.add(i)
        oi = len(int_act - ext_act)
        oe = len(ext_act - int_act)
        ie = len(int_act & ext_act)
        term = poly_mul_biv({(oi, oe): 1}, lin_pows[ie])
        J = poly_add_biv(J, term)
    return J


def x_coeffs(J, n):
    """Return list [c_0(y), ..., c_n(y)] where each c_k(y) is dict deg -> int."""
    ck = [{} for _ in range(n + 1)]
    for (px, py), v in J.items():
        ck[px][py] = v
    return ck


def y_coeffs(J, n):
    """Return list [d_0(x), ..., d_n(x)] where each d_k(x) is dict deg -> int."""
    dk = [{} for _ in range(n + 1)]
    for (px, py), v in J.items():
        dk[py][px] = v
    return dk


def divide_by_x_plus_y_minus_1(J, n):
    """Exact division L'(x, y) = J(x, y) / (x + y - 1) over Z[x, y]."""
    ck = x_coeffs(J, n)
    rem = [dict(c) for c in ck]
    q = [{} for _ in range(n)]
    ym1 = {1: 1, 0: -1}
    for k in range(n - 1, -1, -1):
        coef = rem[k + 1]
        q[k] = dict(coef)
        rem[k + 1] = {}
        prod = poly_mul_uni(coef, ym1)
        neg_prod = {deg: -v for deg, v in prod.items()}
        rem[k] = poly_add_uni(rem[k], neg_prod)
    require(not rem[0], f"Remainder not zero: {rem[0]}")
    L = {}
    for px, poly in enumerate(q):
        for py, v in poly.items():
            if v != 0:
                L[(px, py)] = v
    return L


def eval_x_poly_at_y(ck, t_rat):
    return [poly_eval_uni_rat(c, t_rat) for c in ck]


def is_interpolating_rat(coeffs):
    nz = [i for i, v in enumerate(coeffs) if v[0] != 0]
    if not nz:
        return True
    return nz == list(range(nz[0], nz[-1] + 1))


def rank_fn_from_bases(bases, n):
    """Compute f(I) = max_{a in PB} sum_{i in I} a_i for all I subset [n]."""
    f = {}
    for mask in range(1 << n):
        best = None
        for a in bases:
            s = 0
            for i in range(n):
                if (mask >> i) & 1:
                    s += a[i]
            if best is None or s > best:
                best = s
        f[mask] = best
    return f


def bases_from_rank_fn(f, n):
    """Enumerate all integer bases of polymatroid ([n], f) (for f >= 0)."""
    full = (1 << n) - 1
    total = f[full]
    bases = []

    def rec(idx, rem, cur):
        if idx == n:
            if rem == 0:
                bases.append(tuple(cur))
            return
        max_v = f[1 << idx]
        if rem < max_v:
            max_v = rem
        for v in range(max_v + 1):
            ok = True
            for sub in range(1 << idx):
                mask = sub | (1 << idx)
                s = v
                for j in range(idx):
                    if (sub >> j) & 1:
                        s += cur[j]
                if s > f[mask]:
                    ok = False
                    break
            if ok:
                rec(idx + 1, rem - v, cur + [v])

    rec(0, total, [])
    return bases


def box_bases(ms, d):
    n = len(ms)
    bases = []

    def rec(idx, rem, cur):
        if idx == n - 1:
            if 0 <= rem <= ms[idx]:
                bases.append(tuple(cur + [rem]))
            return
        hi = ms[idx] if ms[idx] < rem else rem
        for v in range(hi + 1):
            rec(idx + 1, rem - v, cur + [v])

    rec(0, d, [])
    return bases


def uniform_matroid_bases(r, n):
    bases = []

    def rec(idx, chosen, cur):
        if idx == n:
            if chosen == r:
                bases.append(tuple(cur))
            return
        rem_slots = n - idx
        if chosen + rem_slots < r:
            return
        if chosen < r:
            rec(idx + 1, chosen + 1, cur + [1])
        rec(idx + 1, chosen, cur + [0])

    rec(0, 0, [])
    return bases


def graph_matroid_bases(num_v, edges):
    """Spanning trees of a connected graph (vertices 0..num_v-1)."""
    m = len(edges)
    r = num_v - 1
    bases = []

    def is_spanning_tree(chosen_idxs):
        parent = list(range(num_v))

        def find(x):
            while parent[x] != x:
                x = parent[x]
            return x

        for idx in chosen_idxs:
            u, v = edges[idx]
            ru = find(u)
            rv = find(v)
            if ru == rv:
                return False
            parent[ru] = rv
        return True

    def rec(idx, chosen):
        if len(chosen) == r:
            if is_spanning_tree(chosen):
                vec = [0] * m
                for c in chosen:
                    vec[c] = 1
                bases.append(tuple(vec))
            return
        if idx == m or len(chosen) + (m - idx) < r:
            return
        rec(idx + 1, chosen + [idx])
        rec(idx + 1, chosen)

    rec(0, [])
    return bases


def hypergraph_rank_fn(edges):
    """Kalman rank function mu(E') = |N(E')| - c(E') for hypergraph edges."""
    n = len(edges)
    f = {0: 0}
    for mask in range(1, 1 << n):
        verts = set()
        es = []
        for i in range(n):
            if (mask >> i) & 1:
                e = edges[i]
                es.append(e)
                verts |= e
        parent = {v: v for v in verts}

        def find(x):
            while parent[x] != x:
                x = parent[x]
            return x

        for e in es:
            it = iter(e)
            first = next(it)
            for v in it:
                r1 = find(first)
                r2 = find(v)
                if r1 != r2:
                    parent[r1] = r2
        comps = len({find(v) for v in verts})
        f[mask] = len(verts) - comps
    return f


def is_hypergraph_connected(num_v, edges):
    verts = set()
    for e in edges:
        verts |= e
    if len(verts) != num_v:
        return False
    parent = {v: v for v in verts}

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    for e in edges:
        it = iter(e)
        first = next(it)
        for v in it:
            r1 = find(first)
            r2 = find(v)
            if r1 != r2:
                parent[r1] = r2
    return len({find(v) for v in verts}) == 1


def J_uniform_closed_form(r, n):
    """Closed form of Proposition 6.2 for U_{r, n}."""
    J = {}
    xm1 = {(1, 0): 1, (0, 0): -1}
    ym1 = {(0, 1): 1, (0, 0): -1}
    xm1_pows = [{(0, 0): 1}]
    ym1_pows = [{(0, 0): 1}]
    for _ in range(n):
        xm1_pows.append(poly_mul_biv(xm1_pows[-1], xm1))
        ym1_pows.append(poly_mul_biv(ym1_pows[-1], ym1))
    for j in range(r + 1):
        c = comb(n, j)
        term = poly_mul_biv({(n - r, j): c}, xm1_pows[r - j])
        J = poly_add_biv(J, term)
    for j in range(r + 1, n + 1):
        c = comb(n, j)
        term = poly_mul_biv({(n - j, r): c}, ym1_pows[j - r])
        J = poly_add_biv(J, term)
    return J


def J_simplex_closed_form(n, d):
    """Closed form of Proposition 6.1 for Delta_{n, d} (n >= 1, d >= 1)."""
    lin = {(1, 0): 1, (0, 1): 1, (0, 0): -1}
    pows = [{(0, 0): 1}]
    for _ in range(n):
        pows.append(poly_mul_biv(pows[-1], lin))

    def H(k):
        out = {}
        lim = k if k < d - 1 else d - 1
        for s in range(lim + 1):
            c = comb(k, s) * comb(d - 1, s)
            if c != 0:
                out[(k - s, 0)] = c
        return out

    J = poly_mul_biv(pows[1], H(n - 1))
    for m in range(2, n + 1):
        term = poly_mul_biv(poly_mul_biv({(0, 1): 1}, pows[m - 1]), H(n - m))
        J = poly_add_biv(J, term)
    return J


def shifted_legendre_poly(m):
    """Exact integer polynomial P_m(2y - 1) via three-term Legendre recurrence."""
    # P_0(z) = 1, P_1(z) = z = 2y - 1
    # (k + 1) P_{k+1}(z) = (2k + 1) z P_k(z) - k P_{k-1}(z)
    if m == 0:
        return {0: 1}
    if m == 1:
        return {1: 2, 0: -1}
    p_prev = {0: 1}
    p_curr = {1: 2, 0: -1}
    z_poly = {1: 2, 0: -1}
    for k in range(1, m):
        t1 = poly_mul_uni(z_poly, p_curr)
        t1 = {deg: (2 * k + 1) * v for deg, v in t1.items()}
        t2 = {deg: -k * v for deg, v in p_prev.items()}
        num = poly_add_uni(t1, t2)
        p_next = {}
        for deg, v in num.items():
            require(v % (k + 1) == 0)
            p_next[deg] = v // (k + 1)
        p_prev, p_curr = p_curr, p_next
    return p_curr


def check_1_high_order_coefficients_and_obstruction():
    """Check 1: Verify Theorem 1.1 across 25+ diverse polymatroids (including duals)."""
    # Guan-Yang-Jin Section 5 example: f(1)=2, f(2)=2, f(3)=1, f(pairs)=f(all)=3
    gyj_f = {0: 0, 1: 2, 2: 2, 4: 1, 3: 3, 5: 3, 6: 3, 7: 3}
    gyj_bases = bases_from_rank_fn(gyj_f, 3)

    suite = [
        ("GYJ-Sec5", gyj_bases, 3),
        ("GYJ-Sec5-dual", [tuple(-x for x in a) for a in gyj_bases], 3),
        ("Delta_{2,1}", box_bases([1, 1], 1), 2),
        ("Delta_{2,2}", box_bases([2, 2], 2), 2),
        ("Delta_{2,3}", box_bases([3, 3], 3), 2),
        ("Delta_{3,1}", box_bases([1, 1, 1], 1), 3),
        ("Delta_{3,2}", box_bases([2, 2, 2], 2), 3),
        ("Delta_{3,3}", box_bases([3, 3, 3], 3), 3),
        ("Delta_{3,4}", box_bases([4, 4, 4], 4), 3),
        ("Delta_{4,2}", box_bases([2, 2, 2, 2], 2), 4),
        ("Delta_{4,3}", box_bases([3, 3, 3, 3], 3), 4),
        ("Box(3,2,1;4)", box_bases([3, 2, 1], 4), 3),
        ("Box(4,2,1;4)", box_bases([4, 2, 1], 4), 3),
        ("Box(2,2,2,2;3)", box_bases([2, 2, 2, 2], 3), 4),
        ("Box(3,1,1,1;3)", box_bases([3, 1, 1, 1], 3), 4),
        ("Box(2,2,1,1;3)", box_bases([2, 2, 1, 1], 3), 4),
        ("U_{2,4}", uniform_matroid_bases(2, 4), 4),
        ("U_{3,5}", uniform_matroid_bases(3, 5), 5),
        ("U_{1,2}+loop", [a + (0,) for a in uniform_matroid_bases(1, 2)], 3),
        ("U_{1,2}+coloop", [a + (1,) for a in uniform_matroid_bases(1, 2)], 3),
        ("AllLoops-3", [(0, 0, 0)], 3),
        ("AllColoops-3", [(1, 1, 1)], 3),
        ("K_4", graph_matroid_bases(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]), 6),
        ("U_{1,2}+U_{1,3}", [a + b for a in uniform_matroid_bases(1, 2) for b in uniform_matroid_bases(1, 3)], 5),
        ("Delta_{2,2}+Delta_{2,1}", [a + b for a in box_bases([2, 2], 2) for b in box_bases([1, 1], 1)], 4),
    ]

    non_interp_count = 0
    for name, bases, n in suite:
        f = rank_fn_from_bases(bases, n)
        full = (1 << n) - 1
        S = sum(f[1 << i] for i in range(n)) - f[full]
        S_star = sum(f[full ^ (1 << i)] for i in range(n)) - (n - 1) * f[full]
        J = compute_J_from_bases(bases, n)
        L = divide_by_x_plus_y_minus_1(J, n)
        ck = x_coeffs(J, n)
        dk = y_coeffs(J, n)
        lk = x_coeffs(L, n - 1)
        lm = y_coeffs(L, n - 1)

        # Theorem 1.1(a)
        require(ck[n] == {0: 1}, f"{name}: c_n != 1")
        require(dk[n] == {0: 1}, f"{name}: d_n != 1")
        exp_c = {}
        if n != 0:
            exp_c[1] = n
        if S - n != 0:
            exp_c[0] = S - n
        exp_d = {}
        if n != 0:
            exp_d[1] = n
        if S_star - n != 0:
            exp_d[0] = S_star - n
        require(ck[n - 1] == exp_c, f"{name}: c_{{n-1}}={ck[n-1]} != {exp_c}")
        require(dk[n - 1] == exp_d, f"{name}: d_{{n-1}}={dk[n-1]} != {exp_d}")

        # Theorem 1.1(b)
        if n >= 2:
            require(lk[n - 1] == {0: 1})
            require(lm[n - 1] == {0: 1})
            exp_lc = {}
            if n - 1 != 0:
                exp_lc[1] = n - 1
            if S - (n - 1) != 0:
                exp_lc[0] = S - (n - 1)
            exp_ld = {}
            if n - 1 != 0:
                exp_ld[1] = n - 1
            if S_star - (n - 1) != 0:
                exp_ld[0] = S_star - (n - 1)
            require(lk[n - 2] == exp_lc, f"{name}: L c_{{n-2}} mismatch")
            require(lm[n - 2] == exp_ld, f"{name}: L d_{{n-2}} mismatch")

        # Theorem 1.1(c): Automatic non-interpolation at t*(P) and t*(-P)
        if S >= 1:
            t_star = rat(n - S, n)
            vals = eval_x_poly_at_y(ck, t_star)
            require(vals[n] == (1, 1) and vals[n - 1] == (0, 1))
            require(not is_interpolating_rat(vals), f"{name}: expected non-interp at t*={t_star}")
            non_interp_count += 1
        if S_star >= 1:
            t_dual = rat(n - S_star, n)
            vals = eval_x_poly_at_y(dk, t_dual)
            require(vals[n] == (1, 1) and vals[n - 1] == (0, 1))
            require(not is_interpolating_rat(vals), f"{name}: expected dual non-interp at t*={t_dual}")

    # Also verify exact GYJ Section 5 polynomial
    J_gyj = compute_J_from_bases(gyj_bases, 3)
    expected_gyj = poly_mul_biv(
        {(1, 0): 1, (0, 1): 1, (0, 0): -1},
        {(0, 2): 1, (0, 1): 1, (1, 1): 2, (2, 0): 1},
    )
    require(J_gyj == expected_gyj)
    print(f"CHECK 1 PASS: Verified Theorem 1.1 across {len(suite)} polymatroids ({non_interp_count} automatic non-interpolations) + GYJ Sec. 5 exact identity.")


def check_2_matroid_dichotomy():
    """Check 2: Verify Theorem 1.3 (t <= 0 closed form & sign alternation + Q cap (0, 1) failure)."""
    test_matroids = []
    for n in range(1, 7):
        for r in range(0, n + 1):
            test_matroids.append((f"U_{{{r},{n}}}", uniform_matroid_bases(r, n), n, r, n if r == 0 else 0, n if r == n else 0))

    # Matroids with mixed loops and coloops
    for (r, n, l, c) in [(1, 2, 1, 0), (1, 2, 0, 1), (1, 2, 1, 1), (1, 3, 2, 1), (2, 3, 1, 2), (2, 4, 1, 1)]:
        base_u = uniform_matroid_bases(r, n)
        bases = [b + (0,) * l + (1,) * c for b in base_u]
        test_matroids.append((f"U_{{{r},{n}}}+l{l}+c{c}", bases, n + l + c, r + c, l, c))

    # Graphic matroids
    graphs = [
        ("C_3", 3, [(0, 1), (1, 2), (0, 2)], 0, 0),
        ("C_4", 4, [(0, 1), (1, 2), (2, 3), (0, 3)], 0, 0),
        ("K_4-e", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)], 0, 0),
        ("K_4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 0, 0),
        ("C_3+bridge", 4, [(0, 1), (1, 2), (0, 2), (2, 3)], 0, 1),
    ]
    for gname, nv, edges, l, c in graphs:
        test_matroids.append((gname, graph_matroid_bases(nv, edges), len(edges), nv - 1, l, c))

    neg_ts = [rat(-5, 1), rat(-2, 1), rat(-1, 1), rat(-1, 2), rat(-1, 3), rat(-1, 7)]
    pos_ts = [rat(1, 1), rat(3, 2), rat(2, 1), rat(5, 1)]

    for name, bases, n, r, l, c in test_matroids:
        J = compute_J_from_bases(bases, n)
        L = divide_by_x_plus_y_minus_1(J, n)
        ck = x_coeffs(J, n)
        dk = y_coeffs(J, n)
        lk = x_coeffs(L, n - 1)
        lm = y_coeffs(L, n - 1)

        # Exact t = 0 formulas
        # J(x, 0) = x^{n - r - l} (x - 1)^{r + l}
        j0 = eval_x_poly_at_y(ck, (0, 1))
        for k in range(n + 1):
            if k < n - r - l:
                exp = (0, 1)
            else:
                m = k - (n - r - l)
                sign = -1 if ((r + l - m) & 1) else 1
                exp = (sign * comb(r + l, m), 1)
            require(j0[k] == exp, f"{name} J(x,0) mismatch at k={k}: {j0[k]} != {exp}")

        # L'(x, 0) = x^{n - r - l} (x - 1)^{r + l - 1}
        l0 = eval_x_poly_at_y(lk, (0, 1))
        for k in range(n):
            if k < n - r - l:
                exp = (0, 1)
            else:
                m = k - (n - r - l)
                sign = -1 if ((r + l - 1 - m) & 1) else 1
                exp = (sign * comb(r + l - 1, m), 1)
            require(l0[k] == exp, f"{name} L'(x,0) mismatch at k={k}")

        # Dual J(0, y) = y^{r - c} (y - 1)^{n - r + c}
        jd0 = eval_x_poly_at_y(dk, (0, 1))
        for k in range(n + 1):
            if k < r - c:
                exp = (0, 1)
            else:
                m = k - (r - c)
                sign = -1 if ((n - r + c - m) & 1) else 1
                exp = (sign * comb(n - r + c, m), 1)
            require(jd0[k] == exp, f"{name} J(0,y) mismatch at k={k}")

        # Strict sign alternation and interpolation for all t < 0
        for t in neg_ts:
            vals_j = eval_x_poly_at_y(ck, t)
            vals_l = eval_x_poly_at_y(lk, t)
            vals_jd = eval_x_poly_at_y(dk, t)
            vals_ld = eval_x_poly_at_y(lm, t)
            require(is_interpolating_rat(vals_j), f"{name} J not interp at {t}")
            require(is_interpolating_rat(vals_l), f"{name} L' not interp at {t}")
            require(is_interpolating_rat(vals_jd), f"{name} dual J not interp at {t}")
            require(is_interpolating_rat(vals_ld), f"{name} dual L' not interp at {t}")
            for k, v in enumerate(vals_j):
                if v[0] != 0:
                    exp_sign = -1 if ((n - k) & 1) else 1
                    require((v[0] > 0 and exp_sign == 1) or (v[0] < 0 and exp_sign == -1))
            for k, v in enumerate(vals_l):
                if v[0] != 0:
                    exp_sign = -1 if ((n - 1 - k) & 1) else 1
                    require((v[0] > 0 and exp_sign == 1) or (v[0] < 0 and exp_sign == -1))

        # Positive t >= 1 interpolation for L'
        for t in pos_ts:
            require(is_interpolating_rat(eval_x_poly_at_y(lk, t)))
            require(is_interpolating_rat(eval_x_poly_at_y(lm, t)))

    # Closed form of U_{r, n} and rational failure for J and L' (brute-force verified up to n = 7)
    for n in range(2, 8):
        for r in range(1, n):
            J_cf = J_uniform_closed_form(r, n)
            J_bf = compute_J_from_bases(uniform_matroid_bases(r, n), n)
            require(J_cf == J_bf, f"U_{{{r},{n}}} closed form mismatch")
            ck = x_coeffs(J_cf, n)
            t = rat(r, n)
            require(not is_interpolating_rat(eval_x_poly_at_y(ck, t)))
            if r >= 2:
                L_cf = divide_by_x_plus_y_minus_1(J_cf, n)
                lk = x_coeffs(L_cf, n - 1)
                t_l = rat(r - 1, n - 1)
                require(not is_interpolating_rat(eval_x_poly_at_y(lk, t_l)))
            if n - r >= 2:
                L_cf = divide_by_x_plus_y_minus_1(J_cf, n)
                lm = y_coeffs(L_cf, n - 1)
                t_ld = rat(n - r - 1, n - 1)
                require(not is_interpolating_rat(eval_x_poly_at_y(lm, t_ld)))

    # Verify simple 2-edge-connected graphic matroid construction for all reduced p/q in (0, 1), q <= 20
    simple_graph_checked = 0
    for q in range(2, 21):
        for p in range(1, q):
            if igcd(p, q) != 1:
                continue
            k = 2 * q
            r = k * p
            m = k * q
            max_edges = (r + 1) * r // 2
            require(r + 1 < m <= max_edges)
            # Construct explicit simple 2-edge-connected graph on r+1 vertices with m edges:
            # spanning cycle C_{r+1} plus m - (r + 1) distinct chords
            edges = [(i, i + 1) for i in range(r)] + [(0, r)]
            edge_set = set(edges)
            extra_needed = m - (r + 1)
            for u in range(r + 1):
                if extra_needed == 0:
                    break
                for v in range(u + 2, r + 1):
                    if (u, v) not in edge_set:
                        edges.append((u, v))
                        edge_set.add((u, v))
                        extra_needed -= 1
                        if extra_needed == 0:
                            break
            require(len(edges) == m and len(edge_set) == m)
            simple_graph_checked += 1

    # Also verify small simple 2-edge-connected graphs directly by spanning-tree activity enumeration
    for (gname, nv, edges, t_rat) in [
        ("C_3", 3, [(0, 1), (1, 2), (0, 2)], rat(2, 3)),
        ("C_4", 4, [(0, 1), (1, 2), (2, 3), (0, 3)], rat(3, 4)),
        ("K_4-e", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)], rat(3, 5)),
        ("K_4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], rat(1, 2)),
    ]:
        bases = graph_matroid_bases(nv, edges)
        J = compute_J_from_bases(bases, len(edges))
        ck = x_coeffs(J, len(edges))
        dk = y_coeffs(J, len(edges))
        require(not is_interpolating_rat(eval_x_poly_at_y(ck, t_rat)), f"{gname} J(x,t) interp at {t_rat}")
        t_dual = rsub((1, 1), t_rat)
        require(not is_interpolating_rat(eval_x_poly_at_y(dk, t_dual)), f"{gname} J(t,y) interp at {t_dual}")

    print(f"CHECK 2 PASS: Verified Theorem 1.3 across {len(test_matroids)} matroids, U_{{r,n}} closed form (n<=7 brute-force), and {simple_graph_checked} simple 2-edge-connected graphs.")


def check_3_hypergraphical_rational_locus():
    """Check 3: Verify Theorem 1.4 (simple connected hypergraphs H_1 and H_2 + loop identity)."""
    h1_checked = 0
    h1_activity_checked = 0
    for q in range(1, 6):
        for r in range(1, 7):
            if igcd(r, q) != 1:
                continue
            if q == 1:
                qp, rp = 2, 2 * r
            else:
                qp, rp = q, r
            n = qp
            if rp <= n - 2:
                num_v = n + 1
                edges = [frozenset([0, i, n]) for i in range(1, rp + 1)] + [
                    frozenset([0, i]) for i in range(rp + 1, n + 1)
                ]
            else:
                num_v = rp + 2
                edges = [
                    frozenset(range(rp + 2)),
                    frozenset(range(rp - n + 3)),
                ] + [frozenset([0, rp - n + i]) for i in range(3, n + 1)]
            # Verify simple (pairwise distinct, all size >= 2) and connected
            require(len(edges) == n and len(set(edges)) == n)
            require(all(len(e) >= 2 for e in edges))
            require(is_hypergraph_connected(num_v, edges))
            f = hypergraph_rank_fn(edges)
            full = (1 << n) - 1
            S = sum(f[1 << i] for i in range(n)) - f[full]
            require(S == rp, f"H1({r},{q}): S={S} != {rp}")
            h1_checked += 1

            # Direct activity verification on manageable instances
            if n <= 4 and rp <= 4:
                bases = bases_from_rank_fn(f, n)
                J = compute_J_from_bases(bases, n)
                ck = x_coeffs(J, n)
                t = rat(q - r, q)
                require(not is_interpolating_rat(eval_x_poly_at_y(ck, t)))
                h1_activity_checked += 1

    # Verify H_2(r, q) for dual J(t, y) (simple connected, H_2 - e connected for every e)
    # Explicitly construct and verify 2-edge-connectivity for ALL 19 reduced pairs (1 <= q, r <= 5)
    h2_checked = 0
    for q in range(1, 6):
        for r in range(1, 6):
            if igcd(r, q) != 1:
                continue
            k = q + 2
            d = k * r
            n = k * q
            num_v = d + 1
            # Verify inequality n <= 2^(d+1) - (d+2)
            require(n <= (1 << (d + 1)) - (d + 2))
            V = frozenset(range(num_v))
            edges = [V, V - {0}, V - {1}]
            seen = set(edges)
            # Add distinct subsets of size 2 first, then size 3 if needed
            for u in range(num_v):
                if len(edges) == n:
                    break
                for v in range(u + 1, num_v):
                    e = frozenset([u, v])
                    if e not in seen:
                        seen.add(e)
                        edges.append(e)
                        if len(edges) == n:
                            break
            if len(edges) < n:
                for u in range(num_v):
                    if len(edges) == n:
                        break
                    for v in range(u + 1, num_v):
                        if len(edges) == n:
                            break
                        for w in range(v + 1, num_v):
                            e = frozenset([u, v, w])
                            if e not in seen:
                                seen.add(e)
                                edges.append(e)
                                if len(edges) == n:
                                    break
            require(len(edges) == n and len(set(edges)) == n)
            require(all(len(e) >= 2 for e in edges))
            require(is_hypergraph_connected(num_v, edges))
            for i in range(n):
                sub = edges[:i] + edges[i + 1:]
                require(is_hypergraph_connected(num_v, sub))
            if n <= 3 and d <= 6:
                f2 = hypergraph_rank_fn(edges)
                full2 = (1 << n) - 1
                S_star2 = sum(f2[full2 ^ (1 << i)] for i in range(n)) - (n - 1) * f2[full2]
                require(S_star2 == d)
                b2 = bases_from_rank_fn(f2, n)
                J2 = compute_J_from_bases(b2, n)
                dk2 = y_coeffs(J2, n)
                require(not is_interpolating_rat(eval_x_poly_at_y(dk2, rat(q - r, q))))
            h2_checked += 1

    # Verify direct dual J_{Delta_{n, d}}(1 - d/n, y) non-interpolation
    delta_dual_checked = 0
    for n in range(2, 6):
        for d in range(1, 7):
            J = J_simplex_closed_form(n, d)
            dk = y_coeffs(J, n)
            t = rat(n - d, n)
            require(not is_interpolating_rat(eval_x_poly_at_y(dk, t)))
            delta_dual_checked += 1

    # Verify loop extension identity L'_{P + P_0}(x, y) == J_P(x, y)
    for bases, n in [
        (box_bases([2, 2], 2), 2),
        (box_bases([2, 2, 1], 3), 3),
        (uniform_matroid_bases(2, 4), 4),
    ]:
        J_P = compute_J_from_bases(bases, n)
        bases_plus = [b + (0,) for b in bases]
        J_plus = compute_J_from_bases(bases_plus, n + 1)
        L_plus = divide_by_x_plus_y_minus_1(J_plus, n + 1)
        require(L_plus == J_P)

    print(
        f"CHECK 3 PASS: Verified Theorem 1.4 ({h1_checked} H_1 hypergraphs, {h1_activity_checked} full activity checks, "
        f"{h2_checked} H_2 dual hypergraphs, {delta_dual_checked} Delta_{{n,d}} dual checks, loop-extension L' identity)."
    )


def check_4_simplex_algebraic_degrees_and_negative_irrationals():
    """Check 4: Verify Theorem 1.5(a)-(b) and Proposition 6.1 on Delta_{n, d}, Delta_{n, n-1}, and Delta_{3, p}."""
    # Exact closed form vs brute-force activity enumeration
    bf_checked = 0
    for n in range(2, 6):
        for d in range(1, 6):
            if n == 5 and d >= 4:
                continue
            J_cf = J_simplex_closed_form(n, d)
            J_bf = compute_J_from_bases(box_bases([d] * n, d), n)
            require(J_cf == J_bf, f"Delta_{{{n},{d}}} closed form mismatch")
            bf_checked += 1

    # Verify [x^0] = y^{n-1}(y-1) and [x^1] = n y^{n-1} - (n-1) for Delta_{n, n-1}, n = 2..12
    for n in range(2, 13):
        J = J_simplex_closed_form(n, n - 1)
        ck = x_coeffs(J, n)
        require(ck[0] == {n: 1, n - 1: -1}, f"Delta_{{{n},{n-1}}} c_0 mismatch")
        require(ck[1] == {n - 1: n, 0: -(n - 1)}, f"Delta_{{{n},{n-1}}} c_1 mismatch")
        require(ck[n] == {0: 1})

    # Verify exact closed form of Delta_{3, d} for d = 1..25 and negative quadratic irrationals for primes p
    for d in range(1, 26):
        J = J_simplex_closed_form(3, d)
        ck = x_coeffs(J, 3)
        require(ck[3] == {0: 1})
        exp_c2 = {1: 3}
        if 2 * d - 3 != 0:
            exp_c2[0] = 2 * d - 3
        require(ck[2] == exp_c2)
        c1_const = (d - 1) * (d - 6) // 2
        exp_c1 = {2: 3}
        if 3 * (d - 2) != 0:
            exp_c1[1] = 3 * (d - 2)
        if c1_const != 0:
            exp_c1[0] = c1_const
        require(ck[1] == exp_c1, f"Delta_{{3,{d}}} c_1={ck[1]} != {exp_c1}")
        # q_0(y) = y^2 + (d-2)y + C(d-1, 2)
        q0 = {2: 1}
        if d - 2 != 0:
            q0[1] = d - 2
        if comb(d - 1, 2) != 0:
            q0[0] = comb(d - 1, 2)
        exp_c0 = poly_mul_uni({1: 1, 0: -1}, q0)
        require(ck[0] == exp_c0)
        # Exact discriminant check: (3(d-2))^2 - 4*3*c1_const = 3*d*(d+2)
        disc = 9 * (d - 2) * (d - 2) - 12 * c1_const
        require(disc == 3 * d * (d + 2))
        # Exact remainder check: c_1(y) - 3*q_0(y) = -d*(d-1)
        diff = poly_add_uni(ck[1], {k: -3 * v for k, v in q0.items()})
        exp_diff = {} if d == 1 else {0: -d * (d - 1)}
        require(diff == exp_diff)

    # Exact rational brackets proving t_p^- < -p/2 for primes p in {5, 7, 11, 13, 17, 19, 23}
    primes = [5, 7, 11, 13, 17, 19, 23]
    for p in primes:
        c1 = {2: 3, 1: 3 * (p - 2), 0: (p - 1) * (p - 6) // 2}
        # Evaluate at -p and -p/2: c1(-p/2) = 3p^2/4 - 3p(p-2)/2 + (p-1)(p-6)/2
        # = (-p^2 - 2p + 12)/4 < 0 for p >= 5; c1(-p) = 3p^2 - 3p(p-2) + (p-1)(p-6)/2 > 0
        s_lo = poly_sign_uni_rat(c1, rat(-p, 1))
        s_hi = poly_sign_uni_rat(c1, rat(-p, 2))
        require(s_lo == 1 and s_hi == -1, f"Bracket failed for p={p}")
        # Check v_p(3p(p+2)) == 1 so discriminant is non-square
        disc = 3 * p * (p + 2)
        require(disc % p == 0 and disc % (p * p) != 0)

    print(f"CHECK 4 PASS: Verified Theorem 1.5(a)-(b) ({bf_checked} Delta_{{n,d}} activity checks, Delta_{{n,n-1}} for n<=12, Delta_{{3,d}} for d<=25, {len(primes)} prime negative quadratic brackets).")


def check_5_matroid_eisenstein_and_legendre():
    """Check 5: Verify Theorem 1.5(c) and Proposition 6.2 (Eisenstein P_{p, r}(y) + shifted Legendre P_m(2y-1))."""
    # Eisenstein polynomials P_{p, r}(y)
    eisenstein_count = 0
    for p in [3, 5, 7, 11, 13]:
        for r in range(1, p - 1, 2):
            J = J_uniform_closed_form(r, p)
            ck = x_coeffs(J, p)
            P_pr = ck[p - r]
            expected = {j: ((-1) if ((r - j) & 1) else 1) * comb(p, j) for j in range(r + 1)}
            require(P_pr == expected, f"P_{{{p},{r}}} mismatch")
            # Eisenstein divisibility on Q_{p,r}(z)
            for j in range(1, r + 1):
                require(comb(p, j) % p == 0)
            require(comb(p, r) % (p * p) != 0)
            # Endpoint signs: P(0) = -1 < 0, P(1) = C(p-1, r) > 0
            require(poly_eval_uni_rat(P_pr, (0, 1)) == (-1, 1))
            require(poly_eval_uni_rat(P_pr, (1, 1)) == (comb(p - 1, r), 1))
            require(poly_sign_uni_rat(P_pr, (0, 1)) == -1)
            require(poly_sign_uni_rat(P_pr, (1, 1)) == 1)
            eisenstein_count += 1

    # Shifted Legendre polynomials [x^m] J_{U_{1,2}^m}(x, y) == P_m(2y - 1)
    U12 = compute_J_from_bases(uniform_matroid_bases(1, 2), 2)
    cur = {(0, 0): 1}
    for m in range(1, 13):
        cur = poly_mul_biv(cur, U12)
        ck = x_coeffs(cur, 2 * m)
        P_m = shifted_legendre_poly(m)
        require(ck[m] == P_m, f"Shifted Legendre mismatch at m={m}")
        require(ck[2 * m] == {0: 1})
        # Constant term is y^m (y - 1)^m
        ym = {m: 1}
        ym1 = {1: 1, 0: -1}
        exp_c0 = ym
        for _ in range(m):
            exp_c0 = poly_mul_uni(exp_c0, ym1)
        require(ck[0] == exp_c0)

        # Isolate all m simple real roots in (0, 1) via rational grid for m <= 8
        if m <= 8:
            grid = 200
            changes = 0
            prev = poly_sign_uni_rat(P_m, rat(0, grid))
            for k in range(1, grid + 1):
                s = poly_sign_uni_rat(P_m, rat(k, grid))
                if s == 0:
                    # Exact rational root (e.g. y = 1/2 for odd m)
                    changes += 1
                    prev = 0
                else:
                    if prev != 0 and s != prev:
                        changes += 1
                    prev = s
            require(changes == m, f"Expected {m} roots in (0,1) for P_{m}(2y-1), found {changes}")

    print(f"CHECK 5 PASS: Verified Theorem 1.5(c) ({eisenstein_count} Eisenstein odd-degree polynomials + shifted Legendre P_m(2y-1) for m<=12).")


def check_6_galois_obstruction_and_separation():
    """Check 6: Verify Theorem 1.2, Theorem 1.3(b), and Theorem 1.6 Galois obstructions and separation."""
    # Forbidden for ALL polymatroids: 1 - sqrt(2) (y^2 - 2y - 1), 2 - sqrt(3) (y^2 - 4y + 1), -sqrt(2) (y^2 - 2)
    all_poly_forbidden = [
        ("1-sqrt(2)", {2: 1, 1: -2, 0: -1}),
        ("2-sqrt(3)", {2: 1, 1: -4, 0: 1}),
        ("-sqrt(2)", {2: 1, 0: -2}),
    ]
    # Forbidden for ALL matroids (conjugate in (-infty, 0)), yet realised by Delta_{3,3} & Delta_{3,2}:
    matroid_forbidden = [
        ("(sqrt(5)-1)/2", {2: 1, 1: 1, 0: -1}),
        ("sqrt(2/3)", {2: 3, 0: -2}),
    ]

    # Verify Delta_{3,3} fails at (sqrt(5)-1)/2 and Delta_{3,2} fails at sqrt(2/3)
    ck_33 = x_coeffs(J_simplex_closed_form(3, 3), 3)
    ck_32 = x_coeffs(J_simplex_closed_form(3, 2), 3)
    require(poly_divides_Z({2: 1, 1: 1, 0: -1}, ck_33[1]))
    require(not poly_divides_Z({2: 1, 1: 1, 0: -1}, ck_33[0]))
    require(poly_divides_Z({2: 3, 0: -2}, ck_32[1]))
    require(not poly_divides_Z({2: 3, 0: -2}, ck_32[0]))

    # Verify none of all_poly_forbidden divide any nonzero x- or y-coefficient polynomial of test polymatroids
    poly_suite = [
        (J_simplex_closed_form(n, d), n) for n in range(2, 6) for d in range(1, 5)
    ] + [
        (compute_J_from_bases(box_bases([2, 2, 1], 3), 3), 3),
        (compute_J_from_bases(box_bases([3, 2, 1], 4), 3), 3),
    ]
    for J, n in poly_suite:
        ck = x_coeffs(J, n)
        dk = y_coeffs(J, n)
        L = divide_by_x_plus_y_minus_1(J, n)
        lk = x_coeffs(L, n - 1)
        lm = y_coeffs(L, n - 1)
        for name, mpoly in all_poly_forbidden:
            for c in ck + dk:
                if c:
                    require(not poly_divides_Z(mpoly, c), f"{name} divided J coeff!")
            for c in lk + lm:
                if c:
                    require(not poly_divides_Z(mpoly, c), f"{name} divided L' coeff!")

    # Verify none of matroid_forbidden divide any nonzero x- or y-coefficient polynomial of test matroids
    mat_suite = [
        (J_uniform_closed_form(r, n), n) for n in range(2, 8) for r in range(1, n)
    ] + [
        (compute_J_from_bases(graph_matroid_bases(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]), 6), 6),
    ]
    for J, n in mat_suite:
        ck = x_coeffs(J, n)
        dk = y_coeffs(J, n)
        L = divide_by_x_plus_y_minus_1(J, n)
        lk = x_coeffs(L, n - 1)
        lm = y_coeffs(L, n - 1)
        for name, mpoly in matroid_forbidden:
            for c in ck + dk:
                if c:
                    require(not poly_divides_Z(mpoly, c), f"{name} divided matroid J coeff!")
            for c in lk + lm:
                if c:
                    require(not poly_divides_Z(mpoly, c), f"{name} divided matroid L' coeff!")

    print("CHECK 6 PASS: Verified Galois-conjugate obstructions and matroid-vs-polymatroid irrational separation.")


def main():
    check_1_high_order_coefficients_and_obstruction()
    check_2_matroid_dichotomy()
    check_3_hypergraphical_rational_locus()
    check_4_simplex_algebraic_degrees_and_negative_irrationals()
    check_5_matroid_eisenstein_and_legendre()
    check_6_galois_obstruction_and_separation()
    print("ALL 6 VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
