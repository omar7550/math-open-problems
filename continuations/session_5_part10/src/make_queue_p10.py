#!/usr/bin/env python3
"""Pre-generate Part 10 exact disjoint truth-table-verified refinement (P3 refined24)
and queue.jsonl for session_5_part10.

Strict Priorities:
  1 (prio 1-2): P3 J3 (1,3,8) n=26 Second (mc_encoder_walk.py T3)
                refined23 (670 cubes: 580 verified across 6 prior tranches, 90 open)
                -> refined24 (751 cubes: 580 verified, 171 open):
                - Queue 73 untried leaves from refined23 at prio 1 (tl=240s)
                - Pre-split the 17 Part-9 UNKNOWN-240s leaves (10 negative-tail spines by 2-level
                  exact disjoint staircase [7 children, 64 TT rows] + 7 non-n leaves by pair4
                  [4 children, 8 TT rows]) into 98 exact disjoint children at prio 2 (tl=240s)
  2 (prio 10-11): P1 (4,6,4) n=31 Primary (encoder.py Option A)
                ml22 (156 untried leaves at tl=240s)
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

LADDER: List[Tuple[str, Tuple[int, int, int]]] = [
    ("u11", (227, 618, 787)),
    ("u12", (240, 643, 788)),
    ("u13", (252, 668, 789)),
    ("u14", (263, 693, 790)),
    ("u15", (273, 718, 791)),
    ("u16", (282, 743, 792)),
    ("u17", (290, 768, 793)),
    ("v19", (298, 794, 819)),
    ("w11", (228, 619, 812)),
    ("w12", (241, 644, 813)),
]


def pair4_labeled(lbl: str, triple: Tuple[int, int, int]) -> Tuple[List[List[int]], List[str]]:
    e, f, b = triple
    return (
        [[e], [-e, f], [-e, -f, b], [-e, -f, -b]],
        [f"{lbl}e", f"{lbl}f", f"{lbl}b", f"{lbl}n"],
    )


def pair4_staircase(pairs: Sequence[Tuple[str, Tuple[int, int, int]]]) -> Tuple[List[List[int]], List[str]]:
    branches: List[List[int]] = []
    suffixes: List[str] = []
    neg_prefix: List[int] = []
    neg_lbls: List[str] = []
    for lbl, (e, f, b) in pairs:
        for lits, sfx in [([e], f"{lbl}e"), ([-e, f], f"{lbl}f"), ([-e, -f, b], f"{lbl}b")]:
            branches.append(neg_prefix + lits)
            suffixes.append("_".join(neg_lbls + [sfx]))
        neg_prefix = neg_prefix + [-e, -f, -b]
        neg_lbls.append(f"{lbl}n")
    branches.append(neg_prefix)
    suffixes.append("_".join(neg_lbls))
    return branches, suffixes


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


def build_p3_refined24(root: Path, out_dir: Path, work_dir: Path) -> Tuple[List[dict], dict]:
    p9 = root / "session_5_part9"
    m23_path = out_dir / "j3_1_3_8_n26_second_cnc_refined23_meta.json"
    m23 = json.loads(m23_path.read_text(encoding="utf-8"))
    assert m23["base_cnf_sha256"] == EXPECTED_P3_BASE
    assert m23["encoder_sha256"] == EXPECTED_ENC_WALK
    assert m23["num_cubes"] == 670

    st = json.loads((p9 / "out/p3_1_3_8_n26_merged_cover_status.json").read_text(encoding="utf-8"))
    assert st["verified_cubes"] == 580 and st["open_cubes"] == 90
    open_set = {int(item["cube_index"]) for item in st["open_list"]}

    q_tags: Dict[Tuple[int, ...], str] = {}
    for line in (p9 / "src/queue.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        j = json.loads(line)
        if j.get("goal") == "P3" and j.get("cube"):
            q_tags[tuple(int(v) for v in j["cube"])] = j["tag"]

    p9_unk: Dict[Tuple[int, ...], str] = {}
    for line in (p9 / "out/results.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r.get("tag", "").startswith("p3_") and r.get("result") == "UNKNOWN" and r.get("cube"):
            p9_unk[tuple(int(v) for v in r["cube"])] = r["tag"]

    split_specs: Dict[int, dict] = {}
    for pi in sorted(open_set):
        pc = m23["cubes"][pi]
        tc = tuple(int(v) for v in pc)
        if tc in p9_unk:
            tag = p9_unk[tc]
            pvars = {abs(x) for x in pc}
            avail = [(lbl, triple) for lbl, triple in LADDER if all(v not in pvars for v in triple)]
            if tag.endswith("n") and len(avail) >= 2:
                split_specs[pi] = {"mode": "staircase", "pairs": [avail[0], avail[1]]}
            else:
                split_specs[pi] = {"mode": "pair4", "pair": avail[0]}

    assert len(split_specs) == 17, f"Expected 17 UNKNOWN splits, got {len(split_specs)}"

    new_cubes: List[List[int]] = []
    open_entries: List[Tuple[int, str, List[int], int]] = []
    tt_checks = {}

    for pi, pc in enumerate(m23["cubes"]):
        tc = tuple(int(v) for v in pc)
        if pi in split_specs:
            sp = split_specs[pi]
            parent_tag = q_tags[tc].removeprefix("p3_1_3_8_n26_second_cnc_")
            if sp["mode"] == "staircase":
                branches, suffixes = pair4_staircase(sp["pairs"])
            else:
                lbl, triple = sp["pair"]
                branches, suffixes = pair4_labeled(lbl, triple)
            pvars = {abs(x) for x in pc}
            children = []
            for br in branches:
                for lit in br:
                    assert abs(lit) not in pvars, f"Overlap var {abs(lit)} in P3 idx {pi}"
                children.append(list(pc) + list(br))
            n_ex, rows = verify_subsplit(pc, children)
            tt_checks[str(pi)] = {"mode": sp["mode"], "children": len(children), "extra_vars": n_ex, "tt_rows": rows}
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

    assert len(new_cubes) == 751, f"Expected 751 cubes, got {len(new_cubes)}"
    assert len(open_entries) == 171, f"Expected 171 open entries, got {len(open_entries)}"

    m24 = dict(m23)
    m24["cnc_parent"] = "j3_1_3_8_n26_second_cnc_refined24"
    m24["parent_meta_file"] = m23_path.name
    m24["split_indices"] = sorted(split_specs.keys())
    m24["num_cubes"] = len(new_cubes)
    m24["cubes"] = new_cubes
    m24["exact_disjoint_partition_verified"] = True
    m24["subsplit_partition_verified"] = True
    m24["refined24_tt_checks"] = tt_checks
    m24["refined24_split_note"] = (
        "Pre-split 17 Part-9 UNKNOWN-240s leaves (10 negative-tail spines by 2-level staircase [64 TT rows], "
        "7 non-n leaves by pair4 [8 TT rows]). 751 total cubes (580 verified across 6 prior tranches + 171 open in Part 10)."
    )
    m24_path = out_dir / "j3_1_3_8_n26_second_cnc_refined24_meta.json"
    m24_path.write_text(json.dumps(m24, indent=2) + "\n", encoding="utf-8")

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
            "tier_or_options": f"T3 (walk, root=eb, lex=XT) [CnC refined24 {lbl}, idx {ni}/751]",
            "options": p3_opts,
            "time_limit_sec": 240,
            "cube": cube,
            "cnc_parent": "j3_1_3_8_n26_second_cnc_refined24",
            "base_cnf_path": str(base_cnf),
            "base_map_path": str(base_map),
            "base_cnf_sha256": EXPECTED_P3_BASE,
        })
    return jobs, m24


def build_p1_ml22_untried(root: Path, work_dir: Path) -> List[dict]:
    p9 = root / "session_5_part9"
    base_cnf = work_dir / "p1_4_6_4_n31_primary_cnc/base.cnf"
    base_map = work_dir / "p1_4_6_4_n31_primary_cnc/base_map.json"
    jobs = []
    for line in (p9 / "src/queue_initial.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        j = json.loads(line)
        if j.get("goal") == "P1":
            j["base_cnf_path"] = str(base_cnf)
            j["base_map_path"] = str(base_map)
            jobs.append(j)
    assert len(jobs) == 156, f"Expected 156 P1 ml22 jobs, got {len(jobs)}"
    return jobs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--src-dir", type=Path, required=True)
    ap.add_argument("--remote-work-dir", type=Path, required=True)
    args = ap.parse_args()

    p3_jobs, _ = build_p3_refined24(args.root, args.out_dir, args.remote_work_dir)
    p1_jobs = build_p1_ml22_untried(args.root, args.remote_work_dir)
    all_jobs = p3_jobs + p1_jobs

    tags = [j["tag"] for j in all_jobs]
    assert len(tags) == len(set(tags)), "Duplicate tags in queue!"

    content = "".join(json.dumps(j) + "\n" for j in all_jobs)
    (args.src_dir / "queue_initial.jsonl").write_text(content, encoding="utf-8")
    (args.src_dir / "queue.jsonl").write_text(content, encoding="utf-8")
    print(f"SUCCESS: Built P10 queue with {len(all_jobs)} jobs: P3(refined24)={len(p3_jobs)}, P1(ml22_untried)={len(p1_jobs)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
