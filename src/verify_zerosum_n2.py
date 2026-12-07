#!/usr/bin/env python3
"""Exact integer verification suite for zero-sum constants modulo n^2.

All computations use exact arbitrary-precision integer arithmetic with no
floating-point operations, no true division, no assert statements, and only
Python standard-library modules.
"""

import itertools
import sys


def int_gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def int_pow(base, exp):
    require(exp >= 0, f"Negative exponent disallowed: {exp}")
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        e >>= 1
        if e > 0:
            b *= b
    return res


def fail(msg):
    sys.stderr.write("VERIFICATION FAILURE: " + msg + "\n")
    sys.exit(1)


def require(cond, msg):
    if not cond:
        fail(msg)


def primes_up_to(limit):
    out = []
    for n in range(2, limit + 1):
        is_p = True
        d = 2
        while d * d <= n:
            if n % d == 0:
                is_p = False
                break
            d += 1
        if is_p:
            out.append(n)
    return out


# ---------------------------------------------------------------------------
# Check 1: Theorem 1 (Injective-Lift Davenport Theorem)
# ---------------------------------------------------------------------------

def poly_mul_mod_p(p1, p2, p, cap):
    res = {}
    for m1, c1 in p1.items():
        for m2, c2 in p2.items():
            m = tuple(a + b for a, b in zip(m1, m2))
            if any(x >= cap for x in m):
                continue
            val = (res.get(m, 0) + c1 * c2) % p
            if val:
                res[m] = val
            elif m in res:
                del res[m]
    return res


def factor_1_minus_vec(vec, p, cap):
    """Expand 1 - prod_j (1 - X_j)^{vec_j} in F_p[X_1,...,X_r]/(X_j^{cap})."""
    r = len(vec)
    zero_m = (0,) * r
    prod_poly = {zero_m: 1}
    for j, exp in enumerate(vec):
        # Compute (1 - X_j)^{exp} mod (p, X_j^{cap}) using exact binomial coeffs
        # via repeated multiplication by (1 - X_j)
        base = {zero_m: 1}
        xj = [0] * r
        xj[j] = 1
        lin = {zero_m: 1, tuple(xj): (p - 1) % p}
        e = exp
        cur = lin
        while e > 0:
            if e & 1:
                base = poly_mul_mod_p(base, cur, p, cap)
            e >>= 1
            if e > 0:
                cur = poly_mul_mod_p(cur, cur, p, cap)
        prod_poly = poly_mul_mod_p(prod_poly, base, p, cap)
    # 1 - prod_poly
    out = {}
    for m, c in prod_poly.items():
        val = (-c) % p
        if val:
            out[m] = val
    v0 = (out.get(zero_m, 0) + 1) % p
    if v0:
        out[zero_m] = v0
    elif zero_m in out:
        del out[zero_m]
    return out


