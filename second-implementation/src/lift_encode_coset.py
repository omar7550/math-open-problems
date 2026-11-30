#!/usr/bin/env python3
r"""Independent CNF encoder for regular G-covers (girth 6) lifting a fixed Z_2-signing.

Differences from first implementation's cover_encode.py + run_cover.py:
- Independent group table construction for Z10 and D5 (verified for associativity, identity, inverses,
  and unique index-2 subgroup ker).
- Re-normalizes the given Z_2-signing onto a DIFFERENT spanning tree (BFS from a chosen root != 0).
- NO Aut(G) symmetry breaking (avoids relying on characteristic-subgroup symmetry arguments).
- Half-size coset encoding: only 5 Boolean variables per incidence (the 5 elements of ker or G\ker
  consistent with the fixed Z_2-signing), and 5 difference variables per (i, j, c).
- Includes a self-test mode (--selftest) that encodes a 4-row sub-design of d25_02 over both Z10 and D5,
  solves with kissat, decodes the cover graph, and verifies zero 4-cycles and exact Z_2 projection.
"""
import collections
import hashlib
import itertools
import json
import subprocess
import sys


def make_z10():
    n = 10
    mul = [[(a + b) % n for b in range(n)] for a in range(n)]
    inv = [(-a) % n for a in range(n)]
    ker = {0, 2, 4, 6, 8}
    return n, 0, mul, inv, ker


def make_d5():
    """D_5 = <r, s | r^5 = s^2 = 1, s r s = r^-1>.
    Representation: element id = 2*i + j for r^i s^j (DIFFERENT numbering from first implementation's i + 5*j!)."""
    n = 10
    mul = [[0] * n for _ in range(n)]
    for a in range(n):
        ia, ja = a // 2, a % 2
        for b in range(n):
            ib, jb = b // 2, b % 2
            ic = (ia + ib) % 5 if ja == 0 else (ia - ib) % 5
            jc = ja ^ jb
            mul[a][b] = 2 * ic + jc
    e = 0
    inv = [next(b for b in range(n) if mul[a][b] == e) for a in range(n)]
    ker = {2 * i for i in range(5)}  # <r>, unique index-2 subgroup
    return n, e, mul, inv, ker


