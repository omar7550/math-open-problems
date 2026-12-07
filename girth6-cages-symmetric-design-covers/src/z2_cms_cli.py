#!/usr/bin/env python3
"""Same problem and encoding as z2_cms.py (balanced Z_2-signing with native XOR constraints), but
through the cryptominisat5 command-line binary and a DIMACS file with XOR lines ('x l1 l2 ... 0'
means the XOR of the literals is true).  Used on hosts without the pycryptosat module.
usage: z2_cms_cli.py DESIGNS.jsonl RESULTS.jsonl [--par N] [--time T] [--only NAMES] [--reverse]
Environment: CMS5 = path of cryptominisat5 (default 'cryptominisat5'), RUNS = directory for instance files."""
import argparse
import itertools
import json
import os
import subprocess
import sys
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cover_encode import spanning_tree  # noqa: E402

CMS5 = os.environ.get("CMS5", "cryptominisat5")
RUNS = os.environ.get("RUNS", os.path.join(os.path.dirname(HERE), "runs"))


def solve(des, tlimit):
    rows = des["rows"]
    v = len(rows)
    D = [[int(ch) for ch in r] for r in rows]
    lam = des["lam"]
    r = lam // 2
    lines = []
    nvar = 0
    N = {}
    for i in range(v):
        for c in range(v):
            if D[i][c]:
                nvar += 1
                N[i, c] = nvar
    for (i, c) in spanning_tree(D):
        lines.append("-%d 0" % N[i, c])

    def pair(a_vars, b_vars):
        nonlocal nvar
        ys = []
        for a, b in zip(a_vars, b_vars):
            nvar += 1
            lines.append("x-%d %d %d 0" % (a, b, nvar))          # a xor b xor y = 0
            ys.append(nvar)
        if r % 2 == 1:
            lines.append("x" + " ".join(map(str, ys)) + " 0")
        else:
            lines.append("x-" + " ".join(map(str, ys)) + " 0")
        for S in itertools.combinations(ys, r + 1):
            lines.append(" ".join(str(-x) for x in S) + " 0")
        for S in itertools.combinations(ys, len(ys) - r + 1):
            lines.append(" ".join(str(x) for x in S) + " 0")

    for i in range(v):
        for j in range(i + 1, v):
            common = [c for c in range(v) if D[i][c] and D[j][c]]
            pair([N[i, c] for c in common], [N[j, c] for c in common])
    for c in range(v):
        for c2 in range(c + 1, v):
            common = [i for i in range(v) if D[i][c] and D[i][c2]]
            pair([N[i, c] for i in common], [N[i, c2] for i in common])
    os.makedirs(RUNS, exist_ok=True)
    path = os.path.join(RUNS, des["name"] + ".bal_Z2.cms.cnf")
    with open(path, "w") as f:
        f.write("p cnf %d %d\n" % (nvar, len(lines)))
        f.write("\n".join(lines) + "\n")
    t0 = time.time()
    p = subprocess.run([CMS5, "--verb", "0", "--maxtime", str(tlimit), path], capture_output=True, text=True)
    secs = time.time() - t0
    os.remove(path)
    res = {"design": des["name"], "v": v, "k": des["k"], "lam": lam, "mode": "bal:Z2",
           "solver": "cryptominisat5-cli", "seconds": round(secs, 3), "vars": nvar, "time_limit": tlimit,
           "proof": "none", "dual": True}
    out = p.stdout
    if "s SATISFIABLE" in out:
        true = set()
        for line in out.splitlines():
            if line.startswith("v "):
                true.update(int(z) for z in line[2:].split() if int(z) > 0)
        sign = {ic: (1 if var in true else 0) for ic, var in N.items()}
        ok = all(sum(1 for c in range(v) if D[i][c] and D[j][c] and sign[i, c] != sign[j, c]) == r
                 for i in range(v) for j in range(i + 1, v))
        res["verdict"] = "SAT"
        res["verify"] = "PASS" if ok else "FAIL"
        res["signing"] = {"%d,%d" % ic: sg for ic, sg in sorted(sign.items())}
    elif "s UNSATISFIABLE" in out:
        res["verdict"] = "UNSAT"
    else:
        res["verdict"] = "UNKNOWN"
        res["rc"] = p.returncode
    return res


def work(task):
    des, tlimit = task
    try:
        return solve(des, tlimit)
    except Exception as exc:
        return {"design": des["name"], "mode": "bal:Z2", "solver": "cryptominisat5-cli", "verdict": "ERROR", "error": repr(exc)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("designs")
    ap.add_argument("results")
    ap.add_argument("--par", type=int, default=1)
    ap.add_argument("--time", type=int, default=600)
    ap.add_argument("--only", default="")
    ap.add_argument("--reverse", action="store_true")
    a = ap.parse_args()
    designs = [json.loads(l) for l in open(a.designs) if l.strip()]
    if a.only:
        keep = set(a.only.split(","))
        designs = [d for d in designs if d["name"] in keep]
    if a.reverse:
        designs.reverse()
    done = set()
    if os.path.exists(a.results):
        for l in open(a.results):
            try:
                rr = json.loads(l)
            except Exception:
                continue
            if rr.get("verdict") in ("SAT", "UNSAT"):
                done.add(rr["design"])
    todo = [d for d in designs if d["name"] not in done]
    print("%d designs, %d to run, bal:Z2 with cryptominisat5 (cli)" % (len(designs), len(todo)), flush=True)
    counts = {}
    with Pool(a.par) as pool, open(a.results, "a") as out:
        for n, res in enumerate(pool.imap_unordered(work, [(d, a.time) for d in todo]), 1):
            out.write(json.dumps(res) + "\n")
            out.flush()
            counts[res["verdict"]] = counts.get(res["verdict"], 0) + 1
            print(n, res["design"], res["verdict"], res.get("seconds"), res.get("verify", ""), res.get("error", ""), flush=True)
    print("DONE bal:Z2 cryptominisat5-cli", counts, flush=True)


if __name__ == "__main__":
    main()
