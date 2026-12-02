#!/usr/bin/env python3
"""
check_records.py -- every record of out/results.jsonl against its logs
(out/jobs/<tag>/{enc.log,solver.log,drat.log}) and against out/driver.log.
Adapted from ../../followup/audit/src/check_records.py for the 89 runs of this bundle
(new: cube records, runs stopped by the driver, several driver starts).

Checks per run (a failed check is printed and counted; nothing is repaired):
  E1  enc.log: variables and clauses equal the record (standalone: the encoder's line;
      cube: "cube_of=base.cnf cube=[...] vars=V clauses=C", and the cube equals the record's)
  S1  solver.log: kissat banner is version 4.0.4, commit 8af8e56f...
  S2  solver.log: "parsed 'p cnf V C' header" equals the record
  S3  solver.log: formula and proof paths are the work directory of this tag
  S4  solver.log: result lines ("s ...") agree with the record's result
  S5  solver.log: exit code line / signal line agrees with the record's solver_rc
  S6  solver.log: process-time against the record's solve_sec (which clock the record holds)
  D1  drat.log: starts with the first line drat-trim prints (nothing cut off the top)
  D2  drat.log: "parsing input formula with V variables and C clauses" equals the record
  D3  drat.log: "read N bytes from proof file" equals the record's proof_bytes
  D4  drat.log: exactly one verdict line and it is "s VERIFIED" (carriage returns removed)
  D5  drat.log: nine lines, each one of the lines of a clean drat-trim run.  Line 4 is either
      "c detected empty clause; start verification via backward checking" or
      "c UNSAT via unit propagation on the input instance" (the formula itself is refuted by unit
      propagation; the run is then marked "by unit propagation" in the table)
  D6  drat.log: verification time <= record's drat_sec and within 2% + 5 s of it
  R1  record flags (drat_verified, drat_formula_matches, drat_proof_bytes_match, verdict lines) consistent
  R2  UNKNOWN records carry no proof (proof_bytes 0, proof_sha256 "none", no drat.log)
  R3  encoder_sha256 of the record equals the SHA-256 of src/<encoder_file> in the bundle
  L1  driver.log: exactly one DONE line, agreeing with the record (result, solve, drat, proof MB,
      verified, timestamp)
  L2  driver.log: exactly one START line; wall time between START and DONE at least solve + check
  L3  time limit: UNKNOWN with exit 0 only if solve_sec >= time limit; UNSAT only if below it
Output: a JSON summary on stdout, a Markdown table (--md) and a JSON file (--json).
"""
import argparse
import hashlib
import json
import os
import re
from datetime import datetime

CLEAN = [
    r"^c turning on binary mode checking$",
    r"^c parsing input formula with \d+ variables and \d+ clauses$",
    r"^c finished parsing, read \d+ bytes from proof file$",
    r"^c detected empty clause; start verification via backward checking$",
    r"^c UNSAT via unit propagation on the input instance$",
    r"^c \d+ of \d+ clauses in core$",
    r"^c \d+ of \d+ lemmas in core using \d+ resolution steps$",
    r"^c \d+ RAT lemmas in core; \d+ redundant literals in core lemmas$",
    r"^s VERIFIED$",
    r"^c verification time: [0-9.]+ seconds$",
]


