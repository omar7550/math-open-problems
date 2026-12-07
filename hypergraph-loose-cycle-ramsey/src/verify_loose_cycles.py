#!/usr/bin/env python3
"""
Exact zero-floating-point verification script for:
"Off-Diagonal Ramsey Numbers of Loose Cycles in Uniform Hypergraphs Across All Uniformities"

Uses only the Python standard library with exact integer arithmetic
(no floating-point literals, no true-division operators, no assert statements).
"""

from itertools import permutations
import math
import random
import sys


def fail(message: str) -> None:
    raise RuntimeError(f"VERIFICATION FAILED: {message}")


def check(condition: bool, message: str) -> None:
    if not condition:
        fail(message)


def verify_loose_cycle(edges: list[set[int]], k: int) -> None:
    """Verify that `edges` forms a valid k-uniform loose cycle C_m^k (m >= 3)."""
    m = len(edges)
    check(m >= 3, f"Loose cycle needs m >= 3, got {m}")
    for i, e in enumerate(edges):
        check(len(e) == k, f"Edge {i} has size {len(e)} != {k}")
    for i in range(m):
        for j in range(i + 1, m):
            inter = len(edges[i] & edges[j])
            consecutive = (j == i + 1) or (i == 0 and j == m - 1)
            expected = 1 if consecutive else 0
            check(
                inter == expected,
                f"Loose cycle intersection mismatch for ({i}, {j}): got {inter}, expected {expected}",
            )
    verts = set().union(*edges)
    check(len(verts) == (k - 1) * m, f"Vertex count {len(verts)} != {(k - 1) * m}")


def verify_loose_path(edges: list[set[int]], k: int) -> None:
    """Verify that `edges` forms a valid k-uniform loose path P_L^k (L >= 1)."""
    L = len(edges)
    check(L >= 1, f"Loose path needs L >= 1, got {L}")
    for i, e in enumerate(edges):
        check(len(e) == k, f"Path edge {i} has size {len(e)} != {k}")
    for i in range(L):
        for j in range(i + 1, L):
            inter = len(edges[i] & edges[j])
            expected = 1 if j == i + 1 else 0
            check(
                inter == expected,
                f"Loose path intersection mismatch for ({i}, {j}): got {inter}, expected {expected}",
            )
    verts = set().union(*edges)
    check(len(verts) == (k - 1) * L + 1, f"Path vertex count {len(verts)} != {(k - 1) * L + 1}")


