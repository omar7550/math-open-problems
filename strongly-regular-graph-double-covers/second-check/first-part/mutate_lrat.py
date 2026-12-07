#!/usr/bin/env python3
"""Adversarial test of the bundle's LRAT checker: build corrupted copies of a
valid proof and report whether the checker rejects each one.
Usage: mutate_lrat.py CHECKER CNF LRAT OUTDIR"""
import os
import random
import subprocess
import sys

checker, cnf, lrat, outdir = sys.argv[1:5]
lines = open(lrat).read().splitlines()
add_idx = [i for i, l in enumerate(lines) if l.split() and l.split()[1] != "d"]
random.seed(20261130)
cases = {}

def write(name, ls):
    p = os.path.join(outdir, name + ".lrat")
    with open(p, "w") as f:
        f.write("\n".join(ls) + "\n")
    return p

# 1. drop the last hint from 5 random addition lines (one mutation per file)
for r in range(5):
    i = random.choice(add_idx[:-1])
    toks = lines[i].split()
    z = toks.index("0", 1)
    hints = toks[z + 1:-1]
    if len(hints) < 2:
        continue
    ls = list(lines)
    ls[i] = " ".join(toks[:z + 1] + hints[:-1] + ["0"])
    cases[f"drop_hint_{r}"] = write(f"drop_hint_{r}", ls)
# 2. flip the sign of one literal of a derived clause
for r in range(5):
    i = random.choice(add_idx[:-1])
    toks = lines[i].split()
    z = toks.index("0", 1)
    if z <= 1:
        continue
    j = random.randint(1, z - 1)
    toks[j] = str(-int(toks[j]))
    ls = list(lines)
    ls[i] = " ".join(toks)
    cases[f"flip_lit_{r}"] = write(f"flip_lit_{r}", ls)
# 3. truncate the proof before the empty clause
cases["truncated"] = write("truncated", lines[:-1])
# 4. delete a needed original clause early on
ls = ["0 d 1 2 3 4 5 6 7 8 9 10 0"] + list(lines)
ls[0] = str(int(lines[0].split()[0]) - 1) + " d " + " ".join(str(i) for i in range(1, 200)) + " 0"
cases["delete_originals"] = write("delete_originals", ls)

for name, p in sorted(cases.items()):
    r = subprocess.run([sys.executable, "-I", checker, cnf, p], capture_output=True, text=True)
    verdict = "ACCEPTED" if r.returncode == 0 and "VERIFIED UNSAT" in r.stdout else "rejected"
    msg = (r.stderr.strip().splitlines() or [""])[-1][:110]
    print(f"{name:18s} {verdict:9s} {msg}")
    os.remove(p)
r = subprocess.run([sys.executable, "-I", checker, cnf, lrat], capture_output=True, text=True)
print("original          ", "ACCEPTED" if r.returncode == 0 else "rejected", r.stdout.strip().splitlines()[-1][:100])
