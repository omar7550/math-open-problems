#!/usr/bin/env python3
"""Equivalence classes of balanced weighing matrices given as signed designs.

Input: files of JSON lines with "name", "rows" and "z2" (signing, key "i,c", 1 = minus).
For a signed design M the double cover is the bipartite graph on the vertices (x,+), (x,-), x a point or a block,
with (i,e) joined to (c, e*M_ic).  Sign changes of rows and columns do not change it.  The two lifts of a point
are the only pairs of point vertices without a common neighbour (two different rows agree in lam/2 > 0 of their
common columns and differ in lam/2 > 0), and the same holds for blocks, so the fibres are recognisable and an
isomorphism of double covers is a signed permutation equivalence, composed with a transposition if it exchanges
the two sides (the graph is connected, so it maps the bipartition to the bipartition).
  marked   : one extra vertex joined to all point vertices; classes = matrices up to signed row and column
             permutations (the same as signings up to design isomorphisms and gauge);
  unmarked : classes = matrices up to signed row and column permutations and transposition.
Canonical forms by labelg.  usage: bw_classes.py OUT.tsv SIGNED.jsonl [SIGNED2.jsonl ...]
"""
import hashlib
import json
import subprocess
import sys

from canon import g6


def cover_edges(rows, z2):
    v = len(rows)
    edges = []
    for i in range(v):
        for c in range(v):
            if rows[i][c] == "1":
                s = z2["%d,%d" % (i, c)]
                for e in (0, 1):
                    edges.append((2 * i + e, 2 * v + 2 * c + (e ^ s)))
    return edges


def labelg(lines):
    p = subprocess.run(["labelg", "-q"], input="\n".join(lines) + "\n", capture_output=True, text=True)
    out = [hashlib.sha1(l.strip().encode()).hexdigest() for l in p.stdout.splitlines() if l.strip()]
    if len(out) != len(lines):
        raise SystemExit("labelg failed: " + p.stderr[-300:])
    return out


def main():
    outp = sys.argv[1]
    recs = []
    for path in sys.argv[2:]:
        recs += [json.loads(l) for l in open(path) if l.strip()]
    marked, unmarked = [], []
    for r in recs:
        v = len(r["rows"])
        e = cover_edges(r["rows"], r["z2"])
        unmarked.append(g6(4 * v, e))
        marked.append(g6(4 * v + 1, e + [(4 * v, i) for i in range(2 * v)]))
    hm = labelg(marked)
    hu = labelg(unmarked)
    with open(outp, "w") as out:
        out.write("signing\tdesign\tclass_marked\tclass_unmarked\n")
        for r, a, b in zip(recs, hm, hu):
            out.write("%s\t%s\t%s\t%s\n" % (r["name"], r["name"].split("#")[0], a, b))
    per = {}
    for r, a, b in zip(recs, hm, hu):
        d = r["name"].split("#")[0]
        per.setdefault(d, [set(), set(), 0])
        per[d][0].add(a)
        per[d][1].add(b)
        per[d][2] += 1
    for d in sorted(per):
        print(d, "signings", per[d][2], "classes up to signed permutations", len(per[d][0]),
              "up to signed permutations and transposition", len(per[d][1]))
    print("TOTAL signings", len(recs), "| classes up to signed row and column permutations:", len(set(hm)),
          "| up to signed permutations and transposition:", len(set(hu)))


if __name__ == "__main__":
    main()
