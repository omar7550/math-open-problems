"""Exact integer verification suite for the Erdős #614 induced-degree Turán paper.

Zero floats, zero true-division operators, zero assert statements, stdlib only.
"""

from itertools import combinations
import sys


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def r_param(m):
    if m % 2 == 0:
        return m // 2
    return (m + 1) // 3


def is_bipartite_and_girth(n, adj):
    color = [-1] * n
    for start in range(n):
        if color[start] != -1:
            continue
        color[start] = 0
        queue = [start]
        head = 0
        while head < len(queue):
            u = queue[head]
            head += 1
            for v in adj[u]:
                if color[v] == -1:
                    color[v] = 1 - color[u]
                    queue.append(v)
                elif color[v] == color[u]:
                    return False, 0
    best = n + 1
    for start in range(n):
        dist = [-1] * n
        parent = [-1] * n
        dist[start] = 0
        queue = [start]
        head = 0
        while head < len(queue):
            u = queue[head]
            head += 1
            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    parent[v] = u
                    queue.append(v)
                elif parent[u] != v:
                    cyc = dist[u] + dist[v] + 1
                    if cyc < best:
                        best = cyc
    if best == n + 1:
        best = 0
    return True, best


def build_theta(a, b, c):
    # Two pole vertices 0 and 1 connected by three internally disjoint paths of lengths a, b, c.
    n = 2 + (a - 1) + (b - 1) + (c - 1)
    adj = [[] for _ in range(n)]
    nxt = 2
    for length in (a, b, c):
        prev = 0
        for _ in range(length - 1):
            cur = nxt
            nxt += 1
            adj[prev].append(cur)
            adj[cur].append(prev)
            prev = cur
        adj[prev].append(1)
        adj[1].append(prev)
    return n, adj


def check_complement_equivalence():
    """Check f(n, k) = C(n, 2) - ex(n, F_{k+2}) exhaustively for n in {3, 4, 5, 6}."""
    results = []
    for n in (3, 4, 5, 6):
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        num_e = len(edges)
        full_mask = (1 << num_e) - 1
        # Precompute vertex-incident edge bitmasks for each k+2 subset.
        sub_edge_masks = {}
        for m in range(3, n + 1):
            m_data = []
            for subset in combinations(range(n), m):
                s_set = set(subset)
                v_masks = []
                for v in subset:
                    vm = 0
                    for idx, (u1, u2) in enumerate(edges):
                        if (u1 == v and u2 in s_set) or (u2 == v and u1 in s_set):
                            vm |= 1 << idx
                    v_masks.append(vm)
                m_data.append(tuple(v_masks))
            sub_edge_masks[m] = m_data

        best_f = {k: num_e + 1 for k in range(1, n - 1)}
        best_ex = {k: -1 for k in range(1, n - 1)}
        for g_mask in range(1 << num_e):
            g_edges = g_mask.bit_count()
            h_mask = full_mask ^ g_mask
            h_edges = num_e - g_edges
            for k in range(1, n - 1):
                m = k + 2
                # Direct definition of f(n, k): every m-subset S has Delta(G[S]) >= k.
                ok_g = True
                for v_masks in sub_edge_masks[m]:
                    has_high = False
                    for vm in v_masks:
                        if (g_mask & vm).bit_count() >= k:
                            has_high = True
                            break
                    if not has_high:
                        ok_g = False
                        break
                # Complement characterization: H has no m-subset S with delta(H[S]) >= 2.
                ok_h = True
                for v_masks in sub_edge_masks[m]:
                    all_ge2 = True
                    for vm in v_masks:
                        if (h_mask & vm).bit_count() < 2:
                            all_ge2 = False
                            break
                    if all_ge2:
                        ok_h = False
                        break
                require(
                    ok_g == ok_h,
                    f"Complement mismatch at n={n}, k={k}, g_mask={g_mask}",
                )
                if ok_g and g_edges < best_f[k]:
                    best_f[k] = g_edges
                if ok_h and h_edges > best_ex[k]:
                    best_ex[k] = h_edges

        for k in range(1, n - 1):
            require(
                best_f[k] + best_ex[k] == num_e,
                f"Sum identity failed at n={n}, k={k}",
            )
            results.append((n, k, best_f[k], best_ex[k]))
    return results


