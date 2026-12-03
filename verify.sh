#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=== 1. Running exact-integer verification suite ==="
python3 -I "$ROOT/src/verify_fans.py"

echo "=== 2. Re-running under PYTHONOPTIMIZE=1 (python3 -O) ==="
PYTHONOPTIMIZE=1 python3 -I -O "$ROOT/src/verify_fans.py" > /dev/null
echo "PYTHONOPTIMIZE=1 check PASSED."

echo "=== ALL CHECKS PASSED ==="
