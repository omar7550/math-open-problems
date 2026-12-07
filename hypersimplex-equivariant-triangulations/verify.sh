#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY_FILE="$SCRIPT_DIR/src/verify_hypersimplex_equivariant.py"

OUT1=""
OUT2=""
ERR1=""
ERR2=""
trap 'rm -f ${OUT1:+"$OUT1"} ${OUT2:+"$OUT2"} ${ERR1:+"$ERR1"} ${ERR2:+"$ERR2"}' EXIT

# Stage 1: Inventory, symlink/regular-file, .git metadata, and manifest validation BEFORE running verifier code.
python3 -I -B - "$SCRIPT_DIR" <<'PY'
import configparser, os, re, shutil, subprocess, sys

root = sys.argv[1]
expected_manifest = {
    "LICENSE",
    "PAPER.pdf",
    "README.md",
    "src/verify_hypersimplex_equivariant.py",
    "verify.sh",
}
expected_files = expected_manifest | {"CHECKSUMS.sha256"}
expected_dirs = {"src"}
actual_files = set()
actual_dirs = set()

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
allowed_git_top_dirs = {
    "branches",
    "hooks",
    "info",
    "logs",
    "objects",
    "refs",
}
allowed_git_hook_samples = {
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
allowed_git_core_keys = {
    "repositoryformatversion",
    "filemode",
    "bare",
    "logallrefupdates",
    "ignorecase",
    "precomposeunicode",
    "symlinks",
    "autocrlf",
}

def is_valid_ref_content(path):
    try:
        txt = open(path, "r", encoding="latin-1" if str(path).endswith(".pdf") else "utf-8").read().strip()
    except (OSError, UnicodeDecodeError):
        return False
    return bool(
        re.fullmatch(r"ref: refs/[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)+", txt)
        and ".." not in txt
    ) or bool(re.fullmatch(r"[0-9a-fA-F]{40}|[0-9a-fA-F]{64}", txt))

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
        top_entries = os.listdir(git_dir)
    except OSError:
        return False
    for name in top_entries:
        full = os.path.join(git_dir, name)
        if os.path.islink(full):
            return False
        if os.path.isdir(full):
            if name not in allowed_git_top_dirs:
                return False
        elif os.path.isfile(full):
            if name not in allowed_git_top_files:
                return False
        else:
            return False
    if not is_valid_ref_content(head_path):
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
        for sec in cfg.sections():
            keys = set(cfg.options(sec))
            if sec == "core":
                if not keys <= allowed_git_core_keys:
                    return False
            elif sec == "extensions":
                if ver != 1 or not keys <= {"objectformat"}:
                    return False
            elif re.fullmatch(r'remote "[A-Za-z0-9._-]+"', sec):
                if not keys <= {"url", "fetch"}:
                    return False
            elif re.fullmatch(r'branch "[A-Za-z0-9._/-]+"', sec):
                if not keys <= {"remote", "merge"}:
                    return False
            elif sec == "user":
                if not keys <= {"name", "email"}:
                    return False
            else:
                return False
    except (OSError, UnicodeDecodeError, configparser.Error, ValueError):
        return False

    # Walk entire .git subtree: reject symlinks, special files, and non-standard files/directories.
    for dp, dns, fns in os.walk(git_dir):
        for dn in dns:
            full_d = os.path.join(dp, dn)
            if os.path.islink(full_d):
                return False
            rel_d = os.path.relpath(full_d, git_dir).replace(os.sep, "/")
            dparts = rel_d.split("/")
            dtop = dparts[0]
            if len(dparts) == 1:
                if dtop not in allowed_git_top_dirs:
                    return False
            elif dtop == "objects":
                if len(dparts) != 2 or (
                    dparts[1] not in {"info", "pack"} and not re.fullmatch(r"[0-9a-f]{2}", dparts[1])
                ):
                    return False
            elif dtop == "refs":
                if len(dparts) == 2:
                    if dparts[1] not in {"heads", "remotes", "tags"}:
                        return False
                elif len(dparts) >= 3 and dparts[1] in {"heads", "remotes", "tags"}:
                    if not any(sub_fns for _, _, sub_fns in os.walk(full_d)):
                        return False
                else:
                    return False
            elif dtop == "logs":
                if rel_d == "logs/refs" or (len(dparts) == 3 and dparts[1] == "refs" and dparts[2] in {"heads", "remotes", "tags"}):
                    pass
                elif len(dparts) >= 4 and dparts[1] == "refs" and dparts[2] in {"heads", "remotes", "tags"}:
                    if not any(sub_fns for _, _, sub_fns in os.walk(full_d)):
                        return False
                else:
                    return False
            else:
                return False
        for fn in fns:
            full = os.path.join(dp, fn)
            if os.path.islink(full) or not os.path.isfile(full):
                return False
            rel = os.path.relpath(full, git_dir).replace(os.sep, "/")
            parts = rel.split("/")
            top = parts[0]
            if len(parts) == 1:
                if top not in allowed_git_top_files:
                    return False
            elif top == "hooks":
                if len(parts) != 2 or parts[1] not in allowed_git_hook_samples:
                    return False
            elif top == "info":
                if len(parts) != 2 or parts[1] not in {"exclude", "refs", "packs"}:
                    return False
            elif top == "objects":
                if len(parts) != 3:
                    return False
                sub, fname = parts[1], parts[2]
                if sub == "info":
                    if fname not in {"packs", "alternates", "commit-graph"}:
                        return False
                elif sub == "pack":
                    if not re.fullmatch(r"pack-[0-9a-f]{40,64}\.(idx|pack|rev|bitmap)", fname):
                        return False
                elif re.fullmatch(r"[0-9a-f]{2}", sub):
                    if not re.fullmatch(r"[0-9a-f]{38}|[0-9a-f]{62}", fname):
                        return False
                else:
                    return False
            elif top == "refs":
                if len(parts) < 3 or parts[1] not in {"heads", "remotes", "tags"}:
                    return False
                if not is_valid_ref_content(full):
                    return False
            elif top == "logs":
                if rel == "logs/HEAD":
                    pass
                elif len(parts) >= 4 and parts[1] == "refs" and parts[2] in {"heads", "remotes", "tags"}:
                    pass
                else:
                    return False
            else:
                return False

    git_bin = shutil.which("git")
    if git_bin is None:
        return False
    git_safe = [git_bin, "--no-optional-locks", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=/dev/null", "-C", root]
    proc = subprocess.run(
        git_safe + ["rev-parse", "--git-dir"],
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
    ls_proc = subprocess.run(
        git_safe + ["ls-files"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if ls_proc.returncode != 0:
        return False
    tracked = set(line for line in ls_proc.stdout.splitlines() if line)
    if tracked != expected_files:
        return False
    st_proc = subprocess.run(
        git_safe + ["status", "--porcelain", "--untracked-files=all", "--ignored"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if st_proc.returncode != 0 or st_proc.stdout.strip() != "":
        return False
    fsck_proc = subprocess.run(
        git_safe + ["fsck", "--full", "--strict"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if fsck_proc.returncode != 0:
        return False
    return True

if os.path.islink(root):
    sys.stderr.write("INVENTORY GATE FAILED: root directory is a symlink\n")
    sys.exit(1)

for dirpath, dirnames, filenames in os.walk(root):
    if dirpath == root and ".git" in dirnames:
        if is_valid_git_dir(os.path.join(root, ".git")):
            dirnames.remove(".git")
    for dn in dirnames:
        full_d = os.path.join(dirpath, dn)
        if os.path.islink(full_d):
            sys.stderr.write(f"INVENTORY GATE FAILED: symlink directory disallowed: {dn}\n")
            sys.exit(1)
        rel_d = os.path.relpath(full_d, root).replace(os.sep, "/")
        actual_dirs.add(rel_d)
    for fn in filenames:
        full_f = os.path.join(dirpath, fn)
        if os.path.islink(full_f) or not os.path.isfile(full_f):
            sys.stderr.write(f"INVENTORY GATE FAILED: non-regular or symlink file disallowed: {fn}\n")
            sys.exit(1)
        rel = os.path.relpath(full_f, root).replace(os.sep, "/")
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

# Stage 2: Exact-arithmetic AST lint on the checksum-verified verifier before execution.
python3 -I -B - "$PY_FILE" <<'PY'
import ast, sys

src = open(sys.argv[1], "r", encoding="latin-1" if str(sys.argv[1]).endswith(".pdf") else "utf-8").read()
tree = ast.parse(src, filename=sys.argv[1])
allowed_imports = {"itertools"}
allowed_itertools_attrs = {"combinations", "permutations", "product"}
banned_names = {
    "float",
    "complex",
    "Decimal",
    "Fraction",
    "truediv",
    "pow",
    "round",
    "eval",
    "exec",
    "compile",
    "getattr",
    "setattr",
    "delattr",
    "hasattr",
    "globals",
    "locals",
    "vars",
    "dir",
    "type",
    "object",
    "open",
    "input",
    "breakpoint",
    "builtins",
    "super",
    "classmethod",
    "staticmethod",
    "property",
    "memoryview",
    "bytearray",
    "bytes",
    "float_info",
}
violations = []
for node in ast.walk(tree):
    if isinstance(node, ast.Import):
        for alias in node.names:
            if alias.name not in allowed_imports or alias.asname is not None:
                violations.append(f"disallowed import: {alias.name}")
    elif isinstance(node, ast.ImportFrom):
        violations.append(f"disallowed import-from: {node.module}")
    elif isinstance(node, ast.Assert):
        violations.append(f"assert at line {node.lineno}")
    elif isinstance(node, ast.Div):
        violations.append("true division operator '/' or '/=' disallowed")
    elif isinstance(node, ast.Pow):
        violations.append("power operator '**' or '**=' disallowed")
    elif isinstance(node, ast.MatMult):
        violations.append("matrix-multiply operator '@' disallowed")
    elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
        violations.append(f"float/complex literal at line {node.lineno}")
    elif isinstance(node, ast.Name):
        if node.id in banned_names or (node.id.startswith("__") and node.id != "__name__"):
            violations.append(f"disallowed reference '{node.id}' at line {node.lineno}")
    elif isinstance(node, ast.Attribute):
        if node.attr in banned_names or node.attr.startswith("__"):
            violations.append(f"disallowed attribute '{node.attr}' at line {node.lineno}")
        if isinstance(node.value, ast.Name) and node.value.id == "itertools" and node.attr not in allowed_itertools_attrs:
            violations.append(f"disallowed itertools attribute '{node.attr}' at line {node.lineno}")
if violations:
    sys.stderr.write("AST GATE FAILED: " + "; ".join(violations) + "\n")
    sys.exit(1)
PY

# Stage 3: Dual execution (-B and -B -O) requiring empty stderr and byte-identical stdout.
OUT1="$(mktemp)"
OUT2="$(mktemp)"
ERR1="$(mktemp)"
ERR2="$(mktemp)"

if ! python3 -I -B "$PY_FILE" >"$OUT1" 2>"$ERR1"; then
    cat "$ERR1" >&2
    exit 1
fi
if ! python3 -I -B -O "$PY_FILE" >"$OUT2" 2>"$ERR2"; then
    cat "$ERR2" >&2
    exit 1
fi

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
echo "CHECKSUMS.sha256: PASS"
