"""Exact integer verification for the determination of k_p(2) for all p >= 3.

Verifies from scratch (pure exact integer arithmetic, stdlib itertools/sys only):
1. Root system axioms, closure under reflections, irreducibility, and ranks of E_8, E_7, E_6.
2. Self-certifying W(E_r)-orbit enumeration of all linearly independent obtuse subsets
   (with explicit verified root-reflection sequences for every orbit reduction).
3. Exact compatible-cone upper bounds eliminating E_6 (p >= 6), E_7 (p >= 9), E_8 (p >= 13).
4. Exact branch-and-bound proving no p-colorable subset of E_6 (p <= 5), E_7 (p <= 8),
   or E_8 (p <= 12) achieves |V| / (|V| - r) < p^2 / (p - 1)^2.
5. Exact extremal classification at the unique arithmetic tie (E_7, p = 4, |V| = 16):
   all 336 colorings (modulo the W(E_7)-representative of V_1) yield either all-positive
   L(K_{4,4}) (96) or the all-positive Shrikhande graph (240), and explicit verification
   of the published 16-root E_7 Shrikhande 4-coloring.
6. Explicit verification of all-positive L(K_{p,p}) in D_{2p} for 3 <= p <= 30.
7. Exact verification of the E_8 tight-frame identity used in the uncolorability of M_8^{+/-}.
"""

import itertools
import sys


def fail(msg):
    raise RuntimeError("VERIFICATION FAILED: " + msg)


def int_gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def ip_scaled(u, v):
    """Exact inner product for roots scaled by 2 (squared norm 8, dot product divisible by 4)."""
    s = 0
    for a, b in zip(u, v):
        s += a * b
    if s % 4 != 0:
        fail("Non-integral inner product encountered")
    return s // 4


def reflect_vec(v, alpha):
    """Exact reflection s_alpha(v) = v - <v, alpha> * alpha for scaled roots."""
    d = ip_scaled(v, alpha)
    if d == 0:
        return v
    return tuple(x - d * y for x, y in zip(v, alpha))


def build_e8_e7_e6():
    """Construct 2*E_8, 2*E_7, 2*E_6 in Z^8 (roots scaled by 2: squared norm 8, actual norm^2 = 2)."""
    e8 = []
    for i, j in itertools.combinations(range(8), 2):
        for s1 in (-2, 2):
            for s2 in (-2, 2):
                v = [0] * 8
                v[i] = s1
                v[j] = s2
                e8.append(tuple(v))
    for signs in itertools.product((-1, 1), repeat=8):
        if signs.count(-1) % 2 == 0:
            e8.append(signs)
    e8.sort()

    r1 = (2, 2, 0, 0, 0, 0, 0, 0)
    r2 = (-2, 0, 2, 0, 0, 0, 0, 0)
    if r1 not in e8 or r2 not in e8 or ip_scaled(r1, r2) != -1:
        fail("Anchor roots for E_7/E_6 invalid")

    e7 = [r for r in e8 if ip_scaled(r, r1) == 0]
    e6 = [r for r in e8 if ip_scaled(r, r1) == 0 and ip_scaled(r, r2) == 0]
    return e8, e7, e6


def exact_rank(vecs):
    """Exact rank over Q via fraction-free integer Gaussian elimination."""
    if not vecs:
        return 0
    dim = len(vecs[0])
    mat = [list(v) for v in vecs]
    r = 0
    nrows = len(mat)
    for col in range(dim):
        piv = -1
        for row in range(r, nrows):
            if mat[row][col] != 0:
                piv = row
                break
        if piv == -1:
            continue
        if piv != r:
            mat[r], mat[piv] = mat[piv], mat[r]
        pv = mat[r][col]
        for row in range(r + 1, nrows):
            fv = mat[row][col]
            if fv != 0:
                g = int_gcd(pv, fv)
                pv_red = pv // g
                fv_red = fv // g
                for c in range(col, dim):
                    mat[row][c] = mat[row][c] * pv_red - mat[r][c] * fv_red
        r += 1
    return r


