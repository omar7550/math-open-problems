#!/usr/bin/env python3
"""check_ledger.py TEX TABLE_CSV BUNDLE
Compare out/summary_ledger.json of the bundle with
  * the tables 3..10 of the LaTeX source of arXiv:2610.14110v1 (macros \\cell...),
  * the authors' table.csv (rows "[ r, z, g, n ]; NumSols; ET; Progress"),
  * Theorem 6.3 of the paper plus the handshake parity,
and recount categories, order ranges in certs/proof_manifest.json and option sets.
Nothing here uses the worker's parser (src/parse_inventory.py)."""
import collections, json, re, sys

tex_path, csv_path, bundle = sys.argv[1:4]
tex = open(tex_path, encoding="utf-8", errors="replace").read().split("\n")
# table rows may be broken over two source lines: join a line that does not end a row
# (no "\\\\\\hline") with the following line when it belongs to a tabular row
_j, _buf = [], ""
for _ln in tex:
    _s = _ln.strip()
    if _buf:
        _buf += " " + _s
        if "\\\\" in _s:
            _j.append(_buf); _buf = ""
        continue
    import re as _re
    if _re.match(r"\d+\s*&", _s) and "\\\\" not in _s and not _s.startswith("%"):
        _buf = _s
        continue
    _j.append(_ln)
tex = _j

# ---------------------------------------------------------------- paper tables
# active (uncommented) tabulars that follow each other: g = 3, 4, 5, 6, 7, 8, 9, 10
cellre = re.compile(r"\\(cell(?:sh)?(?:bb|b)?)\{([^{}]*)\}\{([^{}]*)\}\{((?:[^{}]|\{[^{}]*\})*)\}")
tables = {}
g = None
order = [3, 4, 5, 6, 7, 8, 9, 10]
idx = -1
intab = False
for ln in tex:
    s = ln.strip()
    if s.startswith("%"):
        continue
    if s.startswith("\\begin{tabular}") and "azulito" in s:
        idx += 1
        g = order[idx]
        intab = True
        tables[g] = {}
        continue
    if intab and s.startswith("\\end{tabular}"):
        intab = False
        continue
    if intab:
        m = re.match(r"(\d+)\s*&(.*)", s)
        if not m:
            continue
        r = int(m.group(1))
        cells = m.group(2).split("&")
        for zi, c in enumerate(cells):
            mm = cellre.search(c)
            if not mm:
                continue
            macro, N, e, sup = mm.groups()
            tables[g][(r, zi + 1)] = {
                "N": int(N), "excess": int(e) if e.strip() else 0, "sup": sup.replace("\\smp", "+").strip("{} "),
                "bold": macro.endswith("b"), "shaded": "sh" in macro}

# ---------------------------------------------------------------- table.csv
csvrows = collections.defaultdict(dict)
for ln in open(csv_path, encoding="utf-8", errors="replace"):
    m = re.match(r"\[\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\s*\];\s*([^;]*);\s*([^;]*);\s*(.*)", ln)
    if m:
        r, z, gg, n = map(int, m.groups()[:4])
        csvrows[(r, z, gg)][n] = (m.group(5).strip(), m.group(6).strip(), m.group(7).strip())

L = json.load(open(bundle + "/out/summary_ledger.json"))
ent = L["entries"]
print("ledger rows", len(ent), "declared", L["total_entries"], "counts", L["counts"])
print("recount   ", dict(collections.Counter(e["outcome"] for e in ent)))

# ---------------------------------------------------------------- A: every row against the paper
plus_in_paper = {(r, z, g) for g in tables for (r, z), c in tables[g].items() if "+" in c["sup"]}
led = {(e["r"], e["z"], e["g"]): e for e in ent}
print("paper '+' entries (r>=1):", len(plus_in_paper), " ledger:", len(led),
      " missing in ledger:", sorted(plus_in_paper - set(led)), " extra in ledger:", sorted(set(led) - plus_in_paper))