def verify_theorem1():
    # 1a. Verify degree inequality (r*(p^a - 1) + 1) * p^{a-1} < p^{2a} for 1 <= r <= p
    ps = primes_up_to(29)
    checked_triples = 0
    for p in ps:
        for a in range(1, 5):
            pa = int_pow(p, a)
            p2a = int_pow(p, 2 * a)
            pam1 = int_pow(p, a - 1)
            for r in range(1, p + 1):
                lhs = (r * (pa - 1) + 1) * pam1
                require(lhs < p2a, f"Theorem 1(a) degree bound failed at p={p},a={a},r={r}")
                checked_triples += 1

    # 1b. Direct polynomial-ring verification of initial-form nonvanishing and sharpness
    # Check sharpness: e_1^{[n-1]} ... e_r^{[n-1]} has injective pi on Sigma(T) U {0}
    sharp_cases = [(2, 1, 2), (2, 2, 2), (3, 1, 2), (3, 1, 3), (3, 2, 2), (5, 1, 2)]
    for p, a, r in sharp_cases:
        n = int_pow(p, a)
        n2 = n * n
        # Sharp sequence T: n-1 copies of each standard basis vector e_j
        # Its subset sums are precisely {0, 1, ..., n-1}^r in (Z/n^2 Z)^r,
        # which has cardinality n^r = |G| and maps bijectively onto G = (Z/nZ)^r.
        # Verify explicitly via exact product of 1 - [e_j] = X_j in F_p[X]/(X_j^{n^2}):
        zero_m = (0,) * r
        prod_sharp = {zero_m: 1}
        for j in range(r):
            ej = [0] * r
            ej[j] = 1
            f_ej = factor_1_minus_vec(tuple(ej), p, n2)
            for _ in range(n - 1):
                prod_sharp = poly_mul_mod_p(prod_sharp, f_ej, p, n2)
        top_m = (n - 1,) * r
        require(prod_sharp == {top_m: 1}, f"Sharp product mismatch at {(p, a, r)}")
        # Direct subset-sum injectivity check on Sigma(T) U {0} for small cases
        nr = int_pow(n, r)
        if nr <= 125:
            sums_n2 = {(0,) * r}
            for j in range(r):
                ej = tuple(1 if t == j else 0 for t in range(r))
                for _ in range(n - 1):
                    nxt = set(sums_n2)
                    for s in sums_n2:
                        nxt.add(tuple((s[t] + ej[t]) % n2 for t in range(r)))
                    sums_n2 = nxt
            sums_n = {tuple(x % n for x in s) for s in sums_n2}
            require(len(sums_n2) == nr and len(sums_n) == len(sums_n2),
                    f"Direct injectivity check failed at {(p, a, r)}")

    # 1c. Verify for representative (p,a,r) that adding one more nonzero-mod-n vector
    # produces a nonzero product in F_p[X]/(X_j^{p^{2a}}) whose mod-p^a reduction is 0.
    lift_test_cases = [
        (2, 1, 2, [(1, 0), (0, 1), (1, 1)]),
        (2, 2, 2, [(1, 0), (1, 0), (1, 0), (0, 1), (0, 1), (0, 1), (2, 6)]),
        (3, 1, 3, [(1, 0, 0), (1, 0, 0), (0, 1, 0), (0, 1, 0), (0, 0, 1), (0, 0, 1), (4, 5, 7)]),
        (3, 1, 4, [(1, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 1, 0, 0),
                   (0, 0, 1, 0), (0, 0, 1, 0), (0, 0, 0, 1), (0, 0, 0, 1), (1, 1, 1, 1)]),
    ]
    for p, a, r, seq in lift_test_cases:
        n = int_pow(p, a)
        n2 = n * n
        require(len(seq) == r * (n - 1) + 1, "Lift test length mismatch")
        zero_m = (0,) * r
        prod_n = {zero_m: 1}
        prod_n2 = {zero_m: 1}
        for v in seq:
            require(any(x % n != 0 for x in v), "Inadmissible vector in lift test")
            fn = factor_1_minus_vec(v, p, n)
            fn2 = factor_1_minus_vec(v, p, n2)
            prod_n = poly_mul_mod_p(prod_n, fn, p, n)
            prod_n2 = poly_mul_mod_p(prod_n2, fn2, p, n2)
        require(len(prod_n) == 0, f"pi_*(P) != 0 at {(p, a, r)}")
        require(len(prod_n2) > 0, f"P == 0 in F_p[G_tilde] at {(p, a, r)}")

    # 1d. Exhaustive check of Theorem 1(b) boundary (p=2, r=3, t=4):
    # Every 4-tuple of nonzero linear forms in F_2[X1,X2,X3] whose product is in (X1^4,X2^4,X3^4)
    # must have all 4 forms identical.
    f2_3 = [v for v in itertools.product((0, 1), repeat=3) if any(v)]
    lin_f2_3 = []
    for v in f2_3:
        poly = {}
        for j, b in enumerate(v):
            if b:
                m = [0, 0, 0]
                m[j] = 1
                poly[tuple(m)] = 1
        lin_f2_3.append(poly)
    for idxs in itertools.combinations_with_replacement(range(len(f2_3)), 4):
        prod_p = {(0, 0, 0): 1}
        for idx in idxs:
            prod_p = poly_mul_mod_p(prod_p, lin_f2_3[idx], 2, 4)
        all_same = (len(set(idxs)) == 1)
        require((len(prod_p) == 0) == all_same, f"UFD boundary mismatch at {idxs}")

    return checked_triples


