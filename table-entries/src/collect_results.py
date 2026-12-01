#!/usr/bin/env python3
"""Aggregate all SAT/DRAT runs, Cayley/family witnesses, and inventory into
out/summary_ledger.json and certs/proof_manifest.json.
"""

from __future__ import annotations

import argparse
import collections
import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

DRAT_TRIM_COMMIT = "2e3b2dc0ecf938addbd779d42877b6ed69d9a985"

# Three exact entries from the initial release (do not re-run; cite)
PREV_TRANCHE_EXACT = {
    (2, 3, 5): (24, "initial release + second check: explicit circulant Z_24(+-4; 1,9,17) for Exoo Thm 6 odd stated bound 24; paper LB 24 reproduced by two encoders at n=23"),
    (1, 6, 5): (26, "initial release + second check: M(6,5) + DRAT UNSAT at n=24 reproduced by two encoders (odd orders excluded by parity)"),
    (2, 3, 6): (30, "initial release + second check: Exoo Thm 6 even [e4]/circulant Z_30(+-5; 1,11,21) + DRAT UNSAT at n=27..29 reproduced by two encoders"),
}


def parity_ok(r: int, n: int) -> bool:
    return (r * n) % 2 == 0


def next_valid_n(r: int, n: int) -> int:
    return n if parity_ok(r, n) else n + 1


