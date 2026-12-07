#!/usr/bin/env python3
"""
coverage.py -- question C: order-by-order bookkeeping for the five new values, for the
entries of claim 1 and for (11,6,4).

For each triple (r,z,g):
  * printed entry: parsed here from the LaTeX source of arXiv:2610.14110v1 (tables n(r,z,g),
    macro \\cell...{N}{e}{s}); "+" = lower bound only;
  * Theorem 6.3 (girth 4, (r,z) != (1,2)): r <= 2z-2 gives n >= 3r+2z+2; r >= 2z-2 gives
    n = 2r+4z; parity: r odd forces n even;
  * best lower bound in print = max(printed entry, Theorem 6.3 bound), raised to the next
    admissible order;
  * every admissible order from there to (value or bound) - 1, and for each order every
    refutation with a checked proof on file, by encoder family and tranche:
      B1 = bundle encoder family, first tranche   (<main part>/certs/proof_manifest.json)
      Bg = bundle encoder family, run by the first audit
                                                   (<main part>/certs/proof_manifest_gap_orders.json)
      A1 = audit encoder family, first audit       (<main part>/audit/out/results*.jsonl)
      B2 / A2 = bundle / audit encoder family, this tranche (out/results.jsonl)
No step uses "a graph on n vertices gives one on n+1": every order has its own refutation,
or is below the bound in print, or is excluded by parity.
"""
import argparse
import json
import os
import re


def parse_tables(tex):
    """returns {(r,z,g): (N, plus)} from the uncommented tables of the source."""
    out = {}
    lines = tex.splitlines()
    i = 0
    cur_rows = []
    for line in lines:
        if line.lstrip().startswith("%"):
            continue
        m = re.search(r"\\caption(?:of\{table\})?\{\$n\(r,z,(\d+)\)\$\.\}", line)
        if m:
            g = int(m.group(1))
            for r, cells in cur_rows:
                for zi, (N, s) in enumerate(cells):
                    out[(r, zi + 1, g)] = (N, s.strip() == "+")
            cur_rows = []
            continue
        if "\\begin{tabular}" in line:
            cur_rows = []
            continue
        m = re.match(r"^\s*(\d+)\s*&(.*)$", line)
        if m and "\\cell" in line:
            cells = re.findall(r"\\cell[a-z]*\{(\d+)\}\{(\d*)\}\{([^}]*)\}", line)
            cur_rows.append((int(m.group(1)), [(int(N), s) for N, e, s in cells]))
        elif "\\cell" in line and cur_rows:
            cells = re.findall(r"\\cell[a-z]*\{(\d+)\}\{(\d*)\}\{([^}]*)\}", line)
            cur_rows[-1][1].extend((int(N), s) for N, e, s in cells)
    return out


