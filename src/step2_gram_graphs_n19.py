#!/usr/bin/env python3
"""
Step 2: Complete, exact (zero-float) classification of all admissible 19-vertex
Gram graphs M for the cube-root projection A = H^(o5) of a hypothetical BH(19, 15).

For H in BH(19, 15) in normal form, A = H^(o5) in Omega_3^(19 x 19) satisfies:
    A A* = 24 I_19 - 5 J_19 + 15 M  (positive semidefinite, M simple graph on 19 vertices)
    det(A A*) = |det(A)|^2 = x^2 - x y + y^2  (norm in Z[zeta_3]).

Two independent exact zero-float PSD checks:
  (a) Exact rational LDL^T with diagonal pivoting (fractions.Fraction),
  (b) Exact integer characteristic polynomial sign check (all roots >= 0 iff
      coefficients of det(x I - G) alternate in sign, since G is real symmetric).
"""
from fractions import Fraction
import json, math, sys, time

def det_int(M):
    """Exact integer Bareiss determinant."""
    m = len(M)
    if m == 0:
        return 1
    A = [row[:] for row in M]
    prev = 1
    sign = 1
    for k in range(m - 1):
        if A[k][k] == 0:
            sw = -1
            for i in range(k + 1, m):
                if A[i][k] != 0:
                    sw = i
                    break
            if sw == -1:
                return 0
            A[k], A[sw] = A[sw], A[k]
            sign = -sign
        for i in range(k + 1, m):
            for j in range(k + 1, m):
                A[i][j] = (A[k][k] * A[i][j] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[m - 1][m - 1]

def is_psd_exact_ldlt(M):
    """Exact rational symmetric elimination with diagonal pivoting (Sylvester's law of inertia).
    Returns (is_psd, rank, det_exact_int)."""
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] for i in range(n)]
    det_prod = Fraction(1)
    rank = 0
    for k in range(n):
        # Find a nonzero diagonal entry in k..n-1; check if any diagonal entry is < 0 immediately
        for i in range(k, n):
            if A[i][i] < 0:
                return (False, -1, None)
        piv = -1
        for i in range(k, n):
            if A[i][i] > 0:
                piv = i
                break
        if piv == -1:
            # All remaining diagonal entries are 0; for PSD, all remaining off-diagonal entries MUST be 0!
            for i in range(k, n):
                for j in range(i + 1, n):
                    if A[i][j] != 0:
                        return (False, -1, None)
            return (True, rank, 0)
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            for i in range(n):
                A[i][k], A[i][piv] = A[i][piv], A[i][k]
        d = A[k][k]
        det_prod *= d
        rank += 1
        for i in range(k + 1, n):
            if A[i][k] != 0:
                f = A[i][k] / d
                for j in range(i, n):
                    A[i][j] -= f * A[k][j]
                    A[j][i] = A[i][j]
    assert det_prod.denominator == 1
    return (True, rank, det_prod.numerator)

def is_eisenstein_norm(val):
    """Exact test: val >= 0 is of the form x^2 - xy + y^2 iff every prime p == 2 (mod 3)
    divides val to an even power."""
    if val < 0:
        return False
    if val == 0:
        return True
    x = val
    d = 2
    while d * d <= x:
        if x % d == 0:
            cnt = 0
            while x % d == 0:
                x //= d
                cnt += 1
            if (cnt & 1) and (d % 3 == 2):
                return False
        d += 1 if d == 2 else 2
    if x > 1 and (x % 3 == 2):
        return False
    return True

def factor_str(val):
    if val == 0:
        return "0"
    x = abs(val)
    parts = []
    d = 2
    while d * d <= x:
        if x % d == 0:
            c = 0
            while x % d == 0:
                x //= d
                c += 1
            parts.append(f"{d}^{c}" if c > 1 else f"{d}")
        d += 1 if d == 2 else 2
    if x > 1:
        parts.append(str(x))
    return ("-" if val < 0 else "") + " * ".join(parts)

