#!/usr/bin/env python3
"""CNF encoders for m-fold covers of a symmetric 2-(v,k,lam) design whose incidence graph
has no 4-cycle (for lam = m these are exactly the elliptic semiplanes with classes of
size m and this class quotient).

Cover: points (i,a), blocks (c,x), a,x in Z_m; (i,a) ~ (c,x) iff i in c and p_ic(a) = x,
with a permutation p_ic of {0..m-1} on every incidence (i,c).
Condition: for points i != j and all a,b at most one common block c has p_ic(a) = p_jc(b).
Dual condition (equivalent, added as redundant clauses): for blocks c != d and all x,y at
most one common point i has p_ic^-1(x) = p_id^-1(y).

Encoders
  encode_zm   regular lift, p_ic = translation by g_ic in Z_m (one-hot g)
  encode_sm   general permutation voltages (m x m permutation matrix per incidence),
              optionally with prescribed parity of every voltage
  encode_sign the parity quotient: a +-1 signing s of the incidences such that for every
              pair of points (and of blocks) the number of common blocks (points) with
              s_ic s_jc = -1 lies in the set W(m) realised by sharply transitive sets
Gauge: voltages are the identity on a BFS spanning tree of the incidence graph rooted at
point 0; one further voltage is put in a conjugacy-class normal form.
"""
import itertools
import json
import os
import subprocess
import sys


class CNF:
    def __init__(self):
        self.nv = 0
        self.cl = []

    def var(self):
        self.nv += 1
        return self.nv

    def add(self, *lits):
        self.cl.append(lits)

    def eo(self, lits):
        self.cl.append(tuple(lits))
        self.amo(lits)

    def amo(self, lits):
        for a in range(len(lits)):
            for b in range(a + 1, len(lits)):
                self.cl.append((-lits[a], -lits[b]))

    def write(self, path):
        with open(path, "w") as f:
            f.write("p cnf %d %d\n" % (self.nv, len(self.cl)))
            f.write("".join(" ".join(map(str, c)) + " 0\n" for c in self.cl))


def to_matrix(rows):
    return [[int(ch) for ch in r] for r in rows]


def check_design(M, k, lam):
    v = len(M)
    if any(len(r) != v or sum(r) != k for r in M):
        return False
    if any(sum(M[i][c] for i in range(v)) != k for c in range(v)):
        return False
    for i in range(v):
        for j in range(i + 1, v):
            if sum(x * y for x, y in zip(M[i], M[j])) != lam:
                return False
    return True


def tree_edges(M):
    """BFS spanning tree of the incidence graph from point 0. Returns list of (i,c)."""
    v = len(M)
    seenp, seenb = {0}, set()
    queue = [("p", 0)]
    tree = []
    while queue:
        kind, u = queue.pop(0)
        if kind == "p":
            for c in range(v):
                if M[u][c] and c not in seenb:
                    seenb.add(c)
                    tree.append((u, c))
                    queue.append(("b", c))
        else:
            for i in range(v):
                if M[i][u] and i not in seenp:
                    seenp.add(i)
                    tree.append((i, u))
                    queue.append(("p", i))
    assert len(tree) == 2 * v - 1
    return tree


def perm_sign(p):
    s, seen = 0, [False] * len(p)
    for a in range(len(p)):
        if not seen[a]:
            l, b = 0, a
            while not seen[b]:
                seen[b] = True
                b = p[b]
                l += 1
            s ^= (l - 1) & 1
    return s  # 0 even, 1 odd


def cycle_type(p):
    seen, ct = [False] * len(p), []
    for a in range(len(p)):
        if not seen[a]:
            l, b = 0, a
            while not seen[b]:
                seen[b] = True
                b = p[b]
                l += 1
            ct.append(l)
    return tuple(sorted(ct))


