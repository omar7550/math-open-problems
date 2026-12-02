#!/usr/bin/env python3
"""Inductively verify the complete Boolean partition chain for (4,6,4) n=31 primary
(encoder.py Option A, verbatim base_cnf_sha256 = b4de4f704211...) across
session_5_part2 (Part 2) and session_5_part3 (Part 3).

Checks:
  1. Base partition k0to5 (61 cubes over 16 variables): exhaustive exact disjoint tautology
     over all 2^16 = 65,536 truth assignments (hits == 1 for every assignment).
  2. Each refinement step (k0to5 -> k0to5_m -> k0to5_ml -> k0to5_ml2 -> k0to5_ml3):
     every split parent cube is replaced by an exact disjoint sub-partition verified by
     truth table (hits == 1 on every assignment of its extra split variables), while all
     unsplit cubes remain byte-for-byte identical.
  3. Every matched verified cube across Part 2 + Part 3 has drat_verified=True, drat_rc=0,
     drat_verdict="VERIFIED", drat_formula_matches=True, drat_proof_bytes_match=True,
     identical base_cnf_sha256, identical unchanged encoder.py SHA-256, and on-disk
     drat.log containing 's VERIFIED'.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

SRC_DIR = Path(__file__).resolve().parent
P3 = SRC_DIR.parent
P2 = P3.parent / "session_5_part2"

EXPECTED_BASE_SHA = "b4de4f704211185ae2e69cb645a289b35f57717c954d55204a717a41bd8bfdaa"
EXPECTED_ENCODER_SHA = "5e9aa3a01de7bf89c1870f569f4e90ff59c6858eb8599adaccc34a3f46613396"
EXPECTED_INSTANCE = {"r": 4, "z": 6, "g": 4, "n": 31}


def verify_exact_disjoint_tautology_bitmask(cubes: Sequence[Sequence[int]]) -> Tuple[int, int]:
    vars_set = sorted({abs(l) for c in cubes for l in c})
    assert len(vars_set) <= 20, f"Too many vars ({len(vars_set)}) for direct bitmask check"
    var_pos = {v: i for i, v in enumerate(vars_set)}
    masks = []
    for c in cubes:
        rm = rv = 0
        for lit in c:
            bit = 1 << var_pos[abs(lit)]
            rm |= bit
            if lit > 0:
                rv |= bit
        masks.append((rm, rv))
    total = 1 << len(vars_set)
    for a in range(total):
        hits = 0
        for rm, rv in masks:
            if (a & rm) == rv:
                hits += 1
                if hits > 1:
                    raise AssertionError(f"Overlap at assignment {a}")
        if hits != 1:
            raise AssertionError(f"Uncovered assignment {a}")
    return len(vars_set), total


def verify_subsplit(parent: Sequence[int], children: Sequence[Sequence[int]]) -> Tuple[int, int]:
    pset = set(parent)
    pvars = {abs(x) for x in pset}
    for ch in children:
        assert pset.issubset(set(ch)), "Child cube does not extend parent cube"
    extra_vars = sorted({abs(l) for ch in children for l in ch if abs(l) not in pvars})
    assert len(extra_vars) <= 16
    eparts = [set(ch) - pset for ch in children]
    rows = 1 << len(extra_vars)
    for bits in itertools.product((False, True), repeat=len(extra_vars)):
        asgn = {v if b else -v for v, b in zip(extra_vars, bits)}
        hits = sum(1 for ep in eparts if ep.issubset(asgn))
        assert hits == 1, f"Subsplit exact partition failed: hits={hits}"
    return len(extra_vars), rows


def verify_refinement_step(parent_cubes: List[List[int]], child_cubes: List[List[int]], split_indices: List[int]) -> Dict[str, Any]:
    split_set = set(split_indices)
    ci = 0
    step_checks = []
    for pi, pc in enumerate(parent_cubes):
        if pi not in split_set:
            assert child_cubes[ci] == pc, f"Unsplit cube mismatch at parent idx {pi}"
            ci += 1
        else:
            pset = set(pc)
            group = []
            while ci < len(child_cubes) and pset.issubset(set(child_cubes[ci])):
                group.append(child_cubes[ci])
                ci += 1
            assert len(group) >= 2, f"Expected >=2 children for split parent idx {pi}, got {len(group)}"
            n_ex, rows = verify_subsplit(pc, group)
            step_checks.append({"parent_idx": pi, "num_children": len(group), "extra_vars": n_ex, "truth_rows": rows})
    assert ci == len(child_cubes), f"Unconsumed child cubes: {ci} != {len(child_cubes)}"
    return {"parent_cubes": len(parent_cubes), "child_cubes": len(child_cubes), "splits": step_checks}


def load_verified(tranche_dir: Path, name: str) -> Dict[Tuple[int, ...], Dict[str, Any]]:
    out: Dict[Tuple[int, ...], Dict[str, Any]] = {}
    for line in (tranche_dir / "out/results.jsonl").read_text(encoding="utf-8").splitlines():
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
        assert r.get("base_cnf_sha256") == EXPECTED_BASE_SHA
        assert r.get("encoder_sha256") == EXPECTED_ENCODER_SHA
        dl = tranche_dir / "out/jobs" / r["tag"] / "drat.log"
        assert dl.exists() and "s VERIFIED" in dl.read_text(encoding="utf-8", errors="replace")
        key = tuple(int(x) for x in r["cube"])
        if key not in out:
            out[key] = {"tranche": name, "record": r}
    return out


def main() -> int:
    chain_files = [
        "p1_4_6_4_n31_primary_cnc_k0to5_meta.json",
        "p1_4_6_4_n31_primary_cnc_k0to5_m_meta.json",
        "p1_4_6_4_n31_primary_cnc_k0to5_ml_meta.json",
        "p1_4_6_4_n31_primary_cnc_k0to5_ml2_meta.json",
        "p1_4_6_4_n31_primary_cnc_k0to5_ml3_meta.json",
    ]
    metas = [json.loads((P3 / "out" / f).read_text(encoding="utf-8")) for f in chain_files]
    for m, f in zip(metas, chain_files):
        assert m["base_cnf_sha256"] == EXPECTED_BASE_SHA, f"base_cnf_sha256 mismatch in {f}"
        assert m["encoder_sha256"] == EXPECTED_ENCODER_SHA, f"encoder_sha256 mismatch in {f}"

    base_vars, base_rows = verify_exact_disjoint_tautology_bitmask(metas[0]["cubes"])
    steps = []
    for i in range(len(metas) - 1):
        info = verify_refinement_step(metas[i]["cubes"], metas[i + 1]["cubes"], metas[i + 1]["split_indices"])
        info["from"] = chain_files[i]
        info["to"] = chain_files[i + 1]
        steps.append(info)

    p2_map = load_verified(P2, P2.name)
    p3_map = load_verified(P3, P3.name)
    merged = dict(p2_map)
    merged.update(p3_map)

    # Report coverage on both k0to5_ml2 (90 cubes: only cubes actually attempted/split cleanly)
    # and k0to5_ml3 (98 cubes: includes pre-split k1_m3 and k4_m1 ready for Part 4).
    summaries = {}
    for fname, m in zip(chain_files[-2:], metas[-2:]):
        matched, missing = [], []
        for idx, c in enumerate(m["cubes"]):
            k = tuple(c)
            if k in merged:
                e = merged[k]
                rec = e["record"]
                matched.append({
                    "cube_index": idx,
                    "tranche": e["tranche"],
                    "tag": rec["tag"],
                    "proof_bytes": rec["proof_bytes"],
                    "solve_sec": rec["solve_sec"],
                    "solver_cpu_sec": rec["solver_cpu_sec"],
                    "drat_sec": rec["drat_sec"],
                    "cnf_sha256": rec["cnf_sha256"],
                    "proof_sha256": rec["proof_sha256"],
                })
            else:
                missing.append({"cube_index": idx, "cube": c})
        summaries[fname] = {
            "num_cubes": len(m["cubes"]),
            "verified_cubes": len(matched),
            "open_cubes": len(missing),
            "from_part2": sum(1 for x in matched if x["tranche"] == P2.name),
            "from_part3": sum(1 for x in matched if x["tranche"] == P3.name),
            "total_proof_bytes": sum(x["proof_bytes"] for x in matched),
            "total_solver_cpu_sec": round(sum(x["solver_cpu_sec"] for x in matched), 2),
            "total_drat_sec": round(sum(x["drat_sec"] for x in matched), 2),
            "complete": (len(missing) == 0),
            "open_list": missing,
        }

    out = {
        "instance": EXPECTED_INSTANCE,
        "encoder_file": "encoder.py",
        "encoder_sha256": EXPECTED_ENCODER_SHA,
        "base_cnf_sha256": EXPECTED_BASE_SHA,
        "inductive_exact_disjoint_tautology_verified": True,
        "base_exhaustive_check": {
            "file": chain_files[0],
            "num_cubes": len(metas[0]["cubes"]),
            "split_variables": base_vars,
            "truth_table_rows": base_rows,
            "all_rows_hits_eq_1": True,
        },
        "refinement_steps": steps,
        "coverage": summaries,
    }
    out_path = P3 / "out/p1_4_6_4_n31_merged_cover_status.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    for fn, s in summaries.items():
        print(
            f"{fn}: {s['verified_cubes']}/{s['num_cubes']} VERIFIED "
            f"(Part2={s['from_part2']}, Part3={s['from_part3']}), OPEN={s['open_cubes']}, "
            f"proof_bytes={s['total_proof_bytes']:,}, complete={s['complete']}"
        )
    print(f"Inductive exact disjoint tautology verified ({base_rows:,} base rows + {len(steps)} refinement steps); wrote {out_path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
