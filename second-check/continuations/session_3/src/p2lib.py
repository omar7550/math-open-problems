#!/usr/bin/env python3
"""
p2lib.py -- helpers for the referee's tests of src/mc_encoder_p2.py.

Nothing here changes the encoder: the classes below SUBCLASS the classes of the bundle
(mc_encoder.Formula, mc_encoder_plus.PlusFormula, mc_encoder_p2.P2Formula) and only wrap
new(), add(), at_most() and exactly() to record, for every clause, the section of the encoder
that wrote it.  The clauses themselves are written by the unchanged code of the bundle; the
tests check that the traced formula is byte-identical to the one the bundle's script writes.

Sections (labels) of a P2Formula:
  excl        at most one edge or arc per pair
  stepdef     S(u,v) <=> E{u,v} or A(u,v)
  deg         the five "exactly" counters per vertex (edges, out-arcs, in-arcs, out-steps, in-steps)
  p2_force    S(u,w) and S(w,v) -> P2(u,v)
  p2a_force   A(u,w) and S(w,v) -> P2_A(u,v);  S(u,w) and A(w,v) -> P2_A(u,v)
  c3          not S(u,v) or not P2(v,u)                (no 3-cycle)
  c4arc       not P2_A(u,v) or not P2(v,u)             (no 4-cycle with an arc)
  c4edge_def  E{u,w} and E{w,v} -> C(u,v,w)
  c4edge_amo  at most one C(u,v,.)                      (no 4-cycle of edges)
  c5          not P2(u,v) or not P2(v,w) or not S(w,u)  (no 5-cycle; g = 6 only)
  tree        unit clauses of the fixed tree
  lex         lex-leader clauses
For mc_encoder.Formula / PlusFormula the cycle clauses are labelled cyc3, cyc4, cyc5.
"""
import hashlib
import itertools
import json
import os
import subprocess
import sys

LABELS = ["excl", "stepdef", "deg", "p2_force", "p2a_force", "c3", "c4arc", "c4edge_def",
          "c4edge_amo", "c5", "tree", "lex", "cyc3", "cyc4", "cyc5", "cyc6", "cyc7", "iso", "other"]
LID = {l: i for i, l in enumerate(LABELS)}


def load_bundle(src):
    if src not in sys.path:
        sys.path.insert(0, src)
    import mc_encoder, mc_encoder_p2, mc_encoder_plus, mc_graph
    return mc_encoder, mc_encoder_p2, mc_encoder_plus, mc_graph


def make_traced(cls, is_p2):
    class Traced(cls):
        def __init__(self, n, r, z, g, out, store_labels=True):
            self._kind = {}
            self._phase = "init"
            self._in_amo = 0
            self._exactly_calls = 0
            self._p2_made = 0
            self._store = store_labels
            self._lab = bytearray()
            self._tree_units = []
            self._p2_list = []
            self._isp2 = is_p2
            super().__init__(n, r, z, g, out)
            for x in self.E.values():
                self._kind[x] = "E"
            for x in self.A.values():
                self._kind[x] = "A"
            for x in self.S.values():
                self._kind[x] = "S"
            self._phase = "base"

        def new(self):
            x = super().new()
            if self._phase == "init":
                return x
            if self._in_amo:
                k = "cnt"
            elif self._phase == "lex":
                k = "lexeq"
            elif self._phase == "iso":
                k = "M"
            elif self._isp2 and self._phase == "base" and self._exactly_calls == 5 * self.n:
                tot = 2 * self.n * (self.n - 1)
                if self._p2_made < tot:
                    k = "P2" if self._p2_made % 2 == 0 else "P2A"
                    self._p2_made += 1
                    self._p2_list.append(x)
                else:
                    k = "C"
            else:
                k = "?"
            self._kind[x] = k
            return x

        def at_most(self, lits, k):
            self._in_amo += 1
            try:
                super().at_most(lits, k)
            finally:
                self._in_amo -= 1

        def exactly(self, lits, k):
            super().exactly(lits, k)
            self._exactly_calls += 1

        def _label(self, lits):
            ph = self._phase
            if ph in ("tree", "lex", "iso"):
                return ph
            K = self._kind
            if self._in_amo:
                if self._isp2 and self._exactly_calls >= 5 * self.n:
                    return "c4edge_amo"
                return "deg"
            ks = tuple(K[abs(l)] for l in lits)
            pos = tuple(l > 0 for l in lits)
            if all(k in ("E", "A") for k in ks) and len(lits) == 2 and not any(pos):
                return "excl"
            if "S" in ks and all(k in ("E", "A", "S") for k in ks) and any(pos):
                return "stepdef"
            if all(k == "S" for k in ks) and not any(pos) and len(lits) >= 3:
                return "cyc%d" % len(lits)
            if len(lits) == 3 and ks[2] == "P2" and pos == (False, False, True) and ks[:2] == ("S", "S"):
                return "p2_force"
            if len(lits) == 3 and ks[2] == "P2A" and pos == (False, False, True) and ks[:2] in (("A", "S"), ("S", "A")):
                return "p2a_force"
            if len(lits) == 2 and ks == ("S", "P2") and not any(pos):
                return "c3"
            if len(lits) == 2 and ks == ("P2A", "P2") and not any(pos):
                return "c4arc"
            if len(lits) == 3 and ks == ("E", "E", "C") and pos == (False, False, True):
                return "c4edge_def"
            if len(lits) == 3 and ks == ("P2", "P2", "S") and not any(pos):
                return "c5"
            return "other"

        def add(self, lits):
            lab = self._label(lits)
            if self._phase == "tree" and len(lits) == 1:
                self._tree_units.append(lits[0])
            if self._store:
                self._lab.append(LID[lab])
            super().add(lits)

    return Traced


