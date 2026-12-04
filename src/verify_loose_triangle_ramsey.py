#!/usr/bin/env python3
"""Exact integer and rational verifier for the sub-3k upper bound on R_k(C_3^3).

Verifies:
  1. Lemma 1, Observation 2.1, Theorem 1 (Master Directed-Shadow Theorem),
     Corollary 1a (weighted-degree bound), and Theorem 2 (closed-form
     degree-Turan stability) across structured and greedy maximal C_3^3-free
     3-graphs, confirming all four arc types and both directed 3-cycle patterns
     are exercised.
  2. Sharpness witness F_T (Frankl-Furedi-Goorevitch-Holzman-Simonyi 2026,
     Corollary 9) for N = 6..18: C_3^3-free, |E(F_T)| = floor((N-1)^2 / 4),
     and Delta_1(F_T) = N - 2.
  3. Theorem 2 exact polynomial and Euclidean-division proof of
     (1 - h)(1 - h + 2*sqrt(h^2 - x^2)) <= 1 - x on x in [1/4, 1], h in [x, 1].
  4. Theorem 3 exact rational root bracketing of (x_0*, c*) and exact piecewise
     cubic concavity certificates for c = 2541/1000, c = 2540513/1000000, and
     c = 163/64.

Uses only Python standard library with exact int and fractions.Fraction
arithmetic (zero floating-point operations, zero true division, zero asserts).
"""

from fractions import Fraction
from itertools import combinations
import random
import sys


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILED: {msg}")


def frac_decimal_str(val, digits=7):
    """Format an exact Fraction to a floor-truncated decimal string (exact lower bound for >= 0)."""
    sign = "-" if val < 0 else ""
    av = -val if val < 0 else val
    scale = 10 ** digits
    scaled = (av.numerator * scale) // av.denominator
    whole = scaled // scale
    rem = scaled % scale
    return f"{sign}{whole}.{rem:0{digits}d}"


def frac_decimal_ceil_str(val, digits=7):
    """Format a nonnegative exact Fraction rounded UP (exact upper bound)."""
    require(val >= 0, "frac_decimal_ceil_str expects nonnegative Fraction")
    scale = 10 ** digits
    scaled = (val.numerator * scale + val.denominator - 1) // val.denominator
    whole = scaled // scale
    rem = scaled % scale
    return f"{whole}.{rem:0{digits}d}"


# ---------------------------------------------------------------------------
# Hypergraph utilities (exact integer operations)
# ---------------------------------------------------------------------------

def has_loose_triangle(edges):
    """Return True iff the 3-graph `edges` contains a copy of C_3^3."""
    edge_list = list(edges)
    m = len(edge_list)
    pair_to_edges = {}
    v_to_edges = {}
    for idx, e in enumerate(edge_list):
        a, b, c = e
        for v in e:
            v_to_edges.setdefault(v, []).append(idx)
        for p in ((a, b), (a, c), (b, c)):
            pair_to_edges.setdefault(p, []).append(idx)

    for i in range(m):
        e1 = edge_list[i]
        s1 = set(e1)
        cand2 = set()
        for v in e1:
            for j in v_to_edges[v]:
                if j > i:
                    cand2.add(j)
        for j in cand2:
            e2 = edge_list[j]
            inter12 = s1.intersection(e2)
            if len(inter12) != 1:
                continue
            shared12 = next(iter(inter12))
            rem1 = [v for v in e1 if v != shared12]
            rem2 = [v for v in e2 if v != shared12]
            for u in rem1:
                for w in rem2:
                    p = (u, w) if u < w else (w, u)
                    for k in pair_to_edges.get(p, ()):
                        if k <= j:
                            continue
                        e3 = edge_list[k]
                        s3 = set(e3)
                        if shared12 in s3:
                            continue
                        if len(s1.intersection(s3)) == 1 and len(s3.intersection(e2)) == 1:
                            return True
    return False


def build_FT(n):
    """Transitive-tournament matching system F_T on [0..n-1] (FFGHS 2026, Sec. 6.1)."""
    m = n // 2
    pairs = [(2 * i, 2 * i + 1) for i in range(m)]
    edges = []
    for i in range(m):
        a, b = pairs[i]
        for j in range(i + 1, m):
            for v in pairs[j]:
                edges.append(tuple(sorted((a, b, v))))
        if n % 2 == 1:
            edges.append(tuple(sorted((a, b, n - 1))))
    return sorted(edges)


def build_FT_plus(n):
    """Augmented F_T^+ on even n >= 4 (FFGHS 2026, Theorem 10)."""
    require(n >= 4 and n % 2 == 0, "F_T^+ requires even n >= 4")
    edges = set(build_FT(n))
    # Lowest two pairs in transitive order are the last two pairs:
    # (n-4, n-3) sends to (n-2, n-1); adding the two reversed triples stays C_3^3-free.
    a, b = n - 4, n - 3
    c, d = n - 2, n - 1
    edges.add(tuple(sorted((c, d, a))))
    edges.add(tuple(sorted((c, d, b))))
    return sorted(edges)


