#!/usr/bin/env python3
"""Hoffman-Singleton graph utilities (pure Python, exact).

Robertson construction, srg(50,7,0,1) check, automorphism extension by
backtracking, and export of the graph in "Z_7 coordinates" relative to an
automorphism alpha of order 7 (vertex 7*r+x -> 7*r+(x+1)%7, vertex 49 fixed).
"""
import sys


def robertson():
    n = 50
    adj = [set() for _ in range(n)]

    def add(a, b):
        adj[a].add(b)
        adj[b].add(a)

    for i in range(5):
        for x in range(5):
            add(5 * i + x, 5 * i + (x + 1) % 5)
    for j in range(5):
        for y in range(5):
            add(25 + 5 * j + y, 25 + 5 * j + (y + 2) % 5)
    for i in range(5):
        for j in range(5):
            for x in range(5):
                add(5 * i + x, 25 + 5 * j + (x + i * j) % 5)
    return adj


def is_srg_50_7_0_1(adj):
    """True iff adj is a simple 7-regular graph on 50 vertices with
    lambda=0 and mu=1 (hence girth 5, hence the Hoffman-Singleton graph)."""
    n = len(adj)
    if n != 50:
        return False
    for v in range(n):
        if len(adj[v]) != 7 or v in adj[v]:
            return False
        for w in adj[v]:
            if v not in adj[w]:
                return False
    for u in range(n):
        for v in range(u + 1, n):
            c = len(adj[u] & adj[v])
            if v in adj[u]:
                if c != 0:
                    return False
            elif c != 1:
                return False
    return True


def extend(adj_src, adj_dst, init):
    """Extend the partial map init (dict) to an isomorphism adj_src -> adj_dst
    by backtracking; returns list img or None."""
    n = len(adj_src)
    img = [-1] * n
    used = [False] * n
    for v, w in init.items():
        if used[w]:
            return None
        img[v] = w
        used[w] = True
    assigned = list(init)
    for a in assigned:
        for b in assigned:
            if a < b and ((b in adj_src[a]) != (img[b] in adj_dst[img[a]])):
                return None
    order = []
    seen = set(assigned)
    frontier = list(assigned)
    while frontier:
        nf = []
        for u in frontier:
            for w in sorted(adj_src[u]):
                if w not in seen:
                    seen.add(w)
                    order.append((w, u))
                    nf.append(w)
        frontier = nf
    if len(seen) != n:
        return None
    done = list(assigned)
    sys.setrecursionlimit(10000)

    def rec(k):
        if k == len(order):
            return True
        w, u = order[k]
        for c in sorted(adj_dst[img[u]]):
            if used[c]:
                continue
            ok = True
            for x in done:
                if (x in adj_src[w]) != (img[x] in adj_dst[c]):
                    ok = False
                    break
            if ok:
                img[w] = c
                used[c] = True
                done.append(w)
                if rec(k + 1):
                    return True
                done.pop()
                used[c] = False
                img[w] = -1
        return False

    return img if rec(0) else None


def find_isomorphism(adj_src, adj_dst):
    """Any isomorphism adj_src -> adj_dst (both HoSi): map vertex 0 and its
    neighbours in some order, then extend."""
    import itertools
    v0 = 0
    nb = sorted(adj_src[v0])
    for w0 in range(len(adj_dst)):
        nbw = sorted(adj_dst[w0])
        # Aut is transitive on (vertex, ordered neighbourhood) up to S_7, so the
        # identity ordering works whenever adj_dst is a HoSi graph; fall back
        # to other orderings otherwise.
        for perm in itertools.islice(itertools.permutations(nbw), 5040):
            init = {v0: w0}
            for a, b in zip(nb, perm):
                init[a] = b
            img = extend(adj_src, adj_dst, init)
            if img is not None:
                return img
            break
    return None


def is_aut(adj, p):
    n = len(adj)
    if sorted(p) != list(range(n)):
        return False
    for u in range(n):
        for v in adj[u]:
            if p[v] not in adj[p[u]]:
                return False
    return True


def perm_order(p):
    n = len(p)
    q = list(range(n))
    k = 0
    while True:
        q = [p[x] for x in q]
        k += 1
        if q == list(range(n)):
            return k


def z7_data():
    """Return (adj_new, alpha_new, zeta_new, relabel) in Z_7 coordinates."""
    adj = robertson()
    if not is_srg_50_7_0_1(adj):
        raise SystemExit("Robertson graph failed srg check")
    v0 = 0
    nb = sorted(adj[v0])
    init = {v0: v0}
    for i in range(7):
        init[nb[i]] = nb[(i + 1) % 7]
    alpha = extend(adj, adj, init)
    if alpha is None or not is_aut(adj, alpha) or perm_order(alpha) != 7:
        raise SystemExit("alpha construction failed")
    init = {v0: v0}
    for i in range(7):
        init[nb[i]] = nb[(3 * i) % 7]
    zeta = extend(adj, adj, init)
    if zeta is None or not is_aut(adj, zeta):
        raise SystemExit("zeta construction failed")
    # relabel
    new = [-1] * 50
    new[v0] = 49
    row = 0
    for start in [nb[0]] + list(range(50)):
        if new[start] != -1:
            continue
        v = start
        for x in range(7):
            if new[v] != -1:
                raise SystemExit("orbit clash")
            new[v] = 7 * row + x
            v = alpha[v]
        row += 1
    if row != 7 or min(new) < 0:
        raise SystemExit("relabel failed")
    adjn = [set() for _ in range(50)]
    for u in range(50):
        for v in adj[u]:
            adjn[new[u]].add(new[v])
    an = [0] * 50
    zn = [0] * 50
    for u in range(50):
        an[new[u]] = new[alpha[u]]
        zn[new[u]] = new[zeta[u]]
    for r in range(7):
        for x in range(7):
            if an[7 * r + x] != 7 * r + (x + 1) % 7:
                raise SystemExit("alpha not in normal form")
    if an[49] != 49:
        raise SystemExit("alpha does not fix 49")
    return adjn, an, zn, new


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    adjn, an, zn, new = z7_data()
    if not is_srg_50_7_0_1(adjn):
        raise SystemExit("relabelled graph failed srg check")
    if not is_aut(adjn, an) or not is_aut(adjn, zn):
        raise SystemExit("alpha/zeta not automorphisms after relabel")
    with open(out + "/hosi_z7.edges", "w") as f:
        for u in range(50):
            for v in sorted(adjn[u]):
                if u < v:
                    f.write("%d %d\n" % (u, v))
    with open(out + "/zeta_z7.perm", "w") as f:
        f.write(" ".join(map(str, zn)) + "\n")
    adj = robertson()
    with open(out + "/hosi_rob.edges", "w") as f:
        for u in range(50):
            for v in sorted(adj[u]):
                if u < v:
                    f.write("%d %d\n" % (u, v))
    print("ok: order(zeta)=%d, zeta fixed pts=%d" % (perm_order(zn), sum(1 for i in range(50) if zn[i] == i)))
