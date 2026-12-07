#!/usr/bin/env python3
"""
p2_girth_semantics.py -- the girth clauses of src/mc_encoder_p2.py against the definition, on
arbitrary mixed graphs (regular or not).

The formula written by the unchanged encoder for n vertices (root=none, no lex) is traced by
p2lib; the degree counters are left out, everything else is kept:
    excl, stepdef, p2_force, p2a_force, c3, c4arc, c4edge_def, c4edge_amo, c5 (g = 6).
For a labelled mixed graph R all edge and arc variables are fixed.  Every remaining clause then
has at most one positive literal on an unassigned variable (checked for every clause: the
residual formula is Horn), so the formula is satisfiable exactly when unit propagation meets no
conflict.  The propagation is done here on the encoder's own clause list; conflicts are recorded
with the section of the clause.  On a sample the verdict is compared with kissat.

Expected verdict, from the definition and not from the encoder: a brute-force search for cycles
(closed sequences of 3..g-1 pairwise distinct vertices, edges either way, arcs forward).
    true formula accepts R   <=>   R has no cycle of length 3..g-1
and for the mutants of p2_mutation.py
    drop_c3      g = 5: accepts  <=>  no 4-cycle.
                 g = 6: the 5-cycle clause forbids closed 5-walks, and a closed 5-walk is a
                 5-cycle only if there is no 3-cycle (a triangle plus an edge walked back and forth
                 is a closed 5-walk).  With the 3-cycle clauses removed the mutant may therefore
                 also reject a graph that has a triangle but no 4- or 5-cycle.  Expected, two-sided:
                 it accepts every graph without cycles of length 3, 4, 5, and whatever it accepts
                 has no 4-cycle and no 5-cycle.  The graphs with a triangle and no 4- or 5-cycle
                 that it rejects are counted (this shows that the 5-cycle clause needs the 3-cycle
                 clause, as the encoder's docstring says).
    drop_c4arc   accepts  <=>  no 3-cycle, no 4-cycle of edges only, no 5-cycle (g = 6)
    drop_c4edge  accepts  <=>  no 3-cycle, no 4-cycle with an arc, no 5-cycle (g = 6)
    drop_c5      accepts  <=>  no 3-cycle, no 4-cycle
A closed walk that is not a cycle (back and forth along an edge) must never cause a rejection.
The two strengthened mutants (add_p2sym, amo_steps) must reject some graphs without short cycles.

Graph sets: every labelled mixed graph on 4 vertices (4^6 = 4096); on 5 vertices every graph
with at most --exh5 used pairs and a random sample of denser ones; on 5 vertices every graph
that consists of one 5-cycle of the complete graph with each of its five pairs an edge, an arc
one way or an arc the other way (12 * 3^5 = 2916); random sparse graphs on 6 and 7 vertices.
"""
import argparse, itertools, json, os, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p2lib as L
import p2_mutation as PM


def cycles_profile(R, g):
    """set of (length, has_arc) over all cycles of length 3..g-1 (brute force over vertex sequences)."""
    n = len(R)
    prof = set()
    for t in range(3, g):
        for x0 in range(n):
            for p in itertools.permutations(range(x0 + 1, n), t - 1):
                cyc = (x0,) + p
                ok = True
                arc = False
                for i in range(t):
                    c = R[cyc[i]][cyc[(i + 1) % t]]
                    if c == 1:
                        continue
                    if c == 2:
                        arc = True
                        continue
                    ok = False
                    break
                if ok:
                    prof.add((t, arc))
    return prof


def expected(prof, g):
    has = lambda t, arc=None: any(l == t and (arc is None or a == arc) for (l, a) in prof)
    c3 = has(3)
    c4a = has(4, True)
    c4e = has(4, False)
    c5 = has(5) if g == 6 else False
    return {"true": not (c3 or c4a or c4e or c5),
            "drop_c3": not (c4a or c4e or c5),
            "drop_c4arc": not (c3 or c4e or c5),
            "drop_c4edge": not (c3 or c4a or c5),
            "drop_c5": not (c3 or c4a or c4e)}