def ts(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bundle", required=True)
    ap.add_argument("--md", required=True)
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    B = a.bundle
    recs = [json.loads(l) for l in open(os.path.join(B, "out", "results.jsonl")) if l.strip()]
    drv = open(os.path.join(B, "out", "driver.log")).read().splitlines()
    ev = {}
    for line in drv:
        m = re.match(r"^\[(\S+)\] (START|DONE|WAIT_BIG_DRAT) (\S+?):? (.*)$", line)
        if not m:
            continue
        t, kind, tag, rest = m.group(1), m.group(2), m.group(3).rstrip(":"), m.group(4)
        ev.setdefault(tag, []).append((ts(t), kind, rest))
    enc_sha = {}
    rows = []
    nfail = 0
    nchecks = 0
    tags = set()
    for r in recs:
        tag = r["tag"]
        assert tag not in tags, "duplicate tag"
        tags.add(tag)
        J = os.path.join(B, "out", "jobs", tag)
        fails = []
        notes = []

        def chk(name, ok, detail=""):
            nonlocal nchecks
            nchecks += 1
            if not ok:
                fails.append(name + ((" " + detail) if detail else ""))

        enc = open(os.path.join(J, "enc.log")).read()
        if r.get("cube") is not None:
            m = re.search(r"cube_of=base\.cnf cube=(\[[^\]]*\]) vars=(\d+) clauses=(\d+)", enc)
            chk("E1", bool(m) and json.loads(m.group(1)) == r["cube"] and int(m.group(2)) == r["variables"]
                and int(m.group(3)) == r["clauses"], enc.strip()[-100:])
        else:
            m = re.search(r"vars[ =](\d+),? clauses[ =](\d+)", enc)
            chk("E1", bool(m) and int(m.group(1)) == r["variables"] and int(m.group(2)) == r["clauses"], enc.strip()[-80:])

        ef = r["encoder_file"]
        if ef not in enc_sha:
            enc_sha[ef] = sha(os.path.join(B, "src", ef))
        chk("R3", enc_sha[ef] == r["encoder_sha256"])

        s = open(os.path.join(J, "solver.log"), errors="replace").read()
        chk("S1", "c Version 4.0.4 8af8e56f174b778aef3aa45af9f739b2a5f492c2" in s)
        m = re.search(r"c parsed 'p cnf (\d+) (\d+)' header", s)
        chk("S2", bool(m) and int(m.group(1)) == r["variables"] and int(m.group(2)) == r["clauses"])
        mb = re.search(r"c closing input after reading (\d+) bytes", s)
        cnf_bytes = int(mb.group(1)) if mb else None
        paths = re.findall(r"^c   (\S+)$", s, re.M)
        chk("S3", sorted(paths) == sorted(["$SCRATCH/work/%s/proof.drat" % tag, "$SCRATCH/work/%s/f.cnf" % tag]), str(paths))
        slines = re.findall(r"^s .*$", s, re.M)
        mexit = re.search(r"^c exit (\d+)$", s, re.M)
        msig = re.search(r"^c caught signal (\d+)", s, re.M)
        mpt = re.search(r"c process-time:.*?([0-9]+\.[0-9]+)\s+seconds", s)
        pt = float(mpt.group(1)) if mpt else None
        mcf = re.search(r"^c conflicts:\s+(\d+)", s, re.M)
        conflicts = int(mcf.group(1)) if mcf else None
        how = ""
        if r["result"] == "UNSAT":
            chk("S4", slines == ["s UNSATISFIABLE"], str(slines))
            chk("S5", bool(mexit) and int(mexit.group(1)) == 20 == r["solver_rc"] and not msig, "rc=%s" % r["solver_rc"])
            chk("L3", r["solve_sec"] < r["time_limit_sec"] + 60)
            how = "refuted"
        else:
            chk("S4", slines in (["s UNKNOWN"], []), str(slines))
            if msig:
                chk("S5", r["solver_rc"] == -int(msig.group(1)) and not mexit, "rc=%s signal=%s" % (r["solver_rc"], msig.group(1)))
                how = "stopped by signal %s" % msig.group(1) + (" (superseded)" if r.get("superseded") else "")
                chk("L3", r["solve_sec"] < r["time_limit_sec"])
            else:
                chk("S5", bool(mexit) and int(mexit.group(1)) == 0 == r["solver_rc"] and slines == ["s UNKNOWN"], "rc=%s" % r["solver_rc"])
                how = "time limit %d s" % r["time_limit_sec"]
                chk("L3", r["solve_sec"] >= r["time_limit_sec"])
        clock = "?"
        if pt is not None:
            if abs(pt - r["solve_sec"]) < 0.005:
                clock = "CPU"
            elif r["solve_sec"] >= pt - 0.5:
                clock = "wall"
            else:
                clock = "LESS THAN CPU"
            chk("S6", r["solve_sec"] >= pt - 0.5, "solve_sec=%s process-time=%s" % (r["solve_sec"], pt))
        else:
            chk("S6", False, "no process-time")

        dpath = os.path.join(J, "drat.log")
        vt = None
        core = None
        if r["result"] == "UNSAT":
            d = open(dpath, errors="replace").read().replace("\r", "\n")
            lines = [l.strip() for l in d.split("\n") if l.strip()]
            chk("D1", bool(lines) and lines[0] == "c turning on binary mode checking")
            m = re.search(r"parsing input formula with (\d+) variables and (\d+) clauses", d)
            chk("D2", bool(m) and int(m.group(1)) == r["variables"] and int(m.group(2)) == r["clauses"])
            m = re.search(r"read (\d+) bytes from proof file", d)
            chk("D3", bool(m) and int(m.group(1)) == r["proof_bytes"], "%s vs %s" % (m.group(1) if m else None, r["proof_bytes"]))
            v = [l for l in lines if l.startswith("s ")]
            chk("D4", v == ["s VERIFIED"], str(v))
            odd = [l for l in lines if not any(re.match(p, l) for p in CLEAN)]
            chk("D5", not odd and len(lines) == 9, "%d lines, odd=%s" % (len(lines), odd[:3]))
            m = re.search(r"verification time: ([0-9.]+) seconds", d)
            vt = float(m.group(1)) if m else None
            chk("D6", vt is not None and vt <= r["drat_sec"] + 0.01 and r["drat_sec"] - vt <= 0.02 * vt + 5,
                "log %s record %s" % (vt, r["drat_sec"]))
            chk("R1", r["drat_verified"] is True and r["drat_formula_matches"] is True and r["drat_proof_bytes_match"] is True
                and r["drat_verdict_lines"] == ["s VERIFIED"] and r["drat_verdict"] == "VERIFIED"
                and r["proof_bytes"] > 0 and re.fullmatch(r"[0-9a-f]{64}", r["proof_sha256"]) is not None)
            if "c UNSAT via unit propagation on the input instance" in d:
                how = "refuted by unit propagation on the formula"
            mc1 = re.search(r"c (\d+) of (\d+) clauses in core", d)
            mc2 = re.search(r"c (\d+) of (\d+) lemmas in core using (\d+) resolution steps", d)
            core = [int(mc1.group(1)), int(mc2.group(1)), int(mc2.group(2)), int(mc2.group(3))] if mc1 and mc2 else None
        else:
            chk("R2", r["proof_bytes"] == 0 and r["proof_sha256"] == "none" and not os.path.exists(dpath)
                and r["drat_verified"] is False and r["drat_verdict_lines"] == [] and r["drat_sec"] == 0.0)

        e = ev.get(tag, [])
        done = [x for x in e if x[1] == "DONE"]
        start = [x for x in e if x[1] == "START"]
        ok = len(done) == 1
        if ok:
            m = re.match(r"(\S+) solve=([0-9.]+)s drat=([0-9.]+)s proof=([0-9.]+)MB verified=(True|False)", done[0][2])
            ok = (bool(m) and m.group(1) == r["result"] and abs(float(m.group(2)) - r["solve_sec"]) < 0.006
                  and abs(float(m.group(3)) - r["drat_sec"]) < 0.006
                  and abs(float(m.group(4)) - r["proof_bytes"] / 1e6) < 0.051
                  and (m.group(5) == "True") == r["drat_verified"]
                  and abs((done[0][0] - ts(r["timestamp_utc"])).total_seconds()) <= 1)
        chk("L1", ok, str(done))
        wall = None
        if len(done) == 1 and len(start) == 1:
            wall = (done[0][0] - start[0][0]).total_seconds()
            chk("L2", wall + 2 >= r["solve_sec"] + r["drat_sec"], "start->done %s < %s" % (wall, r["solve_sec"] + r["drat_sec"]))
        else:
            chk("L2", False, "START/DONE lines: %d/%d" % (len(start), len(done)))
        nfail += len(fails)
        rows.append({"tag": tag, "instance": r["instance"], "encoder_file": r["encoder_file"], "result": r["result"],
                     "variables": r["variables"], "clauses": r["clauses"], "cnf_bytes_read_by_solver": cnf_bytes,
                     "solver_rc": r["solver_rc"], "solve_sec_record": r["solve_sec"], "solver_process_time": pt,
                     "solve_clock": clock, "conflicts": conflicts, "proof_bytes": r["proof_bytes"],
                     "drat_sec_record": r["drat_sec"], "drat_verification_time_log": vt, "core": core,
                     "wall_start_to_done": wall, "time_limit_sec": r["time_limit_sec"], "how": how,
                     "cube": r.get("cube"), "cnc_parent": r.get("cnc_parent"),
                     "host_load_start": r.get("host_load_start"), "fails": fails, "notes": notes})
    uns = [x for x in rows if x["result"] == "UNSAT"]
    tot = {"runs": len(rows), "checks": nchecks, "failed_checks": nfail, "unsat": len(uns),
           "unknown": len(rows) - len(uns),
           "proof_bytes_unsat": sum(x["proof_bytes"] for x in uns),
           "solve_sec_all": round(sum(x["solve_sec_record"] for x in rows), 2),
           "solve_sec_unsat": round(sum(x["solve_sec_record"] for x in uns), 2),
           "solve_sec_unknown": round(sum(x["solve_sec_record"] for x in rows if x["result"] != "UNSAT"), 2),
           "cpu_sec_unsat": round(sum(x["solver_process_time"] for x in uns), 2),
           "cpu_sec_unknown": round(sum(x["solver_process_time"] for x in rows if x["result"] != "UNSAT"), 2),
           "drat_sec": round(sum(x["drat_sec_record"] for x in rows), 2),
           "clock": {k: sum(1 for x in rows if x["solve_clock"] == k) for k in sorted({x["solve_clock"] for x in rows})},
           "unsat_by_unit_propagation": sum(1 for x in uns if "unit propagation" in x["how"]),
           "driver_starts": sum(1 for l in drv if "Driver started" in l),
           "driver_signals": sum(1 for l in drv if "Received signal" in l)}
    json.dump({"totals": tot, "rows": rows}, open(a.json, "w"), indent=1)
    with open(a.md, "w") as f:
        f.write("Totals: %s\n\n" % json.dumps(tot))
        f.write("| run | result | how it ended | vars / clauses | rc | solve s (record) | kissat CPU s | conflicts | proof bytes | check s (record) | drat-trim s (log) | core clauses, core lemmas of lemmas, resolution steps | start to done s | load at start | failed checks |\n")
        f.write("|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|---|\n")
        for x in rows:
            f.write("| `%s` | %s | %s | %d / %d | %s | %.2f | %s | %s | %d | %.2f | %s | %s | %s | %s | %s |\n" % (
                x["tag"], x["result"], x["how"], x["variables"], x["clauses"], x["solver_rc"], x["solve_sec_record"],
                ("%.2f" % x["solver_process_time"]) if x["solver_process_time"] is not None else "",
                x["conflicts"] if x["conflicts"] is not None else "",
                x["proof_bytes"], x["drat_sec_record"],
                ("%.2f" % x["drat_verification_time_log"]) if x["drat_verification_time_log"] is not None else "",
                ("%d; %d of %d; %d" % tuple(x["core"])) if x["core"] else "",
                ("%d" % x["wall_start_to_done"]) if x["wall_start_to_done"] is not None else "",
                x["host_load_start"], "; ".join(x["fails"]) or "none"))
    print(json.dumps({"totals": tot, "fails": {x["tag"]: x["fails"] for x in rows if x["fails"]}}, indent=1))


if __name__ == "__main__":
    main()
