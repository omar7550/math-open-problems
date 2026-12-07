#!/usr/bin/env python3
"""Search for symmetric 2-(49,16,5) designs with a semiregular automorphism of order 7
(7 point orbits, 7 block orbits): point (I,x), block (J,y), incident iff y - x in S_IJ (subset of Z_7).
Condition: for I <= I2 and d in Z_7 (d != 0 when I = I2) the number of (J,s) with s in S_IJ and
s - d in S_I2J equals 5; every point lies on 16 blocks.  SAT with kissat; each solution is expanded to
the 49 x 49 incidence matrix and checked exactly by designs.check_design.
usage: gen49.py OUT.jsonl NSOL SEED0 [TIME]   (environment KISSAT = solver path)"""
import json
import os
import random
import subprocess
import sys
import tempfile

from cover_encode import CNF
from designs import check_design

KISSAT = os.environ.get("KISSAT", "kissat")


def counter(cnf, xs, k):
    prev = {}
    n = len(xs)
    K = k + 1
    for p in range(1, n + 1):
        x = xs[p - 1]
        cur = {}
        for c in range(1, min(p, K) + 1):
            s = cnf.var()
            cur[c] = s
            pc = prev.get(c)
            if pc is not None:
                cnf.add([-pc, s])
            if c == 1:
                cnf.add([-x, s])
            else:
                pc1 = prev.get(c - 1)
                if pc1 is not None:
                    cnf.add([-x, -pc1, s])
            cnf.add([-s] + ([pc] if pc is not None else []) + [x])
            if c > 1:
                pc1 = prev.get(c - 1)
                cnf.add([-s] + ([pc] if pc is not None else []) + ([pc1] if pc1 is not None else []))
        prev = cur
    return prev


def exactly(cnf, xs, k):
    out = counter(cnf, xs, k)
    cnf.add([out[k]])
    if k + 1 in out:
        cnf.add([-out[k + 1]])


def build(seed):
    rnd = random.Random(seed)
    b, m, k, lam = 7, 7, 16, 5
    cnf = CNF()
    # random variable numbering gives different solutions for different seeds
    ids = list(range(1, b * b * m + 1))
    rnd.shuffle(ids)
    X = {}
    t = 0
    for i in range(b):
        for j in range(b):
            for g in range(m):
                X[i, j, g] = ids[t]
                t += 1
    cnf.nv = b * b * m
    for i in range(b):
        exactly(cnf, [X[i, j, g] for j in range(b) for g in range(m)], k)
    for j in range(b):
        exactly(cnf, [X[i, j, g] for i in range(b) for g in range(m)], k)
    pv = {}

    def AND(a, c):
        key = (a, c) if a < c else (c, a)
        if key not in pv:
            p = cnf.var()
            cnf.add([-a, -c, p])
            cnf.add([-p, a])
            cnf.add([-p, c])
            pv[key] = p
        return pv[key]
    for i in range(b):
        for i2 in range(i, b):
            for d in range(m):
                if i == i2 and (d == 0 or d > m - d):
                    continue
                terms = [AND(X[i, j, s], X[i2, j, (s - d) % m]) for j in range(b) for s in range(m)]
                exactly(cnf, terms, lam)
    # a few random hints: fix some cells of the first row of orbit matrices
    cnf.add([X[0, 0, 0]])
    return cnf, X


def main():
    outp, nsol, seed0 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    tlim = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    found = 0
    with open(outp, "a") as out:
        for seed in range(seed0, seed0 + nsol):
            cnf, X = build(seed)
            with tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False, dir=os.environ.get("RUNS", ".")) as f:
                path = f.name
            cnf.write(path)
            p = subprocess.run([KISSAT, "-q", "--time=%d" % tlim, "--seed=%d" % seed, path], capture_output=True, text=True)
            os.remove(path)
            if p.returncode != 10:
                print("seed", seed, "rc", p.returncode, flush=True)
                continue
            true = set()
            for line in p.stdout.splitlines():
                if line.startswith("v "):
                    true.update(int(z) for z in line[2:].split() if int(z) > 0)
            rows = []
            for i in range(7):
                for x in range(7):
                    rows.append("".join("1" if X[i, j, (y - x) % 7] in true else "0" for j in range(7) for y in range(7)))
            ok = check_design(rows, 16, 5)
            print("seed", seed, "SAT design_ok", ok, flush=True)
            if ok:
                out.write(json.dumps({"name": "z7_49_s%d" % seed, "v": 49, "k": 16, "lam": 5, "rows": rows}) + "\n")
                out.flush()
                found += 1
    print("gen49 found", found)


if __name__ == "__main__":
    main()
