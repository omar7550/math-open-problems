#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

echo "=== Running isolated verification (python3 -I -B) ==="
OUT1="$(python3 -I -B src/verify_bipartite_hypergraph_ramsey.py)"
printf '%s\n' "$OUT1"

echo "=== Running optimized isolated verification (python3 -I -B -O) ==="
OUT2="$(python3 -I -B -O src/verify_bipartite_hypergraph_ramsey.py)"
printf '%s\n' "$OUT2"

if [ "$OUT1" != "$OUT2" ]; then
    echo "[FAIL] Output mismatch between -I -B and -I -B -O runs." >&2
    exit 1
fi