def verify_root_system(name, roots, expected_count, expected_rank):
    """Verify root-system axioms, reflection closure, exact rank, and irreducibility."""
    n = len(roots)
    if n != expected_count:
        fail(f"{name}: expected {expected_count} roots, got {n}")
    rmap = {r: i for i, r in enumerate(roots)}
    if len(rmap) != n:
        fail(f"{name}: duplicate roots")

    for r in roots:
        if ip_scaled(r, r) != 2:
            fail(f"{name}: root does not have squared norm 2")
        neg_r = tuple(-x for x in r)
        if neg_r not in rmap:
            fail(f"{name}: missing antipodal root")

    # Build reflection table and check closure & inner product range
    refl = []
    nonorth_adj = [0] * n
    for a in range(n):
        ra = roots[a]
        row = []
        mask = 0
        for v in range(n):
            rv = roots[v]
            d = ip_scaled(rv, ra)
            if a == v:
                if d != 2:
                    fail(f"{name}: diagonal inner product != 2")
            else:
                if d not in (-2, -1, 0, 1):
                    fail(f"{name}: unexpected off-diagonal inner product {d}")
                if d != 0:
                    mask |= 1 << v
            img = reflect_vec(rv, ra)
            if img not in rmap:
                fail(f"{name}: not closed under reflection")
            row.append(rmap[img])
        refl.append(row)
        nonorth_adj[a] = mask

    # Verify exact rank
    rk = exact_rank(roots)
    if rk != expected_rank:
        fail(f"{name}: expected rank {expected_rank}, got {rk}")

    # Verify irreducibility (connectedness of non-orthogonality graph)
    vis = 1
    stack = [0]
    while stack:
        u = stack.pop()
        nb = nonorth_adj[u] & ~vis
        while nb:
            lsb = nb & -nb
            v = lsb.bit_length() - 1
            vis |= lsb
            stack.append(v)
            nb ^= lsb
    if vis != (1 << n) - 1:
        fail(f"{name}: root system is reducible")

    return rmap, refl


def build_masks(roots, rmap):
    n = len(roots)
    neg0 = [0] * n
    pos0 = [0] * n
    neg1 = [0] * n
    pos1 = [0] * n
    zero = [0] * n
    anti = [0] * n
    for i in range(n):
        anti[i] = rmap[tuple(-x for x in roots[i])]
        mn0 = mp0 = mn1 = mp1 = mz = 0
        for j in range(n):
            if i == j:
                continue
            d = ip_scaled(roots[i], roots[j])
            if d == -1:
                mn0 |= 1 << j
                mn1 |= 1 << j
            elif d == 0:
                mn0 |= 1 << j
                mp0 |= 1 << j
                mz |= 1 << j
            elif d == 1:
                mp0 |= 1 << j
                mp1 |= 1 << j
        neg0[i] = mn0
        pos0[i] = mp0
        neg1[i] = mn1
        pos1[i] = mp1
        zero[i] = mz
    return neg0, pos0, neg1, pos1, zero, anti