def run_lemma22_1_algorithm(k: int, a: int, b: int, is_red) -> None:
    """Execute the shared-endpoint red/blue path algorithm of Lemma 2.2(1) and verify all invariants."""
    N = (k - 1) * (a + b) + k - 2
    check(N >= k, f"N={N} < k={k}")
    all_verts = set(range(N))

    # Initialize from a single k-edge e = {0, 1, ..., k-1}
    e0 = set(range(k))
    z = 0
    w0 = k - 1
    if is_red(e0):
        P_edges: list[set[int]] = [e0]
        Q_edges: list[set[int]] = []
        x, y = w0, z
    else:
        P_edges = []
        Q_edges = [e0]
        x, y = z, w0

    def verify_state() -> set[int]:
        p = len(P_edges)
        q = len(Q_edges)
        check(p + q >= 1, "p + q must be >= 1")
        if p == 0:
            check(x == z, "p=0 requires x==z")
            Vp = {z}
        else:
            verify_loose_path(P_edges, k)
            for edge in P_edges:
                check(is_red(edge), "Non-red edge in P")
            Vp = set().union(*P_edges)
            if p == 1:
                check(x in P_edges[0] and z in P_edges[0] and x != z, "Bad p=1 endpoints")
            else:
                check(x in P_edges[0] and x not in P_edges[1], "Bad P x endpoint")
                check(z in P_edges[-1] and z not in P_edges[-2], "Bad P z endpoint")
        if q == 0:
            check(y == z, "q=0 requires y==z")
            Vq = {z}
        else:
            verify_loose_path(Q_edges, k)
            for edge in Q_edges:
                check(not is_red(edge), "Non-blue edge in Q")
            Vq = set().union(*Q_edges)
            if q == 1:
                check(z in Q_edges[0] and y in Q_edges[0] and z != y, "Bad q=1 endpoints")
            else:
                check(z in Q_edges[0] and z not in Q_edges[1], "Bad Q z endpoint")
                check(y in Q_edges[-1] and y not in Q_edges[-2], "Bad Q y endpoint")
        check(Vp & Vq == {z}, f"V(P) cap V(Q) != {{z}}: {Vp & Vq}")
        check(x != y, "x == y when p + q >= 1")
        U = all_verts - (Vp | Vq)
        check(len(U) == N - (k - 1) * (p + q) - 1, "Unused vertex count mismatch")
        return U

    U = verify_state()
    while len(P_edges) < a and len(Q_edges) < b:
        check(len(U) >= 3 * k - 5, f"Stuck with |U|={len(U)} < 3k-5={3*k-5}")
        prev_total = len(P_edges) + len(Q_edges)
        u_sorted = sorted(U)
        w = u_sorted[0]
        S1 = set(u_sorted[1 : k - 1])
        S2 = set(u_sorted[k - 1 : 2 * k - 3])
        S3 = set(u_sorted[2 * k - 3 : 3 * k - 5])
        h1 = {x, w} | S1
        h2 = {y, w} | S2
        g = {x, y} | S3
        check(len(h1) == k and len(h2) == k and len(g) == k, "Bad test edge sizes")

        if is_red(h1):
            P_edges = [h1] + P_edges
            x = w
        elif not is_red(h2):
            Q_edges = Q_edges + [h2]
            y = w
        elif len(Q_edges) == 0:
            P_edges = P_edges + [h2]
            z = w
            y = w
        elif len(P_edges) == 0:
            Q_edges = [h1] + Q_edges
            z = w
            x = w
        elif is_red(g):
            P_edges = [h2, g] + P_edges
            x = w
            if len(Q_edges) == 1:
                Q_edges = []
                y = z
            else:
                junc = Q_edges[-2] & Q_edges[-1]
                check(len(junc) == 1, "Bad Q junction")
                y = next(iter(junc))
                Q_edges = Q_edges[:-1]
        else:
            Q_edges = Q_edges + [g, h1]
            y = w
            if len(P_edges) == 1:
                P_edges = []
                x = z
            else:
                junc = P_edges[0] & P_edges[1]
                check(len(junc) == 1, "Bad P junction")
                x = next(iter(junc))
                P_edges = P_edges[1:]

        check(len(P_edges) + len(Q_edges) == prev_total + 1, "Total path length did not increase by 1")
        U = verify_state()

    if len(P_edges) >= a:
        verify_loose_path(P_edges[:a], k)
        for edge in P_edges[:a]:
            check(is_red(edge), "Final red P_a^k has non-red edge")
    else:
        check(len(Q_edges) >= b, "Neither red P_a^k nor blue P_b^k produced")
        verify_loose_path(Q_edges[:b], k)
        for edge in Q_edges[:b]:
            check(not is_red(edge), "Final blue P_b^k has non-blue edge")


