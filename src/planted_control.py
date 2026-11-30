#!/usr/bin/env python3
"""Planted control for the row search: relabelled copies of the one design known to have signings.
The rows and columns of design d25_02 are permuted at random (seeded), which gives designs isomorphic to d25_02 in
unfamiliar labellings; each must have exactly 64 signings in tree-normal form for every root.
usage: planted_control.py DESIGNS.jsonl OUT_DESIGNS.jsonl N SEED     (writes N relabelled copies named plantNN)"""
import json
import random
import sys

src, outp, n, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
d = next(json.loads(l) for l in open(src) if json.loads(l)["name"] == "d25_02")
rng = random.Random(seed)
with open(outp, "w") as out:
    for t in range(n):
        pr = list(range(25)); pc = list(range(25))
        rng.shuffle(pr); rng.shuffle(pc)
        rows = ["".join(d["rows"][pr[i]][pc[c]] for c in range(25)) for i in range(25)]
        out.write(json.dumps({"name": "plant%02d" % t, "v": 25, "k": 16, "lam": 10, "rows": rows,
                              "row_perm": pr, "col_perm": pc}) + "\n")
print(n, "relabelled copies written")
