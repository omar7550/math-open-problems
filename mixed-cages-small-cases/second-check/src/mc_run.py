#!/usr/bin/env python3
"""
mc_run.py -- audit driver around mc_encoder.py / mc_graph.py.

  enum    N R Z G ROOT LEX [LIMIT]   enumerate all models (projected on the primary
                                      variables), verify each, count isomorphism classes
  accept  N R Z G ROOT LEX GRAPH.json [INDEX]
                                      is some relabelling of the graph a model of the
                                      formula?  The model returned by the solver is
                                      checked clause by clause against the formula
                                      (without the 'isomorphic to' clauses).
  solve   N R Z G ROOT LEX            one model (CaDiCaL), verified
"""
import json, os, subprocess, sys, tempfile, hashlib, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mc_graph as mg

def encode(n, r, z, g, root, lex, wd, iso=None):
    cnf, mp = os.path.join(wd, "f.cnf"), os.path.join(wd, "map.json")
    cmd = [sys.executable, os.path.join(HERE, "mc_encoder.py"), "--n", str(n), "--r", str(r),
           "--z", str(z), "--g", str(g), "--root", root, "--lex", lex, "--out", cnf, "--map", mp]
    if iso:
        cmd += ["--iso", iso]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
    return cnf, json.load(open(mp))

def cmd_enum(n, r, z, g, root, lex, limit=-1):
    with tempfile.TemporaryDirectory(dir=os.environ.get("MC_TMP")) as wd:
        cnf, mp = encode(n, r, z, g, root, lex, wd)
        t = time.time()
        out = subprocess.run([os.path.join(HERE, "enum_all"), cnf, str(mp["n_primary"]), str(limit)],
                             capture_output=True, text=True, check=True).stdout.splitlines()
    status = out[-1]
    classes, higher, bad = {}, {}, 0
    for line in out[:-1]:
        tv = set(map(int, line.split()))
        G = mg.from_model(mp, tv)
        R = mg.relation(G)
        ok = all(sorted(row.count(k) for k in (1, 2, 3)) is not None and
                 (row.count(1), row.count(2), row.count(3)) == (r, z, z) for row in R)
        gi = mg.girth(R, limit=max(g, 3))
        if not ok or (gi is not None and gi < g):
            bad += 1
            continue
        c = mg.canon(R)
        (classes if gi == g else higher).setdefault(c, G)
    res = {"n": n, "r": r, "z": z, "g": g, "root": root, "lex": lex, "labelled": len(out) - 1,
           "status": status, "classes_girth_g": len(classes), "classes_girth_more": len(higher),
           "invalid_models": bad, "sec": round(time.time() - t, 2)}
    return res, classes, higher

def cmd_accept(n, r, z, g, root, lex, gfile, index=None):
    H = json.load(open(gfile))
    if index is not None:
        H = H["graphs"][index]
    with tempfile.TemporaryDirectory(dir=os.environ.get("MC_TMP")) as wd:
        hf = os.path.join(wd, "h.json")
        json.dump({"n": H["n"], "edges": H["edges"], "arcs": H["arcs"]}, open(hf, "w"))
        cnf, mp = encode(n, r, z, g, root, lex, wd, iso=hf)
        p = subprocess.run(["cadical", "-q", cnf], capture_output=True, text=True)
        if p.returncode == 20:
            return {"accepted": False, "status": "UNSAT"}
        if p.returncode != 10:
            return {"accepted": None, "status": "unknown rc %d" % p.returncode}
        model = set()
        for line in p.stdout.splitlines():
            if line.startswith("v"):
                model.update(int(x) for x in line.split()[1:] if int(x) > 0)
        # clause-by-clause check of the formula proper
        viol = 0
        seen = 0
        with open(cnf) as f:
            for line in f:
                if line[0] in "pc":
                    continue
                if seen >= mp["nc_formula"]:
                    break
                seen += 1
                lits = [int(x) for x in line.split()[:-1]]
                if not any((l > 0 and l in model) or (l < 0 and -l not in model) for l in lits):
                    viol += 1
    G = mg.from_model(mp, model)
    ok, msg = mg.check(G, r, z, g)
    same = mg.canon(G) == mg.canon(H)
    return {"accepted": viol == 0 and ok and same, "status": "SAT", "clauses_checked": seen,
            "violated": viol, "verifier": msg, "isomorphic_to_input": same}

def cmd_solve(n, r, z, g, root, lex):
    with tempfile.TemporaryDirectory(dir=os.environ.get("MC_TMP")) as wd:
        cnf, mp = encode(n, r, z, g, root, lex, wd)
        t = time.time()
        p = subprocess.run(["cadical", "-q", cnf], capture_output=True, text=True)
        dt = time.time() - t
        if p.returncode != 10:
            return {"status": {20: "UNSAT"}.get(p.returncode, "unknown"), "sec": round(dt, 2)}, None
        model = set()
        for line in p.stdout.splitlines():
            if line.startswith("v"):
                model.update(int(x) for x in line.split()[1:] if int(x) > 0)
    G = mg.from_model(mp, model)
    ok, msg = mg.check(G, r, z, g)
    return {"status": "SAT", "sec": round(dt, 2), "verified": ok, "verifier": msg}, G

if __name__ == "__main__":
    c = sys.argv[1]
    n, r, z, g = map(int, sys.argv[2:6])
    root, lex = sys.argv[6], sys.argv[7]
    if c == "enum":
        res, cl, hi = cmd_enum(n, r, z, g, root, lex, int(sys.argv[8]) if len(sys.argv) > 8 else -1)
        print(json.dumps(res))
    elif c == "accept":
        print(json.dumps(cmd_accept(n, r, z, g, root, lex, sys.argv[8],
                                    int(sys.argv[9]) if len(sys.argv) > 9 else None)))
    elif c == "solve":
        res, G = cmd_solve(n, r, z, g, root, lex)
        print(json.dumps(res))
        if G and len(sys.argv) > 8:
            json.dump(G, open(sys.argv[8], "w"))
