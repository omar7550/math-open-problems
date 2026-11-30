#!/usr/bin/env python3
"""
Independent zero-float verification of Step 2 (admissible Gram graphs M for n = 19).

Uses Faddeev-LeVerrier exact integer characteristic polynomials + Descartes' rule of signs
(a real symmetric matrix G is PSD iff its characteristic polynomial p(x) = sum_{k=0}^n c_k x^k
satisfies (-1)^(n-k) * c_k >= 0 for all k = 0..n) — completely independent of rational LDL^T!
"""
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def mat_mul_int(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(n):
            a = Ai[k]
            if a:
                Bk = B[k]
                for j in range(n):
                    Ci[j] += a * Bk[j]
    return C


def charpoly_int(G):
    """
    Exact Faddeev-LeVerrier algorithm over Z.
    Returns [c_0, c_1, ..., c_n] where det(x I - G) = sum_{k=0}^n c_k x^k, c_n = 1.
    """
    n = len(G)
    coeffs = [0] * (n + 1)
    coeffs[n] = 1
    B = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        GB = mat_mul_int(G, B)
        tr = sum(GB[i][i] for i in range(n))
        assert tr % k == 0, f"Non-integer trace division at step {k}"
        ck = -(tr // k)
        coeffs[n - k] = ck
        if k < n:
            B = [[GB[i][j] + (ck if i == j else 0) for j in range(n)] for i in range(n)]
    return coeffs


def is_psd_descartes(G):
    """Real symmetric G is PSD iff (-1)^(n-k) * c_k >= 0 for all k = 0..n."""
    n = len(G)
    c = charpoly_int(G)
    det_G = ((-1) ** n) * c[0]
    psd = all((((-1) ** (n - k)) * c[k]) >= 0 for k in range(n + 1))
    return psd, det_G, c


def gram_from_adj(adj):
    n = len(adj)
    return [
        [19 if i == j else (10 if adj[i][j] else -5) for j in range(n)]
        for i in range(n)
    ]


def is_eisenstein_norm(d):
    """d > 0 is of the form x^2 - xy + y^2 iff every prime p == 2 (mod 3) has even valuation."""
    if d < 0:
        return False
    if d == 0:
        return True
    x = d
    p = 2
    while p * p <= x:
        if x % p == 0:
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            if p % 3 == 2 and (e % 2 == 1):
                return False
        p += 1 if p == 2 else 2
    if x > 1 and (x % 3 == 2):
        return False
    return True


def adj_from_edges(n, edges):
    A = [[0] * n for _ in range(n)]
    for u, v in edges:
        A[u][v] = A[v][u] = 1
    return A


def join_comp(r, p, q):
    """Adjacency of J(r, p, q) = K_r join (K_p union K_q)."""
    n = r + p + q
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            # Missing edges are ONLY between the K_p part [r..r+p-1] and K_q part [r+p..n-1]
            if (r <= i < r + p) and (r + p <= j < n):
                continue
            edges.append((i, j))
    return adj_from_edges(n, edges)


def disjoint_union(adjs):
    n = sum(len(a) for a in adjs)
    A = [[0] * n for _ in range(n)]
    off = 0
    for a in adjs:
        k = len(a)
        for i in range(k):
            for j in range(k):
                A[off + i][off + j] = a[i][j]
        off += k
    return A


def main():
    # 1. Independently certify all 8 forbidden induced subgraphs
    forbidden = [
        ("I_5", adj_from_edges(5, [])),
        ("P_4", adj_from_edges(4, [(0, 1), (1, 2), (2, 3)])),
        ("C_4", adj_from_edges(4, [(0, 1), (1, 2), (2, 3), (3, 0)])),
        ("K_{1,3}", adj_from_edges(4, [(0, 1), (0, 2), (0, 3)])),
        ("J(1,2,2)", join_comp(1, 2, 2)),
        ("J(3,1,1)", join_comp(3, 1, 1)),
        ("J(2,2,1)", join_comp(2, 2, 1)),
        ("J(1,4,1)", join_comp(1, 4, 1)),
    ]
    print("=== 1. Independent Faddeev-LeVerrier verification of 8 forbidden subgraphs ===")
    for name, adj in forbidden:
        psd, det_G, _ = is_psd_descartes(gram_from_adj(adj))
        print(f"  {name:10s}: n={len(adj)}, det={det_G:10d}, PSD={psd}")
        assert not psd and det_G < 0

    # 2. Independently enumerate all 19-vertex unions of allowed connected components with alpha <= 4
    # Allowed components: K_a (a=1..19, alpha=1) and 4 non-cliques (alpha=2):
    #   P_3 = J(1,1,1), K_4-e = J(2,1,1), Paw = J(1,2,1), J(1,3,1)
    comps = [("K_%d" % a, a, 1, join_comp(a, 0, 0)) for a in range(1, 20)]
    comps += [
        ("P_3", 3, 2, join_comp(1, 1, 1)),
        ("K_4-e", 4, 2, join_comp(2, 1, 1)),
        ("Paw", 4, 2, join_comp(1, 2, 1)),
        ("J(1,3,1)", 5, 2, join_comp(1, 3, 1)),
    ]
    # Verify each allowed non-clique component is PSD
    print("\n=== 2. Verify 4 allowed non-clique components are PSD ===")
    for name, sz, al, adj in comps[19:]:
        psd, det_G, _ = is_psd_descartes(gram_from_adj(adj))
        print(f"  {name:10s}: n={sz}, alpha={al}, det={det_G:8d}, PSD={psd}")
        assert psd and det_G > 0

    # Generate all multisets of comps with sum(sz) == 19 and sum(alpha) <= 4
    candidates = []

    def gen(start_idx, rem_n, rem_alpha, cur):
        if rem_n == 0:
            candidates.append(list(cur))
            return
        if rem_alpha == 0:
            return
        for idx in range(start_idx, len(comps)):
            name, sz, al, adj = comps[idx]
            if sz <= rem_n and al <= rem_alpha:
                cur.append(idx)
                gen(idx, rem_n - sz, rem_alpha - al, cur)
                cur.pop()

    gen(0, 19, 4, [])
    print(f"\n=== 3. Exhaustive check of all {len(candidates)} 19-vertex candidates ===")
    assert len(candidates) == 127

    psd_list = []
    admissible = []
    for comb in candidates:
        names = [comps[i][0] for i in comb]
        adj = disjoint_union([comps[i][3] for i in comb])
        psd, det_G, _ = is_psd_descartes(gram_from_adj(adj))
        if psd:
            psd_list.append((names, det_G))
            if is_eisenstein_norm(det_G):
                admissible.append((names, det_G))

    print(f"  Total PSD (Faddeev-LeVerrier + Descartes): {len(psd_list)} (expected 43)")
    print(f"  Total admissible (PSD + Eisenstein norm):  {len(admissible)} (expected 19)")
    assert len(psd_list) == 43
    assert len(admissible) == 19

    # Compare against out/step2_admissible_M.json (both blocks and exact integer determinants!)
    ref = json.loads((BASE_DIR / "out" / "step2_admissible_M.json").read_text())
    ref_items = sorted(
        (tuple(sorted([c[1] for c in r["components"]], reverse=True)), int(r["det"]))
        for r in ref["admissible"]
    )
    our_items = sorted(
        (tuple(sorted([int(nm.split("_")[1]) for nm in names], reverse=True)), det_G)
        for names, det_G in admissible
    )
    assert all(all(nm.startswith("K_") for nm in names) for names, _ in admissible)
    assert our_items == ref_items, f"Mismatch: {our_items} vs {ref_items}"
    print("  100% EXACT MATCH with out/step2_admissible_M.json (all 19 block-diagonal graphs + exact determinants)!")
    print("STATUS: PASS")


if __name__ == "__main__":
    main()