def check_bipartite_girth_threshold():
    """Verify Theorem 1 witnesses for m in [4, 40] and exhaustive check for m in [4, 7]."""
    for m in range(4, 41):
        r = r_param(m)
        if m % 2 == 0:
            adj = [[(i - 1) % m, (i + 1) % m] for i in range(m)]
            order = m
        else:
            rem = m % 6
            if rem == 5:
                q = (m + 1) // 6
                order, adj = build_theta(2 * q, 2 * q, 2 * q)
            elif rem == 1:
                q = (m - 1) // 6
                order, adj = build_theta(2 * q, 2 * q, 2 * q + 2)
            else:
                q = (m - 3) // 6
                order, adj = build_theta(2 * q, 2 * q + 2, 2 * q + 2)
        require(order == m, f"Witness order mismatch at m={m}: got {order}")
        min_deg = min(len(nbrs) for nbrs in adj)
        require(min_deg >= 2, f"Witness min degree < 2 at m={m}")
        bip, girth = is_bipartite_and_girth(order, adj)
        require(bip, f"Witness not bipartite at m={m}")
        require(
            girth == 2 * r,
            f"Witness girth mismatch at m={m}: got {girth}, expected {2 * r}",
        )

    # Exhaustive check over all bipartite graphs with delta >= 2 on m in {4, 5, 6, 7} vertices.
    exhaust_max = {}
    for m in (4, 5, 6, 7):
        max_g = 0
        for a in range(2, m // 2 + 1):
            b = m - a
            pairs = [(i, a + j) for i in range(a) for j in range(b)]
            num_p = len(pairs)
            for mask in range(1 << num_p):
                deg = [0] * m
                for idx, (u, v) in enumerate(pairs):
                    if (mask >> idx) & 1:
                        deg[u] += 1
                        deg[v] += 1
                if min(deg) < 2:
                    continue
                adj = [[] for _ in range(m)]
                for idx, (u, v) in enumerate(pairs):
                    if (mask >> idx) & 1:
                        adj[u].append(v)
                        adj[v].append(u)
                bip, girth = is_bipartite_and_girth(m, adj)
                require(bip, f"Unexpected non-bipartite graph at m={m}")
                if girth > max_g:
                    max_g = girth
        require(
            max_g == 2 * r_param(m),
            f"Exhaustive bipartite girth mismatch at m={m}: got {max_g}",
        )
        exhaust_max[m] = max_g
    return exhaust_max


def check_lca_recursion_algebra():
    """Verify selected exact integer inequalities in Theorem 2 for all m in [4, 60]."""
    checked_pairs = 0
    for m in range(4, 61):
        r = r_param(m)
        D = [1]
        for h in range(1, r):
            K_h = 2 * D[h - 1]
            D_h = (8 * m) ** h
            # Case B: D_h / (2 * K_h) == 2 * m  <==>  D_h == 4 * m * K_h
            # Compares closed-form D_h = (8*m)^h against recursive 4*m*K_h.
            require(D_h == 4 * m * K_h, f"Case B closed-form identity failed at m={m}, h={h}")
            # Case A: 2/D_h + 1/K_h < 1/D_{h-1}  <==>  (2*K_h + D_h)*D_{h-1} < D_h*K_h
            require(
                (2 * K_h + D_h) * D[h - 1] < D_h * K_h,
                f"Case A inequality failed at m={m}, h={h}",
            )
            D.append(D_h)

            if m % 2 == 0:
                ell = m // 2
                t = ell - h
                require(t >= 1, f"Even t < 1 at m={m}, h={h}")
                require(t + 1 < 2 * m + 1, f"Even forbidden count too large at m={m}, h={h}")
                require(2 * h + 2 * t == m, f"Even cycle length mismatch at m={m}, h={h}")
            else:
                if h % 2 == 1:
                    rem = m - (3 * h + 2)
                    require(rem >= 0 and rem % 2 == 0, f"Odd-h parity failed at m={m}, h={h}")
                    t = rem // 2
                    require(t + 4 < 2 * m + 1, f"Odd-h forbidden count too large at m={m}, h={h}")
                    require(3 * h + 2 + 2 * t == m, f"Odd-h order mismatch at m={m}, h={h}")
                else:
                    rem = m - (3 * h + 3)
                    require(rem >= 0 and rem % 2 == 0, f"Even-h parity failed at m={m}, h={h}")
                    t = rem // 2
                    require(t + 4 < 2 * m + 1, f"Even-h forbidden count too large at m={m}, h={h}")
                    require(3 * h + 3 + 2 * t == m, f"Even-h order mismatch at m={m}, h={h}")
            checked_pairs += 1
        # Layer-growth threshold inequalities at delta0 = 6 * D_m:
        D_m = D[r - 1]
        delta0 = 6 * D_m
        # delta0 - 3*D_m >= delta0/2  <==>  2*(delta0 - 3*D_m) >= delta0
        require(2 * (delta0 - 3 * D_m) >= delta0, f"Layer-growth threshold failed at m={m}")
        # Growth ratio delta0 / (2*D_m) == 3 >= 1:
        require(delta0 == 3 * (2 * D_m), f"Layer-growth ratio check failed at m={m}")
        # 2 * (2*D_m)^(1 - 1/r) < 4*D_m  <==>  2^r * (2*D_m)^(r-1) < (4*D_m)^r
        require(
            (2 ** r) * ((2 * D_m) ** (r - 1)) < (4 * D_m) ** r,
            f"Final constant comparison failed at m={m}",
        )
        require(4 * D_m < 12 * D_m, f"Final bound comparison failed at m={m}")
    return checked_pairs


def check_furedi_and_k3_cubic():
    """Verify Füredi bipartite K_{2,3}-free graph for p in {3,5,7,11,13,17} and cubic upper bound."""
    furedi_rows = []
    for p in (3, 5, 7, 11, 13, 17):
        half = (p - 1) // 2
        reps = [(x, y) for x in range(p) for y in range(1, half + 1)]
        side = len(reps)
        require(side == p * half, f"Part size mismatch at p={p}")
        adj_a = []
        edge_count = 0
        for x, y in reps:
            mask = 0
            for idx, (a, b) in enumerate(reps):
                val = (x * a + y * b) % p
                if val == 1 or val == p - 1:
                    mask |= 1 << idx
                    edge_count += 1
            adj_a.append(mask)
        expected_edges = half * (p * p - p + 1)
        require(
            edge_count == expected_edges,
            f"Füredi edge count mismatch at p={p}: got {edge_count}, expected {expected_edges}",
        )
        # Verify symmetry of biadjacency matrix (so checking pairs in A covers pairs in B too).
        for i in range(side):
            for j in range(i + 1, side):
                require(
                    ((adj_a[i] >> j) & 1) == ((adj_a[j] >> i) & 1),
                    f"Biadjacency matrix asymmetry at p={p}, i={i}, j={j}",
                )
        # Verify max codegree between any two distinct vertices in A (and by symmetry B) is <= 2.
        max_codeg = 0
        for i in range(side):
            mi = adj_a[i]
            for j in range(i + 1, side):
                cd = (mi & adj_a[j]).bit_count()
                if cd > max_codeg:
                    max_codeg = cd
        require(max_codeg == 2, f"Füredi max codegree != 2 at p={p}: got {max_codeg}")
        furedi_rows.append((p, 2 * side, edge_count, max_codeg))

    # Verify integer cubic inequality for Theorem 3A:
    # For all n in [1, 500], the least integer e strictly exceeding (n^(3/2) + n) / 2
    # strictly violates 8*e^3 <= 2*e*n^3 + 2*n^4 + 2*e*n^2.
    for n in range(1, 501):
        # Compute floor(sqrt(n^3)) via exact integer isqrt (stdlib math.isqrt).
        # Implementing exact integer sqrt without importing math keeps imports minimal.
        target = n * n * n
        lo = 1
        hi = target
        while lo <= hi:
            mid = (lo + hi) // 2
            if mid * mid <= target:
                lo = mid + 1
            else:
                hi = mid - 1
        s = hi  # floor(n^(3/2))
        require(s * s <= target and (s + 1) * (s + 1) > target, f"isqrt failed at n={n}")
        # e_min = least integer > (n^(3/2) + n) / 2.
        # Note (s + n) // 2 <= (n^(3/2) + n) / 2 < ((s + 1) + n + 1) // 2.
        cand = (s + n) // 2
        while (2 * cand - n) <= 0 or (2 * cand - n) * (2 * cand - n) <= target:
            cand += 1
        e_min = cand
        lhs = 8 * e_min * e_min * e_min
        rhs = 2 * e_min * n * n * n + 2 * n * n * n * n + 2 * e_min * n * n
        require(lhs > rhs, f"Cubic bound failed at n={n}, e_min={e_min}")
    return furedi_rows


def has_f7_subgraph(n, adj_masks):
    """Return True iff the graph on n vertices contains a 7-vertex subgraph with delta >= 2."""
    if n < 7:
        return False
    for subset in combinations(range(n), 7):
        s_mask = 0
        for v in subset:
            s_mask |= 1 << v
        ok = True
        for v in subset:
            if (adj_masks[v] & s_mask).bit_count() < 2:
                ok = False
                break
        if ok:
            return True
    return False


def check_k23_component_lemma():
    """Exhaustively verify the K_{2,3}-Component Lemma for F_7."""
    # Part 1: Any two copies of K_{2,3} sharing s in {1, 2, 3} vertices contain an F_7 subgraph.
    checked_pairs = 0
    # K_1 has A_1 = {0, 1}, B_1 = {2, 3, 4}.
    k1_edges = [(a, b) for a in (0, 1) for b in (2, 3, 4)]
    for s in (1, 2, 3):
        n = 10 - s
        # Choose which s vertices of K_1 are shared, and which roles in K_2 (A_2 size 2, B_2 size 3) they take.
        for shared_k1 in combinations(range(5), s):
            for k2_a_in_shared in range(max(0, s - 3), min(2, s) + 1):
                for a_shared in combinations(shared_k1, k2_a_in_shared):
                    a_set = set(a_shared)
                    b_shared = [v for v in shared_k1 if v not in a_set]
                    nxt = 5
                    a2 = list(a_shared)
                    while len(a2) < 2:
                        a2.append(nxt)
                        nxt += 1
                    b2 = list(b_shared)
                    while len(b2) < 3:
                        b2.append(nxt)
                        nxt += 1
                    require(nxt == n, "Vertex count mismatch in K_{2,3} overlap test")
                    adj = [0] * n
                    for u, v in k1_edges:
                        adj[u] |= 1 << v
                        adj[v] |= 1 << u
                    for u in a2:
                        for v in b2:
                            adj[u] |= 1 << v
                            adj[v] |= 1 << u
                    require(
                        has_f7_subgraph(n, adj),
                        f"Missing F_7 in K_{{2,3}} pair overlap s={s}, shared={shared_k1}, a={a_shared}",
                    )
                    checked_pairs += 1

    # Part 2: Every 6-vertex union U = K_1 U K_2 (s = 4) extended by any K_3 sharing t in {1, 2, 3, 4} vertices.
    checked_triples = 0
    u_graphs = set()
    for shared_k1 in combinations(range(5), 4):
        for k2_a_in_shared in (1, 2):
            for a_shared in combinations(shared_k1, k2_a_in_shared):
                a_set = set(a_shared)
                b_shared = [v for v in shared_k1 if v not in a_set]
                a2 = list(a_shared) + ([5] if len(a_shared) == 1 else [])
                b2 = list(b_shared) + ([5] if len(b_shared) == 2 else [])
                adj = [0] * 6
                for u, v in k1_edges:
                    adj[u] |= 1 << v
                    adj[v] |= 1 << u
                for u in a2:
                    for v in b2:
                        adj[u] |= 1 << v
                        adj[v] |= 1 << u
                u_graphs.add(tuple(adj))

    for u_adj in sorted(u_graphs):
        for t in (1, 2, 3, 4):
            n = 11 - t
            for shared_u in combinations(range(6), t):
                for k3_a_in_shared in range(max(0, t - 3), min(2, t) + 1):
                    for a_shared in combinations(shared_u, k3_a_in_shared):
                        a_set = set(a_shared)
                        b_shared = [v for v in shared_u if v not in a_set]
                        nxt = 6
                        a3 = list(a_shared)
                        while len(a3) < 2:
                            a3.append(nxt)
                            nxt += 1
                        b3 = list(b_shared)
                        while len(b3) < 3:
                            b3.append(nxt)
                            nxt += 1
                        adj = list(u_adj) + [0] * (n - 6)
                        for u in a3:
                            for v in b3:
                                adj[u] |= 1 << v
                                adj[v] |= 1 << u
                        require(
                            has_f7_subgraph(n, adj),
                            f"Missing F_7 in triple overlap t={t}",
                        )
                        checked_triples += 1
    return checked_pairs, len(u_graphs), checked_triples


def check_heawood_box_k2():
    """Verify I(PG(2, 2)) [] K_2: 28 vertices, 56 edges, every edge in a C_4, and 100% F_7-free."""
    # Construct points and lines of PG(2, 2) = Fano plane (nonzero vectors in F_2^3).
    vecs = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1) if (x, y, z) != (0, 0, 0)]
    require(len(vecs) == 7, "Fano plane must have 7 points")
    # Heawood graph G* on 14 vertices: 0..6 points, 7..13 lines.
    g_adj = [[] for _ in range(14)]
    for i, p in enumerate(vecs):
        for j, l in enumerate(vecs):
            if (p[0] * l[0] + p[1] * l[1] + p[2] * l[2]) % 2 == 0:
                g_adj[i].append(7 + j)
                g_adj[7 + j].append(i)
    bip_g, girth_g = is_bipartite_and_girth(14, g_adj)
    require(bip_g and girth_g == 6, f"Heawood graph failed girth-6 check: bip={bip_g}, girth={girth_g}")

    # Form H = G* [] K_2 on 28 vertices: copy 1 is 0..13, copy 2 is 14..27.
    h_adj = [0] * 28
    h_adj_list = [[] for _ in range(28)]
    edges = []
    for u in range(14):
        for v in g_adj[u]:
            if u < v:
                for offset in (0, 14):
                    a, b = u + offset, v + offset
                    h_adj[a] |= 1 << b
                    h_adj[b] |= 1 << a
                    h_adj_list[a].append(b)
                    h_adj_list[b].append(a)
                    edges.append((a, b))
        # Matching edge u -- u+14
        a, b = u, u + 14
        h_adj[a] |= 1 << b
        h_adj[b] |= 1 << a
        h_adj_list[a].append(b)
        h_adj_list[b].append(a)
        edges.append((a, b))

    require(len(edges) == 56, f"Expected 56 edges in Heawood [] K_2, got {len(edges)}")
    bip_h, girth_h = is_bipartite_and_girth(28, h_adj_list)
    require(bip_h and girth_h == 4, f"Heawood [] K_2 bipartiteness/girth mismatch: {bip_h}, {girth_h}")

    # Verify every single edge lies in at least one 4-cycle.
    for u, v in edges:
        in_c4 = False
        for nu in h_adj_list[u]:
            if nu == v:
                continue
            for nv in h_adj_list[v]:
                if nv == u or nv == nu:
                    continue
                if (h_adj[nu] >> nv) & 1:
                    in_c4 = True
                    break
            if in_c4:
                break
        require(in_c4, f"Edge {(u, v)} not in a C_4")

    # Exhaustively verify via exact backtracking (with sound degree-feasibility pruning and
    # no symmetry assumptions) that none of the C(28, 7) = 1,184,040 seven-vertex subsets
    # induces a subgraph of minimum degree at least 2.
    f7_found = False

    def search(start_idx, chosen_mask, chosen_count, chosen_list):
        nonlocal f7_found
        if f7_found:
            return
        if chosen_count == 7:
            for v in chosen_list:
                if (h_adj[v] & chosen_mask).bit_count() < 2:
                    return
            f7_found = True
            return
        rem_slots = 7 - chosen_count
        avail_mask = ((1 << 28) - 1) ^ ((1 << start_idx) - 1)
        # Every already-chosen vertex v must have (deg in chosen) + (possible future neighbors) >= 2
        # and (deg in chosen) + rem_slots >= 2.
        for v in chosen_list:
            cur_d = (h_adj[v] & chosen_mask).bit_count()
            if cur_d >= 2:
                continue
            need = 2 - cur_d
            if need > rem_slots:
                return
            if (h_adj[v] & avail_mask).bit_count() < need:
                return
        max_next = 28 - rem_slots
        for nxt in range(start_idx, max_next + 1):
            # Quick necessary check for nxt itself: must be able to reach degree >= 2
            cur_d = (h_adj[nxt] & chosen_mask).bit_count()
            fut_mask = ((1 << 28) - 1) ^ ((1 << (nxt + 1)) - 1)
            if cur_d + min(rem_slots - 1, (h_adj[nxt] & fut_mask).bit_count()) < 2:
                continue
            chosen_list.append(nxt)
            search(nxt + 1, chosen_mask | (1 << nxt), chosen_count + 1, chosen_list)
            chosen_list.pop()
            if f7_found:
                return

    search(0, 0, 0, [])
    require(not f7_found, "Found unexpected F_7 subgraph in Heawood [] K_2")
    return 28, len(edges)


