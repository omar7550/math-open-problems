"""Exact verification suite for cut complexes of rectangular grid graphs.

Verifies the refutation of Conjecture 5.9 of Bayer et al. (SIAM J. Discrete
Math. 39(2), 2025), the complete classification of shellability at k = mn - 3,
the 3-cut classification, f-vector, and 5-step elementary simplicial collapse
to T_8 for all 4 <= m <= n <= 8 with (m, n) != (4, 4), exact integer Smith
Normal Form homology over Z for small grids, and the k = 11 1-link boundary on
G(3, 5) and G(4, 4).

Uses exact integer arithmetic only (no floats, no assertions, stdlib itertools
only).
"""

import itertools


def require(cond, msg):
    if not cond:
        raise RuntimeError("VERIFICATION FAILED: " + msg)


def grid_adj(m, n):
    total = m * n
    adj = [set() for _ in range(total)]
    for r in range(m):
        for c in range(n):
            u = r * n + c
            if r + 1 < m:
                v = (r + 1) * n + c
                adj[u].add(v)
                adj[v].add(u)
            if c + 1 < n:
                v = r * n + (c + 1)
                adj[u].add(v)
                adj[v].add(u)
    return adj


def is_connected_subset(adj, vertices):
    if len(vertices) <= 1:
        return True
    start = min(vertices)
    visited = {start}
    queue = [start]
    head = 0
    while head < len(queue):
        u = queue[head]
        head += 1
        for w in adj[u]:
            if w in vertices and w not in visited:
                visited.add(w)
                queue.append(w)
    return len(visited) == len(vertices)


def is_2connected_subset(adj, vertices):
    if len(vertices) < 3:
        return False
    if not is_connected_subset(adj, vertices):
        return False
    for v in vertices:
        if not is_connected_subset(adj, vertices - {v}):
            return False
    return True


def is_cut_in_subset(adj, vertices, cut):
    rem = vertices - cut
    if len(rem) <= 1:
        return False
    return not is_connected_subset(adj, rem)


def graph_components(vertices, edges):
    g = {v: set() for v in vertices}
    for a, b in edges:
        g[a].add(b)
        g[b].add(a)
    comps = []
    seen = set()
    for v in sorted(vertices):
        if v not in seen:
            comp = set()
            queue = [v]
            seen.add(v)
            head = 0
            while head < len(queue):
                u = queue[head]
                head += 1
                comp.add(u)
                for w in g[u]:
                    if w not in seen:
                        seen.add(w)
                        queue.append(w)
            comps.append(comp)
    return comps


