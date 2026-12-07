#!/usr/bin/env python3
"""Independent verification of the blocking clauses in blocked_final.cnf for
(2,3,5)@24 C_6^4 enumeration.

Confirms that:
  1. Every blocking clause added after the base CNF clauses mentions EVERY
     primary arc variable 1..max_arc_var exactly once (so it forbids exactly
     one complete arc assignment on C_6^4).
  2. The decoded graph of every single blocked assignment passes verifier.py
     (r=2, z=3, exact girth=5) AND has canonical nauty d6 key in the exact
     24-element cage set.
  3. Therefore the Kissat 4.0.4 + drat-trim UNSAT proof on blocked_final.cnf
     certifies that no 25th non-isomorphic (2,3,5)-mixed cage exists on C_6^4,
     with zero reliance on CaDiCaL's enumeration output or completeness.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from canon import canonical_key
from enum_235_2factors import Fixed2FactorEncoder
from verifier import verify_mixed_graph


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_run(enum_json: Path, blocked_cnf: Path) -> dict:
    data = json.loads(enum_json.read_text(encoding="utf-8"))
    rec = data["results"][0]
    parts = rec["parts"]
    z = rec["z"]
    sym_break = rec["sym_break"]
    use_reversal = rec["use_reversal"]
    card_method = rec["card_method"]

    # Reconstruct exact base encoder and confirm base clauses match prefix of blocked_final.cnf
    enc = Fixed2FactorEncoder(parts, z, sym_break=sym_break, use_reversal=use_reversal, card_method=card_method)
    assert enc.cnf.num_vars == rec["num_vars"]
    assert len(enc.cnf.clauses) == rec["num_clauses_base"]

    known_keys = {g["canonical_d6"] for g in rec["graphs"]}
    assert len(known_keys) == 24

    lines = [ln.strip() for ln in blocked_cnf.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith("c")]
    header = lines[0].split()
    assert header[0] == "p" and header[1] == "cnf"
    nvars_hdr, ncls_hdr = int(header[2]), int(header[3])
    assert nvars_hdr == enc.cnf.num_vars
    clause_lines = lines[1:]
    assert len(clause_lines) == ncls_hdr

    nbase = len(enc.cnf.clauses)
    for idx in range(nbase):
        expected = " ".join(str(x) for x in enc.cnf.clauses[idx]) + " 0"
        assert clause_lines[idx] == expected, f"Base clause mismatch at index {idx}"

    # Verify every blocking clause decodes to a valid graph in the 24-cage set
    max_v = enc.max_arc_var
    expected_vars = set(range(1, max_v + 1))
    blocked_lines = clause_lines[nbase:]
    assert len(blocked_lines) == rec["blocked_clauses_count"]

    hits_per_key = {k: 0 for k in known_keys}
    for bidx, bline in enumerate(blocked_lines):
        toks = [int(x) for x in bline.split()]
        assert toks[-1] == 0
        lits = toks[:-1]
        assert len(lits) == max_v, f"Blocking clause {bidx} has {len(lits)} != {max_v} lits"
        assert {abs(x) for x in lits} == expected_vars, f"Blocking clause {bidx} does not cover 1..{max_v}"
        # Blocking clause is NOT(assignment): lit = -v means v was TRUE in the blocked assignment!
        true_vars = {-x for x in lits if x < 0}
        arcs = enc.decode_arcs(true_vars)
        # Verify valid (2,3,5)-mixed graph and isomorphic to one of the 24 cages
        info = verify_mixed_graph(enc.n, enc.edges, arcs, r=2, z=z, g=5, exact_girth=True)
        assert info["girth"] == 5
        key = canonical_key(enc.n, enc.edges, arcs)
        assert key in known_keys, f"Blocking clause {bidx} decoded to a graph NOT in the 24-cage set!"
        hits_per_key[key] += 1

    cnf_sha = sha256_file(blocked_cnf)
    assert cnf_sha == rec["final_unsat_cert"]["cnf_sha256"], "blocked_final.cnf SHA-256 mismatch"
    assert rec["final_unsat_cert"]["drat_verified"] is True

    return {
        "enum_json": enum_json.name,
        "sym_break": sym_break,
        "use_reversal": use_reversal,
        "card_method": card_method,
        "base_clauses_verified": nbase,
        "blocking_clauses_verified": len(blocked_lines),
        "all_in_24_cage_set": True,
        "blocked_cnf_sha256": cnf_sha,
        "proof_sha256": rec["final_unsat_cert"]["proof_sha256"],
        "drat_verified": True,
        "min_blocked_per_cage": min(hits_per_key.values()),
        "max_blocked_per_cage": max(hits_per_key.values()),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--enum-json", type=Path, required=True)
    ap.add_argument("--blocked-cnf", type=Path, required=True)
    ap.add_argument("--out-json", type=Path, default=None)
    args = ap.parse_args()
    res = verify_run(args.enum_json, args.blocked_cnf)
    print(json.dumps(res, indent=2))
    if args.out_json:
        args.out_json.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
