#!/usr/bin/env python3
"""Independent check of the parity certificates written by gf2_filter.py.

For a symmetric 2-(v,k,lam) design D with lam = 2r, r odd, a certificate is a list of point
pairs ["P", i, j] and block pairs ["B", c, c2].  It proves that D has no balanced Z_2-signing
when (1) the number of pairs is odd and (2) every incidence (i,c) is counted an even number
of times, where a point pair {i,j} counts the incidences (i,c) and (j,c) for every common
block c, and a block pair {c,c2} counts (i,c) and (i,c2) for every common point i.
(Each pair contributes the equation 'number of sign disagreements = r = odd', and the left
sides then cancel.)  The design itself is re-checked from its rows.

usage: verify_gf2_cert.py DESIGNS.jsonl RESULTS.jsonl
Exit 0 iff every UNSAT line carries a valid certificate.  Prints the counts.
"""
import json
import sys


def main():
    designs = {}
    for l in open(sys.argv[1]):
        if l.strip():
            d = json.loads(l)
            designs[d["name"]] = d
    ok = bad = consistent = 0
    for l in open(sys.argv[2]):
        if not l.strip():
            continue
        r = json.loads(l)
        if r.get("mode") != "gf2":
            continue
        if r["verdict"] != "UNSAT":
            consistent += 1
            continue
        rows = designs[r["design"]]["rows"]
        v = len(rows)
        good = True
        # the design
        lam = None
        for i in range(v):
            for j in range(i + 1, v):
                t = sum(1 for c in range(v) if rows[i][c] == "1" and rows[j][c] == "1")
                if lam is None:
                    lam = t
                elif t != lam:
                    good = False
        for c in range(v):
            for c2 in range(c + 1, v):
                t = sum(1 for i in range(v) if rows[i][c] == "1" and rows[i][c2] == "1")
                if t != lam:
                    good = False
        if lam is None or lam % 2 or (lam // 2) % 2 == 0:
            good = False
        cert = r.get("certificate") or []
        seen = set()
        count = {}
        for kind, x, y in cert:
            if (kind, x, y) in seen or x == y:
                good = False
            seen.add((kind, x, y))
            if kind == "P":
                for c in range(v):
                    if rows[x][c] == "1" and rows[y][c] == "1":
                        count[x, c] = count.get((x, c), 0) + 1
                        count[y, c] = count.get((y, c), 0) + 1
            elif kind == "B":
                for i in range(v):
                    if rows[i][x] == "1" and rows[i][y] == "1":
                        count[i, x] = count.get((i, x), 0) + 1
                        count[i, y] = count.get((i, y), 0) + 1
            else:
                good = False
        if len(cert) % 2 != 1:
            good = False
        if any(t % 2 for t in count.values()):
            good = False
        if good:
            ok += 1
        else:
            bad += 1
            print("INVALID certificate for", r["design"])
    print("parity certificates valid: %d, invalid: %d, consistent systems (no certificate): %d" % (ok, bad, consistent))
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
