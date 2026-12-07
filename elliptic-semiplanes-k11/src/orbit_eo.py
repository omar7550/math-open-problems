#!/usr/bin/env python3
"""Symmetric configurations n_k with a group G (order m) acting semiregularly with b point
and b line orbits and a fixed orbit matrix A: full-equivalence encoding with cube-and-conquer
on the base block S_00.

Conventions: point (i,x), line (j,y), incident iff x^-1 y in S_ij,
|S_ij| = A_ij.  Two points share at most one line iff for all i <= i' and d in G the number
of (j, s, t), s in S_ij, t in S_i'j, s t^-1 = d, is at most one (d != e if i = i').

Encoding features:
  - product variables are full equivalences p <-> (x and y);
  - if sum_j A_ij A_i'j = m (i != i') every d occurs exactly once: an at-least-one clause
    is added;
  - no Aut(G) clause.  Instead S_00 is fixed, cube by cube, to one representative of every
    class of A_00-subsets containing e with pairwise distinct quotients s t^-1, under
    S ~ phi(s^-1 S), phi in Aut(G), s in S (this is the action of S -> a^-1 phi(S) b on
    the sets containing e).  The gauge e in S_i0, e in S_0j stays available because the
    multipliers a_i (i >= 1) and b_j (j >= 1) are still free.

usage: orbit_eo.py GROUP B K A_JSON OUT_JSONL [--time T] [--jobs J] [--nocube] [--name NAME]
                   [--solver kissat|cadical] [--limit N] [--skip-done]
"""
import argparse
import itertools
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from groups import parse  # noqa: E402


def automorphisms(G):
    n, mul, e = G.n, G.mul, G.e
    order = [G.order(x) for x in range(n)]

    def closure(gens):
        seen, frontier = {e}, [e]
        while frontier:
            nf = []
            for x in frontier:
                for g in gens:
                    y = mul[x][g]
                    if y not in seen:
                        seen.add(y)
                        nf.append(y)
            frontier = nf
        return seen
    gens, H = [], {e}
    for x in sorted(range(n), key=lambda z: -order[z]):
        if x not in H:
            gens.append(x)
            H = closure(gens)
            if len(H) == n:
                break
    parent, bfs = {e: None}, [e]
    for x in bfs:
        for gi, g in enumerate(gens):
            y = mul[x][g]
            if y not in parent:
                parent[y] = (x, gi)
                bfs.append(y)
    cands = [[y for y in range(n) if order[y] == order[g]] for g in gens]
    auts = []
    for imgs in itertools.product(*cands):
        phi = [None] * n
        phi[e] = e
        for x in bfs[1:]:
            px, gi = parent[x]
            phi[x] = mul[phi[px]][imgs[gi]]
        if len(set(phi)) != n:
            continue
        if all(phi[mul[x][g]] == mul[phi[x]][imgs[gi]] for x in range(n) for gi, g in enumerate(gens)):
            auts.append(phi)
    return auts


def s00_representatives(G, size):
    n, mul, inv, e = G.n, G.mul, G.inv, G.e
    auts = automorphisms(G)

    def valid(S):
        seen = set()
        for s in S:
            for t in S:
                if s != t:
                    d = mul[s][inv[t]]
                    if d in seen:
                        return False
                    seen.add(d)
        return True
    others = [g for g in range(n) if g != e]
    visited, reps, nvalid = set(), [], 0
    for comb in itertools.combinations(others, size - 1):
        S = tuple(sorted((e,) + comb))
        if not valid(S):
            continue
        nvalid += 1
        if S in visited:
            continue
        orb = set()
        for s in S:
            T = [mul[inv[s]][x] for x in S]
            for phi in auts:
                orb.add(tuple(sorted(phi[x] for x in T)))
        assert S in orb
        visited |= orb
        reps.append((S, len(orb)))
    assert sum(c for _, c in reps) == nvalid, (sum(c for _, c in reps), nvalid)
    return reps, nvalid, len(auts)


