#!/usr/bin/env python3
"""Pre-generate Part 11 exact disjoint truth-table-verified refinement (P3 refined26)
and queue.jsonl for session_5_part11.
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

EXPECTED_P3_BASE = "92c007febc138762a7eff8b7f8263c63e41cccfc35a309ba1c89bc0a8e112111"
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
    ("w13", (253, 669, 814)),
    ("w14", (264, 694, 815)),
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


def build_p3_refined26(root: Path, out_dir: Path, work_dir: Path) -> Tuple[List[dict], dict]:
    p10 = root / "session_5_part10"
    m25_path = out_dir / "j3_1_3_8_n26_second_cnc_refined25_meta.json"
    m25 = json.loads(m25_path.read_text(encoding="utf-8"))
    assert m25["base_cnf_sha256"] == EXPECTED_P3_BASE
    assert m25["encoder_sha256"] == EXPECTED_ENC_WALK
    assert m25["num_cubes"] == 859

    st = json.loads((p10 / "out/p3_1_3_8_n26_merged_cover_status.json").read_text(encoding="utf-8"))
    assert st["verified_cubes"] == 781 and st["open_cubes"] == 78
    open_set = {int(item["cube_index"]) for item in st["open_list"]}

    q_tags: Dict[Tuple[int, ...], str] = {}
    for line in (p10 / "src/queue.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        j = json.loads(line)
        if j.get("goal") == "P3" and j.get("cube"):
            q_tags[tuple(int(v) for v in j["cube"])] = j["tag"]

    p10_unk: Dict[Tuple[int, ...], str] = {}
    for line in (p10 / "out/results.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r.get("tag", "").startswith("p3_") and r.get("result") == "UNKNOWN" and r.get("cube"):
            p10_unk[tuple(int(v) for v in r["cube"])] = r["tag"]

    split_specs = {}
    for pi in sorted(open_set):
        pc = m25["cubes"][pi]
        tc = tuple(int(v) for v in pc)
        if tc not in p10_unk:
            continue
        tag = p10_unk[tc]
        pvars = {abs(int(x)) for x in pc}
        avail = [(lbl, tr) for lbl, tr in LADDER if all(v not in pvars for v in tr)]
        assert len(avail) >= 2, f"Not enough unused LADDER triples for {tag}"
        if tag.endswith("n"):
            split_specs[pi] = {"mode": "staircase", "pairs": [avail[0], avail[1]]}
        else:
            split_specs[pi] = {"mode": "pair4", "pair": avail[0]}

    assert len(split_specs) == 23, f"Expected 23 UNKNOWN leaves, got {len(split_specs)}"

    new_cubes: List[List[int]] = []
    open_entries: List[Tuple[int, str, List[int], int]] = []
    tt_checks = {}

    for pi, pc in enumerate(m25["cubes"]):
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

    m26 = dict(m25)
    m26["cnc_parent"] = "j3_1_3_8_n26_second_cnc_refined26"
    m26["parent_meta_file"] = m25_path.name
    m26["split_indices"] = sorted(split_specs.keys())
    m26["num_cubes"] = len(new_cubes)
    m26["cubes"] = new_cubes
    m26["exact_disjoint_partition_verified"] = True
    m26["subsplit_partition_verified"] = True
    m26["refined26_tt_checks"] = tt_checks
    m26["refined26_split_note"] = (
        f"Pre-split 23 Part-10 UNKNOWN-240s leaves (6 negative-tail spines by 2-level staircase [64 TT rows], "
        f"17 non-n leaves by pair4 [8 TT rows]). {len(new_cubes)} total cubes (781 verified across 7 prior tranches + {len(open_entries)} open in Part 11)."
    )
    m26_path = out_dir / "j3_1_3_8_n26_second_cnc_refined26_meta.json"
    m26_path.write_text(json.dumps(m26, indent=2) + "\n", encoding="utf-8")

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
            "tier_or_options": f"T3 (walk, root=eb, lex=XT) [CnC refined26 {lbl}, idx {ni}/{len(new_cubes)}]",
            "options": p3_opts,
            "time_limit_sec": 240,
            "cube": cube,
            "cnc_parent": "j3_1_3_8_n26_second_cnc_refined26",
            "base_cnf_path": str(base_cnf),
            "base_map_path": str(base_map),
            "base_cnf_sha256": EXPECTED_P3_BASE,
        })
    return jobs, m26


def build_p1_ml22_untried(root: Path, work_dir: Path) -> List[dict]:
    p10 = root / "session_5_part10"
    base_cnf = work_dir / "p1_4_6_4_n31_primary_cnc/base.cnf"
    base_map = work_dir / "p1_4_6_4_n31_primary_cnc/base_map.json"
    jobs = []
    for line in (p10 / "src/queue_initial.jsonl").read_text(encoding="utf-8").splitlines():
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

    p3_jobs, m26 = build_p3_refined26(args.root, args.out_dir, args.remote_work_dir)
    p1_jobs = build_p1_ml22_untried(args.root, args.remote_work_dir)
    all_jobs = p3_jobs + p1_jobs

    tags = [j["tag"] for j in all_jobs]
    assert len(tags) == len(set(tags)), "Duplicate tags in queue!"

    content = "".join(json.dumps(j) + "\n" for j in all_jobs)
    (args.src_dir / "queue_initial.jsonl").write_text(content, encoding="utf-8")
    (args.src_dir / "queue.jsonl").write_text(content, encoding="utf-8")
    print(f"SUCCESS: Built P11 queue ({m26['num_cubes']} total P3 cubes): P3(refined26)={len(p3_jobs)}, P1(ml22_untried)={len(p1_jobs)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
