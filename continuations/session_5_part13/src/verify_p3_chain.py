#!/usr/bin/env python3
"""Inductively verify the complete Boolean partition chain for P3 (J3):
(1,3,8) n=26 Second Independent Encoder (mc_encoder_walk.py T3,
base_cnf_sha256 = 92c007febc138762a7eff8b7f8263c63e41cccfc35a309ba1c89bc0a8e112111)
across session_3, session_4, session_5_part2, and session_5_part7, and session_5_part8.
"""

from __future__ import annotations

import argparse
import itertools
import json
import re
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

EXPECTED_BASE_SHA = "92c007febc138762a7eff8b7f8263c63e41cccfc35a309ba1c89bc0a8e112111"
EXPECTED_ENCODER_SHA = "d7d463fd6fea1cab1b40ff91c166535ba7ddf927cda35014c3de5b215978dfb1"
EXPECTED_INSTANCE = {"r": 1, "z": 3, "g": 8, "n": 26}


def verify_exact_disjoint_tautology_bitmask(cubes: Sequence[Sequence[int]]) -> Tuple[int, int]:
    vars_set = sorted({abs(l) for c in cubes for l in c})
    assert len(vars_set) <= 20, f"Too many vars ({len(vars_set)})"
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
    assert len(extra_vars) <= 16, f"Too many extra vars ({len(extra_vars)})"
    eparts = [set(ch) - pset for ch in children]
    rows = 1 << len(extra_vars)
    for bits in itertools.product((False, True), repeat=len(extra_vars)):
        asgn = {v if b else -v for v, b in zip(extra_vars, bits)}
        hits = sum(1 for ep in eparts if ep.issubset(asgn))
        assert hits == 1, f"Subsplit exact partition failed: hits={hits}"
    return len(extra_vars), rows


def verify_refinement_step(
    parent_cubes: List[List[int]],
    child_cubes: List[List[int]],
    split_indices: List[int],
) -> Dict[str, Any]:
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
            step_checks.append({
                "parent_idx": pi,
                "num_children": len(group),
                "extra_vars": n_ex,
                "truth_table_rows": rows,
            })
    assert ci == len(child_cubes), f"Trailing child cubes: consumed {ci} of {len(child_cubes)}"
    return {
        "parent_cubes": len(parent_cubes),
        "child_cubes": len(child_cubes),
        "split_count": len(split_indices),
        "checks": step_checks,
    }


def load_verified_p3(tranche_dir: Path, label: str, allow_legacy_fields: bool = False) -> Dict[Tuple[int, ...], Dict[str, Any]]:
    res_file = tranche_dir / "out/results.jsonl"
    out: Dict[Tuple[int, ...], Dict[str, Any]] = {}
    if not res_file.exists():
        return out
    for line in res_file.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r.get("instance") != EXPECTED_INSTANCE:
            continue
        if r.get("encoder_file") != "mc_encoder_walk.py":
            continue
        if r.get("encoder_sha256") != EXPECTED_ENCODER_SHA:
            continue
        if r.get("result") != "UNSAT":
            continue
        if not allow_legacy_fields:
            if r.get("base_cnf_sha256") != EXPECTED_BASE_SHA:
                continue
            if r.get("drat_rc") != 0:
                continue
        else:
            # session_3 records predated base_cnf_sha256/drat_rc fields; check parent meta & exact drat flags
            if r.get("base_cnf_sha256") is not None and r.get("base_cnf_sha256") != EXPECTED_BASE_SHA:
                continue
        if not (
            r.get("drat_verified") is True
            and r.get("drat_verdict") == "VERIFIED"
            and r.get("drat_formula_matches") is True
            and r.get("drat_proof_bytes_match") is True
        ):
            continue
        cube = r.get("cube")
        if not cube:
            continue
        dlog = tranche_dir / "out/jobs" / r["tag"] / "drat.log"
        if not dlog.exists():
            raise AssertionError(f"Missing on-disk drat.log for {label}/{r['tag']}")
        if "s VERIFIED" not in dlog.read_text(encoding="utf-8", errors="replace"):
            raise AssertionError(f"drat.log lacks s VERIFIED for {label}/{r['tag']}")
        k = tuple(int(x) for x in cube)
        if k not in out:
            out[k] = {"tranche": label, "record": r}
    return out


