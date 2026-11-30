#!/usr/bin/env bash
set -euo pipefail

# One-command verification script for Linux with Python 3.10+ (standard library only).
# Writes only to a temporary directory and leaves all repository files untouched.

REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$REPO_DIR"

export PYTHONDONTWRITEBYTECODE=1
TMP_WORK="$(mktemp -d "${TMPDIR:-/tmp}/srgcov_verify.XXXXXX")"
trap 'rm -rf "$TMP_WORK"' EXIT

echo "========================================================================"
echo "1. SHA-256 integrity check (CHECKSUMS.sha256)"
echo "========================================================================"
sha256sum -c CHECKSUMS.sha256 --quiet
FILE_COUNT="$(wc -l < CHECKSUMS.sha256)"
echo "[PASS] All ${FILE_COUNT} files match CHECKSUMS.sha256."

echo ""
echo "========================================================================"
echo "2. Exact-integer check of every cover & product signing JSON in certs/"
echo "========================================================================"
python3 - <<'PY'
import glob
import json
import os

def verify_signing_matrix(label, S, srg_params, lam1, lam2):
    v, k, lam, mu = srg_params
    assert lam1 + lam2 == lam and mu % 2 == 0, f"{label}: invalid (lam1, lam2, lam, mu)"
    assert len(S) == v and all(len(row) == v for row in S), f"{label}: wrong matrix shape"
    for i in range(v):
        assert S[i][i] == 0, f"{label}: nonzero diagonal at {i}"
        for j in range(i + 1, v):
            val = S[i][j]
            assert val in (-1, 0, 1) and val == S[j][i], f"{label}: invalid or asymmetric entry at ({i},{j})"
    # Support |S| must be SRG(v, k, lam, mu)
    A = [[abs(x) for x in row] for row in S]
    for i in range(v):
        deg = sum(A[i])
        assert deg == k, f"{label}: degree {deg} != {k} at vertex {i}"
    for i in range(v):
        ai = A[i]
        for j in range(i + 1, v):
            aj = A[j]
            cn = sum(1 for w in range(v) if ai[w] and aj[w])
            target = lam if ai[j] else mu
            assert cn == target, f"{label}: common neighbors {cn} != {target} for ({i},{j})"
    # Exact S^2 = kI + (lam1 - lam2) S
    diff = lam1 - lam2
    for i in range(v):
        si = S[i]
        for j in range(i, v):
            sj = S[j]
            dot = sum(si[w] * sj[w] for w in range(v))
            expected = k if i == j else diff * si[j]
            assert dot == expected, f"{label}: (S^2)[{i},{j}]={dot} != {expected}"

checked = 0

# (b1) Six explicit covers of the second part
for path in sorted(glob.glob("certs/cover_*.json")):
    d = json.load(open(path))
    verify_signing_matrix(path, d["S"], d["srg"], d["lam1"], d["lam2"])
    print(f"[PASS] {os.path.basename(path):34s} SRG{tuple(d['srg'])} ({d['lam1']},{d['lam2']})")
    checked += 1

# (b2) Three Kronecker product signings of the first part (n = 6, 8, 10)
for n in (6, 8, 10):
    path = f"certs/Comp_L2_{n}_kron_signing.json"
    d = json.load(open(path))
    lam_half = d["srg"][2] // 2
    verify_signing_matrix(path, d["S"], d["srg"], lam_half, lam_half)
    print(f"[PASS] {os.path.basename(path):34s} SRG{tuple(d['srg'])} ({lam_half},{lam_half})")
    checked += 1

# (c) Ten pairwise non-isomorphic covers of Comp(L_2(6))
path10 = "certs/comp_l2_6_ten_covers.json"
d10 = json.load(open(path10))
assert len(d10["covers"]) == 10
for idx, cov in enumerate(d10["covers"]):
    verify_signing_matrix(f"{path10}[{idx}]", cov["S"], d10["srg"], 8, 8)
    checked += 1
print(f"[PASS] {os.path.basename(path10):34s} 10 covers of SRG{tuple(d10['srg'])} (8,8)")

# Control certificates from the first part
path16 = "certs/srg16_9_4_6_covers.json"
d16 = json.load(open(path16))
assert len(d16["classes"]) == 3
for idx, cls in enumerate(d16["classes"]):
    verify_signing_matrix(f"{path16}[{idx}]", cls["rep"], d16["srg"], 2, 2)
    checked += 1
print(f"[PASS] {os.path.basename(path16):34s} 3 control classes of SRG{tuple(d16['srg'])} (2,2)")

path51 = "certs/t8_51_signing.json"
d51 = json.load(open(path51))
verify_signing_matrix(path51, d51["S"], d51["srg"], d51["lam1"], d51["lam2"])
print(f"[PASS] {os.path.basename(path51):34s} SRG{tuple(d51['srg'])} ({d51['lam1']},{d51['lam2']})")
checked += 1

print(f"[PASS] Total exact-integer signing matrices verified: {checked}")
PY

echo ""
echo "========================================================================"
echo "3. Second-part verifier (Part A tables, Part B Bose-Mesner, 7 LRAT proofs)"
echo "========================================================================"
python3 src/verify_all.py

echo ""
echo "========================================================================"
echo "4. First-part verifier (Method A, Controls a-d, K_7, CNF match, 8 LRATs)"
echo "========================================================================"
python3 src/verify_first_part.py

echo ""
echo "========================================================================"
echo "5. Separately written stdlib checks (star-clique 224-case recount & LRAT mutation test)"
echo "========================================================================"
python3 -I second-check/second-part/tn_reduction.py
python3 -I second-check/first-part/mutate_lrat.py src/verify_lrat.py certs/t8_33_tree.cnf certs/t8_33_tree.lrat "$TMP_WORK"

echo ""
echo "========================================================================"
echo "6. Optional checks requiring external tools (not run above)"
echo "========================================================================"
cat <<'EOF'
- External drat-trim (commit 2e3b2dc0ecf938addbd779d42877b6ed69d9a985) and lrat-check:
    PYTHONDONTWRITEBYTECODE=1 python3 src/verify_all.py --drat-trim /path/to/drat-trim
    TMP=$(mktemp -d) && bash second-check/second-part/run_drat.sh . /path/to/drat-trim /path/to/lrat-check "$TMP" && rm -rf "$TMP"

- Lean 4.33.1 + Mathlib + leanchecker (proves only the m = 7 case of Lemma A.1(3)):
    TMP=$(mktemp -d)
    lake env lean --root=src -o "$TMP/Seidel7Obstruction.olean" src/Seidel7Obstruction.lean
    LEAN_PATH="$TMP:$(lake env printenv LEAN_PATH)" lake env leanchecker Seidel7Obstruction
    LEAN_PATH="$TMP:$(lake env printenv LEAN_PATH)" lake env lean second-check/second-part/CheckSeidel7.lean
    rm -rf "$TMP"

- Optional numpy-based scripts in second-check/ and nauty (dreadnaut / labelg):
    TMP=$(mktemp -d) && python3 -I second-check/first-part/local_checks.py . && rm -rf "$TMP"
    TMP=$(mktemp -d) && python3 -I second-check/second-part/check_covers.py . "$TMP" && rm -rf "$TMP"
    python3 -I second-check/second-part/vo_translation.py .
    # With nauty installed (dreadnaut and labelg on PATH), run dreadnaut on "$TMP/dre/*.dre"
    # and labelg on "$TMP/g6/all_graphs.g6", then parse with second-check/second-part/parse_nauty.py.
EOF

echo ""
echo "ALL REQUIRED VERIFICATION CHECKS PASSED (EXIT 0)."
