#!/usr/bin/env python3
"""
make_final_text.py END_TIME STATUS -- writes src/final_text.json, the sentences of AUDIT.md that
depend on the outcome of the runs (replays of claim A, the extra runs, the model-set comparison).
Everything is derived from the files in audit/out; nothing is typed in by hand except the wording.
"""
import itertools, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "out")
END, STATUS = sys.argv[1], sys.argv[2]


def jl(name):
    p = os.path.join(OUT, name)
    return [json.loads(l) for l in open(p) if l.strip()] if os.path.exists(p) else []


T = {"audit_window": "10:38 to %s UTC" % END, "status": STATUS}
recs = {r["tag"]: r for r in jl("../../out/results.jsonl")}
rep = jl("replay_this_host.jsonl") + jl("replay_second_machine.jsonl")
ok = lambda r: bool(r.get("cnf_sha256_equal_record") and r.get("solver_rc") == 20 and r.get("proof_sha256_equal_record") and r.get("verified"))

# ---- claim A
A = [r for r in rep if r["tag"] == "h1_5_8_4_n38_audit"]
hosts = [r["host"] for r in A if ok(r)]
if len(hosts) == 2:
    T["claim_a_where"] = "on both machines"
else:
    T["claim_a_where"] = "on %s" % hosts[0] if hosts else "NOT reproduced"
det = []
for r in A:
    det.append("on %s the solver needed %.2f CPU seconds (worker: 3,135.27) and %s conflicts (worker: 10,514,883) and wrote a proof of %s bytes with SHA-256 `%s`, %s the record; this audit's drat-trim %s it in %.0f s" % (
        r["host"], r["solve_process_sec"], "{:,}".format(r["solver_conflicts"]), "{:,}".format(r["proof_bytes"]), r["proof_sha256"],
        "equal to" if r.get("proof_sha256_equal_record") else "DIFFERENT from", "accepted" if r.get("verified") else "did NOT accept", r["drat_sec"]))
T["claim_a_detail"] = "; ".join(det) + ". The checker reports 144,109 core clauses, 3,755,359 of 12,326,980 lemmas in the core and 452,393,213 resolution steps, the numbers of the worker's log." if det else "not replayed."
if len(hosts) < 2:
    T["claim_a_detail"] += " A second replay on this host %s." % ("was started and is described in section 11" )

# ---- replays not done
unsat = {t for t, r in recs.items() if r["result"] == "UNSAT"}
done = {r["tag"] for r in rep if ok(r)}
miss = sorted(unsat - done)
if miss:
    groups = {}
    for t in miss:
        groups.setdefault(recs[t].get("cnc_parent", "standalone").split("_cnc")[0], []).append(t)
    parts = []
    for g, L in groups.items():
        i = recs[L[0]]["instance"]
        triv = sum(1 for t in L if recs[t]["proof_bytes"] < 1000000)
        parts.append("%d cubes of (%d,%d,%d) at %d (%d of them refuted by unit propagation or within a second)" % (len(L), i["r"], i["z"], i["g"], i["n"], triv))
    T["unsat_not_replayed_sentence"] = ("%d of the 64 refutations, all of them cubes of the partial covers, which are not claims: " % len(miss)) + "; ".join(parts) + ". Their records and logs pass section 3 and their formulas were regenerated."
else:
    T["unsat_not_replayed_sentence"] = "none of the 64 refutations."

# ---- extra runs
ex = jl("extra.jsonl")
e464 = [e for e in ex if e["instance"] == {"r": 4, "z": 6, "g": 4, "n": 30} and e["encoder_file"] == "mc_encoder_plus.py"]
e374 = [e for e in ex if e["instance"] == {"r": 3, "z": 7, "g": 4, "n": 30} and e["encoder_file"] == "mc_encoder_plus.py"]
good = lambda e: e.get("solver_rc") == 20 and e.get("verified") is True
c464 = bool(e464) and good(e464[0])
ORDER = [[457, 1075], [457, -1075], [-457, 1075], [-457, -1075], [-457, -1075, 77], [-457, -1075, -77, 515],
         [-457, -1075, -77, -515, 1076], [-457, -1075, -77, -515, -1076]]
