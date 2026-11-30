#!/usr/bin/env python3
"""|Aut| and vertex orbits of a graph given as an edge list file (first line 'V E'), with dreadnaut.
usage: graph_aut.py edges.txt [edges2.txt ...]"""
import re
import subprocess
import sys

for path in sys.argv[1:]:
    with open(path) as f:
        V, E = map(int, f.readline().split())
        adj = [[] for _ in range(V)]
        for line in f:
            if line.strip():
                a, b = map(int, line.split())
                adj[a].append(b)
    cmds = ["n=%d g" % V] + [" ".join(map(str, adj[u])) + (";" if u < V - 1 else ".") for u in range(V)] + ["x", "q"]
    out = subprocess.run(["dreadnaut"], input="\n".join(cmds) + "\n", capture_output=True, text=True).stdout
    g = re.search(r"grpsize=([0-9.e+]+)", out)
    o = re.search(r"(\d+) orbits?", out)
    print(path.split("/")[-1], "V=%d" % V, "|Aut| =", g.group(1) if g else "?", "orbits:", o.group(1) if o else "?")
