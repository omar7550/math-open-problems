#!/usr/bin/env python3
"""Pre-generate Part 13 exact disjoint truth-table-verified refinement (P3 refined30)
and queue.jsonl for session_5_part13 (final 4 P3 leaves -> 25 child jobs).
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


def build_p3_refined30(root: Path, out_dir: Path, work_dir: Path) -> Tuple[List[dict], dict]:
    p12 = root / "session_5_part12"
    m29_path = out_dir / "j3_1_3_8_n26_second_cnc_refined29_meta.json"
    m29 = json.loads(m29_path.read_text(encoding="utf-8"))
    assert m29["base_cnf_sha256"] == EXPECTED_P3_BASE
    assert m29["encoder_sha256"] == EXPECTED_ENC_WALK
    assert m29["num_cubes"] == 1069

    st = json.loads((p12 / "out/p3_1_3_8_n26_merged_cover_status.json").read_text(encoding="utf-8"))
    assert st["verified_cubes"] == 1065 and st["open_cubes"] == 4
    open_set = {int(item["cube_index"]) for item in st["open_list"]}

    q_tags: Dict[Tuple[int, ...], str] = {}
    for line in (p12 / "src/queue.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        j = json.loads(line)
        if j.get("goal") == "P3" and j.get("cube"):
            q_tags[tuple(int(v) for v in j["cube"])] = j["tag"]

    split_specs = {}
    for pi in sorted(open_set):
        pc = m29["cubes"][pi]
        tc = tuple(int(v) for v in pc)
        tag = q_tags[tc]
        pvars = {abs(int(x)) for x in pc}
        avail = [(lbl, tr) for lbl, tr in LADDER if all(v not in pvars for v in tr)]
        assert len(avail) >= 2, f"Not enough unused LADDER triples for {tag}"
        if tag.endswith("n"):
            split_specs[pi] = {"mode": "staircase", "pairs": [avail[0], avail[1]]}
        else:
            split_specs[pi] = {"mode": "pair4", "pair": avail[0]}

    assert len(split_specs) == 4, f"Expected 4 open leaves, got {len(split_specs)}"

    new_cubes: List[List[int]] = []
    open_entries: List[Tuple[int, str, List[int], int]] = []
    tt_checks = {}

    for pi, pc in enumerate(m29["cubes"]):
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
                open_entries.append((ni, f"{parent_tag}_{sfx}", ch, 1))
        else:
            new_cubes.append(list(pc))

    m30 = dict(m29)
    m30["cnc_parent"] = "j3_1_3_8_n26_second_cnc_refined30"
    m30["parent_meta_file"] = m29_path.name
    m30["split_indices"] = sorted(split_specs.keys())
    m30["num_cubes"] = len(new_cubes)
    m30["cubes"] = new_cubes
    m30["exact_disjoint_partition_verified"] = True
    m30["subsplit_partition_verified"] = True
    m30["refined30_tt_checks"] = tt_checks
    m30["refined30_split_note"] = (
        f"Pre-split final 4 Part-12 UNKNOWN-240s leaves (3 negative-tail spines by 2-level w13/w14 staircase [64 TT rows], "
        f"1 u17b leaf by v19 pair4 [8 TT rows]). {len(new_cubes)} total cubes (1065 verified across 9 prior tranches + {len(open_entries)} open in Part 13)."
    )
    m30_path = out_dir / "j3_1_3_8_n26_second_cnc_refined30_meta.json"
    m30_path.write_text(json.dumps(m30, indent=2) + "\n", encoding="utf-8")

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
            "tier_or_options": f"T3 (walk, root=eb, lex=XT) [CnC refined30 {lbl}, idx {ni}/{len(new_cubes)}]",
            "options": p3_opts,
            "time_limit_sec": 360,
            "cube": cube,
            "cnc_parent": "j3_1_3_8_n26_second_cnc_refined30",
            "base_cnf_path": str(base_cnf),
            "base_map_path": str(base_map),
            "base_cnf_sha256": EXPECTED_P3_BASE,
        })
    return jobs, m30


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--src-dir", type=Path, required=True)
    ap.add_argument("--remote-work-dir", type=Path, required=True)
    args = ap.parse_args()

    p3_jobs, m30 = build_p3_refined30(args.root, args.out_dir, args.remote_work_dir)
    tags = [j["tag"] for j in p3_jobs]
    assert len(tags) == len(set(tags)), "Duplicate tags in queue!"

    content = "".join(json.dumps(j) + "\n" for j in p3_jobs)
    (args.src_dir / "queue_initial.jsonl").write_text(content, encoding="utf-8")
    (args.src_dir / "queue.jsonl").write_text(content, encoding="utf-8")
    print(f"SUCCESS: Built P13 queue ({m30['num_cubes']} total P3 cubes): P3(refined30)={len(p3_jobs)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
