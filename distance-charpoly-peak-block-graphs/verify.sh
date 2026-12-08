#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "[1/3] Checking SHA-256 manifest..."
(cd "$DIR" && sha256sum --strict -c CHECKSUMS.sha256)

echo "[2/3] Checking paper.pdf integrity..."
if command -v pdftotext >/dev/null 2>&1; then
  PDF_TEXT="$(pdftotext "$DIR/paper.pdf" -)"
  for MARKER in \
    "EXACT UPPER BOUNDS AND UNIVERSAL LINEAR LOWER BOUNDS" \
    "Mode Comparison Lemma" \
    "Exact Path Resolvent Trace" \
    "Block-Collapse Monotonicity and Star Extremality" \
    "Exact Computational Verification"; do
    grep -F -- "$MARKER" >/dev/null <<<"$PDF_TEXT"
  done
  echo "PDF text markers verified."
else
  test -s "$DIR/paper.pdf"
  echo "paper.pdf present (pdftotext unavailable; skipped text check)."
fi

echo "[3/3] Running exact zero-import verification suite..."
python3 -B "$DIR/verify_distance_peaks.py"

echo "ALL CHECKS PASSED."
