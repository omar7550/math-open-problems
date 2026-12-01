#!/usr/bin/env python3
"""gap_orders.py BUNDLE OUT.jsonl [MAXSEC] [own]

For 42 girth-4 entries the bundle starts its SAT work at the bound of Theorem 6.3 of
arXiv:2610.14110v1 (plus parity), which is above the entry printed in Table 4.  The orders
between the printed entry and that bound are therefore covered by NEITHER the authors'
exhaustive search NOR any proof of the bundle: they rest on Theorem 6.3 of a preprint.

This program runs those "gap" orders through a SAT encoder, kissat (DRAT proof) and the
audit's drat-trim: by default the bundle's own encoder (src/encoder.py, option set
lex_max + reversal + totalizer); with the 4th argument "own" the audit encoder
mc_encoder_plus.py (tree + own lex-leader, no reversal).  UNSAT at every gap order is what
Theorem 6.3 predicts; a SAT answer would contradict the theorem (or the encoder)."""
import hashlib, json, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
bundle, outp = sys.argv[1], sys.argv[2]
maxsec = int(sys.argv[3]) if len(sys.argv) > 3 else 120
own = len(sys.argv) > 4 and sys.argv[4] == "own"
only = set(tuple(map(int, x.split(","))) for x in sys.argv[5:])       # optional "r,z" filters
sys.path.insert(0, os.path.join(bundle, "src"))
S = os.environ.get("MC_SCRATCH", os.path.join(os.environ.get("TMPDIR", "/tmp"), "mixedcage-second-check"))
W = os.path.join(S, "gap"); os.makedirs(W, exist_ok=True)
KISSAT = os.environ.get("KISSAT", "kissat")
DRAT = os.environ.get("DRATTRIM", os.path.join(S, "tools/drat-trim/drat-trim"))
L = json.load(open(os.path.join(bundle, "out", "summary_ledger.json")))["entries"]
jobs = []
for e in L:
    r, z, g = e["r"], e["z"], e["g"]
    if g != 4 or (r, z) == (1, 2) or r > 2 * z - 2:
        continue
    thm = 3 * r + 2 * z + 2
    if r % 2 and thm % 2:
        thm += 1
    for n in range(e["paper_lb"], thm):
        if r % 2 and n % 2:
            continue
        if only and (r, z) not in only:
            continue
        jobs.append((r, z, n, thm))
done = set()
if os.path.exists(outp):
    for l in open(outp):
        d = json.loads(l); done.add((d["r"], d["z"], d["n"]))
print("gap orders:", len(jobs), "entries:", len({(r, z) for r, z, n, t in jobs}), flush=True)
for r, z, n, thm in jobs:
    if (r, z, n) in done:
        continue
    cnf = os.path.join(W, "g.cnf"); prf = os.path.join(W, "g.drat")
    if own:
        subprocess.run([sys.executable, os.path.join(HERE, "mc_encoder_plus.py"), "--n", str(n), "--r", str(r), "--z", str(z),
                        "--g", "4", "--root", "eb", "--lex", "XT", "--out", cnf], check=True, stdout=subprocess.DEVNULL)
        enc_name = "mc_encoder_plus.py eb XT"
    else:
        import encoder as Wk
        e = Wk.MixedCageEncoder(n, r, z, 4, root_mode="eb", sym_break="lex_max", use_reversal=True, card_method="tot")
        with open(cnf, "w") as f:
            f.write("p cnf %d %d\n" % (e.cnf.num_vars, len(e.cnf.clauses)))
            f.write("".join(" ".join(map(str, c)) + " 0\n" for c in e.cnf.clauses))
        enc_name = "bundle encoder.py eb lex_max reversal tot"
    t0 = time.time()
    p = subprocess.run([KISSAT, "-q", "--time=%d" % maxsec, cnf, prf], capture_output=True, text=True)
    rec = {"r": r, "z": z, "g": 4, "n": n, "theorem_6_3_plus_parity": thm, "encoder": enc_name,
           "status": {10: "SAT", 20: "UNSAT"}.get(p.returncode, "unknown"), "solve_sec": round(time.time() - t0, 2),
           "cnf_sha256": hashlib.sha256(open(cnf, "rb").read()).hexdigest()}
    if p.returncode == 20:
        t1 = time.time()
        q = subprocess.run([DRAT, cnf, prf, "-t", "20000"], capture_output=True, text=True)
        log = (q.stdout + q.stderr).replace("\r", "\n")
        rec["drat_verdict_lines"] = [l.strip() for l in log.split("\n") if l.strip().startswith("s ")]
        rec["drat_sec"] = round(time.time() - t1, 2)
        rec["proof_bytes"] = os.path.getsize(prf)
    for x in (cnf, prf):
        if os.path.exists(x):
            os.remove(x)
    with open(outp, "a") as f:
        f.write(json.dumps(rec) + "\n")
print("finished", flush=True)