def build_star_with_h1b(n, h, extra_u):
    """Star-like C_3^3-free 3-graph centered at 0 with H_0 = {1..h} and H1B triples."""
    edges = set()
    for u, v in combinations(range(1, h + 1), 2):
        edges.add((0, u, v))
    for u in range(h + 1, min(n, h + 1 + extra_u)):
        for v in range(1, min(h + 1, 4)):
            edges.add((0, v, u))
    return sorted(edges)


def build_two_star_partition(n, h1):
    """Two vertex-disjoint full stars plus cross-edges preserving C_3^3-freeness."""
    edges = set()
    # Center 0 on {1..h1}
    for u, v in combinations(range(1, h1 + 1), 2):
        edges.add((0, u, v))
    # Center h1+1 on {h1+2..n-1}
    c2 = h1 + 1
    if c2 < n:
        for u, v in combinations(range(c2 + 1, n), 2):
            edges.add((c2, u, v))
    return sorted(edges)


def greedy_maximal_c33_free(n, seed, base_edges=None):
    """Greedily extend base_edges (or empty) to a maximal C_3^3-free 3-graph."""
    rng = random.Random(seed)
    all_triples = list(combinations(range(n), 3))
    rng.shuffle(all_triples)
    edges = set(base_edges) if base_edges else set()
    require(not has_loose_triangle(edges), "seed base_edges contained C_3^3")
    # Incremental fast C_3^3 check when adding one edge e
    v_to_edges = {v: [] for v in range(n)}
    for e in edges:
        for v in e:
            v_to_edges[v].append(e)

    def creates_c33(e):
        se = set(e)
        # Need e2, e3 in edges with |e & e2|=1, |e & e3|=1, |e2 & e3|=1, e&e2&e3=empty
        cands = [
            [f for f in v_to_edges[e[idx]] if len(se.intersection(f)) == 1]
            for idx in range(3)
        ]
        for p, q in ((0, 1), (0, 2), (1, 2)):
            for f1 in cands[p]:
                sf1 = set(f1)
                for f2 in cands[q]:
                    if len(sf1.intersection(f2)) == 1:
                        return True
        return False

    for e in all_triples:
        if e in edges:
            continue
        if not creates_c33(e):
            edges.add(e)
            for v in e:
                v_to_edges[v].append(e)
    return sorted(edges)


