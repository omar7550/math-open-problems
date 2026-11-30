#!/usr/bin/env python3
"""Independent verification of the 78 symmetric designs in data/d25.jsonl.

Checks:
1. Each of the 78 entries is a 25x25 0/1 matrix whose complement is a symmetric 2-(25,9,3) design
   (and equivalently the matrix itself is a symmetric 2-(25,16,10) design), checking both rows and columns.
2. Pairwise non-isomorphism with points and blocks distinguished via nauty (dreadnaut with
   explicit bipartition coloring f=[0:24|25:49], computing canonical adjacency list and |Aut|).
3. Closure under duality (transposing the incidence matrix), checking exact match with
   the claimed dual partner and self-duality status for every design.
4. Exact match of |Aut(D)| with the claimed `aut` field for every design, plus distribution summary.
"""
import collections
import hashlib
import json
import re
import subprocess
import sys


def verify_design_params(rows):
    if len(rows) != 25 or any(len(r) != 25 for r in rows):
        return False, "not 25x25"
    if any(ch not in ("0", "1") for r in rows for ch in r):
        return False, "non-binary entry"
    # Complement: C[i][j] = 1 - D[i][j], must be symmetric 2-(25,9,3)
    C = [[1 - int(ch) for ch in r] for r in rows]
    for i in range(25):
        if sum(C[i]) != 9:
            return False, f"row {i} complement weight {sum(C[i])} != 9"
        if sum(C[r][i] for r in range(25)) != 9:
            return False, f"col {i} complement weight != 9"
    for i in range(25):
        for j in range(i + 1, 25):
            r_dot = sum(C[i][c] * C[j][c] for c in range(25))
            if r_dot != 3:
                return False, f"complement row pair ({i},{j}) dot {r_dot} != 3"
            c_dot = sum(C[r][i] * C[r][j] for r in range(25))
            if c_dot != 3:
                return False, f"complement col pair ({i},{j}) dot {c_dot} != 3"
    # Also directly check D itself is symmetric 2-(25,16,10)
    D = [[int(ch) for ch in r] for r in rows]
    for i in range(25):
        if sum(D[i]) != 16 or sum(D[r][i] for r in range(25)) != 16:
            return False, "D weight != 16"
    for i in range(25):
        for j in range(i + 1, 25):
            if sum(D[i][c] * D[j][c] for c in range(25)) != 10:
                return False, "D row meet != 10"
            if sum(D[r][i] * D[r][j] for r in range(25)) != 10:
                return False, "D col meet != 10"
    return True, "ok"


def dreadnaut_canon_and_aut(rows):
    """Run dreadnaut on the 50-vertex bipartite incidence graph of the 2-(25,9,3) complement
    with explicit partition f=[0:24|25:49] (points vs blocks distinguished).
    Returns (canonical_adj_sha256, aut_order).
    """
    lines = ["n=50 g"]
    for i in range(25):
        nbrs = [str(25 + c) for c in range(25) if rows[i][c] == "0"]
        lines.append(f"{i}: " + " ".join(nbrs) + ";")
    lines.append(".")
    lines.append("f=[0:24|25:49]")
    lines.append("c x b")
    lines.append("q")
    inp = "\n".join(lines) + "\n"
    proc = subprocess.run(["dreadnaut"], input=inp, capture_output=True, text=True, check=True)
    out = proc.stdout

    # Parse group size: e.g. "grpsize=8; ..."
    m = re.search(r"grpsize=([0-9eE.+]+);", out)
    if not m:
        raise RuntimeError(f"Could not parse grpsize from dreadnaut output:\n{out}")
    grpsize_str = m.group(1)
    aut = int(round(float(grpsize_str)))

    # Extract canonical graph printed by 'b' (lines after "cpu time = ...")
    # dreadnaut prints orbits/stats, then canonical graph lines "  0 :  25 26 ...;"
    canon_lines = []
    in_graph = False
    for line in out.splitlines():
        if re.match(r"^\s*\d+\s*:", line):
            in_graph = True
        if in_graph:
            canon_lines.append(line.strip())
    if not canon_lines:
        raise RuntimeError(f"Could not extract canonical graph from dreadnaut:\n{out}")
    canon_text = "\n".join(canon_lines)
    # Normalize whitespace inside canonical adjacency representation
    canon_norm = " ".join(canon_text.split())
    canon_hash = hashlib.sha256(canon_norm.encode()).hexdigest()
    return canon_hash, aut, canon_norm


