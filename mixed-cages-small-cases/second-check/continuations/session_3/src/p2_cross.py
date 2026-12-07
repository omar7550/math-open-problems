#!/usr/bin/env python3
"""
p2_cross.py -- cross-acceptance of src/mc_encoder_p2.py and src/mc_encoder.py on parameter sets
whose full enumeration is too slow (r = 3).

For a parameter set (r z g n), with the tree and the lex-leader clauses on (root=eb, lex=XT), and
with the same numbering of the edge and arc variables in both formulas (checked):
  1. up to K models of the reference formula (mc_encoder.py) are found one after the other with a
     blocking clause each; every one is checked from the definition, and then ALL its edge and arc
     variables are fixed in the formula of mc_encoder_p2.py and the solver is asked: it must answer
     SAT (p2 accepts every labelled graph that the reference accepts: p2 loses nothing);
  2. the same with the roles exchanged (the reference accepts every labelled graph that p2 accepts:
     p2 admits nothing more).
Unlike the full comparison this needs only some models of each formula.  If an enumeration ends
before K models (the formula has no more), the two model sets are complete and are also compared.
One JSON line per parameter set.
"""
import argparse, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p2lib as L


def formula(src, which, n, r, z, g, work):
    body = os.path.join(work, "cross_%s.body" % which)
    F = L.build_traced(src, which, n, r, z, g, "eb", "XT", body, store_labels=False)
    text = open(body).read()
    os.remove(body)
    return F, text


def solve(kissat, work, nv, text, extra, tl=600):
    path = os.path.join(work, "cross.cnf")
    nb = text.count("\n")
    with open(path, "w") as f:
        f.write("p cnf %d %d\n" % (nv, nb + len(extra)))
        f.write(text)
        f.write("".join(extra))
    rc, true, listed = L.kissat(kissat, path, tl)
    os.remove(path)
    return rc, true, listed


def one_direction(a, FA, tA, FB, tB, proj, r, z, g, n, K):
    """models of A, each tested in B"""
    blocks = []
    found = []
    accepted = 0
    invalid = 0
    status = "sample"
    t0 = time.time()
    while len(found) < K:
        rc, true, listed = solve(a.kissat, a.work, FA.nv, tA, blocks, 600)
        if rc == 20:
            status = "exhausted"
            break
        if rc != 10:
            status = "no answer (rc %s)" % rc
            break
        m = frozenset(v for v in proj if v in true)
        found.append(m)
        blocks.append(" ".join(str(-v if v in true else v) for v in proj) + " 0\n")
        G = {"n": n, "edges": [[u, v] for (u, v), x in FA.E.items() if x in m], "arcs": [[u, v] for (u, v), x in FA.A.items() if x in m]}
        ok, msg = L.own_check(G, r, z, g, exact=False)
        if not ok:
            invalid += 1
        units = ["%d 0\n" % (v if v in m else -v) for v in proj]
        rc2, true2, listed2 = solve(a.kissat, a.work, FB.nv, tB, units, 300)
        if rc2 == 10:
            accepted += 1
        if time.time() - t0 > a.tlimit:
            status = "sample (time)"
            break
    return {"models": len(found), "status": status, "valid_from_the_definition": len(found) - invalid,
            "accepted_by_the_other_formula": accepted, "sec": round(time.time() - t0, 1)}, set(found)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--kissat", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--k", type=int, default=40)
    ap.add_argument("--tlimit", type=int, default=1500)
    ap.add_argument("specs", nargs="+")
    a = ap.parse_args()
    os.makedirs(a.work, exist_ok=True)
    for spec in a.specs:
        r, z, g, n = map(int, spec.split())
        Fr, tr = formula(a.src, "ref", n, r, z, g, a.work)
        Fp, tp = formula(a.src, "p2", n, r, z, g, a.work)
        same = (Fr.E == Fp.E and Fr.A == Fp.A)
        proj = sorted(list(Fr.E.values()) + list(Fr.A.values()))
        d1, s1 = one_direction(a, Fr, tr, Fp, tp, proj, r, z, g, n, a.k)
        d2, s2 = one_direction(a, Fp, tp, Fr, tr, proj, r, z, g, n, a.k)
        row = {"params": [r, z, g, n], "same_variable_numbering": same,
               "reference_clauses": tr.count("\n"), "p2_clauses": tp.count("\n"),
               "models_of_reference_tested_in_p2": d1, "models_of_p2_tested_in_reference": d2,
               "both_enumerations_complete": d1["status"] == "exhausted" and d2["status"] == "exhausted",
               "sets_identical_if_complete": (s1 == s2) if (d1["status"] == "exhausted" and d2["status"] == "exhausted") else None,
               "pass": bool(same and d1["models"] == d1["accepted_by_the_other_formula"] == d1["valid_from_the_definition"]
                            and d2["models"] == d2["accepted_by_the_other_formula"] == d2["valid_from_the_definition"])}
        with open(a.out, "a") as f:
            f.write(json.dumps(row) + "\n")
        print(json.dumps(row), flush=True)


if __name__ == "__main__":
    main()
