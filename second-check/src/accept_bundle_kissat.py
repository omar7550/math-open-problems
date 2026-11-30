#!/usr/bin/env python3
"""
accept_bundle_kissat.py -- the same test as accept_bundle.py with kissat as the solver
(written after CaDiCaL 3.1.0 was seen to print witnesses that do not list every
variable) and a fixed list of cases: the six cases that accept_bundle.py could not
decide, then the witnesses on 26, 30 and 25 vertices.  A witness that does not list
every variable is reported as such, never read as "false".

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
    p = subprocess.run(["kissat", "-q", "--time=%d" % TIME, cnf], capture_output=True, text=True)
    if p.returncode == 20:
        return "REJECTED"
    if p.returncode != 10:
        return "unknown (no answer in %d s)" % TIME
    model = set()
    listed = set()
    for line in p.stdout.splitlines():
        if line.startswith("v"):
            for x in line.split()[1:]:
                x = int(x)
                if x:
                    listed.add(abs(x))
                    if x > 0:
                        model.add(x)
    if len(listed) != nv:
        return "INCOMPLETE WITNESS (%d of %d variables)" % (len(listed), nv)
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

TIME = int(os.environ.get('ACCEPT_TIME', '300'))

def main():
    d = json.load(open(os.path.join(C, "mixed_2_3_5_n24_found24.json")))
    circ = json.load(open(os.path.join(C, "mixed_2_3_5_n24_circulant.json")))
    g26 = json.load(open(os.path.join(C, "mixed_1_6_5_n26.json")))
    g30 = json.load(open(os.path.join(C, "mixed_2_3_6_n30.json")))
    g25 = json.load(open(os.path.join(C, "mixed_2_3_5_n25.json")))
    jobs = [("(2,3,5) n=24 graph 10", (24, 2, 3, 5), d["graphs"][10], [2]),
            ("(2,3,5) n=24 graph 17", (24, 2, 3, 5), d["graphs"][17], [2]),
            ("(2,3,5) n=24 graph 19", (24, 2, 3, 5), d["graphs"][19], [2]),
            ("(2,3,5) n=24 circulant", (24, 2, 3, 5), circ, [2]),
            ("(2,3,5) n=24 graph 14", (24, 2, 3, 5), d["graphs"][14], [7]),
            ("(2,3,5) n=24 graph 21", (24, 2, 3, 5), d["graphs"][21], [7]),
            ("(1,6,5) n=26", (26, 1, 6, 5), g26, [0, 6, 3, 1, 2, 4, 5, 7]),
            ("(2,3,6) n=30", (30, 2, 3, 6), g30, [0, 3, 4, 5, 1, 2]),
            ("(2,3,5) n=25", (25, 2, 3, 5), g25, [0, 1, 2, 3, 4, 5, 6, 7])]
    if len(sys.argv) > 3:      # optional: only the jobs whose name contains argv[3], option sets argv[4]
        jobs = [(a, b, c, [int(x) for x in sys.argv[4].split(',')]) for a, b, c, d in jobs if sys.argv[3] in a]
    encs = {}
    tot = {}
    t0 = time.time()
    for name, (n, r, z, g), H, which in jobs:
        H = {"n": H["n"], "edges": H["edges"], "arcs": H["arcs"]}
        for si in which:
            s = SETTINGS[si]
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
            tot[res] = tot.get(res, 0) + 1
            print("%-24s %-46s %s  [%.0fs]" % (name, "/".join(map(str, s)), res, time.time() - t0), flush=True)
    print("totals:", tot)

main()