def certify_weyl_orbits(name, roots, rank_r, rmap, refl, neg0, pos0, neg1, zero):
    """Reflection-certified exact W(R)-orbit enumeration of linearly independent obtuse subsets."""
    n = len(roots)
    full_mask = (1 << n) - 1

    def find_weyl_map_ordered(a_ord, b_ord):
        cur = list(a_ord)
        seq = []
        k = len(cur)
        for i in range(k):
            if cur[i] == b_ord[i]:
                continue
            orth_mask = full_mask
            for j in range(i):
                orth_mask &= zero[b_ord[j]]
            orth_roots = []
            tmp = orth_mask
            while tmp:
                lsb = tmp & -tmp
                orth_roots.append(lsb.bit_length() - 1)
                tmp ^= lsb
            parent = {cur[i]: None}
            queue = [cur[i]]
            found = False
            qi = 0
            while qi < len(queue):
                u = queue[qi]
                qi += 1
                if u == b_ord[i]:
                    found = True
                    break
                for a in orth_roots:
                    v = refl[a][u]
                    if v not in parent:
                        parent[v] = (u, a)
                        queue.append(v)
            if not found:
                return None
            step_seq = []
            x = b_ord[i]
            while parent[x] is not None:
                prev, a = parent[x]
                step_seq.append(a)
                x = prev
            step_seq.reverse()
            for a in step_seq:
                for j in range(i, k):
                    cur[j] = refl[a][cur[j]]
                seq.append(a)
            if cur[i] != b_ord[i]:
                fail(f"{name}: reflection map failed at step {i}")
        return seq

    def find_weyl_equiv(a_set, b_set):
        k = len(a_set)
        deg_a = [sum(1 for y in a_set if (neg1[x] >> y) & 1) for x in a_set]
        deg_b = [sum(1 for y in b_set if (neg1[x] >> y) & 1) for x in b_set]
        if sorted(deg_a) != sorted(deg_b):
            return None
        used = [False] * k
        perm = [0] * k

        def bt(pos):
            if pos == k:
                return find_weyl_map_ordered([a_set[perm[j]] for j in range(k)], b_set)
            for i in range(k):
                if used[i] or deg_a[i] != deg_b[pos]:
                    continue
                ok = True
                for j in range(pos):
                    e1 = (neg1[a_set[i]] >> a_set[perm[j]]) & 1
                    e2 = (neg1[b_set[pos]] >> b_set[j]) & 1
                    if e1 != e2:
                        ok = False
                        break
                if not ok:
                    continue
                used[i] = True
                perm[pos] = i
                res = bt(pos + 1)
                if res is not None:
                    return res
                used[i] = False
            return None

        return bt(0)

    # Verify base case k = 1: W(R) acts transitively on all roots
    for i in range(1, n):
        seq = find_weyl_map_ordered([i], [0])
        if seq is None:
            fail(f"{name}: root {i} is not W-equivalent to root 0")
        cur = i
        for a in seq:
            cur = refl[a][cur]
        if cur != 0:
            fail(f"{name}: base-case reflection replay mismatch")

    def bucket_key(idxs):
        degs = tuple(sorted(sum(1 for y in idxs if (neg1[x] >> y) & 1) for x in idxs))
        mp = full_mask
        mz = full_mask
        for u in idxs:
            mp &= pos0[u]
            mz &= zero[u]
        return (degs, (mp & ~mz).bit_count(), mz.bit_count())

    layers = {1: [[0]]}
    verified_maps = n - 1
    for k in range(1, rank_r):
        reps = []
        buckets = {}
        for rep in layers[k]:
            cand = full_mask
            for u in rep:
                cand &= neg0[u]
            tmp = cand
            while tmp:
                lsb = tmp & -tmp
                w = lsb.bit_length() - 1
                tmp ^= lsb
                ni = rep + [w]
                if exact_rank([roots[x] for x in ni]) < len(ni):
                    continue
                b = bucket_key(ni)
                matched = False
                for existing in buckets.get(b, []):
                    seq = find_weyl_equiv(ni, existing)
                    if seq is not None:
                        mapped = list(ni)
                        for a in seq:
                            mapped = [refl[a][x] for x in mapped]
                        if set(mapped) != set(existing):
                            fail(f"{name}: reflection replay mismatch at layer {k + 1}")
                        verified_maps += 1
                        matched = True
                        break
                if not matched:
                    reps.append(ni)
                    buckets.setdefault(b, []).append(ni)
        layers[k + 1] = reps

    # Verify root-sum tree property on every orbit representative
    for k in range(1, rank_r + 1):
        for rep in layers[k]:
            vis = [False] * k
            for i in range(k):
                if vis[i]:
                    continue
                comp = [i]
                vis[i] = True
                qi = 0
                edges2 = 0
                while qi < len(comp):
                    u = comp[qi]
                    qi += 1
                    for j in range(k):
                        if (neg1[rep[u]] >> rep[j]) & 1:
                            edges2 += 1
                            if not vis[j]:
                                vis[j] = True
                                comp.append(j)
                if edges2 != 2 * (len(comp) - 1):
                    fail(f"{name}: non-tree component in linearly independent obtuse rep")
                svec = [0] * 8
                for u in comp:
                    rv = roots[rep[u]]
                    for c in range(8):
                        svec[c] += rv[c]
                if tuple(svec) not in rmap:
                    fail(f"{name}: component root sum is not a root in {name}")

    return layers, verified_maps


