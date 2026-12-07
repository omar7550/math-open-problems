#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

echo "==> Checking SHA-256 checksums"
sha256sum -c --strict CHECKSUMS.sha256

echo "==> Running exact verifier (python3 -I -B)"
python3 -I -B src/verify_loose_cycles.py

echo "==> Re-running exact verifier under -O (python3 -I -B -O)"
python3 -I -B -O src/verify_loose_cycles.py
