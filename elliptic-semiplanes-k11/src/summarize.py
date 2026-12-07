#!/usr/bin/env python3
"""Summary tables from the result files (run from the repository root).
usage: summarize.py > out/summary.txt"""
import collections
import glob
import json
import os
import statistics


def load(path):
    if not os.path.exists(path):
        return []
    return [json.loads(l) for l in open(path) if l.strip()]


def stats(xs):
    xs = sorted(xs)
    if not xs:
        return "-"
    return "min %.2f  median %.2f  max %.2f  sum %.0f" % (xs[0], statistics.median(xs), xs[-1], sum(xs))


def main():
    designs = load("data/designs_23_11_5.jsonl")
    ids = [d["id"] for d in designs]
    aut = collections.Counter(d["aut"] for d in designs)
    print("== designs ==")
    print("designs: %d   trivial Aut: %d   non-trivial: %d" % (len(ids), aut[1], len(ids) - aut[1]))
    print("|Aut| distribution:", " ".join("%d:%d" % kv for kv in sorted(aut.items())))
    print("self-dual: %d   dual pairs: %d" % (sum(1 for d in designs if d["dual"] == d["id"]),
                                               sum(1 for d in designs if d["dual"] > d["id"])))
    print("matched to the Spence file (197 designs with non-trivial Aut):", sum(1 for d in designs if d["spence"] is not None))
    dual = {d["id"]: d["dual"] for d in designs}

    print("\n== 5-fold covers of the 1106 designs (out/results_covers.jsonl, out/results_drat.jsonl, out/results_drat_full.jsonl, out/second_all.jsonl) ==")
    recs = load("out/results_covers.jsonl") + load("out/results_drat.jsonl") + load("out/results_drat_full.jsonl") + load("out/second_all.jsonl")
    groups = collections.defaultdict(list)
    for r in recs:
        groups[(r["stage"], r["solver"])].append(r)
    for key in sorted(groups):
        rs = groups[key]
        ver = collections.Counter(r["verdict"] for r in rs)
        proof = collections.Counter(r.get("proof", "none") for r in rs)
        best = {}
        for r in rs:
            if r["design"] not in best or best[r["design"]] == "UNKNOWN":
                best[r["design"]] = r["verdict"]
        missing = [i for i in ids if i not in best]
        print("%-14s %-8s records %4d  distinct designs %4d  verdicts %s  proofs %s" % (
            key[0], key[1], len(rs), len(best), dict(ver), dict(proof)))
        print("               seconds: %s   missing designs: %d" % (stats([r["seconds"] for r in rs]), len(missing)))
        if any("proof_bytes" in r for r in rs):
            pb = [r["proof_bytes"] / 1e6 for r in rs if "proof_bytes" in r]
            print("               proof MB: %s   drat-trim seconds: %s" % (stats(pb), stats([r["drat_s"] for r in rs if "drat_s" in r])))
        bad = [i for i in best if best.get(dual[i], best[i]) != best[i]]
        print("               designs whose dual has a different verdict: %d" % len(bad))
    k = groups.get(("sm_free", "kissat"), [])
    c = {r["design"]: r["verdict"] for r in groups.get(("sm_free", "cadical"), [])}
    if k and c:
        both = sum(1 for r in k if c.get(r["design"]) == r["verdict"] == "UNSAT")
        print("general covers: designs UNSAT with both kissat and CaDiCaL: %d" % both)
        print("CaDiCaL verdicts within 60 s: %d" % sum(1 for r in groups[("sm_free", "cadical")] if r["verdict"] == "UNSAT" and r["seconds"] < 60))

    pilot = [r for r in load("out/timing_test.jsonl") if r.get("proof") == "drat-verified"]
    drat = {r["design"] for r in groups.get(("sm_free_drat", "kissat"), []) if r.get("proof") == "drat-verified"} | {r["design"] for r in pilot}
    print("general covers: distinct designs with a drat-trim VERIFIED proof (including %d pilot runs): %d" % (len(pilot), len(drat)))
    if drat:
        idx = sorted(ids.index(i) for i in drat)
        print("               largest gap between consecutive certified designs in the list: %d" % max(b - a for a, b in zip([-1] + idx, idx + [len(ids)])))
    zd = {r["design"] for r in groups.get(("zm_drat", "kissat"), []) if r.get("proof") == "drat-verified"}
    print("Z_5 lifts: distinct designs with a drat-trim VERIFIED proof: %d" % len(zd))
    sec = {r["design"] for r in groups.get(("second_bfs", "kissat"), []) if r["verdict"] == "UNSAT"}
    print("second formulation: distinct designs UNSAT: %d" % len(sec))
    for r in load("out/naive_all_aborted.jsonl") + load("out/naive_pure.jsonl"):
        print("pure quadrilateral formulation:", r["design"], r["verdict"], r["seconds"])

    print("\n== prefix relaxation (out/relaxation_probe.jsonl) ==")
    for r in load("out/relaxation_probe.jsonl"):
        print("%s: first UNSAT at t = %s; SAT models all valid: %s; seconds %s" % (
            r["design"], r["first_unsat_t"], r["all_models_ok"], [h["seconds"] for h in r["history"]]))

    print("\n== controls (out/controls.jsonl, out/naive_controls.jsonl, out/second_controls.jsonl, out/mathon.jsonl) ==")
    for r in load("out/controls.jsonl") + load("out/naive_controls.jsonl") + load("out/second_controls.jsonl"):
        print("%-14s %-22s m=%d %-8s %-14s %6.2fs %s" % (r["design"], r["stage"], r["m"], r["solver"], r["verdict"], r["seconds"],
              r.get("witness_msg", "") or ("models=%s valid=%s" % (r.get("models"), r.get("all_models_valid")) if "models" in r else
                                           ("nsol=%s" % r["nsol"] if "nsol" in r else ""))))
    m = load("out/mathon.jsonl")
    for st in sorted({r["stage"] for r in m}):
        rs = [r for r in m if r["stage"] == st]
        print("%-16s designs %d verdicts %s  SAT: %s" % (st, len(rs), dict(collections.Counter(r["verdict"] for r in rs)),
                                                        [r["design"] for r in rs if r["verdict"] == "SAT"]))

    print("\n== encoder validation (out/validate_encoders.json) ==")
    if os.path.exists("out/validate_encoders.json"):
        for name, r in json.load(open("out/validate_encoders.json")).items():
            print(name, json.dumps(r))

    print("\n== biplanes, GF(2) (out/biplane_gf2.jsonl) ==")
    for r in load("out/biplane_gf2.jsonl"):
        print("%-12s 2-(%d,%d,2) |Aut| %-6s %-12s %s" % (r["design"], r["v"], r["k"], r["aut_design"], r["verdict"],
              "certificate: %d point pairs, re-check %s" % (r["certificate_pairs"], r["certificate_ok"]) if r["verdict"] == "INCONSISTENT"
              else "rank %d, 2^%d solutions, cover girth 6: %s" % (r["rank"], r["solutions_log2"], r["cover_girth6_ok"])))

    print("\n== cube-and-conquer on S_00: 117-point semiregular actions, Z_23 on 115 points, calibrations ==")
    for path in ("out/cc117.jsonl", "out/cc117_drat.jsonl", "out/cc117_cadical.jsonl", "out/cc115_z23.jsonl", "out/cc115_z23_cadical.jsonl", "out/calib_eo.jsonl", "out/calib_eo_q8z3.jsonl"):
        g = collections.defaultdict(list)
        for r in load(path):
            g[(r["instance"], r["solver"])].append(r)
        for key in sorted(g):
            rs = g[key]
            print("%-18s %-22s %-8s cubes %4d verdicts %s proofs %s seconds: %s" % (
                os.path.basename(path), key[0], key[1], len({r["cube"] for r in rs}), dict(collections.Counter(r["verdict"] for r in rs)),
                dict(collections.Counter(r.get("proof", "none") for r in rs)), stats([r["seconds"] for r in rs])))

    print("\n== non-semiregular cyclic action: Z_pm with orbits pm, pm, m (out/zpm/*.result.json) ==")
    for path in sorted(glob.glob("out/zpm/*.result.json")):
        r = json.load(open(path))
        print("%-28s %-22s %-8s symbreak=%s %-6s %6.2fs proof=%s %s" % (os.path.basename(path), r["instance"], r["solver"], r["symbreak"],
              r["verdict"], r["seconds"], r.get("proof"), r.get("witness_msg", "")))


def extra():
    print("\n== automorphism of order p with (p-1)/2 fixed points (out/zpfixed/) ==")
    for path in sorted(glob.glob("out/zpfixed/*.result.json")):
        r = json.load(open(path))
        print("%-36s %-22s %-8s sorted=%s %-8s %8.2fs %s" % (os.path.basename(path), r["instance"], r["solver"], r["symbreak"], r["verdict"],
              r["seconds"], r.get("witness_msg", "")))
    for path in sorted(glob.glob("out/zpfixed/*.cubes.jsonl")):
        rs = load(path)
        print("%-36s cubes run %d verdicts %s seconds: %s" % (os.path.basename(path), len(rs), dict(collections.Counter(r["verdict"] for r in rs)),
              stats([r["seconds"] for r in rs])))


if __name__ == "__main__":
    main()
    extra()
