#!/usr/bin/env python3
"""Pre-generate Part 8 exact disjoint truth-table-verified refinement (P3 refined16)
and queue.jsonl for session_5_part8.

Strict Priorities:
  1 (prio 1-2): P3 J3 (1,3,8) n=26 Second (mc_encoder_walk.py T3)
                refined15 (238 cubes: 191 verified across 4 prior tranches, 47 open)
                -> refined16 (250 cubes: 191 verified, 59 open):
                - Queue 43 untried leaves from refined15 at prio 1 (tl=240s)
                - Pre-split the 4 Part-7 UNKNOWN-240s leaves (119->u16, 137->u16, 186->u13, 230->u15)
                  into 16 exact disjoint children at prio 2 (tl=240s)
  2 (prio 10-11): P1 (4,6,4) n=31 Primary (encoder.py Option A)
                ml22 (665 cubes: 488 verified across Parts 2-6, 177 open: 156 untried + 21 UNKNOWN-240s)
                - Queue all 156 untried ml22 leaves (tl=240s)
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

EXPECTED_P3_BASE = "92c007febc138762a7eff8b7f8263c63e41cccfc35a309ba1c89bc0a8e112111"
EXPECTED_P1_BASE = "b4de4f704211185ae2e69cb645a289b35f57717c954d55204a717a41bd8bfdaa"
EXPECTED_ENC_WALK = "d7d463fd6fea1cab1b40ff91c166535ba7ddf927cda35014c3de5b215978dfb1"

P3_U13 = (252, 668, 789)
P3_U15 = (273, 718, 791)
P3_U16 = (282, 743, 792)


def pair4_labeled(lbl: str, triple: Tuple[int, int, int]) -> Tuple[List[List[int]], List[str]]:
    e, f, b = triple
    return (
        [[e], [-e, f], [-e, -f, b], [-e, -f, -b]],
        [f"{lbl}e", f"{lbl}f", f"{lbl}b", f"{lbl}n"],
    )


def verify_subsplit(parent: Sequence[int], children: Sequence[Sequence[int]]) -> Tuple[int, int]:
    pset = set(parent)
    pvars = {abs(x) for x in pset}
    for ch in children:
        assert pset.issubset(set(ch)), "Child does not extend parent"
    extra_vars = sorted({abs(l) for ch in children for l in ch if abs(l) not in pvars})
    assert len(extra_vars) <= 16, f"Too many extra vars: {len(extra_vars)}"
    eparts = [set(ch) - pset for ch in children]
    rows = 1 << len(extra_vars)
    for bits in itertools.product((False, True), repeat=len(extra_vars)):
        asgn = {v if b else -v for v, b in zip(extra_vars, bits)}
        hits = sum(1 for ep in eparts if ep.issubset(asgn))
        assert hits == 1, f"Subsplit exact partition failed: hits={hits}"
    return len(extra_vars), rows


def build_p3_refined16(root: Path, out_dir: Path, work_dir: Path) -> Tuple[List[dict], dict]:
    p7 = root / "session_5_part7"
    m15_path = out_dir / "j3_1_3_8_n26_second_cnc_refined15_meta.json"
    m15 = json.loads(m15_path.read_text(encoding="utf-8"))
    assert m15["base_cnf_sha256"] == EXPECTED_P3_BASE
    assert m15["encoder_sha256"] == EXPECTED_ENC_WALK
    assert m15["num_cubes"] == 238

    st = json.loads((p7 / "out/p3_1_3_8_n26_merged_cover_status.json").read_text(encoding="utf-8"))
    assert st["verified_cubes"] == 191 and st["open_cubes"] == 47
    open_set = {int(item["cube_index"]) for item in st["open_list"]}

    # Recover tags from Part 7 queue
    q_tags: Dict[Tuple[int, ...], str] = {}
    for line in (p7 / "src/queue.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        j = json.loads(line)
        if j.get("goal") == "P3" and j.get("cube"):
            q_tags[tuple(int(v) for v in j["cube"])] = j["tag"]

    # Pre-split the 4 Part-7 UNKNOWN leaves
    split_specs = {
        119: ("u16", P3_U16),
        137: ("u16", P3_U16),
        186: ("u13", P3_U13),
        230: ("u15", P3_U15),
    }
    for idx in split_specs:
        assert idx in open_set, f"Expected split idx {idx} in open_set"

    new_cubes: List[List[int]] = []
    open_entries: List[Tuple[int, str, List[int], int]] = []
    tt_checks = {}

    for pi, pc in enumerate(m15["cubes"]):
        tc = tuple(int(v) for v in pc)
        if pi in split_specs:
            lbl, triple = split_specs[pi]
            parent_tag = q_tags[tc].removeprefix("p3_1_3_8_n26_second_cnc_")
            branches, suffixes = pair4_labeled(lbl, triple)
            pvars = {abs(x) for x in pc}
            children = []
            for br in branches:
                for lit in br:
                    assert abs(lit) not in pvars, f"Overlap var {abs(lit)} in P3 idx {pi}"
                children.append(list(pc) + list(br))
            n_ex, rows = verify_subsplit(pc, children)
            tt_checks[str(pi)] = {"children": len(children), "extra_vars": n_ex, "tt_rows": rows}
            for ch, sfx in zip(children, suffixes):
                ni = len(new_cubes)
                new_cubes.append(ch)
                open_entries.append((ni, f"{parent_tag}_{sfx}", ch, 2))
        else:
            ni = len(new_cubes)
            new_cubes.append(list(pc))
            if pi in open_set:
                parent_tag = q_tags[tc].removeprefix("p3_1_3_8_n26_second_cnc_")
                open_entries.append((ni, parent_tag, list(pc), 1))

    assert len(new_cubes) == 250, f"Expected 250 cubes, got {len(new_cubes)}"
    assert len(open_entries) == 59, f"Expected 59 open entries, got {len(open_entries)}"

    m16 = dict(m15)
    m16["cnc_parent"] = "j3_1_3_8_n26_second_cnc_refined16"
    m16["parent_meta_file"] = m15_path.name
    m16["split_indices"] = sorted(split_specs.keys())
    m16["num_cubes"] = len(new_cubes)
    m16["cubes"] = new_cubes
    m16["exact_disjoint_partition_verified"] = True
    m16["subsplit_partition_verified"] = True
    m16["refined16_tt_checks"] = tt_checks
    m16["refined16_split_note"] = (
        "Pre-split 4 Part-7 UNKNOWN-240s leaves (119->u16, 137->u16, 186->u13, 230->u15) "
        "by 4-way exact disjoint pair splits (8 TT rows each). "
        "250 total cubes (191 verified across prior tranches + 59 open in Part 8)."
    )
    m16_path = out_dir / "j3_1_3_8_n26_second_cnc_refined16_meta.json"
    m16_path.write_text(json.dumps(m16, indent=2) + "\n", encoding="utf-8")

    p3_opts = {"root": "eb", "lex": "XT"}
    base_cnf = work_dir / "p3_1_3_8_n26_second_cnc/base.cnf"
    base_map = work_dir / "p3_1_3_8_n26_second_cnc/base_map.json"
    jobs = []
    for ni, lbl, cube, prio in open_entries:
        jobs.append({
            "priority": prio,
            "tag": f"p3_1_3_8_n26_second_cnc_{lbl}",
            "goal": "P3",
            "r": 1, "z": 3, "g": 8, "n": 26,
            "encoder_family": "second",
            "encoder_file": "mc_encoder_walk.py",
            "tier_or_options": f"T3 (walk, root=eb, lex=XT) [CnC refined16 {lbl}, idx {ni}/250]",
            "options": p3_opts,
            "time_limit_sec": 240,
            "cube": cube,
            "cnc_parent": "j3_1_3_8_n26_second_cnc_refined16",
            "base_cnf_path": str(base_cnf),
            "base_map_path": str(base_map),
            "base_cnf_sha256": EXPECTED_P3_BASE,
        })
    return jobs, m16


def build_p1_ml22_untried(root: Path, work_dir: Path) -> List[dict]:
    p6 = root / "session_5_part6"
    st = json.loads((p6 / "out/p1_4_6_4_n31_merged_cover_status.json").read_text(encoding="utf-8"))
    cov = st["coverage"]["p1_4_6_4_n31_primary_cnc_k0to5_ml22_meta.json"]
    assert cov["verified_cubes"] == 488 and cov["num_cubes"] == 665 and cov["open_cubes"] == 177

    p6_unk = set()
    for line in (p6 / "out/results.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r.get("goal") == "P1" and not r.get("drat_verified") and r.get("cube"):
            p6_unk.add(tuple(r["cube"]))

    q_tags: Dict[Tuple[int, ...], str] = {}
    for line in (p6 / "src/queue.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        j = json.loads(line)
        if j.get("goal") == "P1" and j.get("cube"):
            q_tags[tuple(j["cube"])] = j["tag"]

    p1_opts = {"root_mode": "eb", "sym_break": "lex_max", "use_reversal": True, "card_method": "tot"}
    base_cnf = work_dir / "p1_4_6_4_n31_primary_cnc/base.cnf"
    base_map = work_dir / "p1_4_6_4_n31_primary_cnc/base_map.json"
    jobs = []
    for item in cov["open_list"]:
        idx = int(item["cube_index"])
        cube = list(item["cube"])
        tc = tuple(cube)
        if tc in p6_unk:
            continue
        tag = q_tags[tc]
        lbl = tag.removeprefix("p1_4_6_4_n31_primary_cnc_k0to5_")
        prio = 10 if lbl.endswith(("_0", "_1", "_x2_0", "_x2_4")) else 11
        jobs.append({
            "priority": prio,
            "tag": tag,
            "goal": "P1",
            "r": 4, "z": 6, "g": 4, "n": 31,
            "encoder_family": "primary",
            "encoder_file": "encoder.py",
            "tier_or_options": f"Option A (eb, lex_max, reversal, tot) [CnC k0to5_ml22 {lbl}, idx {idx}/665]",
            "options": p1_opts,
            "time_limit_sec": 240,
            "cube": cube,
            "cnc_parent": "p1_4_6_4_n31_primary_cnc_k0to5_ml22",
            "base_cnf_path": str(base_cnf),
            "base_map_path": str(base_map),
            "base_cnf_sha256": EXPECTED_P1_BASE,
        })
    assert len(jobs) == 156, f"Expected 156 untried P1 ml22 leaves, got {len(jobs)}"
    return jobs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--src-dir", type=Path, required=True)
    ap.add_argument("--remote-work-dir", type=Path, required=True)
    args = ap.parse_args()

    p3_jobs, _ = build_p3_refined16(args.root, args.out_dir, args.remote_work_dir)
    p1_jobs = build_p1_ml22_untried(args.root, args.remote_work_dir)
    all_jobs = p3_jobs + p1_jobs

    tags = [j["tag"] for j in all_jobs]
    assert len(tags) == len(set(tags)), "Duplicate tags in queue!"

    content = "".join(json.dumps(j) + "\n" for j in all_jobs)
    (args.src_dir / "queue_initial.jsonl").write_text(content, encoding="utf-8")
    (args.src_dir / "queue.jsonl").write_text(content, encoding="utf-8")
    print(f"SUCCESS: Built P8 queue with {len(all_jobs)} jobs: P3(refined16)={len(p3_jobs)}, P1(ml22_untried)={len(p1_jobs)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
