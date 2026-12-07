#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "=== Stage 1: SHA-256 Checksum Integrity ==="
sha256sum -c --strict CHECKSUMS.sha256

echo "=== Stage 2: PDF Integrity Check ==="
test -s paper.pdf
head -c 5 paper.pdf | grep -qx '%PDF-'
if command -v pdfinfo >/dev/null 2>&1; then
  PAGES="$(pdfinfo paper.pdf | awk '/^Pages:/ {print $2}')"
  test -n "$PAGES" && test "$PAGES" -ge 1
  echo "paper.pdf: $PAGES pages (pdfinfo OK)"
fi

echo "=== Stage 3: Exact-Integer Verification Suite ==="
PYTHONDONTWRITEBYTECODE=1 python3 -B src/verify_nac_growth.py

echo "=== ALL VERIFICATION STAGES PASSED ==="
