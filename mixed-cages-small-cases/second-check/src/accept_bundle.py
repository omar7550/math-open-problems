#!/usr/bin/env python3
"""
accept_bundle.py -- full-scale positive test of the AUDITED encoder's symmetry
breaking.  For a known (r,z,g)-mixed graph H on n vertices and an option setting of
the audited encoder, ask a SAT solver for a model of

      audited formula(n,r,z,g,setting)  AND  "the graph is a relabelling of H"

(with arc reversal switched on: of H or of its converse).  A sound symmetry breaking
must keep such a model for every H.  The model returned by the solver is then
checked clause by clause against the audited formula alone, decoded, verified from
the definition and compared with H by canonical form.
usage: accept_bundle.py BUNDLE_SRC_DIR CERTS_DIR
"""
import json, os, subprocess, sys, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mc_graph as mg
sys.path.insert(0, sys.argv[1])
import encoder as benc
C = sys.argv[2]

SETTINGS = [
 ("eb", "lex_max", True, "tot", "row_major"),
 ("eb", "lex_max", False, "seq", "row_major"),
 ("eb", "lex_min", False, "tot", "rev_row_major"),
 ("eb", "lex_min", False, "seq", "rev_row_major"),
 ("eb", "lex_min", False, "tot", "row_major"),
 ("eb", "lex_min", False, "seq", "row_major"),
 ("vertex_star", "lex_max", False, "seq", "row_major"),
 ("vertex_star", "lex_max", False, "tot", "row_major"),
]

def iso_clauses(enc, H, nv):
    n = enc.n
    rel = {}
    for u, v in H["edges"]:
        rel[(u, v)] = rel[(v, u)] = "e"
    for u, v in H["arcs"]:
        rel[(u, v)] = "f"; rel[(v, u)] = "b"
    M = [[nv + i * n + j + 1 for j in range(n)] for i in range(n)]
    cl = []
    for i in range(n):
        cl.append(M[i]); cl.append([M[j][i] for j in range(n)])
        for j in range(n):
            for k in range(j + 1, n):
                cl.append([-M[i][j], -M[i][k]]); cl.append([-M[j][i], -M[k][i]])
    for i in range(n):
        for k in range(i + 1, n):
            e, a, b = enc.E[(i, k)], enc.A[(i, k)], enc.A[(k, i)]
            for j in range(n):
                for l in range(n):
                    if j == l:
                        continue
                    t = rel.get((j, l)); pre = [-M[i][j], -M[k][l]]
                    if t == "e": cl.append(pre + [e])
                    elif t == "f": cl.append(pre + [a])
                    elif t == "b": cl.append(pre + [b])
                    else:
                        cl.append(pre + [-e]); cl.append(pre + [-a]); cl.append(pre + [-b])
    return cl, nv + n * n

def accept(enc, H, wd):
    extra, nv = iso_clauses(enc, H, enc.cnf.num_vars)
    cnf = os.path.join(wd, "a.cnf")
    with open(cnf, "w") as f:
        f.write("p cnf %d %d\n" % (nv, len(enc.cnf.clauses) + len(extra)))
        for cl in enc.cnf.clauses:
            f.write(" ".join(map(str, cl)) + " 0\n")
        for cl in extra:
            f.write(" ".join(map(str, cl)) + " 0\n")
    p = subprocess.run(["cadical", "-q", cnf], capture_output=True, text=True)
    if p.returncode == 20:
        return "REJECTED"
    if p.returncode != 10:
        return "unknown"
    model = set()
    for line in p.stdout.splitlines():
        if line.startswith("v"):
            model.update(int(x) for x in line.split()[1:] if int(x) > 0)
    for cl in enc.cnf.clauses:                      # the audited formula alone
        if not any((l > 0 and l in model) or (l < 0 and -l not in model) for l in cl):
            return "MODEL VIOLATES A CLAUSE"
    G = enc.decode_model(model)
    ok, msg = mg.check(G, enc.r, enc.z, enc.g)
    if not ok:
        return "DECODED GRAPH INVALID: " + msg
    if mg.canon(G) != mg.canon(H):
        return "DECODED GRAPH NOT ISOMORPHIC"
    return "accepted"

def main():
    jobs = []
    d = json.load(open(os.path.join(C, "mixed_2_3_5_n24_found24.json")))
    for i, G in enumerate(d["graphs"]):
        jobs.append(("(2,3,5) n=24 graph %d" % i, (24, 2, 3, 5), G))
    jobs.append(("(2,3,5) n=24 circulant", (24, 2, 3, 5), json.load(open(os.path.join(C, "mixed_2_3_5_n24_circulant.json")))))
    jobs.append(("(2,3,5) n=25", (25, 2, 3, 5), json.load(open(os.path.join(C, "mixed_2_3_5_n25.json")))))
    jobs.append(("(1,6,5) n=26", (26, 1, 6, 5), json.load(open(os.path.join(C, "mixed_1_6_5_n26.json")))))
    jobs.append(("(2,3,6) n=30", (30, 2, 3, 6), json.load(open(os.path.join(C, "mixed_2_3_6_n30.json")))))
    encs = {}
    tot = {}
    t0 = time.time()
    for name, (n, r, z, g), H in jobs:
        H = {"n": H["n"], "edges": H["edges"], "arcs": H["arcs"]}
        row = []
        for s in SETTINGS:
            key = (n, r, z, g) + s
            if key not in encs:
                encs[key] = benc.MixedCageEncoder(n=n, r=r, z=z, g=g, root_mode=s[0], sym_break=s[1],
                                                  use_reversal=s[2], card_method=s[3], lex_pair_order=s[4])
            enc = encs[key]
            with tempfile.TemporaryDirectory(dir=os.environ.get("MC_TMP")) as wd:
                res = accept(enc, H, wd)
                if res == "REJECTED" and s[2]:
                    res2 = accept(enc, mg.reverse(H), wd)
                    res = "accepted (converse)" if res2 == "accepted" else "REJECTED (graph and converse): " + res2
            row.append(res)
            tot[res] = tot.get(res, 0) + 1
        print("%-26s %s  [%.0fs]" % (name, " | ".join(row), time.time() - t0), flush=True)
    print("settings:", " | ".join("/".join(map(str, s)) for s in SETTINGS))
    print("totals:", tot)

main()
