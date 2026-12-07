"""Exact zero-float verifier for R_l(C_{<=l+1}) = 2l + 3 (all even l >= 14).

Checks:
  1. Upper bound (Lemma 2.1 and Theorem 2.2): exhaustive enumeration of all
     non-isomorphic connected multigraphs H with delta(H) >= 3 and
     e(H) - v(H) in {1, 2, 3} (3, 15, and 111 graphs respectively), with exact
     rational (Fraction) primal and dual LP certificates establishing exact
     minima e(G)/g = 3/2, 2, 9/4 and confirming that K_{3,3} is the unique
     e - v = 3 multigraph below 5/2.
  2. Threshold witness at l = 6 (Remark 2.3): balanced subdivision of K_{3,3}
     on 15 vertices and 18 edges with exact girth 8 = l + 2.
  3. Lower bound (Proposition 3.2, Lemma 4.1, Section 5): explicit two-ring
     Z_l-cyclic decomposition of K_{2l+2} into l spanning subgraphs of exact
     girth l + 2 for every even l = 2k >= 14:
       - Full K_{2l+2} edge partition + exact BFS girth l + 2 across ALL l
         color classes for every k in 7..18 (l = 14..36).
       - Full K_{2l+2} edge partition + exact BFS girth l + 2 across all three
         isomorphism classes (colors 0, 1, k) for every k in 7..60 (l = 14..120),
         covering every finite base case (including k = 36) and multiple cycles
         of every repeating 4-step block.
       - Algebraic orbit coverage + exact chord-distance verification for every
         k in 7..200 (l = 14..400).
"""

from collections import deque
from fractions import Fraction
from itertools import permutations


