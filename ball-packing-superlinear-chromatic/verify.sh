#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VERIFIER="${SCRIPT_DIR}/src/verify_ball_packing_chromatic.py"

(cd "${SCRIPT_DIR}" && sha256sum -c --strict CHECKSUMS.sha256 >/dev/null)

OUT1=""
OUT2=""
trap 'rm -f ${OUT1:+"$OUT1"} ${OUT2:+"$OUT2"}' EXIT
OUT1="$(mktemp)"
OUT2="$(mktemp)"

python3 -I -B "${VERIFIER}" > "${OUT1}"
python3 -I -B -O "${VERIFIER}" > "${OUT2}"

if ! cmp -s "${OUT1}" "${OUT2}"; then
    echo "ERROR: Raw stdout differed between -I -B and -I -B -O runs." >&2
    exit 1
fi

cat "${OUT1}"
