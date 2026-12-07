"""Exact verification suite for equivariant triangulations and H*-polynomials of hypersimplices.

Verifies all computational claims in PAPER.md addressing Conjecture 6.3 and
Question 6.4 of Clarke and Kolbl (Forum Math. Sigma 13, 2025, e178):
  - Suite 1: Exact Lam-Postnikov alcove triangulation T_{k,n} and full
             permutation symmetry group Aut_{S_n}(T_{k,n}) for small (k,n).
  - Suite 2: Exact dihedral reflection identity w(tau . D) = s(D) - w(D),
             dihedral DOSP character equality for k in {2, n-2}, explicit
             non-invariance witnesses for 3 <= k <= n-3, fixed-point mismatch
             at (3,6) and (3,7), and even-n diagonal vs. H*_1 discrepancy.
  - Suite 3: Complete subgroup classification of S_4 (30 subgroups) and S_5
             (156 subgroups) under the stabilizer-pair obstruction, plus
             verification of Stapledon's Conjecture 12.4 on all passing classes.
  - Suite 4: Exact integer regularity and unimodularity of the explicit
             C_2^{floor(n/2)}-invariant pulling triangulation of Delta_{2,n}
             for n = 4..8 via exact Bareiss elimination.
  - Suite 5: Exact irreducible decomposition of H*_1(Delta_{2,n}; C_2^{floor(n/2)}),
             explicit permutation decompositions for n = 0 (mod 4) and odd n,
             and exhaustive non-permutation proof for n = 6 plus weight-<=2
             subspace structure in F_2^r.
  - Suite 6: Exact equivariant H*(Delta_{k,n}; D_{2n}) computation for
             (3,6), (3,7), (3,8), (4,7), (4,8), checking positive trivial
             multiplicities and permutation-character decompositions.

Uses exact integer arithmetic only (no floats, no assertions, stdlib itertools
only).
"""

import itertools


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION FAILED: " + msg)


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def invert_perm(p):
    res = [0] * len(p)
    for i, v in enumerate(p):
        res[v] = i
    return tuple(res)


def cycle_lengths(perm):
    n = len(perm)
    vis = [False] * n
    lens = []
    for i in range(n):
        if not vis[i]:
            c = 0
            x = i
            while not vis[x]:
                vis[x] = True
                x = perm[x]
                c += 1
            lens.append(c)
    lens.sort()
    return tuple(lens)


def bareiss_det_and_solve(mat, rhs=None):
    """Exact integer Bareiss determinant; if rhs is given, solves unimodular system."""
    n = len(mat)
    if rhs is None:
        a = [row[:] for row in mat]
        ncols = n
    else:
        a = [row[:] + [rhs[i]] for i, row in enumerate(mat)]
        ncols = n + 1
    prev = 1
    sign = 1
    for k in range(n):
        piv_r = None
        for r in range(k, n):
            if a[r][k] != 0:
                piv_r = r
                break
        if piv_r is None:
            return (0, None)
        if piv_r != k:
            a[k], a[piv_r] = a[piv_r], a[k]
            sign = -sign
        piv = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, ncols):
                num = a[i][j] * piv - a[i][k] * a[k][j]
                require(num % prev == 0, "Bareiss non-exact division")
                a[i][j] = num // prev
            a[i][k] = 0
        prev = piv
    det = sign * a[n - 1][n - 1]
    if rhs is None:
        return (det, None)
    require(abs(det) == 1, f"expected unimodular matrix, got det={det}")
    sol = [0] * n
    for i in range(n - 1, -1, -1):
        rem = a[i][n]
        for j in range(i + 1, n):
            rem -= a[i][j] * sol[j]
        require(rem % a[i][i] == 0, "non-exact back-substitution")
        sol[i] = rem // a[i][i]
    for i in range(n):
        lhs = 0
        for j in range(n):
            lhs += mat[i][j] * sol[j]
        require(lhs == rhs[i], "solution verification failed")
    return (det, sol)


