"""Exact integer verification of the 3-color (Pow, D, non-EPow) and
4-color (Pow, D, Com - EPow, non-Com) complete-graph embedding theorems,
O(n^3) Gallai + transitivity recognition, concrete finite abelian and
nilpotent class-<=2 (Heisenberg) group embeddings, 4-vertex minimal forbidden
classifications, and the infinite minimal-forbidden family Omega_{2k+1}.

Uses pure Python integer arithmetic (stdlib modules itertools and sys only).
"""

import itertools
import sys


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def first_odd_primes(count):
    primes = []
    cand = 3
    while len(primes) < count:
        is_p = True
        d = 3
        while d * d <= cand:
            if cand % d == 0:
                is_p = False
                break
            d += 2
        if is_p:
            primes.append(cand)
        cand += 2
    return primes


# Color encoding (4-color hierarchy):
#   0 = C1: adjacent in Pow(G) (red in Question 11.3)
#   1 = C2: adjacent in D(G) = EPow(G) - Pow(G) (green in Question 11.3)
#   2 = C3: adjacent in Com(G) - EPow(G) (blue in Question 11.3 when C4 is empty)
#   3 = C4: non-adjacent in Com(G)


def brute_force_poset_4c(n, edges):
    """Exact backtracking search for a partial order <= on {0..n-1} whose
    comparability graph is C1 (color 0) and for which C3 U C4 and C4 are upward-closed.
    Returns an adjacency matrix lt[u][v] (True iff u < v) if one exists, else None.
    """
    n34 = [set() for _ in range(n)]
    n4 = [set() for _ in range(n)]
    c1_edges = []
    for (i, j), col in edges.items():
        if col == 0:
            c1_edges.append((i, j))
        elif col == 2:
            n34[i].add(j)
            n34[j].add(i)
        elif col == 3:
            n34[i].add(j)
            n34[j].add(i)
            n4[i].add(j)
            n4[j].add(i)

    allowed = []
    for u, v in c1_edges:
        ok_uv = n34[u].issubset(n34[v]) and n4[u].issubset(n4[v])
        ok_vu = n34[v].issubset(n34[u]) and n4[v].issubset(n4[u])
        if not ok_uv and not ok_vu:
            return None
        opts = []
        if ok_uv:
            opts.append((u, v))
        if ok_vu:
            opts.append((v, u))
        allowed.append(opts)

    r_mat = [[False] * n for _ in range(n)]
    for u, v in c1_edges:
        r_mat[u][v] = True
        r_mat[v][u] = True

    lt = [[False] * n for _ in range(n)]
    assigned = [[False] * n for _ in range(n)]
    m = len(c1_edges)

    def backtrack(idx):
        if idx == m:
            return True
        for a, b in allowed[idx]:
            ok = True
            for c in range(n):
                if lt[c][a] and (not r_mat[c][b] or lt[b][c]):
                    ok = False
                    break
                if lt[b][c] and (not r_mat[a][c] or lt[c][a]):
                    ok = False
                    break
                if assigned[a][c] and assigned[b][c] and lt[c][a] and lt[b][c]:
                    ok = False
                    break
            if not ok:
                continue
            lt[a][b] = True
            assigned[a][b] = True
            assigned[b][a] = True
            if backtrack(idx + 1):
                return True
            lt[a][b] = False
            assigned[a][b] = False
            assigned[b][a] = False
        return False

    if backtrack(0):
        return lt
    return None


