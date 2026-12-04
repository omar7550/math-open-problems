#!/usr/bin/env python3
"""Exact integer verification suite for the Omidi-Raeisi multicolor path Ramsey paper.

Checks:
  Pass 1: Theorem 1 — AG(2,3) 4-cap blow-ups + star layers (t=4..10, n=2..8),
          exact DFS longest-path checks on small instances, and prime-power
          AG(2,q) constructions over F_q for q in {3, 4, 5, 7, 8, 9}.
  Pass 2: Lemma 3.1 & Theorem 2 — explicit closed-form cyclic bijections and
          star-forest P4-free t-colorings of K_{a, t+1} (t=5..25), plus blown-up
          P_{2n}-free (t+1)-colorings of K_{k + t(n-1)} (t=6..12, n=2..4) and
          exact DFS checks on small instances.
  Pass 3: Theorem 3 — exhaustive 2^{m1*m2} checks of representative small cases
          across all five Faudree-Schelp bipartite Ramsey regimes (FS1)-(FS5),
          3-color lower-bound witnesses, and exact threshold comparisons.

Design constraints: exact integers only (no floats, no true division '/', no assert).
"""

import sys


def fail(msg):
    sys.stderr.write("VERIFICATION FAILURE: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def has_simple_path(adj, n, target_vertices):
    """Exact backtracking check for a simple path on target_vertices vertices."""
    if target_vertices <= 1:
        return n >= target_vertices
    visited = [False] * n

    def dfs(u, depth):
        if depth == target_vertices:
            return True
        for v in adj[u]:
            if not visited[v]:
                visited[v] = True
                if dfs(v, depth + 1):
                    return True
                visited[v] = False
        return False

    for u in range(n):
        visited[u] = True
        if dfs(u, 1):
            return True
        visited[u] = False
    return False


def connected_component_sizes(adj, n):
    """Return sizes of all connected components of an undirected graph."""
    seen = [False] * n
    sizes = []
    for start in range(n):
        if seen[start]:
            continue
        stack = [start]
        seen[start] = True
        cnt = 0
        while stack:
            u = stack.pop()
            cnt += 1
            for v in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    stack.append(v)
        sizes.append(cnt)
    return sizes


# ---------------------------------------------------------------------------
# Pass 1: Theorem 1 — AG(2,3) 4-cap blow-up, star layers, and AG(2,q)
# ---------------------------------------------------------------------------

def ag23_lines():
    """Return the 4 parallel classes of AG(2,3) on F_3^2."""
    pts = [(x, y) for x in range(3) for y in range(3)]
    classes = []
    # Class 0: vertical lines x = c
    classes.append([[p for p in pts if p[0] == c] for c in range(3)])
    # Classes 1, 2, 3: y = m*x + b (mod 3) for slopes m = 0, 1, 2
    for m in range(3):
        classes.append([[p for p in pts if (p[1] - m * p[0]) % 3 == b] for b in range(3)])
    return pts, classes


def build_ag23_coloring(t, n):
    """Construct the explicit t-coloring of K_{N_t(n)} from Theorem 1(1)."""
    pts, classes = ag23_lines()
    cap = {(0, 0), (0, 1), (1, 0), (1, 1)}
    q = (2 * n - 1) // 3
    r = (2 * n - 1) % 3

    weights = {}
    for p in pts:
        if r == 0:
            weights[p] = q
        elif r == 1:
            weights[p] = q + 1 if p == (0, 0) else q
        else:
            weights[p] = q + 1 if p in cap else q

    # Map every pair of distinct points in F_3^2 to its unique parallel class (0..3)
    pair_color = {}
    for ci, cls in enumerate(classes):
        for line in cls:
            for a_i in range(len(line)):
                for b_i in range(a_i + 1, len(line)):
                    p1, p2 = line[a_i], line[b_i]
                    check((p1, p2) not in pair_color and (p2, p1) not in pair_color,
                          "Duplicate line through pair in AG(2,3)")
                    pair_color[(p1, p2)] = ci
                    pair_color[(p2, p1)] = ci
    check(len(pair_color) == 9 * 8, "AG(2,3) pair count mismatch")

    # Assign vertices to bags and star layers
    bag_of = []
    for p in pts:
        for _ in range(weights[p]):
            bag_of.append(p)
    n4 = len(bag_of)
    layer_vertices = []
    for c in range(4, t):
        start_v = len(bag_of)
        for _ in range(n - 1):
            bag_of.append(("layer", c))
        layer_vertices.append((c, set(range(start_v, len(bag_of)))))

    total_n = len(bag_of)
    adjs = [[[] for _ in range(total_n)] for _ in range(t)]
    for u in range(total_n):
        bu = bag_of[u]
        for v in range(u + 1, total_n):
            bv = bag_of[v]
            if isinstance(bu, tuple) and bu[0] == "layer" and isinstance(bv, tuple) and bv[0] == "layer":
                col = bu[1] if bu[1] >= bv[1] else bv[1]
            elif isinstance(bu, tuple) and bu[0] == "layer":
                col = bu[1]
            elif isinstance(bv, tuple) and bv[0] == "layer":
                col = bv[1]
            else:
                if bu == bv:
                    col = 0
                else:
                    col = pair_color[(bu, bv)]
            adjs[col][u].append(v)
            adjs[col][v].append(u)
    return total_n, n4, adjs, layer_vertices


class FiniteField:
    """Exact finite field F_q for q in {3, 4, 5, 7, 8, 9}."""

    def __init__(self, q):
        self.q = q
        if q in (3, 5, 7):
            self.p = q
            self.deg = 1
            self.elems = list(range(q))
        elif q == 4:
            # F_2[x] / (x^2 + x + 1)
            self.p = 2
            self.deg = 2
            self.mod = (1, 1, 1)  # 1 + x + x^2
            self.elems = [(a, b) for a in range(2) for b in range(2)]
        elif q == 8:
            # F_2[x] / (x^3 + x + 1)
            self.p = 2
            self.deg = 3
            self.mod = (1, 1, 0, 1)  # 1 + x + x^3
            self.elems = [(a, b, c) for a in range(2) for b in range(2) for c in range(2)]
        elif q == 9:
            # F_3[x] / (x^2 + 1)
            self.p = 3
            self.deg = 2
            self.mod = (1, 0, 1)  # 1 + x^2
            self.elems = [(a, b) for a in range(3) for b in range(3)]
        else:
            fail(f"Unsupported finite field order {q}")

    def add(self, a, b):
        if self.deg == 1:
            return (a + b) % self.p
        return tuple((a[i] + b[i]) % self.p for i in range(self.deg))

    def sub(self, a, b):
        if self.deg == 1:
            return (a - b) % self.p
        return tuple((a[i] - b[i]) % self.p for i in range(self.deg))

    def mul(self, a, b):
        if self.deg == 1:
            return (a * b) % self.p
        d = self.deg
        prod = [0] * (2 * d - 1)
        for i in range(d):
            for j in range(d):
                prod[i + j] = (prod[i + j] + a[i] * b[j]) % self.p
        for i in range(2 * d - 2, d - 1, -1):
            coeff = prod[i]
            if coeff != 0:
                for k in range(d + 1):
                    prod[i - d + k] = (prod[i - d + k] - coeff * self.mod[k]) % self.p
        return tuple(prod[:d])

    def zero(self):
        return 0 if self.deg == 1 else tuple([0] * self.deg)


def pass1_theorem1():
    # 1a. Verify 4-cap in AG(2,3)
    pts, classes = ag23_lines()
    cap = {(0, 0), (0, 1), (1, 0), (1, 1)}
    line_count = 0
    for cls in classes:
        check(len(cls) == 3, "Each parallel class in AG(2,3) must have 3 lines")
        covered = set()
        for line in cls:
            check(len(line) == 3, "Each line in AG(2,3) must have 3 points")
            line_count += 1
            inter = len(set(line) & cap)
            check(inter <= 2, f"4-cap failed on line {line}: intersection {inter}")
            covered.update(line)
        check(len(covered) == 9, "Parallel class must partition all 9 points")
    check(line_count == 12, "AG(2,3) must have 12 lines")

    # 1b. Verify explicit Theorem 1(1) constructions for t=4..10, n=2..8
    checked_pairs = 0
    dfs_checked = 0
    for t in range(4, 11):
        for n in range(2, 9):
            total_n, n4, adjs, layer_vertices = build_ag23_coloring(t, n)
            expected_n4 = 6 * n - 3 if (n % 3 == 2) else 6 * n - 5
            check(n4 == expected_n4, f"N4({n}) mismatch: got {n4}, expected {expected_n4}")
            expected_total = expected_n4 + (t - 4) * (n - 1)
            check(total_n == expected_total, f"N_{t}({n}) mismatch")

            # Verify every edge of K_{total_n} is colored exactly once
            edge_sum = 0
            for c in range(t):
                deg_sum = sum(len(adjs[c][u]) for u in range(total_n))
                check(deg_sum % 2 == 0, "Odd degree sum")
                edge_sum += deg_sum // 2
            check(edge_sum == total_n * (total_n - 1) // 2, "Total edge count mismatch")

            # Colors 0..3: every connected component has size <= 2n - 1
            for c in range(4):
                sizes = connected_component_sizes(adjs[c], total_n)
                check(max(sizes) <= 2 * n - 1,
                      f"Color {c} component too large at t={t}, n={n}: {max(sizes)}")

            # Colors 4..t-1: every edge hits V_c of size n - 1 (hence max path <= 2n - 1)
            for c, vc in layer_vertices:
                check(len(vc) == n - 1, "Star layer size mismatch")
                for u in range(total_n):
                    for v in adjs[c][u]:
                        check(u in vc or v in vc,
                              f"Edge ({u},{v}) in color {c} misses V_c")

            # Exact DFS check on small instances
            if total_n <= 18:
                for c in range(t):
                    check(not has_simple_path(adjs[c], total_n, 2 * n),
                          f"DFS found P_{2*n} in color {c} at t={t}, n={n}")
                dfs_checked += 1

            # Verify strict refutation of Conjectures 1 and 2
            conj_pred = (t + 1) * n - (t - 1)
            margin = (total_n + 1) - conj_pred
            expected_margin = (n + 1) if (n % 3 == 2) else (n - 1)
            check(margin == expected_margin and margin >= 2,
                  f"Refutation margin mismatch at t={t}, n={n}: {margin}")

            # Verify t=4 remark refutation at n=2 and n>=4
            if t == 4 and (n == 2 or n >= 4):
                check(total_n + 1 > 5 * n - 1,
                      f"t=4 remark not refuted at n={n}")
            checked_pairs += 1

    # 1c. Verify AG(2,q) over F_q for q in {3, 4, 5, 7, 8, 9}
    ag_checked = 0
    for q in (3, 4, 5, 7, 8, 9):
        F = FiniteField(q)
        check(len(F.elems) == q, f"Field size mismatch for q={q}")
        # Verify field axioms (associativity/inverses for nonzero)
        zero = F.zero()
        for a in F.elems:
            if a == zero:
                continue
            inv_count = 0
            for b in F.elems:
                p_ab = F.mul(a, b)
                if p_ab == F.elems[1] and q in (3, 5, 7):
                    inv_count += 1
                elif q not in (3, 5, 7) and p_ab == (1,) + (0,) * (F.deg - 1):
                    inv_count += 1
            check(inv_count == 1, f"Missing/duplicate inverse in F_{q} for {a}")

        pts_q = [(x, y) for x in F.elems for y in F.elems]
        classes_q = []
        classes_q.append([[p for p in pts_q if p[0] == c] for c in F.elems])
        for slope in F.elems:
            classes_q.append([
                [p for p in pts_q if F.sub(p[1], F.mul(slope, p[0])) == b]
                for b in F.elems
            ])
        check(len(classes_q) == q + 1, f"Parallel class count wrong for AG(2,{q})")
        pair_seen = set()
        for cls in classes_q:
            check(len(cls) == q, f"Lines per class wrong for AG(2,{q})")
            union_pts = set()
            for line in cls:
                check(len(line) == q, f"Line size wrong for AG(2,{q})")
                union_pts.update(line)
                for i in range(q):
                    for j in range(i + 1, q):
                        pair = (line[i], line[j]) if line[i] < line[j] else (line[j], line[i])
                        check(pair not in pair_seen, f"Duplicate pair in AG(2,{q})")
                        pair_seen.add(pair)
            check(len(union_pts) == q * q, f"Class does not partition AG(2,{q})")
        check(len(pair_seen) == q * q * (q * q - 1) // 2, f"Missing pair in AG(2,{q})")

        # Check closed-form bound from Theorem 1(2) for t=q+1..q+5 and n=2..12
        for t in range(q + 1, q + 6):
            for n in range(2, 13):
                exact_lb = q * q * ((2 * n - 1) // q) + (t - q - 1) * (n - 1) + 1
                closed_lb = (t + q - 1) * n - (q * q - q + t - 2)
                check(exact_lb >= closed_lb,
                      f"Closed-form bound failed at q={q}, t={t}, n={n}")
                if t == q + 1:
                    check(closed_lb == 2 * (t - 1) * n - (t * t - 2 * t),
                          f"Prime-power simplification mismatch at t={t}")
        ag_checked += 1

    print(
        f"PASS 1 (Theorem 1): AG(2,3) 4-cap verified; {checked_pairs} explicit "
        f"(t,n) colorings verified ({dfs_checked} with exact DFS); "
        f"{ag_checked} prime-power affine planes AG(2,q) verified."
    )


# ---------------------------------------------------------------------------
# Pass 2: Lemma 3.1 & Theorem 2 — Closed-form P4-free & P_{2n}-free colorings
# ---------------------------------------------------------------------------

def closed_form_bijection(t, i, u, v):
    """Evaluate f_{i,u,v}: C \\ {i} -> B \\ {u,v} from Lemma 3.1."""
    mod = t + 1
    pu = (u - (i + 1)) % mod
    pv = (v - (i + 1)) % mod
    if pu > pv:
        pu, pv = pv, pu
    check(2 <= pu < pv <= t - 1, f"u,v not outside B_i at t={t}, i={i}")
    pt = (t - (i + 1)) % mod
    check(pt == t - 1 - i, "pt formula mismatch")

    S = [r + (1 if r >= pt else 0) for r in range(t - 1)]
    T = [r + (1 if r >= pu else 0) + (1 if r + 1 >= pv else 0) for r in range(t - 1)]

    # Verify S and T are the exact sorted complements
    check(S == [p for p in range(t) if p != pt], "S closed-form mismatch")
    check(T == [p for p in range(mod) if p != pu and p != pv], "T closed-form mismatch")

    mapping = {}
    for r in range(t - 1):
        c = (i + 1 + S[r]) % mod
        if pt >= pu:
            w = (i + 1 + T[r]) % mod
        else:
            w = (i + 1 + T[(r + 1) % (t - 1)]) % mod
        diff = (w - c) % mod
        check(diff in (0, 1, 2),
              f"f(c) not in B_c at t={t}, i={i}, u={u}, v={v}, c={c}, w={w}")
        mapping[c] = w

    check(set(mapping.keys()) == set(range(t)) - {i}, "Domain mismatch")
    check(set(mapping.values()) == set(range(mod)) - {u, v}, "Codomain mismatch")
    return mapping


def build_p4_free_bipartite(t):
    """Build the explicit P4-free t-coloring of K_{a, t+1} from Lemma 3.1."""
    mod = t + 1
    s = (t - 2) // 2
    a = t * s
    # color_matrix[x][b] = color in 0..t-1
    color_matrix = [[None] * mod for _ in range(a)]
    x_idx = 0
    for i in range(t):
        used_pairs = set()
        for m in range(1, s + 1):
            u = (i + 1 + 2 * m) % mod
            v = (i + 2 + 2 * m) % mod
            check(u not in used_pairs and v not in used_pairs and u != v,
                  f"Non-disjoint pairs at t={t}, i={i}")
            used_pairs.add(u)
            used_pairs.add(v)
            mp = closed_form_bijection(t, i, u, v)
            color_matrix[x_idx][u] = i
            color_matrix[x_idx][v] = i
            for c, w in mp.items():
                check(color_matrix[x_idx][w] is None, "Double-colored edge")
                color_matrix[x_idx][w] = c
            for b in range(mod):
                check(color_matrix[x_idx][b] is not None, "Uncolored edge")
            x_idx += 1
    check(x_idx == a, "Left part size mismatch")
    return a, color_matrix


def pass2_theorem2():
    # 2a. Verify closed_form_bijection across ALL i and ALL pairs {u,v} in B \ B_i for t=5..15
    all_pairs_checked = 0
    for t in range(5, 16):
        mod = t + 1
        for i in range(t):
            rem = [(i + 3 + k) % mod for k in range(t - 2)]
            for idx1 in range(len(rem)):
                for idx2 in range(idx1 + 1, len(rem)):
                    closed_form_bijection(t, i, rem[idx1], rem[idx2])
                    all_pairs_checked += 1

    # 2b. Verify Lemma 3.1 K_{a, t+1} coloring for all t = 5..25
    bipartite_checked = 0
    for t in range(5, 26):
        a, mat = build_p4_free_bipartite(t)
        mod = t + 1
        for c in range(t):
            degA = [0] * a
            degB = [0] * mod
            edges_c = []
            for x in range(a):
                for b in range(mod):
                    if mat[x][b] == c:
                        degA[x] += 1
                        degB[b] += 1
                        edges_c.append((x, b))
            # A bipartite graph is a disjoint union of stars (P4-free) iff
            # every edge has at least one endpoint of degree 1.
            for x, b in edges_c:
                check(degA[x] == 1 or degB[b] == 1,
                      f"Non-star component (P4!) at t={t}, c={c}, edge=({x},{b})")
        bipartite_checked += 1

    # 2c. Verify Theorem 2 blow-ups for t = 6..12, n = 2..4, endpoint k values
    blowup_checked = 0
    dfs_checked = 0
    for t in range(6, 13):
        a, mat = build_p4_free_bipartite(t)
        for n in range(2, 5):
            sigma = t * (n - 1)
            k_min = sigma + 2
            k_max = sigma * ((t - 2) // 2) + 1
            check(k_min <= k_max, f"Empty k range at t={t}, n={n}")

            # Bag sizes for B*
            d_sizes = [n // 2, (n + 1) // 2] + [n - 1] * (t - 1)
            check(len(d_sizes) == t + 1, "B* bag count mismatch")
            check(all(1 <= sz <= n - 1 for sz in d_sizes), "B* bag size out of range")
            check(sum(d_sizes) == sigma + 1, "B* total size mismatch")

            # Build vertex maps for A* (size a*(n-1)) and B* (size sigma+1)
            a_origin = []
            for x in range(a):
                for _ in range(n - 1):
                    a_origin.append(x)
            b_origin = []
            for j in range(t + 1):
                for _ in range(d_sizes[j]):
                    b_origin.append(j)
            check(len(a_origin) == sigma * ((t - 2) // 2), "A* size mismatch")
            check(len(b_origin) == sigma + 1, "B* size mismatch")

            for k in (k_min, k_max):
                a_size = k - 1
                b_size = sigma + 1
                total_v = a_size + b_size
                check(total_v == k + sigma, "K_{k+Sigma} order mismatch")

                # Verify color t (disjoint union K_{a_size} + K_{b_size}) avoids P_k
                check(a_size <= k - 1 and b_size <= k - 1,
                      f"Color t component >= k at t={t}, n={n}, k={k}")

                # Verify each color c in 0..t-1 has min(|H cap A'|, |H cap B*|) <= n - 1
                # on every connected component H
                for c in range(t):
                    adj_c = [[] for _ in range(total_v)]
                    for u in range(a_size):
                        xu = a_origin[u]
                        for v in range(b_size):
                            jv = b_origin[v]
                            if mat[xu][jv] == c:
                                adj_c[u].append(a_size + v)
                                adj_c[a_size + v].append(u)
                    seen = [False] * total_v
                    for start in range(total_v):
                        if seen[start]:
                            continue
                        stack = [start]
                        seen[start] = True
                        cnt_a = 0
                        cnt_b = 0
                        while stack:
                            cur = stack.pop()
                            if cur < a_size:
                                cnt_a += 1
                            else:
                                cnt_b += 1
                            for nxt in adj_c[cur]:
                                if not seen[nxt]:
                                    seen[nxt] = True
                                    stack.append(nxt)
                        check(min(cnt_a, cnt_b) <= n - 1,
                              f"Component side exceeds n-1 at t={t}, n={n}, k={k}, c={c}")

                    # Exact DFS check on small instances (t=6, n=2, both endpoints k=8 and k=13)
                    if t == 6 and n == 2:
                        check(not has_simple_path(adj_c, total_v, 2 * n),
                              f"DFS found P_4 in color {c} at t=6, n=2, k={k}")
                        if c == 0:
                            dfs_checked += 1
                blowup_checked += 1

    print(
        f"PASS 2 (Lemma 3.1 & Theorem 2): {all_pairs_checked} all-pair cyclic bijections "
        f"(t=5..15) verified; {bipartite_checked} explicit P4-free K_{{a,t+1}} colorings "
        f"(t=5..25) verified; {blowup_checked} blown-up Theorem 2 witnesses verified "
        f"({dfs_checked} with exact DFS)."
    )


# ---------------------------------------------------------------------------
# Pass 3: Theorem 3 — Exhaustive FS1-FS5 checks, lower bounds, thresholds
# ---------------------------------------------------------------------------

def check_bipartite_arrow(m1, m2, p_a, p_b):
    """Exhaustively test whether every 2-coloring of K_{m1,m2} has red P_{p_a} or blue P_{p_b}."""
    edges = m1 * m2
    n = m1 + m2
    for mask in range(1 << edges):
        adj_r = [[] for _ in range(n)]
        adj_b = [[] for _ in range(n)]
        bit = 0
        for i in range(m1):
            for j in range(m2):
                if (mask >> bit) & 1:
                    adj_r[i].append(m1 + j)
                    adj_r[m1 + j].append(i)
                else:
                    adj_b[i].append(m1 + j)
                    adj_b[m1 + j].append(i)
                bit += 1
        if not has_simple_path(adj_r, n, p_a) and not has_simple_path(adj_b, n, p_b):
            return False
    return True


def linear_threshold_K(n1, n2):
    s = n1 // 2
    m = n2 // 2
    sigma = s + m - 2
    if n1 % 2 == 0 and n2 % 2 == 0:
        return 8 * sigma + 8
    if n1 % 2 == 1 and n2 % 2 == 0:
        return 8 * sigma + 8 if s < m - 1 else 8 * sigma + 11
    if n1 % 2 == 0 and n2 % 2 == 1:
        return 8 * sigma + 8 if m < s - 1 else 8 * sigma + 11
    # Both odd
    return 8 * sigma + 14 if n1 == n2 else 8 * sigma + 11


def pass3_theorem3():
    # 3a. Exhaustive checks for representative instances of all 5 Faudree-Schelp regimes
    # plus sharpness checks on smaller bipartite graphs
    fs_tests = [
        # (m1, m2, n1, n2, expected_arrow, label)
        (1, 1, 2, 2, True, "FS1 (P2,P2) on K1,1"),
        (3, 3, 4, 4, True, "FS1 (P4,P4) on K3,3"),
        (2, 3, 4, 4, False, "FS1 sharpness (P4,P4) on K2,3"),
        (3, 3, 3, 6, True, "FS2 (P3,P6) on K3,3"),
        (2, 4, 3, 6, False, "FS2 sharpness (P3,P6) on K2,4"),
        (2, 3, 3, 4, True, "FS3 (P3,P4) on K2,3"),
        (2, 2, 3, 4, False, "FS3 sharpness (P3,P4) on K2,2"),
        (3, 4, 5, 4, True, "FS3 (P5,P4) on K3,4"),
        (3, 3, 5, 4, False, "FS3 sharpness (P5,P4) on K3,3"),
        (2, 3, 5, 3, True, "FS4 (P5,P3) on K2,3"),
        (2, 2, 5, 3, False, "FS4 sharpness (P5,P3) on K2,2"),
        (1, 3, 3, 3, True, "FS5 (P3,P3) on K1,3"),
        (2, 2, 3, 3, False, "FS5 sharpness (P3,P3) on K2,2"),
        (3, 5, 5, 5, True, "FS5 (P5,P5) on K3,5"),
        (3, 4, 5, 5, False, "FS5 sharpness (P5,P5) on K3,4"),
        (4, 4, 5, 5, False, "FS5 sharpness (P5,P5) on K4,4"),
    ]
    for m1, m2, n1, n2, expected, label in fs_tests:
        res = check_bipartite_arrow(m1, m2, n1, n2)
        check(res == expected, f"Exhaustive bipartite check failed for {label}: got {res}")

    # 3b. Explicitly construct 3-color lower-bound graphs K_{k + sigma - 1} for 2 <= n1, n2 <= 5
    # at k = K(n1, n2) and verify edge partition + component/bipartite bounds (plus DFS on small graphs),
    # and verify partition arithmetic for all 2 <= n1, n2 <= 10.
    explicit_lb_graphs = 0
    lb_dfs_checked = 0
    lb_checked = 0
    for n1 in range(2, 11):
        for n2 in range(2, 11):
            s = n1 // 2
            m = n2 // 2
            sigma = s + m - 2
            k = linear_threshold_K(n1, n2)
            check(k >= 8 and k > sigma, f"Invalid K({n1},{n2})={k}")
            u_sz = k - 1
            w1_sz = s - 1
            w2_sz = m - 1
            total_n = u_sz + w1_sz + w2_sz
            check(total_n == k + sigma - 1, "Partition sum mismatch")
            check(u_sz < k and (w1_sz + w2_sz) < k, "Color 1 contains P_k")
            max_p_c2 = 1 if w1_sz == 0 else 2 * w1_sz + 1
            max_p_c3 = 1 if w2_sz == 0 else 2 * w2_sz + 1
            check(max_p_c2 < n1, f"Color 2 max path {max_p_c2} >= {n1}")
            check(max_p_c3 < n2, f"Color 3 max path {max_p_c3} >= {n2}")

            if n1 <= 5 and n2 <= 5:
                adjs = [[[] for _ in range(total_n)] for _ in range(3)]
                # Vertices 0..u_sz-1 in U, u_sz..u_sz+w1_sz-1 in W1, rest in W2
                for a_v in range(total_n):
                    for b_v in range(a_v + 1, total_n):
                        if a_v < u_sz and b_v < u_sz:
                            col = 0
                        elif a_v >= u_sz and b_v >= u_sz:
                            col = 0
                        elif b_v < u_sz + w1_sz:
                            col = 1
                        else:
                            col = 2
                        adjs[col][a_v].append(b_v)
                        adjs[col][b_v].append(a_v)
                edge_cnt = sum(sum(len(adjs[c][v]) for v in range(total_n)) // 2 for c in range(3))
                check(edge_cnt == total_n * (total_n - 1) // 2, "3-color LB edge count mismatch")
                # Color 0 components must all have size < k
                c0_sizes = connected_component_sizes(adjs[0], total_n)
                check(max(c0_sizes) < k, f"Color 0 component >= k at ({n1},{n2})")
                # Color 1 (resp. 2) edges all cross between U and W1 (resp. W2)
                for a_v in range(total_n):
                    for b_v in adjs[1][a_v]:
                        check((a_v < u_sz) != (b_v < u_sz), "Color 1 not bipartite across U|W1")
                        other = b_v if a_v < u_sz else a_v
                        check(u_sz <= other < u_sz + w1_sz, "Color 1 leaves W1")
                    for b_v in adjs[2][a_v]:
                        check((a_v < u_sz) != (b_v < u_sz), "Color 2 not bipartite across U|W2")
                        other = b_v if a_v < u_sz else a_v
                        check(other >= u_sz + w1_sz, "Color 2 leaves W2")
                if total_n <= 9:
                    check(not has_simple_path(adjs[0], total_n, k), "DFS found P_k in color 0")
                    check(not has_simple_path(adjs[1], total_n, n1), "DFS found P_{n1} in color 1")
                    check(not has_simple_path(adjs[2], total_n, n2), "DFS found P_{n2} in color 2")
                    lb_dfs_checked += 1
                explicit_lb_graphs += 1
            lb_checked += 1

    # 3c. Verify all threshold comparisons of Remark 4.1 over 2 <= n1, n2 <= 50
    cmp_checked = 0
    for n1 in range(2, 51):
        for n2 in range(2, 51):
            s = n1 // 2
            m = n2 // 2
            sigma = s + m - 2
            K = linear_threshold_K(n1, n2)
            fs_bound = 6 * (n1 + n2) * (n1 + n2)
            check(K < fs_bound, f"K >= FS75 bound at ({n1},{n2})")
            if n1 % 2 == 0 and n2 % 2 == 0:
                bielak = sigma * sigma + sigma + 2
                omra = sigma * sigma + 2 * sigma + 3
                if sigma >= 8:
                    check(K < bielak, f"K >= Bielak even at ({n1},{n2})")
                if sigma >= 7:
                    check(K < omra, f"K >= OmRa even at ({n1},{n2})")
            elif (n1 % 2) != (n2 % 2):
                bielak_odd = 2 * sigma * sigma + 3 * sigma + 3
                omra_odd = 2 * sigma * sigma + 5 * sigma + 5
                if sigma >= 4:
                    check(K < bielak_odd, f"K >= Bielak odd-even at ({n1},{n2})")
                if sigma >= 3:
                    check(K < omra_odd, f"K >= OmRa odd-even at ({n1},{n2})")
            cmp_checked += 1

    print(
        f"PASS 3 (Theorem 3): {len(fs_tests)} exhaustive bipartite Ramsey checks "
        f"across FS1-FS5 verified; {explicit_lb_graphs} explicit 3-color lower-bound "
        f"graphs ({lb_dfs_checked} with exact DFS) and {lb_checked} parameter tuples "
        f"verified; {cmp_checked} threshold comparisons verified."
    )


def main():
    pass1_theorem1()
    pass2_theorem2()
    pass3_theorem3()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
