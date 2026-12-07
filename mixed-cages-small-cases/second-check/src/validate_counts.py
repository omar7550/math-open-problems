#!/usr/bin/env python3
"""validate_counts.py -- enumerate with several symmetry-breaking tiers of the audit
encoder and compare (a) the tiers with each other (set of isomorphism classes) and
(b) the number of classes with the published count where there is one.
usage: validate_counts.py SUITE"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mc_run

SUITES = {
 # (n, r, z, g, published count or None, modes)
 "g3": [(4,1,1,3,1), (6,1,2,3,4), (5,2,1,3,1), (7,2,2,3,9), (6,3,1,3,2), (7,4,1,3,2), (8,5,1,3,3), (9,6,1,3,4)],
 "g3x": [(6,1,1,3,None), (8,1,1,3,None), (6,2,1,3,None), (7,2,1,3,None), (8,1,2,3,None), (8,2,2,3,None), (7,3,1,3,None)],
 "g4": [(6,1,1,4,None), (8,1,1,4,None), (10,1,1,4,None), (8,1,2,4,None), (10,1,2,4,None), (8,2,1,4,None), (9,2,1,4,None), (10,2,1,4,None), (12,2,2,4,None)],
 "g5": [(8,1,1,5,1), (10,1,1,5,None), (12,1,1,5,None), (10,1,2,5,1), (12,1,2,5,None), (14,1,2,5,None), (16,1,3,5,1), (18,1,4,5,1),
        (12,2,1,5,0), (13,2,1,5,1), (14,2,1,5,None), (15,2,1,5,None), (16,2,1,5,None), (18,2,2,5,0), (19,2,2,5,1)],
 "g6": [(10,1,1,6,1), (12,1,1,6,None), (14,1,1,6,None), (12,1,2,6,1), (14,1,2,6,None), (18,2,1,6,3), (19,2,1,6,None), (20,2,1,6,None)],
}
MODES = {"none": ("none", ""), "star": ("star", ""), "eb": ("eb", ""), "ebX": ("eb", "X"), "ebXT": ("eb", "XT")}

def main():
    suite = sys.argv[1]
    modes = sys.argv[2].split(",") if len(sys.argv) > 2 else ["eb", "ebX", "ebXT"]
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 200000
    for (n, r, z, g, pub) in SUITES[suite]:
        ref = None
        line = []
        verdict = "ok"
        for m in modes:
            root, lex = MODES[m]
            res, cl, hi = mc_run.cmd_enum(n, r, z, g, root, lex, limit)
            if not res["status"].startswith("c exhausted"):
                line.append("%s:LIMIT(%d)" % (m, res["labelled"]))
                continue
            if res["invalid_models"]:
                verdict = "INVALID MODELS"
            allc = set(cl) | set(hi)
            line.append("%s:%d lab/%d cls(=g)/%d cls(>g) %.1fs" % (m, res["labelled"], len(cl), len(hi), res["sec"]))
            if ref is None:
                ref = (set(cl), set(hi))
            elif ref != (set(cl), set(hi)):
                verdict = "MISMATCH BETWEEN TIERS"
            if pub is not None and len(cl) != pub:
                verdict = "MISMATCH WITH PAPER (%d)" % pub
        print("(%d,%d,%d) n=%d paper=%s | %s | %s" % (r, z, g, n, pub, "; ".join(line), verdict), flush=True)

main()
