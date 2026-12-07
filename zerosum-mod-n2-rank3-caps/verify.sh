#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY_FILE="$SCRIPT_DIR/src/verify_zerosum_n2.py"

OUT1=""
OUT2=""
ERR1=""
ERR2=""
trap 'rm -f ${OUT1:+"$OUT1"} ${OUT2:+"$OUT2"} ${ERR1:+"$ERR1"} ${ERR2:+"$ERR2"}' EXIT

python3 -I -B - "$PY_FILE" <<'PY'
import ast, sys

src = open(sys.argv[1], "r", encoding="utf-8").read()
tree = ast.parse(src, filename=sys.argv[1])
allowed_imports = {"itertools", "sys"}
banned_names = {"float", "complex", "Decimal", "Fraction", "truediv", "pow", "round", "eval", "exec", "__import__"}
violations = []
for node in ast.walk(tree):
    if isinstance(node, ast.Import):
        for alias in node.names:
            if alias.name not in allowed_imports:
                violations.append(f"disallowed import: {alias.name}")
    elif isinstance(node, ast.ImportFrom):
        violations.append(f"disallowed import-from: {node.module}")
    elif isinstance(node, ast.Assert):
        violations.append(f"assert at line {node.lineno}")
    elif isinstance(node, ast.Div):
        violations.append("true division operator '/' or '/=' disallowed")
    elif isinstance(node, ast.Pow):
        violations.append("power operator '**' or '**=' disallowed")
    elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
        violations.append(f"float/complex literal at line {node.lineno}")
    elif isinstance(node, ast.Name) and node.id in banned_names:
        violations.append(f"disallowed reference '{node.id}' at line {node.lineno}")
    elif isinstance(node, ast.Attribute) and node.attr in banned_names:
        violations.append(f"disallowed attribute '{node.attr}' at line {node.lineno}")
if violations:
    sys.stderr.write("AST GATE FAILED: " + "; ".join(violations) + "\n")
    sys.exit(1)
PY

OUT1="$(mktemp)"
OUT2="$(mktemp)"
ERR1="$(mktemp)"
ERR2="$(mktemp)"

python3 -I -B "$PY_FILE" >"$OUT1" 2>"$ERR1"
python3 -I -B -O "$PY_FILE" >"$OUT2" 2>"$ERR2"

if [ -s "$ERR1" ] || [ -s "$ERR2" ]; then
    echo "Non-empty stderr detected." >&2
    cat "$ERR1" "$ERR2" >&2
    exit 1
fi

if ! cmp -s "$OUT1" "$OUT2"; then
    echo "Output mismatch between standard and -O runs." >&2
    exit 1
fi

cat "$OUT1"

(cd "$SCRIPT_DIR" && sha256sum -c --strict CHECKSUMS.sha256 >/dev/null)
echo "CHECKSUMS.sha256: PASS"
