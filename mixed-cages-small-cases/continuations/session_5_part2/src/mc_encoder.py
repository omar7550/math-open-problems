#!/usr/bin/env python3
"""
mc_encoder.py -- audit encoder (written from the definition, before reading the
audited bundle's src/encoder.py).

Formula F(n,r,z,g): "there is a mixed graph on vertices 0..n-1, no loops, at most
one edge or arc per pair, every vertex on exactly r edges, z out-arcs and z in-arcs,
and no cycle of length 3..g-1" (cycle = closed sequence of pairwise distinct
vertices, each step an edge in either direction or an arc along its direction;
arXiv:2610.14110v1, Section 2).  Girth >= g is a relaxation of girth = g, so an
UNSAT answer refutes the existence of an (r,z,g)-mixed graph on n vertices.

Primary variables
  E{u,v}  (u<v)   edge u - v
  A(u,v)  (u!=v)  arc  u -> v
Derived
  S(u,v)  (u!=v)  step u ~> v  <=>  E{u,v} or A(u,v)

Symmetry breaking, each switchable, each justified in AUDIT.md:
  --root none   nothing fixed
  --root star   neighbourhood of vertex 0 fixed (N(0)=1..r, N+(0)=r+1..r+z,
                N-(0)=r+z+1..r+2z)                     [relabelling only]
  --root eb     the tree of Theorem 3.1 fixed on vertices 0..EB-1
  --lex X       lex-leader (lex-min) for adjacent transpositions of excess vertices
  --lex T       lex-leader (lex-min) for generators of the tree automorphisms:
                adjacent transpositions inside A, inside B, adjacent sibling-subtree
                swaps inside the Moore trees
  All lex-leader constraints use ONE total order of the primary variables:
     for v=1..n-1: for u=0..v-1:  E{u,v}, A(u,v), A(v,u)
  and only vertex permutations that are involutions mapping the fixed tree to
  itself (arc directions are never reversed).
"""
import argparse, itertools, json, sys


