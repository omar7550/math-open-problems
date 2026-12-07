#!/usr/bin/env python3
"""Regular covers over an elementary abelian 2-group Z_2^t (t = 2: Z_2 x Z_2, t = 3: Z_2^3) of a
symmetric 2-(v,k,lam) design with lam = 2^t, solved with CryptoMiniSat and native XOR constraints.

The voltage of incidence (i,c) is a bit vector (a_1,..,a_t).  The lam differences g_ic - g_jc over the
common blocks of two points are all distinct iff, for every non-zero mask u in {1..2^t-1}, the bit
u.(g_ic xor g_jc) is 1 for exactly lam/2 of the common blocks (all non-trivial characters balanced).
The same holds for pairs of blocks (implied; added as redundant constraints unless --nodual).
Gauge: zero voltage on a BFS spanning tree.  A SAT answer is turned into the edge list of the cover
(same vertex numbering as run_cover.py, group element index = sum a_s 2^(s-1)) and checked by verify_cover.py.

usage: z2t_cms.py DESIGNS.jsonl RESULTS.jsonl --t T [--par N] [--time S] [--only NAMES] [--nodual] [--seed N]
"""
import argparse
import itertools
import json
import os
import subprocess
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WIT = os.path.join(ROOT, "out", "witness")
sys.path.insert(0, HERE)
from cover_encode import spanning_tree  # noqa: E402


def solve(des, t, tlimit, dual, seed):
    from pycryptosat import Solver
    rows = des["rows"]
    v = len(rows)
    D = [[int(ch) for ch in r] for r in rows]
    lam = des["lam"]
    if lam != 2 ** t:
        raise ValueError("lam must equal 2^t")
    r = lam // 2
    s = Solver(threads=1, time_limit=tlimit)
    nvar = 0
    A = {}
    for i in range(v):
        for c in range(v):
            if D[i][c]:
                for b in range(t):
                    nvar += 1
                    A[i, c, b] = nvar
    for (i, c) in spanning_tree(D):
        for b in range(t):
            s.add_clause([-A[i, c, b]])
    masks = list(range(1, 2 ** t))

    def pair(cells_a, cells_b):
        """cells_a[x], cells_b[x]: the two incidences compared in position x (lists of length lam)."""
        nonlocal nvar
        base = []
        for ia, ib in zip(cells_a, cells_b):
            bits = []
            for b in range(t):
                nvar += 1
                s.add_xor_clause([A[ia + (b,)], A[ib + (b,)], nvar], False)
                bits.append(nvar)
            base.append(bits)
        for u in masks:
            sel = [b for b in range(t) if (u >> b) & 1]
            ys = []
            for bits in base:
                if len(sel) == 1:
                    ys.append(bits[sel[0]])
                else:
                    nvar += 1
                    s.add_xor_clause([bits[b] for b in sel] + [nvar], False)
                    ys.append(nvar)
            s.add_xor_clause(ys, r % 2 == 1)
            for S in itertools.combinations(ys, r + 1):
                s.add_clause([-x for x in S])
            for S in itertools.combinations(ys, len(ys) - r + 1):
                s.add_clause(list(S))

    for i in range(v):
        for j in range(i + 1, v):
            common = [c for c in range(v) if D[i][c] and D[j][c]]
            pair([(i, c) for c in common], [(j, c) for c in common])
    if dual:
        for c in range(v):
            for c2 in range(c + 1, v):
                common = [i for i in range(v) if D[i][c] and D[i][c2]]
                pair([(i, c) for i in common], [(i, c2) for i in common])
    t0 = time.time()
    sat, sol = s.solve()
    secs = time.time() - t0
    gname = "x".join(["Z2"] * t)
    res = {"design": des["name"], "v": v, "k": des["k"], "lam": lam, "mode": "reg:" + gname,
           "solver": "cryptominisat", "seconds": round(secs, 3), "vars": nvar, "time_limit": tlimit,
           "proof": "none", "dual": dual}
    if sat is True:
        volt = {}
        for i in range(v):
            for c in range(v):
                if D[i][c]:
                    volt[i, c] = sum((1 << b) for b in range(t) if sol[A[i, c, b]])
        m = lam
        edges = sorted((i * m + a, v * m + c * m + (a ^ g)) for (i, c), g in volt.items() for a in range(m))
        os.makedirs(WIT, exist_ok=True)
        base = os.path.join(WIT, "%s.reg_%s.cms" % (des["name"], gname))
        with open(base + ".edges", "w") as f:
            f.write("%d %d\n" % (2 * v * m, len(edges)))
            f.write("".join("%d %d\n" % e for e in edges))
        with open(base + ".design.json", "w") as f:
            json.dump({"rows": rows}, f)
        with open(base + ".json", "w") as f:
            json.dump({"design": des["name"], "rows": rows, "group": gname,
                       "convention": "point (i,a) on line (c,b) iff b = a xor g_ic; vertex ids i*m+a and v*m+c*m+b",
                       "voltages": {"%d,%d" % ic: g for ic, g in sorted(volt.items())}}, f)
        vp = subprocess.run([sys.executable, os.path.join(HERE, "verify_cover.py"), base + ".edges",
                             str(des["k"]), str(2 * v * m), str(m), base + ".design.json"], capture_output=True, text=True)
        lines = vp.stdout.strip().splitlines()
        res["verdict"] = "SAT"
        res["verify"] = lines[-1] if lines else ("ERR " + vp.stderr[-200:])
        res["verify_detail"] = lines[0][:300] if lines else ""
        res["witness"] = os.path.relpath(base + ".json", ROOT)
    elif sat is False:
        res["verdict"] = "UNSAT"
    else:
        res["verdict"] = "UNKNOWN"
    return res


def work(task):
    des, t, tlimit, dual, seed = task
    try:
        return solve(des, t, tlimit, dual, seed)
    except Exception as exc:
        return {"design": des["name"], "mode": "reg:Z2^%d" % t, "solver": "cryptominisat", "verdict": "ERROR", "error": repr(exc)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("designs")
    ap.add_argument("results")
    ap.add_argument("--t", type=int, required=True)
    ap.add_argument("--par", type=int, default=1)
    ap.add_argument("--time", type=int, default=600)
    ap.add_argument("--only", default="")
    ap.add_argument("--nodual", action="store_true")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    designs = [json.loads(l) for l in open(a.designs) if l.strip()]
    if a.only:
        keep = set(a.only.split(","))
        designs = [d for d in designs if d["name"] in keep]
    print("%d designs, Z_2^%d covers with cryptominisat" % (len(designs), a.t), flush=True)
    counts = {}
    with Pool(a.par) as pool, open(a.results, "a") as out:
        for n, res in enumerate(pool.imap_unordered(work, [(d, a.t, a.time, not a.nodual, a.seed) for d in designs]), 1):
            out.write(json.dumps(res) + "\n")
            out.flush()
            counts[res["verdict"]] = counts.get(res["verdict"], 0) + 1
            print(n, res["design"], res["mode"], res["verdict"], res.get("seconds"), res.get("verify", ""), res.get("error", ""), flush=True)
    print("DONE Z_2^%d cryptominisat" % a.t, counts, flush=True)


if __name__ == "__main__":
    main()
