#!/usr/bin/env python3
"""How local is the obstruction?  For a design D and t = 2, 3, ... the cover conditions are
imposed only on the pairs of points among the first t points (all blocks, all voltages).
Every SAT model is checked directly on its voltages: for every constrained pair (i, j) and
all a, b exactly one common block c has p_ic(a) = p_jc(b).  This also tests the encoder in
the satisfiable direction on the real 2-(23,11,5) inputs.  Reported: the first t for which
the relaxation is UNSAT.

The cycle-type normal form of the encoder stays valid: it concerns a voltage of the pair
(point 0, point j) with j the first point having a non-tree block through point 0, and that
pair is among the constrained ones as soon as t > j (asserted).

usage: relaxation_probe.py DESIGNS_JSONL OUT_JSONL --ids a,b,c [--time T]
"""
import argparse
import json
import os
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cover_sat as cs  # noqa: E402


def check_pairs(M, m, perms, pairs):
    v = len(M)
    for (i, j) in pairs:
        com = [c for c in range(v) if M[i][c] and M[j][c]]
        for a in range(m):
            for b in range(m):
                if sum(1 for c in com if perms[(i, c)][a] == perms[(j, c)][b]) != 1:
                    return False
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("designs")
    ap.add_argument("out")
    ap.add_argument("--ids", required=True)
    ap.add_argument("--time", type=int, default=120)
    ap.add_argument("--m", type=int, default=5)
    a = ap.parse_args()
    want = a.ids.split(",")
    designs = {d["id"]: d for d in cs.load_designs(a.designs)}
    fd, path = tempfile.mkstemp(suffix=".cnf")
    os.close(fd)
    with open(a.out, "a") as f:
        for did in want:
            M = cs.to_matrix(designs[did]["rows"])
            v = len(M)
            T = cs.tree_edges(M)
            jstar = cs.star_edge(M, T)[0]
            hist = []
            first_unsat = None
            for t in range(max(2, jstar + 1), v + 1):
                pairs = [(i, j) for i in range(t) for j in range(i + 1, t)]
                assert (0, jstar) in pairs
                cnf, info = cs.encode_sm(M, a.m, dual=False, pairs=pairs)
                cnf.write(path)
                t0 = time.time()
                ver, true = cs.run_solver("kissat", path, a.time)
                dt = round(time.time() - t0, 2)
                ok = None
                if ver == "SAT":
                    ok = check_pairs(M, a.m, cs.decode_perms(true, info), pairs)
                hist.append({"t": t, "verdict": ver, "seconds": dt, "model_ok": ok})
                print(did, "t=%d" % t, ver, dt, "model_ok=%s" % ok, flush=True)
                if ver != "SAT":
                    first_unsat = t if ver == "UNSAT" else None
                    break
            rec = {"design": did, "stage": "prefix_relaxation", "first_unsat_t": first_unsat, "history": hist,
                   "all_models_ok": all(h["model_ok"] for h in hist if h["verdict"] == "SAT")}
            f.write(json.dumps(rec) + "\n")
            f.flush()
    os.remove(path)


if __name__ == "__main__":
    main()
