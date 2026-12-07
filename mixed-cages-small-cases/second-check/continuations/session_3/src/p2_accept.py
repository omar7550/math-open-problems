#!/usr/bin/env python3
"""
p2_accept.py -- acceptance test of src/mc_encoder_p2.py at real parameters (the method of the
first audit's accept_hc.py, written again for the mc_encoder family).

Question: does the formula F_p2(n, r, z, g; root=eb, lex=XT), the one the sessions run, keep a
labelled copy of a KNOWN (r,z,g)-graph H on n vertices?  A formula that loses H would be unsound
at these parameters.

For each graph H and each trial:
  1. H is checked from the definition by two routines (mc_graph.check of the bundle and
     p2lib.own_check);
  2. the fixed tree of the formula (its unit clauses) is embedded into H, greedily; trial 0 starts
     at vertex 0 and takes the first unused neighbour, the other trials start at a random vertex
     and take random neighbours, so that different labelled copies are tried;
  3. the labelled copy is moved by the generators of the formula's own lex-leader constraints
     until V <=_lex V o pi holds for every generator (every move makes V smaller, so this ends);
  4. EVERY edge and arc variable is fixed by a unit clause and kissat is asked: SAT means that
     this labelled copy satisfies every clause of the formula (the solver only fills in the
     auxiliary variables).  The witness must list every variable and must decode to the copy.
Options: --which p2|plus|ref  (the class used; default p2);
         --mutant NAME        (see p2_mutation.py; used there to show that this test can fail).
One JSON line per (graph, trial).
"""
import argparse, json, os, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p2lib as L


def builtin_graphs():
    n0, E0 = L.heawood()
    G = []
    G.append(("adg22_heawood_3_4_6_n84", 3, 4, 6, L.adg_product(n0, E0, 4, 6)))
    G.append(("adg22_heawood_3_5_6_n84", 3, 5, 6, L.adg_product(n0, E0, 5, 6)))
    n1, E1 = L.cage55()
    G.append(("adg22_cage55_5_6_5_n150", 5, 6, 5, L.adg_product(n1, E1, 6, 5)))
    n2, E2 = L.pg23()
    G.append(("adg22_pg23_4_5_6_n156", 4, 5, 6, L.adg_product(n2, E2, 5, 6)))
    return G


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--kissat", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--which", default="p2")
    ap.add_argument("--trials", type=int, default=1)
    ap.add_argument("--seed", type=int, default=20261201)
    ap.add_argument("--builtin", default="", help="comma list of built-in graph names, or 'all'")
    ap.add_argument("--save-graphs", default="", help="directory: write the built-in graphs as JSON")
    ap.add_argument("--extra-clauses", default="", help="mutant: 'p2sym' adds not P2(u,v) or not P2(v,u)")
    ap.add_argument("graphs", nargs="*")
    a = ap.parse_args()
    mc, p2, plus, mg = L.load_bundle(a.src)
    os.makedirs(a.work, exist_ok=True)
    todo = []
    for path in a.graphs:
        d = json.load(open(path))
        todo.append((os.path.basename(path), d["r"], d["z"], d["g"], {"n": d["n"], "edges": d["edges"], "arcs": d["arcs"]}))
    if a.builtin:
        for name, r, z, g, H in builtin_graphs():
            if a.builtin == "all" or name in a.builtin.split(","):
                todo.append((name, r, z, g, H))
                if a.save_graphs:
                    os.makedirs(a.save_graphs, exist_ok=True)
                    json.dump({"n": H["n"], "r": r, "z": z, "g": g, "edges": H["edges"], "arcs": H["arcs"]},
                              open(os.path.join(a.save_graphs, name + ".json"), "w"))
    rng = random.Random(a.seed)
    with open(a.out, "a") as fo:
        for name, r, z, g, H in todo:
            n = H["n"]
            t0 = time.time()
            ok1, msg1 = mg.check(H, r, z, g)
            ok2, msg2 = L.own_check(H, r, z, g)
            RH = L.relation(H)
            body = os.path.join(a.work, "acc_%s_%s.body" % (a.which, name))
            F = L.build_traced(a.src, a.which, n, r, z, g, "eb", "XT", body, store_labels=False)
            fe, fa = L.tree_relations(F)
            extra = []
            if a.extra_clauses == "p2sym":
                P2, P2A = L.p2_maps(F)
                extra = [[-P2[(u, v)], -P2[(v, u)]] for u in range(n) for v in range(u + 1, n)]
            tb = time.time() - t0
            for trial in range(a.trials):
                t1 = time.time()
                row = {"graph": name, "n": n, "r": r, "z": z, "g": g, "which": a.which, "trial": trial,
                       "input_valid_mc_graph": ok1, "input_valid_own": ok2, "input_msg": msg2,
                       "vars": F.nv, "clauses": F.nc, "tree_size": F.tree_size, "tree_edges": len(fe),
                       "tree_arcs": len(fa), "lex_generators": len(L.lex_generators(F, "XT")),
                       "extra_clauses": a.extra_clauses or None, "build_sec": round(tb, 1)}
                try:
                    if trial == 0:
                        phi = L.embed_tree(RH, n, fe, fa, start=0, rng=None)
                    else:
                        phi = L.embed_tree(RH, n, fe, fa, start=rng.randrange(n), rng=rng)
                    R = [[RH[phi[u]][phi[v]] for v in range(n)] for u in range(n)]
                    R2, steps = L.hill_climb(R, F, "XT")
                    G2 = L.graph_of(R2)
                    okl, msgl = L.own_check(G2, r, z, g)
                    units = L.units_for(F, R2)
                    cnf = os.path.join(a.work, "acc_%s_%s.cnf" % (a.which, name))
                    nc = L.write_cnf(cnf, F.nv, body, extra=units + extra)
                    rc, true, listed = L.kissat(a.kissat, cnf, 1800)
                    os.remove(cnf)
                    row.update({"climb_steps": steps, "labelled_copy_valid": okl, "units": len(units),
                                "kissat_rc": rc})
                    if rc == 10:
                        same = (L.relation(L.model_graph(F, true)) == R2)
                        row.update({"witness_complete": listed == F.nv, "model_equals_labelled_copy": same,
                                    "accepted": bool(ok1 and ok2 and okl and listed == F.nv and same)})
                    else:
                        row["accepted"] = False
                except Exception as ex:
                    row.update({"error": repr(ex), "accepted": None})
                row["sec"] = round(time.time() - t1, 1)
                fo.write(json.dumps(row) + "\n")
                fo.flush()
                print(json.dumps(row), flush=True)
            os.remove(body)


if __name__ == "__main__":
    main()