def encode(G, b, A):
    n, mul, inv, e = G.n, G.mul, G.inv, G.e
    nv = [0]
    cl = []

    def var():
        nv[0] += 1
        return nv[0]

    def amo(ls):
        if len(ls) <= 6:
            for i in range(len(ls)):
                for j in range(i + 1, len(ls)):
                    cl.append([-ls[i], -ls[j]])
            return
        r = [var() for _ in range(len(ls) - 1)]
        for t in range(len(ls)):
            if t < len(ls) - 1:
                cl.append([-ls[t], r[t]])
            if t > 0:
                cl.append([-ls[t], -r[t - 1]])
                if t < len(ls) - 1:
                    cl.append([-r[t - 1], r[t]])

    def exactly(xs, kk):
        prev = None
        for x in xs:
            cur = [var() for _ in range(kk + 1)]
            for j in range(kk + 1):
                if prev is None:
                    if j == 0:
                        cl.append([-x, cur[0]])
                        cl.append([x, -cur[0]])
                    else:
                        cl.append([-cur[j]])
                else:
                    cl.append([-prev[j], cur[j]])
                    if j == 0:
                        cl.append([-x, cur[0]])
                        cl.append([-cur[0], prev[0], x])
                    else:
                        cl.append([-x, -prev[j - 1], cur[j]])
                        cl.append([-cur[j], prev[j], x])
                        cl.append([-cur[j], prev[j], prev[j - 1]])
            prev = cur
        cl.append([prev[kk - 1]])
        cl.append([-prev[kk]])

    def conj(u, w):
        z = var()
        cl.append([-u, -w, z])
        cl.append([-z, u])
        cl.append([-z, w])
        return z

    X = {}
    for i in range(b):
        for j in range(b):
            if A[i][j] > 0:
                for g in range(n):
                    X[i, j, g] = var()
                exactly([X[i, j, g] for g in range(n)], A[i][j])
    assert A[0][0] > 0
    cl.append([X[0, 0, e]])
    for i in range(1, b):
        if A[i][0] > 0:
            cl.append([X[i, 0, e]])
    for j in range(1, b):
        if A[0][j] > 0:
            cl.append([X[0, j, e]])
    for i in range(b):
        for i2 in range(i, b):
            js = [j for j in range(b) if A[i][j] > 0 and A[i2][j] > 0]
            if not js:
                continue
            if i < i2:
                full = sum(A[i][j] * A[i2][j] for j in range(b)) == n
                for d in range(n):
                    di = inv[d]
                    terms = [conj(X[i, j, s], X[i2, j, mul[di][s]]) for j in js for s in range(n)]
                    amo(terms)
                    if full:
                        cl.append(terms)
            else:
                done = set()
                for d in range(n):
                    if d == e or d in done:
                        continue
                    di = inv[d]
                    done.add(d)
                    done.add(di)
                    if di == d:
                        for j in js:
                            for s in range(n):
                                t = mul[d][s]
                                if s < t:
                                    cl.append([-X[i, j, s], -X[i, j, t]])
                    else:
                        terms = [conj(X[i, j, s], X[i, j, mul[di][s]]) for j in js for s in range(n)]
                        amo(terms)
    return nv[0], cl, X


def build_edges(S, G, b):
    m, mul = G.n, G.mul
    N = b * m
    edges = []
    for (i, j), vals in S.items():
        for x in range(m):
            for s in vals:
                edges.append((i * m + x, N + j * m + mul[x][s]))
    return 2 * N, sorted(edges)


def check(nv, edges, k):
    adj = [set() for _ in range(nv)]
    for u, w in edges:
        if w in adj[u]:
            return False, "repeated edge"
        adj[u].add(w)
        adj[w].add(u)
    if any(len(a) != k for a in adj):
        return False, "not regular"
    for u in range(nv):
        seen = set()
        for w in adj[u]:
            for x in adj[w]:
                if x != u:
                    if x in seen:
                        return False, "4-cycle"
                    seen.add(x)
    return True, "ok: %d vertices, %d-regular, no cycle of length < 6" % (nv, k)


_CACHE = {}