def analyze_and_verify_hypergraph(n, edges, label):
    """Verify Lemma 1, Obs. 2.1, Theorem 1, Corollary 1a, and Theorem 2."""
    require(not has_loose_triangle(edges), f"{label}: contains C_3^3")

    codeg = {}
    pair_neighbors = {}
    for e in edges:
        a, b, c = e
        for p, third in (((a, b), c), ((a, c), b), ((b, c), a)):
            codeg[p] = codeg.get(p, 0) + 1
            pair_neighbors.setdefault(p, set()).add(third)

    g4_edges = {p for p, cnt in codeg.items() if cnt >= 4}
    g4_adj = {v: set() for v in range(n)}
    for u, v in g4_edges:
        g4_adj[u].add(v)
        g4_adj[v].add(u)

    # Lemma 1: |e & H_v| <= 1 for all v not in e
    for v in range(n):
        hv = g4_adj[v]
        for e in edges:
            if v not in e:
                cnt = sum(1 for x in e if x in hv)
                require(cnt <= 1, f"{label}: Lemma 1 violated at v={v}, e={e}")

    # G_4 is triangle-free
    for a, b, c in combinations(range(n), 3):
        if (a, b) in g4_edges and (a, c) in g4_edges and (b, c) in g4_edges:
            raise RuntimeError(f"{label}: G_4 contains triangle {(a, b, c)}")

    # Partition H = H_light U H^(1) U H^(2)
    h_light = []
    h1 = []
    h2 = []
    s2_by_center = {v: set() for v in range(n)}
    s2_edges = {}  # unordered pair -> center

    for e in edges:
        a, b, c = e
        pairs = ((a, b), (a, c), (b, c))
        heavy = [p for p in pairs if p in g4_edges]
        if len(heavy) == 0:
            h_light.append(e)
        elif len(heavy) == 1:
            h1.append((e, heavy[0]))
        elif len(heavy) == 2:
            h2.append((e, heavy))
            non_heavy = [p for p in pairs if p not in g4_edges][0]
            center = next(iter(set(heavy[0]).intersection(heavy[1])))
            # Observation 2.1: codeg(base) == 1
            require(
                codeg[non_heavy] == 1,
                f"{label}: Obs 2.1 violated at {e}, base={non_heavy}",
            )
            require(
                non_heavy not in s2_edges,
                f"{label}: duplicate S_2 base {non_heavy}",
            )
            s2_edges[non_heavy] = center
            s2_by_center[center].add(non_heavy)
        else:
            raise RuntimeError(f"{label}: edge {e} has 3 heavy pairs")

    # Compute raw arc multiplicities m(u -> w) for H^(1)
    raw_mult = {}
    for e, hp in h1:
        u, v = hp
        w = next(x for x in e if x != u and x != v)
        raw_mult[(u, w)] = raw_mult.get((u, w), 0) + 1
        raw_mult[(v, w)] = raw_mult.get((v, w), 0) + 1

    # Construct D* and verify Theorem 1 (multiplicity dichotomy + zero collisions)
    d_star = {}  # (p, q) -> (arc_type, triple, center_hint)
    arc_type_counts = {"S2": 0, "H1A": 0, "H1B_real": 0, "H1B_ph": 0}

    def add_arc(p, q, atype, triple):
        pair = (p, q) if p < q else (q, p)
        require(pair not in g4_edges, f"{label}: arc {(p, q)} on heavy pair")
        require((p, q) not in d_star, f"{label}: collision on arc {(p, q)}")
        d_star[(p, q)] = (atype, triple)
        arc_type_counts[atype] += 1

    for base, center in s2_edges.items():
        b, c = base
        triple = tuple(sorted((center, b, c)))
        add_arc(b, c, "S2", triple)
        add_arc(c, b, "S2", triple)

    for e, hp in h1:
        u, v = hp
        w = next(x for x in e if x != u and x != v)
        mu = raw_mult[(u, w)]
        mv = raw_mult[(v, w)]
        require(min(mu, mv) == 1, f"{label}: multiplicity dichotomy failed at {e}")
        if mu == 1 and mv == 1:
            add_arc(u, w, "H1A", e)
            add_arc(v, w, "H1A", e)
        elif mu >= 2:
            add_arc(v, w, "H1B_real", e)
            add_arc(w, v, "H1B_ph", e)
        else:
            add_arc(u, w, "H1B_real", e)
            add_arc(w, u, "H1B_ph", e)

    h_heavy_cnt = len(h1) + len(h2)
    require(
        len(d_star) == 2 * h_heavy_cnt,
        f"{label}: |E(D*)|={len(d_star)} != 2*|H_heavy|={2 * h_heavy_cnt}",
    )

    # Classify every directed 3-cycle (x -> y -> z -> x) in D*
    out_adj = {v: set() for v in range(n)}
    for p, q in d_star:
        out_adj[p].add(q)

    c3_patterns = {"S2_S2_S2": 0, "S2_H1Breal_H1Bph": 0}
    for x in range(n):
        for y in out_adj[x]:
            if y < x:
                continue
            for z in out_adj[y]:
                if z < x or z == y:
                    continue
                if x not in out_adj[z]:
                    continue
                t1, e1 = d_star[(x, y)]
                t2, e2 = d_star[(y, z)]
                t3, e3 = d_star[(z, x)]
                a1 = next(v for v in e1 if v != x and v != y)
                a2 = next(v for v in e2 if v != y and v != z)
                a3 = next(v for v in e3 if v != z and v != x)
                require(
                    a1 == a2 == a3 and a1 not in (x, y, z),
                    f"{label}: non-monochromatic C_3 in D*: {(x, y, z)} centers {(a1, a2, a3)}",
                )
                cyc = (t1, t2, t3)
                if cyc == ("S2", "S2", "S2"):
                    c3_patterns["S2_S2_S2"] += 1
                elif cyc in (
                    ("S2", "H1B_real", "H1B_ph"),
                    ("H1B_real", "H1B_ph", "S2"),
                    ("H1B_ph", "S2", "H1B_real"),
                ):
                    c3_patterns["S2_H1Breal_H1Bph"] += 1
                else:
                    raise RuntimeError(
                        f"{label}: unexpected directed C_3 cyclic arc pattern {cyc}"
                    )

    # Corollary 1a: pair weights w(u, v) and Claim (i)-(ii) + global bound
    w_pair = {}
    for u, v in combinations(range(n), 2):
        if (u, v) in s2_edges:
            w_pair[(u, v)] = 1
        else:
            cnt = (1 if (u, v) in d_star else 0) + (1 if (v, u) in d_star else 0)
            w_pair[(u, v)] = cnt

    def get_w(u, v):
        return w_pair[(u, v) if u < v else (v, u)]

    dw = [sum(get_w(u, v) for v in range(n) if v != u) for u in range(n)]
    for u, v in combinations(range(n), 2):
        if w_pair[(u, v)] == 2:
            exc_cnt = sum(
                1
                for z in range(n)
                if z != u and z != v and get_w(u, z) + get_w(v, z) >= 3
            )
            require(
                exc_cnt <= 2,
                f"{label}: Corollary 1a Claim (i) failed on {(u, v)}: exc={exc_cnt}",
            )
            require(
                dw[u] + dw[v] <= 2 * n,
                f"{label}: Corollary 1a Claim (ii) failed on {(u, v)}: {dw[u] + dw[v]} > {2 * n}",
            )

    w_total = sum(w_pair.values())
    require(
        w_total == 2 * len(h1) + len(h2),
        f"{label}: weight sum mismatch {w_total} != {2 * len(h1) + len(h2)}",
    )
    require(
        2 * w_total <= n * n + n,
        f"{label}: Corollary 1a failed: 2*W={2 * w_total} > N^2+N={n * n + n}",
    )

    # Theorem 2 (exact integer checks via squaring, zero floats)
    y_max = max(range(n), key=lambda v: len(s2_by_center[v]))
    d = len(s2_by_center[y_max])
    # x = sqrt(2*d) / N, so x*N = sqrt(2*d) and x^2*N^2 = 2*d
    e_s2 = len(s2_edges)
    # Part 1a: 4*e_s2 <= (1 + x)*N^2  <=>  4*e_s2 - N^2 <= N*sqrt(2*d)
    if 4 * e_s2 > n * n:
        lhs = 4 * e_s2 - n * n
        require(
            lhs * lhs <= 2 * d * n * n,
            f"{label}: Theorem 2(1) |E(S_2)| bound failed",
        )
    # Part 1b: 8*|H_heavy| <= (3 + x)*N^2 + 2*N  <=>  8*|H_heavy| - 3*N^2 - 2*N <= N*sqrt(2*d)
    if 8 * h_heavy_cnt > 3 * n * n + 2 * n:
        lhs = 8 * h_heavy_cnt - 3 * n * n - 2 * n
        require(
            lhs * lhs <= 2 * d * n * n,
            f"{label}: Theorem 2(1) |H_heavy| bound failed",
        )

    # Part 2: whenever x >= 1/4  <=>  32*d >= N^2
    if 32 * d >= n * n:
        h_heavy_no_y = sum(1 for e, _ in h1 if y_max not in e) + sum(
            1 for e, _ in h2 if y_max not in e
        )
        # 2*|H_heavy \ H_y| <= (1 - x)*N^2 + N  <=>  N*sqrt(2*d) <= N^2 + N - 2*|H_heavy \ H_y|
        rhs1 = n * n + n - 2 * h_heavy_no_y
        require(
            rhs1 >= 0 and 2 * d * n * n <= rhs1 * rhs1,
            f"{label}: Theorem 2(2) star-deletion bound failed",
        )
        # 2*|H_heavy| <= (1 - x + x^2)*N^2 + 7*N  <=>  N*sqrt(2*d) <= N^2 + 2*d + 7*N - 2*|H_heavy|
        rhs2 = n * n + 2 * d + 7 * n - 2 * h_heavy_cnt
        require(
            rhs2 >= 0 and 2 * d * n * n <= rhs2 * rhs2,
            f"{label}: Theorem 2(2) total heavy bound failed",
        )

    return arc_type_counts, c3_patterns