def compute_cone_bounds(roots, rank_r, layers, pos0, zero):
    n = len(roots)
    full_mask = (1 << n) - 1
    max_ub = {}
    for k in range(1, rank_r + 1):
        best = 0
        for rep in layers[k]:
            mp = full_mask
            mz = full_mask
            for u in rep:
                mp &= pos0[u]
                mz &= zero[u]
            c_zero = mz.bit_count()
            if c_zero % 2 != 0:
                fail("Orthogonal root complement has odd cardinality")
            c_pos = (mp & ~mz).bit_count()
            ub = k + c_pos + (c_zero // 2)
            if ub > best:
                best = ub
        max_ub[k] = best
    return max_ub


def eff_size(mask, anti):
    cnt = mask.bit_count()
    both = 0
    tmp = mask
    while tmp:
        lsb = tmp & -tmp
        x = lsb.bit_length() - 1
        if (mask >> anti[x]) & 1:
            both += 1
        tmp ^= lsb
    return cnt - (both // 2)


def search_colorings(roots, rank_r, layers, neg0, pos0, zero, anti, p, target, collect_all=False, require_li_classes=False):
    """Exact branch-and-bound for p-colorings of size >= target with |V_1| >= |V_2| >= ... >= |V_p|.

    When collect_all=False, returns the first valid coloring reaching size >= target (or []).
    When collect_all=True, exhaustively collects every valid coloring that reaches size >= target
    at its first prefix hitting target (which equals all exact-size-target colorings whenever no
    valid coloring of size > target exists and no strictly shorter prefix reaches target).
    """
    n = len(roots)
    full_mask = (1 << n) - 1
    min_k = (target + p - 1) // p
    sols = []
    for k in range(min_k, rank_r + 1):
        for v1 in layers[k]:
            mp = full_mask
            mz = full_mask
            for u in v1:
                mp &= pos0[u]
                mz &= zero[u]
            ub0 = k + (mp & ~mz).bit_count() + (mz.bit_count() // 2)
            if ub0 < target:
                continue

            def dfs_classes(rem_p, prev_sz, cur_total, pool, chosen):
                if cur_total >= target:
                    if not require_li_classes or all(
                        exact_rank([roots[x] for x in cl]) == len(cl) for cl in chosen
                    ):
                        sols.append([list(cl) for cl in chosen])
                        if not collect_all:
                            return True
                    return False
                if rem_p == 0 or pool == 0:
                    return False
                if cur_total + rem_p * prev_sz < target:
                    return False
                if cur_total + eff_size(pool, anti) < target:
                    return False
                min_next = (target - cur_total + rem_p - 1) // rem_p
                if min_next > prev_sz:
                    return False

                def build_c(cur_c, cand_c, next_pool, last_idx):
                    sz_c = len(cur_c)
                    if sz_c >= min_next:
                        if cur_total + sz_c >= target:
                            if dfs_classes(0, sz_c, cur_total + sz_c, 0, chosen + [cur_c]):
                                return True
                        elif rem_p > 1 and next_pool != 0:
                            if (
                                cur_total + sz_c + (rem_p - 1) * sz_c >= target
                                and cur_total + sz_c + next_pool.bit_count() >= target
                            ):
                                if dfs_classes(
                                    rem_p - 1,
                                    sz_c,
                                    cur_total + sz_c,
                                    next_pool,
                                    chosen + [cur_c],
                                ):
                                    return True
                    if sz_c == prev_sz:
                        return False
                    if last_idx >= 0:
                        rem_cand = cand_c & ~((1 << (last_idx + 1)) - 1)
                    else:
                        rem_cand = cand_c
                    if sz_c + rem_cand.bit_count() < min_next:
                        return False
                    tmp = rem_cand
                    while tmp:
                        lsb = tmp & -tmp
                        v = lsb.bit_length() - 1
                        tmp ^= lsb
                        np2 = next_pool & pos0[v]
                        if cur_total + prev_sz + np2.bit_count() < target:
                            continue
                        if build_c(cur_c + [v], cand_c & neg0[v], np2, v):
                            return True
                    return False

                return build_c([], pool, pool, -1)

            if dfs_classes(p - 1, k, k, mp, [v1]) and not collect_all:
                return sols
    return sols


def build_k44_and_shrikhande_masks():
    adj_k44 = [0] * 16
    adj_shr = [0] * 16
    sh_gens = {(1, 0), (3, 0), (0, 1), (0, 3), (1, 1), (3, 3)}
    for u in range(16):
        a1, b1 = u // 4, u % 4
        for v in range(16):
            if u == v:
                continue
            a2, b2 = v // 4, v % 4
            if a1 == a2 or b1 == b2:
                adj_k44[u] |= 1 << v
            if ((a2 - a1) % 4, (b2 - b1) % 4) in sh_gens:
                adj_shr[u] |= 1 << v
    return adj_k44, adj_shr


def verify_vertex_transitivity_z4x4(name, adj):
    """Verify every Z_4 x Z_4 translation is an automorphism, certifying vertex-transitivity."""
    for da in range(4):
        for db in range(4):
            perm = [((u // 4 + da) % 4) * 4 + ((u % 4 + db) % 4) for u in range(16)]
            for u in range(16):
                for v in range(u + 1, 16):
                    e1 = (adj[u] >> v) & 1
                    e2 = (adj[perm[u]] >> perm[v]) & 1
                    if e1 != e2:
                        fail(f"{name}: Z_4 x Z_4 translation ({da},{db}) is not an automorphism")


def is_iso_16_vertex_transitive(adj_a, adj_b):
    """Exact graph isomorphism test for 16-vertex graphs where adj_b is vertex-transitive."""
    # Verify degree sequence match first
    if sorted(m.bit_count() for m in adj_a) != sorted(m.bit_count() for m in adj_b):
        return False
    order = [0]
    used_o = [False] * 16
    used_o[0] = True
    while len(order) < 16:
        best_v = -1
        best_d = -1
        for v in range(16):
            if used_o[v]:
                continue
            d = 0
            for u in order:
                if (adj_a[v] >> u) & 1:
                    d += 1
            if d > best_d:
                best_d = d
                best_v = v
        order.append(best_v)
        used_o[best_v] = True

    prev_adj = [
        [j for j in range(pos) if (adj_a[order[pos]] >> order[j]) & 1]
        for pos in range(16)
    ]
    full16 = (1 << 16) - 1
    mapping = [-1] * 16
    used_b = [False] * 16
    mapping[0] = 0
    used_b[0] = True

    def bt(pos):
        if pos == 16:
            return True
        req = prev_adj[pos]
        cand = full16
        for j in range(pos):
            if j in req:
                cand &= adj_b[mapping[j]]
            else:
                cand &= ~adj_b[mapping[j]]
        tmp = cand
        while tmp:
            lsb = tmp & -tmp
            w = lsb.bit_length() - 1
            tmp ^= lsb
            if used_b[w]:
                continue
            mapping[pos] = w
            used_b[w] = True
            if bt(pos + 1):
                return True
            used_b[w] = False
            mapping[pos] = -1
        return False

    return bt(1)


def verify_explicit_shrikhande_in_e7(e7, e7_map, adj_k44, adj_shr):
    """Verify the explicit 16-root E_7 representation and valid 4-coloring of Shrikhande."""
    classes = [
        [
            (2, -2, 0, 0, 0, 0, 0, 0),
            (0, 0, 2, 2, 0, 0, 0, 0),
            (0, 0, 0, 0, 2, 2, 0, 0),
            (0, 0, 0, 0, 0, 0, 2, -2),
        ],
        [
            (0, 0, 2, 0, 2, 0, 0, 0),
            (0, 0, 0, 2, 0, 2, 0, 0),
            (1, -1, 1, -1, -1, 1, 1, -1),
            (1, -1, -1, 1, 1, -1, 1, -1),
        ],
        [
            (0, 0, 2, 0, 0, 0, 2, 0),
            (0, 0, 0, 2, 0, 0, 0, -2),
            (1, -1, 1, -1, 1, 1, -1, -1),
            (1, -1, -1, 1, 1, 1, 1, 1),
        ],
        [
            (0, 0, 0, 0, 2, 0, 2, 0),
            (0, 0, 0, 0, 0, 2, 0, -2),
            (1, -1, 1, 1, 1, -1, -1, -1),
            (1, -1, 1, 1, -1, 1, 1, 1),
        ],
    ]
    all_v = []
    color_of = []
    for ci, cl in enumerate(classes):
        for r in cl:
            if r not in e7_map:
                fail("Explicit Shrikhande vector not in E_7")
            all_v.append(r)
            color_of.append(ci)
    if len(set(all_v)) != 16:
        fail("Explicit Shrikhande vectors not distinct")
    if exact_rank(all_v) != 7:
        fail("Explicit Shrikhande rank != 7")

    adj = [0] * 16
    for i in range(16):
        for j in range(i + 1, 16):
            d = ip_scaled(all_v[i], all_v[j])
            if color_of[i] == color_of[j]:
                if d != 0:
                    fail("Explicit Shrikhande intra-class inner product != 0")
            else:
                if d not in (0, 1):
                    fail("Explicit Shrikhande cross-class inner product not in {0, 1}")
                if d == 1:
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i

    if not is_iso_16_vertex_transitive(adj, adj_shr):
        fail("Explicit E_7 16-root set is not isomorphic to Shrikhande")
    if is_iso_16_vertex_transitive(adj, adj_k44):
        fail("Shrikhande falsely matched L(K_{4,4})")
    # Directly verify local neighborhoods: every neighborhood is C_6 in Shrikhande and K_3 u K_3 in L(K_{4,4})
    for u in range(16):
        nbs = [v for v in range(16) if (adj[u] >> v) & 1]
        if len(nbs) != 6:
            fail("Shrikhande degree != 6")
        # In C_6: every neighbor has degree 2 in N(u), and N(u) is connected
        for x in nbs:
            if (adj[x] & adj[u]).bit_count() != 2:
                fail("Shrikhande neighborhood is not 2-regular")
        vis = 1 << nbs[0]
        stack = [nbs[0]]
        while stack:
            cur = stack.pop()
            nb = (adj[cur] & adj[u]) & ~vis
            while nb:
                lsb = nb & -nb
                vis |= lsb
                stack.append(lsb.bit_length() - 1)
                nb ^= lsb
        if vis != adj[u]:
            fail("Shrikhande neighborhood is not a single 6-cycle C_6")

        nbs_k = [v for v in range(16) if (adj_k44[u] >> v) & 1]
        if len(nbs_k) != 6:
            fail("L(K_{4,4}) degree != 6")
        comps = []
        seen_k = 0
        for x in nbs_k:
            if (seen_k >> x) & 1:
                continue
            vis_k = 1 << x
            st_k = [x]
            while st_k:
                cur = st_k.pop()
                nb = (adj_k44[cur] & adj_k44[u]) & ~vis_k
                while nb:
                    lsb = nb & -nb
                    vis_k |= lsb
                    st_k.append(lsb.bit_length() - 1)
                    nb ^= lsb
            seen_k |= vis_k
            comps.append(vis_k.bit_count())
        if sorted(comps) != [3, 3]:
            fail("L(K_{4,4}) neighborhood is not K_3 u K_3")


def verify_lkpp_family(p_max):
    """Verify all-positive L(K_{p,p}) in D_{2p} achieves |V|=p^2, rank=2p-1, chi(-G)=p."""
    for p in range(3, p_max + 1):
        vecs = []
        colors = []
        for i in range(p):
            for j in range(p):
                v = [0] * (2 * p)
                v[i] = 1
                v[p + j] = 1
                vecs.append(tuple(v))
                colors.append((i + j) % p)
        n = p * p
        if len(vecs) != n:
            fail(f"L(K_{p},{p}) vertex count mismatch")
        # Check exact rank 2p - 1
        rk = exact_rank(vecs)
        if rk != 2 * p - 1:
            fail(f"L(K_{p},{p}) rank mismatch: got {rk}, expected {2 * p - 1}")
        # Check inner products, connectedness, and valid p-coloring of -G
        adj_l = [0] * n
        for a in range(n):
            va = vecs[a]
            for b in range(a + 1, n):
                vb = vecs[b]
                d = 0
                for x, y in zip(va, vb):
                    d += x * y
                if d not in (0, 1):
                    fail(f"L(K_{p},{p}) inner product not in {{0, 1}}")
                if d == 1:
                    if colors[a] == colors[b]:
                        fail(f"L(K_{p},{p}) invalid coloring")
                    adj_l[a] |= 1 << b
                    adj_l[b] |= 1 << a
        vis = 1
        stack = [0]
        while stack:
            u = stack.pop()
            nb = adj_l[u] & ~vis
            while nb:
                lsb = nb & -nb
                v = lsb.bit_length() - 1
                vis |= lsb
                stack.append(v)
                nb ^= lsb
        if vis != (1 << n) - 1:
            fail(f"L(K_{p},{p}) is not connected")
        # Verify row 0 forms a p-clique of positive edges, proving chi(-L(K_{p,p})) >= p (hence == p)
        for j1 in range(p):
            for j2 in range(j1 + 1, p):
                if not ((adj_l[j1] >> j2) & 1):
                    fail(f"L(K_{p},{p}) row 0 is not a p-clique")


def verify_e8_tight_frame(e8):
    """Verify the exact E_8 tight-frame identity for Proposition 2.4 (uncolorability of M_8^{+/-})."""
    pos_roots = []
    seen = set()
    for r in e8:
        neg_r = tuple(-x for x in r)
        if neg_r not in seen:
            pos_roots.append(r)
            seen.add(r)
    if len(pos_roots) != 120:
        fail("E_8 antipodal pair count != 120")

    # Frame operator sum_{u in pos_roots} u_a * u_b (in scaled coords, actual * 4)
    # Actual frame operator is 30 * I_8, so scaled operator is 120 * I_8.
    for a in range(8):
        for b in range(8):
            s = 0
            for r in pos_roots:
                s += r[a] * r[b]
            expected = 120 if a == b else 0
            if s != expected:
                fail(f"E_8 tight-frame mismatch at ({a},{b}): {s} != {expected}")

    # Every root in pos_roots has exactly 56 neighbors with |<u, v>| = 1
    for i in range(120):
        ri = pos_roots[i]
        deg = 0
        for j in range(120):
            if i == j:
                continue
            d = ip_scaled(ri, pos_roots[j])
            if d == 1 or d == -1:
                deg += 1
            elif d != 0:
                fail("Unexpected inner product in antipodal-free E_8 selection")
        if deg != 56:
            fail(f"Degree in M_8 != 56: got {deg}")


def main():
    e8, e7, e6 = build_e8_e7_e6()

    specs = [
        ("E6", e6, 72, 6, 4, 5, 17, [1, 2, 3, 6, 5, 3]),
        ("E7", e7, 126, 7, 4, 8, 33, [1, 2, 4, 8, 11, 13, 7]),
        ("E8", e8, 240, 8, 5, 12, 53, [1, 2, 3, 7, 10, 18, 20, 15]),
    ]

    e7_data = None

    print("=== STEP 1-4: ROOT SYSTEMS, CERTIFIED WEYL ORBITS, CONE BOUNDS & EXACT SEARCH ===")
    for name, roots, exp_n, rk, min_k, p_max_search, exp_cone_ub, exp_orbits in specs:
        rmap, refl = verify_root_system(name, roots, exp_n, rk)
        neg0, pos0, neg1, pos1, zero, anti = build_masks(roots, rmap)
        layers, verified_maps = certify_weyl_orbits(
            name, roots, rk, rmap, refl, neg0, pos0, neg1, zero
        )
        orbit_counts = [len(layers[k]) for k in range(1, rk + 1)]
        if orbit_counts != exp_orbits:
            fail(f"{name}: orbit counts {orbit_counts} != {exp_orbits}")

        max_ub = compute_cone_bounds(roots, rk, layers, pos0, zero)
        cone_ub_tail = max(max_ub[k] for k in range(min_k, rk + 1))
        if cone_ub_tail != exp_cone_ub:
            fail(f"{name}: cone UB for k>={min_k} is {cone_ub_tail} != {exp_cone_ub}")

        # Verify analytic cutoff at p_cut = p_max_search + 1:
        # rk * p^2 > cone_ub_tail * (2p - 1) for all p >= p_cut
        p_cut = p_max_search + 1
        if not (rk * p_cut * p_cut > cone_ub_tail * (2 * p_cut - 1)):
            fail(f"{name}: cone cutoff inequality fails at p={p_cut}")
        if not (2 * rk * p_cut - 2 * cone_ub_tail > 0):
            fail(f"{name}: quadratic derivative not positive at p={p_cut}")

        cone_vec = [max_ub[k] for k in range(1, rk + 1)]
        print(
            f"{name}: |R|={exp_n}, rank={rk}, orbits={orbit_counts} (sum={sum(orbit_counts)}), "
            f"verified_reflection_maps={verified_maps}, cone_UB_all={cone_vec}, "
            f"cone_UB(k>={min_k})={cone_ub_tail} -> eliminates p>={p_cut}"
        )

        # Exact branch-and-bound for strict beats on p = 3 .. p_max_search
        for p in range(3, p_max_search + 1):
            thresh = (rk * p * p) // (2 * p - 1) + 1
            sols = search_colorings(
                roots, rk, layers, neg0, pos0, zero, anti, p, thresh, collect_all=False
            )
            if sols:
                fail(f"{name}, p={p}: found unexpected strict beat of size >= {thresh}")
        print(
            f"  Exact strict-beat check for p=3..{p_max_search}: 0 beats found (PASS)"
        )

        if name == "E7":
            e7_data = (roots, rmap, layers, neg0, pos0, zero, anti)

    print("=== STEP 5: ARITHMETIC TIE CHECK & EXACT E7 (p=4, |V|=16) CLASSIFICATION ===")
    # Check arithmetic divisibility condition (2p - 1) | r for r in {6, 7, 8}, p >= 3
    ties = []
    for rk in (6, 7, 8):
        for p in range(3, 30):
            if (rk * p * p) % (2 * p - 1) == 0:
                ties.append((rk, p, (rk * p * p) // (2 * p - 1)))
    if ties != [(7, 4, 16)]:
        fail(f"Unexpected arithmetic ties: {ties}")
    print("Arithmetic ties (r in {6,7,8}, p>=3):", ties)

    adj_k44, adj_shr = build_k44_and_shrikhande_masks()
    verify_vertex_transitivity_z4x4("L(K_4,4)", adj_k44)
    verify_vertex_transitivity_z4x4("Shrikhande", adj_shr)
    if is_iso_16_vertex_transitive(adj_k44, adj_shr):
        fail("Sanity check failed: L(K_{4,4}) matched Shrikhande")

    e7_roots, e7_map, e7_layers, e7_neg0, e7_pos0, e7_zero, e7_anti = e7_data
    sols_16 = search_colorings(
        e7_roots,
        7,
        e7_layers,
        e7_neg0,
        e7_pos0,
        e7_zero,
        e7_anti,
        4,
        16,
        collect_all=True,
        require_li_classes=True,
    )
    cnt_k44 = 0
    cnt_shr = 0
    for chosen in sols_16:
        all_v = [x for cl in chosen for x in cl]
        if len(all_v) != 16:
            fail("Expected exact size 16 at E7 p=4")
        if exact_rank([e7_roots[x] for x in all_v]) != 7:
            fail("Unexpected rank != 7 at E7 p=4 |V|=16")
        adj_v = [0] * 16
        for a in range(16):
            for b in range(a + 1, 16):
                d = ip_scaled(e7_roots[all_v[a]], e7_roots[all_v[b]])
                if d == -1:
                    fail("Unexpected negative edge in extremal E7 p=4 |V|=16 graph")
                elif d == 1:
                    adj_v[a] |= 1 << b
                    adj_v[b] |= 1 << a
                elif d != 0:
                    fail("Unexpected inner product in extremal E7 p=4 |V|=16 graph")
        if is_iso_16_vertex_transitive(adj_v, adj_k44):
            cnt_k44 += 1
        elif is_iso_16_vertex_transitive(adj_v, adj_shr):
            cnt_shr += 1
        else:
            fail("Found extremal E7 p=4 graph isomorphic to neither L(K_{4,4}) nor Shrikhande")

    if len(sols_16) != 336 or cnt_k44 != 96 or cnt_shr != 240:
        fail(f"Unexpected E7 p=4 counts: total={len(sols_16)}, K44={cnt_k44}, Shr={cnt_shr}")
    print(
        f"E7 p=4 |V|=16 classification: total={len(sols_16)}, L(K_4,4)={cnt_k44}, Shrikhande={cnt_shr}, other=0 (PASS)"
    )

    verify_explicit_shrikhande_in_e7(e7_roots, e7_map, adj_k44, adj_shr)
    print("Explicit 16-root E7 4-coloring of Shrikhande graph: VERIFIED (PASS)")

    print("=== STEP 6: ALL-POSITIVE L(K_{p,p}) FAMILY (p = 3..30) ===")
    verify_lkpp_family(30)
    print("All-positive L(K_{p,p}) in D_{2p} for p=3..30: rank=2p-1, mult(-2)=(p-1)^2, chi=p (PASS)")

    print("=== STEP 7: E8 TIGHT-FRAME IDENTITY FOR M_8^{+/-} UNCOLORABILITY ===")
    verify_e8_tight_frame(e8)
    print("E8 tight-frame operator sum_{u in E8^+} u u^T = 30 I_8 and 56-regularity: VERIFIED (PASS)")

    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
