#!/usr/bin/env python3
"""Exact zero-float verification for superlinear and finite-dimensional lower bounds
on the chromatic number of congruent-ball contact graphs.

Pure Python standard library only. Uses exact integer and Fraction arithmetic
throughout (no floating-point operations, no `/` division operator, no `assert`).
"""

from collections import Counter
from fractions import Fraction


def check(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION FAILED: " + msg)


def ceil_div(num, den):
    check(den > 0 and num >= 0, "ceil_div expects num >= 0, den > 0")
    return (num + den - 1) // den


def floor_fraction(fr):
    check(isinstance(fr, Fraction), "floor_fraction expects Fraction")
    return fr.numerator // fr.denominator


# ---------------------------------------------------------------------------
# 1. Finite-field Kerdock sets on GF(2^{2i-1}) x GF(2) for i = 1, 2, 3
# ---------------------------------------------------------------------------
PRIM_POLYS = {
    1: 0b11,       # x + 1
    3: 0b1011,     # x^3 + x + 1
    5: 0b100101,   # x^5 + x^2 + 1
}


def gf_mul(a, b, n, poly):
    res = 0
    for _ in range(n):
        if b & 1:
            res ^= a
        b >>= 1
        a <<= 1
        if a & (1 << n):
            a ^= poly
    return res


def gf_trace(a, n, poly):
    s = 0
    cur = a
    for _ in range(n):
        s ^= cur
        cur = gf_mul(cur, cur, n, poly)
    check(s in (0, 1), "trace must lie in GF(2)")
    return s


def build_kerdock_forms(i):
    n = 2 * i - 1
    poly = PRIM_POLYS[n]
    q = 1 << n
    tr = [gf_trace(x, n, poly) for x in range(q)]
    # Precompute Q_s(x, a) for all s in GF(2^n), x in GF(2^n), a in {0, 1}
    # Index u = (x << 1) | a in range(2*q) = range(4^i).
    m = 2 * q
    forms = []
    for s in range(q):
        qvals = [0] * m
        for x in range(q):
            sx = gf_mul(s, x, n, poly)
            v0 = 0
            p = sx
            for _ in range(1, i):
                p = gf_mul(p, p, n, poly)
                v0 ^= tr[gf_mul(sx, p, n, poly)]
            v1 = v0 ^ tr[sx]
            qvals[x << 1] = v0
            qvals[(x << 1) | 1] = v1
        check(qvals[0] == 0, "Q_s(0, 0) must be 0")
        forms.append(qvals)
    return n, q, m, forms


def gf2_rank(rows, dim):
    r = list(rows)
    rk = 0
    for col in range(dim):
        piv = -1
        for idx in range(rk, dim):
            if (r[idx] >> col) & 1:
                piv = idx
                break
        if piv == -1:
            continue
        r[rk], r[piv] = r[piv], r[rk]
        for idx in range(dim):
            if idx != rk and ((r[idx] >> col) & 1):
                r[idx] ^= r[rk]
        rk += 1
    return rk


def verify_kerdock_and_mubs():
    print("[1/7] Verifying finite-field Kerdock sets, real MUBs, and GKMS block matrices...")
    for i in (1, 2, 3):
        n, q, m, forms = build_kerdock_forms(i)
        dim = 2 * i
        # Basis vectors of V = GF(2^n) x GF(2) encoded as integers u = (x << 1) | a
        basis = [1 << bit for bit in range(dim)]
        # Build polarization matrices B_s as dim-bitmasks per row
        B_mats = []
        for s in range(q):
            qs = forms[s]
            rows = []
            for u in basis:
                row = 0
                for col, v in enumerate(basis):
                    val = qs[u ^ v] ^ qs[u] ^ qs[v]
                    if val:
                        row |= (1 << col)
                rows.append(row)
            B_mats.append(rows)
        # Verify EVERY pair s < t has B_s + B_t nonsingular (rank 2i over GF(2))
        pair_count = 0
        for s in range(q):
            Bs = B_mats[s]
            for t in range(s + 1, q):
                Bt = B_mats[t]
                diff_rows = [Bs[r] ^ Bt[r] for r in range(dim)]
                check(gf2_rank(diff_rows, dim) == dim,
                      f"B_{s} + B_{t} singular for i={i}")
                pair_count += 1
        check(pair_count == q * (q - 1) // 2, "pair count mismatch")

        # Verify integer MUB matrices sqrt(m) * H^(s) for all pairs at i=1,2
        # and for a full cross-check of the first 4 bases at i=3
        sqrt_m = 1 << i
        bases_to_check = q if i <= 2 else 4
        # Columns of sqrt(m) * H^(s) are indexed by u in range(m); entry at row x is (-1)^{Q_s(x) + popcount(u & x)}
        H_cols = []
        for s in range(bases_to_check):
            qs = forms[s]
            cols = []
            for u in range(m):
                col = [1 if ((qs[x] ^ ((u & x).bit_count() & 1)) == 0) else -1 for x in range(m)]
                check(col[0] == 1, "first row of sqrt(m)*H^(s) must be all +1")
                cols.append(col)
            H_cols.append(cols)
            # Check orthogonality within H^(s)
            for u in range(m):
                cu = cols[u]
                for v in range(u, m):
                    cv = cols[v]
                    dot = sum(cu[x] * cv[x] for x in range(m))
                    expected = m if u == v else 0
                    check(dot == expected, f"orthogonality failed i={i}, s={s}, u={u}, v={v}")
        # Check mutual unbiasedness between distinct bases H^(s), H^(t)
        for s in range(bases_to_check):
            for t in range(s + 1, bases_to_check):
                for u in range(m):
                    cu = H_cols[s][u]
                    for v in range(m):
                        cv = H_cols[t][v]
                        dot = sum(cu[x] * cv[x] for x in range(m))
                        check(dot == sqrt_m or dot == -sqrt_m,
                              f"unbiasedness failed i={i}, s={s}, t={t}, u={u}, v={v}")

        # Verify GKMS block matrix M(j) exact rational Gram matrix & left nullspace vectors w1, w2!
        # Scaling: multiply top m rows by sqrt(m) (so entries are +-b*sqrt(m)/sqrt(m) = +-b in H^(s),
        # and b*sqrt(m) on I_m). Actually, work directly with squared-norm rational inner products:
        # Column (ell, u) for ell=0 (I_m): top = b * e_u, bottom = a * e_0
        # Column (ell, u) for ell=1..j (H^(ell-1)): top = (b/sqrt(m)) * col_u, bottom = a * e_ell
        # Exact inner products use a^2 = 1/(sqrt_m + 1), b^2 = sqrt_m/(sqrt_m + 1):
        a2 = Fraction(1, sqrt_m + 1)
        b2 = Fraction(sqrt_m, sqrt_m + 1)
        check(a2 + b2 == 1, "a^2 + b^2 must equal 1")
        alpha = Fraction(1, sqrt_m + 1)
        if i <= 2:
            j_full = m // 2
            # Verify all pairs of columns of M(j_full) have inner product in {1, +alpha, -alpha}
            # Represent column as (ell, u) with ell in 0..j_full, u in 0..m-1
            N_a = m * (j_full + 1)
            cols_info = [(ell, u) for ell in range(j_full + 1) for u in range(m)]
            check(len(cols_info) == N_a, "M(m/2) column count")
            for idx1 in range(N_a):
                e1, u1 = cols_info[idx1]
                for idx2 in range(idx1, N_a):
                    e2, u2 = cols_info[idx2]
                    if e1 == e2:
                        ip = (b2 + a2) if u1 == u2 else a2
                    elif e1 == 0:
                        # top dot is b^2 * (1/sqrt_m) * H_cols[e2-1][u2][u1]
                        ip = b2 * Fraction(H_cols[e2 - 1][u2][u1], sqrt_m)
                    else:
                        # both > 0
                        c1 = H_cols[e1 - 1][u1]
                        c2 = H_cols[e2 - 1][u2]
                        dot = sum(c1[x] * c2[x] for x in range(m))
                        ip = b2 * Fraction(dot, m)
                    if idx1 == idx2:
                        check(ip == 1, "unit norm failed")
                    else:
                        check(ip == alpha or ip == -alpha,
                              f"equiangularity failed at i={i}: got {ip}")
            # Verify left nullspace vectors w1 = (-b, 0,...,0 | 0, a,...,a) and w2 = (0,...,0 | 1, 0,...,0):
            # Against col (0, u) with u >= 1: w1 dot col = (-b)*0 + 0*a = 0
            # Against col (ell, u) with ell >= 1: w1 dot col = (-b)*(b*1/sqrt_m) + a*a = -b^2/sqrt_m + a^2 = 0
            # And w2 dot col(ell, u) = 0 for all ell >= 1!
            check(-b2 * Fraction(1, sqrt_m) + a2 == 0, "w1 orthogonality identity")

        if i <= 2:
            print(f"    i={i} (n={n}, m={m}, q={q}): all {pair_count} Kerdock pairs rank-{dim}, "
                  f"full MUBs & GKMS M(m/2) exact certificates PASS.")
        else:
            print(f"    i={i} (n={n}, m={m}, q={q}): all {pair_count} Kerdock pairs rank-{dim} & "
                  f"first 4 trace MUBs exact certificates PASS (GKMS full matrix skipped at i=3).")


# ---------------------------------------------------------------------------
# 2. Exact sharpness witness for Rankin's bound on de Caen's G_2 (i=2, d=23)
# ---------------------------------------------------------------------------
def verify_rankin_sharpness_i2():
    print("[2/7] Verifying exact Rankin sharpness alpha(G(+-L_2)) = 6 on d=23, 2N=256...")
    _, q, m, forms = build_kerdock_forms(2)
    check(q == 8 and m == 16, "expected q=8, m=16 for i=2")
    sqrt_m = 4
    # Build all 128 unit-vector Gram entries (blocks 1..8, i.e. GKMS part (c) at j=8, d=23)
    H_cols = []
    for s in range(q):
        qs = forms[s]
        H_cols.append([[1 if ((qs[x] ^ ((u & x).bit_count() & 1)) == 0) else -1 for x in range(m)]
                       for u in range(m)])
    # Gram matrix G_{p, r} for p=(s, u), r=(t, v) in {0..7} x {0..15}:
    # Same block (s==t, u!=v): +1/5; different blocks: (1/5) * (dot / 4) in {-1/5, +1/5}!
    verts = [(s, u) for s in range(q) for u in range(m)]
    N = len(verts)
    check(N == 128, "expected 128 lines for i=2")

    def gram_sign(idx1, idx2):
        s1, u1 = verts[idx1]
        s2, u2 = verts[idx2]
        if s1 == s2:
            return 1
        c1 = H_cols[s1][u1]
        c2 = H_cols[s2][u2]
        dot = sum(c1[x] * c2[x] for x in range(m))
        check(dot == sqrt_m or dot == -sqrt_m, "MUB dot")
        return 1 if dot == sqrt_m else -1

    # Search for a 6-vertex independent set in G(+-L_2) containing (0, +1):
    # Every other vertex (j, sign_j) must satisfy sign_j * gram_sign(0, j) == -1 => sign_j = -gram_sign(0, j).
    # Two other vertices j, k are non-adjacent iff sign_j * sign_k * gram_sign(j, k) == -1.
    s0 = [0] + [-gram_sign(0, j) for j in range(1, N)]
    adj0 = [set() for _ in range(N)]
    for j in range(1, N):
        for k in range(j + 1, N):
            if s0[j] * s0[k] * gram_sign(j, k) == -1:
                adj0[j].add(k)
                adj0[k].add(j)

    witness = None
    # Deterministic search for a 5-clique in adj0 (making a 6-independent set with 0)
    def find_k5(cur, pool):
        nonlocal witness
        if witness is not None:
            return
        if len(cur) == 5:
            witness = [0] + list(cur)
            return
        if len(cur) + len(pool) < 5:
            return
        for idx, u in enumerate(pool):
            nxt = [w for w in pool[idx + 1:] if w in adj0[u]]
            find_k5(cur + [u], nxt)
            if witness is not None:
                return

    find_k5([], list(range(1, N)))
    check(witness is not None and len(witness) == 6, "failed to find 6-vertex independent set")
    # Independently verify all C(6, 2) = 15 pairwise inner products equal -1/5
    # and sum the actual Gram matrix entries to confirm ||sum_{a=0}^5 u_a||^2 == 0!
    signs = [1] + [s0[j] for j in witness[1:]]
    sum_norm_sq = Fraction(0, 1)
    for a in range(6):
        for b in range(6):
            if a == b:
                ip = Fraction(1, 1)
            else:
                ip = Fraction(signs[a] * signs[b] * gram_sign(witness[a], witness[b]), 5)
                check(ip == Fraction(-1, 5), "witness inner product must be -1/5")
            sum_norm_sq += ip
    check(sum_norm_sq == 0, "regular 5-simplex (6 vertices) sum norm squared must be 0")
    print(f"    Verified exact 6-vertex regular 5-simplex independent set witness {witness} (all 15 pairs ip = -1/5): PASS.")


# ---------------------------------------------------------------------------
# 3. Finite universal-bound certificates (1 <= d <= 5000, i=3 base, samples, brackets)
# ---------------------------------------------------------------------------
def verify_universal_superlinear_bound():
    print("[3/7] Verifying finite universal-bound checks (1 <= d <= 5000, i=3 base inequalities, monotonicity samples, brackets)...")
    # Build purely self-contained Theorem 2 + simplex lower bound table for 1 <= d <= 5000
    DMAX = 5000
    lb = [d + 1 for d in range(DMAX + 1)]
    lb[0] = 0
    for i in range(1, 7):
        m = 1 << (2 * i)
        den = (1 << i) + 2
        for j in range(1, (m // 2) + 1):
            d = m + j - 1
            if d <= DMAX:
                val = ceil_div(2 * m * j, den)
                if val > lb[d]:
                    lb[d] = val
        # Part (b): d = 3m/2
        d_b = 3 * m // 2
        if d_b <= DMAX:
            val_b = ceil_div(2 * (m * (m // 2 + 1) - 1), den)
            if val_b > lb[d_b]:
                lb[d_b] = val_b
        # Part (a): d = 3m/2 + 1
        d_a = 3 * m // 2 + 1
        if d_a <= DMAX:
            val_a = ceil_div(2 * m * (m // 2 + 1), den)
            if val_a > lb[d_a]:
                lb[d_a] = val_a
    # Propagate monotonicity
    for d in range(2, DMAX + 1):
        if lb[d - 1] > lb[d]:
            lb[d] = lb[d - 1]

    # Exact integer check: chi_cong(d) > (1/11) d^{3/2}  <=>  121 * lb[d]^2 > d^3
    min_margin_d = -1
    min_ratio_sq = None
    for d in range(1, DMAX + 1):
        check(121 * lb[d] * lb[d] > d * d * d, f"universal bound failed at d={d}")
        rsq = Fraction(lb[d] * lb[d], d * d * d)
        if min_ratio_sq is None or rsq < min_ratio_sq:
            min_ratio_sq = rsq
            min_margin_d = d

    # Exact milestones
    check(lb[95] == 410, f"expected lb[95]=410, got {lb[95]}")
    check(lb[96] == 423, f"expected lb[96]=423, got {lb[96]}")
    check(lb[97] == 423, f"expected lb[97]=423, got {lb[97]}")
    check(lb[269] == 423, f"expected lb[269]=423, got {lb[269]}")
    check(lb[383] == 3641, f"expected lb[383]=3641, got {lb[383]}")
    check(lb[384] == 3670, f"expected lb[384]=3670, got {lb[384]}")
    check(lb[1535] == 30841, f"expected lb[1535]=30841, got {lb[1535]}")
    check(lb[1536] == 30901, f"expected lb[1536]=30901, got {lb[1536]}")

    # Exact rational certificates for the analytical proof for ALL i >= 3:
    # Case A (d in [3m/2 + 1, 17m/4 - 1], i >= 3):
    #   Need f(2^i) = (4^i + 2)/(2^i*(2^i + 2)) > 17^{3/2} / 88.
    f8 = Fraction((8 * 8) + 2, 8 * (8 + 2))
    check(f8 == Fraction(33, 40), "f(8) expected 33/40")
    check(f8 * f8 > Fraction(17 ** 3, 88 ** 2), "Case A i=3 certificate failed")
    #   Monotonicity for i >= 3: f(x) = (x^2 + 2)/(x(x + 2)) = 1 - (2x - 2)/(x^2 + 2x).
    #   Check f(2x) - f(x) > 0 for x >= 3:
    #   For x = 2^i >= 8: numerator of f(2x) - f(x) over 2x(x+1)(x+2) is:
    #   (2x^2 + 1)(x + 2) - (x^2 + 2)(2x + 2) = (2x^3 + 4x^2 + x + 2) - (2x^3 + 2x^2 + 4x + 4) = 2x^2 - 3x - 2 = (2x + 1)(x - 2) > 0 for all x >= 3!
    for x in (4, 8, 16, 32):
        lhs_diff = Fraction(4 * x * x + 2, 2 * x * (2 * x + 2)) - Fraction(x * x + 2, x * (x + 2))
        expected_diff = Fraction((2 * x + 1) * (x - 2), 2 * x * (x + 1) * (x + 2))
        check(lhs_diff == expected_diff and lhs_diff > 0, "Case A monotonicity identity failed")

    # Case B (d in [17m/4, 6m - 1], i >= 3):
    #   Need 88 / ((1 + 1/2^i) * 17^{3/2}) > 1.
    #   At i = 3: 88 / (9/8) = 704/9. Check (704/9)^2 > 17^3!
    check(704 * 704 > 81 * (17 ** 3), "Case B i=3 certificate failed")
    #   And 1 + 1/2^i strictly decreases with i, so Case B holds for all i >= 3!

    # Check exact rational brackets for asymptotic constants:
    # limsup >= 2*sqrt(6)/9: 24/81 = 8/27; check (54433/100000)^2 < 8/27 < (54434/100000)^2
    check(Fraction(54433, 100000) ** 2 < Fraction(8, 27) < Fraction(54434, 100000) ** 2,
          "limsup decimal bracket")
    # liminf >= 8/(17*sqrt(17)): 64/4913; check (11413/100000)^2 < 64/4913 < (11414/100000)^2
    check(Fraction(11413, 100000) ** 2 < Fraction(64, 4913) < Fraction(11414, 100000) ** 2,
          "liminf decimal bracket")
    print(f"    All 1 <= d <= {DMAX} satisfy 121*lb(d)^2 > d^3 (tightest at d={min_margin_d}, "
          f"lb={lb[min_margin_d]}); i=3 base inequalities, 4 monotonicity samples, and decimal brackets PASS.")


# ---------------------------------------------------------------------------
# 4. Exact rational Delsarte LP polynomials in Gegenbauer basis
# ---------------------------------------------------------------------------
def poly_from_roots(roots):
    p = [Fraction(1)]
    for r in roots:
        nxt = [Fraction(0)] * (len(p) + 1)
        for j, v in enumerate(p):
            nxt[j + 1] += v
            nxt[j] -= r * v
        p = nxt
    return p


def eval_poly(p, t):
    res = Fraction(0)
    pw = Fraction(1)
    for c in p:
        res += c * pw
        pw *= t
    return res


def expand_in_gegenbauer(d, coeffs_mono):
    kmax = len(coeffs_mono) - 1
    P = [[Fraction(1)], [Fraction(0), Fraction(1)]]
    for k in range(1, kmax):
        nxt = [Fraction(0)] * (k + 2)
        for j, v in enumerate(P[k]):
            nxt[j + 1] += (2 * k + d - 2) * v
        for j, v in enumerate(P[k - 1]):
            nxt[j] -= k * v
        nxt = [x * Fraction(1, k + d - 2) for x in nxt]
        P.append(nxt)
    # Verify normalization P_k(1) == 1
    for k in range(kmax + 1):
        check(sum(P[k]) == 1, f"P_{k}(1) != 1")
    rem = list(coeffs_mono)
    c = [Fraction(0)] * (kmax + 1)
    for k in range(kmax, -1, -1):
        ck = rem[k] * Fraction(1, 1)
        lead = P[k][k]
        ck = Fraction(ck.numerator * lead.denominator, ck.denominator * lead.numerator)
        c[k] = ck
        for j in range(k + 1):
            rem[j] -= ck * P[k][j]
    for j in range(kmax + 1):
        check(rem[j] == 0, "Gegenbauer expansion remainder nonzero")
    return c


def verify_delsarte_polynomials():
    print("[4/7] Verifying exact rational Delsarte Gegenbauer certificates...")
    cases = [
        ("E_8", 8, 240, [Fraction(-1), Fraction(-1, 2), Fraction(0)], 16, 15, 16),
        ("Lambda_16", 16, 4320, [Fraction(-1), Fraction(-1, 2), Fraction(-1, 4), Fraction(0), Fraction(1, 4)], 288, 15, 16),
        ("Lambda_17", 17, 5346, [Fraction(-1), Fraction(-1, 2), Fraction(-1, 4), Fraction(0), Fraction(1, 4)], 334, 17, 18),
        ("Lambda_18", 18, 7398, [Fraction(-1), Fraction(-1, 2), Fraction(-1, 4), Fraction(0), Fraction(1, 4)], 385, 20, 21),
        ("Lambda_19", 19, 10668, [Fraction(-1), Fraction(-1, 2), Fraction(-1, 4), Fraction(0), Fraction(1, 4)], 443, 25, 26),
        ("Lambda_20", 20, 17400, [Fraction(-1), Fraction(-1, 2), Fraction(-1, 4), Fraction(0), Fraction(1, 4)], 507, 35, 36),
        ("Lambda_21", 21, 27720, [Fraction(-1), Fraction(-1, 2), Fraction(-1, 4), Fraction(0), Fraction(1, 4)], 579, 48, 49),
        ("Lambda_22", 22, 49896, [Fraction(-1), Fraction(-1, 2), Fraction(-1, 4), Fraction(0), Fraction(1, 4)], 660, 76, 77),
        ("Lambda_23", 23, 93150, [Fraction(-1), Fraction(-1, 2), Fraction(-1, 4), Fraction(0), Fraction(1, 4)], 750, 125, 126),
        ("Lambda_24", 24, 196560, [Fraction(-1), Fraction(-1, 2), Fraction(-1, 4), Fraction(0), Fraction(1, 4)], 850, 232, 233),
        ("P_48p", 48, 52416000, [Fraction(-1), Fraction(-1, 2), Fraction(-1, 3), Fraction(-1, 6), Fraction(0), Fraction(1, 6), Fraction(1, 3)], 158836, 331, 332),
    ]
    for name, d, N, roots, exp_alpha_floor, exp_shell, exp_cone in cases:
        p = poly_from_roots(roots)
        for r in roots:
            check(eval_poly(p, r) == 0, f"f({r}) != 0 for {name}")
        f1 = eval_poly(p, Fraction(1))
        check(f1 > 0, f"f(1) <= 0 for {name}")
        c = expand_in_gegenbauer(d, p)
        check(c[0] > 0, f"c_0 <= 0 for {name}")
        for k, ck in enumerate(c):
            check(ck > 0, f"c_{k} <= 0 for {name}")
        # alpha <= f(1) / c_0
        alpha_ub = Fraction(f1.numerator * c[0].denominator, f1.denominator * c[0].numerator)
        af = floor_fraction(alpha_ub)
        check(af == exp_alpha_floor, f"{name}: expected floor(alpha_ub)={exp_alpha_floor}, got {af}")
        chi_shell = ceil_div(N, af)
        check(chi_shell == exp_shell, f"{name}: expected chi_shell={exp_shell}, got {chi_shell}")
        check(chi_shell + 1 == exp_cone, f"{name}: expected chi_cone={exp_cone}")
        # Check exact displayed coefficients and ratios for Lambda_24 and P_48p
        if name == "Lambda_24":
            check(c == [
                Fraction(11, 3328), Fraction(29, 728), Fraction(391, 1792),
                Fraction(851, 1248), Fraction(1725, 1456), Fraction(115, 168),
            ], f"Leech d=24 Gegenbauer coeffs mismatch: {c}")
            check(alpha_ub == Fraction(9360, 11), f"Leech alpha_ub expected 9360/11, got {alpha_ub}")
        if name == "P_48p":
            check(c[0] == Fraction(11, 673920), f"P_48p c_0 mismatch: {c[0]}")
            check(alpha_ub == Fraction(1747200, 11), f"P_48p alpha_ub expected 1747200/11, got {alpha_ub}")
    print("    All 11 exact rational Gegenbauer certificates (E_8, Lambda_16..24, P_48p): PASS.")


# ---------------------------------------------------------------------------
# 5. Exact E_8 root system (240 roots) and sharp 16-element independent set
# ---------------------------------------------------------------------------
def verify_e8():
    print("[5/7] Verifying E_8 root system (240 roots, inner products, sharp alpha=16)...")
    # Scale E_8 roots by 2 so all coordinates are integers and norm^2 = 8:
    # Type A: (+-2, +-2, 0^6) -> 28 * 4 = 112 vectors
    # Type B: (+-1)^8 with even number of -1s -> 128 vectors
    roots = []
    for i in range(8):
        for j in range(i + 1, 8):
            for si in (-2, 2):
                for sj in (-2, 2):
                    v = [0] * 8
                    v[i] = si
                    v[j] = sj
                    roots.append(tuple(v))
    for mask in range(256):
        if mask.bit_count() % 2 == 0:
            roots.append(tuple(-1 if ((mask >> k) & 1) else 1 for k in range(8)))
    check(len(roots) == 240, "E_8 must have 240 roots")
    check(len(set(roots)) == 240, "E_8 roots must be distinct")
    allowed = {-8, -4, 0, 4}
    for idx1, u in enumerate(roots):
        check(sum(x * x for x in u) == 8, "E_8 norm^2 != 8")
        for idx2 in range(idx1 + 1, 240):
            v = roots[idx2]
            ip = sum(u[k] * v[k] for k in range(8))
            check(ip in allowed, f"unexpected E_8 inner product {ip}")
    # Verify 16-vector independent set witness: +-2 e_{2k} +- 2 e_{2k+1} for k=0..3
    indep = []
    for k in range(4):
        for s1 in (-2, 2):
            for s2 in (-2, 2):
                v = [0] * 8
                v[2 * k] = s1
                v[2 * k + 1] = s2
                indep.append(tuple(v))
    check(len(indep) == 16, "witness size != 16")
    root_set = set(roots)
    for idx1, u in enumerate(indep):
        check(u in root_set, "witness vector not in E_8")
        for idx2 in range(idx1 + 1, 16):
            v = indep[idx2]
            ip = sum(u[k] * v[k] for k in range(8))
            check(ip <= 0, "witness has adjacent pair in E_8")
    print("    All 240 E_8 roots, all 28,680 pairwise inner products, and sharp alpha=16 witness: PASS.")


# ---------------------------------------------------------------------------
# 6. Exact Golay G_24, Leech Lambda_24 (196,560), and laminated Lambda_16..23
# ---------------------------------------------------------------------------
def verify_golay_leech_laminated():
    print("[6/7] Verifying Golay G_24, Leech Lambda_24 (196,560), and laminated Lambda_16..23...")
    qr11 = {(x * x) % 11 for x in range(1, 11)}
    B = [[0] + [1] * 11]
    for i in range(11):
        B.append([1] + [1 if (((j - i) % 11) in qr11 or j == i) else 0 for j in range(11)])
    gen_rows = []
    for i in range(12):
        mask = 1 << i
        for j in range(12):
            if B[i][j]:
                mask |= (1 << (12 + j))
        gen_rows.append(mask)
    codewords = [0]
    for r in gen_rows:
        codewords = codewords + [c ^ r for c in codewords]
    check(len(codewords) == 4096, "G_24 size != 4096")
    wt_dist = Counter(c.bit_count() for c in codewords)
    check(dict(wt_dist) == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}, "G_24 weight distribution mismatch")
    # Verify G_24 is self-orthogonal (hence self-dual) over GF(2)
    for i in range(12):
        for j in range(i, 12):
            check(((gen_rows[i] & gen_rows[j]).bit_count() & 1) == 0, "G_24 not self-orthogonal")

    octads = [c for c in codewords if c.bit_count() == 8]
    check(len(octads) == 759, "octad count != 759")
    # Pick first octad O = pos[0..7] and build Bourbaki E_8 simple roots a1..a8 supported on O!
    pos = [j for j in range(24) if (octads[0] >> j) & 1]
    check(len(pos) == 8, "octad weight != 8")
    p0, p1, p2, p3, p4, p5, p6, p7 = pos

    # Bourbaki E_8 roots (scaled by 4, norm^2 = 32, in Lambda_24):
    # a1 = (2, -2, -2, -2, -2, -2, -2, 2)  (6 minus signs -> even!)
    # a2 = (4, 4, 0, 0, 0, 0, 0, 0)
    # a3 = (-4, 4, 0, 0, 0, 0, 0, 0)
    # a4 = (0, -4, 4, 0, 0, 0, 0, 0)
    # a5 = (0, 0, -4, 4, 0, 0, 0, 0)
    # a6 = (0, 0, 0, -4, 4, 0, 0, 0)
    # a7 = (0, 0, 0, 0, -4, 4, 0, 0)
    # a8 = (0, 0, 0, 0, 0, -4, 4, 0)
    e8_coords = {
        "a1": (2, -2, -2, -2, -2, -2, -2, 2),
        "a2": (4, 4, 0, 0, 0, 0, 0, 0),
        "a3": (-4, 4, 0, 0, 0, 0, 0, 0),
        "a4": (0, -4, 4, 0, 0, 0, 0, 0),
        "a5": (0, 0, -4, 4, 0, 0, 0, 0),
        "a6": (0, 0, 0, -4, 4, 0, 0, 0),
        "a7": (0, 0, 0, 0, -4, 4, 0, 0),
        "a8": (0, 0, 0, 0, 0, -4, 4, 0),
    }
    e8_names = ["a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8"]
    # Verify exact E_8 Gram matrix (all diagonal 32, tree edges -16, non-edges 0)
    e8_edges = {("a1", "a3"), ("a2", "a4"), ("a3", "a4"), ("a4", "a5"), ("a5", "a6"), ("a6", "a7"), ("a7", "a8")}
    for r1 in e8_names:
        for r2 in e8_names:
            c1, c2 = e8_coords[r1], e8_coords[r2]
            dot = sum(c1[k] * c2[k] for k in range(8))
            if r1 == r2:
                check(dot == 32, f"E_8 root {r1} norm^2 != 32")
            elif (r1, r2) in e8_edges or (r2, r1) in e8_edges:
                check(dot == -16, f"E_8 edge ({r1},{r2}) dot != -16")
            else:
                check(dot == 0, f"E_8 non-edge ({r1},{r2}) dot != 0")

    # Notice EVERY orthogonality condition for Lambda_23..Lambda_16 depends ONLY on the 8 coordinates in `pos`!
    # Let (y0..y7) = (v[p0]..v[p7]). The 8 orthogonality conditions are:
    #   orth(a4): y1 == y2
    #   orth(a5): y2 == y3
    #   orth(a3): y0 == y1
    #   orth(a2): y0 == -y1
    #   orth(a6): y3 == y4
    #   orth(a7): y4 == y5
    #   orth(a8): y5 == y6
    #   orth(a1): y0 - y1 - y2 - y3 - y4 - y5 - y6 + y7 == 0
    # So we can count ALL 196,560 minimal vectors of Lambda_24 AND all 8 laminated cross-sections
    # directly on the exact vectors in < 0.3 seconds in pure stdlib Python!
    counts = {d: 0 for d in range(16, 25)}
    pos_idx = {coord: k for k, coord in enumerate(pos)}

    def tally(y0, y1, y2, y3, y4, y5, y6, y7, mult=1):
        counts[24] += mult
        if y1 == y2:  # orth a4 -> Lambda_23
            counts[23] += mult
            if y2 == y3:  # orth a4, a5 -> Lambda_22
                counts[22] += mult
                if y0 == y1:  # orth a3, a4, a5 -> Lambda_21
                    counts[21] += mult
                    if y0 == -y1:  # orth a2, a3, a4, a5 (so y0=y1=y2=y3=0) -> Lambda_20
                        counts[20] += mult
                        if y3 == y4:  # orth D_5 (y0..y4 = 0) -> Lambda_19
                            counts[19] += mult
                            if y0 - y1 - y2 - y3 - y4 - y5 - y6 + y7 == 0:  # orth E_6 -> Lambda_18
                                counts[18] += mult
                                if y4 == y5:  # orth E_7 -> Lambda_17
                                    counts[17] += mult
                                    if y5 == y6:  # orth E_8 -> Lambda_16
                                        counts[16] += mult

    # Type 1: (+-4, +-4, 0^{22}) -> 1104 vectors
    t1_total = 0
    for i in range(24):
        ki = pos_idx.get(i, -1)
        for j in range(i + 1, 24):
            kj = pos_idx.get(j, -1)
            if ki == -1 and kj == -1:
                tally(0, 0, 0, 0, 0, 0, 0, 0, 4)
                t1_total += 4
            else:
                for si in (-4, 4):
                    for sj in (-4, 4):
                        y = [0] * 8
                        if ki != -1:
                            y[ki] = si
                        if kj != -1:
                            y[kj] = sj
                        tally(y[0], y[1], y[2], y[3], y[4], y[5], y[6], y[7], 1)
                        t1_total += 1
    check(t1_total == 1104, "Type 1 count != 1104")

    # Type 2: (+-2)^8 on each octad c, even # of minus signs -> 759 * 128 = 97,152 vectors
    t2_total = 0
    for c in octads:
        # Intersect octad c with pos (only intersection sizes 0, 2, 4, 8 occur in G_24)
        inter = [k for k in range(8) if (c >> pos[k]) & 1]
        r = len(inter)
        if r == 0:
            tally(0, 0, 0, 0, 0, 0, 0, 0, 128)
            t2_total += 128
        elif r == 8:
            # All 128 even-parity sign assignments on the 8 positions
            for mask in range(256):
                if (mask.bit_count() & 1) == 0:
                    y = [-2 if ((mask >> k) & 1) else 2 for k in range(8)]
                    tally(y[0], y[1], y[2], y[3], y[4], y[5], y[6], y[7], 1)
                    t2_total += 1
        else:
            # r in {2, 4}: for each of the 2^r sign patterns on `inter`, there are 2^{8-r-1} even completions outside
            mult = 1 << (7 - r)
            for mask in range(1 << r):
                y = [0] * 8
                for idx_k, k in enumerate(inter):
                    y[k] = -2 if ((mask >> idx_k) & 1) else 2
                tally(y[0], y[1], y[2], y[3], y[4], y[5], y[6], y[7], mult)
                t2_total += mult
    check(t2_total == 97152, "Type 2 count != 97152")

    # Type 3: 4096 codewords x 24 positions of +-3 -> 98,304 vectors
    # For each codeword c, base coordinates on pos are b_k = -1 if bit pos[k] of c is 1 else +1.
    # For the 16 positions i NOT in pos: y = (b0..b7) (multiplicity 16).
    # For each of the 8 positions pos[k]: flip and triple y[k] -> -3 * b_k (multiplicity 1).
    t3_total = 0
    for c in codewords:
        b = [-1 if ((c >> pos[k]) & 1) else 1 for k in range(8)]
        # Verify sum of full vector == 4 (mod 8) holds automatically for all 24 choices of i:
        # wt(c) in {0, 8, 12, 16, 24} => 2*wt(c) == 0 (mod 8), and 24 - 2*wt(c) +- 4 == 4 (mod 8)!
        tally(b[0], b[1], b[2], b[3], b[4], b[5], b[6], b[7], 16)
        t3_total += 16
        for k in range(8):
            old = b[k]
            b[k] = -3 * old
            tally(b[0], b[1], b[2], b[3], b[4], b[5], b[6], b[7], 1)
            b[k] = old
            t3_total += 1
    check(t3_total == 98304, "Type 3 count != 98304")

    expected_counts = {
        24: 196560,
        23: 93150,
        22: 49896,
        21: 27720,
        20: 17400,
        19: 10668,
        18: 7398,
        17: 5346,
        16: 4320,
    }
    for d in range(16, 25):
        check(counts[d] == expected_counts[d],
              f"Lambda_{d} count mismatch: got {counts[d]}, expected {expected_counts[d]}")
    print("    Verified Lambda_24 (196,560) and all 8 laminated cross-sections Lambda_16..23: PASS.")


# ---------------------------------------------------------------------------
# 7. Exact modular-form kissing number of extremal 48-dim even unimodular lattice
# ---------------------------------------------------------------------------
def verify_p48_theta():
    print("[7/7] Verifying exact modular-form kissing number of extremal d=48 lattice (52,416,000)...")
    def pmul(a, b):
        res = [0, 0, 0, 0]
        for i in range(4):
            for j in range(4 - i):
                res[i + j] += a[i] * b[j]
        return res

    # E_4(q) = 1 + 240*sum_{n>=1} sigma_3(n) q^n
    # sigma_3(1)=1, sigma_3(2)=9, sigma_3(3)=28
    E4 = [1, 240 * 1, 240 * 9, 240 * 28]
    # Delta(q) = q * prod_{m>=1} (1 - q^m)^{24} = q - 24 q^2 + 252 q^3 + O(q^4)
    # Compute (1 - q)^{24} * (1 - q^2)^{24} up to q^2 directly:
    # (1 - q)^{24} = 1 - 24 q + 276 q^2 + ...
    # (1 - q^2)^{24} = 1 - 24 q^2 + ...
    # product up to q^2 = 1 - 24 q + (276 - 24) q^2 = 1 - 24 q + 252 q^2
    c2_binom = 24 * 23 // 2
    Delta = [0, 1, -24, c2_binom - 24]
    check(Delta == [0, 1, -24, 252], "Delta expansion mismatch")

    E4_3 = pmul(pmul(E4, E4), E4)
    E4_6 = pmul(E4_3, E4_3)
    E4_3_D = pmul(E4_3, Delta)
    D_2 = pmul(Delta, Delta)
    # Unique extremal form Theta = E4^6 + c1 * E4^3 * Delta + c2 * Delta^2 with q^1, q^2 coeffs = 0
    check(E4_6[1] % E4_3_D[1] == 0, "c1 integrality")
    c1 = -(E4_6[1] // E4_3_D[1])
    rem2 = E4_6[2] + c1 * E4_3_D[2]
    check(rem2 % D_2[2] == 0, "c2 integrality")
    c2 = -(rem2 // D_2[2])
    theta = [E4_6[k] + c1 * E4_3_D[k] + c2 * D_2[k] for k in range(4)]
    check(c1 == -1440 and c2 == 125280, "modular-form coefficients mismatch")
    check(theta == [1, 0, 0, 52416000], f"unexpected theta series {theta}")
    # Also verify Corollary 4 independence ratio bounds
    check(Fraction(850, 196561) < Fraction(4325, 1000000), "Leech cone ratio decimal")
    check(Fraction(158836, 52416001) < Fraction(3031, 1000000), "P_48p cone ratio decimal")
    print("    Verified Theta_{P_48p}(q) = 1 + 52,416,000 q^3 + O(q^4) and Corollary 4 ratios: PASS.")


def main():
    verify_kerdock_and_mubs()
    verify_rankin_sharpness_i2()
    verify_universal_superlinear_bound()
    verify_delsarte_polynomials()
    verify_e8()
    verify_golay_leech_laminated()
    verify_p48_theta()
    print("ALL 7 VERIFICATION SUITES PASSED.")


if __name__ == "__main__":
    main()
