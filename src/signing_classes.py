#!/usr/bin/env python3
"""Equivalence classes of balanced Z_2-signings of one design under automorphisms of the design and
the gauge (sign changes of rows and columns).  Two signings are equivalent iff their double covers
are isomorphic as bipartite graphs with the point side marked: the double cover has vertices
(x,+), (x,-) for every point and block x, and (i,e) is joined to (c, e*M_ic).  Sign changes of rows
and columns do not change the double cover, and its fibres are recognisable (the two lifts of a point
are the only pairs of point-vertices without a common neighbour), so an isomorphism of double covers
induces an automorphism of the design carrying one signing to the other up to gauge.
Canonical forms by 'labelg -q' (one extra vertex joined to all point-vertices marks the point side).

usage: signing_classes.py SIGNED.jsonl REPS_OUT.jsonl
Writes one representative per class (first occurrence) and prints the class sizes."""
import hashlib
import json
import subprocess
import sys

from canon import g6


def main():
    recs = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
    lines = []
    for r in recs:
        rows = r["rows"]
        v = len(rows)
        n = 4 * v + 1
        edges = []
        for i in range(v):
            for c in range(v):
                if rows[i][c] == "1":
                    s = r["z2"]["%d,%d" % (i, c)]
                    for e in (0, 1):
                        edges.append((2 * i + e, 2 * v + 2 * c + (e ^ s)))
        for i in range(2 * v):
            edges.append((4 * v, i))
        lines.append(g6(n, edges))
    p = subprocess.run(["labelg", "-q"], input="\n".join(lines) + "\n", capture_output=True, text=True)
    canon = [hashlib.sha1(l.strip().encode()).hexdigest() for l in p.stdout.splitlines() if l.strip()]
    if len(canon) != len(recs):
        raise SystemExit("labelg failed: " + p.stderr[-300:])
    classes = {}
    for r, h in zip(recs, canon):
        classes.setdefault((r["name"].split("#")[0], h), []).append(r["name"])
    with open(sys.argv[2], "w") as out:
        done = set()
        for r, h in zip(recs, canon):
            key = (r["name"].split("#")[0], h)
            if key not in done:
                done.add(key)
                rec = dict(r)
                rec["class_size"] = len(classes[key])
                rec["class_hash"] = h
                out.write(json.dumps(rec) + "\n")
    per = {}
    for (d, h), members in classes.items():
        per.setdefault(d, []).append(len(members))
    for d, sizes in sorted(per.items()):
        print(d, "signings:", sum(sizes), "classes:", len(sizes), "class sizes:", sorted(sizes, reverse=True))


if __name__ == "__main__":
    main()
