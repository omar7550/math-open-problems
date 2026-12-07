#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "[1/3] Verifying SHA-256 checksums..."
sha256sum -c CHECKSUMS.sha256

echo "[2/3] Verifying PDF integrity..."
if command -v pdfinfo >/dev/null 2>&1; then
  pdfinfo paper.pdf >/dev/null
else
  head -c 5 paper.pdf | grep -q '^%PDF-'
fi

echo "[3/3] Running exact integer and algebraic-field verification suites..."
PYTHONDONTWRITEBYTECODE=1 python3 -B src/verify_convex_kn_3faces.py

echo "VERIFICATION COMPLETE: ALL CHECKS PASSED."
