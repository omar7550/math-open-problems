#!/usr/bin/env python3
"""Parallel driver for the cover tests.

usage: sweep.py STAGE DESIGNS_JSONL OUT_JSONL [options]
  STAGE   zm        regular Z_m lift
          sign      all solutions of the parity quotient (tree-normalised), cap --cap
          sm_even   S_m voltages, all even (the trivial parity class)
          sm_free   S_m voltages, no parity information
          sm_par    S_m voltages with the parities of each non-trivial solution found by a
                    previous sign stage (--signs FILE)
  options --m M --k K --time T --jobs J --solver kissat|cadical --ids a,b,c --idfile F
          --proof (DRAT via kissat + drat-trim) --keep-cnf --nodual --skip-done --cap N
          --tag TAG (stage label written to the record)
One JSON line per design and stage is appended to OUT_JSONL.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import cover_sat as cs  # noqa: E402

CNF_DIR = os.path.join(ROOT, "cnf")
WIT_DIR = os.path.join(ROOT, "witness")


def drat_check(cnf_path, proof_path, tlim):
    try:
        p = subprocess.run(["drat-trim", cnf_path, proof_path, "-t", str(tlim)], capture_output=True, text=True)
    except FileNotFoundError:
        return "drat-trim missing"
    if "s VERIFIED" in p.stdout:
        return "drat-verified"
    return "drat-failed: " + p.stdout.strip().splitlines()[-1][:80] if p.stdout.strip() else "drat-failed"


def save_witness(name, M, m, k, perms):
    os.makedirs(WIT_DIR, exist_ok=True)
    nv, edges = cs.cover_edges(M, m, perms)
    ok, msg = cs.check_cover(nv, edges, k)
    ep = os.path.join(WIT_DIR, name + ".edges")
    with open(ep, "w") as f:
        f.write("%d %d\n" % (nv, len(edges)))
        f.write("".join("%d %d\n" % e for e in edges))
    with open(os.path.join(WIT_DIR, name + ".voltages.json"), "w") as f:
        json.dump({"m": m, "k": k, "rows": ["".join(map(str, r)) for r in M],
                   "perms": {"%d,%d" % e: list(p) for e, p in sorted(perms.items())}}, f)
    v2 = "verify_graph.py missing"
    vg = os.path.join(HERE, "verify_graph.py")
    if os.path.exists(vg):
        q = subprocess.run([sys.executable, vg, ep, str(k), str(nv)], capture_output=True, text=True)
        v2 = (q.stdout.strip().splitlines() or ["?"])[-1][:160]
    return ok, msg, v2


def one(task):
    d, a = task["design"], task["args"]
    t0 = time.time()
    M = cs.to_matrix(d["rows"])
    m, k = a["m"], a["k"]
    if a["lam"] and not cs.check_design(M, k, a["lam"]):
        raise SystemExit("input %s is not a symmetric 2-(%d,%d,%d) design" % (d["id"], len(M), k, a["lam"]))
    stage = a["stage"]
    name = "%s_%s_m%d%s" % (d["id"], a["tag"], m, task.get("suffix", ""))
    rec = {"design": d["id"], "aut": d.get("aut"), "stage": a["tag"], "m": m, "solver": a["solver"]}
    os.makedirs(CNF_DIR, exist_ok=True)
    path = os.path.join(CNF_DIR, name + ".cnf")
    if stage == "sign":
        cnf, info = cs.encode_sign(M, m)
        S = info["S"]
        sols = []
        verdict = "UNSAT"
        while len(sols) < a["cap"]:
            cnf.write(path)
            ver, true = cs.run_solver(a["solver"], path, a["time"])
            if ver != "SAT":
                verdict = "COMPLETE" if ver == "UNSAT" else "UNKNOWN"
                break
            odd = sorted(e for e in info["inc"] if S[e] in true)
            sols.append(odd)
            cnf.add(*[(-S[e] if S[e] in true else S[e]) for e in info["inc"]])
        else:
            verdict = "CAPPED"
        rec.update(verdict=verdict, nsol=len(sols), nontrivial=sum(1 for s in sols if s),
                   sols=[["%d,%d" % e for e in s] for s in sols],
                   seconds=round(time.time() - t0, 2), vars=cnf.nv, clauses=len(cnf.cl), proof="none")
        if not a["keep_cnf"]:
            os.remove(path)
        return rec
    if stage == "zm":
        cnf, info = cs.encode_zm(M, m, dual=not a["nodual"])
    elif stage == "sm_even":
        cnf, info = cs.encode_sm(M, m, dual=not a["nodual"], parity="even")
    elif stage == "sm_free":
        cnf, info = cs.encode_sm(M, m, dual=not a["nodual"], parity=None)
    elif stage == "sm_par":
        odd = set(tuple(map(int, s.split(","))) for s in task["odd"])
        par = {e: (1 if e in odd else 0) for e in [(i, c) for i in range(len(M)) for c in range(len(M)) if M[i][c]]}
        cnf, info = cs.encode_sm(M, m, dual=not a["nodual"], parity=par)
        rec["parity_class"] = task["suffix"]
    else:
        raise ValueError(stage)
    cnf.write(path)
    with open(path, "rb") as fh:
        rec["cnf_sha256"] = hashlib.sha256(fh.read()).hexdigest()
    tenc = time.time() - t0
    proof = path[:-4] + ".drat" if a["proof"] else None
    t1 = time.time()
    verdict, true = cs.run_solver(a["solver"], path, a["time"], proof)
    tsol = time.time() - t1
    rec.update(verdict=verdict, seconds=round(tsol, 2), encode_s=round(tenc, 2), vars=cnf.nv,
               clauses=len(cnf.cl), proof="none")
    if verdict == "SAT":
        perms = cs.decode_perms(true, info)
        ok, msg, v2 = save_witness(name, M, m, k, perms)
        rec.update(witness_ok=ok, witness_msg=msg, verify_graph=v2)
    if proof:
        if verdict == "UNSAT":
            t2 = time.time()
            rec["proof"] = drat_check(path, proof, a["drat_time"])
            rec["proof_bytes"] = os.path.getsize(proof)
            rec["drat_s"] = round(time.time() - t2, 2)
        if os.path.exists(proof):
            os.remove(proof)
    if not a["keep_cnf"]:
        os.remove(path)
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage")
    ap.add_argument("designs")
    ap.add_argument("out")
    ap.add_argument("--m", type=int, default=5)
    ap.add_argument("--k", type=int, default=11)
    ap.add_argument("--time", type=int, default=300)
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--solver", default="kissat")
    ap.add_argument("--ids", default=None)
    ap.add_argument("--idfile", default=None)
    ap.add_argument("--proof", action="store_true")
    ap.add_argument("--drat-time", type=int, default=3000)
    ap.add_argument("--keep-cnf", action="store_true")
    ap.add_argument("--nodual", action="store_true")
    ap.add_argument("--skip-done", action="store_true")
    ap.add_argument("--cap", type=int, default=64)
    ap.add_argument("--tag", default=None)
    ap.add_argument("--signs", default=None)
    ap.add_argument("--lam", type=int, default=0, help="if set, assert every input is a symmetric 2-(v,k,lam) design")
    a = ap.parse_args()
    args = vars(a)
    args["tag"] = a.tag or a.stage
    try:
        os.setpgrp()
    except Exception:
        pass
    os.makedirs(os.path.join(ROOT, "logs"), exist_ok=True)
    with open(os.path.join(ROOT, "logs", "pids.txt"), "a") as f:
        f.write("%s pid=%d pgid=%d %s\n" % (time.strftime("%H:%M:%S"), os.getpid(), os.getpgrp(), " ".join(sys.argv[1:])))
    designs = cs.load_designs(a.designs)
    want = None
    if a.ids:
        want = set(a.ids.split(","))
    if a.idfile:
        want = set(open(a.idfile).read().split())
    if want is not None:
        designs = [d for d in designs if d["id"] in want]
    done = set()
    if a.skip_done and os.path.exists(a.out):
        for line in open(a.out):
            r = json.loads(line)
            if r["stage"] == args["tag"] and r["solver"] == a.solver and r["verdict"] != "UNKNOWN":
                done.add((r["design"], r.get("parity_class", "")))
    tasks = []
    if a.stage == "sm_par":
        signs = {}
        for line in open(a.signs):
            r = json.loads(line)
            signs[r["design"]] = r
        for d in designs:
            r = signs.get(d["id"])
            if not r:
                continue
            n = 0
            for s in r["sols"]:
                if s:
                    n += 1
                    tasks.append({"design": d, "args": args, "odd": s, "suffix": "_p%d" % n})
    else:
        tasks = [{"design": d, "args": args} for d in designs]
    tasks = [t for t in tasks if (t["design"]["id"], t.get("suffix", "")) not in done]
    print("%d tasks, stage %s, solver %s, time %d, jobs %d" % (len(tasks), args["tag"], a.solver, a.time, a.jobs), flush=True)
    t0 = time.time()
    n = 0
    tally = {}
    with ProcessPoolExecutor(max_workers=a.jobs) as ex:
        futs = [ex.submit(one, t) for t in tasks]
        with open(a.out, "a") as f:
            for fu in as_completed(futs):
                r = fu.result()
                f.write(json.dumps(r) + "\n")
                f.flush()
                n += 1
                tally[r["verdict"]] = tally.get(r["verdict"], 0) + 1
                extra = ""
                if r["verdict"] == "SAT":
                    extra = " WITNESS %s | %s" % (r.get("witness_msg"), r.get("verify_graph"))
                if "nsol" in r:
                    extra = " nsol=%d nontrivial=%d" % (r["nsol"], r["nontrivial"])
                print("[%d/%d %.0fs] %s %s %s %.1fs %s%s" % (n, len(tasks), time.time() - t0, r["design"], r["stage"],
                                                          r["verdict"], r["seconds"], r.get("proof", ""), extra), flush=True)
    print("done", tally, "wall %.0fs" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
