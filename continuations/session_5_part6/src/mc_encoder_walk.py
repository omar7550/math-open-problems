#!/usr/bin/env python3
"""
mc_encoder_walk.py -- audit encoder for r = 1 and large girth, written from the
definition BEFORE the audited bundle's src/encoder_r1_high_g.py was opened.

mc_encoder.py lists every cyclic sequence of 3..g-1 distinct vertices; for girth
7 and 8 on 24..28 vertices that is 10^9..10^10 clauses.  This file replaces the
cycle clauses by walk variables; everything else (variables E, A, pair
exclusivity, Sinz counters, the tree of Theorem 3.1, the lex-leader constraints)
is inherited unchanged from mc_encoder.Formula.

Girth characterisation used (r = 1 only).  Call a walk x_0, x_1, ..., x_k
(each step an edge in either direction or an arc along its direction) *admissible*
if no two consecutive steps are both edge steps.

  (a) An admissible walk never backtracks (x_{i+1} != x_{i-1}): the two steps
      x_{i-1} -> x_i -> x_{i-1} use the same pair; a pair carries one edge or one
      arc; an arc cannot be traversed backwards, and two edge steps in a row are
      excluded.
  (b) A closed walk that never backtracks contains a cycle no longer than itself:
      take the first index j with x_j = x_i for some i < j; x_i..x_{j-1} are
      pairwise distinct, j - i != 1 (no loops) and j - i != 2 (no backtracking),
      so (x_i, ..., x_j) is a cycle of length j - i in [3, k].
  (c) Conversely, with r = 1 every cycle of length >= 3, read from any of its
      vertices, is an admissible closed walk: two consecutive edge steps at a
      vertex would use the single edge of that vertex twice, i.e. backtrack, and
      the vertices of a cycle are distinct.
  Hence, for r = 1:  girth >= g  <=>  no vertex s has an admissible closed walk
  of length k from s to s with 3 <= k <= g-1.

Variables, for every start s, k = 1..g-1 and vertex w:
  D[s][k][w]  "some admissible walk of length k from s to w ends with an arc step"
  U[s][k][w]  "some admissible walk of length k from s to w ends with an edge step"
Clauses (implications in the forcing direction only; a graph of girth >= g
satisfies them with D, U set to their meaning, and a model whose graph had a
cycle of length k <= g-1 through s would force D[s][k][s] or U[s][k][s]):
  A(s,w) -> D[s][1][w]          E{s,w} -> U[s][1][w]
  D[s][k][w] & A(w,x) -> D[s][k+1][x]
  U[s][k][w] & A(w,x) -> D[s][k+1][x]
  D[s][k][w] & E{w,x} -> U[s][k+1][x]
  not D[s][k][s], not U[s][k][s]      for 3 <= k <= g-1
"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mc_encoder import Formula


class WalkFormula(Formula):
    def base(self):
        n, r, z, g = self.n, self.r, self.z, self.g
        assert r == 1, "the admissible-walk characterisation is proved for r = 1 only"
        # at most one edge or arc per pair
        for u in range(n):
            for v in range(u + 1, n):
                e, a, b = self.E[(u, v)], self.A[(u, v)], self.A[(v, u)]
                self.add([-e, -a])
                self.add([-e, -b])
                self.add([-a, -b])
        # regularity
        for u in range(n):
            others = [v for v in range(n) if v != u]
            self.exactly([self.e(u, v) for v in others], r)
            self.exactly([self.A[(u, v)] for v in others], z)
            self.exactly([self.A[(v, u)] for v in others], z)
        # admissible walks
        for s in range(n):
            D = {}
            U = {}
            for k in range(1, g):
                for w in range(n):
                    D[(k, w)] = self.new()
                    U[(k, w)] = self.new()
            for w in range(n):
                if w != s:
                    self.add([-self.A[(s, w)], D[(1, w)]])
                    self.add([-self.e(s, w), U[(1, w)]])
            for k in range(1, g - 1):
                for w in range(n):
                    for x in range(n):
                        if x == w:
                            continue
                        a, e = self.A[(w, x)], self.e(w, x)
                        self.add([-D[(k, w)], -a, D[(k + 1, x)]])
                        self.add([-U[(k, w)], -a, D[(k + 1, x)]])
                        self.add([-D[(k, w)], -e, U[(k + 1, x)]])
            for k in range(3, g):
                self.add([-D[(k, s)]])
                self.add([-U[(k, s)]])


def build(n, r, z, g, root, lex, body_path, iso=None):
    with open(body_path, "w") as out:
        F = WalkFormula(n, r, z, g, out)
        F.base()
        if root == "star":
            F.root_star()
        elif root == "eb":
            F.root_eb()
        else:
            F.tree_size = 0
            F.gens = []
        if lex:
            assert root == "eb"
            F.lex(lex)
        M = None
        F.nc_formula = F.nc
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
    ap.add_argument("--lex", default="")
    ap.add_argument("--iso", default=None)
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
