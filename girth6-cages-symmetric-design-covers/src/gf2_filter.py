#!/usr/bin/env python3
"""Parity (GF(2)) obstruction to a balanced Z_2-signing of a symmetric 2-(v,k,lam) design
with lam = 2r, r odd.

A balanced signing is a matrix M with entries 0, +1, -1 supported on the incidence matrix D
with M M^T = k I.  Then also M^T M = k I (M is invertible).  Write n_ic = 1 when M_ic = -1.
Two rows i != j agree in r and differ in r of their lam common blocks, so

    sum over common blocks c of (n_ic + n_jc) = r  (mod 2),          one equation per point pair,
    sum over common points i of (n_ic + n_ic2) = r (mod 2),          one equation per block pair.

This is a linear system over GF(2) in the k*v unknowns n_ic.  If it is inconsistent the design
has no balanced Z_2-signing, hence no regular cover over any group of order lam that has a
quotient of order 2 (for lam = 6: Z_6 and S_3; for lam = 10: Z_10 and D_5).

For an inconsistent system the program stores a certificate: a set of point pairs and block
pairs, odd in number, in which every incidence (i,c) is used an even number of times
(so the left sides sum to 0 and the right sides to r * odd = 1).  verify_gf2_cert.py checks it.

usage: gf2_filter.py DESIGNS.jsonl RESULTS.jsonl [--par N]
"""
import argparse
import json
import sys
import time
from multiprocessing import Pool


def build_and_solve(rows):
    v = len(rows)
    D = [[int(ch) for ch in r] for r in rows]
    idx = {}
    for i in range(v):
        for c in range(v):
            if D[i][c]:
                idx[i, c] = len(idx)
    nv = len(idx)
    lam = sum(D[0][c] & D[1][c] for c in range(v))
    r = lam // 2
    if lam % 2 or r % 2 == 0:
        raise ValueError("needs lam = 2r with r odd")
    eqs = []  # (mask over variables, label)
    for i in range(v):
        for j in range(i + 1, v):
            m = 0
            for c in range(v):
                if D[i][c] and D[j][c]:
                    m ^= (1 << idx[i, c]) ^ (1 << idx[j, c])
            eqs.append((m, ["P", i, j]))
    for c in range(v):
        for c2 in range(c + 1, v):
            m = 0
            for i in range(v):
                if D[i][c] and D[i][c2]:
                    m ^= (1 << idx[i, c]) ^ (1 << idx[i, c2])
            eqs.append((m, ["B", c, c2]))
    # Gaussian elimination; every equation has right side 1; track combinations
    piv = {}  # pivot bit -> (mask, rhs, comb)
    rank = 0
    cert = None
    for e, (m, _) in enumerate(eqs):
        rhs = 1
        comb = 1 << e
        while m:
            hb = m.bit_length() - 1
            p = piv.get(hb)
            if p is None:
                piv[hb] = (m, rhs, comb)
                rank += 1
                break
            m ^= p[0]
            rhs ^= p[1]
            comb ^= p[2]
        else:
            if rhs and cert is None:
                cert = [eqs[t][1] for t in range(len(eqs)) if (comb >> t) & 1]
    return {"v": v, "lam": lam, "nvars": nv, "neqs": len(eqs), "rank": rank,
            "nullity": nv - rank, "free_dim": nv - rank - (2 * v - 1),
            "verdict": "UNSAT" if cert is not None else "CONSISTENT", "certificate": cert}


def work(des):
    t0 = time.time()
    try:
        res = build_and_solve(des["rows"])
    except Exception as exc:
        return {"design": des["name"], "mode": "gf2", "verdict": "ERROR", "error": repr(exc)}
    out = {"design": des["name"], "v": des["v"], "k": des["k"], "lam": des["lam"], "mode": "gf2",
           "solver": "gf2-elimination", "proof": "parity-certificate" if res["certificate"] else "none",
           "seconds": round(time.time() - t0, 3)}
    out.update(res)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("designs")
    ap.add_argument("results")
    ap.add_argument("--par", type=int, default=1)
    a = ap.parse_args()
    designs = [json.loads(l) for l in open(a.designs) if l.strip()]
    counts = {}
    dims = {}
    with Pool(a.par) as pool, open(a.results, "a") as out:
        for res in pool.imap_unordered(work, designs, chunksize=4):
            out.write(json.dumps(res) + "\n")
            counts[res["verdict"]] = counts.get(res["verdict"], 0) + 1
            if res["verdict"] == "CONSISTENT":
                dims[res["free_dim"]] = dims.get(res["free_dim"], 0) + 1
    print("gf2", a.designs, counts, "free dimensions of consistent systems:", dict(sorted(dims.items())), flush=True)


if __name__ == "__main__":
    main()
