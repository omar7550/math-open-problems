#!/usr/bin/env python3
"""Instances for the balanced Z_2-signing of a symmetric 2-(v,k,lam) design, lam = 2r.

Unknowns n_ic (1 iff the sign of incidence (i,c) is -1).  Conditions: two points (rows) disagree in
exactly r of their lam common blocks; the same for two blocks (implied by M M^T = kI; optional).
Gauge: n = 0 on a spanning tree of the incidence graph (BFS from a chosen point).

A formula is a list of clauses plus a list of XOR constraints.  It is written as extended DIMACS
(XOR constraints as 'x' lines, CryptoMiniSat convention: the XOR of the literals is true) and the
sha256 of that text is recorded with every result.

Encodings:
  E1  the encoding of z2_cms.py: y = n_ic xor n_jc as XOR constraints, one XOR over
      the lam y's of a pair, direct cardinality clauses on the y's.
  E2  y definitions as plain clauses; the parity condition of a pair as one XOR constraint over its
      2*lam sign variables, so that the XOR system is exactly the GF(2) system of the parity filter
      (v(v-1) equations in vk unknowns); direct cardinality clauses on the y's.
  E3  pure CNF for solvers without XOR reasoning: as E2, but the GF(2) system is first brought to reduced
      row echelon form (tree variables eliminated) and every row is written as a chain of 3-XORs.
Options: dual (also the block pairs), root (root point of the spanning tree).
"""
import hashlib
import itertools
import sys


def spanning_tree(D, root=0):
    """BFS tree of the incidence graph from point root; list of tree incidences (i,c)."""
    v = len(D)
    seen_p, seen_b, tree = {root}, set(), []
    queue = [("p", root)]
    qi = 0
    while qi < len(queue):
        t, x = queue[qi]
        qi += 1
        if t == "p":
            for c in range(v):
                if D[x][c] and c not in seen_b:
                    seen_b.add(c)
                    tree.append((x, c))
                    queue.append(("b", c))
        else:
            for i in range(v):
                if D[i][x] and i not in seen_p:
                    seen_p.add(i)
                    tree.append((i, x))
                    queue.append(("p", i))
    if len(tree) != 2 * v - 1:
        raise ValueError("incidence graph not connected")
    return tree


def gf2_rref(eqs, nvars, order):
    """Reduced row echelon form over GF(2).  eqs: list of (set_of_vars, rhs).  order: list of all variables;
    pivots are taken as late as possible in this order, so that a pivot is a function of earlier variables.
    Returns list of (pivot, [other vars], rhs); raises ValueError if the system is inconsistent."""
    pos = {x: t for t, x in enumerate(order)}
    rows = []
    for vs, rhs in eqs:
        m = 0
        for x in vs:
            m ^= 1 << pos[x]
        rows.append([m, 1 if rhs else 0])
    piv = {}
    for m, rhs in rows:
        while m:
            hb = m.bit_length() - 1
            p = piv.get(hb)
            if p is None:
                piv[hb] = [m, rhs]
                break
            m ^= p[0]
            rhs ^= p[1]
        else:
            if rhs:
                raise ValueError("inconsistent GF(2) system")
    # back substitution: clear pivot bits from the other rows
    for hb in sorted(piv):
        m, rhs = piv[hb]
        for hb2 in sorted(piv):
            if hb2 > hb and (piv[hb2][0] >> hb) & 1:
                piv[hb2][0] ^= m
                piv[hb2][1] ^= rhs
    out = []
    for hb in sorted(piv):
        m, rhs = piv[hb]
        others = [order[t] for t in range(hb) if (m >> t) & 1]
        out.append((order[hb], others, rhs))
    return out


