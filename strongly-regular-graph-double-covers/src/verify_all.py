#!/usr/bin/env python3
"""Master verification entry point for the second part.

Runs all exact-arithmetic verifiers without modifying any file in the bundle
(temporary outputs are written exclusively to a fresh temporary directory).
Pass --drat-trim /path/to/drat-trim to additionally re-verify all 7 DRAT proofs
using an external drat-trim binary.
"""
import argparse
import gzip
import os
import shutil
import subprocess
import sys
import tempfile

SAT_BASES = [
    "t8_33_notree",
    "seidel11_k5_0",
    "seidel11_k5_2",
    "seidel11_k5_4",
    "seidel11_k5_6",
    "seidel11_k5_8",
    "seidel11_k5_10",
]


def run_step(cmd, cwd, label):
    print(f"\n=== {label} ===", flush=True)
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    res = subprocess.run(cmd, cwd=cwd, env=env)
    if res.returncode != 0:
        raise SystemExit(f"FAILED: {label} (exit {res.returncode})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--drat-trim",
        default=None,
        help="Optional path to external drat-trim binary to re-check all 7 .drat.gz proofs.",
    )
    args = ap.parse_args()

    bundle_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    certs_dir = os.path.join(bundle_dir, "certs")
    src_dir = os.path.join(bundle_dir, "src")

    with tempfile.TemporaryDirectory(prefix="srgcovers_verify_") as tmp:
        tmp_out = os.path.join(tmp, "out")
        tmp_certs = os.path.join(tmp, "certs")
        os.makedirs(tmp_out, exist_ok=True)
        os.makedirs(tmp_certs, exist_ok=True)

        run_step(
            [sys.executable, os.path.join(src_dir, "verify_part_a.py"),
             "--out", tmp_out, "--certs", tmp_certs],
            cwd=bundle_dir,
            label="Part A exact verification (T(n), L2(n), Comp(L2(n)), Comp(T(n)))",
        )

        run_step(
            [sys.executable, os.path.join(src_dir, "verify_positive_covers.py"),
             "--certs", certs_dir, "--out", tmp_out],
            cwd=bundle_dir,
            label="Part B exact verification (all 6 positive covers + 10 Comp(L2(6)) covers)",
        )

        print("\n=== LRAT verification (7 UNSAT certificates) ===", flush=True)
        for base in SAT_BASES:
            cnf = os.path.join(certs_dir, f"{base}.cnf")
            lrat = os.path.join(certs_dir, f"{base}.lrat.gz")
            res = subprocess.run(
                [sys.executable, os.path.join(src_dir, "verify_lrat.py"), cnf, lrat],
                cwd=bundle_dir,
                env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
            )
            if res.returncode != 0:
                raise SystemExit(f"FAILED LRAT verification: {base}")

        if args.drat_trim:
            print(f"\n=== External drat-trim verification ({args.drat_trim}) ===", flush=True)
            for base in SAT_BASES:
                cnf = os.path.join(certs_dir, f"{base}.cnf")
                drat_gz = os.path.join(certs_dir, f"{base}.drat.gz")
                drat_plain = os.path.join(tmp, f"{base}.drat")
                with gzip.open(drat_gz, "rb") as fin, open(drat_plain, "wb") as fout:
                    shutil.copyfileobj(fin, fout)
                res = subprocess.run(
                    [args.drat_trim, cnf, drat_plain],
                    capture_output=True,
                    text=True,
                )
                out_clean = res.stdout.replace("\r", "\n")
                if res.returncode != 0 or "\ns VERIFIED\n" not in ("\n" + out_clean + "\n"):
                    print(out_clean)
                    print(res.stderr)
                    raise SystemExit(f"FAILED drat-trim verification: {base}")
                print(f"[PASS] drat-trim s VERIFIED: {base}", flush=True)

    print("\nALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