def build_traced(src, which, n, r, z, g, root, lex, body_path, store_labels=True, iso=None):
    """which: 'p2' | 'ref' (mc_encoder.Formula) | 'plus'.  Writes the clause body (no header) to
    body_path and returns the formula object (nv, nc, E, A, S, tree_size, gens, _lab, _tree_units)."""
    mc, p2, plus, mg = load_bundle(src)
    cls = {"p2": p2.P2Formula, "ref": mc.Formula, "plus": plus.PlusFormula}[which]
    T = make_traced(cls, which == "p2")
    with open(body_path, "w") as out:
        F = T(n, r, z, g, out, store_labels=store_labels)
        F.base()
        F._phase = "tree"
        if root == "star":
            F.root_star()
        elif root == "eb":
            F.root_eb()
        else:
            F.tree_size = 0
            F.gens = []
        F._phase = "lex"
        if lex:
            assert root == "eb"
            F.lex(lex)
        F.nc_formula = F.nc
        F.nv_formula = F.nv
        F.M = None
        if iso is not None:
            F._phase = "iso"
            F.M = F.force_isomorphic(iso)
        F.flush()
    return F


def p2_maps(F):
    """P2[(u,v)] and P2_A[(u,v)] of a traced P2Formula, rebuilt from the order in which
    mc_encoder_p2.P2Formula.base creates them (for u: for v != u: P2, then P2_A)."""
    it = iter(F._p2_list)
    P2, P2A = {}, {}
    for u in range(F.n):
        for v in range(F.n):
            if u != v:
                P2[(u, v)] = next(it)
                P2A[(u, v)] = next(it)
    return P2, P2A


def write_cnf(path, nv, body_path, extra=(), keep=None, labels=None):
    """header + body (optionally only the clauses whose label id is in keep) + extra clauses.
    Returns the number of clauses written."""
    tmp = path + ".tmp"
    cnt = 0
    with open(tmp, "w") as fo:
        with open(body_path) as fb:
            if keep is None:
                for line in fb:
                    fo.write(line)
                    cnt += 1
            else:
                for i, line in enumerate(fb):
                    if labels[i] in keep:
                        fo.write(line)
                        cnt += 1
        for c in extra:
            fo.write(" ".join(map(str, c)) + " 0\n")
            cnt += 1
    with open(path, "w") as fo:
        fo.write("p cnf %d %d\n" % (nv, cnt))
        with open(tmp) as ft:
            while True:
                chunk = ft.read(1 << 24)
                if not chunk:
                    break
                fo.write(chunk)
    os.remove(tmp)
    return cnt


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(1 << 22)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def kissat(binary, cnf, time_limit=600):
    """returns (rc, set of true variables or None, number of variables listed)."""
    p = subprocess.run([binary, "-q", "--time=%d" % time_limit, cnf], stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, universal_newlines=True)
    if p.returncode != 10:
        return p.returncode, None, 0
    true = set()
    listed = 0
    for line in p.stdout.splitlines():
        if line.startswith("v"):
            for x in line.split()[1:]:
                x = int(x)
                if x:
                    listed += 1
                    if x > 0:
                        true.add(x)
    return 10, true, listed


# ------------------------------------------------------------------ graphs
def relation(G):
    """R[u][v]: 0 none, 1 edge, 2 arc u->v, 3 arc v->u (own routine; raises on a pair used twice)."""
    n = G["n"]
    R = [[0] * n for _ in range(n)]
    for u, v in G["edges"]:
        assert u != v and R[u][v] == 0 and R[v][u] == 0
        R[u][v] = R[v][u] = 1
    for u, v in G["arcs"]:
        assert u != v and R[u][v] == 0 and R[v][u] == 0
        R[u][v] = 2
        R[v][u] = 3
    return R


