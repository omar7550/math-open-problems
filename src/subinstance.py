#!/usr/bin/env python3
"""SAT confirmation of a row-search verdict on the first rows only (CryptoMiniSat, module pycryptosat).

The row search of a design ends at some level L: no assignment of the rows r_0 .. r_L (first L+1 rows of the search
order) that lies in the restriction of the parity solution space satisfies the pairwise conditions.  This program
states exactly that as a formula on the cells of those rows and gives it to a SAT solver:
  * XOR constraints: every linear equation satisfied by the restriction of the affine space n0 + U to the rows
    r_0 .. r_L (a basis of the annihilator of the restricted vectors, right sides from n0).  The affine space is
    read from the checked row-search input file (X0 and VEC lines), not from the preparation program.  Every
    signing in tree-normal form lies in n0 + U, so its restriction satisfies all these equations.
  * for every two of the rows: exactly lam/2 disagreements on their common columns (disagreement variables defined
    by clauses, direct cardinality clauses).
If the formula is UNSAT the design has no balanced signing.  The formula is written as extended DIMACS (XOR lines
start with x) and its sha256 is recorded.

usage: subinstance.py DESIGNS.jsonl INPUT.txt STATUS.jsonl OUT.jsonl [--time T] [--par N] [--only A,B] [--extra K]
       [--host H]
INPUT.txt: a row-search input file; STATUS.jsonl: status lines of complete runs (rowsearch_check.py) from which the
level L is taken (first level without survivors) for the same root and order; --extra K uses K more rows.
One JSON line per design: design, root, rows used, verdict, seconds, vars, clauses, xors, cnf_sha256.
"""
import argparse
import hashlib
import itertools
import json
import multiprocessing as mp
import os
import subprocess
import sys
import time

V = 25


def parse_blocks(path):
    out = {}
    for blk in open(path).read().split("DESIGN ")[1:]:
        lines = blk.splitlines()
        name = lines[0].strip()
        order = list(map(int, lines[1].split()[1:]))
        supp = list(map(int, lines[2].split()[1:]))
        x0 = list(map(int, lines[3].split()[1:]))
        vecs = []
        p = None
        for ln in lines[4:]:
            f = ln.split()
            if not f:
                continue
            if f[0] == "LEVEL":
                p = int(f[1])
            elif f[0] == "VEC":
                vecs.append([0] * p + list(map(int, f[1:])))
        out[name] = (order, supp, x0, vecs)
    return out


def build(des, blk, L, lam):
    order, supp, x0, vecs = blk
    rows = des["rows"]
    D = [[int(ch) for ch in r] for r in rows]
    r = lam // 2
    # variables: cells of the rows at positions 0..L
    var = {}
    for p in range(L + 1):
        for c in range(V):
            if (supp[p] >> c) & 1:
                if not D[order[p]][c]:
                    raise ValueError("support mismatch")
                var[p, c] = len(var) + 1
    ncell = len(var)

    def as_int(words):
        m = 0
        for (p, c), x in var.items():
            if (words[p] >> c) & 1:
                m |= 1 << (x - 1)
        return m

    S = [as_int(w) for w in vecs]
    X0 = as_int(x0)
    # annihilator of span(S) in GF(2)^ncell: reduce S to echelon form, then one equation per non-pivot ... dual basis
    piv = {}
    for m in S:
        while m:
            hb = m.bit_length() - 1
            if hb in piv:
                m ^= piv[hb]
            else:
                piv[hb] = m
                break
    for hb in sorted(piv):
        for hb2 in piv:
            if hb2 > hb and (piv[hb2] >> hb) & 1:
                piv[hb2] ^= piv[hb]
    dim = len(piv)
    free = [b for b in range(ncell) if b not in piv]
    # span = {sum over pivots}: a vector x is in the span iff for every free bit f: x_f = sum over pivots hb with
    # piv[hb] having bit f of x_hb.  Equation for free bit f: x_f + sum_{hb: piv[hb]_f = 1} x_hb = 0.
    eqs = []
    for f in free:
        m = 1 << f
        for hb, pv in piv.items():
            if (pv >> f) & 1:
                m |= 1 << hb
        for s in S:
            if bin(m & s).count("1") % 2:
                raise ValueError("annihilator equation fails on a vector")
        eqs.append((m, bin(m & X0).count("1") % 2))
    clauses, xors = [], []
    for m, rhs in eqs:
        vs = [b + 1 for b in range(ncell) if (m >> b) & 1]
        if len(vs) == 1:
            clauses.append([vs[0]] if rhs else [-vs[0]])
        else:
            xors.append((vs, bool(rhs)))
    nvar = ncell
    for p in range(L + 1):
        for q in range(p + 1, L + 1):
            common = [c for c in range(V) if (supp[p] >> c) & 1 and (supp[q] >> c) & 1]
            if len(common) != lam:
                raise ValueError("rows do not meet in lam columns")
            ys = []
            for c in common:
                a, b = var[p, c], var[q, c]
                nvar += 1
                y = nvar
                clauses.extend([[-a, -b, -y], [a, b, -y], [a, -b, y], [-a, b, y]])
                ys.append(y)
            for T in itertools.combinations(ys, r + 1):
                clauses.append([-x for x in T])
            for T in itertools.combinations(ys, len(ys) - r + 1):
                clauses.append(list(T))
    return {"nvar": nvar, "clauses": clauses, "xors": xors, "cells": ncell, "dim": dim}


