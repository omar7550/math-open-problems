#!/usr/bin/env python3
"""Decode a SAT model produced for a mkcnf.py instance into a packing file.

usage: decode.py out.map solver.log out.sol [kept.sol ...]
Reads the 'v' lines of the solver log, rebuilds the colour classes, appends the copies of any
kept .sol files (pre-assigned copies), writes out.sol in the verify.py format.
"""
import sys
import json


def main():
    mp = json.load(open(sys.argv[1]))
    true = set()
    status = None
    for line in open(sys.argv[2]):
        if line.startswith("s "):
            status = line.strip()
        elif line.startswith("v "):
            for tok in line.split()[1:]:
                x = int(tok)
                if x > 0:
                    true.add(x)
    if status != "s SATISFIABLE":
        print("status:", status)
        sys.exit(1)
    copies = []
    for c in range(mp["ncol"]):
        es = [e for i, e in enumerate(mp["edges"]) if mp["var"][c][i] in true]
        copies.append(es)
    for fn in sys.argv[4:]:
        lines = [l for l in open(fn).read().splitlines() if l.strip() and not l.startswith("#")]
        for l in lines[1:1 + int(lines[0])]:
            nums = list(map(int, l.split()))
            copies.append([[nums[2 * i], nums[2 * i + 1]] for i in range(len(nums) // 2)])
    with open(sys.argv[3], "w") as f:
        f.write("%d\n" % len(copies))
        for es in copies:
            f.write(" ".join("%d %d" % (u, v) for u, v in es) + "\n")
    print("wrote %s with %d copies, sizes %s" % (sys.argv[3], len(copies), [len(c) for c in copies]))


if __name__ == "__main__":
    main()
