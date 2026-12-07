#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

export PYTHONDONTWRITEBYTECODE=1

TMPDIR_WORK="$(mktemp -d)"
trap 'rm -rf "$TMPDIR_WORK"' EXIT

THREADS="$(nproc 2>/dev/null || echo 4)"
if [ "$THREADS" -gt 8 ]; then
  THREADS=8
fi

echo "=== Balanced Weighing Matrices (25,16,10) Verification ==="
echo "Python: $(python3 --version)"
echo "GCC:    $(gcc --version | head -n 1)"
echo

echo "[1/4] Checking SHA-256 checksums (CHECKSUMS.sha256)..."
sha256sum -c --quiet CHECKSUMS.sha256
NUM_FILES="$(wc -l < CHECKSUMS.sha256)"
echo "  PASS: all ${NUM_FILES} files match CHECKSUMS.sha256."
echo

echo "[2/4] Exact integer check of the 16 class representatives, all 64 signings, and lean/BalancedWeighing25.lean..."
python3 -B - <<'PY'
import json
import re
import sys

V = 25

def load_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]

def mat_from_strings(rows):
    mp = {"0": 0, "+": 1, "-": -1}
    return [[mp[ch] for ch in row] for row in rows]

def mat_from_z2(rows, z2):
    M = [[0] * V for _ in range(V)]
    for i in range(V):
        for j in range(V):
            if rows[i][j] == "1":
                M[i][j] = -1 if z2[f"{i},{j}"] else 1
    return M

def check_bw_matrix(M, D, label):
    assert len(M) == V and all(len(r) == V for r in M), f"{label}: wrong shape"
    for i in range(V):
        for j in range(V):
            val = M[i][j]
            assert val in (-1, 0, 1), f"{label}: bad entry {val} at ({i},{j})"
            assert (val != 0) == (D[i][j] == 1), f"{label}: support mismatch at ({i},{j})"
    for i in range(V):
        for j in range(V):
            want = 16 if i == j else 0
            rd = sum(M[i][k] * M[j][k] for k in range(V))
            cd = sum(M[k][i] * M[k][j] for k in range(V))
            assert rd == want, f"{label}: (M M^T)[{i},{j}] = {rd} != {want}"
            assert cd == want, f"{label}: (M^T M)[{i},{j}] = {cd} != {want}"

def mat_key(M):
    return tuple(tuple(r) for r in M)

designs = {r["name"]: r for r in load_jsonl("data/d25.jsonl")}
D2 = [[int(ch) for ch in row] for row in designs["d25_02"]["rows"]]

# Check all 16 class representatives in data/bw25_classes.jsonl
bw_classes = load_jsonl("data/bw25_classes.jsonl")
assert len(bw_classes) == 16, f"Expected 16 classes, got {len(bw_classes)}"
rep_keys = set()
for r in bw_classes:
    M = mat_from_strings(r["matrix"])
    check_bw_matrix(M, D2, f"bw25_classes:{r['name']}")
    rep_keys.add(mat_key(M))
assert len(rep_keys) == 16, "Duplicate matrix in data/bw25_classes.jsonl"
print("  PASS: data/bw25_classes.jsonl (16/16 distinct matrices, M M^T = M^T M = 16 I, support = d25_02).")

# Check all 16 class representatives in data/d25_02_reps.jsonl and data/d25_02_reps_E2.jsonl
for fname in ("data/d25_02_reps.jsonl", "data/d25_02_reps_E2.jsonl"):
    recs = load_jsonl(fname)
    assert len(recs) == 16, f"{fname}: expected 16, got {len(recs)}"
    keys = set()
    for r in recs:
        M = mat_from_z2(r["rows"], r["z2"])
        check_bw_matrix(M, D2, f"{fname}:{r['name']}")
        keys.add(mat_key(M))
    assert len(keys) == 16, f"{fname}: duplicate matrix"
    print(f"  PASS: {fname} (16/16 distinct matrices, M M^T = M^T M = 16 I, support = d25_02).")