def close_gallai_transitive_o3(n, r_mat, seed_arcs):
    """Queue-based O(n^3) closure of seed_arcs under Gallai forcing and transitivity.
    Returns an n x n boolean matrix D if consistent (asymmetric and no non-C1 transitive
    pair), or None if a conflict occurs.
    """
    d_mat = [[False] * n for _ in range(n)]
    queue = []

    def add_arc(u, v):
        if u == v or not r_mat[u][v] or d_mat[v][u]:
            return False
        if not d_mat[u][v]:
            d_mat[u][v] = True
            queue.append((u, v))
        return True

    for u, v in seed_arcs:
        if not add_arc(u, v):
            return None

    head = 0
    while head < len(queue):
        u, v = queue[head]
        head += 1
        for w in range(n):
            if w == u or w == v:
                continue
            # Gallai forcing: (u, v) and vw in R, uw not in R => (w, v)
            if r_mat[v][w] and not r_mat[u][w]:
                if not add_arc(w, v):
                    return None
            # Gallai forcing: (u, v) and uw in R, vw not in R => (u, w)
            if r_mat[u][w] and not r_mat[v][w]:
                if not add_arc(u, w):
                    return None
            # Transitivity: (u, v) and (v, w) => (u, w)
            if d_mat[v][w]:
                if not add_arc(u, w):
                    return None
            # Transitivity: (w, u) and (u, v) => (w, v)
            if d_mat[w][u]:
                if not add_arc(w, v):
                    return None
    return d_mat


def is_comparability_graph(n, r_mat):
    """Verify every Gallai implication class of r_mat is asymmetric in O(n^3) time."""
    cls_id = [[0] * n for _ in range(n)]
    cid = 0
    for u in range(n):
        for v in range(n):
            if r_mat[u][v] and cls_id[u][v] == 0:
                cid += 1
                cls_id[u][v] = cid
                q = [(u, v)]
                head = 0
                while head < len(q):
                    a, b = q[head]
                    head += 1
                    if cls_id[b][a] == cid:
                        return False
                    for w in range(n):
                        if w == a or w == b:
                            continue
                        if r_mat[b][w] and not r_mat[a][w] and cls_id[w][b] == 0:
                            cls_id[w][b] = cid
                            q.append((w, b))
                        if r_mat[a][w] and not r_mat[b][w] and cls_id[a][w] == 0:
                            cls_id[a][w] = cid
                            q.append((a, w))
                for a, b in q:
                    if cls_id[b][a] == cid:
                        return False
    return True


def gallai_recognize_4c(n, edges, build_full_poset=False):
    """Theorem 3 O(n^3) recognition (and optional constructive full poset extension)."""
    n34 = [set() for _ in range(n)]
    n4 = [set() for _ in range(n)]
    r_mat = [[False] * n for _ in range(n)]
    for (i, j), col in edges.items():
        if col == 0:
            r_mat[i][j] = True
            r_mat[j][i] = True
        elif col == 2:
            n34[i].add(j)
            n34[j].add(i)
        elif col == 3:
            n34[i].add(j)
            n34[j].add(i)
            n4[i].add(j)
            n4[j].add(i)

    if not is_comparability_graph(n, r_mat):
        return (False, None) if build_full_poset else False

    seed = []
    for u in range(n):
        for v in range(u + 1, n):
            if r_mat[u][v]:
                ok_uv = n34[u].issubset(n34[v]) and n4[u].issubset(n4[v])
                ok_vu = n34[v].issubset(n34[u]) and n4[v].issubset(n4[u])
                if not ok_uv and not ok_vu:
                    return (False, None) if build_full_poset else False
                if ok_uv and not ok_vu:
                    seed.append((u, v))
                elif ok_vu and not ok_uv:
                    seed.append((v, u))

    d_mat = close_gallai_transitive_o3(n, r_mat, seed)
    if d_mat is None:
        return (False, None) if build_full_poset else False

    if not build_full_poset:
        return True

    # Extend d_mat greedily to a full transitive orientation of r_mat
    cur = [(u, v) for u in range(n) for v in range(n) if d_mat[u][v]]
    while True:
        unoriented = None
        for u in range(n):
            for v in range(u + 1, n):
                if r_mat[u][v] and not d_mat[u][v] and not d_mat[v][u]:
                    unoriented = (u, v)
                    break
            if unoriented is not None:
                break
        if unoriented is None:
            return True, d_mat
        u, v = unoriented
        nxt = close_gallai_transitive_o3(n, r_mat, cur + [(u, v)])
        if nxt is None:
            nxt = close_gallai_transitive_o3(n, r_mat, cur + [(v, u)])
        require(nxt is not None, "Closed asymmetric partial orientation failed greedy extension")
        d_mat = nxt
        cur = [(a, b) for a in range(n) for b in range(n) if d_mat[a][b]]


