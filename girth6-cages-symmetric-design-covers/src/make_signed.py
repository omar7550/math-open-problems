#!/usr/bin/env python3
"""Turn the SAT lines of a z2_cms.py result file into a signed design list for 'lift:G'.
usage: make_signed.py DESIGNS.jsonl CMS_RESULTS.jsonl OUT.jsonl"""
import json
import sys

designs = {}
for l in open(sys.argv[1]):
    if l.strip():
        d = json.loads(l)
        designs[d["name"]] = d
n = 0
seen = set()
with open(sys.argv[3], "w") as out:
    for l in open(sys.argv[2]):
        if not l.strip():
            continue
        r = json.loads(l)
        if r.get("verdict") == "SAT" and "signing" in r and r.get("verify") == "PASS" and r["design"] not in seen:
            seen.add(r["design"])
            rec = dict(designs[r["design"]])
            rec["name"] = r["design"] + "#s0"
            rec["z2"] = r["signing"]
            out.write(json.dumps(rec) + "\n")
            n += 1
print("signed designs:", n)
