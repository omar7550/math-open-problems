#!/usr/bin/env python3
"""check_24.py CERTS_DIR -- the 24 graphs of mixed_2_3_5_n24_found24.json:
valid from the definition (audit verifier), pairwise non-isomorphic (audit
canonical form, with a relabelling self-test), plus the other witnesses."""
import json, os, random, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mc_graph as mg
C = sys.argv[1]
random.seed(20261130)

def relabel(G, p):
    return {"n": G["n"], "edges": [[p[u], p[v]] for u, v in G["edges"]], "arcs": [[p[u], p[v]] for u, v in G["arcs"]]}

d = json.load(open(os.path.join(C, "mixed_2_3_5_n24_found24.json")))
canons, allok, t = [], True, time.time()
for i, G in enumerate(d["graphs"]):
    ok, msg = mg.check(G, 2, 3, 5)
    c = mg.canon(G)
    p = list(range(G["n"])); random.shuffle(p)
    inv = mg.canon(relabel(G, p)) == c
    sc = mg.canon(mg.reverse(G)) == c
    allok &= ok and inv
    canons.append(c)
    print("graph %2d: %s | canon stable under random relabelling: %s | self-converse: %s [%.0fs]" % (i, msg, inv, sc, time.time() - t), flush=True)
print("all 24 valid and canon self-test passed:", allok)
print("distinct canonical forms: %d of %d" % (len(set(canons)), len(canons)))
conv_closed = None
for name, par in (("mixed_2_3_5_n24_circulant.json", (2, 3, 5)), ("mixed_2_3_5_n24_witness1.json", (2, 3, 5)),
                  ("mixed_2_3_5_n24_witness2.json", (2, 3, 5)), ("mixed_2_3_5_n25.json", (2, 3, 5)),
                  ("mixed_1_6_5_n26.json", (1, 6, 5)), ("mixed_2_3_6_n30.json", (2, 3, 6))):
    G = json.load(open(os.path.join(C, name)))
    ok, msg = mg.check(G, *par)
    extra = ""
    if G["n"] == 24:
        c = mg.canon(G)
        extra = " | index among the 24: %s" % ([i for i, x in enumerate(canons) if x == c] or "not present")
    print("%s: %s%s" % (name, msg, extra), flush=True)