# Concrete group arithmetic for Theorem 1 embeddings:
# G = prod_{z in V} C_{p_z}  x  prod_{e in C3} (C_{r_e} x C_{r_e})  x  prod_{f in C4} Heis(s_f)
# where all primes p_z, r_e, s_f are pairwise distinct odd primes!

def heis_mul(x, y, s):
    return ((x[0] + y[0]) % s, (x[1] + y[1]) % s, (x[2] + y[2] + x[0] * y[1]) % s)


def heis_pow(x, k, s):
    res = (0, 0, 0)
    cur = x
    e = k
    while e > 0:
        if e & 1:
            res = heis_mul(res, cur, s)
        cur = heis_mul(cur, cur, s)
        e >>= 1
    return res


def heis_in_cyclic_generated_by(a, b, s):
    # Check whether a in <b> inside Heis(s) (every non-identity element has order s)
    if a == (0, 0, 0):
        return True
    if b == (0, 0, 0):
        return False
    cur = b
    for _ in range(s):
        if cur == a:
            return True
        cur = heis_mul(cur, b, s)
    return False


def heis_pair_cyclic(a, b, s):
    # In Heis(s) of exponent s (prime), <a, b> is cyclic iff a in <b> or b in <a>!
    return heis_in_cyclic_generated_by(a, b, s) or heis_in_cyclic_generated_by(b, a, s)


def c2_in_cyclic_generated_by(a, b, r):
    # In C_r x C_r (r prime), a in <b> iff a == (0,0) or exists k in 1..r-1 with k*b == a mod r
    if a == (0, 0):
        return True
    if b == (0, 0):
        return False
    for k in range(1, r):
        if (k * b[0]) % r == a[0] and (k * b[1]) % r == a[1]:
            return True
    return False


def c2_pair_cyclic(a, b, r):
    # In C_r x C_r (r prime), <a, b> is cyclic iff a in <b> or b in <a>!
    return c2_in_cyclic_generated_by(a, b, r) or c2_in_cyclic_generated_by(b, a, r)


