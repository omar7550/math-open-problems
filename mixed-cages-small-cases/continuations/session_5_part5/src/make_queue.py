#!/usr/bin/env python3
"""Pre-generate Priority 1 (4,6,4) n=31 k0to5_ml15 -> k0to5_ml16 exact disjoint refinement
and build initial queue.jsonl for session_5_part5.

Strict Priorities:
  1. P1 — Close (4,6,4) n=31 Primary (encoder.py Option A) -> establishes n(4,6,4) = 32:
     Continue strictly from p1_4_6_4_n31_primary_cnc_k0to5_ml15_meta.json
     (verbatim base_cnf_sha256 = b4de4f704211185ae2e69cb645a289b35f57717c954d55204a717a41bd8bfdaa;
      310/346 already DRAT-verified across Part 2 + Part 3 + Part 4, 36 open leaves).
     - ml15 -> ml16 (406 cubes; 310 prior verified + 96 open): split all 15 Part-4 timed-out
       UNKNOWN leaves 1 level using exact truth-table-verified symmetry-root axes:
         * idx 321 (k5_l0_p3_26e_27e): 4-way pair (2,8) [65, 533, 708]
         * idx 179, 190 (k2_m3_l3_p0_d2/d3_b2_0_b3_0): 7-way A(4,16..21)=[601..606]
         * idx 63 (k1_m4_l2_a0_p0_b2_0_b3_0): 5-way A(2,6..9)=[531..534]
         * idx 156, 157, 238, 239, 254 (l=2 b3_0/b3_1 without d): 4-way A(2,6..8)=[531..533]
         * idx 140, 141 (k2_m3_l1_a0_p0_b2_0_d2/d3): 4-way A(3,6..8)=[561..563]
         * idx 165, 166, 246, 247 (l=2 b2_1 d1/d2/d3): 6-way A(3,17..21)=[572..576]
  2. P2B — (4,1,5) n=32 Second (mc_encoder_p2.py T3+, root=eb, lex=XT):
     2-pair 16-cube CnC (solve_tl = 1200 s) to promote n(4,1,5) >= 33 to two independent encoders.
  3. P2A — (4,1,5) n=33 Primary (encoder.py Option A):
     Single-shot solve_tl = 300 s; auto-fallback to 2-pair 16-cube CnC (solve_tl = 1200 s).
  4. P3 — J3 (1,3,8) n=26 Second (mc_encoder_walk.py T3) tail from refined7 (41/64 verified).
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

SRC_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC_DIR))
import run_tranche as rt

EXPECTED_BASE_SHA = "b4de4f704211185ae2e69cb645a289b35f57717c954d55204a717a41bd8bfdaa"
EXPECTED_ENCODER_SHA = "5e9aa3a01de7bf89c1870f569f4e90ff59c6858eb8599adaccc34a3f46613396"

A_2_M2_3 = [531, 532, 533]                  # A(2, 6..8)
A_2_M2_4 = [531, 532, 533, 534]             # A(2, 6..9)
A_3_M2_3 = [561, 562, 563]                  # A(3, 6..8)
A_3_B_REST = [572, 573, 574, 575, 576]      # A(3, 17..21)
A_4_B = [601, 602, 603, 604, 605, 606]      # A(4, 16..21)
PAIR_2_8 = (65, 533, 708)                   # E(2,8), A(2,8), A(8,2)


def prefix_branches(vs: Sequence[int]) -> List[List[int]]:
    out: List[List[int]] = []
    for i in range(len(vs)):
        out.append([int(vs[j]) for j in range(i)] + [-int(vs[i])])
    out.append([int(v) for v in vs])
    return out


def pair4_branches(e: int, a1: int, a2: int) -> List[List[int]]:
    return [[e], [-e, a1], [-e, -a1, a2], [-e, -a1, -a2]]


def verify_subsplit(parent: Sequence[int], children: Sequence[Sequence[int]]) -> None:
    pset = set(parent)
    pvars = {abs(x) for x in pset}
    for ch in children:
        assert pset.issubset(set(ch)), "Child does not extend parent"
    extra_vars = sorted({abs(l) for ch in children for l in ch if abs(l) not in pvars})
    assert len(extra_vars) <= 16
    eparts = [set(ch) - pset for ch in children]
    for bits in itertools.product((False, True), repeat=len(extra_vars)):
        asgn = {v if b else -v for v, b in zip(extra_vars, bits)}
        hits = sum(1 for ep in eparts if ep.issubset(asgn))
        assert hits == 1, f"Subsplit exact partition failed: hits={hits}"


def apply_refinement(
    parent_meta: dict,
    parent_fname: str,
    new_parent_name: str,
    split_specs: Dict[int, Tuple[List[List[int]], List[str]]],
    note_key: str,
    note_val: str,
) -> Tuple[dict, Dict[int, str]]:
    new_cubes: List[List[int]] = []
    new_labels: Dict[int, str] = {}
    for pi, pc in enumerate(parent_meta["cubes"]):
        if pi in split_specs:
            branches, labels = split_specs[pi]
            assert len(branches) == len(labels)
            pvars = {abs(x) for x in pc}
            for br in branches:
                for lit in br:
                    assert abs(lit) not in pvars, f"Split var {abs(lit)} already in parent cube {pi}"
            children = [list(pc) + list(br) for br in branches]
            verify_subsplit(pc, children)
            for ch, lbl in zip(children, labels):
                new_labels[len(new_cubes)] = lbl
                new_cubes.append(ch)
        else:
            new_cubes.append(list(pc))

    meta = dict(parent_meta)
    meta["cnc_parent"] = new_parent_name
    meta["parent_meta_file"] = parent_fname
    meta["split_indices"] = sorted(split_specs.keys())
    meta["num_cubes"] = len(new_cubes)
    meta["cubes"] = new_cubes
    meta["split_vars"] = sorted({abs(l) for c in new_cubes for l in c})
    meta["exact_disjoint_partition_verified"] = True
    meta["subsplit_partition_verified"] = True
    meta[note_key] = note_val
    return meta, new_labels


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--scratch", type=Path, required=True)
    args = ap.parse_args()

    S = args.scratch
    out_dir = S / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    (S / "work").mkdir(parents=True, exist_ok=True)

    # Re-encode P1 base CNF and verify SHA-256 verbatim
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
    rt.encode_instance("encoder.py", 31, 4, 6, 4, p1_opts, base_cnf, base_map, enc_log)
    base_sha = rt.sha256_file(base_cnf)
    assert base_sha == EXPECTED_BASE_SHA, f"Base CNF SHA mismatch: {base_sha} != {EXPECTED_BASE_SHA}"
    assert rt.sha256_file(SRC_DIR / "encoder.py") == EXPECTED_ENCODER_SHA

    ml15_path = out_dir / "p1_4_6_4_n31_primary_cnc_k0to5_ml15_meta.json"
    ml15_meta = json.loads(ml15_path.read_text(encoding="utf-8"))
    assert ml15_meta["base_cnf_sha256"] == EXPECTED_BASE_SHA
    assert ml15_meta["num_cubes"] == 346

    # Exact 21 untried ml15 leaves (from Part 4 merged cover status)
    ml15_untried: Dict[int, str] = {
        80: "ml15_k1_m4_l3_a0_p0_b2_0_b3_0",
        81: "ml15_k1_m4_l3_a0_p0_b2_0_b3_1",
        99: "ml15_k1_m4_l4_p0_d3_b2_0_b3_0",
        100: "ml15_k1_m4_l4_p0_d3_b2_0_b3_1",
        109: "ml15_k1_m4_l4_p0_d4_b2_0_b3_0",
        110: "ml15_k1_m4_l4_p0_d4_b2_0_b3_1",
        213: "ml14_k3_m2_l1_a0_p0_b2_0_d1",
        214: "ml14_k3_m2_l1_a0_p0_b2_0_d2",
        215: "ml14_k3_m2_l1_a0_p0_b2_0_d3",
        222: "ml14_k3_m2_l1_a0_p1_b2_0_d0",
        223: "ml14_k3_m2_l1_a0_p1_b2_0_d1",
        224: "ml14_k3_m2_l1_a0_p1_b2_0_d2",
        225: "ml14_k3_m2_l1_a0_p1_b2_0_d3",
        301: "ml15_k5_l0_p1_26e_27e_28e",
        302: "ml15_k5_l0_p1_26e_27e_28f",
        303: "ml15_k5_l0_p1_26e_27e_28b",
        304: "ml15_k5_l0_p1_26e_27e_28n",
        311: "ml15_k5_l0_p2_26e_27e_28e",
        312: "ml15_k5_l0_p2_26e_27e_28f",
        313: "ml15_k5_l0_p2_26e_27e_28b",
        314: "ml15_k5_l0_p2_26e_27e_28n",
    }

    # Exact 15 Part-4 timed-out UNKNOWN leaves to split 1 level into ml16
    ml16_splits: Dict[int, Tuple[List[List[int]], List[str]]] = {
        63: (
            prefix_branches(A_2_M2_4),
            [f"ml16_k1_m4_l2_a0_p0_b2_0_b3_0_d{i}" for i in range(5)],
        ),
        140: (
            prefix_branches(A_3_M2_3),
            [f"ml16_k2_m3_l1_a0_p0_b2_0_d2_e3_{i}" for i in range(4)],
        ),
        141: (
            prefix_branches(A_3_M2_3),
            [f"ml16_k2_m3_l1_a0_p0_b2_0_d3_e3_{i}" for i in range(4)],
        ),
        156: (
            prefix_branches(A_2_M2_3),
            [f"ml16_k2_m3_l2_a0_p0_b2_0_b3_0_d{i}" for i in range(4)],
        ),
        157: (
            prefix_branches(A_2_M2_3),
            [f"ml16_k2_m3_l2_a0_p0_b2_0_b3_1_d{i}" for i in range(4)],
        ),
        165: (
            prefix_branches(A_3_B_REST),
            [f"ml16_k2_m3_l2_a0_p0_b2_1_d2_b3p_{i}" for i in range(6)],
        ),
        166: (
            prefix_branches(A_3_B_REST),
            [f"ml16_k2_m3_l2_a0_p0_b2_1_d3_b3p_{i}" for i in range(6)],
        ),
        179: (
            prefix_branches(A_4_B),
            [f"ml16_k2_m3_l3_p0_d2_b2_0_b3_0_b4_{i}" for i in range(7)],
        ),
        190: (
            prefix_branches(A_4_B),
            [f"ml16_k2_m3_l3_p0_d3_b2_0_b3_0_b4_{i}" for i in range(7)],
        ),
        238: (
            prefix_branches(A_2_M2_3),
            [f"ml16_k3_m2_l2_p0_b2_0_b3_0_d{i}" for i in range(4)],
        ),
        239: (
            prefix_branches(A_2_M2_3),
            [f"ml16_k3_m2_l2_p0_b2_0_b3_1_d{i}" for i in range(4)],
        ),
        246: (
            prefix_branches(A_3_B_REST),
            [f"ml16_k3_m2_l2_p0_b2_1_d1_b3p_{i}" for i in range(6)],
        ),
        247: (
            prefix_branches(A_3_B_REST),
            [f"ml16_k3_m2_l2_p0_b2_1_d2_b3p_{i}" for i in range(6)],
        ),
        254: (
            prefix_branches(A_2_M2_3),
            [f"ml16_k3_m2_l2_p1_b2_0_b3_0_d{i}" for i in range(4)],
        ),
        321: (
            pair4_branches(*PAIR_2_8),
            [f"ml16_k5_l0_p3_26e_27e_28{s}" for s in ("e", "f", "b", "n")],
        ),
    }

    open_ml15_indices = set(ml15_untried.keys()) | set(ml16_splits.keys())
    assert len(open_ml15_indices) == 36
    assert not (set(ml15_untried.keys()) & set(ml16_splits.keys()))

    # Build verified-cube set from ml15 (310 already verified across Parts 2-4)
    verified_ml15_set = {
        tuple(ml15_meta["cubes"][i])
        for i in range(346)
        if i not in open_ml15_indices
    }
    assert len(verified_ml15_set) == 310

    # Map untried cubes by exact tuple so we preserve their descriptive labels in ml16
    untried_label_by_cube = {
        tuple(ml15_meta["cubes"][i]): lbl
        for i, lbl in ml15_untried.items()
    }

    ml16_meta, ml16_split_labels = apply_refinement(
        ml15_meta,
        "p1_4_6_4_n31_primary_cnc_k0to5_ml15_meta.json",
        "p1_4_6_4_n31_primary_cnc_k0to5_ml16",
        ml16_splits,
        "ml16_split_note",
        (
            "Split all 15 Part-4 timed-out UNKNOWN leaves: k5_l0_p3_26e_27e by 4-way pair (2,8)=[65,533,708]; "
            "2 l=3 b3_0 leaves by A(4,16..21)=[601..606]; 6 l=2 b3_0/b3_1 leaves by A(2,6..8/9)=[531..533/534]; "
            "2 l=1 d2/d3 leaves by A(3,6..8)=[561..563]; 4 l=2 b2_1 d1/d2/d3 leaves by A(3,17..21)=[572..576]."
        ),
    )
    assert ml16_meta["num_cubes"] == 406, f"Expected 406 cubes in ml16, got {ml16_meta['num_cubes']}"
    (out_dir / "p1_4_6_4_n31_primary_cnc_k0to5_ml16_meta.json").write_text(
        json.dumps(ml16_meta, indent=2) + "\n", encoding="utf-8"
    )

    jobs: List[dict] = []
    open_ml16_count = 0
    for idx, c in enumerate(ml16_meta["cubes"]):
        tc = tuple(c)
        if tc in verified_ml15_set:
            continue
        open_ml16_count += 1
        if idx in ml16_split_labels:
            lbl = ml16_split_labels[idx]
        else:
            assert tc in untried_label_by_cube, f"Unexpected unlabelled open cube at ml16 idx {idx}"
            lbl = untried_label_by_cube[tc]

        # Priority & timeout scheduling:
        #   - prio 0 (tl=240s): fast symmetry collapses (b4 >= 2, b3p >= 2, d0, 28n, 28b)
        #   - prio 1 (tl=300s): untried ml15 leaves and remaining ml16 leaves
        is_fast = (
            any(lbl.endswith(f"_b4_{k}") for k in (2, 3, 4, 5, 6))
            or any(lbl.endswith(f"_b3p_{k}") for k in (2, 3, 4, 5))
            or lbl.endswith("_d0")
            or lbl.endswith("_28n")
            or lbl.endswith("_28b")
        )
        prio = 0 if is_fast else 1
        tl = 240 if is_fast else 300

        jobs.append({
            "priority": prio,
            "tag": f"p1_4_6_4_n31_primary_cnc_k0to5_{lbl}",
            "goal": "P1",
            "r": 4, "z": 6, "g": 4, "n": 31,
            "encoder_family": "primary",
            "encoder_file": "encoder.py",
            "tier_or_options": f"Option A (eb, lex_max, reversal, tot) [CnC k0to5_ml16 {lbl}, idx {idx}/406]",
            "options": p1_opts,
            "time_limit_sec": tl,
            "cube": c,
            "cnc_parent": "p1_4_6_4_n31_primary_cnc_k0to5_ml16",
            "base_cnf_path": str(base_cnf),
            "base_map_path": str(base_map),
            "base_cnf_sha256": base_sha,
        })

    assert open_ml16_count == 96, f"Expected 96 open cubes in ml16, got {open_ml16_count}"

    # Priority 2B (IMMEDIATELY AFTER P1): (4,1,5) n=32 Second (mc_encoder_p2.py T3+, root=eb, lex=XT)
    # Promotes n(4,1,5) >= 33 to TWO independent encoders!
    jobs.append({
        "priority": 10,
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
        "cnc_priority": 11,
        "cnc_fail_fast_on_unknown": False,
        "keep_base_on_complete": True,
    })

    # Priority 2A: (4,1,5) n=33 Primary (encoder.py Option A)
    # Single-shot 300s, then auto-fallback to 2-pair 16-cube CnC (tl=1200s)
    jobs.append({
        "priority": 20,
        "tag": "p2a_4_1_5_n33_primary",
        "goal": "P2A",
        "r": 4, "z": 1, "g": 5, "n": 33,
        "encoder_family": "primary",
        "encoder_file": "encoder.py",
        "tier_or_options": "Option A (eb, lex_max, reversal, tot)",
        "options": p1_opts,
        "time_limit_sec": 300,
        "followup_on_unknown": [
            {
                "priority": 21,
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
                "cnc_priority": 22,
                "cnc_fail_fast_on_unknown": False,
                "keep_base_on_complete": True,
            }
        ],
    })

    # Priority 3: J3 (1,3,8) n=26 Second (mc_encoder_walk.py T3) tail from refined7 (41/64 verified)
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
        "cube_tag_names": {"47": "i41_s3"},
        "cnc_cube_tl": 1200,
        "cnc_priority": 31,
        "cnc_fail_fast_on_unknown": False,
    })

    qinit = SRC_DIR / "queue_initial.jsonl"
    qpath = SRC_DIR / "queue.jsonl"
    content = "".join(json.dumps(j) + "\n" for j in jobs)
    qinit.write_text(content, encoding="utf-8")
    qpath.write_text(content, encoding="utf-8")
    print(
        f"Pre-generated P1 ml16 (406 cubes: 310 prior verified, 96 open queued) "
        f"base_sha={base_sha[:12]} + P2B + P2A + P3 = {len(jobs)} total jobs."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
