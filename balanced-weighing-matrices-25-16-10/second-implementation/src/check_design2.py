#!/usr/bin/env python3
"""Independent Check C: Design 2 signings, integer checks, and exact group-action classification.

Does not reuse any first-implementation code or double-cover nauty trick for classifying signings:
- Reads the 64 signings found by our independent column-oriented solver (bw25_colsolve).
- Computes the exact automorphism group Aut(D) (order 8) and full duality group Aut(D) U AntiAut(D)
  (order 16) via dreadnaut generators, verifying every single group element directly on D.
- Classifies the 64 signings into exact orbits under Aut(D) + row/col negations, and under
  Aut(D) + transposition + row/col negations, by explicitly applying each permutation/transposition
  and re-normalizing onto a fixed spanning tree.
- Checks every archived matrix in data/bw25_classes.jsonl, data/d25_02_reps*.jsonl,
  data/d25_02_signings*.jsonl, and data/d25_signed0.jsonl in exact integer arithmetic, and compares
  the 16 classes and 8 transpose pairs against data/bw25_classes.jsonl.
"""
import collections
import json
import re
import subprocess
import sys


V = 25


def verify_bw_int(M, D):
    """Exact integer verification of M M^T = 16 I, M^T M = 16 I, support(M) = D, entries in {-1,0,1}."""
    for i in range(V):
        for j in range(V):
            val = M[i][j]
            if val not in (-1, 0, 1):
                return False, f"bad entry {val}"
            if (val != 0) != (D[i][j] == 1):
                return False, f"support mismatch at ({i},{j})"
    for i in range(V):
        for j in range(V):
            want = 16 if i == j else 0
            rd = sum(M[i][k] * M[j][k] for k in range(V))
            cd = sum(M[k][i] * M[k][j] for k in range(V))
            if rd != want or cd != want:
                return False, f"orthogonality fail at ({i},{j}): row={rd}, col={cd}"
    return True, "ok"


def build_bfs_tree(D, root=0):
    seen_p, seen_b = {root}, set()
    tree = []
    q = [("p", root)]
    qi = 0
    while qi < len(q):
        t, x = q[qi]
        qi += 1
        if t == "p":
            for c in range(V):
                if D[x][c] and c not in seen_b:
                    seen_b.add(c)
                    tree.append((x, c))
                    q.append(("b", c))
        else:
            for i in range(V):
                if D[i][x] and i not in seen_p:
                    seen_p.add(i)
                    tree.append((i, x))
                    q.append(("p", i))
    assert len(tree) == 2 * V - 1
    return tree


def gauge_normalize(M, tree, D):
    """Unique gauge representative with all tree edges set to +1. Returns canonical tuple of ints."""
    adj = collections.defaultdict(list)
    for r, c in tree:
        adj[("p", r)].append(("b", c, M[r][c]))
        adj[("b", c)].append(("p", r, M[r][c]))
    rsign = {}
    csign = {}
    root_p = tree[0][0]
    rsign[root_p] = 1
    q = [("p", root_p)]
    qi = 0
    while qi < len(q):
        kind, x = q[qi]
        qi += 1
        for nkind, y, val in adj[(kind, x)]:
            assert val in (-1, 1)
            if nkind == "b" and y not in csign:
                csign[y] = rsign[x] * val
                q.append(("b", y))
            elif nkind == "p" and y not in rsign:
                rsign[y] = csign[x] * val
                q.append(("p", y))
    assert len(rsign) == V and len(csign) == V
    out = []
    for i in range(V):
        row = []
        for c in range(V):
            if D[i][c]:
                row.append(M[i][c] * rsign[i] * csign[c])
            else:
                row.append(0)
        out.append(tuple(row))
    for r, c in tree:
        assert out[r][c] == 1
    return tuple(out)