class Formula:
    def __init__(self, n, r, z, g, out):
        self.n, self.r, self.z, self.g = n, r, z, g
        self.nv = 0
        self.nc = 0
        self.out = out
        self.buf = []
        self.E = {}
        self.A = {}
        self.S = {}
        for u in range(n):
            for v in range(u + 1, n):
                self.E[(u, v)] = self.new()
        for u in range(n):
            for v in range(n):
                if u != v:
                    self.A[(u, v)] = self.new()
        self.n_primary = self.nv
        for u in range(n):
            for v in range(n):
                if u != v:
                    self.S[(u, v)] = self.new()

    def new(self):
        self.nv += 1
        return self.nv

    def e(self, u, v):
        return self.E[(u, v)] if u < v else self.E[(v, u)]

    def add(self, lits):
        self.buf.append(" ".join(map(str, lits)) + " 0\n")
        self.nc += 1
        if len(self.buf) >= 200000:
            self.flush()

    def flush(self):
        if self.buf:
            self.out.write("".join(self.buf))
            self.buf = []

    # ---------------------------------------------------------------- base
    def at_most(self, lits, k):
        """Sinz sequential counter: at most k of lits are true."""
        m = len(lits)
        if k >= m:
            return
        if k == 0:
            for l in lits:
                self.add([-l])
            return
        s = [[self.new() for _ in range(k)] for _ in range(m - 1)]
        self.add([-lits[0], s[0][0]])
        for j in range(1, k):
            self.add([-s[0][j]])
        for i in range(1, m - 1):
            self.add([-lits[i], s[i][0]])
            self.add([-s[i - 1][0], s[i][0]])
            for j in range(1, k):
                self.add([-lits[i], -s[i - 1][j - 1], s[i][j]])
                self.add([-s[i - 1][j], s[i][j]])
            self.add([-lits[i], -s[i - 1][k - 1]])
        self.add([-lits[m - 1], -s[m - 2][k - 1]])

    def exactly(self, lits, k):
        self.at_most(lits, k)
        self.at_most([-l for l in lits], len(lits) - k)

    def base(self):
        n, r, z, g = self.n, self.r, self.z, self.g
        # at most one edge or arc per pair
        for u in range(n):
            for v in range(u + 1, n):
                e, a, b = self.E[(u, v)], self.A[(u, v)], self.A[(v, u)]
                self.add([-e, -a])
                self.add([-e, -b])
                self.add([-a, -b])
        # step variables
        for u in range(n):
            for v in range(n):
                if u != v:
                    s, e, a = self.S[(u, v)], self.e(u, v), self.A[(u, v)]
                    self.add([-e, s])
                    self.add([-a, s])
                    self.add([-s, e, a])
        # regularity
        for u in range(n):
            others = [v for v in range(n) if v != u]
            self.exactly([self.e(u, v) for v in others], r)
            self.exactly([self.A[(u, v)] for v in others], z)
            self.exactly([self.A[(v, u)] for v in others], z)
        # no cycle of length t for 3 <= t <= g-1.  Each cyclic sequence is listed
        # once, starting at its smallest vertex.
        S = self.S
        for t in range(3, g):
            for x0 in range(n):
                rest = range(x0 + 1, n)
                for p in itertools.permutations(rest, t - 1):
                    cyc = (x0,) + p
                    self.add([-S[(cyc[i], cyc[(i + 1) % t])] for i in range(t)])

    # ---------------------------------------------------------------- roots
    def root_star(self):
        r, z = self.r, self.z
        assert self.n >= 1 + r + 2 * z
        for v in range(1, r + 1):
            self.add([self.e(0, v)])
        for v in range(r + 1, r + z + 1):
            self.add([self.A[(0, v)]])
        for v in range(r + z + 1, r + 2 * z + 1):
            self.add([self.A[(v, 0)]])
        self.tree_size = 1 + r + 2 * z
        self.gens = []

    def root_eb(self):
        """Tree of Theorem 3.1 on vertices 0..EB-1; returns generator involutions."""
        n, r, z, g = self.n, self.r, self.z, self.g
        nxt = [0]

        def fresh():
            nxt[0] += 1
            return nxt[0] - 1

        spine = [fresh() for _ in range(g - 2)]
        Aset = [fresh() for _ in range(z)]
        Bset = [fresh() for _ in range(z)]
        units = []
        for i in range(g - 3):
            units.append(self.A[(spine[i], spine[i + 1])])
        for a in Aset:
            units.append(self.A[(a, spine[0])])
        for b in Bset:
            units.append(self.A[(spine[-1], b)])
        gens = []
        for i in range(len(Aset) - 1):
            gens.append({Aset[i]: Aset[i + 1], Aset[i + 1]: Aset[i]})
        for i in range(len(Bset) - 1):
            gens.append({Bset[i]: Bset[i + 1], Bset[i + 1]: Bset[i]})

        def grow(node, depth, maxdepth, is_root):
            """returns list of labels of the subtree rooted at node in a fixed
            traversal order (so that sibling subtrees can be matched)"""
            order = [node]
            if depth == maxdepth:
                return order
            kids = [fresh() for _ in range(r if is_root else r - 1)]
            sub = []
            for c in kids:
                units.append(self.e(node, c))
            for c in kids:
                sub.append(grow(c, depth + 1, maxdepth, False))
            for j in range(len(kids) - 1):
                m = {}
                for x, y in zip(sub[j], sub[j + 1]):
                    m[x] = y
                    m[y] = x
                gens.append(m)
            for s in sub:
                order += s
            return order

        for i in range(1, g - 1):  # spine index i = 1..g-2
            d = min(i, g - 1 - i)
            grow(spine[i - 1], 0, d, True)
        eb = nxt[0]
        if n < eb:
            # fewer vertices than the tree: no such graph (Theorem 3.1)
            self.add([])
            self.tree_size = eb
            self.gens = []
            return
        for u in units:
            self.add([u])
        self.tree_size = eb
        self.gens = gens

    # ---------------------------------------------------------------- lex
    def var_order(self):
        V = []
        for v in range(1, self.n):
            for u in range(v):
                V.append(("E", u, v))
                V.append(("A", u, v))
                V.append(("A", v, u))
        return V

    def var_of(self, t):
        return self.e(t[1], t[2]) if t[0] == "E" else self.A[(t[1], t[2])]

    def lex_leq_involution(self, m):
        """V <=_lex V o pi for the vertex involution pi given by dict m."""
        pi = lambda x: m.get(x, x)
        for x in list(m):
            assert m[m[x]] == x
        pairs = []
        for t in self.var_order():
            x = self.var_of(t)
            y = self.var_of((t[0], pi(t[1]), pi(t[2])))
            if x != y:
                pairs.append((x, y))
        prev = None
        for i, (x, y) in enumerate(pairs):
            pre = [] if prev is None else [-prev]
            self.add(pre + [-x, y])
            if i + 1 < len(pairs):
                eq = self.new()
                self.add(pre + [-x, -y, eq])
                self.add(pre + [x, y, eq])
                prev = eq

    def lex(self, which):
        if "X" in which:
            for x in range(self.tree_size, self.n - 1):
                self.lex_leq_involution({x: x + 1, x + 1: x})
        if "T" in which:
            for m in self.gens:
                self.lex_leq_involution(m)

    # ---------------------------------------------------------------- iso
    def force_isomorphic(self, H):
        """extra clauses: the graph is a relabelling of H (dict with n, edges, arcs)."""
        n = self.n
        assert H["n"] == n
        rel = {}
        for u, v in H["edges"]:
            rel[(u, v)] = "e"
            rel[(v, u)] = "e"
        for u, v in H["arcs"]:
            rel[(u, v)] = "f"
            rel[(v, u)] = "b"
        M = [[self.new() for _ in range(n)] for _ in range(n)]
        for i in range(n):
            self.add(M[i])
            self.add([M[j][i] for j in range(n)])
            for j in range(n):
                for k in range(j + 1, n):
                    self.add([-M[i][j], -M[i][k]])
                    self.add([-M[j][i], -M[k][i]])
        for i in range(n):
            for k in range(i + 1, n):
                e, a, b = self.E[(i, k)], self.A[(i, k)], self.A[(k, i)]
                for j in range(n):
                    for l in range(n):
                        if j == l:
                            continue
                        t = rel.get((j, l))
                        pre = [-M[i][j], -M[k][l]]
                        if t == "e":
                            self.add(pre + [e])
                        elif t == "f":
                            self.add(pre + [a])
                        elif t == "b":
                            self.add(pre + [b])
                        else:
                            self.add(pre + [-e])
                            self.add(pre + [-a])
                            self.add(pre + [-b])
        return M


