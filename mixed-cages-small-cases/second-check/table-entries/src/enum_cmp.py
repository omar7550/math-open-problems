#!/usr/bin/env python3
"""enum_cmp.py BUNDLE "r z g n" ["r z g n" ...]   (env LIMIT: max models per formula, default 1500)

Comparison of isomorphism-class sets on small parameter sets, as in the first audit, now
for girth 4 and for the r = 1 encoder.  For each parameter set all models (projected on the
edge and arc variables) are enumerated, with kissat and one blocking clause per model, of

  reference   the audit encoder (mc_encoder.py; for r = 1 also mc_encoder_walk.py), tree only
              (T1) when that is small enough, otherwise tree + own lex-leader (T3);
  bundle      src/encoder.py (g <= 6) and src/encoder_r1_high_g.py (r = 1) under: tree only,
              and the option sets of the manifest (lex_max+reversal+tot, lex_min+seq,
              lex_min+reversal+tot) plus lex_max without reversal.

Every model is checked from the definition (degrees, simplicity, girth >= g) and classified
by the audit's canonical form.  Without reversal the class set must equal the reference set;
with reversal every reference class or its converse must occur and nothing else may occur.
The last UNSAT of each enumeration comes from kissat without a proof."""
import json, os, subprocess, sys, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mc_graph as mg

bundle = sys.argv[1]
sys.path.insert(0, os.path.join(bundle, "src"))
import encoder as W
import encoder_r1_high_g as W1
KISSAT = os.environ.get("KISSAT", "kissat")
TMP = os.environ.get("MC_TMP", os.path.join(os.environ.get("TMPDIR", "/tmp"), "mixedcage-second-check-enum"))
os.makedirs(TMP, exist_ok=True)
LIMIT = int(os.environ.get("LIMIT", "1500"))


def enumerate_models(nv, body, proj, limit):
    """body: text of the clauses; proj: list of variables to project on.  Returns (models, status)."""
    nbase = body.count("\n")
    blocks = []
    models = []
    path = tempfile.mktemp(suffix=".cnf", dir=TMP)
    while True:
        with open(path, "w") as f:
            f.write("p cnf %d %d\n" % (nv, nbase + len(blocks)))
            f.write(body)
            f.write("".join(blocks))
        p = subprocess.run([KISSAT, "-q", "--time=300", path], capture_output=True, text=True)
        if p.returncode == 20:
            status = "exhausted"
            break
        if p.returncode != 10:
            status = "unknown rc %d" % p.returncode
            break
        lits = [int(x) for line in p.stdout.splitlines() if line.startswith("v") for x in line.split()[1:]]
        listed = {abs(x) for x in lits if x}
        assert listed == set(range(1, nv + 1)), "incomplete witness"
        true = {x for x in lits if x > 0}
        models.append(frozenset(v for v in proj if v in true))
        blocks.append(" ".join(str(-v if v in true else v) for v in proj) + " 0\n")
        if len(models) >= limit:
            status = "limit"
            break
    os.remove(path)
    return models, status


def classify(models, Evars, Avars, n, r, z, g):
    """returns dict canon -> count, number of invalid models"""
    classes, bad = {}, 0
    for tv in models:
        G = {"n": n, "edges": [[u, v] for (u, v), x in Evars.items() if x in tv],
             "arcs": [[u, v] for (u, v), x in Avars.items() if x in tv]}
        try:
            R = mg.relation(G)
        except ValueError:
            bad += 1; continue
        if any((row.count(1), row.count(2), row.count(3)) != (r, z, z) for row in R):
            bad += 1; continue
        gi = mg.girth(R, limit=max(g, 3))
        if gi is not None and gi < g:
            bad += 1; continue
        c = mg.canon(R)
        classes[c] = classes.get(c, 0) + 1
    return classes, bad


def converse(c, n):
    """canonical form of the converse of the graph with canonical matrix string c"""
    R = [[int(c[i * n + j]) for j in range(n)] for i in range(n)]
    T = [[{0: 0, 1: 1, 2: 3, 3: 2}[R[i][j]] for j in range(n)] for i in range(n)]
    return mg.canon(T)