def discover_chain(out_dir: Path) -> List[str]:
    fixed = [
        "h1_1_3_8_n26_audit_cnc_meta.json",
        "h1_1_3_8_n26_audit_cnc_refined_meta.json",
        "j3_1_3_8_n26_second_cnc_refined_meta.json",
    ]
    for f in fixed:
        assert (out_dir / f).exists(), f"Missing {f}"
    ref_files = []
    for p in out_dir.glob("j3_1_3_8_n26_second_cnc_refined*_meta.json"):
        m = re.fullmatch(r"j3_1_3_8_n26_second_cnc_refined(\d+)_meta\.json", p.name)
        if m:
            ref_files.append((int(m.group(1)), p.name))
    ref_files.sort()
    return fixed + [fn for _, fn in ref_files]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--p7", type=Path, default=None)
    ap.add_argument("--out-json", type=Path, default=None)
    args = ap.parse_args()

    p7 = args.p7 or Path(__file__).resolve().parent.parent
    root = p7.parent
    out_dir = p7 / "out"

    chain_files = discover_chain(out_dir)
    metas = [json.loads((out_dir / fn).read_text(encoding="utf-8")) for fn in chain_files]
    for fn, m in zip(chain_files, metas):
        assert m["base_cnf_sha256"] == EXPECTED_BASE_SHA, f"base_cnf_sha256 mismatch in {fn}"
        assert m["encoder_sha256"] == EXPECTED_ENCODER_SHA, f"encoder_sha256 mismatch in {fn}"

    base_vars, base_rows = verify_exact_disjoint_tautology_bitmask(metas[0]["cubes"])
    steps = []
    for i in range(len(metas) - 1):
        info = verify_refinement_step(metas[i]["cubes"], metas[i + 1]["cubes"], metas[i + 1]["split_indices"])
        info["from"] = chain_files[i]
        info["to"] = chain_files[i + 1]
        steps.append(info)

    sources = [
        (root / "session_3", "session_3", True),
        (root / "session_4", "session_4", False),
        (root / "session_5_part2", "session_5_part2", False),
        (root / "session_5_part7", "session_5_part7", False),
        (root / "session_5_part8", "session_5_part8", False),
        (root / "session_5_part9", "session_5_part9", False),
        (root / "session_5_part10", "session_5_part10", False),
        (root / "session_5_part11", "session_5_part11", False),
        (root / "session_5_part12", "session_5_part12", False),
        (p7, "session_5_part13", False),
    ]
    merged: Dict[Tuple[int, ...], Dict[str, Any]] = {}
    for tdir, label, legacy in sources:
        mp = load_verified_p3(tdir, label, allow_legacy_fields=legacy)
        for k, v in mp.items():
            if k not in merged:
                merged[k] = v

    latest_fn, latest_m = chain_files[-1], metas[-1]
    matched, missing = [], []
    for idx, c in enumerate(latest_m["cubes"]):
        k = tuple(int(x) for x in c)
        if k in merged:
            e = merged[k]
            rec = e["record"]
            matched.append({
                "cube_index": idx,
                "tranche": e["tranche"],
                "tag": rec["tag"],
                "proof_bytes": rec["proof_bytes"],
                "solve_sec": rec["solve_sec"],
                "solver_cpu_sec": rec.get("solver_cpu_sec"),
                "drat_sec": rec["drat_sec"],
                "cnf_sha256": rec["cnf_sha256"],
                "proof_sha256": rec["proof_sha256"],
            })
        else:
            missing.append({"cube_index": idx, "cube": c})

    complete = len(missing) == 0
    by_tranche = {lbl: sum(1 for x in matched if x["tranche"] == lbl) for _, lbl, _ in sources}
    out = {
        "instance": EXPECTED_INSTANCE,
        "encoder_family": "second",
        "encoder_file": "mc_encoder_walk.py",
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
        "latest_partition": latest_fn,
        "num_cubes": len(latest_m["cubes"]),
        "verified_cubes": len(matched),
        "open_cubes": len(missing),
        "by_tranche": by_tranche,
        "total_proof_bytes": sum(x["proof_bytes"] for x in matched),
        "total_drat_sec": round(sum(x["drat_sec"] for x in matched), 2),
        "complete_refutation_n26_second": complete,
        "two_independent_encoders_n_1_3_8_ge_27": complete,
        "matched_cubes": matched,
        "open_list": missing,
    }
    out_path = args.out_json or (out_dir / "p3_1_3_8_n26_merged_cover_status.json")
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(
        f"P3 {latest_fn}: {len(matched)}/{len(latest_m['cubes'])} VERIFIED "
        f"({by_tranche}), OPEN={len(missing)}, "
        f"proof_bytes={out['total_proof_bytes']:,}, complete={complete}"
    )
    print(f"Inductive chain verified: {base_rows} base rows + {len(steps)} steps -> {out_path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