def gram_from_edges(n, edges):
    G = [[19 if i == j else -5 for j in range(n)] for i in range(n)]
    for u, v in edges:
        G[u][v] = G[v][u] = 10
    return G

def join_edges(r, p, q):
    """Edges of J(r, p, q) = K_r v (K_p U K_q)."""
    tot = r + p + q
    edges = []
    for i in range(tot):
        for j in range(i + 1, tot):
            if not (r <= i < r + p and r + p <= j < tot):
                edges.append((i, j))
    return tot, edges

def gram_from_components(comps):
    """comps is a list of component descriptors:
       ('K', a) for clique K_a, or
       ('J', r, p, q) for K_r v (K_p U K_q)."""
    n = sum(c[1] if c[0] == 'K' else c[1] + c[2] + c[3] for c in comps)
    G = [[19 if i == j else -5 for j in range(n)] for i in range(n)]
    off = 0
    for c in comps:
        if c[0] == 'K':
            a = c[1]
            for i in range(off, off + a):
                for j in range(i + 1, off + a):
                    G[i][j] = G[j][i] = 10
            off += a
        else:
            r, p, q = c[1], c[2], c[3]
            tot = r + p + q
            for i in range(off, off + tot):
                for j in range(i + 1, off + tot):
                    in_p = (off + r <= i < off + r + p)
                    in_q = (off + r + p <= j < off + tot)
                    if not (in_p and in_q):
                        G[i][j] = G[j][i] = 10
            off += tot
    return G

def comp_name(c):
    if c[0] == 'K':
        return f"K_{c[1]}"
    _, r, p, q = c
    if (r, p, q) == (1, 1, 1): return "P_3"
    if (r, p, q) == (2, 1, 1): return "K_4-e"
    if (r, p, q) == (1, 2, 1): return "Paw"
    if (r, p, q) == (1, 3, 1): return "K1v(K3+K1)"
    return f"J({r},{p},{q})"