def encoding_sig(rec: Dict[str, Any]) -> Tuple[str, str, str, str, bool, str]:
    return (
        rec.get("encoder", "encoder.py"),
        rec.get("root_mode", "eb"),
        rec.get("sym_break", "lex_max"),
        rec.get("lex_pair_order", "row_major"),
        bool(rec.get("use_reversal", False)),
        rec.get("card_method", "tot"),
    )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root-dir", type=Path, required=True)
    args = ap.parse_args()

    root = args.root_dir
    out_dir = root / "out"
    certs_dir = root / "certs"

    inv = json.loads((out_dir / "inventory.json").read_text(encoding="utf-8"))

    # Collect all SAT/DRAT result JSONs
    runs_by_key: Dict[Tuple[int, int, int, int], List[Dict[str, Any]]] = collections.defaultdict(list)
    proof_manifest_entries: List[Dict[str, Any]] = []
    seen_proof_hashes = set()

    for p in sorted(out_dir.glob("*.json")):
        if p.name in ("inventory.json", "summary_ledger.json") or p.name.startswith("cayley_"):
            continue
        try:
            rec = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(rec, dict) or not all(k in rec for k in ("r", "z", "g", "n", "status")):
            continue
        # Skip control runs
        if p.name.startswith("ctrl_") or p.name.startswith("r1ctrl_"):
            continue
        key = (int(rec["r"]), int(rec["z"]), int(rec["g"]), int(rec["n"]))
        rec["_file"] = p.name
        runs_by_key[key].append(rec)

        if rec.get("status") == "UNSAT" and rec.get("drat_verified") is True:
            ph = (rec.get("cnf_sha256"), rec.get("proof_sha256"))
            if ph not in seen_proof_hashes:
                seen_proof_hashes.add(ph)
                proof_manifest_entries.append({
                    "file": p.name,
                    "r": key[0],
                    "z": key[1],
                    "g": key[2],
                    "n": key[3],
                    "encoder": rec.get("encoder", "encoder.py"),
                    "root_mode": rec.get("root_mode", "eb"),
                    "sym_break": rec.get("sym_break", "lex_max"),
                    "use_reversal": bool(rec.get("use_reversal", False)),
                    "card_method": rec.get("card_method", "tot"),
                    "solver": rec.get("solver", "kissat"),
                    "num_vars": rec.get("num_vars"),
                    "num_clauses": rec.get("num_clauses"),
                    "elapsed_sec": rec.get("elapsed_sec"),
                    "drat_elapsed_sec": rec.get("drat_elapsed_sec"),
                    "drat_verified": True,
                    "cnf_sha256": rec.get("cnf_sha256"),
                    "proof_sha256": rec.get("proof_sha256"),
                    "proof_bytes": rec.get("proof_bytes"),
                })

    # Collect all witness JSONs in certs/
    witnesses_by_rzg: Dict[Tuple[int, int, int], List[Dict[str, Any]]] = collections.defaultdict(list)
    for p in sorted(certs_dir.glob("*.json")):
        if p.name == "proof_manifest.json" or p.name.startswith("enum_235_"):
            continue
        obj = json.loads(p.read_text(encoding="utf-8"))
        if all(k in obj for k in ("r", "z", "g", "n")):
            witnesses_by_rzg[(int(obj["r"]), int(obj["z"]), int(obj["g"]))].append({
                "file": p.name,
                "n": int(obj["n"]),
                "construction": obj.get("construction") or obj.get("meta", {}).get("construction", ""),
            })

    # Also ingest DRAT proofs from fixed-2-factor (2,3,5)@24 check/enum JSONs
    for p in sorted(out_dir.glob("tf_235_24_*.json")):
        try:
            rec = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(rec, dict):
            continue
        if rec.get("mode") == "check":
            for item in rec.get("results", []):
                if item.get("status") == "UNSAT" and item.get("drat_verified") is True:
                    ph = (item.get("cnf_sha256"), item.get("proof_sha256"))
                    if ph not in seen_proof_hashes:
                        seen_proof_hashes.add(ph)
                        proof_manifest_entries.append({
                            "file": p.name,
                            "r": 2,
                            "z": 3,
                            "g": 5,
                            "n": 24,
                            "parts": item.get("parts"),
                            "encoder": "enum_235_2factors.py",
                            "root_mode": "fixed_2factor",
                            "sym_break": rec.get("sym_break"),
                            "use_reversal": bool(rec.get("use_reversal", False)),
                            "card_method": rec.get("card_method"),
                            "solver": "kissat 4.0.4",
                            "num_vars": item.get("num_vars"),
                            "num_clauses": item.get("num_clauses"),
                            "elapsed_sec": item.get("elapsed_sec"),
                            "drat_elapsed_sec": item.get("drat_elapsed_sec"),
                            "drat_verified": True,
                            "cnf_sha256": item.get("cnf_sha256"),
                            "proof_sha256": item.get("proof_sha256"),
                            "proof_bytes": item.get("proof_bytes"),
                        })
        elif "results" in rec:
            for item in rec.get("results", []):
                cert = item.get("final_unsat_cert") or {}
                if cert.get("status") == "UNSAT" and cert.get("drat_verified") is True:
                    ph = (cert.get("cnf_sha256"), cert.get("proof_sha256"))
                    if ph not in seen_proof_hashes:
                        seen_proof_hashes.add(ph)
                        proof_manifest_entries.append({
                            "file": p.name,
                            "r": 2,
                            "z": 3,
                            "g": 5,
                            "n": 24,
                            "parts": item.get("parts"),
                            "kind": "final_blocked_exhaustion",
                            "non_isomorphic_count": item.get("non_isomorphic_count"),
                            "blocked_clauses_count": item.get("blocked_clauses_count"),
                            "encoder": "enum_235_2factors.py",
                            "root_mode": "fixed_2factor",
                            "sym_break": item.get("sym_break"),
                            "use_reversal": bool(item.get("use_reversal", False)),
                            "card_method": item.get("card_method"),
                            "solver": "kissat 4.0.4",
                            "num_vars": item.get("num_vars"),
                            "num_clauses": (item.get("num_clauses_base") or 0) + (item.get("blocked_clauses_count") or 0),
                            "elapsed_sec": cert.get("elapsed_sec"),
                            "drat_elapsed_sec": cert.get("drat_elapsed_sec"),
                            "drat_verified": True,
                            "cnf_sha256": cert.get("cnf_sha256"),
                            "proof_sha256": cert.get("proof_sha256"),
                            "proof_bytes": cert.get("proof_bytes"),
                        })

    # Write proof_manifest.json
    proof_manifest = {
        "drat_trim_commit": DRAT_TRIM_COMMIT,
        "solver_version": "kissat 4.0.4",
        "total_verified_proofs": len(proof_manifest_entries),
        "proofs": proof_manifest_entries,
    }
    (certs_dir / "proof_manifest.json").write_text(json.dumps(proof_manifest, indent=2) + "\n", encoding="utf-8")

    # Compute outcome for every inventory entry
    ledger = []
    counts = collections.Counter()

    for e in inv:
        r, z, g = int(e["r"]), int(e["z"]), int(e["g"])
        paper_lb = int(e["paper_n"])
        paper_ub = int(e["ub"]) if e["ub"] is not None else None
        eff_lb = next_valid_n(r, paper_lb)
        # Apply Theorem 6.3 for g=4 if stronger
        if g == 4 and (r, z) != (1, 2):
            if r <= 2 * z - 2:
                eff_lb = max(eff_lb, next_valid_n(r, 3 * r + 2 * z + 2))
            else:
                eff_lb = max(eff_lb, 2 * r + 4 * z)

        # Check verified witnesses for UB improvements
        wlist = sorted(witnesses_by_rzg.get((r, z, g), []), key=lambda x: x["n"])
        best_witness = wlist[0] if wlist else None
        cur_ub = paper_ub
        ub_source = e["ub_src"]
        if best_witness is not None and (cur_ub is None or best_witness["n"] <= cur_ub):
            if cur_ub is None or best_witness["n"] < cur_ub:
                ub_source = f"witness:{best_witness['file']}"
            cur_ub = best_witness["n"]

        # Check all SAT/DRAT runs for (r, z, g)
        unsat_orders: Dict[int, List[Dict[str, Any]]] = {}
        timeout_orders: Dict[int, float] = {}
        sat_orders: List[int] = []
        total_time_sec = 0.0
        for (rr, zz, gg, nn), rlist in runs_by_key.items():
            if (rr, zz, gg) != (r, z, g):
                continue
            for rec in rlist:
                total_time_sec += float(rec.get("elapsed_sec") or 0.0)
                if rec["status"] == "UNSAT" and rec.get("drat_verified") is True:
                    unsat_orders.setdefault(nn, []).append(rec)
                elif rec["status"] == "TIMEOUT":
                    timeout_orders[nn] = timeout_orders.get(nn, 0.0) + float(rec.get("elapsed_sec") or 0.0)
                elif rec["status"] == "SAT":
                    sat_orders.append(nn)

        # Advance LB past consecutively DRAT-refuted valid orders
        cur_lb = eff_lb
        decisive_unsat_n = None
        while True:
            cur_lb = next_valid_n(r, cur_lb)
            if cur_lb in unsat_orders:
                decisive_unsat_n = cur_lb
                cur_lb = next_valid_n(r, cur_lb + 1)
            else:
                break

        decisive_encodings = 0
        if decisive_unsat_n is not None:
            decisive_encodings = len({encoding_sig(rec) for rec in unsat_orders[decisive_unsat_n]})

        # Classify outcome
        if e["table"] == 3 or e["bold"] or e.get("shaded"):
            outcome = "exact_order_count_open"
        elif (r, z, g) in PREV_TRANCHE_EXACT:
            outcome = "exact_prev_tranche"
            cur_lb = cur_ub = PREV_TRANCHE_EXACT[(r, z, g)][0]
        elif cur_ub is not None and cur_lb == cur_ub:
            if paper_ub is not None and eff_lb == paper_ub:
                outcome = "exact_from_paper_thms"
            else:
                outcome = "exact_settled"
        else:
            lb_imp = (cur_lb > eff_lb) or (eff_lb > paper_lb)
            ub_imp = (cur_ub is not None and (paper_ub is None or cur_ub < paper_ub))
            realizes_unproved_ub = (
                best_witness is not None
                and paper_ub is not None
                and best_witness["n"] == paper_ub
                and "stated without proof" in str(e.get("ub_src", ""))
            )
            if lb_imp and ub_imp:
                outcome = "improved_both"
            elif cur_lb > eff_lb:
                outcome = "improved_lb_sat"
            elif eff_lb > paper_lb:
                outcome = "improved_lb_thm63"
            elif ub_imp:
                outcome = "improved_ub"
            elif realizes_unproved_ub:
                outcome = "explicit_witness_for_stated_bound"
            else:
                outcome = "unknown"

        counts[outcome] += 1
        ledger.append({
            "table": e["table"],
            "r": r,
            "z": z,
            "g": g,
            "paper_lb": paper_lb,
            "paper_ub": paper_ub,
            "paper_ub_src": e["ub_src"],
            "eb": int(e["eb"]),
            "eff_lb_before_sat": eff_lb,
            "final_lb": cur_lb,
            "final_ub": cur_ub,
            "final_ub_src": ub_source,
            "outcome": outcome,
            "decisive_unsat_n": decisive_unsat_n,
            "decisive_encodings_count": decisive_encodings,
            "unsat_orders_verified": sorted(unsat_orders.keys()),
            "timeout_orders": {str(k): round(v, 2) for k, v in sorted(timeout_orders.items())},
            "total_sat_time_sec": round(total_time_sec, 2),
            "best_witness": best_witness,
        })

    summary = {
        "counts": dict(counts),
        "total_entries": len(ledger),
        "entries": ledger,
    }
    (out_dir / "summary_ledger.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print("Outcome counts:", dict(counts))
    print(f"Total DRAT-verified proofs in manifest: {len(proof_manifest_entries)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
