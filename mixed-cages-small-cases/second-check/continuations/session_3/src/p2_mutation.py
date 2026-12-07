#!/usr/bin/env python3
"""
p2_mutation.py -- mutants of the formula of src/mc_encoder_p2.py, to show that the referee's
tests can fail.  A mutant is made from the clauses that the unchanged encoder wrote (traced by
p2lib), by removing one section or by adding clauses; the encoder file is not touched.

Weakened (a girth clause group removed; such a formula must ACCEPT graphs of smaller girth):
  drop_c3       no 3-cycle clauses
  drop_c4arc    no clauses against 4-cycles with an arc
  drop_c4edge   no "at most one common edge neighbour" counter (4-cycles of edges allowed)
  drop_c5       no 5-cycle clauses (g = 6)
Strengthened (clauses added that are NOT implied by the definition; such a formula must LOSE
valid graphs):
  add_p2sym     not P2(u,v) or not P2(v,u) for all u < v: the naive 4-cycle clause; it also
                forbids the closed walk u - w - v - w - u along two edges, i.e. any vertex with
                two edges
  amo_steps     at most one w with S(u,w) and S(w,v), for all ordered pairs: forbids two directed
                2-paths from u to v, which is not a cycle
Used by p2_enum.py (--mutant), p2_accept.py (--extra-clauses) and p2_girth_semantics.py.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p2lib as L

DROP = {"drop_c3": {"c3"}, "drop_c4arc": {"c4arc"}, "drop_c4edge": {"c4edge_amo"}, "drop_c5": {"c5"}}
MUTANTS = list(DROP) + ["add_p2sym", "amo_steps"]


def extra_clauses(F, name):
    """clauses added by a strengthened mutant; returns (clauses, new number of variables)."""
    n = F.n
    nv = F.nv
    if name == "add_p2sym":
        P2, P2A = L.p2_maps(F)
        return [[-P2[(u, v)], -P2[(v, u)]] for u in range(n) for v in range(u + 1, n)], nv
    if name == "amo_steps":
        cl = []
        for u in range(n):
            for v in range(n):
                if u == v:
                    continue
                ds = []
                for w in range(n):
                    if w in (u, v):
                        continue
                    nv += 1
                    cl.append([-F.S[(u, w)], -F.S[(w, v)], nv])
                    ds.append(nv)
                for i in range(len(ds)):
                    for j in range(i + 1, len(ds)):
                        cl.append([-ds[i], -ds[j]])
        return cl, nv
    raise ValueError(name)


def apply_mutant(F, body_path, name):
    """returns (text of the clause body of the mutant, number of variables)."""
    if name in DROP:
        drop = {L.LID[x] for x in DROP[name]}
        lab = F._lab
        out = []
        with open(body_path) as f:
            for i, line in enumerate(f):
                if lab[i] not in drop:
                    out.append(line)
        return "".join(out), F.nv
    cl, nv = extra_clauses(F, name)
    text = open(body_path).read() + "".join(" ".join(map(str, c)) + " 0\n" for c in cl)
    return text, nv
