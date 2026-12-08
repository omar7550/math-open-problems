"""Exact zero-import integer verification for highly transitive subsets of S_n.

Verifies the following finite cases and parameter ranges:
1. Sharp upper threshold at k = n - 2 for n = 3, 4, 5: the only nonempty
   (n - 2)-transitive subsets of S_n are A_n, S_n \\ A_n, and S_n.
2. Explicit (n - 3)-transitive and maximally partition-transitive witnesses Y_A
   for n = 4, 5, 6 (A = {0} and A = {0, 1}), across all partitions of n.
3. Complete classification of maximally partition-transitive subsets of S_4
   via exact integer linear algebra over the incidence nullspace (84 total:
   empty, S_4, A_4, S_4 \\ A_4, plus exactly 80 sign-twisted 1-dictatorships),
   and exact verification of all 250 nontrivial sign-twisted 1-dictatorships
   in S_5.
4. Sign-twisted 2-junta witness in S_6 (2-transitive, lambda-transitive for
   all partitions with at most 3 parts, not 3-transitive).
5. Multi-block parity witnesses of sub-half density 1/4 in S_6 (both uniform
   and non-constant sign maps, both verified not 2-transitive) and S_7, and
   exact integer threshold verification for 54 <= n <= 1024 (and failure at 53).
"""


