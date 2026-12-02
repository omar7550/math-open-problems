#!/usr/bin/env python3
"""Construct and triple-verify explicit (4,6,4) witness on n=32 vertices
via Jajcayova & Jajcay (2025) Theorem 3.3 bipartite construction (n = 2r + 4z = 32)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent
TRANCHE_DIR = SRC_DIR.parent
sys.path.insert(0, str(SRC_DIR))

from run_tranche import verify_graph_all_three


def build_jj25_4_6_4_n32() -> dict:
    r, z, g = 4, 6, 4
    m = r + 2 * z  # 16
    n = 2 * m      # 32
    edges = []
    arcs = []
    for i in range(m):
        for a in range(r):
            u, v = i, m + ((i + a) % m)
            edges.append([min(u, v), max(u, v)])
        for a in range(r, r + z):
            arcs.append([i, m + ((i + a) % m)])
        for a in range(r + z, r + 2 * z):
            arcs.append([m + ((i + a) % m), i])
    edges.sort()
    arcs.sort()
    return {
        "r": r,
        "z": z,
        "g": g,
        "n": n,
        "edges": edges,
        "arcs": arcs,
        "meta": {
            "construction": "Bipartite mixed (r,z,4)-graph on 2(r+2z) vertices",
            "source": "T. B. Jajcayova and R. Jajcay, Art Discrete Appl. Math. 8 (2025) #P3.03, Theorem 3.3 (also Theorem 2.2 of arXiv:2610.14110v1)",
            "formula": "n = 2r + 4z",
        },
    }


def main() -> int:
    certs_dir = TRANCHE_DIR / "certs"
    out_dir = TRANCHE_DIR / "out"
    certs_dir.mkdir(parents=True, exist_ok=True)
    out_dir.mkdir(parents=True, exist_ok=True)

    graph = build_jj25_4_6_4_n32()
    cert_path = certs_dir / "witness_4_6_4_n32.json"
    cert_path.write_text(json.dumps(graph, indent=2) + "\n", encoding="utf-8")

    res = verify_graph_all_three(cert_path, 4, 6, 4)
    verify_out = out_dir / "witness_4_6_4_n32_verify.json"
    verify_out.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(res, indent=2))
    assert res["all_ok"] is True, f"Witness verification failed: {res}"
    print(f"PASS 3/3: {cert_path.name} verified (n=32, |E|={len(graph['edges'])}, |A|={len(graph['arcs'])})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