def transpose_rows(rows):
    return ["".join(rows[i][c] for i in range(25)) for c in range(25)]


def main():
    path = sys.argv[1]
    designs = [json.loads(line) for line in open(path) if line.strip()]
    print(f"Loaded {len(designs)} designs from {path}")
    assert len(designs) == 78, f"Expected 78 designs, got {len(designs)}"

    param_ok = 0
    aut_mismatches = []
    canon_to_name = {}
    name_to_canon = {}
    name_to_aut = {}
    aut_hist = collections.Counter()

    for d in designs:
        name = d["name"]
        rows = d["rows"]
        ok, msg = verify_design_params(rows)
        if not ok:
            print(f"FAIL params {name}: {msg}")
            sys.exit(1)
        param_ok += 1

        chash, aut, _ = dreadnaut_canon_and_aut(rows)
        name_to_canon[name] = chash
        name_to_aut[name] = aut
        aut_hist[aut] += 1
        if aut != d.get("aut"):
            aut_mismatches.append((name, d.get("aut"), aut))
        if chash in canon_to_name:
            print(f"FAIL duplicate isomorphism class: {name} == {canon_to_name[chash]}")
            sys.exit(1)
        canon_to_name[chash] = name

    print(f"Parameter check (both 2-(25,9,3) complement and 2-(25,16,10) D): {param_ok}/78 PASS")
    print(f"Distinct canonical forms (points/blocks distinguished): {len(canon_to_name)}/78 PASS")
    print(f"Aut order mismatches vs claimed: {len(aut_mismatches)}")
    if aut_mismatches:
        print("  Mismatches:", aut_mismatches)
        sys.exit(1)
    print("Aut order distribution:", dict(sorted(aut_hist.items())))

    # Check duality closure and claimed dual / selfdual fields
    dual_mismatches = []
    self_dual_count = 0
    dual_pairs = set()
    listed40_self = 0
    listed40_pairs = set()
    other38_self = 0
    other38_pairs = set()

    for idx, d in enumerate(designs, 1):
        name = d["name"]
        trows = transpose_rows(d["rows"])
        thash, taut, _ = dreadnaut_canon_and_aut(trows)
        if thash not in canon_to_name:
            print(f"FAIL duality not closed: transpose of {name} not in list!")
            sys.exit(1)
        partner = canon_to_name[thash]
        if taut != name_to_aut[name]:
            print(f"FAIL transpose aut mismatch for {name}: {taut} vs {name_to_aut[name]}")
            sys.exit(1)
        is_sd = (partner == name)
        if partner != d.get("dual") or is_sd != d.get("selfdual"):
            dual_mismatches.append((name, d.get("dual"), partner, d.get("selfdual"), is_sd))
        if is_sd:
            self_dual_count += 1
            if idx <= 40:
                listed40_self += 1
            else:
                other38_self += 1
        else:
            pair = tuple(sorted((name, partner)))
            dual_pairs.add(pair)
            if idx <= 40:
                listed40_pairs.add(pair)
            else:
                other38_pairs.add(pair)

    print(f"Duality closure: 78/78 PASS, mismatches vs claimed: {len(dual_mismatches)}")
    if dual_mismatches:
        print("  Mismatches:", dual_mismatches)
        sys.exit(1)
    print(f"Self-dual: {self_dual_count}, dual pairs: {len(dual_pairs)} (total {self_dual_count + 2*len(dual_pairs)})")
    print(f"  Designs 1..40 (|Aut|>1): {listed40_self} self-dual, {len(listed40_pairs)} dual pairs")
    print(f"  Designs 41..78 (|Aut|=1): {other38_self} self-dual, {len(other38_pairs)} dual pairs")

    # Verify designs 1..40 have |Aut|>1 and 41..78 have |Aut|=1
    assert all(name_to_aut[designs[i]["name"]] > 1 for i in range(40))
    assert all(name_to_aut[designs[i]["name"]] == 1 for i in range(40, 78))
    print("All Check B assertions PASSED.")


if __name__ == "__main__":
    main()
