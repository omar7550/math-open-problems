#!/usr/bin/env python3
"""
p2_enum.py -- model-set comparison of src/mc_encoder_p2.py on small parameter sets.

For each parameter set (r z g n) ALL models, projected on the edge and arc variables, are
enumerated with kissat and one blocking clause per model, for

  ref   mc_encoder.py  (one clause per cycle)       root=eb, lex='' (tree only) and lex='XT'
  p2    mc_encoder_p2.py                             the same two settings
  enc   the primary encoder src/encoder.py           tree only; lex_max; lex_min+seq; and the
                                                     option set of the sessions (lex_max + reversal)

Comparisons
  L  p2 against ref, same setting: the two programs number the edge and arc variables in the
     same way (checked), so the two sets of LABELLED graphs must be IDENTICAL.  This is stronger
     than a count of classes: it says that the two formulas describe the same set of graphs on
     these parameters.
  C  class sets: every model is checked from the definition (degrees, girth >= g, by p2lib.own_check)
     and classified by mc_graph.canon.  p2 = ref (both settings); enc without reversal = ref;
     enc with reversal: every reference class or its converse occurs and nothing else.
  The number of classes that are not isomorphic to their converse is reported (the reversal row
  is a real test only when that number is positive).
A --mutant NAME replaces p2 by a mutant of it (p2_mutation.MUTANTS); used to show that the
comparison can fail.  One JSON line per parameter set.
"""
import argparse, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p2lib as L


def enumerate_models(kissat, work, nv, body_text, proj, limit, tlimit=900):
    nbase = body_text.count("\n")
    blocks = []
    models = []
    path = os.path.join(work, "enum.cnf")
    t0 = time.time()
    while True:
        with open(path, "w") as f:
            f.write("p cnf %d %d\n" % (nv, nbase + len(blocks)))
            f.write(body_text)
            f.write("".join(blocks))
        rc, true, listed = L.kissat(kissat, path, 300)
        if rc == 20:
            status = "exhausted"
            break
        if rc != 10:
            status = "unknown rc %s" % rc
            break
        assert listed == nv, "incomplete witness"
        models.append(frozenset(v for v in proj if v in true))
        blocks.append(" ".join(str(-v if v in true else v) for v in proj) + " 0\n")
        if len(models) >= limit:
            status = "limit"
            break
        if time.time() - t0 > tlimit:
            status = "time"
            break
    os.remove(path)
    return models, status


def classify(mg, models, E, A, n, r, z, g):
    classes, bad = {}, 0
    for tv in models:
        G = {"n": n, "edges": [[u, v] for (u, v), x in E.items() if x in tv],
             "arcs": [[u, v] for (u, v), x in A.items() if x in tv]}
        ok, msg = L.own_check(G, r, z, g, exact=False)
        if not ok:
            bad += 1
            continue
        c = mg.canon(L.relation(G))
        classes[c] = classes.get(c, 0) + 1
    return classes, bad


def converse(mg, c, n):
    R = [[int(c[i * n + j]) for j in range(n)] for i in range(n)]
    T = [[{0: 0, 1: 1, 2: 3, 3: 2}[R[i][j]] for j in range(n)] for i in range(n)]
    return mg.canon(T)


def mc_formula(src, which, n, r, z, g, root, lex, work, mutant=None):
    body = os.path.join(work, "enum_%s.body" % which)
    F = L.build_traced(src, which, n, r, z, g, root, lex, body, store_labels=True)
    if mutant is not None:
        import p2_mutation as PM
        text, nv = PM.apply_mutant(F, body, mutant)
    else:
        text, nv = open(body).read(), F.nv
    os.remove(body)
    return nv, text, dict(F.E), dict(F.A)


