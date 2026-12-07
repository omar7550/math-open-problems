#!/usr/bin/env python3
"""Pre-generate Priority 1 CnC partition and build initial queue.jsonl for session_5_part2.

Priorities (strict order):
  1. (5,7,4) n=36 on mc_encoder_plus.py (T3+, --root eb --lex XT):
     Pre-generated base CNF + truth-table-verified 2-pair 16-cube CnC partition,
     solve_tl = 1800 s per cube (4-way sub-split on any UNKNOWN).
  2. (8,9,4) n=50 on mc_encoder_plus.py (T3+, --root eb --lex XT):
     Standalone solve_tl = 2400 s; auto-fallback to 2-pair 16-cube CnC (solve_tl = 1200 s) on UNKNOWN.
  3. (4,1,5) n=32 Primary (encoder.py Option A, solve_tl = 2400 s) +
     Second (mc_encoder_p2.py T3+, solve_tl = 2400 s).
  4. (4,6,4) n=31 Primary (encoder.py Option A) via 16-cube CnC (solve_tl = 1200 s).
  5. J3 (1,3,8) n=26 Second (mc_encoder_walk.py, T3) tail from refined7 (64 cubes, 39 verified),
     starting with interrupted cubes idx 45 (i41_s1) and idx 46 (i41_s2).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC_DIR))
import run_tranche as rt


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
    # Priority 1: (5,7,4) n=36 on mc_encoder_plus.py (T3+, --root eb --lex XT)
    # Pre-generate base CNF + truth-table-verified 2-pair 16-cube CnC partition
    # -------------------------------------------------------------------------
    p1_parent = "p1_5_7_4_n36_second_cnc"
    p1_dir = S / "work" / p1_parent
    p1_dir.mkdir(parents=True, exist_ok=True)
    base_cnf = p1_dir / "base.cnf"
    base_map = p1_dir / "base_map.json"
    enc_log = p1_dir / "enc.log"
    p1_opts = {"root": "eb", "lex": "XT"}
    nvars, nclauses = rt.encode_instance(
        "mc_encoder_plus.py", 36, 5, 7, 4, p1_opts, base_cnf, base_map, enc_log
    )
    base_sha = rt.sha256_file(base_cnf)
    cubes, part_meta = rt.select_cnc_cubes(base_map, base_cnf, num_pairs=2, g=4)
    assert len(cubes) == 16, f"Expected 16 cubes for Priority 1, got {len(cubes)}"
    assert rt.verify_tautology(cubes), "Priority 1 CnC partition failed tautology check!"

    p1_meta = {
        "cnc_parent": p1_parent,
        "source_tag": "p1_5_7_4_n36_second_pregen",
        "instance": {"r": 5, "z": 7, "g": 4, "n": 36},
        "encoder_family": "second",
        "encoder_file": "mc_encoder_plus.py",
        "encoder_sha256": rt.sha256_file(SRC_DIR / "mc_encoder_plus.py"),
        "tier_or_options": "T3+ (root=eb, lex=XT)",
        "base_cnf_sha256": base_sha,
        "base_vars": nvars,
        "base_clauses": nclauses,
        "num_cubes": len(cubes),
        "tautological_cover_verified": True,
        "partition_meta": part_meta,
        "cubes": cubes,
    }
    meta_out = out_dir / f"{p1_parent}_meta.json"
    meta_out.write_text(json.dumps(p1_meta, indent=2) + "\n", encoding="utf-8")
    print(
        f"Pre-generated Priority 1 ({p1_parent}): vars={nvars}, clauses={nclauses}, "
        f"base_sha={base_sha[:12]}, {len(cubes)} tautological cubes ({part_meta['mode']})"
    )

    for idx, cube in enumerate(cubes):
        jobs.append({
            "priority": 1,
            "tag": f"{p1_parent}_c{idx:02d}",
            "goal": "P1",
            "r": 5, "z": 7, "g": 4, "n": 36,
            "encoder_family": "second",
            "encoder_file": "mc_encoder_plus.py",
            "tier_or_options": f"T3+ (root=eb, lex=XT) [CnC cube {idx}/{len(cubes)}]",
            "options": p1_opts,
            "time_limit_sec": 1800,
            "cube": cube,
            "cnc_parent": p1_parent,
            "base_cnf_path": str(base_cnf),
            "base_map_path": str(base_map),
            "base_cnf_sha256": base_sha,
        })

    # -------------------------------------------------------------------------
    # Priority 2: (8,9,4) n=50 on mc_encoder_plus.py (T3+, --root eb --lex XT)
    # Standalone solve_tl = 2400 s; auto-fallback to 2-pair 16-cube CnC (1200 s)
    # -------------------------------------------------------------------------
    jobs.append({
        "priority": 10,
        "tag": "p2_8_9_4_n50_second",
        "goal": "P2",
        "r": 8, "z": 9, "g": 4, "n": 50,
        "encoder_family": "second",
        "encoder_file": "mc_encoder_plus.py",
        "tier_or_options": "T3+ (root=eb, lex=XT)",
        "options": {"root": "eb", "lex": "XT"},
        "time_limit_sec": 2400,
        "followup_on_unknown": [
            {
                "priority": 11,
                "mode": "fresh_cnc",
                "tag": "p2_8_9_4_n50_second_cnc_setup",
                "cnc_parent": "p2_8_9_4_n50_second_cnc",
                "goal": "P2",
                "r": 8, "z": 9, "g": 4, "n": 50,
                "encoder_family": "second",
                "encoder_file": "mc_encoder_plus.py",
                "tier_or_options": "T3+ (root=eb, lex=XT)",
                "options": {"root": "eb", "lex": "XT"},
                "cnc_num_pairs": 2,
                "cnc_cube_tl": 1200,
                "cnc_priority": 12,
                "cnc_fail_fast_on_unknown": False,
                "keep_base_on_complete": True,
            }
        ],
    })

    # -------------------------------------------------------------------------
    # Priority 3: (4,1,5) n=32 Primary (encoder.py Option A) + Second (mc_encoder_p2.py T3+)
    # -------------------------------------------------------------------------
    jobs.append({
        "priority": 20,
        "tag": "p3_4_1_5_n32_primary",
        "goal": "P3",
        "r": 4, "z": 1, "g": 5, "n": 32,
        "encoder_family": "primary",
        "encoder_file": "encoder.py",
        "tier_or_options": "Option A (eb, lex_max, reversal, tot)",
        "options": {
            "root_mode": "eb",
            "sym_break": "lex_max",
            "use_reversal": True,
            "card_method": "tot",
            "lex_pair_order": "row_major",
        },
        "time_limit_sec": 2400,
    })
    jobs.append({
        "priority": 21,
        "tag": "p3_4_1_5_n32_second",
        "goal": "P3",
        "r": 4, "z": 1, "g": 5, "n": 32,
        "encoder_family": "second",
        "encoder_file": "mc_encoder_p2.py",
        "tier_or_options": "T3+ (p2, root=eb, lex=XT)",
        "options": {"root": "eb", "lex": "XT"},
        "time_limit_sec": 2400,
    })

    # -------------------------------------------------------------------------
    # Priority 4: (4,6,4) n=31 Primary (encoder.py Option A) via 16-cube CnC
    # -------------------------------------------------------------------------
    jobs.append({
        "priority": 30,
        "mode": "fresh_cnc",
        "tag": "p4_4_6_4_n31_primary_setup",
        "cnc_parent": "p4_4_6_4_n31_primary_cnc",
        "goal": "P4",
        "r": 4, "z": 6, "g": 4, "n": 31,
        "encoder_family": "primary",
        "encoder_file": "encoder.py",
        "tier_or_options": "Option A (eb, lex_max, reversal, tot)",
        "options": {
            "root_mode": "eb",
            "sym_break": "lex_max",
            "use_reversal": True,
            "card_method": "tot",
            "lex_pair_order": "row_major",
        },
        "cnc_num_pairs": 2,
        "cnc_cube_tl": 1200,
        "cnc_priority": 31,
        "cnc_fail_fast_on_unknown": False,
        "keep_base_on_complete": True,
    })

    # -------------------------------------------------------------------------
    # Priority 5 (only if headroom remains): J3 (1,3,8) n=26 Second (mc_encoder_walk.py) tail
    # Start with already-solved-but-interrupted cubes idx 45 (i41_s1) and idx 46 (i41_s2).
    # -------------------------------------------------------------------------
    j3_unverified_order = [
        45, 46, 47,
        26, 27, 28, 29, 35, 40,
        48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63,
    ]
    jobs.append({
        "priority": 40,
        "mode": "continue_cnc",
        "tag": "p5_1_3_8_n26_second_setup",
        "cnc_parent": "p5_1_3_8_n26_second_cnc",
        "goal": "P5",
        "encoder_family": "second",
        "partition_file": "j3_1_3_8_n26_second_cnc_refined7_meta.json",
        "only_indices": j3_unverified_order,
        "already_verified_count": 39,
        "cube_tag_names": {
            "45": "i41_s1",
            "46": "i41_s2",
            "47": "i41_s3",
        },
        "cnc_cube_tl": 1200,
        "cnc_priority": 41,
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
