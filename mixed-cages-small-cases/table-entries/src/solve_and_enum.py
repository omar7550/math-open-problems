#!/usr/bin/env python3
"""Solve or enumerate mixed (r, z, g)-graphs using Kissat/CaDiCaL, verifier, nauty, and drat-trim."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from canon import canonical_key
from encoder import MixedCageEncoder, parse_dimacs_solution
from verifier import verify_mixed_graph


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_solver(
    solver: str,
    cnf_path: Path,
    proof_path: Optional[Path] = None,
    timeout: Optional[int] = None,
) -> Tuple[str, str, float]:
    exe = shutil.which(solver)
    if exe is None:
        raise FileNotFoundError(f"Solver {solver} not found in PATH")
    cmd = [exe, str(cnf_path)]
    if proof_path is not None:
        if "cadical" in Path(exe).name:
            cmd = [exe, "--no-binary", str(cnf_path), str(proof_path)]
        else:
            # Kissat takes optional second positional argument as DRAT proof file.
            cmd = [exe, "--no-binary", str(cnf_path), str(proof_path)]
    t0 = time.monotonic()
    try:
        proc = subprocess.run(cmd, text=True, capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return "TIMEOUT", "", time.monotonic() - t0
    elapsed = time.monotonic() - t0
    out = proc.stdout + "\n" + proc.stderr
    if proc.returncode == 10:
        return "SAT", out, elapsed
    if proc.returncode == 20:
        return "UNSAT", out, elapsed
    return f"ERR({proc.returncode})", out, elapsed


def verify_drat(drat_trim_bin: str, cnf_path: Path, proof_path: Path) -> Tuple[bool, str, float]:
    t0 = time.monotonic()
    proc = subprocess.run(
        [drat_trim_bin, str(cnf_path), str(proof_path)],
        text=True,
        capture_output=True,
    )
    elapsed = time.monotonic() - t0
    out = proc.stdout + "\n" + proc.stderr
    ok = proc.returncode == 0 and "s VERIFIED" in out
    return ok, out, elapsed


def enumerate_all(
    enc: MixedCageEncoder,
    solver: str,
    work_dir: Path,
    exact_girth: bool = True,
    max_models: int = 100000,
    enum_bin: Optional[str] = None,
) -> Dict[str, object]:
    work_dir.mkdir(parents=True, exist_ok=True)
    cnf_path = work_dir / "enum.cnf"
    enc.cnf.write_dimacs(cnf_path)

    models_found = 0
    unique_graphs: Dict[str, Dict[str, object]] = {}
    t0 = time.monotonic()

    if enum_bin is not None:
        # Project onto primary E and A variables (contiguous range 1 .. max_ea).
        max_ea = max(max(enc.E.values()), max(enc.A.values()))
        proc = subprocess.run(
            [enum_bin, str(cnf_path), "1", str(max_ea), str(max_models)],
            text=True,
            capture_output=True,
            check=True,
        )
        exhausted = False
        for line in proc.stdout.splitlines():
            if line.startswith("M"):
                true_vars = {int(tok) for tok in line.split()[1:]}
                models_found += 1
                graph = enc.decode_model(true_vars)
                info = verify_mixed_graph(
                    graph["n"],
                    graph["edges"],
                    graph["arcs"],
                    r=enc.r,
                    z=enc.z,
                    g=enc.g,
                    exact_girth=exact_girth,
                )
                key = canonical_key(graph["n"], graph["edges"], graph["arcs"])
                if key not in unique_graphs:
                    graph["girth_verified"] = info["girth"]
                    graph["witness_cycle"] = info["witness_cycle"]
                    graph["canonical_d6"] = key
                    unique_graphs[key] = graph
            elif line.startswith("DONE "):
                exhausted = "exhausted=1" in line
        elapsed = time.monotonic() - t0
        return {
            "n": enc.n,
            "r": enc.r,
            "z": enc.z,
            "g": enc.g,
            "exhausted": exhausted,
            "labeled_models": models_found,
            "non_isomorphic_count": len(unique_graphs),
            "elapsed_sec": round(elapsed, 3),
            "graphs": list(unique_graphs.values()),
        }

    s_vars = sorted(enc.S.values())
    clauses = [list(cl) for cl in enc.cnf.clauses]
    num_vars = enc.cnf.num_vars

    while models_found < max_models:
        # Write CNF with accumulated blocking clauses.
        with cnf_path.open("w", encoding="utf-8") as f:
            f.write(f"p cnf {num_vars} {len(clauses)}\n")
            for cl in clauses:
                f.write(" ".join(str(x) for x in cl) + " 0\n")

        status, out, _ = run_solver(solver, cnf_path)
        if status == "UNSAT":
            break
        if status != "SAT":
            raise RuntimeError(f"Unexpected solver status {status}:\n{out}")

        true_vars = parse_dimacs_solution(out)
        assert true_vars is not None
        models_found += 1
        graph = enc.decode_model(true_vars)

        # Verify graph directly from definition.
        info = verify_mixed_graph(
            graph["n"],
            graph["edges"],
            graph["arcs"],
            r=enc.r,
            z=enc.z,
            g=enc.g,
            exact_girth=exact_girth,
        )
        key = canonical_key(graph["n"], graph["edges"], graph["arcs"])
        if key not in unique_graphs:
            graph["girth_verified"] = info["girth"]
            graph["witness_cycle"] = info["witness_cycle"]
            graph["canonical_d6"] = key
            unique_graphs[key] = graph

        # Add blocking clause forbidding this exact S-assignment.
        block = [(-v if v in true_vars else v) for v in s_vars]
        clauses.append(block)

    elapsed = time.monotonic() - t0
    return {
        "n": enc.n,
        "r": enc.r,
        "z": enc.z,
        "g": enc.g,
        "exhausted": models_found < max_models,
        "labeled_models": models_found,
        "non_isomorphic_count": len(unique_graphs),
        "elapsed_sec": round(elapsed, 3),
        "graphs": list(unique_graphs.values()),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Solve/enumerate mixed (r, z, g)-graphs.")
    parser.add_argument("--n", type=int, required=True)
    parser.add_argument("--r", type=int, required=True)
    parser.add_argument("--z", type=int, required=True)
    parser.add_argument("--g", type=int, default=5)
    parser.add_argument("--mode", choices=["decide", "enumerate"], default="decide")
    parser.add_argument("--solver", default="cadical")
    parser.add_argument("--root-mode", choices=["eb", "vertex_star", "none"], default="eb")
    parser.add_argument("--sym-break", choices=["lex_max", "lex_min", "none"], default="lex_max")
    parser.add_argument("--use-reversal", action="store_true")
    parser.add_argument("--card-method", choices=["seq", "tot"], default="seq")
    parser.add_argument("--lex-pair-order", choices=["row_major", "rev_row_major"], default="row_major")
    parser.add_argument("--work-dir", type=Path, required=True)
    parser.add_argument("--drat-trim", default=None, help="Path to drat-trim binary for UNSAT proofs")
    parser.add_argument("--keep-proof", action="store_true")
    parser.add_argument("--timeout", type=int, default=None)
    parser.add_argument("--out-json", type=Path, default=None)
    parser.add_argument("--min-girth-only", action="store_true")
    parser.add_argument("--enum-bin", default=None, help="Path to incremental enum_cadical binary")
    args = parser.parse_args()

    if args.mode == "enumerate" and args.use_reversal:
        raise ValueError("Do not use --use-reversal during isomorphism enumeration!")

    enc = MixedCageEncoder(
        n=args.n,
        r=args.r,
        z=args.z,
        g=args.g,
        root_mode=args.root_mode,
        sym_break=args.sym_break,
        use_reversal=args.use_reversal,
        card_method=args.card_method,
        lex_pair_order=args.lex_pair_order,
    )
    args.work_dir.mkdir(parents=True, exist_ok=True)

    if args.mode == "enumerate":
        res = enumerate_all(
            enc,
            solver=args.solver,
            work_dir=args.work_dir,
            exact_girth=not args.min_girth_only,
            enum_bin=args.enum_bin,
        )
        if args.out_json is not None:
            args.out_json.parent.mkdir(parents=True, exist_ok=True)
            args.out_json.write_text(json.dumps(res, indent=2), encoding="utf-8")
        print(
            f"ENUM ({args.r},{args.z},{args.g}) n={args.n}: "
            f"labeled={res['labeled_models']}, non_iso={res['non_isomorphic_count']}, "
            f"exhausted={res['exhausted']}, time={res['elapsed_sec']}s"
        )
        return 0

    cnf_path = args.work_dir / "instance.cnf"
    enc.cnf.write_dimacs(cnf_path)
    cnf_sha = sha256_file(cnf_path)
    proof_path = (args.work_dir / "proof.drat") if args.drat_trim else None

    status, out, elapsed = run_solver(
        args.solver, cnf_path, proof_path=proof_path, timeout=args.timeout
    )
    result: Dict[str, object] = {
        "n": args.n,
        "r": args.r,
        "z": args.z,
        "g": args.g,
        "solver": args.solver,
        "root_mode": args.root_mode,
        "sym_break": args.sym_break,
        "use_reversal": args.use_reversal,
        "card_method": args.card_method,
        "lex_pair_order": args.lex_pair_order,
        "num_vars": enc.cnf.num_vars,
        "num_clauses": len(enc.cnf.clauses),
        "cnf_sha256": cnf_sha,
        "status": status,
        "elapsed_sec": round(elapsed, 3),
    }

    if status == "SAT":
        true_vars = parse_dimacs_solution(out)
        assert true_vars is not None
        graph = enc.decode_model(true_vars)
        info = verify_mixed_graph(
            graph["n"],
            graph["edges"],
            graph["arcs"],
            r=args.r,
            z=args.z,
            g=args.g,
            exact_girth=not args.min_girth_only,
        )
        result["verified"] = True
        result["verification"] = info
        result["graph"] = graph
        if shutil.which("labelg"):
            result["canonical_d6"] = canonical_key(graph["n"], graph["edges"], graph["arcs"])
    elif status == "UNSAT" and proof_path is not None:
        proof_sha = sha256_file(proof_path)
        proof_bytes = proof_path.stat().st_size
        ok, trim_out, trim_elapsed = verify_drat(args.drat_trim, cnf_path, proof_path)
        result["proof_sha256"] = proof_sha
        result["proof_bytes"] = proof_bytes
        result["drat_verified"] = ok
        result["drat_elapsed_sec"] = round(trim_elapsed, 3)
        result["drat_tail"] = "\n".join(trim_out.strip().splitlines()[-5:])
        if not args.keep_proof:
            proof_path.unlink(missing_ok=True)
        if not ok:
            print(f"DRAT VERIFICATION FAILED:\n{trim_out}", file=sys.stderr)
            return 2

    if args.out_json is not None:
        args.out_json.parent.mkdir(parents=True, exist_ok=True)
        args.out_json.write_text(json.dumps(result, indent=2), encoding="utf-8")

    summary = {k: v for k, v in result.items() if k != "graph"}
    print(json.dumps(summary, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
