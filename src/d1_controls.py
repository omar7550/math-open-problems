#!/usr/bin/env python3
"""Controls for the list of symmetric 2-(25,9,3) designs and construction of the final numbered list.

usage: d1_controls.py GEN_CLASSES.jsonl SPENCE_RAW.txt T932.jsonl GEN25_LOG.jsonl OUT_D25.jsonl OUT_CENSUS.tsv
Needs labelg and dreadnaut on PATH.  Exit status 0 iff every control holds.

Controls:
  1. the generated list has exactly 78 isomorphism classes (points and blocks distinguished), all of them
     symmetric 2-(25,9,3) designs;
  2. exactly 40 of them have a non-trivial automorphism group, and these 40 classes are the 40 classes of the
     matrices in Spence's file (which are pairwise non-isomorphic); the group orders have Spence's distribution;
  3. the list is closed under duality (the transposed matrix of every design is isomorphic to a design of the list);
  4. mass formula: for each of the 36 designs T = 2-(9,3,2), the number of solutions found by the extension search
     equals |Aut(T)| * sum over the 78 designs D of (number of blocks B of D whose derived design is isomorphic
     to T) / |Aut(D)|.  This accounts for every solution of the search, including those that were not
     canonicalised one by one.
Output: the numbered list of the complements, the symmetric 2-(25,16,10) designs: numbers 1 to 40 are Spence's
designs in file order, numbers 41 to 78 the designs with trivial group in the order of their canonical hash.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from canon import g6, design_graph, transpose  # noqa: E402
from designs import check_design, read_matrices, complement  # noqa: E402


def labelg(lines):
    p = subprocess.run(["labelg", "-q"], input="\n".join(lines) + "\n", capture_output=True, text=True)
    out = [hashlib.sha1(l.strip().encode()).hexdigest() for l in p.stdout.splitlines() if l.strip()]
    if len(out) != len(lines):
        raise SystemExit("labelg failed")
    return out


def grpsizes(graphs):
    """graphs: list of (n, edges).  Group orders by dreadnaut."""
    cmds = []
    for n, e in graphs:
        adj = [[] for _ in range(n)]
        for a, b in e:
            adj[a].append(b)
        cmds.append("n=%d g" % n)
        for u in range(n):
            cmds.append(" ".join(map(str, adj[u])) + (";" if u < n - 1 else "."))
        cmds.append("x")
    p = subprocess.run(["dreadnaut"], input="\n".join(cmds) + "\nq\n", capture_output=True, text=True)
    sizes = re.findall(r"grpsize=([0-9.e+]+)", p.stdout)
    if len(sizes) != len(graphs):
        raise SystemExit("dreadnaut failed")
    out = []
    for s in sizes:
        x = float(s)
        if abs(x - round(x)) > 1e-6 or x > 2 ** 52:
            raise SystemExit("group order not an exact integer: " + s)
        out.append(int(round(x)))
    return out


def derived_graph(rows, b):
    """Incidence graph (9 points + 24 blocks) of the derived design of the 2-(25,9,3) design at block b."""
    pts = [i for i in range(25) if rows[i][b] == "1"]
    edges = []
    t = 0
    for c in range(25):
        if c == b:
            continue
        tr = [x for x, i in enumerate(pts) if rows[i][c] == "1"]
        if len(tr) != 3:
            raise SystemExit("trace of size %d" % len(tr))
        for x in tr:
            edges.append((x, 9 + t))
        t += 1
    return 33, edges


def main():
    genp, spencep, tp, logp, outp, censusp = sys.argv[1:7]
    ok = True
    gen = [json.loads(l) for l in open(genp) if l.strip()]
    for d in gen:
        if not check_design(d["rows"], 9, 3):
            raise SystemExit("generated matrix is not a symmetric 2-(25,9,3) design")
    gh = labelg([g6(*design_graph(d["rows"])) for d in gen])
    gdual = labelg([g6(*design_graph(transpose(d["rows"]))) for d in gen])
    gaut = grpsizes([design_graph(d["rows"]) for d in gen])
    c1 = len(gen) == 78 and len(set(gh)) == 78
    print("control 1: %d generated matrices, %d isomorphism classes: %s" % (len(gen), len(set(gh)), "PASS" if c1 else "FAIL"))
    ok &= c1
    sp = read_matrices(spencep, 25)
    for m in sp:
        if not check_design(m, 9, 3):
            raise SystemExit("Spence matrix is not a design")
    sh = labelg([g6(*design_graph(m)) for m in sp])
    saut = grpsizes([design_graph(m) for m in sp])
    nontriv = set(h for h, a in zip(gh, gaut) if a > 1)
    dist = {}
    for a in gaut:
        dist[a] = dist.get(a, 0) + 1
    want = {1: 38, 2: 10, 3: 16, 4: 4, 6: 2, 8: 2, 12: 4, 24: 2}
    c2 = (len(sp) == 40 and len(set(sh)) == 40 and len(nontriv) == 40 and nontriv == set(sh) and dist == want
          and all(a > 1 for a in saut))
    print("control 2: Spence matrices %d, classes %d; generated classes with non-trivial group %d; the two sets of "
          "classes are equal: %s; |Aut| distribution %s: %s" % (len(sp), len(set(sh)), len(nontriv), nontriv == set(sh),
                                                             dict(sorted(dist.items())), "PASS" if c2 else "FAIL"))
    ok &= c2
    c3 = set(gdual) == set(gh)
    selfdual = sum(1 for h, hd in zip(gh, gdual) if h == hd)
    print("control 3: closed under duality: %s; self-dual %d, dual pairs %d: %s" % (c3, selfdual, (78 - selfdual) // 2,
                                                                                  "PASS" if c3 else "FAIL"))
    ok &= c3
    # mass formula
    T = [json.loads(l) for l in open(tp) if l.strip()]
    tgraphs = []
    for t in T:
        edges = [(p, 9 + x) for x, bl in enumerate(t["blocks"]) for p in bl]
        tgraphs.append((33, edges))
    th = labelg([g6(n, e) for n, e in tgraphs])
    taut = grpsizes(tgraphs)
    tname = {h: t["name"] for h, t in zip(th, T)}
    if len(tname) != 36:
        raise SystemExit("derived designs not pairwise non-isomorphic")
    nsol = {json.loads(l)["derived"]: json.loads(l)["solutions"] for l in open(logp) if l.strip()}
    lines = []
    for d in gen:
        for b in range(25):
            n, e = derived_graph(d["rows"], b)
            lines.append(g6(n, e))
    dh = labelg(lines)
    mass = {t["name"]: Fraction(0) for t in T}
    blocks_by_T = {t["name"]: 0 for t in T}
    der = []
    for x, d in enumerate(gen):
        names = []
        for b in range(25):
            h = dh[25 * x + b]
            if h not in tname:
                raise SystemExit("derived design not in the list of 36")
            names.append(tname[h])
            mass[tname[h]] += Fraction(1, gaut[x])
            blocks_by_T[tname[h]] += 1
        der.append(names)
    c4 = True
    for t, a in zip(T, taut):
        lhs = nsol[t["name"]]
        rhs = a * mass[t["name"]]
        good = (rhs == lhs)
        c4 &= good
        print("  mass %s |Aut(T)|=%d blocks with this derived design=%d  search solutions=%d  formula=%s  %s" % (
            t["name"], a, blocks_by_T[t["name"]], lhs, rhs, "ok" if good else "MISMATCH"))
    print("control 4: mass formula for all 36 derived designs: %s" % ("PASS" if c4 else "FAIL"))
    ok &= c4
    # final numbered list of complements
    byhash = {h: x for x, h in enumerate(gh)}
    order = []
    for t, m in enumerate(sp, 1):
        order.append((t, m, sh[t - 1], "spence"))
    rest = sorted(h for h, a in zip(gh, gaut) if a == 1)
    for t, h in enumerate(rest, 41):
        order.append((t, gen[byhash[h]]["rows"], h, "generated"))
    num = {h: t for t, m, h, src in order}
    with open(outp, "w") as out, open(censusp, "w") as cen:
        cen.write("number\tname\taut\tselfdual\tdual\tsource\tcanon_2_25_9_3\n")
        for t, m, h, src in order:
            x = byhash[h]
            c = complement(m)
            if not check_design(c, 16, 10):
                raise SystemExit("complement is not a 2-(25,16,10) design")
            dual = num[gdual[x]]
            rec = {"name": "d25_%02d" % t, "v": 25, "k": 16, "lam": 10, "rows": c, "aut": gaut[x], "dual": "d25_%02d" % dual,
                   "selfdual": dual == t, "source": src, "canon_2_25_9_3": h}
            out.write(json.dumps(rec) + "\n")
            cen.write("%d\td25_%02d\t%d\t%s\td25_%02d\t%s\t%s\n" % (t, t, gaut[x], "yes" if dual == t else "no", dual, src, h))
    print("wrote", outp, "and", censusp)
    print("ALL CONTROLS", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
