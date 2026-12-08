#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "[1/3] Checking SHA-256 checksums..."
sha256sum -c CHECKSUMS.sha256

echo "[2/3] Checking PDF integrity and key theorem statements..."
pdfinfo paper.pdf | grep -F "Pages:" >/dev/null
PDF_TEXT="$(pdftotext paper.pdf -)"
printf '%s\n' "$PDF_TEXT" | grep -F "Unitary-Coupled Spectral Obstructions and the Marcinkiewicz" >/dev/null
printf '%s\n' "$PDF_TEXT" | grep -F "Unitary-Coupled Spectral Master Theorem" >/dev/null
printf '%s\n' "$PDF_TEXT" | grep -F "Complete Abelian-Shift Structure Theorem" >/dev/null
printf '%s\n' "$PDF_TEXT" | grep -F "Cyclic-Shift Non-Nilpotency Lemma" >/dev/null
printf '%s\n' "$PDF_TEXT" | grep -F "Uniform Sign-Change Lemma" >/dev/null

echo "[3/3] Running exact-integer verification suite..."
python3 -B src/verify_marcinkiewicz.py

echo "ALL CHECKS PASSED."
