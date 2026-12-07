#!/usr/bin/env python3
"""Control designs: PG(3,2) points/planes 2-(15,7,3), Paley QR(23) 2-(23,11,5), QR(11)
2-(11,5,2), the Hall-Lane-Wales biplane 2-(56,11,2) (closed neighbourhoods of the Gewirtz
graph), and the 2-(45,12,3) design of the collinearity graph of GQ(4,2) = H(3,4).
usage: make_controls.py OUT_JSONL
"""
import itertools
import json
import sys

MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]  # GF(4), addition = XOR
CONJ = [0, 1, 3, 2]


def pg32():
    vecs = [v for v in itertools.product((0, 1), repeat=4) if any(v)]
    return [[1 if sum(x * y for x, y in zip(p, h)) % 2 == 0 else 0 for h in vecs] for p in vecs]


def qr(q):
    s = {(x * x) % q for x in range(1, q)}
    return [[1 if (j - i) % q in s else 0 for j in range(q)] for i in range(q)]


def proj_points(dim):
    pts = []
    for v in itertools.product(range(4), repeat=dim):
        nz = [c for c in v if c]
        if nz and nz[0] == 1:
            pts.append(v)
    return pts


def hlw():
    pts = proj_points(3)
    N = len(pts)

    def dot(p, l):
        s = 0
        for a, c in zip(p, l):
            s ^= MUL[a][c]
        return s
    inc = [[dot(p, l) == 0 for l in pts] for p in pts]
    col = set()
    for a, b, c in itertools.combinations(range(N), 3):
        if any(inc[a][L] and inc[b][L] and inc[c][L] for L in range(N)):
            col.add((a, b, c))
    hyp = [frozenset(S) for S in itertools.combinations(range(N), 6)
           if not any(t in col for t in itertools.combinations(S, 3))]
    cls = [h for h in hyp if len(h & hyp[0]) in (0, 2, 6)]
    n = len(cls)
    assert n == 56
    return [[1 if (i == j or not (cls[i] & cls[j])) else 0 for j in range(n)] for i in range(n)]


def gq42():
    pts = proj_points(4)

    def herm(p, q):
        s = 0
        for a, c in zip(p, q):
            s ^= MUL[a][CONJ[c]]
        return s
    iso = [p for p in pts if herm(p, p) == 0]
    assert len(iso) == 45
    return [[1 if (i != j and herm(iso[i], iso[j]) == 0) else 0 for j in range(45)] for i in range(45)]


def check(M, k, lam):
    v = len(M)
    return (all(sum(r) == k for r in M) and all(sum(M[i][c] for i in range(v)) == k for c in range(v))
            and all(sum(a * b for a, b in zip(M[i], M[j])) == lam for i in range(v) for j in range(i + 1, v)))


def main():
    out = sys.argv[1]
    items = [("PG32_15_7_3", pg32(), 7, 3), ("QR23_23_11_5", qr(23), 11, 5), ("QR11_11_5_2", qr(11), 5, 2),
             ("HLW_56_11_2", hlw(), 11, 2), ("GQ42_45_12_3", gq42(), 12, 3)]
    with open(out, "w") as f:
        for name, M, k, lam in items:
            ok = check(M, k, lam)
            print(name, "design check:", ok, file=sys.stderr)
            assert ok
            f.write(json.dumps({"id": name, "rows": ["".join(map(str, r)) for r in M], "k": k, "lam": lam}) + "\n")


if __name__ == "__main__":
    main()
