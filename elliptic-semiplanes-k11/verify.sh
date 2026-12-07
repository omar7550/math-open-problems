#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

export PYTHONDONTWRITEBYTECODE=1

TMPDIR_WORK="$(mktemp -d)"
trap 'rm -rf "$TMPDIR_WORK"' EXIT

echo "=== Elliptic Semiplanes with k = 11 on 115 Points: Verification ==="
echo "Python: $(python3 --version)"
echo

echo "[1/5] Checking SHA-256 checksums (CHECKSUMS.sha256)..."
sha256sum -c --quiet CHECKSUMS.sha256
NUM_FILES="$(wc -l < CHECKSUMS.sha256)"
echo "  PASS: all ${NUM_FILES} files match CHECKSUMS.sha256."
echo

echo "[2/5] Verifying the 1,106 symmetric 2-(23,11,5) designs (data/designs_23_11_5.jsonl)..."
python3 -B - <<'PY'
import hashlib, json, sys
sys.path.insert(0, "src")
import cover_sat as cs

path = "data/designs_23_11_5.jsonl"
raw = open(path, "rb").read()
sha = hashlib.sha256(raw).hexdigest()
expected_sha = "6634ebf42963a70f119564acb0341308d47bf92d77976e00be2c7fa7a2f7a118"
assert sha == expected_sha, f"designs SHA-256 mismatch: {sha}"

designs = cs.load_designs(path)
assert len(designs) == 1106, f"expected 1106 designs, got {len(designs)}"

ids = [d["id"] for d in designs]
expected_ids = [f"d{i:04d}" for i in range(1, 1107)]
assert ids == expected_ids, "design IDs are not d0001..d1106 in order"

seen_mats = set()
for d in designs:
    rows = tuple(d["rows"])
    assert len(rows) == 23 and all(len(r) == 23 and set(r) <= {"0", "1"} for r in rows), f"bad matrix shape in {d['id']}"
    M = cs.to_matrix(rows)
    assert cs.check_design(M, 11, 5), f"{d['id']} is not a symmetric 2-(23,11,5) design"
    # Also verify dual intersections (column pairs meet in 5 points)
    MT = [list(col) for col in zip(*M)]
    assert cs.check_design(MT, 11, 5), f"dual of {d['id']} is not a symmetric 2-(23,11,5) design"
    assert rows not in seen_mats, f"duplicate matrix at {d['id']}"
    seen_mats.add(rows)

print(f"  PASS: {len(designs)} valid symmetric 2-(23,11,5) designs, all pairwise distinct as matrices (SHA-256 verified).")
PY
echo

echo "[3/5] Checking full certified DRAT log (out/results_drat_full.jsonl)..."
python3 -B - <<'PY'
import json, re

designs = [json.loads(l)["id"] for l in open("data/designs_23_11_5.jsonl") if l.strip()]
design_set = set(designs)

recs = [json.loads(l) for l in open("out/results_drat_full.jsonl") if l.strip()]
assert len(recs) == 1106, f"expected 1106 lines, got {len(recs)}"

seen_designs = set()
seen_hashes = set()
hex64 = re.compile(r"^[0-9a-f]{64}$")
for r in recs:
    did = r["design"]
    assert did in design_set, f"unknown design id: {did}"
    assert did not in seen_designs, f"duplicate design id: {did}"
    seen_designs.add(did)
    assert r["stage"] == "sm_free_drat_full", f"unexpected stage: {r['stage']}"
    assert r["m"] == 5, f"unexpected m: {r['m']}"
    assert r["solver"] == "kissat", f"unexpected solver: {r['solver']}"
    assert r["verdict"] == "UNSAT", f"non-UNSAT verdict for {did}: {r['verdict']}"
    assert r["proof"] == "drat-verified", f"unverified proof for {did}: {r['proof']}"
    assert r["vars"] == 37950 and r["clauses"] == 711173, f"unexpected CNF size for {did}"
    h = r.get("cnf_sha256", "")
    assert hex64.match(h), f"missing or malformed cnf_sha256 for {did}"
    seen_hashes.add(h)

