#!/usr/bin/env python3
"""compare_own.py CERTS_DIR OWN.json -- is the (2,3,5)-graph on 24 vertices found by the
audit encoder isomorphic to one of the 24 graphs of the bundle (or to a converse)?"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mc_graph as mg
d = json.load(open(os.path.join(sys.argv[1], "mixed_2_3_5_n24_found24.json")))
G = json.load(open(sys.argv[2]))
print("own graph:", mg.check(G, 2, 3, 5)[1])
c = mg.canon(G); cr = mg.canon(mg.reverse(G))
cs = [mg.canon(H) for H in d["graphs"]]
print("isomorphic to bundle graph number:", [i for i, x in enumerate(cs) if x == c] or "none")
print("converse isomorphic to bundle graph number:", [i for i, x in enumerate(cs) if x == cr] or "none")
print("self-converse:", c == cr)