# Check all 64 signings in data/d25_02_signings_E2.jsonl and data/d25_02_signings.jsonl
signing_sets = {}
for fname in ("data/d25_02_signings_E2.jsonl", "data/d25_02_signings.jsonl"):
    recs = load_jsonl(fname)
    assert len(recs) == 64, f"{fname}: expected 64, got {len(recs)}"
    keys = set()
    for r in recs:
        M = mat_from_z2(r["rows"], r["z2"])
        check_bw_matrix(M, D2, f"{fname}:{r['name']}")
        keys.add(mat_key(M))
    assert len(keys) == 64, f"{fname}: duplicate signing"
    signing_sets[fname] = keys
    print(f"  PASS: {fname} (64/64 distinct signings, M M^T = M^T M = 16 I, support = d25_02).")

assert signing_sets["data/d25_02_signings_E2.jsonl"] == signing_sets["data/d25_02_signings.jsonl"], \
    "Signings sets differ between E1 and E2"
assert rep_keys.issubset(signing_sets["data/d25_02_signings_E2.jsonl"]), \
    "Class representatives are not a subset of the 64 signings"

# Decode lean/BalancedWeighing25.lean supp and neg tables and verify exact match
lean_src = open("lean/BalancedWeighing25.lean", encoding="utf-8").read()
def parse_lean_table(src, name):
    m = re.search(rf"def {name}\s*:\s*ℕ\s*→\s*ℕ(.*?)(?:\n\n|\Z)", src, re.S)
    assert m, f"Could not find table {name} in lean/BalancedWeighing25.lean"
    vals = [int(h, 16) for h in re.findall(r"0x[0-9a-fA-F]+", m.group(1))]
    assert len(vals) == V, f"Table {name} has {len(vals)} entries != {V}"
    return vals

supp = parse_lean_table(lean_src, "supp")
neg = parse_lean_table(lean_src, "neg")
M_lean = [
    [(-1 if ((neg[i] >> j) & 1) else 1) if ((supp[i] >> j) & 1) else 0 for j in range(V)]
    for i in range(V)
]
check_bw_matrix(M_lean, D2, "lean/BalancedWeighing25.lean")
k_lean = mat_key(M_lean)
assert k_lean in rep_keys, "Lean matrix is not one of the 16 class representatives"
assert k_lean in signing_sets["data/d25_02_signings_E2.jsonl"], "Lean matrix is not one of the 64 signings"

s0 = load_jsonl("data/d25_signed0.jsonl")[0]
assert mat_key(mat_from_z2(s0["rows"], s0["z2"])) == k_lean, "Lean matrix differs from data/d25_signed0.jsonl"
print("  PASS: lean/BalancedWeighing25.lean decoded matrix satisfies M M^T = M^T M = 16 I, matches data/d25_signed0.jsonl, and is one of the 16 representatives and 64 signings.")
PY
echo

echo "[3/4] Exact integer check that all 78 designs in data/d25.jsonl are symmetric 2-(25,16,10) designs..."
python3 -B - <<'PY'
import json

V = 25
with open("data/d25.jsonl", encoding="utf-8") as f:
    designs = [json.loads(line) for line in f if line.strip()]

assert len(designs) == 78, f"Expected 78 designs, got {len(designs)}"
seen_names = set()
for d in designs:
    name = d["name"]
    assert name not in seen_names, f"Duplicate design name {name}"
    seen_names.add(name)
    rows = d["rows"]
    assert len(rows) == V and all(len(r) == V for r in rows), f"{name}: wrong dimensions"
    D = [[int(ch) for ch in r] for r in rows]
    for i in range(V):
        assert sum(D[i]) == 16, f"{name}: row {i} weight != 16"
        assert sum(D[r][i] for r in range(V)) == 16, f"{name}: col {i} weight != 16"
    for i in range(V):
        for j in range(i + 1, V):
            assert sum(D[i][c] * D[j][c] for c in range(V)) == 10, f"{name}: row pair ({i},{j}) meet != 10"
            assert sum(D[r][i] * D[r][j] for r in range(V)) == 10, f"{name}: col pair ({i},{j}) meet != 10"

print("  PASS: all 78 designs in data/d25.jsonl are valid symmetric 2-(25,16,10) designs (rows and columns checked).")
PY
echo

