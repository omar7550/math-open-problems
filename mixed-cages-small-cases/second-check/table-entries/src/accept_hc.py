#!/usr/bin/env python3
"""accept_hc.py BUNDLE CERT.json [CERT.json ...]

Acceptance test of the bundle's encoders at the real parameters: is a relabelling of a
known (r,z,g)-graph H a model of the bundle's formula F(n,r,z,g; option set)?

A sound symmetry breaking must keep a model in the isomorphism class of every graph
(with reversal: of the graph or of its converse).  For each graph and option set:

  1. embed the fixed tree of the formula into H (walk along the fixed arcs and edges,
     taking unused neighbours of the right kind) and number the other vertices arbitrarily;
  2. hill-climb: while some generator of the formula (taken from the encoder object) gives
     a lex-larger (lex_max) or lex-smaller (lex_min) vector in the formula's own order,
     apply it.  Every step strictly improves the vector, so this ends;
  3. fix EVERY edge and arc variable of the formula to the labelled graph by unit clauses
     and ask kissat.  SAT = this labelled copy of H satisfies every clause of the bundle's
     formula (the solver only has to fill in the auxiliary variables); the witness must list
     every variable and is decoded and compared with the labelled graph;
  4. the labelled graph is checked from the definition with the audit verifier (mc_graph).

UNSAT in step 3 would mean: the hill-climbed copy is rejected (then the question whether
ANY copy is accepted needs the solver-driven search of the first audit)."""
import json, os, subprocess, sys, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mc_graph as mg

bundle = sys.argv[1]
sys.path.insert(0, os.path.join(bundle, "src"))
import encoder as W                      # bundle's encoder.py (read-only)
import encoder_r1_high_g as W1           # bundle's r = 1 encoder
KISSAT = os.environ.get("KISSAT", "kissat")
TMP = os.environ.get("MC_TMP", os.path.join(os.environ.get("TMPDIR", "/tmp"), "mixedcage-second-check-acc"))
os.makedirs(TMP, exist_ok=True)


def embed_tree(H, n, fixed_edges, fixed_arcs):
    """label -> vertex of H, such that all fixed edges and arcs are present."""
    R = mg.relation(H)
    und = [[v for v in range(n) if R[u][v] == 1] for u in range(n)]
    out = [[v for v in range(n) if R[u][v] == 2] for u in range(n)]
    inn = [[v for v in range(n) if R[u][v] == 3] for u in range(n)]
    labels = sorted({x for e in fixed_edges + fixed_arcs for x in e})
    phi = {labels[0]: 0}
    used = {0}
    todo = [("e", u, v) for u, v in fixed_edges] + [("a", u, v) for u, v in fixed_arcs]
    progress = True
    while todo and progress:
        progress = False
        rest = []
        for kind, u, v in todo:
            if u in phi and v in phi:
                ok = (R[phi[u]][phi[v]] == (1 if kind == "e" else 2))
                assert ok, "tree relation not satisfied by the greedy embedding"
                progress = True
                continue
            if u in phi:
                cand = und[phi[u]] if kind == "e" else out[phi[u]]
                c = next(x for x in cand if x not in used)
                phi[v] = c; used.add(c); progress = True
            elif v in phi:
                cand = und[phi[v]] if kind == "e" else inn[phi[v]]
                c = next(x for x in cand if x not in used)
                phi[u] = c; used.add(c); progress = True
            else:
                rest.append((kind, u, v))
        todo = rest
    assert not todo
    free = [x for x in range(n) if x not in used]
    for lab in range(n):
        if lab not in phi:
            phi[lab] = free.pop(0)
    assert sorted(phi.values()) == list(range(n))
    return phi