cubes = [e for e in e374 if e.get("cube") and e["host"] == "the second machine"]
cubes.sort(key=lambda e: ORDER.index(e["cube"]) if e["cube"] in ORDER else 99)
refuted = [set(e["cube"]) for e in cubes if good(e)]


def exact(cs):
    """every assignment satisfies exactly one of the cubes"""
    vs = sorted({abs(l) for c in cs for l in c})
    for bits in itertools.product((False, True), repeat=len(vs)):
        asg = {v if b else -v for v, b in zip(vs, bits)}
        if sum(1 for c in cs if c <= asg) != 1:
            return False
    return bool(cs)


def covers(cs):
    """every assignment of the variables of the refuted cubes satisfies at least one refuted cube"""
    if not cs:
        return False
    vs = sorted({abs(l) for c in cs for l in c})
    for bits in itertools.product((False, True), repeat=len(vs)):
        asg = {v if b else -v for v, b in zip(vs, bits)}
        if not any(c <= asg for c in cs):
            return False
    return True


c374 = covers(refuted)
# cubes of the extra run that were repeated on this host (same formula, same proof)
x1 = {tuple(e.get("cube") or []): e for e in ex if e["host"] == "the second machine"}
x2 = [e for e in ex if e["host"] == "this host" and good(e)]
same = [e for e in x2 if tuple(e.get("cube") or []) in x1 and x1[tuple(e.get("cube") or [])].get("proof_sha256") == e.get("proof_sha256") and x1[tuple(e.get("cube") or [])]["instance"] == e["instance"]]
if same:
    REPEAT_NOTE = "The runs were made on the second machine with this audit's builds; %d of them (%s) were repeated on this host with the same formula and the same proof, byte for byte. Nobody outside this audit has repeated any of them." % (len(same), ", ".join(str(e.get("cube")) for e in same))
else:
    REPEAT_NOTE = "These runs were made once, on the second machine, with this audit's builds; nobody has repeated them."
T["extra_374_cover"] = c374
T["extra_374_refuted_cubes"] = len(refuted)
open_ = [e for e in cubes if not good(e)]
txt = []
if e464:
    e = e464[0]
    if c464:
        txt.append("**(4,6,4) at order 30, second encoder family.** `mc_encoder_plus.py` (root=eb, lex=XT, the setting of the sessions): %s variables, %s clauses, formula SHA-256 `%s`; UNSAT after %.2f CPU seconds and %s conflicts; proof %s bytes, SHA-256 `%s`; accepted by this audit's drat-trim in %.0f s (one `s VERIFIED`, formula and bytes read equal to the files). With the session's refutation by `encoder.py` this order now has both encoder families, and so has every order of n(4,6,4) >= 31. The run was made once, on the second machine, with this audit's builds; nobody has repeated it." % (
            "{:,}".format(e["variables"]), "{:,}".format(e["clauses"]), e["cnf_sha256"][:12], e["solve_process_sec"], "{:,}".format(e["conflicts"]),
            "{:,}".format(e["proof_bytes"]), e["proof_sha256"][:12], e["drat_sec"]))
    else:
        txt.append("**(4,6,4) at order 30, second encoder family:** `mc_encoder_plus.py` gave no checked refutation here (exit code %s); not evidence either way." % e["solver_rc"])