def construct_and_verify_group_embedding(n, edges, lt):
    """Construct the exact Theorem 1 finite group G (abelian if C4 is empty,
    nilpotent of class <= 2 in general) from partial order lt and directly verify
    injectivity and every single edge color (C1, C2, C3, C4) via factor arithmetic
    and pairwise-coprime CRT!
    """
    c3_list = sorted([e for e, col in edges.items() if col == 2])
    c4_list = sorted([e for e, col in edges.items() if col == 3])
    total_primes = n + len(c3_list) + len(c4_list)
    primes = first_odd_primes(total_primes)
    p_verts = primes[:n]
    r_c3 = primes[n : n + len(c3_list)]
    s_c4 = primes[n + len(c3_list) :]

    # Verify pairwise coprime factor orders: p_z, r_e^2, s_f^3 are powers of distinct primes
    require(len(set(primes)) == total_primes, "Primes not pairwise distinct")

    # Build coordinate embeddings for each vertex x in {0..n-1}
    # Part 1: C_{p_z} coordinates (0 or 1 mod p_z)
    phi_c1 = []
    for x in range(n):
        coords = tuple(1 if (z == x or lt[z][x]) else 0 for z in range(n))
        phi_c1.append(coords)

    # Part 2: C_{r_e} x C_{r_e} coordinates for each e = (u, v) in C3
    phi_c3 = [[] for _ in range(n)]
    for u, v in c3_list:
        for x in range(n):
            in_u = (x == u) or lt[u][x]
            in_v = (x == v) or lt[v][x]
            require(not (in_u and in_v), "U_e and W_e not disjoint")
            if in_u:
                phi_c3[x].append((1, 0))
            elif in_v:
                phi_c3[x].append((0, 1))
            else:
                phi_c3[x].append((0, 0))

    # Part 3: Heis(s_f) coordinates for each f = (u, v) in C4
    phi_c4 = [[] for _ in range(n)]
    for u, v in c4_list:
        for x in range(n):
            in_u = (x == u) or lt[u][x]
            in_v = (x == v) or lt[v][x]
            require(not (in_u and in_v), "U_f and W_f not disjoint")
            if in_u:
                phi_c4[x].append((1, 0, 0))
            elif in_v:
                phi_c4[x].append((0, 1, 0))
            else:
                phi_c4[x].append((0, 0, 0))

    # Verify injectivity
    full_elems = [(phi_c1[x], tuple(phi_c3[x]), tuple(phi_c4[x])) for x in range(n)]
    require(len(set(full_elems)) == n, "Embedding not injective")

    # Verify every pair (x, y) against exact group-theoretic relations
    for x in range(n):
        for y in range(x + 1, n):
            # 1. Check x in <y> and y in <x> via coordinatewise checks (valid by pairwise-coprime CRT)
            x_in_y = True
            y_in_x = True
            for z in range(n):
                if phi_c1[x][z] != 0 and phi_c1[y][z] == 0:
                    x_in_y = False
                if phi_c1[y][z] != 0 and phi_c1[x][z] == 0:
                    y_in_x = False
            for idx, r in enumerate(r_c3):
                if not c2_in_cyclic_generated_by(phi_c3[x][idx], phi_c3[y][idx], r):
                    x_in_y = False
                if not c2_in_cyclic_generated_by(phi_c3[y][idx], phi_c3[x][idx], r):
                    y_in_x = False
            for idx, s in enumerate(s_c4):
                if not heis_in_cyclic_generated_by(phi_c4[x][idx], phi_c4[y][idx], s):
                    x_in_y = False
                if not heis_in_cyclic_generated_by(phi_c4[y][idx], phi_c4[x][idx], s):
                    y_in_x = False
            in_pow = x_in_y or y_in_x

            # 2. Check <x, y> is cyclic via coordinatewise cyclicity (valid by pairwise-coprime CRT)
            in_epow = True
            for idx, r in enumerate(r_c3):
                if not c2_pair_cyclic(phi_c3[x][idx], phi_c3[y][idx], r):
                    in_epow = False
                    break
            if in_epow:
                for idx, s in enumerate(s_c4):
                    if not heis_pair_cyclic(phi_c4[x][idx], phi_c4[y][idx], s):
                        in_epow = False
                        break

            # 3. Check xy == yx via coordinatewise commutativity (C_{p_z} and C_{r_e}^2 are abelian)
            in_com = True
            for idx, s in enumerate(s_c4):
                ax = phi_c4[x][idx]
                ay = phi_c4[y][idx]
                if heis_mul(ax, ay, s) != heis_mul(ay, ax, s):
                    in_com = False
                    break

            if in_pow:
                actual_col = 0
            elif in_epow:
                actual_col = 1
            elif in_com:
                actual_col = 2
            else:
                actual_col = 3

            require(actual_col == edges[(x, y)],
                    f"Edge ({x},{y}) color mismatch: got {actual_col}, expected {edges[(x, y)]}")


def canonical_signature(n, edges):
    pairs = list(itertools.combinations(range(n), 2))
    best = None
    for perm in itertools.permutations(range(n)):
        tup = tuple(edges[(min(perm[i], perm[j]), max(perm[i], perm[j]))] for i, j in pairs)
        if best is None or tup < best:
            best = tup
    return best