def one(task):
    spec, b, k, A, cube, idx, a = task
    key = (spec, b, json.dumps(A))
    if key not in _CACHE:
        G = parse(spec)
        _CACHE[key] = (G,) + encode(G, b, A)
    G, nv, cl, X = _CACHE[key]
    units = []
    if cube is not None:
        cs = set(cube)
        units = [[X[0, 0, g]] if g in cs else [-X[0, 0, g]] for g in range(G.n)]
    path = os.path.join(ROOT, "cnf", "%s_c%s.cnf" % (a["name"], "all" if idx is None else idx))
    with open(path, "w") as f:
        f.write("p cnf %d %d\n" % (nv, len(cl) + len(units)))
        f.write("".join(" ".join(map(str, c)) + " 0\n" for c in cl))
        f.write("".join(" ".join(map(str, c)) + " 0\n" for c in units))
    if a["solver"] == "kissat":
        cmd = ["kissat", "-q", "--time=%d" % a["time"], path]
    else:
        cmd = ["cadical", "-q", "-t", str(a["time"]), path]
    proof = path[:-4] + ".drat" if a.get("proof") else None
    if proof:
        cmd.append(proof)
    t0 = time.time()
    pr = subprocess.run(cmd, capture_output=True, text=True)
    rec = {"instance": a["name"], "group": spec, "b": b, "k": k, "A": A, "cube": idx, "S00": list(cube) if cube else None,
           "solver": a["solver"], "verdict": {10: "SAT", 20: "UNSAT"}.get(pr.returncode, "UNKNOWN"),
           "seconds": round(time.time() - t0, 2), "vars": nv, "clauses": len(cl) + len(units), "proof": "none"}
    if rec["verdict"] == "SAT":
        true = set()
        for line in pr.stdout.splitlines():
            if line.startswith("v "):
                true.update(int(z) for z in line[2:].split() if int(z) > 0)
        S = {}
        for (i, j, g), v in X.items():
            if v in true:
                S.setdefault((i, j), []).append(g)
        V, edges = build_edges(S, G, b)
        ok, msg = check(V, edges, k)
        os.makedirs(os.path.join(ROOT, "witness"), exist_ok=True)
        ep = os.path.join(ROOT, "witness", "%s_c%s.edges" % (a["name"], idx))
        with open(ep, "w") as f:
            f.write("%d %d\n" % (V, len(edges)))
            f.write("".join("%d %d\n" % e for e in edges))
        with open(ep[:-6] + ".S.json", "w") as f:
            json.dump({"group": spec, "b": b, "k": k, "S": {"%d,%d" % ij: sorted(v) for ij, v in S.items()}}, f)
        rec.update(witness_ok=ok, witness_msg=msg)
        vg = os.path.join(HERE, "verify_graph.py")
        if os.path.exists(vg):
            q = subprocess.run([sys.executable, vg, ep, str(k), str(V)], capture_output=True, text=True)
            rec["verify_graph"] = (q.stdout.strip().splitlines() or ["?"])[-1][:160]
    if proof:
        if rec["verdict"] == "UNSAT":
            t1 = time.time()
            q = subprocess.run(["drat-trim", path, proof, "-t", "20000"], capture_output=True, text=True)
            rec["proof"] = "drat-verified" if "s VERIFIED" in q.stdout else "drat-failed"
            rec["proof_bytes"] = os.path.getsize(proof)
            rec["drat_s"] = round(time.time() - t1, 2)
        if os.path.exists(proof):
            os.remove(proof)
    if not a["keep_cnf"]:
        os.remove(path)
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("group")
    ap.add_argument("b", type=int)
    ap.add_argument("k", type=int)
    ap.add_argument("A")
    ap.add_argument("out")
    ap.add_argument("--time", type=int, default=600)
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--nocube", action="store_true")
    ap.add_argument("--name", default=None)
    ap.add_argument("--solver", default="kissat")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--keep-cnf", action="store_true")
    ap.add_argument("--skip-done", action="store_true")
    ap.add_argument("--stop-on-sat", action="store_true")
    ap.add_argument("--proof", action="store_true", help="kissat DRAT proof checked by drat-trim for every UNSAT cube")
    a = ap.parse_args()
    A = json.loads(a.A)
    args = vars(a)
    args["name"] = a.name or "%s_b%d_%s" % (a.group, a.b, "".join(str(x) for r in A for x in r))
    os.makedirs(os.path.join(ROOT, "cnf"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "logs"), exist_ok=True)
    try:
        os.setpgrp()
    except Exception:
        pass
    with open(os.path.join(ROOT, "logs", "pids.txt"), "a") as f:
        f.write("%s pid=%d pgid=%d orbit_eo %s\n" % (time.strftime("%H:%M:%S"), os.getpid(), os.getpgrp(), " ".join(sys.argv[1:])))
    G = parse(a.group)
    G.check()
    if a.nocube:
        tasks = [(a.group, a.b, a.k, A, None, None, args)]
        print("%s: single instance (no cubes)" % args["name"], flush=True)
    else:
        t0 = time.time()
        reps, nvalid, naut = s00_representatives(G, A[0][0])
        print("%s: |Aut(G)| = %d, %d valid S_00 containing e, %d classes (%.0fs)" % (args["name"], naut, nvalid, len(reps), time.time() - t0), flush=True)
        tasks = [(a.group, a.b, a.k, A, list(S), idx, args) for idx, (S, _) in enumerate(reps)]
        if a.limit:
            tasks = tasks[:a.limit]
    done = set()
    if a.skip_done and os.path.exists(a.out):
        for line in open(a.out):
            r = json.loads(line)
            if r["instance"] == args["name"] and r["solver"] == a.solver and r["verdict"] != "UNKNOWN" and (not a.proof or r.get("proof") == "drat-verified"):
                done.add(r["cube"])
    tasks = [t for t in tasks if t[5] not in done]
    t0 = time.time()
    tally = {}
    with ProcessPoolExecutor(max_workers=a.jobs) as ex, open(a.out, "a") as f:
        futs = [ex.submit(one, t) for t in tasks]
        for nn, fu in enumerate(as_completed(futs), 1):
            r = fu.result()
            f.write(json.dumps(r) + "\n")
            f.flush()
            tally[r["verdict"]] = tally.get(r["verdict"], 0) + 1
            print("[%d/%d %.0fs] %s cube %s %s %.1fs %s %s" % (nn, len(tasks), time.time() - t0, r["instance"], r["cube"], r["verdict"],
                                                            r["seconds"], r.get("proof", ""), r.get("witness_msg", "") + " " + r.get("verify_graph", "")), flush=True)
            if r["verdict"] == "SAT" and a.stop_on_sat:
                for x in futs:
                    x.cancel()
                break
    print("done", args["name"], tally, "wall %.0fs" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
