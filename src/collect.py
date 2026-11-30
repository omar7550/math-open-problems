#!/usr/bin/env python3
"""Collect result lines (one per design, stage and solver) into one file.
usage: collect.py OUT.jsonl FILE_OR_LOG ...
A file ending in .log (or .log.gz) is searched for lines starting with RESULT (written by run_batch.py and
run_cubes.py); any other file is read as JSON lines.  Exact duplicates are dropped.  Signings and enumerated lists
are kept.  The lines of single cubes (mode bal:Z2-cube) go to OUT with the ending .cubes.jsonl.gz instead, and OUT
gets one summary line per cube set (mode bal:Z2-cubes: design, formula, cubes, numbers of UNSAT / SAT / UNKNOWN)."""
import gzip
import json
import sys


def main():
    out = sys.argv[1]
    seen = set()
    recs = []
    for path in sys.argv[2:]:
        try:
            f = gzip.open(path, "rt") if path.endswith(".gz") else open(path)
        except OSError:
            continue
        for line in f:
            if path.endswith(".log") or path.endswith(".log.gz"):
                if not line.startswith("RESULT "):
                    continue
                line = line[7:]
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except Exception:
                continue
            key = json.dumps({k: r.get(k) for k in ("design", "mode", "solver", "enc", "dual", "root", "host", "verdict",
                                                    "seconds", "cnf_sha256", "time_limit", "cube", "depth", "worker",
                                                    "transposed", "range")}, sort_keys=True)
            if key in seen:
                continue
            seen.add(key)
            recs.append(r)
    cubes = [r for r in recs if r.get("mode") in ("bal:Z2-cube", "bal:Z2-cube-enum")]
    recs = [r for r in recs if r.get("mode") not in ("bal:Z2-cube", "bal:Z2-cube-enum")]
    sets = {}
    for r in cubes:
        key = (r["design"], r.get("enc"), r.get("root", 0), r.get("depth", 1), r.get("cnf_sha256"))
        c = sets.setdefault(key, {"n": r.get("ncubes"), "unsat": set(), "sat": set(), "unk": set(), "points": r.get("cube_points"),
                                  "seconds": 0.0, "hosts": set()})
        v = r.get("verdict")
        (c["unsat"] if v == "UNSAT" else c["sat"] if v == "SAT" else c["unk"]).add(r.get("cube"))
        c["seconds"] += r.get("seconds") or 0
        c["hosts"].add(r.get("host"))
    for (d, enc, root, depth, sha), c in sorted(sets.items(), key=lambda kv: (kv[0][0], str(kv[0][2]), kv[0][3])):
        unk = c["unk"] - c["unsat"] - c["sat"]
        verdict = "SAT" if c["sat"] else ("UNSAT" if c["n"] and len(c["unsat"]) == c["n"] else "UNKNOWN")
        recs.append({"design": d, "mode": "bal:Z2-cubes", "solver": "cryptominisat", "enc": enc, "root": root, "depth": depth,
                     "cube_points": c["points"], "cnf_sha256": sha, "ncubes": c["n"], "unsat": len(c["unsat"]), "sat": len(c["sat"]),
                     "unknown_at_limit": len(unk), "not_run": (c["n"] or 0) - len(c["unsat"]) - len(c["sat"]) - len(unk),
                     "solver_seconds": round(c["seconds"], 1), "host": ",".join(sorted(x for x in c["hosts"] if x)),
                     "verdict": verdict, "proof": "none"})
    with gzip.open(out[:-6] + ".cubes.jsonl.gz", "wt") as o:
        for r in cubes:
            o.write(json.dumps(r) + "\n")
    with open(out, "w") as o:
        for r in recs:
            o.write(json.dumps(r) + "\n")
    c = {}
    for r in recs:
        k = (r.get("mode"), r.get("solver"), r.get("verdict"))
        c[k] = c.get(k, 0) + 1
    for k in sorted(c, key=str):
        print(k, c[k])
    print(len(recs), "result lines in", out)


if __name__ == "__main__":
    main()