def verify_heisenberg_axioms(s, full_assoc=False):
    """Verify identity, explicit inverses, exponent s, centrality of <zeta>,
    commutators [x, y] in <zeta> on all pairs, [alpha, beta] == zeta, and
    associativity (exhaustive on all s^9 triples if full_assoc, else on all
    generator triples plus a deterministic 15-element sample).
    """
    ident = (0, 0, 0)
    alpha = (1, 0, 0)
    beta = (0, 1, 0)
    zeta = (0, 0, 1)
    zeta_sub = {(0, 0, c) for c in range(s)}

    def heis_inv(x):
        return ((-x[0]) % s, (-x[1]) % s, (-x[2] + x[0] * x[1]) % s)

    require(heis_mul(alpha, beta, s) != heis_mul(beta, alpha, s), f"Heis({s}) abelian")
    comm_ab = heis_mul(heis_mul(heis_inv(alpha), heis_inv(beta), s), heis_mul(alpha, beta, s), s)
    require(comm_ab == zeta, f"Heis({s}) [alpha, beta] != zeta")
    require(heis_pow(alpha, s, s) == ident and heis_pow(beta, s, s) == ident, f"Heis({s}) gen order != {s}")

    elems = [(a, b, c) for a in range(s) for b in range(s) for c in range(s)]
    inv_map = {x: heis_inv(x) for x in elems}
    for x in elems:
        require(heis_mul(x, ident, s) == x and heis_mul(ident, x, s) == x, f"Heis({s}) identity failed")
        ix = inv_map[x]
        require(heis_mul(x, ix, s) == ident and heis_mul(ix, x, s) == ident, f"Heis({s}) inverse failed")
        require(heis_pow(x, s, s) == ident, f"Heis({s}) exponent failed")
        require(heis_mul(x, zeta, s) == heis_mul(zeta, x, s), f"Heis({s}) center failed")

    # Verify all commutators [x, y] lie in <zeta> (nilpotency class 2)
    for x in elems:
        ix = inv_map[x]
        for y in elems:
            cxy = heis_mul(heis_mul(ix, inv_map[y], s), heis_mul(x, y, s), s)
            require(cxy in zeta_sub, f"Heis({s}) commutator outside <zeta>")

    # Verify associativity
    if full_assoc:
        assoc_set = elems
    else:
        gens = [alpha, beta, zeta]
        for x in gens:
            for y in gens:
                xy = heis_mul(x, y, s)
                for z in gens:
                    require(heis_mul(xy, z, s) == heis_mul(x, heis_mul(y, z, s), s), f"Heis({s}) gen assoc failed")
        assoc_set = elems[::max(1, len(elems) // 15)][:15]
        require(len(assoc_set) == min(15, len(elems)), f"Heis({s}) assoc sample size mismatch")
    for x in assoc_set:
        for y in assoc_set:
            xy = heis_mul(x, y, s)
            for z in assoc_set:
                require(heis_mul(xy, z, s) == heis_mul(x, heis_mul(y, z, s), s), f"Heis({s}) assoc failed")


def main():
    print("=== 0. Verify Heisenberg Group Heis(3) and Heis(5) Axioms + K_2 Green Counterexample ===")
    verify_heisenberg_axioms(3, full_assoc=True)
    verify_heisenberg_axioms(5, full_assoc=False)
    # Direct verification of K_2 with single green edge in C_6 = Z/6Z: {2, 3}
    g2, g3 = 2, 3
    cyc2 = {(k * g2) % 6 for k in range(6)}
    cyc3 = {(k * g3) % 6 for k in range(6)}
    require(g2 not in cyc3 and g3 not in cyc2, "C_6 power relation unexpected")
    # <2, 3> = Z/6Z is cyclic (generated by 1)
    require((g2 + g3) % 6 == 5 and len({(k * 5) % 6 for k in range(6)}) == 6, "C_6 <2,3> not cyclic")
    print("[PASS] Heis(3), Heis(5) axioms and K_2 green embedding {2, 3} in Z/6Z verified")

    print("=== 1. Exhaustive 3-Color (Question 11.3) Verification: n = 3 and n = 4 ===")
    # n = 3: all 3^3 = 27 labeled RGB complete graphs
    pairs3 = list(itertools.combinations(range(3), 2))
    emb3 = 0
    for cols in itertools.product(range(3), repeat=3):
        edges = {pairs3[k]: cols[k] for k in range(3)}
        lt = brute_force_poset_4c(3, edges)
        g_ok, g_lt = gallai_recognize_4c(3, edges, build_full_poset=True)
        require((lt is not None) == g_ok and g_ok, "n=3 RGB mismatch or non-embeddable")
        construct_and_verify_group_embedding(3, edges, g_lt)
        emb3 += 1
    require(emb3 == 27, "n=3 count mismatch")
    print("[PASS] 3-color n=3: 27/27 embeddable, 0 Gallai mismatches, 27/27 finite abelian embeddings verified")

    # n = 4: all 3^6 = 729 labeled RGB complete graphs
    pairs4 = list(itertools.combinations(range(4), 2))
    emb4 = 0
    nonemb4 = 0
    iso_forb4 = {}
    # Enforce the exact 9 canonical isomorphism types and labeled multiplicities of
    # 4-vertex minimal forbidden RGB complete graphs (total 105 = 93 + 12)
    expected_forb4_counts = {
        (0, 0, 1, 1, 0, 2): 12,
        (0, 0, 2, 2, 0, 0): 3,
        (0, 0, 2, 2, 0, 1): 12,
        (0, 0, 2, 2, 0, 2): 12,
        (0, 0, 2, 2, 1, 1): 12,
        (0, 0, 2, 2, 1, 2): 24,
        (0, 1, 2, 2, 1, 0): 6,
        (0, 1, 2, 2, 1, 1): 12,
        (0, 1, 2, 2, 1, 2): 12,
    }
    iso_forb4_counts = {}
    for cols in itertools.product(range(3), repeat=6):
        edges = {pairs4[k]: cols[k] for k in range(6)}
        lt = brute_force_poset_4c(4, edges)
        g_ok, g_lt = gallai_recognize_4c(4, edges, build_full_poset=True)
        require((lt is not None) == g_ok, f"n=4 RGB mismatch at {edges}")
        if g_ok:
            construct_and_verify_group_embedding(4, edges, g_lt)
            emb4 += 1
        else:
            nonemb4 += 1
            sig = canonical_signature(4, edges)
            iso_forb4_counts[sig] = iso_forb4_counts.get(sig, 0) + 1
            if sig not in iso_forb4:
                iso_forb4[sig] = edges
    require(emb4 == 624 and nonemb4 == 105 and iso_forb4_counts == expected_forb4_counts,
            f"n=4 counts unexpected: emb={emb4}, nonemb={nonemb4}, iso={iso_forb4_counts}")

    # Check exact counts and green-free count among the 9 forbidden 4-vertex isomorphism types
    green_free_forb = [sig for sig in iso_forb4 if 1 not in sig]
    require(len(green_free_forb) == 2, f"Expected 2 green-free 4-vertex obstructions, got {len(green_free_forb)}")
    # Check that every one of the 9 forbidden 4-vertex graphs has comparability red graph R
    for sig, ed in iso_forb4.items():
        r_mat = [[False] * 4 for _ in range(4)]
        for (i, j), col in ed.items():
            if col == 0:
                r_mat[i][j] = r_mat[j][i] = True
        require(is_comparability_graph(4, r_mat), "4-vertex R not comparability")
    print("[PASS] 3-color n=4: 624/729 embeddable (all 624 abelian embeddings verified), "
          "105 non-embeddable = 9 minimal forbidden isomorphism types (2 with G=empty), 0 Gallai mismatches")

    print("=== 2. Exhaustive 3-Color (Question 11.3) Verification: n = 5 (all 59,049 graphs) ===")
    pairs5 = list(itertools.combinations(range(5), 2))
    emb5 = 0
    nonemb5 = 0
    for cols in itertools.product(range(3), repeat=10):
        edges = {pairs5[k]: cols[k] for k in range(10)}
        g_ok = gallai_recognize_4c(5, edges, build_full_poset=False)
        lt = brute_force_poset_4c(5, edges)
        require((lt is not None) == g_ok, "n=5 RGB mismatch")
        if g_ok:
            emb5 += 1
        else:
            nonemb5 += 1
    require(emb5 == 30690 and nonemb5 == 28359, f"n=5 counts unexpected: {emb5}/{nonemb5}")
    print("[PASS] 3-color n=5: 30690/59049 embeddable, 28359 non-embeddable, 0 Gallai mismatches")

    print("=== 3. Exhaustive 4-Color Cameron Hierarchy Verification (Theorem 1): n = 3 and n = 4 ===")
    emb3_4c = 0
    for cols in itertools.product(range(4), repeat=3):
        edges = {pairs3[k]: cols[k] for k in range(3)}
        lt = brute_force_poset_4c(3, edges)
        g_ok, g_lt = gallai_recognize_4c(3, edges, build_full_poset=True)
        require((lt is not None) == g_ok and g_ok, "n=3 4-color mismatch")
        construct_and_verify_group_embedding(3, edges, g_lt)
        emb3_4c += 1
    require(emb3_4c == 64, "n=3 4-color count mismatch")
    print("[PASS] 4-color n=3: 64/64 embeddable, 0 Gallai mismatches, 64/64 class-<=2 nilpotent embeddings verified")

    emb4_4c = 0
    nonemb4_4c = 0
    for cols in itertools.product(range(4), repeat=6):
        edges = {pairs4[k]: cols[k] for k in range(6)}
        lt = brute_force_poset_4c(4, edges)
        g_ok, g_lt = gallai_recognize_4c(4, edges, build_full_poset=True)
        require((lt is not None) == g_ok, "n=4 4-color mismatch")
        if g_ok:
            construct_and_verify_group_embedding(4, edges, g_lt)
            emb4_4c += 1
        else:
            nonemb4_4c += 1
    require(emb4_4c == 3166 and nonemb4_4c == 930, f"n=4 4-color counts unexpected: {emb4_4c}/{nonemb4_4c}")
    print("[PASS] 4-color n=4: 3166/4096 embeddable (all 3166 class-<=2 nilpotent embeddings verified), "
          "930 non-embeddable, 0 Gallai mismatches")

    print("=== 4. Infinite Minimal-Forbidden Family Omega_{2k+1} (Theorem 2): k = 2..6 ===")
    for k in (2, 3, 4, 5, 6):
        n = 2 * k + 1
        w = 2 * k
        edges = {}
        for i in range(n):
            for j in range(i + 1, n):
                if j == i + 1 and j < w:
                    edges[(i, j)] = 0
                elif (i, j) == (0, w) or (i, j) == (2 * k - 1, w):
                    edges[(i, j)] = 2
                else:
                    edges[(i, j)] = 1
        require(not gallai_recognize_4c(n, edges, build_full_poset=False),
                f"Omega_{n} unexpectedly embeddable")
        if k <= 4:
            require(brute_force_poset_4c(n, edges) is None, f"Omega_{n} brute-force poset exists")
        for rem in range(n):
            verts = [v for v in range(n) if v != rem]
            sub_e = {(a, b): edges[(verts[a], verts[b])]
                     for a in range(n - 1) for b in range(a + 1, n - 1)}
            ok_sub, lt_sub = gallai_recognize_4c(n - 1, sub_e, build_full_poset=True)
            require(ok_sub, f"Omega_{n} - v_{rem} not embeddable")
            construct_and_verify_group_embedding(n - 1, sub_e, lt_sub)
        print(f"[PASS] Omega_{n} (k={k}): non-embeddable; all {n} single-vertex deletions embeddable "
              "(concrete abelian embeddings verified)")

    print("ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
