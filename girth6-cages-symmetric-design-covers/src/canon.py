#!/usr/bin/env python3
"""Isomorphism classes and automorphism group orders of designs, with nauty.

A design with v points and v blocks is turned into a graph on 2v+1 vertices: points 0..v-1,
blocks v..2v-1, and one extra vertex joined to all points (so that an isomorphism of graphs
maps points to points and blocks to blocks; valid here because v > k + 1).  The canonical form
is the output of 'labelg -q'; two designs are isomorphic iff the canonical strings are equal.
|Aut| is read from dreadnaut ('grpsize').  The dual design is the transposed matrix.

usage: canon.py DESIGNS.jsonl OUT.tsv [--par N] [--duals]
OUT.tsv columns: name, |Aut|, sha1 of the canonical form [, sha1 of the canonical form of the dual]
Needs labelg and dreadnaut on PATH.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from multiprocessing import Pool


def g6(n, edges):
    adj = [[0] * n for _ in range(n)]
    for a, b in edges:
        adj[a][b] = adj[b][a] = 1
    if n <= 62:
        head = chr(n + 63)
    else:
        head = chr(126) + chr(((n >> 12) & 63) + 63) + chr(((n >> 6) & 63) + 63) + chr((n & 63) + 63)
    bits = []
    for j in range(1, n):
        for i in range(j):
            bits.append(adj[i][j])
    while len(bits) % 6:
        bits.append(0)
    out = []
    for t in range(0, len(bits), 6):
        x = 0
        for b in bits[t:t + 6]:
            x = (x << 1) | b
        out.append(chr(x + 63))
    return head + "".join(out)


def design_graph(rows):
    v = len(rows)
    edges = [(i, v + c) for i in range(v) for c in range(v) if rows[i][c] == "1"]
    edges += [(2 * v, i) for i in range(v)]
    return 2 * v + 1, edges


def transpose(rows):
    v = len(rows)
    return ["".join(rows[i][c] for i in range(v)) for c in range(v)]


def work(chunk):
    out = []
    lines = []
    for name, rows, duals in chunk:
        n, e = design_graph(rows)
        lines.append(g6(n, e))
        if duals:
            n, e = design_graph(transpose(rows))
            lines.append(g6(n, e))
    p = subprocess.run(["labelg", "-q"], input="\n".join(lines) + "\n", capture_output=True, text=True)
    canon = [hashlib.sha1(l.strip().encode()).hexdigest() for l in p.stdout.splitlines() if l.strip()]
    if len(canon) != len(lines):
        raise RuntimeError("labelg returned %d lines for %d graphs: %s" % (len(canon), len(lines), p.stderr[-200:]))
    cmds = []
    for name, rows, duals in chunk:
        n, e = design_graph(rows)
        adj = [[] for _ in range(n)]
        for a, b in e:
            adj[a].append(b)
        cmds.append("n=%d g" % n)
        for u in range(n):
            cmds.append(" ".join(map(str, adj[u])) + (";" if u < n - 1 else "."))
        cmds.append("x")
    p = subprocess.run(["dreadnaut"], input="\n".join(cmds) + "\nq\n", capture_output=True, text=True)
    sizes = re.findall(r"grpsize=([0-9.e+]+)", p.stdout)
    if len(sizes) != len(chunk):
        raise RuntimeError("dreadnaut returned %d group sizes for %d graphs" % (len(sizes), len(chunk)))
    pos = 0
    for t, (name, rows, duals) in enumerate(chunk):
        rec = [name, sizes[t], canon[pos]]
        pos += 1
        if duals:
            rec.append(canon[pos])
            pos += 1
        out.append(rec)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("designs")
    ap.add_argument("out")
    ap.add_argument("--par", type=int, default=1)
    ap.add_argument("--duals", action="store_true")
    a = ap.parse_args()
    items = []
    for l in open(a.designs):
        if l.strip():
            d = json.loads(l)
            items.append((d["name"], d["rows"], a.duals))
    chunks = [items[t:t + 200] for t in range(0, len(items), 200)]
    recs = []
    with Pool(a.par) as pool:
        for part in pool.imap(work, chunks):
            recs.extend(part)
    with open(a.out, "w") as f:
        for r in recs:
            f.write("\t".join(r) + "\n")
    classes = {}
    for r in recs:
        classes.setdefault(r[2], []).append(r[0])
    auts = {}
    for r in recs:
        auts[r[1]] = auts.get(r[1], 0) + 1
    msg = "%s: %d designs, %d isomorphism classes" % (a.designs, len(recs), len(classes))
    if a.duals:
        selfdual = sum(1 for r in recs if r[2] == r[3])
        allc = set(r[2] for r in recs) | set(r[3] for r in recs)
        msg += ", %d self-dual, %d classes including duals" % (selfdual, len(allc))
    print(msg)
    print("|Aut| distribution:", dict(sorted(auts.items(), key=lambda kv: float(kv[0]))))


if __name__ == "__main__":
    main()
