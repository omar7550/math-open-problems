#!/usr/bin/env python3
"""Independent check of Step 2: graphs M on 19 vertices with G(M) = 24I - 5J + 15M
positive semidefinite and det G(M) an Eisenstein norm.  Exact arithmetic only
(Python integers and fractions)."""
import itertools, json, sys
from fractions import Fraction

def gram(adj):
    n = len(adj)
    return [[(19 if i == j else (10 if adj[i][j] else -5)) for j in range(n)] for i in range(n)]

def is_psd(G):
    """exact: symmetric elimination with diagonal pivoting"""
    n = len(G)
    A = [[Fraction(x) for x in r] for r in G]
    idx = list(range(n))
    while idx:
        if any(A[i][i] < 0 for i in idx):
            return False
        p = max(idx, key=lambda i: A[i][i])
        if A[p][p] == 0:
            return all(A[i][j] == 0 for i in idx for j in idx)
        idx.remove(p)
        for i in idx:
            f = A[i][p] / A[p][p]
            if f:
                for j in idx:
                    A[i][j] -= f * A[p][j]
    return True

def det_int(G):
    """Bareiss fraction-free determinant"""
    n = len(G); A = [r[:] for r in G]; sign = 1; prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            for i in range(k + 1, n):
                if A[i][k]:
                    A[k], A[i] = A[i], A[k]; sign = -sign; break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[n - 1][n - 1]

def factor(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def eisenstein_norm(n):
    if n < 0: return False
    if n == 0: return True
    return all(e % 2 == 0 for p, e in factor(n).items() if p % 3 == 2)

def adj_from_edges(n, edges):
    a = [[0] * n for _ in range(n)]
    for i, j in edges: a[i][j] = a[j][i] = 1
    return a

def join_graph(r, p, q):      # K_r v (K_p u K_q)
    n = r + p + q; e = []
    R = range(r); P = range(r, r + p); Q = range(r + p, n)
    for S in (R, P, Q): e += list(itertools.combinations(S, 2))
    e += [(i, j) for i in R for j in list(P) + list(Q)]
    return adj_from_edges(n, e)

def disjoint_union(parts):
    n = sum(len(p) for p in parts); a = [[0] * n for _ in range(n)]; o = 0
    for p in parts:
        for i in range(len(p)):
            for j in range(len(p)): a[o + i][o + j] = p[i][j]
        o += len(p)
    return a

def clique(a): return adj_from_edges(a, itertools.combinations(range(a), 2))

print("== 1. the eight forbidden induced subgraphs (claimed determinants in brackets)")
forb = {
 'I5': ([[0]*5 for _ in range(5)], -331776),
 'P4': (adj_from_edges(4, [(0,1),(1,2),(2,3)]), -3429),
 'C4': (adj_from_edges(4, [(0,1),(1,2),(2,3),(3,0)]), -117504),
 'K13': (adj_from_edges(4, [(0,1),(0,2),(0,3)]), -74304),
 'J(1,2,2)': (join_graph(1,2,2), -123201),
 'J(3,1,1)': (join_graph(3,1,1), -104976),
 'J(2,2,1)': (join_graph(2,2,1), -232551),
 'J(1,4,1)': (join_graph(1,4,1), -518319),
}
ok1 = True
for name, (a, claimed) in forb.items():
    d = det_int(gram(a)); p = is_psd(gram(a))
    print(f"  {name:9s} det = {d:9d} [{claimed}]  psd = {p}")
    ok1 &= (d == claimed and not p)
print("  all eight non-PSD with the claimed determinants:", ok1)

def components(a):
    n = len(a); seen = [0]*n; comps = []
    for s in range(n):
        if seen[s]: continue
        st = [s]; seen[s] = 1; c = []
        while st:
            u = st.pop(); c.append(u)
            for v in range(n):
                if a[u][v] and not seen[v]: seen[v] = 1; st.append(v)
        comps.append(c)
    return comps

def in_class(a):
    """every component a clique or one of P3, K4-e, paw, K4+pendant; alpha <= 4"""
    alpha = 0
    for c in components(a):
        k = len(c); m = sum(a[u][v] for u in c for v in c) // 2
        deg = sorted(sum(a[u][v] for v in c) for u in c)
        if m == k*(k-1)//2: alpha += 1
        elif (k, m) == (3, 2) or (k, m) == (4, 5) or (k, deg) == (4, [1,2,2,3]) or (k, deg) == (5, [1,3,3,3,4]): alpha += 2
        else: return False
    return alpha <= 4

print("== 2. brute force: every labelled graph on n <= 6 vertices; then one-vertex extensions to n = 7, 8")
def canon_small(a):
    n = len(a); best = None
    for p in itertools.permutations(range(n)):
        key = tuple(a[p[i]][p[j]] for i in range(n) for j in range(i+1, n))
        if best is None or key < best: best = key
    return best
viol = 0; psd_by_n = {}
reps6 = {}
for n in range(1, 7):
    pairs = list(itertools.combinations(range(n), 2)); cnt = 0; tot = 0
    for mask in range(1 << len(pairs)):
        a = adj_from_edges(n, [pairs[t] for t in range(len(pairs)) if mask >> t & 1]); tot += 1
        if is_psd(gram(a)):
            cnt += 1
            if not in_class(a): viol += 1; print("   VIOLATION", n, mask)
            if n == 6: reps6.setdefault(canon_small(a), a)
    psd_by_n[n] = cnt
    print(f"  n={n}: {tot} labelled graphs, {cnt} with G PSD, violations of the structure theorem so far: {viol}")
print(f"  n=6: {len(reps6)} isomorphism classes with G PSD")
cur = list(reps6.values())
for n in (7, 8):
    nxt = {}; tested = 0; npsd = 0
    for a in cur:
        k = len(a)
        for mask in range(1 << k):
            b = [r[:] + [mask >> i & 1] for i, r in enumerate(a)] + [[mask >> i & 1 for i in range(k)] + [0]]
            tested += 1
            if is_psd(gram(b)):
                npsd += 1
                if not in_class(b): viol += 1; print("   VIOLATION", n, b)
                key = (tuple(sorted(sum(r) for r in b)), tuple(sorted(len(c) for c in components(b))), sum(map(sum, b)))
                if n == 7: nxt.setdefault(canon_small(b), b)
                else: nxt.setdefault(key, b)
    print(f"  n={n}: {tested} one-vertex extensions of PSD graphs tested, {npsd} PSD, {len(nxt)} classes kept, violations so far: {viol}")
    cur = list(nxt.values())
print("  structure theorem violated by some graph on <= 8 vertices:", viol > 0)

print("== 3. all 19-vertex candidates")
special = {'P3': join_graph(1,1,1), 'K4-e': join_graph(2,1,1), 'paw': join_graph(1,2,1), 'J(1,3,1)': join_graph(1,3,1)}
for nm, a in special.items():
    print(f"  component {nm}: det G = {det_int(gram(a))}  psd = {is_psd(gram(a))}")
def partitions(n, k, mx):
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(min(n, mx), 0, -1):
        for rest in partitions(n - a, k - 1, a): yield (a,) + rest
cands = []
names = list(special)
for ns in range(0, 3):
    for combo in itertools.combinations_with_replacement(names, ns):
        used = sum(len(special[c]) for c in combo)
        for ncl in range(0, 4 - 2*ns + 1):
            for part in partitions(19 - used, ncl, 19):
                cands.append((part, combo))
print("  candidates (unions of allowed components, alpha <= 4):", len(cands))
psd = []; adm = []
for part, combo in cands:
    a = disjoint_union([clique(x) for x in part] + [special[c] for c in combo])
    assert len(a) == 19
    G = gram(a)
    if is_psd(G):
        d = det_int(G); psd.append((part, combo, d))
        if eisenstein_norm(d): adm.append((part, combo, d))
print("  PSD:", len(psd), "  of which with a non-clique component:", [(p, c) for p, c, d in psd if c])
print("  PSD and Eisenstein norm:", len(adm))
def fs(d):
    return ' * '.join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(factor(d).items())) if d else '0'
