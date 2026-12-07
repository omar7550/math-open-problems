#!/usr/bin/env bash
set -euo pipefail

# Resolve repository root from script location so ./verify.sh works from any CWD.
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# ------------------------------------------------------------------------------
# Stage 1: Inventory, symlink/type safety, clean-.git hygiene, and strict SHA-256
# ------------------------------------------------------------------------------
python3 -I -B - "$SCRIPT_DIR" <<'PY'
import os
import re
import shutil
import subprocess
import sys

root = sys.argv[1]

expected_files = {
    "CHECKSUMS.sha256",
    "LICENSE",
    "PAPER.pdf",
    "README.md",
    "verify.sh",
    "src/verify_leaf_path_additive.py",
}
expected_dirs = {"src"}

allowed_git_hooks_samples = {
    "applypatch-msg.sample",
    "commit-msg.sample",
    "fsmonitor-watchman.sample",
    "post-update.sample",
    "pre-applypatch.sample",
    "pre-commit.sample",
    "pre-merge-commit.sample",
    "pre-push.sample",
    "pre-rebase.sample",
    "pre-receive.sample",
    "prepare-commit-msg.sample",
    "push-to-checkout.sample",
    "sendemail-validate.sample",
    "update.sample",
}

allowed_git_top_dirs = {"hooks", "info", "objects", "refs", "logs", "branches"}
allowed_git_top_files = {"HEAD", "config", "description", "index", "packed-refs", "FETCH_HEAD", "ORIG_HEAD"}

def fail(msg: str) -> None:
    print(f"STAGE 1 FAIL: {msg}", file=sys.stderr)
    sys.exit(1)

if os.path.islink(root) or not os.path.isdir(root):
    fail("Repository root must be a regular directory")

git_dir = os.path.join(root, ".git")
has_git = os.path.lexists(git_dir)

# Walk non-.git workspace strictly without following symlinks
seen_files = set()
seen_dirs = set()
for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
    rel_dir = os.path.relpath(dirpath, root)
    if rel_dir == ".":
        # Remove .git from traversal here (validated separately below)
        if ".git" in dirnames:
            dirnames.remove(".git")
    for d in list(dirnames):
        full = os.path.join(dirpath, d)
        rel = os.path.relpath(full, root).replace(os.sep, "/")
        if os.path.islink(full):
            fail(f"Symlink directory not permitted: {rel}")
        if rel not in expected_dirs:
            fail(f"Unexpected directory in workspace: {rel}")
        seen_dirs.add(rel)
    for f in filenames:
        full = os.path.join(dirpath, f)
        rel = os.path.relpath(full, root).replace(os.sep, "/")
        if os.path.islink(full) or not os.path.isfile(full):
            fail(f"Non-regular or symlink file not permitted: {rel}")
        seen_files.add(rel)

if seen_dirs != expected_dirs:
    fail(f"Directory set mismatch: got {sorted(seen_dirs)}, expected {sorted(expected_dirs)}")
if seen_files != expected_files:
    fail(f"File inventory mismatch: got {sorted(seen_files)}, expected {sorted(expected_files)}")

