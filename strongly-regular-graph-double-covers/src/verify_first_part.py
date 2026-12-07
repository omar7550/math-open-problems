#!/usr/bin/env python3
"""Master end-to-end exact verification script. Writes only to a temporary directory."""
import argparse
import filecmp
import json
import os
import subprocess
import sys
import tempfile

def run_step(cmd, label):
    print(f"=== {label} ===")
    proc = subprocess.run(cmd, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"Step failed ({label}) with exit code {proc.returncode}")

def main():
    parser = argparse.ArgumentParser(description="Verify all controls, Method A, LRAT proofs, K_7 obstruction, and stretch results.")
    parser.add_argument("--out-log", default=None, help="Optional file to save LRAT verification summary")
    args = parser.parse_args()

    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    src_dir = os.path.join(base, "src")
    certs_dir = os.path.join(base, "certs")
    py = sys.executable

    with tempfile.TemporaryDirectory(prefix="srg28_verify_") as tmp:
        # 1. Method A on all controls + T(8) (3,3) and (5,1)
        run_step([py, os.path.join(src_dir, "method_a_gf2_search.py"), "--out", tmp],
                 "Method A: GF(2) parity space + exact search")

        # 2. Controls (a)-(d)
        run_step([py, os.path.join(src_dir, "verify_controls.py"), "--out", tmp],
                 "Controls (a)-(d): SRG(16,9,4,6), Table 1 solved rows, T(8) (5,1), KPS Fig 5")

        # 3. K_7 and K_11 clique Seidel-matrix obstructions
        run_step([py, os.path.join(src_dir, "verify_k7_obstruction.py"), "--out", tmp],
                 "Elementary K_7 and K_11 clique obstructions")

        # 4. Regenerate Method B CNFs and verify byte-for-byte match against certs/*.cnf
        cnf_tmp = os.path.join(tmp, "cnf")
        run_step([py, os.path.join(src_dir, "method_b_sat_cnf.py"), "--work-dir", cnf_tmp],
                 "Method B: Regenerate DIMACS CNFs")
        cnf_names = [
            "t8_33_notree.cnf", "t8_33_tree.cnf",
            "seidel11_k5_0.cnf", "seidel11_k5_2.cnf", "seidel11_k5_4.cnf",
            "seidel11_k5_6.cnf", "seidel11_k5_8.cnf", "seidel11_k5_10.cnf",
        ]
        for cname in cnf_names:
            p_gen = os.path.join(cnf_tmp, cname)
            p_cert = os.path.join(certs_dir, cname)
            assert filecmp.cmp(p_gen, p_cert, shallow=False), f"CNF mismatch: {cname}"
        print(f"[PASS] All {len(cnf_names)} regenerated CNFs match certs/*.cnf byte-for-byte.")

        # 5. Verify all 8 LRAT UNSAT proofs
        print("=== Method B: Standalone LRAT UNSAT Proof Verification ===")
        lrat_pairs = [
            ("t8_33_notree.cnf", "t8_33_notree.lrat.gz"),
            ("t8_33_tree.cnf", "t8_33_tree.lrat"),
            ("seidel11_k5_0.cnf", "seidel11_k5_0.lrat.gz"),
            ("seidel11_k5_2.cnf", "seidel11_k5_2.lrat.gz"),
            ("seidel11_k5_4.cnf", "seidel11_k5_4.lrat.gz"),
            ("seidel11_k5_6.cnf", "seidel11_k5_6.lrat.gz"),
            ("seidel11_k5_8.cnf", "seidel11_k5_8.lrat.gz"),
            ("seidel11_k5_10.cnf", "seidel11_k5_10.lrat.gz"),
        ]
        log_lines = []
        for cnf_name, lrat_name in lrat_pairs:
            proc = subprocess.run(
                [py, os.path.join(src_dir, "verify_lrat.py"),
                 os.path.join(certs_dir, cnf_name),
                 os.path.join(certs_dir, lrat_name)],
                capture_output=True, text=True, check=True,
            )
            # Strip absolute paths from log lines for portability
            for line in proc.stdout.splitlines():
                clean_line = line.replace(certs_dir + os.sep, "certs/")
                print(clean_line)
                log_lines.append(clean_line)
        if args.out_log:
            with open(args.out_log, "w", encoding="ascii") as f:
                f.write("\n".join(log_lines) + "\n")

        # 6. Stretch Table 1 verifications + direct check of stored Kronecker certs
        run_step([py, os.path.join(src_dir, "verify_stretch_table1.py"), "--out", tmp],
                 "Stretch: Table 1 unique open rows & C_n (x) C_n covers")

        # Cross-check stored JSON certificates directly
        sys.path.insert(0, src_dir)
        from srg_library import check_srg, matmul
        for n in [6, 8, 10]:
            with open(os.path.join(certs_dir, f"Comp_L2_{n}_kron_signing.json")) as f:
                data = json.load(f)
            S = data["S"]
            v = n * n
            k = (n - 1) ** 2
            assert len(S) == v
            assert all(S[i][j] == S[j][i] for i in range(v) for j in range(v))
            S2 = matmul(S, S)
            assert all(S2[i][j] == (k if i == j else 0) for i in range(v) for j in range(v))
            absS = [[abs(S[i][j]) for j in range(v)] for i in range(v)]
            assert check_srg(absS) == (v, k, (n - 2) ** 2, (n - 1) * (n - 2))
        print("[PASS] Stored Kronecker signing certificates verified in exact integers.")

    print("\nALL VERIFICATIONS PASSED (EXIT 0).")

if __name__ == "__main__":
    main()
