#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "=== Step 1: SHA-256 Checksum Integrity ==="
sha256sum --strict -c CHECKSUMS.sha256

echo "=== Step 2: PDF Integrity and Content Markers ==="
PAGES="$(pdfinfo paper.pdf | awk '/^Pages:/ {print $2}')"
if [ -z "$PAGES" ] || [ "$PAGES" -lt 10 ]; then
  echo "FAIL: unexpected page count in paper.pdf: $PAGES" >&2
  exit 1
fi
echo "PDF page count: $PAGES"

PDF_TEXT="$(pdftotext paper.pdf -)"
for MARKER in \
  "PURELY NON-FREE CONFORMAL ACTIONS ON SURFACES OF ODD" \
  "Conjecture 4.10" \
  "Normal Centralizer Collapse" \
  "AGL(1, 8)" \
  "PSL(2, 8)" \
  "Computational Verification"
do
  if ! grep -F -- "$MARKER" >/dev/null <<<"$PDF_TEXT"; then
    echo "FAIL: missing expected marker in paper.pdf: $MARKER" >&2
    exit 1
  fi
done
echo "All PDF content markers verified."

echo "=== Step 3: Exact Zero-Import Computational Verification ==="
python3 verify_gpnf_actions.py

echo "=== ALL VERIFICATION CHECKS PASSED ==="
