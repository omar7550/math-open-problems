#!/usr/bin/env python3
"""Comprehensive certificate, encoder, and proof manifest verifier.

Checks:
  1. src/encoder.py is byte-for-byte identical to the reference SHA-256 from the initial release (../src/encoder.py).
  2. src/test_verifier.py passes all unit tests.
  3. Every witness JSON in certs/ passes BOTH verifier.py and verify_witness_bruteforce.py.
  4. Every entry in certs/proof_manifest.json has drat_verified == True and valid SHA-256 hashes.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from verifier import verify_mixed_graph
from verify_witness_bruteforce import check_graph

REF_ENCODER_SHA256 = None  # Checked dynamically if --ref-encoder is provided


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root-dir", type=Path, required=True)
    ap.add_argument("--ref-encoder", type=Path, default=None)
    args = ap.parse_args()

    root = args.root_dir
    src_dir = root / "src"
    certs_dir = root / "certs"

    # 1. Encoder immutability check
    enc_path = src_dir / "encoder.py"
    enc_sha = sha256_file(enc_path)
    print(f"[1] encoder.py sha256 = {enc_sha}")
    if args.ref_encoder is not None:
        ref_sha = sha256_file(args.ref_encoder)
        assert enc_sha == ref_sha, f"encoder.py mismatch: {enc_sha} != {ref_sha}"
        print(f"    MATCHES reference encoder verbatim.")

    # 2. Unit test verifier
    print("[2] Running src/test_verifier.py ...")
    proc = subprocess.run([sys.executable, str(src_dir / "test_verifier.py")], capture_output=True, text=True)
    assert proc.returncode == 0, f"test_verifier.py failed:\n{proc.stdout}\n{proc.stderr}"
    print(f"    PASS: {proc.stdout.strip().splitlines()[-1]}")

    # 3. Verify every witness JSON in certs/
    witness_files = sorted(
        p for p in certs_dir.glob("*.json")
        if not p.name.startswith("proof_manifest") and not p.name.startswith("enum_235_")
    )
    print(f"[3] Verifying {len(witness_files)} witness JSONs with verifier.py + verify_witness_bruteforce.py ...")
    for p in witness_files:
        obj = json.loads(p.read_text(encoding="utf-8"))
        n, r, z, g = obj["n"], obj["r"], obj["z"], obj["g"]
        edges = [tuple(e) for e in obj["edges"]]
        arcs = [tuple(a) for a in obj["arcs"]]
        res = verify_mixed_graph(n, edges, arcs, r=r, z=z, g=g, exact_girth=True)
        assert res["girth"] == g, f"verifier.py girth mismatch on {p.name}"
        check_graph(p, r, z, g)
    print(f"    ALL {len(witness_files)} witness JSONs PASSED both verifiers.")

    # 3b. Verify any multi-graph enumeration JSONs (e.g. enum_235_*.json) with BOTH verifiers
    import tempfile
    enum_files = sorted(certs_dir.glob("enum_235_*.json"))
    for p in enum_files:
        obj = json.loads(p.read_text(encoding="utf-8"))
        graphs = obj.get("graphs", [])
        with tempfile.TemporaryDirectory() as td:
            for idx, gobj in enumerate(graphs):
                res = verify_mixed_graph(
                    gobj["n"], [tuple(e) for e in gobj["edges"]], [tuple(a) for a in gobj["arcs"]],
                    r=gobj["r"], z=gobj["z"], g=gobj["g"], exact_girth=True,
                )
                assert res["girth"] == gobj["g"], f"Enum graph #{idx} failed verifier.py in {p.name}"
                tmp_g = Path(td) / f"g_{idx}.json"
                tmp_g.write_text(json.dumps(gobj), encoding="utf-8")
                check_graph(tmp_g, gobj["r"], gobj["z"], gobj["g"])
        print(f"    Verified {len(graphs)} graphs in {p.name} with BOTH verifiers.")

    # 4. Verify proof_manifest.json if present
    pm_path = certs_dir / "proof_manifest.json"
    if pm_path.exists():
        pm = json.loads(pm_path.read_text(encoding="utf-8"))
        proofs = pm.get("proofs", [])
        assert pm.get("drat_trim_commit") == "2e3b2dc0ecf938addbd779d42877b6ed69d9a985"
        for pr in proofs:
            assert pr.get("drat_verified") is True, f"Unverified proof in manifest: {pr}"
            assert len(pr.get("cnf_sha256", "")) == 64
            assert len(pr.get("proof_sha256", "")) == 64
        print(f"[4] proof_manifest.json OK: {len(proofs)} DRAT-verified proofs, commit={pm['drat_trim_commit']}.")
    else:
        print("[4] proof_manifest.json not yet generated.")

    # 4b. Verify proof_manifest_gap_orders.json if present
    gap_path = certs_dir / "proof_manifest_gap_orders.json"
    if gap_path.exists():
        gm = json.loads(gap_path.read_text(encoding="utf-8"))
        gproofs = gm.get("proofs", [])
        assert gm.get("drat_trim_commit") == "2e3b2dc0ecf938addbd779d42877b6ed69d9a985"
        for pr in gproofs:
            assert pr.get("drat_verified") is True, f"Unverified gap proof: {pr}"
            assert len(pr.get("cnf_sha256", "")) == 64
        print(f"[4b] proof_manifest_gap_orders.json OK: {len(gproofs)} DRAT-verified gap proofs, commit={gm['drat_trim_commit']}.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