def build_theorem1_witness(m, n, k):
    """Return structural witness data for G' = G(m, n) - F of order s = k + 2."""
    s = k + 2

    def idx(r, c):
        return r * n + c

    if m == 3:
        c, r = divmod(s, 3)
        if r == 0:
            vset = {idx(row, col) for row in range(3) for col in range(n - c, n)}
            left = {idx(row, col) for row in range(3) for col in range(n - c, n - c + 2)}
            right = vset - left
            matching = [(idx(row, n - c + 1), idx(row, n - c + 2)) for row in range(3)]
            el = {idx(0, n - c + 1), idx(1, n - c)}
            er = {idx(0, n - 2), idx(1, n - 1)}
            return ("two_half", vset, left, right, matching, el, er)
        if r == 2:
            vset = {idx(row, col) for row in range(3) for col in range(n - c, n)}
            vset.add(idx(0, n - c - 1))
            vset.add(idx(1, n - c - 1))
            right = {idx(row, col) for row in range(3) for col in range(n - 2, n)}
            left = vset - right
            matching = [(idx(row, n - 3), idx(row, n - 2)) for row in range(3)]
            el = {idx(0, n - c), idx(1, n - c - 1)}
            er = {idx(0, n - 2), idx(1, n - 1)}
            return ("two_half", vset, left, right, matching, el, er)
        vset = {idx(row, col) for row in range(3) for col in range(n - c - 1, n)}
        vset.remove(idx(0, n - c - 1))
        vset.remove(idx(2, n - 1))
        right = {v for v in vset if v % n >= n - 3}
        left = vset - right
        matching = [(idx(row, n - 4), idx(row, n - 3)) for row in range(3)]
        el = {idx(1, n - c), idx(2, n - c - 1)}
        er = {idx(0, n - 2), idx(1, n - 1)}
        return ("two_half", vset, left, right, matching, el, er)

    if s == 12:
        lens = [0] * (m - 3) + [4, 4, 4]
    elif s <= 4 * n:
        b = (s + 3) // 4
        c0 = s - 3 * b
        lens = [0] * (m - 4) + [c0, b, b, b]
    else:
        q, r = divmod(s, n)
        if r == 0:
            lens = [0] * (m - q) + [n] * q
        elif r >= 2:
            lens = [0] * (m - q - 1) + [r] + [n] * q
        else:
            lens = [0] * (m - q - 1) + [2, n - 1] + [n] * (q - 1)

    require(len(lens) == m and sum(lens) == s, f"bad Ferrers lengths at ({m},{n},{k})")
    for row in range(m - 1):
        require(lens[row] <= lens[row + 1], f"non-monotone Ferrers at ({m},{n},{k})")
        if lens[row] > 0:
            require(lens[row] >= 2, f"row length 1 at ({m},{n},{k})")
    require(
        lens[m - 3] == lens[m - 2] == lens[m - 1] and lens[m - 1] >= 4,
        f"bottom 3 rows invalid at ({m},{n},{k})",
    )

    vset = {idx(row, col) for row in range(m) for col in range(n - lens[row], n)}
    b = lens[m - 1]
    if lens[m - 4] in (0, 2):
        left = {idx(row, col) for row in range(m - 3, m) for col in range(n - b, n - b + 2)}
        right = vset - left
        matching = [(idx(row, n - b + 1), idx(row, n - b + 2)) for row in range(m - 3, m)]
        el = {idx(m - 3, n - b + 1), idx(m - 2, n - b)}
        er = {idx(m - 2, n - 1), idx(m - 1, n - 2)}
        return ("two_half", vset, left, right, matching, el, er)

    corner = idx(m - 1, n - 1)
    er = {idx(m - 2, n - 1), idx(m - 1, n - 2)}
    r3 = er | {corner}
    l3 = vset - r3
    r0 = 0
    while lens[r0] == 0:
        r0 += 1
    c0 = n - lens[r0]
    el = {idx(r0, c0 + 1), idx(r0 + 1, c0)}
    return ("isolated_edge", vset, l3, r3, corner, el, er)


def suite1_theorem1_disconnected_links():
    total_structural = 0
    total_direct_link = 0
    for m in range(3, 9):
        n_max = 10 if m == 3 else 8
        for n in range(m, n_max + 1):
            if (m, n) in ((3, 3), (3, 4)):
                continue
            adj = grid_adj(m, n)
            ks = [10] + list(range(12, m * n - 2))
            for k in ks:
                wit = build_theorem1_witness(m, n, k)
                mode = wit[0]
                vset = wit[1]
                require(len(vset) == k + 2, f"wrong witness order at ({m},{n},{k})")
                if mode == "two_half":
                    _, _, left, right, matching, el, er = wit
                    require(left | right == vset and not (left & right), "bad L/R partition")
                    require(is_2connected_subset(adj, left), f"L not 2-connected at ({m},{n},{k})")
                    require(is_2connected_subset(adj, right), f"R not 2-connected at ({m},{n},{k})")
                    require(len(matching) == 3, "matching size != 3")
                    l_ends = {u for u, _ in matching}
                    r_ends = {v for _, v in matching}
                    require(len(l_ends) == 3 and l_ends <= left, "bad matching left endpoints")
                    require(len(r_ends) == 3 and r_ends <= right, "bad matching right endpoints")
                    for u, v in matching:
                        require(v in adj[u], "non-edge in matching")
                    require(len(el) == 2 and el <= left and is_cut_in_subset(adj, vset, el), "eL not 2-cut")
                    require(len(er) == 2 and er <= right and is_cut_in_subset(adj, vset, er), "eR not 2-cut")
                else:
                    _, _, l3, r3, corner, el, er = wit
                    require(l3 | r3 == vset and not (l3 & r3), "bad L3/R3 partition")
                    require(is_2connected_subset(adj, l3), f"L3 not 2-connected at ({m},{n},{k})")
                    require(corner in vset and (adj[corner] & vset) == er, "bad corner nbrs")
                    for u in er:
                        require(len(adj[u] & l3) >= 2, "eR vertex has < 2 neighbors in L3")
                    require(len(el) == 2 and el <= l3 and is_cut_in_subset(adj, vset, el), "eL not 2-cut")
                    require(len(er) == 2 and is_cut_in_subset(adj, vset, er), "eR not 2-cut")
                total_structural += 1

                if m <= 6 and n <= 6 and m * n <= 30:
                    edges = []
                    active = set()
                    for a, b in itertools.combinations(sorted(vset), 2):
                        if is_cut_in_subset(adj, vset, {a, b}):
                            edges.append((a, b))
                            active.add(a)
                            active.add(b)
                    comps = graph_components(active, edges)
                    require(len(comps) >= 2, f"link connected at ({m},{n},{k})")
                    if mode == "two_half":
                        for a, b in edges:
                            require(
                                (a in left and b in left) or (a in right and b in right),
                                f"crossing 2-cut at ({m},{n},{k})",
                            )
                    else:
                        require(er in comps, f"eR not isolated edge component at ({m},{n},{k})")
                    total_direct_link += 1

    print(
        f"SUITE 1 (Theorem 1 disconnected links): PASS "
        f"(structural={total_structural} triples, direct_full_link={total_direct_link} triples)"
    )