def run_one(H, r, z, g, which, sym_break, use_reversal, card):
    n = H["n"]
    t0 = time.time()
    if which == "encoder.py":
        enc = W.MixedCageEncoder(n, r, z, g, root_mode="eb", sym_break=sym_break,
                                 use_reversal=use_reversal, card_method=card)
        fe, fa = enc.root.fixed_edges, enc.root.fixed_arcs
        gens = [(p, False) for p in enc.root.direct_gens]
        if use_reversal:
            gens.append((enc.root.reversal_perm, True))
        seq = enc._global_var_sequence()
    else:
        assert r == 1
        enc = W1.R1HighGEncoder(n, z, g, sym_break=sym_break, use_reversal=use_reversal, card_method=card)
        fe, fa, dg, rev = W1.build_eb_root_r1(n, z, g)
        gens = [(p, False) for p in dg]
        if use_reversal:
            gens.append((rev, True))
        seq = [pair for i in range(n) for j in range(i + 1, n) for pair in ((i, j), (j, i))]
    phi = embed_tree(H, n, fe, fa)
    inv = {v: k for k, v in phi.items()}
    RH = mg.relation(H)
    # S[u][v] = 1 iff step u ~> v (edge, or arc u -> v), in the formula's labels
    S = [[1 if RH[phi[u]][phi[v]] in (1, 2) else 0 for v in range(n)] for u in range(n)]
    def vec(S):
        return [S[u][v] for (u, v) in seq]
    cur = vec(S)
    steps = 0
    improved = True
    while improved:
        improved = False
        for perm, rev_arcs in gens:
            if rev_arcs:
                S2 = [[S[perm[v]][perm[u]] for v in range(n)] for u in range(n)]
            else:
                S2 = [[S[perm[u]][perm[v]] for v in range(n)] for u in range(n)]
            v2 = vec(S2)
            better = (v2 > cur) if sym_break == "lex_max" else (v2 < cur)
            if better:
                S, cur = S2, v2
                steps += 1
                improved = True
    edges = [[u, v] for u in range(n) for v in range(u + 1, n) if S[u][v] and S[v][u]]
    arcs = [[u, v] for u in range(n) for v in range(n) if u != v and S[u][v] and not S[v][u]]
    G = {"n": n, "edges": edges, "arcs": arcs}
    ok, msg = mg.check(G, r, z, g)
    eset = {tuple(e) for e in edges}
    aset = {tuple(a) for a in arcs}
    units = []
    for (u, v), var in enc.E.items():
        units.append(var if (u, v) in eset else -var)
    for (u, v), var in enc.A.items():
        units.append(var if (u, v) in aset else -var)
    nv, cl = enc.cnf.num_vars, enc.cnf.clauses
    fd, path = tempfile.mkstemp(suffix=".cnf", dir=TMP)
    with os.fdopen(fd, "w") as f:
        f.write("p cnf %d %d\n" % (nv, len(cl) + len(units)))
        f.write("".join(" ".join(map(str, c)) + " 0\n" for c in cl))
        f.write("".join("%d 0\n" % u for u in units))
    p = subprocess.run([KISSAT, "-q", "--time=600", path], capture_output=True, text=True)
    os.remove(path)
    res = {"which": which, "sym_break": sym_break, "use_reversal": use_reversal, "card": card,
           "vars": nv, "clauses": len(cl), "climb_steps": steps, "labelled_graph_valid": ok,
           "sec": round(time.time() - t0, 1)}
    if p.returncode == 10:
        lits = [int(x) for line in p.stdout.splitlines() if line.startswith("v") for x in line.split()[1:]]
        listed = {abs(x) for x in lits if x != 0}
        true = {x for x in lits if x > 0}
        complete = listed == set(range(1, nv + 1))
        same = ({k for k, var in enc.E.items() if var in true} == eset and
                {k for k, var in enc.A.items() if var in true} == aset)
        # clause-by-clause check of the bundle's formula under the witness
        viol = sum(1 for c in cl if not any((l > 0 and l in true) or (l < 0 and -l not in true) for l in c))
        res.update(status="SAT", witness_complete=complete, model_equals_labelled_graph=same,
                   violated_clauses=viol, accepted=bool(ok and complete and same and viol == 0))
    elif p.returncode == 20:
        res.update(status="UNSAT", accepted=False)
    else:
        res.update(status="unknown rc %d" % p.returncode, accepted=None)
    return res


OPTS = [("lex_max", True, "tot"), ("lex_min", False, "seq"), ("lex_min", True, "tot"), ("lex_max", False, "tot")]

if __name__ == "__main__":
    for path in sys.argv[2:]:
        d = json.load(open(path))
        graphs = d["graphs"] if "graphs" in d else [d]
        for gi, H in enumerate(graphs):
            r, z, g = H["r"], H["z"], H["g"]
            Hg = {"n": H["n"], "edges": H["edges"], "arcs": H["arcs"]}
            ok, msg = mg.check(Hg, r, z, g)
            encs = []
            if g in (4, 5, 6):
                encs.append("encoder.py")
            if r == 1:
                encs.append("encoder_r1_high_g.py")
            for which in encs:
                for sb, rev, card in OPTS:
                    try:
                        res = run_one(Hg, r, z, g, which, sb, rev, card)
                    except Exception as ex:
                        res = {"which": which, "sym_break": sb, "use_reversal": rev, "card": card,
                               "error": repr(ex), "accepted": None}
                    res.update(file=os.path.basename(path), index=gi, n=H["n"], r=r, z=z, g=g, input_valid=ok)
                    print(json.dumps(res), flush=True)