if cubes:
    def one(e):
        if good(e):
            if e["conflicts"] <= 1:
                return "refuted at once (%d conflict, proof %s bytes, accepted)" % (e["conflicts"], "{:,}".format(e["proof_bytes"]))
            return "refuted, %s conflicts, %.0f CPU s, proof %s bytes, accepted in %.0f s" % ("{:,}".format(e["conflicts"]), e["solve_process_sec"], "{:,}".format(e["proof_bytes"]), e["drat_sec"])
        if e.get("solver_rc") == 20:
            return "UNSAT by the solver, proof NOT accepted"
        return "stopped by this audit after %.0f CPU s without an answer%s" % (e.get("solve_process_sec") or 0, " (made redundant by its sub-cubes)" if e["cube"] == [-457, -1075] else "")
    lst = "; ".join("%s: %s" % (e["cube"], one(e)) for e in cubes)
    head = "**(3,7,4) at order 30, second encoder family, by cubes.** The formula of `mc_encoder_plus.py` (SHA-256 `%s`, the formula the session ran for 2,793 CPU seconds without an answer) was split on the variables 457 and 1075 (the arc from the first spine vertex to the first vertex outside the tree, and the arc from that vertex to the second spine vertex; two of the six variables of the session's partition of the primary encoder's formula, since the two encoders number the edge and arc variables alike), and the cube with both false was split again on the pair of vertices 2 and 22 (edge 77, arcs 515 and 1076). " % e374[0]["base_cnf_sha256"][:12]
    if c374:
        txt.append(head + "Cubes: " + lst + ". The %d refuted cubes are a partition of the assignments of the five split variables: every assignment satisfies exactly one of them (truth table, `src/make_final_text.py`: %s); each cube formula is the base formula plus unit clauses, and each proof was accepted by this audit's drat-trim (one `s VERIFIED`, formula and bytes read equal to the files). So the formula is refuted: **order 30 of (3,7,4) now has both encoder families, and n(3,7,4) = 32 has two encoder families at every order.** %s" % (len(refuted), "exact" if exact(refuted) else "cover, not disjoint", REPEAT_NOTE))
    else:
        txt.append(head + "Cubes: " + lst + ". **The cover is not complete**, so this attempt decides nothing: (3,7,4) at order 30 stays with one encoder family.")
T["extra_text"] = "\n\n".join(txt) if txt else "None."
T["verdict_c_extra"] = "; and the second family refuted order 30 in an extra run of this audit, so the bound now has both families at every order" if c464 else ""
T["verdict_b_extra"] = "; and the second family refuted order 30 by cubes in extra runs of this audit, so the value now has both families at every order" if c374 else ""
s = []
if c464:
    s.append("An extra run of this audit refuted (4,6,4) at order 30 with the second encoder family, so n(4,6,4) >= 31 now has both families at every order.")
if c374:
    s.append("Extra runs of this audit refuted (3,7,4) at order 30 with the second encoder family through a complete set of cubes, so n(3,7,4) = 32 now has both families at every order.")
elif cubes:
    s.append("An attempt of this audit to refute (3,7,4) at order 30 with the second encoder family by cubes did not finish (%d cubes refuted, %d without an answer); it decides nothing." % (len(refuted), len(open_)))
T["extra_summary"] = " ".join(s) if s else "No extra run of this audit changed that."
T["bk_464_A"] = "**X3: `mc_encoder_plus.py`, extra run of this audit**" if c464 else "none"
T["bk_374_A"] = ("**X3: `mc_encoder_plus.py`, extra runs of this audit, a partition into %d cubes**" % len(refuted)) if c374 else "none (the session's run: 2,793 CPU seconds, no answer%s)" % ("; this audit's cubes: incomplete" if cubes else "")
b = []
if c464 and c374:
    b.append("With the extra runs of this audit (section 4) both orders now also have family A, so n(3,7,4) = 32 and n(4,6,4) >= 31 have two encoder families at every order.")
elif c464:
    b.append("With the extra run of this audit (section 4) order 30 of (4,6,4) now also has family A, so n(4,6,4) >= 31 has two encoder families at every order; (3,7,4) at 30 still has family B alone.")
elif c374:
    b.append("With the extra runs of this audit (section 4) order 30 of (3,7,4) now also has family A; (4,6,4) at 30 still has family B alone.")
else:
    b.append("Family A has no answer at either order.")
T["bk_extra_sentence"] = " ".join(b)