def count_fixed_lattice_points(k, clens, d):
    target = d * k
    dp = [0] * (target + 1)
    dp[0] = 1
    for length in clens:
        ndp = [0] * (target + 1)
        for s in range(target + 1):
            ways = dp[s]
            if ways:
                max_v = (target - s) // length
                if max_v > d:
                    max_v = d
                for v in range(max_v + 1):
                    ndp[s + length * v] += ways
        dp = ndp
    return dp[target]


def compute_hstar_at_cycle_type(k, n, clens):
    ehrhart = [count_fixed_lattice_points(k, clens, d) for d in range(n + 1)]
    hstar = ehrhart[:]
    for length in clens:
        nh = [0] * (n + 1)
        for i in range(n + 1):
            nh[i] += hstar[i]
            if i + length <= n:
                nh[i + length] -= hstar[i]
        hstar = nh
    require(hstar[n] == 0, f"H* degree >= n for k={k}, n={n}, clens={clens}")
    return hstar[:n]


def dihedral_elements(n):
    elems = []
    for r in range(n):
        elems.append(tuple((i + r) % n for i in range(n)))
        elems.append(tuple((n - 1 - i + r) % n for i in range(n)))
    return elems


def alcove_triangulation(k, n):
    simplices = set()
    for w in itertools.permutations(range(1, n)):
        pos = {val: idx for idx, val in enumerate(w)}
        wraps = [0] * n
        for i in range(2, n):
            if pos[i] < pos[i - 1]:
                wraps[i - 1] = 1
        wraps[n - 1] = 1
        if sum(wraps) != k:
            continue
        verts = []
        for r in range(n):
            y = [0] * (n + 1)
            for j in range(r, n - 1):
                y[w[j]] = 1
            x = [y[i] - y[i - 1] + wraps[i - 1] for i in range(1, n + 1)]
            require(all(val in (0, 1) for val in x) and sum(x) == k, "bad alcove vertex")
            kset = tuple(idx for idx, val in enumerate(x) if val == 1)
            verts.append(kset)
        simplices.add(tuple(sorted(verts)))
    return simplices


def suite1_alcove_symmetry():
    expected_counts = {
        (1, 4): (1, 24),
        (2, 4): (4, 8),
        (3, 4): (1, 24),
        (2, 5): (11, 10),
        (3, 5): (11, 10),
        (2, 6): (26, 12),
        (3, 6): (66, 12),
    }
    for (k, n), (exp_simps, exp_aut) in expected_counts.items():
        tri = alcove_triangulation(k, n)
        require(len(tri) == exp_simps, f"alcove simplex count mismatch at ({k},{n})")
        for simp in tri:
            require(len(simp) == n, "alcove simplex wrong vertex count")
            mat = [[1] + [1 if j in v else 0 for j in range(n - 1)] for v in simp]
            det, _ = bareiss_det_and_solve(mat)
            require(abs(det) == 1, f"non-unimodular alcove simplex at ({k},{n})")
        if (k, n) == (2, 4):
            ck_ex62 = {
                tuple(sorted(((0, 1), (0, 2), (0, 3), (1, 3)))),
                tuple(sorted(((1, 2), (1, 3), (0, 1), (0, 2)))),
                tuple(sorted(((2, 3), (0, 2), (1, 2), (1, 3)))),
                tuple(sorted(((0, 3), (1, 3), (2, 3), (0, 2)))),
            }
            require(tri == ck_ex62, "alcove T_{2,4} does not match Example 6.2")
        aut = set()
        for p in itertools.permutations(range(n)):
            ok = True
            for simp in tri:
                psimp = tuple(sorted(tuple(sorted(p[x] for x in v)) for v in simp))
                if psimp not in tri:
                    ok = False
                    break
            if ok:
                aut.add(p)
        require(len(aut) == exp_aut, f"Aut size mismatch at ({k},{n}): {len(aut)}")
        if 2 <= k <= n - 2:
            require(aut == set(dihedral_elements(n)), f"Aut != D_{{2n}} at ({k},{n})")
        else:
            require(len(aut) == len(list(itertools.permutations(range(n)))), "Aut != S_n at boundary")
    print(
        "SUITE 1 (Theorem 1 alcove symmetry & maximality): PASS "
        "(7 grids: boundary S_4 at k=1,3; exact D_{2n} at (2,4),(2,5),(3,5),(2,6),(3,6))"
    )


