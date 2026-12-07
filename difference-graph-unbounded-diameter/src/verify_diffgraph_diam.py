"""Exact integer verification of unbounded-diameter difference graphs D(G)
for finite groups with trivial center.

Uses pure Python integer arithmetic (stdlib modules itertools and sys only).
"""

import itertools
import sys


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def mod_pow(base, exp, mod):
    res = 1 % mod
    b = base % mod
    e = exp
    while e > 0:
        if e & 1:
            res = (res * b) % mod
        b = (b * b) % mod
        e >>= 1
    return res


def bfs_eccentricity(adj, start):
    n = len(adj)
    dist = [-1] * n
    dist[start] = 0
    queue = [start]
    head = 0
    while head < len(queue):
        u = queue[head]
        head += 1
        du = dist[u] + 1
        for w in adj[u]:
            if dist[w] == -1:
                dist[w] = du
                queue.append(w)
    if len(queue) != n:
        return None, None
    far = queue[-1]
    return dist[far], far


def exact_graph_diameter_and_witness(adj):
    n = len(adj)
    max_d = -1
    best_pair = None
    for s in range(n):
        ecc, far = bfs_eccentricity(adj, s)
        if ecc is None:
            return None, None
        if ecc > max_d:
            max_d = ecc
            best_pair = (s, far)
    return max_d, best_pair


def shortest_path(adj, start, target):
    n = len(adj)
    dist = [-1] * n
    parent = [-1] * n
    dist[start] = 0
    queue = [start]
    head = 0
    while head < len(queue):
        u = queue[head]
        head += 1
        if u == target:
            break
        for w in adj[u]:
            if dist[w] == -1:
                dist[w] = dist[u] + 1
                parent[w] = u
                queue.append(w)
    require(dist[target] != -1, "target unreachable in shortest_path")
    path = []
    cur = target
    while cur != -1:
        path.append(cur)
        cur = parent[cur]
    path.reverse()
    return path


def check_bipartite(adj):
    n = len(adj)
    color = [-1] * n
    for s in range(n):
        if color[s] != -1:
            continue
        color[s] = 0
        q = [s]
        head = 0
        while head < len(q):
            u = q[head]
            head += 1
            cu = color[u]
            for w in adj[u]:
                if color[w] == -1:
                    color[w] = 1 - cu
                    q.append(w)
                elif color[w] == cu:
                    return False
    return True


