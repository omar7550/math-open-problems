#!/usr/bin/env python3
"""
test_bundle_sb.py -- empirical test of the symmetry breaking of the AUDITED encoder
(a read-only copy of the bundle's src/encoder.py, given as argv[1] = its directory).

For each small parameter set, all models of the audited formula are enumerated
(projected on its primary variables) for a list of option settings, every model is
checked from the definition with the audit verifier, and the set of isomorphism
classes (audit canonical form) is compared with a reference set computed with the
AUDIT encoder without any lex-leader constraint:
  * settings without arc reversal: the class sets must be equal;
  * settings with arc reversal: every reference class, or its converse, must be
    present, and nothing outside the reference set may appear.
usage: test_bundle_sb.py BUNDLE_SRC_DIR SUITE [LIMIT] [TIMEOUT]
"""
import io, itertools, json, os, subprocess, sys, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mc_graph as mg
import mc_run
BUNDLE = sys.argv[1]
sys.path.insert(0, BUNDLE)
import encoder as benc      # the audited encoder

SUITES = {
 "tiny": [(6,1,1,4), (8,1,1,5), (8,2,1,4), (8,1,2,4), (10,1,1,6), (10,1,2,5)],
 "g4": [(8,1,1,4), (9,2,1,4), (10,2,1,4), (10,1,2,4), (12,2,2,4)],
 "g5": [(10,1,1,5), (12,1,1,5), (12,1,2,5), (13,2,1,5), (14,2,1,5), (15,2,1,5), (16,1,3,5), (18,1,4,5), (19,2,2,5)],
 "g6": [(12,1,1,6), (18,2,1,6), (12,1,2,6), (14,1,1,6), (19,2,1,6), (14,1,2,6), (20,2,1,6)],
 "g5b": [(16,1,3,5), (19,2,2,5), (15,2,1,5), (18,1,4,5)],
}
# (root_mode, sym_break, use_reversal, card_method, lex_pair_order)
SETTINGS = [
 ("eb", "none", False, "seq", "row_major"),
 ("eb", "lex_max", False, "seq", "row_major"),
 ("eb", "lex_max", True, "tot", "row_major"),
 ("eb", "lex_max", True, "seq", "row_major"),
 ("eb", "lex_min", False, "tot", "rev_row_major"),
 ("eb", "lex_min", False, "seq", "rev_row_major"),
 ("eb", "lex_min", False, "seq", "row_major"),
 ("eb", "lex_min", False, "tot", "row_major"),
 ("eb", "lex_min", True, "tot", "rev_row_major"),
 ("vertex_star", "none", False, "seq", "row_major"),
 ("vertex_star", "lex_max", False, "seq", "row_major"),
 ("vertex_star", "lex_max", False, "tot", "row_major"),
 ("vertex_star", "lex_max", True, "tot", "row_major"),
]

def enum_bundle(n, r, z, g, setting, limit, timeout):
    root, sym, rev, card, order = setting
    try:
        enc = benc.MixedCageEncoder(n=n, r=r, z=z, g=g, root_mode=root, sym_break=sym,
                                    use_reversal=rev, card_method=card, lex_pair_order=order)
    except ValueError as ex:
        return "n/a (%s)" % ex, 0, None
    nproj = max(max(enc.E.values()), max(enc.A.values()))
    assert sorted(list(enc.E.values()) + list(enc.A.values())) == list(range(1, nproj + 1))
    with tempfile.TemporaryDirectory(dir=os.environ.get("MC_TMP")) as wd:
        cnf = os.path.join(wd, "b.cnf")
        with open(cnf, "w") as f:
            f.write("p cnf %d %d\n" % (enc.cnf.num_vars, len(enc.cnf.clauses)))
            for cl in enc.cnf.clauses:
                f.write(" ".join(map(str, cl)) + " 0\n")
        try:
            out = subprocess.run([os.path.join(HERE, "enum_all"), cnf, str(nproj), str(limit)],
                                 capture_output=True, text=True, check=True, timeout=timeout).stdout.splitlines()
        except subprocess.TimeoutExpired:
            return "TIMEOUT", 0, None
    if not out[-1].startswith("c exhausted"):
        return "LIMIT", len(out) - 1, None
    E = {v: k for k, v in enc.E.items()}
    A = {v: k for k, v in enc.A.items()}
    classes = {}
    for line in out[:-1]:
        tv = [int(x) for x in line.split()]
        G = {"n": n, "edges": [list(E[x]) for x in tv if x in E], "arcs": [list(A[x]) for x in tv if x in A]}
        R = mg.relation(G)
        if any((row.count(1), row.count(2), row.count(3)) != (r, z, z) for row in R):
            return "INVALID MODEL (degrees)", len(out) - 1, None
        gi = mg.girth(R, limit=g)
        if gi is not None and gi < g:
            return "INVALID MODEL (girth %d)" % gi, len(out) - 1, None
        classes.setdefault(mg.canon(R), G)
    return "ok", len(out) - 1, classes

def reference(n, r, z, g, limit):
    for root, lex in (("none", ""), ("star", ""), ("eb", ""), ("eb", "X")):
        if root == "none" and n > 8:
            continue
        if root == "star" and n > 10:      # too many labelled solutions; use the tree
            continue
        res, cl, hi = mc_run.cmd_enum(n, r, z, g, root, lex, limit)
        if res["status"].startswith("c exhausted") and not res["invalid_models"]:
            allc = dict(cl); allc.update(hi)
            return "audit:%s%s" % (root, "+" + lex if lex else ""), res["labelled"], allc
    return None, 0, None

def main():
    suite = sys.argv[2]
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
    timeout = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    for (n, r, z, g) in SUITES[suite]:
        t = time.time()
        refname, reflab, ref = reference(n, r, z, g, limit)
        if ref is None:
            print("(%d,%d,%d) n=%d: no reference within the limit -- skipped" % (r, z, g, n), flush=True)
            continue
        conv = {c: mg.canon(mg.reverse(G)) for c, G in ref.items()}
        selfconv = sum(1 for c in ref if conv[c] == c)
        print("(%d,%d,%d) n=%d reference %s: %d labelled, %d classes (girth>=%d), %d self-converse [%.0fs]" % (
            r, z, g, n, refname, reflab, len(ref), g, selfconv, time.time() - t), flush=True)
        for s in SETTINGS:
            t = time.time()
            st, lab, cl = enum_bundle(n, r, z, g, s, limit, timeout)
            name = "%s/%s/%s/%s/%s" % (s[0], s[1], "rev" if s[2] else "norev", s[3], s[4])
            if cl is None:
                print("    %-48s %s (%d models)" % (name, st, lab), flush=True)
                continue
            got = set(cl)
            extra = got - set(ref)
            if s[2]:
                lost = [c for c in ref if c not in got and conv[c] not in got]
            else:
                lost = [c for c in ref if c not in got]
            verdict = "PASS" if not lost and not extra else "FAIL: lost %d classes, %d unexpected" % (len(lost), len(extra))
            print("    %-48s %6d labelled %4d classes  %s [%.0fs]" % (name, lab, len(got), verdict, time.time() - t), flush=True)

main()