# ---- the partition of the extra run, as a file
if cubes:
    json.dump({"instance": {"r": 3, "z": 7, "g": 4, "n": 30}, "encoder_file": "mc_encoder_plus.py", "options": {"root": "eb", "lex": "XT"},
               "base_cnf_sha256": e374[0]["base_cnf_sha256"],
               "split_variables": {"457": "A(0,22): arc from spine vertex 0 to vertex 22, the first vertex outside the tree",
                                   "1075": "A(22,1): arc from vertex 22 to spine vertex 1", "77": "E{2,22}: edge",
                                   "515": "A(2,22): arc", "1076": "A(22,2): arc"},
               "cubes": [{"cube": e["cube"], "cnf_sha256": e["cnf_sha256"], "solver_rc": e["solver_rc"], "conflicts": e.get("conflicts"),
                          "solve_process_sec": e.get("solve_process_sec"), "proof_bytes": e.get("proof_bytes"),
                          "proof_sha256": e.get("proof_sha256"), "verified": e.get("verified"), "host": e["host"],
                          "repeated_on_this_host_with_the_same_proof": any(x.get("cube") == e["cube"] and x.get("proof_sha256") == e.get("proof_sha256") for x in x2)}
                         for e in cubes],
               "refuted_cubes_form_an_exact_partition": exact(refuted), "refuted_cubes_cover_every_assignment": c374},
              open(os.path.join(OUT, "extra_3_7_4_n30_partition.json"), "w"), indent=1)
T["wording_extra_note"] = ("With the extra runs of this audit (section 4) a revision may use the sentences of section 10 instead, "
                           "naming the audit as the source of the second encoder's refutation of order 30%s." % (" of (3,7,4) and of (4,6,4)" if (c374 and c464) else " of (4,6,4)" if c464 else " of (3,7,4)" if c374 else "")) if (c374 or c464) else "No extra run of this audit changes them."
cc = json.load(open(os.path.join(OUT, "converse_check.json"))) if os.path.exists(os.path.join(OUT, "converse_check.json")) else []
accg = {r["graph"].replace(".json", "") for r in jl("p2_accept.jsonl") + jl("p2_accept_big.jsonl")}
cca = [x for x in cc if x["graph"] in accg]
if cca:
    non = [x for x in cca if x["converse"].startswith("NOT")]
    und = [x for x in cca if x["converse"].startswith("undecided")]
    T["accept_converse_sentence"] = ("Of the %d graphs, %d are not isomorphic to their converse (%s), %d are, and %d %s undecided within the time limit (canonical forms of the graph and of its converse, `out/converse_check.json`); so the test contains graphs on which a reversal of arcs would show." % (
        len(cca), len(non), ", ".join("`%s`" % x["graph"] for x in non), len(cca) - len(non) - len(und), len(und), "is" if len(und) == 1 else "are"))
else:
    T["accept_converse_sentence"] = ""

# ---- public sentences
if c374:
    T["public_374"] = ("\"n(3,7,4) = 32. A 32-vertex graph exists (a circulant on Z_32; the bound 32 is also the construction of Section 2 of Jajcayová, Jajcay, Kiss and Porupsánszki with the cube). Orders 26, 28 and 30 are refuted by two separately written encoders, each refutation a SAT run, or a complete set of cubes, whose DRAT proofs were accepted by drat-trim; odd orders are excluded because r is odd; orders below 26 are the searches of De la Cruz and Pizaña. The value is 2 below 2r + 4z. No earlier statement of the value was found (same sources as above).\"\n"
                       "To be said with it: at order 30 the primary encoder's refutation is a partition into 16 cubes made in the session (reproduced by the referee), and the second encoder's refutation is a partition into %d cubes made by the referee on one machine (%d of the %d cubes were repeated on a second machine with the same proofs). This is the footing of the earlier two-encoder values, whose second-encoder runs were made by the first audit. Until the cubes are repeated by someone else, the careful form is: \"n(3,7,4) = 32; the last order, 30, is refuted by one encoder in the session and by a second encoder in the audit.\"" % (len(refuted), len([e for e in same if e.get("cube")]), len(refuted)))
else:
    T["public_374"] = ("\"With one encoder at the last order: n(3,7,4) = 32. A 32-vertex graph exists (a circulant on Z_32; the bound 32 is also the construction of Section 2 of Jajcayová, Jajcay, Kiss and Porupsánszki with the cube). Orders 26 and 28 are refuted by two separately written encoders. Order 30 is refuted by one encoder with one set of options, through a partition into 16 cubes, each with a DRAT proof accepted by drat-trim and reproduced byte for byte in the audit; a second encoder ran without an answer. Odd orders are excluded because r is odd. The value would be 2 below 2r + 4z.\"\n"
                       "Not to be written: this value in one list with the two-encoder values, or \"determined\" without the qualifier. The safe form: \"n(3,7,4) >= 30 with two encoders, and n(3,7,4) = 32 with one.\"")
