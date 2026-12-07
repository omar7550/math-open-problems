#!/usr/bin/env python3
"""check_235.py BUNDLE [--final]

Audit of the claim "exactly 24 (2,3,5)-graphs on 24 vertices" (section 5 of the report).

 1. the 24 graphs of certs/enum_235_24_exact24.json: valid from the definition (audit verifier),
    every edge 2-factor is four hexagons; pairwise non-isomorphic and closed under reversing
    all arcs (canonical form used here: the least arc vector in the orbit under Aut(4 C_6),
    which is a complete invariant because an isomorphism maps edge 2-factor to edge 2-factor);
 2. partitions of 24 into parts >= 5 are counted (26);
 3. WITHOUT a solver: for each of the 24 graphs, every labelled copy whose edge set is the
    fixed 2-factor H = 4 C_6 of the bundle's encoder is generated (the orbit under the 497,664
    automorphisms of H), and the bundle's symmetry-breaking constraints (read from
    src/enum_235_2factors.py: V <= V o sigma, or >=, for the listed generators, in the order of
    `allowed_pairs`; with the option "reversal" also against the converse) are evaluated
    directly.  The number of labelled copies that satisfy them must equal the number of
    blocking clauses of the bundle's enumeration (2592 for lex_min without reversal, 1296
    for lex_max with reversal) if that enumeration found every model inside the 24 classes;
 4. --final: the bundle's base formula for H (option set lex_min, no reversal, totalizer) is
    regenerated, the blocking clauses of step 3 (computed here, not by a solver) are added,
    and kissat + the audit's drat-trim are run on the result.  UNSAT means: every (2,3,5)-graph
    with 2-factor 4 C_6 is isomorphic to one of the 24, provided the base clauses and the
    symmetry breaking of the bundle are sound (read in AUDIT.md, B(iii))."""
import hashlib, itertools, json, os, subprocess, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mc_graph as mg

bundle = sys.argv[1]
FINAL = "--final" in sys.argv
D = json.load(open(os.path.join(bundle, "certs", "enum_235_24_exact24.json")))
graphs = D["graphs"]
n = 24
out = {}

# ---------------------------------------------------------------- 1
cyc_types = []
for G in graphs:
    H = {"n": n, "edges": G["edges"], "arcs": G["arcs"]}
    ok, msg = mg.check(H, 2, 3, 5)
    assert ok, msg
    adj = {v: [] for v in range(n)}
    for u, v in G["edges"]:
        adj[u].append(v); adj[v].append(u)
    seen, lens = set(), []
    for s0 in range(n):
        if s0 in seen:
            continue
        L, prev, cur = 0, None, s0
        while True:
            seen.add(cur); L += 1
            nxt = [w for w in adj[cur] if w != prev][0]
            prev, cur = cur, nxt
            if cur == s0:
                break
        lens.append(L)
    cyc_types.append(tuple(sorted(lens)))
out["valid"] = 24
out["two_factor_types"] = sorted(set(cyc_types))
print("step 1 done", file=sys.stderr, flush=True)

# ---------------------------------------------------------------- 2
def parts(rem, mx, mn=5):
    if rem == 0:
        return [[]]
    return [[p] + rest for p in range(min(rem, mx), mn - 1, -1) for rest in parts(rem - p, p, mn)]
P24 = parts(24, 24)
out["partitions_of_24_into_parts_ge_5"] = len(P24)
out["by_number_of_parts"] = {k: sum(1 for p in P24 if len(p) == k) for k in range(1, 5)}

# ---------------------------------------------------------------- 3
# H as in build_2factor([6,6,6,6]): cycles {6b..6b+5}, edges 6b+i - 6b+(i+1 mod 6)
def to_H_labels(G):
    adj = {v: [] for v in range(n)}
    for u, v in G["edges"]:
        adj[u].append(v); adj[v].append(u)
    lab, seen, b = {}, set(), 0
    for s in range(n):
        if s in seen:
            continue
        prev, cur, i = None, s, 0
        while True:
            lab[cur] = 6 * b + i; seen.add(cur); i += 1
            nx = [w for w in adj[cur] if w != prev]
            prev, cur = cur, nx[0]
            if cur == s:
                break
        assert i == 6
        b += 1
    M = np.zeros((n, n), dtype=bool)
    for u, v in G["arcs"]:
        M[lab[u], lab[v]] = True
    return M

