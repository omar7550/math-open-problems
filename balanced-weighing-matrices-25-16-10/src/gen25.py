#!/usr/bin/env python3
"""All symmetric 2-(25,9,3) designs up to isomorphism, from the 36 designs 2-(9,3,2) (data/t932.jsonl) and the
extension search ext25 (src/ext25.c).  Every symmetric 2-(25,9,3) design has a 2-(9,3,2) design as derived design
at each of its blocks, so the union over the 36 classes of all extensions contains every design.

For each derived design T the first LIMIT printed solutions of ext25 are reduced to one per isomorphism class by
canonfilter (src/canonfilter.c, nauty); the representatives get the canonical hash of canon.py (labelg) and are
merged.  Whether solutions beyond LIMIT (only for the doubled affine plane) could contain further classes is
settled afterwards by the mass formula in mass_check.py, which accounts for every solution of every T.

usage: gen25.py T932.jsonl EXT25_BINARY CANONFILTER_BINARY SCRATCHDIR OUT.jsonl LOG.jsonl [LIMIT]   (needs labelg)
OUT.jsonl: one line per isomorphism class (points and blocks distinguished): {"canon", "rows" (25 strings; rows =
points, columns = blocks; the first design found in the class), "found_from": derived designs from which the class
was reached}.  The matrix has the points of the base block first and the base block as column 0.
"""
import hashlib
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from canon import g6, design_graph  # noqa: E402
from designs import check_design  # noqa: E402


def matrix(blocks, cols):
    """blocks: 24 triples on 0..8; cols: 16 masks over the 24 blocks.  25 x 25 rows (points) as strings."""
    M = [[0] * 25 for _ in range(25)]
    for q in range(9):
        M[q][0] = 1
    for t, bl in enumerate(blocks):
        for q in bl:
            M[q][1 + t] = 1
    for p, m in enumerate(cols):
        for t in range(24):
            if (m >> t) & 1:
                M[9 + p][1 + t] = 1
    return ["".join(map(str, r)) for r in M]


def main():
    tfile, binary, cfilter, scratch, outp, logp = sys.argv[1:7]
    limit = int(sys.argv[7]) if len(sys.argv) > 7 else 30000
    classes = {}
    with open(logp, "w") as log:
        for l in open(tfile):
            d = json.loads(l)
            tname = os.path.join(scratch, d["name"] + ".T.txt")
            sname = os.path.join(scratch, d["name"] + ".sol.txt")
            with open(tname, "w") as tf:
                tf.write(" ".join(str(x) for bl in d["blocks"] for x in bl) + "\n")
            with open(sname, "w") as sf:
                p1 = subprocess.run([binary], stdin=open(tname), stdout=sf, stderr=subprocess.PIPE, text=True)
            if p1.returncode != 0:
                raise SystemExit("ext25 failed on " + d["name"])
            head = []
            with open(sname) as sf:
                for t, line in enumerate(sf):
                    if t >= limit:
                        break
                    head.append(line)
            p2 = subprocess.run([cfilter, tname], input="".join(head), capture_output=True, text=True)
            if p2.returncode != 0:
                raise SystemExit("canonfilter failed on " + d["name"])
            os.unlink(sname)
            os.unlink(tname)
            sols = [list(map(int, s.split())) for s in p2.stdout.splitlines() if s.strip()]
            mats = []
            for cols in sols:
                rows = matrix(d["blocks"], cols)
                if not check_design(rows, 9, 3):
                    raise SystemExit("a solution of %s is not a symmetric 2-(25,9,3) design" % d["name"])
                mats.append(rows)
            hs = []
            if mats:
                lines = [g6(*design_graph(rows)) for rows in mats]
                q = subprocess.run(["labelg", "-q"], input="\n".join(lines) + "\n", capture_output=True, text=True)
                hs = [hashlib.sha1(x.strip().encode()).hexdigest() for x in q.stdout.splitlines() if x.strip()]
                if len(hs) != len(mats):
                    raise SystemExit("labelg failed")
            for rows, h in zip(mats, hs):
                if h not in classes:
                    classes[h] = {"canon": h, "rows": rows, "found_from": []}
                classes[h]["found_from"].append(d["name"])
            st = dict(x.split() for x in [])
            f = p1.stderr.split()
            rec = {"derived": d["name"], "repeated_pairs": d["repeated_pairs"], "candidates": int(f[1]),
                   "solutions": int(f[3]), "printed": int(f[5]), "nodes": int(f[7]),
                   "canonicalised": len(head), "classes_here": len(set(hs)), "classes_so_far": len(classes)}
            log.write(json.dumps(rec) + "\n")
            log.flush()
            print(json.dumps(rec), flush=True)
    with open(outp, "w") as out:
        for h in sorted(classes):
            out.write(json.dumps(classes[h]) + "\n")
    print("isomorphism classes of symmetric 2-(25,9,3) designs:", len(classes))


if __name__ == "__main__":
    main()