def latin_odd_row_counts(m):
    """Set of (number of odd rows) over all Latin squares of order m with first row the
    identity (rows read as permutations)."""
    perms = list(itertools.permutations(range(m)))
    res = set()
    count = [0]

    def rec(rows):
        if len(rows) == m:
            count[0] += 1
            res.add(sum(perm_sign(r) for r in rows))
            return
        for p in perms:
            if all(all(p[a] != r[a] for a in range(m)) for r in rows):
                # canonical order of the remaining rows: by image of 0
                if p[0] == len(rows):
                    rec(rows + [p])

    rec([tuple(range(m))])
    return res, count[0]


def sign_weights(m):
    N, _ = latin_odd_row_counts(m)
    return sorted(set(N) | {m - w for w in N})


def star_edge(M, T):
    """An incidence (j,c) with c through point 0, j != 0, not in the tree: its voltage is
    a derangement (pair (0,j), tree block of j)."""
    v = len(M)
    Ts = set(T)
    for j in range(1, v):
        for c in range(v):
            if M[0][c] and M[j][c] and (j, c) not in Ts:
                return (j, c)
    raise AssertionError


def encode_zm(M, m, dual=True, symbreak=True):
    v = len(M)
    cnf = CNF()
    inc = [(i, c) for i in range(v) for c in range(v) if M[i][c]]
    G = {e: [cnf.var() for _ in range(m)] for e in inc}
    for e in inc:
        cnf.eo(G[e])
    T = tree_edges(M)
    for e in T:
        cnf.add(G[e][0])
    if symbreak and m in (2, 3, 5, 7, 11, 13):
        e = star_edge(M, T)
        cnf.add(G[e][1 % m])

    def pair(ga_list, gb_list):
        n = len(ga_list)
        D = [[cnf.var() for _ in range(m)] for _ in range(n)]
        for t in range(n):
            A, B = ga_list[t], gb_list[t]
            for x in range(m):
                for y in range(m):
                    cnf.add(-A[x], -B[y], D[t][(x - y) % m])
            for d in range(m):
                for x in range(m):
                    cnf.add(-D[t][d], -A[x], B[(x - d) % m])
                    cnf.add(-D[t][d], -B[x], A[(x + d) % m])
            cnf.eo(D[t])
        for d in range(m):
            col = [D[t][d] for t in range(n)]
            if n == m:
                cnf.eo(col)
            else:
                cnf.amo(col)

    for i in range(v):
        for j in range(i + 1, v):
            com = [c for c in range(v) if M[i][c] and M[j][c]]
            pair([G[(i, c)] for c in com], [G[(j, c)] for c in com])
    if dual:
        for c in range(v):
            for d in range(c + 1, v):
                com = [i for i in range(v) if M[i][c] and M[i][d]]
                pair([G[(i, c)] for i in com], [G[(i, d)] for i in com])
    return cnf, {"kind": "zm", "m": m, "G": G, "inc": inc}