def verify_pure_shelling_order(facets):
    """Verify exact pure-shelling axiom for a sequence of pure 2-simplices."""
    require(len(facets) > 0, "empty facet list")
    seen = []
    h_vec = [0, 0, 0, 0]
    used_edges = set()
    for idx, facet in enumerate(facets):
        fset = set(facet)
        require(len(fset) == 3, "non-triangle facet")
        if idx == 0:
            h_vec[0] += 1
            seen.append(fset)
            for e in itertools.combinations(facet, 2):
                used_edges.add(e)
            continue
        codim1 = [fset & prev for prev in seen if len(fset & prev) == 2]
        require(len(codim1) >= 1, f"no codim-1 intersection at step {idx}")
        for prev in seen:
            inter = fset & prev
            if inter:
                covered = False
                for cface in codim1:
                    if inter <= cface:
                        covered = True
                        break
                require(covered, f"shelling axiom violated at step {idx}")
        restr = 0
        for e in itertools.combinations(facet, 2):
            if e in used_edges:
                restr += 1
        h_vec[restr] += 1
        seen.append(fset)
        for e in itertools.combinations(facet, 2):
            used_edges.add(e)
    return h_vec


def build_greedy_shelling(facets):
    facets_sorted = sorted(facets)
    start = facets_sorted[0]
    order = [start]
    used_v = set(start)
    used_e = set(itertools.combinations(start, 2))
    left = set(facets_sorted) - {start}
    while left:
        cands = []
        for f in sorted(left):
            shared = [e for e in itertools.combinations(f, 2) if e in used_e]
            if not shared:
                continue
            if len(shared) >= 2:
                cands.append((-len(shared), f))
            else:
                third = (set(f) - set(shared[0])).pop()
                if third not in used_v:
                    cands.append((-1, f))
        require(len(cands) > 0, "greedy shelling stuck")
        cands.sort()
        pick = cands[0][1]
        order.append(pick)
        left.remove(pick)
        used_v.update(pick)
        used_e.update(itertools.combinations(pick, 2))
    return order


def suite2_theorem2_shellings():
    expected = {
        (3, 3): (36, 36, [1, 6, 21, 8]),
        (3, 4): (53, 60, [1, 9, 32, 18]),
    }
    for (m, n), (exp_f1, exp_f2, exp_h) in expected.items():
        total = m * n
        adj = grid_adj(m, n)
        all_v = set(range(total))
        facets = [
            f
            for f in itertools.combinations(range(total), 3)
            if is_cut_in_subset(adj, all_v, set(f))
        ]
        edges = {e for f in facets for e in itertools.combinations(f, 2)}
        require(len(facets) == exp_f2 and len(edges) == exp_f1, f"f-vector mismatch at ({m},{n})")
        order = build_greedy_shelling(facets)
        require(len(order) == len(facets) and set(order) == set(facets), "shelling not a bijection")
        h_vec = verify_pure_shelling_order(order)
        require(h_vec == exp_h, f"h-vector mismatch at ({m},{n}): {h_vec} != {exp_h}")
    print(
        "SUITE 2 (Theorem 2 explicit shellings): PASS "
        "(G(3,3) k=6: 36 facets, h=(1,6,21,8); G(3,4) k=9: 60 facets, h=(1,9,32,18))"
    )