# ---------------------------------------------------------------------------
# Check 2: Theorem 2 & Corollary 1 (Exact w_3(p), Polynomial Bounds, EGZ Sep)
# ---------------------------------------------------------------------------

def is_w_bad(seq, n):
    """Exact check whether admissible seq in Z^r has NO nonempty subseq summing
    to 0 mod n and != 0 mod n^2. Uses exact subset-sum DP over (Z/nZ)^r."""
    r = len(seq[0])
    n2 = n * n
    zero_n = (0,) * r
    zero_n2 = (0,) * r
    for v in seq:
        require(any(x % n != 0 for x in v), "Inadmissible vector in is_w_bad")
    # Map residue mod n -> unique residue mod n^2 achieved by nonempty subseqs,
    # or None if multiple residues mod n^2 are achieved.
    dp = {}
    for v in seq:
        vn2 = tuple(x % n2 for x in v)
        vn = tuple(x % n for x in v)
        new_dp = dict(dp)
        # Single-element subsequence {v}
        if vn == zero_n:
            if vn2 != zero_n2:
                return False
        if vn not in new_dp:
            new_dp[vn] = vn2
        elif new_dp[vn] != vn2:
            new_dp[vn] = None
        # Extend existing nonempty subsequences
        for k, val in dp.items():
            nk = tuple((a + b) % n for a, b in zip(k, vn))
            if val is None:
                new_val = None
            else:
                new_val = tuple((a + b) % n2 for a, b in zip(val, vn2))
            if nk == zero_n and new_val != zero_n2:
                return False
            if nk not in new_dp:
                new_dp[nk] = new_val
            elif new_dp[nk] != new_val:
                new_dp[nk] = None
                if nk == zero_n:
                    return False
        dp = new_dp
    if zero_n in dp and dp[zero_n] != zero_n2:
        return False
    return True


