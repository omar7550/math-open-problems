#!/usr/bin/env python3
"""Cube-and-conquer runner with tautological binary-tree cube partitioning and
per-cube DRAT proof checking via drat-trim.

Given a base CNF and a list of splitting literals/variables v_1, ..., v_d, builds
all 2^d cubes (or an explicit complete binary split tree whose leaves cover True
tautologically), runs Kissat/CaDiCaL in parallel (up to --workers cores), and
verifies every UNSAT cube's DRAT proof with drat-trim.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import itertools
import json
import subprocess
import time
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_tautology(cubes: Sequence[Sequence[int]]) -> bool:
    """Verify that the disjunction of cubes is a tautology (exact cover of 2^V)."""
    # Collect all variables appearing in cubes.
    vars_set = sorted({abs(lit) for c in cubes for lit in c})
    if len(vars_set) > 20:
        raise ValueError(f"Too many split variables ({len(vars_set)}) for direct cover check")
    # Every assignment to vars_set must satisfy at least one cube.
    cube_sets = [set(c) for c in cubes]
    for bits in itertools.product((False, True), repeat=len(vars_set)):
        asgn = {v if b else -v for v, b in zip(vars_set, bits)}
        if not any(c.issubset(asgn) for c in cube_sets):
            return False
    return True


def solve_one_cube(
    cube_id: int,
    cube: Sequence[int],
    base_header_vars: int,
    base_header_clauses: int,
    base_body: str,
    solver: str,
    drat_trim: Optional[str],
    work_dir: Path,
    keep_proofs: bool,
    timeout: Optional[int],
) -> Dict[str, object]:
    cdir = work_dir / f"cube_{cube_id:04d}"
    cdir.mkdir(parents=True, exist_ok=True)
    cnf_path = cdir / "cube.cnf"
    with cnf_path.open("w", encoding="utf-8") as f:
        f.write(f"p cnf {base_header_vars} {base_header_clauses + len(cube)}\n")
        f.write(base_body)
        for lit in cube:
            f.write(f"{lit} 0\n")

    proof_path = (cdir / "proof.drat") if drat_trim else None
    cmd = [solver, str(cnf_path)]
    if proof_path is not None:
        cmd = [solver, "--no-binary", str(cnf_path), str(proof_path)]

    t0 = time.monotonic()
    try:
        proc = subprocess.run(cmd, text=True, capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return {
            "cube_id": cube_id,
            "cube": list(cube),
            "status": "TIMEOUT",
            "elapsed_sec": round(time.monotonic() - t0, 3),
        }
    elapsed = time.monotonic() - t0
    rec: Dict[str, object] = {
        "cube_id": cube_id,
        "cube": list(cube),
        "cnf_sha256": sha256_file(cnf_path),
        "elapsed_sec": round(elapsed, 3),
    }
    if proc.returncode == 10:
        rec["status"] = "SAT"
        (cdir / "solver.out").write_text(proc.stdout + "\n" + proc.stderr, encoding="utf-8")
    elif proc.returncode == 20:
        rec["status"] = "UNSAT"
        if proof_path is not None:
            rec["proof_sha256"] = sha256_file(proof_path)
            rec["proof_bytes"] = proof_path.stat().st_size
            t1 = time.monotonic()
            tp = subprocess.run([drat_trim, str(cnf_path), str(proof_path)], text=True, capture_output=True)
            rec["drat_elapsed_sec"] = round(time.monotonic() - t1, 3)
            rec["drat_verified"] = (tp.returncode == 0) and ("s VERIFIED" in (tp.stdout + tp.stderr))
            if not keep_proofs:
                proof_path.unlink(missing_ok=True)
    else:
        rec["status"] = f"ERR({proc.returncode})"
    if rec.get("status") == "UNSAT" and not keep_proofs:
        cnf_path.unlink(missing_ok=True)
    return rec


def main() -> int:
    parser = argparse.ArgumentParser(description="Run cube-and-conquer with DRAT verification.")
    parser.add_argument("--cnf", type=Path, required=True)
    parser.add_argument("--split-vars", type=str, required=True, help="Comma-separated DIMACS var IDs")
    parser.add_argument("--solver", default="kissat")
    parser.add_argument("--drat-trim", default=None)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--timeout-per-cube", type=int, default=600)
    parser.add_argument("--work-dir", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, required=True)
    parser.add_argument("--keep-proofs", action="store_true")
    args = parser.parse_args()

    split_vars = [int(x.strip()) for x in args.split_vars.split(",") if x.strip()]
    cubes = [
        [v if b else -v for v, b in zip(split_vars, bits)]
        for bits in itertools.product((False, True), repeat=len(split_vars))
    ]
    assert verify_tautology(cubes), "Cube partition is not tautological!"

    lines = args.cnf.read_text(encoding="utf-8").splitlines(keepends=True)
    header_idx = next(i for i, ln in enumerate(lines) if ln.startswith("p cnf "))
    parts = lines[header_idx].split()
    base_vars = int(parts[2])
    base_clauses = int(parts[3])
    base_body = "".join(lines[header_idx + 1 :])
    base_sha = sha256_file(args.cnf)

    args.work_dir.mkdir(parents=True, exist_ok=True)
    t0 = time.monotonic()
    results: List[Dict[str, object]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = [
            pool.submit(
                solve_one_cube,
                idx,
                cube,
                base_vars,
                base_clauses,
                base_body,
                args.solver,
                args.drat_trim,
                args.work_dir,
                args.keep_proofs,
                args.timeout_per_cube,
            )
            for idx, cube in enumerate(cubes)
        ]
        for fut in concurrent.futures.as_completed(futs):
            rec = fut.result()
            results.append(rec)
            print(
                f"cube {rec['cube_id']:04d}/{len(cubes)}: status={rec['status']} "
                f"time={rec['elapsed_sec']}s drat={rec.get('drat_verified')}",
                flush=True,
            )

    results.sort(key=lambda r: int(r["cube_id"]))
    summary = {
        "base_cnf_sha256": base_sha,
        "base_vars": base_vars,
        "base_clauses": base_clauses,
        "split_vars": split_vars,
        "num_cubes": len(cubes),
        "tautological_cover_verified": True,
        "solver": args.solver,
        "workers": args.workers,
        "wall_sec": round(time.monotonic() - t0, 3),
        "num_sat": sum(1 for r in results if r["status"] == "SAT"),
        "num_unsat": sum(1 for r in results if r["status"] == "UNSAT"),
        "num_timeout": sum(1 for r in results if r["status"] == "TIMEOUT"),
        "all_unsat_drat_verified": all(
            r.get("drat_verified") is True for r in results if r["status"] == "UNSAT"
        ),
        "cubes": results,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(
        f"DONE CnC: cubes={len(cubes)}, sat={summary['num_sat']}, "
        f"unsat={summary['num_unsat']}, timeout={summary['num_timeout']}, "
        f"all_drat={summary['all_unsat_drat_verified']}, wall={summary['wall_sec']}s"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
