#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

export PYTHONDONTWRITEBYTECODE=1

TMPDIR_WORK="$(mktemp -d)"
trap 'rm -rf "$TMPDIR_WORK"' EXIT

echo "=== Symmetric Design Covers for Girth-6 Graphs: Verification ==="
echo "Python: $(python3 --version)"
echo

echo "[1/6] Checking SHA-256 checksums (CHECKSUMS.sha256)..."
sha256sum -c --quiet CHECKSUMS.sha256
NUM_FILES="$(wc -l < CHECKSUMS.sha256)"
echo "  PASS: all ${NUM_FILES} files match CHECKSUMS.sha256."
echo

echo "[2/6] Verifying all 32,728 (36,15,6) designs and GF(2) parity certificates (second-check/check_parity_certs.py)..."
PARITY_OUT="$(python3 -B second-check/check_parity_certs.py .)"
echo "$PARITY_OUT"
python3 -B - "$PARITY_OUT" <<'PY'
import json, sys
res = json.loads(sys.argv[1])
a, b = res["a"], res["b"]
assert a["designs"] == 180 and a["raw_graphs"] == 180 and a["rows_equal_A_plus_I"] == 180
assert a["certs_valid"] == 180 and a["certs_bad"] == 0 and a["distinct_designs_with_cert"] == 180
assert b["raw_graphs"] == 32548 and b["cert_records"] == 32548 and b["not_a_design"] == 0
assert b["certs_valid"] == 32548 and b["certs_bad"] == 0 and b["three_pair_certs"] == 2333
print("  PASS: 180 + 32,548 = 32,728 valid symmetric 2-(36,15,6) designs and valid GF(2) parity certificates (0 invalid).")
PY
echo

echo "[3/6] Verifying the two explicit balanced weighing matrices in exact integers ((40,13,4) and (31,16,8))..."
python3 -B second-check/check_bw.py .
python3 -B src/verify_signing.py data/d40_signed0.jsonl
python3 -B src/verify_signing.py data/d31_signed0.jsonl
echo "  PASS: both balanced weighing matrices pass both checkers (M M^T = M^T M = k I, symmetric design supports)."
echo

echo "[4/6] Verifying all 29 incidence matrices in data/d40.jsonl are symmetric 2-(40,13,4) designs..."
python3 -B - <<'PY'
import json

rows_list = [json.loads(l) for l in open("data/d40.jsonl") if l.strip()]
assert len(rows_list) == 29, f"expected 29 matrices, got {len(rows_list)}"
for rec in rows_list:
    name = rec["name"]
    assert rec["v"] == 40 and rec["k"] == 13 and rec["lam"] == 4, f"bad params in {name}"
    rows = rec["rows"]
    assert len(rows) == 40 and all(len(r) == 40 and set(r) <= {"0", "1"} for r in rows), f"bad shape in {name}"
    D = [[int(ch) for ch in r] for r in rows]
    for i in range(40):
        assert sum(D[i]) == 13, f"{name}: row {i} weight != 13"
        assert sum(D[r][i] for r in range(40)) == 13, f"{name}: col {i} weight != 13"
    rm = [int(r, 2) for r in rows]
    cm = [int("".join(rows[r][c] for r in range(40)), 2) for c in range(40)]
    for i in range(40):
        for j in range(i + 1, 40):
            assert (rm[i] & rm[j]).bit_count() == 4, f"{name}: row pair ({i},{j}) meet != 4"
            assert (cm[i] & cm[j]).bit_count() == 4, f"{name}: col pair ({i},{j}) meet != 4"
print("  PASS: all 29 matrices in data/d40.jsonl are valid symmetric 2-(40,13,4) designs (rows and columns checked).")
PY
echo

echo "[5/6] Checking (40,13,4) DRAT proof logs and regenerating 9 representative CNFs into temporary directory..."
python3 -B - "$TMPDIR_WORK" <<'PY'
import hashlib, json, os, re, sys
sys.path.insert(0, "src")
from cover_encode import encode_balanced, encode_perm
from groups import parse

tmpdir = sys.argv[1]
designs = {json.loads(l)["name"]: json.loads(l) for l in open("data/d40.jsonl") if l.strip()}
recs = []
for fn in ("out/d40_proofs_nodual.jsonl", "out/pg33_proofs.jsonl"):
    for l in open(fn):
        if l.strip():
            recs.append(json.loads(l))

hex64 = re.compile(r"^[0-9a-f]{64}$")
by_mode = {}
for r in recs:
    assert r["verdict"] == "UNSAT" and r["proof"] == "drat-verified" and r["dual"] is False
    assert hex64.match(r["cnf_sha256"])
    by_mode.setdefault(r["mode"], set()).add(r["design"])

assert len(by_mode["reg:Z4"]) == 29
assert len(by_mode["reg:Z2xZ2"]) == 28
assert len(by_mode["perm"]) == 28
assert "PG33" in by_mode["reg:Z4"] and "PG33" in by_mode["reg:Z2xZ2"] and "PG33" in by_mode["perm"]

