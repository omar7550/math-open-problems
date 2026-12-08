#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=== 1. Verifying SHA-256 checksums ==="
(cd "$DIR" && sha256sum -c CHECKSUMS.sha256)

echo "=== 2. Verifying paper.pdf integrity ==="
pdfinfo "$DIR/paper.pdf" >/dev/null
pdftotext "$DIR/paper.pdf" - | grep -F "Question 1.5" >/dev/null
pdftotext "$DIR/paper.pdf" - | grep -F "CW-regular subdivision" >/dev/null
pdftotext "$DIR/paper.pdf" - | grep -F "229x" >/dev/null
echo "  PASS: paper.pdf readable and contains key theorems."

echo "=== 3. Running exact integer verifier ==="
python3 "$DIR/verify_cw_local_h.py"

echo "=== ALL MODULE CHECKS PASSED ==="
