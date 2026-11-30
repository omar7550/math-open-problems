#!/usr/bin/env python3
"""CNF encoders for covers of a symmetric 2-(v,k,lam) design D (rows = points,
columns = blocks) that are elliptic semiplanes when the fibre size is lam.

Conventions (one fixed convention, also for non-abelian groups):
  regular cover over G, |G| = lam: voltage g_ic in G on every incidence (i,c);
  cover point (i,a), cover line (c,b), incident iff b = a * g_ic.
  Two cover points (i,a), (j,a') lie on a common line over block c iff
  a * g_ic = a' * g_jc, so the cover is a configuration iff for every pair of
  points i != j the lam elements g_ic * g_jc^-1 (c a common block) are distinct.

  balanced signing over a quotient Q, r = lam / |Q|: every element of Q occurs
  exactly r times among q_ic * q_jc^-1.  (r = 1 is the regular cover.)

  general cover: permutation p_ic of {0..m-1} on every incidence; cover point
  (i,a) is on cover line (c,b) iff b = p_ic(a); condition: for every pair
  i != j and all a, a' exactly one common block c has p_ic(a) = p_jc(a').

Gauge: voltages are the identity on a spanning tree (BFS from point 0) of the
incidence graph.  Extra symmetry breaking: one non-tree incidence carries the
least representative of its Aut(G)-orbit (regular / balanced), or a permutation
with p(0) in {0,1} (general; conjugation by S_m).
"""
import itertools


class CNF:
    def __init__(self):
        self.nv = 0
        self.clauses = []

    def var(self):
        self.nv += 1
        return self.nv

    def add(self, cl):
        self.clauses.append(cl)

    def write(self, path):
        with open(path, "w") as f:
            f.write("p cnf %d %d\n" % (self.nv, len(self.clauses)))
            buf = []
            for c in self.clauses:
                buf.append(" ".join(map(str, c)) + " 0\n")
                if len(buf) >= 100000:
                    f.write("".join(buf))
                    buf = []
            f.write("".join(buf))


def exactly_r(cnf, lits, r):
    """Direct (arc-consistent) encoding of 'exactly r of lits'."""
    n = len(lits)
    if r < 0 or r > n:
        cnf.add([])
        return
    for S in itertools.combinations(lits, r + 1):
        cnf.add([-x for x in S])
    for S in itertools.combinations(lits, n - r + 1):
        cnf.add(list(S))


def spanning_tree(D):
    """BFS tree of the incidence graph from point 0; returns list of tree incidences (i,c)."""
    v = len(D)
    seen_p, seen_b, tree = {0}, set(), []
    queue = [("p", 0)]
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


def aut_min_reps(G):
    """rep[g] = least element of the Aut(G)-orbit of g (brute force, small G)."""
    n, mul, e = G.n, G.mul, G.e
    order = [G.order(x) for x in range(n)]

    def closure(gens):
        seen = {e}
        frontier = [e]
        while frontier:
            nf = []
            for x in frontier:
                for g in gens:
                    y = mul[x][g]
                    if y not in seen:
                        seen.add(y)
                        nf.append(y)
            frontier = nf
        return seen

    gens = []
    H = {e}
    for x in sorted(range(n), key=lambda z: -order[z]):
        if x not in H:
            gens.append(x)
            H = closure(gens)
            if len(H) == n:
                break
    parent = {e: None}
    bfs = [e]
    for x in bfs:
        for gi, g in enumerate(gens):
            y = mul[x][g]
            if y not in parent:
                parent[y] = (x, gi)
                bfs.append(y)
    cands = [[y for y in range(n) if order[y] == order[g]] for g in gens]
    auts = []
    for imgs in itertools.product(*cands):
        phi = {e: e}
        for x in bfs[1:]:
            px, gi = parent[x]
            phi[x] = mul[phi[px]][imgs[gi]]
        if len(set(phi.values())) != n:
            continue
        if all(phi[mul[x][y]] == mul[phi[x]][phi[y]] for x in range(n) for y in range(n)):
            auts.append(phi)
    rep = [min(phi[x] for phi in auts) for x in range(n)]
    return rep, len(auts)


