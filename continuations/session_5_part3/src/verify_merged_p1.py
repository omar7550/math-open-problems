#!/usr/bin/env python3
"""Verify the complete merged Boolean partition tautology and 100% DRAT coverage
for (4,6,4) n=31 primary (encoder.py Option A) across Part 2 (session_5_part2)
and Part 3 (session_5_part3).

Fails closed (non-zero exit) unless:
  - Every cube in the final refined partition is matched by a VERIFIED UNSAT record
    (drat_verified=True, drat_rc=0, drat_verdict="VERIFIED", drat_formula_matches=True,
    drat_proof_bytes_match=True) in Part 2 or Part 3.
  - Every matched record shares the identical base_cnf_sha256 and unchanged encoder.py SHA-256.
  - Every matched record's on-disk drat.log contains 's VERIFIED'.
  - All cubes in the final partition are pairwise disjoint AND their disjunction is a
    tautology (every assignment to all split variables hits EXACTLY 1 cube).
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

EXPECTED_BASE_SHA = "b4de4f704211185ae2e69cb645a289b35f57717c954d55204a717a41bd8bfdaa"
EXPECTED_ENCODER_SHA = "5e9aa3a01de7bf89c1870f569f4e90ff59c6858eb8599adaccc34a3f46613396"
EXPECTED_INSTANCE = {"r": 4, "z": 6, "g": 4, "n": 31}


def verify_exact_disjoint_tautology(cubes: List[List[int]]) -> Tuple[bool, int, int]:
    vars_set = sorted({abs(lit) for c in cubes for lit in c})
    if len(vars_set) > 20:
        raise ValueError(f"Too many split variables ({len(vars_set)}) for exact truth table")
    cube_sets = [set(c) for c in cubes]
    rows = 1 << len(vars_set)
    for bits in itertools.product((False, True), repeat=len(vars_set)):
        asgn = {v if b else -v for v, b in zip(vars_set, bits)}
        hits = sum(1 for c in cube_sets if c.issubset(asgn))
        if hits != 1:
            return False, len(vars_set), rows
    return True, len(vars_set), rows


def load_verified_map(tranche_dir: Path, tranche_name: str) -> Dict[Tuple[int, ...], Dict[str, Any]]:
    res_path = tranche_dir / "out/results.jsonl"
    if not res_path.exists():
        return {}
    out: Dict[Tuple[int, ...], Dict[str, Any]] = {}
    for line in res_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r.get("instance") != EXPECTED_INSTANCE:
            continue
        if r.get("encoder_file") != "encoder.py" or r.get("encoder_family") != "primary":
            continue
        if r.get("result") != "UNSAT":
            continue
        if not (
            r.get("drat_verified") is True
            and r.get("drat_rc") == 0
            and r.get("drat_verdict") == "VERIFIED"
            and r.get("drat_formula_matches") is True
            and r.get("drat_proof_bytes_match") is True
        ):
            continue
        if r.get("base_cnf_sha256") != EXPECTED_BASE_SHA:
            continue
        if r.get("encoder_sha256") != EXPECTED_ENCODER_SHA:
            continue
        cube = r.get("cube")
        if not cube:
            continue
        drat_log = tranche_dir / "out/jobs" / r["tag"] / "drat.log"
        if not drat_log.exists() or "s VERIFIED" not in drat_log.read_text(encoding="utf-8", errors="replace"):
            raise RuntimeError(f"Missing or unverified drat.log for {tranche_name}/{r['tag']}")
        key = tuple(int(x) for x in cube)
        if key not in out:
            out[key] = {"tranche": tranche_name, "record": r}
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--part2", type=Path, required=True)
    ap.add_argument("--part3", type=Path, required=True)
    ap.add_argument("--partition", type=Path, required=True)
    ap.add_argument("--out-json", type=Path, default=None)
    args = ap.parse_args()

    meta = json.loads(args.partition.read_text(encoding="utf-8"))
    assert meta["instance"] == EXPECTED_INSTANCE, f"Unexpected instance: {meta['instance']}"
    assert meta["base_cnf_sha256"] == EXPECTED_BASE_SHA, f"Base SHA mismatch: {meta['base_cnf_sha256']}"
    assert meta["encoder_sha256"] == EXPECTED_ENCODER_SHA, f"Encoder SHA mismatch: {meta['encoder_sha256']}"

    cubes: List[List[int]] = [[int(x) for x in c] for c in meta["cubes"]]
    ok_part, nvars_split, rows = verify_exact_disjoint_tautology(cubes)
    assert ok_part, "Partition failed exact disjoint tautology check!"

    p2_map = load_verified_map(args.part2, args.part2.name)
    p3_map = load_verified_map(args.part3, args.part3.name)
    merged = dict(p2_map)
    merged.update(p3_map)

    matched = []
    missing = []
    for idx, c in enumerate(cubes):
        key = tuple(c)
        if key in merged:
            entry = merged[key]
            rec = entry["record"]
            matched.append({
                "cube_index": idx,
                "cube": c,
                "tranche": entry["tranche"],
                "tag": rec["tag"],
                "cnf_sha256": rec["cnf_sha256"],
                "proof_bytes": rec["proof_bytes"],
                "proof_sha256": rec["proof_sha256"],
                "solve_sec": rec["solve_sec"],
                "solver_cpu_sec": rec["solver_cpu_sec"],
                "drat_sec": rec["drat_sec"],
                "drat_rc": rec["drat_rc"],
            })
        else:
            missing.append({"cube_index": idx, "cube": c})

    summary = {
        "instance": EXPECTED_INSTANCE,
        "encoder_file": "encoder.py",
        "encoder_sha256": EXPECTED_ENCODER_SHA,
        "base_cnf_sha256": EXPECTED_BASE_SHA,
        "partition_file": args.partition.name,
        "num_cubes": len(cubes),
        "split_variables": nvars_split,
        "truth_table_rows": rows,
        "exact_disjoint_tautology_verified": ok_part,
        "verified_cubes": len(matched),
        "missing_cubes": len(missing),
        "complete": (len(missing) == 0 and ok_part),
        "from_part2": sum(1 for m in matched if m["tranche"] == args.part2.name),
        "from_part3": sum(1 for m in matched if m["tranche"] == args.part3.name),
        "total_proof_bytes": sum(m["proof_bytes"] for m in matched),
        "total_solve_sec": round(sum(m["solve_sec"] for m in matched), 2),
        "total_solver_cpu_sec": round(sum(m["solver_cpu_sec"] for m in matched), 2),
        "total_drat_sec": round(sum(m["drat_sec"] for m in matched), 2),
        "matched_cubes": matched,
        "missing": missing,
    }
    if args.out_json:
        args.out_json.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    print(
        f"Merged (4,6,4) n=31 cover ({args.partition.name}): "
        f"{len(matched)}/{len(cubes)} VERIFIED "
        f"(Part2={summary['from_part2']}, Part3={summary['from_part3']}), "
        f"exact_disjoint_tautology={ok_part} ({nvars_split} vars, {rows} rows), "
        f"proof_bytes={summary['total_proof_bytes']:,}, complete={summary['complete']}"
    )
    return 0 if summary["complete"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
