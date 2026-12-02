#!/usr/bin/env python3
"""Construct and triple-verify explicit upper-bound graphs for closed exact values."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

SRC_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC_DIR))

import mc_graph
from verifier import load_graph, verify_mixed_graph


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build_jj25_g4(r: int, z: int) -> Tuple[int, List[Tuple[int, int]], List[Tuple[int, int]], Dict[str, Any]]:
    """Theorem 3.3 of Jajcayova & Jajcay (2025) / Theorem 2.2 of arXiv:2610.14110v1:
    bipartite (r, z, 4)-mixed graph on 2(r + 2z) vertices."""
    m = r + 2 * z
    n = 2 * m
    edges: List[Tuple[int, int]] = []
    arcs: List[Tuple[int, int]] = []
    for i in range(m):
        for a in range(r):
            u, v = i, m + ((i + a) % m)
            edges.append((min(u, v), max(u, v)))
        for a in range(r, r + z):
            arcs.append((i, m + ((i + a) % m)))
        for a in range(r + z, r + 2 * z):
            arcs.append((m + ((i + a) % m), i))
    edges.sort()
    arcs.sort()
    meta = {
        "construction": "Bipartite mixed (r,z,4)-graph on 2(r+2z) vertices",
        "source": "T. B. Jajcayova and R. Jajcay, Art Discrete Appl. Math. 8 (2025) #P3.03, Theorem 3.3 (also Theorem 2.2 of arXiv:2610.14110v1)",
        "formula": "n = 2r + 4z",
    }
    return n, edges, arcs, meta


def verify_all_three(graph_path: Path, r: int, z: int, g: int) -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    n, edges, arcs = load_graph(graph_path)
    info = verify_mixed_graph(n, edges, arcs, r=r, z=z, g=g, exact_girth=True)
    out["verifier_py"] = {"ok": True, "info": info}

    proc = subprocess.run(
        [sys.executable, str(SRC_DIR / "verify_witness_bruteforce.py"),
         str(graph_path), "--r", str(r), "--z", str(z), "--g", str(g)],
        text=True, capture_output=True, timeout=600,
    )
    out["verify_witness_bruteforce_py"] = {
        "ok": proc.returncode == 0,
        "stdout": proc.stdout.strip(),
        "stderr": proc.stderr.strip(),
        "returncode": proc.returncode,
    }

    G = json.loads(graph_path.read_text(encoding="utf-8"))
    ok, msg = mc_graph.check(G, r, z, g)
    out["mc_graph_py"] = {"ok": bool(ok), "message": msg}

    out["all_ok"] = (
        out["verifier_py"]["ok"]
        and out["verify_witness_bruteforce_py"]["ok"]
        and out["mc_graph_py"]["ok"]
    )
    assert out["all_ok"], f"Triple verification failed for {graph_path}: {out}"
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--certs-dir", type=Path, required=True)
    ap.add_argument("--out-json", type=Path, required=True)
    ap.add_argument("--jj25", action="append", default=[], help="r,z pairs to build via build_jj25_g4")
    args = ap.parse_args()

    args.certs_dir.mkdir(parents=True, exist_ok=True)
    records = []
    for spec in args.jj25:
        r_s, z_s = spec.split(",")
        r, z = int(r_s), int(z_s)
        n, edges, arcs, meta = build_jj25_g4(r, z)
        out_path = args.certs_dir / f"witness_jj25_{r}_{z}_4_n{n}.json"
        rec = {
            "r": r, "z": z, "g": 4, "n": n,
            "edges": [list(e) for e in edges],
            "arcs": [list(a) for a in arcs],
            "meta": meta,
        }
        out_path.write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
        ver = verify_all_three(out_path, r, z, 4)
        sha = sha256_file(out_path)
        records.append({
            "instance": {"r": r, "z": z, "g": 4, "n": n},
            "file": f"certs/{out_path.name}",
            "sha256": sha,
            "num_edges": len(edges),
            "num_arcs": len(arcs),
            "meta": meta,
            "verification": ver,
        })
        print(f"VERIFIED (3/3): {out_path.name} sha256={sha[:12]} edges={len(edges)} arcs={len(arcs)}")

    args.out_json.write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