def verify_group(name, n, e, mul, inv, ker):
    for a in range(n):
        assert mul[a][e] == a and mul[e][a] == a
        assert mul[a][inv[a]] == e and mul[inv[a]][a] == e
        for b in range(n):
            for c in range(n):
                assert mul[mul[a][b]][c] == mul[a][mul[b][c]], f"{name} not associative"
    assert len(ker) == n // 2 and e in ker
    for a in ker:
        for b in ker:
            assert mul[a][b] in ker
    # Confirm ker is the UNIQUE subgroup of index 2
    idx2 = []
    others = [x for x in range(n) if x != e]
    for comb in itertools.combinations(others, n // 2 - 1):
        H = frozenset((e,) + comb)
        if all(mul[a][b] in H for a in H for b in H):
            idx2.append(H)
    assert idx2 == [frozenset(ker)], f"{name} does not have unique index-2 subgroup!"


def bfs_tree(D, root):
    v = len(D)
    seen_p, seen_b = {root}, set()
    tree = []
    q = collections.deque([("p", root)])
    while q:
        t, x = q.popleft()
        if t == "p":
            for c in range(v):
                if D[x][c] and c not in seen_b:
                    seen_b.add(c)
                    tree.append((x, c))
                    q.append(("b", c))
        else:
            for i in range(v):
                if D[i][x] and i not in seen_p:
                    seen_p.add(i)
                    tree.append((i, x))
                    q.append(("p", i))
    assert len(tree) == 2 * v - 1
    return tree


def renormalize_z2(D, z2, tree):
    """Gauge-normalize signing z2[(i,c)] in {0,1} so that z2_norm[(i,c)] == 0 on all edges of tree."""
    v = len(D)
    adj = collections.defaultdict(list)
    for i, c in tree:
        s = z2[f"{i},{c}"]
        adj[("p", i)].append(("b", c, s))
        adj[("b", c)].append(("p", i, s))
    rs = {tree[0][0]: 0}
    cs = {}
    q = collections.deque([("p", tree[0][0])])
    while q:
        kind, x = q.popleft()
        for nk, y, s in adj[(kind, x)]:
            if nk == "b" and y not in cs:
                cs[y] = rs[x] ^ s
                q.append(("b", y))
            elif nk == "p" and y not in rs:
                rs[y] = cs[x] ^ s
                q.append(("p", y))
    assert len(rs) == v and len(cs) == v
    out = {}
    for i in range(v):
        for c in range(v):
            if D[i][c]:
                out[(i, c)] = z2[f"{i},{c}"] ^ rs[i] ^ cs[c]
    for i, c in tree:
        assert out[(i, c)] == 0
    return out


def encode_lift_coset(D, z2_dict, group_name, root=5, max_rows=None):
    """Build CNF for a regular G-cover lifting z2_dict on D (optionally restricted to first max_rows rows)."""
    if group_name == "Z10":
        n, e, mul, inv, ker = make_z10()
    elif group_name == "D5":
        n, e, mul, inv, ker = make_d5()
    else:
        raise ValueError(group_name)
    verify_group(group_name, n, e, mul, inv, ker)

    v = len(D)
    nrows = v if max_rows is None else max_rows
    cosets = [sorted(ker), sorted(set(range(n)) - ker)]

    if max_rows is None:
        tree = bfs_tree(D, root)
        sgn = renormalize_z2(D, z2_dict, tree)
        tset = set(tree)
    else:
        # For partial-row SAT selftest, don't force full-design tree; just fix row 0 edges to e if sgn==0
        sgn = {(i, c): z2_dict[f"{i},{c}"] for i in range(nrows) for c in range(v) if D[i][c]}
        tset = {(0, c) for c in range(v) if D[0][c] and sgn[(0, c)] == 0}

    nv = 0
    clauses = []

    def new_var():
        nonlocal nv
        nv += 1
        return nv

    def exactly_one(lits):
        clauses.append(list(lits))
        for a, b in itertools.combinations(lits, 2):
            clauses.append([-a, -b])

    # Variables X[i, c, g] only for g in cosets[sgn[i, c]]
    X = {}
    for i in range(nrows):
        for c in range(v):
            if not D[i][c]:
                continue
            allowed = cosets[sgn[(i, c)]]
            lits = []
            for g in allowed:
                var = new_var()
                X[(i, c, g)] = var
                lits.append(var)
            exactly_one(lits)
            if (i, c) in tset:
                assert e in allowed
                clauses.append([X[(i, c, e)]])

    # Pairwise distinctness of g_{ic} * g_{jc}^{-1} across common columns c of (i, j)
    for i in range(nrows):
        for j in range(i + 1, nrows):
            common = [c for c in range(v) if D[i][c] and D[j][c]]
            same_c = [c for c in common if sgn[(i, c)] == sgn[(j, c)]]
            diff_c = [c for c in common if sgn[(i, c)] != sgn[(j, c)]]
            assert len(same_c) == 5 and len(diff_c) == 5
            for bucket, target_coset in ((same_c, cosets[0]), (diff_c, cosets[1])):
                Y = {}
                for c in bucket:
                    lits = []
                    for d in target_coset:
                        var = new_var()
                        Y[(c, d)] = var
                        lits.append(var)
                    exactly_one(lits)
                    for s in cosets[sgn[(i, c)]]:
                        xs = X[(i, c, s)]
                        for t in cosets[sgn[(j, c)]]:
                            d = mul[s][inv[t]]
                            assert d in target_coset
                            xt = X[(j, c, t)]
                            y = Y[(c, d)]
                            clauses.append([-xs, -xt, y])
                            clauses.append([-y, -xs, xt])
                            clauses.append([-y, -xt, xs])
                for d in target_coset:
                    exactly_one([Y[(c, d)] for c in bucket])

    return nv, clauses, X, (n, e, mul, inv, ker), sgn


def write_cnf(path, nv, clauses):
    with open(path, "w") as f:
        f.write(f"p cnf {nv} {len(clauses)}\n")
        buf = []
        for cl in clauses:
            buf.append(" ".join(map(str, cl)) + " 0\n")
            if len(buf) >= 100000:
                f.write("".join(buf))
                buf = []
        f.write("".join(buf))
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()
    return h


def selftest(reps_path):
    rec = json.loads(open(reps_path).readline())
    D = [[int(ch) for ch in r] for r in rec["rows"]]
    for gname in ("Z10", "D5"):
        nv, clauses, X, (n, e, mul, inv, ker), sgn = encode_lift_coset(D, rec["z2"], gname, max_rows=4)
        cnf_path = f"/tmp/selftest_{gname}.cnf"
        write_cnf(cnf_path, nv, clauses)
        p = subprocess.run(["kissat", "-q", cnf_path], capture_output=True, text=True)
        assert p.returncode == 10, f"Selftest 4-row {gname} expected SAT (10), got {p.returncode}"
        true_vars = set()
        for line in p.stdout.splitlines():
            if line.startswith("v "):
                true_vars.update(int(z) for z in line[2:].split() if int(z) > 0)
        volt = {}
        for (i, c, g), var in X.items():
            if var in true_vars:
                assert (i, c) not in volt
                volt[(i, c)] = g
        # Check exact Z2 projection
        for (i, c), g in volt.items():
            assert (0 if g in ker else 1) == sgn[(i, c)]
        # Build explicit bipartite cover graph (4*10 points, 25*10 lines) and check ZERO 4-cycles!
        p_adj = collections.defaultdict(set)
        for (i, c), g in volt.items():
            for a in range(n):
                p_adj[(i, a)].add((c, mul[a][g]))
        pts = list(p_adj.keys())
        for u_idx in range(len(pts)):
            for v_idx in range(u_idx + 1, len(pts)):
                common_lines = p_adj[pts[u_idx]] & p_adj[pts[v_idx]]
                assert len(common_lines) <= 1, f"4-cycle found in {gname} selftest!"
        print(f"SELFTEST {gname} (4-row sub-design): SAT decoded, exact Z2 projection & ZERO 4-cycles PASS (vars={nv}, clauses={len(clauses)})")


def main():
    if sys.argv[1] == "--selftest":
        selftest(sys.argv[2])
        return
    reps_path, target_name, group_name, out_cnf = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    root = int(sys.argv[5]) if len(sys.argv) > 5 else 5
    recs = [json.loads(l) for l in open(reps_path) if l.strip()]
    rec = next(r for r in recs if r["name"] == target_name)
    D = [[int(ch) for ch in r] for r in rec["rows"]]
    nv, clauses, _, _, _ = encode_lift_coset(D, rec["z2"], group_name, root=root)
    h = write_cnf(out_cnf, nv, clauses)
    print(json.dumps({"name": target_name, "group": group_name, "root": root, "vars": nv, "clauses": len(clauses), "cnf_sha256": h}))


if __name__ == "__main__":
    main()