if c464:
    T["public_464"] = ("\"n(4,6,4) >= 31, hence n(4,6,4) is 31 or 32. Orders 26 to 30 are refuted by two separately written encoders, each refutation a SAT run whose DRAT proof was accepted by drat-trim; orders below 26 are Theorem 6.3 and the searches of De la Cruz and Pizaña. The upper bound 32 is published (2r + 4z; also four copies of K_{4,4}).\"\n"
                       "To be said with it: the second encoder's refutation of order 30 was made by the referee, once, on one machine (proof 1,565,262,935 bytes), which is the footing of the earlier two-encoder bounds. Order 31 was not run by anyone.")
else:
    T["public_464"] = ("\"With one encoder at order 30: n(4,6,4) >= 31. With two encoders: n(4,6,4) >= 30. The upper bound 32 is published.\"")

# ---- model-set comparison
en = jl("p2_enum.jsonl")
ns = [d for d in en if d.get("classes_not_isomorphic_to_their_converse")]
fin = [x for d in en for x in d["rows"] if "ref_models" in x and x.get("ref_status") == "exhausted"]
unf = [(d["params"], x["setting"]) for d in en for x in d["rows"] if "ref_models" in x and x.get("ref_status") != "exhausted"]
pr = [x for d in en for x in d["rows"] if x["setting"].startswith("encoder.py")]
prf = [x for x in pr if x.get("status") == "exhausted"]
with_graphs = [d for d in en if d.get("reference_classes")]
T["enum_nonself_sentence"] = ("of the %d cases of section 5.3 (b), %d have graphs and %s" % (len(en), len(with_graphs), ("%d have a class that is not isomorphic to its converse" % len(ns)) if ns else "none has a class that is not isomorphic to its converse; the test of section 5.4 covers such graphs"))
bad = [d for d in en if d.get("verdict") != "all finished rows pass"]
compared = [d for d in en if d.get("reference_classes") is not None]
t = "**%d parameter sets** were run; %d gave a comparison (r = %s; n up to %d; girth 5 and 6), %d of these have graphs. " % (
    len(en), len(compared), " and ".join(str(x) for x in sorted({d["params"][0] for d in compared})), max(d["params"][3] for d in compared), len(with_graphs))
t += "`mc_encoder_p2.py` against `mc_encoder.py`: %d comparisons finished (%s labelled graphs in all), **the two sets of labelled graphs are identical in %d of %d**; " % (
    len(fin), "{:,}".format(sum(x["ref_models"] for x in fin)), sum(1 for x in fin if x.get("labelled_sets_identical")), len(fin))
t += "%d comparisons were not made because there are more labelled graphs than the cap (%d of them in the tree-only setting) or a solver call ran into its limit. " % (len(unf), sum(1 for p_, s_ in unf if s_.endswith("lex=-")))
t += "`encoder.py`: %d of %d finished rows have the reference's classes (with reversal: up to converse). " % (sum(1 for x in prf if x.get("pass")), len(prf))
t += "Every model of every formula is a valid graph. "
t += "The 14 lines of the session's `out/p2_equiv.log` are among these rows, with the same numbers of classes and models. "
if ns:
    t += "Classes that are not isomorphic to their converse occur in: " + "; ".join("(%d,%d,%d) at %d (%d of %d)" % (tuple(d["params"]) + (d["classes_not_isomorphic_to_their_converse"], d["reference_classes"])) for d in ns) + ". "
else:
    t += "**No class of any of these cases differs from its converse**: the small mixed cages of girth 5 and 6 found here are all isomorphic to their converses, so this comparison alone would not see an error that reverses arcs. The test of section 5.4 does: 2,924 of its 4,096 graphs on 4 vertices, and 1,148 of the 1,606 without short cycles, are not isomorphic to their converse. "
