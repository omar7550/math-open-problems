#!/usr/bin/env python3
"""
replay.py -- independent replay of one run record of out/results.jsonl.

For the record with the given tag:
  1. regenerate the formula with the encoder file named in the record (same command line as
     src/run_tranche.py: encode_instance), from a copy of the bundle's src/ whose SHA-256
     values are checked against the record;
  2. compare the SHA-256, variable count and clause count of the formula with the record;
  3. run the referee's own build of kissat with the worker's command line
     (kissat --time=<limit> f.cnf proof.drat), keep the exit code and the full log;
  4. compare size and SHA-256 of the proof with the record;
  5. run the referee's own build of drat-trim (f.cnf proof.drat -t 40000), keep the FULL log,
     strip carriage returns, collect the verdict lines and every line that looks like an error;
  6. append one JSON line to <out>/replay.jsonl, write logs to <out>/replay_logs/<tag>/,
     delete formula and proof.

Nothing is taken from the worker's logs except the record that is being compared against.
Only the standard library is used (runs on Python 3.9+).
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(1 << 22)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def encode(rec, src, cnf, mp, py):
    i = rec["instance"]
    n, r, z, g = i["n"], i["r"], i["z"], i["g"]
    ef = rec["encoder_file"]
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    if ef in ("mc_encoder_plus.py", "mc_encoder_walk.py", "mc_encoder.py"):
        cmd = [py, "-B", os.path.join(src, ef), "--n", str(n), "--r", str(r), "--z", str(z),
               "--g", str(g), "--root", "eb", "--lex", "XT", "--out", cnf, "--map", mp]
    elif ef == "encoder.py":
        cmd = [py, "-B", os.path.join(src, ef), "--n", str(n), "--r", str(r), "--z", str(z),
               "--g", str(g), "--root-mode", "eb", "--sym-break", "lex_max", "--card-method", "tot",
               "--lex-pair-order", "row_major", "--out-cnf", cnf, "--out-meta", mp, "--use-reversal"]
    elif ef == "encoder_r1_high_g.py":
        assert r == 1
        helper = (
            "import json, sys; from pathlib import Path; "
            "sys.path.insert(0, %r); "
            "from encoder import extended_bound; "
            "from encoder_r1_high_g import R1HighGEncoder; "
            "enc = R1HighGEncoder(n=%d, z=%d, g=%d, sym_break='lex_max', use_reversal=True, card_method='tot'); "
            "enc.cnf.write_dimacs(Path(%r)); "
            "print('vars %%d clauses %%d' %% (enc.cnf.num_vars, len(enc.cnf.clauses)))"
        ) % (src, n, z, g, cnf)
        cmd = [py, "-B", "-c", helper]
    else:
        raise SystemExit("unknown encoder file " + ef)
    t0 = time.time()
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True, env=env)
    return p.returncode, p.stdout, time.time() - t0, cmd


def sanitize(text, work, src, label):
    """Remove scratch paths, home paths and the machine name from a log before it is stored."""
    import socket
    text = text.replace(work, "<scratch>").replace(src, "<src>")
    home = os.path.expanduser("~")
    text = text.replace(home, "<home>")
    for name in {socket.gethostname(), socket.gethostname().split(".")[0]}:
        if name:
            text = text.replace(name, label)
    return text


def header(cnf):
    with open(cnf, "r") as f:
        for line in f:
            if line.startswith("p cnf "):
                p = line.split()
                return int(p[2]), int(p[3])
    return None, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--src", required=True)
    ap.add_argument("--kissat", required=True)
    ap.add_argument("--drat", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--host", default="this host")
    ap.add_argument("--time-limit", type=int, default=0, help="0 = the record's limit")
    ap.add_argument("--keep", action="store_true")
    ap.add_argument("--big-lock", default="", help="directory of slot locks for proofs >= 300 MB")
    ap.add_argument("--big-slots", type=int, default=2)
    a = ap.parse_args()

    rec = None
    for line in open(a.results):
        if line.strip():
            d = json.loads(line)
            if d["tag"] == a.tag:
                rec = d
    if rec is None:
        raise SystemExit("tag not found")
    work = os.path.join(a.work, a.tag)
    logs = os.path.join(a.out, "replay_logs", a.tag)
    os.makedirs(work, exist_ok=True)
    os.makedirs(logs, exist_ok=True)
    cnf = os.path.join(work, "f.cnf")
    mp = os.path.join(work, "map.json")
    proof = os.path.join(work, "proof.drat")
    out = {"tag": a.tag, "instance": rec["instance"], "encoder_file": rec["encoder_file"],
           "host": a.host, "python": sys.version.split()[0]}

    enc_sha = sha256_file(os.path.join(a.src, rec["encoder_file"]))
    out["encoder_sha256_equal_record"] = (enc_sha == rec["encoder_sha256"])
    rc, text, sec, cmd = encode(rec, a.src, cnf, mp, sys.executable)
    with open(os.path.join(logs, "enc.log"), "w") as f:
        f.write("rc=%d elapsed_sec=%.2f\n%s" % (rc, sec, sanitize(text, a.work, a.src, a.host)))
    if rc != 0:
        out["error"] = "encoder failed"
        print(json.dumps(out))
        return 1
    nv, nc = header(cnf)
    cnf_sha = sha256_file(cnf)
    out.update({"variables": nv, "clauses": nc, "cnf_sha256": cnf_sha,
                "cnf_sha256_equal_record": cnf_sha == rec["cnf_sha256"],
                "header_equal_record": (nv == rec["variables"] and nc == rec["clauses"]),
                "encode_sec": round(sec, 2)})

    tl = a.time_limit or int(rec["time_limit_sec"])
    out["time_limit_sec"] = tl
    t0 = time.time()
    with open(os.path.join(logs, "solver.log"), "w") as f:
        rc = subprocess.call([a.kissat, "--time=%d" % tl, cnf, proof], stdout=f, stderr=subprocess.STDOUT)
    wall = time.time() - t0
    stext = open(os.path.join(logs, "solver.log"), errors="replace").read()
    slines = [l for l in stext.splitlines() if l.startswith("s ")]
    m = re.search(r"c process-time:.*?([0-9]+\.[0-9]+)\s+seconds", stext)
    out.update({"solver_rc": rc, "solver_result_lines": slines, "solve_wall_sec": round(wall, 2),
                "solve_process_sec": float(m.group(1)) if m else None,
                "solver_rc_equal_record": rc == rec.get("solver_rc"),
                "record_result": rec["result"], "record_solve_sec": rec["solve_sec"]})
    if rc == 20 and os.path.exists(proof):
        pb = os.path.getsize(proof)
        ps = sha256_file(proof)
        out.update({"proof_bytes": pb, "proof_sha256": ps,
                    "proof_bytes_equal_record": pb == rec["proof_bytes"],
                    "proof_sha256_equal_record": ps == rec["proof_sha256"]})
        slot = None
        if a.big_lock and pb >= 300000000:
            # at most --big-slots proof checks of large proofs at a time (memory), slot = mkdir
            os.makedirs(a.big_lock, exist_ok=True)
            tw = time.time()
            while slot is None:
                for k in range(a.big_slots):
                    try:
                        os.mkdir(os.path.join(a.big_lock, "slot%d" % k))
                        slot = os.path.join(a.big_lock, "slot%d" % k)
                        break
                    except OSError:
                        pass
                if slot is None:
                    time.sleep(5)
            out["drat_wait_for_slot_sec"] = round(time.time() - tw, 1)
        t0 = time.time()
        try:
            with open(os.path.join(logs, "drat.log"), "wb") as f:
                drc = subprocess.call([a.drat, cnf, proof, "-t", "40000"], stdout=f, stderr=subprocess.STDOUT)
        finally:
            if slot:
                os.rmdir(slot)
        dsec = time.time() - t0
        raw = open(os.path.join(logs, "drat.log"), "rb").read().decode("utf-8", "replace")
        cleaned = raw.replace("\r", "\n")
        lines = [l.strip() for l in cleaned.split("\n") if l.strip()]
        verdicts = [l for l in lines if l.startswith("s ")]
        bad = [l for l in lines if re.search(r"error|warning|fail|not verified|timeout|truncat|incomplete|ignor", l, re.I)]
        mf = re.search(r"parsing input formula with (\d+) variables and (\d+) clauses", cleaned)
        mb = re.search(r"read (\d+) bytes from proof file", cleaned)
        out.update({"drat_rc": drc, "drat_sec": round(dsec, 2), "drat_verdict_lines": verdicts,
                    "drat_suspicious_lines": bad,
                    "drat_formula_parsed": [int(mf.group(1)), int(mf.group(2))] if mf else None,
                    "drat_formula_equal_cnf": bool(mf and int(mf.group(1)) == nv and int(mf.group(2)) == nc),
                    "drat_bytes_read": int(mb.group(1)) if mb else None,
                    "drat_bytes_equal_proof": bool(mb and int(mb.group(1)) == pb),
                    "record_drat_sec": rec["drat_sec"],
                    "verified": (verdicts == ["s VERIFIED"] and not bad and bool(mf) and bool(mb)
                                 and int(mf.group(1)) == nv and int(mf.group(2)) == nc and int(mb.group(1)) == pb)})
    for name in ("solver.log", "drat.log"):
        lp = os.path.join(logs, name)
        if os.path.exists(lp):
            raw = open(lp, "rb").read().decode("utf-8", "replace")
            with open(lp, "w") as f:
                f.write(sanitize(raw, a.work, a.src, a.host))
    if not a.keep:
        for p in (cnf, mp, proof):
            if os.path.exists(p):
                os.remove(p)
        try:
            os.rmdir(work)
        except OSError:
            pass
    with open(os.path.join(a.out, "replay.jsonl"), "a") as f:
        f.write(json.dumps(out) + "\n")
    print(json.dumps(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
