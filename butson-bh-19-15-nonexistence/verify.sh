#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

export PYTHONDONTWRITEBYTECODE=1

TMPDIR_WORK="$(mktemp -d)"
trap 'rm -rf "$TMPDIR_WORK"' EXIT

echo "=== BH(19, 15) Nonexistence Verification ==="
echo "Python: $(python3 --version)"
echo "GCC:    $(gcc --version | head -n 1)"
echo

echo "[1/4] Checking SHA-256 checksums (CHECKSUMS.sha256)..."
sha256sum -c --quiet CHECKSUMS.sha256
NUM_FILES="$(wc -l < CHECKSUMS.sha256)"
echo "  PASS: all ${NUM_FILES} files match CHECKSUMS.sha256."
echo

echo "[2/4] Verifying Step 4 GF(5) dual certificates and DRAT hashes (src/verify_all_certs.py)..."
python3 -B src/verify_all_certs.py > "$TMPDIR_WORK/verify_all_certs.out"
cat "$TMPDIR_WORK/verify_all_certs.out"
diff -u out/verify_all_certs.txt "$TMPDIR_WORK/verify_all_certs.out"
echo "  PASS: output matches out/verify_all_certs.txt exactly."
echo

echo "[3/4] Rerunning exact Step 2 Gram-graph enumeration (second-implementation/step2_audit.py)..."
python3 -B second-implementation/step2_audit.py out/step2_admissible_M.json > "$TMPDIR_WORK/step2_audit.out"
diff -u second-implementation/step2_audit.out "$TMPDIR_WORK/step2_audit.out"
echo "  PASS: 127 candidates, 43 PSD, 19 admissible; matches second-implementation/step2_audit.out byte-for-byte."
echo

echo "[4/4] Compiling and running nauty-free double-counting validation (validation/)..."
gcc -O3 -Wall -Wextra validation/count_ext.c -o "$TMPDIR_WORK/count_ext"
"$TMPDIR_WORK/count_ext" second-implementation/step3_seeds.txt "$TMPDIR_WORK/ext_counts.txt"
diff -u validation/ext_counts.txt "$TMPDIR_WORK/ext_counts.txt"
echo "  PASS: count_ext.c matches validation/ext_counts.txt (1,220 seeds) byte-for-byte."

gcc -O3 -Wall -Wextra validation/recount_comp.c -o "$TMPDIR_WORK/recount_comp"
"$TMPDIR_WORK/recount_comp" second-implementation/step3_seeds.txt "$TMPDIR_WORK/comp_recount_all.txt" 13 12 11 10 9 8
diff -u validation/comp_recount_all.txt "$TMPDIR_WORK/comp_recount_all.txt"
echo "  PASS: recount_comp.c matches validation/comp_recount_all.txt (415 seeds) byte-for-byte."

python3 -B validation/validate_nonauty.py \
  --seeds second-implementation/step3_seeds.txt \
  --reps second-implementation/step3_representatives.txt \
  --comp-log second-implementation/step3_completions.log \
  --comp-recount "$TMPDIR_WORK/comp_recount_all.txt" \
  --ext "$TMPDIR_WORK/ext_counts.txt" \
  --bundle-reps out/n19_projections.txt \
  --out-json "$TMPDIR_WORK/stabilisers.json" \
  > "$TMPDIR_WORK/t1_t3_t4_t5_t6.out"

diff -u validation/stabilisers.json "$TMPDIR_WORK/stabilisers.json"
echo "  PASS: stabilisers.json matches validation/stabilisers.json byte-for-byte."

normalize_val_out() {
  sed -E \
    -e 's/ in [0-9]+\.[0-9]+s/ in <TIME>/g' \
    -e 's/Saved results to .*\. Total elapsed: [0-9]+\.[0-9]+s/Saved results to <PATH>. Total elapsed: <TIME>/' \
    "$1"
}
diff -u <(normalize_val_out validation/t1_t3_t4_t5_t6.out) <(normalize_val_out "$TMPDIR_WORK/t1_t3_t4_t5_t6.out")
echo "  PASS: T1, T3, T4, T5, and T6 match validation/t1_t3_t4_t5_t6.out (modulo wall-clock timings)."
echo

echo "=== ALL REQUIRED CHECKS PASSED ==="
echo
echo "Optional checks (require extra tools; run from this directory without modifying tracked files):"
echo
echo "1. Check both archived Class 6 DRAT proofs with drat-trim (github.com/marijnheule/drat-trim):"
echo "   drat-trim certs/class6_rows1to5.cnf certs/class6_rows1to5.drat.bin -w"
echo "   drat-trim second-implementation/sat/audit_class6.cnf second-implementation/sat/audit_class6.kissat.drat -w"
echo
echo "2. Rerun Step 4 ranks, dual-certificate check, exhaustive 20D search, and CNF generation (requires numpy):"
echo "   python3 -B second-implementation/step4_audit.py \\"
echo "     out/n19_projections.txt \\"
echo "     certs/step4_gf5_dual_certs.json \\"
echo "     certs/class6_gf5_dual_certs.json \\"
echo "     /tmp/bh19_class6.cnf"
echo "   diff -u second-implementation/sat/audit_class6.cnf /tmp/bh19_class6.cnf"
echo
echo "3. Rerun full projection classification and n=16 control (requires nauty, e.g. libnauty.a / libnauty1.a):"
echo "   # Order-16 control (arXiv:2611.24322):"
echo "   g++ -O3 -std=c++17 -DMAXN=64 -I<nauty_inc> src/step1_control_n16.cpp <libnauty1.a> -o /tmp/step1_control_n16 && /tmp/step1_control_n16"
echo "   # First implementation (C++17 MCQ):"
echo "   g++ -O3 -std=c++17 -pthread -DMAXN=64 -I<nauty_inc> src/step3b_fast_and_save_n19.cpp <libnauty1.a> -o /tmp/step3b_fast && /tmp/step3b_fast /tmp/n19_projections.txt 4 && diff -u out/n19_projections.txt /tmp/n19_projections.txt"
echo "   # Second implementation (coloured digraph classifier):"
echo "   gcc -O3 -I<nauty_inc> second-implementation/classify.c <libnauty.a> -o /tmp/classify && /tmp/classify levels /tmp/levels.txt && diff -u second-implementation/step3_seeds.txt /tmp/levels.txt"
echo "   # For completions, run /tmp/classify complete <a> /tmp/levels.txt /tmp/comp_a<a>.txt 0 1 for a = 13, 12, 11, 10, 9, 8."
echo
echo "4. Optional comparison of stabiliser orders against pynauty (requires pynauty):"
echo "   python3 -B validation/crosscheck_nauty.py \\"
echo "     --seeds second-implementation/step3_seeds.txt \\"
echo "     --reps second-implementation/step3_representatives.txt \\"
echo "     --nonauty-json validation/stabilisers.json"
