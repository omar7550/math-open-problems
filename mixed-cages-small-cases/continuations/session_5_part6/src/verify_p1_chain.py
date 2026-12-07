#!/usr/bin/env python3
"""Inductively verify the complete Boolean partition chain for (4,6,4) n=31 primary
(encoder.py Option A, verbatim base_cnf_sha256 = b4de4f704211...) across
session_5_part2 (Part 2), session_5_part3 (Part 3),
session_5_part4 (Part 4), session_5_part5 (Part 5), and session_5_part6 (Part 6).

Checks:
  1. Base partition k0to5 (61 cubes over 16 variables): exhaustive exact disjoint tautology
     over all 2^16 = 65,536 truth assignments (hits == 1 for every assignment).
  2. Every refinement step (k0to5 -> k0to5_m -> k0to5_ml -> k0to5_ml2 -> ... -> k0to5_mlK):
     every split parent cube is replaced by an exact disjoint sub-partition verified by
     truth table (hits == 1 on every assignment of its extra split variables), while all
     unsplit cubes remain byte-for-byte identical.
  3. Every matched verified cube across Part 2 + Part 3 + Part 4 + Part 5 has
     drat_verified=True, drat_rc=0, drat_verdict="VERIFIED", drat_formula_matches=True,
     drat_proof_bytes_match=True, identical base_cnf_sha256, identical unchanged
     encoder.py SHA-256, and on-disk drat.log containing 's VERIFIED'.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import re
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

SRC_DIR = Path(__file__).resolve().parent
P6 = SRC_DIR.parent
ROOT = P6.parent
P2 = ROOT / "session_5_part2"
P3 = ROOT / "session_5_part3"
P4 = ROOT / "session_5_part4"
P5 = ROOT / "session_5_part5"

EXPECTED_BASE_SHA = "b4de4f704211185ae2e69cb645a289b35f57717c954d55204a717a41bd8bfdaa"
EXPECTED_ENCODER_SHA = "5e9aa3a01de7bf89c1870f569f4e90ff59c6858eb8599adaccc34a3f46613396"
EXPECTED_INSTANCE = {"r": 4, "z": 6, "g": 4, "n": 31}
EXPECTED_WITNESS_SHA = "1c9f5dc1352efe21ee1d9773012e73b1d70dc9260a9f4f8eab23d318687541f1"


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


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
                "truth_rows": rows,
            })
    assert ci == len(child_cubes), f"Unconsumed child cubes: {ci} != {len(child_cubes)}"
    return {"parent_cubes": len(parent_cubes), "child_cubes": len(child_cubes), "splits": step_checks}


def load_verified(tranche_dir: Path, name: str) -> Dict[Tuple[int, ...], Dict[str, Any]]:
    out: Dict[Tuple[int, ...], Dict[str, Any]] = {}
    res_path = tranche_dir / "out/results.jsonl"
    if not res_path.exists():
        return out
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
        assert r.get("base_cnf_sha256") == EXPECTED_BASE_SHA
        assert r.get("encoder_sha256") == EXPECTED_ENCODER_SHA
        dl = tranche_dir / "out/jobs" / r["tag"] / "drat.log"
        assert dl.exists() and "s VERIFIED" in dl.read_text(encoding="utf-8", errors="replace")
        key = tuple(int(x) for x in r["cube"])
        if key not in out:
            out[key] = {"tranche": name, "record": r}
    return out


def discover_chain_files(out_dir: Path) -> List[str]:
    fixed = [
        "p1_4_6_4_n31_primary_cnc_k0to5_meta.json",
        "p1_4_6_4_n31_primary_cnc_k0to5_m_meta.json",
        "p1_4_6_4_n31_primary_cnc_k0to5_ml_meta.json",
    ]
    numbered = []
    for p in out_dir.glob("p1_4_6_4_n31_primary_cnc_k0to5_ml*_meta.json"):
        m = re.fullmatch(r"p1_4_6_4_n31_primary_cnc_k0to5_ml(\d+)_meta\.json", p.name)
        if m:
            numbered.append((int(m.group(1)), p.name))
    numbered.sort()
    return fixed + [name for _, name in numbered]


def main() -> int:
    chain_files = discover_chain_files(P6 / "out")
    metas = [json.loads((P6 / "out" / f).read_text(encoding="utf-8")) for f in chain_files]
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
    p4_map = load_verified(P4, P4.name)
    p5_map = load_verified(P5, P5.name)
    p6_map = load_verified(P6, P6.name)
    merged: Dict[Tuple[int, ...], Dict[str, Any]] = {}
    for mp in (p2_map, p3_map, p4_map, p5_map, p6_map):
        for k, v in mp.items():
            if k not in merged:
                merged[k] = v

    check_indices = [len(chain_files) - 1]
    if len(chain_files) >= 2:
        check_indices.insert(0, len(chain_files) - 2)

    summaries = {}
    for ci in check_indices:
        fname, m = chain_files[ci], metas[ci]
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
            "from_part4": sum(1 for x in matched if x["tranche"] == P4.name),
            "from_part5": sum(1 for x in matched if x["tranche"] == P5.name),
            "from_part6": sum(1 for x in matched if x["tranche"] == P6.name),
            "total_proof_bytes": sum(x["proof_bytes"] for x in matched),
            "total_solver_cpu_sec": round(sum(x["solver_cpu_sec"] for x in matched), 2),
            "total_drat_sec": round(sum(x["drat_sec"] for x in matched), 2),
            "complete": (len(missing) == 0),
            "matched_cubes": matched,
            "open_list": missing,
        }

    witness_path = P6 / "certs/witness_4_6_4_n32.json"
    witness_verify_path = P6 / "out/witness_4_6_4_n32_verify.json"
    witness_ok = False
    if witness_path.exists() and witness_verify_path.exists():
        wsha = sha256_file(witness_path)
        wver = json.loads(witness_verify_path.read_text(encoding="utf-8"))
        witness_ok = (wsha == EXPECTED_WITNESS_SHA) and bool(wver.get("all_ok"))

    latest_fname = chain_files[-1]
    latest_complete = summaries[latest_fname]["complete"]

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
        "latest_partition": latest_fname,
        "complete_refutation_n31_primary": latest_complete,
        "witness_n32_verified_3_of_3": witness_ok,
        "exact_mixed_cage_n_4_6_4_eq_32_established": bool(latest_complete and witness_ok),
        "coverage": summaries,
    }
    out_path = P6 / "out/p1_4_6_4_n31_merged_cover_status.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    for fn, s in summaries.items():
        print(
            f"{fn}: {s['verified_cubes']}/{s['num_cubes']} VERIFIED "
            f"(Part2={s['from_part2']}, Part3={s['from_part3']}, Part4={s['from_part4']}, Part5={s['from_part5']}, Part6={s['from_part6']}), "
            f"OPEN={s['open_cubes']}, proof_bytes={s['total_proof_bytes']:,}, complete={s['complete']}"
        )
    print(
        f"Inductive exact disjoint tautology verified ({base_rows:,} base rows + {len(steps)} steps); "
        f"n(4,6,4)=32 established={out['exact_mixed_cage_n_4_6_4_eq_32_established']}; wrote {out_path.name}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