def build(rows, lam, enc="E2", dual=True, root=0):
    """Returns dict(nvar, clauses, xors, N, tree, free)."""
    v = len(rows)
    D = [[int(ch) for ch in r] for r in rows]
    if lam % 2:
        raise ValueError("lam must be even")
    r = lam // 2
    nvar = 0
    N = {}
    for i in range(v):
        for c in range(v):
            if D[i][c]:
                nvar += 1
                N[i, c] = nvar
    nsign = nvar
    clauses, xors, lin = [], [], []
    tree = spanning_tree(D, root)
    for ic in tree:
        clauses.append([-N[ic]])

    def pair(a_vars, b_vars):
        nonlocal nvar
        ys = []
        for a, b in zip(a_vars, b_vars):
            nvar += 1
            y = nvar
            if enc == "E1":
                xors.append(([a, b, y], False))
            else:
                clauses.extend([[-a, -b, -y], [a, b, -y], [a, -b, y], [-a, b, y]])
            ys.append(y)
        if enc == "E1":
            xors.append((ys, r % 2 == 1))
        else:
            lin.append((a_vars + b_vars, r % 2 == 1))
        for S in itertools.combinations(ys, r + 1):
            clauses.append([-x for x in S])
        for S in itertools.combinations(ys, len(ys) - r + 1):
            clauses.append(list(S))

    for i in range(v):
        for j in range(i + 1, v):
            common = [c for c in range(v) if D[i][c] and D[j][c]]
            if len(common) != lam:
                raise ValueError("rows %d,%d meet in %d columns" % (i, j, len(common)))
            pair([N[i, c] for c in common], [N[j, c] for c in common])
    if dual:
        for c in range(v):
            for c2 in range(c + 1, v):
                common = [i for i in range(v) if D[i][c] and D[i][c2]]
                if len(common) != lam:
                    raise ValueError("columns %d,%d meet in %d rows" % (c, c2, len(common)))
                pair([N[i, c] for i in common], [N[i, c2] for i in common])
    if enc == "E2":
        xors.extend(lin)
    elif enc == "E3":
        tset = set(N[ic] for ic in tree)
        # order: tree variables first (they are 0), then the other sign variables row by row
        order = sorted(tset) + [x for x in range(1, nsign + 1) if x not in tset]
        eqs = [(set(vs), rhs) for vs, rhs in lin] + [({x}, False) for x in tset]
        for pivot, others, rhs in gf2_rref(eqs, nsign, order):
            others = [x for x in others if x not in tset]
            if pivot in tset:
                if others or rhs:
                    raise ValueError("tree variable not eliminated")
                continue
            # pivot = rhs xor XOR(others): chain of 3-XORs
            acc = None
            for x in others:
                if acc is None:
                    acc = x
                else:
                    nvar += 1
                    z = nvar
                    clauses.extend([[-acc, -x, -z], [acc, x, -z], [acc, -x, z], [-acc, x, z]])
                    acc = z
            if acc is None:
                clauses.append([pivot] if rhs else [-pivot])
            elif rhs:
                clauses.extend([[pivot, acc], [-pivot, -acc]])
            else:
                clauses.extend([[pivot, -acc], [-pivot, acc]])
    elif enc != "E1":
        raise ValueError("unknown encoding " + enc)
    tset = set(tree)
    free = [N[ic] for ic in sorted(N) if ic not in tset]
    return {"nvar": nvar, "clauses": clauses, "xors": xors, "N": N, "tree": tree, "free": free, "D": D, "r": r}


def dimacs(F):
    out = ["p cnf %d %d\n" % (F["nvar"], len(F["clauses"]) + len(F["xors"]))]
    for cl in F["clauses"]:
        out.append(" ".join(map(str, cl)) + " 0\n")
    for vs, rhs in F["xors"]:
        lits = list(vs)
        if not rhs:
            lits[0] = -lits[0]
        out.append("x" + " ".join(map(str, lits)) + " 0\n")
    return "".join(out)


def sha(F):
    return hashlib.sha256(dimacs(F).encode()).hexdigest()


def check_signing(D, sign, k):
    """Integer check M M^T = M^T M = k I for sign[(i,c)] in {0,1} (1 = minus) on the support D."""
    v = len(D)
    M = [[0] * v for _ in range(v)]
    for i in range(v):
        for c in range(v):
            if D[i][c]:
                M[i][c] = -1 if sign[i, c] else 1
    for i in range(v):
        for j in range(v):
            want = k if i == j else 0
            if sum(M[i][c] * M[j][c] for c in range(v)) != want:
                return False
            if sum(M[c][i] * M[c][j] for c in range(v)) != want:
                return False
    return True


if __name__ == "__main__":
    import json
    des = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
    name, enc = sys.argv[2], sys.argv[3]
    dual = "nodual" not in sys.argv[4:]
    d = next(x for x in des if x["name"] == name)
    F = build(d["rows"], d["lam"], enc, dual)
    sys.stdout.write(dimacs(F))
