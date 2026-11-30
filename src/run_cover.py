#!/usr/bin/env python3
"""Batch runner: one SAT instance per (design, mode).

usage: run_cover.py DESIGNS.jsonl MODE RESULTS.jsonl [--par N] [--time T] [--solver kissat|cadical]
                    [--proof] [--only NAME,NAME,...] [--skip-file RESULTS.jsonl ...] [--limit N]
                    [--need-sat-file RESULTS.jsonl:MODE ...]
MODE:  reg:G     regular cover over the group G (spec as in groups.py; |G| = lam)
       bal:Q     balanced Q-signing, a necessary condition for a regular cover over any
                 group with quotient Q (|Q| divides lam)
       perm      general cover with permutation voltages in S_lam
Each result is one JSON line: design, v, k, lam, mode, verdict (SAT / UNSAT / UNKNOWN),
solver, seconds, vars, clauses, proof (none / drat-verified / drat-failed), and for SAT the
witness files and the verdict of verify_cover.py.
--need-sat-file F:MODE restricts to designs whose line for MODE in F is not UNSAT
(designs that survived a filter stage).
Environment: KISSAT, CADICAL, DRAT_TRIM give the solver paths.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RUNS = os.path.join(ROOT, "runs")
WIT = os.path.join(ROOT, "out", "witness")
sys.path.insert(0, HERE)

from cover_encode import (encode_balanced, encode_perm, decode_voltages, decode_perms,  # noqa: E402
                          edges_regular, edges_perm)
from groups import parse  # noqa: E402

KISSAT = os.environ.get("KISSAT", "kissat")
CADICAL = os.environ.get("CADICAL", "cadical")
DRAT_TRIM = os.environ.get("DRAT_TRIM", "drat-trim")


def solver_cmd(solver, cnf, t, proof):
    if solver == "kissat":
        cmd = [KISSAT, "-q", "--time=%d" % t, cnf]
    else:
        cmd = [CADICAL, "-q", "-t", str(t), cnf]
    if proof:
        cmd.append(proof)
    return cmd


def run_one(task):
    des, mode, opts = task
    name = des["name"]
    tag = "%s.%s.%s%s" % (name, mode.replace(":", "_"), opts["solver"], "" if opts["dual"] else ".nodual")
    D = [[int(ch) for ch in r] for r in des["rows"]]
    lam = des["lam"]
    t0 = time.time()
    try:
        if mode.startswith("reg:") or mode.startswith("bal:"):
            G = parse(mode[4:])
            if lam % G.n:
                raise ValueError("group order does not divide lam")
            r = lam // G.n
            if mode.startswith("reg:") and r != 1:
                raise ValueError("reg needs |G| = lam")
            cnf, X = encode_balanced(D, G, r, dual=opts["dual"])
        elif mode.startswith("lift:"):
            # regular cover over G whose image under a homomorphism G -> Z_2 is the given balanced
            # signing des["z2"] (tree-normalised with the same spanning tree as the encoder)
            G = parse(mode[5:])
            if G.n != lam:
                raise ValueError("lift needs |G| = lam")
            kernels = index2_subgroups(G)
            ker = kernels[des.get("z2_kernel", 0)]
            cnf, X = encode_balanced(D, G, 1, dual=opts["dual"])
            for key, sgn in des["z2"].items():
                i, c = map(int, key.split(","))
                for g in range(G.n):
                    if (0 if g in ker else 1) != sgn:
                        cnf.add([-X[i, c, g]])
        elif mode == "perm":
            G = None
            cnf, X = encode_perm(D, lam, dual=opts["dual"])
        else:
            raise ValueError("bad mode")
        path = os.path.join(RUNS, tag + ".cnf")
        cnf.write(path)
        nv, nc = cnf.nv, len(cnf.clauses)
        del cnf
        tenc = time.time() - t0
        proof = os.path.join(RUNS, tag + ".drat") if opts["proof"] else None
        t1 = time.time()
        p = subprocess.run(solver_cmd(opts["solver"], path, opts["time"], proof), capture_output=True, text=True)
        tsol = time.time() - t1
        verdict = {10: "SAT", 20: "UNSAT"}.get(p.returncode, "UNKNOWN")
        res = {"design": name, "v": des["v"], "k": des["k"], "lam": lam, "mode": mode, "verdict": verdict,
               "solver": opts["solver"], "seconds": round(tsol, 3), "encode_s": round(tenc, 2),
               "vars": nv, "clauses": nc, "time_limit": opts["time"], "proof": "none", "dual": opts["dual"]}
        if verdict == "UNKNOWN":
            res["rc"] = p.returncode
        if verdict == "UNSAT" and proof:
            t2 = time.time()
            dp = subprocess.run([DRAT_TRIM, path, proof, "-t", "20000"], capture_output=True, text=True)
            ok = "s VERIFIED" in dp.stdout
            res["proof"] = "drat-verified" if ok else "drat-failed"
            res["drat_s"] = round(time.time() - t2, 1)
            res["drat_bytes"] = os.path.getsize(proof)
            with open(path, "rb") as f:
                res["cnf_sha256"] = hashlib.sha256(f.read()).hexdigest()
            if not ok:
                res["drat_tail"] = dp.stdout[-300:]
        if verdict == "SAT":
            true = set()
            for line in p.stdout.splitlines():
                if line.startswith("v "):
                    true.update(int(z) for z in line[2:].split() if int(z) > 0)
            os.makedirs(WIT, exist_ok=True)
            base = os.path.join(WIT, "%s.%s" % (name, mode.replace(":", "_")))
            if mode.startswith("reg:") or mode.startswith("lift:"):
                volt = decode_voltages(true, X)
                V, edges = edges_regular(D, G, volt)
                wit = {"design": name, "rows": des["rows"], "group": mode.split(":", 1)[1], "cayley_table": G.mul,
                       "convention": "point (i,a) on line (c,b) iff b = a*g_ic; vertex ids i*m+a and v*m+c*m+b",
                       "voltages": {"%d,%d" % ic: g for ic, g in sorted(volt.items())}}
            elif mode == "perm":
                perm = decode_perms(true, X, lam)
                V, edges = edges_perm(D, lam, perm)
                wit = {"design": name, "rows": des["rows"], "group": "S%d (permutation voltages)" % lam,
                       "convention": "point (i,a) on line (c,b) iff b = p_ic(a); vertex ids i*m+a and v*m+c*m+b",
                       "voltages": {"%d,%d" % ic: pp for ic, pp in sorted(perm.items())}}
            else:
                volt = decode_voltages(true, X)
                wit = {"design": name, "rows": des["rows"], "group": mode[4:], "cayley_table": G.mul,
                       "signing": {"%d,%d" % ic: g for ic, g in sorted(volt.items())}}
                V, edges = None, None
            with open(base + ".json", "w") as f:
                json.dump(wit, f)
            res["witness"] = os.path.relpath(base + ".json", ROOT)
            if edges is not None:
                with open(base + ".edges", "w") as f:
                    f.write("%d %d\n" % (V, len(edges)))
                    f.write("".join("%d %d\n" % e for e in edges))
                with open(base + ".design.json", "w") as f:
                    json.dump({"rows": des["rows"]}, f)
                vp = subprocess.run([sys.executable, os.path.join(HERE, "verify_cover.py"), base + ".edges",
                                     str(des["k"]), str(2 * des["v"] * lam), str(lam), base + ".design.json"],
                                    capture_output=True, text=True)
                lines = vp.stdout.strip().splitlines()
                res["verify"] = lines[-1] if lines else ("ERR " + vp.stderr[-200:])
                res["verify_detail"] = lines[0][:300] if lines else ""
                res["V"] = V
            else:
                res["verify"] = check_signing(D, G, volt, lam // G.n)
        if not opts["keep"]:
            for fpath in (path, proof):
                if fpath and os.path.exists(fpath):
                    os.remove(fpath)
        return res
    except Exception as exc:  # report and continue
        return {"design": name, "mode": mode, "verdict": "ERROR", "error": repr(exc), "solver": opts["solver"]}


def index2_subgroups(G):
    """All subgroups of index 2 of G (as frozensets), in a fixed order."""
    import itertools
    n, mul, e = G.n, G.mul, G.e
    others = [x for x in range(n) if x != e]
    out = []
    for S in itertools.combinations(others, n // 2 - 1):
        H = frozenset((e,) + S)
        if all(mul[a][b] in H for a in H for b in H):
            out.append(H)
    return out


def check_signing(D, G, volt, r):
    """Direct check of a balanced signing (used for SAT answers of filter stages)."""
    v = len(D)
    for i in range(v):
        for j in range(i + 1, v):
            cnt = [0] * G.n
            for c in range(v):
                if D[i][c] and D[j][c]:
                    cnt[G.mul[volt[i, c]][G.inv[volt[j, c]]]] += 1
            if any(x != r for x in cnt):
                return "FAIL at pair %d,%d" % (i, j)
    return "PASS"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("designs")
    ap.add_argument("mode")
    ap.add_argument("results")
    ap.add_argument("--par", type=int, default=1)
    ap.add_argument("--time", type=int, default=600)
    ap.add_argument("--solver", default="kissat")
    ap.add_argument("--proof", action="store_true")
    ap.add_argument("--keep", action="store_true")
    ap.add_argument("--only", default="")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--need-sat-file", action="append", default=[])
    ap.add_argument("--rerun-unknown", action="store_true")
    ap.add_argument("--nodual", action="store_true", help="omit the implied block-pair (dual) clauses")
    ap.add_argument("--order", default="", help="tsv file 'name<TAB>key'; designs are run in decreasing key order")
    a = ap.parse_args()
    os.makedirs(RUNS, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(a.results)), exist_ok=True)
    designs = [json.loads(l) for l in open(a.designs) if l.strip()]
    if a.only:
        keep = set(a.only.split(","))
        designs = [d for d in designs if d["name"] in keep]
    for spec in a.need_sat_file:
        fpath, fmode = spec.split(":", 1)
        dead = set()
        for l in open(fpath):
            r = json.loads(l)
            if r.get("mode") == fmode and r.get("verdict") == "UNSAT":
                dead.add(r["design"])
        designs = [d for d in designs if d["name"] not in dead]
    done = set()
    if os.path.exists(a.results):
        for l in open(a.results):
            try:
                r = json.loads(l)
            except Exception:
                continue
            if r.get("mode") == a.mode and r.get("solver") == a.solver:
                if r.get("verdict") in ("SAT", "UNSAT") and (not a.proof or r.get("proof") != "none" or r.get("verdict") == "SAT"):
                    done.add(r["design"])
                elif r.get("verdict") == "UNKNOWN" and not a.rerun_unknown and r.get("time_limit", 0) >= a.time:
                    done.add(r["design"])
    todo = [d for d in designs if d["name"] not in done]
    if a.limit:
        todo = todo[:a.limit]
    print("%d designs, %d to run, mode %s, solver %s" % (len(designs), len(todo), a.mode, a.solver), flush=True)
    opts = {"solver": a.solver, "time": a.time, "proof": a.proof, "keep": a.keep, "dual": not a.nodual}
    if a.order:
        key = {}
        for l in open(a.order):
            f = l.split()
            if len(f) >= 2:
                key[f[0]] = float(f[1])
        todo.sort(key=lambda d: -key.get(d["name"], 0))
    counts = {}
    t0 = time.time()
    with Pool(a.par) as pool, open(a.results, "a") as out:
        for n, res in enumerate(pool.imap_unordered(run_one, [(d, a.mode, opts) for d in todo]), 1):
            out.write(json.dumps(res) + "\n")
            out.flush()
            counts[res["verdict"]] = counts.get(res["verdict"], 0) + 1
            if res["verdict"] != "UNSAT" or n % 200 == 0 or len(todo) <= 400:
                print(n, res["design"], res["mode"], res["verdict"], res.get("seconds"), res.get("proof", ""),
                      res.get("verify", ""), res.get("error", ""), flush=True)
    print("DONE", a.mode, counts, "wall %.0f s" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