class Girth:
    def __init__(self, src, n, g, work):
        body = os.path.join(work, "sem_%d_%d.body" % (n, g))
        F = L.build_traced(src, "p2", n, 1, 1, g, "none", "", body, store_labels=True)
        self.F = F
        self.n, self.g = n, g
        keep = {L.LID[x] for x in ("excl", "stepdef", "p2_force", "p2a_force", "c3", "c4arc", "c4edge_def", "c4edge_amo", "c5")}
        self.clauses = []
        self.labels = []
        with open(body) as f:
            for i, line in enumerate(f):
                if F._lab[i] in keep:
                    self.clauses.append([int(x) for x in line.split()[:-1]])
                    self.labels.append(L.LABELS[F._lab[i]])
        self.body_path = body
        self.nv = F.nv
        self.extra = {}
        nv = F.nv
        for name in ("add_p2sym", "amo_steps"):
            cl, nv2 = PM.extra_clauses(F, name)
            # renumber the new variables of amo_steps after everything else
            if nv2 > F.nv:
                shift = nv - F.nv
                cl = [[(l + shift if l > F.nv else l - shift if l < -F.nv else l) for l in c] for c in cl]
                nv = nv2 + shift
            self.extra[name] = cl
            for c in cl:
                self.clauses.append(c)
                self.labels.append("x_" + name)
        self.nv_all = nv
        self.primary = set(F.E.values()) | set(F.A.values())
        # residual Horn: at most one positive literal on a non-primary variable
        self.horn = all(sum(1 for l in c if l > 0 and l not in self.primary) <= 1 for c in self.clauses)
        self.Elist = list(F.E.items())
        self.Alist = list(F.A.items())
        self.counts = {}
        for lab in self.labels:
            self.counts[lab] = self.counts.get(lab, 0) + 1

    def evaluate(self, R):
        """returns the set of labels of the clauses falsified under unit propagation."""
        val = [0] * (self.nv_all + 1)
        for (u, v), x in self.Elist:
            val[x] = 1 if R[u][v] == 1 else -1
        for (u, v), x in self.Alist:
            val[x] = 1 if R[u][v] == 2 else -1
        conflicts = set()
        clauses, labels = self.clauses, self.labels
        active = list(range(len(clauses)))
        changed = True
        while changed:
            changed = False
            nxt = []
            for i in active:
                c = clauses[i]
                sat = False
                un = 0
                last = 0
                for l in c:
                    v = val[l] if l > 0 else -val[-l]
                    if v > 0:
                        sat = True
                        break
                    if v == 0:
                        un += 1
                        last = l
                if sat:
                    continue
                if un == 0:
                    conflicts.add(labels[i])
                elif un == 1:
                    if last > 0:
                        val[last] = 1
                    else:
                        val[-last] = -1
                    changed = True
                else:
                    nxt.append(i)
            active = nxt
        return conflicts

    def verdicts(self, R):
        cf = self.evaluate(R)
        base = {c for c in cf if not c.startswith("x_")}
        out = {"true": not base}
        for name, sec in PM.DROP.items():
            out[name] = not (base - sec)
        out["add_p2sym"] = not (base or "x_add_p2sym" in cf)
        out["amo_steps"] = not (base or "x_amo_steps" in cf)
        return out

    def kissat_verdict(self, kissat, work, R, mutant="true"):
        drop = {L.LID[x] for x in PM.DROP.get(mutant, set())} | {L.LID["deg"]}
        keep = set(range(len(L.LABELS))) - drop
        cnf = os.path.join(work, "sem_k.cnf")
        units = L.units_for(self.F, R)
        L.write_cnf(cnf, self.nv, self.body_path, extra=units, keep=keep, labels=self.F._lab)
        rc, true, listed = L.kissat(kissat, cnf, 60)
        os.remove(cnf)
        return rc == 10


def all_graphs_n4():
    pairs = [(u, v) for u in range(4) for v in range(u + 1, 4)]
    for st in itertools.product(range(4), repeat=6):
        R = [[0] * 4 for _ in range(4)]
        for (u, v), s in zip(pairs, st):
            if s == 1:
                R[u][v] = R[v][u] = 1
            elif s == 2:
                R[u][v] = 2; R[v][u] = 3
            elif s == 3:
                R[u][v] = 3; R[v][u] = 2
        yield R


def graphs_n5_upto(k):
    pairs = [(u, v) for u in range(5) for v in range(u + 1, 5)]
    for m in range(k + 1):
        for sub in itertools.combinations(range(10), m):
            for st in itertools.product((1, 2, 3), repeat=m):
                R = [[0] * 5 for _ in range(5)]
                for i, s in zip(sub, st):
                    u, v = pairs[i]
                    if s == 1:
                        R[u][v] = R[v][u] = 1
                    elif s == 2:
                        R[u][v] = 2; R[v][u] = 3
                    else:
                        R[u][v] = 3; R[v][u] = 2
                yield R


def five_cycles():
    for p in itertools.permutations(range(1, 5)):
        if p[0] > p[-1]:
            continue
        cyc = (0,) + p
        for st in itertools.product((1, 2, 3), repeat=5):
            R = [[0] * 5 for _ in range(5)]
            for i, s in enumerate(st):
                u, v = cyc[i], cyc[(i + 1) % 5]
                if s == 1:
                    R[u][v] = R[v][u] = 1
                elif s == 2:
                    R[u][v] = 2; R[v][u] = 3
                else:
                    R[u][v] = 3; R[v][u] = 2
            yield R