def admissible(r, n):
    return not (r % 2 == 1 and n % 2 == 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tex", required=True)
    ap.add_argument("--first", required=True, help="directory of the main part")
    ap.add_argument("--this", required=True, help="this bundle")
    ap.add_argument("--md", required=True)
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    T = parse_tables(open(a.tex).read())

    ref = {}

    def add(r, z, g, n, fam, tr, what):
        ref.setdefault((r, z, g, n), []).append((fam, tr, what))

    man = json.load(open(os.path.join(a.first, "certs", "proof_manifest.json")))
    for e in man["proofs"]:
        if e["encoder"] in ("encoder.py", "encoder_r1_high_g.py") and e.get("drat_verified") is True:
            opt = "%s %s%s %s" % (e["root_mode"], e["sym_break"], " reversal" if e["use_reversal"] else "", e["card_method"])
            add(e["r"], e["z"], e["g"], e["n"], "bundle", "B1", "%s (%s)" % (e["encoder"], opt))
    gap = json.load(open(os.path.join(a.first, "certs", "proof_manifest_gap_orders.json")))
    for e in gap["proofs"]:
        if e.get("drat_verified") is True and e.get("status") == "UNSAT":
            add(e["r"], e["z"], e["g"], e["n"], "bundle", "Bg", "encoder.py (eb lex_max reversal tot)")
    for fn in ("results.jsonl", "results_mac.jsonl"):
        for line in open(os.path.join(a.first, "audit", "out", fn)):
            if not line.strip():
                continue
            e = json.loads(line)
            if e.get("status") == "UNSAT" and e.get("final") == "VERIFIED" and e.get("drat_log_verdict_lines") == ["s VERIFIED"]:
                tier = {"": "T1", "X": "T2", "XT": "T3"}.get(e.get("lex", ""), "T?")
                if e.get("root") != "eb":
                    tier = "root=" + str(e.get("root"))
                if e["encoder_file"] == "mc_encoder_plus.py":
                    tier += "+"
                if e["encoder_file"] == "mc_encoder_walk.py":
                    tier += "w"
                add(e["r"], e["z"], e["g"], e["n"], "audit", "A1", "%s %s" % (e["encoder_file"], tier))
    for line in open(os.path.join(a.this, "out", "results.jsonl")):
        if not line.strip():
            continue
        e = json.loads(line)
        if e["result"] == "UNSAT" and e["drat_verified"] is True and e["drat_verdict_lines"] == ["s VERIFIED"]:
            i = e["instance"]
            fam = e["encoder_family"]
            add(i["r"], i["z"], i["g"], i["n"], fam, "B2" if fam == "bundle" else "A2",
                "%s%s" % (e["encoder_file"], " T3+" if e["encoder_file"] == "mc_encoder_plus.py" else
                          (" T3w" if e["encoder_file"] == "mc_encoder_walk.py" else " (eb lex_max reversal tot)")))

    targets = [
        # (r, z, g, claimed, kind)
        (2, 7, 4, 28, "value"), (5, 8, 4, 40, "value"), (6, 7, 4, 40, "value"),
        (1, 5, 6, 30, "value"), (1, 3, 8, 28, "value"),
        (7, 8, 4, 46, "value"), (9, 9, 4, 54, "value"), (10, 9, 4, 56, "value"),
        (8, 9, 4, 50, "bound"), (2, 5, 6, 35, "bound"), (11, 6, 4, 46, "value"),
    ]
    res = []
    md = []
    for r, z, g, claimed, kind in targets:
        N, plus = T[(r, z, g)]
        t63 = None
        t63_exact = None
        if g == 4 and (r, z) != (1, 2):
            if r <= 2 * z - 2:
                t63 = 3 * r + 2 * z + 2
            if r >= 2 * z - 2:
                t63_exact = 2 * r + 4 * z
        lb = max(N, t63 or 0)
        while not admissible(r, lb):
            lb += 1
        orders = []
        for n in range(N, claimed):
            st = {"n": n}
            if not admissible(r, n):
                st["status"] = "excluded by parity (r odd)"
            else:
                fams = ref.get((r, z, g, n), [])
                st["bundle"] = sorted(set("%s: %s" % (tr, w) for f, tr, w in fams if f == "bundle"))
                st["audit"] = sorted(set("%s: %s" % (tr, w) for f, tr, w in fams if f == "audit"))
                st["below_theorem_6_3"] = bool(t63 and n < t63)
                st["status"] = ("both families" if st["bundle"] and st["audit"] else
                                "bundle family only" if st["bundle"] else
                                "audit family only" if st["audit"] else "NO REFUTATION ON FILE")
            orders.append(st)
        need = [o for o in orders if o["n"] >= lb and "bundle" in o]
        missing = [o["n"] for o in need if o["status"] == "NO REFUTATION ON FILE"]
        one = [o["n"] for o in need if o["status"] in ("bundle family only", "audit family only")]
        res.append({"triple": [r, z, g], "printed_entry": N, "printed_is_lower_bound_only": plus,
                    "theorem_6_3_lower": t63, "theorem_6_3_exact": t63_exact, "best_lower_bound_in_print": lb,
                    "claimed": claimed, "kind": kind, "orders": orders,
                    "needed_orders": [o["n"] for o in need], "missing": missing, "one_family_only": one})
        md.append("### (%d,%d,%d): %s %d\n" % (r, z, g, "claimed value" if kind == "value" else "claimed lower bound", claimed))
        md.append("Printed entry %d%s; Theorem 6.3: %s; best lower bound in print with parity: **%d**. "
                  "Orders that need a refutation: %s. Missing: %s. With one encoder family only: %s.\n" % (
                      N, "+" if plus else "",
                      ("n >= %d" % t63 if t63 else "") + (" and " if t63 and t63_exact else "") +
                      ("n = %d (r >= 2z-2)" % t63_exact if t63_exact else "") if (t63 or t63_exact) else "not applicable (girth %d)" % g,
                      lb, ", ".join(str(o["n"]) for o in need) or "none",
                      ", ".join(map(str, missing)) or "none", ", ".join(map(str, one)) or "none"))
        md.append("| order | bundle encoder family | audit encoder family | status |\n|---:|---|---|---|")
        for o in orders:
            if "bundle" not in o:
                md.append("| %d | | | %s |" % (o["n"], o["status"]))
            else:
                md.append("| %d | %s | %s | %s%s |" % (o["n"], "<br>".join(o["bundle"]) or "none", "<br>".join(o["audit"]) or "none",
                                                     o["status"], " (below Theorem 6.3: not needed)" if o["below_theorem_6_3"] else ""))
        md.append("")
    json.dump(res, open(a.json, "w"), indent=1)
    open(a.md, "w").write("\n".join(md) + "\n")
    for x in res:
        print(x["triple"], "printed", x["printed_entry"], "thm63", x["theorem_6_3_lower"], x["theorem_6_3_exact"],
              "LB in print", x["best_lower_bound_in_print"], "claimed", x["claimed"], "needed", x["needed_orders"],
              "missing", x["missing"], "one family", x["one_family_only"])


if __name__ == "__main__":
    main()
