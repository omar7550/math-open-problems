#!/usr/bin/env python3
"""Verify every mixed-graph certificate and collection in certs/ with both
verifier.py and verify_witness_bruteforce.py, and run the verifier unit tests.
"""

from __future__ import annotations

import json
import tempfile
from pathlib import Path

from test_verifier import main as run_unit_tests
from verifier import verify_mixed_graph
from verify_witness_bruteforce import check_graph


def main() -> int:
    assert run_unit_tests() == 0
    root = Path(__file__).resolve().parent.parent
    certs_dir = root / "certs"
    checked_single = 0
    checked_collection_graphs = 0

    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        for p in sorted(certs_dir.glob("mixed_*.json")):
            meta = json.loads(p.read_text(encoding="utf-8"))
            r, z, g = int(meta["r"]), int(meta["z"]), int(meta["g"])
            if "graphs" in meta:
                keys = set()
                for idx, gr in enumerate(meta["graphs"]):
                    n = int(gr["n"])
                    edges = [(int(u), int(v)) for u, v in gr["edges"]]
                    arcs = [(int(u), int(v)) for u, v in gr["arcs"]]
                    verify_mixed_graph(n, edges, arcs, r=r, z=z, g=g, exact_girth=True)
                    tmp = td_path / f"{p.stem}_{idx}.json"
                    tmp.write_text(json.dumps(gr), encoding="utf-8")
                    check_graph(tmp, r=r, z=z, g=g)
                    if "canonical_d6" in gr:
                        keys.add(gr["canonical_d6"])
                    checked_collection_graphs += 1
                if keys:
                    assert len(keys) == len(meta["graphs"]), f"Duplicate canonical keys in {p.name}"
                print(
                    f"BOTH VERIFIERS PASS COLLECTION: {p.name} -> "
                    f"{len(meta['graphs'])} graphs, ({r},{z},{g})"
                )
            else:
                n = int(meta["n"])
                edges = [(int(u), int(v)) for u, v in meta["edges"]]
                arcs = [(int(u), int(v)) for u, v in meta["arcs"]]
                info = verify_mixed_graph(n, edges, arcs, r=r, z=z, g=g, exact_girth=True)
                check_graph(p, r=r, z=z, g=g)
                print(f"BOTH VERIFIERS PASS: {p.name} -> n={n}, ({r},{z},{g}), girth={info['girth']}")
                checked_single += 1

    assert checked_single >= 6
    print(
        f"ALL VERIFIED: {checked_single} single-graph certificates and "
        f"{checked_collection_graphs} collection graphs passed both verifiers."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
