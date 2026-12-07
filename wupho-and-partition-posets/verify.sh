#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY_FILE="$SCRIPT_DIR/src/verify_wupho_partition_posets.py"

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
import configparser, os, re, shutil, subprocess, sys

root = sys.argv[1]
expected_manifest = {
    "LICENSE",
    "PAPER.pdf",
    "README.md",
    "src/verify_wupho_partition_posets.py",
    "verify.sh",
}
expected_files = expected_manifest | {"CHECKSUMS.sha256"}

expected_dirs = {"src"}
actual_files = set()
actual_dirs = set()
allowed_git_entries = {
    "HEAD",
    "config",
    "description",
    "hooks",
    "info",
    "objects",
    "refs",
    "index",
    "packed-refs",
    "logs",
    "branches",
    "COMMIT_EDITMSG",
    "FETCH_HEAD",
    "ORIG_HEAD",
    "MERGE_HEAD",
    "MERGE_MSG",
    "shallow",
    "rr-cache",
    "worktrees",
    "modules",
}

def is_valid_git_dir(git_dir):
    if os.path.islink(git_dir):
        return False
    head_path = os.path.join(git_dir, "HEAD")
    config_path = os.path.join(git_dir, "config")
    objects_path = os.path.join(git_dir, "objects")
    refs_path = os.path.join(git_dir, "refs")
    if not (
        os.path.isfile(head_path)
        and os.path.isfile(config_path)
        and os.path.isdir(objects_path)
        and os.path.isdir(refs_path)
    ):
        return False
    try:
        entries = set(os.listdir(git_dir))
    except OSError:
        return False
    if not entries.issubset(allowed_git_entries):
        return False
    try:
        head_txt = open(head_path, "r", encoding="latin-1" if str(head_path).endswith(".pdf") else "utf-8").read().strip()
    except (OSError, UnicodeDecodeError):
        return False
    head_ok = bool(
        re.fullmatch(r"ref: refs/[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)+", head_txt)
        and ".." not in head_txt
    ) or bool(re.fullmatch(r"[0-9a-fA-F]{40}|[0-9a-fA-F]{64}", head_txt))
    if not head_ok:
        return False
    cfg = configparser.ConfigParser(interpolation=None)
    try:
        with open(config_path, "r", encoding="latin-1" if str(config_path).endswith(".pdf") else "utf-8") as cfh:
            cfg.read_file(cfh)
        if cfg.defaults() or not cfg.has_section("core") or not cfg.has_option("core", "repositoryformatversion"):
            return False
        ver = int(cfg.get("core", "repositoryformatversion").strip())
        if ver not in (0, 1):
            return False
    except (OSError, UnicodeDecodeError, configparser.Error, ValueError):
        return False
    git_bin = shutil.which("git")
    if git_bin is not None:
        proc = subprocess.run(
            [git_bin, "-C", root, "rev-parse", "--git-dir"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        if proc.returncode != 0:
            return False
        resolved = proc.stdout.strip()
        if not resolved:
            return False
        if not os.path.isabs(resolved):
            resolved = os.path.join(root, resolved)
        if os.path.realpath(resolved) != os.path.realpath(git_dir):
            return False
    return True

for dirpath, dirnames, filenames in os.walk(root):
    if dirpath == root and ".git" in dirnames:
        if is_valid_git_dir(os.path.join(root, ".git")):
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
