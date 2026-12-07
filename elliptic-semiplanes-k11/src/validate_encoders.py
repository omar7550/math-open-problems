#!/usr/bin/env python3
"""Exact-count validation of the two encoders in cover_sat.py on the trivial design J_m
(v = k = lambda = m), where the answer is known independently.

For m = 5 the girth-6 covers of J_5 are the type-C elliptic semiplanes 25_5 (AG(2,5) minus
a parallel class).  Three independent numbers are compared:
  (1) theory: the plane of order 5 is unique; the group of AG(2,5) fixing a direction has
      order 2000 and induces a group of order 400 on the 5 + 5 classes, the kernel (5
      translations) fixes every class.  Hence 120^2/400 = 36 class-labelled structures,
      each with 120/5 = 24 tree-normalised voltage assignments: 864.
  (2) brute force, no SAT: choose for every point i >= 1 an ordered sharply transitive
      5-tuple with first entry the identity (1344 choices) and count the 4-tuples that are
      pairwise compatible.
  (3) all-solutions enumeration of the CNF of encode_sm without the conjugacy symmetry
      breaking (blocking clauses on the voltage variables), every model checked on the
      explicit graph.
The regular (Z_m) encoder is checked the same way against a brute-force count, and the
symmetry-broken encoders are checked to return exactly the solutions whose star voltage is
in normal form.

usage: validate_encoders.py OUT_JSON
"""
import itertools
import json
import os
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cover_sat as cs  # noqa: E402


def brute_sm(m):
    perms = list(itertools.permutations(range(m)))
    tuples = []

    def rec(rows):
        if len(rows) == m:
            tuples.append(tuple(rows))
            return
        for p in perms:
            if all(all(p[a] != r[a] for a in range(m)) for r in rows):
                rec(rows + [p])
    rec([tuple(range(m))])
    T = np.array(tuples, dtype=np.int64)            # (n, m blocks, m)
    n = len(tuples)
    inv = np.argsort(T, axis=2)                     # inverse permutations
    C = np.zeros((n, n), dtype=bool)
    for s in range(n):
        # r_c = t_c^{-1} s_c for all t: r[t, c, a] = inv[t, c, T[s, c, a]]
        idx = np.broadcast_to(T[s][None, :, :], (n, m, m))
        r = np.take_along_axis(inv, idx, axis=2)
        mask = (1 << r).sum(axis=1)                 # over blocks c, per point a
        C[s] = (mask == (1 << m) - 1).all(axis=1)
    assert (C == C.T).all()
    # ordered (m-1)-tuples of pairwise compatible entries
    total = 0
    Ci = C.astype(np.int64)

    def count_cliques(cand, depth):
        if depth == 0:
            return 1
        if depth == 1:
            return len(cand)
        tot = 0
        for s in cand:
            nxt = [t for t in cand if C[s, t]]
            tot += count_cliques(nxt, depth - 1)
        return tot
    if m - 1 >= 3:
        for s in range(n):
            nb = np.flatnonzero(C[s])
            sub = Ci[np.ix_(nb, nb)]
            if m - 1 == 4:
                total += int(np.trace(sub @ sub @ sub))
            else:
                total += count_cliques(list(nb), m - 2)
    else:
        total = count_cliques(list(range(n)), m - 1)
    return n, total


def brute_zm(m):
    rows = [(0,) + p for p in itertools.permutations(range(1, m))]

    def ok(r, s):
        return len({(r[c] - s[c]) % m for c in range(m)}) == m
    cnt = 0

    def rec(chosen):
        nonlocal cnt
        if len(chosen) == m - 1:
            cnt += 1
            return
        for r in rows:
            if all(ok(r, s) for s in chosen):
                rec(chosen + [r])
    rec([])
    return cnt


def enumerate_models(cnf, info, M, m, k, cap=100000):
    if info["kind"] == "zm":
        proj = [x for e in info["inc"] for x in info["G"][e]]
    else:
        proj = [x for e in info["inc"] for row in info["P"][e] for x in row]
    fd, path = tempfile.mkstemp(suffix=".cnf")
    os.close(fd)
    n, valid, sols = 0, True, []
    try:
        while n < cap:
            cnf.write(path)
            ver, true = cs.run_solver("kissat", path, 600)
            if ver != "SAT":
                assert ver == "UNSAT"
                break
            n += 1
            perms = cs.decode_perms(true, info)
            nv, edges = cs.cover_edges(M, m, perms)
            valid = valid and cs.check_cover(nv, edges, k)[0]
            sols.append(perms)
            cnf.add(*[-x for x in proj if x in true])
    finally:
        os.remove(path)
    return n, valid, sols


def main():
    out = {}
    for m in (3, 4, 5):
        M = [[1] * m for _ in range(m)]
        ntuples, bs = brute_sm(m)
        bz = brute_zm(m)
        res = {"sharply_transitive_tuples": ntuples, "brute_sm": bs, "brute_zm": bz}
        for dual in (False, True):
            cnf, info = cs.encode_sm(M, m, dual=dual, symbreak=False)
            n, valid, sols = enumerate_models(cnf, info, M, m, m)
            res["sat_sm_dual%d" % dual] = n
            res["sat_sm_dual%d_valid" % dual] = valid
            if not dual:
                T = cs.tree_edges(M)
                e = cs.star_edge(M, T)
                reps = {}
                for p in itertools.permutations(range(m)):
                    if all(p[a] != a for a in range(m)):
                        reps.setdefault(cs.cycle_type(p), p)
                res["sm_expected_with_symbreak"] = sum(1 for s in sols if s[e] in set(reps.values()))
            cnf, info = cs.encode_sm(M, m, dual=dual, symbreak=True)
            n2, valid2, _ = enumerate_models(cnf, info, M, m, m)
            res["sat_sm_symbreak_dual%d" % dual] = n2
            res["sat_sm_symbreak_dual%d_valid" % dual] = valid2
            cnf, info = cs.encode_zm(M, m, dual=dual, symbreak=False)
            n3, valid3, zsols = enumerate_models(cnf, info, M, m, m)
            res["sat_zm_dual%d" % dual] = n3
            res["sat_zm_dual%d_valid" % dual] = valid3
        if m == 5:
            res["theory_sm"] = 864
        res["agree"] = (res["sat_sm_dual0"] == res["sat_sm_dual1"] == bs and res["sat_zm_dual0"] == res["sat_zm_dual1"] == bz
                        and res["sat_sm_symbreak_dual0"] == res["sat_sm_symbreak_dual1"] == res["sm_expected_with_symbreak"]
                        and all(res[x] for x in res if x.endswith("_valid")) and (m != 5 or bs == 864))
        out["J_%d" % m] = res
        print("J_%d" % m, json.dumps(res), flush=True)
    with open(sys.argv[1], "w") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