def sigma_side(length):
    if length == 4:
        return 0
    if length == 5:
        return 4
    return 3 * length - 12


def suite3_and_4_3cut_classification_and_collapse():
    grids_classified = 0
    grids_collapsed = 0
    for m in range(4, 9):
        for n in range(m, 9):
            total = m * n

            def idx(r, c):
                return r * n + c

            adj = grid_adj(m, n)
            all_v = set(range(total))
            facets = {
                f
                for f in itertools.combinations(range(total), 3)
                if is_cut_in_subset(adj, all_v, set(f))
            }

            corner_info = [
                (idx(0, 0), idx(0, 1), idx(1, 0), idx(1, 1)),
                (idx(0, n - 1), idx(0, n - 2), idx(1, n - 1), idx(1, n - 2)),
                (idx(m - 1, 0), idx(m - 1, 1), idx(m - 2, 0), idx(m - 2, 1)),
                (idx(m - 1, n - 1), idx(m - 1, n - 2), idx(m - 2, n - 1), idx(m - 2, n - 2)),
            ]
            e_set = {u for _, h, v, _ in corner_info for u in (h, v)}
            require(len(e_set) == 8, "E does not have size 8")

            t1 = {
                tuple(sorted((h, v, w)))
                for vc, h, v, _ in corner_info
                for w in range(total)
                if w not in (vc, h, v)
            }
            t1a = {t for t in t1 if set(t) <= e_set}
            t2 = {
                tuple(sorted(adj[idx(r, c)]))
                for r in range(m)
                for c in range(n)
                if len(adj[idx(r, c)]) == 3
            }
            corner_edges = [
                {idx(0, 0), idx(0, 1)},
                {idx(0, 0), idx(1, 0)},
                {idx(0, n - 1), idx(0, n - 2)},
                {idx(0, n - 1), idx(1, n - 1)},
                {idx(m - 1, 0), idx(m - 2, 0)},
                {idx(m - 1, 0), idx(m - 1, 1)},
                {idx(m - 1, n - 1), idx(m - 2, n - 1)},
                {idx(m - 1, n - 1), idx(m - 1, n - 2)},
            ]
            t3 = set()
            for ce in corner_edges:
                nb = set()
                for u in ce:
                    nb |= adj[u]
                t3.add(tuple(sorted(nb - ce)))
            corner_p3s = [
                {idx(0, 0), idx(0, 1), idx(1, 0)},
                {idx(0, n - 1), idx(0, n - 2), idx(1, n - 1)},
                {idx(m - 1, 0), idx(m - 2, 0), idx(m - 1, 1)},
                {idx(m - 1, n - 1), idx(m - 2, n - 1), idx(m - 1, n - 2)},
            ]
            t4 = set()
            for cp in corner_p3s:
                nb = set()
                for u in cp:
                    nb |= adj[u]
                t4.add(tuple(sorted(nb - cp)))

            require(len(t1) == 4 * (total - 3), "T1 size mismatch")
            require(len(t1a) == 24, "T1a size mismatch")
            require(len(t2) == 2 * (m - 2) + 2 * (n - 2), "T2 size mismatch")
            require(len(t3) == 8, "T3 size mismatch")
            require(len(t4) == 4, "T4 size mismatch")
            require(
                not (t1 & t2)
                and not (t1 & t3)
                and not (t1 & t4)
                and not (t2 & t3)
                and not (t2 & t4)
                and not (t3 & t4),
                "3-cut families not disjoint",
            )
            require(facets == (t1 | t2 | t3 | t4), f"3-cut classification mismatch at ({m},{n})")

            edges = {e for t in facets for e in itertools.combinations(t, 2)}
            verts = {v for t in facets for v in t}
            ind_55 = 1 if (m >= 5 and n >= 5) else 0
            exp_f2 = 4 * total + 2 * (m + n) - 8
            exp_f1 = 8 * total - 40 + 4 * ind_55 + 2 * sigma_side(m) + 2 * sigma_side(n)
            require(len(verts) == total, "f0 mismatch")
            require(len(edges) == exp_f1, f"f1 mismatch at ({m},{n})")
            require(len(facets) == exp_f2, f"f2 mismatch at ({m},{n})")
            grids_classified += 1

            if (m, n) == (4, 4):
                continue

            # Suite 4: Exact 5-step deterministic elementary simplicial collapse to T_8.
            tris = set(facets)
            rem_edges = set(edges)

            def collapse_pair(tri, free_edge, tag):
                require(tri in tris and free_edge in rem_edges, f"{tag} missing simplex")
                require(set(free_edge) < set(tri), f"{tag} edge not face of tri")
                owners = [x for x in tris if set(free_edge) < set(x)]
                require(owners == [tri], f"{tag} edge not free at ({m},{n})")
                tris.remove(tri)
                rem_edges.remove(free_edge)

            # Step 1: Collapse T1b \ T1b_int
            for vc, h, v, d in corner_info:
                r0, c0 = divmod(vc, n)
                _, ch = divmod(h, n)
                rv, _ = divmod(v, n)
                dr = rv - r0
                dc = ch - c0
                bad_h = set()
                for rr, cc in ((r0, c0 + 3 * dc), (r0 + dr, c0 + 2 * dc), (r0 + 2 * dr, c0)):
                    if 0 <= rr < m and 0 <= cc < n:
                        bad_h.add(idx(rr, cc))
                for w in range(total):
                    if w in e_set or w == vc or w == d:
                        continue
                    tri = tuple(sorted((h, v, w)))
                    fe = tuple(sorted((v, w))) if w in bad_h else tuple(sorted((h, w)))
                    collapse_pair(tri, fe, "step1")

            # Step 2: Collapse T4
            t4_schedule = [
                (tuple(sorted((idx(0, 2), idx(1, 1), idx(2, 0)))), tuple(sorted((idx(0, 2), idx(2, 0))))),
                (
                    tuple(sorted((idx(0, n - 3), idx(1, n - 2), idx(2, n - 1)))),
                    tuple(sorted((idx(0, n - 3), idx(2, n - 1)))),
                ),
                (
                    tuple(sorted((idx(m - 3, 0), idx(m - 2, 1), idx(m - 1, 2)))),
                    tuple(sorted((idx(m - 3, 0), idx(m - 1, 2)))),
                ),
                (
                    tuple(sorted((idx(m - 3, n - 1), idx(m - 2, n - 2), idx(m - 1, n - 3)))),
                    tuple(sorted((idx(m - 3, n - 1), idx(m - 1, n - 3)))),
                ),
            ]
            for tri, fe in t4_schedule:
                collapse_pair(tri, fe, "step2")

            # Step 3: Collapse T2
            for c in range(1, n - 1):
                tri = tuple(sorted((idx(0, c - 1), idx(0, c + 1), idx(1, c))))
                fe = (
                    tuple(sorted((idx(0, c - 1), idx(0, c + 1))))
                    if c in (1, n - 2)
                    else tuple(sorted((idx(0, c - 1), idx(1, c))))
                )
                collapse_pair(tri, fe, "step3_top")
                tri = tuple(sorted((idx(m - 1, c - 1), idx(m - 1, c + 1), idx(m - 2, c))))
                fe = (
                    tuple(sorted((idx(m - 1, c - 1), idx(m - 1, c + 1))))
                    if c in (1, n - 2)
                    else tuple(sorted((idx(m - 1, c - 1), idx(m - 2, c))))
                )
                collapse_pair(tri, fe, "step3_bot")
            for r in range(1, m - 1):
                tri = tuple(sorted((idx(r - 1, 0), idx(r + 1, 0), idx(r, 1))))
                fe = (
                    tuple(sorted((idx(r - 1, 0), idx(r + 1, 0))))
                    if r in (1, m - 2)
                    else tuple(sorted((idx(r - 1, 0), idx(r, 1))))
                )
                collapse_pair(tri, fe, "step3_left")
                tri = tuple(sorted((idx(r - 1, n - 1), idx(r + 1, n - 1), idx(r, n - 2))))
                fe = (
                    tuple(sorted((idx(r - 1, n - 1), idx(r + 1, n - 1))))
                    if r in (1, m - 2)
                    else tuple(sorted((idx(r - 1, n - 1), idx(r, n - 2))))
                )
                collapse_pair(tri, fe, "step3_right")

            # Step 4: Collapse T3
            t3_schedule = [
                (tuple(sorted((idx(1, 0), idx(1, 1), idx(0, 2)))), tuple(sorted((idx(1, 1), idx(0, 2))))),
                (tuple(sorted((idx(0, 1), idx(1, 1), idx(2, 0)))), tuple(sorted((idx(1, 1), idx(2, 0))))),
                (
                    tuple(sorted((idx(1, n - 1), idx(1, n - 2), idx(0, n - 3)))),
                    tuple(sorted((idx(1, n - 2), idx(0, n - 3)))),
                ),
                (
                    tuple(sorted((idx(0, n - 2), idx(1, n - 2), idx(2, n - 1)))),
                    tuple(sorted((idx(1, n - 2), idx(2, n - 1)))),
                ),
                (
                    tuple(sorted((idx(m - 2, 0), idx(m - 2, 1), idx(m - 1, 2)))),
                    tuple(sorted((idx(m - 2, 1), idx(m - 1, 2)))),
                ),
                (
                    tuple(sorted((idx(m - 1, 1), idx(m - 2, 1), idx(m - 3, 0)))),
                    tuple(sorted((idx(m - 2, 1), idx(m - 3, 0)))),
                ),
                (
                    tuple(sorted((idx(m - 2, n - 1), idx(m - 2, n - 2), idx(m - 1, n - 3)))),
                    tuple(sorted((idx(m - 2, n - 2), idx(m - 1, n - 3)))),
                ),
                (
                    tuple(sorted((idx(m - 1, n - 2), idx(m - 2, n - 2), idx(m - 3, n - 1)))),
                    tuple(sorted((idx(m - 2, n - 2), idx(m - 3, n - 1)))),
                ),
            ]
            for tri, fe in t3_schedule:
                collapse_pair(tri, fe, "step4")

            # Step 5: Collapse T1b_int
            for _, h, v, d in corner_info:
                collapse_pair(tuple(sorted((h, v, d))), tuple(sorted((h, d))), "step5")

            require(tris == t1a, f"residual 2-simplices != T_8 at ({m},{n})")
            t8_edges = {e for t in t1a for e in itertools.combinations(t, 2)}
            require(len(t8_edges) == 28 and t8_edges <= rem_edges, "T_8 1-skeleton != K_8")

            # Verify explicit spanning tree F_tree inside rem_edges.
            tree_edges = set()
            for _, h, v, _ in corner_info:
                tree_edges.add(tuple(sorted((h, v))))
            h_tl = corner_info[0][1]
            for c_idx in (1, 2, 3):
                tree_edges.add(tuple(sorted((h_tl, corner_info[c_idx][1]))))
            for w in range(total):
                if w in e_set:
                    continue
                found = None
                for u in sorted(e_set):
                    cand = tuple(sorted((u, w)))
                    if cand in rem_edges:
                        found = cand
                        break
                require(found is not None, f"vertex {w} detached from E after collapse")
                tree_edges.add(found)
            require(len(tree_edges) == total - 1 and tree_edges <= rem_edges, "bad spanning tree")
            comps = graph_components(all_v, tree_edges)
            require(len(comps) == 1, "F_tree does not span all vertices")

            extra_edges = len(rem_edges - t8_edges) - (total - 8)
            beta1_collapse = 3 + extra_edges
            beta1_formula = (
                3 * total
                - 2 * (m + n)
                - 25
                + 4 * ind_55
                + 2 * sigma_side(m)
                + 2 * sigma_side(n)
            )
            require(beta1_collapse == beta1_formula, f"beta1 mismatch at ({m},{n})")
            grids_collapsed += 1

    print(
        f"SUITE 3 (Theorem 3 3-cut classification & f-vector): PASS "
        f"({grids_classified} grids 4<=m<=n<=8)"
    )
    print(
        f"SUITE 4 (Theorem 3 5-step collapse to T_8 & spanning tree): PASS "
        f"({grids_collapsed} grids 4<=m<=n<=8, (m,n)!=(4,4))"
    )