def dimacs_sha(F):
    h = hashlib.sha256()
    h.update(("p cnf %d %d\n" % (F["nvar"], len(F["clauses"]) + len(F["xors"]))).encode())
    for cl in F["clauses"]:
        h.update((" ".join(map(str, cl)) + " 0\n").encode())
    for vs, rhs in F["xors"]:
        lits = list(vs)
        if not rhs:
            lits[0] = -lits[0]
        h.update(("x" + " ".join(map(str, lits)) + " 0\n").encode())
    return h.hexdigest()


def work(args):
    des, blk, L, tlimit, host = args
    from pycryptosat import Solver
    import pycryptosat
    t0 = time.time()
    res = {"design": des["name"], "mode": "bal:Z2-firstrows", "solver": "cryptominisat",
           "solver_version": getattr(pycryptosat, "__version__", "?"), "root": blk[0][0], "rows_used": L + 1,
           "row_order": blk[0][:L + 1], "host": host, "proof": "none", "time_limit": tlimit}
    try:
        F = build(des, blk, L, des["lam"])
        res.update({"vars": F["nvar"], "clauses": len(F["clauses"]), "xors": len(F["xors"]), "cells": F["cells"],
                    "restricted_dimension": F["dim"], "cnf_sha256": dimacs_sha(F)})
        s = Solver(threads=1, time_limit=tlimit)
        for cl in F["clauses"]:
            s.add_clause(cl)
        for vs, rhs in F["xors"]:
            s.add_xor_clause(vs, rhs)
        sat, sol = s.solve()
        res["verdict"] = {True: "SAT-ON-FIRST-ROWS", False: "UNSAT"}.get(sat, "UNKNOWN")
    except Exception as exc:
        res["verdict"] = "ERROR"
        res["error"] = repr(exc)
    res["seconds"] = round(time.time() - t0, 2)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("designs")
    ap.add_argument("input")
    ap.add_argument("status")
    ap.add_argument("out")
    ap.add_argument("--time", type=int, default=600)
    ap.add_argument("--par", type=int, default=1)
    ap.add_argument("--only", default="")
    ap.add_argument("--extra", type=int, default=0)
    ap.add_argument("--host", default="")
    a = ap.parse_args()
    try:
        import pycryptosat  # noqa: F401
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "pycryptosat"])
    des = {}
    for l in open(a.designs):
        if l.strip():
            d = json.loads(l)
            des[d["name"]] = d
    blocks = parse_blocks(a.input)
    level = {}
    for l in open(a.status):
        if not l.strip():
            continue
        r = json.loads(l)
        if not r.get("complete") or r.get("solutions"):
            continue
        b = blocks.get(r["design"])
        if b is None or r.get("order") != b[0]:
            continue
        surv = list(map(int, r["surv"].split(",")))
        level[r["design"]] = next(p for p in range(V) if surv[p] == 0)
    keep = set(a.only.split(",")) if a.only else None
    tasks = []
    for name in sorted(blocks):
        if keep and name not in keep:
            continue
        if name not in level:
            continue
        L = min(V - 1, level[name] + a.extra)
        tasks.append((des[name], blocks[name], L, a.time, a.host))
    print("subinstance: %d designs, time limit %d s" % (len(tasks), a.time), flush=True)
    counts = {}
    with mp.get_context("fork").Pool(a.par, maxtasksperchild=1) as pool, open(a.out, "a") as out:
        for res in pool.imap_unordered(work, tasks):
            out.write(json.dumps(res) + "\n")
            out.flush()
            counts[res["verdict"]] = counts.get(res["verdict"], 0) + 1
            print("RESULT " + json.dumps(res), flush=True)
    print("subinstance DONE", counts, flush=True)


if __name__ == "__main__":
    main()
