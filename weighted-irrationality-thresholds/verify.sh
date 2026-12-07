#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
readonly SCRIPT_DIR
readonly VERIFIER="$SCRIPT_DIR/src/verify_weighted_irrationality.py"
readonly CHECKSUMS="$SCRIPT_DIR/CHECKSUMS.sha256"
readonly PDF_FILE="$SCRIPT_DIR/paper.pdf"

echo "=== Stage 1: Inventory, Symlink, PDF, Git Hygiene, and SHA-256 Verification ==="
python3 -I -B - "$SCRIPT_DIR" << 'PYEOF'
import os
import re
import subprocess
import sys

root = sys.argv[1]

expected_files = {
    "CHECKSUMS.sha256",
    "LICENSE",
    "README.md",
    "paper.pdf",
    "src/verify_weighted_irrationality.py",
    "verify.sh",
}
expected_dirs = {"src"}

found_files = set()
found_dirs = set()
has_git_dir = False

for dirpath, dirnames, filenames in os.walk(root, topdown=True, followlinks=False):
    rel_dir = os.path.relpath(dirpath, root)
    if rel_dir == ".":
        if ".git" in dirnames:
            git_path = os.path.join(dirpath, ".git")
            if os.path.islink(git_path):
                raise SystemExit("FAIL: .git must not be a symlink")
            has_git_dir = True
            dirnames.remove(".git")
        if ".git" in filenames:
            raise SystemExit("FAIL: unexpected .git file (must not be a gitlink)")
    for d in list(dirnames):
        full = os.path.join(dirpath, d)
        if os.path.islink(full):
            raise SystemExit(f"FAIL: symlink directory detected: {full}")
        rel = d if rel_dir == "." else os.path.join(rel_dir, d)
        found_dirs.add(rel.replace(os.sep, "/"))
    for f in filenames:
        full = os.path.join(dirpath, f)
        if os.path.islink(full):
            raise SystemExit(f"FAIL: symlink file detected: {full}")
        if not os.path.isfile(full):
            raise SystemExit(f"FAIL: non-regular file detected: {full}")
        rel = f if rel_dir == "." else os.path.join(rel_dir, f)
        found_files.add(rel.replace(os.sep, "/"))

if found_dirs != expected_dirs:
    raise SystemExit(f"FAIL: unexpected directories: found={sorted(found_dirs)} expected={sorted(expected_dirs)}")
if found_files != expected_files:
    raise SystemExit(f"FAIL: unexpected files: found={sorted(found_files)} expected={sorted(expected_files)}")

# Verify paper.pdf is non-empty and starts with %PDF-
pdf_path = os.path.join(root, "paper.pdf")
with open(pdf_path, "rb") as fh:
    header = fh.read(5)
    fh.seek(0, os.SEEK_END)
    pdf_size = fh.tell()
if header != b"%PDF-" or pdf_size < 1024:
    raise SystemExit(f"FAIL: paper.pdf invalid header={header!r} size={pdf_size}")

# If a standalone .git directory exists at SCRIPT_DIR, run strict git-dir hygiene
if has_git_dir:
    git_dir = os.path.join(root, ".git")
    for dp, dns, fns in os.walk(git_dir, followlinks=False):
        for name in dns + fns:
            p = os.path.join(dp, name)
            if os.path.islink(p):
                raise SystemExit(f"FAIL: symlink inside .git: {p}")
    # Verify git working tree is clean and inspect refs via git for-each-ref
    res = subprocess.run(
        ["git", "-C", root, "status", "--porcelain=v1"],
        check=True,
        capture_output=True,
        text=True,
    )
    if res.stdout.strip():
        raise SystemExit(f"FAIL: dirty git working tree:\n{res.stdout}")
    refs_res = subprocess.run(
        ["git", "-C", root, "for-each-ref", "--format=%(refname)"],
        check=True,
        capture_output=True,
        text=True,
    )
    allowed_refs = {line.strip() for line in refs_res.stdout.splitlines() if line.strip()}
    allowed_git_top_files = {
        "HEAD",
        "config",
        "description",
        "index",
        "packed-refs",
        "FETCH_HEAD",
        "ORIG_HEAD",
        "COMMIT_EDITMSG",
    }
    allowed_git_top_dirs = {"branches", "hooks", "info", "logs", "objects", "refs"}
    for entry in os.listdir(git_dir):
        full = os.path.join(git_dir, entry)
        if os.path.isdir(full):
            if entry not in allowed_git_top_dirs:
                raise SystemExit(f"FAIL: unexpected directory in .git: {entry}")
        else:
            if entry not in allowed_git_top_files:
                raise SystemExit(f"FAIL: unexpected file in .git: {entry}")
    # Verify every ref file under .git/refs corresponds to a known ref and no unexpected empty dirs exist
    refs_root = os.path.join(git_dir, "refs")
    if os.path.isdir(refs_root):
        standard_ref_dirs = {"heads", "tags", "remotes"}
        for dp, dns, fns in os.walk(refs_root, followlinks=False):
            rel = os.path.relpath(dp, git_dir).replace(os.sep, "/")
            for f in fns:
                ref_name = f"{rel}/{f}"
                if ref_name not in allowed_refs:
                    raise SystemExit(f"FAIL: unexpected file under .git/refs: {ref_name}")
            if dp != refs_root:
                rel_sub = os.path.relpath(dp, refs_root).replace(os.sep, "/")
                if not dns and not fns and rel_sub not in standard_ref_dirs:
                    raise SystemExit(f"FAIL: unexpected empty directory under .git/refs: {rel_sub}")