def check_luw_parity_oscillations():
    """Verify exact LUW95 exponent denominator d(r(2*ell + 1)) for ell in [3, 300]."""
    jump_count = 0
    tie_count = 0
    for ell in range(3, 301):
        s = r_param(2 * ell + 1)
        kappa = 2 * s - 3
        require(kappa >= 1 and kappa % 2 == 1, f"Invalid LUW kappa at ell={ell}")
        t = (kappa + 2) // 4
        d = kappa - t + 1
        eps = 0 if (s % 2 == 1) else 1
        require(2 * d == 3 * s - 3 + eps, f"LUW denominator identity failed at ell={ell}")
        if ell % 3 != 2:
            require(d == ell - 1, f"Expected d = ell - 1 at ell={ell}, got {d}")
            # Strictly beats both adjacent even exponents 1/ell and 1/(ell + 1):
            require(d < ell and d < ell + 1, f"Strict jump failed at ell={ell}")
            jump_count += 1
        else:
            require(d == ell, f"Expected d = ell at ell={ell}, got {d}")
            tie_count += 1
    return jump_count, tie_count


def main():
    comp = check_complement_equivalence()
    exhaust_max = check_bipartite_girth_threshold()
    lca_pairs = check_lca_recursion_algebra()
    furedi_rows = check_furedi_and_k3_cubic()
    k23_pairs, u_count, k23_triples = check_k23_component_lemma()
    hb_v, hb_e = check_heawood_box_k2()
    jumps, ties = check_luw_parity_oscillations()

    print("CHECK 1 (Proposition 1 complement equivalence, n=3..6): PASS")
    for n, k, fk, exk in comp:
        print(f"  n={n}, k={k} (m={k+2}): f(n,k)={fk}, ex(n,F_m)={exk}, sum={fk+exk}")
    print(
        f"CHECK 2 (Theorem 1 bipartite girth threshold, witnesses m=4..40 & exhaustive m=4..7): PASS "
        f"(exhaustive max girths: {exhaust_max})"
    )
    print(
        f"CHECK 3 (Theorem 2 LCA-recursion & layer-growth exact integer algebra, m=4..60, {lca_pairs} pairs): PASS"
    )
    print("CHECK 4 (Theorem 3 Part 1 Füredi bipartite K_{2,3}-free & exact cubic bound n=1..500): PASS")
    for p, v, e, cd in furedi_rows:
        print(f"  p={p}: n={v}, e={e}, max_codeg={cd}")
    print(
        f"CHECK 5 (Lemma 3.1 K_{{2,3}}-Component Lemma for F_7: "
        f"{k23_pairs} pair overlaps, {u_count} 6-vertex unions, {k23_triples} triple overlaps, 0 counterexamples): PASS"
    )
    print(
        f"CHECK 6 (Proposition 3.2 obstruction Heawood [] K_2: n={hb_v}, e={hb_e}, all edges in C_4, F_7-free): PASS"
    )
    print(
        f"CHECK 7 (Theorem 4 LUW95 exponent-denominator comparisons, ell=3..300: "
        f"{jumps} with d=ell-1 < ell [beating even benchmark], "
        f"{ties} with d=ell [matching even benchmark; f undecided]): PASS"
    )
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
