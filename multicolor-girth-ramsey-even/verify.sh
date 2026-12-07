#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=== Running verify_girth_ramsey.py (python3 -I -B) ==="
OUT1="$(python3 -I -B "${SCRIPT_DIR}/src/verify_girth_ramsey.py")"
printf '%s\n' "${OUT1}"

echo "=== Running verify_girth_ramsey.py (python3 -I -B -O) ==="
OUT2="$(python3 -I -B -O "${SCRIPT_DIR}/src/verify_girth_ramsey.py")"
printf '%s\n' "${OUT2}"

if [ "${OUT1}" != "${OUT2}" ]; then
  echo "ERROR: -O output differed from standard output" >&2
  exit 1
fi
