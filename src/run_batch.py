#!/usr/bin/env python3
"""Batch runner for balanced Z_2-signing instances with CryptoMiniSat (module pycryptosat).

usage: run_batch.py TASKS.jsonl RESULTS.jsonl --par N --deadline SECONDS [--host LABEL]
A task is one JSON line: {"name", "rows", "k", "lam", "enc": "E1"|"E2", "dual": bool, "root": int,
"time": seconds, optional "enum": max number of signings}.
Without "enum": one result line (verdict SAT / UNSAT / UNKNOWN; for SAT the signing and the integer check).
With "enum": all tree-normalised signings are enumerated with blocking clauses on the non-tree sign
variables; the result line has verdict COMPLETE (the solver proved that there is no further signing) or
STOPPED, and the list of signings.
Every result line is also printed on stdout with the prefix RESULT, so that a log of the run is enough
to recover it.  The run ends by itself before the deadline (seconds from start); tasks that could not
finish are reported as UNKNOWN.
"""
import argparse
import json
import multiprocessing as mp
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def ensure_cms():
    try:
        import pycryptosat  # noqa: F401
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "pycryptosat"])
    import pycryptosat
    return getattr(pycryptosat, "__version__", "?")


def work(args):
    task, t_end, host = args
    import pycryptosat
    from pycryptosat import Solver
    from bw_sat import build, sha, check_signing
    name = task["name"]
    base = {"design": name, "v": len(task["rows"]), "k": task["k"], "lam": task["lam"],
            "mode": "bal:Z2" if "enum" not in task else "bal:Z2-enum", "solver": "cryptominisat",
            "solver_version": getattr(pycryptosat, "__version__", "?"), "enc": task["enc"],
            "dual": task.get("dual", True), "root": task.get("root", 0), "host": host, "proof": "none"}
    try:
        left = t_end - time.time()
        tl = int(min(task["time"], left - 30))
        if tl < 20:
            base.update({"verdict": "UNKNOWN", "note": "not started: no time left"})
            return base
        t0 = time.time()
        F = build(task["rows"], task["lam"], task["enc"], task.get("dual", True), task.get("root", 0))
        base.update({"vars": F["nvar"], "clauses": len(F["clauses"]), "xors": len(F["xors"]),
                     "cnf_sha256": sha(F), "time_limit": tl})
        s = Solver(threads=1, time_limit=tl)
        for cl in F["clauses"]:
            s.add_clause(cl)
        for vs, rhs in F["xors"]:
            s.add_xor_clause(vs, rhs)
        N, D = F["N"], F["D"]
        k = task["k"]
        if "enum" not in task:
            c0 = time.process_time()
            sat, sol = s.solve()
            base["seconds"] = round(time.time() - t0, 2)
            base["cpu"] = round(time.process_time() - c0, 2)
            if sat is True:
                sign = {ic: (1 if sol[var] else 0) for ic, var in N.items()}
                base["verdict"] = "SAT"
                base["verify"] = "PASS" if check_signing(D, sign, k) else "FAIL"
                base["signing"] = {"%d,%d" % ic: sg for ic, sg in sorted(sign.items())}
            elif sat is False:
                base["verdict"] = "UNSAT"
            else:
                base["verdict"] = "UNKNOWN"
            return base
        # enumeration
        free = F["free"]
        inv = {var: ic for ic, var in N.items()}
        found = []
        verdict = "STOPPED"
        c0 = time.process_time()
        while len(found) < task["enum"]:
            if time.time() > t0 + tl:
                break
            sat, sol = s.solve()
            if sat is False:
                verdict = "COMPLETE"
                break
            if sat is None:
                break
            sign = {ic: (1 if sol[var] else 0) for ic, var in N.items()}
            ok = check_signing(D, sign, k)
            found.append({"z2": {"%d,%d" % ic: sg for ic, sg in sorted(sign.items())}, "check": "PASS" if ok else "FAIL",
                          "elapsed": round(time.time() - t0, 1)})
            s.add_clause([(-var if sol[var] else var) for var in free])
        base.update({"verdict": verdict, "count": len(found), "seconds": round(time.time() - t0, 2),
                     "cpu": round(time.process_time() - c0, 2), "signings": found})
        return base
    except Exception as exc:
        base.update({"verdict": "ERROR", "error": repr(exc)})
        return base


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tasks")
    ap.add_argument("results")
    ap.add_argument("--par", type=int, default=1)
    ap.add_argument("--deadline", type=int, default=3600)
    ap.add_argument("--host", default="")
    a = ap.parse_args()
    t_start = time.time()
    ver = ensure_cms()
    t_end = t_start + a.deadline
    tasks = [json.loads(l) for l in open(a.tasks) if l.strip()]
    print("run_batch: %d tasks, par %d, deadline %d s, pycryptosat %s" % (len(tasks), a.par, a.deadline, ver), flush=True)
    os.makedirs(os.path.dirname(os.path.abspath(a.results)), exist_ok=True)
    pending = {}
    ctx = mp.get_context("fork")
    pool = ctx.Pool(a.par, maxtasksperchild=1)
    for t, task in enumerate(tasks):
        pending[t] = pool.apply_async(work, ((task, t_end, a.host),))
    pool.close()
    counts = {}
    with open(a.results, "a") as out:
        while pending:
            for t in list(pending):
                if pending[t].ready():
                    try:
                        res = pending[t].get()
                    except Exception as exc:
                        res = {"design": tasks[t]["name"], "verdict": "ERROR", "error": repr(exc)}
                    del pending[t]
                    line = json.dumps(res)
                    out.write(line + "\n")
                    out.flush()
                    counts[res["verdict"]] = counts.get(res["verdict"], 0) + 1
                    print("RESULT " + line, flush=True)
            if time.time() > t_end + 240:
                for t in list(pending):
                    task = tasks[t]
                    res = {"design": task["name"], "mode": "bal:Z2", "solver": "cryptominisat", "enc": task["enc"],
                           "dual": task.get("dual", True), "root": task.get("root", 0), "host": a.host,
                           "verdict": "UNKNOWN", "note": "stopped at the deadline of the batch"}
                    line = json.dumps(res)
                    out.write(line + "\n")
                    counts["UNKNOWN"] = counts.get("UNKNOWN", 0) + 1
                    print("RESULT " + line, flush=True)
                pending.clear()
                pool.terminate()
                break
            time.sleep(2)
    print("run_batch DONE", counts, "wall %.0f s" % (time.time() - t_start), flush=True)


if __name__ == "__main__":
    main()
