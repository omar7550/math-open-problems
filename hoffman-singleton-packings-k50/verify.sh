#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

export PYTHONDONTWRITEBYTECODE=1

TMPDIR_WORK="$(mktemp -d)"
trap 'rm -rf "$TMPDIR_WORK"' EXIT

echo "=== Hoffman-Singleton Packings in K_50 Verification ==="
echo "Python: $(python3 --version)"
echo "GCC:    $(gcc --version | head -n 1)"
echo

echo "[1/5] Checking SHA-256 checksums (CHECKSUMS.sha256)..."
sha256sum -c --quiet CHECKSUMS.sha256
NUM_FILES="$(wc -l < CHECKSUMS.sha256)"
echo "  PASS: all ${NUM_FILES} files match CHECKSUMS.sha256."
echo

echo "[2/5] Exact integer verification (A^2 + A - 6I = J) of all packings and Lean table decoding..."
python3 -B -O src/verify_packings.py .
echo "  PASS: all archived packings verified and Lean tables match packings/packing6_A.sol."
echo

echo "[3/5] Independent Robertson isomorphism and direct C3/C4 check (src/packings/verify.py)..."
for f in packings/*.sol; do
  line="$(python3 -B -O src/packings/verify.py "$f" | tail -n 1)"
  printf '  [%s] %s\n' "$f" "$line"
done
echo "  PASS: all archived packings pass src/packings/verify.py."
echo

echo "[4/5] Theorem A (order-7 exclusion): generating H_0 and compiling/running src/decomp/z7pattern.c..."
mkdir -p "$TMPDIR_WORK/out" "$TMPDIR_WORK/work"
python3 -B src/packings/hs_common.py "$TMPDIR_WORK/out" | sed 's/^/  /'
H0_SHA="$(sha256sum "$TMPDIR_WORK/out/hosi_z7.edges" | awk '{print $1}')"
ZETA_SHA="$(sha256sum "$TMPDIR_WORK/out/zeta_z7.perm" | awk '{print $1}')"
if [ "$H0_SHA" != "a52d5bb703e0aeb789bd260da64be9858a34cb121a45eb727acf0b11b8f25d73" ]; then
  echo "FAIL: hosi_z7.edges hash mismatch: $H0_SHA" >&2
  exit 1
fi
if [ "$ZETA_SHA" != "04a8561c6ed1dd1d93bb0f37f764ac93fed49caa5f61a50b21e388524f5c3277" ]; then
  echo "FAIL: zeta_z7.perm hash mismatch: $ZETA_SHA" >&2
  exit 1
fi
echo "  PASS: regenerated hosi_z7.edges and zeta_z7.perm match expected SHA-256 hashes."

gcc -O3 -Wall -Wextra src/decomp/z7pattern.c -o "$TMPDIR_WORK/z7pattern"
"$TMPDIR_WORK/z7pattern" "$TMPDIR_WORK/out/hosi_z7.edges" "$TMPDIR_WORK/out/z7_patterns.txt" > "$TMPDIR_WORK/z7pattern.log"
diff -u out/z7pattern.log "$TMPDIR_WORK/z7pattern.log"
if [ -s "$TMPDIR_WORK/out/z7_patterns.txt" ]; then
  echo "FAIL: expected empty z7_patterns.txt" >&2
  exit 1
fi
echo "  PASS: z7pattern.c reports 0 solutions and matches out/z7pattern.log byte-for-byte."
echo

echo "[5/5] Automorphism census, order-5 conjugacy classes, and zeta check (stdlib Python)..."
cp src/packings/hs_common.py src/decomp/aut_census.py src/decomp/order5.py "$TMPDIR_WORK/work/"

python3 -B -O src/decomp/zeta_check.py "$TMPDIR_WORK/out" > "$TMPDIR_WORK/zeta_check.log"
diff -u out/zeta_check.log "$TMPDIR_WORK/zeta_check.log"
echo "  PASS: zeta_check.py matches out/zeta_check.log byte-for-byte."

python3 -B -O "$TMPDIR_WORK/work/aut_census.py" "$TMPDIR_WORK/out/hosi_z7.edges" "$TMPDIR_WORK/out/zeta_z7.perm" > "$TMPDIR_WORK/aut_census.log"
diff -u out/aut_census.log "$TMPDIR_WORK/aut_census.log"
echo "  PASS: aut_census.py (252,000 automorphisms) matches out/aut_census.log byte-for-byte."

python3 -B -O "$TMPDIR_WORK/work/order5.py" "$TMPDIR_WORK/out/hosi_z7.edges" "$TMPDIR_WORK/out/zeta_z7.perm" "$TMPDIR_WORK/out/order5_reps.json" > "$TMPDIR_WORK/order5.log"
diff -u out/order5.log "$TMPDIR_WORK/order5.log"
echo "  PASS: order5.py (3,906 subgroups, 3 classes) matches out/order5.log byte-for-byte."
echo

echo "=== ALL REQUIRED CHECKS PASSED ==="
echo
echo "Optional checks (require extra tools; run in a separate working directory without modifying tracked files):"
echo
echo "1. Lean 4 certificate and external kernel check (requires Lean 4.33.1 with Mathlib and leanchecker):"
echo "   # From a Mathlib project directory using Lean 4.33.1 (e.g. with REPO pointing to this directory):"
echo "   WORK=\$(mktemp -d) && mkdir -p \"\$WORK/build\""
echo "   cp \"\$REPO/lean/HoffmanSingletonPacking.lean\" \"\$WORK/\""
echo "   lake env lean --root=\"\$WORK\" -o \"\$WORK/build/HoffmanSingletonPacking.olean\" \"\$WORK/HoffmanSingletonPacking.lean\""
echo "   lake env bash -c \"LEAN_PATH=\\\"\\\$LEAN_PATH:\$WORK/build\\\" leanchecker HoffmanSingletonPacking\""
echo
echo "2. Independent NumPy meet-in-the-middle check of Theorem A (no heptagon conditions; requires numpy):"
echo "   WORK=\$(mktemp -d) && python3 -B src/packings/hs_common.py \"\$WORK\""
echo "   python3 -B -O src/decomp/z7pattern_check.py \"\$WORK/hosi_z7.edges\" > \"\$WORK/z7pattern_check.log\""
echo "   diff -u out/z7pattern_check.log \"\$WORK/z7pattern_check.log\""
echo
echo "3. Re-run the 84 delete-1 SAT instances with kissat and CaDiCaL (requires kissat and cadical on PATH):"
echo "   WORK=\$(mktemp -d) && mkdir -p \"\$WORK\"/{src,out,packs,cnf}"
echo "   cp src/decomp/* src/packings/{hs_common.py,verify.py,mk_general.py,hs_anneal.c} \"\$WORK/src/\""
echo "   cp out/z7_extend2_classes.txt \"\$WORK/out/\""
echo "   (cd \"\$WORK\" && python3 -B src/hs_common.py out && \\"
echo "     # Rebuild P00..P13 using the script in src/decomp/MANIFEST.md, then:"
echo "     for f in packs/P*.sol; do n=\$(basename \"\$f\" .sol); python3 -B src/prongs.py lns cnf \"\${n%%_*}\" \"\$f\"; done && \\"
echo "     ls cnf/lns_P*_del?.json | xargs -P 2 -I{} bash src/lns2_one.sh {} kissat > out/lns2_summary.txt && \\"
echo "     sed -e 's/-q --time=120/-q -t 120/' -e 's/sat_\$s/cad_\$s/g' src/lns2_one.sh > src/lns2_one_cadical.sh && \\"
echo "     ls cnf/lns_P*_del?.json | xargs -P 2 -I{} bash src/lns2_one_cadical.sh {} cadical > out/lns2_summary_cadical.txt)"
echo
echo "4. Remaining packing-search and decomposition programs (see paper/note.md and src/decomp/MANIFEST.md):"
echo "   WORK=\$(mktemp -d) && python3 -B src/packings/hs_common.py \"\$WORK\""
echo "   gcc -O3 -o \"\$WORK/z7fam\" src/packings/z7fam.c -lm"
echo "   \"\$WORK/z7fam\" \"\$WORK/hosi_z7.edges\" \"\$WORK/zeta_z7.perm\" count"
echo "   \"\$WORK/z7fam\" \"\$WORK/hosi_z7.edges\" \"\$WORK/zeta_z7.perm\" cyclic > \"\$WORK/z7_cyclic.log\""
echo "   python3 -B -O src/packings/classify.py \"\$WORK/hosi_z7.edges\" \"\$WORK/z7_cyclic.log\""
echo "   \"\$WORK/z7fam\" \"\$WORK/hosi_z7.edges\" \"\$WORK/zeta_z7.perm\" extend 3 > \"\$WORK/z7_extend3.log\""
echo "   # Parallel 3-chain extension (k = 0..7): \"\$WORK/z7fam\" \"\$WORK/hosi_z7.edges\" \"\$WORK/zeta_z7.perm\" extend 2 8 \$k"
echo "   # Simulated annealing programs: src/packings/hs_anneal.c and src/decomp/z7assign_anneal.c"
echo "   # Symmetry-type SAT specs: src/decomp/prongs.py {p1|o5|ctl} and src/decomp/mkcnf.py"
