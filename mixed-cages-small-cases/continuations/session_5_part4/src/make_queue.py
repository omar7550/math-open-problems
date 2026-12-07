#!/usr/bin/env python3
"""Pre-generate Priority 1 (4,6,4) n=31 k0to5_ml4 -> k0to5_ml5 exact disjoint refinements
and build initial queue.jsonl for session_5_part4.

Priorities (strict order):
  1. P1 — Close (4,6,4) n=31 Primary (encoder.py Option A):
     Continue strictly from p1_4_6_4_n31_primary_cnc_k0to5_ml3_meta.json
     (verbatim base_cnf_sha256 = b4de4f704211185ae2e69cb645a289b35f57717c954d55204a717a41bd8bfdaa;
      76/98 already DRAT-verified across Part 2 + Part 3).
     - ml3 -> ml4 (102 cubes): split idx 52 (k1_m4) by l = |N^-(1) cap M1_l1|
       via A(2..5, 1) = [527, 557, 587, 617] (5-way exact disjoint prefix partition).
     - ml4 -> ml5 (132 cubes; 76 prior verified + 56 open): split the 8 cubes that already
       timed out (480s-600s UNKNOWN) in Part 3:
         * k2_m2_l2 (b=1, m=l=2): split by a = |N^-(1) cap A| via A(10..11,1)=[767,797] (3-way)
         * k2_m3_l0 (b=0, m>l):   split by a via A(10..14,1)=[767,797,827,857,887] (6-way)
         * k2_m3_l1 (b=0, m>l):   split by a via A(10..13,1)=[767,797,827,857] (5-way)
         * k2_m3_l2 (b=0, m>l):   split by a via A(10..12,1)=[767,797,827] (4-way)
         * k2_m3_l3 (b=0, m=l=3): split by p = |N^-(1) cap X_out| via A(22..23,1)=[1127,1157] (3-way)
         * k3_m2_l0 (b=0, m>l):   split by a via A(10..14,1)=[767,797,827,857,887] (6-way)
         * k3_m2_l1 (b=0, m>l):   split by a via A(10..13,1)=[767,797,827,857] (5-way)
         * k5_l0    (b=0, m=l=0): split by p = |N^-(1) cap X_out| via A(22..26,1)=[1127,1157,1187,1217,1247] (6-way)
  2. P2A — (4,1,5) n=33 Primary (encoder.py Option A):
     Standalone solve_tl = 1800 s; auto-fallback to 2-pair 16-cube CnC (solve_tl = 1200 s).
  3. P2B — (4,1,5) n=32 Second (mc_encoder_p2.py T3+, root=eb, lex=XT):
     2-pair 16-cube CnC (solve_tl = 1200 s) to promote n(4,1,5) >= 33 to two encoder families.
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

A_0_M2 = [471, 472, 473, 474]          # A(0, 6..9)
A_0_X = [487, 488, 489, 490, 491]      # A(0, 22..26)
A_M1_1 = [527, 557, 587, 617]          # A(2..5, 1)
A_A_1 = [767, 797, 827, 857, 887, 917] # A(10..15, 1)
A_X_1 = [1127, 1157, 1187, 1217, 1247] # A(22..26, 1)


def prefix_branches(vs: Sequence[int]) -> List[List[int]]:
    """Exact disjoint prefix partition over vs:
       [-v0], [v0, -v1], ..., [v0, ..., v_{m-2}, -v_{m-1}], [v0, ..., v_{m-1}]."""
    out: List[List[int]] = []
    for i in range(len(vs)):
        out.append([int(vs[j]) for j in range(i)] + [-int(vs[i])])
    out.append([int(v) for v in vs])
    return out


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
    """Apply exact disjoint sub-splits at specified parent indices, verifying every split."""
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


def describe_cube(cube: Sequence[int]) -> Tuple[int, int, int, int | None]:
    k = sum(1 for v in A_0_X if v in cube)
    m = sum(1 for v in A_0_M2 if v in cube)
    l_pres = any((v in cube or -v in cube) for v in A_M1_1)
    l = sum(1 for v in A_M1_1 if v in cube) if l_pres else None
    b = 5 - k - m
    return k, m, b, l


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--scratch", type=Path, required=True)
    args = ap.parse_args()

    S = args.scratch
    out_dir = S / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    (S / "work").mkdir(parents=True, exist_ok=True)

    # Copy prior Part 3 chain metas verbatim into out/ for self-contained inductive verification
    prior_chain = [
        "p1_4_6_4_n31_primary_cnc_k0to5_meta.json",
        "p1_4_6_4_n31_primary_cnc_k0to5_m_meta.json",
        "p1_4_6_4_n31_primary_cnc_k0to5_ml_meta.json",
        "p1_4_6_4_n31_primary_cnc_k0to5_ml2_meta.json",
        "p1_4_6_4_n31_primary_cnc_k0to5_ml3_meta.json",
    ]
    for fn in prior_chain:
        (out_dir / fn).write_text((SRC_DIR / fn).read_text(encoding="utf-8"), encoding="utf-8")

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
    nvars, nclauses = rt.encode_instance(
        "encoder.py", 31, 4, 6, 4, p1_opts, base_cnf, base_map, enc_log
    )
    base_sha = rt.sha256_file(base_cnf)
    assert base_sha == EXPECTED_BASE_SHA, f"Base CNF SHA mismatch: {base_sha} != {EXPECTED_BASE_SHA}"
    assert rt.sha256_file(SRC_DIR / "encoder.py") == EXPECTED_ENCODER_SHA

    ml3_meta = json.loads((SRC_DIR / "p1_4_6_4_n31_primary_cnc_k0to5_ml3_meta.json").read_text(encoding="utf-8"))
    assert ml3_meta["base_cnf_sha256"] == EXPECTED_BASE_SHA
    assert ml3_meta["num_cubes"] == 98

    # The 22 open indices in ml3 (exact from verified Part 3 merged cover status)
    ml3_open_indices = {47, 48, 49, 50, 51, 52, 57, 60, 61, 62, 63, 68, 69, 70, 71, 72, 75, 76, 77, 78, 79, 81}
    assert len(ml3_open_indices) == 22

    # Step ml3 -> ml4: split idx 52 (k1_m4) by l = |N^-(1) cap M1_l1| (5-way)
    assert describe_cube(ml3_meta["cubes"][52]) == (1, 4, 0, None)
    ml4_meta, _ = apply_refinement(
        ml3_meta,
        "p1_4_6_4_n31_primary_cnc_k0to5_ml3_meta.json",
        "p1_4_6_4_n31_primary_cnc_k0to5_ml4",
        {52: (prefix_branches(A_M1_1), [f"k1_m4_l{i}" for i in range(5)])},
        "ml4_split_note",
        "Split k1_m4 (idx 52) by l = |N^-(1) cap M1_l1| via A(2..5,1)=[527,557,587,617] (5-way).",
    )
    assert ml4_meta["num_cubes"] == 102
    (out_dir / "p1_4_6_4_n31_primary_cnc_k0to5_ml4_meta.json").write_text(
        json.dumps(ml4_meta, indent=2) + "\n", encoding="utf-8"
    )

    # Identify all 26 open indices in ml4 (those not matching the 76 verified cubes of ml3)
    verified_ml3_set = {tuple(ml3_meta["cubes"][i]) for i in range(98) if i not in ml3_open_indices}
    assert len(verified_ml3_set) == 76
    ml4_open: List[Tuple[int, int, int, int, int]] = []
    for idx, c in enumerate(ml4_meta["cubes"]):
        if tuple(c) not in verified_ml3_set:
            k, m, b, l = describe_cube(c)
            assert l is not None
            ml4_open.append((idx, k, m, b, l))
    assert len(ml4_open) == 26, f"Expected 26 open in ml4, got {len(ml4_open)}"

    # Step ml4 -> ml5: split the 8 cubes that already timed out (480s-600s UNKNOWN) in Part 3
    ml4_by_kml = {(k, m, l): idx for idx, k, m, b, l in ml4_open}
    ml5_splits: Dict[int, Tuple[List[List[int]], List[str]]] = {
        ml4_by_kml[(2, 2, 2)]: (
            prefix_branches(A_A_1[:2]),
            ["k2_m2_l2_a0", "k2_m2_l2_a1", "k2_m2_l2_a2p"],
        ),
        ml4_by_kml[(2, 3, 0)]: (
            prefix_branches(A_A_1[:5]),
            [f"k2_m3_l0_a{i}" for i in range(6)],
        ),
        ml4_by_kml[(2, 3, 1)]: (
            prefix_branches(A_A_1[:4]),
            [f"k2_m3_l1_a{i}" for i in range(5)],
        ),
        ml4_by_kml[(2, 3, 2)]: (
            prefix_branches(A_A_1[:3]),
            [f"k2_m3_l2_a{i}" for i in range(4)],
        ),
        ml4_by_kml[(2, 3, 3)]: (
            prefix_branches(A_X_1[:2]),
            [f"k2_m3_l3_p{i}" for i in range(3)],
        ),
        ml4_by_kml[(3, 2, 0)]: (
            prefix_branches(A_A_1[:5]),
            [f"k3_m2_l0_a{i}" for i in range(6)],
        ),
        ml4_by_kml[(3, 2, 1)]: (
            prefix_branches(A_A_1[:4]),
            [f"k3_m2_l1_a{i}" for i in range(5)],
        ),
        ml4_by_kml[(5, 0, 0)]: (
            prefix_branches(A_X_1[:5]),
            [f"k5_l0_p{i}" for i in range(6)],
        ),
    }

    ml5_meta, ml5_split_labels = apply_refinement(
        ml4_meta,
        "p1_4_6_4_n31_primary_cnc_k0to5_ml4_meta.json",
        "p1_4_6_4_n31_primary_cnc_k0to5_ml5",
        ml5_splits,
        "ml5_split_note",
        (
            "Split the 8 Part-3 timed-out cubes: 6 m>l/b=1 cubes by a=|N^-(1) cap A| (A(10..15,1)) "
            "and 2 m=l,b=0 cubes (k2_m3_l3, k5_l0) by p=|N^-(1) cap X_out| (A(22..26,1))."
        ),
    )
    assert ml5_meta["num_cubes"] == 132
    (out_dir / "p1_4_6_4_n31_primary_cnc_k0to5_ml5_meta.json").write_text(
        json.dumps(ml5_meta, indent=2) + "\n", encoding="utf-8"
    )

    jobs: List[dict] = []
    open_ml5_count = 0
    for idx, c in enumerate(ml5_meta["cubes"]):
        if tuple(c) in verified_ml3_set:
            continue
        open_ml5_count += 1
        k, m, b, l = describe_cube(c)
        assert l is not None
        lbl = ml5_split_labels.get(idx, f"k{k}_m{m}_l{l}")

        # Smart priority & timeout scheduling:
        #   - prio 0: trivial UP-UNSAT (l > m, a >= 2 on b=1/m=l, p=0 on k5) and a >= 2 reversal-dual fast kills
        #   - prio 1: never-tried ml4 cubes (k1_m3_l0..3, k1_m4_l0..4, k3_m2_l2, k4_m1_l0..1) with tl=360s
        #   - prio 2: p-splits and a in {0,1} splits with tl=480s
        is_up_trivial = (
            (l > m)
            or lbl.endswith("_a2p")
            or lbl == "k5_l0_p0"
        )
        is_high_a = any(lbl.endswith(f"_a{d}") for d in (2, 3, 4, 5))
        if is_up_trivial or is_high_a:
            prio, tl = 0, 360
        elif idx not in ml5_split_labels:
            prio, tl = 1, 360
        else:
            prio, tl = 2, 480

        jobs.append({
            "priority": prio,
            "tag": f"p1_4_6_4_n31_primary_cnc_k0to5_ml5_{lbl}",
            "goal": "P1",
            "r": 4, "z": 6, "g": 4, "n": 31,
            "encoder_family": "primary",
            "encoder_file": "encoder.py",
            "tier_or_options": f"Option A (eb, lex_max, reversal, tot) [CnC k0to5_ml5 {lbl}, idx {idx}/132]",
            "options": p1_opts,
            "time_limit_sec": tl,
            "cube": c,
            "cnc_parent": "p1_4_6_4_n31_primary_cnc_k0to5_ml5",
            "base_cnf_path": str(base_cnf),
            "base_map_path": str(base_map),
            "base_cnf_sha256": base_sha,
        })

    assert open_ml5_count == 56, f"Expected 56 open cubes in ml5, got {open_ml5_count}"

    # Priority 2A: (4,1,5) n=33 Primary (encoder.py Option A)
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

    # Priority 2B: (4,1,5) n=32 Second (mc_encoder_p2.py T3+, root=eb, lex=XT)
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
        f"Pre-generated P1 ml4 (102 cubes) -> ml5 (132 cubes: 76 prior verified, 56 open queued) "
        f"base_sha={base_sha[:12]} + P2A + P2B + P3 = {len(jobs)} total jobs."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
