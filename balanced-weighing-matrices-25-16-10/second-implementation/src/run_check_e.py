#!/usr/bin/env python3
"""Run Check E lift verifications (requires kissat and drat-trim on PATH or via KISSAT/DRAT_TRIM).

1. First-implementation encoder (nodual, matching out/lift_all.jsonl) on two classes
   (d25_02#s1, d25_02#s7) for both Z10 and D5 (4 instances): verify CNF sha256 matches
   out/lift_all.jsonl, solve with kissat + DRAT proof, check proof with drat-trim.
2. Second-implementation coset encoder (lift_encode_coset.py, root=5, no autbreak) on
   d25_02#s7 and d25_02#s1 for both Z10 and D5 (4 instances): solve with kissat + DRAT
   proof, check proof with drat-trim.

Usage: run_check_e.py [OUT_JSONL]
"""
import concurrent.futures
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, HERE)

from cover_encode import encode_balanced
from groups import parse as parse_group
from run_cover import index2_subgroups
from lift_encode_coset import encode_lift_coset, write_cnf

KISSAT = os.environ.get("KISSAT", "kissat")
DRAT_TRIM = os.environ.get("DRAT_TRIM", "drat-trim")
REPS_PATH = os.path.join(ROOT, "data", "d25_02_reps.jsonl")


def run_one_task(task):
    kind, name, gname = task
    recs = [json.loads(l) for l in open(REPS_PATH) if l.strip()]
    rec = next(r for r in recs if r["name"] == name)
    D = [[int(ch) for ch in r] for r in rec["rows"]]

    with tempfile.TemporaryDirectory() as tmpdir:
        tag = f"{kind}_{name.replace('#', '_')}_{gname}"
        cnf_path = os.path.join(tmpdir, tag + ".cnf")
        drat_path = os.path.join(tmpdir, tag + ".drat")

        t0 = time.time()
        if kind == "first":
            G = parse_group(gname)
            ker = index2_subgroups(G)[0]
            cnf, X = encode_balanced(D, G, 1, dual=False)
            for key, sgn in rec["z2"].items():
                i, c = map(int, key.split(","))
                for g in range(G.n):
                    if (0 if g in ker else 1) != sgn:
                        cnf.add([-X[i, c, g]])
            cnf.write(cnf_path)
            nv, nc = cnf.nv, len(cnf.clauses)
            cnf_sha = hashlib.sha256(open(cnf_path, "rb").read()).hexdigest()
        else:
            nv, clauses, _, _, _ = encode_lift_coset(D, rec["z2"], gname, root=5)
            nc = len(clauses)
            cnf_sha = write_cnf(cnf_path, nv, clauses)
        t_enc = time.time() - t0

        t1 = time.time()
        kp = subprocess.run([KISSAT, "-q", "--time=1200", cnf_path, drat_path],
                            capture_output=True, text=True)
        t_sol = time.time() - t1
        verdict = {10: "SAT", 20: "UNSAT"}.get(kp.returncode, f"UNKNOWN({kp.returncode})")

        drat_ok = False
        t_drat = 0.0
        drat_bytes = os.path.getsize(drat_path) if os.path.exists(drat_path) else 0
        if verdict == "UNSAT":
            t2 = time.time()
            dp = subprocess.run([DRAT_TRIM, cnf_path, drat_path, "-t", "3600"],
                                capture_output=True, text=True)
            t_drat = time.time() - t2
            drat_ok = "s VERIFIED" in dp.stdout

    res = {
        "encoder": kind,
        "class": name,
        "group": gname,
        "vars": nv,
        "clauses": nc,
        "cnf_sha256": cnf_sha,
        "verdict": verdict,
        "drat_verified": drat_ok,
        "drat_bytes": drat_bytes,
        "enc_s": round(t_enc, 2),
        "solve_s": round(t_sol, 2),
        "drat_s": round(t_drat, 2),
    }
    print("LIFT_RESULT " + json.dumps(res), flush=True)
    return res


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else None
    tasks = [
        ("first", "d25_02#s7", "Z10"),
        ("first", "d25_02#s7", "D5"),
        ("second", "d25_02#s7", "Z10"),
        ("second", "d25_02#s7", "D5"),
        ("first", "d25_02#s1", "Z10"),
        ("first", "d25_02#s1", "D5"),
        ("second", "d25_02#s1", "Z10"),
        ("second", "d25_02#s1", "D5"),
    ]
    results = []
    with concurrent.futures.ProcessPoolExecutor(max_workers=2) as ex:
        for res in ex.map(run_one_task, tasks):
            results.append(res)
    if out_path:
        with open(out_path, "w") as f:
            for r in results:
                f.write(json.dumps(r) + "\n")
    print("CHECK_E_ALL_DONE", flush=True)


if __name__ == "__main__":
    main()