d6 = []
for a in range(6):
    d6.append([(i + a) % 6 for i in range(6)])
    d6.append([(a - i) % 6 for i in range(6)])
d6 = np.array(d6, dtype=np.int8)                       # 12 x 6
idx = np.array(list(itertools.product(range(12), repeat=4)), dtype=np.int16)   # 20736 x 4
blocks = []
for tau in itertools.permutations(range(4)):
    Pm = np.empty((idx.shape[0], n), dtype=np.int8)
    for b in range(4):
        Pm[:, 6 * b:6 * b + 6] = 6 * tau[b] + d6[idx[:, b]]
    blocks.append(Pm)
AUT = np.concatenate(blocks)                           # 497664 x 24, a group, closed under inverse
out["aut_H_order"] = int(AUT.shape[0])

def distH(u, v):
    if u // 6 != v // 6:
        return 999
    d = abs(u - v) % 6
    return min(d, 6 - d)
allowed = [(u, v) for u in range(n) for v in range(n) if distH(u, v) >= 4]   # order of the encoder
assert len(allowed) == 432
pos = {p: k for k, p in enumerate(allowed)}
au = np.array([p[0] for p in allowed]); av = np.array([p[1] for p in allowed])

# generators exactly as aut_generators() of the bundle: per cycle shift +1 and reflection, then
# swaps of adjacent equal cycles
gens = []
for b in range(4):
    s = list(range(n)); r = list(range(n))
    for i in range(6):
        s[6 * b + i] = 6 * b + (i + 1) % 6
        r[6 * b + i] = 6 * b + (-i) % 6
    gens.append(s); gens.append(r)
for b in range(3):
    s = list(range(n))
    for i in range(6):
        s[6 * b + i], s[6 * (b + 1) + i] = 6 * (b + 1) + i, 6 * b + i
    gens.append(s)
gidx = [np.array([pos[(g[u], g[v])] for (u, v) in allowed]) for g in gens]
ridx = np.array([pos[(v, u)] for (u, v) in allowed])

def lex_ok(V, comp, mode):
    d = V != comp
    anyd = d.any(axis=1)
    first = d.argmax(axis=1)
    vf = V[np.arange(V.shape[0]), first]
    return (~anyd) | (vf if mode == "lex_max" else ~vf)

per_class = []
orbit_min, conv_min = [], []
models = {"B": [], "A": []}
t0 = time.time()
ident_row = None
for gi, G in enumerate(graphs):
    M = to_H_labels(G)
    MT = M.T.copy()
    V0 = np.packbits(M[au, av])                     # the copy with the identity labelling
    stab = 0
    mn, mnc = None, None
    keepB, keepA = [], []
    for c in range(0, AUT.shape[0], 62208):
        Pinv = AUT[c:c + 62208].astype(np.int64)
        V = M[Pinv[:, au], Pinv[:, av]]             # all labelled copies (with repetitions)
        packed = np.packbits(V, axis=1)
        stab += int((packed == V0).all(axis=1).sum())
        m1 = min(map(bytes, packed)); mn = m1 if mn is None or m1 < mn else mn
        m2 = min(map(bytes, np.packbits(MT[Pinv[:, au], Pinv[:, av]], axis=1))); mnc = m2 if mnc is None or m2 < mnc else mnc
        okB = np.ones(V.shape[0], dtype=bool)
        okA = np.ones(V.shape[0], dtype=bool)
        for ix in gidx:
            comp = V[:, ix]
            okB &= lex_ok(V, comp, "lex_min")
            okA &= lex_ok(V, comp, "lex_max")
        okA &= lex_ok(V, V[:, ridx], "lex_max")
        keepB.append(packed[okB]); keepA.append(packed[okA])
    UB = np.unique(np.concatenate(keepB), axis=0); UA = np.unique(np.concatenate(keepA), axis=0)
    orbit_min.append(mn); conv_min.append(mnc)
    per_class.append({"index": gi, "aut_order": stab, "labelled_copies_on_H": AUT.shape[0] // stab,
                      "models_B_lexmin_norev": int(UB.shape[0]), "models_A_lexmax_rev": int(UA.shape[0])})
    models["B"].append(np.unpackbits(UB, axis=1)[:, :432].astype(bool)); models["A"].append(np.unpackbits(UA, axis=1)[:, :432].astype(bool))
    print("orbit of graph", gi, "done", per_class[-1], round(time.time() - t0, 1), file=sys.stderr, flush=True)
