#!/usr/bin/env python3
"""Compile certs/proof_manifest.json from all run logs in out/."""

from __future__ import annotations

import json
from pathlib import Path


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    out_dir = root / "out"
    entries = []
    for p in sorted(out_dir.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        if "graphs" in d:
            entries.append(
                {
                    "log_file": f"out/{p.name}",
                    "kind": "enumeration",
                    "n": d["n"],
                    "r": d["r"],
                    "z": d["z"],
                    "g": d["g"],
                    "exhausted": d["exhausted"],
                    "non_isomorphic_count": d["non_isomorphic_count"],
                    "elapsed_sec": d["elapsed_sec"],
                }
            )
        else:
            rec = {
                "log_file": f"out/{p.name}",
                "kind": "decision",
                "n": d["n"],
                "r": d["r"],
                "z": d["z"],
                "g": d["g"],
                "status": d["status"],
                "solver": d.get("solver"),
                "root_mode": d.get("root_mode"),
                "sym_break": d.get("sym_break"),
                "use_reversal": d.get("use_reversal"),
                "card_method": d.get("card_method"),
                "lex_pair_order": d.get("lex_pair_order"),
                "num_vars": d.get("num_vars"),
                "num_clauses": d.get("num_clauses"),
                "cnf_sha256": d.get("cnf_sha256"),
                "elapsed_sec": d.get("elapsed_sec"),
            }
            if d["status"] == "UNSAT":
                rec["proof_sha256"] = d.get("proof_sha256")
                rec["proof_bytes"] = d.get("proof_bytes")
                rec["drat_verified"] = d.get("drat_verified")
                rec["drat_elapsed_sec"] = d.get("drat_elapsed_sec")
                rec["drat_trim_commit"] = "2e3b2dc0ecf938addbd779d42877b6ed69d9a985"
            elif d["status"] == "SAT":
                rec["verified"] = d.get("verified")
                rec["canonical_d6"] = d.get("canonical_d6")
            entries.append(rec)

    manifest = {
        "drat_trim_repo": "https://github.com/marijnheule/drat-trim",
        "drat_trim_commit": "2e3b2dc0ecf938addbd779d42877b6ed69d9a985",
        "solvers": {"kissat": "4.0.4", "cadical": "3.1.0"},
        "runs": entries,
    }
    dst = root / "certs" / "proof_manifest.json"
    dst.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {dst} with {len(entries)} runs")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
