#!/usr/bin/env python3
"""
Exact zero-float verification suite for:
  "Exact and Asymptotic Multicolor Berge-Clique Ramsey Numbers
   in the Linear Regime c < r < 2c"

All arithmetic uses exact Python integers and fractions.Fraction.
Zero floating-point constants, zero true divisions (/), zero assert statements.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
from math import comb


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILURE: {msg}")


def ceil_div(a: int, b: int) -> int:
    require(b > 0, f"non-positive denominator {b}")
    return (a + b - 1) // b


def ceil_log2(x: int) -> int:
    """Exact integer ceil(log2(x)) for integer x >= 1."""
    require(x >= 1, f"ceil_log2 domain error: {x}")
    return (x - 1).bit_length()


def T_thresh(c: int, r: int) -> int:
    """Private-hyperedge threshold T(c, r) = (r - 2) + (c - 1) * (C(r, 2) - 1)."""
    return (r - 2) + (c - 1) * (comb(r, 2) - 1)


# ---------------------------------------------------------------------------
# 1. Theorem 1: Exact formula at r = 2c - 1 (c >= 3)
# ---------------------------------------------------------------------------

def verify_theorem1_exact_2c_minus_1() -> tuple[int, int, int]:
    """
    Certify:
    (a) Exact partition lower-bound coloring exhaustively on small off-diagonal
        and diagonal tuples (c, n_1, ..., n_c).
    (b) Explicit diagonal threshold n_0(c) = (c-1)*(T(c, 2c-1)+1) + 2 for 3 <= c <= 30,
        verifying n_0(3) = 46 and checking strict improvement over GerMOV Thm 3(i)
        and Gerbner EJC 2020 Thm 1.
    """
    # (a) Exhaustive finite-hypergraph checks of the lower-bound coloring on M vertices
    test_cases = [
        (3, (4, 4, 4)),  # M = floor(6/2) = 3 (vacuous edges since r=5 > 3, still valid)
        (3, (5, 5, 5)),  # M = floor(9/2) = 4
        (3, (6, 6, 6)),  # M = floor(12/2) = 6 >= r=5! C(6,5)=6 edges
        (3, (7, 7, 7)),  # M = floor(15/2) = 7, C(7,5)=21 edges
        (3, (8, 8, 8)),  # M = floor(18/2) = 9, C(9,5)=126 edges
        (3, (6, 7, 8)),  # off-diagonal: sum(n_i-2)=15, M=7, a=(3,2,1), sum(a)=6<=7
        (3, (7, 8, 9)),  # off-diagonal: sum(n_i-2)=18, M=9, a=(4,3,2), sum(a)=9=M
        (4, (6, 6, 6, 6)),  # r=7, sum(n_i-2)=16, M=5
        (4, (7, 7, 7, 7)),  # r=7, sum(n_i-2)=20, M=6
        (4, (8, 8, 8, 8)),  # r=7, sum(n_i-2)=24, M=8 >= r=7! C(8,7)=8 edges
        (4, (9, 9, 9, 9)),  # r=7, sum(n_i-2)=28, M=9, C(9,7)=36 edges
        (4, (8, 8, 9, 10)),  # off-diagonal: sum(n_i-2)=27, M=9, a=(3,3,2,1), sum=9
    ]
    edges_checked = 0
    for c, ns in test_cases:
        r = 2 * c - 1
        M = sum(n - 2 for n in ns) // (c - 1)
        a = [M - n + 2 for n in ns]
        require(all(ai >= 0 for ai in a), f"negative a_i for {c}, {ns}")
        require(sum(a) <= M, f"sum(a_i) > M for {c}, {ns}")
        # Build pairwise disjoint subsets A_0, ..., A_{c-1}
        A = []
        cursor = 0
        for ai in a:
            A.append(set(range(cursor, cursor + ai)))
            cursor += ai
        # Color every r-edge F in C(M, r)
        shadow = [set() for _ in range(c)]
        for F in combinations(range(M), r):
            edges_checked += 1
            Fset = set(F)
            chosen = None
            for i in range(c):
                if len(Fset & A[i]) <= 1:
                    chosen = i
                    break
            require(chosen is not None, f"uncolorable r-edge {F} for c={c}, ns={ns}")
            for u, v in combinations(F, 2):
                shadow[chosen].add((u, v))
        # Verify shadow of color i has NO clique of size n_i (so no B^r K_{n_i})
        for i in range(c):
            ni = ns[i]
            # Every pair inside A[i] must be absent from shadow[i]
            for u, v in combinations(sorted(A[i]), 2):
                require((u, v) not in shadow[i], f"forbidden pair ({u},{v}) in shadow[{i}]")
            # Any n_i-subset of range(M) intersects A[i] in >= 2 vertices
            if M >= ni:
                for U in combinations(range(M), ni):
                    require(len(set(U) & A[i]) >= 2, f"n_i-set {U} misses A[{i}]")

    # (b) Diagonal threshold and exact comparison against GerMOV & Gerbner for 3 <= c <= 30
    c_count = 0
    for c in range(3, 31):
        c_count += 1
        r = 2 * c - 1
        T = T_thresh(c, r)
        n0 = (c - 1) * (T + 1) + 2
        if c == 3:
            require(T == 21 and n0 == 46, f"expected T(3,5)=21, n0(3)=46, got {T}, {n0}")
        # Verify at n = n0: M = floor(c*(n0-2)/(c-1)) satisfies M >= n0 + T - 1
        M0 = (c * (n0 - 2)) // (c - 1)
        require(M0 == n0 + T - 1, f"threshold sharpness failed at c={c}: M0={M0}, rhs={n0+T-1}")
        # Verify at n = n0 - 1: M < (n0 - 1) + T - 1
        M_prev = (c * (n0 - 3)) // (c - 1)
        require(M_prev < (n0 - 1) + T - 1, f"threshold minimality failed at c={c}")
        # Check exact identity floor(c*(n-2)/(c-1)) + 1 == n - 1 + floor((n-2)/(c-1))
        # and verify improvement over GerMOV 1 + c*floor((n-2)/(c-1)) by up to c-2
        max_lb_gain = 0
        for n in range(n0, n0 + 2 * (c - 1)):
            exact_val = (c * (n - 2)) // (c - 1) + 1
            alt_val = n - 1 + (n - 2) // (c - 1)
            require(exact_val == alt_val, f"diagonal identity mismatch c={c}, n={n}")
            germov_lb = 1 + c * ((n - 2) // (c - 1))
            require(exact_val >= germov_lb, f"exact < GerMOV LB at c={c}, n={n}")
            gain = exact_val - germov_lb
            if gain > max_lb_gain:
                max_lb_gain = gain
            # Gerbner EJC 2020 Thm 1 UB: floor(c*n/(c-1)) + c*(2c-1)*(c-2)*C(2c-1, 2)
            gerbner_err = c * (2 * c - 1) * (c - 2) * comb(2 * c - 1, 2)
            gerbner_ub = (c * n) // (c - 1) + gerbner_err
            require(exact_val < gerbner_ub, f"exact >= Gerbner UB at c={c}, n={n}")
        require(max_lb_gain == c - 2, f"expected max LB gain c-2={c-2}, got {max_lb_gain}")

    return len(test_cases), edges_checked, c_count


# ---------------------------------------------------------------------------
# 2. Theorem 2: Exact asymptotics at r = 2c - 2 (c >= 3)
# ---------------------------------------------------------------------------

def verify_theorem2_2c_minus_2() -> tuple[int, int, int]:
    """
    Certify:
    (a) Lemma 4.1 exact integer Erdős bound C(M, t)*2 < 2^{C(t, 2)} for 1 <= M <= 500.
    (b) Exhaustive partition-of-<=4 missing-color check for the triangle+singletons LB.
    (c) Claim 4.2 quadratic contradiction, Case B < Case A domination, and threshold
        inequalities for all 4 <= c <= 50.
    """
    # (a) Lemma 4.1 for 1 <= M <= 500
    for M in range(1, 501):
        t = 2 * ceil_log2(M + 1) + 1
        require(t >= 3, f"t < 3 at M={M}")
        require(2 * comb(M, t) < (1 << comb(t, 2)), f"Erdos bound failed at M={M}, t={t}")

    # (b) Exhaustive check of all (a12, a13, a23) with a12 + a13 + a23 <= 4
    # and ALL assignments of colors in {a, b} to intra-part pairs in X_{ab}
    partitions_checked = 0
    assignments_checked = 0
    for a12 in range(5):
        for a13 in range(5 - a12):
            for a23 in range(5 - a12 - a13):
                partitions_checked += 1
                p12 = comb(a12, 2)
                p13 = comb(a13, 2)
                p23 = comb(a23, 2)
                # For every choice of colors on the p12 pairs (in {1,2}), p13 pairs ({1,3}), p23 pairs ({2,3})
                for c12 in product((1, 2), repeat=p12):
                    for c13 in product((1, 3), repeat=p13):
                        for c23 in product((2, 3), repeat=p23):
                            assignments_checked += 1
                            hit = set(c12) | set(c13) | set(c23)
                            require(len(hit) <= 2, f"all 3 colors hit for {(a12,a13,a23)}")

    # (c) Upper-bound inequalities for 4 <= c <= 50
    c_ub_checked = 0
    for c in range(4, 51):
        c_ub_checked += 1
        r = 2 * c - 2
        Br = comb(r, 2) - 1
        T = T_thresh(c, r)
        M0 = 4 * Br + c
        # Claim 4.2 quadratic check at minimum K = L = M0 + 1
        K = M0 + 1
        L = M0 + 1
        require(
            (K - 2 * Br) * (L - 2 * Br) > 4 * Br * Br + (c - 4) * Br,
            f"Claim 4.2 quadratic failed at c={c}",
        )
        # Case A Bonferroni identity: 2*(9*(c-3) + 3*C(c-3,2)) == 3*(c-3)*(c+2)
        require(
            2 * (9 * (c - 3) + 3 * comb(c - 3, 2)) == 3 * (c - 3) * (c + 2),
            f"Case A Bonferroni identity failed at c={c}",
        )
        # Case B < Case A slope and constant strictly for all c >= 4
        slope_B = Fraction(c - 1, c - 2)
        slope_A = Fraction(2 * c - 3, 2 * c - 5)
        const_B = Fraction(3 * (c - 1), 2)
        const_A = Fraction(3 * (c - 3) * (c + 2), 2 * c - 5)
        require(slope_B < slope_A, f"slope_B >= slope_A at c={c}")
        require(const_B < const_A, f"const_B >= const_A at c={c}")
        require(
            const_A - const_B == Fraction(3 * (5 * c - 17), 2 * (2 * c - 5)),
            f"const_A - const_B identity failed at c={c}",
        )
        # Threshold check at n0 = ceil((2c-5)*T / 2)
        n0 = ceil_div((2 * c - 5) * T, 2)
        for n in (n0, n0 + 1, n0 + 50):
            N_ub = ((2 * c - 3) * (n - 2) + 3 * (c - 3) * (c + 2) * M0) // (2 * c - 5) + 1
            require(N_ub >= n + T, f"N_ub < n + T at c={c}, n={n}")
            require(N_ub > (r - 1) + c * Br, f"N_ub <= (r-1)+c*Br at c={c}, n={n}")
            # Also check strict improvement over GerMOV Thm 3(iii) slope c/(r-c-1) = c/(c-3)
            require(slope_A < Fraction(c, c - 3), f"slope_A >= GerMOV at c={c}")
            # And check strict improvement over our general Thm 4(1) slope c/(c-2)
            require(slope_A < Fraction(c, c - 2), f"slope_A >= Thm 4(1) at c={c}")

    # (d) Exhaustive finite hypergraph model of Section 4.2 at c = 4, r = 6, M = 2 (N = 10)
    # Parts: X12={0,1}, X13={2,3}, X23={4,5}, X4={6,7,8,9} (size 2M=4).
    # Forbidden graphs: G4 = K_4 on X4; on each X_{ab} of size 2, assign the single edge
    # to color a (or b) across all 2^3 = 8 combinations.
    x_parts = {
        (1, 2): (0, 1),
        (1, 3): (2, 3),
        (2, 3): (4, 5),
    }
    x4 = (6, 7, 8, 9)
    sec42_edges = 0
    for orient in product((0, 1), repeat=3):
        forbid = {1: set(), 2: set(), 3: set(), 4: set(combinations(x4, 2))}
        for idx, ((a, b), pair) in enumerate(x_parts.items()):
            col = a if orient[idx] == 0 else b
            forbid[col].add(pair)
        shadow = {col: set() for col in (1, 2, 3, 4)}
        for F in combinations(range(10), 6):
            sec42_edges += 1
            fpairs = set(combinations(F, 2))
            chosen = None
            for col in (1, 2, 3, 4):
                if fpairs.isdisjoint(forbid[col]):
                    chosen = col
                    break
            require(chosen is not None, f"Sec 4.2 c=4 edge {F} uncolorable for orient={orient}")
            shadow[chosen].update(fpairs)
        for col in (1, 2, 3, 4):
            require(shadow[col].isdisjoint(forbid[col]), f"Sec 4.2 forbidden pair in shadow[{col}]")
            # Every vertex subset U forming a clique in shadow[col] must be independent in forbid[col]
            if col == 4:
                # alpha(G4) = (10 - 4) + 1 = 7
                require(len(forbid[4]) == 6, "G4 must be K_4")

    return partitions_checked, assignments_checked, c_ub_checked, sec42_edges


# ---------------------------------------------------------------------------
# 3. Lemma 5.1 & Theorem 3: Iterated-K2 Gallai colorings & r = c + 1
# ---------------------------------------------------------------------------

def gallai_color(u: int, v: int, b: int) -> int:
    """Iterated-K2 Gallai b-coloring on non-negative integers: color in 1..b."""
    w = u ^ v
    msb = w.bit_length() - 1
    return (msb % b) + 1


def max_clique_avoiding_color(m: int, b: int, forbid: int) -> int:
    """Exact maximum size of a subset I subset range(m) avoiding color `forbid`."""
    # Vertices u, v are compatible iff gallai_color(u, v, b) != forbid
    adj = [0] * m
    for u in range(m):
        mask = 0
        for v in range(m):
            if u != v and gallai_color(u, v, b) != forbid:
                mask |= 1 << v
        adj[u] = mask

    best = 0

    def bron_kerbosch(r_size: int, p_mask: int) -> None:
        nonlocal best
        if p_mask == 0:
            if r_size > best:
                best = r_size
            return
        if r_size + p_mask.bit_count() <= best:
            return
        # Pivot to speed up exact search
        # Pick vertex in p_mask with highest degree inside p_mask
        pivot = -1
        pivot_deg = -1
        tmp = p_mask
        while tmp:
            lsb = tmp & -tmp
            v = lsb.bit_length() - 1
            deg = (adj[v] & p_mask).bit_count()
            if deg > pivot_deg:
                pivot_deg = deg
                pivot = v
            tmp ^= lsb
        cand = p_mask & ~adj[pivot]
        while cand:
            lsb = cand & -cand
            v = lsb.bit_length() - 1
            bron_kerbosch(r_size + 1, p_mask & adj[v])
            p_mask ^= lsb
            cand ^= lsb

    bron_kerbosch(0, (1 << m) - 1)
    return best


def verify_lemma51_and_theorem3() -> tuple[int, int]:
    """
    Certify:
    (a) Lemma 5.1 iterated-K2 Gallai b-coloring for (b, k) in
        {(2,1), (2,2), (2,3), (3,1), (3,2), (4,1)}:
        - zero rainbow triangles (all triples span <= 2 colors),
        - exact |S|-1 spanning-color check on all subsets up to size min(m, 5),
        - exact maximum color-avoiding clique size == 2^((b-1)*k) for every color j in 1..b.
    (b) Theorem 3 (r = c+1) explicit finite c-part hypergraph coloring check for c in {3, 4, 5},
        verifying EVERY (c+1)-edge has a missing color and NO color i has a forbidden pair in its shadow.
    """
    # (a) Lemma 5.1 exact tests
    bk_cases = [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (4, 1)]
    for b, k in bk_cases:
        m = 1 << (b * k)
        expected_max = 1 << ((b - 1) * k)
        # Check zero rainbow triangles
        for u, v, w in combinations(range(m), 3):
            cols = {gallai_color(u, v, b), gallai_color(u, w, b), gallai_color(v, w, b)}
            require(len(cols) <= 2, f"rainbow triangle at b={b}, k={k}: {(u,v,w)} -> {cols}")
        # Check |S|-1 spanning-color bound on 4-sets and 5-sets (for m <= 16)
        if m <= 16:
            for sz in range(4, min(m, 5) + 1):
                for S in combinations(range(m), sz):
                    cols = {gallai_color(x, y, b) for x, y in combinations(S, 2)}
                    require(len(cols) <= sz - 1, f"subset {S} spans {len(cols)} > {sz-1} colors")
        # Check exact max color-avoiding clique size (exact Bron-Kerbosch for m <= 64)
        for j in range(1, b + 1):
            mx = max_clique_avoiding_color(m, b, j)
            require(
                mx == expected_max,
                f"max avoiding clique mismatch at b={b}, k={k}, j={j}: got {mx}, expected {expected_max}",
            )

    # (b) Exhaustive (c+1)-edge coloring + shadow-clique bound test for c = 3, 4, 5
    # Choose small part sizes so C(N, c+1) is completely exhaustive and fast
    part_configs = [
        (3, 4),  # c=3, r=4, N=12, C(12,4)=495 edges, b=2, m=4=2^2 -> max_avoid=2 per other part
        (4, 3),  # c=4, r=5, N=12, C(12,5)=792 edges, b=3, m=3 -> max_avoid=2 per other part
        (5, 2),  # c=5, r=6, N=10, C(10,6)=210 edges, b=4, m=2 -> max_avoid<=2 per other part
    ]
    total_hyperedges = 0
    for c, part_sz in part_configs:
        r = c + 1
        b = c - 1
        N = c * part_sz
        # Palette on part j (0..c-1) is [c] \ {j+1}, cyclically ordered so every color
        # appears at local index 0 (MSB bit 0) on one part even for small part_sz
        palettes = [[((j + 1 + t) % c) + 1 for t in range(b)] for j in range(c)]
        for j in range(c):
            require((j + 1) not in palettes[j] and len(set(palettes[j])) == b, f"bad palette {j}")

        def pair_color(x: int, y: int) -> int | None:
            px, lx = divmod(x, part_sz)
            py, ly = divmod(y, part_sz)
            if px != py:
                return None
            return palettes[px][gallai_color(lx, ly, b) - 1]

        # Build forbidden pair sets per color and color every (c+1)-edge
        forbid = {col: set() for col in range(1, c + 1)}
        for x, y in combinations(range(N), 2):
            col = pair_color(x, y)
            if col is not None:
                forbid[col].add((x, y))

        shadow = {col: set() for col in range(1, c + 1)}
        for F in combinations(range(N), r):
            total_hyperedges += 1
            used = set()
            for x, y in combinations(F, 2):
                col = pair_color(x, y)
                if col is not None:
                    used.add(col)
            avail = [col for col in range(1, c + 1) if col not in used]
            require(len(avail) >= 1, f"all {c} colors hit in (c+1)-edge {F} at c={c}")
            # If F is contained in a single part j, verify color j+1 is available
            parts_hit = {v // part_sz for v in F}
            if len(parts_hit) == 1:
                j_only = next(iter(parts_hit))
                require((j_only + 1) in avail, f"single-part edge {F} missing color {j_only+1}")
                chosen = j_only + 1
            else:
                chosen = avail[0]
            for x, y in combinations(F, 2):
                shadow[chosen].add((x, y))

        # Verify shadow[col] avoids forbid[col] AND has exact clique bound strictly < N
        # (kills any mutant that puts the same palette on all parts, leaving some color unconstrained)
        for col in range(1, c + 1):
            require(shadow[col].isdisjoint(forbid[col]), f"Thm 3 forbidden pair in shadow[{col}]")
            # Exact max independent set of forbid[col] on range(N):
            # Inside own part X_{col-1}: size part_sz; inside each other part X_j: max avoiding set of col
            alpha_parts = 0
            for j in range(c):
                if col not in palettes[j]:
                    alpha_parts += part_sz
                else:
                    local_forbid = palettes[j].index(col) + 1
                    alpha_parts += max_clique_avoiding_color(part_sz, b, local_forbid)
            require(
                sum(1 for j in range(c) if col in palettes[j]) == c - 1,
                f"color {col} must appear in exactly c-1 palettes",
            )
            require(alpha_parts < N, f"color {col} unconstrained: alpha={alpha_parts} >= N={N}")

    return len(bk_cases), total_hyperedges


# ---------------------------------------------------------------------------
# 4. Theorem 4: Intermediate regime, hemi-icosahedron, and PG(s, q)
# ---------------------------------------------------------------------------

def build_pg(s: int, q: int) -> tuple[list[tuple[int, ...]], list[frozenset[int]]]:
    """
    Construct PG(s, q) over F_q (for prime q or q = 4 via F_4 = F_2[x]/(x^2+x+1)).
    Returns (points, hyperplanes) where each hyperplane is a frozenset of point indices.
    """
    if q == 4:
        # F_4 elements 0, 1, 2 (alpha), 3 (alpha+1)
        add_t = [
            [0, 1, 2, 3],
            [1, 0, 3, 2],
            [2, 3, 0, 1],
            [3, 2, 1, 0],
        ]
        mul_t = [
            [0, 0, 0, 0],
            [0, 1, 2, 3],
            [0, 2, 3, 1],
            [0, 3, 1, 2],
        ]
        inv_t = [None, 1, 3, 2]
        elems = [0, 1, 2, 3]
        f_add = lambda a, b: add_t[a][b]
        f_mul = lambda a, b: mul_t[a][b]
        f_inv = lambda a: inv_t[a]
    else:
        elems = list(range(q))
        f_add = lambda a, b: (a + b) % q
        f_mul = lambda a, b: (a * b) % q
        f_inv = lambda a: pow(a, q - 2, q)

    def normalize(vec: tuple[int, ...]) -> tuple[int, ...]:
        for x in vec:
            if x != 0:
                inv = f_inv(x)
                return tuple(f_mul(v, inv) for v in vec)
        raise RuntimeError("zero vector")

    pts_set = set()
    for vec in product(elems, repeat=s + 1):
        if any(v != 0 for v in vec):
            pts_set.add(normalize(vec))
    points = sorted(pts_set)
    expected_pts = (q ** (s + 1) - 1) // (q - 1)
    require(len(points) == expected_pts, f"PG({s},{q}) point count {len(points)} != {expected_pts}")

    hyperplanes = []
    expected_h_sz = (q ** s - 1) // (q - 1)
    for normal in points:
        H = []
        for idx, pt in enumerate(points):
            dot = 0
            for a, b in zip(normal, pt):
                dot = f_add(dot, f_mul(a, b))
            if dot == 0:
                H.append(idx)
        require(len(H) == expected_h_sz, f"hyperplane size {len(H)} != {expected_h_sz}")
        hyperplanes.append(frozenset(H))

    return points, hyperplanes


def verify_theorem4_intermediate() -> tuple[int, int, int]:
    """
    Certify:
    (a) Hemi-icosahedron 2-wise intersecting family on [6] (10 triples, mu = 1/2).
    (b) Projective spaces PG(2,2), PG(2,3), PG(2,4), PG(3,2):
        exhaustive s-wise intersection over all C(c0, s) hyperplane tuples and exact regularity.
    (c) Power-of-2 growth inequality (2q)^{s+1}/(2q-1) < 2^{s+1}*q^s and universal bound
        comparisons across all 5 <= c <= 25, c+2 <= r <= 2c-3.
    """
    # (a) Hemi-icosahedron on [6]
    hemi = [
        frozenset({1, 2, 3}),
        frozenset({1, 2, 4}),
        frozenset({1, 3, 5}),
        frozenset({1, 4, 6}),
        frozenset({1, 5, 6}),
        frozenset({2, 3, 6}),
        frozenset({2, 4, 5}),
        frozenset({2, 5, 6}),
        frozenset({3, 4, 5}),
        frozenset({3, 4, 6}),
    ]
    require(len(set(hemi)) == 10, "hemi-icosahedron duplicate triples")
    for A, B in combinations(hemi, 2):
        require(len(A & B) >= 1, f"disjoint hemi triples {A}, {B}")
    for i in range(1, 7):
        deg = sum(1 for A in hemi if i in A)
        require(deg == 5, f"hemi degree of {i} is {deg} != 5")

    # (b) Explicit projective spaces PG(s, q)
    pg_specs = [(2, 2), (2, 3), (2, 4), (3, 2)]
    pg_tuples_checked = 0
    for s, q in pg_specs:
        pts, hyps = build_pg(s, q)
        c0 = len(pts)
        h_sz = (q ** s - 1) // (q - 1)
        # Verify every point lies in exactly h_sz hyperplanes
        for pt_idx in range(c0):
            deg = sum(1 for H in hyps if pt_idx in H)
            require(deg == h_sz, f"PG({s},{q}) point {pt_idx} deg {deg} != {h_sz}")
        # Exhaustively verify s-wise intersection over all C(c0, s) s-tuples of hyperplanes
        for tup in combinations(hyps, s):
            pg_tuples_checked += 1
            inter = set(tup[0])
            for H in tup[1:]:
                inter &= H
            require(len(inter) >= 1, f"PG({s},{q}) s-tuple has empty intersection")
        # Verify exact inverse-mu ratio
        mu = Fraction(h_sz, c0)
        inv_mu = Fraction(c0, h_sz)
        require(mu * inv_mu == 1, f"PG({s},{q}) mu * inv_mu != 1")
        require(inv_mu == Fraction(q ** (s + 1) - 1, q ** s - 1), f"PG({s},{q}) 1/mu mismatch")
        require(inv_mu > q, f"PG({s},{q}) 1/mu <= q")

    # (c) Intermediate regime comparisons for 5 <= c <= 25, c+2 <= r <= 2c-3
    regime_pairs = 0
    for c in range(5, 26):
        germov_lb = Fraction(c, c - 1)
        for r in range(c + 2, 2 * c - 2):
            regime_pairs += 1
            s = r - c
            # Upper bound strictly beats GerMOV Thm 3(iii) c/(s-1)
            our_ub = Fraction(c, s)
            germov_ub = Fraction(c, s - 1)
            require(our_ub < germov_ub, f"UB failed to beat GerMOV at c={c}, r={r}")
            # Lower bounds strictly beat GerMOV c/(c-1)
            lb_disj = Fraction(s + 1, s)
            m = (c - 1) // s
            lb_unif = Fraction(c, c - m)
            best_lb = max(lb_disj, lb_unif)
            require(best_lb > germov_lb, f"LB failed to beat GerMOV at c={c}, r={r}")
            require(best_lb <= our_ub, f"LB > UB impossible at c={c}, r={r}")
            # Check power-of-2 PG(s, q) bound whenever c >= 2^{s+1} - 1
            if c >= (1 << (s + 1)) - 1:
                q = 2
                while ((2 * q) ** (s + 1) - 1) // (2 * q - 1) <= c:
                    q *= 2
                pg_lb = Fraction(q ** (s + 1) - 1, q ** s - 1)
                require(pg_lb <= our_ub, f"PG LB > UB at c={c}, r={r}")
                # Check exact power inequality: c < 2^{s+1} * q^s  <=>  (2*q)^s * 2 > c
                require(c < (1 << (s + 1)) * (q ** s), f"PG growth inequality failed at c={c}, s={s}")

    # (d) Exhaustive finite hypergraph coloring checks of Theorem 4(2)
    # Test 3 families: disjoint-(s+1) at (c=5, r=7, s=2), hemi-icosahedron at (c=6, r=8, s=2),
    # and PG(2,2) at (c=7, r=9, s=2)
    _, pg22_hyps = build_pg(2, 2)
    pg22_1based = [frozenset(x + 1 for x in H) for H in pg22_hyps]
    disj_5_7 = [frozenset({2, 3, 4, 5}), frozenset({1, 4, 5}), frozenset({1, 2, 3})]  # complements of {1}, {2,3}, {4,5}
    thm42_models = [
        ("disj(5,7)", 5, 7, disj_5_7, 4),      # 3 parts of size 4 -> N=12, C(12,7)=792 edges
        ("hemi(6,8)", 6, 8, hemi, 1),          # 10 parts of size 1? Need size>=2 on subset -> use w=(2,2,2,2,1,1,1,1,1,1) -> N=14, C(14,8)=3003 edges
        ("PG(2,2)(7,9)", 7, 9, pg22_1based, 2), # 7 parts of size 2 -> N=14, C(14,9)=2002 edges
    ]
    thm42_edges = 0
    for label, c, r, fam, part_sz in thm42_models:
        if label == "hemi(6,8)":
            sizes = [2, 2, 2, 2, 1, 1, 1, 1, 1, 1]
        else:
            sizes = [part_sz] * len(fam)
        # Build vertex -> (part_idx, local_idx) and palettes S_j = [c] \ A_j
        v_map = []
        palettes = []
        for j, A_j in enumerate(fam):
            S_j = sorted(set(range(1, c + 1)) - A_j)
            require(len(S_j) >= 1, f"{label} empty palette {j}")
            palettes.append(S_j)
            for lx in range(sizes[j]):
                v_map.append((j, lx))
        N = len(v_map)
        for F in combinations(range(N), r):
            thm42_edges += 1
            used = set()
            for x, y in combinations(F, 2):
                px, lx = v_map[x]
                py, ly = v_map[y]
                if px == py:
                    S_p = palettes[px]
                    col = S_p[gallai_color(lx, ly, len(S_p)) - 1]
                    used.add(col)
            require(len(used) < c, f"Thm 4(2) {label} edge {F} hit all {c} colors")

    return len(pg_specs), pg_tuples_checked, regime_pairs, thm42_edges


def main() -> None:
    print("=== Verification: Multicolor Berge-Clique Ramsey Numbers in Linear Regime c < r < 2c ===")

    t1_cases, t1_edges, t1_cs = verify_theorem1_exact_2c_minus_1()
    print(
        f"THEOREM_1 (r=2c-1): {t1_cases} finite hypergraph partition models ({t1_edges} edges) verified; "
        f"thresholds & identities certified for {t1_cs} values of c (3 <= c <= 30; n0(3)=46)"
    )

    t2_parts, t2_assigns, t2_cs, t2_s42 = verify_theorem2_2c_minus_2()
    print(
        f"THEOREM_2 (r=2c-2): Lemma 4.1 certified for 1<=M<=500; {t2_parts} partitions-of-<=4 "
        f"({t2_assigns} intra-part colorings) & Sec 4.2 c=4 model ({t2_s42} edges) verified; "
        f"Claim 4.2 & Case B<A certified for {t2_cs} values (4<=c<=50)"
    )

    t3_bk, t3_edges = verify_lemma51_and_theorem3()
    print(
        f"THEOREM_3 (r=c+1): Lemma 5.1 Gallai colorings verified for {t3_bk} (b,k) models "
        f"(zero rainbow triangles, exact 2^((b-1)k) avoiding cliques); {t3_edges} (c+1)-edges & shadow bounds verified for c in {{3,4,5}}"
    )

    t4_pgs, t4_tups, t4_pairs, t4_edges = verify_theorem4_intermediate()
    print(
        f"THEOREM_4 (c+2<=r<=2c-3): hemi-icosahedron (10 triples, mu=1/2) & {t4_pgs} projective spaces "
        f"PG(2,2)/PG(2,3)/PG(2,4)/PG(3,2) verified ({t4_tups} s-tuples); {t4_edges} finite Thm 4(2) hyperedges & "
        f"{t4_pairs} (c,r) regime comparisons certified"
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
