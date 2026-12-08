#!/usr/bin/env python3
"""Exact integer verification of purely non-free conformal surface actions.

Self-contained zero-import exact integer verifier accompanying the paper
"Purely Non-Free Conformal Actions on Surfaces of Odd Genus".
"""


def fail(msg):
    raise SystemExit("FAIL: " + msg)


def gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return (a // gcd(a, b)) * b


def is_prime(n):
    if n < 2:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    d = 5
    while d * d <= n:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True


def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def modinv(a, m):
    g, x, _ = egcd(a % m, m)
    if g != 1:
        fail("modinv does not exist")
    return x % m


def check_riemann_hurwitz_triangle(order_g, m1, m2, m3, expected_g):
    """Exact cross-multiplied Riemann-Hurwitz check for (0; m1, m2, m3):
    2 * (g - 1) * m1 * m2 * m3 == |G| * (m1*m2*m3 - m2*m3 - m1*m3 - m1*m2).
    """
    lhs = 2 * (expected_g - 1) * m1 * m2 * m3
    rhs = order_g * (m1 * m2 * m3 - m2 * m3 - m1 * m3 - m1 * m2)
    if lhs != rhs:
        fail("Riemann-Hurwitz mismatch for order=" + str(order_g))


def element_order(e, ident, mul):
    cur = e
    k = 1
    while cur != ident:
        cur = mul(cur, e)
        k += 1
        if k > 10000:
            fail("element order exceeded bound")
    return k


def cyclic_powers(e, ident, mul):
    out = set()
    cur = ident
    while cur not in out:
        out.add(cur)
        cur = mul(cur, e)
    return out


def generate_subgroup(gens, ident, mul):
    seen = {ident}
    frontier = [ident]
    while frontier:
        cur = frontier.pop()
        for g in gens:
            nxt = mul(cur, g)
            if nxt not in seen:
                seen.add(nxt)
                frontier.append(nxt)
    return seen


def verify_gpnf_from_group(elements, ident, mul, inv, x, y, z, m1, m2, m3, expected_g):
    """Verify exact generation, generator orders, xyz=1, gpnf coverage, and RH."""
    order_g = len(elements)
    if mul(mul(x, y), z) != ident:
        fail("xyz != 1")
    if element_order(x, ident, mul) != m1:
        fail("ord(x) != m1")
    if element_order(y, ident, mul) != m2:
        fail("ord(y) != m2")
    if element_order(z, ident, mul) != m3:
        fail("ord(z) != m3")
    sub = generate_subgroup([x, y], ident, mul)
    if len(sub) != order_g:
        fail("generators do not generate full group")
    base = cyclic_powers(x, ident, mul) | cyclic_powers(y, ident, mul) | cyclic_powers(z, ident, mul)
    covered = set()
    for g in elements:
        ginv = inv(g)
        for b in base:
            covered.add(mul(mul(g, b), ginv))
    if len(covered) != order_g:
        fail("action is not gpnf: covered " + str(len(covered)) + " of " + str(order_g))
    check_riemann_hurwitz_triangle(order_g, m1, m2, m3, expected_g)


def check_1_wiman_cyclic():
    """Theorem 1.1(a): C_{4g+2} gpnf (2, 2g+1, 4g+2)-action for all 2 <= g <= 40."""
    for g in range(2, 41):
        n = 4 * g + 2
        ident = 0
        mul = lambda a, b, mod=n: (a + b) % mod
        inv = lambda a, mod=n: (-a) % mod
        x = 2 * g + 1
        y = 2
        z = (n - x - y) % n
        elements = list(range(n))
        verify_gpnf_from_group(elements, ident, mul, inv, x, y, z, 2, 2 * g + 1, n, g)
        if n <= 4 * g:
            fail("order not strictly above 4g")
    print("[PASS] Check 1: Wiman cyclic C_{4g+2} gpnf-actions verified for all 2 <= g <= 40.")


def check_2_dihedral_cyclic():
    """Theorem 1.1(b): D_{2m} x C_b gpnf (2, 2b, bm)-action on odd genus g = ((b-1)//2)*m."""
    cases = [
        (3, 5), (3, 7), (3, 11), (3, 13),
        (7, 3), (7, 5), (7, 9),
        (11, 3), (11, 5),
        (15, 7),
    ]
    for b, m in cases:
        if b % 4 != 3 or m % 2 != 1 or gcd(b, m) != 1:
            fail("invalid (b, m) parameter")
        # Represent D_{2m} x C_b as triples (eps, r, c) with eps in {0, 1}, r mod m, c mod b.
        # Multiplication: (e1, r1, c1)*(e2, r2, c2) = (e1^e2, (r1 + (-1)^e1 * r2) % m, (c1 + c2) % b)
        ident = (0, 0, 0)

        def mul(u, v, m_mod=m, b_mod=b):
            e1, r1, c1 = u
            e2, r2, c2 = v
            r_new = (r1 + r2) % m_mod if e1 == 0 else (r1 - r2) % m_mod
            return (e1 ^ e2, r_new, (c1 + c2) % b_mod)

        def inv(u, m_mod=m, b_mod=b):
            e1, r1, c1 = u
            r_new = (-r1) % m_mod if e1 == 0 else r1 % m_mod
            return (e1, r_new, (-c1) % b_mod)

        elements = [(e, r, c) for e in (0, 1) for r in range(m) for c in range(b)]
        x = (1, 0, 0)
        y = (1, 1, 1)
        z = inv(mul(x, y))
        g = ((b - 1) // 2) * m
        if g % 2 != 1:
            fail("genus is not odd")
        verify_gpnf_from_group(elements, ident, mul, inv, x, y, z, 2, 2 * b, b * m, g)
        if len(elements) * (b - 1) != 4 * b * g:
            fail("exact order ratio mismatch for D_{2m} x C_b")
    print("[PASS] Check 2: Dihedral-cyclic D_{2m} x C_b gpnf-actions verified across 10 cases (including b=3,7,11,15).")


def check_3_frobenius():
    """Theorem 1.1(c): C_m rtimes C_3 gpnf (3, 3, m)-action on odd genus g = (m-1)//2."""
    ms = [7, 19, 31, 43, 67, 79, 91]
    for m in ms:
        if m % 12 != 7:
            fail("m not 7 mod 12")
        # Find omega with omega^2 + omega + 1 == 0 mod m and gcd(omega - 1, m) == 1
        omega = None
        for w in range(2, m):
            if (w * w + w + 1) % m == 0 and gcd(w - 1, m) == 1:
                omega = w
                break
        if omega is None:
            fail("no valid omega for m=" + str(m))
        w_pows = [1, omega, (omega * omega) % m]
        ident = (0, 0)

        def mul(u, v, m_mod=m, wp=w_pows):
            a, j = u
            b, k = v
            return ((a + wp[j] * b) % m_mod, (j + k) % 3)

        def inv(u, m_mod=m, wp=w_pows):
            a, j = u
            nj = (-j) % 3
            return ((-wp[nj] * a) % m_mod, nj)

        elements = [(a, j) for a in range(m) for j in range(3)]
        x = (0, 1)
        y = (1, 2)
        z = inv(mul(x, y))
        g = (m - 1) // 2
        if g % 2 != 1 or g % 6 != 3:
            fail("Frobenius genus not 3 mod 6")
        verify_gpnf_from_group(elements, ident, mul, inv, x, y, z, 3, 3, m, g)
        if len(elements) != 6 * g + 3:
            fail("Frobenius order != 6g + 3")
    print("[PASS] Check 3: Frobenius C_m rtimes C_3 gpnf-actions verified for m in {7,19,31,43,67,79,91}.")


# Exact GF(2^k) arithmetic via bitmask polynomials (zero imports, zero floats).
def gf2_mul(a, b, poly, deg):
    res = 0
    while b:
        if b & 1:
            res ^= a
        a <<= 1
        if a & (1 << deg):
            a ^= poly
        b >>= 1
    return res


def gf2_pow(a, e, poly, deg):
    res = 1
    base = a
    while e > 0:
        if e & 1:
            res = gf2_mul(res, base, poly, deg)
        base = gf2_mul(base, base, poly, deg)
        e >>= 1
    return res


def gf2_inv(a, poly, deg):
    if a == 0:
        fail("zero inverse in GF(2^k)")
    return gf2_pow(a, (1 << deg) - 2, poly, deg)


def gf2_trace(a, poly, deg):
    res = 0
    cur = a
    for _ in range(deg):
        res ^= cur
        cur = gf2_mul(cur, cur, poly, deg)
    if res not in (0, 1):
        fail("trace not in GF(2)")
    return res


def check_4_agl():
    """Theorem 1.2(a): AGL(1, 2^k) gpnf (2, q-1, q-1)-action for k=3 (g=7, |G|=56=8g) and k=4 (g=45, |G|=240)."""
    # Primitive polynomials: x^3 + x + 1 (0b1011 = 11), x^4 + x + 1 (0b10011 = 19)
    specs = [(3, 11, 7, 56), (4, 19, 45, 240)]
    for k, poly, expected_g, expected_order in specs:
        q = 1 << k
        alpha = 2  # root of primitive polynomial has order q - 1
        ident = (1, 0)

        def mul(u, v, p=poly, d=k):
            a1, b1 = u
            a2, b2 = v
            return (gf2_mul(a1, a2, p, d), gf2_mul(a1, b2, p, d) ^ b1)

        def inv(u, p=poly, d=k):
            a1, b1 = u
            ai = gf2_inv(a1, p, d)
            return (ai, gf2_mul(ai, b1, p, d))

        elements = [(a, b) for a in range(1, q) for b in range(q)]
        if len(elements) != expected_order:
            fail("AGL order mismatch")
        x = (1, 1)
        y = (alpha, 0)
        z = inv(mul(x, y))
        verify_gpnf_from_group(elements, ident, mul, inv, x, y, z, 2, q - 1, q - 1, expected_g)
        if expected_g % 2 != 1:
            fail("AGL genus not odd")
    if 56 != 8 * 7:
        fail("56 != 8*7")
    print("[PASS] Check 4: AGL(1, 8) (g=7, |G|=56=8g) and AGL(1, 16) (g=45, |G|=240) gpnf-actions verified.")


def sl2_mul(A, B, poly, deg):
    a1, b1, c1, d1 = A
    a2, b2, c2, d2 = B
    return (
        gf2_mul(a1, a2, poly, deg) ^ gf2_mul(b1, c2, poly, deg),
        gf2_mul(a1, b2, poly, deg) ^ gf2_mul(b1, d2, poly, deg),
        gf2_mul(c1, a2, poly, deg) ^ gf2_mul(d1, c2, poly, deg),
        gf2_mul(c1, b2, poly, deg) ^ gf2_mul(d1, d2, poly, deg),
    )


def sl2_inv(A, poly, deg):
    # Over char 2, inverse of [[a,b],[c,d]] in SL(2, 2^k) is [[d,b],[c,a]]
    a, b, c, d = A
    return (d, b, c, a)


def sl2_order(A, poly, deg):
    ident = (1, 0, 0, 1)
    cur = A
    k = 1
    while cur != ident:
        cur = sl2_mul(cur, A, poly, deg)
        k += 1
        if k > 200:
            fail("SL2 order exceeded bound")
    return k


def find_traces_and_solutions(k, poly):
    q = 1 << k
    s1 = None
    s2 = None
    for s in range(1, q):
        # Companion matrix [[0, 1], [1, s]] has trace s and det 1
        ord_c = sl2_order((0, 1, 1, s), poly, k)
        if ord_c == q - 1 and s1 is None:
            s1 = s
        if ord_c == q + 1 and s2 is None:
            s2 = s
    if s1 is None or s2 is None or s1 == s2:
        fail("failed to find traces s1, s2 for k=" + str(k))
    sols = []
    for a in range(q):
        rhs = gf2_mul(a, a, poly, k) ^ gf2_mul(s1, a, poly, k) ^ 1
        for b in range(q):
            lhs = gf2_mul(b, b, poly, k) ^ gf2_mul(s2, b, poly, k)
            if lhs == rhs:
                c = b ^ s2
                d = a ^ s1
                sols.append((a, b, c, d))
    return s1, s2, sols


def check_5_psl2():
    """Theorem 1.2(b): PSL(2, 2^k) gpnf (2, q-1, q+1)-action.
    Full enumeration for k=3 (g=63, |G|=504=8g); exact triple, order, and trace-count checks for k=4,5.
    """
    # k=3: x^3+x+1 (11), k=4: x^4+x+1 (19), k=5: x^5+x^2+1 (37)
    specs = [(3, 11, 63, 504), (4, 19, 765, 4080), (5, 37, 7161, 32736)]
    for k, poly, expected_g, expected_order in specs:
        q = 1 << k
        s1, s2, sols = find_traces_and_solutions(k, poly)
        # Exactly half of the q values of a each give 2 values of b, yielding q solutions total
        if len(sols) != q:
            fail("solution count != q for k=" + str(k))
        # Also verify trace-criterion count directly
        s2_sq_inv = gf2_inv(gf2_mul(s2, s2, poly, k), poly, k)
        gamma = gf2_mul(s1 ^ s2, s2_sq_inv, poly, k)
        rhs_tr = gf2_trace(s2_sq_inv, poly, k)
        good_a = 0
        for a in range(q):
            if gf2_trace(gf2_mul(gamma, a, poly, k), poly, k) == rhs_tr:
                good_a += 1
        if good_a * 2 != q:
            fail("trace criterion count != half of q")

        x = (0, 1, 1, 0)
        y = sols[0]
        z = sl2_inv(sl2_mul(x, y, poly, k), poly, k)
        if sl2_order(x, poly, k) != 2 or sl2_order(y, poly, k) != q - 1 or sl2_order(z, poly, k) != q + 1:
            fail("SL(2, 2^k) generator orders mismatch")
        if sl2_mul(sl2_mul(x, y, poly, k), z, poly, k) != (1, 0, 0, 1):
            fail("SL(2, 2^k) xyz != I")
        check_riemann_hurwitz_triangle(expected_order, 2, q - 1, q + 1, expected_g)
        if expected_g % 2 != 1:
            fail("PSL2 genus not odd")

        if k == 3:
            # Exhaustive full group construction and gpnf check for SL(2, 8) (order 504)
            ident = (1, 0, 0, 1)
            mul = lambda A, B, p=poly, d=k: sl2_mul(A, B, p, d)
            inv = lambda A, p=poly, d=k: sl2_inv(A, p, d)
            elements = []
            for a in range(q):
                for b in range(q):
                    for c in range(q):
                        for d in range(q):
                            if (gf2_mul(a, d, poly, k) ^ gf2_mul(b, c, poly, k)) == 1:
                                elements.append((a, b, c, d))
            if len(elements) != 504:
                fail("|SL(2,8)| != 504")
            verify_gpnf_from_group(elements, ident, mul, inv, x, y, z, 2, 7, 9, 63)
        elif k == 4:
            # Verify <x, y> generates all 4080 matrices of SL(2, 16)
            ident = (1, 0, 0, 1)
            mul = lambda A, B, p=poly, d=k: sl2_mul(A, B, p, d)
            sub = generate_subgroup([x, y], ident, mul)
            if len(sub) != 4080:
                fail("<x, y> did not generate all 4080 elements of SL(2, 16)")
    if 504 != 8 * 63:
        fail("504 != 8*63")
    print("[PASS] Check 5: PSL(2, 8) (g=63, |G|=504=8g) full gpnf check + PSL(2, 16), PSL(2, 32) triples verified.")


def check_6_two_group_nonexistence():
    """Lemma 5.1 in Section 5: No group of order 2^{t+1} (t>=2) with cyclic normal subgroup <z> of index 2
    admits a gpnf (2, 2^t, 2^t)-triple. Exhaustively checked for t = 2, 3, 4.
    """
    for t in (2, 3, 4):
        n = 1 << t
        us = [u for u in range(n) if (u * u) % n == 1]
        for u in us:
            # Group <z> rtimes <x> with z^n = x^2 = 1, x z x^-1 = z^u
            # Elements (e, r) with e in {0, 1}, r mod n: (e1, r1)*(e2, r2) = (e1^e2, (r1 + (u if e1 else 1)*r2) % n)
            ident = (0, 0)

            def mul(a, b, mod=n, act=u):
                e1, r1 = a
                e2, r2 = b
                factor = act if e1 == 1 else 1
                return (e1 ^ e2, (r1 + factor * r2) % mod)

            def inv(a, mod=n, act=u):
                e1, r1 = a
                factor = act if e1 == 1 else 1
                return (e1, (-factor * r1) % mod)

            elements = [(e, r) for e in (0, 1) for r in range(n)]
            # Test every pair (x, z) with x outside <z> of order 2 and <z> of order n
            for r_x in range(n):
                x = (1, r_x)
                if element_order(x, ident, mul) != 2:
                    continue
                for r_z in range(1, n, 2):
                    z = (0, r_z)
                    y = mul(x, inv(z))
                    if mul(mul(x, y), z) != ident:
                        fail("internal xyz bug")
                    if element_order(y, ident, mul) != n:
                        continue
                    base = cyclic_powers(x, ident, mul) | cyclic_powers(y, ident, mul) | cyclic_powers(z, ident, mul)
                    covered = set()
                    for g in elements:
                        ginv = inv(g)
                        for b in base:
                            covered.add(mul(mul(g, b), ginv))
                    if len(covered) == len(elements):
                        fail("unexpected gpnf 2-group found for t=" + str(t) + " u=" + str(u))
    print("[PASS] Check 6: Exhaustive 2-group non-existence for (2, 2^t, 2^t) of order 2^{t+1} verified for t=2,3,4.")


def check_7_theorem_1_4_crt():
    """Theorem 1.4: Verify CRT moduli, coprime residue classes c_p, and sample primes q > 64*p^3
    satisfying the congruences and Theorem 1.1(b) divisibility conditions for p = 3, 7, 11, 19, 23, 31.
    Note: these sample primes lie below the asymptotic threshold Q_0(p) of Theorem 1.4.
    """
    primes_3mod4 = [3, 7, 11, 19, 23, 31]
    for p in primes_3mod4:
        if not is_prime(p) or p % 4 != 3:
            fail("bad p")
        a = (p - 1) // 2
        m_p = a
        for ell in range(3, p):
            if is_prime(ell):
                m_p = lcm(m_p, ell)
        # Smallest prime r0 > p with r0 == 2 mod 3
        r0 = p + 1
        while not (is_prime(r0) and r0 % 3 == 2):
            r0 += 1
        # Verify pairwise coprimality of 4, m_p, p, r0
        mods = [4, m_p, p, r0]
        for i in range(4):
            for j in range(i + 1, 4):
                if gcd(mods[i], mods[j]) != 1:
                    fail("moduli not pairwise coprime for p=" + str(p))
        # Solve:
        # q == 3 mod 4
        # 2q + 1 == 0 mod m_p  =>  q == -inv(2, m_p) mod m_p
        # 2q + 1 == 2 mod p    =>  q == inv(2, p) mod p
        # 4q + 3 == 0 mod r0   =>  q == -3 * inv(4, r0) mod r0
        rems = [
            3,
            (-modinv(2, m_p)) % m_p if m_p > 1 else 0,
            modinv(2, p),
            (-3 * modinv(4, r0)) % r0,
        ]
        # Combine via CRT
        M = 1
        c_p = 0
        for rem, mod in zip(rems, mods):
            if mod == 1:
                continue
            inv_m = modinv(M, mod)
            t = ((rem - c_p) * inv_m) % mod
            c_p += M * t
            M *= mod
        if gcd(c_p, M) != 1:
            fail("CRT residue c_p not coprime to modulus M for p=" + str(p))
        # Verify all 4 congruences on c_p
        if c_p % 4 != 3:
            fail("c_p != 3 mod 4")
        if (2 * c_p + 1) % m_p != 0:
            fail("2 c_p + 1 not 0 mod M_p")
        if (2 * c_p + 1) % p != 2:
            fail("2 c_p + 1 not 2 mod p")
        if (4 * c_p + 3) % r0 != 0:
            fail("4 c_p + 3 not 0 mod r0")
        # Find smallest prime q in progression c_p mod M with q > 64 * p^3
        q = c_p
        while q <= 64 * p * p * p or not is_prime(q):
            q += M
        g = 2 * q + 1
        if g % 2 != 1 or g % a != 0 or gcd(g // a, p) != 1:
            fail("constructed genus g fails Theorem 1.1(b) hypotheses")
        # Verify every odd prime ell < p divides g
        for ell in range(3, p):
            if is_prime(ell) and g % ell != 0:
                fail("prime ell < p does not divide g")
        if (4 * q + 3) % r0 != 0:
            fail("r0 does not divide 4q+3")
    print("[PASS] Check 7: Theorem 1.4 CRT moduli, coprimality, and explicit primes verified for p in {3,7,11,19,23,31}.")


def main():
    check_1_wiman_cyclic()
    check_2_dihedral_cyclic()
    check_3_frobenius()
    check_4_agl()
    check_5_psl2()
    check_6_two_group_nonexistence()
    check_7_theorem_1_4_crt()
    print("ALL 7 EXACT COMPUTATIONAL CHECKS PASSED.")


if __name__ == "__main__":
    main()