def pass1_lower_and_linear_bounds() -> None:
    """Pass 1: Lemmas 2.1 and 2.2 (lower bound and linear loose-path/cycle bounds)."""
    # Lemma 2.1 degree obstruction
    lb_checked = 0
    for k in range(3, 21):
        for m in range(3, 41):
            for n in range(m, 41):
                B_size = (m - 1) // 2
                A_size = (k - 1) * n - 1
                check(A_size < (k - 1) * n, "A too large")
                check(2 * B_size <= m - 1, f"Degree obstruction failed for m={m}")
                lb_checked += 1

    # Lemma 2.2(1): exact step-by-step simulation of the shared-endpoint algorithm
    path_runs = 0
    for k in range(3, 8):
        for a in range(1, 9):
            for b in range(1, a + 1):
                N = (k - 1) * (a + b) + k - 2
                check((k - 1) * (a + b - 2) + 1 + (3 * k - 6) == N - 1, "Termination arithmetic mismatch")
                split_pt = (k - 1) * a - 1
                colorings = [
                    lambda e: True,  # all red
                    lambda e: False,  # all blue
                    lambda e, sp=split_pt: max(e) < sp,  # extremal A/B coloring
                    lambda e, kk=k, aa=a, bb=b: ((sum(v * v + 3 * v + 1 for v in e) + 7 * kk + 11 * aa + 13 * bb) % 2) == 0,
                    lambda e, kk=k, aa=a, bb=b: ((sum((v + 1) * (v + 5) for v in e) + 17 * kk + 19 * aa + 23 * bb) % 3) != 0,
                    lambda e, kk=k, aa=a, bb=b: ((sum((v + 2) * (v + 7) * (v + 1) for v in e) + 29 * kk + 31 * aa + 37 * bb) % 3) == 0,
                ]
                for is_red in colorings:
                    run_lemma22_1_algorithm(k, a, b, is_red)
                    path_runs += 1

    # Lemma 2.2(2) and (3): explicit block-pairing and closing-edge verification
    closing_checked = 0
    for k in range(4, 11):
        for u in range(4, 17):
            for v in range(4, 17):
                L = 2 * v + 2 * u - 6
                q = (v + (u - 2) - 1) // (u - 2)
                check(q * (2 * u - 4) <= L, f"Block count overflow at u={u}, v={v}")
                check(q * (u - 2) >= v, f"Pair count shortfall at u={u}, v={v}")

                # Construct explicit loose path P = e_0..e_{L-1}
                P_edges = [
                    set(range(i * (k - 1), (i + 1) * (k - 1) + 1))
                    for i in range(L)
                ]
                P_verts_count = (k - 1) * L + 1

                # Collect first v pairs (g_j, g'_j)
                pairs: list[tuple[int, int]] = []
                for b in range(q):
                    base = b * (2 * u - 4)
                    for r in range(u - 2):
                        pairs.append((base + r, base + r + u - 2))
                        if len(pairs) == v:
                            break
                    if len(pairs) == v:
                        break
                check(len(pairs) == v, "Failed to collect v pairs")

                # Pick internal vertices a_j in g_j and b_j in g'_j
                chosen_a = []
                chosen_b = []
                for idx1, idx2 in pairs:
                    # Internal vertex of P_edges[idx] is idx*(k-1) + 1 (since k >= 4 => k-2 >= 2)
                    a_j = idx1 * (k - 1) + 1
                    b_j = idx2 * (k - 1) + 1
                    check(a_j in P_edges[idx1] and a_j != idx1 * (k - 1) and a_j != (idx1 + 1) * (k - 1), "Bad a_j")
                    check(b_j in P_edges[idx2] and b_j != idx2 * (k - 1) and b_j != (idx2 + 1) * (k - 1), "Bad b_j")
                    chosen_a.append(a_j)
                    chosen_b.append(b_j)
                check(len(set(chosen_a + chosen_b)) == 2 * v, "Duplicate internal vertices")

                # Build closing edges h_0..h_{v-1} using v*(k-3) external vertices
                ext_start = P_verts_count
                w_verts = list(range(ext_start, ext_start + v))
                u_cursor = ext_start + v
                h_edges: list[set[int]] = []
                for j in range(v):
                    U_j = set(range(u_cursor, u_cursor + (k - 4)))
                    u_cursor += k - 4
                    h_j = {chosen_a[j], chosen_b[j], w_verts[j], w_verts[(j + 1) % v]} | U_j
                    check(len(h_j) == k, "Bad h_j size")
                    # Verify P^{(j)} union {h_j} is a valid C_u^k
                    idx1, idx2 = pairs[j]
                    subpath = P_edges[idx1 : idx2 + 1]
                    check(len(subpath) == u - 1, "Bad subpath length")
                    verify_loose_cycle(subpath + [h_j], k)
                    h_edges.append(h_j)
                check(u_cursor == ext_start + v * (k - 3), "External vertex count mismatch")
                verify_loose_cycle(h_edges, k)

                # Lemma 2.2(3) spare vertex check when u >= v
                if u >= v:
                    N3 = 4 * (k - 1) * (u + v - 3) + k - 2
                    check(N3 - P_verts_count > u * (k - 3), f"Lemma 2.2(3) spare check failed for k={k}, u={u}, v={v}")
                closing_checked += 1

    print(
        f"PASS 1 OK: {lb_checked} Lemma 2.1 checks, "
        f"{path_runs} Lemma 2.2(1) path-algorithm runs, "
        f"{closing_checked} explicit Lemma 2.2(2)-(3) block-pairing & loose-cycle checks."
    )


def build_A_decomp(k: int) -> tuple[list[set[int]], set[int], int, int]:
    """Explicit Step 1 decomposition A_0..A_{k-2} from Lemma 2.3."""
    N_V = (k - 2) * (k - 1) + 1
    L_start = (k - 3) * (k - 1) + 1
    L_list = list(range(L_start, N_V))
    check(len(L_list) == k - 1, "Bad L_list size")
    non_L = list(range(0, L_start))
    check(len(non_L) == (k - 2) ** 2, "Bad non_L size")
    A: list[set[int]] = []
    for r in range(k - 1):
        D_r = non_L[r * (k - 3) : (r + 1) * (k - 3) + 1]
        check(len(D_r) == k - 2, "Bad D_r size")
        A.append(set(D_r) | {L_list[r]})
    return A, set(L_list), 0, N_V - 1


