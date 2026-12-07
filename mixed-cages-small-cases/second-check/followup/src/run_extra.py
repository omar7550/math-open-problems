#!/usr/bin/env python3
"""
run_extra.py -- one extra run that is not in the tranche: a formula of the bundle's encoder.py
with an option set other than set A, at a last order that the tranche refuted with set A only.

  encoder.py --root-mode eb --sym-break <lex_min|lex_max> --card-method <seq|tot> [--use-reversal]
  kissat --time=<limit> f.cnf proof.drat ; drat-trim f.cnf proof.drat -t 40000

Writes one JSON line to <out>/extra.jsonl and the logs to <out>/extra_logs/<tag>/.
"""
import argparse, json, os, re, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from replay import sha256_file, header, sanitize


def main():
    ap = argparse.ArgumentParser()
    for k in ("n", "r", "z", "g"):
        ap.add_argument("--" + k, type=int, required=True)
    ap.add_argument("--sym-break", required=True)
    ap.add_argument("--card-method", required=True)
    ap.add_argument("--use-reversal", action="store_true")
    ap.add_argument("--time-limit", type=int, required=True)
    ap.add_argument("--src", required=True)
    ap.add_argument("--kissat", required=True)
    ap.add_argument("--drat", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--host", default="this host")
    a = ap.parse_args()
    tag = "extra_%d_%d_%d_n%d_%s_%s_%s" % (a.r, a.z, a.g, a.n, a.sym_break, "rev" if a.use_reversal else "norev", a.card_method)
    work = os.path.join(a.work, tag)
    logs = os.path.join(a.out, "extra_logs", tag)
    os.makedirs(work, exist_ok=True)
    os.makedirs(logs, exist_ok=True)
    cnf, mp, proof = os.path.join(work, "f.cnf"), os.path.join(work, "map.json"), os.path.join(work, "proof.drat")
    cmd = [sys.executable, "-B", os.path.join(a.src, "encoder.py"), "--n", str(a.n), "--r", str(a.r), "--z", str(a.z),
           "--g", str(a.g), "--root-mode", "eb", "--sym-break", a.sym_break, "--card-method", a.card_method,
           "--lex-pair-order", "row_major", "--out-cnf", cnf, "--out-meta", mp]
    if a.use_reversal:
        cmd.append("--use-reversal")
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True,
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    open(os.path.join(logs, "enc.log"), "w").write(sanitize(p.stdout, a.work, a.src, a.host))
    nv, nc = header(cnf)
    out = {"tag": tag, "instance": {"r": a.r, "z": a.z, "g": a.g, "n": a.n}, "encoder_file": "encoder.py",
           "options": {"root_mode": "eb", "sym_break": a.sym_break, "use_reversal": a.use_reversal, "card_method": a.card_method},
           "encoder_sha256": sha256_file(os.path.join(a.src, "encoder.py")),
           "variables": nv, "clauses": nc, "cnf_sha256": sha256_file(cnf), "host": a.host, "time_limit_sec": a.time_limit}
    t0 = time.time()
    with open(os.path.join(logs, "solver.log"), "w") as f:
        rc = subprocess.call([a.kissat, "--time=%d" % a.time_limit, cnf, proof], stdout=f, stderr=subprocess.STDOUT)
    out["solve_wall_sec"] = round(time.time() - t0, 2)
    st = open(os.path.join(logs, "solver.log"), errors="replace").read()
    m = re.search(r"c process-time:.*?([0-9]+\.[0-9]+)\s+seconds", st)
    out.update({"solver_rc": rc, "solver_result_lines": [l for l in st.splitlines() if l.startswith("s ")],
                "solve_process_sec": float(m.group(1)) if m else None})
    if rc == 20:
        pb = os.path.getsize(proof)
        out.update({"proof_bytes": pb, "proof_sha256": sha256_file(proof)})
        t0 = time.time()
        with open(os.path.join(logs, "drat.log"), "wb") as f:
            drc = subprocess.call([a.drat, cnf, proof, "-t", "40000"], stdout=f, stderr=subprocess.STDOUT)
        out["drat_sec"] = round(time.time() - t0, 2)
        raw = open(os.path.join(logs, "drat.log"), "rb").read().decode("utf-8", "replace").replace("\r", "\n")
        lines = [l.strip() for l in raw.split("\n") if l.strip()]
        v = [l for l in lines if l.startswith("s ")]
        mf = re.search(r"parsing input formula with (\d+) variables and (\d+) clauses", raw)
        mb = re.search(r"read (\d+) bytes from proof file", raw)
        bad = [l for l in lines if re.search(r"error|warning|fail|not verified|timeout", l, re.I)]
        out.update({"drat_rc": drc, "drat_verdict_lines": v, "drat_suspicious_lines": bad,
                    "verified": v == ["s VERIFIED"] and not bad and bool(mf) and bool(mb)
                    and int(mf.group(1)) == nv and int(mf.group(2)) == nc and int(mb.group(1)) == pb})
    for name in ("solver.log", "drat.log"):
        lp = os.path.join(logs, name)
        if os.path.exists(lp):
            raw = open(lp, "rb").read().decode("utf-8", "replace")
            open(lp, "w").write(sanitize(raw, a.work, a.src, a.host))
    for q in (cnf, mp, proof):
        if os.path.exists(q):
            os.remove(q)
    try:
        os.rmdir(work)
    except OSError:
        pass
    with open(os.path.join(a.out, "extra.jsonl"), "a") as f:
        f.write(json.dumps(out) + "\n")
    print(json.dumps(out))


if __name__ == "__main__":
    main()