def snf_invariant_factors(mat):
    """Exact integer Smith Normal Form nonzero diagonal entries."""
    a = [row[:] for row in mat]
    if not a or not a[0]:
        return []
    nrows = len(a)
    ncols = len(a[0])
    pivots = []
    r = 0
    c = 0
    while r < nrows and c < ncols:
        best = None
        for i in range(r, nrows):
            for j in range(c, ncols):
                val = abs(a[i][j])
                if val > 0 and (best is None or val < best[0]):
                    best = (val, i, j)
                    if val == 1:
                        break
            if best is not None and best[0] == 1:
                break
        if best is None:
            break
        _, bi, bj = best
        a[r], a[bi] = a[bi], a[r]
        for i in range(nrows):
            a[i][c], a[i][bj] = a[i][bj], a[i][c]
        if a[r][c] < 0:
            for j in range(c, ncols):
                a[r][j] = -a[r][j]
        while True:
            changed = False
            piv = a[r][c]
            for i in range(r + 1, nrows):
                if a[i][c] != 0:
                    q = a[i][c] // piv
                    for j in range(c, ncols):
                        a[i][j] -= q * a[r][j]
                    if a[i][c] != 0:
                        a[r], a[i] = a[i], a[r]
                        if a[r][c] < 0:
                            for j in range(c, ncols):
                                a[r][j] = -a[r][j]
                        changed = True
                        break
            if changed:
                continue
            piv = a[r][c]
            for j in range(c + 1, ncols):
                if a[r][j] != 0:
                    q = a[r][j] // piv
                    for i in range(r, nrows):
                        a[i][j] -= q * a[i][c]
                    if a[r][j] != 0:
                        for i in range(nrows):
                            a[i][c], a[i][j] = a[i][j], a[i][c]
                        if a[r][c] < 0:
                            for jj in range(c, ncols):
                                a[r][jj] = -a[r][jj]
                        changed = True
                        break
            if not changed:
                piv = a[r][c]
                bad_row = None
                if piv > 1:
                    for i in range(r + 1, nrows):
                        for j in range(c + 1, ncols):
                            if a[i][j] % piv != 0:
                                bad_row = i
                                break
                        if bad_row is not None:
                            break
                if bad_row is not None:
                    for j in range(c, ncols):
                        a[r][j] += a[bad_row][j]
                    continue
                break
        pivots.append(a[r][c])
        r += 1
        c += 1
    return pivots


