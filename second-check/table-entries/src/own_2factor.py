#!/usr/bin/env python3
"""own_2factor.py TAG PARTS [--block CERT.json] [--time SEC]

Reproduction of the "partition by undirected 2-factor" argument for (2,3,5) on 24 vertices
with the audit's own formula (no code of the bundle):

  base       mc_encoder_plus.PlusFormula(24, 2, 3, 5): the definition (pair exclusivity,
             Sinz counters for 2 edges, 3 out-arcs, 3 in-arcs, every 3- and 4-cycle forbidden
             by an explicit clause in the step variables) plus the implied step-degree counts;
  2-factor   every edge variable fixed: H = C_p1 + C_p2 + ... on consecutive labels.  Every
             (2,3,5)-graph has a 2-regular edge set whose cycles have length >= 5, so after
             relabelling its edge set IS H for exactly one partition PARTS of 24;
  symmetry   lex-leader V <=_lex V o pi for generators pi of Aut(H) (rotation by one and a
             reflection of each cycle, exchange of two consecutive cycles of equal length),
             V = the arc variables in the fixed order  for v=1..23, u<v: A(u,v), A(v,u).
             Aut(H) maps solutions with edge set H to such solutions, and the lex-least
             member of an orbit satisfies V <= V o pi for every group element pi.
             No reversal of arcs is used.
  --block    for the listed graphs: every labelled copy with edge set H is generated (orbit
             under Aut(H), numpy), the copies that satisfy the symmetry constraints (evaluated
             directly) get one blocking clause each on the 552 arc variables.

kissat writes a DRAT proof, the audit's drat-trim checks it.  UNSAT without --block: no
(2,3,5)-graph has this 2-factor.  UNSAT with --block: every (2,3,5)-graph with this
2-factor is isomorphic to one of the listed graphs."""
import hashlib, itertools, json, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from mc_encoder_plus import PlusFormula

tag = sys.argv[1]
parts = [int(x) for x in sys.argv[2].split(",")]
block = sys.argv[sys.argv.index("--block") + 1] if "--block" in sys.argv else None
tlim = int(sys.argv[sys.argv.index("--time") + 1]) if "--time" in sys.argv else 3000
n = sum(parts)
assert n == 24 and all(p >= 5 for p in parts)
S = os.environ.get("MC_SCRATCH", os.path.join(os.environ.get("TMPDIR", "/tmp"), "mixedcage-second-check"))
W = os.path.join(S, "own2f", tag)
os.makedirs(W, exist_ok=True)
KISSAT = os.environ.get("KISSAT", "kissat")
DRAT = os.environ.get("DRATTRIM", os.path.join(S, "tools/drat-trim/drat-trim"))

cycles, off = [], 0
for p in parts:
    cycles.append(list(range(off, off + p))); off += p
Hedges = {(min(c[i], c[(i + 1) % len(c)]), max(c[i], c[(i + 1) % len(c)])) for c in cycles for i in range(len(c))}

gens = []
for c in cycles:
    p = len(c)
    rot = list(range(n)); ref = list(range(n))
    for i in range(p):
        rot[c[i]] = c[(i + 1) % p]
        ref[c[i]] = c[(-i) % p]
    gens += [rot, ref]
for a, b in zip(cycles, cycles[1:]):
    if len(a) == len(b):
        sw = list(range(n))
        for x, y in zip(a, b):
            sw[x], sw[y] = y, x
        gens.append(sw)
ordpairs = [pr for v in range(1, n) for u in range(v) for pr in ((u, v), (v, u))]
pos = {pr: k for k, pr in enumerate(ordpairs)}

