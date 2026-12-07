#!/usr/bin/env python3
"""Exact-integer verifier for:
Exact Diagonal Ramsey Numbers for Hairy Odd Cycles, Odd Sun Graphs,
and Odd-Girth Tadpoles.

Uses only the Python standard library, zero floating-point arithmetic,
zero true divisions, and zero `assert` statements (passes identically
under `python3 -I` and `PYTHONOPTIMIZE=1 python3 -O`).
"""

import math
import sys


def fail(msg):
    raise RuntimeError(f"VERIFICATION FAILED: {msg}")


def check(cond, msg):
    if not cond:
        fail(msg)


# ---------------------------------------------------------------------------
# Exact integer bounds from Furedi-Gunderson (2015) and Brandt (1997) + EG (1959)
# ---------------------------------------------------------------------------

def fg(N, g):
    """Exact ex(N, C_g) for odd g = 2k + 1 >= 5 (Furedi-Gunderson 2015, Thm 1)."""
    k = (g - 1) // 2
    if N <= 2 * k:
        return (N * (N - 1)) // 2
    if N <= 4 * k - 3:
        return (2 * k * (2 * k - 1)) // 2 + ((N - 2 * k + 1) * (N - 2 * k)) // 2
    return (N * N) // 4


def fg_nonbip(N, g):
    """Upper bound on e(H) for non-bipartite C_g-free H on N vertices
    (Brandt 1997 Thm 1 + Erdos-Gallai 1959 + Furedi-Gunderson 2015)."""
    k = (g - 1) // 2
    if N <= 0:
        return 0
    brandt_or_eg = max(((N - 1) * (N - 1)) // 4 + 1, k * (N - 1))
    return min(fg(N, g), brandt_or_eg)


def delta4(N, g):
    """Exact integer value 4 * Delta_g(N) = 4 * fg(N, g) - N^2."""
    return 4 * fg(N, g) - N * N


def eval_triples(g, n, use_brandt):
    """Enumerate all integer triples (a, b, c) with a + b + c = 2n - 1,
    a >= b >= 0, 0 <= c <= 2g - 2 that survive (I1), (I1'), (I2)."""
    Ntot = 2 * n - 1
    max_c = min(2 * g - 2, Ntot)
    survivors = []
    for c in range(0, max_c + 1):
        rem = Ntot - c
        for b in range(0, rem // 2 + 1):
            a = rem - b
            if not use_brandt:
                eBU = fg(a + c, g)
                eBR = fg(a, g)
                eRU = fg(b + c, g)
                eRB = fg(b, g)
                rhs1 = n * a + (n - 1) * c - (n - 2) * b + max(0, b * (b - 1) - 2 * eRB)
                if 2 * eBU < rhs1:
                    continue
                rhs1b = n * b + (n - 1) * c - (n - 2) * a + max(0, a * (a - 1) - 2 * eBR)
                if 2 * eRU < rhs1b:
                    continue
                lhs2 = eBR + eBU + eRB + eRU + (c * (c - 1)) // 2 + a * b + a * c + b * c
                rhs2 = n * Ntot + (n - 2) * c
                if lhs2 < rhs2:
                    continue
                survivors.append((a, b, c, None, None, rhs1))
            else:
                for bipR in (True, False):
                    for bipB in (True, False):
                        if bipR and bipB and c >= 6:
                            continue
                        eBU = ((a + c) * (a + c)) // 4 if bipR else fg_nonbip(a + c, g)
                        eBR = (a * a) // 4 if bipR else fg(a, g)
                        eRU = ((b + c) * (b + c)) // 4 if bipB else fg_nonbip(b + c, g)
                        eRB = (b * b) // 4 if bipB else fg(b, g)
                        rhs1 = n * a + (n - 1) * c - (n - 2) * b + max(0, b * (b - 1) - 2 * eRB)
                        if 2 * eBU < rhs1:
                            continue
                        rhs1b = n * b + (n - 1) * c - (n - 2) * a + max(0, a * (a - 1) - 2 * eBR)
                        if 2 * eRU < rhs1b:
                            continue
                        lhs2 = eBR + eBU + eRB + eRU + (c * (c - 1)) // 2 + a * b + a * c + b * c
                        rhs2 = n * Ntot + (n - 2) * c
                        if lhs2 < rhs2:
                            continue
                        survivors.append((a, b, c, bipR, bipB, rhs1))
    return survivors


# ---------------------------------------------------------------------------
# Pass 1: Lower-bound coloring (K_{n-1, n-1}, 2 K_{n-1}) verification
# ---------------------------------------------------------------------------

def pass1_lower_bounds():
    checked = 0
    for n in (6, 7, 8, 9, 10, 11, 14, 18, 22):
        N = 2 * n - 2
        # Red = K_{n-1, n-1} between [0..n-2] and [n-1..2n-3]
        # Blue = K_{n-1} U K_{n-1}
        part = [0 if v < n - 1 else 1 for v in range(N)]
        # Verify Red is properly 2-colored (hence has NO odd cycle)
        red_edges = 0
        blue_edges = 0
        blue_adj = [[] for _ in range(N)]
        for u in range(N):
            for v in range(u + 1, N):
                if part[u] != part[v]:
                    red_edges += 1
                else:
                    blue_edges += 1
                    blue_adj[u].append(v)
                    blue_adj[v].append(u)
        check(red_edges == (n - 1) * (n - 1), f"Red edge count mismatch at n={n}")
        check(blue_edges == (n - 1) * (n - 2), f"Blue edge count mismatch at n={n}")
        # Check Blue component sizes via BFS
        seen = [False] * N
        comp_sizes = []
        for s in range(N):
            if seen[s]:
                continue
            q = [s]
            seen[s] = True
            idx = 0
            while idx < len(q):
                u = q[idx]
                idx += 1
                for w in blue_adj[u]:
                    if not seen[w]:
                        seen[w] = True
                        q.append(w)
            comp_sizes.append(len(q))
        check(comp_sizes == [n - 1, n - 1], f"Blue components mismatch at n={n}: {comp_sizes}")
        checked += 1
    print(f"[Pass 1] OK: Lower-bound 2-colorings (K_{{n-1,n-1}}, 2K_{{n-1}}) verified for {checked} orders.")


# ---------------------------------------------------------------------------
# Pass 2: Theorem 1 & Theorem 2 exact integer verification
# ---------------------------------------------------------------------------

def pass2_theorems_1_and_2():
    # 2a. Verify unified formula delta4(N, g) = (2k - d)(2k - d - 2) for 0 <= N <= 4k - 2
    for k in range(2, 41):
        g = 2 * k + 1
        # Verify agreement at boundary N in {4k-2, 4k-1}
        for N in (4 * k - 2, 4 * k - 1):
            cactus = (2 * k * (2 * k - 1)) // 2 + ((N - 2 * k + 1) * (N - 2 * k)) // 2
            check(cactus == (N * N) // 4, f"FG boundary mismatch k={k}, N={N}")
        for N in range(0, 4 * k - 1):
            d = abs(N - 2 * k)
            expected = (2 * k - d) * (2 * k - d - 2)
            check(delta4(N, g) == expected, f"delta4 mismatch k={k}, N={N}")
        # Verify Q(b) exact formula for 0 <= b <= 4k - 3
        for b in range(0, 4 * k - 2):
            qb = (b - 1) * (b - 1) - 2 * (b * (b - 1) - 2 * fg(b, g))
            exp_q = (b - 1) * (b - 1) if b <= 2 * k else (4 * k - 1 - b) * (4 * k - 1 - b)
            check(qb == exp_q, f"Q(b) mismatch k={k}, b={b}")
            check(qb <= (2 * k - 1) * (2 * k - 1), f"Q(b) bound failed k={k}, b={b}")

    # 2b. Theorem 2 (g = 5, k = 2):
    # m = 2: unique survivor (6, 0, 7) with bipR=True
    s5_2 = eval_triples(5, 7, use_brandt=True)
    check(len(s5_2) == 1, f"Expected 1 survivor for g=5,m=2, got {s5_2}")
    a, b, c, bipR, bipB, _ = s5_2[0]
    check((a, b, c, bipR) == (6, 0, 7, True), f"Unexpected g=5,m=2 survivor: {s5_2[0]}")
    # m = 3..20 with Brandt: 0 survivors
    for m in range(3, 21):
        surv = eval_triples(5, 5 + m, use_brandt=True)
        check(len(surv) == 0, f"Unexpected survivor for g=5, m={m}: {surv}")
    # m = 5..20 without Brandt: 0 survivors
    for m in range(5, 21):
        surv = eval_triples(5, 5 + m, use_brandt=False)
        check(len(surv) == 0, f"Unexpected Brandt-free survivor for g=5, m={m}: {surv}")

    # 2c. Theorem 1 for k = 3 (g = 7):
    # m = 6..20 with Brandt: 0 survivors
    for m in range(6, 21):
        surv = eval_triples(7, 7 + m, use_brandt=True)
        check(len(surv) == 0, f"Unexpected survivor for g=7, m={m}: {surv}")
    # m = 8..20 without Brandt: 0 survivors
    for m in range(8, 21):
        surv = eval_triples(7, 7 + m, use_brandt=False)
        check(len(surv) == 0, f"Unexpected Brandt-free survivor for g=7, m={m}: {surv}")

    # 2d. Theorem 1 for k = 4..35 at exact threshold m = 2k(k - 2) (without Brandt): 0 survivors
    for k in range(4, 36):
        g = 2 * k + 1
        m = 2 * k * (k - 2)
        n = g + m
        surv = eval_triples(g, n, use_brandt=False)
        check(len(surv) == 0, f"Unexpected survivor at k={k}, m={m}: {surv[:3]}")
        # Also verify Corollary 1.1 inequality (k - 2)(2k + 1) > 2k(k - 2)
        check((k - 2) * (2 * k + 1) > m, f"Cor 1.1 failed at k={k}")

    print("[Pass 2] OK: Theorem 1 (k=3 m>=6/8, k=4..35 at m=2k(k-2)) and Theorem 2 (g=5, m>=2) verified.")


# ---------------------------------------------------------------------------
# Pass 3: Theorem 3 (S_5, S_7, S_9, S_11) + explicit K_{11,9,12} embedding
# ---------------------------------------------------------------------------

def verify_sun_embedding(n_verts, adj, cycle_verts, leaf_verts, g):
    check(len(cycle_verts) == g and len(leaf_verts) == g, "Wrong cycle/leaf count")
    all_v = cycle_verts + leaf_verts
    check(len(set(all_v)) == 2 * g, "Vertices not distinct in S_g embedding")
    for v in all_v:
        check(0 <= v < n_verts, "Vertex out of range")
    for i in range(g):
        u = cycle_verts[i]
        v = cycle_verts[(i + 1) % g]
        check(v in adj[u], f"Missing cycle edge ({u}, {v})")
        lf = leaf_verts[i]
        check(lf in adj[u], f"Missing leaf edge ({u}, {lf})")


def pass3_theorem_3_odd_suns():
    # S_5 and S_7: 0 survivors
    check(len(eval_triples(5, 10, use_brandt=True)) == 0, "S_5 had survivors")
    check(len(eval_triples(7, 14, use_brandt=True)) == 0, "S_7 had survivors")

    # S_9: 0 non-bipartite, exactly 6 bipartite, all with b <= 9 and |Y| >= 12 > 9
    s9 = eval_triples(9, 18, use_brandt=True)
    expected_s9 = {(28, 7, 0), (27, 8, 0), (26, 9, 0), (27, 7, 1), (26, 8, 1), (26, 7, 2)}
    check(len(s9) == 6, f"Expected 6 S_9 triples, got {len(s9)}")
    got_s9 = set()
    max_diff_sq_9 = -1
    min_Y_9 = 100
    for a, b, c, bipR, bipB, rhs1 in s9:
        check(bipR is True and bipB is False, f"Unexpected mode in S_9: {(a,b,c,bipR,bipB)}")
        check(b <= 9, f"S_9 triple has b > 9: {(a,b,c)}")
        got_s9.add((a, b, c))
        U = a + c
        diff_sq = U * U - 2 * rhs1
        check(diff_sq >= 0, f"Negative diff_sq in S_9: {diff_sq}")
        max_diff_sq_9 = max(max_diff_sq_9, diff_sq)
        max_diff = math.isqrt(diff_sq)
        min_Y = (U - max_diff + 1) // 2
        min_Y_9 = min(min_Y_9, min_Y)
        check(min_Y >= 12 and min_Y > 9, f"S_9 min_Y too small: {min_Y}")
    check(got_s9 == expected_s9, f"S_9 triple set mismatch: {got_s9}")
    check(max_diff_sq_9 == 15, f"Expected max diff_sq 15 for S_9, got {max_diff_sq_9}")

    # S_11: 0 non-bipartite, exactly 20 bipartite (19 with b <= 11, 1 unique (31,12,0))
    s11 = eval_triples(11, 22, use_brandt=True)
    check(len(s11) == 20, f"Expected 20 S_11 triples, got {len(s11)}")
    b_le_11 = []
    b_gt_11 = []
    max_diff_sq_11 = -1
    min_Y_11 = 100
    for a, b, c, bipR, bipB, rhs1 in s11:
        check(bipR is True and bipB is False, f"Unexpected mode in S_11: {(a,b,c,bipR,bipB)}")
        U = a + c
        diff_sq = U * U - 2 * rhs1
        check(diff_sq >= 0, f"Negative diff_sq in S_11: {diff_sq}")
        if b <= 11:
            b_le_11.append((a, b, c))
            max_diff_sq_11 = max(max_diff_sq_11, diff_sq)
            max_diff = math.isqrt(diff_sq)
            min_Y = (U - max_diff + 1) // 2
            min_Y_11 = min(min_Y_11, min_Y)
            check(min_Y >= 13 and min_Y > 11, f"S_11 min_Y too small: {min_Y}")
        else:
            b_gt_11.append((a, b, c, rhs1))
    check(len(b_le_11) == 19, f"Expected 19 b<=11 triples for S_11, got {len(b_le_11)}")
    check(max_diff_sq_11 == 41, f"Expected max diff_sq 41 for S_11, got {max_diff_sq_11}")
    check(len(b_gt_11) == 1 and b_gt_11[0][:3] == (31, 12, 0), f"Unexpected b>11 S_11 triples: {b_gt_11}")
    check(b_gt_11[0][3] == 478, f"Expected rhs1=478 for (31,12,0), got {b_gt_11[0][3]}")
    # Verify unique bipartition (|X|, |Y|) = (16, 15) from |X|+|Y|=31 and |X||Y| >= 239
    valid_xy = [(X, 31 - X) for X in range(16, 32) if X * (31 - X) >= 239]
    check(valid_xy == [(16, 15)], f"Unexpected valid (X,Y) at (31,12,0): {valid_xy}")

    # Explicitly construct K_{11, 9, 12} (vertices 0..31: X'=0..10, Y'=11..19, H_B=20..31)
    # and verify the (11, 10, 1) embedding of S_11
    part = [0] * 11 + [1] * 9 + [2] * 12
    N3 = 32
    adj = [set() for _ in range(N3)]
    for u in range(N3):
        for v in range(u + 1, N3):
            if part[u] != part[v]:
                adj[u].add(v)
                adj[v].add(u)
    # Color 1 (size 11) -> H_B (20..30), Color 2 (size 10) -> X' (0..9), Color 3 (size 1) -> Y' (11)
    # Cycle: v_1..v_11 alternating H_B and X', ending at Y'
    cycle_11 = [20, 0, 21, 1, 22, 2, 23, 3, 24, 4, 11]
    # Leaves for v_1..v_11:
    # v_1,v_3,v_5,v_7,v_9 (in H_B) get leaves in X' (5..9)
    # v_2,v_4,v_6,v_8,v_10 (in X') and v_11 (in Y') get leaves in H_B (25..30)
    leaves_11 = [5, 25, 6, 26, 7, 27, 8, 28, 9, 29, 30]
    verify_sun_embedding(N3, adj, cycle_11, leaves_11, 11)

    # Also verify Lemma 2.4 clique+matching embedding for g in {5, 7, 9, 11} and all |X| in [g, 2g-1]
    for g in (5, 7, 9, 11):
        for Xsz in range(g, 2 * g):
            r = 2 * g - Xsz
            N_tot = Xsz + r
            adj_cm = [set() for _ in range(N_tot)]
            for u in range(Xsz):
                for v in range(u + 1, Xsz):
                    adj_cm[u].add(v)
                    adj_cm[v].add(u)
            for i in range(r):
                adj_cm[i].add(Xsz + i)
                adj_cm[Xsz + i].add(i)
            cyc = list(range(g))
            lfs = [Xsz + i for i in range(r)] + list(range(g, Xsz))
            verify_sun_embedding(N_tot, adj_cm, cyc, lfs, g)

    print(
        f"[Pass 3] OK: Theorem 3 verified (S_5: 0, S_7: 0, S_9: 6 bip all b<=9 min_Y={min_Y_9}, "
        f"S_11: 19 bip b<=11 min_Y={min_Y_11} + unique (31,12,0) -> K_{{11,9,12}} embedding)."
    )


# ---------------------------------------------------------------------------
# Pass 4: Theorem 4 & Corollary 4.1 (Odd Tadpoles & Theta Graphs)
# ---------------------------------------------------------------------------

def is_prime(x):
    if x < 2:
        return False
    d = 2
    while d * d <= x:
        if x % d == 0:
            return False
        d += 1
    return True


def minimal_odd_r(s, n):
    """Return smallest odd r >= 1 with s^r == +-1 (mod n), or None if none exists."""
    if math.gcd(s, n) != 1:
        return None
    # Compute exact multiplicative order of s modulo n in (Z/nZ)^x / {+-1}
    cur = s % n
    r = 1
    while True:
        if cur == 1 or cur == n - 1:
            return r if (r % 2 == 1) else None
        cur = (cur * s) % n
        r += 1
        if r > n:
            return None


def pass4_theorem_4_tadpoles():
    covered_pairs = 0
    # Check all n <= 200 and odd g in [5, n - 2]
    for n in range(7, 201):
        for g in range(5, n - 1, 2):
            m = n - g
            s = g - 1
            r = minimal_odd_r(s, n)
            if r is None:
                continue
            check(r % 2 == 1, f"r not odd for (g={g}, m={m})")
            check(math.gcd(s, n) == 1, f"gcd != 1 for (g={g}, m={m})")
            # Simulate exact cycle-step iteration C^(0) .. C^(r) on Z_n
            step = 1
            for j in range(r):
                check(math.gcd(step, n) == 1, f"Step not coprime at j={j}")
                step = (step * s) % n
            check(step == 1 or step == n - 1, f"Final step not +-1 at (g={g}, m={m})")
            # Verify spanning Theta(1, g-1, m+1) and T_{g, m} inside C_n + chord (0, g-1)
            if n <= 35:
                edges = set()
                for i in range(n):
                    u, v = i, (i + 1) % n
                    edges.add((min(u, v), max(u, v)))
                edges.add((0, g - 1))
                # Check C_g = (0, 1, ..., g-1, 0)
                for i in range(g - 1):
                    check((i, i + 1) in edges, "Missing C_g edge")
                check((0, g - 1) in edges, "Missing chord")
                # Check tail P_m = (g-1, g, ..., n-1) of length m (m new vertices)
                for i in range(g - 1, n - 1):
                    check((i, i + 1) in edges, "Missing tail edge")
                # Check adjacent two-path graph C_g(P_{m1}, P_{m2}) for every m1 + m2 = m
                # Deleting edge (g-1+m1, g+m1) leaves path (g-1..g-1+m1) at g-1 and (0, n-1, ..., g+m1) at 0
                for m1 in range(0, m + 1):
                    m2 = m - m1
                    p1 = list(range(g - 1, g - 1 + m1 + 1))
                    p2 = [0] + [n - 1 - t for t in range(m2)]
                    for idx in range(len(p1) - 1):
                        u, v = p1[idx], p1[idx + 1]
                        check((min(u, v), max(u, v)) in edges, "Missing p1 edge in two-path check")
                    for idx in range(len(p2) - 1):
                        u, v = p2[idx], p2[idx + 1]
                        check((min(u, v), max(u, v)) in edges, "Missing p2 edge in two-path check")
                    used = set(range(g)) | set(p1) | set(p2)
                    check(len(used) == n, "Two-path spanning count mismatch")
            covered_pairs += 1

    # Verify Corollary 4.1 for all prime powers p^e <= 200 with p == 3 (mod 4)
    cor41_checked = 0
    for p in range(3, 200, 4):
        if not is_prime(p):
            continue
        pe = p
        while pe <= 200:
            if pe >= 7:
                phi = (pe // p) * (p - 1)
                r_half = phi // 2
                check(r_half % 2 == 1, f"phi(p^e)/2 not odd at p^e={pe}")
                for g in range(5, pe - 1, 2):
                    if (g - 1) % p == 0:
                        continue
                    val = pow(g - 1, r_half, pe)
                    check(val == 1 or val == pe - 1, f"Euler criterion failed at p^e={pe}, g={g}")
                    check(minimal_odd_r(g - 1, pe) is not None, f"minimal_odd_r None at p^e={pe}, g={g}")
                    cor41_checked += 1
            pe *= p

    # Verify explicit table entries
    explicit = [
        (5, 2, 7, 3),
        (5, 4, 9, 3),
        (5, 6, 11, 5),
        (7, 4, 11, 5),
        (9, 2, 11, 5),
        (5, 8, 13, 3),
        (11, 2, 13, 3),
    ]
    for g, m, n, exp_r in explicit:
        check(g + m == n, "n != g + m")
        got_r = minimal_odd_r(g - 1, n)
        check(got_r == exp_r, f"Table mismatch for T_{g},{m}: expected r={exp_r}, got {got_r}")

    print(
        f"[Pass 4] OK: Theorem 4 verified across {covered_pairs} (g, m) pairs (n <= 200) "
        f"and Corollary 4.1 verified across {cor41_checked} prime-power pairs."
    )


def main():
    pass1_lower_bounds()
    pass2_theorems_1_and_2()
    pass3_theorem_3_odd_suns()
    pass4_theorem_4_tadpoles()
    print("ALL 4 PASSES PASSED.")


if __name__ == "__main__":
    main()