def check(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def fdiv(x, y):
    check(y != 0, "division by zero in exact Fraction arithmetic")
    return Fraction(x.numerator * y.denominator, x.denominator * y.numerator)


# ---------------------------------------------------------------------------
# Part 1: Exact primal/dual LP verification for Lemma 2.1 (Upper Bound)
# ---------------------------------------------------------------------------

def simple_cycles(v, edges):
    m = len(edges)
    cycles = set()
    adj = [[] for _ in range(v)]
    for i, (a, b) in enumerate(edges):
        if a == b:
            cycles.add((i,))
        else:
            adj[a].append((b, i))
            adj[b].append((a, i))
    for i in range(m):
        for j in range(i + 1, m):
            if edges[i] == edges[j] and edges[i][0] != edges[i][1]:
                cycles.add((i, j))
    for s in range(v):
        def dfs(u, vis_v, path_e):
            for w, ei in adj[u]:
                if w == s and len(path_e) >= 2:
                    cycles.add(tuple(sorted(path_e + [ei])))
                elif w > s and w not in vis_v:
                    dfs(w, vis_v | {w}, path_e + [ei])

        for w, ei in adj[s]:
            if w > s:
                dfs(w, {s, w}, [ei])
    return sorted(cycles)


def is_connected(v, edges):
    if v <= 1:
        return True
    adj = [[] for _ in range(v)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    vis = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for w in adj[u]:
            if w not in vis:
                vis.add(w)
                stack.append(w)
    return len(vis) == v


def canonical_multigraph(v, edges):
    deg = [0] * v
    for a, b in edges:
        deg[a] += 1
        deg[b] += 1
    by_deg = {}
    for i, d in enumerate(deg):
        by_deg.setdefault(d, []).append(i)
    groups = [by_deg[d] for d in sorted(by_deg)]

    def gen_perms(gi, cur):
        if gi == len(groups):
            yield cur
            return
        g = groups[gi]
        for p in permutations(g):
            yield from gen_perms(gi + 1, cur + list(p))

    best = None
    for order in gen_perms(0, []):
        inv = [0] * v
        for new_i, old_i in enumerate(order):
            inv[old_i] = new_i
        mapped = tuple(sorted((min(inv[a], inv[b]), max(inv[a], inv[b])) for a, b in edges))
        if best is None or mapped < best:
            best = mapped
    return best


def exact_dual_cycle_packing(m, cycs):
    """Exact Fraction simplex maximizing sum y_C s.t. sum_{C ni e} y_C <= 1, y >= 0."""
    n_vars = len(cycs)
    cols = n_vars + m + 1
    tab = [[Fraction(0)] * cols for _ in range(m + 1)]
    for j, cyc in enumerate(cycs):
        for e in cyc:
            tab[e][j] = Fraction(1)
        tab[m][j] = Fraction(-1)
    for e in range(m):
        tab[e][n_vars + e] = Fraction(1)
        tab[e][n_vars + m] = Fraction(1)
    basis = [n_vars + e for e in range(m)]

    while True:
        enter = -1
        for j in range(n_vars + m):
            if tab[m][j] < 0:
                enter = j
                break
        if enter == -1:
            break
        leave = -1
        best_ratio = None
        for i in range(m):
            if tab[i][enter] > 0:
                ratio = fdiv(tab[i][n_vars + m], tab[i][enter])
                if best_ratio is None or ratio < best_ratio or (ratio == best_ratio and basis[i] < basis[leave]):
                    best_ratio = ratio
                    leave = i
        check(leave != -1, "unbounded LP in dual cycle packing")
        piv = tab[leave][enter]
        tab[leave] = [fdiv(x, piv) for x in tab[leave]]
        for i in range(m + 1):
            if i != leave and tab[i][enter] != 0:
                f = tab[i][enter]
                tab[i] = [tab[i][c] - f * tab[leave][c] for c in range(cols)]
        basis[leave] = enter

    val = tab[m][n_vars + m]
    y = [Fraction(0)] * n_vars
    for i, b in enumerate(basis):
        if b < n_vars:
            y[b] = tab[i][n_vars + m]
    # Dual feasibility check (proves lower bound val):
    for w in y:
        check(w >= 0, "negative dual weight")
    for e in range(m):
        load = sum((y[j] for j, cyc in enumerate(cycs) if e in cyc), Fraction(0))
        check(load <= Fraction(1), "dual packing load exceeded 1")
    check(sum(y, Fraction(0)) == val, "dual objective mismatch")

    # Primal feasibility check (proves upper bound val, hence exact optimality):
    # Optimal primal edge lengths x_e are the reduced costs on the m slack columns.
    x = [tab[m][n_vars + e] for e in range(m)]
    for xe in x:
        check(xe >= 0, "negative primal edge length")
    for cyc in cycs:
        cyc_len = sum((x[e] for e in cyc), Fraction(0))
        check(cyc_len >= Fraction(1), "primal cycle constraint violated")
    check(sum(x, Fraction(0)) == val, "strong duality primal-dual gap")
    return val


def verify_upper_bound_multigraphs():
    expected_counts = {1: 3, 2: 15, 3: 111}
    expected_mins = {1: Fraction(3, 2), 2: Fraction(2, 1), 3: Fraction(9, 4)}
    k33_canonical = ((0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (2, 4), (2, 5), (3, 4), (3, 5))

    for exc in (1, 2, 3):
        seen = set()
        for v in range(1, 2 * exc + 1):
            e_target = v + exc
            pairs = [(a, b) for a in range(v) for b in range(a, v)]

            def gen(idx, cur_edges, deg):
                rem_e = e_target - len(cur_edges)
                if rem_e == 0:
                    if all(d >= 3 for d in deg) and is_connected(v, cur_edges):
                        seen.add((v, canonical_multigraph(v, cur_edges)))
                    return
                if idx == len(pairs):
                    return
                deficit = sum(max(0, 3 - d) for d in deg)
                if deficit > 2 * rem_e:
                    return
                a, b = pairs[idx]
                for cnt in range(rem_e + 1):
                    if cnt > 0:
                        deg[a] += 1
                        deg[b] += 1
                        cur_edges.append((a, b))
                    gen(idx + 1, cur_edges, deg)
                for _ in range(rem_e):
                    a_, b_ = cur_edges.pop()
                    deg[a_] -= 1
                    deg[b_] -= 1

            gen(0, [], [0] * v)

        check(len(seen) == expected_counts[exc], f"multigraph count mismatch at exc={exc}: {len(seen)}")
        min_val = None
        below_five_halves = []
        for v, edges in sorted(seen):
            cycs = simple_cycles(v, edges)
            val = exact_dual_cycle_packing(len(edges), cycs)
            if min_val is None or val < min_val:
                min_val = val
            if exc == 3 and val < Fraction(5, 2):
                below_five_halves.append((v, edges, val))

        check(min_val == expected_mins[exc], f"min packing mismatch at exc={exc}: {min_val}")
        if exc == 3:
            check(len(below_five_halves) == 1, f"expected unique <5/2 graph, got {len(below_five_halves)}")
            v0, e0, val0 = below_five_halves[0]
            check(v0 == 6 and e0 == k33_canonical and val0 == Fraction(9, 4), "unique <5/2 graph is not K_{3,3}")
        print(f"[PASS] Upper-bound multigraphs e-v={exc}: {len(seen)} non-isomorphic graphs, exact min e(G)/g = {min_val}")


def graph_girth(adj):
    best = None
    for start in adj:
        dist = {start: 0}
        parent = {start: None}
        q = deque([start])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if w not in dist:
                    dist[w] = dist[u] + 1
                    parent[w] = u
                    q.append(w)
                elif parent[u] != w:
                    cand = dist[u] + dist[w] + 1
                    if best is None or cand < best:
                        best = cand
    return best


def verify_ell6_threshold():
    # Balanced subdivision of K_{3,3}: 6 branch vertices + 9 subdivision vertices = 15 vertices, 18 edges, girth 8.
    adj = {i: [] for i in range(15)}
    sub = 6
    edge_count = 0
    for a in range(3):
        for b in range(3, 6):
            adj[a].append(sub)
            adj[sub].append(a)
            adj[b].append(sub)
            adj[sub].append(b)
            sub += 1
            edge_count += 2
    check(len(adj) == 15 and edge_count == 18, "K_{3,3} subdivision size mismatch")
    g = graph_girth(adj)
    check(g == 8, f"K_{{3,3}} subdivision girth {g} != 8")
    print("[PASS] Threshold witness l=6: balanced subdivision of K_{3,3} has v=15, e=18, exact girth=8")


# ---------------------------------------------------------------------------
# Part 2: Closed-form lower-bound construction for ALL even l = 2k >= 14
# ---------------------------------------------------------------------------

def standard_walecki(k):
    w = [0]
    lo, hi = 1, k - 1
    for i in range(1, k):
        if i % 2 == 1:
            w.append(hi)
            hi -= 1
        else:
            w.append(lo)
            lo += 1
    return w


def flipped_walecki(k):
    return [k - 1 - v for v in standard_walecki(k)]


def build_A1_4step_odd(k):
    base = {
        3: [0, 2, 1],
        7: [2, 5, 3, 4, 0, 6, 1],
        9: [3, 5, 4, 7, 2, 6, 0, 8, 1],
    }
    if k in base:
        return list(base[k])
    prev = build_A1_4step_odd(k - 4)
    return [v + 2 for v in prev] + [k - 1, 0, k - 2, 1]


def build_A1_4step_even(k):
    base = {
        2: [0, 1],
        4: [3, 0, 2, 1],
        6: [4, 0, 5, 2, 3, 1],
    }
    if k in base:
        return list(base[k])
    prev = build_A1_4step_even(k - 4)
    return [v + 2 for v in prev] + [k - 1, 0, k - 2, 1]


def build_A1_end1(k, q):
    if k % 2 == 1:
        if q % 2 == 1:
            return build_A1_4step_odd(k)
        prev = build_A1_4step_odd(k - 6)
        return [v + 3 for v in prev] + [k - 2, 0, k - 1, 2, k - 3, 1]
    if q % 2 == 1:
        return build_A1_4step_even(k)
    prev = build_A1_4step_even(k - 6)
    return [v + 3 for v in prev] + [k - 2, 0, k - 1, 2, k - 3, 1]


def construct_starter(k):
    """Return (A0, A1, t1, t2, diag0_val, diag1_val, diag1_j) for any k >= 7."""
    check(k >= 7, f"k must be >= 7, got {k}")
    r = k % 4
    q = k // 4

    if r == 3:
        # Class 3: k = 4q + 3 (q >= 1), m = 2q + 1. Zero finite exceptions.
        m = 2 * q + 1
        a0 = standard_walecki(k)
        a1 = list(reversed(standard_walecki(k)))
        cols1 = list(range(m, q + 1, -1)) + list(range(q, -1, -1)) + [m + 1]
        rows1 = list(range(m + 1, 2 * m + 1))
        t1 = []
        for i in range(m):
            t1.append(("c", cols1[i]))
            t1.append(("r", rows1[i]))
        t1.append(("c", cols1[m]))
        t2 = [("r", m)]
        for i in range(q):
            t2.append(("c", m + 2 + i))
            t2.append(("r", m - 1 - i))
        t2.append(("c", q + 1))
        t2.append(("r", q))
        for i in range(q):
            t2.append(("c", m + q + 2 + i))
            t2.append(("r", q - 1 - i))
        return a0, a1, t1, t2, m, q, q

    if r == 1:
        # Class 1: k = 4q + 1 (q >= 2), m = 2q. One finite base case q = 3 (k = 13).
        m = 2 * q
        a0 = standard_walecki(k)
        a1 = build_A1_end1(k, q)
        cols1 = list(range(m, q + 1, -1)) + list(range(q, -1, -1)) + [m + 2]
        rows1 = list(range(m + 1, 2 * m + 1))
        t1 = []
        for i in range(m):
            t1.append(("c", cols1[i]))
            t1.append(("r", rows1[i]))
        t1.append(("c", cols1[m]))
        if q == 3:
            t2 = [
                ("r", 6), ("c", 10), ("r", 5), ("c", 7), ("r", 4), ("c", 4), ("r", 3),
                ("c", 9), ("r", 2), ("c", 11), ("r", 1), ("c", 12), ("r", 0),
            ]
        else:
            t2 = [("r", m), ("c", m + 1), ("r", m - 2), ("c", m + 3), ("r", m - 1)]
            r_cur, c_cur, rem = m - 1, m + 4, q - 2
            if rem % 2 == 1:
                t2 += [
                    ("c", c_cur + 1), ("r", r_cur - 2),
                    ("c", c_cur), ("r", r_cur - 4),
                    ("c", c_cur + 2), ("r", r_cur - 3),
                ]
                r_cur -= 3
                c_cur += 3
                rem -= 3
            while rem > 0:
                t2 += [
                    ("c", c_cur + 1), ("r", r_cur - 3),
                    ("c", c_cur), ("r", r_cur - 2),
                ]
                r_cur -= 2
                c_cur += 2
                rem -= 2
            t2 += [("c", q + 1), ("r", q - 1)]
            for i in range(q - 1):
                t2 += [("c", m + q + 2 + i), ("r", q - 2 - i)]
        return a0, a1, t1, t2, m, q, q - 1

    if r == 2:
        # Class 2: k = 4q + 2 (q >= 2), m = 2q + 1. Finite bases q in {2, 4} (k in {10, 18}).
        m = 2 * q + 1
        a0 = standard_walecki(k)
        a1 = list(reversed(standard_walecki(k)))
        if q == 2:
            cols1 = [5, 3, 2, 1, 0]
            rows1 = [6, 7, 8, 9, 2]
            t1 = []
            for i in range(5):
                t1.append(("c", cols1[i]))
                t1.append(("r", rows1[i]))
            t2 = [
                ("r", 5), ("c", 6), ("r", 4), ("c", 4), ("r", 1),
                ("c", 8), ("r", 0), ("c", 9), ("r", 3), ("c", 7),
            ]
            return a0, a1, t1, t2, 5, 2, 2
        cols1 = list(range(m, q + 1, -1)) + list(range(q, -1, -1))
        rows1 = list(range(m + 1, 2 * m)) + [m - 1]
        t1 = []
        for i in range(m):
            t1.append(("c", cols1[i]))
            t1.append(("r", rows1[i]))
        if q == 4:
            t2 = [
                ("r", 9), ("c", 11), ("r", 7), ("c", 10), ("r", 5), ("c", 5),
                ("r", 4), ("c", 12), ("r", 6), ("c", 13), ("r", 3), ("c", 14),
                ("r", 2), ("c", 15), ("r", 1), ("c", 16), ("r", 0), ("c", 17),
            ]
        else:
            sub = [("r", q + 1), ("c", q + 3), ("r", q - 1), ("c", q + 2), ("r", q - 3)]
            r_cur, c_cur = q - 3, q + 4
            if r_cur % 2 == 1:
                sub += [
                    ("c", c_cur), ("r", r_cur + 1),
                    ("c", c_cur + 2), ("r", r_cur - 1),
                    ("c", c_cur + 1), ("r", r_cur - 3),
                ]
                r_cur -= 3
                c_cur += 3
            while r_cur > 0:
                sub += [
                    ("c", c_cur + 1), ("r", r_cur + 1),
                    ("c", c_cur), ("r", r_cur - 2),
                ]
                r_cur -= 2
                c_cur += 2
            first_half = [(typ, val + q) for typ, val in sub + [("c", 1), ("r", 1), ("c", 2 * q + 1)]]
            t2 = first_half
            for i in range(q):
                t2 += [("r", q - 1 - i), ("c", m + q + 1 + i)]
        return a0, a1, t1, t2, m, q, q

    # Class 0: k = 4q (q >= 2), m = 2q. Finite bases q in {2, 3, 4, 5, 6, 7, 9}.
    m = 2 * q
    if q == 3:
        a0 = flipped_walecki(12)
        a1 = list(reversed(flipped_walecki(12)))
        t1 = [
            ("c", 5), ("r", 6), ("c", 4), ("r", 8), ("c", 0), ("r", 11),
            ("c", 1), ("r", 10), ("c", 7), ("r", 7), ("c", 2), ("r", 9),
        ]
        t2 = [
            ("r", 5), ("c", 6), ("r", 4), ("c", 8), ("r", 3), ("c", 9),
            ("r", 2), ("c", 10), ("r", 1), ("c", 11), ("r", 0), ("c", 3),
        ]
        return a0, a1, t1, t2, 5, 7, 4

    a0 = standard_walecki(k)
    a1 = build_A1_end1(k, q)
    cols1 = list(range(m, q + 1, -1)) + list(range(q, -1, -1))
    rows1 = list(range(m + 1, 2 * m)) + [m - 2]
    t1 = []
    for i in range(m):
        t1.append(("c", cols1[i]))
        t1.append(("r", rows1[i]))

    first_bases = {
        2: [("r", 3), ("c", 4), ("r", 0), ("c", 2), ("r", 2), ("c", 5)],
        4: [
            ("r", 5), ("c", 6), ("r", 2), ("c", 2), ("r", 0),
            ("c", 8), ("r", 1), ("c", 7), ("r", 4), ("c", 9),
        ],
        5: [
            ("r", 6), ("c", 7), ("r", 3), ("c", 9), ("r", 2), ("c", 2),
            ("r", 0), ("c", 8), ("r", 5), ("c", 10), ("r", 1), ("c", 11),
        ],
        6: [
            ("r", 7), ("c", 8), ("r", 4), ("c", 9), ("r", 6), ("c", 12), ("r", 3),
            ("c", 10), ("r", 2), ("c", 2), ("r", 0), ("c", 11), ("r", 1), ("c", 13),
        ],
        7: [
            ("r", 8), ("c", 9), ("r", 5), ("c", 10), ("r", 7), ("c", 13),
            ("r", 3), ("c", 12), ("r", 4), ("c", 11), ("r", 0), ("c", 2),
            ("r", 2), ("c", 14), ("r", 1), ("c", 15),
        ],
        9: [
            ("r", 10), ("c", 11), ("r", 5), ("c", 13), ("r", 9), ("c", 12),
            ("r", 7), ("c", 14), ("r", 2), ("c", 2), ("r", 0), ("c", 16),
            ("r", 6), ("c", 15), ("r", 4), ("c", 17), ("r", 3), ("c", 18),
            ("r", 1), ("c", 19),
        ],
    }

    if q in first_bases:
        first_shifted = first_bases[q]
    else:
        prefix = [("r", q + 1), ("c", q + 2), ("r", q - 2), ("c", q + 3)]
        sub = [("r", q), ("c", q + 6), ("r", q - 3), ("c", q + 4), ("r", q - 4)]
        r_cur, c_skip, c_next = q - 4, q + 5, q + 7
        if q % 2 == 0:
            while r_cur > 4:
                sub += [
                    ("c", c_next + 1), ("r", r_cur - 1),
                    ("c", c_skip), ("r", r_cur - 2),
                ]
                r_cur -= 2
                c_skip = c_next
                c_next += 2
            sub += [("c", c_next), ("r", 3), ("c", c_skip), ("r", 0)]
        else:
            while r_cur > 7:
                sub += [
                    ("c", c_next + 1), ("r", r_cur - 1),
                    ("c", c_skip), ("r", r_cur - 2),
                ]
                r_cur -= 2
                c_skip = c_next
                c_next += 2
            sub += [
                ("c", c_next), ("r", 6), ("c", c_skip), ("r", 3),
                ("c", c_next + 3), ("r", 4), ("c", c_next + 2), ("r", 5),
                ("c", c_next + 1), ("r", 0),
            ]
        suffix = [("c", 2), ("r", 2), ("c", 2 * q), ("r", 1), ("c", 2 * q + 1)]
        first_shifted = prefix + sub + suffix

    t2 = [(typ, val + q - 1) for typ, val in first_shifted]
    for i in range(q - 1):
        t2 += [("r", q - 2 - i), ("c", m + q + 1 + i)]
    return a0, a1, t1, t2, m, q, q - 1


def verify_starter_algebraic(k):
    """Verify all Z_{2k}-orbit coverage and chord-distance conditions algebraically."""
    n = 2 * k
    a0, a1, t1, t2, d0, d1, j1 = construct_starter(k)
    check(len(a0) == k and sorted(a0) == list(range(k)), f"A0 not a permutation at k={k}")
    check(len(a1) == k and sorted(a1) == list(range(k)), f"A1 not a permutation at k={k}")
    d_a0 = sorted(abs(x - y) for x, y in zip(a0, a0[1:]))
    d_a1 = sorted(abs(x - y) for x, y in zip(a1, a1[1:]))
    check(d_a0 == list(range(1, k)), f"A0 diffs failed at k={k}")
    check(d_a1 == list(range(1, k)), f"A1 diffs failed at k={k}")

    check(len(t1) == k and len(t2) == k, f"tail lengths failed at k={k}")
    check(t1[0][0] == "c" and t2[0][0] == "r", f"tail start sides failed at k={k}")
    for path in (t1, t2):
        for (sa, _), (sb, _) in zip(path, path[1:]):
            check(sa != sb, f"non-alternating tail at k={k}")

    all_rows = sorted(v for s, v in t1 + t2 if s == "r")
    all_cols = sorted(v for s, v in t1 + t2 if s == "c")
    check(all_rows == list(range(k)) and all_cols == list(range(k)), f"K_{{k,k}} partition failed at k={k}")

    # Cross differences mod 2k across t1, t2, and both entry edges
    cross_diffs = []
    for path in (t1, t2):
        for (sa, va), (sb, vb) in zip(path, path[1:]):
            diff = (va - vb) if sa == "c" else (vb - va)
            cross_diffs.append(diff % n)
    entry1 = (t1[0][1] + k - a0[-1]) % n
    entry2 = (a1[-1] - (t2[0][1] + k)) % n
    cross_diffs.append(entry1)
    cross_diffs.append(entry2)
    check(sorted(cross_diffs) == list(range(n)), f"cross-orbit coverage failed at k={k}")

    # Hub orbits at v: ends of t1 and t2 must lie on opposite rings
    check(t1[-1][0] != t2[-1][0], f"v-hub orbit coverage failed at k={k}")

    # Chord 0 (diag0): connects p_k = (a0[-1], 0) and q_{k+1} = (t2[0][1] + k, 0)
    check(a0[-1] == d0 and t2[0][1] == d0, f"diag0 endpoints failed at k={k}")

    # Chord 1 (diag1): connects p_{k+1+2*j1} = (t1[2*j1][1] + k, 1) and q_{k-2*j1} = (a1[k-1-2*j1], 1)
    check(1 <= j1 and 2 * j1 < k, f"diag1 index out of range at k={k}")
    check(t1[2 * j1] == ("c", d1) and a1[k - 1 - 2 * j1] == d1, f"diag1 endpoints failed at k={k}")


def verify_full_decomposition(k, all_colors_bfs):
    """Explicitly materialize K_{4k+2}, check full edge partition and exact BFS girth."""
    n = 2 * k
    a0, a1, t1, t2, d0, d1, _ = construct_starter(k)

    def enc_t(item):
        typ, val = item
        return (val + k, 1) if typ == "c" else (val + k, 0)

    p1 = ["u"] + [(x, 0) for x in a0] + [enc_t(it) for it in t1] + ["v"]
    p2 = ["u"] + [(y, 1) for y in a1] + [enc_t(it) for it in t2] + ["v"]
    h0 = p1[:-1] + list(reversed(p2[1:]))
    check(len(h0) == 4 * k + 2 and len(set(h0)) == 4 * k + 2, f"H0 not Hamiltonian at k={k}")

    def shift_v(v, s):
        if v == "u" or v == "v":
            return v
        return ((v[0] + s) % n, v[1])

    def v_key(v):
        if v == "u":
            return (-2, 0)
        if v == "v":
            return (-1, 0)
        return (v[1], v[0])

    def norm_e(a, b):
        return (a, b) if v_key(a) < v_key(b) else (b, a)

    h0_edges = [norm_e(h0[i], h0[(i + 1) % len(h0)]) for i in range(len(h0))]
    all_edges = set()

    for s in range(n):
        edges = [norm_e(shift_v(a, s), shift_v(b, s)) for a, b in h0_edges]
        if s < k:
            edges.append(norm_e(shift_v((d0, 0), s), shift_v((d0 + k, 0), s)))
        else:
            edges.append(norm_e(shift_v((d1, 1), s - k), shift_v((d1 + k, 1), s - k)))
        if s == 0:
            edges.append(norm_e("u", "v"))

        for e in edges:
            check(e[0] != e[1], f"self-loop at k={k}, s={s}")
            check(e not in all_edges, f"duplicate edge {e} at k={k}, s={s}")
            all_edges.add(e)

        if all_colors_bfs or s in (0, 1, k):
            adj = {}
            for a, b in edges:
                adj.setdefault(a, []).append(b)
                adj.setdefault(b, []).append(a)
            g = graph_girth(adj)
            check(g == 2 * k + 2, f"exact girth mismatch at k={k}, s={s}: got {g}, want {2 * k + 2}")

    expected_edges = (4 * k + 2) * (4 * k + 1) // 2
    check(len(all_edges) == expected_edges, f"edge count mismatch at k={k}: {len(all_edges)} != {expected_edges}")


def main():
    verify_upper_bound_multigraphs()
    verify_ell6_threshold()

    for k in range(7, 19):
        verify_starter_algebraic(k)
        verify_full_decomposition(k, all_colors_bfs=True)
    print("[PASS] Full K_{2l+2} decomposition + ALL-color exact BFS girth=l+2 verified for all even l=14..36 (k=7..18)")

    for k in range(19, 61):
        verify_starter_algebraic(k)
        verify_full_decomposition(k, all_colors_bfs=False)
    print("[PASS] Full K_{2l+2} decomposition + representative-color exact BFS girth=l+2 verified for all even l=38..120 (k=19..60)")

    for k in range(61, 201):
        verify_starter_algebraic(k)
    print("[PASS] Algebraic orbit coverage + exact chord-distance verification passed for all even l=122..400 (k=61..200)")

    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