def run(a, mg, W, r, z, g, n):
    out = {"params": [r, z, g, n], "rows": [], "mutant": a.mutant}
    t0 = time.time()
    ref_classes = None
    okall = True
    settings = [("eb", ""), ("eb", "XT")]
    if n <= a.none_max:
        settings = [("none", "")] + settings
    for root, lex in settings:
        name = "root=%s lex=%s" % (root, lex or "-")
        nv1, t1, E1, A1 = mc_formula(a.src, "ref", n, r, z, g, root, lex, a.work)
        nv2, t2, E2, A2 = mc_formula(a.src, "p2", n, r, z, g, root, lex, a.work, a.mutant)
        same_numbering = (E1 == E2 and A1 == A2)
        proj = sorted(list(E1.values()) + list(A1.values()))
        lim = a.limit if lex else a.limit_tree_only
        m1, s1 = enumerate_models(a.kissat, a.work, nv1, t1, proj, lim)
        row = {"setting": name, "ref_status": s1, "ref_models": len(m1), "same_variable_numbering": same_numbering,
               "ref_clauses": t1.count("\n"), "p2_clauses": t2.count("\n")}
        if s1 != "exhausted":
            out["rows"].append(row)
            continue
        m2, s2 = enumerate_models(a.kissat, a.work, nv2, t2, proj, max(lim, len(m1) + 50))
        row.update({"p2_status": s2, "p2_models": len(m2)})
        c1, b1 = classify(mg, m1, E1, A1, n, r, z, g)
        row.update({"ref_classes": len(c1), "ref_invalid": b1})
        if s2 == "exhausted" or a.mutant:
            c2, b2 = classify(mg, m2, E2, A2, n, r, z, g)
            row.update({"p2_classes": len(c2), "p2_invalid": b2,
                        "labelled_sets_identical": same_numbering and set(m1) == set(m2) and s2 == "exhausted",
                        "only_in_ref": len(set(m1) - set(m2)), "only_in_p2": len(set(m2) - set(m1)),
                        "class_sets_identical": set(c1) == set(c2) and s2 == "exhausted"})
            row["pass"] = bool(row["labelled_sets_identical"] and row["class_sets_identical"] and b1 == 0 and b2 == 0)
            okall = okall and row["pass"]
        else:
            row["pass"] = None
            okall = False
        if ref_classes is None or root == "eb":
            if ref_classes is not None and root == "eb" and set(c1) != ref_classes and lex == "XT":
                row["ref_T3_classes_equal_ref_T1"] = False
                okall = False
            elif ref_classes is not None and lex == "XT":
                row["ref_T3_classes_equal_ref_T1"] = True
            ref_classes = set(c1)
        out["rows"].append(row)
    if ref_classes is None:
        out["verdict"] = "no reference"
        return out
    conv = {c: converse(mg, c, n) for c in ref_classes}
    out["reference_classes"] = len(ref_classes)
    out["classes_not_isomorphic_to_their_converse"] = sum(1 for c in ref_classes if conv[c] != c)
    if g in (4, 5, 6) and not a.no_primary and not a.mutant:
        for sb, rev, card in [("none", False, "tot"), ("lex_max", False, "tot"), ("lex_min", False, "seq"), ("lex_max", True, "tot")]:
            e = W.MixedCageEncoder(n, r, z, g, root_mode="eb", sym_break=sb, use_reversal=rev, card_method=card)
            body = "".join(" ".join(map(str, c)) + " 0\n" for c in e.cnf.clauses)
            E, A = dict(e.E), dict(e.A)
            models, st = enumerate_models(a.kissat, a.work, e.cnf.num_vars, body, sorted(list(E.values()) + list(A.values())),
                                          a.limit_tree_only if sb == "none" else a.limit)
            row = {"setting": "encoder.py %s reversal=%s %s" % (sb, rev, card), "status": st, "models": len(models)}
            if st == "exhausted":
                cl, bad = classify(mg, models, E, A, n, r, z, g)
                S = set(cl)
                row.update(classes=len(cl), invalid=bad)
                if not rev:
                    row["pass"] = (S == ref_classes and bad == 0)
                else:
                    row["pass"] = (bad == 0 and S <= (ref_classes | set(conv.values())) and all(c in S or conv[c] in S for c in ref_classes))
                okall = okall and row["pass"]
            out["rows"].append(row)
    out["verdict"] = "all finished rows pass" if okall else "FAIL or unfinished"
    out["sec"] = round(time.time() - t0, 1)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--kissat", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int, default=1500)
    ap.add_argument("--limit-tree-only", type=int, default=None,
                    help="cap for the settings without lex-leader clauses (default: --limit); above it the setting is not compared")
    ap.add_argument("--none-max", type=int, default=0, help="also compare with root=none when n <= this")
    ap.add_argument("--no-primary", action="store_true")
    ap.add_argument("--mutant", default=None)
    ap.add_argument("specs", nargs="+")
    a = ap.parse_args()
    if a.limit_tree_only is None:
        a.limit_tree_only = a.limit
    mc, p2, plus, mg = L.load_bundle(a.src)
    import encoder as W
    os.makedirs(a.work, exist_ok=True)
    with open(a.out, "a") as fo:
        for spec in a.specs:
            r, z, g, n = map(int, spec.split())
            res = run(a, mg, W, r, z, g, n)
            fo.write(json.dumps(res) + "\n")
            fo.flush()
            rows = "; ".join("%s: %s" % (x["setting"], {k: x[k] for k in ("ref_models", "p2_models", "ref_classes", "p2_classes", "models", "classes", "pass", "labelled_sets_identical", "status", "ref_status") if k in x}) for x in res["rows"])
            print("(%d,%d,%d) n=%d: %s | classes %s, not self-converse %s | %s" % (r, z, g, n, res.get("verdict"), res.get("reference_classes"), res.get("classes_not_isomorphic_to_their_converse"), rows), flush=True)


if __name__ == "__main__":
    main()