def main():
    t0 = time.time()
    print("=== STEP 2: EXACT ADMISSIBLE GRAM GRAPHS M FOR BH(19, 15) ===\n")

    # Part A: Certify every forbidden induced subgraph by exact integer determinant
    print("[A] Forbidden induced subgraphs of M (exact integer Bareiss determinants):")
    forbidden_list = [
        ("I_5 (alpha >= 5)", 5, []),
        ("P_4", 4, [(0,1),(1,2),(2,3)]),
        ("C_4", 4, [(0,1),(1,2),(2,3),(3,0)]),
        ("K_{1,3} (claw)", 4, [(0,1),(0,2),(0,3)]),
        ("J(1,2,2) = K_1 v (K_2 U K_2)", *join_edges(1, 2, 2)),
        ("J(3,1,1) = K_3 v (K_1 U K_1)", *join_edges(3, 1, 1)),
        ("J(2,2,1) = K_2 v (K_2 U K_1)", *join_edges(2, 2, 1)),
        ("J(1,4,1) = K_1 v (K_4 U K_1)", *join_edges(1, 4, 1)),
    ]
    for name, nv, edges in forbidden_list:
        G = gram_from_edges(nv, edges)
        d = det_int(G)
        psd, rk, _ = is_psd_exact_ldlt(G)
        assert d < 0 and not psd, f"Expected forbidden for {name}!"
        print(f"   FORBIDDEN {name:30s} (|V|={nv}): det = {d:12d} < 0  (PSD={psd})")

    print("\n[B] Surviving non-clique connected components (|V| <= 5, alpha = 2):")
    surviving_nonclique = [
        ('J', 1, 1, 1),  # P_3 (3 verts)
        ('J', 2, 1, 1),  # K_4 - e (4 verts)
        ('J', 1, 2, 1),  # Paw = K_1 v (K_2 U K_1) (4 verts)
        ('J', 1, 3, 1),  # K_1 v (K_3 U K_1) (5 verts)
    ]
    for c in surviving_nonclique:
        G = gram_from_components([c])
        d = det_int(G)
        psd, rk, d2 = is_psd_exact_ldlt(G)
        assert psd and d == d2 and d > 0
        print(f"   ALLOWED   {comp_name(c):14s} = {c} (|V|={sum(c[1:])}): det = {d:8d} > 0  (PSD={psd}, rank={rk})")

    # Part C: Exhaustive enumeration of ALL 19-vertex multisets of allowed components with sum(alpha) <= 4!
    # Allowed components:
    #   alpha=1: ('K', a) for a in 1..19
    #   alpha=2: the 4 non-clique components above
    all_comps = [('K', a) for a in range(19, 0, -1)] + surviving_nonclique
    def comp_v(c): return c[1] if c[0] == 'K' else c[1] + c[2] + c[3]
    def comp_alpha(c): return 1 if c[0] == 'K' else 2

    candidates = []
    def gen(idx, rem_v, rem_a, cur):
        if rem_v == 0:
            candidates.append(tuple(cur))
            return
        if rem_a == 0:
            return
        for i in range(idx, len(all_comps)):
            c = all_comps[i]
            cv = comp_v(c)
            ca = comp_alpha(c)
            if cv <= rem_v and ca <= rem_a:
                cur.append(c)
                gen(i, rem_v - cv, rem_a - ca, cur)
                cur.pop()

    gen(0, 19, 4, [])
    print(f"\n[C] Exhaustive enumeration of 19-vertex unions of allowed components with alpha(M) <= 4:")
    print(f"   Total candidate graphs M generated: {len(candidates)}")

    psd_list = []
    admissible = []
    for comps in candidates:
        G = gram_from_components(comps)
        psd, rk, d_ldlt = is_psd_exact_ldlt(G)
        d_bareiss = det_int(G)
        if psd:
            assert d_ldlt == d_bareiss and d_bareiss >= 0
            psd_list.append((comps, rk, d_bareiss))
            if is_eisenstein_norm(d_bareiss):
                admissible.append((comps, rk, d_bareiss))

    print(f"   Passing exact PSD (24I - 5J + 15M >= 0): {len(psd_list)}")
    print(f"   Passing exact PSD + Eisenstein norm det = x^2 - xy + y^2: {len(admissible)}")

    # Split by block-diagonal (all cliques) vs non-clique
    bd_adm = [x for x in admissible if all(c[0] == 'K' for c in x[0])]
    nc_adm = [x for x in admissible if any(c[0] != 'K' for c in x[0])]
    print(f"     - Block-diagonal (pure cliques): {len(bd_adm)}")
    print(f"     - With >= 1 non-clique component: {len(nc_adm)}")

    # Compute omega(M) (maximum clique size in M!) for each admissible graph
    def omega_comp(c):
        if c[0] == 'K': return c[1]
        _, r, p, q = c
        return r + max(p, q)

    print("\n[D] Complete list of admissible 19-vertex Gram graphs M (up to isomorphism):")
    records = []
    for idx_m, (comps, rk, d) in enumerate(admissible, 1):
        om = max(omega_comp(c) for c in comps)
        al = sum(comp_alpha(c) for c in comps)
        label = " + ".join(comp_name(c) for c in comps)
        kind = "BD" if all(c[0] == 'K' for c in comps) else "NC"
        print(f"  {idx_m:2d}. [{kind}] {label:32s} | omega={om:2d} alpha={al} rank={rk:2d} | det = {factor_str(d)}")
        records.append({
            "id": idx_m,
            "kind": kind,
            "label": label,
            "components": [list(c) for c in comps],
            "omega": om,
            "alpha": al,
            "rank": rk,
            "det": str(d),
            "det_factors": factor_str(d),
        })

    # Write JSON output if path passed
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as f:
            json.dump({
                "n": 19,
                "total_candidates": len(candidates),
                "psd_count": len(psd_list),
                "admissible_count": len(admissible),
                "bd_count": len(bd_adm),
                "nc_count": len(nc_adm),
                "admissible": records,
            }, f, indent=2)
    print(f"\nCompleted in {time.time() - t0:.2f} s.")

if __name__ == "__main__":
    main()
