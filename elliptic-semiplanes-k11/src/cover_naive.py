#!/usr/bin/env python3
"""Second, independent formulation of the cover problem (no code shared with cover_sat.py).

Variables: e[i][c][a][x] = "point (i,a) is on block (c,x)" for every incidence (i,c) of the
base design.  Clauses:
  - every 5x5 (m x m) slab is a permutation matrix;
  - no quadrilateral: for points i < j, common blocks c < d and all a, b, x, y
        not( e[i][c][a][x] and e[j][c][b][x] and e[i][d][a][y] and e[j][d][b][y] ).
No auxiliary variables.  Gauge: identity voltages on a spanning tree of the incidence graph,
depth-first from point 0 (--tree dfs) or breadth-first from the last point (--tree bfs);
cover_sat.py uses a breadth-first tree from point 0.  No other symmetry breaking.  With
--nogauge the tree is not used at all.

With --strong the quadrilateral clauses are replaced by pair variables: for points i < j,
a common block c and a, b a variable w equivalent to "(i,a) and (j,b) lie on a common block
over c"; at most one c per (i, j, a, b), and at least one when i and j have m common blocks
(25 coincidences fall into 25 cells).  The pure quadrilateral form hides this counting step
from the solver and is much slower.  Same gauge, no other symmetry breaking.

usage: cover_naive.py DESIGNS_JSONL OUT_JSONL --m M --k K [--ids ..] [--idfile F] [--time T]
                      [--jobs J] [--solver kissat|cadical] [--nogauge] [--count LIMIT] [--strong]
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor, as_completed


def dfs_tree(M):
    v = len(M)
    seen = {("p", 0)}
    tree = []
    stack = [("p", 0)]
    while stack:
        kind, u = stack[-1]
        nxt = None
        if kind == "p":
            for c in range(v - 1, -1, -1):
                if M[u][c] and ("b", c) not in seen:
                    nxt = ("b", c)
                    tree.append((u, c))
                    break
        else:
            for i in range(v - 1, -1, -1):
                if M[i][u] and ("p", i) not in seen:
                    nxt = ("p", i)
                    tree.append((i, u))
                    break
        if nxt is None:
            stack.pop()
        else:
            seen.add(nxt)
            stack.append(nxt)
    assert len(tree) == 2 * v - 1
    return tree


def bfs_tree_from_last(M):
    """Breadth-first spanning tree rooted at the last point (cover_sat.py roots its tree at
    point 0, so the two gauges fix different voltages)."""
    v = len(M)
    root = v - 1
    seen_p, seen_b = {root}, set()
    layer = [("p", root)]
    tree = []
    while layer:
        nxt = []
        for kind, u in layer:
            if kind == "p":
                for c in range(v - 1, -1, -1):
                    if M[u][c] and c not in seen_b:
                        seen_b.add(c)
                        tree.append((u, c))
                        nxt.append(("b", c))
            else:
                for i in range(v - 1, -1, -1):
                    if M[i][u] and i not in seen_p:
                        seen_p.add(i)
                        tree.append((i, u))
                        nxt.append(("p", i))
        layer = nxt
    assert len(tree) == 2 * v - 1
    return tree


def build(M, m, gauge=True, strong=False, tree="dfs"):
    v = len(M)
    nvar = 0
    e = {}
    for i in range(v):
        for c in range(v):
            if M[i][c]:
                e[(i, c)] = [[0] * m for _ in range(m)]
                for a in range(m):
                    for x in range(m):
                        nvar += 1
                        e[(i, c)][a][x] = nvar
    cl = []
    for key, S in e.items():
        for a in range(m):
            cl.append([S[a][x] for x in range(m)])
            for x in range(m):
                for y in range(x + 1, m):
                    cl.append([-S[a][x], -S[a][y]])
        for x in range(m):
            cl.append([S[a][x] for a in range(m)])
            for a in range(m):
                for b in range(a + 1, m):
                    cl.append([-S[a][x], -S[b][x]])
    if gauge:
        for key in (dfs_tree(M) if tree == "dfs" else bfs_tree_from_last(M)):
            for a in range(m):
                cl.append([e[key][a][a]])
    for i in range(v):
        for j in range(i + 1, v):
            com = [c for c in range(v) if M[i][c] and M[j][c]]
            if strong:
                W = []
                for c in com:
                    Eic, Ejc = e[(i, c)], e[(j, c)]
                    layer = [[0] * m for _ in range(m)]
                    for a in range(m):
                        for b in range(m):
                            nvar += 1
                            w = nvar
                            layer[a][b] = w
                            for x in range(m):
                                cl.append([-Eic[a][x], -Ejc[b][x], w])
                                cl.append([-w, -Eic[a][x], Ejc[b][x]])
                                cl.append([-w, -Ejc[b][x], Eic[a][x]])
                    W.append(layer)
                for layer in W:  # redundant: every layer is a permutation matrix
                    for a in range(m):
                        cl.append([layer[a][b] for b in range(m)])
                        cl.append([layer[b][a] for b in range(m)])
                        for b in range(m):
                            for b2 in range(b + 1, m):
                                cl.append([-layer[a][b], -layer[a][b2]])
                                cl.append([-layer[b][a], -layer[b2][a]])
                for a in range(m):
                    for b in range(m):
                        cell = [layer[a][b] for layer in W]
                        for s in range(len(cell)):
                            for t in range(s + 1, len(cell)):
                                cl.append([-cell[s], -cell[t]])
                        if len(com) == m:
                            cl.append(cell)
                continue
            for s in range(len(com)):
                for t in range(s + 1, len(com)):
                    c, d = com[s], com[t]
                    Eic, Ejc, Eid, Ejd = e[(i, c)], e[(j, c)], e[(i, d)], e[(j, d)]
                    for a in range(m):
                        for b in range(m):
                            for x in range(m):
                                p, q = -Eic[a][x], -Ejc[b][x]
                                for y in range(m):
                                    cl.append([p, q, -Eid[a][y], -Ejd[b][y]])
    return nvar, cl, e


def write(path, nvar, cl):
    with open(path, "w") as f:
        f.write("p cnf %d %d\n" % (nvar, len(cl)))
        f.write("".join(" ".join(map(str, c)) + " 0\n" for c in cl))


def solve(solver, path, tlim):
    if solver == "kissat":
        cmd = ["kissat", "-q", "--time=%d" % tlim, path]
    else:
        cmd = ["cadical", "-q", "-t", str(tlim), path]
    p = subprocess.run(cmd, capture_output=True, text=True)
    true = set()
    if p.returncode == 10:
        for line in p.stdout.splitlines():
            if line.startswith("v "):
                true.update(int(z) for z in line[2:].split() if int(z) > 0)
    return {10: "SAT", 20: "UNSAT"}.get(p.returncode, "UNKNOWN"), true


def quad_free(M, m, k, e, true):
    """Check the model directly on the derived graph."""
    v = len(M)
    nbr = {}
    for (i, c), S in e.items():
        for a in range(m):
            xs = [x for x in range(m) if S[a][x] in true]
            if len(xs) != 1:
                return False
            nbr.setdefault((i, a), []).append((c, xs[0]))
    pts = sorted(nbr)
    if len(pts) != m * v or any(len(nbr[p]) != k for p in pts):
        return False
    for s in range(len(pts)):
        A = set(nbr[pts[s]])
        for t in range(s + 1, len(pts)):
            if len(A.intersection(nbr[pts[t]])) > 1:
                return False
    deg = {}
    for p in pts:
        for b in nbr[p]:
            deg[b] = deg.get(b, 0) + 1
    return len(deg) == m * v and all(d == k for d in deg.values())


def one(task):
    d, a = task
    M = [[int(ch) for ch in r] for r in d["rows"]]
    t0 = time.time()
    nvar, cl, e = build(M, a["m"], gauge=not a["nogauge"], strong=a["strong"], tree=a["tree"])
    fd, path = tempfile.mkstemp(suffix=".cnf", prefix="naive_%s_" % d["id"], dir=a["tmp"])
    os.close(fd)
    rec = {"design": d["id"], "aut": d.get("aut"), "stage": a["tag"], "m": a["m"], "solver": a["solver"],
           "vars": nvar, "clauses": len(cl), "proof": "none"}
    try:
        if a["count"]:
            n, valid = 0, True
            while n < a["count"]:
                write(path, nvar, cl)
                ver, true = solve(a["solver"], path, a["time"])
                if ver != "SAT":
                    break
                n += 1
                valid = valid and quad_free(M, a["m"], a["k"], e, true)
                cl.append([-z for z in sorted(true) if z <= nvar])
            rec.update(verdict="COUNT_COMPLETE" if ver == "UNSAT" else ("COUNT_CAPPED" if ver == "SAT" else "UNKNOWN"),
                       models=n, all_models_valid=valid)
        else:
            write(path, nvar, cl)
            t1 = time.time()
            ver, true = solve(a["solver"], path, a["time"])
            rec.update(verdict=ver, encode_s=round(t1 - t0, 2))
            if ver == "SAT":
                rec["model_valid"] = quad_free(M, a["m"], a["k"], e, true)
        rec["seconds"] = round(time.time() - t0, 2)
    finally:
        os.remove(path)
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("designs")
    ap.add_argument("out")
    ap.add_argument("--m", type=int, default=5)
    ap.add_argument("--k", type=int, default=11)
    ap.add_argument("--ids", default=None)
    ap.add_argument("--idfile", default=None)
    ap.add_argument("--time", type=int, default=600)
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--solver", default="kissat")
    ap.add_argument("--nogauge", action="store_true")
    ap.add_argument("--count", type=int, default=0)
    ap.add_argument("--tag", default="naive")
    ap.add_argument("--strong", action="store_true")
    ap.add_argument("--tree", default="dfs", choices=["dfs", "bfs"], help="spanning tree of the gauge")
    ap.add_argument("--stride", type=int, default=0, help="process designs in the order i*stride mod N (spread partial runs)")
    a = ap.parse_args()
    args = vars(a)
    here = os.path.dirname(os.path.abspath(__file__))
    args["tmp"] = os.path.join(os.path.dirname(here), "cnf")
    os.makedirs(args["tmp"], exist_ok=True)
    try:
        os.setpgrp()
    except Exception:
        pass
    with open(os.path.join(os.path.dirname(here), "logs", "pids.txt"), "a") as f:
        f.write("%s pid=%d pgid=%d naive %s\n" % (time.strftime("%H:%M:%S"), os.getpid(), os.getpgrp(), " ".join(sys.argv[1:])))
    designs = [json.loads(l) for l in open(a.designs) if l.strip()]
    want = None
    if a.ids:
        want = set(a.ids.split(","))
    if a.idfile:
        want = set(open(a.idfile).read().split())
    if want is not None:
        designs = [d for d in designs if d["id"] in want]
    if a.stride:
        designs = [designs[(i * a.stride) % len(designs)] for i in range(len(designs))]
        assert len({d["id"] for d in designs}) == len(designs)
    t0 = time.time()
    tally = {}
    with ProcessPoolExecutor(max_workers=a.jobs) as ex, open(a.out, "a") as f:
        futs = [ex.submit(one, (d, args)) for d in designs]
        for n, fu in enumerate(as_completed(futs), 1):
            r = fu.result()
            f.write(json.dumps(r) + "\n")
            f.flush()
            tally[r["verdict"]] = tally.get(r["verdict"], 0) + 1
            print("[%d/%d %.0fs] %s %s %s %.1fs %s" % (n, len(designs), time.time() - t0, r["design"], r["stage"], r["verdict"],
                                                    r["seconds"], {k: r[k] for k in ("models", "all_models_valid", "model_valid") if k in r}), flush=True)
    print("done", tally, "wall %.0fs" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
