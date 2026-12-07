#!/usr/bin/env python3
"""Pre-generate Priority 1 (4,6,4) n=31 refined2 CnC partition and build initial queue.jsonl
for session_5_part3.

Priorities (strict order):
  1. P1 — Close (4,6,4) n=31 Primary (encoder.py Option A):
     Continue strictly from session_5_part2/out/p4_4_6_4_n31_primary_cnc_refined1_meta.json
     (verbatim base_cnf_sha256 = b4de4f704211185ae2e69cb645a289b35f57717c954d55204a717a41bd8bfdaa).
     Sub-split the two already-1200s-timed-out branches c13 (idx 19) and c15 (idx 21) on the same
     live non-spine pair (u=2, x=27: e=84, a_ux=552, a_xu=1278) to form a 28-cube exact disjoint
     tautological partition (12 cubes already DRAT-verified in Part 2; 16 open sub-cubes queued
     with solve_tl = 1200 s, priority = 1).
  2. P2A — (4,1,5) n=33 Primary (encoder.py Option A):
     Standalone solve_tl = 1800 s; auto-fallback to 2-pair 16-cube CnC (solve_tl = 1200 s).
  3. P2B — (4,1,5) n=32 Second (mc_encoder_p2.py T3+, root=eb, lex=XT):
     2-pair 16-cube CnC (solve_tl = 1200 s) to promote n(4,1,5) >= 33 to two encoder families.
  4. P3 — J3 (1,3,8) n=26 Second (mc_encoder_walk.py T3) tail from refined7 (64 cubes,
     41 cumulative verified after Part 2 reclaimed idx 45 and idx 46; 23 open cubes queued).
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from pathlib import Path
from typing import List, Sequence

SRC_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC_DIR))
import run_tranche as rt


def verify_exact_disjoint_tautology(cubes: Sequence[Sequence[int]]) -> None:
    vars_set = sorted({abs(lit) for c in cubes for lit in c})
    assert len(vars_set) <= 20, f"Too many vars ({len(vars_set)}) for exact truth table"
    cube_sets = [set(c) for c in cubes]
    for bits in itertools.product((False, True), repeat=len(vars_set)):
        asgn = {v if b else -v for v, b in zip(vars_set, bits)}
        hits = sum(1 for c in cube_sets if c.issubset(asgn))
        assert hits == 1, f"Exact partition check failed: hits={hits} for asgn={asgn}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--scratch", type=Path, required=True)
    args = ap.parse_args()

    S = args.scratch
    out_dir = S / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    (S / "work").mkdir(parents=True, exist_ok=True)

    jobs = []

    # -------------------------------------------------------------------------
    # Priority 1: (4,6,4) n=31 Primary (encoder.py Option A)
    # Strictly continue from p4_4_6_4_n31_primary_cnc_refined1_meta.json
    # -------------------------------------------------------------------------
    r1_path = SRC_DIR / "p4_4_6_4_n31_primary_cnc_refined1_meta.json"
    r1_meta = json.loads(r1_path.read_text(encoding="utf-8"))
    assert r1_meta["instance"] == {"r": 4, "z": 6, "g": 4, "n": 31}
    assert r1_meta["encoder_file"] == "encoder.py"
    expected_base_sha = "b4de4f704211185ae2e69cb645a289b35f57717c954d55204a717a41bd8bfdaa"
    assert r1_meta["base_cnf_sha256"] == expected_base_sha
    verify_exact_disjoint_tautology(r1_meta["cubes"])

    p1_parent = "p1_4_6_4_n31_primary_cnc_refined2"
    p1_dir = S / "work" / "p1_4_6_4_n31_primary_cnc"
    p1_dir.mkdir(parents=True, exist_ok=True)
    base_cnf = p1_dir / "base.cnf"
    base_map = p1_dir / "base_map.json"
    enc_log = p1_dir / "enc.log"
    p1_opts = {
        "root_mode": "eb",
        "sym_break": "lex_max",
        "use_reversal": True,
        "card_method": "tot",
        "lex_pair_order": "row_major",
    }
    nvars, nclauses = rt.encode_instance(
        "encoder.py", 31, 4, 6, 4, p1_opts, base_cnf, base_map, enc_log
    )
    base_sha = rt.sha256_file(base_cnf)
    assert base_sha == expected_base_sha, f"Base CNF SHA mismatch: {base_sha} != {expected_base_sha}"
    assert nvars == int(r1_meta["base_vars"]) and nclauses == int(r1_meta["base_clauses"])

    # Reuse the exact refined1 extra pair (u=2, x=27) on disjoint open cubes idx 19 (c13) and idx 21 (c15)
    ep = r1_meta["extra_pairs"][0]
    u, x, e, a1, a2 = int(ep["u"]), int(ep["x"]), int(ep["e"]), int(ep["a_ux"]), int(ep["a_xu"])
    assert (u, x, e, a1, a2) == (2, 27, 84, 552, 1278)
    branches = [[e], [-e, a1], [-e, -a1, a2], [-e, -a1, -a2]]
    verify_exact_disjoint_tautology(branches)

    # Known Part 2 verified indices in refined1 (12 cubes)
    r1_part2_verified = {0, 1, 2, 3, 4, 9, 14, 15, 16, 17, 18, 20}
    split_set = {19, 21}

    r2_cubes: List[List[int]] = []
    r2_part2_verified_indices: List[int] = []
    open_queue_entries = []

    for r1_idx, orig_cube in enumerate(r1_meta["cubes"]):
        if r1_idx in split_set:
            cvars = {abs(lit) for lit in orig_cube}
            assert all(v not in cvars for v in (e, a1, a2))
            scubes = [list(orig_cube) + list(br) for br in branches]
            assert rt.verify_subsplit_partition(orig_cube, scubes)
            branch_label = "c13" if r1_idx == 19 else "c15"
            for sidx, scube in enumerate(scubes):
                new_idx = len(r2_cubes)
                r2_cubes.append(scube)
                open_queue_entries.append((new_idx, f"{branch_label}_s{sidx}", scube))
        else:
            new_idx = len(r2_cubes)
            r2_cubes.append(list(orig_cube))
            if r1_idx in r1_part2_verified:
                r2_part2_verified_indices.append(new_idx)
            else:
                if 5 <= r1_idx <= 8:
                    lbl = f"c05_s{r1_idx - 5}"
                elif 10 <= r1_idx <= 13:
                    lbl = f"c07_s{r1_idx - 10}"
                else:
                    raise RuntimeError(f"Unexpected open r1_idx {r1_idx}")
                open_queue_entries.append((new_idx, lbl, list(orig_cube)))

    assert len(r2_cubes) == 28
    assert len(r2_part2_verified_indices) == 12
    assert len(open_queue_entries) == 16
    verify_exact_disjoint_tautology(r2_cubes)

    r2_meta = dict(r1_meta)
    r2_meta["cnc_parent"] = p1_parent
    r2_meta["parent_meta_file"] = r1_path.name
    r2_meta["source_partition_sha256"] = rt.sha256_file(r1_path)
    r2_meta["split_indices"] = sorted(split_set)
    r2_meta["extra_pairs"] = list(r1_meta["extra_pairs"]) + [
        {"u": u, "x": x, "e": e, "a_ux": a1, "a_xu": a2, "reused_on_disjoint_indices": sorted(split_set)}
    ]
    r2_meta["num_cubes"] = len(r2_cubes)
    r2_meta["tautological_cover_verified"] = True
    r2_meta["exact_disjoint_partition_verified"] = True
    r2_meta["subsplit_partition_verified"] = True
    r2_meta["part2_verified_indices"] = r2_part2_verified_indices
    r2_meta["open_indices"] = [idx for idx, _, _ in open_queue_entries]
    r2_meta["cubes"] = r2_cubes

    meta_out = out_dir / f"{p1_parent}_meta.json"
    meta_out.write_text(json.dumps(r2_meta, indent=2) + "\n", encoding="utf-8")
    # Also save verbatim refined1 copy into out/ for self-contained audit chain
    (out_dir / r1_path.name).write_text(r1_path.read_text(encoding="utf-8"), encoding="utf-8")
    print(
        f"Pre-generated Priority 1 ({p1_parent}): vars={nvars}, clauses={nclauses}, "
        f"base_sha={base_sha[:12]}, 28 exact disjoint cubes (12 prior Part 2 verified, 16 open queued)"
    )

    for idx, lbl, cube in open_queue_entries:
        jobs.append({
            "priority": 1,
            "tag": f"{p1_parent}_{lbl}",
            "goal": "P1",
            "r": 4, "z": 6, "g": 4, "n": 31,
            "encoder_family": "primary",
            "encoder_file": "encoder.py",
            "tier_or_options": f"Option A (eb, lex_max, reversal, tot) [CnC r2 {lbl}, idx {idx}/28]",
            "options": p1_opts,
            "time_limit_sec": 1200,
            "cube": cube,
            "cnc_parent": p1_parent,
            "base_cnf_path": str(base_cnf),
            "base_map_path": str(base_map),
            "base_cnf_sha256": base_sha,
        })

    # -------------------------------------------------------------------------
    # Priority 2A: (4,1,5) n=33 Primary (encoder.py Option A)
    # Standalone solve_tl = 1800 s; auto-fallback to 2-pair 16-cube CnC (1200 s)
    # -------------------------------------------------------------------------
    jobs.append({
        "priority": 10,
        "tag": "p2a_4_1_5_n33_primary",
        "goal": "P2A",
        "r": 4, "z": 1, "g": 5, "n": 33,
        "encoder_family": "primary",
        "encoder_file": "encoder.py",
        "tier_or_options": "Option A (eb, lex_max, reversal, tot)",
        "options": p1_opts,
        "time_limit_sec": 1800,
        "followup_on_unknown": [
            {
                "priority": 11,
                "mode": "fresh_cnc",
                "tag": "p2a_4_1_5_n33_primary_cnc_setup",
                "cnc_parent": "p2a_4_1_5_n33_primary_cnc",
                "goal": "P2A",
                "r": 4, "z": 1, "g": 5, "n": 33,
                "encoder_family": "primary",
                "encoder_file": "encoder.py",
                "tier_or_options": "Option A (eb, lex_max, reversal, tot)",
                "options": p1_opts,
                "cnc_num_pairs": 2,
                "cnc_cube_tl": 1200,
                "cnc_priority": 12,
                "cnc_fail_fast_on_unknown": False,
                "keep_base_on_complete": True,
            }
        ],
    })

    # -------------------------------------------------------------------------
    # Priority 2B: (4,1,5) n=32 Second (mc_encoder_p2.py T3+, root=eb, lex=XT)
    # 2-pair 16-cube CnC (solve_tl = 1200 s)
    # -------------------------------------------------------------------------
    jobs.append({
        "priority": 20,
        "mode": "fresh_cnc",
        "tag": "p2b_4_1_5_n32_second_cnc_setup",
        "cnc_parent": "p2b_4_1_5_n32_second_cnc",
        "goal": "P2B",
        "r": 4, "z": 1, "g": 5, "n": 32,
        "encoder_family": "second",
        "encoder_file": "mc_encoder_p2.py",
        "tier_or_options": "T3+ (p2, root=eb, lex=XT)",
        "options": {"root": "eb", "lex": "XT"},
        "cnc_num_pairs": 2,
        "cnc_cube_tl": 1200,
        "cnc_priority": 21,
        "cnc_fail_fast_on_unknown": False,
        "keep_base_on_complete": True,
    })

    # -------------------------------------------------------------------------
    # Priority 3 (only if headroom remains): J3 (1,3,8) n=26 Second (mc_encoder_walk.py T3)
    # Continue refined7 from 41/64 cumulative verified (23 remaining cubes).
    # -------------------------------------------------------------------------
    j3_unverified_order = [
        47,
        26, 27, 28, 29, 35, 40,
        48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63,
    ]
    jobs.append({
        "priority": 30,
        "mode": "continue_cnc",
        "tag": "p3_1_3_8_n26_second_setup",
        "cnc_parent": "p3_1_3_8_n26_second_cnc",
        "goal": "P3",
        "encoder_family": "second",
        "partition_file": "j3_1_3_8_n26_second_cnc_refined7_meta.json",
        "only_indices": j3_unverified_order,
        "already_verified_count": 41,
        "cube_tag_names": {
            "47": "i41_s3",
        },
        "cnc_cube_tl": 1200,
        "cnc_priority": 31,
        "cnc_fail_fast_on_unknown": False,
    })

    qinit = SRC_DIR / "queue_initial.jsonl"
    qpath = SRC_DIR / "queue.jsonl"
    content = "".join(json.dumps(j) + "\n" for j in jobs)
    qinit.write_text(content, encoding="utf-8")
    qpath.write_text(content, encoding="utf-8")
    print(f"Wrote {len(jobs)} jobs to {qinit} and {qpath}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