def encode_sm(M, m, dual=True, parity=None, symbreak=True, pairs=None):
    """parity: None (free), "even" (all voltages even), or dict incidence -> 0/1.
    pairs: optional list of point pairs to constrain (relaxation); None = all."""
    v = len(M)
    cnf = CNF()
    inc = [(i, c) for i in range(v) for c in range(v) if M[i][c]]
    P = {e: [[cnf.var() for _ in range(m)] for _ in range(m)] for e in inc}
    for e in inc:
        for a in range(m):
            cnf.eo(P[e][a])
        for x in range(m):
            cnf.eo([P[e][a][x] for a in range(m)])
    T = tree_edges(M)
    Ts = set(T)
    for e in T:
        for a in range(m):
            cnf.add(P[e][a][a])
    perms = list(itertools.permutations(range(m)))

    def par(e):
        if parity is None:
            return None
        if parity == "even":
            return 0
        return parity[e]

    if parity is not None:
        for e in inc:
            if e in Ts:
                assert par(e) == 0
                continue
            want = par(e)
            for p in perms:
                if perm_sign(p) != want:
                    for r in range(m):
                        cnf.add(*[-P[e][a][p[a]] for a in range(m) if a != r])
    if symbreak:
        e = star_edge(M, T)
        reps = {}
        for p in perms:
            if all(p[a] != a for a in range(m)):
                if par(e) is not None and perm_sign(p) != par(e):
                    continue
                reps.setdefault(cycle_type(p), p)
        R = set(reps.values())
        if not R:
            cnf.add()  # no derangement of the required parity: contradiction
        else:
            supp = {(a, p[a]) for p in R for a in range(m)}
            for a in range(m):
                for x in range(m):
                    if (a, x) not in supp:
                        cnf.add(-P[e][a][x])
            for p in perms:
                if p not in R and all((a, p[a]) in supp for a in range(m)):
                    cnf.add(*[-P[e][a][p[a]] for a in range(m)])

    def latin(Y, n):
        for a in range(m):
            for b in range(m):
                if n == m:
                    cnf.eo(Y[a][b])
                else:
                    cnf.amo(Y[a][b])
        for t in range(n):
            for a in range(m):
                cnf.eo([Y[a][b][t] for b in range(m)])
            for b in range(m):
                cnf.eo([Y[a][b][t] for a in range(m)])

    plist = pairs if pairs is not None else [(i, j) for i in range(v) for j in range(i + 1, v)]
    for (i, j) in plist:
        com = [c for c in range(v) if M[i][c] and M[j][c]]
        n = len(com)
        Y = [[[cnf.var() for _ in range(n)] for _ in range(m)] for _ in range(m)]
        for t, c in enumerate(com):
            A, B = P[(i, c)], P[(j, c)]
            for a in range(m):
                for b in range(m):
                    y = Y[a][b][t]
                    for x in range(m):
                        cnf.add(-A[a][x], -B[b][x], y)
                        cnf.add(-y, -A[a][x], B[b][x])
                        cnf.add(-y, -B[b][x], A[a][x])
        latin(Y, n)
    if dual and pairs is None:
        for c in range(v):
            for d in range(c + 1, v):
                com = [i for i in range(v) if M[i][c] and M[i][d]]
                n = len(com)
                Z = [[[cnf.var() for _ in range(n)] for _ in range(m)] for _ in range(m)]
                for t, i in enumerate(com):
                    A, B = P[(i, c)], P[(i, d)]
                    for x in range(m):
                        for y in range(m):
                            z = Z[x][y][t]
                            for a in range(m):
                                cnf.add(-A[a][x], -B[a][y], z)
                                cnf.add(-z, -A[a][x], B[a][y])
                                cnf.add(-z, -B[a][y], A[a][x])
                latin(Z, n)
    return cnf, {"kind": "sm", "m": m, "P": P, "inc": inc}


def encode_sign(M, m, weights=None):
    """Parity quotient. Variable s_e true = odd voltage. Tree edges even."""
    v = len(M)
    W = set(weights if weights is not None else sign_weights(m))
    cnf = CNF()
    inc = [(i, c) for i in range(v) for c in range(v) if M[i][c]]
    S = {e: cnf.var() for e in inc}
    T = tree_edges(M)
    for e in T:
        cnf.add(-S[e])

    def pair(la, lb):
        n = len(la)
        z = []
        for t in range(n):
            x = cnf.var()
            a, b = la[t], lb[t]
            cnf.add(-x, a, b)
            cnf.add(-x, -a, -b)
            cnf.add(x, -a, b)
            cnf.add(x, a, -b)
            z.append(x)
        for bits in itertools.product((0, 1), repeat=n):
            if sum(bits) not in W:
                cnf.add(*[(-z[t] if bits[t] else z[t]) for t in range(n)])

    for i in range(v):
        for j in range(i + 1, v):
            com = [c for c in range(v) if M[i][c] and M[j][c]]
            pair([S[(i, c)] for c in com], [S[(j, c)] for c in com])
    for c in range(v):
        for d in range(c + 1, v):
            com = [i for i in range(v) if M[i][c] and M[i][d]]
            pair([S[(i, c)] for i in com], [S[(i, d)] for i in com])
    return cnf, {"kind": "sign", "S": S, "inc": inc, "tree": T}


