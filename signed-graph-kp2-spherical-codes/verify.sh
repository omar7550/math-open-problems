#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY_FILE="$SCRIPT_DIR/src/verify_kp2_e8.py"

OUT1=""
OUT2=""
ERR1=""
ERR2=""
trap 'rm -f ${OUT1:+"$OUT1"} ${OUT2:+"$OUT2"} ${ERR1:+"$ERR1"} ${ERR2:+"$ERR2"}' EXIT

python3 -I -B - "$PY_FILE" <<'PY'
import ast, sys

src = open(sys.argv[1], "r", encoding="latin-1" if str(sys.argv[1]).endswith(".pdf") else "utf-8").read()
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

python3 -I -B - "$SCRIPT_DIR" <<'PY'
import os, sys

root = sys.argv[1]
expected_manifest = {
    "LICENSE",
    "PAPER.pdf",
    "README.md",
    "src/verify_kp2_e8.py",
    "verify.sh",
}
expected_files = expected_manifest | {"CHECKSUMS.sha256"}

expected_dirs = {"src"}
actual_files = set()
actual_dirs = set()
for dirpath, dirnames, filenames in os.walk(root):
    if dirpath == root and ".git" in dirnames:
        git_dir = os.path.join(root, ".git")
        if (
            os.path.isfile(os.path.join(git_dir, "HEAD"))
            and os.path.isdir(os.path.join(git_dir, "objects"))
            and os.path.isdir(os.path.join(git_dir, "refs"))
        ):
            dirnames.remove(".git")
    for dn in dirnames:
        rel_d = os.path.relpath(os.path.join(dirpath, dn), root).replace(os.sep, "/")
        actual_dirs.add(rel_d)
    for fn in filenames:
        rel = os.path.relpath(os.path.join(dirpath, fn), root).replace(os.sep, "/")
        actual_files.add(rel)

if actual_files != expected_files or actual_dirs != expected_dirs:
    extra_f = sorted(actual_files - expected_files)
    missing_f = sorted(expected_files - actual_files)
    extra_d = sorted(actual_dirs - expected_dirs)
    missing_d = sorted(expected_dirs - actual_dirs)
    sys.stderr.write(
        f"INVENTORY GATE FAILED: missing_files={missing_f}, extra_files={extra_f}, "
        f"missing_dirs={missing_d}, extra_dirs={extra_d}\n"
    )
    sys.exit(1)

manifest_path = os.path.join(root, "CHECKSUMS.sha256")
seen = []
with open(manifest_path, "r", encoding="latin-1" if str(manifest_path).endswith(".pdf") else "utf-8") as fh:
    for lineno, raw in enumerate(fh, 1):
        line = raw.rstrip("\r\n")
        if not line:
            sys.stderr.write(f"MANIFEST GATE FAILED: blank line {lineno}\n")
            sys.exit(1)
        parts = line.split("  ", 1)
        if len(parts) != 2 or len(parts[0]) != 64:
            sys.stderr.write(f"MANIFEST GATE FAILED: malformed line {lineno}\n")
            sys.exit(1)
        seen.append(parts[1])

if len(seen) != len(set(seen)) or set(seen) != expected_manifest:
    sys.stderr.write(
        f"MANIFEST GATE FAILED: expected={sorted(expected_manifest)}, got={sorted(seen)}\n"
    )
    sys.exit(1)
PY

(cd "$SCRIPT_DIR" && sha256sum -c --strict CHECKSUMS.sha256 >/dev/null)
echo "CHECKSUMS.sha256: PASS"
