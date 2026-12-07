#!/usr/bin/env python3
"""Generic exact disjoint truth-table-verified dynamic refiner for Part 7 (P2A, P3, P1).

Given the latest partition meta file and a JSON spec of {parent_idx: {"mode": ..., ...}},
produces the next meta file with exhaustive subsplit verification (hits == 1 on all 2^k rows)
and appends the new child jobs to src/queue.jsonl at the requested priority.
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple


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


def prefix_branches(vs: Sequence[int]) -> List[List[int]]:
    out: List[List[int]] = []
    for i in range(len(vs)):
        out.append([int(vs[j]) for j in range(i)] + [-int(vs[i])])
    out.append([int(v) for v in vs])
    return out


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


def build_branches(spec: Dict[str, Any]) -> Tuple[List[List[int]], List[str]]:
    mode = spec["mode"]
    if mode == "staircase":
        pairs = [(p[0], (int(p[1][0]), int(p[1][1]), int(p[1][2]))) for p in spec["pairs"]]
        return pair4_staircase(pairs)
    if mode == "pair4":
        lbl = spec["label"]
        e, f, b = [int(x) for x in spec["triple"]]
        return [[e], [-e, f], [-e, -f, b], [-e, -f, -b]], [f"{lbl}e", f"{lbl}f", f"{lbl}b", f"{lbl}n"]
    if mode == "prefix":
        lbl = spec["label"]
        vs = [int(x) for x in spec["vars"]]
        brs = prefix_branches(vs)
        return brs, [f"{lbl}_{i}" for i in range(len(brs))]
    raise ValueError(f"Unknown mode: {mode}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--scratch", type=Path, required=True)
    ap.add_argument("--goal", choices=["P2A", "P3", "P1"], required=True)
    ap.add_argument("--in-meta", type=Path, required=True)
    ap.add_argument("--out-meta", type=Path, required=True)
    ap.add_argument("--new-parent-name", type=str, required=True)
    ap.add_argument("--priority", type=int, required=True)
    ap.add_argument("--tl", type=int, required=True)
    ap.add_argument("--spec-json", type=str, required=True)
    ap.add_argument("--note", type=str, default="")
    args = ap.parse_args()

    scratch = args.scratch
    src_dir = scratch / "src"
    work_dir = scratch / "work"
    m_in = json.loads(args.in_meta.read_text(encoding="utf-8"))
    spec_map: Dict[int, Dict[str, Any]] = {int(k): v for k, v in json.loads(args.spec_json).items()}
    assert spec_map, "Empty spec-json"

    q_path = src_dir / "queue.jsonl"
    q_lines = [json.loads(l) for l in q_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    existing_tags = {x["tag"] for x in q_lines}
    tag_by_cube = {tuple(int(v) for v in x["cube"]): x["tag"] for x in q_lines if x.get("goal") == args.goal and "cube" in x}

    goal_cfg = {
        "P2A": {
            "r": 4, "z": 1, "g": 5, "n": 33,
            "encoder_family": "primary", "encoder_file": "encoder.py",
            "tier_prefix": "Option A (eb, lex_max, reversal, tot)",
            "options": {"root_mode": "eb", "sym_break": "lex_max", "use_reversal": True, "card_method": "tot"},
            "work_sub": "p2a_4_1_5_n33_primary_cnc",
            "tag_prefix": "p2a_4_1_5_n33_primary_cnc_",
        },
        "P3": {
            "r": 1, "z": 3, "g": 8, "n": 26,
            "encoder_family": "second", "encoder_file": "mc_encoder_walk.py",
            "tier_prefix": "T3 (walk, root=eb, lex=XT)",
            "options": {"root": "eb", "lex": "XT"},
            "work_sub": "p3_1_3_8_n26_second_cnc",
            "tag_prefix": "p3_1_3_8_n26_second_cnc_",
        },
        "P1": {
            "r": 4, "z": 6, "g": 4, "n": 31,
            "encoder_family": "primary", "encoder_file": "encoder.py",
            "tier_prefix": "Option A (eb, lex_max, reversal, tot)",
            "options": {"root_mode": "eb", "sym_break": "lex_max", "use_reversal": True, "card_method": "tot"},
            "work_sub": "p1_4_6_4_n31_primary_cnc",
            "tag_prefix": "p1_4_6_4_n31_primary_cnc_k0to5_",
        },
    }[args.goal]

    new_cubes: List[List[int]] = []
    new_jobs_raw: List[Tuple[int, int, str, List[int]]] = []
    tt_summary: Dict[str, Any] = {}

    for pi, pc in enumerate(m_in["cubes"]):
        if pi in spec_map:
            pvars = {abs(int(x)) for x in pc}
            spec = spec_map[pi]
            branches, suffixes = build_branches(spec)
            base_tag = spec.get("base_tag") or tag_by_cube.get(tuple(int(x) for x in pc))
            assert base_tag is not None, f"Could not resolve base tag for {args.goal} idx {pi}"
            assert base_tag.startswith(goal_cfg["tag_prefix"]), f"Unexpected prefix on {base_tag}"
            base_lbl = base_tag[len(goal_cfg["tag_prefix"]):]

            children = []
            for br in branches:
                for lit in br:
                    assert abs(int(lit)) not in pvars, f"Overlap var {abs(int(lit))} in {args.goal} idx {pi}"
                children.append([int(x) for x in pc] + [int(x) for x in br])
            n_ex, rows = verify_subsplit(pc, children)
            tt_summary[str(pi)] = {"children": len(children), "extra_vars": n_ex, "tt_rows": rows}

            for ch, sfx in zip(children, suffixes):
                ni = len(new_cubes)
                new_cubes.append(ch)
                lbl = f"{base_lbl}_{sfx}"
                # Put fast-collapsing branches first (f/b or _0/_1 before e/n)
                sub_order = 10 if lbl.endswith(("f", "b", "_0", "_1")) else (20 if lbl.endswith("e") else 30)
                new_jobs_raw.append((sub_order, ni, lbl, ch))
        else:
            new_cubes.append([int(x) for x in pc])

    m_out = dict(m_in)
    m_out["cnc_parent"] = args.new_parent_name
    m_out["parent_meta_file"] = args.in_meta.name
    m_out["split_indices"] = sorted(spec_map.keys())
    m_out["num_cubes"] = len(new_cubes)
    m_out["cubes"] = new_cubes
    m_out["exact_disjoint_partition_verified"] = True
    m_out["subsplit_partition_verified"] = True
    m_out["last_tt_checks"] = tt_summary
    if args.note:
        m_out["last_split_note"] = args.note

    args.out_meta.write_text(json.dumps(m_out, indent=2) + "\n", encoding="utf-8")

    new_jobs_raw.sort(key=lambda x: (x[0], x[1]))
    base_cnf = work_dir / goal_cfg["work_sub"] / "base.cnf"
    base_map = work_dir / goal_cfg["work_sub"] / "base_map.json"
    appended = 0
    with q_path.open("a", encoding="utf-8") as f:
        for _, ni, lbl, cube in new_jobs_raw:
            tag = f"{goal_cfg['tag_prefix']}{lbl}"
            assert tag not in existing_tags, f"Duplicate tag {tag}"
            existing_tags.add(tag)
            job = {
                "priority": args.priority,
                "tag": tag,
                "goal": args.goal,
                "r": goal_cfg["r"],
                "z": goal_cfg["z"],
                "g": goal_cfg["g"],
                "n": goal_cfg["n"],
                "encoder_family": goal_cfg["encoder_family"],
                "encoder_file": goal_cfg["encoder_file"],
                "tier_or_options": f"{goal_cfg['tier_prefix']} [CnC {args.new_parent_name} {lbl}, idx {ni}/{len(new_cubes)}]",
                "options": goal_cfg["options"],
                "time_limit_sec": args.tl,
                "cube": cube,
                "cnc_parent": args.new_parent_name,
                "base_cnf_path": str(base_cnf),
                "base_map_path": str(base_map),
                "base_cnf_sha256": m_in["base_cnf_sha256"],
            }
            f.write(json.dumps(job) + "\n")
            appended += 1

    print(
        f"SUCCESS {args.goal}: {args.in_meta.name} ({len(m_in['cubes'])}) -> "
        f"{args.out_meta.name} ({len(new_cubes)}), appended {appended} jobs at prio {args.priority} (tl={args.tl}s)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