def build(n, r, z, g, root, lex, body_path, iso=None):
    with open(body_path, "w") as out:
        F = Formula(n, r, z, g, out)
        F.base()
        if root == "star":
            F.root_star()
        elif root == "eb":
            F.root_eb()
        else:
            F.tree_size = 0
            F.gens = []
        if lex:
            assert root == "eb", "lex-leader constraints are only defined for --root eb"
            F.lex(lex)
        M = None
        F.nc_formula = F.nc      # clauses of the formula proper (before 'isomorphic to H')
        F.nv_formula = F.nv
        if iso is not None:
            M = F.force_isomorphic(iso)
        F.flush()
    return F, M


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--r", type=int, required=True)
    ap.add_argument("--z", type=int, required=True)
    ap.add_argument("--g", type=int, required=True)
    ap.add_argument("--root", choices=["none", "star", "eb"], default="eb")
    ap.add_argument("--lex", default="", help="subset of 'XT'")
    ap.add_argument("--iso", default=None, help="JSON graph: add 'isomorphic to it'")
    ap.add_argument("--out", required=True)
    ap.add_argument("--map", default=None)
    a = ap.parse_args()
    iso = json.load(open(a.iso)) if a.iso else None
    body = a.out + ".body"
    F, M = build(a.n, a.r, a.z, a.g, a.root, a.lex, body, iso)
    with open(a.out, "w") as f:
        f.write("p cnf %d %d\n" % (F.nv, F.nc))
        with open(body) as b:
            while True:
                chunk = b.read(1 << 24)
                if not chunk:
                    break
                f.write(chunk)
    import os
    os.remove(body)
    if a.map:
        json.dump({
            "n": a.n, "r": a.r, "z": a.z, "g": a.g, "root": a.root, "lex": a.lex,
            "nv": F.nv, "nc": F.nc, "n_primary": F.n_primary,
            "nc_formula": F.nc_formula, "nv_formula": F.nv_formula,
            "tree_size": F.tree_size,
            "E": [[u, v, x] for (u, v), x in sorted(F.E.items())],
            "A": [[u, v, x] for (u, v), x in sorted(F.A.items())],
            "M": M,
        }, open(a.map, "w"))
    print("vars %d clauses %d tree %d gens %d" % (F.nv, F.nc, F.tree_size, len(F.gens)))


if __name__ == "__main__":
    main()
