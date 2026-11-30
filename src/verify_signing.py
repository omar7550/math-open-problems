#!/usr/bin/env python3
"""Independent check of a balanced Z_2-signing: builds the matrix M with entries 0, +1, -1 from the
design rows and the signing (1 = minus) and checks, in integers, that the support of M is the design,
that M M^T = k I and that M^T M = k I.
usage: verify_signing.py SIGNED.jsonl      (lines with "rows" and "z2" or "signing", key "i,c")
Prints one line per record; exit 0 iff all pass."""
import json
import sys


def main():
    bad = 0
    for line in open(sys.argv[1]):
        if not line.strip():
            continue
        r = json.loads(line)
        sign = r.get("z2") or r.get("signing")
        rows = r.get("rows")
        if sign is None or rows is None:
            continue
        v = len(rows)
        M = [[0] * v for _ in range(v)]
        ok = True
        for i in range(v):
            for c in range(v):
                if rows[i][c] == "1":
                    key = "%d,%d" % (i, c)
                    if key not in sign:
                        ok = False
                    else:
                        M[i][c] = -1 if sign[key] else 1
        if len(sign) != sum(row.count("1") for row in rows):
            ok = False
        k = rows[0].count("1")
        for i in range(v):
            for j in range(v):
                want = k if i == j else 0
                if sum(M[i][c] * M[j][c] for c in range(v)) != want:
                    ok = False
                if sum(M[c][i] * M[c][j] for c in range(v)) != want:
                    ok = False
        print(r.get("name", r.get("design")), "v=%d k=%d" % (v, k), "M M^T = M^T M = %d I:" % k, "PASS" if ok else "FAIL")
        if not ok:
            bad += 1
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
