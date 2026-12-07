#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1

echo "=== Verifying Grossman 1979 Unicyclic Ramsey Proofs ==="
echo "Python: $(python3 --version)"

echo "[1/3] Verifying SHA-256 checksums..."
sha256sum -c --strict CHECKSUMS.sha256

echo "[2/3] Running exact-integer verifier (isolated mode)..."
python3 -I src/verify_grossman.py

echo "[3/3] Re-running under PYTHONOPTIMIZE=1 (zero-assert check)..."
PYTHONOPTIMIZE=1 python3 -I -O src/verify_grossman.py

echo "=== ALL CHECKS PASSED ==="
