#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "$0")" && pwd)"

echo "[1/1] Running standalone Python verification suite (Python 3.10+, isolated mode)..."
python3 -I "$DIR/src/verify_general_k.py"

echo
echo "VERIFICATION COMPLETE: ALL CHECKS PASSED."
