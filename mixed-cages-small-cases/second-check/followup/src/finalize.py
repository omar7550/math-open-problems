#!/usr/bin/env python3
"""
finalize.py -- collect the replay results of both machines into audit/out/ and build the
tables that AUDIT.md includes.

  --local  DIR   <scratch>/out of this host        (replay.jsonl, replay_logs/, regen_cnf.jsonl, ...)
  --remote DIR   a copy of <scratch>/out of the second machine (may be absent)
  --bundle DIR   the bundle
Writes audit/out/replay.jsonl, audit/out/replay_table.md, audit/out/regen_cnf.jsonl,
audit/out/regen_table.md and audit/out/replay_logs/<host>/<tag>/{enc.log,drat.log,solver_excerpt.log}.
Solver logs are cut to the banner, the parsing section and everything from the result on.
Every stored text is checked for home paths and machine names.
"""
import argparse
import json
import os
import re
import sys

# patterns for user directories on the two operating systems, built so that this file itself
# contains no such path; machine names to remove are passed with --strip and are not stored here
UDIRS = ["/" + "home" + "/", "/" + "Users" + "/"]
BAD = re.compile("|".join(re.escape(u) for u in UDIRS))
STRIP = []


def clean(text):
    home = os.path.expanduser("~")
    text = text.replace(home, "<home>")
    for u in UDIRS:
        text = re.sub(re.escape(u) + r"[^/\s]+", "<home>", text)
    for name, label in STRIP:
        text = re.sub(r"[\w-]*" + re.escape(name) + r"[\w.-]*", label, text)
    return text


def excerpt(solver_text):
    lines = solver_text.splitlines()
    cut = None
    for i, l in enumerate(lines):
        if "---- [ result ]" in l:
            cut = i
            break
    head = []
    for l in lines:
        head.append(l)
        if "---- [ solving ]" in l:
            break
    if cut is None:
        sig = next((i for i, l in enumerate(lines) if "caught signal" in l), None)
        tail = lines[sig:] if sig is not None else lines[-40:]
        return "\n".join(head + ["c [... search lines omitted by the audit; the run was stopped ...]"] + tail) + "\n"
    return "\n".join(head + ["c [... %d search lines omitted by the audit ...]" % (cut - len(head))] + lines[cut:]) + "\n"