# Validate .git if present (genuine clean clone only)
if has_git:
    if os.path.islink(git_dir) or not os.path.isdir(git_dir):
        fail(".git must be a regular directory, not a symlink or gitfile")

    # Strict allowlist parse of .git/config first (reject fsmonitor/hooksPath/sshCommand/include/etc.)
    cfg_path = os.path.join(git_dir, "config")
    if os.path.exists(cfg_path):
        if os.path.islink(cfg_path) or not os.path.isfile(cfg_path):
            fail(".git/config must be a regular file")
        allowed_keys = {
            "core": {
                "repositoryformatversion",
                "filemode",
                "bare",
                "logallrefupdates",
                "ignorecase",
                "precomposeunicode",
                "symlinks",
            },
            "extensions": {"objectformat", "refstorage"},
            "remote": {"url", "fetch"},
            "branch": {"remote", "merge", "vscode-merge-base"},
            "user": {"name", "email"},
        }
        section = None
        with open(cfg_path, "r", encoding="latin-1" if str(cfg_path).endswith(".pdf") else "utf-8") as fh:
            for lineno, raw in enumerate(fh, 1):
                line = raw.strip()
                if not line or line.startswith("#") or line.startswith(";"):
                    continue
                m_sec = re.fullmatch(r"\[([A-Za-z0-9-]+)(?:\s+\"([^\"]+)\")?\]", line)
                if m_sec:
                    section = m_sec.group(1).lower()
                    if section not in allowed_keys:
                        fail(f"Disallowed .git/config section [{section}] at line {lineno}")
                    continue
                if "=" not in line or section is None:
                    fail(f"Malformed .git/config line {lineno}")
                k = line.split("=", 1)[0].strip().lower()
                if k not in allowed_keys[section]:
                    fail(f"Disallowed .git/config key {section}.{k} at line {lineno}")

    # Read-only git status, tracked-file, and ref inventory checks
    git_bin = shutil.which("git")
    if not git_bin:
        fail("git binary required when verifying inside a Git clone")
    git_safe = [
        git_bin,
        "--no-optional-locks",
        "-c",
        "core.fsmonitor=false",
        "-c",
        "core.hooksPath=/dev/null",
        "-C",
        root,
    ]
    st = subprocess.run(git_safe + ["status", "--porcelain=v1", "-uall"], capture_output=True, text=True)
    if st.returncode != 0 or st.stdout.strip():
        fail(f"Git working tree is not clean:\n{st.stdout}{st.stderr}")
    ls = subprocess.run(git_safe + ["ls-files", "-z"], capture_output=True, text=True)
    if ls.returncode != 0:
        fail(f"git ls-files failed: {ls.stderr}")
    tracked = {p for p in ls.stdout.split("\0") if p}
    if tracked != expected_files:
        fail(f"Tracked git files mismatch: {sorted(tracked)}")

    # Collect genuine Git ref paths (including legitimate slash-named branches/tags/remotes)
    # so only real ref prefix directories are permitted under .git/refs and .git/logs/refs.
    fer = subprocess.run(git_safe + ["for-each-ref", "--format=%(refname)"], capture_output=True, text=True)
    if fer.returncode != 0:
        fail(f"git for-each-ref failed: {fer.stderr}")
    allowed_ref_files = set()
    allowed_ref_dirs = {"refs/heads", "refs/remotes", "refs/tags", "logs/refs/heads", "logs/refs/remotes", "logs/refs/tags"}
    for refname in (line.strip() for line in fer.stdout.splitlines() if line.strip()):
        if not re.fullmatch(r"refs/(heads|tags|remotes)/[A-Za-z0-9._/-]+", refname):
            fail(f"Unexpected git refname: {refname}")
        parts = refname.split("/")
        if any(p in ("", ".", "..") for p in parts):
            fail(f"Invalid git refname segment: {refname}")
        allowed_ref_files.add(refname)
        allowed_ref_files.add(f"logs/{refname}")
        for idx in range(2, len(parts)):
            prefix = "/".join(parts[:idx])
            allowed_ref_dirs.add(prefix)
            allowed_ref_dirs.add(f"logs/{prefix}")
    # Also permit HEAD symbolic ref targets for remotes (e.g. refs/remotes/origin/HEAD)
    # and active reflog entries in logs/refs/... that refer to valid branch names.
    rem_proc = subprocess.run(git_safe + ["remote"], capture_output=True, text=True)
    if rem_proc.returncode == 0:
        for rem_name in (line.strip() for line in rem_proc.stdout.splitlines() if line.strip()):
            if re.fullmatch(r"[A-Za-z0-9._-]+", rem_name):
                allowed_ref_dirs.add(f"refs/remotes/{rem_name}")
                allowed_ref_dirs.add(f"logs/refs/remotes/{rem_name}")
                allowed_ref_files.add(f"refs/remotes/{rem_name}/HEAD")
                allowed_ref_files.add(f"logs/refs/remotes/{rem_name}/HEAD")

    # Strict structure walk inside .git
    for dirpath, dirnames, filenames in os.walk(git_dir, followlinks=False):
        rel_dir = os.path.relpath(dirpath, git_dir).replace(os.sep, "/")
        for d in dirnames:
            full = os.path.join(dirpath, d)
            rel = d if rel_dir == "." else f"{rel_dir}/{d}"
            if os.path.islink(full) or not os.path.isdir(full):
                fail(f"Non-regular or symlink dir inside .git: {rel}")
            if rel_dir == ".":
                if d not in allowed_git_top_dirs:
                    fail(f"Unexpected top-level .git directory: {rel}")
            elif rel_dir == "objects":
                if d not in {"info", "pack"} and not re.fullmatch(r"[0-9a-f]{2}", d):
                    fail(f"Unexpected .git/objects directory: {rel}")
            elif rel_dir == "logs":
                if d != "refs":
                    fail(f"Unexpected .git/logs directory: {rel}")
            elif rel in allowed_ref_dirs:
                pass
            else:
                fail(f"Unexpected nested .git directory: {rel}")

        for f in filenames:
            full = os.path.join(dirpath, f)
            rel = f if rel_dir == "." else f"{rel_dir}/{f}"
            if os.path.islink(full) or not os.path.isfile(full):
                fail(f"Non-regular or symlink file inside .git: {rel}")
            if rel_dir == ".":
                if f not in allowed_git_top_files:
                    fail(f"Unexpected top-level .git file: {rel}")
            elif rel_dir == "hooks":
                if f not in allowed_git_hooks_samples:
                    fail(f"Unexpected .git/hooks file: {rel}")
            elif rel_dir == "info":
                if f not in {"exclude", "refs"}:
                    fail(f"Unexpected .git/info file: {rel}")
            elif rel_dir == "objects/info":
                if f not in {"packs", "alternates", "commit-graph"}:
                    fail(f"Unexpected .git/objects/info file: {rel}")
            elif rel_dir == "objects/pack":
                if not re.fullmatch(r"pack-[0-9a-f]{40}\.(pack|idx|rev|bitmap)", f):
                    fail(f"Unexpected .git/objects/pack file: {rel}")
            elif re.fullmatch(r"objects/[0-9a-f]{2}", rel_dir):
                if not re.fullmatch(r"[0-9a-f]{38}", f):
                    fail(f"Unexpected loose object file: {rel}")
            elif rel in allowed_ref_files:
                pass
            elif rel_dir == "logs":
                if f != "HEAD":
                    fail(f"Unexpected .git/logs file: {rel}")
            else:
                fail(f"Unexpected file inside .git: {rel}")

