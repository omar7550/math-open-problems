#!/usr/bin/env python3
"""Census of the 78 symmetric (25,16,10) designs: one row per design.

usage: census.py DESIGNS.jsonl RESULTS_ALL.jsonl LIFT_RESULTS.jsonl SIGNING_SUMMARY.json OUT.tsv OUT.md
RESULTS_ALL.jsonl: the output of collect.py (monolithic runs, summaries of cube sets, enumerations, kissat runs,
row-search status lines).
LIFT_RESULTS.jsonl: lines of run_cover.py (mode lift:Z10 / lift:D5; design NAME#sN).
SIGNING_SUMMARY.json: {design: {"signings": n, "classes": m, "complete": bool, "reps": [names]}} (may be {}).

Verdict rules (a timeout is UNKNOWN):
  SAT    some run returned a signing that passed the integer check;
  UNSAT  some monolithic run returned UNSAT, or every one of the cubes of one cube set (same formula, same depth)
         returned UNSAT;
  the verdict of a design also holds for its dual (the transposed matrix signs the dual design); a design decided
  only in this way is marked 'by duality'.
The column 'confirmed by' lists every independent way in which the verdict was obtained for the design itself:
  mono:ENC/rROOT@host   monolithic CryptoMiniSat run, encoding ENC, tree root ROOT
  cubes:ENC/rROOT/dN    all cubes of depth N UNSAT (CryptoMiniSat under assumptions)
  kissat:E3+drat        kissat on the pure-CNF encoding with a DRAT proof checked by drat-trim
  rowsearch/rROOT, rowsearch2/rROOT   complete run of the dedicated search (src/rowsearch.c, src/rowsearch2.c)
                        with the gauge tree rooted at ROOT
and 'dual:NAME' if the dual design was decided on its own.
"""
import json
import sys


