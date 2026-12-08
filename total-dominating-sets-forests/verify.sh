#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=== 1. Verifying SHA-256 checksums ==="
(cd "$SCRIPT_DIR" && sha256sum -c CHECKSUMS.sha256)

echo "=== 2. Verifying paper.pdf structure and text ==="
PDF="$SCRIPT_DIR/paper.pdf"
pdfinfo "$PDF" >/dev/null
PDF_TEXT="$(pdftotext "$PDF" -)"
printf '%s\n' "$PDF_TEXT" | grep -F "REFUTING THE EXTREMALITY AND STABILITY QUESTIONS FOR" >/dev/null
printf '%s\n' "$PDF_TEXT" | grep -F "MINIMUM TOTAL DOMINATING SETS IN FORESTS" >/dev/null
printf '%s\n' "$PDF_TEXT" | grep -F "G(5, 28, 6)" >/dev/null
printf '%s\n' "$PDF_TEXT" | grep -F "D(4, 4; 1)" >/dev/null
printf '%s\n' "$PDF_TEXT" | grep -F "Question 4.1" >/dev/null
printf '%s\n' "$PDF_TEXT" | grep -F "Question 4.2" >/dev/null
echo "paper.pdf verified."

echo "=== 3. Running exact-integer computational verifier ==="
python3 -B -O "$SCRIPT_DIR/verify_tds.py"

echo "ALL CHECKS PASSED."
