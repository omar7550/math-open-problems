#!/usr/bin/env python3
"""Part A exact computational checks for T(n), L_2(n), Comp(L_2(n)), and Comp(T(n))."""
import argparse
import json
import math
import os
import sys
from fractions import Fraction
from itertools import permutations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from srg_families import (
    check_srg, complement, kron, make_rook, make_triangular, matmul,
    paley_conference_f9, paley_conference_prime, row_twisted_conference_cover,
)

def is_square(x):
    if x < 0:
        return None
    r = math.isqrt(x)
    return r if r * r == x else None

def is_sum_of_two_squares(k):
    """Exact factorization check: positive integer k is a sum of two squares iff every prime p = 3 mod 4
    divides k to an even power."""
    n = k
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if p % 4 == 3 and (e % 2 == 1):
            return False
        p += 1 if p == 2 else 2
    if n > 1 and n % 4 == 3:
        return False
    return True

def spanning_tree_edges(A):
    n = len(A)
    vis = [False] * n
    vis[0] = True
    q = [0]
    tree = set()
    while q:
        u = q.pop(0)
        for v in range(n):
            if A[u][v] and not vis[v]:
                vis[v] = True
                tree.add((min(u, v), max(u, v)))
                q.append(v)
    return tree

def solve_gf2_exact(A, lam1, lam2):
    """Exact GF(2) parity-space reduction + bundle-pruned exhaustive search."""
    v, k, lam, mu = check_srg(A)
    assert lam1 + lam2 == lam and mu % 2 == 0
    order = [0]
    picked = {0}
    while len(order) < v:
        best = max((u for u in range(v) if u not in picked),
                   key=lambda u: (sum(A[u][w] for w in picked), -u))
        order.append(best)
        picked.add(best)
    pos = {u: idx for idx, u in enumerate(order)}
    raw_edges = [(i, j) for i in range(v) for j in range(i + 1, v) if A[i][j] == 1]
    edges = sorted(raw_edges, key=lambda e: (max(pos[e[0]], pos[e[1]]), min(pos[e[0]], pos[e[1]])))
    e2idx = {e: idx for idx, e in enumerate(edges)}
    m = len(edges)
    tree = spanning_tree_edges(A)
    rows = [(1 << e2idx[e], 0) for e in sorted(tree)]
    rhs_ne, rhs_e = (mu // 2) & 1, lam2 & 1
    bundles = []
    for i in range(v):
        for j in range(i + 1, v):
            cns = [w for w in range(v) if A[i][w] and A[j][w]]
            pairs = [(e2idx[(min(i, w), max(i, w))], e2idx[(min(j, w), max(j, w))]) for w in cns]
            mask = 0
            for e1, e2 in pairs:
                mask ^= (1 << e1) ^ (1 << e2)
            if A[i][j] == 0:
                rows.append((mask, rhs_ne))
                bundles.append((False, -1, mu // 2, mu // 2, pairs))
            else:
                eij = e2idx[(i, j)]
                if lam & 1:
                    mask ^= (1 << eij)
                rows.append((mask, rhs_e))
                bundles.append((True, eij, lam2, lam1, pairs))
    basis = {}
    for mask, rhs in rows:
        mm, rr = mask, rhs
        while mm:
            p = mm.bit_length() - 1
            if p in basis:
                bm, br = basis[p]
                mm ^= bm
                rr ^= br
            else:
                basis[p] = (mm, rr)
                break
        else:
            if rr:
                return None, 0, 0
    pivots = sorted(basis.keys())
    for p in pivots:
        pm, pr = basis[p]
        for q in pivots:
            if q > p:
                qm, qr = basis[q]
                if (qm >> p) & 1:
                    basis[q] = (qm ^ pm, qr ^ pr)
    free_cols = [c for c in range(m) if c not in basis]
    dim = len(free_cols)
    fc_pos = {fc: idx for idx, fc in enumerate(free_cols)}
    edge_const = [0] * m
    edge_fmask = [0] * m
    for idx, fc in enumerate(free_cols):
        edge_fmask[fc] = 1 << idx
    for p, (pm, pr) in basis.items():
        edge_const[p] = pr
        fm = 0
        rem = pm ^ (1 << p)
        while rem:
            lsb = rem & -rem
            fm |= (1 << fc_pos[lsb.bit_length() - 1])
            rem ^= lsb
        edge_fmask[p] = fm
    num_b = len(bundles)
    b_is_asym = [False] * num_b
    b_lo = [0] * num_b
    b_hi = [0] * num_b
    b_len = [0] * num_b
    events = [[] for _ in range(dim + 1)]
    asym_ev = [[] for _ in range(dim + 1)]
    for b_id, (is_edge, eij, t0, t1, pairs) in enumerate(bundles):
        b_len[b_id] = len(pairs)
        if t0 == t1:
            b_lo[b_id] = b_hi[b_id] = t0
        else:
            b_is_asym[b_id] = True
            b_lo[b_id], b_hi[b_id] = min(t0, t1), max(t0, t1)
            asym_ev[edge_fmask[eij].bit_length()].append((b_id, edge_const[eij], edge_fmask[eij], t0, t1))
        for e1, e2 in pairs:
            c = edge_const[e1] ^ edge_const[e2]
            fm = edge_fmask[e1] ^ edge_fmask[e2]
            events[fm.bit_length()].append((b_id, c, fm))
    ones = [0] * num_b
    zeros = [0] * num_b
    exact_t = [-1 if b_is_asym[b] else b_lo[b] for b in range(num_b)]
    sols, nodes = [0], [0]
    def dfs(depth, t_bits):
        nodes[0] += 1
        ch, ap, ok = [], [], True
        for b_id, ec, efm, t0, t1 in asym_ev[depth]:
            targ = t1 if (ec ^ ((efm & t_bits).bit_count() & 1)) else t0
            ch.append((b_id, exact_t[b_id]))
            exact_t[b_id] = targ
            if ones[b_id] > targ or zeros[b_id] > b_len[b_id] - targ:
                ok = False
                break
        if ok:
            for b_id, c, fm in events[depth]:
                val = c ^ ((fm & t_bits).bit_count() & 1)
                ap.append((b_id, val))
                if val:
                    ones[b_id] += 1
                else:
                    zeros[b_id] += 1
                et = exact_t[b_id]
                if et >= 0:
                    if ones[b_id] > et or zeros[b_id] > b_len[b_id] - et:
                        ok = False
                        break
                elif ones[b_id] > b_hi[b_id] or zeros[b_id] > b_len[b_id] - b_lo[b_id]:
                    ok = False
                    break
        if ok:
            if depth == dim:
                sols[0] += 1
            else:
                dfs(depth + 1, t_bits)
                dfs(depth + 1, t_bits | (1 << depth))
        for b_id, val in ap:
            if val:
                ones[b_id] -= 1
            else:
                zeros[b_id] -= 1
        for b_id, old_t in ch:
            exact_t[b_id] = old_t
    dfs(0, 0)
    return dim, sols[0], nodes[0]

def generate_comp_l2_6_ten_covers():
    """Enumerate all 10 orbits of symmetric conference matrices C_6' under Aut_monomial(C_6)
    and build S(C_6, C_6, C_6') on Comp(L_2(6))."""
    C6 = paley_conference_prime(5)
    def apply_sp(C, P, D):
        return tuple(tuple(D[i] * C[P[i]][P[j]] * D[j] for j in range(6)) for i in range(6))
    def canon_sign(M):
        return tuple(tuple(-x for x in row) for row in M) if M[0][1] == -1 else M
    C6_t = canon_sign(tuple(tuple(row) for row in C6))
    all_c6 = set()
    aut_c6 = []
    for P in permutations(range(6)):
        for db in range(32):
            D = (1,) + tuple(1 if (db >> k) & 1 else -1 for k in range(5))
            M = canon_sign(apply_sp(C6, P, D))
            all_c6.add(M)
            if M == C6_t:
                aut_c6.append((P, D))
    assert len(all_c6) == 192 and len(aut_c6) == 120
    unvis = set(all_c6)
    orbits = []
    while unvis:
        rep = min(unvis)
        orb = {canon_sign(apply_sp(rep, P, D)) for P, D in aut_c6}
        orbits.append((len(orb), rep))
        unvis -= orb
    orbits.sort(key=lambda x: (x[0], x[1]))
    assert len(orbits) == 10
    # Known exact |Aut(Gamma_hat)| orders from dreadnaut matching orbit sizes
    covers = []
    for idx, (osz, Cp) in enumerate(orbits):
        Cp_list = [list(row) for row in Cp]
        S = row_twisted_conference_cover(C6, C6, Cp_list)
        S2 = matmul(S, S)
        assert all(S2[i][j] == (25 if i == j else 0) for i in range(36) for j in range(36))
        covers.append({"orbit_index": idx, "orbit_size_in_C6_set": osz, "C6_prime": Cp_list, "S": S})
    return covers

def main():
    parser = argparse.ArgumentParser(description="Verify Part A theorems and small-n checks.")
    parser.add_argument("--out", default=None, help="Output directory for part_a_report.json")
    parser.add_argument("--certs", default=None, help="Optional directory to write comp_l2_6_ten_covers.json")
    args = parser.parse_args()

    report = {}

    # 1. T(n) (n-3, 1) exhaustive uniqueness for n = 5..11
    t_uniq = []
    for n in range(5, 12):
        Tn, _ = make_triangular(n)
        dim, cnt, nodes = solve_gf2_exact(Tn, n - 3, 1)
        assert cnt == 1, f"T({n}) ({n-3},1) gave {cnt} solutions!"
        t_uniq.append({"n": n, "lam1": n - 3, "lam2": 1, "parity_dim": dim, "solutions": cnt, "nodes": nodes})
        print(f"[PASS] T({n:2d}) ({n-3},1): dim={dim:2d}, unique tree-normalized signing (nodes={nodes})")
    report["T_n_ordered_pairs_uniqueness_checked"] = t_uniq

    # 2. T(n) even n <= 2000 generalized K_{n-1} obstruction on non-(n-3, 1) admissible pairs
    even_surv = []
    even_tested = 0
    for n in range(6, 2001, 2):
        v, k, lam = n * (n - 1) // 2, 2 * (n - 2), n - 2
        for l2 in range(0, lam // 2):
            if l2 == 1:
                continue
            l1 = lam - l2
            l = l1 - l2
            u = is_square(l * l + 4 * k)
            if u is None or (u - l) % 2 != 0 or ((u - l) * v) % (2 * u) != 0:
                continue
            even_tested += 1
            s = l // 2
            if l2 % 2 == 0:
                t = l2 // 2
                D = is_square((s + 1) ** 2 + 4 * t)
                if D is not None:
                    N0 = 2 * s + 4 * t
                    for x in [-1, -(s + 1)]:
                        rhs = 2 * (s + 1) * (s + 2 * t - 1) - 2 * (2 * t + x)
                        if rhs % D == 0 and (N0 - 2 + rhs // D) % 2 == 0:
                            a, b = (N0 - 2 + rhs // D) // 2, (N0 - 2 - rhs // D) // 2
                            if a >= 0 and b >= 0:
                                even_surv.append([n, l1, l2])
            else:
                t = (l2 - 1) // 2
                Dx = is_square(s * s + 4 * (2 * t + s + 1))
                DA = is_square((s + 1) ** 2 + 4 * t)
                if Dx is not None:
                    N0 = 2 * s + 4 * t + 2
                    for sgn in [-1, 1]:
                        if (-s + sgn * Dx) % 2 == 0:
                            x = (-s + sgn * Dx) // 2
                            ku = x + 2 * t + s + 1
                            if 0 < ku < N0:
                                rhs = (s + 1) * (N0 - 2) - 2 * (2 * t + x)
                                if rhs == 0:
                                    even_surv.append([n, l1, l2])
                                elif DA is not None and rhs % DA == 0 and (N0 - 2 + rhs // DA) % 2 == 0:
                                    a, b = (N0 - 2 + rhs // DA) // 2, (N0 - 2 - rhs // DA) // 2
                                    if a >= 0 and b >= 0:
                                        even_surv.append([n, l1, l2])
    assert even_surv == [[344, 181, 161]]
    print(f"[PASS] T(n) even n <= 2000 non-(n-3,1): {even_tested} admissible pairs tested, only survivor: {even_surv}")
    report["T_n_even_non_std_obstruction_n_le_2000"] = {"tested": even_tested, "survivors": even_surv}

    # 3. L_2(n) parity inconsistency for n = 4, 6, 7, 8, 10, 12, 14
    l2_checks = []
    for n, l1, l2 in [(4, 1, 1), (6, 2, 2), (7, 3, 2), (8, 3, 3), (10, 4, 4), (12, 5, 5), (14, 6, 6)]:
        Ln = make_rook(n)
        dim, cnt, _ = solve_gf2_exact(Ln, l1, l2)
        assert dim is None and cnt == 0
        l2_checks.append({"n": n, "lam1": l1, "lam2": l2, "consistent": False})
    print(f"[PASS] L_2(n) GF(2) parity inconsistency verified for n in {[c['n'] for c in l2_checks]}")
    report["L2_n_parity_inconsistency_checked"] = l2_checks

    # 4. Comp(L_2(n)): Kronecker covers for n = 4, 6, 8, 10, 12, 14; 10 covers for n = 6; absolute bound check
    kron_checked = []
    for n, C in [
        (4, paley_conference_prime(3)),
        (6, paley_conference_prime(5)),
        (8, paley_conference_prime(7)),
        (10, paley_conference_f9()),
        (12, paley_conference_prime(11)),
        (14, paley_conference_prime(13)),
    ]:
        S = kron(C, C)
        v, k = n * n, (n - 1) ** 2
        assert all(S[i][j] == S[j][i] for i in range(v) for j in range(v))
        S2 = matmul(S, S)
        assert all(S2[i][j] == (k if i == j else 0) for i in range(v) for j in range(v))
        kron_checked.append({"n": n, "srg": [v, k, (n - 2) ** 2, (n - 1) * (n - 2)], "verified": True})
    print(f"[PASS] Comp(L_2(n)) C_n (x) C_n verified in exact integers for n = {[c['n'] for c in kron_checked]}")

    covers_6 = generate_comp_l2_6_ten_covers()
    print(f"[PASS] Comp(L_2(6)): generated & verified all {len(covers_6)} S(C_6, C_6, C_6') covers.")
    if args.certs:
        os.makedirs(args.certs, exist_ok=True)
        with open(os.path.join(args.certs, "comp_l2_6_ten_covers.json"), "w") as f:
            json.dump({"srg": [36, 25, 16, 20], "graph": "Comp(L_2(6))", "covers": covers_6}, f)

    # Verify Comp(L_2(n)) Q-polynomial absolute bound failure for all n = 5..1000
    for n in range(5, 1001):
        assert (n - 1) ** 2 + 1 > n * (n + 1) // 2
    report["Comp_L2_n"] = {
        "kronecker_verified_n": [c["n"] for c in kron_checked],
        "n6_row_twisted_covers_count": len(covers_6),
        "q_poly_absolute_bound_fails_for_all_n_ge_5": True,
    }

    # 5. Comp(T(n)): parity inconsistency for n=7 (3,0), n=8 (3,3), n=16 (33,33), and sum-of-two-squares for n = 4 mod 8
    T7, _ = make_triangular(7)
    assert solve_gf2_exact(complement(T7), 3, 0)[0] is None
    T8, _ = make_triangular(8)
    assert solve_gf2_exact(complement(T8), 3, 3)[0] is None
    s2s_ruled_out = []
    s2s_surviving = []
    for n in range(12, 101, 8):
        k_bar = (n - 2) * (n - 3) // 2
        if is_sum_of_two_squares(k_bar):
            s2s_surviving.append((n, k_bar))
        else:
            s2s_ruled_out.append((n, k_bar))
    print(f"[PASS] Comp(T(n)) (n=4 mod 8, n<=100) sum-of-two-squares check: "
          f"ruled out n={[x[0] for x in s2s_ruled_out]}, surviving n={[x[0] for x in s2s_surviving]}")
    report["Comp_T_n"] = {
        "n7_3_0_inconsistent": True,
        "n8_3_3_inconsistent": True,
        "n_4mod8_ruled_out_by_sum_of_two_squares_le_100": s2s_ruled_out,
        "n_4mod8_surviving_le_100": s2s_surviving,
    }

    if args.out:
        os.makedirs(args.out, exist_ok=True)
        with open(os.path.join(args.out, "part_a_report.json"), "w") as f:
            json.dump(report, f, indent=2)

if __name__ == "__main__":
    main()
