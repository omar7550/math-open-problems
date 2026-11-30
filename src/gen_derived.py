#!/usr/bin/env python3
"""All 2-(9,3,2) designs (24 triples on 9 points, every pair in exactly two triples, repeated triples allowed)
up to isomorphism.  These are the possible derived designs of a symmetric 2-(25,9,3) design at a block.

Method: the eight triples through point 0 are {0,a,b} with {a,b} running over the edges of a 2-regular
multigraph on the other eight points (a union of cycles; a 2-cycle is a double edge).  Up to relabelling there
are seven such multigraphs (cycle types 8, 6+2, 5+3, 4+4, 4+2+2, 3+3+2, 2+2+2+2).  For each, all completions by
16 triples on the eight points are found by backtracking (always cover the first deficient pair), and the
completed designs are reduced to isomorphism classes with nauty (labelg) on the point-block incidence graph.

usage: gen_derived.py OUT.jsonl     (needs labelg on PATH)
"""
import hashlib
import json
import subprocess
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from canon import g6  # noqa: E402

TYPES = [[8], [6, 2], [5, 3], [4, 4], [4, 2, 2], [3, 3, 2], [2, 2, 2, 2]]


def link_edges(t):
    edges, start = [], 1
    for L in t:
        vs = list(range(start, start + L))
        start += L
        if L == 2:
            edges += [(vs[0], vs[1]), (vs[0], vs[1])]
        else:
            edges += [tuple(sorted((vs[x], vs[(x + 1) % L]))) for x in range(L)]
    return edges


def completions(edges):
    need = {(a, b): 2 for a in range(1, 9) for b in range(a + 1, 9)}
    for e in edges:
        need[e] -= 1
    out = []
    cur = []

    def rec(last):
        first = None
        for a in range(1, 9):
            for b in range(a + 1, 9):
                if need[a, b] > 0:
                    first = (a, b)
                    break
            if first:
                break
        if first is None:
            out.append(list(cur))
            return
        a, b = first
        cmin = b + 1
        if last is not None and last[0] == a and last[1] == b:
            cmin = last[2]
        for c in range(cmin, 9):
            if need[a, c] > 0 and need[b, c] > 0:
                need[a, b] -= 1
                need[a, c] -= 1
                need[b, c] -= 1
                cur.append((a, b, c))
                rec((a, b, c))
                cur.pop()
                need[a, b] += 1
                need[a, c] += 1
                need[b, c] += 1

    rec(None)
    return out


def main():
    designs = []
    for t in TYPES:
        edges = link_edges(t)
        comp = completions(edges)
        print("link type", t, "completions:", len(comp), flush=True)
        for c in comp:
            designs.append(sorted([(0, a, b) for a, b in edges] + c))
    lines = []
    for blocks in designs:
        cover = {}
        for bl in blocks:
            for x in range(3):
                for y in range(x + 1, 3):
                    cover[bl[x], bl[y]] = cover.get((bl[x], bl[y]), 0) + 1
        if len(blocks) != 24 or len(cover) != 36 or any(z != 2 for z in cover.values()):
            raise SystemExit("not a 2-(9,3,2) design")
        edges = [(p, 9 + t) for t, bl in enumerate(blocks) for p in bl]
        lines.append(g6(33, edges))
    p = subprocess.run(["labelg", "-q"], input="\n".join(lines) + "\n", capture_output=True, text=True)
    canon = [hashlib.sha1(l.strip().encode()).hexdigest() for l in p.stdout.splitlines() if l.strip()]
    if len(canon) != len(designs):
        raise SystemExit("labelg failed")
    seen = {}
    for blocks, h in zip(designs, canon):
        seen.setdefault(h, blocks)
    with open(sys.argv[1], "w") as out:
        for t, (h, blocks) in enumerate(sorted(seen.items(), key=lambda kv: kv[1])):
            rep = sum(1 for x in range(24) for y in range(x + 1, 24) if blocks[x] == blocks[y])
            out.write(json.dumps({"name": "t932_%02d" % (t + 1), "blocks": blocks, "repeated_pairs": rep, "canon": h}) + "\n")
    print("labelled completions:", len(designs), "isomorphism classes of 2-(9,3,2) designs:", len(seen))


if __name__ == "__main__":
    main()
