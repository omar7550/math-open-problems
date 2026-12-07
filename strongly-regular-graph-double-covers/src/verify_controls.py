#!/usr/bin/env python3
"""Verify Controls (a), (b), (c), (d) in exact integer and GF(2) arithmetic."""
import argparse
import json
import os
import sys
from itertools import permutations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from srg_library import (
    check_srg, complement, find_t8_isomorphism, kron, make_chang_graphs,
    make_clebsch, make_kps_fig5_matrix, make_rook, make_shrikhande,
    make_t8_51_signing, make_triangular, matmul, paley_conference_prime, transpose,
)
from method_a_gf2_search import solve_method_a, spanning_tree_edges, verify_signing_exact

def tree_normalize(S, tree_edges):
    """Switch S -> D S D so every edge in tree_edges has sign +1."""
    n = len(S)
    adj = [[] for _ in range(n)]
    for u, v in tree_edges:
        adj[u].append(v)
        adj[v].append(u)
    d = [0] * n
    d[0] = 1
    q = [0]
    while q:
        u = q.pop(0)
        for v in adj[u]:
            if d[v] == 0:
                d[v] = d[u] * S[u][v]
                q.append(v)
    assert all(x in (-1, 1) for x in d)
    return tuple(tuple(d[i] * S[i][j] * d[j] for j in range(n)) for i in range(n))

def apply_perm(S, perm):
    """Return P S P^T where (P S P^T)[i][j] = S[perm[i]][perm[j]]."""
    n = len(S)
    return [[S[perm[i]][perm[j]] for j in range(n)] for i in range(n)]

