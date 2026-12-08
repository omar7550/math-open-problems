#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=== 1. Verifying SHA-256 checksums ==="
(cd "$DIR" && sha256sum -c CHECKSUMS.sha256)

echo "=== 2. Verifying paper.pdf structure and text ==="
PDF="$DIR/paper.pdf"
PAGES="$(pdfinfo "$PDF" | awk '/^Pages:/ {print $2}')"
if [ "$PAGES" != "12" ]; then
  echo "ERROR: Expected 12 pages in paper.pdf, got $PAGES" >&2
  exit 1
fi
TEXT="$(pdftotext "$PDF" -)"
printf '%s\n' "$TEXT" | grep -F "NON-CARDINALITY-PRESERVING ISOMORPHISMS OF REDUCED" >/dev/null
printf '%s\n' "$TEXT" | grep -F "Sharp counterexample at order 5" >/dev/null
printf '%s\n' "$TEXT" | grep -F "Universal cubic distortion bound" >/dev/null
printf '%s\n' "$TEXT" | grep -F "Non-abelian infinite torsion cancellative extension" >/dev/null
echo "[PASS] paper.pdf verified ($PAGES pages, key headings present)."

echo "=== 3. Running exact integer verifier ==="
python3 "$DIR/verify_power_monoid_cardinality.py"

echo "=== ALL MODULE CHECKS PASSED ==="
