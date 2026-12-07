#!/usr/bin/env python3
"""
build_ub_graphs.py -- question D: the upper-bound graphs of the five values, built from the
published constructions and verified from the definition.

  (5,8,4) on 40   arXiv:2009.13709, Theorem "upper_bound": g copies H_0..H_{g-1} of an (r,g)-cage H
                  on n_0(r,g) vertices, and z' of the n_0 arc 1-factors from V(H_i) to V(H_{i+1});
                  here H = K_{5,5} (the (5,4)-cage, n_0 = 10), g = 4, z' = 8 <= 10.
  (6,7,4) on 40   Jajcayova-Jajcay, Art Discrete Appl. Math. 8 (2025) #P3.03, Theorem 3.3:
                  K_{r+2z,r+2z}, r edge-disjoint perfect matchings stay undirected, the remaining
                  2z-regular bipartite graph is oriented along closed Eulerian trails.
  (1,5,6) on 30   arXiv:2610.14110v1, Definition 4.1 and Theorem 4.2: the circulant
  (1,3,8) on 28   M(z,g) on N = 2m vertices with arc jumps 1..ceil(z/2), m+1..m+floor(z/2) and
                  the antipodal jump m as an edge; N = (z+1)(g-1) for odd z.
  (2,7,4) on 28   the certificate <main part>/certs/cayley_2_7_4_n28.json, and the same graph
                  rebuilt as four copies of C_7 with all arcs between consecutive copies.

Every graph is checked twice:
  * mc_graph.check (the verifier of the first audit, passed with --mc-graph), and
  * the routine own_check below, written for this audit: degrees by counting, girth as the
    minimum over all steps u -> v of 1 + (length of a shortest path v -> u that avoids the pair
    {u,v}), by breadth-first search.  It shares no code with mc_graph.py.
Graphs are written to --out-dir as JSON ({"n", "edges", "arcs"}), with a SHA-256 in the summary.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import sys
from collections import deque


# ------------------------------------------------------------------ own verifier
def own_check(G, r, z, g):
    n = G["n"]
    seen = set()
    und = [set() for _ in range(n)]
    out = [set() for _ in range(n)]
    inn = [set() for _ in range(n)]
    for u, v in G["edges"]:
        assert u != v and 0 <= u < n and 0 <= v < n, "bad edge"
        key = (min(u, v), max(u, v))
        assert key not in seen, "pair used twice %s" % (key,)
        seen.add(key)
        und[u].add(v)
        und[v].add(u)
    for u, v in G["arcs"]:
        assert u != v and 0 <= u < n and 0 <= v < n, "bad arc"
        key = (min(u, v), max(u, v))
        assert key not in seen, "pair used twice %s" % (key,)
        seen.add(key)
        out[u].add(v)
        inn[v].add(u)
    degs = sorted(set((len(und[u]), len(out[u]), len(inn[u])) for u in range(n)))
    step = [sorted(und[u] | out[u]) for u in range(n)]
    best = None
    witness = None
    for u in range(n):
        for v in step[u]:
            # shortest path v -> u avoiding the pair {u, v}
            dist = {v: 0}
            par = {v: None}
            q = deque([v])
            found = None
            while q and found is None:
                x = q.popleft()
                if best is not None and dist[x] + 2 > best:
                    break
                for y in step[x]:
                    if (x == v and y == u) or (x == u and y == v):
                        continue
                    if y not in dist:
                        dist[y] = dist[x] + 1
                        par[y] = x
                        if y == u:
                            found = dist[y]
                            break
                        q.append(y)
            if found is not None and (best is None or found + 1 < best):
                best = found + 1
                cyc = [u]
                x = par[u]
                while x is not None:
                    cyc.append(x)
                    x = par[x]
                witness = list(reversed(cyc))
    ok = (degs == [(r, z, z)] and best == g)
    return ok, {"n": n, "degree_triples": degs, "girth": best, "shortest_cycle": witness,
                "edges": len(G["edges"]), "arcs": len(G["arcs"])}


# ------------------------------------------------------------------ constructions
def lex_copies(H_n, H_edges, g, zprime):
    """arXiv:2009.13709: vertex j of copy i is i*H_n + j; arc 1-factor A_k: j_i -> (j+k)_{i+1}."""
    edges = [[i * H_n + a, i * H_n + b] for i in range(g) for a, b in H_edges]
    arcs = [[i * H_n + j, ((i + 1) % g) * H_n + (j + k) % H_n]
            for i in range(g) for j in range(H_n) for k in range(zprime)]
    return {"n": g * H_n, "edges": edges, "arcs": arcs}


def k55():
    return 10, [[a, 5 + b] for a in range(5) for b in range(5)]


def jj25_thm33(r, z):
    """K_{m,m}, m = r + 2z: x_i = i, y_j = m + j.  Matchings M_k = {x_i y_{i+k}}, k = 0..r-1, stay
    undirected.  The rest (x_i y_{i+k}, k = r..m-1) is 2z-regular; each component is oriented
    along a closed Eulerian trail (Hierholzer)."""
    m = r + 2 * z
    edges = [[i, m + (i + k) % m] for k in range(r) for i in range(m)]
    adj = {v: [] for v in range(2 * m)}
    eid = 0
    ends = {}
    for k in range(r, m):
        for i in range(m):
            u, v = i, m + (i + k) % m
            ends[eid] = (u, v)
            adj[u].append(eid)
            adj[v].append(eid)
            eid += 1
    used = [False] * eid
    ptr = {v: 0 for v in adj}
    arcs = []
    comps = 0
    for s in range(2 * m):
        if ptr[s] >= len(adj[s]) or all(used[e] for e in adj[s]):
            continue
        comps += 1
        stack = [s]
        trail = []
        while stack:
            x = stack[-1]
            while ptr[x] < len(adj[x]) and used[adj[x][ptr[x]]]:
                ptr[x] += 1
            if ptr[x] == len(adj[x]):
                trail.append(stack.pop())
            else:
                e = adj[x][ptr[x]]
                used[e] = True
                a, b = ends[e]
                stack.append(b if x == a else a)
        assert trail[0] == trail[-1]
        for a, b in zip(trail, trail[1:]):
            arcs.append([a, b])
    assert all(used) and len(arcs) == eid
    return {"n": 2 * m, "edges": edges, "arcs": arcs}, comps


def dp_thm22(r, z):
    """Theorem 2.2 of arXiv:2610.14110v1 (proof text): m = r + 2z, vertices x_i = i, y_i = m + i (i in Z_m),
    N(x_i) = {y_{i+a}: 0 <= a < r}, N^+(x_i) = {y_{i+a}: r <= a < r+z}, N^-(x_i) = {y_{i+a}: r+z <= a < r+2z}."""
    m = r + 2 * z
    edges = [[i, m + (i + a) % m] for i in range(m) for a in range(r)]
    arcs = [[i, m + (i + a) % m] for i in range(m) for a in range(r, r + z)]
    arcs += [[m + (i + a) % m, i] for i in range(m) for a in range(r + z, r + 2 * z)]
    return {"n": 2 * m, "edges": edges, "arcs": arcs}


def M_circulant(z, g):
    """Definition 4.1 of arXiv:2610.14110v1."""
    N = z * (g - 1) + 2 if z % 2 == 0 else (z + 1) * (g - 1)
    assert N % 2 == 0
    m = N // 2
    small = list(range(1, (z + 1) // 2 + 1))            # 1 .. ceil(z/2)
    big = [m + t for t in range(1, z // 2 + 1)]          # m+1 .. m+floor(z/2)
    jumps = small + big
    assert len(jumps) == z
    edges = [[u, u + m] for u in range(m)]
    arcs = [[u, (u + j) % N] for u in range(N) for j in jumps]
    return {"n": N, "edges": edges, "arcs": arcs}, {"N": N, "m": m, "arc_jumps": jumps, "edge_jump": m}


def dump(G, path):
    G2 = {"n": G["n"], "edges": sorted(sorted(e) for e in G["edges"]), "arcs": sorted(list(a) for a in G["arcs"])}
    data = json.dumps(G2, separators=(",", ":")).encode()
    open(path, "wb").write(data + b"\n")
    return hashlib.sha256(data + b"\n").hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mc-graph", required=True)
    ap.add_argument("--cert-274", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--summary", required=True)
    a = ap.parse_args()
    spec = importlib.util.spec_from_file_location("mc_graph", a.mc_graph)
    mc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mc)
    os.makedirs(a.out_dir, exist_ok=True)
    rows = []

    def record(name, G, r, z, g, source, extra=None):
        ok1, msg = mc.check(G, r, z, g)
        ok2, info = own_check(G, r, z, g)
        sha = dump(G, os.path.join(a.out_dir, name + ".json"))
        row = {"graph": name, "params": [r, z, g], "order": G["n"], "source": source,
               "mc_graph_check": [ok1, msg], "own_check": [ok2, info], "sha256": sha}
        if extra:
            row.update(extra)
        rows.append(row)
        print(name, ok1, msg, "| own:", ok2, info["degree_triples"], "girth", info["girth"], info["shortest_cycle"])
        return ok1 and ok2

    allok = True
    # (5,8,4) on 40
    hn, he = k55()
    G = lex_copies(hn, he, 4, 8)
    allok &= record("ub_5_8_4_n40_adg22", G, 5, 8, 4,
                    "arXiv:2009.13709 Theorem 'upper_bound': 4 copies of K_{5,5}, 8 of the 10 arc 1-factors j_i -> (j+k)_{i+1}, k = 0..7")
    # the same theorem for every admissible z' (1..10), as a check of the hypothesis range
    rng = {}
    for zp in range(1, 11):
        ok2, info = own_check(lex_copies(hn, he, 4, zp), 5, zp, 4)
        rng[zp] = ok2
    rows[-1]["same_construction_all_zprime_1_to_10_own_check"] = rng
    allok &= all(rng.values())

    # (6,7,4) on 40
    G, comps = jj25_thm33(6, 7)
    allok &= record("ub_6_7_4_n40_jj25", G, 6, 7, 4,
                    "Jajcayova-Jajcay 2025, Theorem 3.3: K_{20,20}, matchings x_i y_{i+k} (k = 0..5) undirected, the 14-regular rest oriented along a closed Eulerian trail",
                    {"components_of_2z_factor": comps})

    G = dp_thm22(6, 7)
    allok &= record("ub_6_7_4_n40_dp_thm22", G, 6, 7, 4,
                    "arXiv:2610.14110v1, Theorem 2.2 (the same bound with an explicit rule): x_i ~ y_{i+a} (a = 0..5), x_i -> y_{i+a} (a = 6..12), y_{i+a} -> x_i (a = 13..19), indices mod 20")
    # (11,6,4) on 46: the upper bound of the value stated by Theorem 6.3 (both constructions)
    G, comps = jj25_thm33(11, 6)
    allok &= record("ub_11_6_4_n46_jj25", G, 11, 6, 4,
                    "Jajcayova-Jajcay 2025, Theorem 3.3 with r = 11, z = 6 (K_{23,23})", {"components_of_2z_factor": comps})
    G = dp_thm22(11, 6)
    allok &= record("ub_11_6_4_n46_dp_thm22", G, 11, 6, 4, "arXiv:2610.14110v1, Theorem 2.2 with r = 11, z = 6")

    # (1,5,6) on 30 and (1,3,8) on 28
    for z, g in ((5, 6), (3, 8)):
        G, par = M_circulant(z, g)
        allok &= record("ub_1_%d_%d_n%d_M" % (z, g, G["n"]), G, 1, z, g,
                        "arXiv:2610.14110v1 Definition 4.1 / Theorem 4.2: circulant M(%d,%d)" % (z, g), par)

    # (2,7,4): the certificate as it stands, and rebuilt
    C = json.load(open(a.cert_274))
    cert = {"n": C["n"], "edges": C["edges"], "arcs": C["arcs"]}
    allok &= record("cert_2_7_4_n28_as_filed", cert, 2, 7, 4,
                    "certificate cayley_2_7_4_n28.json of the first tranche (circulant Z_28, edges +-8, arcs 1 mod 4)",
                    {"cert_file_sha256": hashlib.sha256(open(a.cert_274, "rb").read()).hexdigest()})
    c7 = [[j, (j + 1) % 7] for j in range(7)]
    G = lex_copies(7, c7, 4, 7)
    allok &= record("ub_2_7_4_n28_C4_C7", G, 2, 7, 4,
                    "four copies of C_7 with all 49 arcs between consecutive copies (the construction of arXiv:2009.13709 / Ann. Comb. 2025 Section 2 with a 7-cycle in place of an (r,4)-graph)")
    # explicit isomorphism certificate -> rebuilt graph: x in Z_28 |-> copy x mod 4, position (x * 8^{-1}) mod 7
    # (edges of the certificate are +-8; 8 = 1 mod 7; x mod 7 moves by +-1 along an edge)
    f = {x: (x % 4) * 7 + (x % 7) for x in range(28)}
    ce = set(frozenset((f[u], f[v])) for u, v in cert["edges"])
    ca = set((f[u], f[v]) for u, v in cert["arcs"])
    ge = set(frozenset(e) for e in G["edges"])
    ga = set(tuple(x) for x in G["arcs"])
    iso = (ce == ge and ca == ga and len(set(f.values())) == 28)
    rows[-1]["certificate_is_this_graph_under_x_to_(x mod 4, x mod 7)"] = iso
    print("certificate isomorphic to C4[C7] by x -> (x mod 4, x mod 7):", iso)
    allok &= iso

    json.dump({"all_ok": bool(allok), "graphs": rows}, open(a.summary, "w"), indent=1)
    print("ALL OK" if allok else "FAILURE")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