# Strict CHECKSUMS.sha256 manifest validation (exact 5 non-manifest release files)
manifest_path = os.path.join(root, "CHECKSUMS.sha256")
expected_manifest_targets = sorted(expected_files - {"CHECKSUMS.sha256"})
manifest_targets = []
with open(manifest_path, "r", encoding="latin-1" if str(manifest_path).endswith(".pdf") else "utf-8") as fh:
    for lineno, raw in enumerate(fh, 1):
        line = raw.rstrip("\n")
        m = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if not m:
            fail(f"Malformed CHECKSUMS.sha256 line {lineno}: {line!r}")
        manifest_targets.append(m.group(2))

if len(manifest_targets) != len(set(manifest_targets)):
    fail("Duplicate entries in CHECKSUMS.sha256")
if sorted(manifest_targets) != expected_manifest_targets:
    fail(f"CHECKSUMS.sha256 entries mismatch: {sorted(manifest_targets)} != {expected_manifest_targets}")
PY

(cd "$SCRIPT_DIR" && sha256sum -c --strict --quiet CHECKSUMS.sha256)

# ------------------------------------------------------------------------------
# Stage 2: Exact-arithmetic AST lint on src/verify_leaf_path_additive.py
# ------------------------------------------------------------------------------
python3 -I -B - "$SCRIPT_DIR/src/verify_leaf_path_additive.py" <<'PY'
import ast
import sys

