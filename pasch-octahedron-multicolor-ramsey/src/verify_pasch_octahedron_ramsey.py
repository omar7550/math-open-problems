#!/usr/bin/env python3
"""Exact zero-float verifier for quadratic multicolor Ramsey lower bounds
for the Pasch configuration P = O_3 and r-uniform even-parity octahedra O_r.

Uses only Python standard-library exact integer arithmetic (imports only 'sys';
zero floats, zero true division '/', zero assertions) to certify:
  1. Symmetric separately affine C_4-free q-colorings of K_{q^2 + 1} (Lazebnik-Mubayi,
     including infinity vertex) over F_p for primes p in {2, 3, 5, 7, 11} and over F_4
     and F_9 (explicit finite-field arithmetic tables), checking every unordered pair
     of distinct vertices has <= 1 common neighbor in every color class.
  2. Exhaustive Pasch-freeness of the recursive 2-block coloring of K_N^{(3)}
     for all N in 6..18 (every 6-subset and all 30 Pasch copies per 6-subset)
     and exhaustive O_4-freeness of K_N^{(4)} for all N in 8..12 (every 8-subset
     and all 210 O_4 copies per 8-subset).
  3. Exact prime-power density bound q(m) <= (6/5) * sqrt(m) for all 368 <= m
     <= 650 (complementing Nagura's theorem for m >= 626), exact finite tail sum
     sum_{j=0}^8 q(N_j(367)) = 23 + 50 = 73 (from N_0 = 367 down to N_8 = 2),
     and exact integer algebraic inequalities:
       - (6/5) * sqrt(368/367) * (sqrt(2) + 1) < 3,
       - (1 / (2*(sqrt(2) + 1)))^2 = (3 - 2*sqrt(2)) / 4 in (428932/10^7, 428933/10^7).
  4. Exact recurrence evaluation of f_r(N) up to N = 100000 for r in {3, 4, 5},
     confirming the non-asymptotic bound f_r(N) <= 1 + (r - 1)*(3*sqrt(N) + 73)
     and printing the endpoint ratios f_r(100000) / sqrt(100000) to four decimal places.
"""

import sys


def fail(msg):
    sys.stderr.write("VERIFICATION FAILED: " + msg + "\n")
    sys.exit(1)