def factorial(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def all_permutations(items):
    items = list(items)
    if len(items) <= 1:
        return [tuple(items)]
    out = []
    for idx in range(len(items)):
        head = items[idx]
        rest = items[:idx] + items[idx + 1:]
        for tail in all_permutations(rest):
            out.append((head,) + tail)
    return out


def k_tuples(n, k):
    if k == 0:
        return [()]
    out = []
    def backtrack(prefix, used):
        if len(prefix) == k:
            out.append(tuple(prefix))
            return
        for x in range(n):
            if not (used & (1 << x)):
                prefix.append(x)
                backtrack(prefix, used | (1 << x))
                prefix.pop()
    backtrack([], 0)
    return out


def inversion_parity(seq):
    inv = 0
    m = len(seq)
    for i in range(m):
        si = seq[i]
        for j in range(i + 1, m):
            if si > seq[j]:
                inv += 1
    return inv & 1


def perm_sign(pi):
    return 1 if inversion_parity(pi) == 0 else -1


def all_partitions(n, max_part=None):
    if max_part is None:
        max_part = n
    if n == 0:
        return [()]
    out = []
    start = n if n < max_part else max_part
    for p in range(start, 0, -1):
        for tail in all_partitions(n - p, p):
            out.append((p,) + tail)
    return out


def content_sum(lam):
    total = 0
    for i, part in enumerate(lam):
        row = i + 1
        for col in range(1, part + 1):
            total += col - row
    return total


def ordered_set_partitions(n, lam):
    """Generate all ordered set partitions (P_1, ..., P_l) of {0, ..., n-1} of shape lam."""
    out = []
    parts_count = len(lam)

    def choose_subsets(elems, size):
        if size == 0:
            return [()]
        if len(elems) < size:
            return []
        res = []
        def rec(start, cur):
            if len(cur) == size:
                res.append(tuple(cur))
                return
            limit = len(elems) - (size - len(cur)) + 1
            for idx in range(start, limit):
                cur.append(elems[idx])
                rec(idx + 1, cur)
                cur.pop()
        rec(0, [])
        return res

    def build(part_idx, remaining, acc):
        if part_idx == parts_count:
            out.append(tuple(acc))
            return
        size = lam[part_idx]
        for chosen in choose_subsets(remaining, size):
            chosen_set = set(chosen)
            next_rem = [x for x in remaining if x not in chosen_set]
            acc.append(chosen)
            build(part_idx + 1, next_rem, acc)
            acc.pop()

    build(0, list(range(n)), [])
    return out


def is_lambda_transitive(Y, n, lam):
    """Exact check of lambda-transitivity on all pairs of ordered set partitions of shape lam."""
    osps = ordered_set_partitions(n, lam)
    osp_index = {p: idx for idx, p in enumerate(osps)}
    num_osps = len(osps)
    # Count mappings P -> Q for all pi in Y
    counts = [[0] * num_osps for _ in range(num_osps)]
    for pi in Y:
        for p_idx, P in enumerate(osps):
            img = tuple(tuple(sorted(pi[x] for x in block)) for block in P)
            q_idx = osp_index[img]
            counts[p_idx][q_idx] += 1
    first = counts[0][0]
    if first <= 0:
        return False, 0
    for row in counts:
        for val in row:
            if val != first:
                return False, -1
    return True, first


def is_k_transitive(Y, n, k):
    """Exact check of k-transitivity on all pairs of ordered k-tuples of distinct elements."""
    tups = k_tuples(n, k)
    tup_index = {t: idx for idx, t in enumerate(tups)}
    m = len(tups)
    counts = [[0] * m for _ in range(m)]
    for pi in Y:
        for a_idx, a in enumerate(tups):
            b = tuple(pi[x] for x in a)
            counts[a_idx][tup_index[b]] += 1
    first = counts[0][0]
    if first <= 0:
        return False, 0
    for row in counts:
        for val in row:
            if val != first:
                return False, -1
    return True, first


def check_nm2_threshold():
    """Verify Theorem 1.1(a) exhaustively for n = 3, 4, 5."""
    # For any (n-2)-transitive subset Y of S_n with parameter r in {1, 2}:
    # every fiber of an (n-2)-tuple pair (alpha, beta) is a pair {pi, pi o (u v)}.
    # We enumerate ALL subsets Y of S_n satisfying uniform fiber count r in {1, 2}.
    for n in (3, 4, 5):
        Sn = all_permutations(range(n))
        perm_to_idx = {p: i for i, p in enumerate(Sn)}
        size_sn = len(Sn)
        # Build all transposition-pair fibers from (n-2)-tuples
        # Each fiber is {idx(pi), idx(pi o (u v))} for every pi and every transposition (u v).
        adj = [set() for _ in range(size_sn)]
        for i, p in enumerate(Sn):
            for u in range(n):
                for v in range(u + 1, n):
                    q = list(p)
                    q[u], q[v] = q[v], q[u]
                    j = perm_to_idx[tuple(q)]
                    adj[i].add(j)
        # Check r = 1 and r = 2 via exact backtracking/2-coloring on the transposition Cayley graph
        found = []
        for r in (1, 2):
            if r == 2:
                # Every pair {i, j} must have 2 elements in Y -> Y = S_n
                found.append(frozenset(Sn))
                continue
            # r = 1: for every edge (i, j) in adj, exactly one of i, j is in Y.
            # Try both assignments for vertex 0 and propagate deterministically.
            for init_val in (0, 1):
                color = [-1] * size_sn
                color[0] = init_val
                stack = [0]
                consistent = True
                while stack and consistent:
                    u = stack.pop()
                    for w in adj[u]:
                        target = 1 - color[u]
                        if color[w] == -1:
                            color[w] = target
                            stack.append(w)
                        elif color[w] != target:
                            consistent = False
                            break
                if consistent and all(c != -1 for c in color):
                    Y = frozenset(Sn[i] for i in range(size_sn) if color[i] == 1)
                    found.append(Y)
        An = frozenset(p for p in Sn if perm_sign(p) == 1)
        Sn_minus_An = frozenset(p for p in Sn if perm_sign(p) == -1)
        expected = {An, Sn_minus_An, frozenset(Sn)}
        if set(found) != expected:
            raise RuntimeError(f"Unexpected (n-2)-transitive subsets for n={n}")
        # Also verify directly that every found set IS (n-2)-transitive
        for Y in expected:
            ok, mult = is_k_transitive(Y, n, n - 2)
            expected_mult = 2 if len(Y) == size_sn else 1
            if not ok or mult != expected_mult:
                raise RuntimeError(f"Direct check failed for n={n}, |Y|={len(Y)}")
    print("CHECK 1 PASS: Exact (n-2)-transitivity threshold verified for n = 3, 4, 5 (only A_n, S_n \\ A_n, S_n).")


def check_ya_witnesses():
    """Verify Theorem 1.1(b): Y_A witnesses for n = 4, 5, 6 across all partitions."""
    for n in (4, 5, 6):
        Sn = all_permutations(range(n))
        An = set(p for p in Sn if perm_sign(p) == 1)
        Sn_minus_An = set(p for p in Sn if perm_sign(p) == -1)
        id_perm = tuple(range(n))
        parts = all_partitions(n)
        for A in ({0}, {0, 1}):
            Y_A = [p for p in Sn if (perm_sign(p) == 1 and p[0] in A) or (perm_sign(p) == -1 and p[0] not in A)]
            Y_set = set(Y_A)
            if len(Y_A) != factorial(n) // 2:
                raise RuntimeError(f"Wrong size for Y_A at n={n}")
            if id_perm not in Y_set:
                raise RuntimeError(f"Identity missing from Y_A at n={n}")
            if Y_set == An or Y_set == Sn_minus_An or len(Y_set) == len(Sn):
                raise RuntimeError(f"Trivial Y_A at n={n}")
            # Direct (n-3)-transitivity and floor((n-2)/2)-transitivity
            ok_nm3, mult_nm3 = is_k_transitive(Y_A, n, n - 3)
            if not ok_nm3 or mult_nm3 != 3:
                raise RuntimeError(f"Y_A failed (n-3)-transitivity at n={n}")
            k_fx = (n - 2) // 2
            ok_fx, mult_fx = is_k_transitive(Y_A, n, k_fx)
            if not ok_fx or mult_fx != factorial(n - k_fx) // 2:
                raise RuntimeError(f"Y_A failed floor((n-2)/2)-transitivity at n={n}")
            # Full partition-transitivity check for EVERY partition of n
            exceptional = {(1,) * n, (2,) + (1,) * (n - 2)}
            for lam in parts:
                ok_lam, mult_lam = is_lambda_transitive(Y_A, n, lam)
                if lam in exceptional:
                    if ok_lam:
                        raise RuntimeError(f"Y_A unexpectedly {lam}-transitive at n={n}")
                else:
                    exp_mult = 1
                    for part in lam:
                        exp_mult *= factorial(part)
                    exp_mult = exp_mult // 2
                    if not ok_lam or mult_lam != exp_mult:
                        raise RuntimeError(f"Y_A failed {lam}-transitivity at n={n}: got {(ok_lam, mult_lam)}, expected {exp_mult}")
                    # Verify nonnegative content-sum partitions are all covered
                if content_sum(lam) >= 0 and not ok_lam:
                    raise RuntimeError(f"Y_A failed nonnegative content-sum partition {lam} at n={n}")
    print("CHECK 2 PASS: Y_A verified for n = 4, 5, 6: (n-3)-transitive (r=3), floor((n-2)/2)-transitive, and lambda-transitive for every lambda != (1^n), (2,1^{n-2}).")


def int_gcd(a, b):
    a = -a if a < 0 else a
    b = -b if b < 0 else b
    while b:
        a, b = b, a % b
    return a


def check_classification_s4_and_s5():
    """Verify Theorem 1.2 exhaustively on S_4 (exact integer algebra) and all 250 witnesses on S_5."""
    # Part A: S_4 exhaustive search over ALL subsets Y of S_4 that are (3,1)- and (2,2)-transitive.
    n = 4
    S4 = all_permutations(range(4))
    # Build exact integer constraint matrix M x = 0 for x in R^24:
    # (3,1)-transitivity: 4 * sum_{pi(a)=b} x_pi - sum_{pi} x_pi = 0  for all a, b
    # (2,2)-transitivity: 6 * sum_{pi({a,b})={c,d}} x_pi - sum_{pi} x_pi = 0 for all 2-sets
    rows = []
    for a in range(4):
        for b in range(4):
            rows.append([4 - 1 if p[a] == b else -1 for p in S4])
    pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    for P in pairs:
        for Q in pairs:
            Qs = set(Q)
            rows.append([6 - 1 if {p[P[0]], p[P[1]]} == Qs else -1 for p in S4])

    # Fraction-free Gaussian elimination (exact integer arithmetic, zero division with '/')
    num_cols = 24
    mat = [list(r) for r in rows]
    pivot_cols = []
    r_idx = 0
    for col in range(num_cols):
        piv = -1
        for rr in range(r_idx, len(mat)):
            if mat[rr][col] != 0:
                piv = rr
                break
        if piv == -1:
            continue
        mat[r_idx], mat[piv] = mat[piv], mat[r_idx]
        pivot_cols.append(col)
        pv = mat[r_idx][col]
        for rr in range(len(mat)):
            if rr != r_idx and mat[rr][col] != 0:
                factor = mat[rr][col]
                g = int_gcd(pv, factor)
                mul_r = pv // g
                mul_p = factor // g
                row_rr = mat[rr]
                row_p = mat[r_idx]
                for c in range(num_cols):
                    row_rr[c] = row_rr[c] * mul_r - row_p[c] * mul_p
                # Reduce row by its GCD to keep integers tiny
                rg = 0
                for val in row_rr:
                    if val != 0:
                        rg = int_gcd(rg, val)
                if rg > 1:
                    for c in range(num_cols):
                        row_rr[c] = row_rr[c] // rg
        r_idx += 1

    rank = len(pivot_cols)
    free_cols = [c for c in range(num_cols) if c not in pivot_cols]
    null_dim = len(free_cols)
    if rank != 13 or null_dim != 11:
        raise RuntimeError(f"Unexpected rank/nullity on S_4: rank={rank}, null_dim={null_dim}")

    # For each pivot row i (pivot column pcol = pivot_cols[i]), we have:
    #   mat[i][pcol] * x[pcol] = - sum_{f in free_cols} mat[i][f] * x[f]
    # Test all 2^11 = 2048 binary assignments to x[free_cols] using exact integer divisibility!
    all_valid = set()
    for mask in range(1 << null_dim):
        x = [0] * num_cols
        for bit_pos, fc in enumerate(free_cols):
            if (mask >> bit_pos) & 1:
                x[fc] = 1
        ok = True
        for row_i, pcol in enumerate(pivot_cols):
            rhs = 0
            row = mat[row_i]
            for fc in free_cols:
                rhs -= row[fc] * x[fc]
            coeff = row[pcol]
            if rhs == 0:
                x[pcol] = 0
            elif rhs == coeff:
                x[pcol] = 1
            else:
                ok = False
                break
        if ok:
            all_valid.add(tuple(x))

    # Build theoretical family for n = 4: empty, S_4, A_4, S_4 \ A_4, and all sign-twisted 1-dictators
    expected = set()
    expected.add(tuple(0 for _ in S4))
    expected.add(tuple(1 for _ in S4))
    expected.add(tuple(1 if perm_sign(p) == 1 else 0 for p in S4))
    expected.add(tuple(1 if perm_sign(p) == -1 else 0 for p in S4))
    nontrivial_dictators = set()
    for i0 in range(4):
        for smask in range(1, (1 << 4) - 1):
            S = {j for j in range(4) if (smask >> j) & 1}
            v_row = tuple(1 if ((perm_sign(p) == 1 and p[i0] in S) or (perm_sign(p) == -1 and p[i0] not in S)) else 0 for p in S4)
            v_col = tuple(1 if ((perm_sign(p) == 1 and p.index(i0) in S) or (perm_sign(p) == -1 and p.index(i0) not in S)) else 0 for p in S4)
            nontrivial_dictators.add(v_row)
            nontrivial_dictators.add(v_col)
    expected |= nontrivial_dictators

    if len(all_valid) != 84:
        raise RuntimeError(f"Expected 84 subsets in S_4, found {len(all_valid)}")
    if len(nontrivial_dictators) != 80:
        raise RuntimeError(f"Expected 80 nontrivial sign-twisted 1-dictators in S_4, found {len(nontrivial_dictators)}")
    if all_valid != expected:
        raise RuntimeError("Exhaustive S_4 classification mismatch!")
    id_idx = S4.index((0, 1, 2, 3))
    nontrivial_with_id = sum(1 for v in nontrivial_dictators if v[id_idx] == 1)
    if nontrivial_with_id != 40:
        raise RuntimeError(f"Expected 40 nontrivial subsets containing id in S_4, got {nontrivial_with_id}")

    # Part B: S_5 exact count = 2*5*(2^5 - 5 - 2) = 250 (125 containing id), verify every one is (3,1,1)- and (2,2,1)-transitive
    S5 = all_permutations(range(5))
    dict5 = set()
    for i0 in range(5):
        for smask in range(1, (1 << 5) - 1):
            S = {j for j in range(5) if (smask >> j) & 1}
            v_row = tuple(1 if ((perm_sign(p) == 1 and p[i0] in S) or (perm_sign(p) == -1 and p[i0] not in S)) else 0 for p in S5)
            v_col = tuple(1 if ((perm_sign(p) == 1 and p.index(i0) in S) or (perm_sign(p) == -1 and p.index(i0) not in S)) else 0 for p in S5)
            dict5.add(v_row)
            dict5.add(v_col)
    if len(dict5) != 250:
        raise RuntimeError(f"Expected 250 nontrivial sign-twisted 1-dictators in S_5, got {len(dict5)}")
    id5_idx = S5.index((0, 1, 2, 3, 4))
    if sum(1 for v in dict5 if v[id5_idx] == 1) != 125:
        raise RuntimeError("Expected 125 nontrivial subsets containing id in S_5")
    # Verify all 250 are both 2-transitive ((3,1,1)) and (2,2,1)-transitive
    osps_311 = ordered_set_partitions(5, (3, 1, 1))
    osps_221 = ordered_set_partitions(5, (2, 2, 1))
    idx_311 = {p: i for i, p in enumerate(osps_311)}
    idx_221 = {p: i for i, p in enumerate(osps_221)}
    # Precompute action of each permutation in S5 on both OSP sets
    act_311 = []
    act_221 = []
    for p in S5:
        act_311.append([idx_311[tuple(tuple(sorted(p[x] for x in blk)) for blk in P)] for P in osps_311])
        act_221.append([idx_221[tuple(tuple(sorted(p[x] for x in blk)) for blk in P)] for P in osps_221])
    for v in dict5:
        c311 = [[0] * 20 for _ in range(20)]
        c221 = [[0] * 30 for _ in range(30)]
        for pi_idx, bit in enumerate(v):
            if bit:
                a3 = act_311[pi_idx]
                for r in range(20):
                    c311[r][a3[r]] += 1
                a2 = act_221[pi_idx]
                for r in range(30):
                    c221[r][a2[r]] += 1
        for row in c311:
            if any(x != 3 for x in row):
                raise RuntimeError("S_5 dictator failed (3,1,1)-transitivity")
        for row in c221:
            if any(x != 2 for x in row):
                raise RuntimeError("S_5 dictator failed (2,2,1)-transitivity")
    print("CHECK 3 PASS: Complete S_4 classification (84 total = 4 trivial + 80 sign-twisted 1-dictators, 40 containing id) and all 250 S_5 sign-twisted 1-dictators verified.")


def check_sign_twisted_juntas():
    """Verify Theorem 1.3: sign-twisted 2-junta in S_6 (k = 2 = floor((6-2)/2), l(lambda) <= 3)."""
    n = 6
    S6 = all_permutations(range(n))
    # Choose a 2-junta h depending genuinely on BOTH pi(0) and pi(1)
    active_pairs = {(0, 1), (0, 2), (1, 3), (4, 5)}
    Y_h = [p for p in S6 if perm_sign(p) * (1 if (p[0], p[1]) in active_pairs else -1) == 1]
    if len(Y_h) != 360:
        raise RuntimeError(f"Expected |Y_h| = 360, got {len(Y_h)}")
    if (0, 1, 2, 3, 4, 5) not in Y_h:
        raise RuntimeError("Identity missing from Y_h")
    for lam in all_partitions(n):
        if len(lam) <= 3:
            ok, mult = is_lambda_transitive(Y_h, n, lam)
            exp_mult = 1
            for part in lam:
                exp_mult *= factorial(part)
            exp_mult = exp_mult // 2
            if not ok or mult != exp_mult:
                raise RuntimeError(f"Sign-twisted 2-junta failed {lam}-transitivity in S_6")
    # Verify it is genuinely NOT 3-transitive (strictness at r = 2)
    ok3, _ = is_k_transitive(Y_h, n, 3)
    if ok3:
        raise RuntimeError("Sign-twisted 2-junta unexpectedly 3-transitive")
    print("CHECK 4 PASS: Sign-twisted 2-junta in S_6 verified (|Y|=360, lambda-transitive for all l(lambda)<=3, 2-transitive, not 3-transitive).")


def check_multiblock_parity():
    """Verify Theorem 1.4: multi-block parity of sub-half density 1/4, sharpness, and n >= 54 threshold."""
    def block_sign(pi, U):
        vals = [pi[i] for i in U]
        return 1 if inversion_parity(vals) == 0 else -1

    # Case 1: n = 6, q = 2, U_1 = (0,1,2), U_2 = (3,4,5), uniform sign (+1, +1)
    S6 = all_permutations(range(6))
    U1, U2 = (0, 1, 2), (3, 4, 5)
    Y6 = [p for p in S6 if block_sign(p, U1) == 1 and block_sign(p, U2) == 1]
    if len(Y6) != 180 or (0, 1, 2, 3, 4, 5) not in Y6:
        raise RuntimeError("Wrong size or missing id for Y6")
    for lam in all_partitions(6):
        if len(lam) < 3:
            ok, mult = is_lambda_transitive(Y6, 6, lam)
            exp_mult = 1
            for part in lam:
                exp_mult *= factorial(part)
            exp_mult = exp_mult // 4
            if not ok or mult != exp_mult:
                raise RuntimeError(f"Y6 failed {lam}-transitivity")
    # Sharpness at l(lambda) = 3: (4, 1, 1) (2-transitivity) must fail
    ok_2t, _ = is_k_transitive(Y6, 6, 2)
    if ok_2t:
        raise RuntimeError("Y6 unexpectedly 2-transitive")

    # Case 2: Non-constant sign map epsilon(B_1, B_2) on S_6 (depends on whether 0 in B_1 and sum(B_1) mod 2)
    def eps_map(p):
        B1 = frozenset(p[i] for i in U1)
        e1 = 1 if (0 in B1) else -1
        e2 = 1 if (sum(B1) % 2 == 1) else -1  # for id, B1={0,1,2}, sum=3 (odd) -> (+1,+1)
        return (e1, e2)

    Y6_eps = [p for p in S6 if (block_sign(p, U1), block_sign(p, U2)) == eps_map(p)]
    if len(Y6_eps) != 180 or (0, 1, 2, 3, 4, 5) not in Y6_eps or set(Y6_eps) == set(Y6):
        raise RuntimeError("Invalid twisted multi-block witness Y6_eps")
    for lam in all_partitions(6):
        if len(lam) < 3:
            ok, mult = is_lambda_transitive(Y6_eps, 6, lam)
            exp_mult = 1
            for part in lam:
                exp_mult *= factorial(part)
            exp_mult = exp_mult // 4
            if not ok or mult != exp_mult:
                raise RuntimeError(f"Y6_eps failed {lam}-transitivity")
    ok_eps_2t, _ = is_k_transitive(Y6_eps, 6, 2)
    if ok_eps_2t:
        raise RuntimeError("Y6_eps unexpectedly 2-transitive")

    # Case 3: n = 7, q = 2, U_1 = (0,1,2,3), U_2 = (4,5,6), m_min = 3, density 1/4 = 1260/5040
    S7 = all_permutations(range(7))
    V1, V2 = (0, 1, 2, 3), (4, 5, 6)
    Y7 = [p for p in S7 if block_sign(p, V1) == 1 and block_sign(p, V2) == 1]
    if len(Y7) != 1260 or (0, 1, 2, 3, 4, 5, 6) not in Y7:
        raise RuntimeError("Wrong size or missing id for Y7")
    ok7_1t, mult7_1t = is_k_transitive(Y7, 7, 1)
    if not ok7_1t or mult7_1t != 180:
        raise RuntimeError("Y7 failed 1-transitivity")
    ok7_43, mult7_43 = is_lambda_transitive(Y7, 7, (4, 3))
    if not ok7_43 or mult7_43 != 36:
        raise RuntimeError("Y7 failed (4,3)-transitivity")
    ok7_2t, _ = is_k_transitive(Y7, 7, 2)
    if ok7_2t:
        raise RuntimeError("Y7 unexpectedly 2-transitive")

    # Case 4: Exact integer check of the vanishing-density threshold n >= 54:
    # For q(n) = 3 * ceil(log2(n)), verify n >= 3 * q(n) (so m_min >= 3, k >= 1) and 2^q(n) >= n^3 > 1 + n(n-1)/2
    def ceil_log2(x):
        e = 0
        p = 1
        while p < x:
            p *= 2
            e += 1
        return e

    for n_val in range(54, 1025):
        q = 3 * ceil_log2(n_val)
        m_min = n_val // q
        if m_min < 3:
            raise RuntimeError(f"Threshold check failed at n={n_val}: m_min={m_min}")
        t_size = 1 + (n_val * (n_val - 1)) // 2
        if (1 << q) < n_val * n_val * n_val or n_val * n_val * n_val <= t_size:
            raise RuntimeError(f"Density inequality failed at n={n_val}")
    # Also confirm n = 53 fails 3 * (3 * ceil(log2(53))) = 54 > 53
    if 53 // (3 * ceil_log2(53)) >= 3:
        raise RuntimeError("Expected n = 53 to be below threshold 54")

    print("CHECK 5 PASS: Multi-block parity (density 1/4 in S_6 with uniform and non-constant epsilon both failing 2-transitivity, S_7, and 54 <= n <= 1024 threshold check) verified.")


def main():
    check_nm2_threshold()
    check_ya_witnesses()
    check_classification_s4_and_s5()
    check_sign_twisted_juntas()
    check_multiblock_parity()
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
