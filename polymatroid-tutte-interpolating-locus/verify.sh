#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

sha256sum --strict -c CHECKSUMS.sha256
python3 -B verify_polymatroid_tutte.py
