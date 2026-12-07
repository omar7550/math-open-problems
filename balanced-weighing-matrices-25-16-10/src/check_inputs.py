#!/usr/bin/env python3
"""Independent check of rowsearch input files, written separately from rowsearch_prep.py: nothing of the preparation code is
reused; the conditions are recomputed from the design.

For every DESIGN block of every input file the following is checked (v = 25, lam = 10):
  1. ORDER is a permutation of the rows and SUPP lists the supports of the rows in that order;
  2. the levels are consecutive, and every vector of level p vanishes on the rows before position p (by the file
     format) and has a non-zero entry in the row at position p;
  3. X0 and all vectors live on the support of the design;
  4. X0 satisfies all 300 row-pair and 300 column-pair parity equations with right side 1 (two rows, or two
     columns, disagree in an odd number of their 10 common positions), and every vector satisfies the homogeneous
     equations;
  5. X0 and all vectors vanish on a spanning tree of the incidence graph (BFS from the row ORDER[0], recomputed
     here), i.e. the affine space lies inside the gauge;
  6. the vectors are linearly independent and there are exactly DIM of them, where DIM is recomputed here as
     (number of unknowns) - (rank of the 600 parity equations together with the tree equations).
Then X0 + span(vectors) is exactly the set of solutions of the parity system in the tree gauge, which contains
every balanced signing in tree-normal form.
usage: check_inputs.py DESIGNS.jsonl INPUT.txt [INPUT2.txt ...]     exit 0 iff every block passes
"""
import json
import sys

V = 25


def bfs_tree(D, root):
    seen_p, seen_b, tree = {root}, set(), []
    queue = [(0, root)]
    qi = 0
    while qi < len(queue):
        kind, x = queue[qi]
        qi += 1
        if kind == 0:
            for c in range(V):
                if D[x][c] and c not in seen_b:
                    seen_b.add(c)
                    tree.append((x, c))
                    queue.append((1, c))
        else:
            for i in range(V):
                if D[i][x] and i not in seen_p:
                    seen_p.add(i)
                    tree.append((i, x))
                    queue.append((0, i))
    return tree


def rank_of(vecs):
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


def check_block(name, lines, des):
    rows = des[name]["rows"]
    D = [[int(ch) for ch in r] for r in rows]
    it = iter(lines)
    order = list(map(int, next(it).split()[1:]))
    supp = list(map(int, next(it).split()[1:]))
    x0 = list(map(int, next(it).split()[1:]))
    if sorted(order) != list(range(V)):
        return "ORDER is not a permutation"
    for p in range(V):
        if supp[p] != sum(1 << c for c in range(V) if D[order[p]][c]):
            return "SUPP differs from the design at position %d" % p
    vecs = []
    for p in range(V):
        f = next(it).split()
        if f[0] != "LEVEL" or int(f[1]) != p:
            return "bad LEVEL line"
        for _ in range(int(f[2])):
            g = next(it).split()
            if g[0] != "VEC" or len(g) != 1 + V - p:
                return "bad VEC line"
            w = [0] * p + list(map(int, g[1:]))
            if w[p] == 0:
                return "vector of level %d is zero on its row" % p
            vecs.append(w)
    if next(it).strip() != "END":
        return "missing END"

    # cell (i, c) -> bit i * V + c, original row numbering
    def to_int(w):
        m = 0
        for p in range(V):
            if w[p] & ~supp[p]:
                return None
            m |= w[p] << (order[p] * V)
        return m

    X0 = to_int(x0)
    B = [to_int(w) for w in vecs]
    if X0 is None or any(b is None for b in B):
        return "a vector leaves the support"
    eqs = []
    for i in range(V):
        for j in range(i + 1, V):
            m = 0
            for c in range(V):
                if D[i][c] and D[j][c]:
                    m |= (1 << (i * V + c)) | (1 << (j * V + c))
            eqs.append(m)
    for c in range(V):
        for c2 in range(c + 1, V):
            m = 0
            for i in range(V):
                if D[i][c] and D[i][c2]:
                    m |= (1 << (i * V + c)) | (1 << (i * V + c2))
            eqs.append(m)
    if len(eqs) != 600:
        return "wrong number of equations"
    for m in eqs:
        if bin(m & X0).count("1") % 2 != 1:
            return "X0 violates a parity equation"
        for b in B:
            if bin(m & b).count("1") % 2 != 0:
                return "a vector violates a homogeneous parity equation"
    tree = bfs_tree(D, order[0])
    if len(tree) != 2 * V - 1:
        return "tree has the wrong size"
    tmask = 0
    for (i, c) in tree:
        tmask |= 1 << (i * V + c)
    if X0 & tmask or any(b & tmask for b in B):
        return "not in the tree gauge"
    cells = sum(1 for i in range(V) for c in range(V) if D[i][c])
    dim = cells - rank_of(eqs + [1 << (i * V + c) for (i, c) in tree])
    if rank_of(B) != len(B) or len(B) != dim:
        return "the vectors do not form a basis of the solution space (%d vectors, rank %d, dimension %d)" % (
            len(B), rank_of(B), dim)
    return None


def main():
    des = {}
    for l in open(sys.argv[1]):
        if l.strip():
            d = json.loads(l)
            des[d["name"]] = d
    bad = 0
    for path in sys.argv[2:]:
        text = open(path).read().split("DESIGN ")[1:]
        ok = 0
        for blk in text:
            lines = blk.splitlines()
            name = lines[0].strip()
            err = check_block(name, lines[1:], des)
            if err:
                bad += 1
                print(path, name, "FAIL:", err)
            else:
                ok += 1
        print("%s: %d blocks, %d pass" % (path, len(text), ok))
    print("INPUT_CHECK", "PASS" if not bad else "FAIL")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
