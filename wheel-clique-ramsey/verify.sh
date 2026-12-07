#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

python3 -I -B src/verify_wheel_clique.py
python3 -I -B -O src/verify_wheel_clique.py
