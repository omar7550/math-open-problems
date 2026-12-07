#!/usr/bin/env python3
"""Build the lists of base designs as JSON lines {"name", "v", "k", "lam", "rows"}.
rows[i][c] = '1' iff point i lies on block c.  Every design is checked exactly
(row sums, column sums, every pair of rows meets in lam columns, and the same for columns).

usage: designs.py FAMILY RAWDIR OUT.jsonl
FAMILY:
  d15      the five 2-(15,7,3) designs (Spence 15-7-3) and their duals, plus PG(3,2) built directly
  d45      A for the 78 srg(45,12,3,3) (Spence 45-12-3-3)
  d45i     A + I for the same graphs (not designs; only for the fallback test) -- not written
  d25      complements of the 78 designs 2-(25,9,3) (Spence 25-9-3) and their duals: 2-(25,16,10)
  d40      PG(3,3) points/planes and A + I for the 28 srg(40,12,2,4) (McKay sr401224.g6)
  d36a     A + I for the 180 srg(36,14,4,6) (McKay sr361446.g6)
  d36b     A for the 32548 srg(36,15,6,6) (McKay sr361566.g6.gz)
  d31      complement of PG(4,2) points/hyperplanes: 2-(31,16,8)
  typeL    J - I on n+1 points, n in {3,4,5,7,8,9,11} (positive controls: type-L semiplanes)
  mcf45    development of the McFarland (45,12,3) difference set in Z_3^2 x Z_5
  typeD    complements of PG(2,2) and PG(2,3) (positive controls: type-D semiplanes 14_4 and 78_9)
"""
import gzip
import itertools
import json
import os
import sys


def check_design(rows, k, lam):
    v = len(rows)
    M = [[int(ch) for ch in r] for r in rows]
    if any(len(r) != v for r in M):
        return False
    if any(sum(r) != k for r in M):
        return False
    cols = [[M[i][c] for i in range(v)] for c in range(v)]
    if any(sum(c) != k for c in cols):
        return False
    bits = [int(r, 2) for r in rows]
    for i in range(v):
        for j in range(i + 1, v):
            if bin(bits[i] & bits[j]).count("1") != lam:
                return False
    cb = [int("".join(map(str, c)), 2) for c in cols]
    for i in range(v):
        for j in range(i + 1, v):
            if bin(cb[i] & cb[j]).count("1") != lam:
                return False
    return True


def read_matrices(path, v):
    """Spence format: blocks of v lines of v characters 0/1."""
    mats, cur = [], []
    for line in open(path):
        s = line.strip()
        if len(s) == v and set(s) <= {"0", "1"}:
            cur.append(s)
            if len(cur) == v:
                mats.append(cur)
                cur = []
        elif s == "":
            if cur:
                raise ValueError("incomplete matrix in " + path)
        # other lines (headers) are ignored
    if cur:
        raise ValueError("incomplete matrix at end of " + path)
    return mats


def g6_decode(line):
    s = line.strip()
    data = [ord(ch) - 63 for ch in s]
    if data[0] <= 62:
        n = data[0]
        data = data[1:]
    else:
        raise ValueError("large graph6 not supported")
    bits = []
    for d in data:
        for sh in (5, 4, 3, 2, 1, 0):
            bits.append((d >> sh) & 1)
    A = [[0] * n for _ in range(n)]
    p = 0
    for j in range(1, n):
        for i in range(j):
            if bits[p]:
                A[i][j] = A[j][i] = 1
            p += 1
    return A


def transpose(rows):
    v = len(rows)
    return ["".join(rows[i][c] for i in range(v)) for c in range(v)]


def complement(rows):
    return ["".join("1" if ch == "0" else "0" for ch in r) for r in rows]


def plus_identity(A):
    n = len(A)
    return ["".join("1" if (A[i][j] or i == j) else "0" for j in range(n)) for i in range(n)]


def to_rows(A):
    return ["".join(str(x) for x in r) for r in A]


def pg_points(d, q):
    """Normalised non-zero vectors of GF(q)^(d+1), q prime."""
    pts = []
    for vec in itertools.product(range(q), repeat=d + 1):
        nz = [x for x in vec if x]
        if nz and nz[0] == 1:
            pts.append(vec)
    return pts


def pg_design(d, q):
    """Points versus hyperplanes of PG(d,q), q prime."""
    pts = pg_points(d, q)
    return ["".join("1" if sum(a * b for a, b in zip(p, h)) % q == 0 else "0" for h in pts) for p in pts]


