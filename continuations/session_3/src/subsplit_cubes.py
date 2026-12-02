#!/usr/bin/env python3
"""Sub-split one or more timed-out cubes of a tautological CnC partition into 4 sub-cubes
each using a fresh live non-spine pair (u, x), verify tautology of the combined refined
partition, save the refined metadata JSON, and append ONLY the new sub-cubes to queue.jsonl."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import sys
from pathlib import Path
from typing import Dict, List, Tuple

SRC_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC_DIR))
from run_tranche import verify_tautology


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def pick_next_pair(map_path: Path, cnf_path: Path, used_pairs: set[Tuple[int, int]], g: int) -> Tuple[int, int, int, int, int]:
    m = json.loads(map_path.read_text(encoding="utf-8"))
    n = int(m["n"])
    forced: set[int] = set()
    with cnf_path.open("r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("p ") or line.startswith("c "):
                continue
            toks = line.split()
            if len(toks) == 2 and toks[1] == "0":
                forced.add(abs(int(toks[0])))

    E_map: Dict[Tuple[int, int], int] = {}
    A_map: Dict[Tuple[int, int], int] = {}
    if "E" in m and isinstance(m["E"], list):
        for u, v, x in m["E"]:
            E_map[(int(u), int(v))] = int(x)
        for u, v, x in m["A"]:
            A_map[(int(u), int(v))] = int(x)
        tree_size = int(m.get("tree_size", 0))
    else:
        for k, x in m["E_vars"].items():
            u, v = map(int, k.split(","))
            E_map[(u, v)] = int(x)
        for k, x in m["A_vars"].items():
            u, v = map(int, k.split(","))
            A_map[(u, v)] = int(x)
        tree_size = int(m.get("tree_size", max(0, n - 4)))

    start_u = max(0, g - 2)
    for x in range(tree_size, n):
        for u in range(start_u, x):
            if (u, x) in used_pairs:
                continue
            e = E_map.get((u, x))
            a1 = A_map.get((u, x))
            a2 = A_map.get((x, u))
            if e and a1 and a2 and len([v for v in (e, a1, a2) if v not in forced]) == 3:
                return (u, x, e, a1, a2)
    raise RuntimeError("No fresh live non-spine pair found")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--scratch", type=Path, required=True)
    ap.add_argument("--meta", type=Path, required=True)
    ap.add_argument("--base-dir", type=Path, required=True)
    ap.add_argument("--split-indices", type=str, required=True, help="Comma-separated indices to sub-split")
    ap.add_argument("--priority", type=int, default=4)
    ap.add_argument("--tl", type=int, default=1200)
    ap.add_argument("--goal", type=str, default="H1")
    args = ap.parse_args()

    meta = json.loads(args.meta.read_text(encoding="utf-8"))
    ins = meta["instance"]
    r, z, g, n = int(ins["r"]), int(ins["z"]), int(ins["g"]), int(ins["n"])
    base_cnf = args.base_dir / "base.cnf"
    base_map = args.base_dir / "base_map.json"
    assert base_cnf.exists() and base_map.exists(), f"Missing base files in {args.base_dir}"
    sha = sha256_file(base_cnf)
    assert sha == meta["base_cnf_sha256"], f"Base CNF hash mismatch: {sha} != {meta['base_cnf_sha256']}"

    used = {(int(p["u"]), int(p["x"])) for p in meta.get("partition_meta", {}).get("pairs", [])}
    u, x, e, a1, a2 = pick_next_pair(base_map, base_cnf, used, g)
    branches = [[e], [-e, a1], [-e, -a1, a2], [-e, -a1, -a2]]
    assert verify_tautology(branches)

    split_set = {int(i.strip()) for i in args.split_indices.split(",") if i.strip()}
    refined_cubes: List[List[int]] = []
    sub_jobs = []
    cnc_parent = meta["cnc_parent"]

    opts = (
        {"root": "eb", "lex": "XT"}
        if meta["encoder_file"].startswith("mc_encoder")
        else {"root_mode": "eb", "sym_break": "lex_max", "use_reversal": True, "card_method": "tot", "lex_pair_order": "row_major"}
    )
    for idx, orig_cube in enumerate(meta["cubes"]):
        if idx not in split_set:
            refined_cubes.append(orig_cube)
        else:
            for sidx, br in enumerate(branches):
                scube = list(orig_cube) + list(br)
                refined_cubes.append(scube)
                sub_jobs.append({
                    "priority": args.priority,
                    "tag": f"{cnc_parent}_c{idx:02d}_s{sidx}",
                    "goal": args.goal,
                    "r": r, "z": z, "g": g, "n": n,
                    "encoder_family": meta["encoder_family"],
                    "encoder_file": meta["encoder_file"],
                    "tier_or_options": f"{meta['tier_or_options']} [CnC cube {idx}/{meta['num_cubes']} sub {sidx}/4]",
                    "options": opts,
                    "time_limit_sec": args.tl,
                    "cube": scube,
                    "cnc_parent": f"{cnc_parent}_refined",
                    "base_cnf_path": str(base_cnf),
                    "base_map_path": str(base_map),
                })

    assert verify_tautology(refined_cubes), "Refined partition failed tautology check!"
    refined_meta = dict(meta)
    refined_meta["cnc_parent"] = f"{cnc_parent}_refined"
    refined_meta["parent_meta_file"] = args.meta.name
    refined_meta["split_indices"] = sorted(split_set)
    refined_meta["extra_pair"] = {"u": u, "x": x, "e": e, "a_ux": a1, "a_xu": a2}
    refined_meta["num_cubes"] = len(refined_cubes)
    refined_meta["tautological_cover_verified"] = True
    refined_meta["cubes"] = refined_cubes

    out_meta = args.scratch / "out" / f"{cnc_parent}_refined_meta.json"
    out_meta.write_text(json.dumps(refined_meta, indent=2) + "\n", encoding="utf-8")

    qfile = args.scratch / "src" / "queue.jsonl"
    with qfile.open("a", encoding="utf-8") as fq:
        for sj in sub_jobs:
            fq.write(json.dumps(sj) + "\n")
    print(
        f"Verified tautology of {len(refined_cubes)} refined cubes (extra pair u={u}, x={x}; "
        f"split {sorted(split_set)}); appended {len(sub_jobs)} sub-cubes to {qfile}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