def main():
    desp, resp, liftp, sigp, out_tsv, out_md = sys.argv[1:7]
    des = [json.loads(l) for l in open(desp) if l.strip()]
    res = [json.loads(l) for l in open(resp) if l.strip()]
    try:
        lifts = [json.loads(l) for l in open(liftp) if l.strip()]
    except OSError:
        lifts = []
    try:
        sig = json.load(open(sigp))
    except OSError:
        sig = {}
    own = {d["name"]: {"sat": [], "unsat": [], "tried": []} for d in des}
    cubes = {}
    for r in res:
        d = r.get("design")
        if d not in own:
            continue
        mode, v = r.get("mode"), r.get("verdict")
        if mode == "bal:Z2":
            if r.get("solver") == "kissat":
                tag = "kissat:%s%s" % (r.get("enc"), "+drat" if r.get("proof") == "drat-verified" else "")
            else:
                tag = "mono:%s/r%s@%s" % (r.get("enc"), r.get("root", 0), r.get("host", "?"))
                if not r.get("dual", True):
                    tag += "/nodual"
            if v == "SAT" and r.get("verify", "PASS") == "PASS":
                own[d]["sat"].append(tag)
            elif v == "UNSAT":
                if r.get("solver") == "kissat" and r.get("proof") != "drat-verified":
                    tag += "(no proof check)"
                own[d]["unsat"].append(tag)
            elif v == "UNKNOWN":
                own[d]["tried"].append((tag, r.get("time_limit") or r.get("seconds") or 0))
        elif mode == "bal:Z2-cubes":
            key = (d, r.get("enc"), r.get("root", 0), r.get("depth", 1), r.get("cnf_sha256"))
            cubes[key] = {"n": r.get("ncubes"), "unsat": set(range(r.get("unsat", 0))), "sat": set(range(r.get("sat", 0))),
                          "unk": {-1 - t: 0 for t in range(r.get("unknown_at_limit", 0))}}
        elif mode in ("bal:Z2-cube", "bal:Z2-cube-enum"):
            key = (d, r.get("enc"), r.get("root", 0), r.get("depth", 1), r.get("cnf_sha256"))
            c = cubes.setdefault(key, {"n": r.get("ncubes"), "unsat": set(), "sat": set(), "unk": {}})
            if r.get("ncubes"):
                c["n"] = r["ncubes"]
            ci = r.get("cube")
            if v == "UNSAT" or (v == "COMPLETE" and r.get("count", 0) == 0):
                c["unsat"].add(ci)
            elif v == "SAT" and r.get("verify") == "PASS":
                c["sat"].add(ci)
            elif v in ("COMPLETE", "STOPPED") and r.get("count", 0) > 0:
                c["sat"].add(ci)
            elif v == "UNKNOWN":
                c["unk"][ci] = max(c["unk"].get(ci, 0), r.get("time_limit") or 0)
        elif mode == "bal:Z2-rowsearch":
            tag = "%s/r%s" % (r.get("solver"), r.get("root"))
            if r.get("solutions", 0) > 0 and r.get("checked_solutions") == r.get("solutions"):
                own[d]["sat"].append(tag)
            elif r.get("complete") and r.get("solutions") == 0:
                own[d]["unsat"].append(tag)
        elif mode == "bal:Z2-enum":
            if r.get("count", 0) > 0:
                own[d]["sat"].append("enum:%s/r%s@%s" % (r.get("enc"), r.get("root", 0), r.get("host", "?")))
    cube_note = {}
    for (d, enc, root, depth, sha), c in cubes.items():
        tag = "cubes:%s/r%s/d%s" % (enc, root, depth)
        if c["sat"]:
            own[d]["sat"].append(tag)
        elif c["n"] and len(c["unsat"]) == c["n"]:
            own[d]["unsat"].append(tag)
        else:
            done = len(c["unsat"])
            cube_note[d] = max(cube_note.get(d, (0, 0, "")), (done, c["n"] or 0, tag))
    verdict, conf = {}, {}
    for d in des:
        n = d["name"]
        o = own[n]
        if o["sat"] and o["unsat"]:
            verdict[n] = "CONFLICT"
        elif o["sat"]:
            verdict[n] = "SAT"
        elif o["unsat"]:
            verdict[n] = "UNSAT"
        else:
            verdict[n] = None
        conf[n] = sorted(set(o["sat"] or o["unsat"]))
    final = {}
    for d in des:
        n, du = d["name"], d["dual"]
        if verdict[n]:
            final[n] = verdict[n]
            if du != n and verdict[du]:
                if verdict[du] != verdict[n]:
                    final[n] = "CONFLICT"
                conf[n] = conf[n] + ["dual:" + du]
        elif du != n and verdict[du]:
            final[n] = verdict[du] + " (by duality)"
            conf[n] = ["dual:" + du]
        else:
            final[n] = "UNKNOWN"
    lift = {}
    for r in lifts:
        dn = r.get("design", "").split("#")[0]
        if not r.get("mode", "").startswith("lift:"):
            continue
        g = r["mode"][5:]
        lift.setdefault((dn, g), {}).setdefault(r["design"], {})[r.get("solver")] = (r.get("verdict"), r.get("proof"))
    rows = []
    for t, d in enumerate(des, 1):
        n = d["name"]
        s = sig.get(n, {})
        cols = {"number": t, "aut": d["aut"], "selfdual": "yes" if d["selfdual"] else "dual of %d" % int(d["dual"][4:]),
                "verdict": final[n], "confirmed": ", ".join(conf[n]) if conf[n] else "-"}
        if final[n] == "UNKNOWN":
            notes = []
            if n in cube_note:
                notes.append("%d of %d cubes UNSAT" % (cube_note[n][0], cube_note[n][1]))
            tl = max([x[1] for x in own[n]["tried"]] + [0])
            if tl:
                notes.append("no verdict in a monolithic run of %d s" % tl)
            cols["confirmed"] = "; ".join(notes) if notes else "-"
        cols["signings"] = ("%d%s" % (s["signings"], "" if s.get("complete") else "+ (list not complete)")) if s else ("0" if final[n].startswith("UNSAT") else "-")
        cols["classes"] = str(s["classes"]) if s else ("0" if final[n].startswith("UNSAT") else "-")
        for g in ("Z10", "D5"):
            L = lift.get((n, g))
            if not L:
                cols["lift_" + g] = "none (no signing)" if final[n].startswith("UNSAT") else "-"
                continue
            reps = s.get("reps") or sorted(L)
            nrep = len(reps)
            allun = sum(1 for rname in reps if any(v[0] == "UNSAT" for v in L.get(rname, {}).values()))
            two = sum(1 for rname in reps if sum(1 for v in L.get(rname, {}).values() if v[0] == "UNSAT") >= 2)
            drat = sum(1 for rname in reps if any(v == ("UNSAT", "drat-verified") for v in L.get(rname, {}).values()))
            sat = sum(1 for rname in reps if any(v[0] == "SAT" for v in L.get(rname, {}).values()))
            if sat:
                cols["lift_" + g] = "SAT for %d of %d classes" % (sat, nrep)
            else:
                cols["lift_" + g] = "UNSAT %d/%d (two solvers %d, DRAT %d)" % (allun, nrep, two, drat)
        rows.append(cols)
    keys = ["number", "aut", "selfdual", "verdict", "confirmed", "signings", "classes", "lift_Z10", "lift_D5"]
    with open(out_tsv, "w") as f:
        f.write("\t".join(keys) + "\n")
        for c in rows:
            f.write("\t".join(str(c[k]) for k in keys) + "\n")
    with open(out_md, "w") as f:
        f.write("| no. | \\|Aut\\| | self-dual | signing | confirmed by / state | signings | classes | lift Z_10 | lift D_5 |\n")
        f.write("|---|---|---|---|---|---|---|---|---|\n")
        for c in rows:
            f.write("| " + " | ".join(str(c[k]) for k in keys) + " |\n")
    with open(out_tsv[:-4] + ".json", "w") as f:
        json.dump({"rows": rows, "tags": {d["name"]: conf[d["name"]] for d in des},
                   "cube_progress": {"%s %s root %s depth %s" % (k[0], k[1], k[2], k[3]):
                                     {"cubes": c["n"], "unsat": len(c["unsat"]), "sat": len(c["sat"]),
                                      "unknown": len(set(c["unk"]) - c["unsat"] - c["sat"])}
                                     for k, c in cubes.items()}}, f, indent=1)
    cnt = {}
    for c in rows:
        cnt[c["verdict"]] = cnt.get(c["verdict"], 0) + 1
    print("verdicts:", dict(sorted(cnt.items())))
    two = sum(1 for c in rows if c["verdict"].startswith("UNSAT") and ("," in c["confirmed"]))
    print("UNSAT designs with at least two confirmations listed:", two)


if __name__ == "__main__":
    main()