def enumerate_hypersimplicial_dosps(k, n):
    dosps = []
    for rest in itertools.product(range(k), repeat=n - 1):
        f = (0,) + rest
        fibers = {}
        for i, v in enumerate(f):
            fibers.setdefault(v, []).append(i)
        vals = sorted(fibers.keys())
        r = len(vals)
        ok = True
        for idx, v in enumerate(vals):
            nxt = vals[(idx + 1) % r]
            gap = (nxt - v) % k
            if gap == 0:
                gap = k
            if len(fibers[v]) <= gap:
                ok = False
                break
        if ok:
            w_sum = 0
            s_cnt = 0
            for i in range(n):
                diff = (f[(i + 1) % n] - f[i]) % k
                w_sum += diff
                if diff != 0:
                    s_cnt += 1
            require(w_sum % k == 0, "winding sum not divisible by k")
            dosps.append((f, w_sum // k, s_cnt))
    return dosps


def suite2_dihedral_dosp_classification():
    # 1. Exact reflection identity w(tau . D) = s(D) - w(D) on all hypersimplicial DOSPs
    checked_dosps = 0
    for k, n in ((2, 4), (2, 5), (2, 6), (3, 5), (3, 6), (3, 7), (4, 6), (4, 7)):
        dosps = enumerate_hypersimplicial_dosps(k, n)
        b_perm = tuple(n - 1 - i for i in range(n))
        ab_perm = tuple((n - i) % n for i in range(n))
        for tau in (b_perm, ab_perm):
            for f, w, s_cnt in dosps:
                tf = tuple(f[tau[i]] for i in range(n))
                tw_sum = sum((tf[(i + 1) % n] - tf[i]) % k for i in range(n))
                require(tw_sum % k == 0, "reflected winding sum not divisible by k")
                require(tw_sum // k == s_cnt - w, f"reflection identity failed at ({k},{n})")
        checked_dosps += len(dosps)

    # 2. Positive dihedral DOSP character equality for k=2 (n=4..8) and k=n-2 (n=5..7)
    positive_cases = [(2, 4), (2, 5), (2, 6), (2, 7), (2, 8), (3, 5), (4, 6), (5, 7)]
    for k, n in positive_cases:
        dosps = enumerate_hypersimplicial_dosps(k, n)
        d2n = dihedral_elements(n)
        cache = {}
        for g in d2n:
            ct = cycle_lengths(g)
            if ct not in cache:
                cache[ct] = compute_hstar_at_cycle_type(k, n, ct)
            h_g = cache[ct]
            fixed_by_w = [0] * n
            for f, w, _ in dosps:
                gf = tuple(f[g[i]] for i in range(n))
                shift = (gf[0] - f[0]) % k
                if all((gf[i] - f[i]) % k == shift for i in range(n)):
                    fixed_by_w[w] += 1
            require(fixed_by_w == h_g, f"D_{{2n}} DOSP mismatch at ({k},{n}), g={g}")

    # 3. Explicit winding-number non-invariance witness for all 6 <= n <= 12, 3 <= k <= n-3
    witness_pairs = 0
    for n in range(6, 13):
        b_perm = tuple(n - 1 - i for i in range(n))
        for k in range(3, n - 2):
            # L1 = {0,1} (l1=1), L2 = {2,3} (l2=1), L3 = {4..n-1} (l3=k-2)
            require(2 > 1 and (n - 4) > (k - 2), "witness not hypersimplicial")
            f = [0, 0, 1, 1] + [2] * (n - 4)
            w_orig = sum((f[(i + 1) % n] - f[i]) % k for i in range(n)) // k
            bf = [f[b_perm[i]] for i in range(n)]
            w_ref = sum((bf[(i + 1) % n] - bf[i]) % k for i in range(n)) // k
            require(w_orig == 1 and w_ref == 2, f"witness winding mismatch at ({k},{n})")
            witness_pairs += 1

    # 4. Fixed-point polynomial mismatch at (3,6) and (3,7)
    for k, n, exp_h_b, exp_nat_b in (
        (3, 6, [1, 0, 4, 0, 1, 0], [1, 2, 3, 0, 0, 0]),
        (3, 7, [1, 2, 7, 3, 3, 0, 0], [1, 3, 6, 6, 0, 0, 0]),
    ):
        b_perm = tuple(n - 1 - i for i in range(n))
        h_b = compute_hstar_at_cycle_type(k, n, cycle_lengths(b_perm))
        require(h_b == exp_h_b, f"H*(b) mismatch at ({k},{n})")
        dosps = enumerate_hypersimplicial_dosps(k, n)
        nat_b = [0] * n
        for f, w, _ in dosps:
            bf = tuple(f[b_perm[i]] for i in range(n))
            shift = (bf[0] - f[0]) % k
            if all((bf[i] - f[i]) % k == shift for i in range(n)):
                nat_b[w] += 1
        require(nat_b == exp_nat_b, f"nat_fixed(b) mismatch at ({k},{n})")

    # 5. Even-n diagonal vs. H*_1(Delta_{2,n}; D_{2n}) reflection-class discrepancy
    for n in (4, 6, 8, 10):
        r = n // 2
        b_perm = tuple(n - 1 - i for i in range(n))
        ab_perm = tuple((n - i) % n for i in range(n))
        diags = [
            (i, j)
            for i, j in itertools.combinations(range(n), 2)
            if (j - i) % n not in (1, n - 1)
        ]
        diag_b = sum(1 for i, j in diags if tuple(sorted((b_perm[i], b_perm[j]))) == (i, j))
        diag_ab = sum(1 for i, j in diags if tuple(sorted((ab_perm[i], ab_perm[j]))) == (i, j))
        h1_b = compute_hstar_at_cycle_type(2, n, cycle_lengths(b_perm))[1]
        h1_ab = compute_hstar_at_cycle_type(2, n, cycle_lengths(ab_perm))[1]
        require(diag_b == r - 2 and h1_b == r, f"even-n b diagonal discrepancy mismatch at n={n}")
        require(diag_ab == r and h1_ab == r - 2, f"even-n ab diagonal discrepancy mismatch at n={n}")

    print(
        f"SUITE 2 (Theorem 2 dihedral DOSPs & discrepancy): PASS "
        f"(identity on {checked_dosps} DOSPs, 8 positive cases, {witness_pairs} witnesses, even-n checks)"
    )


def enumerate_conjugacy_classes_subgroups(n):
    sn = list(itertools.permutations(range(n)))
    inv_map = {p: invert_perm(p) for p in sn}
    id_p = tuple(range(n))

    def close_with(sub, g):
        s = set(sub)
        q = [g]
        while q:
            x = q.pop()
            if x in s:
                continue
            s.add(x)
            for h in list(s):
                y = compose(h, x)
                if y not in s:
                    q.append(y)
                z = compose(x, h)
                if z not in s:
                    q.append(z)
        return frozenset(s)

    seen_all = set()
    out = []
    start = frozenset([id_p])
    start_cls = {start}
    seen_all |= start_cls
    out.append((start, start_cls))
    queue = [start]
    head = 0
    while head < len(queue):
        sub = queue[head]
        head += 1
        for g in sn:
            if g in sub:
                continue
            nxt = close_with(sub, g)
            if nxt in seen_all:
                continue
            cls = {frozenset(compose(s, compose(h, inv_map[s])) for h in nxt) for s in sn}
            seen_all |= cls
            out.append((nxt, cls))
            queue.append(nxt)
    return out


def passes_stabilizer_pair(sub, n):
    for i in range(n):
        gi = [g for g in sub if g[i] == i]
        others = [x for x in range(n) if x != i]
        found = False
        for a, b in itertools.combinations(others, 2):
            pair = {a, b}
            if all({g[a], g[b]} == pair for g in gi):
                found = True
                break
        if not found:
            return False
    return True


def suite3_stabilizer_obstruction_s4_s5():
    expected = {
        4: (11, 30, 7, [(8, 3)]),
        5: (19, 156, 6, [(4, 15), (10, 6)]),
    }
    for n, (exp_cls, exp_total, exp_pass, exp_max) in expected.items():
        classes = enumerate_conjugacy_classes_subgroups(n)
        total_subs = sum(len(cls) for _, cls in classes)
        require(len(classes) == exp_cls and total_subs == exp_total, f"S_{n} subgroup count mismatch")
        passing = [(sub, cls) for sub, cls in classes if passes_stabilizer_pair(sub, n)]
        require(len(passing) == exp_pass, f"S_{n} passing class count mismatch")
        maximal = []
        maximal_classes = []
        for sub, cls in passing:
            is_max = True
            for other, other_cls in passing:
                if len(other) > len(sub) and any(sub < cand for cand in other_cls):
                    is_max = False
                    break
            if is_max:
                maximal.append((len(sub), len(cls)))
                maximal_classes.append(cls)
        maximal.sort()
        require(maximal == exp_max, f"S_{n} maximal passing classes mismatch: {maximal}")
        d2n_sub = frozenset(dihedral_elements(n))
        require(any(d2n_sub in cls for cls in maximal_classes), f"D_{{2n}} missing from maximal classes at n={n}")
        if n == 5:
            c2_2 = frozenset([
                (0, 1, 2, 3, 4),
                (1, 0, 2, 3, 4),
                (0, 1, 3, 2, 4),
                (1, 0, 3, 2, 4),
            ])
            require(any(c2_2 in cls for cls in maximal_classes), "C_2^2 missing from maximal classes at n=5")

        # Verify Stapledon Conjecture 12.4 (<H*_1, 1_G> >= 1) on every passing class
        for sub, _ in passing:
            triv_num = 0
            for g in sub:
                # rho_2(g) - rho_1(g)
                f1 = sum(1 for i in range(n) if g[i] == i)
                f2 = sum(
                    1
                    for a, b in itertools.combinations(range(n), 2)
                    if {g[a], g[b]} == {a, b}
                )
                triv_num += f2 - f1
            require(triv_num % len(sub) == 0 and triv_num // len(sub) >= 1, "triv mult < 1")
    print(
        "SUITE 3 (Theorem 3 S_4 & S_5 subgroup classification + Conj 12.4): PASS "
        "(S_4: 30 subs -> max D_8; S_5: 156 subs -> max D_10 and C_2^2)"
    )


def pull_triangulate_c2r(subset, n):
    subset = tuple(sorted(subset))
    if len(subset) == 3:
        return [tuple(itertools.combinations(subset, 2))]
    sset = set(subset)
    pull_v = None
    for t in range(n // 2):
        if (2 * t in sset) and (2 * t + 1 in sset):
            pull_v = (2 * t, 2 * t + 1)
            break
    if pull_v is None:
        pull_v = (subset[0], subset[1])
    a, b = pull_v
    simps = []
    for j in subset:
        if j == a or j == b:
            continue
        facet_v = [tuple(sorted((j, x))) for x in subset if x != j]
        simps.append(tuple(sorted(facet_v + [pull_v])))
    for drop in (a, b):
        sub = [x for x in subset if x != drop]
        for sub_simp in pull_triangulate_c2r(sub, n):
            simps.append(tuple(sorted(sub_simp + (pull_v,))))
    return simps


def build_c2r_height(n):
    r = n // 2
    m = (n + 1) // 2
    orbits = []
    for t in range(r):
        orbits.append([(2 * t, 2 * t + 1)])
    for p in range(m):
        for q in range(p + 1, m):
            bp = [2 * p, 2 * p + 1] if p < r else [n - 1]
            bq = [2 * q, 2 * q + 1] if q < r else [n - 1]
            orb = []
            for u in bp:
                for v in bq:
                    orb.append((u, v))
            orbits.append(orb)
    total_orbs = len(orbits)
    top_val = 1 << (2 * total_orbs)
    heights = {}
    for idx, orb in enumerate(orbits):
        wt = top_val - (1 << (2 * (total_orbs - 1 - idx)))
        for v in orb:
            heights[v] = wt
    return heights


def suite4_c2r_regular_unimodular_triangulation():
    total_simps = 0
    for n in range(4, 9):
        verts = list(itertools.combinations(range(n), 2))
        heights = build_c2r_height(n)
        simps = pull_triangulate_c2r(range(n), n)
        simp_set = set(simps)
        exp_vol = (1 << (n - 1)) - n
        require(len(simps) == len(simp_set) == exp_vol, f"wrong simplex count at n={n}")

        # Verify exact integer unimodularity AND strict lower-hull regularity for every simplex
        for simp in simps:
            sset = set(simp)
            mat = [[1] + [1 if j in v else 0 for j in range(n - 1)] for v in simp]
            rhs = [heights[v] for v in simp]
            _, sol = bareiss_det_and_solve(mat, rhs)
            for v in verts:
                val = sol[0]
                for j in v:
                    if j < n - 1:
                        val += sol[1 + j]
                if v in sset:
                    require(val == heights[v], f"hyperplane mismatch on vertex at n={n}")
                else:
                    require(heights[v] > val, f"not strict lower facet at n={n}")

        # Verify invariance under all r = floor(n/2) transposition generators of C_2^r
        for t in range(n // 2):
            for simp in simp_set:
                mapped = []
                for u, v in simp:
                    nu = 2 * t + 1 if u == 2 * t else (2 * t if u == 2 * t + 1 else u)
                    nv = 2 * t + 1 if v == 2 * t else (2 * t if v == 2 * t + 1 else v)
                    mapped.append((nu, nv) if nu < nv else (nv, nu))
                require(tuple(sorted(mapped)) in simp_set, f"not C_2^r invariant at n={n}, t={t}")
        total_simps += len(simps)
    print(
        f"SUITE 4 (Theorem 4 C_2^{{floor(n/2)}} regular unimodular triangulations): PASS "
        f"(n=4..8, {total_simps} unimodular lower-hull simplices verified)"
    )


def popcount(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def suite5_mod4_parity_perm_rep():
    # 1. Verify exact irreducible character decomposition against Stapledon Ehrhart for n=4..10
    for n in range(4, 11):
        r = n // 2
        s = n % 2
        size = 1 << r
        h1_vals = []
        ehrhart_cache = {}
        for mask in range(size):
            t = popcount(mask)
            clens = tuple([1] * (n - 2 * t) + [2] * t)
            if clens not in ehrhart_cache:
                ehrhart_cache[clens] = compute_hstar_at_cycle_type(2, n, clens)[1]
            h1_vals.append(ehrhart_cache[clens])

        for v in range(size):
            inner = 0
            for mask in range(size):
                sgn = 1 if (popcount(mask & v) % 2 == 0) else -1
                inner += sgn * h1_vals[mask]
            require(inner % size == 0, "non-integer irrep multiplicity")
            mult = inner // size
            wt = popcount(v)
            if wt == 0:
                exp = (r * (r - 1)) // 2 + s * (r - 1)
            elif wt == 1:
                exp = r - 2 + s
            elif wt == 2:
                exp = 1
            else:
                exp = 0
            require(mult == exp, f"irrep mult mismatch at n={n}, v={v}: {mult} != {exp}")

    # 2. Verify explicit permutation decompositions for n in {4, 8, 12} (0 mod 4) and {5, 7, 9, 11} (odd)
    for n in (4, 5, 7, 8, 9, 11, 12):
        r = n // 2
        s = n % 2
        size = 1 << r
        # Build dual subspaces list W_j <= F_2^r
        dual_subspaces = []
        if s == 1:
            for _ in range(r - 1):
                dual_subspaces.append((0,))
            for p, q in itertools.combinations(range(r), 2):
                ep = 1 << p
                eq = 1 << q
                dual_subspaces.append((0, ep, eq, ep ^ eq))
        else:
            # r even: perfect matching (0,1), (2,3), ...
            matching = {(2 * j, 2 * j + 1) for j in range(r // 2)}
            for p, q in itertools.combinations(range(r), 2):
                ep = 1 << p
                eq = 1 << q
                if (p, q) in matching:
                    dual_subspaces.append((0, ep ^ eq))
                else:
                    dual_subspaces.append((0, ep, eq, ep ^ eq))
        # Verify indicator sum over dual_subspaces equals exact irrep multiplicity vector!
        counts = [0] * size
        for w_sub in dual_subspaces:
            for vec in w_sub:
                counts[vec] += 1
        for v in range(size):
            wt = popcount(v)
            if wt == 0:
                exp = (r * (r - 1)) // 2 + s * (r - 1)
            elif wt == 1:
                exp = r - 2 + s
            elif wt == 2:
                exp = 1
            else:
                exp = 0
            require(counts[v] == exp, f"explicit perm decomp mismatch at n={n}, v={v}")

    # 3. Exhaustively verify NO permutation decomposition exists for n=6 (C_2^3) over ALL 16 subspaces
    subs_f2_3 = set()
    for dim in range(4):
        for basis in itertools.combinations(range(1, 8), dim):
            sp = {0}
            for b in basis:
                sp |= {x ^ b for x in sp}
            if len(sp) == (1 << dim):
                subs_f2_3.add(frozenset(sp))
    require(len(subs_f2_3) == 16, "expected 16 subspaces of F_2^3")
    # Target multiplicity vector for n=6: m(0)=3, m(wt 1 or 2)=1, m(7)=0
    target_m = tuple(3 if v == 0 else (0 if v == 7 else 1) for v in range(8))
    basis_vecs = [tuple(1 if v in sp else 0 for v in range(8)) for sp in sorted(subs_f2_3, key=len)]
    basis_vecs = [bv for bv in basis_vecs if all(bv[i] <= target_m[i] for i in range(8))]

    def can_cover(idx, rem):
        if all(x == 0 for x in rem):
            return True
        if idx == len(basis_vecs):
            return False
        bv = basis_vecs[idx]
        max_c = min(rem[i] // bv[i] for i in range(8) if bv[i] > 0)
        for c in range(max_c, -1, -1):
            nrem = tuple(rem[i] - c * bv[i] for i in range(8))
            if can_cover(idx + 1, nrem):
                return True
        return False

    require(not can_cover(0, target_m), "unexpected permutation decomposition at n=6!")

    # 4. Verify weight-<=2 subspace classification in F_2^r for r=3, 4, 5
    for r in (3, 4, 5):
        wt_le2 = [v for v in range(1, 1 << r) if popcount(v) <= 2]
        # Check no 3-dimensional subspace lies inside {0} U wt_le2
        for a, b, c in itertools.combinations(wt_le2, 3):
            sp = {0, a, b, c, a ^ b, a ^ c, b ^ c, a ^ b ^ c}
            if len(sp) == 8:
                require(any(popcount(x) >= 3 for x in sp), f"found dim-3 weight<=2 subspace in F_2^{r}")
    print(
        "SUITE 5 (Theorem 4 mod-4 parity dichotomy & F_2^r proof): PASS "
        "(Ehrhart match n=4..10; explicit perm reps n=4,5,7,8,9,11,12; n=6 non-perm + dim<=2 check)"
    )


def all_subgroups_dihedral(n):
    a = tuple((i + 1) % n for i in range(n))
    b = tuple(n - 1 - i for i in range(n))
    apow = [tuple(range(n))]
    for _ in range(n - 1):
        apow.append(compose(a, apow[-1]))

    def gen_sub(gens):
        s = {tuple(range(n))} | set(gens)
        while True:
            nxt = {compose(x, y) for x in s for y in s}
            if nxt <= s:
                return frozenset(s)
            s |= nxt

    subs = set()
    for d in range(1, n + 1):
        if n % d == 0:
            subs.add(gen_sub([apow[d % n]]))
            for r in range(d):
                subs.add(gen_sub([apow[d % n], compose(apow[r], b)]))
    return sorted(subs, key=len)


def suite6_dihedral_higher_k_diagnostic():
    targets = [(3, 6), (3, 7), (3, 8), (4, 7), (4, 8)]
    checked_coeffs = 0
    for k, n in targets:
        g_list = dihedral_elements(n)
        inv_map = {x: invert_perm(x) for x in g_list}
        subs = all_subgroups_dihedral(n)
        pchars_set = set()
        for h_sub in subs:
            row = []
            for g in g_list:
                cnt = 0
                for x in g_list:
                    if compose(inv_map[x], compose(g, x)) in h_sub:
                        cnt += 1
                require(cnt % len(h_sub) == 0, "non-integer perm char value")
                row.append(cnt // len(h_sub))
            pchars_set.add(tuple(row))
        pchars = sorted(pchars_set, key=lambda v: -v[0])

        cache = {}
        h_rows = []
        for g in g_list:
            ct = cycle_lengths(g)
            if ct not in cache:
                cache[ct] = compute_hstar_at_cycle_type(k, n, ct)
            h_rows.append(cache[ct])

        deg = max(m for row in h_rows for m, val in enumerate(row) if val != 0)
        for m in range(deg + 1):
            vec = tuple(h_rows[i][m] for i in range(len(g_list)))
            triv_num = sum(vec)
            require(triv_num % len(g_list) == 0 and triv_num // len(g_list) >= 1, f"triv < 1 at ({k},{n}), m={m}")

            cand_b = [v for v in pchars if all(v[i] <= vec[i] for i in range(len(vec)))]
            memo = {}

            def dfs(idx, rem):
                if all(x == 0 for x in rem):
                    return True
                if idx == len(cand_b):
                    return False
                key = (idx, rem)
                if key in memo:
                    return False
                v = cand_b[idx]
                mc = min(rem[i] // v[i] for i in range(len(rem)) if v[i] > 0)
                for c in range(mc, -1, -1):
                    nrem = tuple(rem[i] - c * v[i] for i in range(len(rem)))
                    if dfs(idx + 1, nrem):
                        return True
                memo[key] = False
                return False

            require(dfs(0, vec), f"not a D_{{2n}} perm rep at ({k},{n}), m={m}")
            checked_coeffs += 1
    print(
        f"SUITE 6 (Higher-k dihedral H* diagnostic): PASS "
        f"({len(targets)} hypersimplices, {checked_coeffs} coefficients all perm reps with triv >= 1)"
    )


def main():
    suite1_alcove_symmetry()
    suite2_dihedral_dosp_classification()
    suite3_stabilizer_obstruction_s4_s5()
    suite4_c2r_regular_unimodular_triangulation()
    suite5_mod4_parity_perm_rep()
    suite6_dihedral_higher_k_diagnostic()
    print("ALL 6 VERIFICATION SUITES PASSED.")


if __name__ == "__main__":
    main()
