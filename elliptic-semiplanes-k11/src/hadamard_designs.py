#!/usr/bin/env python3
"""Build all symmetric 2-(23,11,5) designs from the 60 Hadamard matrices of order 24.

For every matrix H and every (row r, column c): normalise so that row r and column c are
all +1, delete them, and map +1 -> 1, -1 -> 0.  Isomorphism classes (points to points,
blocks to blocks, no duality) are separated with nauty's labelg on the incidence graph
with one extra vertex joined to all points.

usage: hadamard_designs.py HAD_DIR SPENCE_FILE OUT_JSONL
"""
import json
import re
import subprocess
import sys

import numpy as np

V, K, LAM = 23, 11, 5
N6 = 2 * V + 1
IU = [(i, j) for j in range(1, N6) for i in range(j)]
IU_I = np.array([p[0] for p in IU])
IU_J = np.array([p[1] for p in IU])
PAD = (-len(IU)) % 6
W6 = np.array([32, 16, 8, 4, 2, 1])


def read_had(path):
    rows = [l.strip() for l in open(path) if l.strip()]
    rows = [r for r in rows if set(r) <= set("+-")]
    if len(rows) != 24 or any(len(r) != 24 for r in rows):
        raise SystemExit("bad Hadamard file " + path)
    H = np.array([[1 if ch == "+" else -1 for ch in r] for r in rows], dtype=np.int64)
    if not (H @ H.T == 24 * np.eye(24, dtype=np.int64)).all():
        raise SystemExit("not Hadamard: " + path)
    return H


def derived(H, r, c):
    A = H * H[r][None, :]
    A = A * A[:, c][:, None]
    M = np.delete(np.delete(A, r, 0), c, 1)
    return (M == 1).astype(np.uint8)


def is_design(M):
    M = M.astype(np.int64)
    G = M @ M.T
    return (G == (K - LAM) * np.eye(V, dtype=np.int64) + LAM).all() and (M.sum(0) == K).all()


def g6(M):
    """graph6 of the incidence graph: 0..22 points, 23..45 blocks, 46 joined to all points."""
    adj = np.zeros((N6, N6), dtype=np.uint8)
    adj[:V, V:2 * V] = M
    adj[V:2 * V, :V] = M.T
    adj[2 * V, :V] = 1
    adj[:V, 2 * V] = 1
    bits = adj[IU_I, IU_J]
    if PAD:
        bits = np.concatenate([bits, np.zeros(PAD, dtype=np.uint8)])
    vals = bits.reshape(-1, 6) @ W6 + 63
    return chr(N6 + 63) + "".join(map(chr, vals))


def canon(g6list):
    out = subprocess.run(["labelg", "-q"], input="\n".join(g6list) + "\n", capture_output=True, text=True)
    res = out.stdout.split()
    if len(res) != len(g6list):
        raise SystemExit("labelg returned %d of %d graphs: %s" % (len(res), len(g6list), out.stderr[:300]))
    return res


def aut_order(M):
    n = 2 * V
    cmd = ["n=%d g" % n]
    for u in range(V):
        cmd.append(" ".join(str(V + j) for j in range(V) if M[u][j]) + ";")
    for u in range(V, n):
        cmd.append(";" if u < n - 1 else ".")
    cmd.append("f=[0:%d|%d:%d] -a -m x q" % (V - 1, V, n - 1))
    out = subprocess.run(["dreadnaut"], input="\n".join(cmd) + "\n", capture_output=True, text=True).stdout
    g = re.search(r"grpsize=([0-9.e+]+)", out)
    return int(float(g.group(1))) if g else -1


def read_spence(path):
    blocks, cur = [], []
    for line in open(path):
        s = line.strip()
        if re.fullmatch(r"[01]{23}", s):
            cur.append([int(ch) for ch in s])
            if len(cur) == V:
                blocks.append(np.array(cur, dtype=np.uint8))
                cur = []
    return blocks


def main():
    had_dir, spence_file, out = sys.argv[1:4]
    mats, src = [], []
    for h in range(1, 61):
        H = read_had("%s/had.24.%d.txt" % (had_dir, h))
        for r in range(24):
            for c in range(24):
                M = derived(H, r, c)
                if not is_design(M):
                    raise SystemExit("derived structure is not a 2-(23,11,5) design: %d %d %d" % (h, r, c))
                mats.append(M)
                src.append((h, r, c))
    print("derived designs (with repetition):", len(mats), flush=True)
    can = canon([g6(M) for M in mats])
    classes = {}
    for idx, s in enumerate(can):
        classes.setdefault(s, []).append(idx)
    keys = sorted(classes)
    print("isomorphism classes (no duality):", len(keys), flush=True)
    ident = {s: i for i, s in enumerate(keys)}
    reps = [mats[classes[s][0]] for s in keys]
    dual_can = canon([g6(M.T.copy()) for M in reps])
    missing_dual = sum(1 for s in dual_can if s not in ident)
    print("duals not in the list:", missing_dual, flush=True)
    sp = read_spence(spence_file)
    sp_can = canon([g6(M) for M in sp])
    sp_of = {}
    for i, s in enumerate(sp_can):
        if s not in ident:
            raise SystemExit("Spence design %d is not among the classes" % i)
        sp_of.setdefault(ident[s], []).append(i)
    print("Spence designs read:", len(sp), "distinct classes hit:", len(sp_of), flush=True)
    per_had = {}
    recs = []
    for i, s in enumerate(keys):
        h, r, c = src[classes[s][0]]
        M = reps[i]
        a = aut_order(M)
        hs = sorted({src[j][0] for j in classes[s]})
        for hh in hs:
            per_had[hh] = per_had.get(hh, 0) + 1
        recs.append({
            "id": "d%04d" % (i + 1),
            "rows": ["".join(map(str, row)) for row in M.tolist()],
            "had": h, "r": r, "c": c,
            "had_all": hs,
            "mult": len(classes[s]),
            "aut": a,
            "dual": "d%04d" % (ident[dual_can[i]] + 1) if dual_can[i] in ident else None,
            "spence": sp_of.get(i, [None])[0],
        })
    with open(out, "w") as f:
        for r in recs:
            f.write(json.dumps(r) + "\n")
    dist = {}
    for r in recs:
        dist[r["aut"]] = dist.get(r["aut"], 0) + 1
    print("|Aut| distribution:", sorted(dist.items()))
    print("non-trivial Aut:", sum(v for k, v in dist.items() if k != 1))
    print("self-dual:", sum(1 for r in recs if r["dual"] == r["id"]),
          "dual pairs:", sum(1 for r in recs if r["dual"] and r["dual"] > r["id"]))
    # orbit-counting check: sum over designs of 576/(mult) style identity per matrix
    tot = sum(r["mult"] for r in recs)
    print("total multiplicity:", tot, "= 60*576 =", 60 * 576)
    print("classes per Hadamard matrix (a class may come from only one matrix):",
          sorted(per_had.items()))
    multi = sum(1 for r in recs if len(r["had_all"]) > 1)
    print("classes arising from more than one Hadamard matrix:", multi)


if __name__ == "__main__":
    main()
