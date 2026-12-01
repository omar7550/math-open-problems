#!/usr/bin/env python3
"""coverage.py BUNDLE OUT_DIR -- for each exact value of the bundle: which of the orders
between the printed table entry and the value minus one were refuted by the audit's own
encoders (checked proof), which only by the bundle's encoder."""
import json, os, sys, collections
bundle, out = sys.argv[1], sys.argv[2]
L = json.load(open(bundle + "/out/summary_ledger.json"))["entries"]
own = collections.defaultdict(set)
for fn in ("results.jsonl", "results_mac.jsonl"):
    p = os.path.join(out, fn)
    if os.path.exists(p):
        for l in open(p):
            d = json.loads(l)
            if d["status"] == "UNSAT" and d.get("final") == "VERIFIED":
                t = {"": "T1", "X": "T2", "XT": "T3"}[d["lex"]] + ("+" if d["encoder_file"] == "mc_encoder_plus.py" else "") + ("w" if d["encoder_file"] == "mc_encoder_walk.py" else "")
                own[(d["r"], d["z"], d["g"], d["n"])].add(t)
gap = set()
p = os.path.join(out, "gap_orders_bundle_encoder.jsonl")
if os.path.exists(p):
    for l in open(p):
        d = json.loads(l)
        if d["status"] == "UNSAT" and d.get("drat_verdict_lines") == ["s VERIFIED"]:
            gap.add((d["r"], d["z"], 4, d["n"]))
full, part, none, nonneed = [], [], [], []
lines = []
for e in sorted(L, key=lambda e: (e["g"], e["r"], e["z"])):
    if e["outcome"] not in sys.argv[3:]:
        continue
    r, z, g, N = e["r"], e["z"], e["g"], e["final_lb"]
    need = [n for n in range(e["paper_lb"], N) if not (r % 2 and n % 2)]
    cells, nown = [], 0
    for n in need:
        t = own.get((r, z, g, n))
        if t:
            nown += 1; cells.append("%d: %s" % (n, "/".join(sorted(t))))
        elif (r, z, g, n) in gap:
            cells.append("%d: gap run" % n)
        else:
            cells.append("%d: bundle only" % n)
    key = "(%d,%d,%d)" % (r, z, g)
    (nonneed if not need else full if nown == len(need) else part if nown else none).append(key)
    lines.append("| %s | %d | %d | %s | %d of %d |" % (key, e["paper_lb"], N, "; ".join(cells) if cells else "none needed", nown, len(need)))
print("| triple | printed entry | claimed lower bound | orders in between: who refuted them | second encoder |")
print("|---|---:|---:|---|---|")
print("\n".join(lines))
print()
print("all orders by the second encoder:", len(full), " ".join(full))
print("some orders by the second encoder:", len(part), " ".join(part))
print("no order by the second encoder:", len(none), " ".join(none))
print("no order to refute beyond the printed entry:", len(nonneed), " ".join(nonneed))
