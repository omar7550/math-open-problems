#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=== Running exact verifier (python3 -I -B) ==="
PYTHONNOUSERSITE=1 python3 -I -B "$SCRIPT_DIR/src/verify_loose_paths_cycles.py"

echo "=== Running exact verifier (python3 -I -B -O) ==="
PYTHONNOUSERSITE=1 python3 -I -B -O "$SCRIPT_DIR/src/verify_loose_paths_cycles.py"