# ---------------------------------------------------------------- solving / decoding

def run_solver(solver, cnf_path, tlim, proof=None):
    if solver == "kissat":
        cmd = ["kissat", "-q", "--time=%d" % tlim, cnf_path]
        if proof:
            cmd.append(proof)
    elif solver == "cadical":
        cmd = ["cadical", "-q", "-t", str(tlim), cnf_path]
        if proof:
            cmd.append(proof)
    else:
        raise ValueError(solver)
    p = subprocess.run(cmd, capture_output=True, text=True)
    verdict = {10: "SAT", 20: "UNSAT"}.get(p.returncode, "UNKNOWN")
    true = set()
    if verdict == "SAT":
        for line in p.stdout.splitlines():
            if line.startswith("v "):
                true.update(int(z) for z in line[2:].split() if int(z) > 0)
    return verdict, true


def decode_perms(true, info):
    m = info["m"]
    out = {}
    if info["kind"] == "zm":
        for e, gs in info["G"].items():
            g = [x for x in range(m) if gs[x] in true]
            assert len(g) == 1
            out[e] = tuple((a + g[0]) % m for a in range(m))
    else:
        for e, Pm in info["P"].items():
            p = []
            for a in range(m):
                xs = [x for x in range(m) if Pm[a][x] in true]
                assert len(xs) == 1
                p.append(xs[0])
            assert sorted(p) == list(range(m))
            out[e] = tuple(p)
    return out


def cover_edges(M, m, perms):
    """Explicit incidence graph: point (i,a) = m*i+a, block (c,x) = m*v + m*c + x."""
    v = len(M)
    edges = []
    for (i, c), p in sorted(perms.items()):
        for a in range(m):
            edges.append((m * i + a, m * v + m * c + p[a]))
    return 2 * m * v, edges


def check_cover(nv, edges, k):
    """Fresh check: k-regular, bipartite by construction halves, no two vertices with two
    common neighbours (girth >= 6), and a 6-cycle exists."""
    adj = [set() for _ in range(nv)]
    for u, w in edges:
        if u == w or w in adj[u]:
            return False, "loop or repeated edge"
        adj[u].add(w)
        adj[w].add(u)
    if any(len(a) != k for a in adj):
        return False, "not %d-regular" % k
    half = nv // 2
    if any((u < half) == (w < half) for u, w in edges):
        return False, "edge inside a half"
    for u in range(nv):
        seen = {}
        for w in adj[u]:
            for x in adj[w]:
                if x != u:
                    if x in seen:
                        return False, "4-cycle %d %d %d %d" % (u, seen[x], x, w)
                    seen[x] = w
    # girth exactly 6: BFS from vertex 0 to depth 3 finds a repeated vertex at depth 3
    u = 0
    d2 = {x for w in adj[u] for x in adj[w] if x != u}
    cnt = {}
    for x in d2:
        for y in adj[x]:
            if y not in adj[u]:
                cnt[y] = cnt.get(y, 0) + 1
    if not any(c >= 2 for c in cnt.values()):
        return False, "no 6-cycle through vertex 0"
    return True, "ok: %d vertices, %d-regular, bipartite, girth 6" % (nv, k)


def load_designs(path):
    out = []
    for line in open(path):
        line = line.strip()
        if line:
            out.append(json.loads(line))
    return out


if __name__ == "__main__":
    for m in (2, 3, 4, 5):
        N, cnt = latin_odd_row_counts(m)
        print("m=%d: Latin squares with first row identity and rows ordered by image of 0: %d; "
              "odd-row counts %s; allowed pair weights %s" % (m, cnt, sorted(N), sign_weights(m)))
