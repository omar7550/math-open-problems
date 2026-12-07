#!/usr/bin/env python3
"""Configurations n_k, k = p prime, n = (2p+1)m with m = (p-1)/2, admitting the cyclic
group G = Z_{pm} with point orbits of sizes pm, pm, m (a non-semiregular action).
p = 11, m = 5: Z_55 on 115 points (orbits 55, 55, 5).  p = 7, m = 3: Z_21 on 45 points
(positive control: Baker's 45_7).

Forced structure (proof in the report): the m short-orbit points F are fixed by the
subgroup of order p; the lines also fall into orbits L1, L2 (regular) and FL (m lines fixed
by the subgroup of order p); every line of L1 has one point of F, m points of P1 and m of
P2; every line of L2 has m points of P1 and m+1 of P2; every line of FL is a coset of the
subgroup of order p inside P1.  With P1 = P2 = L1 = L2 = Z_{pm} the structure is given by
base blocks S11, S12 (subsets of P1 on L1(0), L2(0)) and S21, S22 (subsets of P2):
  |S11| = |S12| = |S21| = m, each with one element in every residue class mod m; |S22| = m+1;
  the differences inside S11 and S12 together are distinct (and never 0 mod m);
  the differences inside S21 and S22 together are distinct;
  the differences S11 - S21 together with S12 - S22 cover Z_{pm} exactly once.
Normalisation: 0 in S11, S12, S21; the element of S11 that is 1 mod m is 1 mod p or 0 mod p.

usage: zpm_action.py P OUT_PREFIX [--time T] [--solver kissat|cadical] [--proof]
"""
import argparse
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def encode(p, symbreak=True):
    m = (p - 1) // 2
    n = p * m
    nv = [0]
    cl = []

    def var():
        nv[0] += 1
        return nv[0]

    def amo(ls):
        for i in range(len(ls)):
            for j in range(i + 1, len(ls)):
                cl.append([-ls[i], -ls[j]])

    X = {name: [var() for _ in range(n)] for name in ("S11", "S12", "S21", "S22")}
    for name in ("S11", "S12", "S21"):
        for r in range(m):
            ls = [X[name][g] for g in range(n) if g % m == r]
            cl.append(ls)
            amo(ls)
    # |S22| = m + 1 by a sequential counter
    xs = X["S22"]
    kk = m + 1
    prev = None
    for i, x in enumerate(xs):
        cur = [var() for _ in range(kk + 1)]  # cur[j] <-> at least j+1 among xs[0..i], j = 0..kk
        for j in range(kk + 1):
            # cur[j] <- prev[j];  cur[j] <- x and prev[j-1];  and the converses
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

    # differences inside P1 and inside P2 (delta and -delta give the same pairs)
    for A, B in (("S11", "S12"), ("S21", "S22")):
        for d in range(1, n // 2 + 1):
            ev = []
            for name in (A, B):
                for s in range(n):
                    ev.append(conj(X[name][s], X[name][(s + d) % n]))
            amo(ev)
            if A == "S11" and d % m == 0:
                for z in ev:
                    cl.append([-z])
    # mixed differences: exactly once
    for d in range(n):
        ev = []
        for A, B in (("S11", "S21"), ("S12", "S22")):
            for t in range(n):
                ev.append(conj(X[A][(t + d) % n], X[B][t]))
        cl.append(ev)
        amo(ev)
    cl.append([X["S11"][0]])
    cl.append([X["S12"][0]])
    cl.append([X["S21"][0]])
    if symbreak:
        ok = [g for g in range(n) if g % m == 1 % m and g % p in (0, 1)]
        for g in range(n):
            if g % m == 1 % m and g not in ok:
                cl.append([-X["S11"][g]])
    return nv[0], cl, X, m, n


def build_graph(p, sets):
    m = (p - 1) // 2
    n = p * m
    # points: P1 = 0..n-1, P2 = n..2n-1, F = 2n..2n+m-1 ; lines offset by N = 2n+m
    N = 2 * n + m
    edges = []
    for g in range(n):
        L1, L2 = N + g, N + n + g
        edges.append((2 * n + g % m, L1))
        for s in sets["S11"]:
            edges.append(((s + g) % n, L1))
        for s in sets["S21"]:
            edges.append((n + (s + g) % n, L1))
        for s in sets["S12"]:
            edges.append(((s + g) % n, L2))
        for s in sets["S22"]:
            edges.append((n + (s + g) % n, L2))
    for j in range(m):
        for x in range(n):
            if x % m == j:
                edges.append((x, N + 2 * n + j))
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("p", type=int)
    ap.add_argument("prefix")
    ap.add_argument("--time", type=int, default=3600)
    ap.add_argument("--solver", default="kissat")
    ap.add_argument("--proof", action="store_true")
    ap.add_argument("--nosymbreak", action="store_true")
    a = ap.parse_args()
    nv, cl, X, m, n = encode(a.p, symbreak=not a.nosymbreak)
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
    import time
    t0 = time.time()
    pr = subprocess.run(cmd, capture_output=True, text=True)
    rec = {"instance": "Z%d_orbits_%d_%d_%d" % (n, n, n, m), "p": a.p, "m": m, "solver": a.solver,
           "verdict": {10: "SAT", 20: "UNSAT"}.get(pr.returncode, "UNKNOWN"), "seconds": round(time.time() - t0, 2),
           "vars": nv, "clauses": len(cl), "symbreak": not a.nosymbreak, "proof": "none"}
    if rec["verdict"] == "SAT":
        true = set()
        for line in pr.stdout.splitlines():
            if line.startswith("v "):
                true.update(int(z) for z in line[2:].split() if int(z) > 0)
        sets = {name: [g for g in range(n) if X[name][g] in true] for name in X}
        V, edges = build_graph(a.p, sets)
        ok, msg = check(V, edges, a.p)
        rec.update(sets=sets, witness_ok=ok, witness_msg=msg)
        ep = a.prefix + ".edges"
        with open(ep, "w") as f:
            f.write("%d %d\n" % (V, len(edges)))
            f.write("".join("%d %d\n" % e for e in edges))
        vg = os.path.join(HERE, "verify_graph.py")
        if os.path.exists(vg):
            q = subprocess.run([sys.executable, vg, ep, str(a.p), str(V)], capture_output=True, text=True)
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
