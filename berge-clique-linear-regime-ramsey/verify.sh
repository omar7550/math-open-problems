#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "--- Run 1: python3 -I -B ---"
python3 -I -B "$SCRIPT_DIR/src/verify_berge_clique_linear_ramsey.py"

echo "--- Run 2: python3 -I -B -O ---"
python3 -I -B -O "$SCRIPT_DIR/src/verify_berge_clique_linear_ramsey.py"