body = os.path.join(W, "f.body")
with open(body, "w") as fh:
    F = PlusFormula(n, 2, 3, 5, fh)
    F.base()
    for (u, v), x in F.E.items():
        F.add([x] if (u, v) in Hedges else [-x])
    for pi in gens:
        pairs = []
        for (u, v) in ordpairs:
            x, y = F.A[(u, v)], F.A[(pi[u], pi[v])]
            if x != y:
                pairs.append((x, y))
        prev = None
        for i, (x, y) in enumerate(pairs):          # V <=_lex V o pi
            pre = [] if prev is None else [-prev]
            F.add(pre + [-x, y])
            if i + 1 < len(pairs):
                eq = F.new()
                F.add(pre + [-x, -y, eq])
                F.add(pre + [x, y, eq])
                prev = eq
    nblock = 0
    info = {}
    if block:
        import numpy as np
        assert parts == [6, 6, 6, 6]
        D = json.load(open(block))
        d6 = []
        for a in range(6):
            d6.append([(i + a) % 6 for i in range(6)])
            d6.append([(a - i) % 6 for i in range(6)])
        d6 = np.array(d6, dtype=np.int64)
        idx = np.array(list(itertools.product(range(12), repeat=4)), dtype=np.int64)
        blocks = []
        for tau in itertools.permutations(range(4)):
            Pm = np.empty((idx.shape[0], n), dtype=np.int64)
            for b in range(4):
                Pm[:, 6 * b:6 * b + 6] = 6 * tau[b] + d6[idx[:, b]]
            blocks.append(Pm)
        AUT = np.concatenate(blocks)
        au = np.array([p[0] for p in ordpairs]); av = np.array([p[1] for p in ordpairs])
        gidx = [np.array([pos[(g[u], g[v])] for (u, v) in ordpairs]) for g in gens]
        per = []
        for G in D["graphs"]:
            adj = {v: [] for v in range(n)}
            for u, v in G["edges"]:
                adj[u].append(v); adj[v].append(u)
            lab, seen, b = {}, set(), 0
            for s in range(n):
                if s in seen:
                    continue
                prevv, cur, i = None, s, 0
                while True:
                    lab[cur] = 6 * b + i; seen.add(cur); i += 1
                    nx = [w for w in adj[cur] if w != prevv]
                    prevv, cur = cur, nx[0]
                    if cur == s:
                        break
                assert i == 6
                b += 1
            M = np.zeros((n, n), dtype=bool)
            for u, v in G["arcs"]:
                M[lab[u], lab[v]] = True
            rows = [np.packbits(M[AUT[c:c + 62208][:, au], AUT[c:c + 62208][:, av]], axis=1) for c in range(0, AUT.shape[0], 62208)]
            V = np.unpackbits(np.unique(np.concatenate(rows), axis=0), axis=1)[:, :len(ordpairs)].astype(bool)
            ok = np.ones(V.shape[0], dtype=bool)
            for ix in gidx:
                comp = V[:, ix]
                d = V != comp
                first = d.argmax(axis=1)
                ok &= (~d.any(axis=1)) | (~V[np.arange(V.shape[0]), first])      # V < comp at the first difference
            per.append(int(ok.sum()))
            for row in V[ok]:
                F.add([-F.A[ordpairs[k]] if row[k] else F.A[ordpairs[k]] for k in range(len(ordpairs))])
                nblock += 1
        info = {"blocked_per_graph": per}
    F.flush()
cnf = os.path.join(W, "f.cnf"); prf = os.path.join(W, "proof.drat")
with open(cnf, "w") as f:
    f.write("p cnf %d %d\n" % (F.nv, F.nc))
    with open(body) as b:
        while True:
            chunk = b.read(1 << 24)
            if not chunk:
                break
            f.write(chunk)
os.remove(body)
rec = {"tag": tag, "parts": parts, "vars": F.nv, "clauses": F.nc, "generators": len(gens), "blocking_clauses": nblock,
       "cnf_sha256": hashlib.sha256(open(cnf, "rb").read()).hexdigest(), "host": os.uname().nodename}
rec.update(info)
t0 = time.time()
p = subprocess.run([KISSAT, "-q", "--time=%d" % tlim, cnf, prf], capture_output=True, text=True)
rec["solve_sec"] = round(time.time() - t0, 1)
rec["status"] = {10: "SAT", 20: "UNSAT"}.get(p.returncode, "unknown")
if p.returncode == 10:
    lits = [int(x) for line in p.stdout.splitlines() if line.startswith("v") for x in line.split()[1:]]
    true = {x for x in lits if x > 0}
    rec["model_arcs"] = [[u, v] for (u, v), x in F.A.items() if x in true]
    rec["witness_complete"] = {abs(x) for x in lits if x} == set(range(1, F.nv + 1))
if p.returncode == 20:
    t1 = time.time()
    q = subprocess.run([DRAT, cnf, prf, "-t", "40000"], capture_output=True, text=True)
    log = (q.stdout + q.stderr).replace("\r", "\n")
    rec["drat_verdict_lines"] = [l.strip() for l in log.split("\n") if l.strip().startswith("s ")]
    rec["drat_sec"] = round(time.time() - t1, 1)
    rec["proof_bytes"] = os.path.getsize(prf)
    rec["proof_sha256"] = hashlib.sha256(open(prf, "rb").read()).hexdigest()
for x in (cnf, prf):
    if os.path.exists(x):
        os.remove(x)
print(json.dumps(rec), flush=True)