out["per_class"] = per_class
out["distinct_canonical_forms"] = len(set(orbit_min))      # canonical form = least vector of the Aut(H)-orbit
out["closed_under_converse"] = set(conv_min) == set(orbit_min)
out["self_converse"] = sum(1 for a, b in zip(orbit_min, conv_min) if a == b)
out["sec_orbits"] = round(time.time() - t0, 1)
out["aut_orders"] = [p["aut_order"] for p in per_class]
out["total_models_B"] = sum(p["models_B_lexmin_norev"] for p in per_class)
out["total_models_A"] = sum(p["models_A_lexmax_rev"] for p in per_class)
out["min_max_B_per_class"] = [min(p["models_B_lexmin_norev"] for p in per_class), max(p["models_B_lexmin_norev"] for p in per_class)]
out["bundle_blocked_B"] = json.load(open(os.path.join(bundle, "out", "tf_235_24_enum_6666_B_tot.json")))["results"][0]["blocked_clauses_count"]
out["bundle_blocked_A"] = json.load(open(os.path.join(bundle, "out", "tf_235_24_enum_6666.json")))["results"][0]["blocked_clauses_count"]
out["bundle_min_max_B"] = [json.load(open(os.path.join(bundle, "out", "verify_235_blocking_B.json")))[k] for k in ("min_blocked_per_cage", "max_blocked_per_cage")]

# ---------------------------------------------------------------- 4
if FINAL:
    sys.path.insert(0, os.path.join(bundle, "src"))
    import enum_235_2factors as T
    S = os.environ.get("MC_TMP", os.path.join(os.environ.get("TMPDIR", "/tmp"), "mixedcage-second-check-c235"))
    os.makedirs(S, exist_ok=True)
    KISSAT = os.environ.get("KISSAT", "kissat")
    DRAT = os.environ.get("DRATTRIM", "drat-trim")
    fin = {}
    for tag, sb, rev in (("B", "lex_min", False), ("A", "lex_max", True)):
        enc = T.Fixed2FactorEncoder([6, 6, 6, 6], 3, sym_break=sb, use_reversal=rev, card_method="tot")
        assert enc.allowed_pairs == allowed and [enc.A[p] for p in allowed] == list(range(1, 433))
        Vall = np.concatenate(models[tag])
        blocks_txt = []
        for row in Vall:
            blocks_txt.append(" ".join(str(-(k + 1)) if row[k] else str(k + 1) for k in range(432)) + " 0\n")
        cnf = os.path.join(S, "final_%s.cnf" % tag); prf = os.path.join(S, "final_%s.drat" % tag)
        with open(cnf, "w") as f:
            f.write("p cnf %d %d\n" % (enc.cnf.num_vars, len(enc.cnf.clauses) + len(blocks_txt)))
            f.write("".join(" ".join(map(str, c)) + " 0\n" for c in enc.cnf.clauses))
            f.write("".join(blocks_txt))
        t1 = time.time()
        p = subprocess.run([KISSAT, "-q", "--time=3000", cnf, prf], capture_output=True, text=True)
        t2 = time.time()
        rec = {"vars": enc.cnf.num_vars, "base_clauses": len(enc.cnf.clauses), "blocking_clauses": len(blocks_txt),
               "kissat_rc": p.returncode, "solve_sec": round(t2 - t1, 1),
               "cnf_sha256": hashlib.sha256(open(cnf, "rb").read()).hexdigest()}
        if p.returncode == 20:
            q = subprocess.run([DRAT, cnf, prf, "-t", "40000"], capture_output=True, text=True)
            log = (q.stdout + q.stderr).replace("\r", "\n")
            rec["drat_verdict_lines"] = [l.strip() for l in log.split("\n") if l.strip().startswith("s ")]
            rec["drat_sec"] = round(time.time() - t2, 1)
            rec["proof_bytes"] = os.path.getsize(prf)
        for x in (cnf, prf):
            if os.path.exists(x):
                os.remove(x)
        fin[tag] = rec
    out["final"] = fin
print(json.dumps(out, indent=1))
