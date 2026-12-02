#!/usr/bin/env python3
"""
finalize.py -- collect the results of the audit into tables and assemble AUDIT.md.

Inputs (all inside audit/out, copied there from the scratch directories of the two machines):
  replay_this_host.jsonl, replay_second_machine.jsonl   one line per replay (src/replay.py)
  extra.jsonl                                            extra runs of the audit (src/run_extra.py)
  p2_accept*.jsonl, accept_plus.jsonl, accept_primary_at_claimed_orders.jsonl
  p2_enum.jsonl, p2_enum_mutants.jsonl, p2_girth_semantics.json, p2_core.json
  records_vs_logs.json, regen_cnf.jsonl, partitions.json, coverage.json, upper_bounds.json
Outputs: out/replay.jsonl (merged), out/tables/*.md, and AUDIT.md from src/AUDIT.template.md, in
which a line "{{TABLE name}}" is replaced by out/tables/name.md and "{{key}}" by a computed value.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.dirname(HERE)
OUT = os.path.join(A, "out")
TAB = os.path.join(OUT, "tables")
os.makedirs(TAB, exist_ok=True)


def jl(name):
    p = os.path.join(OUT, name)
    if not os.path.exists(p):
        return []
    return [json.loads(l) for l in open(p) if l.strip()]


def inst(i):
    return "(%d,%d,%d) n=%d" % (i["r"], i["z"], i["g"], i["n"])


V = {}
recs = {r["tag"]: r for r in jl("../../out/results.jsonl")}
rvl = json.load(open(os.path.join(OUT, "records_vs_logs.json")))
rows_rvl = {x["tag"]: x for x in rvl["rows"]}

# ------------------------------------------------------------------ replays
rep = []
for fn in ("replay_this_host.jsonl", "replay_second_machine.jsonl"):
    rep += jl(fn)
with open(os.path.join(OUT, "replay.jsonl"), "w") as f:
    for r in rep:
        f.write(json.dumps(r) + "\n")


def claim_of(tag):
    if tag == "h1_5_8_4_n38_audit":
        return "A"
    if tag.startswith("h2_3_7_4_n30_bundle_cnc"):
        return "B"
    if tag == "h2_4_6_4_n30_bundle":
        return "C"
    if tag.startswith("h4_"):
        return "D"
    return "E"


def counts_equal(r):
    w = rows_rvl[r["tag"]].get("core")
    if not w or not r.get("drat_count_lines"):
        return None
    txt = " ".join(r["drat_count_lines"])
    m1 = re.search(r"c (\d+) of \d+ clauses in core", txt)
    m2 = re.search(r"c (\d+) of (\d+) lemmas in core using (\d+) resolution steps", txt)
    return bool(m1 and m2 and [int(m1.group(1)), int(m2.group(1)), int(m2.group(2)), int(m2.group(3))] == w)


def good(r):
    return bool(r.get("cnf_sha256_equal_record") and r.get("solver_rc") == 20 and r.get("proof_sha256_equal_record")
                and r.get("proof_bytes_equal_record") and r.get("verified") and counts_equal(r))


order = {"A": 0, "B": 1, "C": 2, "D": 3, "E": 4}
rep.sort(key=lambda r: (order[claim_of(r["tag"])], r["tag"], r["host"]))
with open(os.path.join(TAB, "replay.md"), "w") as f:
    f.write("| claim | run | instance | encoder file | host | formula SHA-256 equal | solver (exit code) | conflicts here / worker | solver CPU s here / record | proof bytes here | proof SHA-256 equal | drat-trim here | check s here / record | checker counts equal to the worker's log |\n")
    f.write("|---|---|---|---|---|---|---|---:|---:|---:|---|---|---:|---|\n")
    for r in rep:
        w = rows_rvl[r["tag"]]
        f.write("| %s | `%s` | %s | `%s` | %s | %s | %s (%s) | %s / %s | %s / %.2f | %s | %s | %s | %s / %.2f | %s |\n" % (
            claim_of(r["tag"]), r["tag"], inst(r["instance"]), r["encoder_file"], r["host"],
            "yes" if r.get("cnf_sha256_equal_record") else "NO",
            "UNSAT" if r.get("solver_rc") == 20 else "other", r.get("solver_rc"),
            r.get("solver_conflicts"), w.get("conflicts"),
            ("%.2f" % r["solve_process_sec"]) if r.get("solve_process_sec") is not None else "", r["record_solve_sec"],
            r.get("proof_bytes", ""), "**equal**" if r.get("proof_sha256_equal_record") else "NO",
            "VERIFIED" if r.get("verified") else "NOT VERIFIED",
            ("%.2f" % r["drat_sec"]) if r.get("drat_sec") is not None else "", r.get("record_drat_sec", 0.0),
            {True: "yes", False: "NO", None: "n/a"}[counts_equal(r)]))
by_claim = {}
for r in rep:
    by_claim.setdefault(claim_of(r["tag"]), []).append(r)
for c, L in by_claim.items():
    V["replays_%s" % c] = len(L)
    V["replays_%s_good" % c] = sum(1 for r in L if good(r))
    V["replays_%s_tags" % c] = len({r["tag"] for r in L})
V["replays_total"] = len(rep)
V["replays_good"] = sum(1 for r in rep if good(r))
V["replays_distinct_tags"] = len({r["tag"] for r in rep})
V["replays_bad"] = ", ".join("`%s` (%s)" % (r["tag"], r["host"]) for r in rep if not good(r)) or "none"
unsat_tags = {t for t, r in recs.items() if r["result"] == "UNSAT"}
V["unsat_records"] = len(unsat_tags)
V["unsat_replayed"] = len({r["tag"] for r in rep if good(r)})
V["unsat_not_replayed"] = ", ".join("`%s`" % t for t in sorted(unsat_tags - {r["tag"] for r in rep if good(r)})) or "none"
V["conflicts_equal"] = sum(1 for r in rep if r.get("solver_conflicts") == rows_rvl[r["tag"]].get("conflicts"))
ratios_s = [r["solve_process_sec"] / rows_rvl[r["tag"]]["solver_process_time"] for r in rep if r.get("solve_process_sec") and rows_rvl[r["tag"]]["solver_process_time"] > 5]
ratios_d = [r["drat_sec"] / r["record_drat_sec"] for r in rep if r.get("drat_sec") and r.get("record_drat_sec", 0) > 5]
V["ratio_solver"] = "%.2f to %.2f" % (min(ratios_s), max(ratios_s)) if ratios_s else "n/a"
V["ratio_checker"] = "%.2f to %.2f" % (min(ratios_d), max(ratios_d)) if ratios_d else "n/a"

# ------------------------------------------------------------------ extra runs
ex = jl("extra.jsonl")
with open(os.path.join(TAB, "extra.md"), "w") as f:
    f.write("| run | instance | encoder file and options | host | formula (variables, clauses, SHA-256 first 12) | result | conflicts | solver CPU s | proof bytes, SHA-256 (12) | drat-trim | check s |\n|---|---|---|---|---|---|---:|---:|---|---|---:|\n")
    for r in ex:
        f.write("| `%s` | %s | `%s` %s%s | %s | %d, %d, `%s` | %s (%s) | %s | %s | %s | %s | %s |\n" % (
            r["tag"], inst(r["instance"]), r["encoder_file"], json.dumps(r["options"]),
            (" cube %s" % r["cube"]) if r.get("cube") else "", r["host"], r["variables"], r["clauses"], r["cnf_sha256"][:12],
            {20: "UNSAT", 10: "SAT", 0: "no answer (time limit %d s)" % r["time_limit_sec"]}.get(r["solver_rc"], "stopped"), r["solver_rc"],
            r.get("conflicts"), r.get("solve_process_sec"),
            ("%d, `%s`" % (r["proof_bytes"], r["proof_sha256"][:12])) if r.get("proof_bytes") else "",
            ("VERIFIED" if r.get("verified") else "NOT VERIFIED") if r.get("solver_rc") == 20 else "", r.get("drat_sec", "")))
V["extra_runs"] = len(ex)

# ------------------------------------------------------------------ acceptance
acc = jl("p2_accept.jsonl") + jl("p2_accept_big.jsonl")
g = {}
for r in acc:
    g.setdefault((r["graph"], r["r"], r["z"], r["g"], r["n"]), []).append(r)
with open(os.path.join(TAB, "p2_accept.md"), "w") as f:
    f.write("| graph | parameters | order | formula: variables, clauses | tree size | lex generators | trials | accepted | moves to a lex-leader (min to max) |\n|---|---|---:|---|---:|---:|---:|---:|---|\n")
    for (name, r_, z_, g_, n_), L in g.items():
        st = [x.get("climb_steps") for x in L if x.get("climb_steps") is not None]
        f.write("| `%s` | (%d,%d,%d) | %d | %d, %d | %d | %d | %d | %d | %s |\n" % (
            name.replace(".json", ""), r_, z_, g_, n_, L[0]["vars"], L[0]["clauses"], L[0]["tree_size"], L[0]["lex_generators"],
            len(L), sum(1 for x in L if x.get("accepted")), ("%d to %d" % (min(st), max(st))) if st else ""))
V["p2_accept_tests"] = len(acc)
V["p2_accept_ok"] = sum(1 for r in acc if r.get("accepted"))
V["p2_accept_graphs"] = len(g)
accm = jl("p2_accept_mutant.jsonl")
V["p2_accept_mutant_tests"] = len(accm)
V["p2_accept_mutant_rejected"] = sum(1 for r in accm if r.get("accepted") is False and r.get("kissat_rc") == 20)
V["p2_accept_mutant_detail"] = "; ".join("`%s` (r = %d): %s" % (r["graph"].replace(".json", ""), r["r"], "rejected" if r.get("kissat_rc") == 20 else "accepted") for r in accm if r["trial"] == 0)
ap = jl("accept_plus.jsonl")
V["plus_accept_tests"] = len(ap)
V["plus_accept_ok"] = sum(1 for r in ap if r.get("accepted"))
V["plus_accept_graphs"] = ", ".join(sorted({"(%d,%d,%d) at %d" % (r["r"], r["z"], r["g"], r["n"]) for r in ap}))
a1 = jl("accept_primary_at_claimed_orders.jsonl")
V["primary_accept_tests"] = len(a1)
V["primary_accept_ok"] = sum(1 for r in a1 if r.get("accepted"))
V["primary_accept_graphs"] = ", ".join(sorted({"(%d,%d,%d) at %d" % (r["r"], r["z"], r["g"], r["n"]) for r in a1}))

# ------------------------------------------------------------------ enumeration
en = jl("p2_enum.jsonl")
with open(os.path.join(TAB, "p2_enum.md"), "w") as f:
    f.write("| parameters | order | classes | classes not isomorphic to their converse | tree only: labelled graphs ref / p2, sets identical | tree + lex XT: labelled graphs ref / p2, sets identical | `encoder.py` tree only: labelled, classes | lex_max | lex_min + seq | lex_max + reversal (classes up to converse) | verdict |\n|---|---:|---:|---:|---|---|---|---|---|---|---|\n")
    for d in en:
        r_, z_, g_, n_ = d["params"]
        rows = {x["setting"]: x for x in d["rows"]}

        def mc(key):
            x = rows.get(key)
            if not x:
                return ""
            st = x.get("ref_status")
            if st == "limit":
                return "more than %d, not compared (cap)" % x["ref_models"]
            if st == "time":
                return "stopped by the time cap after %d, not compared" % x["ref_models"]
            if st != "exhausted":
                return "a solver call without an answer in 300 s, not compared"
            return "%d / %s, %s" % (x["ref_models"], x.get("p2_models"), {True: "yes", False: "**NO**", None: "?"}[x.get("labelled_sets_identical")])

        def pe(key):
            x = rows.get(key)
            if not x:
                return ""
            st = x.get("status")
            if st == "limit":
                return "more than %d, not compared (cap)" % x["models"]
            if st != "exhausted":
                return "a solver call without an answer, not compared"
            return "%d, %d: %s" % (x["models"], x["classes"], "pass" if x.get("pass") else "**FAIL**")

        f.write("| (%d,%d,%d) | %d | %s | %s | %s | %s | %s | %s | %s | %s | %s |\n" % (
            r_, z_, g_, n_, d.get("reference_classes") if d.get("reference_classes") is not None else "not determined",
            d.get("classes_not_isomorphic_to_their_converse") if d.get("classes_not_isomorphic_to_their_converse") is not None else "",
            mc("root=eb lex=-"), mc("root=eb lex=XT"), pe("encoder.py none reversal=False tot"), pe("encoder.py lex_max reversal=False tot"),
            pe("encoder.py lex_min reversal=False seq"), pe("encoder.py lex_max reversal=True tot"),
            "no comparison (too many labelled graphs for the caps)" if d.get("verdict") == "no reference" else d.get("verdict")))
V["enum_cases"] = len(en)
V["enum_pass"] = sum(1 for d in en if d.get("verdict") == "all finished rows pass")
fin = [x for d in en for x in d["rows"] if "ref_models" in x and x.get("ref_status") == "exhausted"]
V["enum_mc_rows"] = len(fin)
V["enum_mc_identical"] = sum(1 for x in fin if x.get("labelled_sets_identical"))
V["enum_mc_models"] = sum(x["ref_models"] for x in fin)
V["enum_mc_unfinished"] = sum(1 for d in en for x in d["rows"] if "ref_models" in x and x.get("ref_status") != "exhausted")
pr = [x for d in en for x in d["rows"] if x["setting"].startswith("encoder.py")]
V["enum_primary_rows"] = len(pr)
V["enum_primary_finished"] = sum(1 for x in pr if x.get("status") == "exhausted")
V["enum_primary_pass"] = sum(1 for x in pr if x.get("pass"))
V["enum_cases_with_graphs"] = sum(1 for d in en if d.get("reference_classes"))
V["enum_cases_nonselfconverse"] = ", ".join("(%d,%d,%d) at %d: %d of %d" % (tuple(d["params"]) + (d["classes_not_isomorphic_to_their_converse"], d["reference_classes"])) for d in en if d.get("classes_not_isomorphic_to_their_converse")) or "none"
V["enum_r_values"] = ", ".join(str(x) for x in sorted({d["params"][0] for d in en}))
V["enum_max_n"] = max([d["params"][3] for d in en if d.get("reference_classes") is not None] or [0])
V["enum_not_pass"] = ", ".join("(%d,%d,%d) at %d: %s" % (tuple(d["params"]) + (d.get("verdict"),)) for d in en if d.get("verdict") != "all finished rows pass") or "none"

cr = jl("p2_cross.jsonl")
with open(os.path.join(TAB, "p2_cross.md"), "w") as f:
    f.write("| parameters | order | clauses: reference, p2 | labelled graphs of `mc_encoder.py` found | valid | accepted by `mc_encoder_p2.py` | labelled graphs of `mc_encoder_p2.py` found | valid | accepted by `mc_encoder.py` | enumerations complete | verdict |\n|---|---:|---|---:|---:|---:|---:|---:|---:|---|---|\n")
    for d in cr:
        x, y = d["models_of_reference_tested_in_p2"], d["models_of_p2_tested_in_reference"]
        st = lambda q: {"sample": "sample", "sample (time)": "sample, time cap", "exhausted": "all there are"}.get(q["status"], "then a solver call reached its 600 s limit")
        if not d["pass"]:
            verdict = "**FAIL**"
        elif x["models"] == 0 or y["models"] == 0:
            verdict = "pass as far as it goes: one direction has no graph to test"
        else:
            verdict = "pass"
        f.write("| (%d,%d,%d) | %d | %s, %s | %d (%s) | %d | %d | %d (%s) | %d | %d | %s | %s |\n" % (
            d["params"][0], d["params"][1], d["params"][2], d["params"][3], "{:,}".format(d["reference_clauses"]), "{:,}".format(d["p2_clauses"]),
            x["models"], st(x), x["valid_from_the_definition"], x["accepted_by_the_other_formula"],
            y["models"], st(y), y["valid_from_the_definition"], y["accepted_by_the_other_formula"],
            ("yes, and the two sets are identical" if d["sets_identical_if_complete"] else "yes, **sets differ**") if d["both_enumerations_complete"] else "no",
            verdict))
V["cross_cases"] = len(cr)
V["cross_pass"] = sum(1 for d in cr if d["pass"])
V["cross_models"] = sum(d["models_of_reference_tested_in_p2"]["models"] + d["models_of_p2_tested_in_reference"]["models"] for d in cr)
V["cross_accepted"] = sum(d["models_of_reference_tested_in_p2"]["accepted_by_the_other_formula"] + d["models_of_p2_tested_in_reference"]["accepted_by_the_other_formula"] for d in cr)

mu = jl("p2_enum_mutants.jsonl")
with open(os.path.join(TAB, "p2_mutants_enum.md"), "w") as f:
    f.write("| mutant | parameters, order | setting | labelled graphs: reference | mutant | models of the mutant that are not valid graphs | sets identical | detected |\n|---|---|---|---:|---:|---:|---|---|\n")
    for d in mu:
        for x in d["rows"]:
            if x.get("ref_status") != "exhausted":
                continue
            det = not x.get("labelled_sets_identical")
            f.write("| `%s` | (%d,%d,%d) at %d | %s | %d | %s%s | %s | %s | %s |\n" % (
                d["mutant"], d["params"][0], d["params"][1], d["params"][2], d["params"][3], x["setting"], x["ref_models"],
                x.get("p2_models"), " (stopped at the limit)" if x.get("p2_status") == "limit" else "", x.get("p2_invalid"),
                "yes" if x.get("labelled_sets_identical") else "no", "**yes**" if det else "no"))

sem = json.load(open(os.path.join(OUT, "p2_girth_semantics.json"))) if os.path.exists(os.path.join(OUT, "p2_girth_semantics.json")) else []
with open(os.path.join(TAB, "p2_semantics.md"), "w") as f:
    f.write("| girth | graph set | graphs | without a cycle shorter than g | mismatches of the real formula | mismatches of the four weakened mutants | weakened mutants: graphs with a short cycle accepted (c3, c4arc, c4edge, c5) | strengthened mutants: graphs without short cycle rejected (p2sym, amo_steps) | compared with kissat (disagreements) |\n|---:|---|---:|---:|---:|---:|---|---|---|\n")
    for x in sem:
        m = x["mismatch"]
        w = x["mutant_accepts_graph_with_short_cycle"]
        s = x["strengthened_rejects_graph_without_short_cycle"]
        f.write("| %d | %s | %d | %d | %d | %d | %d, %d, %d, %d | %d, %d | %d (%d) |\n" % (
            x["g"], x["set"], x["graphs"], x["without_short_cycle"], m["true"], sum(v for k, v in m.items() if k != "true"),
            w["drop_c3"], w["drop_c4arc"], w["drop_c4edge"], w["drop_c5"], s["add_p2sym"], s["amo_steps"], x["kissat_checked"], x["kissat_disagree"]))
V["sem_graphs_g5"] = "{:,}".format(sum(x["graphs"] for x in sem if x["g"] == 5))
V["sem_graphs_g6"] = sum(x["graphs"] for x in sem if x["g"] == 6)
V["sem_mismatch_true"] = sum(x["mismatch"]["true"] for x in sem)
V["sem_mismatch_mutants"] = sum(v for x in sem for k, v in x["mismatch"].items() if k != "true")
V["sem_good_g5"] = "{:,}".format(sum(x["without_short_cycle"] for x in sem if x["g"] == 5))
V["sem_good_g6"] = "{:,}".format(sum(x["without_short_cycle"] for x in sem if x["g"] == 6))
V["sem_kissat"] = "{:,}".format(sum(x["kissat_checked"] for x in sem))
V["sem_kissat_dis"] = sum(x["kissat_disagree"] for x in sem)
V["sem_all_pass"] = all(x["pass"] for x in sem) and bool(sem)
V["sem_dropc3_g6_tolerated"] = "{:,}".format(sum(x.get("drop_c3_rejects_triangle_graph_without_4_or_5_cycle", 0) for x in sem if x["g"] == 6))
V["sem_horn"] = all(x["residual_horn"] for x in sem) and bool(sem)

core = json.load(open(os.path.join(OUT, "p2_core.json"))) if os.path.exists(os.path.join(OUT, "p2_core.json")) else []
secs = ["tree", "lex", "excl", "stepdef", "deg", "p2_force", "p2a_force", "c3", "c4arc", "c4edge_def", "c4edge_amo", "c5"]
with open(os.path.join(TAB, "p2_core.md"), "w") as f:
    f.write("| run | tree size, vertices beyond the tree | conflicts | clauses in the formula | clauses in the checked core | " + " | ".join(secs) + " |\n|---|---|---:|---:|---:|" + "---:|" * len(secs) + "\n")
    for x in core:
        tot = sum(x["formula_by_section"].values())
        f.write("| `%s` %s | %d, %d | %s | %d | %d | %s |\n" % (
            x["tag"], inst(x["instance"]), x["tree_size"], x["excess_vertices"], rows_rvl[x["tag"]]["conflicts"], tot, x["core_clauses"],
            " | ".join("%d of %d" % (x["core_by_section"].get(s, 0), x["formula_by_section"].get(s, 0)) for s in secs)))

# ------------------------------------------------------------------ numbers from the earlier steps
t = rvl["totals"]
F2 = lambda x: "{:,.2f}".format(x)
V.update({"rvl_runs": t["runs"], "rvl_checks": "{:,}".format(t["checks"]), "rvl_failed": t["failed_checks"], "rvl_unsat": t["unsat"],
          "rvl_unknown": t["unknown"], "rvl_bytes": "{:,}".format(t["proof_bytes_unsat"]), "rvl_solve_all": F2(t["solve_sec_all"]),
          "rvl_solve_unsat": F2(t["solve_sec_unsat"]), "rvl_solve_unknown": F2(t["solve_sec_unknown"]), "rvl_cpu_unsat": F2(t["cpu_sec_unsat"]),
          "rvl_cpu_unknown": F2(t["cpu_sec_unknown"]), "rvl_drat": F2(t["drat_sec"]), "rvl_up": t["unsat_by_unit_propagation"],
          "rvl_time_limit": sum(1 for x in rvl["rows"] if x["how"].startswith("time limit")),
          "rvl_stopped": sum(1 for x in rvl["rows"] if x["how"].startswith("stopped"))})
rg = jl("regen_cnf.jsonl")
V["regen_total"] = len(rg)
V["regen_ok"] = sum(1 for r in rg if r["cnf_sha256_equal_record"] and r["header_equal_record"] and r["bytes_equal"])
V["regen_cubes"] = sum(1 for r in rg if r["cube"] is not None)
V["regen_cubes_base_ok"] = sum(1 for r in rg if r["cube"] is not None and r.get("base_sha256_equal_partition_file"))

V["enum_max_r"] = max([d["params"][0] for d in en if d.get("reference_classes") is not None] or [0])
json.dump(V, open(os.path.join(OUT, "final_numbers.json"), "w"), indent=1)
ft = os.path.join(HERE, "final_text.json")
if os.path.exists(ft):
    V.update(json.load(open(ft)))
V["enum_max_r"] = max([d["params"][0] for d in en if d.get("reference_classes") is not None] or [0])

tpl = os.path.join(HERE, "AUDIT.template.md")
if os.path.exists(tpl):
    text = open(tpl).read()

    def table(m):
        return open(os.path.join(TAB, m.group(1) + ".md")).read().rstrip("\n")

    text = re.sub(r"\{\{TABLE ([a-z0-9_]+)\}\}", table, text)
    missing = set()

    def val(m):
        k = m.group(1)
        if k not in V:
            missing.add(k)
            return "{{" + k + "}}"
        return str(V[k])

    text = re.sub(r"\{\{([a-zA-Z0-9_]+)\}\}", val, text)
    open(os.path.join(A, "AUDIT.md"), "w").write(text)
    print("AUDIT.md written; missing keys:", sorted(missing))
print(json.dumps(V, indent=1))
