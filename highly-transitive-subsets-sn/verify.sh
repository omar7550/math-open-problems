#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

echo "=== 1. Verifying SHA-256 checksums ==="
sha256sum -c CHECKSUMS.sha256

echo "=== 2. Verifying paper.pdf metadata and extracted text ==="
PAGES="$(pdfinfo paper.pdf | awk '/^Pages:/ {print $2}')"
if [ -z "$PAGES" ] || [ "$PAGES" -lt 10 ]; then
  echo "ERROR: Unexpected page count in paper.pdf: $PAGES" >&2
  exit 1
fi
echo "paper.pdf pages: $PAGES"

TEXT="$(pdftotext paper.pdf -)"
printf '%s\n' "$TEXT" | grep -F "MAXIMALLY PARTITION-TRANSITIVE SUBSETS" >/dev/null
printf '%s\n' "$TEXT" | grep -F "Conjecture 4.2" >/dev/null
printf '%s\n' "$TEXT" | grep -F "Theorem 1.2" >/dev/null
printf '%s\n' "$TEXT" | grep -F "Multi-block parity" >/dev/null
echo "PDF text checks passed."

echo "=== 3. Running exact integer verifier ==="
python3 verify_highly_transitive_sn.py

echo "=== ALL CHECKS PASSED ==="
