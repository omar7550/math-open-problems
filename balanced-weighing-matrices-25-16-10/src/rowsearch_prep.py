#!/usr/bin/env python3
"""Input files for rowsearch (src/rowsearch.c): the parity solution space of a design in echelon form with respect
to a row order.

The parity system (W. de Launey, J. Combin. Math. Combin. Comput. 11 (1992), equation (3.2)): two rows of a balanced
signing of a (v,k,lam) design with lam = 2r, r odd, disagree in an odd number of their common blocks, and the same for
two columns; with the tree gauge (signs + on a BFS spanning tree of the incidence graph from the root point) this is
an affine space over GF(2) (dimension 75 for every symmetric (25,16,10) design).

Row order: the root first, then greedily the row whose addition increases the dimension of the restricted space
least.  The estimate printed is log2 of the expected number of partial solutions per level, assuming that each pair
of rows passes with probability 252/512.

usage: rowsearch_prep.py DESIGNS.jsonl OUT.txt NAME[,NAME...] [--root R | --best-root N] [--transpose] [--second OUT2]
--best-root N tries the roots 0..N-1 and keeps the one with the smallest estimated number of candidates.
--second OUT2 writes, in the same pass, the input for the second-best root to OUT2 (a different gauge tree and a
different row order, used for the cross-check runs).
--transpose works on the transposed matrix (the dual design); names get the suffix T.
Prints one JSON line per design with the order and the estimates.
"""
import json
import math
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bw_sat import spanning_tree  # noqa: E402

V = 25
P = math.log2(252 / 512)


def solution_space(rows, root):
    """Returns D, cell index, particular solution n0 and a basis (ints over the cells)."""
    v = len(rows)
    D = [[int(ch) for ch in r] for r in rows]
    idx = {}
    for i in range(v):
        for c in range(v):
            if D[i][c]:
                idx[i, c] = len(idx)
    eqs = []
    for i in range(v):
        for j in range(i + 1, v):
            m = 0
            for c in range(v):
                if D[i][c] and D[j][c]:
                    m ^= (1 << idx[i, c]) ^ (1 << idx[j, c])
            eqs.append([m, 1])
    for c in range(v):
        for c2 in range(c + 1, v):
            m = 0
            for i in range(v):
                if D[i][c] and D[i][c2]:
                    m ^= (1 << idx[i, c]) ^ (1 << idx[i, c2])
            eqs.append([m, 1])
    for ic in spanning_tree(D, root):
        eqs.append([1 << idx[ic], 0])
    piv = {}
    for m, r in eqs:
        while m:
            hb = m.bit_length() - 1
            if hb in piv:
                m ^= piv[hb][0]
                r ^= piv[hb][1]
            else:
                piv[hb] = [m, r]
                break
        else:
            if r:
                raise ValueError("parity system inconsistent")
    for hb in sorted(piv):
        m, r = piv[hb]
        for hb2 in piv:
            if hb2 > hb and (piv[hb2][0] >> hb) & 1:
                piv[hb2][0] ^= m
                piv[hb2][1] ^= r
    nv = len(idx)
    free = [x for x in range(nv) if x not in piv]
    n0 = 0
    for hb, (m, r) in piv.items():
        if r:
            n0 |= 1 << hb
    basis = []
    for fr in free:
        vec = 1 << fr
        for hb, (m, r) in piv.items():
            if (m >> fr) & 1:
                vec |= 1 << hb
        basis.append(vec)
    # check: n0 and n0 + b satisfy all equations
    for m, r in eqs:
        if bin(m & n0).count("1") % 2 != r:
            raise ValueError("particular solution wrong")
        for b in basis:
            if bin(m & b).count("1") % 2:
                raise ValueError("basis vector wrong")
    return D, idx, n0, basis


def rank(vecs):
    piv = {}
    r = 0
    for m in vecs:
        while m:
            hb = m.bit_length() - 1
            if hb in piv:
                m ^= piv[hb]
            else:
                piv[hb] = m
                r += 1
                break
    return r