def graph_of(R):
    n = len(R)
    return {"n": n, "edges": [[u, v] for u in range(n) for v in range(u + 1, n) if R[u][v] == 1],
            "arcs": [[u, v] for u in range(n) for v in range(n) if R[u][v] == 2]}


def own_girth(R, cap=12):
    """shortest cycle (>= 3 distinct vertices; edges either way, arcs forward), by BFS from every
    step u -> v for a shortest path v -> u that does not use the pair {u, v}.  None if > cap."""
    from collections import deque
    n = len(R)
    step = [[v for v in range(n) if R[u][v] in (1, 2)] for u in range(n)]
    best = None
    for u in range(n):
        for v in step[u]:
            dist = {v: 0}
            q = deque([v])
            found = None
            while q and found is None:
                x = q.popleft()
                if dist[x] + 2 > (best if best is not None else cap):
                    break
                for y in step[x]:
                    if (x == v and y == u):
                        continue
                    if y not in dist:
                        dist[y] = dist[x] + 1
                        if y == u:
                            found = dist[y]
                            break
                        q.append(y)
            if found is not None and found + 1 >= 3 and (best is None or found + 1 < best):
                best = found + 1
    return best if best is not None and best <= cap else None


def own_check(G, r, z, g, exact=True):
    """(ok, message): degrees by counting, girth by own_girth.  exact=False: girth >= g."""
    try:
        R = relation(G)
    except AssertionError:
        return False, "a pair is used twice or a loop"
    n = G["n"]
    for u in range(n):
        d = (R[u].count(1), R[u].count(2), R[u].count(3))
        if d != (r, z, z):
            return False, "vertex %d has degrees %s" % (u, d)
    gi = own_girth(R, cap=max(g, 3) + 2)
    if exact and gi != g:
        return False, "girth %s, expected %d" % (gi, g)
    if not exact and gi is not None and gi < g:
        return False, "girth %s < %d" % (gi, g)
    return True, "ok n=%d (%d,%d)-regular girth %s" % (n, r, z, gi)


# ------------------------------------------------------------------ tree embedding and lex-leader
def tree_relations(F):
    invE = {x: k for k, x in F.E.items()}
    invA = {x: k for k, x in F.A.items()}
    fe, fa = [], []
    for x in F._tree_units:
        assert x > 0
        if x in invE:
            fe.append(invE[x])
        else:
            fa.append(invA[x])
    return fe, fa


def embed_tree(R, n, fe, fa, start=0, rng=None):
    """label -> vertex of the graph with relation R such that every fixed edge and arc is present.
    Greedy: walk along the fixed relations, taking an unused neighbour of the right kind
    (a random one if rng is given)."""
    und = [[v for v in range(n) if R[u][v] == 1] for u in range(n)]
    out = [[v for v in range(n) if R[u][v] == 2] for u in range(n)]
    inn = [[v for v in range(n) if R[u][v] == 3] for u in range(n)]
    labels = sorted({x for e in fe + fa for x in e})
    phi = {}
    used = set()
    if labels:
        phi[labels[0]] = start
        used.add(start)
    todo = [("e", u, v) for u, v in fe] + [("a", u, v) for u, v in fa]

    def pick(cand):
        c = [x for x in cand if x not in used]
        if not c:
            raise ValueError("no unused neighbour of the right kind")
        return rng.choice(c) if rng else c[0]

    progress = True
    while todo and progress:
        progress = False
        rest = []
        for kind, u, v in todo:
            if u in phi and v in phi:
                if R[phi[u]][phi[v]] != (1 if kind == "e" else 2):
                    raise ValueError("tree relation not satisfied by the greedy embedding")
                progress = True
            elif u in phi:
                c = pick(und[phi[u]] if kind == "e" else out[phi[u]])
                phi[v] = c; used.add(c); progress = True
            elif v in phi:
                c = pick(und[phi[v]] if kind == "e" else inn[phi[v]])
                phi[u] = c; used.add(c); progress = True
            else:
                rest.append((kind, u, v))
        todo = rest
    if todo:
        raise ValueError("tree not connected to the start label")
    free = [x for x in range(n) if x not in used]
    if rng:
        rng.shuffle(free)
    for lab in range(n):
        if lab not in phi:
            phi[lab] = free.pop(0)
    assert sorted(phi.values()) == list(range(n))
    return phi