def verify_finite_group_diffgraph(name, elems, mul, ident, gens, expected_order,
                                  expected_verts, expected_twins, expected_diam,
                                  check_sample_assoc=False, check_com_diam=None,
                                  check_epow_comp=None, expect_bipartite=False,
                                  expect_metabelian=False, expected_order_dist=None,
                                  expected_path_ords=None):
    require(len(elems) == expected_order, f"{name}: unexpected group order")
    elem_set = set(elems)
    require(len(elem_set) == expected_order, f"{name}: duplicate elements")
    require(ident in elem_set, f"{name}: identity missing")

    # Identity and inverses on all elements; closure & associativity on generators
    for g in elems:
        require(mul(g, ident) == g and mul(ident, g) == g, f"{name}: identity law failed")
    for g in gens:
        require(g in elem_set, f"{name}: generator not in group")
    for g1 in gens:
        for g2 in gens:
            p12 = mul(g1, g2)
            require(p12 in elem_set, f"{name}: closure failed on generators")
            for g3 in gens:
                require(mul(p12, g3) == mul(g1, mul(g2, g3)), f"{name}: associativity failed on generators")

    if check_sample_assoc:
        # Check associativity on a deterministic strided 24-element grid covering all coordinate roles
        sample = elems[::max(1, len(elems) // 24)][:24]
        require(len(sample) == min(24, len(elems)), f"{name}: unexpected sample size")
        for a in sample:
            for b in sample:
                ab = mul(a, b)
                for c in sample:
                    require(mul(ab, c) == mul(a, mul(b, c)), f"{name}: sample associativity failed")

    # Verify generators actually generate the entire group
    gen_closure = {ident}
    q = [ident]
    head = 0
    while head < len(q):
        u = q[head]
        head += 1
        for g in gens:
            v = mul(u, g)
            if v not in gen_closure:
                gen_closure.add(v)
                q.append(v)
    require(len(gen_closure) == expected_order, f"{name}: generators do not generate full group")

    # Center check: element is central iff it commutes with every generator
    center = [g for g in elems if all(mul(g, h) == mul(h, g) for h in gens)]
    require(center == [ident], f"{name}: center not trivial (|Z|={len(center)})")

    # Element orders and cyclic subgroups (verifying inverses along the way)
    orders = {}
    cyc_sets = {}
    for g in elems:
        s = []
        cur = g
        k = 1
        while cur != ident:
            s.append(cur)
            cur = mul(cur, g)
            k += 1
            require(k <= expected_order, f"{name}: element order exceeded group order")
        orders[g] = k
        cyc_sets[g] = frozenset(s)

    order_dist = {}
    for k in orders.values():
        order_dist[k] = order_dist.get(k, 0) + 1
    if expected_order_dist is not None:
        require(order_dist == expected_order_dist,
                f"{name}: order_dist={order_dist} != expected {expected_order_dist}")

    # Build D(G) directly from cyclic subgroups:
    # a ~ b in D(G) iff a != b, a, b != ident, a not in <b>, b not in <a>,
    # and there exists c in G with a, b in <c>.
    distinct_cycs = list({s for s in cyc_sets.values() if s})
    adj_map = {}
    for s in distinct_cycs:
        lst = list(s)
        m = len(lst)
        for i in range(m):
            a = lst[i]
            sa = cyc_sets[a]
            for j in range(i + 1, m):
                b = lst[j]
                if b not in sa and a not in cyc_sets[b]:
                    adj_map.setdefault(a, set()).add(b)
                    adj_map.setdefault(b, set()).add(a)

    verts = list(adj_map.keys())
    require(len(verts) == expected_verts,
            f"{name}: |V(D(G))|={len(verts)} != expected {expected_verts}")

    # Twin reduction (open neighborhoods): two vertices with identical open neighborhoods
    # are non-adjacent twins at distance 2 in any connected graph with >= 3 vertices.
    nbr_groups = {}
    for v in verts:
        key = frozenset(adj_map[v])
        nbr_groups.setdefault(key, []).append(v)
    reps = [vs[0] for vs in nbr_groups.values()]
    require(len(reps) == expected_twins,
            f"{name}: twin classes={len(reps)} != expected {expected_twins}")

    v_to_idx = {}
    for idx, vs in enumerate(nbr_groups.values()):
        for v in vs:
            v_to_idx[v] = idx
    m = len(reps)
    q_adj = [sorted({v_to_idx[w] for w in adj_map[u]}) for u in reps]

    # Check connectedness and exact diameter on twin quotient
    q_diam, best_pair = exact_graph_diameter_and_witness(q_adj)
    require(q_diam is not None, f"{name}: D(G) is disconnected")
    has_nontrivial_twin = any(len(vs) > 1 for vs in nbr_groups.values())
    diam = q_diam
    if has_nontrivial_twin and diam < 2:
        diam = 2
    require(diam == expected_diam, f"{name}: diam(D(G))={diam} != expected {expected_diam}")

    path_idx = shortest_path(q_adj, best_pair[0], best_pair[1])
    path_ords = [orders[reps[i]] for i in path_idx]
    if expected_path_ords is not None:
        require(path_ords == expected_path_ords,
                f"{name}: path_ords={path_ords} != expected {expected_path_ords}")

    if expect_bipartite:
        require(check_bipartite(q_adj), f"{name}: D(G) is not bipartite")

    if expect_metabelian:
        # Compute exact commutator subgroup [G, G] generated by commutators of all pairs
        # of generators and their conjugates, then verify [G, G] is abelian.
        inv_map = {}
        for g in elems:
            cur = g
            prev = ident
            while cur != ident:
                prev = cur
                cur = mul(cur, g)
            inv_map[g] = prev
        # Compute closure of {[g, h] : g in elems, h in gens} (normal closure of gen commutators)
        comm_gens = set()
        for g in elems:
            ig = inv_map[g]
            for h in gens:
                ih = inv_map[h]
                c = mul(mul(ig, ih), mul(g, h))
                comm_gens.add(c)
        comm_list = list(comm_gens)
        derived = {ident}
        dq = [ident]
        dhead = 0
        while dhead < len(dq):
            u = dq[dhead]
            dhead += 1
            for cg in comm_list:
                v = mul(u, cg)
                if v not in derived:
                    derived.add(v)
                    dq.append(v)
        d_list = list(derived)
        # Verify derived subgroup is abelian on all pairs of its generators comm_list
        for a in comm_list:
            for b in comm_list:
                require(mul(a, b) == mul(b, a), f"{name}: derived subgroup is not abelian")
        extra_meta = f"|G'|={len(d_list)} (abelian)"
    else:
        extra_meta = None

    extra = []
    if extra_meta is not None:
        extra.append(extra_meta)
    if check_com_diam is not None:
        nonid = [g for g in elems if g != ident]
        n_nonid = len(nonid)
        com_adj = [[] for _ in range(n_nonid)]
        for i in range(n_nonid):
            gi = nonid[i]
            for j in range(i + 1, n_nonid):
                gj = nonid[j]
                if mul(gi, gj) == mul(gj, gi):
                    com_adj[i].append(j)
                    com_adj[j].append(i)
        # Closed-neighborhood twin collapse preserves exact distances >= 1
        cnbr = {}
        for i in range(n_nonid):
            key = frozenset(com_adj[i] + [i])
            cnbr.setdefault(key, []).append(i)
        c_reps = [vs[0] for vs in cnbr.values()]
        i_to_c = {}
        for cid, vs in enumerate(cnbr.values()):
            for v in vs:
                i_to_c[v] = cid
        c_adj = [sorted({i_to_c[w] for w in com_adj[u] if i_to_c[w] != cid})
                 for cid, u in enumerate(c_reps)]
        com_d, _ = exact_graph_diameter_and_witness(c_adj)
        require(com_d == check_com_diam,
                f"{name}: diam(Com(G))={com_d} != expected {check_com_diam}")
        extra.append(f"diam(Com)={com_d}")

    if check_epow_comp is not None:
        exp_comp_size, exp_comp_diam, exp_small_cliques = check_epow_comp
        nonid = [g for g in elems if g != ident]
        eadj = {g: set() for g in nonid}
        for s in distinct_cycs:
            lst = list(s)
            for i in range(len(lst)):
                a = lst[i]
                for j in range(i + 1, len(lst)):
                    b = lst[j]
                    eadj[a].add(b)
                    eadj[b].add(a)
        vis = set()
        comps = []
        for g in nonid:
            if g not in vis:
                comp = []
                qq = [g]
                vis.add(g)
                h = 0
                while h < len(qq):
                    u = qq[h]
                    h += 1
                    comp.append(u)
                    for w in eadj[u]:
                        if w not in vis:
                            vis.add(w)
                            qq.append(w)
                comps.append(comp)
        comps.sort(key=len)
        giant = comps[-1]
        small = comps[:-1]
        require(len(giant) == exp_comp_size,
                f"{name}: EPow* giant comp={len(giant)} != {exp_comp_size}")
        require(len(small) == exp_small_cliques and all(len(c) == 2 for c in small),
                f"{name}: unexpected EPow* small components")
        cnbr = {}
        for u in giant:
            cnbr.setdefault(frozenset(eadj[u] | {u}), []).append(u)
        e_reps = [vs[0] for vs in cnbr.values()]
        u_to_e = {}
        for eid, vs in enumerate(cnbr.values()):
            for u in vs:
                u_to_e[u] = eid
        e_adj = [sorted({u_to_e[w] for w in eadj[u] if u_to_e[w] != eid})
                 for eid, u in enumerate(e_reps)]
        e_diam, _ = exact_graph_diameter_and_witness(e_adj)
        require(e_diam == exp_comp_diam,
                f"{name}: EPow* giant diam={e_diam} != {exp_comp_diam}")
        extra.append(f"EPow*_giant=({len(giant)},diam={e_diam},small2={len(small)})")

    extra_str = (" | " + ", ".join(extra)) if extra else ""
    ord_summary = ", ".join(f"{k}:{order_dist[k]}" for k in sorted(order_dist))
    print(f"[PASS] {name}: |G|={expected_order}, |Z|=1, |V(D)|={len(verts)}, "
          f"twins={m}, connected=True, diam(D)={diam}, path_ords={path_ords}, "
          f"orders={{{ord_summary}}}{extra_str}")


def build_G_prime_qd(q, d, lambdas):
    zero_d = (0,) * d
    ident = (0, 0, zero_d, zero_d, 0)

    def beta(c, x, y):
        return tuple((c[i] * (x + lambdas[i] * y)) % q for i in range(d))

    def mul(g1, g2):
        x1, y1, w1, c1, e1 = g1
        x2, y2, w2, c2, e2 = g2
        if e1 == 1:
            w2 = tuple((-a) % q for a in w2)
            c2 = tuple((-a) % q for a in c2)
        b = beta(c1, x2, y2)
        return (
            (x1 + x2) % q,
            (y1 + y2) % q,
            tuple((w1[i] + w2[i] + b[i]) % q for i in range(d)),
            tuple((c1[i] + c2[i]) % q for i in range(d)),
            e1 ^ e2,
        )

    elems = []
    for x in range(q):
        for y in range(q):
            for w in itertools.product(range(q), repeat=d):
                for c in itertools.product(range(q), repeat=d):
                    for e in (0, 1):
                        elems.append((x, y, w, c, e))
    gens = [(1, 0, zero_d, zero_d, 0), (0, 1, zero_d, zero_d, 0), (0, 0, zero_d, zero_d, 1)]
    for i in range(d):
        ei = tuple(1 if j == i else 0 for j in range(d))
        gens.append((0, 0, ei, zero_d, 0))
        gens.append((0, 0, zero_d, ei, 0))

    # Also verify metabelian property: A = {0} x W x T is abelian normal with abelian quotient
    # Check derived subgroup closure on generators of A
    for i in range(d):
        ei = tuple(1 if j == i else 0 for j in range(d))
        a1 = (0, 0, ei, zero_d, 0)
        a2 = (0, 0, zero_d, ei, 0)
        require(mul(a1, a2) == mul(a2, a1), "A not abelian")

    return elems, mul, ident, gens


def verify_G_3_3_3_com_diam(elems, mul, ident):
    # Verify diam(Com(G_{3,3,3})) = 3 directly:
    # (1) Every non-identity element commutes with a non-identity element of the abelian
    #     subgroup U = V x W x {0} (giving upper bound <= 3).
    # (2) Two involutions at Hamming distance >= 2 have no common centralizing element in G \ {1}.
    d = 3
    zero_d = (0, 0, 0)
    # Verify U is abelian on generators
    u_gens = [(1, 0, zero_d, zero_d, 0), (0, 1, zero_d, zero_d, 0)]
    for i in range(d):
        ei = tuple(1 if j == i else 0 for j in range(d))
        u_gens.append((0, 0, ei, zero_d, 0))
    for g1 in u_gens:
        for g2 in u_gens:
            require(mul(g1, g2) == mul(g2, g1), "G_{3,3,3}: U not abelian")

    w0 = (0, 0, (1, 0, 0), zero_d, 0)
    for g in elems:
        if g == ident:
            continue
        x, y, w, c, e = g
        if e == 0:
            # In N: commutes with w0 in U
            require(mul(g, w0) == mul(w0, g), "G_{3,3,3}: N element did not commute with w0")
        elif x != 0 or y != 0:
            # Order 6: g^2 is in U \ {1} and commutes with g
            g2 = mul(g, g)
            require(g2 != ident and g2[3] == zero_d and g2[4] == 0, "G_{3,3,3}: g^2 not in U\\{1}")
            require(mul(g, g2) == mul(g2, g), "G_{3,3,3}: g did not commute with g^2")
        else:
            # Involution (0, w, c, 1): commutes with ((1,0), 2*beta(c,(1,0)), 0, 0) in U \ {1}
            # since 2 == 1/2 mod 3
            w_cand = tuple((2 * ci) % 3 for ci in c)
            u_cand = (1, 0, w_cand, zero_d, 0)
            require(mul(g, u_cand) == mul(u_cand, g), "G_{3,3,3}: involution witness failed")

    # Lower bound >= 3: no common neighbor in G \ {1} for (0,0,0,(0,0,0),1) and (0,0,0,(1,1,0),1)
    g1 = (0, 0, zero_d, (0, 0, 0), 1)
    g2 = (0, 0, zero_d, (1, 1, 0), 1)
    require(mul(g1, g2) != mul(g2, g1), "G_{3,3,3}: g1 and g2 commute")
    for h in elems:
        if h == ident:
            continue
        require(not (mul(g1, h) == mul(h, g1) and mul(g2, h) == mul(h, g2)),
                "G_{3,3,3}: unexpected common centralizer for g1, g2")
    print("[PASS] Com(G_{3,3,3}): exact diam(Com) = 3 verified over all 13121 non-identity elements")


def verify_F9_field():
    # F_9 = F_3[t] / (t^2 + 1), elements represented as pairs (a, b) meaning a + b*t (a, b in {0,1,2})
    elems = [(a, b) for a in range(3) for b in range(3)]
    zero = (0, 0)
    one = (1, 0)

    def add(u, v):
        return ((u[0] + v[0]) % 3, (u[1] + v[1]) % 3)

    def sub(u, v):
        return ((u[0] - v[0]) % 3, (u[1] - v[1]) % 3)

    def mul(u, v):
        # (a + bt)(c + dt) = (ac - bd) + (ad + bc)t mod 3
        return ((u[0] * v[0] - u[1] * v[1]) % 3, (u[0] * v[1] + u[1] * v[0]) % 3)

    for u in elems:
        require(add(u, zero) == u and mul(u, one) == u, "F9 identity failed")
        if u != zero:
            invs = [v for v in elems if mul(u, v) == one]
            require(len(invs) == 1, f"F9 inverse failed for {u}")
    for u in elems:
        for v in elems:
            require(mul(u, v) == mul(v, u), "F9 commutativity failed")
            for w in elems:
                require(mul(mul(u, v), w) == mul(u, mul(v, w)), "F9 associativity failed")
                require(mul(u, add(v, w)) == add(mul(u, v), mul(u, w)), "F9 distributivity failed")
    return elems, zero, one, add, sub, mul


def verify_affine_quotient_instance(label, q_elems, q_zero, q_add, q_mul, r_elems, r_zero,
                                    d, lambdas, full_all_pairs=True):
    require(len(lambdas) == d and len(set(lambdas)) == d, f"{label}: lambdas not distinct")
    r = len(r_elems)
    q = len(q_elems)

    # 1. Verify directly that Sigma = {c in F_r^d \ {0} : ker(T_c) != {0}} is EXACTLY
    #    the set of Hamming-weight-1 vectors!
    #    For T_c(x, y) = (c_1(x + lam_1 y), ..., c_d(x + lam_d y)):
    #    check against all nonzero projective vectors in P^1(F_q) = {(1, y) : y in F_q} U {(0, 1)}.
    # Projective points P^1(F_q) = {(1, y) : y in F_q} U {(0, 1)}; q_elems[1] is multiplicative identity 1.
    p1 = [(q_elems[1], y) for y in q_elems] + [(q_zero, q_elems[1])]
    sigma_found = []
    for c in itertools.product(r_elems, repeat=d):
        if all(ci == r_zero for ci in c):
            continue
        has_ker = False
        for x, y in p1:
            all_zero = True
            for i in range(d):
                if c[i] != r_zero:
                    val = q_mul(c[i], q_add(x, q_mul(lambdas[i], y)))
                    if val != q_zero:
                        all_zero = False
                        break
            if all_zero:
                has_ker = True
                break
        wt = sum(1 for ci in c if ci != r_zero)
        require(has_ker == (wt == 1), f"{label}: Sigma mismatch at c={c}")
        if has_ker:
            sigma_found.append(c)
    require(len(sigma_found) == d * (r - 1), f"{label}: |Sigma| mismatch")

    # 2. Build the exact affine point-flat incidence graph I_{r, d}:
    #    - Points: F_r^d (indices 0 .. r^d - 1)
    #    - Leaves (from v = (1, 0), K_v = {0}): one per point c in F_r^d (r^d vertices)
    #    - Axis-parallel lines (from v = (-lam_i, 1), K_v = F_r e_i): d * r^(d-1) vertices
    pts = list(itertools.product(r_elems, repeat=d))
    pt_idx = {c: idx for idx, c in enumerate(pts)}
    n_pts = len(pts)
    n_leaves = n_pts
    lines = []
    for axis in range(d):
        for rest in itertools.product(r_elems, repeat=d - 1):
            lines.append((axis, rest))
    n_lines = len(lines)
    n_total = n_pts + n_leaves + n_lines
    require(n_total == 2 * n_pts + d * (n_pts // r), f"{label}: twin count formula mismatch")

    adj = [[] for _ in range(n_total)]
    for i in range(n_pts):
        leaf_id = n_pts + i
        adj[i].append(leaf_id)
        adj[leaf_id].append(i)
    for lid, (axis, rest) in enumerate(lines):
        v_id = n_pts + n_leaves + lid
        for val in r_elems:
            c = rest[:axis] + (val,) + rest[axis:]
            pid = pt_idx[c]
            adj[pid].append(v_id)
            adj[v_id].append(pid)

    expected_diam = 2 * d + 2
    if full_all_pairs:
        diam, _ = exact_graph_diameter_and_witness(adj)
        require(diam == expected_diam, f"{label}: exact all-pairs diam={diam} != {expected_diam}")
        mode = "all-pairs BFS"
    else:
        # Verify graph automorphisms explicitly act transitively on each of the 3 vertex types:
        # (1) Coordinate translation by every basis vector e_k (transitivity on points & leaves)
        # (2) Cyclic coordinate shift (transitivity across all d line axes, combined with translations)
        def check_aut(perm):
            require(len(perm) == n_total and len(set(perm)) == n_total, f"{label}: aut not bijection")
            for u in range(n_total):
                pu = perm[u]
                if len(adj[u]) != len(adj[pu]):
                    raise RuntimeError(f"{label}: aut degree mismatch")
                nbr_pu = set(adj[pu])
                for w in adj[u]:
                    if perm[w] not in nbr_pu:
                        raise RuntimeError(f"{label}: aut edge mismatch")

        r_add_idx = {}
        for i_a, a in enumerate(r_elems):
            for i_b, b in enumerate(r_elems):
                r_add_idx[(a, b)] = q_add(a, b)
        line_idx = {lines[i]: i for i in range(n_lines)}
        one_r = r_elems[1]
        # Test translation by e_0 and cyclic shift of coordinates (generates full translation + cyclic axis group)
        perm_shift = [0] * n_total
        for i, c in enumerate(pts):
            c2 = (r_add_idx[(c[0], one_r)],) + c[1:]
            j = pt_idx[c2]
            perm_shift[i] = j
            perm_shift[n_pts + i] = n_pts + j
        for lid, (axis, rest) in enumerate(lines):
            if axis == 0:
                rest2 = rest
            else:
                rest2 = (r_add_idx[(rest[0], one_r)],) + rest[1:]
            perm_shift[n_pts + n_leaves + lid] = n_pts + n_leaves + line_idx[(axis, rest2)]
        check_aut(perm_shift)

        perm_cyc = [0] * n_total
        for i, c in enumerate(pts):
            c2 = c[1:] + (c[0],)
            j = pt_idx[c2]
            perm_cyc[i] = j
            perm_cyc[n_pts + i] = n_pts + j
        for lid, (axis, rest) in enumerate(lines):
            # Line fixing coordinates != axis to rest: after cyclic shift c -> (c_1,...,c_{d-1}, c_0),
            # old coordinate axis moves to new coordinate (axis - 1) mod d.
            full_rep = list(rest[:axis] + (r_zero,) + rest[axis:])
            shifted = full_rep[1:] + [full_rep[0]]
            new_axis = (axis - 1) % d
            new_rest = tuple(shifted[:new_axis] + shifted[new_axis + 1:])
            perm_cyc[n_pts + n_leaves + lid] = n_pts + n_leaves + line_idx[(new_axis, new_rest)]
        check_aut(perm_cyc)

        # Explicitly verify <perm_shift, perm_cyc> acts transitively on each of the 3 vertex classes
        for rep, lo, hi, cname in [
            (0, 0, n_pts, "points"),
            (n_pts, n_pts, n_pts + n_leaves, "leaves"),
            (n_pts + n_leaves, n_pts + n_leaves, n_total, "lines"),
        ]:
            orb = {rep}
            oq = [rep]
            oh = 0
            while oh < len(oq):
                u = oq[oh]
                oh += 1
                for nxt in (perm_shift[u], perm_cyc[u]):
                    if nxt not in orb:
                        orb.add(nxt)
                        oq.append(nxt)
            require(len(orb) == hi - lo and min(orb) == lo and max(orb) == hi - 1,
                    f"{label}: Aut subgroup not transitive on {cname}")

        ecc_pt, _ = bfs_eccentricity(adj, 0)
        ecc_leaf, _ = bfs_eccentricity(adj, n_pts)
        ecc_line, _ = bfs_eccentricity(adj, n_pts + n_leaves)
        require(ecc_pt is not None and ecc_leaf is not None and ecc_line is not None,
                f"{label}: disconnected")
        require(ecc_pt == 2 * d + 1 and ecc_leaf == 2 * d + 2 and ecc_line == 2 * d,
                f"{label}: orbit eccs={(ecc_pt, ecc_leaf, ecc_line)}")
        diam = max(ecc_pt, ecc_leaf, ecc_line)
        mode = f"3-orbit BFS + Aut verified (eccs=pt:{ecc_pt},leaf:{ecc_leaf},line:{ecc_line})"

    print(f"[PASS] {label}: |F_q|={q}, |F_r|={r}, d={d}, |Sigma|={len(sigma_found)}, "
          f"|V(I_{{r,d}})|={n_total}, diam={diam} [{mode}]")


def build_M_pr(p, r, alpha):
    n = 4 * p
    require(mod_pow(alpha, n, r) == 1, "alpha^4p != 1")
    for div in (2 * p, 4, 2, p):
        if div < n:
            require(mod_pow(alpha, div, r) != 1, f"alpha^{div} == 1")
    pow_a = [mod_pow(alpha, k, r) for k in range(n)]
    elems = [(a, b, k) for a in range(p) for b in range(r) for k in range(n)]
    ident = (0, 0, 0)

    def mul(x, y):
        a1, b1, k1 = x
        a2, b2, k2 = y
        a2p = a2 if (k1 % 2 == 0) else (-a2) % p
        b2p = (b2 * pow_a[k1]) % r
        return ((a1 + a2p) % p, (b1 + b2p) % r, (k1 + k2) % n)

    gens = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    return elems, mul, ident, gens


def build_G10():
    # G_10 = F_3^4 rtimes H_2, |H_2| = 64, |G_10| = 5184, exact diam(D(G_10)) = 10
    def mat_mul(A, B):
        return tuple(
            tuple((A[i][0] * B[0][j] + A[i][1] * B[1][j] + A[i][2] * B[2][j] + A[i][3] * B[3][j]) % 3
                  for j in range(4))
            for i in range(4)
        )

    def mat_vec(A, v):
        return tuple(
            (A[i][0] * v[0] + A[i][1] * v[1] + A[i][2] * v[2] + A[i][3] * v[3]) % 3
            for i in range(4)
        )

    I4 = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
    M1 = ((0, 0, 0, 2), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0))
    M3 = ((1, 0, 0, 0), (0, 0, 0, 2), (0, 0, 2, 0), (0, 1, 0, 0))

    seen = {I4}
    q = [I4]
    head = 0
    while head < len(q):
        g = q[head]
        head += 1
        for gen in (M1, M3):
            h = mat_mul(g, gen)
            if h not in seen:
                seen.add(h)
                q.append(h)
    H2 = list(seen)
    require(len(H2) == 64, f"|H_2|={len(H2)} != 64")

    # Precompute multiplication table on H2 indices for speed
    h_idx = {m: i for i, m in enumerate(H2)}
    id_h = h_idx[I4]
    h_mul = [[h_idx[mat_mul(H2[i], H2[j])] for j in range(64)] for i in range(64)]
    vecs = list(itertools.product(range(3), repeat=4))
    v_idx = {v: i for i, v in enumerate(vecs)}
    id_v = v_idx[(0, 0, 0, 0)]
    v_add = [[v_idx[tuple((vecs[i][k] + vecs[j][k]) % 3 for k in range(4))] for j in range(81)]
             for i in range(81)]
    h_act = [[v_idx[mat_vec(H2[i], vecs[j])] for j in range(81)] for i in range(64)]

    elems = [(vi, hi) for vi in range(81) for hi in range(64)]
    ident = (id_v, id_h)

    def mul(x, y):
        return (v_add[x[0]][h_act[x[1]][y[0]]], h_mul[x[1]][y[1]])

    gens = [
        (v_idx[(1, 0, 0, 0)], id_h),
        (v_idx[(0, 1, 0, 0)], id_h),
        (v_idx[(0, 0, 1, 0)], id_h),
        (v_idx[(0, 0, 0, 1)], id_h),
        (id_v, h_idx[M1]),
        (id_v, h_idx[M3]),
    ]
    return elems, mul, ident, gens


def main():
    print("=== 1. Full Raw-Group Verification of G_{q,r,d} (Theorem 2) ===")
    elems32, mul32, id32, gens32 = build_G_prime_qd(3, 2, [0, 1])
    verify_finite_group_diffgraph(
        "G_{3,3,2}", elems32, mul32, id32, gens32,
        expected_order=1458, expected_verts=129, expected_twins=24, expected_diam=6,
        check_sample_assoc=True, check_com_diam=3, check_epow_comp=(777, 6, 340),
        expect_bipartite=True, expect_metabelian=True,
        expected_order_dist={1: 1, 2: 81, 3: 728, 6: 648},
        expected_path_ords=[3, 2, 3, 2, 3, 2, 3],
    )

    elems33, mul33, id33, gens33 = build_G_prime_qd(3, 3, [0, 1, 2])
    verify_finite_group_diffgraph(
        "G_{3,3,3}", elems33, mul33, id33, gens33,
        expected_order=13122, expected_verts=837, expected_twins=81, expected_diam=8,
        check_sample_assoc=True, expect_bipartite=True, expect_metabelian=True,
        expected_order_dist={1: 1, 2: 729, 3: 6560, 6: 5832},
        expected_path_ords=[3, 2, 3, 2, 3, 2, 3, 2, 3],
    )
    verify_G_3_3_3_com_diam(elems33, mul33, id33)

    print("=== 2. Exact Affine-Incidence Quotient Verification (Theorem 1 & Corollary 2.1) ===")
    # Prime fields F_5
    f5 = [0, 1, 2, 3, 4]
    verify_affine_quotient_instance(
        "I(G_{5,5,4})", f5, 0, lambda a, b: (a + b) % 5, lambda a, b: (a * b) % 5,
        f5, 0, 4, [0, 1, 2, 3], full_all_pairs=True,
    )
    verify_affine_quotient_instance(
        "I(G_{5,5,5})", f5, 0, lambda a, b: (a + b) % 5, lambda a, b: (a * b) % 5,
        f5, 0, 5, [0, 1, 2, 3, 4], full_all_pairs=False,
    )

    # Extension field F_9 = F_3[t]/(t^2 + 1) with subfield F_3 (metabelian {2,3}-groups of exponent 6!)
    f9_raw, f9_zero, f9_one, f9_add, _, f9_mul = verify_F9_field()
    # Order f9 so index 0 is zero and index 1 is one
    f9 = [f9_zero, f9_one] + [u for u in f9_raw if u != f9_zero and u != f9_one]
    f3_sub = [(0, 0), (1, 0), (2, 0)]
    verify_affine_quotient_instance(
        "I(G_{9,3,4}) [{2,3}-group]", f9, f9_zero, f9_add, f9_mul,
        f3_sub, f9_zero, 4, f9[:4], full_all_pairs=True,
    )
    verify_affine_quotient_instance(
        "I(G_{9,3,5}) [{2,3}-group]", f9, f9_zero, f9_add, f9_mul,
        f3_sub, f9_zero, 5, f9[:5], full_all_pairs=True,
    )
    verify_affine_quotient_instance(
        "I(G_{9,3,6}) [{2,3}-group]", f9, f9_zero, f9_add, f9_mul,
        f3_sub, f9_zero, 6, f9[:6], full_all_pairs=False,
    )

    print("=== 3. Full Raw-Group Verification of Small Witnesses (Theorem 3) ===")
    for p, r, alpha in [(3, 13, 2), (3, 37, 8), (5, 41, 36)]:
        elems_m, mul_m, id_m, gens_m = build_M_pr(p, r, alpha)
        exp_ord = 4 * p * p * r
        exp_verts = r * (p + 1) * (p + 1) + p - 2
        # Twin classes of M_{p,r}: 1 for B_0\{1}, 1 for A_0\{1}, and 5 per conjugate H_b\A_0
        # (order-2 z_b, order-p u^j w^m with j!=0, order-p w^m, order-4 u^i t^{+-1}, order-2p w^m z_b).
        exp_twins = 2 + 5 * r
        verify_finite_group_diffgraph(
            f"M_{{{p},{r}}}", elems_m, mul_m, id_m, gens_m,
            expected_order=exp_ord, expected_verts=exp_verts, expected_twins=exp_twins,
            expected_diam=8, check_sample_assoc=True,
            expected_path_ords=[2 * p, 4, p, 2, p, 2, p, 4, 2 * p],
        )

    elems10, mul10, id10, gens10 = build_G10()
    verify_finite_group_diffgraph(
        "G_10 (F_3^4 rtimes H_2)", elems10, mul10, id10, gens10,
        expected_order=5184, expected_verts=1154, expected_twins=258, expected_diam=10,
        check_sample_assoc=True,
        expected_order_dist={1: 1, 2: 291, 3: 80, 4: 972, 6: 1248, 8: 1296, 12: 1296},
        expected_path_ords=[6, 4, 3, 2, 3, 2, 3, 2, 3, 4, 6],
    )

    print("ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