echo "[4/4] Compiling second implementation (second-implementation/src/bw25_colsolve.c) and running on d25_02 and d25_01..."
gcc -O3 -pthread -Wall second-implementation/src/bw25_colsolve.c -lm -o "$TMPDIR_WORK/bw25_colsolve"

OUT_D2="$("$TMPDIR_WORK/bw25_colsolve" data/d25.jsonl --threads "$THREADS" --best-root d25_02)"
echo "  $OUT_D2"
echo "$OUT_D2" | grep -q "verdict=SAT solutions=64 "

OUT_D1="$("$TMPDIR_WORK/bw25_colsolve" data/d25.jsonl --threads "$THREADS" --best-root d25_01)"
echo "  $OUT_D1"
echo "$OUT_D1" | grep -q "verdict=UNSAT solutions=0 "
echo "  PASS: second implementation prints 64 signings for d25_02 and 0 signings for d25_01."
echo

echo "=== ALL REQUIRED CHECKS PASSED ==="
echo
echo "Optional checks (require additional tools; run from this directory without modifying tracked files):"
echo
echo "1. Lean 4 build, leanchecker, and axiom check (requires Lean 4.33.1 with Mathlib):"
echo "   TMP=\$(mktemp -d)"
echo "   mkdir -p \"\$TMP/build\""
echo "   cp lean/BalancedWeighing25.lean \"\$TMP/BalancedWeighing25.lean\""
echo "   lake env lean --root=\"\$TMP\" -o \"\$TMP/build/BalancedWeighing25.olean\" \"\$TMP/BalancedWeighing25.lean\""
echo "   LEAN_PATH=\"\$TMP/build:\$(lake env printenv LEAN_PATH)\" leanchecker BalancedWeighing25"
echo "   # Axiom check: append '#print axioms BalancedWeighing25.exists_balanced_weighing_matrix_25_16_10' to a copy and run 'lake env lean'."
echo
echo "2. Full run of the second implementation across all 78 designs (expected duration: ~1-2 hours on 4-6 cores, ~7.19 trillion candidates):"
echo "   bash second-implementation/src/run_check_d.sh 6 /tmp/bw25_colsolve_all78.log"
echo
echo "3. DRAT replay of the 32 Z_10 and D_5 lift refutations (requires kissat and drat-trim on PATH):"
echo "   # First-implementation encoder across all 16 class representatives (compare cnf_sha256 with out/lift_all.jsonl):"
echo "   python3 -B src/run_cover.py data/d25_02_reps.jsonl lift:Z10 /tmp/lift_z10.jsonl --nodual --solver kissat --proof --par 2 --time 3600"
echo "   python3 -B src/run_cover.py data/d25_02_reps.jsonl lift:D5  /tmp/lift_d5.jsonl  --nodual --solver kissat --proof --par 2 --time 3600"
echo "   # Second-implementation coset encoder without symmetry breaking (4 + 4 instances, ~5-10 min):"
echo "   python3 -B second-implementation/src/run_check_e.py /tmp/check_e_results.jsonl"
echo
echo "4. Canonical-form, duality, group-action, and design-control checks (requires nauty: dreadnaut and labelg on PATH):"
echo "   python3 -B second-implementation/src/check_designs.py data/d25.jsonl"
echo "   gcc -O3 -pthread second-implementation/src/bw25_colsolve.c -lm -o /tmp/bw25_colsolve"
echo "   /tmp/bw25_colsolve data/d25.jsonl --threads 4 --best-root --print-sols d25_02 > /tmp/d25_02_col_sols.txt"
echo "   python3 -B second-implementation/src/check_design2.py data /tmp/d25_02_col_sols.txt"
echo "   python3 -B src/d1_controls.py data/gen25_classes.jsonl data/spence_25-9-3.txt data/t932.jsonl out/gen25_log.jsonl /tmp/d25_check.jsonl /tmp/d25_census_check.tsv"
echo "   python3 -B src/bw_classes.py /tmp/bw_classes_check.tsv data/d25_02_signings_E2.jsonl"
