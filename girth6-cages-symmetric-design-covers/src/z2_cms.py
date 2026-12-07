#!/usr/bin/env python3
"""Balanced Z_2-signing of a symmetric 2-(v,k,lam) design (lam = 2r) with CryptoMiniSat,
using native XOR constraints so that the solver's Gauss-Jordan elimination sees the parity
structure.  Same problem as mode bal:Z2 of run_cover.py (necessary for a regular cover over
any group of order lam with a quotient of order 2), different encoding and different solver.

Variables: n_ic (1 iff the sign of incidence (i,c) is -1); y = n_ic xor n_jc for every pair of
points i < j and common block c, with exactly r of the lam y's true and the (implied) XOR of
all y's equal to r mod 2; the same for pairs of blocks (dual, implied by M M^T = kI).
Gauge: n = 0 on a BFS spanning tree of the incidence graph.

usage: z2_cms.py DESIGNS.jsonl RESULTS.jsonl [--par N] [--time T] [--only NAMES] [--nodual]
Needs the pycryptosat module.  One JSON line per design, mode "bal:Z2", solver "cryptominisat".
"""
import argparse
import itertools
import json
import os
import sys
import time
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cover_encode import spanning_tree  # noqa: E402


def solve(des, tlimit, dual=True):
    from pycryptosat import Solver
    rows = des["rows"]
    v = len(rows)
    D = [[int(ch) for ch in r] for r in rows]
    lam = des["lam"]
    r = lam // 2
    if lam % 2:
        raise ValueError("lam must be even")
    s = Solver(threads=1, time_limit=tlimit)
    nvar = 0
    N = {}
    for i in range(v):
        for c in range(v):
            if D[i][c]:
                nvar += 1
                N[i, c] = nvar
    for (i, c) in spanning_tree(D):
        s.add_clause([-N[i, c]])

    def pair(a_vars, b_vars):
        nonlocal nvar
        ys = []
        for a, b in zip(a_vars, b_vars):
            nvar += 1
            s.add_xor_clause([a, b, nvar], False)
            ys.append(nvar)
        s.add_xor_clause(ys, r % 2 == 1)
        for S in itertools.combinations(ys, r + 1):
            s.add_clause([-x for x in S])
        for S in itertools.combinations(ys, len(ys) - r + 1):
            s.add_clause(list(S))

    for i in range(v):
        for j in range(i + 1, v):
            common = [c for c in range(v) if D[i][c] and D[j][c]]
            pair([N[i, c] for c in common], [N[j, c] for c in common])
    if dual:
        for c in range(v):
            for c2 in range(c + 1, v):
                common = [i for i in range(v) if D[i][c] and D[i][c2]]
                pair([N[i, c] for i in common], [N[i, c2] for i in common])
    t0 = time.time()
    sat, sol = s.solve()
    secs = time.time() - t0
    res = {"design": des["name"], "v": v, "k": des["k"], "lam": lam, "mode": "bal:Z2",
           "solver": "cryptominisat", "seconds": round(secs, 3), "vars": nvar, "time_limit": tlimit,
           "proof": "none", "dual": dual}
    if sat is True:
        sign = {ic: (1 if sol[var] else 0) for ic, var in N.items()}
        ok = True
        for i in range(v):
            for j in range(i + 1, v):
                d = sum(1 for c in range(v) if D[i][c] and D[j][c] and sign[i, c] != sign[j, c])
                if d != r:
                    ok = False
        res["verdict"] = "SAT"
        res["verify"] = "PASS" if ok else "FAIL"
        res["signing"] = {"%d,%d" % ic: sg for ic, sg in sorted(sign.items())}
    elif sat is False:
        res["verdict"] = "UNSAT"
    else:
        res["verdict"] = "UNKNOWN"
    return res


def work(task):
    des, tlimit, dual = task
    try:
        return solve(des, tlimit, dual)
    except Exception as exc:
        return {"design": des["name"], "mode": "bal:Z2", "solver": "cryptominisat", "verdict": "ERROR", "error": repr(exc)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("designs")
    ap.add_argument("results")
    ap.add_argument("--par", type=int, default=1)
    ap.add_argument("--time", type=int, default=600)
    ap.add_argument("--only", default="")
    ap.add_argument("--nodual", action="store_true")
    a = ap.parse_args()
    designs = [json.loads(l) for l in open(a.designs) if l.strip()]
    if a.only:
        keep = set(a.only.split(","))
        designs = [d for d in designs if d["name"] in keep]
    done = set()
    if os.path.exists(a.results):
        for l in open(a.results):
            try:
                rr = json.loads(l)
            except Exception:
                continue
            if rr.get("solver") == "cryptominisat" and rr.get("verdict") in ("SAT", "UNSAT"):
                done.add(rr["design"])
    todo = [d for d in designs if d["name"] not in done]
    print("%d designs, %d to run, bal:Z2 with cryptominisat" % (len(designs), len(todo)), flush=True)
    counts = {}
    with Pool(a.par) as pool, open(a.results, "a") as out:
        for n, res in enumerate(pool.imap_unordered(work, [(d, a.time, not a.nodual) for d in todo]), 1):
            out.write(json.dumps(res) + "\n")
            out.flush()
            counts[res["verdict"]] = counts.get(res["verdict"], 0) + 1
            if len(todo) <= 400 or res["verdict"] != "UNSAT" or n % 500 == 0:
                print(n, res["design"], res["verdict"], res.get("seconds"), res.get("verify", ""), res.get("error", ""), flush=True)
    print("DONE bal:Z2 cryptominisat", counts, flush=True)


if __name__ == "__main__":
    main()
