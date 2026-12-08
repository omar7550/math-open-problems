#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=== 1. Verifying SHA-256 checksums ==="
(cd "$SCRIPT_DIR" && sha256sum -c CHECKSUMS.sha256)

echo "=== 2. Verifying paper.pdf structure and text ==="
PDF="$SCRIPT_DIR/paper.pdf"
pdfinfo "$PDF" >/dev/null
PDF_TEXT="$(pdftotext "$PDF" -)"
printf '%s\n' "$PDF_TEXT" | grep -F "REALIZABILITY OF WEAK UPPER HOMOGENEOUS POSETS" >/dev/null
printf '%s\n' "$PDF_TEXT" | grep -F "Problem 5.22" >/dev/null
printf '%s\n' "$PDF_TEXT" | grep -F "Complete finite realizability" >/dev/null
printf '%s\n' "$PDF_TEXT" | grep -F "Disproof of the infinite analogue" >/dev/null
echo "paper.pdf verified."

echo "=== 3. Running exact-integer computational verifier ==="
python3 -B -O "$SCRIPT_DIR/verify_wupho.py"

echo "ALL CHECKS PASSED."