def parse_dreadnaut_generators(D, mark_sides):
    """Run dreadnaut on the 50-vertex bipartite incidence graph of D.
    Returns list of permutations on 0..49 generating the automorphism group."""
    lines = ["n=50 g"]
    for i in range(V):
        nbrs = [str(V + c) for c in range(V) if D[i][c]]
        lines.append(f"{i}: " + " ".join(nbrs) + ";")
    lines.append(".")
    if mark_sides:
        lines.append("f=[0:24|25:49]")
    lines.append("x q")
    proc = subprocess.run(["dreadnaut"], input="\n".join(lines) + "\n", capture_output=True, text=True, check=True)
    out = proc.stdout
    m = re.search(r"grpsize=([0-9eE.+]+);", out)
    assert m, f"No grpsize in:\n{out}"
    grpsize = int(round(float(m.group(1))))

    # Parse cycle strings printed before "level" / "1 orbit" / "grpsize"
    gens = []
    cur_cycles = ""
    for line in out.splitlines():
        if "grpsize=" in line or "level" in line or "orbit" in line or "cpu time" in line:
            if cur_cycles.strip():
                gens.append(cur_cycles.strip())
                cur_cycles = ""
            continue
        if "(" in line:
            if line.startswith("("):
                if cur_cycles.strip():
                    gens.append(cur_cycles.strip())
                cur_cycles = line.strip()
            else:
                cur_cycles += " " + line.strip()
    if cur_cycles.strip():
        gens.append(cur_cycles.strip())

    perms = []
    for gstr in gens:
        p = list(range(50))
        for cyc in re.findall(r"\(([^)]+)\)", gstr):
            nums = [int(x) for x in cyc.split()]
            for k in range(len(nums)):
                p[nums[k]] = nums[(k + 1) % len(nums)]
        perms.append(tuple(p))
    return perms, grpsize


def generate_group(gens, n=50):
    ident = tuple(range(n))
    seen = {ident}
    q = [ident]
    while q:
        g = q.pop()
        for gen in gens:
            h = tuple(gen[g[i]] for i in range(n))
            if h not in seen:
                seen.add(h)
                q.append(h)
    return seen


def apply_sym(M, perm):
    """Apply a 50-vertex incidence-graph automorphism perm to matrix M.
    If perm maps {0..24} -> {0..24} (automorphism): M'[perm[i]][perm[25+c]-25] = M[i][c].
    If perm swaps {0..24} <-> {25..49} (anti-automorphism / duality):
      point i -> block perm[i]-25, block c -> point perm[25+c], so M'[perm[25+c]][perm[i]-25] = M[i][c].
    """
    swaps = perm[0] >= V
    M2 = [[0] * V for _ in range(V)]
    if not swaps:
        for i in range(V):
            assert perm[i] < V and perm[V + i] >= V
        for i in range(V):
            pi = perm[i]
            for c in range(V):
                M2[pi][perm[V + c] - V] = M[i][c]
    else:
        for i in range(V):
            assert perm[i] >= V and perm[V + i] < V
        for i in range(V):
            bc = perm[i] - V
            for c in range(V):
                pr = perm[V + c]
                M2[pr][bc] = M[i][c]
    return M2


def mat_from_rowmasks(D, masks):
    M = [[0] * V for _ in range(V)]
    for i in range(V):
        for c in range(V):
            if D[i][c]:
                M[i][c] = -1 if ((masks[i] >> c) & 1) else 1
    return M


def mat_from_bw_strings(mat_strs):
    mp = {"0": 0, "+": 1, "-": -1}
    return [[mp[ch] for ch in r] for r in mat_strs]


def mat_from_z2(rows, z2):
    M = [[0] * V for _ in range(V)]
    for i in range(V):
        for c in range(V):
            if rows[i][c] == "1":
                M[i][c] = -1 if z2[f"{i},{c}"] else 1
    return M