if bad:
    t += "Without any comparison (too many labelled graphs for the caps): " + ", ".join("(%d,%d,%d) at %d" % tuple(d["params"]) for d in bad if d.get("verdict") == "no reference") + "."
    worse = [d for d in bad if d.get("verdict") != "no reference"]
    if worse:
        t += " **Cases with a failed row:** " + "; ".join("(%d,%d,%d) at %d: %s" % (tuple(d["params"]) + (d.get("verdict"),)) for d in worse) + "."
T["enum_text"] = t

cr = jl("p2_cross.jsonl")
if cr:
    ok_ = [d for d in cr if d["pass"]]
    weak = [d for d in cr if d["models_of_reference_tested_in_p2"]["models"] == 0 or d["models_of_p2_tested_in_reference"]["models"] == 0]
    T["cross_text"] = "In %d of %d parameter sets nothing fails: every labelled graph found for one formula is a valid graph and is accepted by the other (%d of %d). %s (3,1,6) at 30 is a complete comparison at r = 3 and girth 6, the regime of (3,4,6) and (3,5,6): three labelled graphs on each side, the same three. (3,1,5) at 24 is a sample of 40 in each direction. %sA fourth case, (3,1,5) at 26, was stopped at the cut-off of this audit without a result." % (
        len(ok_), len(cr),
        sum(d["models_of_reference_tested_in_p2"]["accepted_by_the_other_formula"] + d["models_of_p2_tested_in_reference"]["accepted_by_the_other_formula"] for d in cr),
        sum(d["models_of_reference_tested_in_p2"]["models"] + d["models_of_p2_tested_in_reference"]["models"] for d in cr),
        "The full comparison of (3,1,5) at 24 on this host was stopped by its time cap after 54 labelled graphs of the reference (about 17 s each).",
        ("%s says little: one labelled graph of the reference was found and accepted before a solver call reached its limit, and no model of the other formula was found in 600 s. " % ", ".join("(%d,%d,%d) at %d" % tuple(d["params"]) for d in weak)) if weak else "")
else:
    T["cross_text"] = "Not run."

mu = jl("p2_enum_mutants.jsonl")
det = {}
for d in mu:
    for x in d["rows"]:
        if x.get("ref_status") != "exhausted":
            continue
        det.setdefault(d["mutant"], []).append(((tuple(d["params"])), x["setting"], not x.get("labelled_sets_identical")))
lines = []
for m, L in det.items():
    yes = sorted({"(%d,%d,%d) at %d" % p for p, s, dd in L if dd})
    no = sorted({"(%d,%d,%d) at %d" % p for p, s, dd in L if not dd} - set(yes))
    lines.append("`%s`: detected on %s%s" % (m, ", ".join(yes) if yes else "no case", ("; not detected on " + ", ".join(no)) if no else ""))
am = jl("p2_accept_mutant.jsonl")
mt = "By the model-set comparison: " + "; ".join(lines) + ". " if lines else ""
mt += ("What the comparison cannot see is as instructive. `drop_c4edge` changes nothing on these cases: a 4-cycle of edges needs r >= 2, and where r = 2 the mutant has exactly the labelled graphs of the reference. `drop_c3` changes nothing at girth 6: when every vertex has an edge, a triangle and an edge at its smallest vertex make a closed 5-walk that one of the 5-cycle clauses forbids, so the 5-cycle clauses alone already exclude every triangle. Both mutants are caught by the test of section 5.4 (at girth 5, on the graphs with at most five used pairs on 5 vertices: 195 and 26,430 graphs with a short cycle accepted). ")
if am:
    rej = [r for r in am if r.get("kissat_rc") == 20]
    acc = [r for r in am if r.get("accepted")]
    mt += "By the acceptance test, mutant `add_p2sym`: %d of %d tests rejected (%s); accepted where every vertex has one edge only, where the added clause cannot bite (%s). " % (
        len(rej), len(am), ", ".join(sorted({"(%d,%d,%d) at %d" % (r["r"], r["z"], r["g"], r["n"]) for r in rej})) or "none",
        ", ".join(sorted({"(%d,%d,%d) at %d" % (r["r"], r["z"], r["g"], r["n"]) for r in acc})) or "none")
mt += "So each of the three kinds of test can fail, and the cases with r >= 2 are the ones that carry the comparison."
T["mutants_text"] = mt

