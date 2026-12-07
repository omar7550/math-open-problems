#!/usr/bin/env python3
"""
check_csv_below_entry.py -- what the printed entries N+ of arXiv:2610.14110v1 rest on.

For each triple of question C: the cell \\cell{N}{e}{+} of the LaTeX source gives the entry N and
the excess e over the extended bound (EB = N - e).  The authors' table.csv (rows
"[ r, z, g, n ]; NumSols; ET; Progress") must then show, for every admissible order n with
EB <= n <= N-1, a finished search without a graph (NumSols 0, Progress 1.), and at n = N an
unfinished one (NumSols 0+, Progress < 1).  So the printed lower bound is itself a list of
per-order exhaustive searches and uses no monotonicity in n.
"""
import re, sys, json

tex, csv, out = sys.argv[1], sys.argv[2], sys.argv[3]
cells = {}
rows = []
for line in open(tex):
    if line.lstrip().startswith("%"):
        continue
    m = re.search(r"\\caption(?:of\{table\})?\{\$n\(r,z,(\d+)\)\$\.\}", line)
    if m:
        g = int(m.group(1))
        for r, cs in rows:
            for zi, c in enumerate(cs):
                cells[(r, zi + 1, g)] = c
        rows = []
        continue
    if "\\begin{tabular}" in line:
        rows = []
        continue
    cs = [(int(N), int(e or 0), s.strip()) for N, e, s in re.findall(r"\\cell[a-z]*\{(\d+)\}\{(\d*)\}\{([^}]*)\}", line)]
    m = re.match(r"^\s*(\d+)\s*&", line)
    if m and cs:
        rows.append((int(m.group(1)), cs))
    elif cs and rows:
        rows[-1][1].extend(cs)
tab = {}
for line in open(csv):
    m = re.match(r"^\[ (\d+), (\d+), (\d+), (\d+) \]; ([^;]+); ([^;]+); (\S+)", line)
    if m:
        tab[tuple(map(int, m.group(1, 2, 3, 4)))] = (m.group(5).strip(), m.group(6).strip(), m.group(7).strip())
res = []
md = ["| triple | printed | EB | admissible orders EB..N-1 | all exhausted without a graph | row at N |", "|---|---:|---:|---|---|---|"]
ok_all = True
for t in [(2, 7, 4), (5, 8, 4), (6, 7, 4), (1, 5, 6), (1, 3, 8), (11, 6, 4), (7, 8, 4), (9, 9, 4), (10, 9, 4), (8, 9, 4), (2, 5, 6)]:
    N, e, s = cells[t]
    eb = N - e
    orders = [n for n in range(eb, N) if not (t[0] % 2 == 1 and n % 2 == 1)]
    st = {n: tab.get(t + (n,)) for n in orders}
    ok = all(v is not None and v[0] == "0" and v[2] == "1." for v in st.values())
    atN = tab.get(t + (N,))
    okN = atN is not None and atN[0] == "0+" and float(atN[2]) < 1
    ok_all &= ok and okN and s == "+"
    res.append({"triple": t, "printed": N, "suffix": s, "EB": eb, "orders": orders, "rows": st, "row_at_N": atN, "ok": ok, "okN": okN})
    md.append("| (%d,%d,%d) | %d%s | %d | %s | %s | NumSols %s, %s, progress %s |" % (
        t + (N, s, eb, ", ".join(map(str, orders)), "yes" if ok else "NO", atN[0], atN[1], atN[2][:6])))
json.dump({"all_ok": ok_all, "rows": res}, open(out + ".json", "w"), indent=1, default=str)
open(out + ".md", "w").write("\n".join(md) + "\n")
print("\n".join(md)); print("ALL OK" if ok_all else "FAIL")