def main():
    data_dir = sys.argv[1]
    sol_file = sys.argv[2]

    d25 = {json.loads(l)["name"]: json.loads(l) for l in open(f"{data_dir}/d25.jsonl") if l.strip()}
    d02 = d25["d25_02"]
    D = [[int(ch) for ch in r] for r in d02["rows"]]

    # 1. Load solutions from our independent bw25_colsolve
    raw_sols = []
    for line in open(sol_file):
        if line.startswith("SOL "):
            parts = line.split()
            masks = [int(x) for x in parts[2:]]
            assert len(masks) == V
            M = mat_from_rowmasks(D, masks)
            ok, msg = verify_bw_int(M, D)
            assert ok, f"Independent solver solution failed int check: {msg}"
            raw_sols.append(M)
    print(f"Loaded {len(raw_sols)} solutions from bw25_colsolve; all passed exact integer check.")
    assert len(raw_sols) == 64, f"Expected 64 signings, got {len(raw_sols)}"

    # Normalize onto BFS tree from row 0 (just to put all matrices in a canonical gauge space)
    tree0 = build_bfs_tree(D, root=0)
    norm_sols = [gauge_normalize(M, tree0, D) for M in raw_sols]
    sol_set = set(norm_sols)
    assert len(sol_set) == 64, f"Expected 64 gauge-distinct signings, got {len(sol_set)}"
    print("Gauge-distinct signings found by independent solver: 64 PASS")

    # 2. Compute Aut(D) and Aut(D) U AntiAut(D) and verify EVERY element on D
    aut_gens, aut_size = parse_dreadnaut_generators(D, mark_sides=True)
    aut_grp = generate_group(aut_gens, 50)
    assert len(aut_grp) == aut_size == 8, f"Expected |Aut|=8, got {len(aut_grp)} / {aut_size}"
    for g in aut_grp:
        assert apply_sym(D, g) == D, "Aut element does not preserve D"

    full_gens, full_size = parse_dreadnaut_generators(D, mark_sides=False)
    full_grp = generate_group(full_gens, 50)
    assert len(full_grp) == full_size == 16, f"Expected |Full|=16, got {len(full_grp)} / {full_size}"
    for g in full_grp:
        assert apply_sym(D, g) == D, "Full group element does not preserve D"
    anti_elems = [g for g in full_grp if g[0] >= V]
    assert len(anti_elems) == 8
    print("Verified |Aut(d25_02)| = 8 and |Aut U AntiAut| = 16 directly on incidence matrix.")

    # 3. Compute exact orbits under Aut(D) + gauge
    def compute_orbits(elems, grp):
        remaining = set(elems)
        orbits = []
        elem_to_orb = {}
        while remaining:
            rep = min(remaining)
            orb = set()
            for g in grp:
                img = gauge_normalize(apply_sym(rep, g), tree0, D)
                assert img in elems, "Group action left the 64-signing set!"
                orb.add(img)
            oid = len(orbits)
            orbits.append(orb)
            for x in orb:
                elem_to_orb[x] = oid
            remaining -= orb
        return orbits, elem_to_orb

    aut_orbits, sol_to_aut = compute_orbits(sol_set, aut_grp)
    full_orbits, sol_to_full = compute_orbits(sol_set, full_grp)
    aut_sizes = sorted(len(o) for o in aut_orbits)
    full_sizes = sorted(len(o) for o in full_orbits)
    print(f"Orbits under Aut(D) + row/col negations: {len(aut_orbits)} (sizes: {aut_sizes})")
    print(f"Orbits under Aut(D) + transposition + row/col negations: {len(full_orbits)} (sizes: {full_sizes})")
    assert len(aut_orbits) == 16 and aut_sizes == [4] * 16
    assert len(full_orbits) == 8 and full_sizes == [8] * 8

    # Check whether any of the 16 Aut-orbits is self-transpose
    self_trans = 0
    anti0 = anti_elems[0]
    for oid, orb in enumerate(aut_orbits):
        rep = next(iter(orb))
        t_img = gauge_normalize(apply_sym(rep, anti0), tree0, D)
        if sol_to_aut[t_img] == oid:
            self_trans += 1
    print(f"Self-transpose Aut-orbits: {self_trans} (expected 0)")
    assert self_trans == 0

    # 4. Compare exact 64-set against archived signings files
    for fname in ("d25_02_signings.jsonl", "d25_02_signings_E2.jsonl"):
        recs = [json.loads(l) for l in open(f"{data_dir}/{fname}") if l.strip()]
        aset = set()
        for r in recs:
            M = mat_from_z2(r["rows"], r["z2"])
            ok, msg = verify_bw_int(M, D)
            assert ok, f"{fname} {r['name']} failed int check: {msg}"
            aset.add(gauge_normalize(M, tree0, D))
        assert len(recs) == 64 and aset == sol_set, f"Mismatch with {fname}"
        print(f"Archived {fname}: 64/64 integer PASS, exact set match with our 64 signings PASS")

    # 5. Check every archived matrix in bw25_classes.jsonl, d25_02_reps*.jsonl, d25_signed0.jsonl
    bw_recs = [json.loads(l) for l in open(f"{data_dir}/bw25_classes.jsonl") if l.strip()]
    assert len(bw_recs) == 16
    seen_aut_orbs = {}
    pair_to_full_orbs = collections.defaultdict(set)
    for r in bw_recs:
        M = mat_from_bw_strings(r["matrix"])
        ok, msg = verify_bw_int(M, D)
        assert ok, f"bw25_classes {r['name']} failed int check: {msg}"
        nm = gauge_normalize(M, tree0, D)
        assert nm in sol_set, f"bw25_classes {r['name']} not in our 64 signings!"
        oid = sol_to_aut[nm]
        fid = sol_to_full[nm]
        assert oid not in seen_aut_orbs, f"Duplicate class in bw25_classes: {r['name']}"
        seen_aut_orbs[oid] = r["name"]
        pair_to_full_orbs[r["pair"]].add(fid)
    assert len(seen_aut_orbs) == 16
    # Verify pair field matches our exact 8 full (transposition) orbits 1-to-1
    assert len(pair_to_full_orbs) == 8
    all_fids = set()
    for pval, fids in pair_to_full_orbs.items():
        assert len(fids) == 1, f"Pair {pval} spans multiple transposition orbits!"
        all_fids |= fids
    assert len(all_fids) == 8
    print("Archived bw25_classes.jsonl: 16/16 integer PASS, covers all 16 distinct Aut-orbits, and 8 transpose pairs match 1-to-1 PASS")

    for fname in ("d25_02_reps.jsonl", "d25_02_reps_E2.jsonl"):
        recs = [json.loads(l) for l in open(f"{data_dir}/{fname}") if l.strip()]
        orbs_hit = set()
        for r in recs:
            M = mat_from_z2(r["rows"], r["z2"])
            ok, msg = verify_bw_int(M, D)
            assert ok, f"{fname} {r['name']} failed int check: {msg}"
            orbs_hit.add(sol_to_aut[gauge_normalize(M, tree0, D)])
        assert len(recs) == 16 and len(orbs_hit) == 16
        print(f"Archived {fname}: 16/16 integer PASS, covers all 16 distinct Aut-orbits PASS")

    s0 = json.loads(open(f"{data_dir}/d25_signed0.jsonl").readline())
    M0 = mat_from_z2(s0["rows"], s0["z2"])
    ok, msg = verify_bw_int(M0, D)
    assert ok, f"d25_signed0 failed int check: {msg}"
    nm0 = gauge_normalize(M0, tree0, D)
    assert nm0 in sol_set
    print(f"Archived d25_signed0.jsonl: integer PASS, belongs to class {seen_aut_orbs[sol_to_aut[nm0]]}")
    print("All Check C assertions PASSED.")


if __name__ == "__main__":
    main()