def encode_balanced(D, G, r=1, autbreak=True, dual=True):
    """Balanced G-signing of D with multiplicity r (lam = r*|G|).  r = 1: regular cover.
    Returns (cnf, X) with X[i,c,g] the variable 'voltage of incidence (i,c) is g'."""
    v = len(D)
    q, mul, inv, e = G.n, G.mul, G.inv, G.e
    cnf = CNF()
    inc = [(i, c) for i in range(v) for c in range(v) if D[i][c]]
    X = {}
    for (i, c) in inc:
        for g in range(q):
            X[i, c, g] = cnf.var()
    for (i, c) in inc:
        exactly_r(cnf, [X[i, c, g] for g in range(q)], 1)
    tree = spanning_tree(D)
    tset = set(tree)
    for (i, c) in tree:
        cnf.add([X[i, c, e]])
    if autbreak:
        rep, _ = aut_min_reps(G)
        nt = next(ic for ic in inc if ic not in tset)
        for g in range(q):
            if rep[g] != g:
                cnf.add([-X[nt[0], nt[1], g]])
    for i in range(v):
        Di = D[i]
        for j in range(i + 1, v):
            Dj = D[j]
            common = [c for c in range(v) if Di[c] and Dj[c]]
            if len(common) != r * q:
                raise ValueError("pair (%d,%d) has %d common blocks, expected %d" % (i, j, len(common), r * q))
            Y = {}
            for c in common:
                for d in range(q):
                    Y[c, d] = cnf.var()
            for c in common:
                for s in range(q):
                    xs = X[i, c, s]
                    for t in range(q):
                        d = mul[s][inv[t]]
                        y = Y[c, d]
                        xt = X[j, c, t]
                        cnf.add([-xs, -xt, y])
                        cnf.add([-y, -xs, xt])
                        cnf.add([-y, -xt, xs])
                exactly_r(cnf, [Y[c, d] for d in range(q)], 1)
            for d in range(q):
                exactly_r(cnf, [Y[c, d] for c in common], r)
    if dual:
        # Implied by the row condition (counting: a cover line meets every line over another
        # block exactly once), added as redundant clauses: for blocks c != c2 the elements
        # g_ic^-1 * g_ic2 over the common points i take every value of G exactly r times.
        for c in range(v):
            for c2 in range(c + 1, v):
                common = [i for i in range(v) if D[i][c] and D[i][c2]]
                if len(common) != r * q:
                    raise ValueError("block pair (%d,%d) has %d common points" % (c, c2, len(common)))
                W = {}
                for i in common:
                    for d in range(q):
                        W[i, d] = cnf.var()
                for i in common:
                    for s in range(q):
                        xs = X[i, c, s]
                        for t in range(q):
                            d = mul[inv[s]][t]
                            w = W[i, d]
                            xt = X[i, c2, t]
                            cnf.add([-xs, -xt, w])
                            cnf.add([-w, -xs, xt])
                            cnf.add([-w, -xt, xs])
                    exactly_r(cnf, [W[i, d] for d in range(q)], 1)
                for d in range(q):
                    exactly_r(cnf, [W[i, d] for i in common], r)
    return cnf, X


def decode_voltages(model_true, X):
    volt = {}
    for (i, c, g), var in X.items():
        if var in model_true:
            if (i, c) in volt:
                raise ValueError("two voltages on one incidence")
            volt[i, c] = g
    return volt


def edges_regular(D, G, volt):
    """Edge list of the incidence graph of the regular cover: point (i,a) -> i*m+a,
    line (c,b) -> v*m + c*m + b, incident iff b = a * g_ic."""
    v, m, mul = len(D), G.n, G.mul
    edges = []
    for (i, c), g in volt.items():
        for a in range(m):
            edges.append((i * m + a, v * m + c * m + mul[a][g]))
    return 2 * v * m, sorted(edges)