for part, combo, d in adm: print(f"    {part} {combo if combo else ''} det = {d} = {fs(d)}")
print("  PSD but excluded by the norm condition:")
for part, combo, d in psd:
    if (part, combo, d) not in adm: print(f"    {part} {combo if combo else ''} det = {fs(d)}")
# closed form cross-check for unions of cliques: PSD iff sum 1/(3+5a_i) >= (t-3)/3
bad = 0
for t in range(1, 6):
    for part in partitions(19, t, 19):
        lhs = sum(Fraction(1, 3 + 5*a) for a in part) >= Fraction(t - 3, 3)
        rhs = is_psd(gram(disjoint_union([clique(x) for x in part])))
        if lhs != rhs: bad += 1
print("  closed-form PSD criterion for clique unions disagrees with elimination in", bad, "cases (t <= 5 blocks)")
if len(sys.argv) > 1:
    J = json.load(open(sys.argv[1]))
    theirs = sorted((tuple(sorted((c[1] for c in e['components']), reverse=True)), int(e['det'])) for e in J['admissible'])
    kinds = set(c[0] for e in J['admissible'] for c in e['components'])
    mine = sorted((p, d) for p, c, d in adm if not c)
    print("== 4. comparison with", sys.argv[1])
    print("  bundle: total_candidates =", J['total_candidates'], " psd_count =", J['psd_count'], " admissible_count =", J['admissible_count'], " component kinds:", kinds)
    print("  identical lists (block sizes and determinants):", theirs == mine and all(not c for p, c, d in adm))
    print("  in mine, not in bundle:", [x for x in mine if x not in theirs])
    print("  in bundle, not in mine:", [x for x in theirs if x not in mine])