assert seen_designs == design_set, "design set mismatch"
assert len(seen_hashes) == 1106, f"expected 1106 distinct CNF hashes, got {len(seen_hashes)}"
tot_bytes = sum(r["proof_bytes"] for r in recs)
print(f"  PASS: 1,106 distinct designs, all UNSAT and drat-verified, 1,106 distinct CNF SHA-256 hashes (proof total {tot_bytes / 1e9:.2f} GB).")
PY
echo

echo "[4/5] Regenerating 22 CNFs (d0001, d1106, and 20 seeded designs) and matching SHA-256..."
python3 -B - "$TMPDIR_WORK" <<'PY'
import hashlib, json, os, random, sys
sys.path.insert(0, "src")
import cover_sat as cs

tmpdir = sys.argv[1]
designs = {d["id"]: d for d in cs.load_designs("data/designs_23_11_5.jsonl")}
logged = {r["design"]: r["cnf_sha256"] for r in map(json.loads, open("out/results_drat_full.jsonl"))}

interior = [f"d{i:04d}" for i in range(2, 1106)]
rng = random.Random(20261130)
sample = ["d0001"] + sorted(rng.sample(interior, 20)) + ["d1106"]
assert len(sample) == 22 and len(set(sample)) == 22

for did in sample:
    M = cs.to_matrix(designs[did]["rows"])
    cnf, _ = cs.encode_sm(M, 5, dual=False, parity=None)
    assert cnf.nv == 37950 and len(cnf.cl) == 711173, f"CNF size mismatch for {did}"
    out_cnf = os.path.join(tmpdir, f"{did}.cnf")
    cnf.write(out_cnf)
    got_sha = hashlib.sha256(open(out_cnf, "rb").read()).hexdigest()
    exp_sha = logged[did]
    assert got_sha == exp_sha, f"CNF SHA-256 mismatch for {did}: got {got_sha}, expected {exp_sha}"
    os.remove(out_cnf)

print(f"  PASS: all 22 regenerated CNFs ({', '.join(sample)}) match out/results_drat_full.jsonl byte-for-byte.")
PY
echo

echo "[5/5] Verifying GF(2) biplane inconsistency certificates (negative control, cert/biplanes/)..."
python3 -B - <<'PY'
import glob, json, os, sys
sys.path.insert(0, "src")
import biplane_gf2 as bg

five_names = [f"d56.11.2{x}" for x in ("A", "B", "C", "D", "E")]
expected_counts = {"d56.11.2A": 27, "d56.11.2B": 29, "d56.11.2C": 17, "d56.11.2D": 17, "d56.11.2E": 9}
seen_56 = set()
checked_five = 0
checked_all = 0

for path in sorted(glob.glob("cert/biplanes/*.gf2cert.json")):
    cert = json.load(open(path))
    name = cert["design"]
    rows = tuple(cert["rows"])
    M = [[int(ch) for ch in r] for r in rows]
    v = len(M)
    k = sum(M[0])
    assert bg.is_design(M, k, 2), f"{name} is not a valid 2-({v},{k},2) biplane"
    pairs = cert["pairs"]
    assert bg.check_certificate(M, pairs), f"GF(2) certificate failed for {name}"
    checked_all += 1
    if name in expected_counts:
        assert v == 56 and k == 11, f"unexpected parameters for {name}"
        assert len(pairs) == expected_counts[name], f"pair count mismatch for {name}"
        assert rows not in seen_56, f"duplicate (56,11,2) matrix at {name}"
        seen_56.add(rows)
        checked_five += 1

