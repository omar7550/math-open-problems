#!/usr/bin/env python3
"""Task lists for run_batch.py.
usage: make_tasks.py DESIGNS.jsonl OUT.jsonl --names A,B,... (or --all) --variants E2:dual:0,E1:dual:0 --time T [--enum N]
A variant is ENC:dual|nodual:ROOT."""
import argparse
import json

ap = argparse.ArgumentParser()
ap.add_argument("designs")
ap.add_argument("out")
ap.add_argument("--names", default="")
ap.add_argument("--all", action="store_true")
ap.add_argument("--variants", default="E2:dual:0")
ap.add_argument("--time", type=int, default=3600)
ap.add_argument("--enum", type=int, default=0)
a = ap.parse_args()
des = {}
order = []
for l in open(a.designs):
    if l.strip():
        d = json.loads(l)
        des[d["name"]] = d
        order.append(d["name"])
names = order if a.all else a.names.split(",")
n = 0
with open(a.out, "w") as out:
    for var in a.variants.split(","):
        enc, du, root = var.split(":")
        for nm in names:
            d = des[nm]
            t = {"name": nm, "rows": d["rows"], "k": d["k"], "lam": d["lam"], "enc": enc, "dual": du == "dual",
                 "root": int(root), "time": a.time}
            if a.enum:
                t["enum"] = a.enum
            out.write(json.dumps(t) + "\n")
            n += 1
print(n, "tasks written to", a.out)