def isqrt_floor(n):
    if n < 0:
        fail("isqrt_floor on negative integer")
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + 1) >> 1)
    while True:
        y = (x + n // x) >> 1
        if y >= x:
            return x
        x = y


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def is_prime_power(n):
    if n < 2:
        return False
    p = 2
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n //= p
            return n == 1
        p += 1
    return True


def gen_combinations(items, k):
    n = len(items)
    if k < 0 or k > n:
        return
    if k == 0:
        yield ()
        return
    idx = list(range(k))
    while True:
        yield tuple(items[i] for i in idx)
        pos = k - 1
        while pos >= 0 and idx[pos] == pos + n - k:
            pos -= 1
        if pos < 0:
            return
        idx[pos] += 1
        for j in range(pos + 1, k):
            idx[j] = idx[j - 1] + 1


def make_prime_field(p):
    add = [[(i + j) % p for j in range(p)] for i in range(p)]
    mul = [[(i * j) % p for j in range(p)] for i in range(p)]
    return add, mul


def make_gf4():
    # F_2[x] / (x^2 + x + 1): 0=0, 1=1, 2=x, 3=x+1
    add = [[i ^ j for j in range(4)] for i in range(4)]
    mul = [
        [0, 0, 0, 0],
        [0, 1, 2, 3],
        [0, 2, 3, 1],
        [0, 3, 1, 2],
    ]
    return add, mul


def make_gf9():
    # F_3[x] / (x^2 + 1): element a + b*x encoded as 3*b + a (a, b in {0, 1, 2})
    add = [[0] * 9 for _ in range(9)]
    mul = [[0] * 9 for _ in range(9)]
    for i in range(9):
        a1, b1 = i % 3, i // 3
        for j in range(9):
            a2, b2 = j % 3, j // 3
            add[i][j] = 3 * ((b1 + b2) % 3) + ((a1 + a2) % 3)
            # (a1 + b1 x)(a2 + b2 x) = (a1 a2 - b1 b2) + (a1 b2 + b1 a2) x mod (x^2 + 1)
            ra = (a1 * a2 - b1 * b2) % 3
            rb = (a1 * b2 + b1 * a2) % 3
            mul[i][j] = 3 * rb + ra
    return add, mul


def verify_field_axioms(q, add, mul):
    """Verify (add, mul) is a genuine finite field of order q (no zero divisors)."""
    for a in range(q):
        if add[a][0] != a or mul[a][1] != a or mul[a][0] != 0:
            fail(f"Field identity failed at q={q}, a={a}")
        for b in range(q):
            if add[a][b] != add[b][a] or mul[a][b] != mul[b][a]:
                fail(f"Field commutativity failed at q={q}")
            if a != 0 and b != 0 and mul[a][b] == 0:
                fail(f"Zero divisor found at q={q}: {a}*{b}=0")
            for c in range(q):
                if add[add[a][b]][c] != add[a][add[b][c]]:
                    fail(f"Add associativity failed at q={q}")
                if mul[mul[a][b]][c] != mul[a][mul[b][c]]:
                    fail(f"Mul associativity failed at q={q}")
                if mul[a][add[b][c]] != add[mul[a][b]][mul[a][c]]:
                    fail(f"Distributivity failed at q={q}")
        add_invs = [b for b in range(q) if add[a][b] == 0]
        if len(add_invs) != 1:
            fail(f"Additive inverse failed at q={q}, a={a}")
        if a != 0:
            invs = [b for b in range(1, q) if mul[a][b] == 1]
            if len(invs) != 1:
                fail(f"Multiplicative inverse failed at q={q}, a={a}")


def check_c4_free_field_coloring(q, add, mul):
    """Verify chi_q on K_{q^2 + 1} is symmetric and has zero monochromatic C_4."""
    verify_field_axioms(q, add, mul)
    n = q * q + 1
    # Vertex i < q^2 encodes (i // q, i % q); vertex q^2 is infinity.
    for col in range(q):
        # Bitmask adjacency for fast exact common-neighbor check
        adj = [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                if j == q * q:
                    c = i // q
                else:
                    x1, x2 = i // q, i % q
                    y1, y2 = j // q, j % q
                    c = add[add[mul[x1][y1]][x2]][y2]
                if c == col:
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i
        for i in range(n):
            ai = adj[i]
            for j in range(i + 1, n):
                common = ai & adj[j]
                if common & (common - 1):
                    fail(f"Monochromatic C_4 found in K_{n} (q={q}, col={col}, i={i}, j={j})")


def check_1_c4_free_colorings():
    for p in (2, 3, 5, 7, 11):
        add, mul = make_prime_field(p)
        check_c4_free_field_coloring(p, add, mul)
    add4, mul4 = make_gf4()
    check_c4_free_field_coloring(4, add4, mul4)
    add9, mul9 = make_gf9()
    check_c4_free_field_coloring(9, add9, mul9)
    print(
        "CHECK 1 PASS: Symmetric C_4-free q-colorings of K_{q^2+1} verified for "
        "q in {2, 3, 4, 5, 7, 9, 11} (all finite-field axioms and zero C_4 checked)."
    )


_FIELD_TABLES = {
    2: make_prime_field(2),
    3: make_prime_field(3),
    4: make_gf4(),
    5: make_prime_field(5),
}
_SMALL_PP = [2, 3, 4, 5]


def small_q(m):
    for q in _SMALL_PP:
        if q * q + 1 >= m:
            return q
    fail(f"small_q out of range: m={m}")


def chi_pair(u_idx, v_idx, q):
    add, mul = _FIELD_TABLES[q]
    if u_idx == q * q:
        return v_idx // q
    if v_idx == q * q:
        return u_idx // q
    x1, x2 = u_idx // q, u_idx % q
    y1, y2 = v_idx // q, v_idx % q
    return add[add[mul[x1][y1]][x2]][y2]


def color_Or_recursive(verts, r):
    n = len(verts)
    if n < r:
        return {}, 0
    if n < 2 * r:
        return {e: 0 for e in gen_combinations(verts, r)}, 1
    mid = n // 2
    A = verts[:mid]
    B = verts[mid:]
    colA, kA = color_Or_recursive(A, r)
    colB, kB = color_Or_recursive(B, r)
    k_in = kA if kA >= kB else kB
    colors = {}
    colors.update(colA)
    colors.update(colB)
    qA = small_q(len(A))
    qB = small_q(len(B))
    posA = {v: i for i, v in enumerate(A)}
    posB = {v: i for i, v in enumerate(B)}
    off = k_in
    # t = 1: 1 in A, r - 1 in B -> color by two smallest in B
    for a_v in A:
        for bs in gen_combinations(B, r - 1):
            c = off + chi_pair(posB[bs[0]], posB[bs[1]], qB)
            colors[(a_v,) + bs] = c
    off += qB
    # t = 2 .. r - 1: t in A, r - t in B -> color by two smallest in A
    for t in range(2, r):
        for a_s in gen_combinations(A, t):
            c = off + chi_pair(posA[a_s[0]], posA[a_s[1]], qA)
            for bs in gen_combinations(B, r - t):
                colors[a_s + bs] = c
        off += qA
    return colors, off


def check_no_pasch(verts, colors):
    for S in gen_combinations(verts, 6):
        v0 = S[0]
        rest = S[1:]
        for idx_a1 in range(5):
            a1 = rest[idx_a1]
            rem = [rest[j] for j in range(5) if j != idx_a1]
            b0 = rem[0]
            for idx_b1 in range(1, 4):
                b1 = rem[idx_b1]
                cs = [rem[j] for j in range(1, 4) if j != idx_b1]
                c0, c1 = cs[0], cs[1]
                for quad in (
                    ((v0, b0, c0), (v0, b1, c1), (a1, b0, c1), (a1, b1, c0)),
                    ((v0, b0, c1), (v0, b1, c0), (a1, b0, c0), (a1, b1, c1)),
                ):
                    e0 = tuple(sorted(quad[0]))
                    c = colors[e0]
                    if (
                        colors[tuple(sorted(quad[1]))] == c
                        and colors[tuple(sorted(quad[2]))] == c
                        and colors[tuple(sorted(quad[3]))] == c
                    ):
                        fail(f"Monochromatic Pasch found on {S}")


def gen_pair_partitions(lst):
    if not lst:
        yield ()
        return
    first = lst[0]
    for i in range(1, len(lst)):
        pair = (first, lst[i])
        rest = lst[1:i] + lst[i + 1:]
        for sub in gen_pair_partitions(rest):
            yield (pair,) + sub


def check_no_O4(verts, colors):
    even_masks = []
    odd_masks = []
    for mask in range(16):
        bits = ((mask >> 3) & 1, (mask >> 2) & 1, (mask >> 1) & 1, mask & 1)
        if (bits[0] + bits[1] + bits[2] + bits[3]) % 2 == 0:
            even_masks.append(bits)
        else:
            odd_masks.append(bits)
    for S in gen_combinations(verts, 8):
        for parts in gen_pair_partitions(list(S)):
            for masks in (even_masks, odd_masks):
                e0 = tuple(sorted(parts[i][masks[0][i]] for i in range(4)))
                c0 = colors[e0]
                all_same = True
                for m in masks[1:]:
                    em = tuple(sorted(parts[i][m[i]] for i in range(4)))
                    if colors[em] != c0:
                        all_same = False
                        break
                if all_same:
                    fail(f"Monochromatic O_4 found on {S}")


def check_2_exhaustive_hypergraph_freeness():
    pasch_summary = []
    for N in range(6, 19):
        verts = list(range(N))
        cols, k = color_Or_recursive(verts, 3)
        expected = N * (N - 1) * (N - 2) // 6
        if len(cols) != expected:
            fail(f"Edge count mismatch at r=3, N={N}")
        check_no_pasch(verts, cols)
        pasch_summary.append((N, k))

    o4_summary = []
    for N in range(8, 13):
        verts = list(range(N))
        cols, k = color_Or_recursive(verts, 4)
        expected = N * (N - 1) * (N - 2) * (N - 3) // 24
        if len(cols) != expected:
            fail(f"Edge count mismatch at r=4, N={N}")
        check_no_O4(verts, cols)
        o4_summary.append((N, k))

    print(
        f"CHECK 2 PASS: Exhaustive Pasch-freeness verified for N=6..18 "
        f"(f_3(18)={pasch_summary[-1][1]}) and exhaustive O_4-freeness verified "
        f"for N=8..12 (f_4(12)={o4_summary[-1][1]})."
    )


def build_prime_powers(limit):
    return [x for x in range(2, limit + 1) if is_prime_power(x)]


def check_3_algebraic_and_prime_power_bounds():
    pps = build_prime_powers(400)

    def q_of(m):
        for q in pps:
            if q * q + 1 >= m:
                return q
        fail(f"q_of limit exceeded at m={m}")

    # 3a. Verify q(m) <= (6/5)*sqrt(m) for every m in [368, 650]
    for m in range(368, 651):
        q = q_of(m)
        if 25 * q * q > 36 * m:
            fail(f"q({m})={q} violated (6/5)*sqrt({m})")
    # Check exact Nagura join: sqrt(626 - 1) = 25, so for all m >= 626,
    # Nagura (1952) gives a prime p in (sqrt(m-1), (6/5)*sqrt(m-1)), hence p^2+1 > m.
    if 25 * 25 != 626 - 1:
        fail("Nagura join arithmetic check failed")

    # 3b. Exact inclusive tail sum from N_s = 367 down to 2:
    # 367 (q=23) -> 184 (16) -> 92 (11) -> 46 (7) -> 23 (5) -> 12 (4) -> 6 (3) -> 3 (2) -> 2 (2)
    cur = 367
    q_367 = q_of(cur)
    tail_after = 0
    while cur > 2:
        cur = (cur + 1) // 2
        tail_after += q_of(cur)
    tail_sum = q_367 + tail_after
    if q_367 != 23 or tail_after != 50 or tail_sum != 73:
        fail(f"Expected tail sum 23+50=73 from 367, got {q_367}+{tail_after}={tail_sum}")

    # 3c. Exact integer verification of (6/5) * sqrt(368/367) * (sqrt(2) + 1) < 3:
    # Squaring both sides: (36 * 368 / (25 * 367)) * (3 + 2*sqrt(2)) < 9
    # <=> 36 * 368 * (3 + 2*sqrt(2)) < 9 * 25 * 367
    # Divide both sides by 9: 4 * 368 * (3 + 2*sqrt(2)) < 25 * 367
    # <=> 1472 * 3 + 2944 * sqrt(2) < 9175
    # <=> 2944 * sqrt(2) < 9175 - 4416 = 4759
    # <=> 2 * 2944^2 < 4759^2
    lhs = 2 * (2944 * 2944)
    rhs = 4759 * 4759
    if not (lhs < rhs):
        fail(f"Constant inequality < 3 failed: {lhs} >= {rhs}")

    # 3d. Exact integer verification of c_3 = (3 - 2*sqrt(2)) / 4 in (428932/10^7, 428933/10^7):
    # c_3 > a/b <=> 3*b - 4*a > 2*b*sqrt(2) <=> (3*b - 4*a)^2 > 8*b^2 (with 3*b > 4*a)
    # c_3 < a/b <=> 3*b - 4*a < 2*b*sqrt(2) <=> (3*b - 4*a)^2 < 8*b^2
    B = 10**7
    A_lo = 428932
    A_hi = 428933
    d_lo = 3 * B - 4 * A_lo
    d_hi = 3 * B - 4 * A_hi
    if d_lo <= 0 or d_hi <= 0:
        fail("Sign error in c_3 bracket")
    if not (d_lo * d_lo > 8 * B * B and d_hi * d_hi < 8 * B * B):
        fail("c_3 rational bracket check failed")

    # Also verify algebraic identity 1 / (2*(sqrt(2) + 1))^2 = (3 - 2*sqrt(2)) / 4:
    # (2*(sqrt(2)+1))^2 * (3 - 2*sqrt(2)) = 4*(3 + 2*sqrt(2))*(3 - 2*sqrt(2)) = 4*(9 - 8) = 4.
    if 4 * (3 * 3 - 2 * 2 * 2) != 4:
        fail("Conjugate identity failed")

    print(
        f"CHECK 3 PASS: q(m) <= (6/5)*sqrt(m) for 368..650, inclusive_tail_sum(367)={tail_sum}, "
        f"2*2944^2={lhs} < 4759^2={rhs}, and c_3=(3-2*sqrt(2))/4 in (0.0428932, 0.0428933)."
    )


def check_4_recurrence_up_to_100000():
    pps = build_prime_powers(400)  # 400^2 + 1 = 160001 > 100000
    # Build lookup q_of[m] for m = 1..50000
    max_m = 50001
    q_tab = [0] * (max_m + 1)
    idx = 0
    for m in range(1, max_m + 1):
        while pps[idx] * pps[idx] + 1 < m:
            idx += 1
        q_tab[m] = pps[idx]

    N_MAX = 100000
    results = []
    for r in (3, 4, 5):
        f = [0] * (N_MAX + 1)
        for N in range(1, N_MAX + 1):
            if N < 2 * r:
                f[N] = 1
            else:
                a = N // 2
                b = (N + 1) // 2
                f[N] = f[b] + (r - 2) * q_tab[a] + q_tab[b]
            # Verify exact non-asymptotic bound f_r(N) <= 1 + (r - 1)*(3*sqrt(N) + 73):
            # Equivalent (when f[N] > 1 + 73*(r - 1)) to:
            #   (f[N] - 1 - 73*(r - 1))^2 <= 9 * (r - 1)^2 * N
            rem = f[N] - 1 - 73 * (r - 1)
            if rem > 0 and rem * rem > 9 * (r - 1) * (r - 1) * N:
                fail(f"Non-asymptotic bound violated at r={r}, N={N}: f={f[N]}")
        # At N = 100000, compute scaled ratio f_r(N) / sqrt(N) to 4 decimals:
        # floor(f[N] * 10000 / sqrt(N)) = isqrt_floor(f[N]^2 * 10^8 // N)
        val = f[N_MAX]
        ratio_10k = isqrt_floor((val * val * (10**8)) // N_MAX)
        results.append((r, val, f"{ratio_10k // 10000}.{ratio_10k % 10000:04d}"))

    desc = ", ".join(f"r={r}: f_{r}(100000)={v} (f/sqrt(N)~{s})" for r, v, s in results)
    print(f"CHECK 4 PASS: Recurrence verified for N=1..100000: {desc}.")


def main():
    check_1_c4_free_colorings()
    check_2_exhaustive_hypergraph_freeness()
    check_3_algebraic_and_prime_power_bounds()
    check_4_recurrence_up_to_100000()
    print(
        "ALL CHECKS PASSED: All finite C_4-free, O_r-free, prime-power, constant, and recurrence checks certified."
    )


if __name__ == "__main__":
    main()