assert checked_five == 5, f"expected 5 (56,11,2) biplane certificates, checked {checked_five}"
print(f"  PASS: all 5 (56,11,2) biplane certificates (pair counts 27, 29, 17, 17, 9) and all {checked_all} total certificates in cert/biplanes/ sum to 0 = 1 over GF(2).")
PY
echo

cat <<'EOF'
=== ALL REQUIRED CHECKS PASSED ===

Optional checks (require extra tools; run from a temporary copy so repository files stay untouched):

1. Full replay of all 1,106 general S_5 covers with kissat 4.0.4 and drat-trim
   (expected duration: ~3,279 s kissat + ~34,855 s drat-trim = ~10.6 core-hours total,
    ~1.8 h wall time on 6 cores; peak temporary proof size up to 36 MB per design, 9.3 GB total):
   cp -r . /tmp/es11_replay && cd /tmp/es11_replay
   python3 -B src/sweep.py sm_free data/designs_23_11_5.jsonl /tmp/es11_replay/drat_replay.jsonl --nodual --lam 5 --proof --jobs 6
   # Single-design spot check (~30 s):
   python3 -B src/sweep.py sm_free data/designs_23_11_5.jsonl /tmp/es11_replay/spot.jsonl --ids d0001 --nodual --lam 5 --proof --jobs 1

2. Positive controls requiring a SAT solver (kissat / cadical) and optional numpy:
   # Baker's 45_7 cover of PG(3,2) with encoder A (kissat and cadical) and encoder B:
   cp -r . /tmp/es11_ctl && cd /tmp/es11_ctl
   python3 -B src/sweep.py sm_free data/controls.jsonl /tmp/es11_ctl/ctl.jsonl --ids PG32_15_7_3 --m 3 --k 7 --lam 3 --nodual --jobs 1
   python3 -B src/sweep.py sm_free data/controls.jsonl /tmp/es11_ctl/ctl.jsonl --ids PG32_15_7_3 --m 3 --k 7 --lam 3 --nodual --solver cadical --jobs 1
   python3 -B src/cover_naive.py data/controls.jsonl /tmp/es11_ctl/naive.jsonl --ids PG32_15_7_3 --m 3 --k 7 --strong --tree bfs
   # Exact-count validation on J_3, J_4, J_5 (reproduces 864 on J_5; requires numpy and kissat):
   python3 -B src/validate_encoders.py /tmp/es11_ctl/validate_encoders.json
   # Non-semiregular Z_21 control and order-7 fixed-point control (both find Baker's 45_7):
   python3 -B src/zpm_action.py 7 /tmp/es11_ctl/z21_p7
   python3 -B src/zp_fixed.py 7 /tmp/es11_ctl/order7_fixed3
   # Pure-Python check of archived control witnesses in witness/:
   python3 -B src/verify_graph.py witness/PG32_15_7_3_ctl_sm_free_nodual_m3.edges 7 90
   python3 -B src/verify_graph.py witness/c120_Z40_M5_c15.edges 11 240

3. Isomorphism and duality check of the 1,106 designs with nauty (requires labelg):
python3 -B - <<'PY'
import json, subprocess
ds = [json.loads(l) for l in open("data/designs_23_11_5.jsonl")]
def g6(rows):
    n = 46; bits = []
    for j in range(1, n):
        for i in range(j):
            bits.append(1 if (i < 23 <= j and rows[i][j - 23] == "1") else 0)
    bits += [0] * ((-len(bits)) % 6)
    return chr(n + 63) + "".join(chr(63 + sum(bits[k + t] << (5 - t) for t in range(6))) for k in range(0, len(bits), 6))
inp = "\n".join(g6(d["rows"]) for d in ds) + "\n"
out = subprocess.run(["labelg", "-q", "-fa^23b^23"], input=inp, text=True, capture_output=True, check=True).stdout.split()
assert len(out) == 1106 and len(set(out)) == 1106
print("PASS: all 1,106 incidence graphs have distinct colour-preserving nauty canonical forms.")
PY
EOF