def check_1_adversarial_hypergraphs():
    """Run Theorem 1, Corollary 1a, and Theorem 2 checks on diverse C_3^3-free 3-graphs."""
    totals_arcs = {"S2": 0, "H1A": 0, "H1B_real": 0, "H1B_ph": 0}
    totals_c3 = {"S2_S2_S2": 0, "S2_H1Breal_H1Bph": 0}
    instances = []

    # Structured families
    for n in (6, 7, 8, 9, 10, 12, 14):
        instances.append((f"FT_N{n}", n, build_FT(n)))
    for n in (6, 8, 10, 12):
        instances.append((f"FTplus_N{n}", n, build_FT_plus(n)))
    for n, h, eu in ((8, 5, 2), (10, 6, 3), (12, 7, 4), (14, 8, 5)):
        instances.append((f"StarH1B_N{n}_h{h}", n, build_star_with_h1b(n, h, eu)))
    for n, h1 in ((10, 4), (12, 5), (14, 6)):
        instances.append((f"TwoStar_N{n}_h{h1}", n, build_two_star_partition(n, h1)))

    # Greedy maximal extensions (from empty and from H1B/FT seeds)
    seed_id = 20261204
    for n, count in ((8, 12), (9, 10), (10, 10), (11, 8), (12, 6)):
        for k in range(count):
            seed_id += 1
            instances.append(
                (f"Greedy_N{n}_{k}", n, greedy_maximal_c33_free(n, seed_id))
            )
    for n, h, eu in ((9, 5, 2), (10, 5, 3), (11, 6, 3), (12, 6, 4)):
        seed_id += 1
        base = build_star_with_h1b(n, h, eu)
        instances.append(
            (f"GreedyFromH1B_N{n}", n, greedy_maximal_c33_free(n, seed_id, base))
        )

    for label, n, edges in instances:
        ac, c3p = analyze_and_verify_hypergraph(n, edges, label)
        for k in totals_arcs:
            totals_arcs[k] += ac[k]
        for k in totals_c3:
            totals_c3[k] += c3p[k]

    for k, v in totals_arcs.items():
        require(v > 0, f"arc type {k} was never exercised in test suite")
    for k, v in totals_c3.items():
        require(v > 0, f"directed C_3 pattern {k} was never exercised in test suite")

    print(
        f"[PASS] Check 1: {len(instances)} adversarial C_3^3-free 3-graphs "
        f"(N=6..14) verified Lemma 1, Obs. 2.1, Theorem 1, Corollary 1a, Theorem 2."
    )
    print(f"       Exercised arc counts: {totals_arcs}")
    print(f"       Exercised directed C_3 patterns: {totals_c3}")


