#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SCRIPT="$SCRIPT_DIR/src/verify_omidi_raeisi.py"

echo "Running exact integer verifier (python3 -I -B)..."
python3 -I -B "$SCRIPT"

echo "Running exact integer verifier under PYTHONOPTIMIZE=1 (python3 -I -B -O)..."
PYTHONOPTIMIZE=1 python3 -I -B -O "$SCRIPT"
