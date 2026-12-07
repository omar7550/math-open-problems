#!/usr/bin/env python3
"""Method B: Direct DIMACS CNF encoding of S^2 = kI + (l1 - l2)S (separate from GF(2) RREF),
with exact all-solutions enumeration on positive controls and LRAT UNSAT certificates on T(8)."""
import argparse
import gzip
import json
import os
import shutil
import subprocess
import sys
import time
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from srg_library import (
    check_srg, complement, make_clebsch, make_rook, make_triangular, matmul,
)

def bfs_tree(A):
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
    assert len(tree) == n - 1
    return tree

def encode_exact_k(lits, k, guard=None):
    """Exact binomial encoding of sum(lits) == k (or guard => sum(lits) == k)."""
    n = len(lits)
    pre = [guard] if guard is not None else []
    clauses = []
    if k < n:
        for comb in combinations(lits, k + 1):
            clauses.append(pre + [-x for x in comb])
    if k > 0:
        for comb in combinations(lits, n - k + 1):
            clauses.append(pre + [x for x in comb])
    return clauses

def build_direct_srg_cnf(A, lam1, lam2, fix_tree=False):
    """Build DIMACS CNF directly from the edge signing definition:
      x_e = False (+1), x_e = True (-1) for e in E(Gamma);
      p_{u,v,w} <-> (x_{u,w} XOR x_{w,v}) for each pair {u,v} and common neighbor w;
      non-edge {u,v}: sum_w p_{u,v,w} == mu/2;
      edge {u,v}: sum_w p_{u,v,w} == (lam2 if not x_e else lam1).
    """
    v, k, lam, mu = check_srg(A)
    assert lam1 + lam2 == lam and mu % 2 == 0
    edges = [(i, j) for i in range(v) for j in range(i + 1, v) if A[i][j] == 1]
    e2v = {e: idx + 1 for idx, e in enumerate(edges)}
    nvars = len(edges)
    clauses = []
    if fix_tree:
        for e in sorted(bfs_tree(A)):
            clauses.append([-e2v[e]])
    for i in range(v):
        for j in range(i + 1, v):
            cns = [w for w in range(v) if A[i][w] and A[j][w]]
            pvars = []
            for w in cns:
                nvars += 1
                p = nvars
                pvars.append(p)
                x1 = e2v[(min(i, w), max(i, w))]
                x2 = e2v[(min(j, w), max(j, w))]
                clauses.append([-p, x1, x2])
                clauses.append([-p, -x1, -x2])
                clauses.append([p, -x1, x2])
                clauses.append([p, x1, -x2])
            if A[i][j] == 0:
                clauses.extend(encode_exact_k(pvars, mu // 2))
            else:
                if lam1 == lam2:
                    clauses.extend(encode_exact_k(pvars, lam2))
                else:
                    xe = e2v[(i, j)]
                    clauses.extend(encode_exact_k(pvars, lam2, guard=xe))
                    clauses.extend(encode_exact_k(pvars, lam1, guard=-xe))
    return nvars, clauses, edges

def build_seidel11_cnf(k5):
    """CNF for a 10-vertex graph G (normalized from an 11x11 symmetric Seidel matrix M
    with off-diag(M^2) in {-1,+1}) having k5 vertices of degree 5 and (10-k5) of degree 4."""
    pairs = [(i, j) for i in range(10) for j in range(i + 1, 10)]
    e2v = {e: idx + 1 for idx, e in enumerate(pairs)}
    nvars = len(pairs)
    clauses = []
    degs = [5 if i < k5 else 4 for i in range(10)]
    for i in range(10):
        lits = [e2v[(min(i, j), max(i, j))] for j in range(10) if j != i]
        clauses.extend(encode_exact_k(lits, degs[i]))
    for i in range(10):
        for j in range(i + 1, 10):
            avars = []
            for w in range(10):
                if w == i or w == j:
                    continue
                nvars += 1
                a = nvars
                avars.append(a)
                x1 = e2v[(min(i, w), max(i, w))]
                x2 = e2v[(min(j, w), max(j, w))]
                clauses.append([-a, x1])
                clauses.append([-a, x2])
                clauses.append([a, -x1, -x2])
            eij = e2v[(i, j)]
            c_adj, c_non = (2, 3) if (degs[i] == 5 and degs[j] == 5) else (1, 2)
            clauses.extend(encode_exact_k(avars, c_adj, guard=-eij))
            clauses.extend(encode_exact_k(avars, c_non, guard=eij))
    for i in range(1, k5 - 1):
        clauses.append([-e2v[(0, i + 1)], e2v[(0, i)]])
    for i in range(max(1, k5), 9):
        clauses.append([-e2v[(0, i + 1)], e2v[(0, i)]])
    return nvars, clauses

def write_dimacs(path, nvars, clauses):
    with open(path, "w", encoding="ascii") as f:
        f.write(f"p cnf {nvars} {len(clauses)}\n")
        for cl in clauses:
            f.write(" ".join(str(x) for x in cl) + " 0\n")

def verify_model_exact(A, edges, model, k, lam1, lam2):
    n = len(A)
    S = [[0] * n for _ in range(n)]
    for idx, (i, j) in enumerate(edges):
        val = -1 if model[idx + 1] else 1
        S[i][j] = S[j][i] = val
    S2 = matmul(S, S)
    diff = lam1 - lam2
    for i in range(n):
        for j in range(n):
            exp = k if i == j else diff * S[i][j]
            if S2[i][j] != exp:
                return False
    return True

def enumerate_all_sat(solver_bin, A, lam1, lam2, work_dir, tag):
    """All-solutions enumeration over edge variables (tree-fixed) via blocking clauses."""
    v, k, lam, mu = check_srg(A)
    nvars, base_clauses, edges = build_direct_srg_cnf(A, lam1, lam2, fix_tree=True)
    m = len(edges)
    clauses = list(base_clauses)
    sol_count = 0
    cnf_path = os.path.join(work_dir, f"{tag}_enum.cnf")
    t0 = time.perf_counter()
    while True:
        write_dimacs(cnf_path, nvars, clauses)
        proc = subprocess.run([solver_bin, "-q", cnf_path], capture_output=True, text=True)
        if proc.returncode == 20:
            break
        assert proc.returncode == 10, f"Unexpected solver exit {proc.returncode}"
        model = {}
        for line in proc.stdout.splitlines():
            if line.startswith("v "):
                for tok in line.split()[1:]:
                    lit = int(tok)
                    if lit == 0:
                        break
                    model[abs(lit)] = (lit > 0)
        assert verify_model_exact(A, edges, model, k, lam1, lam2), "SAT model failed exact integer check!"
        sol_count += 1
        # Block this assignment on the m edge variables
        block = [(-var if model[var] else var) for var in range(1, m + 1)]
        clauses.append(block)
    return sol_count, round(time.perf_counter() - t0, 4), nvars, len(base_clauses)

def solve_unsat_with_lrat(solver_bin, cnf_path, lrat_path):
    t0 = time.perf_counter()
    proc = subprocess.run(
        [solver_bin, "--lrat=true", "--no-binary", cnf_path, lrat_path],
        capture_output=True, text=True,
    )
    dt = round(time.perf_counter() - t0, 4)
    assert proc.returncode == 20, f"Expected UNSAT (20), got {proc.returncode}"
    return dt

def main():
    parser = argparse.ArgumentParser(description="Method B: Direct CNF encoding and SAT solving.")
    parser.add_argument("--work-dir", required=True, help="Directory for generated CNF/proof files")
    parser.add_argument("--solve", action="store_true", help="Invoke SAT solvers (requires cadical)")
    parser.add_argument("--cadical", default="cadical", help="Path to cadical binary")
    parser.add_argument("--kissat", default="kissat", help="Path to kissat binary (optional)")
    parser.add_argument("--out", default=None, help="Directory to write method_b_report.json")
    args = parser.parse_args()

    os.makedirs(args.work_dir, exist_ok=True)
    T8, _ = make_triangular(8)
    clebsch = make_clebsch()
    comp_rook4 = complement(make_rook(4))

    # Generate core CNFs
    specs = [
        ("t8_33_notree", T8, 3, 3, False),
        ("t8_33_tree", T8, 3, 3, True),
        ("t8_51_tree", T8, 5, 1, True),
        ("comp_rook4_22_tree", comp_rook4, 2, 2, True),
        ("clebsch_00_tree", clebsch, 0, 0, True),
    ]
    gen_info = {}
    for name, A, l1, l2, ft in specs:
        nv, cls, _ = build_direct_srg_cnf(A, l1, l2, fix_tree=ft)
        p = os.path.join(args.work_dir, f"{name}.cnf")
        write_dimacs(p, nv, cls)
        gen_info[name] = {"vars": nv, "clauses": len(cls)}
        print(f"[GEN] {name}.cnf: {nv} vars, {len(cls)} clauses")

    for k5 in [0, 2, 4, 6, 8, 10]:
        nv, cls = build_seidel11_cnf(k5)
        p = os.path.join(args.work_dir, f"seidel11_k5_{k5}.cnf")
        write_dimacs(p, nv, cls)
        gen_info[f"seidel11_k5_{k5}"] = {"vars": nv, "clauses": len(cls)}

    if not args.solve:
        return

    assert shutil.which(args.cadical), f"cadical binary not found: {args.cadical}"
    report = {"cnf_stats": gen_info}

    # 1. All-solutions enumeration on positive controls
    c_cnt, c_t, _, _ = enumerate_all_sat(args.cadical, clebsch, 0, 0, args.work_dir, "clebsch_00")
    assert c_cnt == 2
    print(f"[PASS] Method B enum Clebsch (0,0): {c_cnt} tree-normalized solutions ({c_t}s)")

    r_cnt, r_t, _, _ = enumerate_all_sat(args.cadical, comp_rook4, 2, 2, args.work_dir, "comp_rook4_22")
    assert r_cnt == 82
    print(f"[PASS] Method B enum Comp(Rook4) (2,2): {r_cnt} tree-normalized solutions ({r_t}s)")

    t51_cnt, t51_t, _, _ = enumerate_all_sat(args.cadical, T8, 5, 1, args.work_dir, "t8_51")
    assert t51_cnt == 1
    print(f"[PASS] Method B enum T(8) (5,1): {t51_cnt} tree-normalized solution ({t51_t}s)")

    report["positive_all_solutions"] = {
        "clebsch_00_tree": {"solutions": c_cnt, "elapsed_sec": c_t},
        "comp_rook4_22_tree": {"solutions": r_cnt, "elapsed_sec": r_t},
        "t8_51_tree": {"solutions": t51_cnt, "elapsed_sec": t51_t},
    }

    # 2. T(8) (3,3) UNSAT + LRAT proofs
    unsat_res = {}
    for name in ["t8_33_notree", "t8_33_tree"]:
        cnf_p = os.path.join(args.work_dir, f"{name}.cnf")
        lrat_p = os.path.join(args.work_dir, f"{name}.lrat")
        dt = solve_unsat_with_lrat(args.cadical, cnf_p, lrat_p)
        unsat_res[name] = {"cadical_unsat": True, "cadical_sec": dt}
        print(f"[PASS] Method B CaDiCaL {name}: UNSAT with LRAT ({dt}s)")
        if shutil.which(args.kissat):
            tk0 = time.perf_counter()
            pk = subprocess.run([args.kissat, "-q", cnf_p], capture_output=True, text=True)
            assert pk.returncode == 20
            kt = round(time.perf_counter() - tk0, 4)
            unsat_res[name]["kissat_unsat"] = True
            unsat_res[name]["kissat_sec"] = kt
            print(f"[PASS] Method B Kissat  {name}: UNSAT ({kt}s)")

    # 3. K_11 Seidel matrix UNSAT + LRAT proofs for T(12) stretch
    s11_res = {}
    for k5 in [0, 2, 4, 6, 8, 10]:
        name = f"seidel11_k5_{k5}"
        cnf_p = os.path.join(args.work_dir, f"{name}.cnf")
        lrat_p = os.path.join(args.work_dir, f"{name}.lrat")
        dt = solve_unsat_with_lrat(args.cadical, cnf_p, lrat_p)
        s11_res[name] = {"cadical_unsat": True, "cadical_sec": dt}
    print("[PASS] Method B CaDiCaL seidel11 (all k5 in {0,2,4,6,8,10}): UNSAT with LRAT proofs")

    report["t8_33_unsat"] = unsat_res
    report["seidel11_unsat"] = s11_res

    if args.out:
        os.makedirs(args.out, exist_ok=True)
        with open(os.path.join(args.out, "method_b_report.json"), "w") as f:
            json.dump(report, f, indent=2)

if __name__ == "__main__":
    main()
