#!/usr/bin/env python3
"""Exact disjoint truth-table-verified refinement refined5 -> refined6 for P2B (4,1,5) n=32 second encoder.
Splits the 1 UNKNOWN-360s leaf in refined5:
  - idx 69 (c15_5n_6n_7n_8e_x30e_u3x30n): 2-level staircase u4x30 (4,30) + u3x31 (3,31) -> 7 children (64 TT rows)
Appends the 7 new child cubes to src/queue.jsonl at priority 0.
"""
from __future__ import annotations
import itertools, json
from pathlib import Path

P6 = Path.home() / ".cache/mixedcage6-p6-scratch"
OUT = P6 / "out"
SRC = P6 / "src"
WORK = P6 / "work"

EXPECTED_P2B_BASE = "4731b485cb8b621f66ee4e17da4c141f24d0b7aa50c804a6cd9b3be15d864d2e"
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
    m5_path = OUT / "p2b_4_1_5_n32_second_cnc_refined5_meta.json"
    m5 = json.loads(m5_path.read_text(encoding="utf-8"))
    assert m5["base_cnf_sha256"] == EXPECTED_P2B_BASE
    assert len(m5["cubes"]) == 106

    q_lines = [json.loads(l) for l in (SRC / "queue.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    tag_by_cube = {tuple(x["cube"]): x["tag"] for x in q_lines if x.get("goal") == "P2B" and "cube" in x}
    assert tag_by_cube[tuple(m5["cubes"][69])] == "p2b_4_1_5_n32_second_cnc_c15_5n_6n_7n_8e_x30e_u3x30n"

    br69, suf69 = pair4_staircase([("u4x30", P2B_U4X30), ("u3x31", P2B_U3X31)])
    split_specs = {
        69: (br69, [f"c15_5n_6n_7n_8e_x30e_u3x30n_{s}" for s in suf69]),
    }

    new_cubes = []
    new_jobs_raw = []
    tt_summary = {}

    for pi, pc in enumerate(m5["cubes"]):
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

    assert len(new_cubes) == 112
    assert len(new_jobs_raw) == 7

    m6 = dict(m5)
    m6["cnc_parent"] = "p2b_4_1_5_n32_second_cnc_refined6"
    m6["parent_meta_file"] = m5_path.name
    m6["split_indices"] = sorted(split_specs.keys())
    m6["num_cubes"] = len(new_cubes)
    m6["cubes"] = new_cubes
    m6["exact_disjoint_partition_verified"] = True
    m6["subsplit_partition_verified"] = True
    m6["refined6_tt_checks"] = tt_summary
    m6["refined6_split_note"] = (
        "Split 1 UNKNOWN-360s leaf from refined5: "
        "idx 69 (c15_5n_6n_7n_8e_x30e_u3x30n) by 2-level staircase (4,30)+(3,31) [7 children, 64 TT rows]. "
        "112 total cubes."
    )
    m6_path = OUT / "p2b_4_1_5_n32_second_cnc_refined6_meta.json"
    m6_path.write_text(json.dumps(m6, indent=2) + "\n", encoding="utf-8")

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
                "tier_or_options": f"T3+ (p2, root=eb, lex=XT) [CnC refined6 {lbl}, idx {ni}/112]",
                "options": {"root": "eb", "lex": "XT"},
                "time_limit_sec": 360,
                "cube": cube,
                "cnc_parent": "p2b_4_1_5_n32_second_cnc_refined6",
                "base_cnf_path": str(base_cnf),
                "base_map_path": str(base_map),
                "base_cnf_sha256": EXPECTED_P2B_BASE,
            }
            f.write(json.dumps(job) + "\n")
            appended += 1
    print(f"Wrote {m6_path.name} (112 cubes) and appended {appended} priority-0 P2B jobs to queue.jsonl")

if __name__ == "__main__":
    main()