checked = 0
for r in recs:
    if r["design"] not in ("PG33", "srg40_01pI", "srg40_27pI"):
        continue
    des = designs[r["design"]]
    D = [[int(ch) for ch in row] for row in des["rows"]]
    mode = r["mode"]
    if mode.startswith("reg:"):
        G = parse(mode[4:])
        cnf, _ = encode_balanced(D, G, 1, dual=False)
    elif mode == "perm":
        cnf, _ = encode_perm(D, des["lam"], dual=False)
    out_cnf = os.path.join(tmpdir, f"{r['design']}_{mode.replace(':', '_')}.cnf")
    cnf.write(out_cnf)
    got_sha = hashlib.sha256(open(out_cnf, "rb").read()).hexdigest()
    assert got_sha == r["cnf_sha256"], f"CNF SHA-256 mismatch for {r['design']} {mode}"
    assert cnf.nv == r["vars"] and len(cnf.clauses) == r["clauses"]
    os.remove(out_cnf)
    checked += 1

print(f"  PASS: (40,13,4) nodual DRAT logs cover 29 reg:Z4, 28 reg:Z2xZ2, 28 perm (all drat-verified); {checked} regenerated CNFs match cnf_sha256 byte-for-byte.")
PY
echo

echo "[6/6] Verifying control cover witnesses (Baker 45_7 and 135_12) with src/verify_cover.py..."
python3 -B src/verify_cover.py out/witness/PG32.reg_Z3.edges 7 90 3 out/witness/PG32.reg_Z3.design.json
python3 -B src/verify_cover.py out/witness/praeger45_imprimitive.reg_Z3.edges 12 270 3 out/witness/praeger45_imprimitive.reg_Z3.design.json
echo "  PASS: both control cover witnesses verified."
echo

echo "=== ALL REQUIRED CHECKS PASSED ==="
echo
echo "Optional checks (require external tools; run from this directory using a temporary output path):"
echo
echo "1. Replay (40,13,4) DRAT refutations (requires kissat and drat-trim on PATH; compare cnf_sha256 with out/d40_proofs_nodual.jsonl and out/pg33_proofs.jsonl):"
echo "   # Fast check on all 29 designs for reg:Z4 (~10 s total):"
echo "   python3 -B src/run_cover.py data/d40.jsonl reg:Z4 /tmp/d40_z4_proofs.jsonl --nodual --proof --par 2 --time 300"
echo "   # Non-classical designs for reg:Z2xZ2 and general S_4 (~1-2 min total):"
echo "   python3 -B src/run_cover.py data/d40.jsonl reg:Z2xZ2 /tmp/d40_z2z2_proofs.jsonl --nodual --proof --only srg40_01pI,srg40_02pI --time 300"
echo "   python3 -B src/run_cover.py data/d40.jsonl perm /tmp/d40_perm_proofs.jsonl --nodual --proof --only srg40_01pI,srg40_02pI --time 300"
echo "   # PG(3,3) for reg:Z2xZ2 (~5-10 min, ~182 MB proof) and general S_4 (~15-20 min, ~727 MB proof):"
echo "   python3 -B src/run_cover.py data/d40.jsonl reg:Z2xZ2 /tmp/pg33_z2z2_proof.jsonl --nodual --proof --only PG33 --time 3000"
echo "   python3 -B src/run_cover.py data/d40.jsonl perm /tmp/pg33_perm_proof.jsonl --nodual --proof --only PG33 --time 3000"
echo
echo "2. Cross-check PG(3,3) reg:Z2xZ2 with CaDiCaL or CryptoMiniSat (requires cadical or pycryptosat):"
echo "   python3 -B src/run_cover.py data/d40.jsonl reg:Z2xZ2 /tmp/pg33_z2z2_cadical.jsonl --nodual --solver cadical --only PG33 --time 3000"
echo "   python3 -B src/z2t_cms.py data/d40.jsonl /tmp/pg33_z2z2_cms.jsonl --t 2 --nodual --only PG33 --time 3000"
echo
echo "3. Rebuild the 32,548 (36,15,6) adjacency designs and re-run the primary GF(2) filter and checker:"
echo "   python3 -B src/designs.py d36b raw /tmp/d36b.jsonl"
echo "   python3 -B src/gf2_filter.py /tmp/d36b.jsonl /tmp/gf2_d36b_check.jsonl --par 4"
echo "   python3 -B src/verify_gf2_cert.py /tmp/d36b.jsonl /tmp/gf2_d36b_check.jsonl"
echo
echo "4. Canonical forms and automorphism group orders (requires nauty: labelg and dreadnaut on PATH):"
echo "   python3 -B src/canon.py data/d40.jsonl /tmp/canon_d40.tsv --par 2"
echo "   python3 -B src/canon.py data/d36a.jsonl /tmp/canon_d36a.tsv --par 2"
echo "   python3 -B src/canon.py data/praeger45.jsonl /tmp/canon_praeger45.tsv --duals"
echo "   python3 -B src/graph_aut.py out/witness/PG32.reg_Z3.edges"
echo "   python3 -B src/graph_aut.py out/witness/praeger45_imprimitive.reg_Z3.edges"
