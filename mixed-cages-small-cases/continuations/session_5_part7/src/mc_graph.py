#!/usr/bin/env python3
"""
mc_graph.py -- audit verifier and canonical form for mixed graphs
(independent of the audited bundle's verifier.py / canon.py).

Graph format: dict with "n", "edges" (list of unordered pairs), "arcs" (list of
ordered pairs u -> v).
"""
import json, sys


def relation(G):
    """R[u][v]: 0 none, 1 edge, 2 arc u->v, 3 arc v->u.  Raises on violations of
    'no loops, at most one edge or arc per pair'."""
    n = G["n"]
    R = [[0] * n for _ in range(n)]
    for u, v in G["edges"]:
        if u == v:
            raise ValueError("loop edge %d" % u)
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("vertex out of range")
        if R[u][v] or R[v][u]:
            raise ValueError("pair %d,%d used twice" % (u, v))
        R[u][v] = R[v][u] = 1
    for u, v in G["arcs"]:
        if u == v:
            raise ValueError("loop arc %d" % u)
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("vertex out of range")
        if R[u][v] or R[v][u]:
            raise ValueError("pair %d,%d used twice" % (u, v))
        R[u][v] = 2
        R[v][u] = 3
    return R


def girth(R, limit=12):
    """length of a shortest cycle (>=3) following edges either way and arcs
    forward; None if there is none of length <= limit."""
    n = len(R)
    step = [[v for v in range(n) if R[u][v] in (1, 2)] for u in range(n)]
    best = [None]

    def dfs(start, path, on):
        t = len(path)
        if best[0] is not None and t >= best[0]:
            return
        u = path[-1]
        for v in step[u]:
            if v == start:
                if t >= 3:
                    if best[0] is None or t < best[0]:
                        best[0] = t
            elif v > start and not on[v] and t < limit:
                on[v] = True
                path.append(v)
                dfs(start, path, on)
                path.pop()
                on[v] = False

    for s in range(n):
        on = [False] * n
        on[s] = True
        dfs(s, [s], on)
    return best[0]


def check(G, r, z, g):
    """returns (ok, message)."""
    try:
        R = relation(G)
    except ValueError as ex:
        return False, str(ex)
    n = G["n"]
    for u in range(n):
        d = [0, 0, 0, 0]
        for v in range(n):
            d[R[u][v]] += 1
        if (d[1], d[2], d[3]) != (r, z, z):
            return False, "vertex %d has degrees %s" % (u, (d[1], d[2], d[3]))
    gi = girth(R, limit=max(g, 3))
    if gi != g:
        return False, "girth %s, expected %d" % (gi, g)
    return True, "ok: n=%d, (%d,%d)-regular, girth %d" % (n, r, z, g)


# ------------------------------------------------------------------ canonical form
def _refine(R, col):
    n = len(R)
    while True:
        sig = [(col[v], tuple(sorted((R[v][w], col[w]) for w in range(n) if w != v)))
               for v in range(n)]
        ids = {s: i for i, s in enumerate(sorted(set(sig)))}
        new = [ids[s] for s in sig]
        if len(ids) == len(set(col)):
            return new
        col = new


def canon(G_or_R):
    """canonical string of the mixed graph: minimum, over all leaves of an
    individualisation-refinement tree (target cell = first smallest non-singleton
    cell, an isomorphism-invariant choice), of the relabelled relation matrix."""
    R = relation(G_or_R) if isinstance(G_or_R, dict) else G_or_R
    n = len(R)
    best = [None]

    def rec(col):
        col = _refine(R, col)
        cells = {}
        for v, c in enumerate(col):
            cells.setdefault(c, []).append(v)
        target = None
        for c in sorted(cells):
            if len(cells[c]) > 1 and (target is None or len(cells[c]) < len(cells[target])):
                target = c
        if target is None:
            pos = [0] * n
            for v, c in enumerate(col):
                pos[c] = v
            s = "".join(str(R[pos[i]][pos[j]]) for i in range(n) for j in range(n))
            if best[0] is None or s < best[0]:
                best[0] = s
            return
        for v in cells[target]:
            # individualise v: v keeps the colour, the rest of the cell moves up
            new = [2 * c + (1 if (c == target and w != v) else 0) for w, c in enumerate(col)]
            rec(new)

    rec([0] * n)
    return best[0]


def reverse(G):
    return {"n": G["n"], "edges": [list(e) for e in G["edges"]],
            "arcs": [[v, u] for u, v in G["arcs"]]}


def from_model(mapping, true_vars):
    """mapping: the JSON map written by mc_encoder; true_vars: set of true variables"""
    edges = [[u, v] for u, v, x in mapping["E"] if x in true_vars]
    arcs = [[u, v] for u, v, x in mapping["A"] if x in true_vars]
    return {"n": mapping["n"], "edges": edges, "arcs": arcs}


if __name__ == "__main__":
    G = json.load(open(sys.argv[1]))
    r, z, g = map(int, sys.argv[2:5])
    print(check(G, r, z, g))