def check_2_sharpness_witness_FT():
    """Verify F_T (FFGHS 2026, Corollary 9) for N = 6..18."""
    for n in range(6, 19):
        edges = build_FT(n)
        require(not has_loose_triangle(edges), f"F_T on N={n} contains C_3^3")
        expected_e = ((n - 1) * (n - 1)) // 4
        require(
            len(edges) == expected_e,
            f"F_T on N={n}: |E|={len(edges)} != {expected_e}",
        )
        deg = [0] * n
        for a, b, c in edges:
            deg[a] += 1
            deg[b] += 1
            deg[c] += 1
        max_d = max(deg)
        require(max_d == n - 2, f"F_T on N={n}: Delta_1={max_d} != {n - 2}")
    print(
        "[PASS] Check 2: Sharpness witness F_T (FFGHS 2026, Corollary 9) verified "
        "for N=6..18 (C_3^3-free, |E|=floor((N-1)^2/4), Delta_1=N-2)."
    )


# ---------------------------------------------------------------------------
# Exact polynomial arithmetic over Q (list of Fraction coefficients)
# ---------------------------------------------------------------------------

def poly_add(p, q):
    m = max(len(p), len(q))
    res = [Fraction(0)] * m
    for i in range(len(p)):
        res[i] += p[i]
    for i in range(len(q)):
        res[i] += q[i]
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_sub(p, q):
    return poly_add(p, [-c for c in q])


def poly_mul(p, q):
    res = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_deriv(p):
    if len(p) <= 1:
        return [Fraction(0)]
    return [p[i] * i for i in range(1, len(p))]


def poly_eval(p, x):
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def bivar_mul(A, B):
    """Multiply bivariate polynomials in (s, t) represented as dict (i, j) -> Fraction."""
    res = {}
    for (i1, j1), v1 in A.items():
        for (i2, j2), v2 in B.items():
            key = (i1 + i2, j1 + j2)
            res[key] = res.get(key, Fraction(0)) + v1 * v2
    return {k: v for k, v in res.items() if v != 0}


def bivar_sub(A, B):
    res = dict(A)
    for k, v in B.items():
        nv = res.get(k, Fraction(0)) - v
        if nv == 0:
            res.pop(k, None)
        else:
            res[k] = nv
    return res


