#!/usr/bin/env python3
"""Summarise all result files: per file, mode and solver the SAT / UNSAT / UNKNOWN counts,
proof status, and time statistics.  Also lists every non-UNSAT line of the open cases.
usage: summarize.py OUTDIR"""
import glob
import json
import os
import sys
from collections import defaultdict


def main():
    outdir = sys.argv[1]
    rows = defaultdict(lambda: defaultdict(int))
    times = defaultdict(list)
    notes = []
    for path in sorted(glob.glob(os.path.join(outdir, "*.jsonl"))):
        fn = os.path.basename(path)
        for line in open(path):
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except Exception:
                continue
            if "verdict" not in r:
                continue
            key = (fn, r.get("mode", "?"), r.get("solver", "?"), "dual" if r.get("dual", True) else "nodual")
            v = r["verdict"]
            rows[key][v] += 1
            if r.get("proof") not in (None, "none"):
                rows[key]["proof:" + r["proof"]] += 1
            if v == "SAT" and "verify" in r:
                rows[key]["verify:" + str(r["verify"])[:4]] += 1
            if "seconds" in r:
                times[key].append(r["seconds"])
            if v in ("SAT", "UNKNOWN", "ERROR") and not fn.startswith("controls") and r.get("mode") != "gf2":
                notes.append("%s  %s  %s  %s  %s  %ss %s" % (fn, r.get("design"), r.get("mode"), r.get("solver"), v,
                                                           r.get("seconds"), r.get("verify", r.get("error", ""))))
    print("%-28s %-16s %-16s %-7s %s" % ("file", "mode", "solver", "enc", "counts / max seconds"))
    for key in sorted(rows):
        c = rows[key]
        ts = times.get(key, [0])
        print("%-28s %-16s %-16s %-7s %s  max_s=%.1f sum_s=%.0f" % (key + (dict(sorted(c.items())), max(ts), sum(ts))))
    print()
    print("non-UNSAT lines outside the controls:")
    for n in notes:
        print(" ", n)


if __name__ == "__main__":
    main()