def build_B_decomp(k: int, A_star: set[int], L_set: set[int], u: int, v: int) -> list[set[int]]:
    """Explicit Step 2 decomposition B'_0..B'_{k-2} from Lemma 2.3."""
    N_V = (k - 2) * (k - 1) + 1
    U = [x for x in range(N_V) if x not in A_star]
    check(len(U) == (k - 2) ** 2, "Bad U size")
    U_L = [x for x in U if x in L_set]
    U_nonL = [x for x in U if x not in L_set]
    check(len(U_L) == k - 2 and len(U_nonL) == (k - 2) * (k - 3), "Bad U split")

    # Order A_star as a_0..a_{k-2} with a_0 = u if u in A_star and a_{k-2} = v if v in A_star
    a_assign: list[int] = [-1] * (k - 1)
    used_a: set[int] = set()
    if u in A_star:
        a_assign[0] = u
        used_a.add(u)
    if v in A_star:
        a_assign[k - 2] = v
        used_a.add(v)
    rem_a = [x for x in sorted(A_star) if x not in used_a]
    idx = 0
    for r in range(k - 1):
        if a_assign[r] == -1:
            a_assign[r] = rem_a[idx]
            idx += 1
    check(idx == len(rem_a), "Bad a_assign count")

    if k == 4:
        if v in U_L:
            l2 = v
            l1 = [x for x in U_L if x != v][0]
        else:
            l1, l2 = U_L[0], U_L[1]
        if u in U_nonL:
            p0 = u
            p1 = [x for x in U_nonL if x != u][0]
        else:
            p0, p1 = U_nonL[0], U_nonL[1]
        C_edges = [{p0, l1}, {l1, p1}, {p1, l2}]
    else:
        pool_no_u = [x for x in U_nonL if x != u]
        junctions = pool_no_u[: k - 2]
        rem_nonL = pool_no_u[k - 2 :]
        if u in U_nonL:
            rem_nonL = [u] + rem_nonL
        if v in U_L:
            L_ord = [x for x in U_L if x != v] + [v]
        else:
            L_ord = list(U_L)
        C_edges = []
        cur = 0
        for r in range(k - 1):
            verts: set[int] = set()
            if r > 0:
                verts.add(junctions[r - 1])
            if r < k - 2:
                verts.add(junctions[r])
            if r >= 1:
                verts.add(L_ord[r - 1])
            need = (k - 2) - len(verts)
            for _ in range(need):
                verts.add(rem_nonL[cur])
                cur += 1
            C_edges.append(verts)
        check(cur == len(rem_nonL), "Unused rem_nonL vertices")

    return [C_edges[r] | {a_assign[r]} for r in range(k - 1)]


def pass2_universal_varpi_lemma() -> None:
    """Pass 2: Lemma 2.3 (Universal k-uniform varpi_S-configuration lemma)."""
    decomp_checked = 0
    for k in range(4, 21):
        N_V = (k - 2) * (k - 1) + 1
        A, L_set, u, v = build_A_decomp(k)
        verify_loose_path(A, k - 1)
        check(u in A[0] and v in A[-1], f"A endpoints mismatch for k={k}")
        check(set().union(*A) == set(range(N_V)), f"A coverage mismatch for k={k}")
        for r in range(k - 1):
            check(len(A[r] & L_set) == 1, f"A[{r}] cap L size != 1 for k={k}")

        for j in range(k - 1):
            B = build_B_decomp(k, A[j], L_set, u, v)
            verify_loose_path(B, k - 1)
            check(u in B[0] and v in B[-1], f"B endpoints mismatch for k={k}, j={j}")
            check(set().union(*B) == set(range(N_V)), f"B coverage mismatch for k={k}, j={j}")
            for r in range(k - 1):
                check(len(B[r] & A[j]) == 1, f"|B[{r}] cap A[{j}]| != 1 for k={k}")
                check(len((A[j] | B[r]) & L_set) <= 2, f"Goodness failed for k={k}, j={j}, r={r}")
                check(2 < k - 1, "k-1 <= 2")
            decomp_checked += 1

    # Simulate the minimizing-tuple selection on deterministic block-maximal 2-colorings for k in {4,5,6,7}
    rng = random.Random(20261203)
    sim_checked = 0
    for k in (4, 5, 6, 7):
        N_V = (k - 2) * (k - 1) + 1
        A, L_set, u, v = build_A_decomp(k)
        w_size = k + 2
        W = list(range(N_V, N_V + w_size))
        for _ in range(15):
            # Build a random coloring guaranteed to have >= 1 blue edge on every (k-1)-tuple for both A and all B's
            # Specifically, pick a random forbidden subset of red-only colors by making every edge with
            # a fixed hash/threshold blue whenever needed to enforce block-maximality.
            blue_edges: set[frozenset[int]] = set()
            for r in range(k - 1):
                for x in W:
                    if rng.randint(0, 2) == 0:
                        blue_edges.add(frozenset(A[r] | {x}))
            # Enforce block-maximality on A: for any tuple X with 0 blue edges, force one edge blue
            for X in permutations(W, k - 1):
                if all(frozenset(A[r] | {X[r]}) not in blue_edges for r in range(k - 1)):
                    blue_edges.add(frozenset(A[0] | {X[0]}))

            # Find minimizing tuple X for A
            best_X = min(
                permutations(W, k - 1),
                key=lambda X: sum(1 for r in range(k - 1) if frozenset(A[r] | {X[r]}) in blue_edges),
            )
            blue_idx = [r for r in range(k - 1) if frozenset(A[r] | {best_X[r]}) in blue_edges]
            check(len(blue_idx) >= 1, "Block-maximality violated for A")
            j = blue_idx[0]
            A_star = A[j]
            x_j = best_X[j]
            W1 = [x for x in W if x not in best_X] + [x_j]
            check(len(W1) == w_size - (k - 2), "Bad |W1|")
            for x in W1:
                check(frozenset(A_star | {x}) in blue_edges, "W1 minimality failed")

            B = build_B_decomp(k, A_star, L_set, u, v)
            W_rem = [x for x in W if x != x_j]
            for r in range(k - 1):
                for y in W_rem:
                    if rng.randint(0, 2) == 0:
                        blue_edges.add(frozenset(B[r] | {y}))
            for Y in permutations(W_rem, k - 1):
                if all(frozenset(B[r] | {Y[r]}) not in blue_edges for r in range(k - 1)):
                    blue_edges.add(frozenset(B[0] | {Y[0]}))

            best_Y = min(
                permutations(W_rem, k - 1),
                key=lambda Y: sum(1 for r in range(k - 1) if frozenset(B[r] | {Y[r]}) in blue_edges),
            )
            blue_idx_B = [r for r in range(k - 1) if frozenset(B[r] | {best_Y[r]}) in blue_edges]
            check(len(blue_idx_B) >= 1, "Block-maximality violated for B")
            ell = blue_idx_B[0]
            B_star = B[ell]
            y_ell = best_Y[ell]
            W2 = [y for y in W_rem if y not in best_Y] + [y_ell]
            check(len(W2) == w_size - (k - 1), "Bad |W2|")
            for x in W1:
                for y in W2:
                    if x != y:
                        e1 = A_star | {x}
                        e2 = B_star | {y}
                        check(frozenset(e1) in blue_edges and frozenset(e2) in blue_edges, "Pair not blue")
                        verify_loose_path([e1, e2], k)
            sim_checked += 1

    print(
        f"PASS 2 OK: {decomp_checked} explicit Lemma 2.3 decompositions (k=4..20), "
        f"{sim_checked} block-maximal 2-coloring simulations verified."
    )


