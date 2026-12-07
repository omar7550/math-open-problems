#!/usr/bin/env python3
"""
p2_core.py -- what do the four refutations made with src/mc_encoder_p2.py use?

For each of the four runs (first order of (3,4,6), (3,5,6), (5,6,5), (4,5,6)):
  * the formula is written by the unchanged encoder through p2lib's tracing subclass (the SHA-256
    must equal the record), so that every clause carries the section that wrote it;
  * the referee's kissat writes the proof, the referee's drat-trim checks it and prints the
    unsatisfiable core (-c);
  * every core clause is matched (as a set of literals) with the clause of the formula and
    counted by section.
The table says how many clauses of each section the checked refutation needs.  A refutation
that needs no clause of a section says nothing about that section.
"""
import argparse, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p2lib as L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--results", required=True)
    ap.add_argument("--kissat", required=True)
    ap.add_argument("--drat", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("tags", nargs="+")
    a = ap.parse_args()
    os.makedirs(a.work, exist_ok=True)
    recs = {}
    for l in open(a.results):
        if l.strip():
            d = json.loads(l)
            recs[d["tag"]] = d
    rows = []
    for tag in a.tags:
        r = recs[tag]
        i = r["instance"]
        body = os.path.join(a.work, "core.body")
        cnf = os.path.join(a.work, "core.cnf")
        proof = os.path.join(a.work, "core.drat")
        core = os.path.join(a.work, "core.out")
        F = L.build_traced(a.src, "p2", i["n"], i["r"], i["z"], i["g"], "eb", "XT", body, store_labels=True)
        L.write_cnf(cnf, F.nv, body)
        same = L.sha256_file(cnf) == r["cnf_sha256"]
        p = subprocess.run([a.kissat, "-q", cnf, proof], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
        rc = p.returncode
        d = subprocess.run([a.drat, cnf, proof, "-t", "40000", "-c", core], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
        text = d.stdout.replace("\r", "\n")
        verdicts = [x.strip() for x in text.split("\n") if x.strip().startswith("s ")]
        coreset = set()
        with open(core) as f:
            for line in f:
                if line.startswith("p ") or line.startswith("c") or not line.strip():
                    continue
                coreset.add(tuple(sorted(int(x) for x in line.split()[:-1])))
        by = {}
        found = set()
        total = {}
        with open(body) as f:
            for k, line in enumerate(f):
                lab = L.LABELS[F._lab[k]]
                total[lab] = total.get(lab, 0) + 1
                t = tuple(sorted(int(x) for x in line.split()[:-1]))
                if t in coreset and t not in found:
                    found.add(t)
                    by[lab] = by.get(lab, 0) + 1
        row = {"tag": tag, "instance": i, "tree_size": F.tree_size, "excess_vertices": i["n"] - F.tree_size,
               "formula_sha256_equal_record": same, "solver_rc": rc, "drat_verdicts": verdicts,
               "proof_sha256_equal_record": L.sha256_file(proof) == r["proof_sha256"],
               "core_clauses": len(coreset), "core_clauses_matched": len(found),
               "core_by_section": by, "formula_by_section": total}
        rows.append(row)
        print(json.dumps(row), flush=True)
        for pth in (body, cnf, proof, core):
            if os.path.exists(pth):
                os.remove(pth)
    json.dump(rows, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
