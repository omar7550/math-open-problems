#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "[1/3] Checking SHA-256 checksums..."
(cd "$SCRIPT_DIR" && sha256sum -c CHECKSUMS.sha256)

echo "[2/3] Checking PDF integrity..."
pdfinfo "$SCRIPT_DIR/paper.pdf" >/dev/null
pdftotext "$SCRIPT_DIR/paper.pdf" - | grep -F "Tightness, Grassmannian Separation" >/dev/null

echo "[3/3] Running exact-arithmetic verification suite..."
python3 -B "$SCRIPT_DIR/src/verify_vscssp.py"

echo "ALL CHECKS PASSED."