def prepare(rows, root):
    D, idx, n0, basis = solution_space(rows, root)
    rowmask = [sum(1 << idx[i, c] for c in range(V) if D[i][c]) for i in range(V)]
    order = [root]
    mask = rowmask[root]
    dims = [rank([b & mask for b in basis])]
    while len(order) < V:
        best = None
        for i in range(V):
            if i in order:
                continue
            d = rank([b & (mask | rowmask[i]) for b in basis])
            if best is None or d < best[0]:
                best = (d, i)
        order.append(best[1])
        mask |= rowmask[best[1]]
        dims.append(best[0])
    surv = [dims[t] + P * (t * (t + 1) / 2) for t in range(V)]
    gen = [dims[t] + P * (t * (t - 1) / 2) for t in range(V)]
    # echelon form with respect to the row order: earlier rows = more significant bits
    pos = {r: p for p, r in enumerate(order)}
    newbit = {}
    for (i, c), x in idx.items():
        newbit[x] = (V - 1 - pos[i]) * V + c

    def conv(vec):
        out = 0
        x = 0
        while vec:
            if vec & 1:
                out |= 1 << newbit[x]
            vec >>= 1
            x += 1
        return out

    piv = {}
    for b in basis:
        m = conv(b)
        while m:
            hb = m.bit_length() - 1
            if hb in piv:
                m ^= piv[hb]
            else:
                piv[hb] = m
                break
        else:
            raise ValueError("basis dependent")
    levels = [[] for _ in range(V)]
    for hb in sorted(piv, reverse=True):
        p = V - 1 - hb // V
        levels[p].append(piv[hb])
    n0c = conv(n0)

    def words(vec):
        return [(vec >> ((V - 1 - p) * V)) & ((1 << V) - 1) for p in range(V)]

    for p in range(V):
        if len(levels[p]) != dims[p] - (dims[p - 1] if p else 0):
            raise ValueError("level sizes do not match the dimensions")
        for vecx in levels[p]:
            if any(words(vecx)[q] for q in range(p)):
                raise ValueError("vector not zero on earlier rows")
    supp = [sum(1 << c for c in range(V) if D[order[p]][c]) for p in range(V)]
    text = ["ORDER " + " ".join(map(str, order)), "SUPP " + " ".join(map(str, supp)),
            "X0 " + " ".join(map(str, words(n0c)))]
    for p in range(V):
        text.append("LEVEL %d %d" % (p, len(levels[p])))
        for vecx in levels[p]:
            text.append("VEC " + " ".join(map(str, words(vecx)[p:])))
    text.append("END")
    info = {"root": root, "order": order, "dims": dims, "deltas": [len(x) for x in levels],
            "log2_peak_survivors": round(max(surv), 1), "log2_peak_candidates": round(max(gen), 1),
            "log2_total_candidates": round(math.log2(sum(2 ** g for g in gen)), 1)}
    return "\n".join(text) + "\n", info


def main():
    desp, outp, names = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
    root, best, transpose, second = 0, 0, False, None
    a = sys.argv[4:]
    while a:
        if a[0] == "--root":
            root = int(a[1])
            a = a[2:]
        elif a[0] == "--best-root":
            best = int(a[1])
            a = a[2:]
        elif a[0] == "--second":
            second = a[1]
            a = a[2:]
        elif a[0] == "--transpose":
            transpose = True
            a = a[1:]
        else:
            raise SystemExit("bad option " + a[0])
    des = {}
    for l in open(desp):
        if l.strip():
            d = json.loads(l)
            des[d["name"]] = d
    out2 = open(second, "w") if second else None
    with open(outp, "w") as out:
        for nm in names:
            rows = des[nm]["rows"]
            if transpose:
                rows = ["".join(rows[i][c] for i in range(V)) for c in range(V)]
            cands = range(best) if best else [root]
            allc = sorted((prepare(rows, r) for r in cands), key=lambda ti: (ti[1]["log2_total_candidates"], ti[1]["root"]))
            choice = allc[0]
            label = nm + ("T" if transpose else "")
            out.write("DESIGN %s\n" % label + choice[0])
            rec = {"design": label, "rank": 0}
            rec.update(choice[1])
            print(json.dumps(rec), flush=True)
            if out2 is not None and len(allc) > 1:
                out2.write("DESIGN %s\n" % label + allc[1][0])
                rec = {"design": label, "rank": 1}
                rec.update(allc[1][1])
                print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