def encode_perm(D, m, symbreak=True, dual=True):
    """General m-fold cover with permutation voltages.  P[i,c,a,b] <=> p_ic(a) = b."""
    v = len(D)
    cnf = CNF()
    inc = [(i, c) for i in range(v) for c in range(v) if D[i][c]]
    P = {}
    for (i, c) in inc:
        for a in range(m):
            for b in range(m):
                P[i, c, a, b] = cnf.var()
    for (i, c) in inc:
        for a in range(m):
            exactly_r(cnf, [P[i, c, a, b] for b in range(m)], 1)
        for b in range(m):
            exactly_r(cnf, [P[i, c, a, b] for a in range(m)], 1)
    tree = spanning_tree(D)
    tset = set(tree)
    for (i, c) in tree:
        for a in range(m):
            cnf.add([P[i, c, a, a]])
    if symbreak and m >= 3:
        nt = next(ic for ic in inc if ic not in tset)
        cnf.add([P[nt[0], nt[1], 0, 0], P[nt[0], nt[1], 0, 1]])
    for i in range(v):
        Di = D[i]
        for j in range(i + 1, v):
            Dj = D[j]
            common = [c for c in range(v) if Di[c] and Dj[c]]
            if len(common) != m:
                raise ValueError("pair (%d,%d) has %d common blocks, expected %d" % (i, j, len(common), m))
            Z = {}
            for c in common:
                for a in range(m):
                    for b in range(m):
                        Z[c, a, b] = cnf.var()
            for c in common:
                for a in range(m):
                    for b in range(m):
                        z = Z[c, a, b]
                        for t in range(m):
                            pa = P[i, c, a, t]
                            pb = P[j, c, b, t]
                            cnf.add([-pa, -pb, z])
                            cnf.add([-z, -pa, pb])
                            cnf.add([-z, -pb, pa])
                for a in range(m):
                    exactly_r(cnf, [Z[c, a, b] for b in range(m)], 1)
                for b in range(m):
                    exactly_r(cnf, [Z[c, a, b] for a in range(m)], 1)
            for a in range(m):
                for b in range(m):
                    exactly_r(cnf, [Z[c, a, b] for c in common], 1)
    if dual:
        # Implied dual condition: for blocks c != c2 and all b, b2 exactly one common point i
        # has a fibre element a with p_ic(a) = b and p_ic2(a) = b2.
        for c in range(v):
            for c2 in range(c + 1, v):
                common = [i for i in range(v) if D[i][c] and D[i][c2]]
                if len(common) != m:
                    raise ValueError("block pair (%d,%d) has %d common points" % (c, c2, len(common)))
                Zd = {}
                for i in common:
                    for b in range(m):
                        for b2 in range(m):
                            Zd[i, b, b2] = cnf.var()
                for i in common:
                    for b in range(m):
                        for b2 in range(m):
                            z = Zd[i, b, b2]
                            for a in range(m):
                                pa = P[i, c, a, b]
                                pb = P[i, c2, a, b2]
                                cnf.add([-pa, -pb, z])
                                cnf.add([-z, -pa, pb])
                                cnf.add([-z, -pb, pa])
                    for b in range(m):
                        exactly_r(cnf, [Zd[i, b, b2] for b2 in range(m)], 1)
                    for b2 in range(m):
                        exactly_r(cnf, [Zd[i, b, b2] for b in range(m)], 1)
                for b in range(m):
                    for b2 in range(m):
                        exactly_r(cnf, [Zd[i, b, b2] for i in common], 1)
    return cnf, P


def decode_perms(model_true, P, m):
    perm = {}
    for (i, c, a, b), var in P.items():
        if var in model_true:
            perm.setdefault((i, c), [None] * m)
            if perm[i, c][a] is not None:
                raise ValueError("two images")
            perm[i, c][a] = b
    return perm


def edges_perm(D, m, perm):
    v = len(D)
    edges = []
    for (i, c), p in perm.items():
        for a in range(m):
            edges.append((i * m + a, v * m + c * m + p[a]))
    return 2 * v * m, sorted(edges)
