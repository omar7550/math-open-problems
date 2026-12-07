#!/usr/bin/env python3
"""Cube-and-conquer runner for the balanced Z_2-signing instance of one or more designs (CryptoMiniSat,
incremental solving under assumptions).

Cubes.  In the tree gauge (BFS from the root point r) the row of r is all +.  Let i1 be the first point other
than r.  The rows r and i1 have lam common blocks, and row i1 has exactly lam/2 minus signs there; one of these
entries is a tree entry (+).  Depth 1: one cube per choice of the lam/2 minus positions among the other lam-1
common entries (126 cubes for lam = 10).  Depth 2: in addition the same choice for the second point i2 (the
pairs of choices that already violate the condition for the pair (i1, i2) on entries fixed by both are dropped).
Every balanced signing in tree-normal form lies in exactly one cube, so the design has no signing iff every cube
is UNSAT, and the signings found in the cubes together are all signings when the cubes are enumerated.

usage: run_cubes.py TASKS.jsonl RESULTS.jsonl --par N --deadline SECONDS [--host LABEL]
A task is one JSON line: {"name", "rows", "k", "lam", "enc", "dual", "root", "depth": 1|2, "cube_time": s,
"workers": W, optional "cube_points": [i1, i2] (rows used for the cubes), optional "cubes": [indices] (default
all), optional "enum": true (enumerate all signings in each
cube with blocking clauses instead of stopping at the first)}.
One result line per cube: design, cube (index), ncubes, verdict (UNSAT / SAT / UNKNOWN; with enum: COMPLETE /
STOPPED and the signings), seconds.  Each line is also printed with the prefix RESULT.
"""
import argparse
import itertools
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


