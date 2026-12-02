#!/usr/bin/env python3
"""Generate priority job queue (queue.jsonl) for tranche session_3."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional


def audit_job(
    goal: str,
    r: int, z: int, g: int, n: int,
    tl: int,
    prio: int,
    cnc_on_timeout: bool = False,
    parallel_cnc_after: Optional[int] = None,
    cnc_cube_tl: int = 1800,
    cnc_prio: int = 45,
) -> Dict[str, Any]:
    if r == 1 and g >= 6:
        enc_file = "mc_encoder_walk.py"
        tier = "T3 (walk, root=eb, lex=XT)"
    else:
        enc_file = "mc_encoder_plus.py"
        tier = "T3+ (root=eb, lex=XT)"
    j: Dict[str, Any] = {
        "priority": prio,
        "tag": f"{goal.lower()}_{r}_{z}_{g}_n{n}_audit",
        "goal": goal,
        "r": r, "z": z, "g": g, "n": n,
        "encoder_family": "audit",
        "encoder_file": enc_file,
        "tier_or_options": tier,
        "options": {"root": "eb", "lex": "XT"},
        "time_limit_sec": tl,
    }
    if parallel_cnc_after is not None:
        j["parallel_cnc_after_sec"] = parallel_cnc_after
        j["cnc_num_pairs"] = 2
        j["cnc_cube_tl"] = cnc_cube_tl
        j["cnc_priority"] = cnc_prio
    elif cnc_on_timeout:
        j["cnc_on_timeout"] = True
        j["cnc_num_pairs"] = 2
        j["cnc_cube_tl"] = cnc_cube_tl
        j["cnc_priority"] = cnc_prio
    return j


def bundle_job(
    goal: str,
    r: int, z: int, g: int, n: int,
    tl: int,
    prio: int,
    audit_prio: int = 15,
    next_order: Optional[int] = None,
    next_prio: int = 21,
    cnc_prio: int = 45,
    cnc_cube_tl: int = 1800,
) -> Dict[str, Any]:
    if r == 1 and g >= 7:
        enc_file = "encoder_r1_high_g.py"
        tier = "Option A (r1_high_g, eb, lex_max, reversal, tot)"
        opts = {"sym_break": "lex_max", "use_reversal": True, "card_method": "tot"}
    else:
        enc_file = "encoder.py"
        tier = "Option A (eb, lex_max, reversal, tot)"
        opts = {"root_mode": "eb", "sym_break": "lex_max", "use_reversal": True, "card_method": "tot", "lex_pair_order": "row_major"}
    j: Dict[str, Any] = {
        "priority": prio,
        "tag": f"{goal.lower()}_{r}_{z}_{g}_n{n}_bundle",
        "goal": goal,
        "r": r, "z": z, "g": g, "n": n,
        "encoder_family": "bundle",
        "encoder_file": enc_file,
        "tier_or_options": tier,
        "options": opts,
        "time_limit_sec": tl,
        "cnc_on_timeout": True,
        "cnc_num_pairs": 2,
        "cnc_cube_tl": cnc_cube_tl,
        "cnc_priority": cnc_prio,
        "followup_audit_job": audit_job(
            goal, r, z, g, n, tl=tl, prio=audit_prio,
            cnc_on_timeout=True, cnc_cube_tl=cnc_cube_tl, cnc_prio=cnc_prio + 10,
        ),
    }
    if next_order is not None:
        j["followup_next_order_job"] = bundle_job(
            goal, r, z, g, next_order, tl=tl, prio=next_prio,
            audit_prio=audit_prio + 1, next_order=None,
            cnc_prio=cnc_prio + 5, cnc_cube_tl=cnc_cube_tl,
        )
    return j


def p2_job(goal: str, r: int, z: int, g: int, n: int, tl: int, prio: int) -> Dict[str, Any]:
    return {
        "priority": prio,
        "tag": f"{goal.lower()}_{r}_{z}_{g}_n{n}_p2",
        "goal": goal,
        "r": r, "z": z, "g": g, "n": n,
        "encoder_family": "audit",
        "encoder_file": "mc_encoder_p2.py",
        "tier_or_options": "T3+ (p2, root=eb, lex=XT)",
        "options": {"root": "eb", "lex": "XT"},
        "time_limit_sec": tl,
    }


def main() -> int:
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("queue.jsonl")
    jobs: List[Dict[str, Any]] = []

    # H1: Second encoder family for the four values resting on one family at their last order
    # Limit 3 hours (10800 s); start parallel CnC beside standalone if a run passes 90 min (5400 s).
    jobs.append(audit_job("H1", 5, 8, 4, 38, tl=10800, prio=1, parallel_cnc_after=5400, cnc_cube_tl=1800, cnc_prio=5))
    jobs.append(audit_job("H1", 6, 7, 4, 39, tl=10800, prio=2, parallel_cnc_after=5400, cnc_cube_tl=1800, cnc_prio=6))
    jobs.append(audit_job("H1", 1, 5, 6, 28, tl=10800, prio=3, parallel_cnc_after=5400, cnc_cube_tl=1800, cnc_prio=7))
    jobs.append(audit_job("H1", 1, 3, 8, 26, tl=10800, prio=4, parallel_cnc_after=5400, cnc_cube_tl=1800, cnc_prio=8))

    # H1 walk CnC probes (15 min per cube, fail-fast on first UNKNOWN cube so we don't starve H2)
    jobs.append({
        "priority": 7,
        "tag": "h1_1_5_6_n28_audit_cnc_resume",
        "mode": "prebuilt_cnc",
        "goal": "H1",
        "prebuilt_meta_file": "h1_1_5_6_n28_audit_cnc_meta.json",
        "cnc_parent": "h1_1_5_6_n28_audit_cnc",
        "cnc_priority": 8,
        "cnc_cube_tl": 600,
        "cnc_fail_fast_on_unknown": True,
    })
    jobs.append({
        "priority": 7,
        "tag": "h1_1_3_8_n26_audit_cnc_resume",
        "mode": "prebuilt_cnc",
        "goal": "H1",
        "prebuilt_meta_file": "h1_1_3_8_n26_audit_cnc_meta.json",
        "cnc_parent": "h1_1_3_8_n26_audit_cnc",
        "cnc_priority": 9,
        "cnc_cube_tl": 600,
        "cnc_fail_fast_on_unknown": True,
    })

    # H2: Single orders that stayed unknown, with both encoder families.
    # Prepared cube partitions for (3,7,4) at 30 and (5,7,4) at 36 (execute all 16 cubes):
    jobs.append({
        "priority": 10,
        "tag": "h2_3_7_4_n30_bundle_cnc_setup",
        "mode": "prebuilt_cnc",
        "goal": "H2",
        "prebuilt_meta_file": "prebuilt_3_7_4_n30_bundle_cnc_meta.json",
        "cnc_parent": "h2_3_7_4_n30_bundle_cnc",
        "cnc_priority": 11,
        "cnc_cube_tl": 1800,
        "cnc_fail_fast_on_unknown": False,
        "followup_audit_job": audit_job("H2", 3, 7, 4, 30, tl=7200, prio=14, cnc_on_timeout=True, cnc_cube_tl=1800, cnc_prio=44),
    })
    jobs.append({
        "priority": 12,
        "tag": "h2_5_7_4_n36_bundle_cnc_setup",
        "mode": "prebuilt_cnc",
        "goal": "H2",
        "prebuilt_meta_file": "prebuilt_5_7_4_n36_bundle_cnc_meta.json",
        "cnc_parent": "h2_5_7_4_n36_bundle_cnc",
        "cnc_priority": 13,
        "cnc_cube_tl": 1800,
        "cnc_fail_fast_on_unknown": False,
        "followup_audit_job": audit_job("H2", 5, 7, 4, 36, tl=7200, prio=16, cnc_on_timeout=True, cnc_cube_tl=1800, cnc_prio=45),
    })

    # Remaining H2 standalone runs: limit 2 hours (7200 s), then cubes
    jobs.append(bundle_job("H2", 7, 9, 4, 48, tl=7200, prio=17, audit_prio=15, cnc_prio=46, cnc_cube_tl=1800))
    jobs.append(bundle_job("H2", 2, 5, 6, 35, tl=7200, prio=18, audit_prio=15, cnc_prio=47, cnc_cube_tl=1800))
    jobs.append(bundle_job("H2", 4, 6, 4, 30, tl=7200, prio=19, audit_prio=15, next_order=31, next_prio=20, cnc_prio=48, cnc_cube_tl=1800))

    # H3: Two-order entries, strictly below best upper bound in print, both families
    jobs.append(bundle_job("H3", 4, 9, 4, 38, tl=7200, prio=30, audit_prio=25, next_order=39, next_prio=28, cnc_prio=50, cnc_cube_tl=1800))
    jobs.append(bundle_job("H3", 8, 9, 4, 50, tl=7200, prio=31, audit_prio=25, next_order=51, next_prio=28, cnc_prio=51, cnc_cube_tl=1800))
    jobs.append(bundle_job("H3", 4, 1, 5, 32, tl=7200, prio=32, audit_prio=25, next_order=33, next_prio=28, cnc_prio=52, cnc_cube_tl=1800))
    jobs.append(bundle_job("H3", 1, 3, 9, 28, tl=7200, prio=33, audit_prio=25, next_order=30, next_prio=28, cnc_prio=53, cnc_cube_tl=1800))

    # H4: Scalable second encoder (mc_encoder_p2.py) on smallest orders of the four large entries (if cores are free)
    jobs.append(p2_job("H4", 3, 4, 6, 38, tl=3600, prio=60))
    jobs.append(p2_job("H4", 3, 5, 6, 40, tl=3600, prio=61))
    jobs.append(p2_job("H4", 5, 6, 5, 52, tl=3600, prio=62))
    jobs.append(p2_job("H4", 4, 5, 6, 55, tl=3600, prio=63))

    out_path.write_text("\n".join(json.dumps(j) for j in jobs) + "\n", encoding="utf-8")
    print(f"Wrote {len(jobs)} top-level jobs to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
