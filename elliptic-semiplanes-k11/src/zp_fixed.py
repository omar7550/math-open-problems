#!/usr/bin/env python3
"""Configurations n_k, k = p prime, n = p(p-1) + m with m = (p-1)/2, admitting an
automorphism h of order p with exactly m fixed points.
p = 11: an automorphism of order 11 with exactly 5 fixed points of a 115_11.
p = 7: order 7 with 3 fixed points on 45 points (positive control, Baker's 45_7).
This contains the case "Z_{pm} with orbits pm, pm, m" of zpm_action.py.

Forced structure (proof in the report).  H = <h> has m fixed points f_i, m fixed lines,
2m regular point orbits O_j and 2m regular line orbits.  Each fixed line is one point orbit
(O_0 .. O_{m-1}, "type P1"; the others O_m .. O_{2m-1} are "type P2").  The p lines through
f_i form one line orbit Lam_i and each of them has exactly one point in every O_j.  The
other m line orbits M_c have, on every line, exactly one point in every P1 orbit and
m + 1 points in the P2 orbits, b_cj of them in O_j (B = (b_cj) has row and column sums m+1).
Unknowns: s_ij in Z_p (the point of O_j on the base line of Lam_i), t_cj in Z_p (j in P1),
subsets T_cj of Z_p (j in P2).  Two points (O_j, x), (O_j', x + d) share a line of an orbit X
iff d = u' - u with u, u' on the base line of X in O_j, O_j'.  Conditions: for every pair of
orbits and every d at most one such (X, u, u'); exactly one for a P1 and a P2 orbit.

Normalisation: s_0j = 0 for all j, s_i0 = 0, t_c0 = 0 (relabelling of orbits), s_11 = 1
(multiplier; s_11 != 0 is forced), and orbits sorted: s_i1 increasing in i >= 1 (Lam),
t_c1 increasing in c (M), s_1j increasing in j within P1 (j >= 1) and within P2.  The
values compared are pairwise distinct in every solution, so the sorting is no restriction.

usage: zp_fixed.py P OUT_PREFIX [--time T] [--solver kissat|cadical] [--proof] [--nosort]
"""
import argparse
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def encode(p, sort=True):
    m = (p - 1) // 2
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

    def onehot():
        xs = [var() for _ in range(p)]
        cl.append(list(xs))
        for a in range(p):
            for b in range(a + 1, p):
                cl.append([-xs[a], -xs[b]])
        return xs

    P1, P2 = range(m), range(m, 2 * m)
    # U[X][j][g]: point (O_j, g) lies on the base line of line orbit X; X = 0..m-1 Lam, m..2m-1 M
    U = [[None] * (2 * m) for _ in range(2 * m)]
    for i in range(m):
        for j in range(2 * m):
            U[i][j] = onehot()
    for c in range(m):
        for j in P1:
            U[m + c][j] = onehot()
        for j in P2:
            U[m + c][j] = [var() for _ in range(p)]
    for c in range(m):
        exactly([U[m + c][j][g] for j in P2 for g in range(p)], m + 1)
    for j in P2:
        exactly([U[m + c][j][g] for c in range(m) for g in range(p)], m + 1)
    # pairs of points in the same P2 orbit
    for j in P2:
        for d in range(1, (p - 1) // 2 + 1):
            ev = [conj(U[m + c][j][u], U[m + c][j][(u + d) % p]) for c in range(m) for u in range(p)]
            amo(ev)
    # pairs of points in different orbits
    for j in range(2 * m):
        for j2 in range(j + 1, 2 * m):
            full = (j in P1) and (j2 in P2)
            for d in range(p):
                ev = [conj(U[X][j][u], U[X][j2][(u + d) % p]) for X in range(2 * m) for u in range(p)]
                amo(ev)
                if full:
                    cl.append(ev)
    # normalisation
    for j in range(2 * m):
        cl.append([U[0][j][0]])
    for i in range(1, m):
        cl.append([U[i][0][0]])
    for c in range(m):
        cl.append([U[m + c][0][0]])
    cl.append([U[1][1][1]])
    if sort:
        def less(A, B):  # value of one-hot A < value of one-hot B
            for a in range(p):
                for b in range(a + 1):
                    cl.append([-A[a], -B[b]])
        for i in range(1, m - 1):
            less(U[i][1], U[i + 1][1])
        for c in range(m - 1):
            less(U[m + c][1], U[m + c + 1][1])
        for j in range(1, m - 1):
            less(U[1][j], U[1][j + 1])
        for j in range(m, 2 * m - 1):
            less(U[1][j], U[1][j + 1])
    return nv[0], cl, U, m


def build_graph(p, m, sets):
    N = 2 * m * p + m
    edges = []
    for X in range(2 * m):
        for h in range(p):
            line = N + X * p + h
            if X < m:
                edges.append((2 * m * p + X, line))
            for j in range(2 * m):
                for u in sets[X][j]:
                    edges.append((j * p + (u + h) % p, line))
    for j in range(m):
        for g in range(p):
            edges.append((j * p + g, N + 2 * m * p + j))
    return 2 * N, edges


def check(nv, edges, k):
    adj = [set() for _ in range(nv)]
    for u, w in edges:
        if w in adj[u]:
            return False, "repeated edge"
        adj[u].add(w)
        adj[w].add(u)
    if any(len(a) != k for a in adj):
        return False, "degrees %s" % sorted({len(a) for a in adj})
    for u in range(nv):
        seen = set()
        for w in adj[u]:
            for x in adj[w]:
                if x != u:
                    if x in seen:
                        return False, "4-cycle at %d" % u
                    seen.add(x)
    return True, "ok: %d vertices, %d-regular, no cycle of length < 6" % (nv, k)


def cube_list(p):
    """All possible base lines of Lam_1 in normal form: the values s_1j are pairwise distinct,
    s_10 = 0, s_11 = 1, increasing on the P1 orbits j = 2..m-1 and on the P2 orbits.  So one
    value w in 2..p-1 is missing and m - 2 of the others go to P1."""
    import itertools
    m = (p - 1) // 2
    out = []
    for w in range(2, p):
        rest = [x for x in range(2, p) if x != w]
        for comb in itertools.combinations(rest, m - 2):
            p2 = [x for x in rest if x not in comb]
            out.append([0, 1] + list(comb) + p2)
    return out


def run_cube(task):
    p, idx, row, a = task
    nv, cl, U, m = encode(p, sort=True)
    units = [[U[1][j][row[j]]] for j in range(2 * m)]
    base = "%s.cube%04d" % (a["prefix"], idx)
    cnf = base + ".cnf"
    with open(cnf, "w") as f:
        f.write("p cnf %d %d\n" % (nv, len(cl) + len(units)))
        f.write("".join(" ".join(map(str, c)) + " 0\n" for c in cl + units))
    cmd = ["kissat", "-q", "--time=%d" % a["time"], cnf] if a["solver"] == "kissat" else ["cadical", "-q", "-t", str(a["time"]), cnf]
    proof = base + ".drat" if a["proof"] else None
    if proof:
        cmd.append(proof)
    t0 = time.time()
    pr = subprocess.run(cmd, capture_output=True, text=True)
    rec = {"instance": "order%d_fixed%d_n%d" % (p, m, p * (p - 1) + m), "cube": idx, "lam1": row, "solver": a["solver"],
           "verdict": {10: "SAT", 20: "UNSAT"}.get(pr.returncode, "UNKNOWN"), "seconds": round(time.time() - t0, 2),
           "vars": nv, "clauses": len(cl) + len(units), "proof": "none"}
    if rec["verdict"] == "SAT":
        true = set()
        for line in pr.stdout.splitlines():
            if line.startswith("v "):
                true.update(int(z) for z in line[2:].split() if int(z) > 0)
        sets = [[[g for g in range(p) if U[X][j][g] in true] for j in range(2 * m)] for X in range(2 * m)]
        V, edges = build_graph(p, m, sets)
        ok, msg = check(V, edges, p)
        rec.update(sets=sets, witness_ok=ok, witness_msg=msg)
        ep = base + ".edges"
        with open(ep, "w") as f:
            f.write("%d %d\n" % (V, len(edges)))
            f.write("".join("%d %d\n" % e for e in edges))
        vg = os.path.join(HERE, "verify_graph.py")
        if os.path.exists(vg):
            q = subprocess.run([sys.executable, vg, ep, str(p), str(V)], capture_output=True, text=True)
            rec["verify_graph"] = (q.stdout.strip().splitlines() or ["?"])[-1][:160]
    if proof:
        if rec["verdict"] == "UNSAT":
            q = subprocess.run(["drat-trim", cnf, proof, "-t", "20000"], capture_output=True, text=True)
            rec["proof"] = "drat-verified" if "s VERIFIED" in q.stdout else "drat-failed"
            rec["proof_bytes"] = os.path.getsize(proof)
        if os.path.exists(proof):
            os.remove(proof)
    os.remove(cnf)
    return rec


def main_cubes(a):
    from concurrent.futures import ProcessPoolExecutor, as_completed
    cubes = cube_list(a.p)
    out = a.prefix + ".cubes.jsonl"
    done = set()
    if os.path.exists(out):
        for line in open(out):
            r = json.loads(line)
            if r["solver"] == a.solver and r["verdict"] != "UNKNOWN" and (not a.proof or r.get("proof") == "drat-verified" or r["verdict"] == "SAT"):
                done.add(r["cube"])
    args = vars(a)
    tasks = [(a.p, idx, row, args) for idx, row in enumerate(cubes) if idx not in done]
    if a.stride:
        tasks = [tasks[(i * a.stride) % len(tasks)] for i in range(len(tasks))]
    print("order %d: %d cubes, %d to run" % (a.p, len(cubes), len(tasks)), flush=True)
    t0 = time.time()
    tally = {}
    with ProcessPoolExecutor(max_workers=a.jobs) as ex, open(out, "a") as f:
        futs = [ex.submit(run_cube, t) for t in tasks]
        for n, fu in enumerate(as_completed(futs), 1):
            r = fu.result()
            f.write(json.dumps(r) + "\n")
            f.flush()
            tally[r["verdict"]] = tally.get(r["verdict"], 0) + 1
            print("[%d/%d %.0fs] cube %d %s %s %.1fs %s %s" % (n, len(tasks), time.time() - t0, r["cube"], r["lam1"], r["verdict"], r["seconds"],
                                                           r["proof"], r.get("witness_msg", "") + " " + r.get("verify_graph", "")), flush=True)
    print("done", tally, "wall %.0fs" % (time.time() - t0), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("p", type=int)
    ap.add_argument("prefix")
    ap.add_argument("--time", type=int, default=3600)
    ap.add_argument("--solver", default="kissat")
    ap.add_argument("--proof", action="store_true")
    ap.add_argument("--nosort", action="store_true")
    ap.add_argument("--cubes", action="store_true", help="cube-and-conquer on the base line of Lam_1")
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--stride", type=int, default=0)
    a = ap.parse_args()
    if a.cubes:
        main_cubes(a)
        return
    nv, cl, U, m = encode(a.p, sort=not a.nosort)
    p = a.p
    cnf = a.prefix + ".cnf"
    with open(cnf, "w") as f:
        f.write("p cnf %d %d\n" % (nv, len(cl)))
        f.write("".join(" ".join(map(str, c)) + " 0\n" for c in cl))
    if a.solver == "kissat":
        cmd = ["kissat", "-q", "--time=%d" % a.time, cnf]
    else:
        cmd = ["cadical", "-q", "-t", str(a.time), cnf]
    if a.proof:
        cmd.append(a.prefix + ".drat")
    t0 = time.time()
    pr = subprocess.run(cmd, capture_output=True, text=True)
    rec = {"instance": "order%d_fixed%d_n%d" % (p, m, p * (p - 1) + m), "p": p, "m": m, "solver": a.solver,
           "verdict": {10: "SAT", 20: "UNSAT"}.get(pr.returncode, "UNKNOWN"), "seconds": round(time.time() - t0, 2),
           "vars": nv, "clauses": len(cl), "symbreak": not a.nosort, "proof": "none"}
    if rec["verdict"] == "SAT":
        true = set()
        for line in pr.stdout.splitlines():
            if line.startswith("v "):
                true.update(int(z) for z in line[2:].split() if int(z) > 0)
        sets = [[[g for g in range(p) if U[X][j][g] in true] for j in range(2 * m)] for X in range(2 * m)]
        V, edges = build_graph(p, m, sets)
        ok, msg = check(V, edges, p)
        rec.update(sets=sets, witness_ok=ok, witness_msg=msg)
        ep = a.prefix + ".edges"
        with open(ep, "w") as f:
            f.write("%d %d\n" % (V, len(edges)))
            f.write("".join("%d %d\n" % e for e in edges))
        vg = os.path.join(HERE, "verify_graph.py")
        if os.path.exists(vg):
            q = subprocess.run([sys.executable, vg, ep, str(p), str(V)], capture_output=True, text=True)
            rec["verify_graph"] = (q.stdout.strip().splitlines() or ["?"])[-1][:160]
    if a.proof and rec["verdict"] == "UNSAT":
        q = subprocess.run(["drat-trim", cnf, a.prefix + ".drat", "-t", "20000"], capture_output=True, text=True)
        rec["proof"] = "drat-verified" if "s VERIFIED" in q.stdout else "drat-failed"
        rec["proof_bytes"] = os.path.getsize(a.prefix + ".drat")
    print(json.dumps(rec), flush=True)
    with open(a.prefix + ".result.json", "w") as f:
        json.dump(rec, f)


if __name__ == "__main__":
    main()
