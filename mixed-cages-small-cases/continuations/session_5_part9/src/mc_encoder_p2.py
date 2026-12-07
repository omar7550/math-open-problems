#!/usr/bin/env python3
"""
mc_encoder_p2.py -- scalable second encoder for girth 5 and 6 (arbitrary r >= 1),
replacing explicit O(n^4) and O(n^5) cycle clauses with O(n^3) 2-step reachability
clauses while inheriting variable layout, Sinz counters, EB tree, and T3 lex-leader
symmetry breaking from mc_encoder.py (plus implied step-degree counts as in
mc_encoder_plus.py).

For girth >= 5 (g in {5, 6}):
  P2(u, v)   (u != v): forced true if exists w not in {u, v} with S(u, w) and S(w, v)
  P2_A(u, v) (u != v): forced true if exists w not in {u, v} with
                       (A(u, w) and S(w, v)) or (S(u, w) and A(w, v))
  3-cycles forbidden:  -S(u, v) v -P2(v, u)  for all u != v
  4-cycles with >=1 arc forbidden:  -P2_A(u, v) v -P2(v, u)  for all u != v
  Pure-edge 4-cycles forbidden: for all u < v, at most one w not in {u, v} has
                                E{u, w} and E{w, v} (Sinz k=1 counter)
  5-cycles forbidden (g == 6):  -P2(u, v) v -P2(v, w) v -S(w, u)
                                for all u < v, u < w, v != w.
  (With 3-cycles already forbidden, every closed 5-walk has 5 pairwise distinct
   vertices and is therefore a simple 5-cycle.)
"""

from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mc_encoder import Formula


class P2Formula(Formula):
    def base(self):
        n, r, z, g = self.n, self.r, self.z, self.g
        assert g in (5, 6), "mc_encoder_p2.py supports g in {5, 6}"
        # at most one edge or arc per pair
        for u in range(n):
            for v in range(u + 1, n):
                e, a, b = self.E[(u, v)], self.A[(u, v)], self.A[(v, u)]
                self.add([-e, -a])
                self.add([-e, -b])
                self.add([-a, -b])
        # step variables S(u, v) <=> E{u, v} or A(u, v)
        for u in range(n):
            for v in range(n):
                if u != v:
                    s, e, a = self.S[(u, v)], self.e(u, v), self.A[(u, v)]
                    self.add([-e, s])
                    self.add([-a, s])
                    self.add([-s, e, a])
        # regularity + implied step-degree counts (same as mc_encoder_plus.py)
        for u in range(n):
            others = [v for v in range(n) if v != u]
            self.exactly([self.e(u, v) for v in others], r)
            self.exactly([self.A[(u, v)] for v in others], z)
            self.exactly([self.A[(v, u)] for v in others], z)
            self.exactly([self.S[(u, v)] for v in others], r + z)
            self.exactly([self.S[(v, u)] for v in others], r + z)

        S = self.S
        A = self.A
        P2 = {}
        P2_A = {}
        for u in range(n):
            for v in range(n):
                if u != v:
                    P2[(u, v)] = self.new()
                    P2_A[(u, v)] = self.new()

        # 2-step reachability forcing clauses
        for u in range(n):
            for w in range(n):
                if w == u:
                    continue
                suw = S[(u, w)]
                auw = A[(u, w)]
                for v in range(n):
                    if v == u or v == w:
                        continue
                    swv = S[(w, v)]
                    awv = A[(w, v)]
                    p2 = P2[(u, v)]
                    p2a = P2_A[(u, v)]
                    self.add([-suw, -swv, p2])
                    self.add([-auw, -swv, p2a])
                    self.add([-suw, -awv, p2a])

        # Forbid 3-cycles and arc-containing 4-cycles
        for u in range(n):
            for v in range(n):
                if u != v:
                    self.add([-S[(u, v)], -P2[(v, u)]])
                    self.add([-P2_A[(u, v)], -P2[(v, u)]])

        # Forbid pure-edge 4-cycles: for each u < v, at most one common edge neighbor w
        for u in range(n):
            for v in range(u + 1, n):
                common = []
                for w in range(n):
                    if w == u or w == v:
                        continue
                    c = self.new()
                    self.add([-self.e(u, w), -self.e(w, v), c])
                    common.append(c)
                self.at_most(common, 1)

        # Forbid 5-cycles (when g == 6): canonical smallest vertex u < v, u < w, v != w
        if g == 6:
            for u in range(n):
                for v in range(u + 1, n):
                    p2_uv = P2[(u, v)]
                    for w in range(u + 1, n):
                        if w == v:
                            continue
                        self.add([-p2_uv, -P2[(v, w)], -S[(w, u)]])


def build(n, r, z, g, root, lex, body_path, iso=None):
    with open(body_path, "w") as out:
        F = P2Formula(n, r, z, g, out)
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
