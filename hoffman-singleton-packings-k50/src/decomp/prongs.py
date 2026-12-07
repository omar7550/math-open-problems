#!/usr/bin/env python3
"""Spec builders for mkcnf.py (Z_7 coordinates: vertex 7r+x, 49 = infinity).

  prongs.py p1  outdir                       colour-permuting order-7 sigma (+ sanity variants)
  prongs.py ctl outdir packing.sol           positive controls (hosts with a known decomposition)
  prongs.py lns outdir name packing.sol      delete 1 or 2 copies of a packing, re-decompose
  prongs.py o5  outdir hosi_z7.edges reps.json   order-5 symmetry classes with copy A = H0 fixed
"""
import sys
import json
import itertools

N = 50
ALL = [(u, v) for u in range(N) for v in range(u + 1, N)]


def norm(e):
    return (min(e), max(e))


def read_sol(fn):
    lines = [l for l in open(fn).read().splitlines() if l.strip() and not l.startswith("#")]
    k = int(lines[0])
    out = []
    for l in lines[1:1 + k]:
        nums = list(map(int, l.split()))
        out.append(set(norm((nums[2 * i], nums[2 * i + 1])) for i in range(len(nums) // 2)))
    return out


def dump(spec, fn):
    json.dump(spec, open(fn, "w"))
    print("wrote", fn)


def rowmap(s, m, t):
    p = [0] * N
    for r in range(7):
        for x in range(7):
            p[7 * r + x] = 7 * s[r] + (m * x + t[r]) % 7
    p[49] = 49
    return p


def p1(outdir):
    sigma = rowmap(list(range(7)), 1, [1] * 7)
    cs = [(c + 1) % 7 for c in range(7)]
    units = [[0, 7 * r, 49, 1] for r in range(7)]
    dump({"ncol": 7, "gens": [{"v": sigma, "c": cs}], "units": units}, outdir + "/p1_plain.json")
    # sanity variants, impossible by the fixed-edge count: D_14 and F_21 with tau fixing copy 0
    tau = rowmap([0, 1, 2, 3, 4, 6, 5], 6, [0] * 7)
    dump({"ncol": 7, "gens": [{"v": sigma, "c": cs}, {"v": tau, "c": [(-c) % 7 for c in range(7)]}],
          "units": units}, outdir + "/p1_d14.json")
    tau = rowmap([0, 1, 2, 3, 5, 6, 4], 2, [0] * 7)
    dump({"ncol": 7, "gens": [{"v": sigma, "c": cs}, {"v": tau, "c": [(2 * c) % 7 for c in range(7)]}],
          "units": units}, outdir + "/p1_f21.json")


def ctl(outdir, fn):
    cp = read_sol(fn)
    dump({"ncol": 2, "host": sorted(cp[0] | cp[1])}, outdir + "/ctl2.json")
    dump({"ncol": 3, "host": sorted(cp[0] | cp[1] | cp[2])}, outdir + "/ctl3.json")


def lns(outdir, name, fn):
    cp = read_sol(fn)
    k = len(cp)
    for size in (1, 2):
        for D in itertools.combinations(range(k), size):
            kept = set()
            for i in range(k):
                if i not in D:
                    kept |= cp[i]
            host = sorted(set(ALL) - kept)
            tag = "_".join(map(str, D))
            dump({"ncol": size + 1, "host": host, "deleted": list(D)}, "%s/lns_%s_del%s.json" % (outdir, name, tag))


def o5(outdir, fe, freps):
    H0 = set(norm(tuple(map(int, l.split()))) for l in open(fe) if l.strip())
    host = sorted(set(ALL) - H0)
    reps = json.load(open(freps))
    for k, rep in enumerate(reps):
        g = rep["g"]
        fix, a1, a12 = rep["type"]
        tag = "c%d_f%d_a%d" % (k, fix, a1)
        rot = [0, 2, 3, 4, 5, 1]          # colour 0 = second fixed copy B, colours 1..5 rotated
        dump({"ncol": 6, "host": host, "gens": [{"v": g, "c": rot}]}, "%s/o5_rot_%s.json" % (outdir, tag))
        if fix == 0 and a1 == 25:
            # common automorphism: A = H0 has the pentagon class on 5 orbits and the pentagram class
            # on the other 5; the second copy of that type (colour 0) takes the complementary classes
            units = []
            seen = set()
            for v in range(N):
                if v in seen:
                    continue
                orb = [v]
                while g[orb[-1]] != v:
                    orb.append(g[orb[-1]])
                seen |= set(orb)
                for d in (1, 2):
                    es = [norm((orb[i], orb[(i + d) % 5])) for i in range(5)]
                    inA = [e in H0 for e in es]
                    if all(inA):
                        continue
                    if any(inA):
                        raise SystemExit("edge class partly in H0")
                    for e in es:
                        units.append([0, e[0], e[1], 1])
            if len(units) != 50:
                raise SystemExit("expected 50 forced edges for copy B, got %d" % len(units))
            dump({"ncol": 6, "host": host, "gens": [{"v": g, "c": list(range(6))}], "units": units},
                 "%s/o5_common_%s.json" % (outdir, tag))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "p1":
        p1(sys.argv[2])
    elif cmd == "ctl":
        ctl(sys.argv[2], sys.argv[3])
    elif cmd == "lns":
        lns(sys.argv[2], sys.argv[3], sys.argv[4])
    elif cmd == "o5":
        o5(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        raise SystemExit("unknown command")