def suite5_exact_integer_snf_homology():
    targets = [
        (3, 3, (9, 36, 36), (0, 0, 8)),
        (3, 4, (12, 53, 60), (0, 0, 18)),
        (3, 5, (15, 86, 83), (0, 6, 17)),
        (3, 6, (18, 113, 106), (0, 9, 19)),
        (4, 4, (16, 88, 72), (0, 8, 7)),
        (4, 5, (20, 128, 90), (0, 25, 6)),
    ]
    for m, n, exp_f, exp_b in targets:
        total = m * n
        adj = grid_adj(m, n)
        all_v = set(range(total))
        tris = sorted(
            f
            for f in itertools.combinations(range(total), 3)
            if is_cut_in_subset(adj, all_v, set(f))
        )
        edges = sorted({e for t in tris for e in itertools.combinations(t, 2)})
        verts = sorted({v for t in tris for v in t})
        require((len(verts), len(edges), len(tris)) == exp_f, f"SNF f-vector mismatch at ({m},{n})")
        v_idx = {v: i for i, v in enumerate(verts)}
        e_idx = {e: i for i, e in enumerate(edges)}
        d1 = [[0] * len(edges) for _ in range(len(verts))]
        for j, (u, v) in enumerate(edges):
            d1[v_idx[u]][j] = -1
            d1[v_idx[v]][j] = 1
        d2 = [[0] * len(tris) for _ in range(len(edges))]
        for j, (a, b, c) in enumerate(tris):
            d2[e_idx[(b, c)]][j] = 1
            d2[e_idx[(a, c)]][j] = -1
            d2[e_idx[(a, b)]][j] = 1
        inv1 = snf_invariant_factors(d1)
        inv2 = snf_invariant_factors(d2)
        require(all(x == 1 for x in inv1), f"unexpected torsion in H_0 at ({m},{n})")
        require(all(x == 1 for x in inv2), f"unexpected torsion in H_1 at ({m},{n})")
        r1 = len(inv1)
        r2 = len(inv2)
        b0 = len(verts) - r1 - 1
        b1 = (len(edges) - r1) - r2
        b2 = len(tris) - r2
        require((b0, b1, b2) == exp_b, f"SNF Betti mismatch at ({m},{n}): {(b0, b1, b2)}")

    # Also verify G(4, 4) collapses T1b \ T1b_int and T2 cleanly to the 40-triangle core.
    m, n = 4, 4
    total = 16
    adj = grid_adj(4, 4)
    all_v = set(range(16))
    tris = {
        f
        for f in itertools.combinations(range(16), 3)
        if is_cut_in_subset(adj, all_v, set(f))
    }
    rem_edges = {e for t in tris for e in itertools.combinations(t, 2)}
    while True:
        owners_map = {}
        for t in tris:
            for e in itertools.combinations(t, 2):
                owners_map.setdefault(e, []).append(t)
        picked = None
        for e in sorted(owners_map):
            if len(owners_map[e]) == 1:
                picked = (owners_map[e][0], e)
                break
        if picked is None:
            break
        tris.remove(picked[0])
        rem_edges.remove(picked[1])
    require(len(tris) == 40, f"G(4,4) irreducible core size != 40: {len(tris)}")
    def idx4(r, c):
        return r * 4 + c
    c4_info = [
        (idx4(0, 0), idx4(0, 1), idx4(1, 0), idx4(1, 1)),
        (idx4(0, 3), idx4(0, 2), idx4(1, 3), idx4(1, 2)),
        (idx4(3, 0), idx4(3, 1), idx4(2, 0), idx4(2, 1)),
        (idx4(3, 3), idx4(3, 2), idx4(2, 3), idx4(2, 2)),
    ]
    e4 = {u for _, h, v, _ in c4_info for u in (h, v)}
    t1a_4 = {tuple(sorted((h, v, w))) for _, h, v, _ in c4_info for w in e4 if w not in (h, v)}
    t1b_int_4 = {tuple(sorted((h, v, d))) for _, h, v, d in c4_info}
    t3_4 = set()
    for ce in (
        {idx4(0, 0), idx4(0, 1)},
        {idx4(0, 0), idx4(1, 0)},
        {idx4(0, 3), idx4(0, 2)},
        {idx4(0, 3), idx4(1, 3)},
        {idx4(3, 0), idx4(2, 0)},
        {idx4(3, 0), idx4(3, 1)},
        {idx4(3, 3), idx4(2, 3)},
        {idx4(3, 3), idx4(3, 2)},
    ):
        nb = set()
        for u in ce:
            nb |= adj[u]
        t3_4.add(tuple(sorted(nb - ce)))
    t4_4 = set()
    for cp in (
        {idx4(0, 0), idx4(0, 1), idx4(1, 0)},
        {idx4(0, 3), idx4(0, 2), idx4(1, 3)},
        {idx4(3, 0), idx4(2, 0), idx4(3, 1)},
        {idx4(3, 3), idx4(2, 3), idx4(3, 2)},
    ):
        nb = set()
        for u in cp:
            nb |= adj[u]
        t4_4.add(tuple(sorted(nb - cp)))
    expected_core_4 = t1a_4 | t1b_int_4 | t3_4 | t4_4
    require(tris == expected_core_4, "G(4,4) irreducible core != T1a U T1b_int U T3 U T4")

    print(
        "SUITE 5 (Exact Z-homology via SNF): PASS "
        "(6 torsion-free grids: G(3,3)..G(3,6), G(4,4) [core=40 tris], G(4,5))"
    )


