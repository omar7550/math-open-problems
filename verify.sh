#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TMP_BIN="$(mktemp "${TMPDIR:-/tmp}/verify_bipartite_c10.XXXXXX")"
trap 'rm -f "$TMP_BIN"' EXIT

echo "[1/2] Compiling and running C++17 finite-lemma verifier (Lemma 2.3(5)(a) & Lemma 2.4 C_12 domains)..."
g++ -O3 -std=c++17 "$ROOT_DIR/src/verify_bipartite_c10.cpp" -o "$TMP_BIN"
"$TMP_BIN"

echo
echo "[2/2] Running Python finite-lemma & explicit-witness verifier (Python 3.10+)..."
python3 -I "$ROOT_DIR/src/verify_all.py"

echo
echo "VERIFICATION COMPLETE: ALL CHECKS PASSED."