bad = []
def eb(r, z, g):
    def mb(r, gam):  # Moore bound, girth gam
        if gam % 2:
            return 1 + r * sum((r - 1) ** k for k in range((gam - 1) // 2))
        return 2 * sum((r - 1) ** k for k in range(gam // 2))
    return 2 * z + sum(mb(r, min(2 * i + 1, 2 * g - 2 * i - 1)) for i in range(1, g - 1))
for key, e in sorted(led.items(), key=lambda kv: (kv[0][2], kv[0][0], kv[0][1])):
    r, z, g = key
    c = tables[g].get((r, z))
    if c is None:
        bad.append((key, "not in paper table")); continue
    if c["N"] != e["paper_lb"]:
        bad.append((key, "paper_lb %s != printed %s" % (e["paper_lb"], c["N"])))
    if eb(r, z, g) != e["eb"] or c["N"] - c["excess"] != e["eb"]:
        bad.append((key, "EB ledger %s, formula %s, printed N-e %s" % (e["eb"], eb(r, z, g), c["N"] - c["excess"])))
    e["_paper"] = c
print("rows whose paper_lb or EB disagree with the LaTeX source:", bad)

# what does the paper itself imply for girth 4
def thm63(r, z):
    if (r, z) == (1, 2):
        return 8, 8
    lo = 3 * r + 2 * z + 2 if r <= 2 * z - 2 else 2 * r + 4 * z
    hi = 2 * r + 4 * z            # Theorem 2.2 (valid for r, z >= 1 as printed)
    if r % 2 and lo % 2:
        lo += 1
    return lo, hi
print("\n-- girth 4: ledger against Theorem 6.3 + parity (rows where the ledger's final value contradicts the theorem)")
wrong_exact = []
for key, e in sorted(led.items()):
    r, z, g = key
    if g != 4:
        continue
    lo, hi = thm63(r, z)
    start = max(e["paper_lb"], lo)
    if r % 2 and start % 2:
        start += 1
    if e["final_lb"] < lo or e["final_ub"] > max(hi, e["final_ub"]) or (r >= 2 * z - 2 and (e["final_lb"], e["final_ub"]) != (hi, hi)):
        wrong_exact.append((key, "ledger [%d,%d] %s; Theorem 6.3: >= %d, shaded exact %s" % (
            e["final_lb"], e["final_ub"], e["outcome"], lo, hi if r >= 2 * z - 2 else "-")))
    if e["eff_lb_before_sat"] != start:
        wrong_exact.append((key, "eff_lb_before_sat %s, recomputed max(table, Thm 6.3, parity) %s" % (e["eff_lb_before_sat"], start)))
for w in wrong_exact:
    print("  ", w)
print("   (%d rows)" % len(wrong_exact))

# ---------------------------------------------------------------- D: ranges
M = json.load(open(bundle + "/certs/proof_manifest.json"))["proofs"]
have = collections.defaultdict(lambda: collections.defaultdict(set))
for p in M:
    if "parts" in p:
        continue
    assert p["drat_verified"] is True
    have[(p["r"], p["z"], p["g"])][p["n"]].add((p["encoder"], p["sym_break"], p["use_reversal"], p["card_method"]))
print("\n-- order ranges: every admissible order from the starting bound to final_lb-1 must be in the manifest")
gaps, single, raised = [], [], 0
start_above_table = 0
for key, e in sorted(led.items(), key=lambda kv: (kv[0][2], kv[0][0], kv[0][1])):
    r, z, g = key
    if e["final_lb"] <= e["paper_lb"]:
        continue
    raised += 1
    if g == 4:
        start = max(e["paper_lb"], thm63(r, z)[0])
    else:
        start = e["paper_lb"]
    if r % 2 and start % 2:
        start += 1
    if start > e["paper_lb"]:
        start_above_table += 1
    need = [n for n in range(start, e["final_lb"]) if not (r % 2 and n % 2)]
    miss = [n for n in need if n not in have[key]]
    if miss:
        gaps.append((key, "start %d final_lb %d missing %s" % (start, e["final_lb"], miss)))
    for n in need:
        if len(have[key][n]) < 2:
            single.append((key, n))
    # authors' csv: is everything below paper_lb exhausted (progress 1, 0 solutions)?
    e["_need"] = need
print("entries with raised lower bound:", raised, "; starting above the printed table entry:", start_above_table)
print("gaps:", gaps)
print("orders in the needed ranges with ONE option set:", len(single), "of", sum(len(e.get("_need", [])) for e in led.values()))
dec1 = [(k, n) for (k, n) in single if n == max(led[k]["_need"])]
print("decisive (last) orders with one option set:", dec1)

# ---------------------------------------------------------------- authors' csv against the paper lower bounds
print("\n-- authors' table.csv: for each ledger row, is every order below the printed entry exhausted?")
notex = []
for key, e in sorted(led.items()):
    r, z, g = key
    rows = csvrows.get(key, {})
    if not rows:
        notex.append((key, "no rows in table.csv")); continue
    below = {n: v for n, v in rows.items() if n < e["paper_lb"]}
    for n, v in below.items():
        if not (v[0] == "0" and v[2].strip() in ("1.", "1")):
            notex.append((key, n, v))
    at = rows.get(e["paper_lb"])
    e["_csv_at"] = at
print("rows not fully exhausted below the printed entry:", notex[:20], "(%d)" % len(notex))
json.dump({"tables": {str(g): {"%d,%d" % k: v for k, v in t.items()} for g, t in tables.items()}},
          open(bundle + "/audit/out/paper_tables_parsed.json", "w"), indent=0)
# print the 34 exact rows with the paper cell and the csv row at the printed order
print("\n-- the 34 exact_settled rows: paper cell / csv at printed order / needed orders / option sets at each")
for key, e in sorted(led.items(), key=lambda kv: (kv[0][2], kv[0][0], kv[0][1])):
    if e["outcome"] != "exact_settled":
        continue
    c = e["_paper"]
    print(key, "paper %d_%d^%s%s%s" % (c["N"], c["excess"], c["sup"], " bold" if c["bold"] else "", " shaded" if c["shaded"] else ""),
          "| csv@%d %s" % (e["paper_lb"], e.get("_csv_at")), "| ub_src", e["paper_ub"], e["paper_ub_src"],
          "| final", e["final_lb"], e["final_ub"], "| need", [(n, len(have[key][n])) for n in e.get("_need", [])])
