#!/usr/bin/env python3
"""Z_2 signings of biplanes by linear algebra over GF(2).

A deficiency-one configuration (v = k^2 - k + 2 points) is a 2-fold cover of a biplane
2-(v/2, k, 2) without 4-cycles.  With a sign x_ic in GF(2) on every incidence (i, c), the
condition is, for every pair of points i != j with common blocks a, b:
        x_ia + x_ja + x_ib + x_jb = 1.
The system is solved by Gaussian elimination.  If it is inconsistent, a certificate is
written: a set of point pairs whose equations add up to 0 = 1 (every incidence variable
occurs an even number of times and the number of pairs is odd).  The certificate is
re-checked by an independent function before it is saved.  If the system is consistent,
the 2-fold cover is built and checked to be k-regular of girth 6.

usage: biplane_gf2.py BIPLANE_DIR CONTROLS_JSONL OUT_JSONL CERT_DIR
"""
import glob
import json
import os
import re
import subprocess
import sys


def read_blocks(path):
    toks = open(path).read().split()
    t, v, k, lam = map(int, toks[:4])
    nums = list(map(int, toks[4:]))
    assert len(nums) == v * k, (path, len(nums))
    blocks = [nums[i * k:(i + 1) * k] for i in range(v)]
    M = [[0] * v for _ in range(v)]
    for c, B in enumerate(blocks):
        for i in B:
            M[i][c] = 1
    return v, k, lam, M


def is_design(M, k, lam):
    v = len(M)
    return (all(sum(r) == k for r in M) and all(sum(M[i][c] for i in range(v)) == k for c in range(v))
            and all(sum(a * b for a, b in zip(M[i], M[j])) == lam for i in range(v) for j in range(i + 1, v)))


def dreadnaut_group(M, coloured):
    v = len(M)
    n = 2 * v
    cmd = ["n=%d g" % n]
    for u in range(v):
        cmd.append(" ".join(str(v + j) for j in range(v) if M[u][j]) + ";")
    for u in range(v, n):
        cmd.append(";" if u < n - 1 else ".")
    if coloured:
        cmd.append("f=[0:%d|%d:%d]" % (v - 1, v, n - 1))
    cmd.append("-a -m x q")
    try:
        out = subprocess.run(["dreadnaut"], input="\n".join(cmd) + "\n", capture_output=True, text=True).stdout
    except FileNotFoundError:
        return None
    g = re.search(r"grpsize=([0-9.e+]+)", out)
    return int(float(g.group(1))) if g else None


def system(M):
    v = len(M)
    var = {}
    for i in range(v):
        for c in range(v):
            if M[i][c]:
                var[(i, c)] = len(var)
    eqs = []
    for i in range(v):
        for j in range(i + 1, v):
            com = [c for c in range(v) if M[i][c] and M[j][c]]
            assert len(com) == 2
            a, b = com
            mask = (1 << var[(i, a)]) ^ (1 << var[(j, a)]) ^ (1 << var[(i, b)]) ^ (1 << var[(j, b)])
            eqs.append(((i, j), mask))
    return var, eqs


def solve(var, eqs):
    """Gaussian elimination over GF(2), tracking which input equations were combined.
    Returns ("inconsistent", list of pair indices) or ("consistent", solution bitmask, rank)."""
    nv = len(var)
    RHS = 1 << nv
    pivots = {}  # pivot bit -> (row, combination)
    for idx, (_, mask) in enumerate(eqs):
        row = mask | RHS
        comb = 1 << idx
        while True:
            lhs = row & (RHS - 1)
            if lhs == 0:
                break
            p = lhs.bit_length() - 1
            if p in pivots:
                r2, c2 = pivots[p]
                row ^= r2
                comb ^= c2
            else:
                pivots[p] = (row, comb)
                break
        if row == RHS:
            return ("inconsistent", [t for t in range(len(eqs)) if comb >> t & 1])
    # back substitution with free variables = 0
    sol = 0
    for p in sorted(pivots):
        row, _ = pivots[p]
        val = (row >> nv) & 1
        rest = row & (RHS - 1) & ~(1 << p)
        val ^= bin(rest & sol).count("1") & 1
        if val:
            sol |= 1 << p
    return ("consistent", sol, len(pivots))


def check_certificate(M, pairs):
    """Independent re-check: recompute each listed equation from the design and add up."""
    v = len(M)
    count = {}
    for (i, j) in pairs:
        assert i != j
        com = [c for c in range(v) if M[i][c] and M[j][c]]
        assert len(com) == 2
        for c in com:
            for p in (i, j):
                count[(p, c)] = count.get((p, c), 0) + 1
    if len(set(map(tuple, pairs))) != len(pairs):
        return False
    return all(n % 2 == 0 for n in count.values()) and len(pairs) % 2 == 1


def check_signing(M, k, var, sol):
    v = len(M)
    nv = 4 * v
    adj = [set() for _ in range(nv)]
    for (i, c), t in var.items():
        s = sol >> t & 1
        for a in (0, 1):
            u, w = 2 * i + a, 2 * v + 2 * c + (a ^ s)
            adj[u].add(w)
            adj[w].add(u)
    if any(len(a) != k for a in adj):
        return False
    for u in range(nv):
        seen = set()
        for w in adj[u]:
            for x in adj[w]:
                if x != u:
                    if x in seen:
                        return False
                    seen.add(x)
    return True


def main():
    bdir, controls, out, cdir = sys.argv[1:5]
    os.makedirs(cdir, exist_ok=True)
    items = []
    for path in sorted(glob.glob(os.path.join(bdir, "d*.txt"))):
        v, k, lam, M = read_blocks(path)
        items.append((os.path.basename(path)[:-4], k, lam, M))
    if controls and os.path.exists(controls):
        for line in open(controls):
            d = json.loads(line)
            if d.get("lam") == 2:
                items.append((d["id"], d["k"], 2, [[int(ch) for ch in r] for r in d["rows"]]))
    with open(out, "w") as f:
        for name, k, lam, M in items:
            v = len(M)
            ok = lam == 2 and is_design(M, k, 2)
            rec = {"design": name, "v": v, "k": k, "lam": lam, "is_biplane": ok,
                   "aut_design": dreadnaut_group(M, True), "aut_incidence_graph": dreadnaut_group(M, False)}
            if ok:
                var, eqs = system(M)
                res = solve(var, eqs)
                rec.update(variables=len(var), equations=len(eqs))
                if res[0] == "inconsistent":
                    pairs = [list(eqs[t][0]) for t in res[1]]
                    good = check_certificate(M, pairs)
                    rec.update(verdict="INCONSISTENT", certificate_pairs=len(pairs), certificate_ok=good)
                    with open(os.path.join(cdir, name + ".gf2cert.json"), "w") as g:
                        json.dump({"design": name, "rows": ["".join(map(str, r)) for r in M],
                                   "statement": "the equations x_ia+x_ja+x_ib+x_jb=1 of the listed point pairs sum to 0=1",
                                   "pairs": pairs}, g)
                else:
                    good = check_signing(M, k, var, res[1])
                    rec.update(verdict="CONSISTENT", rank=res[2], cover_girth6_ok=good,
                               solutions_log2=len(var) - res[2])
            f.write(json.dumps(rec) + "\n")
            print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