path = sys.argv[1]
with open(path, "r", encoding="latin-1" if str(path).endswith(".pdf") else "utf-8") as fh:
    src = fh.read()
tree = ast.parse(src, filename=path)

errors = []
forbidden_names = {
    "float",
    "complex",
    "eval",
    "exec",
    "compile",
    "__import__",
    "open",
    "getattr",
    "setattr",
    "delattr",
    "pow",
    "globals",
    "locals",
    "vars",
    "dir",
    "type",
    "__builtins__",
    "builtins",
    "breakpoint",
    "input",
}

for node in ast.walk(tree):
    if isinstance(node, (ast.Import, ast.ImportFrom)):
        errors.append(f"Line {node.lineno}: imports are not allowed (pure stdlib-free exact integer script)")
    elif isinstance(node, ast.Assert):
        errors.append(f"Line {node.lineno}: assert statement not allowed")
    elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
        errors.append(f"Line {node.lineno}: float/complex literal not allowed: {node.value!r}")
    elif isinstance(node, ast.Div):
        errors.append("True division '/' not allowed (use exact integer arithmetic)")
    elif isinstance(node, ast.MatMult):
        errors.append("Matrix multiplication '@' not allowed")
    elif isinstance(node, ast.Attribute) and node.attr.startswith("__") and node.attr.endswith("__"):
        errors.append(f"Line {node.lineno}: dunder attribute access not allowed: {node.attr}")
    elif isinstance(node, ast.Name) and node.id in forbidden_names:
        errors.append(f"Line {node.lineno}: forbidden builtin/identifier reference: {node.id}")
    elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
        if not (
            isinstance(node.right, ast.Constant)
            and isinstance(node.right.value, int)
            and not isinstance(node.right.value, bool)
            and node.right.value >= 0
        ):
            errors.append(f"Line {node.lineno}: exponent of '**' must be a non-negative integer literal (use int_pow)")

if errors:
    for e in errors:
        print("STAGE 2 AST LINT FAIL:", e, file=sys.stderr)
    sys.exit(1)
PY

# ------------------------------------------------------------------------------
# Stage 3: Dual -I -B and -I -B -O deterministic exact-integer execution
# ------------------------------------------------------------------------------
TMP_OUT1="$(mktemp)"
TMP_ERR1="$(mktemp)"
TMP_OUT2="$(mktemp)"
TMP_ERR2="$(mktemp)"
trap 'rm -f "$TMP_OUT1" "$TMP_ERR1" "$TMP_OUT2" "$TMP_ERR2"' EXIT

if ! python3 -I -B "$SCRIPT_DIR/src/verify_leaf_path_additive.py" >"$TMP_OUT1" 2>"$TMP_ERR1"; then
    cat "$TMP_OUT1"
    cat "$TMP_ERR1" >&2
    exit 1
fi
if [ -s "$TMP_ERR1" ]; then
    cat "$TMP_ERR1" >&2
    echo "STAGE 3 FAIL: unexpected stderr output in -I -B run" >&2
    exit 1
fi

if ! PYTHONOPTIMIZE=1 python3 -I -B -O "$SCRIPT_DIR/src/verify_leaf_path_additive.py" >"$TMP_OUT2" 2>"$TMP_ERR2"; then
    cat "$TMP_OUT2"
    cat "$TMP_ERR2" >&2
    exit 1
fi
if [ -s "$TMP_ERR2" ]; then
    cat "$TMP_ERR2" >&2
    echo "STAGE 3 FAIL: unexpected stderr output in -I -B -O run" >&2
    exit 1
fi

if ! cmp -s "$TMP_OUT1" "$TMP_OUT2"; then
    echo "STAGE 3 FAIL: output mismatch between -I -B and -I -B -O runs" >&2
    diff -u "$TMP_OUT1" "$TMP_OUT2" >&2 || true
    exit 1
fi

cat "$TMP_OUT1"
echo "CHECKSUMS.sha256: PASS"
