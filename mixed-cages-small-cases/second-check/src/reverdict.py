#!/usr/bin/env python3
"""reverdict.py -- derive the final verdict of every job from the drat-trim log of
that job (the wrapper's first version mis-parsed the log: drat-trim writes
"\\rs VERIFIED" and the wrapper matched "^s VERIFIED").  Cross-checks:
  * the formula drat-trim parsed has the variable and clause counts of the encoder;
  * drat-trim read exactly as many proof bytes as the proof file had;
  * exactly one verdict line, and it is "s VERIFIED".
usage: reverdict.py BASE   (reads BASE/out/results.jsonl and BASE/work/TAG/)"""
import json, os, re, sys
base = sys.argv[1]
rows = [json.loads(l) for l in open(os.path.join(base, "out", "results.jsonl"))]
out = []
for d in rows:
    w = os.path.join(base, "work", d["tag"])
    d = dict(d)
    d["wrapper_label"] = d.pop("drat")
    v = "none"
    if d["status"] == "UNSAT":
        log = open(os.path.join(w, "drat.log")).read().replace("\r", "\n")
        lines = [l.strip() for l in log.split("\n")]
        verdicts = [l for l in lines if l.startswith("s ")]
        m = re.search(r"parsing input formula with (\d+) variables and (\d+) clauses", log)
        b = re.search(r"read (\d+) bytes from proof file", log)
        e = re.search(r"vars (\d+) clauses (\d+)", d["encoder"])
        same_formula = bool(m and e and m.groups() == e.groups())
        same_proof = bool(b and int(b.group(1)) == d["proof_bytes"])
        d["drat_log_formula_matches_encoder"] = same_formula
        d["drat_log_proof_bytes_match"] = same_proof
        d["drat_log_verdict_lines"] = verdicts
        if verdicts == ["s VERIFIED"] and same_formula and same_proof:
            v = "VERIFIED"
        elif any("NOT VERIFIED" in x for x in verdicts):
            v = "NOT_VERIFIED"
        else:
            v = "NO_VERDICT"
    d["drat"] = v
    out.append(d)
with open(os.path.join(base, "out", "results_final.jsonl"), "w") as f:
    for d in out:
        f.write(json.dumps(d) + "\n")
for d in out:
    print("%-12s n=%d (%d,%d,%d) root=%s lex=%-2s %-7s drat=%-12s solve %8.2fs drat %8.2fs proof %8.1f MB  [wrapper wrote %s]" % (
        d["tag"], d["n"], d["r"], d["z"], d["g"], d["root"], d["lex"] or "-", d["status"], d["drat"],
        d["solve_sec"], d["drat_sec"], d["proof_bytes"] / 1e6, d["wrapper_label"]))
