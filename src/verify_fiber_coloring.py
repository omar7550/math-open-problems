"""Exact zero-float verification suite for symmetric polynomial fiber-colorings.

Verifies four independent pillars of the diagonal multicolor Ramsey transfer theorem:
1. Lemma 1 (Totally Symmetric M-wise Interpolation over F_q):
   - Exact Gaussian elimination over F_p proving full rank M of the evaluation map
     ev: P_sym^{(r,b,d)} -> F_p^M on adversarial M-sets of distinct r-subsets
     (including equal-sum pairs in characteristic 2 and odd characteristics for r=2).
   - Direct construction and verification of elementary-symmetric separators h_j
     and Lagrange indicators g_i for r = 2, 3, 4.
2. Lemma 2 (Balancedness & Union-Density Inequality b*|I_H| <= a*|E_H|):
   - Exhaustive check over all 2^|I|-1 nonempty subsets S <= I for:
     * Theta path roots (P_ell, {u,v}) for ell = 2..8,
     * Complete bipartite star roots (K_{1,s}, leaves) for s = 2..5,
     * Jiang-Qiu spider roots S_{c,ell}^s for representative triples,
     * Conlon-Janzer rooted trees F_{r1,s1} for representative pairs,
     * Kang-Kim-Liu balanced trees D_{t,s} for representative pairs,
     * Recursive H_k balanced rooted bipartite graphs hitting rational densities
       3/2, 5/3, 7/4, 8/5, 11/7, 13/8,
     * Complete r-partite hypergraph roots K_{s_1,...,s_{r-1},1}^{(r)}.
   - Exhaustive enumeration of ALL admissible overlap partitions pi of [m] x I
     confirming b*v_pi <= a*e_pi for every pattern.
3. Concrete Finite-Field Symmetric Polynomial Fiber-Colorings:
   - Explicit exact fiber-colorings of K_{p^b} (r=2) and K_{p^b}^{(3)} (r=3),
     certifying symmetry, exact partition of all edges across p^a colors, and
     exact maximum rooted-copy multiplicity max_{r_bar, c} |W_{r_bar, c}| across
     every root tuple and every color class simultaneously.
4. Exact Integer Arithmetic Checks:
   - Bertrand's postulate reduction ((2q)^a > k and q^a <= k) for a = 1..5,
   - Exact complexity bounds M_1, M_2 and Bell numbers B_{m*v} for theta roots.

Standard-library only (sys), zero floats, zero '/' division, zero assert.
"""

import sys