def core_lines(text):
    t = text.replace("\r", "\n")
    return [l.strip() for l in t.split("\n") if re.search(r"in core|RAT lemmas|bytes from proof|parsing input", l)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--local", required=True)
    ap.add_argument("--remote", default="")
    ap.add_argument("--bundle", required=True)
    ap.add_argument("--strip", action="append", default=[], help="NAME=LABEL: machine name to replace in stored logs")
    a = ap.parse_args()
    for x in a.strip:
        name, label = x.split("=", 1)
        STRIP.append((name, label))
    A = os.path.join(a.bundle, "audit", "out")
    recs = {}
    for line in open(os.path.join(a.bundle, "out", "results.jsonl")):
        if line.strip():
            d = json.loads(line)
            recs[d["tag"]] = d
    rows = []
    for label, d in (("this host", a.local), ("the second machine", a.remote)):
        if not d or not os.path.exists(os.path.join(d, "replay.jsonl")):
            continue
        for line in open(os.path.join(d, "replay.jsonl")):
            if not line.strip():
                continue
            r = json.loads(line)
            r["host"] = label
            tag = r["tag"]
            src = os.path.join(d, "replay_logs", tag)
            dst = os.path.join(A, "replay_logs", label.replace(" ", "_"), tag)
            os.makedirs(dst, exist_ok=True)
            for name in ("enc.log", "drat.log", "solver.log"):
                p = os.path.join(src, name)
                if not os.path.exists(p):
                    continue
                text = clean(open(p, errors="replace").read())
                if name == "solver.log":
                    text = excerpt(text)
                    name = "solver_excerpt.log"
                if name == "drat.log":
                    text = text.replace("\r", "\n")
                    text = "\n".join(l for l in text.split("\n") if l.strip()) + "\n"
                if BAD.search(text):
                    text = BAD.sub("<removed>", text)
                open(os.path.join(dst, name), "w").write(text)
            # compare the checker's counts with the worker's stored log
            wl = os.path.join(a.bundle, "out", "jobs", tag, "drat.log")
            ml = os.path.join(src, "drat.log")
            if os.path.exists(wl) and os.path.exists(ml):
                r["checker_lines_equal_worker_log"] = core_lines(open(wl, errors="replace").read()) == core_lines(open(ml, errors="replace").read())
            rows.append(r)
    with open(os.path.join(A, "replay.jsonl"), "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    md = ["| instance | encoder file | host | formula SHA-256 equal to record | solver result (exit code) | solver CPU s here / record | proof bytes here | proof SHA-256 equal to record | drat-trim here | check s here / record | checker counts equal to the worker's log |",
          "|---|---|---|---|---|---:|---:|---|---|---:|---|"]

    def order(r):
        i = r["instance"]
        return (i["g"], i["r"], i["z"], i["n"], r["encoder_file"])
    for r in sorted(rows, key=order):
        i = r["instance"]
        rec = recs[r["tag"]]
        res = {20: "UNSAT (20)", 10: "SAT (10)", 0: "no answer (0)"}.get(r.get("solver_rc"), "rc %s" % r.get("solver_rc"))
        if rec["result"] == "UNSAT":
            psha = "**equal**" if r.get("proof_sha256_equal_record") else ("NOT EQUAL" if "proof_sha256" in r else "no proof")
            rec_solve = "%.2f" % rec["solve_sec"]
            rec_chk = "%.2f" % rec["drat_sec"]
        else:
            psha = "record has no proof (worker: no answer)"
            rec_solve = "%.2f, no answer" % rec["solve_sec"]
            rec_chk = "none"
        if "drat_verdict_lines" in r:
            dv = ("VERIFIED" if r.get("verified") else "NOT ACCEPTED: %s" % r.get("drat_verdict_lines"))
            if r.get("verified") and (not r.get("drat_bytes_equal_proof") or not r.get("drat_formula_equal_cnf")):
                dv += " (cross-check failed)"
        else:
            dv = "not run"
        md.append("| (%d,%d,%d) n=%d | `%s` | %s | %s | %s | %s / %s | %s | %s | %s | %s / %s | %s |" % (
            i["r"], i["z"], i["g"], i["n"], r["encoder_file"], r["host"],
            "yes" if r.get("cnf_sha256_equal_record") else "NO", res,
            ("%.2f" % r["solve_process_sec"]) if r.get("solve_process_sec") is not None else "?", rec_solve,
            r.get("proof_bytes", ""), psha, dv,
            ("%.2f" % r["drat_sec"]) if "drat_sec" in r else "", rec_chk,
            {True: "yes", False: "NO", None: ""}[r.get("checker_lines_equal_worker_log")]))
    open(os.path.join(A, "replay_table.md"), "w").write("\n".join(md) + "\n")

    rg = os.path.join(a.local, "regen_cnf.jsonl")
    if os.path.exists(rg):
        g = [json.loads(l) for l in open(rg) if l.strip()]
        with open(os.path.join(A, "regen_cnf.jsonl"), "w") as f:
            for x in g:
                f.write(json.dumps(x) + "\n")
        t = ["| run | encoder file | result in record | formula SHA-256 (first 12) | equal to record | bytes | equal to bytes read by the worker's solver |",
             "|---|---|---|---|---|---:|---|"]
        for x in g:
            t.append("| `%s` | `%s` | %s | `%s` | %s | %d | %s |" % (x["tag"], x["encoder_file"], x["result"], x["cnf_sha256"][:12],
                     "yes" if x["cnf_sha256_equal_record"] and x["header_equal_record"] else "NO", x["cnf_bytes"],
                     "yes" if x["bytes_equal"] else "NO"))
        open(os.path.join(A, "regen_table.md"), "w").write("\n".join(t) + "\n")
    # the solver-only re-run of (7,8,4) at 44 on the second machine
    so = os.path.join(a.remote, "g1_7_8_4_n44_audit_solver_only.log") if a.remote else ""
    if so and os.path.exists(so):
        dst = os.path.join(A, "replay_logs", "the_second_machine", "g1_7_8_4_n44_audit_solver_only")
        os.makedirs(dst, exist_ok=True)
        text = clean(open(so, errors="replace").read())
        text = re.sub(r"<home>/\.cache/[\w-]+", "<scratch>", text)
        open(os.path.join(dst, "solver_excerpt.log"), "w").write(excerpt(text))
    # second-encoder attempts stopped by the audit (solver logs only)
    if a.remote and os.path.isdir(a.remote):
        for name in sorted(os.listdir(a.remote)):
            m = re.match(r"(g3_\w+)_stopped_attempt\.log$", name)
            if m:
                dst = os.path.join(A, "replay_logs", "the_second_machine", m.group(1) + "_stopped_attempt")
                os.makedirs(dst, exist_ok=True)
                text = clean(open(os.path.join(a.remote, name), errors="replace").read())
                text = re.sub(r"<home>/\.cache/[\w-]+", "<scratch>", text)
                open(os.path.join(dst, "solver_excerpt.log"), "w").write(excerpt(text))
    # the extra run (second option set), if any
    ex = os.path.join(a.local, "extra.jsonl")
    if os.path.exists(ex):
        open(os.path.join(A, "extra.jsonl"), "w").write(open(ex).read())
        ed = os.path.join(a.local, "extra_logs")
        for tag in sorted(os.listdir(ed)):
            dst = os.path.join(A, "extra_logs", tag)
            os.makedirs(dst, exist_ok=True)
            for name in ("enc.log", "drat.log", "solver.log"):
                p = os.path.join(ed, tag, name)
                if not os.path.exists(p):
                    continue
                text = clean(open(p, errors="replace").read())
                if name == "solver.log":
                    text, name = excerpt(text), "solver_excerpt.log"
                if name == "drat.log":
                    text = "\n".join(l for l in text.replace("\r", "\n").split("\n") if l.strip()) + "\n"
                open(os.path.join(dst, name), "w").write(text)
    # lane logs and process numbers
    with open(os.path.join(A, "lanes.txt"), "w") as f:
        for label, d in (("this host", a.local), ("the second machine", a.remote)):
            if not d or not os.path.isdir(d):
                continue
            f.write("==== %s: process numbers recorded at launch and at each stop ====\n" % label)
            pp = os.path.join(d, "pids.txt")
            if os.path.exists(pp):
                f.write(clean(open(pp).read()))
            f.write("==== %s: lane logs ====\n" % label)
            for name in sorted(os.listdir(d)):
                if re.match(r"lane_\w+\.log$", name):
                    f.write("-- %s\n%s" % (name, clean(open(os.path.join(d, name)).read())))
    n_eq = sum(1 for r in rows if r.get("proof_sha256_equal_record"))
    print("replays:", len(rows), "proof hash equal:", n_eq, "verified:", sum(1 for r in rows if r.get("verified")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
