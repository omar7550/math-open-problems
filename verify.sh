#!/usr/bin/env sh
set -eu
SCRIPT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
echo "=== Running verifier (python3 -I -B) ==="
python3 -I -B "$SCRIPT_DIR/src/verify_bls_trees.py"
echo "=== Running verifier (python3 -I -B -O) ==="
python3 -I -B -O "$SCRIPT_DIR/src/verify_bls_trees.py"