def cubes_for(F, lam, root, depth, points=None):
    """List of cubes; a cube is a list of literals over the sign variables.  points: the rows used for the
    cubes (default: the first points other than the root)."""
    D, N = F["D"], F["N"]
    v = len(D)
    tset = set(F["tree"])
    pts = list(points)[:depth] if points else [i for i in range(v) if i != root][:depth]
    per_point = []
    for i in pts:
        common = [c for c in range(v) if D[root][c] and D[i][c]]
        fixed = [c for c in common if (i, c) in tset]
        free = [c for c in common if (i, c) not in tset]
        if len(fixed) != 1:
            raise ValueError("expected exactly one tree entry among the common entries")
        opts = []
        for neg in itertools.combinations(free, lam // 2):
            ns = set(neg)
            opts.append({c: (1 if c in ns else 0) for c in free})
        per_point.append((i, opts))
    out = []
    if depth == 1:
        i, opts = per_point[0]
        for o in opts:
            out.append([(N[i, c] if s else -N[i, c]) for c, s in sorted(o.items())])
        return out
    (i1, o1), (i2, o2) = per_point
    both = [c for c in range(v) if D[i1][c] and D[i2][c]]
    for a in o1:
        for b in o2:
            # entries of rows i1, i2 on common blocks that are fixed by the cubes or by the tree
            known_dis = known_agr = 0
            for c in both:
                s1 = a.get(c, 0 if (i1, c) in tset else None)
                s2 = b.get(c, 0 if (i2, c) in tset else None)
                if s1 is None or s2 is None:
                    continue
                if s1 != s2:
                    known_dis += 1
                else:
                    known_agr += 1
            if known_dis > lam // 2 or known_agr > lam // 2:
                continue
            lits = [(N[i1, c] if s else -N[i1, c]) for c, s in sorted(a.items())]
            lits += [(N[i2, c] if s else -N[i2, c]) for c, s in sorted(b.items())]
            out.append(lits)
    return out


def worker(args):
    task, w, t_end, host, q = args
    import pycryptosat
    from pycryptosat import Solver
    from bw_sat import build, sha, check_signing
    name = task["name"]
    base = {"design": name, "mode": "bal:Z2-cube", "solver": "cryptominisat",
            "solver_version": getattr(pycryptosat, "__version__", "?"), "enc": task["enc"],
            "dual": task.get("dual", True), "root": task.get("root", 0), "depth": task.get("depth", 1),
            "host": host, "proof": "none", "worker": w}
    try:
        F = build(task["rows"], task["lam"], task["enc"], task.get("dual", True), task.get("root", 0))
        cubes = cubes_for(F, task["lam"], task.get("root", 0), task.get("depth", 1), task.get("cube_points"))
        base["cube_points"] = task.get("cube_points")
        base["ncubes"] = len(cubes)
        base["cnf_sha256"] = sha(F)
        s = Solver(threads=1)
        for cl in F["clauses"]:
            s.add_clause(cl)
        for vs, rhs in F["xors"]:
            s.add_xor_clause(vs, rhs)
        N, D, k = F["N"], F["D"], task["k"]
        free = F["free"]
        todo = task.get("cubes") or list(range(len(cubes)))
        mine = [c for t, c in enumerate(todo) if t % task["workers"] == w]
        for ci in mine:
            left = t_end - time.time()
            res = dict(base)
            res["cube"] = ci
            if left < 5:
                res.update({"verdict": "UNKNOWN", "note": "not started: no time left", "seconds": 0})
                q.put(res)
                continue
            tl = max(1, int(min(task["cube_time"], left)))
            t0 = time.time()
            if not task.get("enum"):
                sat, sol = s.solve(assumptions=cubes[ci], time_limit=tl)
                res["seconds"] = round(time.time() - t0, 2)
                res["time_limit"] = tl
                if sat is True:
                    sign = {ic: (1 if sol[var] else 0) for ic, var in N.items()}
                    res["verdict"] = "SAT"
                    res["verify"] = "PASS" if check_signing(D, sign, k) else "FAIL"
                    res["signing"] = {"%d,%d" % ic: sg for ic, sg in sorted(sign.items())}
                elif sat is False:
                    res["verdict"] = "UNSAT"
                else:
                    res["verdict"] = "UNKNOWN"
                q.put(res)
                continue
            found = []
            verdict = "STOPPED"
            while True:
                rem = tl - (time.time() - t0)
                if rem < 1:
                    break
                sat, sol = s.solve(assumptions=cubes[ci], time_limit=max(1, int(rem)))
                if sat is False:
                    verdict = "COMPLETE"
                    break
                if sat is None:
                    break
                sign = {ic: (1 if sol[var] else 0) for ic, var in N.items()}
                found.append({"z2": {"%d,%d" % ic: sg for ic, sg in sorted(sign.items())},
                              "check": "PASS" if check_signing(D, sign, k) else "FAIL"})
                s.add_clause([(-var if sol[var] else var) for var in free])
            res.update({"verdict": verdict, "count": len(found), "signings": found,
                        "seconds": round(time.time() - t0, 2), "time_limit": tl, "mode": "bal:Z2-cube-enum"})
            q.put(res)
    except Exception as exc:
        res = dict(base)
        res.update({"verdict": "ERROR", "error": repr(exc)})
        q.put(res)
    q.put(None)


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
    jobs = [(task, w) for task in tasks for w in range(task["workers"])]
    print("run_cubes: %d designs, %d workers, par %d, deadline %d s, pycryptosat %s" % (
        len(tasks), len(jobs), a.par, a.deadline, ver), flush=True)
    os.makedirs(os.path.dirname(os.path.abspath(a.results)), exist_ok=True)
    ctx = mp.get_context("fork")
    q = ctx.Queue()
    running, nxt, finished = [], 0, 0
    counts = {}
    with open(a.results, "a") as out:
        while finished < len(jobs):
            while nxt < len(jobs) and len(running) < a.par:
                p = ctx.Process(target=worker, args=((jobs[nxt][0], jobs[nxt][1], t_end, a.host, q),))
                p.start()
                running.append(p)
                nxt += 1
            try:
                res = q.get(timeout=5)
            except Exception:
                res = "none"
            if res is None:
                finished += 1
            elif res != "none":
                line = json.dumps(res)
                out.write(line + "\n")
                out.flush()
                key = (res["design"], res["verdict"])
                counts[key] = counts.get(key, 0) + 1
                short = {x: y for x, y in res.items() if x not in ("signing", "signings")}
                if res.get("verdict") in ("SAT", "COMPLETE", "STOPPED") and (res.get("signing") or res.get("signings")):
                    print("RESULT " + line, flush=True)
                else:
                    print("RESULT " + json.dumps(short), flush=True)
            running = [p for p in running if p.is_alive()]
            if time.time() > t_end + 120:
                for p in running:
                    p.terminate()
                print("run_cubes: deadline passed, %d workers terminated" % len(running), flush=True)
                break
    for key in sorted(counts):
        print("SUMMARY", key[0], key[1], counts[key], flush=True)
    print("run_cubes DONE wall %.0f s" % (time.time() - t_start), flush=True)


if __name__ == "__main__":
    main()
