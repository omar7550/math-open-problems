#!/usr/bin/env python3
"""Pre-generate Part 6 exact disjoint truth-table-verified refinements and queue.jsonl
for session_5_part6.

Strict Priorities:
  1A (prio 1): P2B (4,1,5) n=32 Second (mc_encoder_p2.py T3+, root=eb, lex=XT)
               refined3 (55 cubes: 43 P5-verified, 12 open) -> refined4 (94 cubes: 43 P5-verified, 51 open)
               - Re-run the 2 interrupted-DRAT UNSAT leaves (idx 18, 21) cleanly unsplit FIRST (tl=600s)
               - Keep 2 fast twins (idx 36, 48) unsplit (tl=360s)
               - Split idx 27, 39, 51 by 2-level staircase (4,30)+(3,31) (7 leaves each, 64 TT rows)
               - Split idx 30, 33, 42, 45 by 4-way pair (3,30) (4 leaves each, 8 TT rows)
               - Split idx 54 (UNKNOWN 900s) by 3-level staircase (29,30)+(29,31)+(3,30) (10 leaves, 512 TT rows)
  1B (prio 2-3): P1 (4,6,4) n=31 Primary (encoder.py Option A)
               ml18 (576 cubes: 447 P2-5 verified, 129 open) -> ml19 (600 cubes: 447 verified, 153 open)
               - Split the 6 UNKNOWN-180s leaves (idx 71, 72, 82, 83 by A(5,6..9); 104 by A(3,6..9); 132 by A(4,6..9))
               - Queue all 153 open ml19 leaves (tl=240s)
  2  (prio 10-11): P2A (4,1,5) n=33 Primary (encoder.py Option A)
               Remaining 9/16 cubes (c08..c15 + c03, tl=600s)
  3  (prio 20): P3 J3 (1,3,8) n=26 Second (mc_encoder_walk.py T3)
               Remaining 23/64 cubes from refined7 (tl=600s)
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

P5 = Path("<scratch-p5>")
P6 = Path("<scratch>")
OUT = P6 / "out"
SRC = P6 / "src"
WORK = P6 / "work"

EXPECTED_P1_BASE = "b4de4f704211185ae2e69cb645a289b35f57717c954d55204a717a41bd8bfdaa"
EXPECTED_P2B_BASE = "4731b485cb8b621f66ee4e17da4c141f24d0b7aa50c804a6cd9b3be15d864d2e"
EXPECTED_P2A_BASE = "16d0957a7711e99e7222adb507c83410785dc5f1f20f42f43bd681e9d2ac626f"
EXPECTED_ENC_PRIMARY = "5e9aa3a01de7bf89c1870f569f4e90ff59c6858eb8599adaccc34a3f46613396"
EXPECTED_ENC_P2 = "886c106e7221d839ccf5b5738c0559e419374fa452598221a172e8b60ccc1b3b"

# P2B (4,1,5) n=32 pairs: (E, A(u,v), A(v,u))
P2B_X30 = (494, 1425, 1456)    # (29, 30)
P2B_X31 = (495, 1426, 1487)    # (29, 31)
P2B_U3X30 = (117, 619, 1430)   # (3, 30)
P2B_U4X30 = (144, 650, 1431)   # (4, 30)
P2B_U3X31 = (118, 620, 1461)   # (3, 31)

# P1 (4,6,4) n=31 arc prefix axes
P1_A3_6_9 = [561, 562, 563, 564]
P1_A4_6_9 = [591, 592, 593, 594]
P1_A5_6_9 = [621, 622, 623, 624]


def prefix_branches(vs: Sequence[int]) -> List[List[int]]:
    out: List[List[int]] = []
    for i in range(len(vs)):
        out.append([int(vs[j]) for j in range(i)] + [-int(vs[i])])
    out.append([int(v) for v in vs])
    return out


def pair4_staircase(pairs: Sequence[Tuple[str, Tuple[int, int, int]]]) -> Tuple[List[List[int]], List[str]]:
    """Exact disjoint staircase over pair_4way:
    At each level (lbl, (e, f, b)), emit e, f, b branches and recurse on n=[-e, -f, -b]."""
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


def load_p5_maps():
    p5_ver = {}
    p5_nonver = {}
    with (P5 / "out/results.jsonl").open(encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            r = json.loads(line)
            if r.get("cube") is None:
                continue
            k = (r["goal"], r["base_cnf_sha256"], tuple(r["cube"]))
            if r.get("drat_verified"):
                p5_ver[k] = r
            else:
                p5_nonver[k] = r
    q_tags = {}
    with (P5 / "src/queue.jsonl").open(encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            j = json.loads(line)
            if j.get("cube") is not None:
                k = (j["goal"], j["base_cnf_sha256"], tuple(j["cube"]))
                q_tags[k] = j["tag"]
    return p5_ver, p5_nonver, q_tags


def build_p2b_refined4(p5_ver, p5_nonver, q_tags) -> Tuple[List[dict], dict]:
    m3_path = OUT / "p2b_4_1_5_n32_second_cnc_refined3_meta.json"
    m3 = json.loads(m3_path.read_text(encoding="utf-8"))
    assert m3["base_cnf_sha256"] == EXPECTED_P2B_BASE
    assert m3["encoder_sha256"] == EXPECTED_ENC_P2
    assert m3["num_cubes"] == 55

    # Verify exactly 43 verified in P5 and 12 open
    open_indices = []
    for idx, c in enumerate(m3["cubes"]):
        k = ("P2B", EXPECTED_P2B_BASE, tuple(c))
        if k not in p5_ver:
            open_indices.append(idx)
    assert open_indices == [18, 21, 27, 30, 33, 36, 39, 42, 45, 48, 51, 54], f"Unexpected P2B open: {open_indices}"

    def base_label(idx: int) -> str:
        c = m3["cubes"][idx]
        k = ("P2B", EXPECTED_P2B_BASE, tuple(c))
        tag = q_tags.get(k) or (p5_nonver[k]["tag"] if k in p5_nonver else None)
        assert tag is not None, f"Missing tag for P2B idx {idx}"
        prefix = "p2b_4_1_5_n32_second_cnc_"
        assert tag.startswith(prefix)
        return tag[len(prefix):]

    split_specs: Dict[int, Tuple[List[List[int]], List[str]]] = {}
    # 1-level 4-way on (3,30) for idx 30, 33, 42, 45
    br_1, suf_1 = pair4_staircase([("u3x30", P2B_U3X30)])
    for idx in (30, 33, 42, 45):
        bl = base_label(idx)
        split_specs[idx] = (br_1, [f"{bl}_{s}" for s in suf_1])

    # 2-level staircase on (4,30), (3,31) for idx 27, 39, 51
    br_2, suf_2 = pair4_staircase([("u4x30", P2B_U4X30), ("u3x31", P2B_U3X31)])
    for idx in (27, 39, 51):
        bl = base_label(idx)
        split_specs[idx] = (br_2, [f"{bl}_{s}" for s in suf_2])

    # 3-level staircase on (29,30), (29,31), (3,30) for idx 54 (UNKNOWN 900s)
    br_3, suf_3 = pair4_staircase([("x30", P2B_X30), ("x31", P2B_X31), ("u3x30", P2B_U3X30)])
    bl54 = base_label(54)
    split_specs[54] = (br_3, [f"{bl54}_{s}" for s in suf_3])

    new_cubes: List[List[int]] = []
    open_entries: List[Tuple[int, str, List[int], int, int]] = []  # (new_idx, lbl, cube, sub_order, tl)
    tt_rows_summary = {}

    for pi, pc in enumerate(m3["cubes"]):
        if pi in split_specs:
            pvars = {abs(x) for x in pc}
            branches, labels = split_specs[pi]
            children = []
            for br in branches:
                for lit in br:
                    assert abs(lit) not in pvars, f"Overlap var {abs(lit)} in P2B split idx {pi}"
                children.append(list(pc) + list(br))
            n_ex, rows = verify_subsplit(pc, children)
            tt_rows_summary[str(pi)] = {"children": len(children), "extra_vars": n_ex, "tt_rows": rows}
            for ch, lbl in zip(children, labels):
                ni = len(new_cubes)
                new_cubes.append(ch)
                # Fast arcs (f/b) first, edges next, all-neg last
                if lbl.endswith("f") or lbl.endswith("b"):
                    sub_order = 20
                elif lbl.endswith("e"):
                    sub_order = 30
                else:
                    sub_order = 40
                open_entries.append((ni, lbl, ch, sub_order, 360))
        else:
            ni = len(new_cubes)
            new_cubes.append(list(pc))
            if pi in (18, 21):
                # Prompt-mandated priority-1 re-run of the 2 interrupted-DRAT UNSAT leaves FIRST
                open_entries.append((ni, base_label(pi), list(pc), 0 if pi == 18 else 1, 600))
            elif pi in (36, 48):
                # Fast twins of 24 (70s)
                open_entries.append((ni, base_label(pi), list(pc), 10, 360))

    assert len(new_cubes) == 94, f"Expected 94 cubes in P2B refined4, got {len(new_cubes)}"
    assert len(open_entries) == 51, f"Expected 51 open P2B leaves, got {len(open_entries)}"

    m4 = dict(m3)
    m4["cnc_parent"] = "p2b_4_1_5_n32_second_cnc_refined4"
    m4["parent_meta_file"] = m3_path.name
    m4["split_indices"] = sorted(split_specs.keys())
    m4["num_cubes"] = len(new_cubes)
    m4["cubes"] = new_cubes
    m4["exact_disjoint_partition_verified"] = True
    m4["subsplit_partition_verified"] = True
    m4["refined4_extra_pairs"] = [
        {"u": 3, "v": 30, "label": "u3x30", "e": 117, "f": 619, "b": 1430},
        {"u": 4, "v": 30, "label": "u4x30", "e": 144, "f": 650, "b": 1431},
        {"u": 3, "v": 31, "label": "u3x31", "e": 118, "f": 620, "b": 1461},
        {"u": 29, "v": 30, "label": "x30", "e": 494, "f": 1425, "b": 1456},
        {"u": 29, "v": 31, "label": "x31", "e": 495, "f": 1426, "b": 1487},
    ]
    m4["refined4_tt_checks"] = tt_rows_summary
    m4["refined4_split_note"] = (
        "Kept idx 18, 21 (interrupted DRAT UNSAT) and idx 36, 48 (fast twins) unsplit; "
        "split idx 30, 33, 42, 45 by 4-way (3,30)=[117,619,1430]; "
        "split idx 27 (UNKNOWN 480s), 39, 51 by 2-level staircase (4,30)+(3,31); "
        "split idx 54 (UNKNOWN 900s) by 3-level staircase (29,30)+(29,31)+(3,30). "
        "94 total cubes (43 Part-5 verified + 51 Part-6 open)."
    )
    m4_path = OUT / "p2b_4_1_5_n32_second_cnc_refined4_meta.json"
    m4_path.write_text(json.dumps(m4, indent=2) + "\n", encoding="utf-8")

    # Sort open_entries by sub_order then index so idx 18 & 21 start at t=0
    open_entries.sort(key=lambda x: (x[3], x[0]))
    base_cnf = WORK / "p2b_4_1_5_n32_second_cnc/base.cnf"
    base_map = WORK / "p2b_4_1_5_n32_second_cnc/base_map.json"
    jobs = []
    for ni, lbl, cube, _, tl in open_entries:
        jobs.append({
            "priority": 1,
            "tag": f"p2b_4_1_5_n32_second_cnc_{lbl}",
            "goal": "P2B",
            "r": 4, "z": 1, "g": 5, "n": 32,
            "encoder_family": "second",
            "encoder_file": "mc_encoder_p2.py",
            "tier_or_options": f"T3+ (p2, root=eb, lex=XT) [CnC refined4 {lbl}, idx {ni}/94]",
            "options": {"root": "eb", "lex": "XT"},
            "time_limit_sec": tl,
            "cube": cube,
            "cnc_parent": "p2b_4_1_5_n32_second_cnc_refined4",
            "base_cnf_path": str(base_cnf),
            "base_map_path": str(base_map),
            "base_cnf_sha256": EXPECTED_P2B_BASE,
        })
    return jobs, m4


def build_p1_ml19(p5_ver, p5_nonver, q_tags) -> Tuple[List[dict], dict]:
    ml15 = json.loads((OUT / "p1_4_6_4_n31_primary_cnc_k0to5_ml15_meta.json").read_text(encoding="utf-8"))
    ml18_path = OUT / "p1_4_6_4_n31_primary_cnc_k0to5_ml18_meta.json"
    ml18 = json.loads(ml18_path.read_text(encoding="utf-8"))
    assert ml18["base_cnf_sha256"] == EXPECTED_P1_BASE
    assert ml18["encoder_sha256"] == EXPECTED_ENC_PRIMARY
    assert ml18["num_cubes"] == 576

    open_ml15_indices = {
        80, 81, 99, 100, 109, 110, 213, 214, 215, 222, 223, 224, 225,
        301, 302, 303, 304, 311, 312, 313, 314,
        63, 140, 141, 156, 157, 165, 166, 179, 190, 238, 239, 246, 247, 254, 321,
    }
    ver_p234 = {tuple(ml15["cubes"][i]) for i in range(346) if i not in open_ml15_indices}
    assert len(ver_p234) == 310

    # Confirm exact 447 verified (310 P2-4 + 137 P5) and 129 open (6 UNK + 123 untried)
    unk_indices = []
    untried_indices = []
    for idx, c in enumerate(ml18["cubes"]):
        tc = tuple(c)
        if tc in ver_p234:
            continue
        k = ("P1", EXPECTED_P1_BASE, tc)
        if k in p5_ver:
            continue
        if k in p5_nonver:
            unk_indices.append(idx)
        else:
            untried_indices.append(idx)
    assert unk_indices == [71, 72, 82, 83, 104, 132], f"Unexpected P1 unk: {unk_indices}"
    assert len(untried_indices) == 123, f"Expected 123 untried P1 leaves, got {len(untried_indices)}"

    def short_lbl(idx: int) -> str:
        k = ("P1", EXPECTED_P1_BASE, tuple(ml18["cubes"][idx]))
        tag = q_tags.get(k) or (p5_nonver[k]["tag"] if k in p5_nonver else None)
        assert tag is not None, f"Missing P1 tag for idx {idx}"
        prefix = "p1_4_6_4_n31_primary_cnc_k0to5_"
        assert tag.startswith(prefix)
        return tag[len(prefix):]

    # Split the 6 UNKNOWN-180s leaves into ml19
    split_specs: Dict[int, Tuple[List[List[int]], List[str]]] = {}
    for idx in (71, 72, 82, 83):
        sl = short_lbl(idx).replace("ml18_", "ml19_", 1)
        split_specs[idx] = (prefix_branches(P1_A5_6_9), [f"{sl}_e5_{i}" for i in range(5)])
    sl104 = short_lbl(104).replace("ml18_", "ml19_", 1)
    split_specs[104] = (prefix_branches(P1_A3_6_9), [f"{sl104}_e3_{i}" for i in range(5)])
    sl132 = short_lbl(132).replace("ml18_", "ml19_", 1)
    split_specs[132] = (prefix_branches(P1_A4_6_9), [f"{sl132}_e4_{i}" for i in range(5)])

    new_cubes: List[List[int]] = []
    open_entries: List[Tuple[int, str, List[int], int]] = []  # (new_idx, lbl, cube, prio)
    tt_checks = {}

    for pi, pc in enumerate(ml18["cubes"]):
        if pi in split_specs:
            pvars = {abs(x) for x in pc}
            branches, labels = split_specs[pi]
            children = []
            for br in branches:
                for lit in br:
                    assert abs(lit) not in pvars, f"Overlap var {abs(lit)} in P1 split idx {pi}"
                children.append(list(pc) + list(br))
            n_ex, rows = verify_subsplit(pc, children)
            tt_checks[str(pi)] = {"children": len(children), "extra_vars": n_ex, "tt_rows": rows}
            for ch, lbl in zip(children, labels):
                ni = len(new_cubes)
                new_cubes.append(ch)
                prio = 2 if lbl.endswith(("_0", "_1")) else 3
                open_entries.append((ni, lbl, ch, prio))
        else:
            ni = len(new_cubes)
            new_cubes.append(list(pc))
            if pi in untried_indices:
                lbl = short_lbl(pi)
                # Fast-collapse leaves (_0, _1, _x2_0, _x2_4) at prio 2, others at prio 3
                prio = 2 if lbl.endswith(("_0", "_1", "_x2_0", "_x2_4")) else 3
                open_entries.append((ni, lbl, list(pc), prio))

    assert len(new_cubes) == 600, f"Expected 600 cubes in ml19, got {len(new_cubes)}"
    assert len(open_entries) == 153, f"Expected 153 open ml19 leaves, got {len(open_entries)}"

    ml19 = dict(ml18)
    ml19["cnc_parent"] = "p1_4_6_4_n31_primary_cnc_k0to5_ml19"
    ml19["parent_meta_file"] = ml18_path.name
    ml19["split_indices"] = sorted(split_specs.keys())
    ml19["num_cubes"] = len(new_cubes)
    ml19["cubes"] = new_cubes
    ml19["exact_disjoint_partition_verified"] = True
    ml19["subsplit_partition_verified"] = True
    ml19["ml19_tt_checks"] = tt_checks
    ml19["ml19_split_note"] = (
        "Split all 6 Part-5 UNKNOWN-180s ml18 leaves: idx 71, 72, 82, 83 by A(5,6..9)=[621..624] (5-way e5_0..4); "
        "idx 104 by A(3,6..9)=[561..564] (5-way e3_0..4); idx 132 by A(4,6..9)=[591..594] (5-way e4_0..4). "
        "600 total cubes (447 verified across Parts 2-5 + 153 open in Part 6)."
    )
    ml19_path = OUT / "p1_4_6_4_n31_primary_cnc_k0to5_ml19_meta.json"
    ml19_path.write_text(json.dumps(ml19, indent=2) + "\n", encoding="utf-8")

    p1_opts = {"root_mode": "eb", "sym_break": "lex_max", "use_reversal": True, "card_method": "tot"}
    base_cnf = WORK / "p1_4_6_4_n31_primary_cnc/base.cnf"
    base_map = WORK / "p1_4_6_4_n31_primary_cnc/base_map.json"
    jobs = []
    for ni, lbl, cube, prio in open_entries:
        jobs.append({
            "priority": prio,
            "tag": f"p1_4_6_4_n31_primary_cnc_k0to5_{lbl}",
            "goal": "P1",
            "r": 4, "z": 6, "g": 4, "n": 31,
            "encoder_family": "primary",
            "encoder_file": "encoder.py",
            "tier_or_options": f"Option A (eb, lex_max, reversal, tot) [CnC k0to5_ml19 {lbl}, idx {ni}/600]",
            "options": p1_opts,
            "time_limit_sec": 240,
            "cube": cube,
            "cnc_parent": "p1_4_6_4_n31_primary_cnc_k0to5_ml19",
            "base_cnf_path": str(base_cnf),
            "base_map_path": str(base_map),
            "base_cnf_sha256": EXPECTED_P1_BASE,
        })
    return jobs, ml19


def build_p2a_and_p3(p5_ver) -> List[dict]:
    p2a = json.loads((OUT / "p2a_4_1_5_n33_primary_cnc_meta.json").read_text(encoding="utf-8"))
    assert p2a["base_cnf_sha256"] == EXPECTED_P2A_BASE
    assert p2a["num_cubes"] == 16

    p1_opts = {"root_mode": "eb", "sym_break": "lex_max", "use_reversal": True, "card_method": "tot"}
    base_cnf = WORK / "p2a_4_1_5_n33_primary_cnc/base.cnf"
    base_map = WORK / "p2a_4_1_5_n33_primary_cnc/base_map.json"

    jobs = []
    open_p2a = []
    for idx, c in enumerate(p2a["cubes"]):
        k = ("P2A", EXPECTED_P2A_BASE, tuple(c))
        if k in p5_ver:
            continue
        open_p2a.append((idx, c))
    assert [i for i, _ in open_p2a] == [3, 8, 9, 10, 11, 12, 13, 14, 15], f"Unexpected P2A open: {[i for i, _ in open_p2a]}"

    # Untried c08..c15 at prio 10, c03 (prev UNKNOWN 1200s) at prio 11
    for idx, c in open_p2a:
        prio = 11 if idx == 3 else 10
        jobs.append({
            "priority": prio,
            "tag": f"p2a_4_1_5_n33_primary_cnc_c{idx:02d}",
            "goal": "P2A",
            "r": 4, "z": 1, "g": 5, "n": 33,
            "encoder_family": "primary",
            "encoder_file": "encoder.py",
            "tier_or_options": f"Option A (eb, lex_max, reversal, tot) [CnC c{idx:02d}, idx {idx}/16]",
            "options": p1_opts,
            "time_limit_sec": 600,
            "cube": c,
            "cnc_parent": "p2a_4_1_5_n33_primary_cnc",
            "base_cnf_path": str(base_cnf),
            "base_map_path": str(base_map),
            "base_cnf_sha256": EXPECTED_P2A_BASE,
        })

    # Priority 3: J3 (1,3,8) n=26 Second (mc_encoder_walk.py T3) remaining 23/64 cubes
    j3_unverified_order = [
        47,
        26, 27, 28, 29, 35, 40,
        48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63,
    ]
    jobs.append({
        "priority": 20,
        "mode": "continue_cnc",
        "tag": "p3_1_3_8_n26_second_setup",
        "cnc_parent": "p3_1_3_8_n26_second_cnc",
        "goal": "P3",
        "encoder_family": "second",
        "partition_file": "j3_1_3_8_n26_second_cnc_refined7_meta.json",
        "only_indices": j3_unverified_order,
        "already_verified_count": 41,
        "cube_tag_names": {"47": "i41_s3"},
        "cnc_cube_tl": 600,
        "cnc_priority": 21,
        "cnc_fail_fast_on_unknown": False,
    })
    return jobs


def main() -> int:
    p5_ver, p5_nonver, q_tags = load_p5_maps()
    p2b_jobs, _ = build_p2b_refined4(p5_ver, p5_nonver, q_tags)
    p1_jobs, _ = build_p1_ml19(p5_ver, p5_nonver, q_tags)
    rest_jobs = build_p2a_and_p3(p5_ver)
    all_jobs = p2b_jobs + p1_jobs + rest_jobs

    # Verify unique tags
    tags = [j["tag"] for j in all_jobs]
    assert len(tags) == len(set(tags)), "Duplicate tags in queue!"

    content = "".join(json.dumps(j) + "\n" for j in all_jobs)
    (SRC / "queue_initial.jsonl").write_text(content, encoding="utf-8")
    (SRC / "queue.jsonl").write_text(content, encoding="utf-8")
    print(
        f"SUCCESS: Built P6 queue with {len(all_jobs)} jobs: "
        f"P2B(refined4)={len(p2b_jobs)}, P1(ml19)={len(p1_jobs)}, P2A+P3={len(rest_jobs)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