def lex_generators(F, lex):
    """the vertex involutions of F.lex(lex), in the order of mc_encoder.Formula.lex"""
    gens = []
    if "X" in lex:
        for x in range(F.tree_size, F.n - 1):
            gens.append({x: x + 1, x + 1: x})
    if "T" in lex:
        gens.extend(F.gens)
    return gens


def hill_climb(R, F, lex):
    """Relabel (by the generators of the formula's lex-leader constraints) until V <=_lex V o pi
    for every generator pi, V in the formula's own variable order.  Returns (R', steps)."""
    n = F.n
    order = F.var_order()                     # ("E", u, v), ("A", u, v), ("A", v, u) for v, u < v
    gens = lex_generators(F, lex)
    plans = []
    for m in gens:
        moved = set(m)
        pi = lambda x, m=m: m.get(x, x)
        plan = []
        for (k, u, v) in order:
            if u in moved or v in moved:
                pu, pv = pi(u), pi(v)
                if (k == "E" and {pu, pv} == {u, v}) or (k == "A" and (pu, pv) == (u, v)):
                    continue
                plan.append((1 if k == "E" else 2, u, v, pu, pv))
        plans.append((m, plan))
    steps = 0
    improved = True
    while improved:
        improved = False
        for m, plan in plans:
            better = False
            for code, u, v, pu, pv in plan:
                x = 1 if R[u][v] == code else 0
                y = 1 if R[pu][pv] == code else 0
                if x != y:
                    better = (y < x)          # V o pi smaller than V at the first difference
                    break
            if better:
                perm = [m.get(x, x) for x in range(n)]
                R = [[R[perm[u]][perm[v]] for v in range(n)] for u in range(n)]
                steps += 1
                improved = True
    return R, steps


def units_for(F, R):
    n = F.n
    u_ = []
    for (u, v), x in F.E.items():
        u_.append([x if R[u][v] == 1 else -x])
    for (u, v), x in F.A.items():
        u_.append([x if R[u][v] == 2 else -x])
    return u_


def model_graph(F, true):
    return {"n": F.n, "edges": [[u, v] for (u, v), x in F.E.items() if x in true],
            "arcs": [[u, v] for (u, v), x in F.A.items() if x in true]}


# ------------------------------------------------------------------ constructions
def heawood():
    """(3,6)-cage: incidence graph of the Fano plane; points 0..6, lines 7..13."""
    return 14, [(i, 7 + j) for i in range(7) for j in range(7) if (i - j) % 7 in (0, 1, 3)]


def pg23():
    """(4,6)-cage: incidence graph of PG(2,3), difference set {0,1,3,9} mod 13."""
    return 26, [(i, 13 + j) for i in range(13) for j in range(13) if (i - j) % 13 in (0, 1, 3, 9)]


def hoffman_singleton():
    """50 vertices: pentagons P_h (h,j) -> 5h+j, pentagrams Q_i (i,j) -> 25+5i+j;
    P_h: j ~ j+1; Q_i: j ~ j+2; (P,h,j) ~ (Q,i,h*i+j)."""
    E = set()
    for h in range(5):
        for j in range(5):
            E.add(tuple(sorted((5 * h + j, 5 * h + (j + 1) % 5))))
            E.add(tuple(sorted((25 + 5 * h + j, 25 + 5 * h + (j + 2) % 5))))
    for h in range(5):
        for i in range(5):
            for j in range(5):
                E.add((5 * h + j, 25 + 5 * i + (h * i + j) % 5))
    return 50, sorted(E)


def cage55():
    """a 5-regular graph of girth 5 on 30 vertices: Hoffman-Singleton minus the two disjoint
    Petersen subgraphs P_0 + Q_0 and P_1 + Q_1."""
    n, E = hoffman_singleton()
    drop = set(range(0, 10)) | set(range(25, 35))
    keep = [v for v in range(n) if v not in drop]
    idx = {v: i for i, v in enumerate(keep)}
    return len(keep), [(idx[u], idx[v]) for u, v in E if u in idx and v in idx]


def adg_product(n0, E0, z, g):
    """arXiv:2009.13709, upper-bound theorem: g copies of an r-regular graph of girth >= g on n0
    vertices; arcs j_i -> (j+k)_{i+1} for k = 0..z-1 (z <= n0), copies taken mod g."""
    assert 1 <= z <= n0
    edges = [[i * n0 + u, i * n0 + v] for i in range(g) for u, v in E0]
    arcs = [[i * n0 + j, ((i + 1) % g) * n0 + (j + k) % n0] for i in range(g) for j in range(n0) for k in range(z)]
    return {"n": g * n0, "edges": edges, "arcs": arcs}
