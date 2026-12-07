#!/usr/bin/env python3
"""Separately written checker for the (36,15,6) parity certificates.

usage: check_parity_certs.py REPO_DIR
For every design: verify it is a symmetric 2-(36,15,6) design (row sums, column sums, pairwise row
intersections), then verify its certificate: an odd number of distinct point pairs such that every
incidence (point, block) is toggled an even number of times, where the pair {i,j} toggles (i,c) and
(j,c) for each common block c.  Such a set of pairs sums the equations
  sum_{c common to i,j} (n_ic + n_jc) = 1  (mod 2)
to 0 = 1, so no balanced +-1 signing exists.
"""
import gzip, json, sys, os

def g6_to_adj(line):
    s = line.strip()
    if isinstance(s, bytes):
        s = s.decode()
    assert 63 <= ord(s[0]) <= 126 and ord(s[0]) != 126
    n = ord(s[0]) - 63
    bits = []
    for ch in s[1:]:
        v = ord(ch) - 63
        for k in range(5, -1, -1):
            bits.append((v >> k) & 1)
    A = [[0] * n for _ in range(n)]
    p = 0
    for j in range(1, n):
        for i in range(j):
            if bits[p]:
                A[i][j] = A[j][i] = 1
            p += 1
    return A

def is_design(M, v=36, k=15, lam=6):
    if len(M) != v or any(len(r) != v for r in M):
        return False
    if any(sum(r) != k for r in M):
        return False
    cols = [sum(M[i][c] for i in range(v)) for c in range(v)]
    if any(x != k for x in cols):
        return False
    masks = [sum(1 << c for c in range(v) if r[c]) for r in M]
    for i in range(v):
        for j in range(i + 1, v):
            if bin(masks[i] & masks[j]).count("1") != lam:
                return False
    return True, masks

def check_cert(masks, cert, v=36):
    pairs = set()
    for item in cert:
        if item[0] != "P":
            return False, "non-point pair in certificate"
        i, j = int(item[1]), int(item[2])
        if not (0 <= i < v and 0 <= j < v) or i == j:
            return False, "bad pair"
        key = (min(i, j), max(i, j))
        if key in pairs:
            return False, "repeated pair"
        pairs.add(key)
    if len(pairs) % 2 != 1:
        return False, "even number of pairs"
    tog = [0] * v          # per point: xor-mask of blocks toggled
    for i, j in pairs:
        common = masks[i] & masks[j]
        tog[i] ^= common
        tog[j] ^= common
    if any(tog):
        return False, "toggle counts not all even"
    return True, len(pairs)

def main(root):
    res = {}
    # list a: designs given explicitly
    da = {}
    for line in open(os.path.join(root, "data", "d36a.jsonl")):
        r = json.loads(line)
        da[r["name"]] = [[int(ch) for ch in row] for row in r["rows"]]
    # cross-check list a against the raw graph6 file: A + I of each srg(36,14,4,6)
    raw_a = [g6_to_adj(l) for l in open(os.path.join(root, "raw", "sr361446.g6")) if l.strip()]
    plusI = set()
    for A in raw_a:
        M = [[A[i][j] | (1 if i == j else 0) for j in range(36)] for i in range(36)]
        plusI.add(tuple(tuple(r) for r in M))
    match_a = sum(1 for M in da.values() if tuple(tuple(r) for r in M) in plusI)
    ok = bad = 0; sizes = []
    seen = set()
    for line in open(os.path.join(root, "out", "gf2_d36a.jsonl")):
        r = json.loads(line)
        M = da[r["design"]]; seen.add(r["design"])
        d = is_design(M)
        if not d:
            bad += 1; continue
        good, info = check_cert(d[1], r["certificate"])
        if good and r["verdict"] == "UNSAT":
            ok += 1; sizes.append(info)
        else:
            bad += 1
    res["a"] = dict(designs=len(da), raw_graphs=len(raw_a), rows_equal_A_plus_I=match_a, certs_valid=ok, certs_bad=bad,
                    distinct_designs_with_cert=len(seen), min_pairs=min(sizes), max_pairs=max(sizes))
    # list b: adjacency matrices of the srg(36,15,6,6), rebuilt here from the raw graph6 file
    graphs = []
    with gzip.open(os.path.join(root, "raw", "sr361566.g6.gz"), "rt") as f:
        for l in f:
            if l.strip():
                graphs.append(l.strip())
    certs = {}
    with gzip.open(os.path.join(root, "out", "gf2_d36b.jsonl.gz"), "rt") as f:
        for line in f:
            r = json.loads(line)
            certs[r["design"]] = r
    idx = sorted(int(n.split("_")[1]) for n in certs)
    base = idx[0]
    ok = bad = notdesign = 0; sizes = []
    for n, g in enumerate(graphs):
        name = "srg36b_%05d" % (n + base)
        r = certs.get(name)
        if r is None:
            bad += 1; continue
        A = g6_to_adj(g)
        d = is_design(A)
        if not d:
            notdesign += 1; continue
        good, info = check_cert(d[1], r["certificate"])
        if good and r["verdict"] == "UNSAT":
            ok += 1; sizes.append(info)
        else:
            bad += 1
    res["b"] = dict(raw_graphs=len(graphs), cert_records=len(certs), index_base=base, index_max=idx[-1],
                    not_a_design=notdesign, certs_valid=ok, certs_bad=bad, min_pairs=min(sizes), max_pairs=max(sizes),
                    three_pair_certs=sum(1 for s in sizes if s == 3))
    print(json.dumps(res, indent=1))
    all_ok = (res["a"]["certs_bad"] == 0 and res["a"]["certs_valid"] == 180 and res["a"]["rows_equal_A_plus_I"] == 180
              and res["b"]["certs_bad"] == 0 and res["b"]["not_a_design"] == 0 and res["b"]["certs_valid"] == 32548)
    sys.exit(0 if all_ok else 1)

main(sys.argv[1])