def suite6_k11_boundary_diagnostic():
    """Verify that no induced 13-vertex subgraph of G(3,5) or G(4,4) has disconnected Delta_11."""
    checked = 0
    for m, n in ((3, 5), (4, 4)):
        total = m * n
        adj = grid_adj(m, n)
        for sub in itertools.combinations(range(total), 13):
            vset = set(sub)
            edges = []
            active = set()
            for a, b in itertools.combinations(sub, 2):
                if is_cut_in_subset(adj, vset, {a, b}):
                    edges.append((a, b))
                    active.add(a)
                    active.add(b)
            if edges:
                comps = graph_components(active, edges)
                require(len(comps) == 1, f"found disconnected Delta_11 subgraph in G({m},{n})")
            checked += 1
    print(
        f"SUITE 6 (k=11 1-link boundary on G(3,5) & G(4,4)): PASS "
        f"(0 disconnected 13-vertex induced subgraphs across {checked} subsets)"
    )


def main():
    suite1_theorem1_disconnected_links()
    suite2_theorem2_shellings()
    suite3_and_4_3cut_classification_and_collapse()
    suite5_exact_integer_snf_homology()
    suite6_k11_boundary_diagnostic()
    print("ALL 6 VERIFICATION SUITES PASSED.")


if __name__ == "__main__":
    main()