def classify_comp_rook4(sols, A):
    """Classify tree-normalized signings of Comp(L_2(4)) under Aut(Comp(L_2(4))) = (S_4 x S_4) : C_2
    (order 1152), plus optional global negation S -> -S (which swaps R_1 and R_3)."""
    tree = spanning_tree_edges(A)
    norm_sols = [tree_normalize(S, tree) for S in sols]
    sol_set = set(norm_sols)
    assert len(sol_set) == len(sols) == 82

    # Build all 1152 automorphisms of L_2(4) (and hence Comp(L_2(4)))
    perms = []
    for pr in permutations(range(4)):
        for pc in permutations(range(4)):
            # (r, c) -> (pr[r], pc[c])
            p1 = [pr[i // 4] * 4 + pc[i % 4] for i in range(16)]
            # transpose: (r, c) -> (pc[c], pr[r])
            p2 = [pc[i % 4] * 4 + pr[i // 4] for i in range(16)]
            perms.append(p1)
            perms.append(p2)
    assert len(perms) == 1152
    # Spot check automorphisms preserve A
    for p in perms[::37]:
        for i in range(16):
            for j in range(16):
                assert A[p[i]][p[j]] == A[i][j]

    # Note: an automorphism of the double cover graph Gamma_hat preserves the fiber partition
    # (since antipodes are the unique pairs of distinct vertices with 0 common neighbors in Gamma_hat;
    # all other pairs have lambda_1=2, lambda_2=2, or mu/2=3 common neighbors).
    # Thus Aut(Gamma_hat) projects onto Stab_{Aut(Gamma)}([S]) with kernel {id, fiber_swap} of order 2!
    # Therefore |Aut(Gamma_hat)| = 2 * |Stab_{Aut(Gamma)}([S])|.
    # Also check whether [S] and [-S] lie in the same Aut(Gamma)-orbit (i.e. Gamma_hat ~= Gamma_check).
    unvisited = set(sol_set)
    orbits = []
    while unvisited:
        rep = min(unvisited)
        orb = set()
        stab = 0
        for p in perms:
            img = tree_normalize(apply_perm(rep, p), tree)
            assert img in sol_set
            orb.add(img)
            if img == rep:
                stab += 1
        assert len(orb) * stab == 1152
        neg_rep = tree_normalize([[-rep[i][j] for j in range(16)] for i in range(16)], tree)
        self_dual = (neg_rep in orb)
        orbits.append({
            "orbit_size": len(orb),
            "stab_in_aut_base": stab,
            "aut_cover_order": 2 * stab,
            "self_dual_sign_negation": self_dual,
            "rep": [list(row) for row in rep],
            "members": orb,
        })
        unvisited -= orb

    orbits.sort(key=lambda o: -o["aut_cover_order"])
    # Check that C_4 (x) C_4 lies in the order-1152 orbit
    C4 = paley_conference_prime(3)
    S_kron = kron(C4, C4)
    S_kron_norm = tree_normalize(S_kron, tree)
    assert S_kron_norm in orbits[0]["members"]
    for o in orbits:
        del o["members"]
    return orbits

def find_odd_asymmetry_cycle(W):
    """Find an explicit closed walk in |W| with an odd number of asymmetric edges (W_ij = -W_ji),
    proving no diagonal sign matrices D1, D2 can satisfy (D1 W D2)^T = D1 W D2."""
    n = len(W)
    color = [None] * n
    parent = [None] * n
    color[0] = 1
    q = [0]
    while q:
        u = q.pop(0)
        for v in range(n):
            if W[u][v] != 0:
                sgn = W[u][v] * W[v][u]  # +1 if symmetric, -1 if skew
                req = color[u] * sgn
                if color[v] is None:
                    color[v] = req
                    parent[v] = u
                    q.append(v)
                elif color[v] != req:
                    # Reconstruct paths from u and v to root 0 to form an explicit cycle
                    pu, pv = [], []
                    x = u
                    while x is not None:
                        pu.append(x)
                        x = parent[x]
                    x = v
                    while x is not None:
                        pv.append(x)
                        x = parent[x]
                    pu.reverse()
                    pv.reverse()
                    lca = 0
                    while lca + 1 < len(pu) and lca + 1 < len(pv) and pu[lca + 1] == pv[lca + 1]:
                        lca += 1
                    cycle = pu[lca:] + list(reversed(pv[lca:]))
                    # Verify product of W[a][b]*W[b][a] around cycle is -1
                    prod = 1
                    for idx in range(len(cycle) - 1):
                        a, b = cycle[idx], cycle[idx + 1]
                        assert W[a][b] != 0 and W[b][a] != 0
                        prod *= W[a][b] * W[b][a]
                    assert prod == -1
                    return cycle
    return None

def main():
    parser = argparse.ArgumentParser(description="Verify Controls (a)-(d) in exact arithmetic.")
    parser.add_argument("--out", default=None, help="Output directory for controls_report.json")
    parser.add_argument("--certs", default=None, help="Optional directory to write control certificates")
    args = parser.parse_args()

    report = {}

    # Control (a): SRG(16,9,4,6) = Comp(Rook4) and Comp(Shrikhande)
    comp_rook4 = complement(make_rook(4))
    res_a = solve_method_a(comp_rook4, 2, 2)
    assert res_a["parity_dim"] == 14 and len(res_a["solutions"]) == 82
    orbits_a = classify_comp_rook4(res_a["solutions"], comp_rook4)
    aut_orders = [o["aut_cover_order"] for o in orbits_a]
    assert aut_orders == [1152, 72, 48], f"Unexpected |Aut| orders: {aut_orders}"
    assert sum(o["orbit_size"] for o in orbits_a) == 82
    res_a_shrik = solve_method_a(complement(make_shrikhande()), 2, 2)
    assert not res_a_shrik["consistent"]
    report["control_a_srg_16_9_4_6"] = {
        "comp_rook4_parity_dim": res_a["parity_dim"],
        "comp_rook4_tree_normalized_solutions": len(res_a["solutions"]),
        "num_isomorphism_classes": len(orbits_a),
        "classes": [
            {k: v for k, v in o.items() if k != "rep"} for o in orbits_a
        ],
        "c4_kron_c4_in_order_1152_class": True,
        "comp_shrikhande_consistent": res_a_shrik["consistent"],
    }
    print(f"[PASS] Control (a) SRG(16,9,4,6): dim=14, 82 signings -> 3 classes, |Aut|={aut_orders}; "
          f"Comp(Shrikhande) inconsistent.")

    # Control (b): Further solved rows of Table 1
    clebsch = make_clebsch()
    res_clebsch = solve_method_a(clebsch, 0, 0)
    assert res_clebsch["parity_dim"] == 1 and len(res_clebsch["solutions"]) == 2
    # Check the 2 tree-normalized signings of Clebsch are S and -S (up to tree-switching)
    t_c = spanning_tree_edges(clebsch)
    s0 = tree_normalize(res_clebsch["solutions"][0], t_c)
    s1 = tree_normalize(res_clebsch["solutions"][1], t_c)
    neg_s0 = tree_normalize([[-s0[i][j] for j in range(16)] for i in range(16)], t_c)
    assert s1 == neg_s0

    neg_controls = {}
    T8, _ = make_triangular(8)
    for label, G, l1, l2 in [
        ("Comp_Clebsch_16_10_6_6", complement(clebsch), 3, 3),
        ("Rook4_16_6_2_2", make_rook(4), 1, 1),
        ("Shrikhande_16_6_2_2", make_shrikhande(), 1, 1),
        ("Comp_T8_28_15_6_10", complement(T8), 3, 3),
    ] + [(cn + "_28_12_6_4", CG, 3, 3) for cn, CG in make_chang_graphs()]:
        r = solve_method_a(G, l1, l2)
        assert not r["consistent"]
        neg_controls[label] = {"srg": list(r["params"]), "consistent": False}

    report["control_b_solved_table1_rows"] = {
        "positive_clebsch_16_5_0_2": {
            "parity_dim": res_clebsch["parity_dim"],
            "tree_normalized_solutions": len(res_clebsch["solutions"]),
            "solutions_are_S_and_minus_S": True,
            "unique_cover": "Wells graph",
        },
        "negative_inconsistent_rows": neg_controls,
    }
    print(f"[PASS] Control (b) Table 1 solved rows: Clebsch dim=1 (2 signings S,-S -> unique Wells); "
          f"{len(neg_controls)} negative cases all inconsistent.")

    # Control (c): Known T(8) signing with (lam1, lam2) = (5, 1), eigenvalues 6 and -2
    S_51 = make_t8_51_signing()
    assert verify_signing_exact(T8, S_51, 12, 5, 1)
    # Check (S - 6I)(S + 2I) = 0 and trace(S) = 0 => mult(6) = 7, mult(-2) = 21
    S51_sq = matmul(S_51, S_51)
    for i in range(28):
        for j in range(28):
            assert S51_sq[i][j] - 4 * S_51[i][j] - (12 if i == j else 0) == 0
    tr_S51 = sum(S_51[i][i] for i in range(28))
    assert tr_S51 == 0
    res_t8_51 = solve_method_a(T8, 5, 1)
    assert res_t8_51["parity_dim"] == 35 and len(res_t8_51["solutions"]) == 1
    t_t8 = spanning_tree_edges(T8)
    assert tree_normalize(S_51, t_t8) == tree_normalize(res_t8_51["solutions"][0], t_t8)
    report["control_c_t8_5_1"] = {
        "srg": [28, 12, 6, 4],
        "lam1": 5, "lam2": 1,
        "exact_eq_S2_eq_12I_plus_4S": True,
        "minimal_poly": "(S - 6I)(S + 2I) = 0",
        "trace": tr_S51,
        "eigenvalues": {"6": 7, "-2": 21},
        "parity_dim": res_t8_51["parity_dim"],
        "unique_tree_normalized_signing_on_T8": True,
    }
    print("[PASS] Control (c) T(8) (5,1): S^2 = 12I + 4S verified; unique tree-normalized signing on T(8).")

    # Control (d): Figure 5 of arXiv:2202.01369
    W = make_kps_fig5_matrix()
    WT = transpose(W)
    WWT = matmul(W, WT)
    assert all(WWT[i][j] == (12 if i == j else 0) for i in range(28) for j in range(28))
    absW = [[abs(W[i][j]) for j in range(28)] for i in range(28)]
    assert check_srg(absW) == (28, 12, 6, 4)
    phi = find_t8_isomorphism(absW)
    assert phi is not None
    asym_pairs = sum(1 for i in range(28) for j in range(i + 1, 28) if absW[i][j] == 1 and W[i][j] != W[j][i])
    assert asym_pairs > 0
    odd_cycle = find_odd_asymmetry_cycle(W)
    assert odd_cycle is not None
    report["control_d_kps_fig5"] = {
        "WWT_eq_12I": True,
        "support_srg": [28, 12, 6, 4],
        "support_isomorphic_to_T8": True,
        "explicit_isomorphism_to_2subsets": [list(p) for p in phi],
        "is_symmetric": False,
        "asymmetric_edge_pairs": asym_pairs,
        "total_edges": 168,
        "symmetrizable_by_D1_W_D2": False,
        "odd_asymmetry_cycle_witness": odd_cycle,
    }
    print(f"[PASS] Control (d) KPS Fig 5: W W^T = 12I, |W| ~= T(8) via explicit bijection, "
          f"asym_edges={asym_pairs}/168, odd-asymmetry cycle={odd_cycle}.")

    if args.out:
        os.makedirs(args.out, exist_ok=True)
        with open(os.path.join(args.out, "controls_report.json"), "w") as f:
            json.dump(report, f, indent=2)

    if args.certs:
        os.makedirs(args.certs, exist_ok=True)
        with open(os.path.join(args.certs, "srg16_9_4_6_covers.json"), "w") as f:
            json.dump({"srg": [16, 9, 4, 6], "graph": "Comp(L_2(4))", "classes": orbits_a}, f, indent=2)
        with open(os.path.join(args.certs, "t8_51_signing.json"), "w") as f:
            json.dump({"srg": [28, 12, 6, 4], "graph": "T(8)", "lam1": 5, "lam2": 1, "S": S_51}, f, indent=2)
        with open(os.path.join(args.certs, "kps_fig5_matrix.json"), "w") as f:
            json.dump({
                "source": "arXiv:2202.01369 Figure 5",
                "W": W,
                "isomorphism_to_T8": [list(p) for p in phi],
                "odd_asymmetry_cycle_witness": odd_cycle,
            }, f, indent=2)

if __name__ == "__main__":
    main()