def own(n, r, z, g, lex, walk=False):
    cnf = tempfile.mktemp(suffix=".cnf", dir=TMP); mp = cnf + ".map"
    enc = "mc_encoder_walk.py" if walk else "mc_encoder.py"
    subprocess.run([sys.executable, os.path.join(HERE, enc), "--n", str(n), "--r", str(r), "--z", str(z),
                    "--g", str(g), "--root", "eb", "--lex", lex, "--out", cnf, "--map", mp], check=True,
                   stdout=subprocess.DEVNULL)
    m = json.load(open(mp))
    lines = open(cnf).read().split("\n", 1)[1]
    os.remove(cnf); os.remove(mp)
    E = {(u, v): x for u, v, x in m["E"]}
    A = {(u, v): x for u, v, x in m["A"]}
    return m["nv"], lines, E, A


def bundle_formula(which, n, r, z, g, sb, rev, card):
    if which == "encoder.py":
        e = W.MixedCageEncoder(n, r, z, g, root_mode="eb", sym_break=sb, use_reversal=rev, card_method=card)
    else:
        e = W1.R1HighGEncoder(n, z, g, sym_break=sb, use_reversal=rev, card_method=card)
    body = "".join(" ".join(map(str, c)) + " 0\n" for c in e.cnf.clauses)
    return e.cnf.num_vars, body, dict(e.E), dict(e.A)


def run(r, z, g, n):
    out = {"params": [r, z, g, n], "rows": []}
    t0 = time.time()
    ref = None
    refs = [("own mc_encoder T1", lambda: own(n, r, z, g, "")), ("own mc_encoder T3", lambda: own(n, r, z, g, "XT"))]
    if g > 7:
        refs = []
    if os.environ.get("SKIP_T1"):          # for cases with many cages: reference = own T3 only
        refs = [x for x in refs if not x[0].endswith("T1")]
    if r == 1:
        refs += [("own walk T1", lambda: own(n, r, z, g, "", True)), ("own walk T3", lambda: own(n, r, z, g, "XT", True))]
    for name, mk in refs:
        nv, body, E, A = mk()
        models, st = enumerate_models(nv, body, sorted(list(E.values()) + list(A.values())), LIMIT)
        if st != "exhausted":
            out["rows"].append({"formula": name, "status": st, "labelled": len(models)}); continue
        cl, bad = classify(models, E, A, n, r, z, g)
        row = {"formula": name, "status": st, "labelled": len(models), "classes": len(cl), "invalid": bad}
        if ref is None:
            ref = set(cl); row["role"] = "reference"
        else:
            row["equals_reference"] = (set(cl) == ref)
        out["rows"].append(row)
    if ref is None:
        out["verdict"] = "no reference"; return out
    conv = {c: converse(c, n) for c in ref}
    out["reference_classes"] = len(ref)
    out["self_converse_classes"] = sum(1 for c in ref if conv[c] == c)
    encs = (["encoder.py"] if g in (4, 5, 6) else []) + (["encoder_r1_high_g.py"] if r == 1 else [])
    opts = [("none", False, "tot"), ("lex_max", True, "tot"), ("lex_min", False, "seq"), ("lex_min", True, "tot"), ("lex_max", False, "tot")]
    okall = True
    if os.environ.get("SKIP_T1"):
        opts = opts[1:]                    # skip the bundle's "tree only" row as well
    for which in encs:
        for sb, rev, card in opts:
            nv, body, E, A = bundle_formula(which, n, r, z, g, sb, rev, card)
            models, st = enumerate_models(nv, body, sorted(list(E.values()) + list(A.values())), LIMIT)
            row = {"formula": "%s %s rev=%s %s" % (which, sb, rev, card), "status": st, "labelled": len(models)}
            if st == "exhausted":
                cl, bad = classify(models, E, A, n, r, z, g)
                S = set(cl)
                row.update(classes=len(cl), invalid=bad)
                if not rev:
                    row["pass"] = (S == ref and bad == 0)
                else:
                    row["pass"] = (bad == 0 and S <= (ref | set(conv.values())) and all(c in S or conv[c] in S for c in ref))
                okall = okall and row["pass"]
            out["rows"].append(row)
    out["verdict"] = "all finished rows pass" if okall else "FAIL"
    out["sec"] = round(time.time() - t0, 1)
    return out


if __name__ == "__main__":
    for spec in sys.argv[2:]:
        r, z, g, n = map(int, spec.split())
        print(json.dumps(run(r, z, g, n)), flush=True)
