#!/usr/bin/env python3
"""
mc_encoder_plus.py -- mc_encoder.py plus IMPLIED constraints only (tiers "T1+", "T2+", "T3+").

Added to the formula of mc_encoder.py, for every vertex u:
    exactly r+z of the step variables S(u, .) are true      (out-steps)
    exactly r+z of the step variables S(., u) are true      (in-steps)
Both follow from the definition: S(u,v) <=> E{u,v} or A(u,v), an edge and an arc never share
a pair, u has exactly r edges and exactly z out-arcs (z in-arcs).  So the set of graphs
described is unchanged; the clauses only help unit propagation in the cycle clauses, which
are written in the step variables.  Symmetry breaking is exactly that of mc_encoder.py
(tree of Theorem 3.1; --lex X: order of the excess vertices; --lex XT: also the generators
of the tree automorphisms; no reversal of arcs).  Written during the second audit, after
the bundle's encoder had been read (the first audit's encoder already existed).
"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mc_encoder import Formula


class PlusFormula(Formula):
    def base(self):
        Formula.base(self)
        n, r, z = self.n, self.r, self.z
        for u in range(n):
            self.exactly([self.S[(u, v)] for v in range(n) if v != u], r + z)
            self.exactly([self.S[(v, u)] for v in range(n) if v != u], r + z)


def build(n, r, z, g, root, lex, body_path):
    with open(body_path, "w") as out:
        F = PlusFormula(n, r, z, g, out)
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
        F.nc_formula = F.nc
        F.nv_formula = F.nv
        F.flush()
    return F


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--r", type=int, required=True)
    ap.add_argument("--z", type=int, required=True)
    ap.add_argument("--g", type=int, required=True)
    ap.add_argument("--root", choices=["none", "star", "eb"], default="eb")
    ap.add_argument("--lex", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--map", default=None)
    a = ap.parse_args()
    body = a.out + ".body"
    F = build(a.n, a.r, a.z, a.g, a.root, a.lex, body)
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
        json.dump({"n": a.n, "r": a.r, "z": a.z, "g": a.g, "root": a.root, "lex": a.lex,
                   "nv": F.nv, "nc": F.nc, "n_primary": F.n_primary, "nc_formula": F.nc_formula,
                   "nv_formula": F.nv_formula, "tree_size": F.tree_size,
                   "E": [[u, v, x] for (u, v), x in sorted(F.E.items())],
                   "A": [[u, v, x] for (u, v), x in sorted(F.A.items())], "M": None}, open(a.map, "w"))
    print("vars %d clauses %d tree %d gens %d" % (F.nv, F.nc, F.tree_size, len(F.gens)))


if __name__ == "__main__":
    main()