def random_graphs(n, count, kmin, kmax, rng):
    pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
    for _ in range(count):
        m = rng.randint(kmin, min(kmax, len(pairs)))
        R = [[0] * n for _ in range(n)]
        for (u, v) in rng.sample(pairs, m):
            s = rng.choice((1, 1, 2, 3))
            if s == 1:
                R[u][v] = R[v][u] = 1
            elif s == 2:
                R[u][v] = 2; R[v][u] = 3
            else:
                R[u][v] = 3; R[v][u] = 2
        yield R


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--kissat", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--exh5", type=int, default=5)
    ap.add_argument("--rand5", type=int, default=40000)
    ap.add_argument("--rand6", type=int, default=40000)
    ap.add_argument("--rand7", type=int, default=20000)
    ap.add_argument("--kissat-sample", type=int, default=150)
    ap.add_argument("--seed", type=int, default=20261201)
    a = ap.parse_args()
    os.makedirs(a.work, exist_ok=True)
    rng = random.Random(a.seed)
    names = ["true", "drop_c3", "drop_c4arc", "drop_c4edge", "drop_c5"]
    res = []
    for g in (5, 6):
        sets = [("n=4, all 4096 labelled graphs", 4, all_graphs_n4()),
                ("n=5, all graphs with at most %d used pairs" % a.exh5, 5, graphs_n5_upto(a.exh5)),
                ("n=5, all 2916 graphs that are one 5-cycle with each pair an edge or an arc", 5, five_cycles()),
                ("n=5, random, 6 to 10 used pairs", 5, random_graphs(5, a.rand5, 6, 10, rng)),
                ("n=6, random, 4 to 9 used pairs", 6, random_graphs(6, a.rand6, 4, 9, rng)),
                ("n=7, random, 5 to 10 used pairs", 7, random_graphs(7, a.rand7, 5, 10, rng))]
        enc = {}
        for title, n, gen in sets:
            t0 = time.time()
            if n not in enc:
                enc[n] = Girth(a.src, n, g, a.work)
            G = enc[n]
            row = {"g": g, "set": title, "n": n, "clauses_by_section": G.counts, "residual_horn": G.horn,
                   "graphs": 0, "without_short_cycle": 0, "mismatch": {k: 0 for k in names},
                   "accepted": {k: 0 for k in names + ["add_p2sym", "amo_steps"]},
                   "mutant_accepts_graph_with_short_cycle": {k: 0 for k in names[1:]},
                   "strengthened_rejects_graph_without_short_cycle": {"add_p2sym": 0, "amo_steps": 0},
                   "drop_c3_rejects_triangle_graph_without_4_or_5_cycle": 0,
                   "kissat_checked": 0, "kissat_disagree": 0, "first_mismatch": None}
            ksample = []
            for R in gen:
                row["graphs"] += 1
                prof = cycles_profile(R, g)
                exp = expected(prof, g)
                got = G.verdicts(R)
                if exp["true"]:
                    row["without_short_cycle"] += 1
                for k in names:
                    if got[k]:
                        row["accepted"][k] += 1
                    if k == "drop_c3" and g == 6:
                        if exp[k] and not got[k] and not exp["true"]:
                            row["drop_c3_rejects_triangle_graph_without_4_or_5_cycle"] += 1
                            continue
                    if got[k] != exp[k]:
                        row["mismatch"][k] += 1
                        if row["first_mismatch"] is None:
                            row["first_mismatch"] = {"formula": k, "R": R, "expected": exp[k], "got": got[k], "profile": sorted(prof)}
                for k in names[1:]:
                    if got[k] and not exp["true"]:
                        row["mutant_accepts_graph_with_short_cycle"][k] += 1
                for k in ("add_p2sym", "amo_steps"):
                    if got[k]:
                        row["accepted"][k] += 1
                    if exp["true"] and not got[k]:
                        row["strengthened_rejects_graph_without_short_cycle"][k] += 1
                if len(ksample) < a.kissat_sample and (row["graphs"] % 37 == 1 or (exp["true"] and row["without_short_cycle"] % 5 == 1)):
                    ksample.append((R, got))
            for R, got in ksample:
                for k in ("true", "drop_c5" if g == 6 else "drop_c4arc"):
                    row["kissat_checked"] += 1
                    if G.kissat_verdict(a.kissat, a.work, R, k) != got[k]:
                        row["kissat_disagree"] += 1
            row["sec"] = round(time.time() - t0, 1)
            row["pass"] = bool(G.horn and all(v == 0 for v in row["mismatch"].values()) and row["kissat_disagree"] == 0)
            res.append(row)
            print(json.dumps(row), flush=True)
        for G in enc.values():
            if os.path.exists(G.body_path):
                os.remove(G.body_path)
    json.dump(res, open(a.out, "w"), indent=1)
    print("ALL PASS" if all(r["pass"] for r in res) else "SOME FAIL")


if __name__ == "__main__":
    main()