def emit(out, name, rows, k, lam, extra=None):
    if not check_design(rows, k, lam):
        raise ValueError("%s is not a symmetric 2-(%d,%d,%d) design" % (name, len(rows), k, lam))
    rec = {"name": name, "v": len(rows), "k": k, "lam": lam, "rows": rows}
    if extra:
        rec.update(extra)
    out.write(json.dumps(rec) + "\n")


def main():
    fam, raw, outp = sys.argv[1], sys.argv[2], sys.argv[3]
    n = 0
    with open(outp, "w") as out:
        if fam == "d15":
            emit(out, "PG32", pg_design(3, 2), 7, 3)
            n += 1
            for t, rows in enumerate(read_matrices(os.path.join(raw, "spence_15-7-3.txt"), 15), 1):
                emit(out, "s15_%d" % t, rows, 7, 3)
                emit(out, "s15_%dT" % t, transpose(rows), 7, 3)
                n += 2
        elif fam == "d45":
            for t, rows in enumerate(read_matrices(os.path.join(raw, "spence_srg_45-12-3-3.txt"), 45), 1):
                emit(out, "srg45_%02d" % t, rows, 12, 3)
                n += 1
        elif fam == "d25":
            for t, rows in enumerate(read_matrices(os.path.join(raw, "spence_25-9-3.txt"), 25), 1):
                if not check_design(rows, 9, 3):
                    raise ValueError("25-9-3 design %d fails" % t)
                c = complement(rows)
                emit(out, "d25_%02d" % t, c, 16, 10)
                emit(out, "d25_%02dT" % t, transpose(c), 16, 10)
                n += 2
        elif fam == "d40":
            emit(out, "PG33", pg_design(3, 3), 13, 4)
            n += 1
            for t, line in enumerate(open(os.path.join(raw, "sr401224.g6")), 1):
                if line.strip():
                    emit(out, "srg40_%02dpI" % t, plus_identity(g6_decode(line)), 13, 4)
                    n += 1
        elif fam == "d36a":
            for t, line in enumerate(open(os.path.join(raw, "sr361446.g6")), 1):
                if line.strip():
                    emit(out, "srg36a_%03dpI" % t, plus_identity(g6_decode(line)), 15, 6)
                    n += 1
        elif fam == "d36b":
            with gzip.open(os.path.join(raw, "sr361566.g6.gz"), "rt") as f:
                for t, line in enumerate(f, 1):
                    if line.strip():
                        emit(out, "srg36b_%05d" % t, to_rows(g6_decode(line)), 15, 6)
                        n += 1
        elif fam == "typeL":
            # J - I on n+1 points: 2-(n+1, n, n-1); its covers with fibre n-1 are the type-L semiplanes
            for nn in (3, 4, 5, 7, 8, 9, 11):
                rows = ["".join("0" if i == c else "1" for c in range(nn + 1)) for i in range(nn + 1)]
                emit(out, "JmI_%d" % (nn + 1), rows, nn, nn - 1)
                n += 1
        elif fam == "mcf45":
            # McFarland difference set in Z_3^2 x Z_5: D = union of H_i x {i+1}, H_i the four subgroups of order 3
            gens = [(1, 0), (0, 1), (1, 1), (1, 2)]
            Dset = set()
            for t, (ga, gb) in enumerate(gens, 1):
                for s3 in range(3):
                    Dset.add(((s3 * ga) % 3, (s3 * gb) % 3, t))
            els = [(a, b, t) for a in range(3) for b in range(3) for t in range(5)]
            rows = ["".join("1" if ((x[0] - g[0]) % 3, (x[1] - g[1]) % 3, (x[2] - g[2]) % 5) in Dset else "0"
                            for g in els) for x in els]
            emit(out, "mcfarland45", rows, 12, 3)
            n += 1
        elif fam == "typeD":
            # complements of PG(2,q): 2-(q^2+q+1, q^2, q^2-q); the Baer-subplane semiplanes (type D) cover them
            emit(out, "PG22c", complement(pg_design(2, 2)), 4, 2)
            emit(out, "PG23c", complement(pg_design(2, 3)), 9, 6)
            n += 2
        elif fam == "d31":
            emit(out, "PG42c", complement(pg_design(4, 2)), 16, 8)
            n += 1
        else:
            raise SystemExit("unknown family")
    print(fam, n, "designs written to", outp)


if __name__ == "__main__":
    main()