def check_3_theorem2_polynomial_proof():
    """Exact symbolic verification of the Theorem 2 algebraic Claim."""
    # f(s, t) = (1 - s*t^2)^2 - 4*s*t^2*(1 - t)*(2 - s*(1 + t))
    one_minus_st2 = {(0, 0): Fraction(1), (1, 2): Fraction(-1)}
    rhs_sq = bivar_mul(one_minus_st2, one_minus_st2)

    four_st2 = {(1, 2): Fraction(4)}
    one_minus_t = {(0, 0): Fraction(1), (0, 1): Fraction(-1)}
    two_minus_s1t = {(0, 0): Fraction(2), (1, 0): Fraction(-1), (1, 1): Fraction(-1)}
    lhs_sq = bivar_mul(bivar_mul(four_st2, one_minus_t), two_minus_s1t)

    f_poly = bivar_sub(rhs_sq, lhs_sq)
    expected_f = {
        (0, 0): Fraction(1),
        (1, 2): Fraction(-10),
        (1, 3): Fraction(8),
        (2, 2): Fraction(4),
        (2, 4): Fraction(-3),
    }
    require(f_poly == expected_f, f"f(s,t) mismatch: {f_poly}")

    # Partial derivative df/ds evaluated at s = 3/4 is t^2 * (-(10-8t) + (3/2)*(4-3t^2))
    # Verify exact polynomial equality: -(10 - 8t) + (3/2)(4 - 3t^2) == -(9/2)(t - 8/9)^2 - 4/9
    lhs_d = poly_add(
        [Fraction(-10), Fraction(8)],
        [Fraction(3, 2) * Fraction(4), Fraction(0), Fraction(3, 2) * Fraction(-3)],
    )
    t_minus_8_9 = [Fraction(-8, 9), Fraction(1)]
    sq_term = poly_mul(t_minus_8_9, t_minus_8_9)
    rhs_d = poly_add([Fraction(-9, 2) * c for c in sq_term], [Fraction(-4, 9)])
    require(lhs_d == rhs_d, f"df/ds(3/4, t) identity failed: {lhs_d} vs {rhs_d}")

    # Q(t) = 16 * f(3/4, t)
    s34 = Fraction(3, 4)
    q_coeffs = [Fraction(0)] * 5
    for (i, j), v in f_poly.items():
        q_coeffs[j] += Fraction(16) * v * (s34 ** i)
    expected_q = [Fraction(16), Fraction(0), Fraction(-84), Fraction(96), Fraction(-27)]
    require(q_coeffs == expected_q, f"Q(t) mismatch: {q_coeffs}")
    require(poly_eval(q_coeffs, Fraction(0)) == 16, "Q(0) != 16")
    require(poly_eval(q_coeffs, Fraction(1)) == 1, "Q(1) != 1")

    # Q'(t) == -12*t*(9*t^2 - 24*t + 14)
    q_prime = poly_deriv(q_coeffs)
    quad = [Fraction(14), Fraction(-24), Fraction(9)]
    require(
        q_prime == poly_mul([Fraction(0), Fraction(-12)], quad),
        f"Q'(t) factorization mismatch: {q_prime}",
    )

    # Verify roots (4 +- sqrt(2)) / 3: discriminant 24^2 - 4*9*14 = 72 = 36*2,
    # 0 < (4 - sqrt(2))/3 < 1 < (4 + sqrt(2))/3  <=>  1 < 2 < 16
    disc = 24 * 24 - 4 * 9 * 14
    require(disc == 72 and 1 < 2 < 16, "root location check failed")

    # Exact Euclidean division: 9*Q(t) == (-27*t^2 + 24*t + 22)*(9*t^2 - 24*t + 14) + (192*t - 164)
    nine_q = [Fraction(9) * c for c in q_coeffs]
    quot = [Fraction(22), Fraction(24), Fraction(-27)]
    rem = [Fraction(-164), Fraction(192)]
    reconstructed = poly_add(poly_mul(quot, quad), rem)
    require(nine_q == reconstructed, "Euclidean division of 9*Q(t) failed")

    # At t_0 = (4 - sqrt(2))/3: 192*t_0 - 164 = 64*(4 - sqrt(2)) - 164 = 92 - 64*sqrt(2)
    require(192 == 3 * 64 and 64 * 4 - 164 == 92, "remainder evaluation mismatch")
    require(92 * 92 == 8464 and 2 * 64 * 64 == 8192 and 8464 > 8192, "92^2 > 2*64^2 failed")

    print(
        "[PASS] Check 3: Theorem 2 exact polynomial & Euclidean-division proof "
        "(9*Q(t_0) = 92 - 64*sqrt(2) > 0 since 92^2 = 8464 > 8192 = 2*64^2)."
    )


def coeffs_6M1(c, x0):
    """Exact polynomial coefficients [a0, a1, a2, a3] of 6*M_1(g)."""
    # 6*M_1(g) = c^3 + x0*(c - g)^3 - 3*g*c^2 - 3*(1 - g)*[(1 + x0^3)*c^2 + (-2*x0 + x0^2)*c*g + x0*g^2]
    b0 = (Fraction(1) + x0 ** 3) * (c ** 2)
    b1 = (Fraction(-2) * x0 + x0 ** 2) * c
    b2 = x0
    return [
        c ** 3 + x0 * (c ** 3) - Fraction(3) * b0,
        Fraction(-3) * x0 * (c ** 2) - Fraction(3) * (c ** 2) + Fraction(3) * (b0 - b1),
        Fraction(3) * x0 * c + Fraction(3) * (b1 - b2),
        -x0 + Fraction(3) * b2,
    ]


def coeffs_6M2(c, x0):
    """Exact polynomial coefficients [a0, a1, a2, a3] of 6*M_2(g)."""
    # 6*M_2(g) = c^3 + x0*(c - g)^3 - 3*g*c^2 - 3*(1 - g)*[(1 + x0^2)*c^2 - 2*x0*c*g + x0*g^2]
    b0 = (Fraction(1) + x0 ** 2) * (c ** 2)
    b1 = Fraction(-2) * x0 * c
    b2 = x0
    return [
        c ** 3 + x0 * (c ** 3) - Fraction(3) * b0,
        Fraction(-3) * x0 * (c ** 2) - Fraction(3) * (c ** 2) + Fraction(3) * (b0 - b1),
        Fraction(3) * x0 * c + Fraction(3) * (b1 - b2),
        -x0 + Fraction(3) * b2,
    ]