# Strict CHECKSUMS.sha256 format and manifest completeness check
checksum_path = os.path.join(root, "CHECKSUMS.sha256")
with open(checksum_path, "r", encoding="utf-8") as fh:
    lines = [line.rstrip("\n") for line in fh]

expected_manifest_files = sorted(expected_files - {"CHECKSUMS.sha256"})
manifest_files = []
line_re = re.compile(r"^[0-9a-f]{64}  (.+)$")
for line in lines:
    m = line_re.match(line)
    if not m:
        raise SystemExit(f"FAIL: malformed CHECKSUMS.sha256 line: {line!r}")
    manifest_files.append(m.group(1))

if sorted(manifest_files) != expected_manifest_files or len(manifest_files) != len(expected_manifest_files):
    raise SystemExit(
        f"FAIL: CHECKSUMS.sha256 file list mismatch: found={manifest_files} expected={expected_manifest_files}"
    )

print(f"Inventory OK (6 files, paper.pdf={pdf_size} bytes, git_checked={has_git_dir}).")
PYEOF

(cd "$SCRIPT_DIR" && sha256sum -c --strict "$CHECKSUMS")

echo "=== Stage 2: Exact-Arithmetic Static AST Lint ==="
python3 -I -B - "$VERIFIER" << 'PYEOF'
import ast
import sys

path = sys.argv[1]
with open(path, "r", encoding="utf-8") as fh:
    source = fh.read()

tree = ast.parse(source, filename=path)

forbidden_names = {
    "eval",
    "exec",
    "compile",
    "__import__",
    "open",
    "float",
    "complex",
    "round",
    "pow",
    "getattr",
    "setattr",
    "delattr",
    "globals",
    "locals",
    "vars",
    "breakpoint",
    "input",
    "memoryview",
    "type",
    "object",
    "super",
    "classmethod",
    "staticmethod",
    "property",
    "dir",
    "id",
    "hash",
    "chr",
    "ord",
}

errors = []
for node in ast.walk(tree):
    if isinstance(node, (ast.Import, ast.ImportFrom)):
        errors.append(f"line {node.lineno}: import statement forbidden")
    elif isinstance(node, ast.Assert):
        errors.append(f"line {node.lineno}: assert statement forbidden")
    elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
        errors.append(f"line {node.lineno}: float/complex literal forbidden: {node.value!r}")
    elif isinstance(node, ast.Div):
        errors.append("true division '/' forbidden")
    elif isinstance(node, ast.Pow):
        errors.append("exponentiation operator '**' forbidden (use int_pow)")
    elif isinstance(node, ast.Attribute) and node.attr.startswith("__") and node.attr.endswith("__"):
        errors.append(f"line {node.lineno}: dunder attribute forbidden: {node.attr}")
    elif isinstance(node, ast.Name) and node.id in forbidden_names:
        errors.append(f"line {node.lineno}: forbidden builtin/name: {node.id}")

if errors:
    raise SystemExit("FAIL: AST lint errors:\n" + "\n".join(errors))

print("AST lint PASS: zero imports, zero floats/complex, zero '/', zero '**', zero assert, zero forbidden names.")
PYEOF

echo "=== Stage 3: Dual Isolated Exact-Integer Execution (-I -B and -I -B -O) ==="
OUT_NORMAL="$(python3 -I -B "$VERIFIER")"
printf '%s\n' "$OUT_NORMAL"
OUT_OPT="$(python3 -I -B -O "$VERIFIER")"
if [[ "$OUT_NORMAL" != "$OUT_OPT" ]]; then
    echo "FAIL: output mismatch between -I -B and -I -B -O runs" >&2
    exit 1
fi

if find "$SCRIPT_DIR" -name '__pycache__' -o -name '*.pyc' | grep -q .; then
    echo "FAIL: bytecode artifacts created during verification" >&2
    exit 1
fi

echo "=== ALL VERIFICATION STAGES PASSED ==="
