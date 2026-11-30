#!/usr/bin/env python3
"""Cross-checks between row-search runs (status lines written by rowsearch_check.py).
1. Runs of the two programs on the same input (same design, same root, same row order) must have identical
   numbers of survivors at every level.
2. All complete runs of a design must report the same number of signings (the number of signings in tree-normal
   form does not depend on the root).
usage: compare_runs.py ROWSEARCH_STATUS.jsonl      exit 0 iff both hold"""
import json
import sys

recs = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
by = {}
for r in recs:
    if r.get("complete"):
        by.setdefault(r["design"], []).append(r)
bad = 0
same_input = 0
for d, rs in sorted(by.items()):
    if len(set(r["solutions"] for r in rs)) != 1:
        bad += 1
        print(d, "DIFFERENT NUMBERS OF SIGNINGS", [(r["solver"], r["root"], r["solutions"]) for r in rs])
    groups = {}
    for r in rs:
        groups.setdefault((r["root"], json.dumps(r["order"])), []).append(r)
    for key, g in groups.items():
        progs = set(x["solver"] for x in g)
        if len(progs) > 1:
            same_input += 1
            if len(set(x["surv"] for x in g)) != 1:
                bad += 1
                print(d, "root", key[0], "SURVIVOR COUNTS DIFFER BETWEEN THE PROGRAMS")
runs = sum(len(v) for v in by.values())
print("designs with complete runs: %d; complete runs: %d; designs with at least 2 complete runs: %d, at least 3: %d" % (
    len(by), runs, sum(1 for v in by.values() if len(v) >= 2), sum(1 for v in by.values() if len(v) >= 3)))
print("designs run by both programs on the same input: %d" % same_input)
print("designs with a signing:", {d: rs[0]["solutions"] for d, rs in by.items() if rs[0]["solutions"]})
print("COMPARE", "PASS" if not bad else "FAIL")
sys.exit(1 if bad else 0)
