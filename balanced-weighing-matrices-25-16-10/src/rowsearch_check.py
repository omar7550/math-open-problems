#!/usr/bin/env python3
"""Reads the output of rowsearch (SOL and DONE lines), checks every solution in integers (M M^T = M^T M = k I on the
support of the design) and writes the signings as JSON lines in the format of the SAT enumeration.
usage: rowsearch_check.py DESIGNS.jsonl ROWSEARCH_OUTPUT OUT_SIGNINGS.jsonl OUT_STATUS.jsonl [--transposed]
                          [--program NAME] [--prep PREP.jsonl[:RANK]] [--host HOST] [--tag TAG]
--program, --host: recorded in the status lines.  --prep: the JSON lines printed by rowsearch_prep.py for the input
(root, row order, estimates) are attached to the status lines (RANK selects the lines with that rank field).
--tag TAG is appended to the names of the signings (NAME#TAGn), so that runs can be told apart.
With --transposed the design names in the output carry the suffix T and belong to the transposed matrices; the
signings are transposed back, so that they are signings of the listed design (not in tree-normal form).
Exit 0 iff every solution passes."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bw_sat import check_signing  # noqa: E402


def main():
    desp, inp, outp, statp = sys.argv[1:5]
    opts = sys.argv[5:]
    transposed = "--transposed" in opts

    def opt(name, default=None):
        return opts[opts.index(name) + 1] if name in opts else default

    program, host, tag = opt("--program", "rowsearch"), opt("--host", ""), opt("--tag", "r")
    prep = {}
    if opt("--prep"):
        pp = opt("--prep").split(":")
        for l in open(pp[0]):
            if l.strip():
                r = json.loads(l)
                if len(pp) > 1 and str(r.get("rank", 0)) != pp[1]:
                    continue
                prep[r["design"]] = r
    des = {}
    for l in open(desp):
        if l.strip():
            d = json.loads(l)
            des[d["name"]] = d
    count, bad, seg = {}, 0, {}
    with open(outp, "a") as out, open(statp, "a") as st:
        for line in open(inp):
            f = line.split()
            if not f:
                continue
            if f[0] == "SOL":
                label = f[1]
                nm = label[:-1] if transposed else label
                rows = des[nm]["rows"]
                v = len(rows)
                w = list(map(int, f[2:2 + v]))
                if transposed:
                    D = [[int(rows[i][c]) for i in range(v)] for c in range(v)]
                else:
                    D = [[int(ch) for ch in r] for r in rows]
                sign = {}
                ok = True
                for i in range(v):
                    if w[i] & ~sum(1 << c for c in range(v) if D[i][c]):
                        ok = False
                    for c in range(v):
                        if D[i][c]:
                            sign[i, c] = (w[i] >> c) & 1
                ok = ok and check_signing(D, sign, des[nm]["k"])
                if not ok:
                    bad += 1
                count[label] = count.get(label, 0) + 1
                if transposed:
                    sign = {(c, i): s for (i, c), s in sign.items()}
                seg[label] = seg.get(label, 0)
                rec = {"name": "%s#%s%s%d" % (nm, tag, "" if not seg[label] else "x%d_" % seg[label], count[label]), "v": v, "k": des[nm]["k"], "lam": des[nm]["lam"], "rows": rows,
                       "z2": {"%d,%d" % ic: s for ic, s in sorted(sign.items())}, "z2_check": "PASS" if ok else "FAIL",
                       "source": "rowsearch" + ("-transposed" if transposed else "")}
                out.write(json.dumps(rec) + "\n")
            elif f[0] == "DONE":
                kv = dict(x.split("=", 1) for x in f[2:])
                label = f[1]
                rec = {"design": label[:-1] if transposed else label, "mode": "bal:Z2-rowsearch", "solver": program,
                       "host": host, "root": prep.get(label, {}).get("root"), "order": prep.get(label, {}).get("order"),
                       "log2_estimated_candidates": prep.get(label, {}).get("log2_total_candidates"),
                       "transposed": transposed, "solutions": int(kv["solutions"]), "complete": kv["complete"] == "1",
                       "split_nodes": int(kv.get("split_nodes", kv.get("outer_nodes", 0))), "range": kv["range"], "done": int(kv["done"]),
                       "seconds": float(kv["seconds"]), "threads": int(kv["threads"]),
                       "candidates": sum(map(int, kv["cand"].split(","))), "cand": kv["cand"], "surv": kv["surv"],
                       "checked_solutions": count.get(label, 0)}
                rec["verdict"] = ("SAT" if rec["solutions"] else "UNSAT") if rec["complete"] else ("SAT" if rec["solutions"] else "UNKNOWN")
                st.write(json.dumps(rec) + "\n")
                count[label] = 0   # a log may contain the same design again (a restarted container)
                seg[label] = seg.get(label, 0) + 1
                print(rec["design"], "T" if transposed else "", rec["verdict"], "solutions", rec["solutions"], "complete", rec["complete"],
                      "seconds", rec["seconds"], "candidates 2^%.1f" % (__import__("math").log2(max(1, rec["candidates"]))))
    print("solutions failing the integer check:", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
