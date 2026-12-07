#!/usr/bin/env python3
"""Re-generate verified base CNF for a CnC meta JSON and append remaining
unverified cubes to queue.jsonl without restarting the running driver."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--scratch", type=Path, required=True)
    ap.add_argument("--meta", type=Path, required=True)
    ap.add_argument("--indices", type=str, required=True, help="Comma-separated cube indices to enqueue")
    ap.add_argument("--priority", type=int, default=5)
    ap.add_argument("--tl", type=int, default=1800)
    ap.add_argument("--suffix", type=str, default="r2")
    ap.add_argument("--goal", type=str, default="H1")
    args = ap.parse_args()

    meta = json.loads(args.meta.read_text(encoding="utf-8"))
    ins = meta["instance"]
    r, z, g, n = int(ins["r"]), int(ins["z"]), int(ins["g"]), int(ins["n"])
    enc_file = meta["encoder_file"]
    cnc_parent = meta["cnc_parent"]
    work_dir = args.scratch / "work" / f"{cnc_parent}_finish_{args.suffix}"
    work_dir.mkdir(parents=True, exist_ok=True)
    base_cnf = work_dir / "base.cnf"
    base_map = work_dir / "base_map.json"

    if not base_cnf.exists():
        cmd = [
            sys.executable, str(args.scratch / "src" / enc_file),
            "--n", str(n), "--r", str(r), "--z", str(z), "--g", str(g),
            "--root", "eb", "--lex", "XT",
            "--out", str(base_cnf), "--map", str(base_map),
        ]
        subprocess.run(cmd, check=True)
    sha = sha256_file(base_cnf)
    assert sha == meta["base_cnf_sha256"], f"Base CNF hash mismatch: {sha} != {meta['base_cnf_sha256']}"

    indices = [int(x.strip()) for x in args.indices.split(",") if x.strip()]
    qfile = args.scratch / "src" / "queue.jsonl"
    added = 0
    with qfile.open("a", encoding="utf-8") as fq:
        for idx in indices:
            cube = meta["cubes"][idx]
            job = {
                "priority": args.priority,
                "tag": f"{cnc_parent}_c{idx:02d}_{args.suffix}",
                "goal": args.goal,
                "r": r, "z": z, "g": g, "n": n,
                "encoder_family": meta["encoder_family"],
                "encoder_file": enc_file,
                "tier_or_options": f"{meta['tier_or_options']} [CnC cube {idx}/{meta['num_cubes']}]",
                "options": {"root": "eb", "lex": "XT"},
                "time_limit_sec": args.tl,
                "cube": cube,
                "cnc_parent": f"{cnc_parent}_{args.suffix}",
                "base_cnf_path": str(base_cnf),
                "base_map_path": str(base_map),
            }
            fq.write(json.dumps(job) + "\n")
            added += 1
    print(f"Verified base_sha={sha[:12]} and appended {added} cubes ({indices}) to {qfile}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
