#!/usr/bin/env python3
"""Pre-generate Part 7 exact disjoint truth-table-verified refinements and queue.jsonl
for session_5_part7.

Strict Priorities:
  1 (prio 1-2): P2A (4,1,5) n=33 Primary (encoder.py Option A)
                base (16 cubes: 7 P5-verified, 9 open) -> refined1 (22 cubes: 7 verified, 15 open)
                - Queue 8 untried cubes c08..c15 first (prio 1, tl=300s)
                - Pre-split c03 (Part 5 UNKNOWN 1200s) by 2-level staircase (29,30)+(29,31)
                  (7 leaves, 64 TT rows, prio 2, tl=300s)
  2 (prio 10-11): P3 J3 (1,3,8) n=26 Second (mc_encoder_walk.py T3)
                refined7 (64 cubes: 41 verified across prior tranches, 23 open) -> refined8 (73 cubes: 41 verified, 32 open)
                - Queue 20 untried leaves (idx 26..29, 48..63) at prio 10 (tl=300s)
                - Pre-split 3 prior UNKNOWN leaves (idx 35, 40, 47) by 4-way pair (11,18)=(227,618,787)
                  (12 leaves, 8 TT rows each, prio 11, tl=300s)
  3 (prio 20-21): P1 (4,6,4) n=31 Primary (encoder.py Option A)
                ml22 (665 cubes: 488 verified across Parts 2-6, 177 open: 156 untried + 21 UNKNOWN-240s)
                - Queue all 156 untried ml22 leaves (tl=240s, fast-collapse at prio 20, rest at prio 21)
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

EXPECTED_P2A_BASE = "16d0957a7711e99e7222adb507c83410785dc5f1f20f42f43bd681e9d2ac626f"
EXPECTED_P3_BASE = "92c007febc138762a7eff8b7f8263c63e41cccfc35a309ba1c89bc0a8e112111"
EXPECTED_P1_BASE = "b4de4f704211185ae2e69cb645a289b35f57717c954d55204a717a41bd8bfdaa"

EXPECTED_ENC_PRIMARY = "5e9aa3a01de7bf89c1870f569f4e90ff59c6858eb8599adaccc34a3f46613396"
EXPECTED_ENC_WALK = "d7d463fd6fea1cab1b40ff91c166535ba7ddf927cda35014c3de5b215978dfb1"

# P2A (4,1,5) n=33 pairs: (E, A(u,v), A(v,u))
P2A_X30 = (523, 1486, 1518)   # (29, 30)
P2A_X31 = (524, 1487, 1550)   # (29, 31)

# P3 (1,3,8) n=26 pair: (11, 18) -> (E, A(11,18), A(18,11))
P3_U11X18 = (227, 618, 787)


def pair4_staircase(pairs: Sequence[Tuple[str, Tuple[int, int, int]]]) -> Tuple[List[List[int]], List[str]]:
    branches: List[List[int]] = []
    suffixes: List[str] = []
    neg_prefix: List[int] = []
    lbl_prefix: List[str] = []
    for lbl, (e, f, b) in pairs:
        p = "_".join(lbl_prefix) + ("_" if lbl_prefix else "")
        branches.append(neg_prefix + [e])
        suffixes.append(f"{p}{lbl}e")
        branches.append(neg_prefix + [-e, f])
        suffixes.append(f"{p}{lbl}f")
        branches.append(neg_prefix + [-e, -f, b])
        suffixes.append(f"{p}{lbl}b")
        neg_prefix = neg_prefix + [-e, -f, -b]
        lbl_prefix.append(f"{lbl}n")
    branches.append(neg_prefix)
    suffixes.append("_".join(lbl_prefix))
    return branches, suffixes


def pair4_simple(triple: Tuple[int, int, int]) -> Tuple[List[List[int]], List[str]]:
    e, f, b = triple
    return (
        [[e], [-e, f], [-e, -f, b], [-e, -f, -b]],
        ["s0", "s1", "s2", "s3"],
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


def build_p2a_refined1(root: Path, out_dir: Path, work_dir: Path) -> Tuple[List[dict], dict]:
    base_meta_path = out_dir / "p2a_4_1_5_n33_primary_cnc_meta.json"
    m0 = json.loads(base_meta_path.read_text(encoding="utf-8"))
    assert m0["base_cnf_sha256"] == EXPECTED_P2A_BASE
    assert m0["encoder_sha256"] == EXPECTED_ENC_PRIMARY
    assert m0["num_cubes"] == 16

    # Confirm 7 verified in P5: indices 0,1,2,4,5,6,7
    p5_ver = set()
    for line in (root / "session_5_part5/out/results.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r.get("base_cnf_sha256") == EXPECTED_P2A_BASE and r.get("drat_verified") and r.get("cube"):
            p5_ver.add(tuple(r["cube"]))
    open_indices = [i for i, c in enumerate(m0["cubes"]) if tuple(c) not in p5_ver]
    assert open_indices == [3, 8, 9, 10, 11, 12, 13, 14, 15], f"Unexpected P2A open: {open_indices}"

    # Split idx 3 (c03, prev UNKNOWN 1200s in Part 5) by 2-level staircase (29,30)+(29,31)
    branches, suffixes = pair4_staircase([("x30", P2A_X30), ("x31", P2A_X31)])
    new_cubes: List[List[int]] = []
    open_entries: List[Tuple[int, str, List[int], int]] = []  # (idx, suffix_tag, cube, prio)
    tt_checks = {}

    for pi, pc in enumerate(m0["cubes"]):
        if pi == 3:
            pvars = {abs(x) for x in pc}
            children = []
            for br in branches:
                for lit in br:
                    assert abs(lit) not in pvars
                children.append(list(pc) + list(br))
            n_ex, rows = verify_subsplit(pc, children)
            tt_checks["3"] = {"children": len(children), "extra_vars": n_ex, "tt_rows": rows}
            for ch, sfx in zip(children, suffixes):
                ni = len(new_cubes)
                new_cubes.append(ch)
                open_entries.append((ni, f"c03_{sfx}", ch, 2))
        else:
            ni = len(new_cubes)
            new_cubes.append(list(pc))
            if pi in open_indices:
                open_entries.append((ni, f"c{pi:02d}", list(pc), 1))

    assert len(new_cubes) == 22
    assert len(open_entries) == 15

    m1 = dict(m0)
    m1["cnc_parent"] = "p2a_4_1_5_n33_primary_cnc_refined1"
    m1["parent_meta_file"] = base_meta_path.name
    m1["split_indices"] = [3]
    m1["num_cubes"] = len(new_cubes)
    m1["cubes"] = new_cubes
    m1["exact_disjoint_partition_verified"] = True
    m1["subsplit_partition_verified"] = True
    m1["refined1_tt_checks"] = tt_checks
    m1["refined1_split_note"] = (
        "Split Part-5 UNKNOWN-1200s cube c03 (idx 3) by 2-level exact disjoint staircase "
        "(29,30)=(523,1486,1518) + (29,31)=(524,1487,1550) (7 children, 64 TT rows). "
        "22 total cubes (7 verified in Part 5 + 15 open in Part 7)."
    )
    m1_path = out_dir / "p2a_4_1_5_n33_primary_cnc_refined1_meta.json"
    m1_path.write_text(json.dumps(m1, indent=2) + "\n", encoding="utf-8")

    p2a_opts = {"root_mode": "eb", "sym_break": "lex_max", "use_reversal": True, "card_method": "tot"}
    base_cnf = work_dir / "p2a_4_1_5_n33_primary_cnc/base.cnf"
    base_map = work_dir / "p2a_4_1_5_n33_primary_cnc/base_map.json"
    jobs = []
    for ni, lbl, cube, prio in open_entries:
        jobs.append({
            "priority": prio,
            "tag": f"p2a_4_1_5_n33_primary_cnc_{lbl}",
            "goal": "P2A",
            "r": 4, "z": 1, "g": 5, "n": 33,
            "encoder_family": "primary",
            "encoder_file": "encoder.py",
            "tier_or_options": f"Option A (eb, lex_max, reversal, tot) [CnC refined1 {lbl}, idx {ni}/22]",
            "options": p2a_opts,
            "time_limit_sec": 300,
            "cube": cube,
            "cnc_parent": "p2a_4_1_5_n33_primary_cnc_refined1",
            "base_cnf_path": str(base_cnf),
            "base_map_path": str(base_map),
            "base_cnf_sha256": EXPECTED_P2A_BASE,
        })
    return jobs, m1


def build_p3_refined8(root: Path, out_dir: Path, work_dir: Path) -> Tuple[List[dict], dict]:
    m7_path = out_dir / "j3_1_3_8_n26_second_cnc_refined7_meta.json"
    m7 = json.loads(m7_path.read_text(encoding="utf-8"))
    assert m7["base_cnf_sha256"] == EXPECTED_P3_BASE
    assert m7["encoder_sha256"] == EXPECTED_ENC_WALK
    assert m7["num_cubes"] == 64

    # Gather all verified cubes across session_3, session_4, session_5_part2
    ver = set()
    for tname in ("session_3", "session_4", "session_5_part2"):
        rf = root / tname / "out/results.jsonl"
        for line in rf.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("instance") == {"r": 1, "z": 3, "g": 8, "n": 26} and r.get("encoder_file") == "mc_encoder_walk.py":
                if r.get("drat_verified") and r.get("cube"):
                    ver.add(tuple(r["cube"]))
    open_indices = [i for i, c in enumerate(m7["cubes"]) if tuple(c) not in ver]
    expected_open = [26, 27, 28, 29, 35, 40, 47] + list(range(48, 64))
    assert open_indices == expected_open, f"Unexpected P3 open: {open_indices}"

    # Pre-split the 3 prior UNKNOWN cubes (idx 35, 40, 47) by 4-way pair (11,18)=(227,618,787)
    split_indices = [35, 40, 47]
    branches, suffixes = pair4_simple(P3_U11X18)
    new_cubes: List[List[int]] = []
    open_entries: List[Tuple[int, str, List[int], int]] = []
    tt_checks = {}

    for pi, pc in enumerate(m7["cubes"]):
        if pi in split_indices:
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
                open_entries.append((ni, f"r7i{pi:02d}_u11_{sfx}", ch, 11))
        else:
            ni = len(new_cubes)
            new_cubes.append(list(pc))
            if pi in open_indices:
                open_entries.append((ni, f"r7i{pi:02d}", list(pc), 10))

    assert len(new_cubes) == 73
    assert len(open_entries) == 32

    m8 = dict(m7)
    m8["cnc_parent"] = "j3_1_3_8_n26_second_cnc_refined8"
    m8["parent_meta_file"] = m7_path.name
    m8["split_indices"] = split_indices
    m8["num_cubes"] = len(new_cubes)
    m8["cubes"] = new_cubes
    m8["exact_disjoint_partition_verified"] = True
    m8["subsplit_partition_verified"] = True
    m8["refined8_tt_checks"] = tt_checks
    m8["refined8_split_note"] = (
        "Split 3 prior UNKNOWN leaves from refined7 (idx 35, 40, 47) by 4-way pair (11,18)=(227,618,787) "
        "(4 children each, 8 TT rows each). 73 total cubes (41 verified in prior tranches + 32 open in Part 7)."
    )
    m8_path = out_dir / "j3_1_3_8_n26_second_cnc_refined8_meta.json"
    m8_path.write_text(json.dumps(m8, indent=2) + "\n", encoding="utf-8")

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
            "tier_or_options": f"T3 (walk, root=eb, lex=XT) [CnC refined8 {lbl}, idx {ni}/73]",
            "options": p3_opts,
            "time_limit_sec": 300,
            "cube": cube,
            "cnc_parent": "j3_1_3_8_n26_second_cnc_refined8",
            "base_cnf_path": str(base_cnf),
            "base_map_path": str(base_map),
            "base_cnf_sha256": EXPECTED_P3_BASE,
        })
    return jobs, m8


def build_p1_ml22_untried(root: Path, out_dir: Path, work_dir: Path) -> List[dict]:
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
            continue  # hold the 21 Part-6 UNKNOWN-240s leaves for ml23 refinement if we reach P1
        tag = q_tags[tc]
        lbl = tag.removeprefix("p1_4_6_4_n31_primary_cnc_k0to5_")
        prio = 20 if lbl.endswith(("_0", "_1", "_x2_0", "_x2_4")) else 21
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
    ap.add_argument("--root", type=Path, required=True, help="Root mixed-cages-open-entries directory")
    ap.add_argument("--out-dir", type=Path, required=True, help="P7 out directory")
    ap.add_argument("--src-dir", type=Path, required=True, help="P7 src directory")
    ap.add_argument("--remote-work-dir", type=Path, required=True, help="Remote work directory for queue paths")
    args = ap.parse_args()

    p2a_jobs, _ = build_p2a_refined1(args.root, args.out_dir, args.remote_work_dir)
    p3_jobs, _ = build_p3_refined8(args.root, args.out_dir, args.remote_work_dir)
    p1_jobs = build_p1_ml22_untried(args.root, args.out_dir, args.remote_work_dir)
    all_jobs = p2a_jobs + p3_jobs + p1_jobs

    tags = [j["tag"] for j in all_jobs]
    assert len(tags) == len(set(tags)), "Duplicate tags in queue!"

    content = "".join(json.dumps(j) + "\n" for j in all_jobs)
    (args.src_dir / "queue_initial.jsonl").write_text(content, encoding="utf-8")
    (args.src_dir / "queue.jsonl").write_text(content, encoding="utf-8")
    print(
        f"SUCCESS: Built P7 queue with {len(all_jobs)} jobs: "
        f"P2A(refined1)={len(p2a_jobs)}, P3(refined8)={len(p3_jobs)}, P1(ml22_untried)={len(p1_jobs)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