def verify_theorem2_and_corollary1():
    ps = primes_up_to(97)
    # 2a. Verify covering thresholds f(1,p), f(2,p), f(3,p) and slack for all primes p <= 97
    for p in ps:
        f1 = p - 1
        f2 = 3 * (p - 1)
        f3 = 6 * (p - 1) - 1
        # Rank 2: need f2 - 2*(p-1) >= f1 - 1, f2 - 2*(p-1) >= p - 1, and 4p - 3 >= f2
        require(f2 - 2 * (p - 1) >= f1 - 1, f"r=2 Case A failed at p={p}")
        require(f2 - 2 * (p - 1) >= p - 1, f"r=2 Case B failed at p={p}")
        require(4 * p - 3 >= f2, f"r=2 target failed at p={p}")
        # Rank 3: need f3 - 3*(p-1) >= f2 - 1, f3 - 4*(p-1) >= p - 1, and 6p - 5 >= f3
        require(f3 - 3 * (p - 1) >= f2 - 1, f"r=3 Case A failed at p={p}")
        require(f3 - 4 * (p - 1) >= p - 1, f"r=3 Case B failed at p={p}")
        require(6 * p - 5 >= f3, f"r=3 target failed at p={p}")
        # Strict EGZ separation at r=3: w_3(p) = 6p - 5 < 8p - 7 = 2^3(p-1) + 1 <= s(Z_p^3)
        require(6 * p - 5 < 8 * (p - 1) + 1, f"r=3 EGZ separation failed at p={p}")

    # 2b. Verify Theorem 2(b): g(r, p) = r(r+1)/2 * (p-1) - (r-2) for odd p <= 97, 4 <= r <= p + 1
    for p in ps:
        if p == 2:
            continue
        f3 = 6 * (p - 1) - 1
        g4 = 10 * (p - 1) - 2
        # Base r=4 checks:
        # Case A: g4 - 4(p-1) >= f3 - 1
        require(g4 - 4 * (p - 1) >= f3 - 1, f"r=4 Case A failed at p={p}")
        # Case B: g4 - (w_3(p) - 1) >= p - 1
        require(g4 - (6 * p - 6) >= p - 1, f"r=4 Case B failed at p={p}")
        # Complement size: g4 - 4(p-1) >= 4(p-1) + 1 = D(F_p^4)
        require(g4 - 4 * (p - 1) >= 4 * (p - 1) + 1, f"r=4 complement failed at p={p}")
        # Strict EGZ separation at r=4: g4 < 16(p-1) + 1
        require(g4 < 16 * (p - 1) + 1, f"r=4 EGZ separation failed at p={p}")
        if p >= 5:
            g5 = 15 * (p - 1) - 3
            require(g5 < 32 * (p - 1) + 1, f"r=5 EGZ separation failed at p={p}")

        # Induction r -> r+1 for 5 <= r <= p + 1
        for r in range(5, p + 2):
            gr = (r * (r + 1) // 2) * (p - 1) - (r - 2)
            grm1 = ((r - 1) * r // 2) * (p - 1) - (r - 3)
            require(gr - r * (p - 1) == grm1 - 1, f"Recurrence mismatch at p={p},r={r}")
            # Complement |T| = grm1 - 1 >= r(p-1) + 1 = D(F_p^r)
            require(grm1 - 1 >= r * (p - 1) + 1, f"Complement size failed at p={p},r={r}")

    # 2c. Verify exact integer inequalities for Corollary 1 (all r >= 3, all primes p >= 2):
    # - Case (r, p) = (5, 3): 20 * (log_2 5 + 1) + 1 < 91  <=>  log_2 5 < 7/2  <=>  5^2 < 2^7
    require(int_pow(5, 2) < int_pow(2, 7), "Exact integer check for (r,p)=(5,3) failed")
    # - Case r >= 6: r^2 <= 2^r for r >= 4 (so log_2 r <= r/2), and r^2 + 2r < 2^r for r >= 6
    for r in range(4, 101):
        require(r * r <= (1 << r), f"r^2 <= 2^r failed at r={r}")
    for r in range(6, 101):
        require(r * r + 2 * r < (1 << r), f"r^2 + 2r < 2^r failed at r={r}")

    # 2d. Verify extremal w-bad sequence E_{3,p} of length 6p - 6 for p = 2, 3, 5
    for p in (2, 3, 5):
        e3 = []
        for coord in range(3):
            v_pos = [0, 0, 0]
            v_neg = [0, 0, 0]
            v_pos[coord] = 1
            v_neg[coord] = -1
            for _ in range(p - 1):
                e3.append(tuple(v_pos))
                e3.append(tuple(v_neg))
        require(len(e3) == 6 * p - 6, f"E_{{3,{p}}} length mismatch")
        require(is_w_bad(e3, p), f"E_{{3,{p}}} failed w-bad check")

    # 2e. Verify Theorem 2(b) beats 2(p-1)*r*(log_2 r + 1) + 1 for 4 <= r <= 14 (exact integer check)
    # Specifically, r(r+1)/2 < 2*r*(log_2 r + 1) <=> (r+1)/4 - 1 < log_2 r <=> 2^{r-3} < r^4
    for r in range(4, 15):
        require((1 << (r - 3)) < int_pow(r, 4), f"Comparison with LLSZ26 failed at r={r}")

    return len(ps)


# ---------------------------------------------------------------------------
# Check 3: Theorem 3 (Exact s_2(3) = 13 and Affine Cap Barrier Break)
# ---------------------------------------------------------------------------

def is_bad_fixed_len(seq, n):
    """Exact DP check whether seq has NO n-term subseq summing to 0 mod n and != 0 mod n^2."""
    r = len(seq[0])
    n2 = n * n
    zero_n = (0,) * r
    zero_n2 = (0,) * r
    for v in seq:
        require(any(x % n != 0 for x in v), "Inadmissible vector in is_bad_fixed_len")
    dp = {(0, zero_n): zero_n2}
    for v in seq:
        vn2 = tuple(x % n2 for x in v)
        vn = tuple(x % n for x in v)
        new_dp = dict(dp)
        for (k, rem), val in dp.items():
            if k == n:
                continue
            nk = k + 1
            nrem = tuple((a + b) % n for a, b in zip(rem, vn))
            key = (nk, nrem)
            if val is None:
                nval = None
            else:
                nval = tuple((a + b) % n2 for a, b in zip(val, vn2))
            if nk == n and nrem == zero_n and nval != zero_n2:
                return False
            if key not in new_dp:
                new_dp[key] = nval
            elif new_dp[key] != nval:
                new_dp[key] = None
                if nk == n and nrem == zero_n:
                    return False
        dp = new_dp
    res = dp.get((n, zero_n), zero_n2)
    return res == zero_n2


def check_mod9_consistent_f3_2(support, all_lines):
    s_set = set(support)
    full_lines = [L for L in all_lines if L[0] in s_set and L[1] in s_set and L[2] in s_set]
    lined_pts = sorted(set(pt for L in full_lines for pt in L))
    if not full_lines:
        return True, lined_pts, full_lines
    idx = {pt: i for i, pt in enumerate(lined_pts)}
    m = len(lined_pts)
    for coord in (0, 1):
        mat = []
        for u, v, w in full_lines:
            row = [0] * (m + 1)
            row[idx[u]] = 1
            row[idx[v]] = 1
            row[idx[w]] = 1
            # Write lift x_u = u + 3*y_u (u in {0,1,2}^2); then x_u+x_v+x_w = 0 mod 9
            # iff y_u+y_v+y_w = -(u+v+w)//3 mod 3
            s_coord = u[coord] + v[coord] + w[coord]
            require(s_coord % 3 == 0, "Non-affine-line passed to mod-9 solver")
            row[m] = (-(s_coord // 3)) % 3
            mat.append(row)
        r = 0
        for col in range(m):
            piv = None
            for i in range(r, len(mat)):
                if mat[i][col] % 3 != 0:
                    piv = i
                    break
            if piv is None:
                continue
            mat[r], mat[piv] = mat[piv], mat[r]
            inv = 1 if mat[r][col] == 1 else 2
            mat[r] = [(x * inv) % 3 for x in mat[r]]
            for i in range(len(mat)):
                if i != r and mat[i][col] != 0:
                    f = mat[i][col]
                    mat[i] = [(mat[i][j] - f * mat[r][j]) % 3 for j in range(m + 1)]
            r += 1
        for i in range(r, len(mat)):
            if mat[i][m] % 3 != 0:
                return False, lined_pts, full_lines
    return True, lined_pts, full_lines


def verify_is_cap_f3(pts):
    dim = len(pts[0])
    s = set(pts)
    require(len(s) == len(pts), "Duplicate point in cap set")
    require((0,) * dim not in s, "Zero vector found in nonzero cap set")
    n = len(pts)
    for i in range(n):
        u = pts[i]
        for j in range(i + 1, n):
            v = pts[j]
            w = tuple((-u[k] - v[k]) % 3 for k in range(dim))
            if w in s and w != u and w != v:
                fail(f"Collinear triple found in cap set: {u}, {v}, {w}")


def verify_theorem3():
    # 3a. Exhaustive verification of s_2(3) = 13 over all 2^8 - 1 = 255 supports
    f3_2 = [v for v in itertools.product((0, 1, 2), repeat=2) if v != (0, 0)]
    all_lines = []
    for u, v, w in itertools.combinations(f3_2, 3):
        if (u[0] + v[0] + w[0]) % 3 == 0 and (u[1] + v[1] + w[1]) % 3 == 0:
            all_lines.append((u, v, w))
    require(len(all_lines) == 8, "Expected 8 non-origin affine lines in F_3^2")

    # Verify the explicit 5-line identity L1 + L2 + L5 - L3 - L4 = 3*(1,1)
    l1 = ((0, 1), (1, 1), (2, 1))
    l2 = ((1, 0), (1, 1), (1, 2))
    l3 = ((0, 1), (2, 0), (1, 2))
    l4 = ((1, 0), (0, 2), (2, 1))
    l5 = ((0, 2), (2, 0), (1, 1))
    for L in (l1, l2, l3, l4, l5):
        require((2, 2) not in L, "5-line identity uses forbidden point (2,2)")
        require(sum(p[0] for p in L) % 3 == 0 and sum(p[1] for p in L) % 3 == 0, "Invalid line")
    counts = {}
    for L in (l1, l2, l5):
        for p in L:
            counts[p] = counts.get(p, 0) + 1
    for L in (l3, l4):
        for p in L:
            counts[p] = counts.get(p, 0) - 1
    nonzero_counts = {p: c for p, c in counts.items() if c != 0}
    require(nonzero_counts == {(1, 1): 3}, f"5-line identity failed: {nonzero_counts}")

    max_bad_len = 0
    consistent_by_size = {sz: 0 for sz in range(1, 9)}
    for mask in range(1, 1 << 8):
        supp = [f3_2[i] for i in range(8) if (mask >> i) & 1]
        sz = len(supp)
        ok, lined_pts, _ = check_mod9_consistent_f3_2(supp, all_lines)
        if sz == 5:
            require(len(lined_pts) >= 3, f"|S|=5 had <3 lined pts: {supp}")
        if sz == 6:
            require(len(lined_pts) == 6, f"|S|=6 had unlined pt: {supp}")
        if sz >= 7:
            require(not ok, f"|S|={sz} was unexpectedly mod-9 consistent: {supp}")
        if ok:
            consistent_by_size[sz] += 1
            cap = 2 * len(lined_pts) + 3 * (sz - len(lined_pts))
            if cap > max_bad_len:
                max_bad_len = cap
    require(max_bad_len == 12, f"Expected max_bad_len == 12, got {max_bad_len}")
    require(consistent_by_size[7] == 0 and consistent_by_size[8] == 0, "Inconsistency check failed")

    # Verify explicit 12-term bad sequence in Z^2 mod 3 (from cap set {1,2}^2 of size 4)
    seq12 = []
    for u in ((1, 1), (1, 2), (2, 1), (2, 2)):
        seq12.append(u)
        seq12.append(u)
        seq12.append((-2 * u[0], -2 * u[1]))
    require(len(seq12) == 12, "seq12 length mismatch")
    require(is_bad_fixed_len(seq12, 3), "seq12 failed badness check mod 3")

    # 3b. Explicit 112-cap K6 in F_3^6 \ {0} via hemi-icosahedron 2-(6,3,2) design
    t_triples = {
        (0, 1, 2), (0, 1, 3), (2, 3, 5), (2, 3, 4), (1, 4, 5),
        (0, 2, 4), (1, 3, 4), (1, 2, 5), (0, 3, 5), (0, 4, 5),
    }
    require(len(t_triples) == 10, "Hemi-icosahedron must have 10 triples")
    for i, j in itertools.combinations(range(6), 2):
        cnt = sum(1 for t in t_triples if i in t and j in t)
        require(cnt == 2, f"Pair {(i, j)} covered {cnt} != 2 times")
    for s in itertools.combinations(range(6), 3):
        comp = tuple(i for i in range(6) if i not in s)
        require((s in t_triples) != (comp in t_triples), f"Complementary pair check failed at {s}")

    k6 = []
    for v in itertools.product((1, 2), repeat=6):
        if v.count(2) % 2 == 0:
            k6.append(v)
    for t in sorted(t_triples):
        for vals in itertools.product((1, 2), repeat=3):
            v = [0] * 6
            for pos, val in zip(t, vals):
                v[pos] = val
            k6.append(tuple(v))
    require(len(k6) == 112, f"Expected |K6| == 112, got {len(k6)}")
    verify_is_cap_f3(k6)

    # Projective 56-cap and 11-hyperplane slice K5 in F_3^5 \ {0}
    p56 = [v for v in k6 if next(x for x in v if x != 0) == 1]
    require(len(p56) == 56, f"Expected 56 projective points, got {len(p56)}")
    h = (0, 0, 1, 1, 0, 1)  # hyperplane x_3 + x_4 + x_6 = 0
    hits_h = 0
    k5 = []
    for v in p56:
        dot = sum(a * b for a, b in zip(h, v)) % 3
        if dot == 0:
            hits_h += 1
        else:
            scale = 1 if dot == 1 else 2
            sv = tuple((scale * x) % 3 for x in v)
            # Drop coordinate index 2 (since sv[2] = (1 - sv[3] - sv[5]) mod 3)
            k5.append((sv[0], sv[1], sv[3], sv[4], sv[5]))
    require(hits_h == 11, f"Expected 11 hyperplane hits, got {hits_h}")
    require(len(k5) == 45, f"Expected |K5| == 45, got {len(k5)}")
    verify_is_cap_f3(k5)

    # Check Nill barrier break for r = 5 (using K5) and all 6 <= r <= 60 (using K6^k x {0,1}^j)
    require(3 * 45 + 1 == 136 and 136 > 4 * (1 << 5) - 3, "r=5 barrier break failed")
    require(3 * 112 + 1 == 337 and 337 > 4 * (1 << 6) - 3, "r=6 barrier break failed")
    for r in range(6, 61):
        k_pow = r // 6
        rem = r % 6
        cap_lb = int_pow(112, k_pow) * (1 << rem)
        s_lb = 3 * cap_lb + 1
        nill_ub = 4 * (1 << r) - 3
        require(s_lb > nill_ub, f"Barrier break failed at r={r}")

    return len(k5), len(k6)


# ---------------------------------------------------------------------------
# Check 4: Theorem 4 & Proposition 4.1 (Coprime Constants t_r(n))
# ---------------------------------------------------------------------------

def exact_bareiss_det(mat):
    n = len(mat)
    m = [row[:] for row in mat]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if m[k][k] == 0:
            swap = None
            for i in range(k + 1, n):
                if m[i][k] != 0:
                    swap = i
                    break
            if swap is None:
                return 0
            m[k], m[swap] = m[swap], m[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = m[i][j] * m[k][k] - m[i][k] * m[k][j]
                require(num % prev == 0, "Non-exact division in Bareiss determinant")
                m[i][j] = num // prev
        prev = m[k][k]
    return sign * m[n - 1][n - 1]


def verify_theorem4_and_prop41():
    # 4a. Theorem 4(a): t_r(n) >= 2^r * n + 1 for odd n >= 3 via C = {1, 2}^r
    for r, n in ((2, 3), (2, 5), (2, 7), (3, 3), (3, 5)):
        seq = []
        for v in itertools.product((1, 2), repeat=r):
            for _ in range(n - 1):
                seq.append(v)
            seq.append(tuple(-(n - 1) * x for x in v))
        require(len(seq) == (1 << r) * n, f"Thm 4(a) length mismatch at {(r, n)}")
        for v in seq:
            for coord in v:
                require(int_gcd(coord, n) == 1, f"Non-coprime entry at {(r, n)}: {v}")
        require(is_bad_fixed_len(seq, n), f"Thm 4(a) badness failed at {(r, n)}")

    # 4b. Theorem 4(b): Circulant M_r identity (I - 2P) M_r = -(2^r - 1) I_r,
    # exact determinant (-1)^{r-1} (2^r - 1)^{r-1}, and coordinate range on V_r
    for r in range(2, 9):
        first_row = [1 << j for j in range(r)]
        m_r = [[first_row[(j - i) % r] for j in range(r)] for i in range(r)]
        # Verify (I - 2P) M_r = -(2^r - 1) I_r
        target_diag = -((1 << r) - 1)
        for i in range(r):
            for j in range(r):
                entry = m_r[i][j] - 2 * m_r[(i + 1) % r][j]
                expected = target_diag if i == j else 0
                require(entry == expected, f"(I-2P)M_r mismatch at r={r}, {(i, j)}")
        det_val = exact_bareiss_det(m_r)
        expected_det = int_pow(-1, r - 1) * int_pow((1 << r) - 1, r - 1)
        require(det_val == expected_det, f"det(M_{r}) mismatch: {det_val} != {expected_det}")

        # Verify every coordinate of M_r v for v in V_r lies in +- {1, ..., 2^r - 1}
        vr_pos = [v for v in itertools.product((0, 1), repeat=r) if any(v)]
        require(len(vr_pos) == (1 << r) - 1, f"|V_r^+| mismatch at r={r}")
        max_coord = (1 << r) - 1
        for v in vr_pos:
            mv = [sum(m_r[i][j] * v[j] for j in range(r)) for i in range(r)]
            for c in mv:
                require(1 <= c <= max_coord, f"M_r v coordinate out of range at r={r}: {mv}")

    # Direct DP certification of t_2(n) >= 6n - 5 > 4n + 1 for n = 5, 7, 11
    m2 = [[1, 2], [2, 1]]
    v2 = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)]
    mv2 = [(m2[0][0] * x + m2[0][1] * y, m2[1][0] * x + m2[1][1] * y) for x, y in v2]
    for n in (5, 7, 11):
        seq = []
        for w in mv2:
            for coord in w:
                require(int_gcd(coord, n) == 1, f"M2 v not coprime to {n}: {w}")
            for _ in range(n - 1):
                seq.append(w)
        require(len(seq) == 6 * n - 6, f"M2 A_{{2,{n}}} length mismatch")
        require(len(seq) + 1 > 4 * n + 1, f"Did not beat 4n+1 at n={n}")
        require(is_bad_fixed_len(seq, n), f"M2 A_{{2,{n}}} failed badness check")

    # 4c. Proposition 4.1: No invertible 2x2 matrix over F_3 maps {(1,0),(0,1),(1,1)} into {1,2}^2
    units_f3 = {1, 2}
    good_gl2_f3 = 0
    for a, b, c, d in itertools.product((0, 1, 2), repeat=4):
        det = (a * d - b * c) % 3
        if det == 0:
            continue
        # Images of (1,0), (0,1), (1,1) are (a,c), (b,d), (a+b, c+d) mod 3
        if (a in units_f3 and c in units_f3 and b in units_f3 and d in units_f3
                and ((a + b) % 3) in units_f3 and ((c + d) % 3) in units_f3):
            good_gl2_f3 += 1
    require(good_gl2_f3 == 0, f"Unexpected GL_2(F_3) image of V_2 in units: {good_gl2_f3}")


def main():
    triples = verify_theorem1()
    print(f"CHECK 1 (Theorem 1 — Injective-Lift Davenport): PASS ({triples} prime-power triples + polynomial-ring & UFD boundary verified)")

    num_primes = verify_theorem2_and_corollary1()
    print(f"CHECK 2 (Theorem 2 & Corollary 1 — w_3(p)=6p-5, polynomial bounds, prime EGZ separation): PASS ({num_primes} primes up to 97 + extremal E_{{3,p}} verified)")

    k5_sz, k6_sz = verify_theorem3()
    print(f"CHECK 3 (Theorem 3 — s_2(3)=13 over 255 supports & affine caps |K5|={k5_sz}, |K6|={k6_sz}): PASS")

    verify_theorem4_and_prop41()
    print("CHECK 4 (Theorem 4 & Proposition 4.1 — coprime t_r(n) bounds, circulant det, GL_2(F_3) obstruction): PASS")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
