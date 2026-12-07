#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
SCRIPT="$ROOT_DIR/src/verify_erdos614.py"

python3 -I -B - "$SCRIPT" <<'PY'
import ast, sys

path = sys.argv[1]
with open(path, "r", encoding="utf-8") as fh:
    src = fh.read()

tree = ast.parse(src, filename=path)
for node in ast.walk(tree):
    if isinstance(node, ast.Assert):
        raise SystemExit(f"Forbidden assert statement at line {node.lineno}")
    if isinstance(node, ast.Div):
        raise SystemExit("Forbidden true-division operator '/'")
    if isinstance(node, ast.Constant) and isinstance(node.value, float):
        raise SystemExit(f"Forbidden float literal {node.value!r} at line {node.lineno}")
    if isinstance(node, ast.Name) and node.id == "float":
        raise SystemExit(f"Forbidden float reference at line {node.lineno}")
PY

TMP_OUT1=""
TMP_OUT2=""
TMP_ERR1=""
TMP_ERR2=""
trap 'rm -f ${TMP_OUT1:+"$TMP_OUT1"} ${TMP_OUT2:+"$TMP_OUT2"} ${TMP_ERR1:+"$TMP_ERR1"} ${TMP_ERR2:+"$TMP_ERR2"}' EXIT
TMP_OUT1="$(mktemp)"
TMP_OUT2="$(mktemp)"
TMP_ERR1="$(mktemp)"
TMP_ERR2="$(mktemp)"

python3 -I -B "$SCRIPT" >"$TMP_OUT1" 2>"$TMP_ERR1"
python3 -I -B -O "$SCRIPT" >"$TMP_OUT2" 2>"$TMP_ERR2"

if [[ -s "$TMP_ERR1" || -s "$TMP_ERR2" ]]; then
    echo "Non-empty stderr from verification script" >&2
    cat "$TMP_ERR1" "$TMP_ERR2" >&2
    exit 1
fi

if ! cmp -s "$TMP_OUT1" "$TMP_OUT2"; then
    echo "Output mismatch between standard and -O Python runs" >&2
    exit 1
fi

cat "$TMP_OUT1"

(cd "$ROOT_DIR" && sha256sum -c --strict CHECKSUMS.sha256 >/dev/null)
echo "CHECKSUMS.sha256: PASS"