def fail(msg):
    sys.stderr.write("VERIFICATION FAILED: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def comb(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def bell_number(n):
    # Exact Bell number via Bell triangle (integer addition only)
    if n == 0:
        return 1
    row = [1]
    for _ in range(1, n):
        nxt = [row[-1]]
        for x in row:
            nxt.append(nxt[-1] + x)
        row = nxt
    return row[-1]


def mod_inv(a, p):
    a = a % p
    check(a != 0, "Attempted modular inverse of 0")
    return pow(a, p - 2, p)


def gf_rank(matrix, p):
    # Exact Gaussian elimination over F_p (integer arithmetic only)
    rows = [r[:] for r in matrix]
    nrows = len(rows)
    if nrows == 0:
        return 0
    ncols = len(rows[0])
    rank = 0
    for col in range(ncols):
        pivot = -1
        for r in range(rank, nrows):
            if rows[r][col] % p != 0:
                pivot = r
                break
        if pivot == -1:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inv_pv = mod_inv(rows[rank][col], p)
        for c in range(col, ncols):
            rows[rank][c] = (rows[rank][c] * inv_pv) % p
        for r in range(nrows):
            if r != rank and rows[r][col] % p != 0:
                factor = rows[r][col] % p
                for c in range(col, ncols):
                    rows[r][c] = (rows[r][c] - factor * rows[rank][c]) % p
        rank += 1
        if rank == nrows:
            break
    return rank


def gen_exponents(b, d):
    # All exponent tuples (e_0, ..., e_{b-1}) with sum <= d
    res = []

    def rec(idx, rem, cur):
        if idx == b:
            res.append(tuple(cur))
            return
        for e in range(rem + 1):
            cur.append(e)
            rec(idx + 1, rem - e, cur)
            cur.pop()

    rec(0, d, [])
    return res


def eval_monomial(vec, exp, p):
    val = 1
    for x, e in zip(vec, exp):
        if e > 0:
            val = (val * pow(x, e, p)) % p
    return val


def sym2_basis(b, d):
    # Canonical unordered pairs {alpha, beta} of exponent tuples with |alpha|,|beta| <= d
    exps = gen_exponents(b, d)
    basis = []
    for i in range(len(exps)):
        for j in range(i, len(exps)):
            basis.append((exps[i], exps[j]))
    return basis


def eval_sym2_basis(basis, u, v, p):
    row = []
    for a_exp, b_exp in basis:
        t1 = (eval_monomial(u, a_exp, p) * eval_monomial(v, b_exp, p)) % p
        if a_exp == b_exp:
            row.append(t1)
        else:
            t2 = (eval_monomial(v, a_exp, p) * eval_monomial(u, b_exp, p)) % p
            row.append((t1 + t2) % p)
    return row


def find_separator_r2(pair_i, pair_j, b, p):
    # Constructive proof of Lemma 1 for r = 2 over ANY F_p (p >= 2)
    ui, vi = pair_i
    uj, vj = pair_j
    sum_i = tuple((ui[c] + vi[c]) % p for c in range(b))
    sum_j = tuple((uj[c] + vj[c]) % p for c in range(b))
    if sum_i != sum_j:
        for c in range(b):
            if sum_i[c] != sum_j[c]:
                const = sum_j[c]
                return ("sum", c, const)
    # Case 2: sum_i == sum_j. Find linear functional lambda separating ui from {uj, vj}
    total = pow(p, b)
    for code in range(1, total):
        lam = []
        tmp = code
        for _ in range(b):
            lam.append(tmp % p)
            tmp //= p
        lui = sum(lam[c] * ui[c] for c in range(b)) % p
        luj = sum(lam[c] * uj[c] for c in range(b)) % p
        lvj = sum(lam[c] * vj[c] for c in range(b)) % p
        if lui != luj and lui != lvj:
            lvi = sum(lam[c] * vi[c] for c in range(b)) % p
            prod_i = (lui * lvi) % p
            prod_j = (luj * lvj) % p
            check(prod_i != prod_j, "Case 2 product collision")
            return ("prod", tuple(lam), prod_j)
    fail("Failed to find degree-(1,1) symmetric separator for r=2")


def eval_separator_r2(sep, pair, p):
    u, v = pair
    if sep[0] == "sum":
        _, c, const = sep
        return (u[c] + v[c] - const) % p
    _, lam, const = sep
    lu = sum(lam[c] * u[c] for c in range(len(lam))) % p
    lv = sum(lam[c] * v[c] for c in range(len(lam))) % p
    return (lu * lv - const) % p


def elem_sym(vals, s, p):
    # s-th elementary symmetric polynomial of vals mod p
    dp = [0] * (s + 1)
    dp[0] = 1
    for x in vals:
        for k in range(s, 0, -1):
            dp[k] = (dp[k] + dp[k - 1] * x) % p
    return dp[s] % p


def all_permutations(seq):
    if len(seq) <= 1:
        return [tuple(seq)]
    out = []
    for i in range(len(seq)):
        rest = seq[:i] + seq[i + 1:]
        for perm in all_permutations(rest):
            out.append((seq[i],) + perm)
    return out


def find_separator_general_r(set_i, set_j, b, p):
    # Constructive proof of Lemma 1 for general r >= 2 when p >= C(2r, 2)
    union_pts = list({pt for pt in set_i} | {pt for pt in set_j})
    r = len(set_i)
    total = pow(p, b)
    for code in range(1, total):
        lam = []
        tmp = code
        for _ in range(b):
            lam.append(tmp % p)
            tmp //= p
        imgs = [sum(lam[c] * pt[c] for c in range(b)) % p for pt in union_pts]
        if len(set(imgs)) == len(union_pts):
            img_i = [sum(lam[c] * pt[c] for c in range(b)) % p for pt in set_i]
            img_j = [sum(lam[c] * pt[c] for c in range(b)) % p for pt in set_j]
            for s in range(1, r + 1):
                ei = elem_sym(img_i, s, p)
                ej = elem_sym(img_j, s, p)
                if ei != ej:
                    return (tuple(lam), s, ej)
    fail("Failed to find general-r symmetric separator")


def eval_separator_general_r(sep, rset, p):
    lam, s, const = sep
    vals = [sum(lam[c] * pt[c] for c in range(len(lam))) % p for pt in rset]
    return (elem_sym(vals, s, p) - const) % p


def check_pillar_1_interpolation():
    # 1A: Exact Gaussian elimination rank test for r = 2 over F_2, F_3, F_5, F_7
    cases_r2 = [
        # (p, b, d, list_of_M_pairs)
        # Adversarial equal-sum pairs over F_2 (b=3):
        # all 3 pairs sum to (1,1,1) mod 2!
        (2, 3, 2, [
            ((0, 0, 0), (1, 1, 1)),
            ((1, 0, 0), (0, 1, 1)),
            ((0, 1, 0), (1, 0, 1)),
        ]),
        # 4 distinct pairs over F_2 (b=3), all summing to (1,1,1) mod 2!
        (2, 3, 3, [
            ((0, 0, 0), (1, 1, 1)),
            ((1, 0, 0), (0, 1, 1)),
            ((0, 1, 0), (1, 0, 1)),
            ((0, 0, 1), (1, 1, 0)),
        ]),
        # Over F_3 (b=2), 4 distinct pairs (including equal-sum pairs and shared vertices)
        (3, 2, 3, [
            ((0, 0), (1, 1)),
            ((1, 0), (0, 1)),
            ((2, 0), (2, 1)),
            ((0, 0), (2, 2)),
        ]),
    ]
    # Add F_5 (b=2, d=3, M=4) and F_7 (b=2, d=2, M=3)
    cases_r2.append((5, 2, 3, [
        ((0, 0), (1, 2)),
        ((1, 0), (0, 2)),
        ((2, 1), (4, 1)),
        ((3, 0), (3, 2)),
    ]))
    cases_r2.append((7, 2, 2, [
        ((1, 2), (4, 5)),
        ((2, 3), (3, 4)),
        ((0, 6), (5, 1)),
    ]))

    r2_rank_checks = 0
    for p, b, d, pairs in cases_r2:
        M = len(pairs)
        check(d >= M - 1, "Need d >= M - 1")
        # Ensure all pairs are distinct unordered pairs of distinct vectors
        norm = set()
        for u, v in pairs:
            check(u != v, "Loop pair in test")
            norm.add((u, v) if u < v else (v, u))
        check(len(norm) == M, "Duplicate pair in test")

        # 1) Verify full rank M of evaluation matrix on P_sym^{(2,b,d)}
        basis = sym2_basis(b, d)
        mat = [eval_sym2_basis(basis, u, v, p) for (u, v) in pairs]
        rk = gf_rank(mat, p)
        check(rk == M, f"Rank mismatch for r=2, p={p}, b={b}, d={d}: got {rk} != {M}")

        # 2) Verify symmetry of evaluation on swapped pairs
        for (u, v), row in zip(pairs, mat):
            row_swapped = eval_sym2_basis(basis, v, u, p)
            check(row == row_swapped, "Symmetry violation in sym2 basis")

        # 3) Verify constructive Lagrange indicator g_i(X,Y) = prod_{j!=i} h_j(X,Y)
        for i in range(M):
            seps = [find_separator_r2(pairs[i], pairs[j], b, p) for j in range(M) if j != i]
            for k in range(M):
                val = 1
                val_swap = 1
                for sep in seps:
                    val = (val * eval_separator_r2(sep, pairs[k], p)) % p
                    val_swap = (val_swap * eval_separator_r2(sep, (pairs[k][1], pairs[k][0]), p)) % p
                check(val == val_swap, "Constructive indicator not symmetric")
                if k == i:
                    check(val != 0, "Constructive indicator vanished at target pair")
                else:
                    check(val == 0, "Constructive indicator nonzero off target pair")
        r2_rank_checks += 1

    # 1B: General r = 3 (p = 17 >= C(6,2) = 15) and r = 4 (p = 29 >= C(8,2) = 28)
    general_r_cases = [
        (3, 17, 2, [
            ((0, 0), (1, 0), (0, 1)),
            ((0, 0), (1, 0), (1, 1)),
            ((2, 3), (5, 7), (11, 13)),
            ((0, 0), (2, 1), (15, 16)),  # sums to (0,0) mod 17
        ]),
        (4, 29, 2, [
            ((0, 0), (1, 0), (0, 1), (1, 1)),
            ((0, 0), (1, 0), (0, 1), (2, 2)),
            ((3, 5), (7, 11), (13, 17), (19, 23)),
        ]),
    ]
    gen_r_checks = 0
    for r, p, b, rsets in general_r_cases:
        check(p >= comb(2 * r, 2), "Prime below C(2r, 2)")
        M = len(rsets)
        for i in range(M):
            seps = [find_separator_general_r(rsets[i], rsets[j], b, p) for j in range(M) if j != i]
            for k in range(M):
                val_ref = 1
                for sep in seps:
                    val_ref = (val_ref * eval_separator_general_r(sep, rsets[k], p)) % p
                if k == i:
                    check(val_ref != 0, f"r={r} indicator vanished at target")
                else:
                    check(val_ref == 0, f"r={r} indicator nonzero off target")
                # Check invariance under ALL r! permutations of rsets[k]
                for perm in all_permutations(rsets[k]):
                    val_p = 1
                    for sep in seps:
                        val_p = (val_p * eval_separator_general_r(sep, perm, p)) % p
                    check(val_p == val_ref, f"r={r} indicator not totally symmetric")
        gen_r_checks += 1

    return r2_rank_checks, gen_r_checks


def verify_balanced(name, roots, internal, edges, a, b):
    # Exact check: a * e_F(S) >= b * |S| for all nonempty S <= internal, equality at S = internal
    root_set = set(roots)
    int_list = list(internal)
    v = len(int_list)
    # Edges incident to at least one internal vertex
    e_inc_all = [e for e in edges if any(x not in root_set for x in e)]
    e0 = len(e_inc_all)
    check(b * v == a * e0, f"{name}: density mismatch b*v={b*v} != a*e0={a*e0}")
    for mask in range(1, 1 << v):
        S = {int_list[i] for i in range(v) if (mask >> i) & 1}
        e_S = sum(1 for e in e_inc_all if any(x in S for x in e))
        check(a * e_S >= b * len(S), f"{name}: unbalanced at S={S}: a*e_S={a*e_S} < b*|S|={b*len(S)}")
    return (len(roots), v, e0, a, b)


def build_theta_path(ell):
    # Path of length ell: 0 - 1 - ... - ell, roots = {0, ell}
    roots = [0, ell]
    internal = list(range(1, ell))
    edges = [(i, i + 1) for i in range(ell)]
    return roots, internal, edges, ell - 1, ell


def build_k_1_s(s):
    # Star K_{1,s}: center 0 (internal), leaves 1..s (roots)
    roots = list(range(1, s + 1))
    internal = [0]
    edges = [(0, i) for i in range(1, s + 1)]
    return roots, internal, edges, 1, s


def build_spider(s, ell, c):
    # Jiang-Qiu s-legged spider S_{c,ell}^s: 1 leg of length c, s-1 legs of length ell
    # Center is 0; leaves are roots
    nxt = 1
    roots = []
    internal = [0]
    edges = []
    leg_lens = [c] + [ell] * (s - 1)
    for L in leg_lens:
        prev = 0
        for step in range(1, L + 1):
            u = nxt
            nxt += 1
            edges.append((prev, u))
            if step == L:
                roots.append(u)
            else:
                internal.append(u)
            prev = u
    v = len(internal)
    e0 = len(edges)
    # Reduce b/a = e0/v
    g = gcd(e0, v)
    return roots, internal, edges, v // g, e0 // g


def build_conlon_janzer_tree(r1, s1):
    # F_{r1, s1}: center y=0, z_1..z_{r1} internal, w_{i,j} roots (1<=i<=r1, 1<=j<=s1)
    internal = [0] + list(range(1, r1 + 1))
    roots = []
    edges = [(0, i) for i in range(1, r1 + 1)]
    nxt = r1 + 1
    for i in range(1, r1 + 1):
        for _ in range(s1):
            roots.append(nxt)
            edges.append((i, nxt))
            nxt += 1
    v = len(internal)
    e0 = len(edges)
    g = gcd(e0, v)
    return roots, internal, edges, v // g, e0 // g


def build_kkl_tree(t, s):
    # Kang-Kim-Liu D_{t,s}: t-star (t+1 internal vertices), s root leaves on EACH of the t+1 vertices
    internal = list(range(t + 1))
    roots = []
    edges = [(0, i) for i in range(1, t + 1)]
    nxt = t + 1
    for i in range(t + 1):
        for _ in range(s):
            roots.append(nxt)
            edges.append((i, nxt))
            nxt += 1
    v = len(internal)
    e0 = len(edges)
    g = gcd(e0, v)
    return roots, internal, edges, v // g, e0 // g


def apply_cjjkl_op(roots, internal, edges, bipartition, k):
    # CJJKL operator (H, R) -> (H_k, R_k):
    # Replace each edge by a path of length k, add two new roots x, y joined to sides A, B
    root_set = set(roots)
    nxt = max(list(roots) + list(internal)) + 1
    new_roots = list(roots)
    new_internal = list(internal)
    new_edges = []
    new_bip = {}

    if k % 2 == 1:
        for u in list(roots) + list(internal):
            new_bip[u] = bipartition[u]
        x = nxt
        y = nxt + 1
        nxt += 2
        new_roots.extend([x, y])
        new_bip[x] = 1
        new_bip[y] = 0
        for u in list(roots) + list(internal):
            if bipartition[u] == 0:
                new_edges.append((u, x))
            else:
                new_edges.append((u, y))
    else:
        for u in list(roots) + list(internal):
            new_bip[u] = 0
        x = nxt
        y = nxt + 1
        nxt += 2
        new_roots.extend([x, y])
        new_bip[x] = 1
        new_bip[y] = 1
        for u in list(roots) + list(internal):
            if bipartition[u] == 0:
                new_edges.append((u, x))
            else:
                new_edges.append((u, y))

    for u, v in edges:
        both_roots = (u in root_set) and (v in root_set)
        prev = u
        cur_side = new_bip[u]
        for step in range(1, k):
            w = nxt
            nxt += 1
            cur_side = 1 - cur_side
            new_bip[w] = cur_side
            if both_roots:
                new_roots.append(w)
            else:
                new_internal.append(w)
            new_edges.append((prev, w))
            prev = w
        new_edges.append((prev, v))

    # Verify bipartiteness of H_k
    for u, v in new_edges:
        check(new_bip[u] != new_bip[v], "H_k bipartition failed")

    return new_roots, new_internal, new_edges, new_bip


def build_cjjkl_for_ratio(b_target, a_target):
    # Recursive construction from CJJKL Prop 2.3: returns (roots, internal, edges, bip) with rho = b/a
    if a_target == b_target:
        # Base K_2 rooted on 1 endpoint
        return [0], [1], [(0, 1)], {0: 0, 1: 1}
    d = b_target - a_target
    k = (a_target + d - 1) // d
    c = a_target - (k - 1) * d
    roots, internal, edges, bip = build_cjjkl_for_ratio(d, c)
    return apply_cjjkl_op(roots, internal, edges, bip, k)


def build_complete_r_partite_root(part_sizes):
    # R = A_1 u ... u A_{r-1}, |A_i| = s_i, single internal vertex 0
    internal = [0]
    parts = []
    nxt = 1
    roots = []
    for s in part_sizes:
        part = list(range(nxt, nxt + s))
        nxt += s
        parts.append(part)
        roots.extend(part)
    # Cartesian product of parts
    tuples = [()]
    for part in parts:
        tuples = [t + (x,) for t in tuples for x in part]
    edges = [tuple(sorted((0,) + t)) for t in tuples]
    S = len(edges)
    return roots, internal, edges, 1, S


def gcd(x, y):
    while y:
        x, y = y, x % y
    return x


def enumerate_overlap_partitions(roots, internal, edges, a, b, m):
    # Enumerate all set partitions pi of [m] x I where vertices within the same copy j
    # remain distinct, and verify b * v_pi <= a * e_pi for EVERY partition!
    root_set = set(roots)
    e_inc = [e for e in edges if any(x not in root_set for x in e)]
    int_idx = {u: idx for idx, u in enumerate(internal)}
    v = len(internal)
    count = 0

    # Build partition copy by copy; block IDs are 0, 1, ...
    # For copy j, assign each internal vertex either an existing block ID (distinct within copy j)
    # or a fresh block ID.
    def rec(copy_idx, next_block, assignments):
        nonlocal count
        if copy_idx == m:
            # Compute distinct union edges
            union_edges = set()
            for j in range(m):
                amap = assignments[j]
                for e in e_inc:
                    mapped = tuple(sorted(
                        ("R", x) if x in root_set else ("I", amap[int_idx[x]])
                        for x in e
                    ))
                    union_edges.add(mapped)
            v_pi = next_block
            e_pi = len(union_edges)
            check(b * v_pi <= a * e_pi, f"Lemma 2 failed at pi: b*v={b*v_pi} > a*e={a*e_pi}")
            count += 1
            return

        # Assign internal vertices of copy copy_idx injectively
        def assign_copy(pos, cur_next, cur_assign, used):
            if pos == v:
                assignments.append(tuple(cur_assign))
                rec(copy_idx + 1, cur_next, assignments)
                assignments.pop()
                return
            # Reuse an existing block not yet used in this copy
            for blk in range(cur_next):
                if blk not in used:
                    used.add(blk)
                    cur_assign.append(blk)
                    assign_copy(pos + 1, cur_next, cur_assign, used)
                    cur_assign.pop()
                    used.remove(blk)
            # Open a fresh canonical block
            used.add(cur_next)
            cur_assign.append(cur_next)
            assign_copy(pos + 1, cur_next + 1, cur_assign, used)
            cur_assign.pop()
            used.remove(cur_next)

        assign_copy(0, next_block, [], set())

    rec(0, 0, [])
    return count


def check_pillar_2_balancedness():
    checked_graphs = 0
    # 1) Theta paths P_2 .. P_8
    for ell in range(2, 9):
        roots, internal, edges, a, b = build_theta_path(ell)
        verify_balanced(f"P_{ell}", roots, internal, edges, a, b)
        checked_graphs += 1

    # 2) Complete bipartite stars K_{1,s}, s = 2..5
    for s in range(2, 6):
        roots, internal, edges, a, b = build_k_1_s(s)
        verify_balanced(f"K_{{1,{s}}}", roots, internal, edges, a, b)
        checked_graphs += 1

    # 3) Jiang-Qiu spiders S_{c,ell}^s
    for s, ell, c in [(2, 2, 1), (3, 2, 1), (3, 3, 2), (4, 3, 2), (4, 4, 3)]:
        roots, internal, edges, a, b = build_spider(s, ell, c)
        verify_balanced(f"S_{{{c},{ell}}}^{s}", roots, internal, edges, a, b)
        checked_graphs += 1

    # 4) Conlon-Janzer trees F_{r1,s1}
    for r1, s1 in [(3, 1), (4, 1), (4, 2), (5, 2), (5, 3)]:
        roots, internal, edges, a, b = build_conlon_janzer_tree(r1, s1)
        verify_balanced(f"F_{{{r1},{s1}}}", roots, internal, edges, a, b)
        checked_graphs += 1

    # 5) Kang-Kim-Liu trees D_{t,s}
    for t, s in [(1, 1), (2, 1), (2, 2), (3, 2), (4, 2)]:
        roots, internal, edges, a, b = build_kkl_tree(t, s)
        verify_balanced(f"D_{{{t},{s}}}", roots, internal, edges, a, b)
        checked_graphs += 1

    # 6) CJJKL recursive graphs hitting exact rational densities b/a
    for b_t, a_t in [(3, 2), (5, 3), (7, 4), (8, 5), (11, 7), (13, 8)]:
        roots, internal, edges, _ = build_cjjkl_for_ratio(b_t, a_t)
        verify_balanced(f"CJJKL({b_t}/{a_t})", roots, internal, edges, a_t, b_t)
        checked_graphs += 1

    # 7) Complete r-partite hypergraph roots
    for ps in [(2, 2), (2, 3), (3, 3), (2, 2, 2)]:
        roots, internal, edges, a, b = build_complete_r_partite_root(ps)
        verify_balanced(f"K_{ps}^({len(ps)+1})", roots, internal, edges, a, b)
        checked_graphs += 1

    # Exhaustive overlap-partition Lemma 2 checks
    overlap_totals = {}
    for label, builder, m in [
        ("P_3 (m=3)", lambda: build_theta_path(3), 3),
        ("P_4 (m=2)", lambda: build_theta_path(4), 2),
        ("S_{1,2}^3 (m=2)", lambda: build_spider(3, 2, 1), 2),
        ("K_{2,2,1}^{(3)} (m=4)", lambda: build_complete_r_partite_root((2, 2)), 4),
    ]:
        roots, internal, edges, a, b = builder()
        cnt = enumerate_overlap_partitions(roots, internal, edges, a, b, m)
        check(cnt > 0, f"Zero partitions for {label}")
        overlap_totals[label] = cnt

    return checked_graphs, overlap_totals


def check_pillar_3_concrete_fiber_colorings():
    # Concrete finite-field symmetric polynomial fiber-colorings on K_N and K_N^{(3)}
    results = []

    # Case A: r=2, ell=2 (K_{2,3} = theta_{3,2}), b=2, a=1, p=5 -> N=25, k=5 (4 active colors)
    # Anisotropic symmetric quadratic form P(x,y) = (x0-y0)^2 + 2*(x1-y1)^2 mod 5
    # (-2 = 3 is a non-square mod 5, so color 0 is empty and distinct circles meet in <= 2 points)
    p = 5
    verts2 = [(x, y) for x in range(p) for y in range(p)]
    N2 = len(verts2)
    adj_by_color = [[[] for _ in range(N2)] for _ in range(p)]
    total_edges = 0
    for i in range(N2):
        xi0, xi1 = verts2[i]
        for j in range(i + 1, N2):
            xj0, xj1 = verts2[j]
            c_ij = ((xi0 - xj0) * (xi0 - xj0) + 2 * (xi1 - xj1) * (xi1 - xj1)) % p
            c_ji = ((xj0 - xi0) * (xj0 - xi0) + 2 * (xj1 - xi1) * (xj1 - xi1)) % p
            check(c_ij == c_ji, "Case A coloring not symmetric")
            adj_by_color[c_ij][i].append(j)
            adj_by_color[c_ij][j].append(i)
            total_edges += 1
    check(total_edges == comb(N2, 2), "Case A edge partition incomplete")
    # Exact max number of c-colored P_2 paths (common neighbors) over all (u,v,c)
    max_p2 = 0
    for c in range(p):
        adj = [set(nb) for nb in adj_by_color[c]]
        for u in range(N2):
            for v in range(u + 1, N2):
                cnt = len(adj[u] & adj[v])
                if cnt > max_p2:
                    max_p2 = cnt
    check(max_p2 == 2, f"Case A unexpected P_2 count: {max_p2}")
    results.append(("K_25 (5-color fiber, 4 active, r=2, P_2)", N2, p, total_edges, max_p2))

    # Case B: r=2, ell=3 (theta_{t,3}), b=3, a=2, p=3 -> N=27, k=9
    # Explicit symmetric polynomial map P=(f1,f2): F_3^3 x F_3^3 -> F_3^2
    p = 3
    verts3 = [(x, y, z) for x in range(p) for y in range(p) for z in range(p)]
    N3 = len(verts3)
    k3 = p * p
    adj3 = [[set() for _ in range(N3)] for _ in range(k3)]
    c1 = (0, 1, 2, 2, 0, 1, 0, 0, 1, 1, 0, 1, 0, 2, 0, 2, 0, 1, 2, 1, 2)
    c2 = (2, 0, 0, 0, 0, 1, 0, 0, 2, 1, 1, 2, 2, 0, 1, 0, 2, 0, 1, 0, 1)

    def eval_case_b(x, y):
        d0, d1, d2 = (x[0] - y[0]) % p, (x[1] - y[1]) % p, (x[2] - y[2]) % p
        s0, s1, s2 = (x[0] + y[0]) % p, (x[1] + y[1]) % p, (x[2] + y[2]) % p
        p0, p1, p2 = (x[0] * y[0]) % p, (x[1] * y[1]) % p, (x[2] * y[2]) % p
        feats = (
            (d0 * d0) % p, (d1 * d1) % p, (d2 * d2) % p,
            (d0 * d1) % p, (d1 * d2) % p, (d2 * d0) % p,
            s0, s1, s2, p0, p1, p2,
            (x[0] * y[1] + x[1] * y[0]) % p,
            (x[1] * y[2] + x[2] * y[1]) % p,
            (x[2] * y[0] + x[0] * y[2]) % p,
            (p0 * p1) % p, (p1 * p2) % p, (p2 * p0) % p,
            (s0 * p1) % p, (s1 * p2) % p, (s2 * p0) % p,
        )
        v1 = sum(a_i * b_i for a_i, b_i in zip(c1, feats)) % p
        v2 = sum(a_i * b_i for a_i, b_i in zip(c2, feats)) % p
        return v1, v2

    total_edges3 = 0
    for i in range(N3):
        for j in range(i + 1, N3):
            f1_ij, f2_ij = eval_case_b(verts3[i], verts3[j])
            f1_ji, f2_ji = eval_case_b(verts3[j], verts3[i])
            check(f1_ij == f1_ji and f2_ij == f2_ji, "Case B coloring not symmetric")
            col = f1_ij * p + f2_ij
            adj3[col][i].add(j)
            adj3[col][j].add(i)
            total_edges3 += 1
    check(total_edges3 == comb(N3, 2), "Case B edge partition incomplete")
    # Count exact max c-colored simple P_3 paths between any (u,v) across all 9 colors
    max_p3 = 0
    for col in range(k3):
        adj = adj3[col]
        for u in range(N3):
            for v in range(u + 1, N3):
                cnt = 0
                for w1 in adj[u]:
                    if w1 == v:
                        continue
                    for w2 in adj[w1]:
                        if w2 != u and w2 != v and (v in adj[w2]):
                            cnt += 1
                if cnt > max_p3:
                    max_p3 = cnt
    check(max_p3 == 5, f"Case B unexpected P_3 count: {max_p3}")
    results.append(("K_27 (9 colors, r=2, P_3)", N3, k3, total_edges3, max_p3))

    # Case C: r=3 (3-uniform hypergraph), b=2, a=1, p=3 -> N=9, k=3
    # Totally symmetric polynomial P(x,y,z) in F_3 on triples of F_3^2
    p = 3
    verts_h = [(x, y) for x in range(p) for y in range(p)]
    Nh = len(verts_h)
    edges_by_col = [set() for _ in range(p)]
    total_triples = 0
    for i in range(Nh):
        for j in range(i + 1, Nh):
            for l_idx in range(j + 1, Nh):
                pts = (verts_h[i], verts_h[j], verts_h[l_idx])

                def eval_p3(triple):
                    a0, a1 = triple[0]
                    b0, b1 = triple[1]
                    c0, c1 = triple[2]
                    e1_0 = (a0 + b0 + c0) % p
                    e2_0 = (a0 * b0 + b0 * c0 + c0 * a0) % p
                    e3_0 = (a0 * b0 * c0) % p
                    e1_1 = (a1 + b1 + c1) % p
                    e2_1 = (a1 * b1 + b1 * c1 + c1 * a1) % p
                    e3_1 = (a1 * b1 * c1) % p
                    cross = (a0 * a1 + b0 * b1 + c0 * c1) % p
                    return (e3_0 + e2_1 + e1_0 * e1_1 + cross * e2_0 + e3_1) % p

                col = eval_p3(pts)
                # Verify invariance under all 6 permutations
                for perm in all_permutations(pts):
                    check(eval_p3(perm) == col, "Case C hypergraph coloring not totally symmetric")
                edges_by_col[col].add((i, j, l_idx))
                total_triples += 1
    check(total_triples == comb(Nh, 3), "Case C triple partition incomplete")
    # Max common neighbors of any 2-by-2 root A1={u1,u2}, A2={v1,v2} (K_{2,2,t}^{(3)} fiber size)
    max_k22 = 0
    for col in range(p):
        eset = edges_by_col[col]
        for u1 in range(Nh):
            for u2 in range(u1 + 1, Nh):
                for v1 in range(Nh):
                    if v1 == u1 or v1 == u2:
                        continue
                    for v2 in range(v1 + 1, Nh):
                        if v2 == u1 or v2 == u2:
                            continue
                        cnt = 0
                        for x in range(Nh):
                            if x in (u1, u2, v1, v2):
                                continue
                            ok = True
                            for uu in (u1, u2):
                                for vv in (v1, v2):
                                    if tuple(sorted((x, uu, vv))) not in eset:
                                        ok = False
                                        break
                                if not ok:
                                    break
                            if ok:
                                cnt += 1
                        if cnt > max_k22:
                            max_k22 = cnt
    check(max_k22 == 1, f"Case C unexpected K_{{2,2,t}}^(3) fiber size: {max_k22}")
    results.append(("K_9^(3) (3 colors, r=3, K_{2,2,1}^(3))", Nh, p, total_triples, max_k22))

    return results


def is_prime(n):
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0:
        return False
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def iroot(k, a):
    # Exact floor(k^(1/a)) using integer binary search (zero floats!)
    lo = 0
    hi = 1
    while pow(hi, a) <= k:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if pow(mid, a) <= k:
            lo = mid
        else:
            hi = mid
    return lo


def check_pillar_4_bertrand_and_parameters():
    # Exact integer check of Bertrand's postulate step for a = 1..5
    # For n = floor(k^(1/a)) >= 2, any prime q with floor(n/2) < q <= 2*floor(n/2)
    # satisfies q^a <= k AND (2*q)^a > k (equivalently q > k^(1/a)/2)
    tested = 0
    for a in range(1, 6):
        k_min = pow(2, a)
        step = max(1, pow(3, a - 1))
        for j in range(1, 80):
            k = k_min + j * step
            n = iroot(k, a)
            check(pow(n, a) <= k < pow(n + 1, a), "iroot error")
            half = n // 2
            # Find first prime > half
            q = half + 1
            while not is_prime(q):
                q += 1
            check(q <= 2 * half, f"Bertrand failed for half={half}")
            check(pow(q, a) <= k, f"q^a > k for a={a}, k={k}, q={q}")
            check(pow(2 * q, a) > k, f"(2q)^a <= k for a={a}, k={k}, q={q}")
            tested += 1

    # Exact complexity & moment-order table for theta graphs ell = 2..6
    theta_params = []
    for ell in range(2, 7):
        r = 2
        r0 = 2
        v = ell - 1
        e0 = ell
        a = ell - 1
        b = ell
        m = b * r0 + a + 1
        d = m * e0 - 1
        M1 = max(b * v, a * e0, r * d)
        K = v * r0 + comb(v, 2)
        M2 = max(b * v, pow(b, K), K)
        M = max(M1, M2)
        check(m == 3 * ell, "m != 3*ell for theta")
        check(d == 3 * ell * ell - 1, "d != 3*ell^2 - 1 for theta")
        theta_params.append((ell, m, d, M1, K, M))

    # Also verify exact Bell numbers for small mv
    check(bell_number(1) == 1, "B_1")
    check(bell_number(2) == 2, "B_2")
    check(bell_number(3) == 5, "B_3")
    check(bell_number(4) == 15, "B_4")
    check(bell_number(5) == 52, "B_5")
    check(bell_number(6) == 203, "B_6")
    check(bell_number(10) == 115975, "B_10")

    return tested, theta_params


def main():
    r2_cnt, gen_r_cnt = check_pillar_1_interpolation()
    bal_cnt, overlap_totals = check_pillar_2_balancedness()
    fiber_results = check_pillar_3_concrete_fiber_colorings()
    bertrand_cnt, theta_params = check_pillar_4_bertrand_and_parameters()

    print("SYMMETRIC POLYNOMIAL FIBER-COLORING VERIFICATION: ALL CHECKS PASSED")
    print(f"Pillar 1 (Interpolation): r=2 exact rank+indicator cases={r2_cnt}, general r in {{3,4}} indicator cases={gen_r_cnt}")
    print(f"Pillar 2 (Balancedness): rooted graphs/hypergraphs verified={bal_cnt}")
    for label, cnt in overlap_totals.items():
        print(f"  Overlap-partition Lemma 2 [{label}]: {cnt} admissible partitions verified")
    print("Pillar 3 (Concrete finite-field symmetric fiber-colorings):")
    for label, N, k, edges, max_w in fiber_results:
        print(f"  {label}: N={N}, k={k}, edges={edges}, max_{{r_bar,c}} |W_{{r_bar,c}}|={max_w}")
    print(f"Pillar 4 (Exact integer Bertrand + complexity): {bertrand_cnt} (a,k) pairs verified")
    for ell, m, d, M1, K, M in theta_params:
        print(f"  Theta ell={ell}: m={m}, d={d}, M1={M1}, K={K}, M={M}")


if __name__ == "__main__":
    main()
