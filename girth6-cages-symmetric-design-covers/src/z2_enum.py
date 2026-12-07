#!/usr/bin/env python3
"""Enumerate the tree-normalised balanced Z_2-signings of a design with CryptoMiniSat
(same constraints as z2_cms.py; after every solution a blocking clause is added).
Writes a design list for the lift stage of run_cover.py: one line per signing, the design record
plus "z2" (signing, key "i,c") and the name NAME#sN.  The last line of the status file says whether
the enumeration is COMPLETE (the solver proved that there is no further signing) or stopped.
usage: z2_enum.py DESIGNS.jsonl NAME OUT_SIGNED.jsonl STATUS.jsonl [--max N] [--time T]"""
import argparse
import itertools
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cover_encode import spanning_tree  # noqa: E402


def main():
    from pycryptosat import Solver
    ap = argparse.ArgumentParser()
    ap.add_argument("designs")
    ap.add_argument("name")
    ap.add_argument("out")
    ap.add_argument("status")
    ap.add_argument("--max", type=int, default=50)
    ap.add_argument("--time", type=int, default=1500)
    a = ap.parse_args()
    des = next(d for d in (json.loads(l) for l in open(a.designs) if l.strip()) if d["name"] == a.name)
    rows = des["rows"]
    v = len(rows)
    D = [[int(ch) for ch in r] for r in rows]
    lam = des["lam"]
    r = lam // 2
    t_start = time.time()
    s = Solver(threads=1)
    nvar = 0
    N = {}
    for i in range(v):
        for c in range(v):
            if D[i][c]:
                nvar += 1
                N[i, c] = nvar
    tree = set(spanning_tree(D))
    for (i, c) in tree:
        s.add_clause([-N[i, c]])

    def pair(a_vars, b_vars):
        nonlocal nvar
        ys = []
        for x, y in zip(a_vars, b_vars):
            nvar += 1
            s.add_xor_clause([x, y, nvar], False)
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
    for c in range(v):
        for c2 in range(c + 1, v):
            common = [i for i in range(v) if D[i][c] and D[i][c2]]
            pair([N[i, c] for i in common], [N[i, c2] for i in common])
    free = [ic for ic in N if ic not in tree]
    count = 0
    verdict = "STOPPED"
    with open(a.out, "a") as out, open(a.status, "a") as st:
        while count < a.max:
            left = a.time - (time.time() - t_start)
            if left <= 1:
                break
            s2 = s  # incremental
            sat, sol = s2.solve() if True else (None, None)
            if sat is False:
                verdict = "COMPLETE"
                break
            if sat is None:
                break
            sign = {ic: (1 if sol[N[ic]] else 0) for ic in N}
            ok = all(sum(1 for c in range(v) if D[i][c] and D[j][c] and sign[i, c] != sign[j, c]) == r
                     for i in range(v) for j in range(i + 1, v))
            count += 1
            rec = dict(des)
            rec["name"] = "%s#s%d" % (des["name"], count)
            rec["z2"] = {"%d,%d" % ic: sg for ic, sg in sorted(sign.items())}
            rec["z2_check"] = "PASS" if ok else "FAIL"
            out.write(json.dumps(rec) + "\n")
            out.flush()
            st.write(json.dumps({"design": des["name"], "mode": "bal:Z2-enum", "solver": "cryptominisat", "index": count,
                                 "check": rec["z2_check"], "elapsed": round(time.time() - t_start, 1)}) + "\n")
            st.flush()
            print(des["name"], "signing", count, rec["z2_check"], round(time.time() - t_start, 1), flush=True)
            s.add_clause([(-N[ic] if sign[ic] else N[ic]) for ic in free])
        st.write(json.dumps({"design": des["name"], "mode": "bal:Z2-enum", "solver": "cryptominisat", "verdict": verdict,
                             "count": count, "seconds": round(time.time() - t_start, 1)}) + "\n")
    print(des["name"], "enumeration", verdict, "signings:", count, flush=True)


if __name__ == "__main__":
    main()
