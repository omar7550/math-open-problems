#!/usr/bin/env python3
"""Exact disjoint truth-table-verified refinement refined4 -> refined5 for P2B (4,1,5) n=32 second encoder.
Splits the 2 UNKNOWN-360s leaves in refined4:
  - idx 45 (c15_5n_6n_7e_x30n_x31e_u3x30n): 2-level staircase u4x30 (4,30) + u3x31 (3,31) -> 7 children (64 TT rows)
  - idx 84 (c15_5n_6n_7n_8n_x30e):          2-level staircase u3x30 (3,30) + u4x30 (4,30) -> 7 children (64 TT rows)
Appends the 14 new child cubes to src/queue.jsonl at priority 0.
"""
from __future__ import annotations
import itertools, json
from pathlib import Path

P6 = Path.home() / ".cache/mixedcage6-p6-scratch"
OUT = P6 / "out"
SRC = P6 / "src"
WORK = P6 / "work"

EXPECTED_P2B_BASE = "4731b485cb8b621f66ee4e17da4c141f24d0b7aa50c804a6cd9b3be15d864d2e"
P2B_U3X30 = (117, 619, 1430)   # (3, 30)
P2B_U4X30 = (144, 650, 1431)   # (4, 30)
P2B_U3X31 = (118, 620, 1461)   # (3, 31)

def pair4_staircase(pairs):
    branches, suffixes, neg_prefix, lbl_prefix = [], [], [], []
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

def verify_subsplit(parent, children):
    pset = set(parent)
    pvars = {abs(x) for x in pset}
    for ch in children:
        assert pset.issubset(set(ch)), "Child does not extend parent"
    extra_vars = sorted({abs(l) for ch in children for l in ch if abs(l) not in pvars})
    assert len(extra_vars) <= 16
    eparts = [set(ch) - pset for ch in children]
    rows = 1 << len(extra_vars)
    for bits in itertools.product((False, True), repeat=len(extra_vars)):
        asgn = {v if b else -v for v, b in zip(extra_vars, bits)}
        hits = sum(1 for ep in eparts if ep.issubset(asgn))
        assert hits == 1, f"Subsplit exact partition failed: hits={hits}"
    return len(extra_vars), rows

def main():
    m4_path = OUT / "p2b_4_1_5_n32_second_cnc_refined4_meta.json"
    m4 = json.loads(m4_path.read_text(encoding="utf-8"))
    assert m4["base_cnf_sha256"] == EXPECTED_P2B_BASE
    assert len(m4["cubes"]) == 94

    # Verify target cubes match expected tags from queue.jsonl
    q_lines = [json.loads(l) for l in (SRC / "queue.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    tag_by_cube = {tuple(x["cube"]): x["tag"] for x in q_lines if x.get("goal") == "P2B" and "cube" in x}
    assert tag_by_cube[tuple(m4["cubes"][45])] == "p2b_4_1_5_n32_second_cnc_c15_5n_6n_7e_x30n_x31e_u3x30n"
    assert tag_by_cube[tuple(m4["cubes"][84])] == "p2b_4_1_5_n32_second_cnc_c15_5n_6n_7n_8n_x30e"

    br45, suf45 = pair4_staircase([("u4x30", P2B_U4X30), ("u3x31", P2B_U3X31)])
    br84, suf84 = pair4_staircase([("u3x30", P2B_U3X30), ("u4x30", P2B_U4X30)])

    split_specs = {
        45: (br45, [f"c15_5n_6n_7e_x30n_x31e_u3x30n_{s}" for s in suf45]),
        84: (br84, [f"c15_5n_6n_7n_8n_x30e_{s}" for s in suf84]),
    }

    new_cubes = []
    new_jobs_raw = []
    tt_summary = {}

    for pi, pc in enumerate(m4["cubes"]):
        if pi in split_specs:
            pvars = {abs(x) for x in pc}
            branches, labels = split_specs[pi]
            children = []
            for br in branches:
                for lit in br:
                    assert abs(lit) not in pvars, f"Overlap var {abs(lit)} in idx {pi}"
                children.append(list(pc) + list(br))
            n_ex, rows = verify_subsplit(pc, children)
            tt_summary[str(pi)] = {"children": len(children), "extra_vars": n_ex, "tt_rows": rows}
            for ch, lbl in zip(children, labels):
                ni = len(new_cubes)
                new_cubes.append(ch)
                sub_order = 10 if (lbl.endswith("f") or lbl.endswith("b")) else (20 if lbl.endswith("e") else 30)
                new_jobs_raw.append((sub_order, ni, lbl, ch))
        else:
            new_cubes.append(list(pc))

    assert len(new_cubes) == 106
    assert len(new_jobs_raw) == 14

    m5 = dict(m4)
    m5["cnc_parent"] = "p2b_4_1_5_n32_second_cnc_refined5"
    m5["parent_meta_file"] = m4_path.name
    m5["split_indices"] = sorted(split_specs.keys())
    m5["num_cubes"] = len(new_cubes)
    m5["cubes"] = new_cubes
    m5["exact_disjoint_partition_verified"] = True
    m5["subsplit_partition_verified"] = True
    m5["refined5_tt_checks"] = tt_summary
    m5["refined5_split_note"] = (
        "Split 2 UNKNOWN-360s leaves from refined4: "
        "idx 45 (c15_5n_6n_7e_x30n_x31e_u3x30n) by 2-level staircase (4,30)+(3,31) [7 children, 64 TT rows]; "
        "idx 84 (c15_5n_6n_7n_8n_x30e) by 2-level staircase (3,30)+(4,30) [7 children, 64 TT rows]. "
        "106 total cubes."
    )
    m5_path = OUT / "p2b_4_1_5_n32_second_cnc_refined5_meta.json"
    m5_path.write_text(json.dumps(m5, indent=2) + "\n", encoding="utf-8")

    new_jobs_raw.sort(key=lambda x: (x[0], x[1]))
    base_cnf = WORK / "p2b_4_1_5_n32_second_cnc/base.cnf"
    base_map = WORK / "p2b_4_1_5_n32_second_cnc/base_map.json"
    existing_tags = {x["tag"] for x in q_lines}
    appended = 0
    with (SRC / "queue.jsonl").open("a", encoding="utf-8") as f:
        for _, ni, lbl, cube in new_jobs_raw:
            tag = f"p2b_4_1_5_n32_second_cnc_{lbl}"
            assert tag not in existing_tags, f"Duplicate tag {tag}"
            job = {
                "priority": 0,
                "tag": tag,
                "goal": "P2B",
                "r": 4, "z": 1, "g": 5, "n": 32,
                "encoder_family": "second",
                "encoder_file": "mc_encoder_p2.py",
                "tier_or_options": f"T3+ (p2, root=eb, lex=XT) [CnC refined5 {lbl}, idx {ni}/106]",
                "options": {"root": "eb", "lex": "XT"},
                "time_limit_sec": 360,
                "cube": cube,
                "cnc_parent": "p2b_4_1_5_n32_second_cnc_refined5",
                "base_cnf_path": str(base_cnf),
                "base_map_path": str(base_map),
                "base_cnf_sha256": EXPECTED_P2B_BASE,
            }
            f.write(json.dumps(job) + "\n")
            appended += 1
    print(f"Wrote {m5_path.name} (106 cubes) and appended {appended} priority-0 P2B jobs to queue.jsonl")

if __name__ == "__main__":
    main()