def eval_6M_direct(c, x0, g):
    """Direct definition of 6*M(c, x0; g) from Theorem 3."""
    g_split = (Fraction(1) - x0) * c
    if g <= g_split:
        F_val = (c - g) ** 2 - x0 * c * (c - g) + (x0 ** 2) * (c ** 2)
    else:
        F_val = (c - g) ** 2
    return (
        c ** 3
        + x0 * ((c - g) ** 3)
        - Fraction(3) * g * (c ** 2)
        - Fraction(3) * (Fraction(1) - g) * ((Fraction(1) - x0 + x0 ** 2) * (c ** 2) + x0 * F_val)
    )


def h_func(x0):
    c = Fraction(3) * (Fraction(1) - x0 + x0 ** 2)
    return c ** 3 + x0 * ((c - Fraction(1)) ** 3) - Fraction(3) * (c ** 2)


def poly_interval_bounds(p, x_lo, x_hi):
    """Rigorous exact rational [lo, hi] bounds for P(x) on [x_lo, x_hi] subset [0, inf)."""
    require(Fraction(0) <= x_lo <= x_hi, "interval must lie in [0, inf)")
    p_min = Fraction(0)
    p_max = Fraction(0)
    for k, coeff in enumerate(p):
        lo_pow = x_lo ** k
        hi_pow = x_hi ** k
        if coeff >= 0:
            p_min += coeff * lo_pow
            p_max += coeff * hi_pow
        else:
            p_min += coeff * hi_pow
            p_max += coeff * lo_pow
    return p_min, p_max


