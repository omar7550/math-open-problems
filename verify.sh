#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=== Verification under python3 -I -B ==="
python3 -I -B "${SCRIPT_DIR}/src/verify_short_path_ramsey.py"

echo "=== Verification under python3 -I -B -O ==="
python3 -I -B -O "${SCRIPT_DIR}/src/verify_short_path_ramsey.py"