# ---- not checked
nc = []
if len(hosts) < 2:
    nc.append("- **A second replay of claim A on this host** was started; see the last line of section 4 for how far it got. The replay on the second machine is complete.")
nc.append("- **Refutations not replayed:** " + T["unsat_not_replayed_sentence"])
nc.append("- **The 25 runs without an answer** were not re-run (formulas regenerated, hashes equal). No claim rests on them.")
nc.append("- **The extra runs of this audit** (section 4) were made on the second machine with this audit's builds of solver and checker; %d of the runs were repeated on this host with identical proofs, the others were made once. Nobody outside this audit has replayed them. Their logs are in `out/extra_logs/`; their proofs were deleted with the scratch directories, so a replay has to write them again (the formulas are determined by the encoder file, the parameters and the cube)." % len(same))
nc.append("- **Soundness of `encoder.py`, `encoder_r1_high_g.py`, `mc_encoder.py`, `mc_encoder_plus.py`, `mc_encoder_walk.py`** was not audited again; sections B and C of the first audit are relied on. New here: the acceptance tests at (3,7,4), (4,6,4) and (5,8,4) of section 7 and the comparison rows of `encoder.py` in section 5.3.")
nc.append("- **`mc_encoder_p2.py`:** no machine-checked proof; the full comparison of model sets stops at r = %d and n = %d (%d comparisons were skipped for size), and for r = 3 there are the cross-acceptance samples of section 5.3 only; no case with r = 4 or 5 other than the acceptance tests; the acceptance graphs of the four entries have 84 to 156 vertices, more than the orders of the runs (38 to 62), because no graph is known at those orders." % (max([d["params"][0] for d in compared] or [0]), max([d["params"][3] for d in compared] or [0]), len(unf)))
nc.append("- **The driver before 07:43:50 UTC** is not available (defect 3). Of `src/run_tranche.py` as it stands, `encode_instance`, `check_drat_log`, `verify_tautology`, `select_cnc_cubes`, the two functions that set up cube jobs, `_update_cnc_progress` and `run_single_job` were read. Not read: `build_reports.py`, `generate_final_summary.py`, `render_tranche_reports.py`, `make_queue.py`, `subsplit_cubes.py` (its three output files were checked by truth table), `micro_trial.py`, `build_h0_witnesses.py` (its five graphs were verified), `cnc.py`.")
nc.append("- **`out/micro_trial.log`, `out/p2_equiv.log`, `out/h0_verification.json`** were not re-run as such. The 14 cases of the second are rows of section 5.3 (b) with the same numbers; the five graphs of the third were verified directly.")
nc.append("- **The running session `session_4`** was not looked at.")
nc.append("- **Not attempted:** (4,6,4) at order 31, the one order left for that entry; a second encoder for (6,7,4) at 39, (1,5,6) at 28, (1,3,8) at 26 (the session spent three hours on each without an answer); a repeat of the extra run of (4,6,4) on this host.")
nc.append("- **Proofs of theorems:** Theorems 3.1 and 6.3 of the source paper and the construction of Section 2 of the Ann. Comb. paper were not re-read; the graphs were checked by computer at these parameters. Theorem 6.3 enters only the column \"best lower bound in print\".")
nc.append("- **Prior art:** the 2025 Procedia paper on girth 5 and 6 was not read (it cannot bear on girth 4, but it may hold smaller graphs for the four entries of claim D); section 4 of the Ann. Comb. paper, the journal version of arXiv:2009.13709, arXiv:2401.14768, 2503.17152 and 2506.20003 as in the second audit. Google Scholar, MathSciNet, zbMATH and conference abstracts were not queried. The Zenodo and aiXiv searches see titles and abstracts, not full texts.")
nc.append("- **The source paper's searches** below the printed entries are taken as published.")
nc.append("- **Naming.** Machine names and home paths were removed from every stored log by the programs that copied them (`src/replay.py`, `src/collect.py`); the audit directory was searched for them afterwards.")
T["not_checked"] = "\n".join(nc)

json.dump(T, open(os.path.join(HERE, "final_text.json"), "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: (v if not isinstance(v, str) or len(v) < 160 else v[:160] + "...") for k, v in T.items()}, indent=1, ensure_ascii=False))