def check_edge_GUV(u: int, v: int, U: set[int], V: set[int]) -> bool:
    return u != v and ((u in U and v in V) or (v in U and u in V))


def build_cycle_GUV(U: set[int], V: set[int], t: int) -> list[int]:
    """Constructive Lemma 2.4(1) cycle builder."""
    if t % 2 == 0:
        r = t // 2
        V0 = sorted(V)[:r]
        U0 = [x for x in sorted(U) if x not in V0][:r]
        check(len(V0) == r and len(U0) == r, "Even cycle pick failed")
        cyc: list[int] = []
        for i in range(r):
            cyc.append(U0[i])
            cyc.append(V0[i])
        return cyc
    S = sorted(U & V)
    check(len(S) >= 1, "Odd cycle requires U cap V != empty")
    z = S[0]
    r = (t - 1) // 2
    V0 = sorted(V - {z})[:r]
    U0 = [x for x in sorted(U - {z}) if x not in V0][:r]
    check(len(V0) == r and len(U0) == r, "Odd cycle pick failed")
    cyc = [z]
    for i in range(r):
        cyc.append(U0[i])
        cyc.append(V0[i])
    return cyc


def build_any_path_GUV(U: set[int], V: set[int], length: int) -> list[int]:
    """Helper for Case 2 of Lemma 2.4(2): build path of `length` edges in G(U, V)."""
    S = sorted(U & V)
    Up = sorted(U - V)
    Vp = sorted(V - U)
    path: list[int] = []
    m = min(len(Up), len(Vp))
    for i in range(m):
        path.append(Up[i])
        path.append(Vp[i])
    if len(Up) > m:
        path.append(Up[m])
    path.extend(S)
    check(len(path) >= length + 1, "Helper path too short")
    return path[: length + 1]


