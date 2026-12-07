#!/usr/bin/env python3
"""List ALL Hoffman-Singleton subgraphs of a host graph on {0..49} by repeated SAT calls with
blocking clauses, then find the largest set of pairwise edge-disjoint ones.

usage: enum_copies.py spec.json workprefix kissat [maxcopies]
spec needs "host".  Stops when the solver answers UNSATISFIABLE (list complete) or at maxcopies.
Every model is re-checked to be srg(50,7,0,1) and to lie in the host.  No bare assert.
"""
import sys
import os
import json
import subprocess

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hs_common as hc


def main():
    spec = json.load(open(sys.argv[1]))
    pref, kissat = sys.argv[2], sys.argv[3]
    maxc = int(sys.argv[4]) if len(sys.argv) > 4 else 400
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump({"ncol": 1, "host": spec["host"], "partial": True, "mu": True}, open(pref + ".json", "w"))
    r = subprocess.run([sys.executable, "-O", here + "/mkcnf.py", pref + ".json", pref + ".cnf", pref + ".map"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("mkcnf failed: " + r.stdout + r.stderr)
    mp = json.load(open(pref + ".map"))
    edges = [tuple(e) for e in mp["edges"]]
    var = mp["var"][0]
    hostset = set(edges)
    base = open(pref + ".cnf").read().splitlines()
    nv, nc = int(base[0].split()[2]), int(base[0].split()[3])
    body = base[1:]
    blocks = []
    copies = []
    complete = False
    while len(copies) < maxc:
        with open(pref + ".cur.cnf", "w") as f:
            f.write("p cnf %d %d\n" % (nv, nc + len(blocks)))
            f.write("\n".join(body) + "\n")
            for b in blocks:
                f.write(b + "\n")
        out = subprocess.run([kissat, "-q", pref + ".cur.cnf"], capture_output=True, text=True).stdout
        if "s UNSATISFIABLE" in out:
            complete = True
            break
        if "s SATISFIABLE" not in out:
            raise SystemExit("solver gave no answer")
        true = set()
        for line in out.splitlines():
            if line.startswith("v "):
                for tok in line.split()[1:]:
                    if int(tok) > 0:
                        true.add(int(tok))
        cp = [e for i, e in enumerate(edges) if var[i] in true]
        adj = [set() for _ in range(50)]
        for u, v in cp:
            adj[u].add(v)
            adj[v].add(u)
        if len(cp) != 175 or not hc.is_srg_50_7_0_1(adj) or not set(cp) <= hostset:
            raise SystemExit("model is not a Hoffman-Singleton subgraph of the host")
        copies.append(frozenset(cp))
        blocks.append(" ".join(str(-var[i]) for i, e in enumerate(edges) if e in copies[-1]) + " 0")
    for fn in (pref + ".cur.cnf", pref + ".cnf", pref + ".map", pref + ".json"):
        if os.path.exists(fn):
            os.remove(fn)
    k = len(copies)
    dis = [[not (copies[i] & copies[j]) for j in range(k)] for i in range(k)]
    best = 0

    def grow(cur, cand):
        nonlocal best
        if len(cur) > best:
            best = len(cur)
        for idx, c in enumerate(cand):
            grow(cur + [c], [d for d in cand[idx + 1:] if dis[c][d]])

    grow([], list(range(k)))
    need = len(edges) // 175
    print("%s: host %d edges, HS subgraphs found %d, list %s, max pairwise edge-disjoint %d, needed %d -> %s"
          % (os.path.basename(pref), len(edges), k, "COMPLETE" if complete else "TRUNCATED", best, need,
             "DECOMPOSES" if best >= need else ("no decomposition" if complete else "undecided")))
    if best >= need:
        with open(pref + ".copies", "w") as f:
            for cp in copies:
                f.write(" ".join("%d %d" % e for e in sorted(cp)) + "\n")


if __name__ == "__main__":
    main()
