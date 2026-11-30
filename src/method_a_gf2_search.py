#!/usr/bin/env python3
"""Method A: Theorem 3 GF(2) parity-space reduction + exact bundle-pruned exhaustive search."""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from srg_library import (
    check_srg, complement, make_clebsch, make_rook, make_shrikhande,
    make_triangular, make_chang_graphs, matmul,
)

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
    assert len(tree) == n - 1, "Graph is not connected"
    return tree

def verify_signing_exact(A, S, k, lam1, lam2):
    """Exact integer verification that S = S^T, |S| = A, and S^2 = k I + (lam1 - lam2) S."""
    n = len(A)
    diff = lam1 - lam2
    for i in range(n):
        if S[i][i] != 0:
            return False
        for j in range(i + 1, n):
            if S[i][j] != S[j][i]:
                return False
            if A[i][j] == 1 and S[i][j] not in (-1, 1):
                return False
            if A[i][j] == 0 and S[i][j] != 0:
                return False
    S2 = matmul(S, S)
    for i in range(n):
        for j in range(n):
            exp = k if i == j else diff * S[i][j]
            if S2[i][j] != exp:
                return False
    return True

def solve_method_a(A, lam1, lam2):
    """Exhaustive search of the spanning-tree-reduced GF(2) parity affine space.

    Returns dict with:
      params: (v, k, lam, mu)
      lam1, lam2: int
      consistent: bool
      parity_dim: int or None
      num_edges: int
      tree_size: int
      nodes: int
      solutions: list of v x v signed integer matrices (tree-normalized)
      elapsed_sec: float
    """
    t0 = time.perf_counter()
    params = check_srg(A)
    assert params is not None, "Input matrix is not an SRG"
    v, k, lam, mu = params
    assert lam1 + lam2 == lam and mu % 2 == 0

    # Greedy dense-prefix vertex ordering (graph-agnostic): start at vertex 0 and
    # repeatedly pick the unpicked vertex with maximum edges into the already-picked set.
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

    # GF(2) parity equations (Theorem 3 of arXiv:2610.05420) + spanning-tree gauge x_e = 0
    rows = [(1 << e2idx[e], 0) for e in sorted(tree)]
    rhs_ne = (mu // 2) & 1
    rhs_e = lam2 & 1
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

    # Exact RREF over GF(2), pivoting on highest bit so earliest edges become free coordinates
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
                return {
                    "params": params, "lam1": lam1, "lam2": lam2,
                    "consistent": False, "parity_dim": None,
                    "num_edges": m, "tree_size": len(tree),
                    "nodes": 0, "solutions": [],
                    "elapsed_sec": round(time.perf_counter() - t0, 4),
                }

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

    # Affine parameterization: x_e(t) = edge_const[e] ^ <edge_fmask[e], t> for t in F_2^dim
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
            col = lsb.bit_length() - 1
            fm |= (1 << fc_pos[col])
            rem ^= lsb
        edge_fmask[p] = fm

    # Schedule every two-path linear functional at its exact determination depth
    num_b = len(bundles)
    b_is_asym = [False] * num_b
    b_lo_ones = [0] * num_b
    b_hi_ones = [0] * num_b
    b_len = [0] * num_b
    events_at_depth = [[] for _ in range(dim + 1)]
    asym_edge_at_depth = [[] for _ in range(dim + 1)]

    for b_id, (is_edge, eij, t0_ones, t1_ones, pairs) in enumerate(bundles):
        b_len[b_id] = len(pairs)
        if t0_ones == t1_ones:
            b_lo_ones[b_id] = b_hi_ones[b_id] = t0_ones
        else:
            b_is_asym[b_id] = True
            b_lo_ones[b_id] = min(t0_ones, t1_ones)
            b_hi_ones[b_id] = max(t0_ones, t1_ones)
            ec, efm = edge_const[eij], edge_fmask[eij]
            asym_edge_at_depth[efm.bit_length()].append((b_id, ec, efm, t0_ones, t1_ones))
        for e1, e2 in pairs:
            c = edge_const[e1] ^ edge_const[e2]
            fm = edge_fmask[e1] ^ edge_fmask[e2]
            events_at_depth[fm.bit_length()].append((b_id, c, fm))

    ones = [0] * num_b
    zeros = [0] * num_b
    exact_target = [-1 if b_is_asym[b] else b_lo_ones[b] for b in range(num_b)]
    sol_t_list = []
    nodes = [0]

    def dfs(depth, t_bits):
        nodes[0] += 1
        changed_targets = []
        ok = True
        for b_id, ec, efm, t0_ones, t1_ones in asym_edge_at_depth[depth]:
            val = ec ^ ((efm & t_bits).bit_count() & 1)
            targ = t1_ones if val else t0_ones
            changed_targets.append((b_id, exact_target[b_id]))
            exact_target[b_id] = targ
            if ones[b_id] > targ or zeros[b_id] > b_len[b_id] - targ:
                ok = False
                break
        applied = []
        if ok:
            for b_id, c, fm in events_at_depth[depth]:
                val = c ^ ((fm & t_bits).bit_count() & 1)
                applied.append((b_id, val))
                if val:
                    ones[b_id] += 1
                else:
                    zeros[b_id] += 1
                et = exact_target[b_id]
                if et >= 0:
                    if ones[b_id] > et or zeros[b_id] > b_len[b_id] - et:
                        ok = False
                        break
                else:
                    if ones[b_id] > b_hi_ones[b_id] or zeros[b_id] > b_len[b_id] - b_lo_ones[b_id]:
                        ok = False
                        break
        if ok:
            if depth == dim:
                sol_t_list.append(t_bits)
            else:
                dfs(depth + 1, t_bits)
                dfs(depth + 1, t_bits | (1 << depth))
        for b_id, val in applied:
            if val:
                ones[b_id] -= 1
            else:
                zeros[b_id] -= 1
        for b_id, old_t in changed_targets:
            exact_target[b_id] = old_t

    dfs(0, 0)

    # Reconstruct full integer matrices S and verify each in exact integer arithmetic
    sol_matrices = []
    for t_bits in sol_t_list:
        S = [[0] * v for _ in range(v)]
        for idx, (i, j) in enumerate(edges):
            bit = edge_const[idx] ^ ((edge_fmask[idx] & t_bits).bit_count() & 1)
            val = -1 if bit else 1
            S[i][j] = S[j][i] = val
        assert verify_signing_exact(A, S, k, lam1, lam2), "Exact matrix check failed!"
        sol_matrices.append(S)

    return {
        "params": params, "lam1": lam1, "lam2": lam2,
        "consistent": True, "parity_dim": dim,
        "num_edges": m, "tree_size": len(tree),
        "nodes": nodes[0], "solutions": sol_matrices,
        "elapsed_sec": round(time.perf_counter() - t0, 4),
    }

def main():
    parser = argparse.ArgumentParser(description="Run Method A on controls and T(8).")
    parser.add_argument("--out", default=None, help="Directory to write method_a_report.json")
    args = parser.parse_args()

    T8, _ = make_triangular(8)
    cases = [
        ("Clebsch_16_5_0_2", make_clebsch(), 0, 0, 1, 2),
        ("Comp_Clebsch_16_10_6_6", complement(make_clebsch()), 3, 3, None, 0),
        ("Rook4_16_6_2_2", make_rook(4), 1, 1, None, 0),
        ("Shrikhande_16_6_2_2", make_shrikhande(), 1, 1, None, 0),
        ("Comp_Rook4_16_9_4_6", complement(make_rook(4)), 2, 2, 14, 82),
        ("Comp_Shrikhande_16_9_4_6", complement(make_shrikhande()), 2, 2, None, 0),
        ("Comp_T8_28_15_6_10", complement(T8), 3, 3, None, 0),
    ]
    for cname, C in make_chang_graphs():
        cases.append((cname + "_28_12_6_4_33", C, 3, 3, None, 0))
        cases.append((cname + "_28_12_6_4_51", C, 5, 1, None, 0))
    cases.append(("T8_28_12_6_4_51", T8, 5, 1, 35, 1))
    cases.append(("T8_28_12_6_4_33", T8, 3, 3, 35, 0))

    summary = []
    for name, A, l1, l2, exp_dim, exp_cnt in cases:
        res = solve_method_a(A, l1, l2)
        assert res["parity_dim"] == exp_dim, f"{name}: dim {res['parity_dim']} != {exp_dim}"
        assert len(res["solutions"]) == exp_cnt, f"{name}: sols {len(res['solutions'])} != {exp_cnt}"
        row = {
            "name": name,
            "srg": list(res["params"]),
            "lam1": l1, "lam2": l2,
            "consistent": res["consistent"],
            "parity_dim": res["parity_dim"],
            "num_edges": res["num_edges"],
            "tree_size": res["tree_size"],
            "tree_normalized_solutions": len(res["solutions"]),
            "search_nodes": res["nodes"],
            "elapsed_sec": res["elapsed_sec"],
        }
        summary.append(row)
        print(f"[PASS] {name:26s} SRG{res['params']} ({l1},{l2}): dim={str(res['parity_dim']):>4s}, "
              f"sols={len(res['solutions']):3d}, nodes={res['nodes']:5d}, t={res['elapsed_sec']:.3f}s")

    if args.out:
        os.makedirs(args.out, exist_ok=True)
        with open(os.path.join(args.out, "method_a_report.json"), "w") as f:
            json.dump(summary, f, indent=2)

if __name__ == "__main__":
    main()
