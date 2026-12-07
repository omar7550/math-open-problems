#!/usr/bin/env python3
"""Generate initial queue.jsonl for tranche session_4 (Goals J1 through J8)."""

from __future__ import annotations

import json
from pathlib import Path


def main() -> int:
    src_dir = Path(__file__).resolve().parent
    jobs = []

    # -------------------------------------------------------------------------
    # J1: Third encoder mc_encoder_p2.py (T3+, --root eb --lex XT) on 16 orders
    # Limit 7200s (2h) per order. Smallest orders first.
    # -------------------------------------------------------------------------
    j1_specs = [
        (3, 4, 6, [40, 42, 44]),
        (3, 5, 6, [42, 44, 46]),
        (5, 6, 5, [54, 56, 58, 60, 62]),
        (4, 5, 6, [56, 57, 58, 59, 60]),
    ]
    for r, z, g, orders in j1_specs:
        for step_idx, n in enumerate(orders):
            jobs.append({
                "priority": 1 + step_idx,
                "tag": f"j1_{r}_{z}_{g}_n{n}_third",
                "goal": "J1",
                "r": r, "z": z, "g": g, "n": n,
                "encoder_family": "third",
                "encoder_file": "mc_encoder_p2.py",
                "tier_or_options": "T3+ (p2, root=eb, lex=XT)",
                "options": {"root": "eb", "lex": "XT"},
                "time_limit_sec": 7200,
            })

    # -------------------------------------------------------------------------
    # J2: (5,7,4) at 36, primary encoder (encoder.py Option A).
    # Continue refined2 22-cube partition (sub-split of missing c07_s0 from the
    # 19-cube partition h2_5_7_4_n36_bundle_cnc_refined_meta.json into 4 sub-cubes
    # indices 7, 8, 9, 10). All other 18 cubes are verified in session_3.
    # -------------------------------------------------------------------------
    jobs.append({
        "priority": 3,
        "mode": "continue_cnc",
        "tag": "j2_5_7_4_n36_primary_setup",
        "cnc_parent": "j2_5_7_4_n36_primary_cnc",
        "goal": "J2",
        "encoder_family": "primary",
        "partition_file": "h2_5_7_4_n36_bundle_cnc_refined2_meta.json",
        "verify_subsplit_of_parent_file": "h2_5_7_4_n36_bundle_cnc_refined_meta.json",
        "verify_subsplit_parent_index": 7,
        "only_indices": [7, 8, 9, 10],
        "already_verified_count": 18,
        "cube_tag_names": {
            "7": "c07_s0_t0",
            "8": "c07_s0_t1",
            "9": "c07_s0_t2",
            "10": "c07_s0_t3",
        },
        "cnc_cube_tl": 1800,
        "cnc_priority": 4,
        "cnc_fail_fast_on_unknown": False,
    })

    # -------------------------------------------------------------------------
    # J3: (1,3,8) at 26, second encoder (mc_encoder_walk.py, T3).
    # Continue refined 22-cube partition h1_1_3_8_n26_audit_cnc_refined_meta.json:
    # 17 cubes verified in session_3; 5 unverified: indices 17..21
    # (c14_s3, c15_s0, c15_s1, c15_s2, c15_s3).
    # Run c15_s0, c15_s1, c15_s2 first (likely fast/medium), plus c14_s3 & c15_s3
    # with 1200s limit (sub-split any that time out).
    # -------------------------------------------------------------------------
    jobs.append({
        "priority": 8,
        "mode": "continue_cnc",
        "tag": "j3_1_3_8_n26_second_setup",
        "cnc_parent": "j3_1_3_8_n26_second_cnc",
        "goal": "J3",
        "encoder_family": "second",
        "partition_file": "h1_1_3_8_n26_audit_cnc_refined_meta.json",
        "only_indices": [18, 19, 20, 21],
        "already_verified_count": 17,
        "cube_tag_names": {
            "18": "c15_s0",
            "19": "c15_s1",
            "20": "c15_s2",
            "21": "c15_s3",
        },
        "cnc_cube_tl": 1200,
        "cnc_priority": 9,
        "cnc_fail_fast_on_unknown": False,
    })

    # -------------------------------------------------------------------------
    # J4: (1,5,6) at 28, second encoder (mc_encoder_walk.py, T3).
    # Continue 16-cube partition h1_1_5_6_n28_audit_cnc_meta.json:
    # 7 cubes verified in session_3; 9 unverified: 5, 7, 9, 10, 11, 12, 13, 14, 15.
    # -------------------------------------------------------------------------
    jobs.append({
        "priority": 14,
        "mode": "continue_cnc",
        "tag": "j4_1_5_6_n28_second_setup",
        "cnc_parent": "j4_1_5_6_n28_second_cnc",
        "goal": "J4",
        "encoder_family": "second",
        "partition_file": "h1_1_5_6_n28_audit_cnc_meta.json",
        "only_indices": [5, 7, 9, 10, 11, 12, 13, 14, 15],
        "already_verified_count": 7,
        "cube_tag_names": {str(i): f"c{i:02d}" for i in [5, 7, 9, 10, 11, 12, 13, 14, 15]},
        "cnc_cube_tl": 1200,
        "cnc_priority": 15,
        "cnc_fail_fast_on_unknown": False,
    })

    # -------------------------------------------------------------------------
    # J5: (3,7,4) at 30, second encoder (mc_encoder_plus.py, T3+) by 16-cube CnC
    # -------------------------------------------------------------------------
    jobs.append({
        "priority": 20,
        "mode": "fresh_cnc",
        "tag": "j5_3_7_4_n30_second_setup",
        "cnc_parent": "j5_3_7_4_n30_second_cnc",
        "goal": "J5",
        "r": 3, "z": 7, "g": 4, "n": 30,
        "encoder_family": "second",
        "encoder_file": "mc_encoder_plus.py",
        "tier_or_options": "T3+ (root=eb, lex=XT)",
        "options": {"root": "eb", "lex": "XT"},
        "cnc_num_pairs": 2,
        "cnc_cube_tl": 1200,
        "cnc_priority": 21,
        "cnc_fail_fast_on_unknown": False,
    })

    # -------------------------------------------------------------------------
    # J6: (6,7,4) at 39, second encoder (mc_encoder_plus.py, T3+):
    # Probe a finer 3-pair (64-cube) partition on 4 representative cubes first
    # (c00, c21, c42, c63) with a short 300s limit per cube. Continue only if
    # the probe shows progress.
    # -------------------------------------------------------------------------
    jobs.append({
        "priority": 26,
        "mode": "fresh_cnc",
        "tag": "j6_6_7_4_n39_second_probe3_setup",
        "cnc_parent": "j6_6_7_4_n39_second_cnc3",
        "goal": "J6",
        "r": 6, "z": 7, "g": 4, "n": 39,
        "encoder_family": "second",
        "encoder_file": "mc_encoder_plus.py",
        "tier_or_options": "T3+ (root=eb, lex=XT) [3-pair probe]",
        "options": {"root": "eb", "lex": "XT"},
        "cnc_num_pairs": 3,
        "only_indices": [0, 21, 42, 63],
        "cnc_cube_tl": 300,
        "cnc_priority": 27,
        "cnc_fail_fast_on_unknown": False,
        "keep_base_on_complete": True,
    })

    # -------------------------------------------------------------------------
    # J7: (4,6,4): order 31 primary, then orders 30 and 31 second
    # -------------------------------------------------------------------------
    jobs.append({
        "priority": 30,
        "tag": "j7_4_6_4_n31_primary",
        "goal": "J7",
        "r": 4, "z": 6, "g": 4, "n": 31,
        "encoder_family": "primary",
        "encoder_file": "encoder.py",
        "tier_or_options": "Option A (eb, lex_max, reversal, tot)",
        "options": {"root_mode": "eb", "sym_break": "lex_max", "use_reversal": True, "card_method": "tot", "lex_pair_order": "row_major"},
        "time_limit_sec": 2400,
    })
    jobs.append({
        "priority": 31,
        "tag": "j7_4_6_4_n30_second",
        "goal": "J7",
        "r": 4, "z": 6, "g": 4, "n": 30,
        "encoder_family": "second",
        "encoder_file": "mc_encoder_plus.py",
        "tier_or_options": "T3+ (root=eb, lex=XT)",
        "options": {"root": "eb", "lex": "XT"},
        "time_limit_sec": 2400,
    })
    jobs.append({
        "priority": 32,
        "tag": "j7_4_6_4_n31_second",
        "goal": "J7",
        "r": 4, "z": 6, "g": 4, "n": 31,
        "encoder_family": "second",
        "encoder_file": "mc_encoder_plus.py",
        "tier_or_options": "T3+ (root=eb, lex=XT)",
        "options": {"root": "eb", "lex": "XT"},
        "time_limit_sec": 2400,
    })

    # -------------------------------------------------------------------------
    # J8: Two-order entries, primary encoder first:
    # (4,9,4) at 38, 39; (8,9,4) at 50, 51; (4,1,5) at 32, 33; (1,3,9) at 28, 30
    # -------------------------------------------------------------------------
    j8_specs = [
        (4, 9, 4, 38, "encoder.py"),
        (4, 9, 4, 39, "encoder.py"),
        (8, 9, 4, 50, "encoder.py"),
        (8, 9, 4, 51, "encoder.py"),
        (4, 1, 5, 32, "encoder.py"),
        (4, 1, 5, 33, "encoder.py"),
        (1, 3, 9, 28, "encoder_r1_high_g.py"),
        (1, 3, 9, 30, "encoder_r1_high_g.py"),
    ]
    for idx, (r, z, g, n, enc_file) in enumerate(j8_specs):
        if enc_file == "encoder.py":
            opts = {"root_mode": "eb", "sym_break": "lex_max", "use_reversal": True, "card_method": "tot", "lex_pair_order": "row_major"}
            tier = "Option A (eb, lex_max, reversal, tot)"
        else:
            opts = {"sym_break": "lex_max", "use_reversal": True, "card_method": "tot"}
            tier = "Option A (r1_high_g, eb, lex_max, reversal, tot)"
        jobs.append({
            "priority": 40 + idx,
            "tag": f"j8_{r}_{z}_{g}_n{n}_primary",
            "goal": "J8",
            "r": r, "z": z, "g": g, "n": n,
            "encoder_family": "primary",
            "encoder_file": enc_file,
            "tier_or_options": tier,
            "options": opts,
            "time_limit_sec": 1800,
        })

    qpath = src_dir / "queue.jsonl"
    with qpath.open("w", encoding="utf-8") as f:
        for j in jobs:
            f.write(json.dumps(j) + "\n")
    print(f"Wrote {len(jobs)} jobs to {qpath}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
