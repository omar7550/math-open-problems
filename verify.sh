#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

TMPBIN="$(mktemp "${TMPDIR:-/tmp}/verify_bipartite_c8.XXXXXX")"
trap 'rm -f "$TMPBIN"' EXIT

echo "=== Compiling and running Bipartite C_8 Lemma verifier ==="
g++ -std=c++17 -O3 src/verify_bipartite_c8.cpp -o "$TMPBIN"
"$TMPBIN"

echo ""
echo "=== Running finite-lemma and witness verifier ==="
python3 src/verify_all.py

echo ""
echo "=== Verification complete: ALL CHECKS PASSED ==="
