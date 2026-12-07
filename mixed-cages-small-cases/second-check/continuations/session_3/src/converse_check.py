#!/usr/bin/env python3
"""converse_check.py SRC OUT.json SECONDS GRAPH.json ... -- is a graph isomorphic to its converse?
Decided by the canonical form of the bundle (mc_graph.canon, individualisation and refinement) of the
graph and of its converse; a time limit per graph (undecided when it is reached).  A first version of this check, a plain
backtracking search, did not decide the product graphs within two million nodes and was replaced by this one."""
import json, os, signal, sys
src, out, limit = sys.argv[1], sys.argv[2], int(sys.argv[3])
sys.path.insert(0, src)
import mc_graph as mg
class TO(Exception): pass
def h(*a): raise TO()
signal.signal(signal.SIGALRM, h)
res = []
for path in sys.argv[4:]:
    d = json.load(open(path))
    n = d["n"]
    R = mg.relation({"n": n, "edges": d["edges"], "arcs": d["arcs"]})
    T = [[{0: 0, 1: 1, 2: 3, 3: 2}[R[i][j]] for j in range(n)] for i in range(n)]
    try:
        signal.alarm(limit)
        v = "isomorphic to its converse" if mg.canon(R) == mg.canon(T) else "NOT isomorphic to its converse"
        signal.alarm(0)
    except TO:
        v = "undecided (time limit %d s)" % limit
    row = {"graph": os.path.basename(path).replace(".json", ""), "n": n, "r": d.get("r"), "z": d.get("z"), "g": d.get("g"), "converse": v}
    res.append(row)
    print(json.dumps(row), flush=True)
    json.dump(res, open(out, "w"), indent=1)
