#!/usr/bin/env python3
"""One matrix per equivalence class of the balanced weighing matrices found, with the pairing under transposition.
usage: bw25_export.py REPS.jsonl OUT.jsonl      (REPS: one signed design per class; needs labelg on PATH)
Each output line: name, design, class (canonical hash of the double cover with the point side marked),
transpose_class, pair (index of the orbit under transposition), matrix (rows as strings over 0 + -)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from canon import g6  # noqa: E402
from bw_classes import cover_edges, labelg  # noqa: E402


def marked(rows, z2):
    v = len(rows)
    return g6(4 * v + 1, cover_edges(rows, z2) + [(4 * v, i) for i in range(2 * v)])


def main():
    recs = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
    h, ht = [], []
    for r in recs:
        rows, z2 = r["rows"], r["z2"]
        v = len(rows)
        rt = ["".join(rows[i][c] for i in range(v)) for c in range(v)]
        zt = {}
        for key, s in z2.items():
            i, c = key.split(",")
            zt["%s,%s" % (c, i)] = s
        h.append(marked(rows, z2))
        ht.append(marked(rt, zt))
    ch = labelg(h)
    cht = labelg(ht)
    orbits = sorted(set(tuple(sorted((a, b))) for a, b in zip(ch, cht)))
    with open(sys.argv[2], "w") as out:
        for r, a, b in zip(recs, ch, cht):
            rows, z2 = r["rows"], r["z2"]
            M = ["".join("0" if rows[i][c] == "0" else ("-" if z2["%d,%d" % (i, c)] else "+") for c in range(len(rows)))
                 for i in range(len(rows))]
            out.write(json.dumps({"name": r["name"], "design": r["name"].split("#")[0], "class": a, "transpose_class": b,
                                  "pair": orbits.index(tuple(sorted((a, b)))) + 1, "matrix": M}) + "\n")
    print("classes:", len(set(ch)), "| transposes land in the same set of classes:", set(ch) == set(cht),
          "| self-transpose classes:", sum(1 for a, b in zip(ch, cht) if a == b), "| orbits under transposition:", len(orbits))


if __name__ == "__main__":
    main()