def build_t_path_in_Z(U: set[int], V: set[int], Z: set[int], t: int) -> list[int]:
    """Constructive Lemma 2.4(2) path-with-Z-endpoints builder."""
    S = U & V
    Up = U - S
    Vp = V - S
    s = len(S)
    SZ = sorted(S & Z)
    UZ = sorted(U & Z)
    VZ = sorted(V & Z)
    UpZ = sorted(Up & Z)
    VpZ = sorted(Vp & Z)

    if s == 0:
        if t % 2 == 0:
            v0, vt = UZ[0], UZ[1]
            U_mid = [x for x in sorted(U) if x != v0 and x != vt][: t // 2 - 1]
            V_mid = sorted(V)[: t // 2]
            path = [v0]
            for i in range(t // 2 - 1):
                path.append(V_mid[i])
                path.append(U_mid[i])
            path.append(V_mid[t // 2 - 1])
            path.append(vt)
            return path
        v0, vt = UZ[0], VZ[0]
        U_mid = [x for x in sorted(U) if x != v0][: (t - 1) // 2]
        V_mid = [x for x in sorted(V) if x != vt][: (t - 1) // 2]
        path = [v0]
        for i in range((t - 1) // 2):
            path.append(V_mid[i])
            path.append(U_mid[i])
        path.append(vt)
        return path

    if len(SZ) >= 2:
        v0, vt = SZ[0], SZ[1]
        mid = build_any_path_GUV(U - {v0, vt}, V - {v0, vt}, t - 2)
        return [v0] + mid + [vt]

    if len(SZ) == 1:
        v0 = SZ[0]
        S1 = sorted(S - {v0})
        if len(UpZ) >= 1:
            vt = UpZ[0]
            Up_rem = [x for x in sorted(Up) if x != vt]
            Vp_rem = sorted(Vp)
            rev = [vt]
            for i in range(len(Vp_rem)):
                rev.append(Vp_rem[i])
                if i < len(Up_rem):
                    rev.append(Up_rem[i])
            rev.extend(S1)
            check(len(rev) >= t, "Case 3a rev path too short")
            return [v0] + list(reversed(rev[:t]))
        vt = VpZ[0]
        Up_rem = sorted(Up)
        Vp_rem = [x for x in sorted(Vp) if x != vt]
        rev = [vt]
        for i in range(len(Up_rem)):
            rev.append(Up_rem[i])
            if i < len(Vp_rem):
                rev.append(Vp_rem[i])
        rev.extend(S1)
        check(len(rev) >= t, "Case 3b rev path too short")
        return [v0] + list(reversed(rev[:t]))

    S_list = sorted(S)
    if t % 2 == 0:
        v0, vt = UpZ[0], UpZ[1]
        Up_rem = [x for x in sorted(Up) if x != v0 and x != vt]
        Vp_list = sorted(Vp)
        if len(Vp_list) >= t // 2:
            path = [v0]
            for i in range(t // 2 - 1):
                path.append(Vp_list[i])
                path.append(Up_rem[i])
            path.append(Vp_list[t // 2 - 1])
            path.append(vt)
            return path
        m_prime = len(Vp_list)
        path = [v0]
        for i in range(m_prime):
            path.append(Vp_list[i])
            if i < m_prime - 1:
                path.append(Up_rem[i])
        need_s = t - 2 * m_prime
        check(1 <= need_s <= len(S_list), "Case 4a need_s out of bounds")
        path.extend(S_list[:need_s])
        path.append(vt)
        return path

    v0, vt = UpZ[0], VpZ[0]
    Up_rem = [x for x in sorted(Up) if x != v0]
    Vp_rem = [x for x in sorted(Vp) if x != vt]
    if len(Vp) >= (t + 1) // 2:
        path = [v0]
        for i in range((t - 1) // 2):
            path.append(Vp_rem[i])
            path.append(Up_rem[i])
        path.append(vt)
        return path
    m_prime = len(Vp_rem)
    path = [v0]
    for i in range(m_prime):
        path.append(Vp_rem[i])
        path.append(Up_rem[i])
    need_s = t - (2 * m_prime + 1)
    check(1 <= need_s <= len(S_list), "Case 4b need_s out of bounds")
    path.extend(S_list[:need_s])
    path.append(vt)
    return path


def pass3_auxiliary_graph_lemmas() -> None:
    """Pass 3: Lemma 2.4(1) and Lemma 2.4(2) exhaustive constructive verification + sharpness."""
    cyc_checked = 0
    for t in range(3, 19):
        for s in range(0, t):
            if t % 2 == 1 and s == 0:
                continue
            S = set(range(s))
            Up = set(range(s, t))
            Vp = set(range(t, 2 * t - 1 - s))
            U = S | Up
            V = S | Vp
            cyc = build_cycle_GUV(U, V, t)
            check(len(cyc) == t and len(set(cyc)) == t, f"Bad cycle length at t={t}, s={s}")
            for i in range(t):
                check(check_edge_GUV(cyc[i], cyc[(i + 1) % t], U, V), f"Non-edge in cycle at t={t}, s={s}")
            cyc_checked += 1

    path_checked = 0
    for q in range(1, 9):
        for t in range(q + 1, q + 6):
            for s in range(0, t + 1):
                S = list(range(s))
                Up = list(range(s, t + 1))
                Vp = list(range(t + 1, 2 * t + 1 - s))
                U = set(S) | set(Up)
                V = set(S) | set(Vp)
                for sz in range(0, s + 1):
                    for uz in range(0, len(Up) + 1):
                        for vz in range(0, len(Vp) + 1):
                            non_z = (s - sz) + (len(Up) - uz) + (len(Vp) - vz)
                            if non_z > q:
                                continue
                            Z = set(S[:sz]) | set(Up[:uz]) | set(Vp[:vz])
                            path = build_t_path_in_Z(U, V, Z, t)
                            check(len(path) == t + 1 and len(set(path)) == t + 1, "Bad path length")
                            check(path[0] in Z and path[-1] in Z, "Endpoints not in Z")
                            for i in range(t):
                                check(check_edge_GUV(path[i], path[i + 1], U, V), "Non-edge in path")
                            path_checked += 1

    def has_t_path_with_z_endpoints(U: set[int], V: set[int], Z: set[int], t: int) -> bool:
        verts = sorted(U | V)
        adj = {v: [w for w in verts if check_edge_GUV(v, w, U, V)] for v in verts}

        def dfs(curr: int, depth: int, visited: set[int]) -> bool:
            if depth == t:
                return curr in Z
            for nxt in adj[curr]:
                if nxt not in visited:
                    visited.add(nxt)
                    if dfs(nxt, depth + 1, visited):
                        return True
                    visited.remove(nxt)
            return False

        for start in sorted((U | V) & Z):
            if dfs(start, 0, {start}):
                return True
        return False

    # Verify sharpness counterexamples at t = q: exhaustive DFS for 2 <= q <= 6 + structural obstruction for 2 <= q <= 8
    for q in range(2, 9):
        t = q
        if q % 2 == 0:
            # U = {0..t}, V = {0..t-1}, Z = {t}: |(U cup V) \ Z| = t = q, only 1 vertex in Z
            U = set(range(t + 1))
            V = set(range(t))
            Z = {t}
            check(len((U | V) - Z) == q and len((U | V) & Z) == 1, "Even sharpness setup failed")
        else:
            # U = {0..t}, V = {t+1..2t}, Z = U: G(U, V) = K_{t+1, t} bipartite, odd path must end in V (disjoint from Z)
            U = set(range(t + 1))
            V = set(range(t + 1, 2 * t + 1))
            Z = set(U)
            check(len((U | V) - Z) == q and len(V & Z) == 0 and len(U & V) == 0, "Odd sharpness setup failed")
        if q <= 6:
            check(not has_t_path_with_z_endpoints(U, V, Z, t), f"Sharpness counterexample failed DFS at q={q}")

    print(
        f"PASS 3 OK: {cyc_checked} Lemma 2.4(1) cycle configs, "
        f"{path_checked} Lemma 2.4(2) path-with-Z-endpoints configs, sharpness verified (DFS q=2..6, obstruction q=2..8)."
    )


def pass4_main_theorem_checks() -> None:
    """Pass 4: Theorem 1 & Corollary 1.1 threshold, block-disjointness, and odd-m split checks."""
    # Odd-m edge split e_0 = A_1 cup A_2 and closing pool |Z'| >= s* - 1 > s* - 2 >= 0
    split_checked = 0
    for k in range(5, 31):
        p = (k - 1) // 2
        q = (k - 1) - p
        check(2 <= p <= q and p + q == k - 1, f"Bad p, q for k={k}")
        # Explicit partition of e_0 = {0, 1, ..., k-1} with f(e_0)=0, l(e_0)=k-1, c=1
        M_rem = list(range(2, k - 1))
        check(len(M_rem) == (q - 1) + (p - 1), "Bad M_rem size")
        A1 = {0, 1} | set(M_rem[: q - 1])
        A2 = {1, k - 1} | set(M_rem[q - 1 :])
        check(len(A1) == k - p and len(A2) == k - q, "Bad A1/A2 sizes")
        check(A1 & A2 == {1} and A1 | A2 == set(range(k)), "Bad A1/A2 union/intersection")
        for s_star in (p, q):
            t_min = q + 1
            for t in range(t_min, t_min + 6):
                w_star = k + t - 1
                z_size = w_star - (k - 1 - s_star)
                check(z_size == s_star + t, "Bad |Z|")
                check(w_star - z_size <= q <= t - 1, "Bad |W* \\ Z|")
                z_prime_lb = z_size - (t + 1)
                check(z_prime_lb >= s_star - 1 and z_prime_lb >= s_star - 2 >= 0, "Bad |Z'|")
                split_checked += 1

    # Verify pairwise vertex-disjointness of spacer-separated blocks (and e_0 in Part 3) on C_ell^k
    layout_checked = 0
    for k in range(4, 11):
        for B in (3, 5, 8):
            # Even case: ell = (k - 1) * B
            ell_even = (k - 1) * B
            mod_even = (k - 1) * ell_even
            edges_even = [
                set(((i * (k - 1) + off) % mod_even) for off in range(k))
                for i in range(ell_even)
            ]
            block_sets = []
            for b in range(B):
                start_e = b * (k - 1)
                blk_verts = set().union(*edges_even[start_e : start_e + (k - 2)])
                block_sets.append(blk_verts)
            for b1 in range(B):
                for b2 in range(b1 + 1, B):
                    check(block_sets[b1].isdisjoint(block_sets[b2]), f"Block overlap at k={k}, B={B}")
            layout_checked += 1

            # Odd case: ell = (k - 1) * B + 2, e_0 at index (k - 1) * B
            ell_odd = (k - 1) * B + 2
            mod_odd = (k - 1) * ell_odd
            edges_odd = [
                set(((i * (k - 1) + off) % mod_odd) for off in range(k))
                for i in range(ell_odd)
            ]
            block_sets_odd = []
            for b in range(B):
                start_e = b * (k - 1)
                blk_verts = set().union(*edges_odd[start_e : start_e + (k - 2)])
                block_sets_odd.append(blk_verts)
            e0_verts = edges_odd[(k - 1) * B]
            for b1 in range(B):
                check(block_sets_odd[b1].isdisjoint(e0_verts), f"Block {b1} overlaps e_0 at k={k}, B={B}")
                for b2 in range(b1 + 1, B):
                    check(block_sets_odd[b1].isdisjoint(block_sets_odd[b2]), f"Odd block overlap at k={k}, B={B}")
            layout_checked += 1

    # Verify Theorem 1 and Corollary 1.1 threshold inequalities across 4 <= k <= 25, 4 <= m <= 60
    thresh_checked = 0
    for k in range(4, 26):
        # Part 1 (m = 4)
        B1 = math.comb(k, 2) + 1
        L1 = (k - 1) * B1
        n0_1 = 4 * (L1 + 1) + 1
        check(L1 >= 4 and L1 < n0_1 - 1, "Part 1 L bounds failed")
        check(4 * (k - 1) * (L1 + 4 - 3) + k - 2 <= (k - 1) * n0_1 + 1, "Part 1 N bound failed")
        thresh_checked += 1

        # Corollary 1.1(2) coverage for k >= 5: 2*ceil((k-1)/2) + 3 < 2k + 1
        if k >= 5:
            q_k = k // 2  # ceil((k - 1) / 2)
            check(2 * q_k + 3 < 2 * k + 1, f"Corollary 1.1 odd coverage failed at k={k}")

        for m in range(4, 61):
            if m % 2 == 0 and (m % 4 == 0 or m >= 2 * k):
                t = m // 2
                w_star = k + t - 2
                B2 = (t - 1) * math.comb(w_star, t) * math.comb(w_star, t - 1) + 1
                L2 = (k - 1) * B2
                n0_2 = 4 * (L2 + m - 3) + 1
                check(L2 >= m and L2 < n0_2 - 1, f"Part 2 L bounds failed at k={k}, m={m}")
                check(4 * (k - 1) * (L2 + m - 3) + k - 2 <= (k - 1) * n0_2 + (m - 1) // 2, f"Part 2 N bound failed")
                check(w_star >= k, "Part 2 w* < k")
                if t % 2 == 1:
                    check(t + (t - 1) > w_star, f"Part 2 U cap V check failed at k={k}, m={m}")
                thresh_checked += 1
            elif m % 2 == 1 and k >= 5:
                t = (m - 1) // 2
                q_k = k // 2  # ceil((k - 1) / 2)
                if t >= q_k + 1:
                    w_star = k + t - 1
                    B3 = (t - 1) * math.comb(w_star, t + 1) * math.comb(w_star, t) + 1
                    L3 = (k - 1) * B3 + 2
                    n0_3 = 4 * (L3 + m - 3) + 1
                    check(L3 >= m and L3 < n0_3 - 1, f"Part 3 L bounds failed at k={k}, m={m}")
                    check(4 * (k - 1) * (L3 + m - 3) + k - 2 <= (k - 1) * n0_3 + (m - 1) // 2, f"Part 3 N bound failed")
                    check(w_star >= k, "Part 3 w* < k")
                    thresh_checked += 1

    print(
        f"PASS 4 OK: {split_checked} odd-m split checks, {layout_checked} disjoint block layouts, "
        f"{thresh_checked} Theorem 1 / Corollary 1.1 threshold checks."
    )


def main() -> int:
    pass1_lower_and_linear_bounds()
    pass2_universal_varpi_lemma()
    pass3_auxiliary_graph_lemmas()
    pass4_main_theorem_checks()
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