def check_4_theorem3_certificates():
    """Exact Fraction verification of Theorem 3 root bracketing and concavity."""
    # 1. Exact endpoint signs and tight root bracket for (x_0*, c*)
    h_34 = h_func(Fraction(3, 4))
    h_1 = h_func(Fraction(1))
    require(h_34 == Fraction(-18255, 16384) and h_34 < 0, f"h(3/4) mismatch: {h_34}")
    require(h_1 == Fraction(8) and h_1 > 0, f"h(1) mismatch: {h_1}")

    x_lo = Fraction(81118711, 100000000)
    x_hi = Fraction(81118712, 100000000)
    require(Fraction(8111871, 10000000) < x_lo < x_hi < Fraction(8111872, 10000000), "x bracket nesting failed")
    require(h_func(x_lo) < 0, "h(x_lo) not negative")
    require(h_func(x_hi) > 0, "h(x_hi) not positive")

    c_lo = Fraction(3) * (Fraction(1) - x_lo + x_lo ** 2)
    c_hi = Fraction(3) * (Fraction(1) - x_hi + x_hi ** 2)
    require(c_lo > Fraction(25405122, 10000000), "c_lo bound failed")
    require(c_hi < Fraction(25405123, 10000000), "c_hi bound failed")

    # 2. Verify exact rational certificates
    certs = [
        ("2.541 (decimal)", Fraction(811, 1000), Fraction(2541, 1000)),
        ("2.540513 (tight decimal)", Fraction(811187, 1000000), Fraction(2540513, 1000000)),
        ("163/64 = 2.546875 (dyadic)", Fraction(13, 16), Fraction(163, 64)),
    ]

    for label, x0, c in certs:
        g_split = (Fraction(1) - x0) * c
        require(Fraction(0) < g_split < Fraction(1), f"{label}: g_split out of (0,1)")
        p1 = coeffs_6M1(c, x0)
        p2 = coeffs_6M2(c, x0)

        # Verify polynomial expansion matches direct definition at 4 points per branch
        # (degree <= 3 => 4 distinct points determine the polynomial uniquely)
        for num in range(4):
            g1 = g_split * Fraction(num, 3)
            require(
                poly_eval(p1, g1) == eval_6M_direct(c, x0, g1),
                f"{label}: 6M1 polynomial mismatch at {g1}",
            )
            g2 = g_split + (Fraction(1) - g_split) * Fraction(num, 3)
            require(
                poly_eval(p2, g2) == eval_6M_direct(c, x0, g2),
                f"{label}: 6M2 polynomial mismatch at {g2}",
            )

        # Verify exact closed-form second derivatives
        d2_p1 = poly_deriv(poly_deriv(p1))
        d2_p2 = poly_deriv(poly_deriv(p2))
        expected_d2_p1 = [
            Fraction(-6) * x0 * (Fraction(1) + (Fraction(1) - x0) * c),
            Fraction(12) * x0,
        ]
        expected_d2_p2 = [
            Fraction(-6) * x0 * (c + Fraction(1)),
            Fraction(12) * x0,
        ]
        require(d2_p1 == expected_d2_p1, f"{label}: 6M1'' formula mismatch")
        require(d2_p2 == expected_d2_p2, f"{label}: 6M2'' formula mismatch")

        # Strict concavity on [0, g_split] and [g_split, 1]
        require(poly_eval(d2_p1, Fraction(0)) < 0, f"{label}: 6M1''(0) >= 0")
        require(poly_eval(d2_p1, g_split) < 0, f"{label}: 6M1''(g_split) >= 0")
        require(poly_eval(d2_p2, g_split) < 0, f"{label}: 6M2''(g_split) >= 0")
        require(poly_eval(d2_p2, Fraction(1)) < 0, f"{label}: 6M2''(1) >= 0")

        # Continuity and strict positivity at all three extremal points
        v0 = poly_eval(p1, Fraction(0))
        vs1 = poly_eval(p1, g_split)
        vs2 = poly_eval(p2, g_split)
        v1 = poly_eval(p2, Fraction(1))
        require(vs1 == vs2, f"{label}: discontinuity at g_split")
        require(v0 > 0, f"{label}: 6M1(0) <= 0")
        require(vs1 > 0, f"{label}: 6M1(g_split) <= 0")
        require(v1 > 0, f"{label}: 6M2(1) <= 0")

        # Exact closed-form endpoint identities for 6M1(0) and 6M2(1)
        require(
            v0 == (Fraction(1) + x0) * (c ** 2) * (c - Fraction(3) * (Fraction(1) - x0 + x0 ** 2)),
            f"{label}: 6M1(0) closed form mismatch",
        )
        require(
            v1 == c ** 3 + x0 * ((c - Fraction(1)) ** 3) - Fraction(3) * (c ** 2),
            f"{label}: 6M2(1) closed form mismatch",
        )
        if label == "2.541 (decimal)":
            require(
                v0 == Fraction(9787082256567, 10 ** 15),
                f"exact 6M1(0) for 2.541 mismatch: {v0}",
            )
            require(
                v1 == Fraction(4143375431, 10 ** 12),
                f"exact 6M2(1) for 2.541 mismatch: {v1}",
            )

        margin = min(v0, vs1, v1)
        print(
            f"       Cert {label}: 6M1(0)={frac_decimal_str(v0)}, "
            f"6M(g_split)={frac_decimal_str(vs1)}, 6M2(1)={frac_decimal_str(v1)}, "
            f"min_margin={frac_decimal_str(margin)} > 0"
        )

    # 3. Rigorous interval-arithmetic proof of B(c; x_0) > 0 for ALL x_0 in [x_lo, x_hi]
    #    and ALL c in [c_lo, 3]:
    #    B(c; x_0) = c * slope_poly(x_0) - neg_int_poly(x_0), where
    #    slope_poly(x_0) = (1 + x_0^4) - 3*(1 - x_0) + 3*(1 - x_0)*(1 - x_0 + x_0^2 + x_0^3)
    #    neg_int_poly(x_0) = 3*(1 - x_0 + x_0^2 + x_0^3).
    one_minus_x = [Fraction(1), Fraction(-1)]
    q_cubic = [Fraction(1), Fraction(-1), Fraction(1), Fraction(1)]
    slope_poly = poly_add(
        poly_sub(
            [Fraction(1), Fraction(0), Fraction(0), Fraction(0), Fraction(1)],
            [Fraction(3) * c for c in one_minus_x],
        ),
        poly_mul([Fraction(3) * c for c in one_minus_x], q_cubic),
    )
    neg_int_poly = [Fraction(3) * c for c in q_cubic]

    # Verify polynomial identities directly at 5 points (degree <= 4 => unique)
    for num in range(5):
        xv = x_lo + (x_hi - x_lo) * Fraction(num, 4)
        b_poly_val = c_lo * poly_eval(slope_poly, xv) - poly_eval(neg_int_poly, xv)
        require(
            (c_lo ** 2) * b_poly_val == eval_6M_direct(c_lo, xv, (Fraction(1) - xv) * c_lo),
            f"B(c; x0) identity mismatch at x0={xv}",
        )

    slope_min, _ = poly_interval_bounds(slope_poly, x_lo, x_hi)
    _, neg_int_max = poly_interval_bounds(neg_int_poly, x_lo, x_hi)
    b_min = c_lo * slope_min - neg_int_max
    val_split_min = (c_lo ** 2) * b_min

    require(slope_min > Fraction(164, 100), f"uniform B slope_min <= 1.64: {slope_min}")
    require(b_min > Fraction(46, 1000), f"uniform B_min(c_lo) <= 0.046: {b_min}")
    require(val_split_min > Fraction(299, 1000), f"uniform 6M1(g_split) <= 0.299: {val_split_min}")

    print(
        f"[PASS] Check 4: Theorem 3 root bracket x_0* in ({frac_decimal_str(x_lo, 8)}, "
        f"{frac_decimal_ceil_str(x_hi, 8)}), c* in ({frac_decimal_str(c_lo, 8)}, "
        f"{frac_decimal_ceil_str(c_hi, 8)}), uniform split margin >= "
        f"{frac_decimal_str(val_split_min, 8)}, and all concavity certificates verified."
    )


def main():
    check_1_adversarial_hypergraphs()
    check_2_sharpness_witness_FT()
    check_3_theorem2_polynomial_proof()
    check_4_theorem3_certificates()
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
