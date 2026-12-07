#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VERIFIER="${SCRIPT_DIR}/src/verify_linear_trees_ramsey.py"

(cd "${SCRIPT_DIR}" && sha256sum -c --strict CHECKSUMS.sha256 >/dev/null)

OUT1=""
OUT2=""
ERR1=""
ERR2=""
trap 'rm -f ${OUT1:+"$OUT1"} ${OUT2:+"$OUT2"} ${ERR1:+"$ERR1"} ${ERR2:+"$ERR2"}' EXIT
OUT1="$(mktemp)"
OUT2="$(mktemp)"
ERR1="$(mktemp)"
ERR2="$(mktemp)"

python3 -I -B "${VERIFIER}" > "${OUT1}" 2> "${ERR1}"
python3 -I -B -O "${VERIFIER}" > "${OUT2}" 2> "${ERR2}"

if [ -s "${ERR1}" ] || [ -s "${ERR2}" ]; then
    echo "ERROR: Non-empty stderr detected." >&2
    cat "${ERR1}" "${ERR2}" >&2
    exit 1
fi

if ! cmp -s "${OUT1}" "${OUT2}"; then
    echo "ERROR: Raw stdout differed between -I -B and -I -B -O runs." >&2
    exit 1
fi

cat "${OUT1}"
