#!/usr/bin/env python3
"""Exact integer verification for reduced finitary power monoid counterexamples,
sharpness bounds, prime-group inflations, 0-direct unions, and torsion counting formulas.
Zero external imports, zero floating-point operations, zero true-division operators.
"""


def fail(msg):
    raise RuntimeError("VERIFICATION FAILED: " + msg)


def check(cond, msg):
    if not cond:
        fail(msg)


def popcount(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def check_monoid(n, mult, require_comm, label):
    check(len(mult) == n, label + ": wrong row count")
    for i in range(n):
        check(len(mult[i]) == n, label + ": wrong col count")
        check(mult[0][i] == i and mult[i][0] == i, label + ": 0 is not identity")
        for j in range(n):
            v = mult[i][j]
            check(0 <= v < n, label + ": entry out of range")
            if require_comm:
                check(mult[i][j] == mult[j][i], label + ": not commutative")
    for i in range(n):
        for j in range(n):
            ij = mult[i][j]
            for k in range(n):
                if mult[ij][k] != mult[i][mult[j][k]]:
                    fail(label + ": associativity failed at " + str((i, j, k)))


def build_power_table(n, mult):
    size = 1 << (n - 1)
    prod_bit = [[0] * (n - 1) for _ in range(n - 1)]
    for i in range(n - 1):
        for j in range(n - 1):
            p = mult[i + 1][j + 1]
            prod_bit[i][j] = 0 if p == 0 else (1 << (p - 1))
    tbl = [[0] * size for _ in range(size)]
    for a in range(size):
        bits_a = [i for i in range(n - 1) if (a >> i) & 1]
        row_a = tbl[a]
        for b in range(size):
            res = a | b
            for i in bits_a:
                rem = b
                while rem:
                    lsb = rem & -rem
                    j = lsb.bit_length() - 1
                    res |= prod_bit[i][j]
                    rem ^= lsb
            row_a[b] = res
    return tbl


def make_H_p(p):
    """Commutative monoid H_p of order 2p + 1:
    0 = 1_H; 1..p = Z_p (x -> x-1); p+1..2p = Z_p' (x -> x-p-1).
    Product on (1..2p) projects to Z_p and adds mod p inside 1..p.
    """
    n = 2 * p + 1
    m = [[0] * n for _ in range(n)]
    for i in range(n):
        m[0][i] = i
        m[i][0] = i
    for i in range(1, n):
        ai = (i - 1) % p
        for j in range(1, n):
            aj = (j - 1) % p
            m[i][j] = 1 + ((ai + aj) % p)
    return m


def gen_perms(items):
    if len(items) <= 1:
        return [list(items)]
    out = []
    for idx in range(len(items)):
        head = items[idx]
        rest = items[:idx] + items[idx + 1:]
        for tail in gen_perms(rest):
            out.append([head] + tail)
    return out


def verify_order_5_minimal_counterexample():
    m2 = make_H_p(2)
    check_monoid(5, m2, True, "H_2")

    # Verify Aut(H_2) is trivial
    aut_H2 = 0
    for perm in gen_perms([1, 2, 3, 4]):
        p = [0] + perm
        ok = True
        for i in range(5):
            for j in range(5):
                if p[m2[i][j]] != m2[p[i]][p[j]]:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            aut_H2 += 1
    check(aut_H2 == 1, "H_2 should have trivial automorphism group")

    # Build 16x16 table of P_{fin,1}(H_2)
    tbl = build_power_table(5, m2)
    # Elements: bit 0 = e (1), bit 1 = g (2), bit 2 = e' (3), bit 3 = g' (4)
    # U = {1_H, e', g'} -> bits 2, 3 -> mask 12 (size 3)
    # V = {1_H, e', g', e} -> bits 0, 2, 3 -> mask 13 (size 4)
    u_mask = 12
    v_mask = 13
    check(1 + popcount(u_mask) == 3, "U must have size 3")
    check(1 + popcount(v_mask) == 4, "V must have size 4")

    tau = list(range(16))
    tau[u_mask] = v_mask
    tau[v_mask] = u_mask

    # Verify tau is an involutive monoid automorphism with trivial pullback
    for x in range(16):
        check(tau[tau[x]] == x, "tau is not an involution")
    for bit in [1, 2, 4, 8]:
        check(tau[bit] == bit, "tau pullback is not identity")
    for a in range(16):
        for b in range(16):
            check(tau[tbl[a][b]] == tbl[tau[a]][tau[b]], "tau is not a homomorphism")

    # Exhaustively compute full Aut(P_{fin,1}(H_2)) using Tringali-Yan Theorem 3.2
    # (0 -> 0, 15 -> 15, atoms {1,2,4,8} map to {1,2,4,8})
    atoms = [1, 2, 4, 8]
    in_deg = [0] * 16
    for a in range(16):
        for b in range(16):
            in_deg[tbl[a][b]] += 1
    sig = [
        (in_deg[x], len(set(tbl[x])), tbl[x][x] == x)
        for x in range(16)
    ]
    all_auts = []
    for perm in gen_perms(atoms):
        f = {0: 0, 15: 15}
        inv = {0: 0, 15: 15}
        ok = True
        for a, b in zip(atoms, perm):
            if sig[a] != sig[b]:
                ok = False
                break
            f[a] = b
            inv[b] = a
        if not ok:
            continue
        changed = True
        while changed and ok:
            changed = False
            keys = list(f.keys())
            for x in keys:
                for y in keys:
                    p1 = tbl[x][y]
                    p2 = tbl[f[x]][f[y]]
                    if p1 in f:
                        if f[p1] != p2:
                            ok = False
                            break
                    else:
                        if p2 in inv or sig[p1] != sig[p2]:
                            ok = False
                            break
                        f[p1] = p2
                        inv[p2] = p1
                        changed = True
                if not ok:
                    break
        if not ok:
            continue
        rem = [x for x in range(16) if x not in f]

        def backtrack(idx):
            if idx == len(rem):
                for a in range(16):
                    for b in range(16):
                        if f[tbl[a][b]] != tbl[f[a]][f[b]]:
                            return
                all_auts.append([f[x] for x in range(16)])
                return
            x = rem[idx]
            for y in range(16):
                if y in inv or sig[x] != sig[y]:
                    continue
                f[x] = y
                inv[y] = x
                backtrack(idx + 1)
                del f[x]
                del inv[y]

        backtrack(0)

    check(len(all_auts) == 2, "Expected |Aut(P_{fin,1}(H_2))| = 2, got " + str(len(all_auts)))
    check(list(range(16)) in all_auts and tau in all_auts, "Aut(P_{fin,1}(H_2)) must be {id, tau}")
    print("[PASS] Theorem 1.1(a): Order-5 commutative monoid H_2 verified; |Aut(H_2)| = 1, |Aut(P_{fin,1}(H_2))| = 2, tau swaps size 3 <-> 4.")


def verify_sharpness_order_le_4():
    # Enumerate ALL associative monoids of order n = 2, 3, 4 on {0..n-1} with identity 0
    # and confirm in every case that H (mask (1<<(n-1))-1) is the unique absorbing zero of P_{fin,1}(H).
    counts = {}
    for n in [2, 3, 4]:
        k = n - 1
        total_monoids = 0
        # k x k entries each in 0..n-1
        num_entries = k * k
        # Backtrack with partial associativity pruning
        m = [[-1] * n for _ in range(n)]
        for i in range(n):
            m[0][i] = i
            m[i][0] = i
        cells = [(i, j) for i in range(1, n) for j in range(1, n)]

        def check_partial():
            for i in range(1, n):
                for j in range(1, n):
                    ij = m[i][j]
                    if ij == -1:
                        continue
                    for r in range(1, n):
                        jr = m[j][r]
                        if jr == -1:
                            continue
                        lhs = m[ij][r]
                        rhs = m[i][jr]
                        if lhs != -1 and rhs != -1 and lhs != rhs:
                            return False
            return True

        def bt(idx):
            nonlocal total_monoids
            if idx == num_entries:
                total_monoids += 1
                tbl = build_power_table(n, m)
                sz = 1 << (n - 1)
                top = sz - 1
                zeros = []
                for z in range(sz):
                    is_z = True
                    for x in range(sz):
                        if tbl[z][x] != z or tbl[x][z] != z:
                            is_z = False
                            break
                    if is_z:
                        zeros.append(z)
                check(zeros == [top], "Non-unique absorbing zero at n=" + str(n))
                return
            i, j = cells[idx]
            for val in range(n):
                m[i][j] = val
                if check_partial():
                    bt(idx + 1)
            m[i][j] = -1

        bt(0)
        counts[n] = total_monoids

    # Exact counts of labeled associative monoids with fixed identity 0:
    # n=2: 2; n=3: 11; n=4: 156.
    check(counts[2] == 2, "Expected 2 labeled monoids of order 2")
    check(counts[3] == 11, "Expected 11 labeled monoids of order 3")
    check(counts[4] == 156, "Expected 156 labeled monoids of order 4")
    print("[PASS] Theorem 1.1(b): All labeled monoids of order 2, 3, 4 verified (counts: n=2:" +
          str(counts[2]) + ", n=3:" + str(counts[3]) + ", n=4:" + str(counts[4]) +
          "); unique absorbing zero H confirmed in every case.")


def verify_non_isomorphic_order_6_pair():
    m2 = make_H_p(2)

    def adjoin_top(base, u_sq_is_1):
        n = len(base)
        res = [[0] * (n + 1) for _ in range(n + 1)]
        for i in range(n + 1):
            res[0][i] = i
            res[i][0] = i
        res[1][1] = 0 if u_sq_is_1 else 1
        for i in range(2, n + 1):
            res[1][i] = i
            res[i][1] = i
            for j in range(2, n + 1):
                res[i][j] = base[i - 1][j - 1] + 1
        return res

    H6 = adjoin_top(m2, True)
    K6 = adjoin_top(m2, False)
    check_monoid(6, H6, True, "H_6")
    check_monoid(6, K6, True, "K_6")

    # Verify non-isomorphism via unit counts: H6 has 2 units ({0, 1}), K6 has 1 unit ({0})
    units_H6 = [x for x in range(6) if any(H6[x][y] == 0 and H6[y][x] == 0 for y in range(6))]
    units_K6 = [x for x in range(6) if any(K6[x][y] == 0 and K6[y][x] == 0 for y in range(6))]
    check(len(units_H6) == 2 and len(units_K6) == 1, "Unit count mismatch for H_6 vs K_6")

    tblH = build_power_table(6, H6)
    tblK = build_power_table(6, K6)
    check(tblH == tblK, "Expected identical multiplication tables for P_{fin,1}(H_6) and P_{fin,1}(K_6)")

    # Elements of H_6 / K_6: 0=1, 1=u (bit 0), 2=e (bit 1), 3=g (bit 2), 4=e' (bit 3), 5=g' (bit 4)
    # Swap U={1, e', g'} (mask 24, size 3) <-> V={1, e', g', e} (mask 26, size 4)
    # and U u {u} (mask 25, size 4) <-> V u {u} (mask 27, size 5)
    f = list(range(32))
    f[24], f[26] = 26, 24
    f[25], f[27] = 27, 25
    check(1 + popcount(24) == 3 and 1 + popcount(26) == 4, "Size check for U, V in H_6")
    check(1 + popcount(25) == 4 and 1 + popcount(27) == 5, "Size check for U u {u}, V u {u} in H_6")
    for a in range(32):
        for b in range(32):
            check(f[tblH[a][b]] == tblK[f[a]][f[b]], "f is not an isomorphism P(H_6) -> P(K_6)")
    print("[PASS] Theorem 1.1(c): Non-isomorphic 6-element commutative monoids H_6 !~= K_6 verified; isomorphism f shifts sizes 3 <-> 4 and 4 <-> 5 across all 1024 pairs.")


def verify_prime_inflations():
    for p in [2, 3, 5]:
        n = 2 * p + 1
        m = make_H_p(p)
        check_monoid(n, m, True, "H_" + str(p))
        tbl = build_power_table(n, m)
        sz = 1 << (n - 1)
        top = sz - 1
        g_prime_mask = ((1 << p) - 1) << p

        # Compute exact set of nontrivial products A*B (A, B != 0)
        reducible = [False] * sz
        for a in range(1, sz):
            row_a = tbl[a]
            for b in range(1, sz):
                reducible[row_a[b]] = True

        # Check all U_T = {1_H} u Z_p' u T for T subseteq Z_p (T != Z_p)
        irred_T = []
        for t in range((1 << p) - 1):
            u = g_prime_mask | t
            # Verify U_T * X = X * U_T = H_p for all X != {1_H}
            for x in range(1, sz):
                check(tbl[u][x] == top and tbl[x][u] == top,
                      "U_T failed full-absorption at p=" + str(p))
            if not reducible[u]:
                irred_T.append(t)

        if p == 2:
            # Exact irreducible T: emptyset (0) and {0} (bit 0 -> 1)
            check(irred_T == [0, 1], "p=2 irreducible T mismatch: " + str(irred_T))
        else:
            # Exact irreducible T: all T with |T| <= p - 2
            expected = [t for t in range(1 << p) if popcount(t) <= p - 2]
            check(irred_T == expected, "p=" + str(p) + " irreducible T mismatch")
            check(len(irred_T) == (1 << p) - p - 1, "Expected 2^p - p - 1 irreducibles")
            # Explicitly check a cyclic shift permutation of all irreducibles is an automorphism
            perm_map = list(range(sz))
            irred_masks = [g_prime_mask | t for t in irred_T]
            for idx in range(len(irred_masks)):
                perm_map[irred_masks[idx]] = irred_masks[(idx + 1) % len(irred_masks)]
            # Verify homomorphism property on sample/all pairs:
            # For p=3 (sz=64) check all 4096 pairs; for p=5 (sz=1024) check all 1024*1024 pairs!
            for a in range(sz):
                pa = perm_map[a]
                row_a = tbl[a]
                row_pa = tbl[pa]
                for b in range(sz):
                    if perm_map[row_a[b]] != row_pa[perm_map[b]]:
                        fail("Cyclic automorphism failed at p=" + str(p))
        max_gap = 1 if p == 2 else (p - 2)
        print("[PASS] Theorem 1.2(a): H_" + str(p) + " (order " + str(n) + ", |P|=" + str(sz) +
              ") verified; |U_p|=" + str(len(irred_T)) + ", max cardinality gap=" + str(max_gap) + ".")


def verify_zero_direct_union():
    # r = 2 copies of H_2 with shared identity 0 and absorbing zero 1 (order 10, |P| = 512)
    r = 2
    n = 2 + 4 * r
    m = [[0] * n for _ in range(n)]
    for a in range(n):
        m[0][a] = a
        m[a][0] = a
    for a in range(1, n):
        m[1][a] = 1
        m[a][1] = 1
    for a in range(2, n):
        ca = (a - 2) // 4
        oa = (a - 2) % 4
        for b in range(2, n):
            cb = (b - 2) // 4
            ob = (b - 2) % 4
            if ca != cb:
                m[a][b] = 1
            else:
                m[a][b] = 2 + 4 * ca + ((oa + ob) % 2)
    check_monoid(n, m, True, "M_2")
    tbl = build_power_table(n, m)
    sz = 1 << (n - 1)
    phi = [0] * sz
    for mask in range(sz):
        res = mask
        for c in range(r):
            sub = (mask >> (1 + 4 * c)) & 15
            if sub == 12 or sub == 13:
                res ^= 1 << (1 + 4 * c)
        phi[mask] = res
    for x in range(sz):
        check(phi[phi[x]] == x, "Phi is not an involution on M_2")
    for a in range(sz):
        pa = phi[a]
        row_a = tbl[a]
        row_pa = tbl[pa]
        for b in range(sz):
            if phi[row_a[b]] != row_pa[phi[b]]:
                fail("Phi is not a homomorphism on M_2")
    # Check element X = {1_M, e'_1, g'_1, e'_2, g'_2} (size 5) maps to size 7 (gap 2)
    x_mask = (12 << 1) | (12 << 5)
    y_mask = phi[x_mask]
    check(1 + popcount(x_mask) == 5 and 1 + popcount(y_mask) == 7, "M_2 cardinality shift 5 -> 7 failed")
    print("[PASS] Theorem 1.2(b): 0-direct-union M_2 (order 10, |P|=512) verified across all 262,144 pairs; Phi shifts size 5 <-> 7.")


def verify_torsion_counting_constants():
    # Verify exact solution counts c_0(p) and c_1(p) for I u (I + 1) = Z/pZ for primes p in {2,3,5,7,11}
    # and check the coset equation {0, a} + Z = <a> + X directly on Z_3 x Z_2.
    expected = {2: (3, 2), 3: (4, 3), 5: (11, 8), 7: (29, 21), 11: (199, 144)}
    for p, (exp_c0, exp_c1) in expected.items():
        c0 = 0
        c1 = 0
        full = (1 << p) - 1
        for mask in range(1 << p):
            shifted = ((mask << 1) & full) | (mask >> (p - 1))
            if (mask | shifted) == full:
                c0 += 1
                if mask & 1:
                    c1 += 1
        check(c0 == exp_c0 and c1 == exp_c1, "c_0/c_1 mismatch at p=" + str(p))
        check(c0 >= 3 and c1 >= 1, "Lower bound failed at p=" + str(p))

    # Direct check on finite group G = Z_3 x Z_2 (order 6) with a = (1, 0) of order 3,
    # X = {(0, 0), (0, 1)} (size 2, disjoint from <a>-translates except within cosets)
    # Wait: elements (r, s) indexed 2*r + s (0..5), identity = 0 = (0, 0), a = (1, 0) = 2.
    mG = [[0] * 6 for _ in range(6)]
    for r1 in range(3):
        for s1 in range(2):
            i = 2 * r1 + s1
            for r2 in range(3):
                for s2 in range(2):
                    j = 2 * r2 + s2
                    mG[i][j] = 2 * ((r1 + r2) % 3) + ((s1 + s2) % 2)
    tblG = build_power_table(6, mG)
    # {0, a} has element 2 -> bit 1 -> mask 2
    # <a> = {0, 2, 4} -> bits 1, 3 -> mask 10
    # X = {0, 1} (element (0,1) -> bit 0 -> mask 1, |X|=2)
    a_set = 2
    sub_a = 10
    x_set = 1
    rhs = tblG[sub_a][x_set]
    sols = sum(1 for z in range(32) if tblG[a_set][z] == rhs)
    # Expected: c_1(3) * c_0(3)^(2-1) = 3 * 4 = 12
    check(sols == 12, "Coset equation solution count failed on Z_3 x Z_2: got " + str(sols))
    print("[PASS] Theorem 1.4: Exact prime-cycle cover counts c_0(p), c_1(p) verified for p in {2,3,5,7,11} and coset count verified on Z_3 x Z_2.")


def main():
    verify_order_5_minimal_counterexample()
    verify_sharpness_order_le_4()
    verify_non_isomorphic_order_6_pair()
    verify_prime_inflations()
    verify_zero_direct_union()
    verify_torsion_counting_constants()
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
