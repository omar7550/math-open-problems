#!/usr/bin/env python3
"""Separately written checks for the second-part cover certificates (no code shared with src/).

Usage: python3 -I check_covers.py <repo_dir> <out_dir>

Writes into <out_dir>:
  covers_check.json          sanity checks of the 6 + 10 certificates (symmetry, entries,
                             SRG support, S^2 identity, 5-relation Bose-Mesner closure)
  g6/*.g6                    graph6 files: cover graphs, cover graphs with fibre vertices,
                             supports, separately written constructions of the named base graphs
  dre/*.dre                  dreadnaut scripts (group order, orbits, vertex-stabiliser orbits)
  relations.json             relation index of every vertex w.r.t. vertex 0 (for rank check)
  conf6.json                 enumeration of symmetric conference matrices of order 6
"""
import itertools
import json
import os
import sys

import numpy as np


# ---------------------------------------------------------------- basic helpers
def srg_params(A):
    A = np.asarray(A, dtype=np.int64)
    v = A.shape[0]
    if not (A == A.T).all() or A.diagonal().any():
        return None
    deg = A.sum(1)
    if len(set(deg.tolist())) != 1:
        return None
    k = int(deg[0])
    A2 = A @ A
    lam = set(A2[A == 1].tolist())
    off = (A == 0) & ~np.eye(v, dtype=bool)
    mu = set(A2[off].tolist())
    if len(lam) != 1 or len(mu) != 1:
        return None
    return [v, k, lam.pop(), mu.pop()]


def graph6(A):
    A = np.asarray(A)
    n = A.shape[0]
    if n < 63:
        out = [chr(n + 63)]
    else:
        out = ['~', chr(((n >> 12) & 63) + 63), chr(((n >> 6) & 63) + 63), chr((n & 63) + 63)]
    bits = []
    for j in range(1, n):
        for i in range(j):
            bits.append(1 if A[i, j] else 0)
    while len(bits) % 6:
        bits.append(0)
    for p in range(0, len(bits), 6):
        val = 0
        for b in bits[p:p + 6]:
            val = (val << 1) | b
        out.append(chr(val + 63))
    return ''.join(out)


def dreadnaut_script(A, extra_cells=None):
    """Group order + orbits of Aut(G); then orbits of the stabiliser of vertex 0."""
    A = np.asarray(A)
    n = A.shape[0]
    lines = ['n=%d g' % n]
    for i in range(n):
        nb = [j for j in range(i + 1, n) if A[i, j]]
        lines.append('%d: %s;' % (i, ' '.join(map(str, nb))))
    lines.append('.')
    lines.append('-a -m')
    lines.append('x o')
    lines.append('f=[0|1:%d]' % (n - 1))
    lines.append('x o')
    lines.append('q')
    return '\n'.join(lines) + '\n'


def cover_graph(S):
    """Gamma-hat on 2v vertices: vertex (x, a) -> index x + a*v."""
    S = np.asarray(S, dtype=np.int64)
    v = S.shape[0]
    G = np.zeros((2 * v, 2 * v), dtype=np.int64)
    P = (S == 1).astype(np.int64)
    N = (S == -1).astype(np.int64)
    G[:v, :v] = P
    G[v:, v:] = P
    G[:v, v:] = N
    G[v:, :v] = N
    return G


def with_fibres(G):
    """Add one vertex per fibre {x, x+v}, adjacent to both lifts (degree 2, so any
    automorphism of the result preserves the fibre partition)."""
    n = G.shape[0]
    v = n // 2
    H = np.zeros((n + v, n + v), dtype=np.int64)
    H[:n, :n] = G
    for x in range(v):
        H[n + x, x] = H[x, n + x] = 1
        H[n + x, x + v] = H[x + v, n + x] = 1
    return H


def relations(S):
    """Return the relation matrix R (values 0..4) of the putative 4-class scheme."""
    S = np.asarray(S, dtype=np.int64)
    v = S.shape[0]
    R = np.full((2 * v, 2 * v), -1, dtype=np.int64)
    for a in range(2):
        for b in range(2):
            blk = np.zeros((v, v), dtype=np.int64)
            same = (a == b)
            blk[S == (1 if same else -1)] = 1          # Gamma-hat
            blk[S == (-1 if same else 1)] = 3          # Gamma-check
            off0 = (S == 0) & ~np.eye(v, dtype=bool)
            blk[off0] = 2                                # lifts of non-edges
            np.fill_diagonal(blk, 0 if same else 4)
            R[a * v:(a + 1) * v, b * v:(b + 1) * v] = blk
    assert (R >= 0).all()
    return R


def is_scheme(R, d=4):
    n = R.shape[0]
    mats = [(R == i).astype(np.int64) for i in range(d + 1)]
    for i in range(d + 1):
        for j in range(d + 1):
            Pm = mats[i] @ mats[j]
            for h in range(d + 1):
                vals = set(Pm[R == h].tolist())
                if len(vals) > 1:
                    return False, (i, j, h, sorted(vals)[:5])
    return True, None


def check_signing(S, v, k, lam, mu, lam1, lam2):
    S = np.asarray(S, dtype=np.int64)
    res = {}
    res['shape_ok'] = S.shape == (v, v)
    res['entries_ok'] = bool(np.isin(S, [-1, 0, 1]).all())
    res['symmetric'] = bool((S == S.T).all())
    res['zero_diag'] = not S.diagonal().any()
    A = (S != 0).astype(np.int64)
    res['support_srg'] = srg_params(A)
    res['support_srg_ok'] = res['support_srg'] == [v, k, lam, mu]
    l = lam1 - lam2
    res['lam1_plus_lam2_eq_lam'] = (lam1 + lam2 == lam)
    S2 = S @ S
    res['S2_identity_ok'] = bool((S2 == k * np.eye(v, dtype=np.int64) + l * S).all())
    R = relations(S)
    ok, why = is_scheme(R)
    res['bose_mesner_closure'] = ok
    if not ok:
        res['closure_failure'] = str(why)
    # intersection numbers p^h_11 for the record
    M1 = (R == 1).astype(np.int64)
    P = M1 @ M1
    res['p_h_11'] = [sorted(set(P[R == h].tolist())) for h in range(5)]
    return res


# ---------------------------------------------------------------- finite fields
def gf4_mul(a, b):
    # F4 = {0,1,w,w^2} encoded 0,1,2,3 with 2 = w, 3 = w+1 = w^2
    if a == 0 or b == 0:
        return 0
    log = {1: 0, 2: 1, 3: 2}
    exp = {0: 1, 1: 2, 2: 3}
    return exp[(log[a] + log[b]) % 3]


def gf4_add(a, b):
    return a ^ b


# ---------------------------------------------------------------- separately written named graphs
def elliptic_q2(x):
    # x in F2^6 as bits; Q = x0x5 + x1x4 + x2^2 + x2x3 + x3^2 (two hyperbolic pairs + anisotropic)
    b = [(x >> i) & 1 for i in range(6)]
    return (b[0] * b[5] + b[1] * b[4] + b[2] + b[2] * b[3] + b[3]) % 2


def no_minus_6_2_complement():
    pts = [x for x in range(1, 64) if elliptic_q2(x) == 1]
    n = len(pts)
    A = np.zeros((n, n), dtype=np.int64)
    for i, x in enumerate(pts):
        for j, y in enumerate(pts):
            if i != j:
                Bxy = (elliptic_q2(x ^ y) + elliptic_q2(x) + elliptic_q2(y)) % 2
                A[i, j] = 1 if Bxy == 1 else 0     # non-orthogonal
    return A


def vo_minus_6_2():
    A = np.zeros((64, 64), dtype=np.int64)
    for x in range(64):
        for y in range(64):
            if x != y and elliptic_q2(x ^ y) == 0:
                A[x, y] = 1
    return A


def projective_points(q, dim, add, mul):
    """Normalised representatives (first nonzero coordinate 1) of PG(dim-1, q)."""
    pts = []
    for vec in itertools.product(range(q), repeat=dim):
        if any(vec):
            first = next(c for c in vec if c != 0)
            if first == 1:
                pts.append(vec)
    return pts


def q43_points_and_forms():
    # Parabolic quadric Q(4,3): Q(x) = x0^2 + x1x2 + x3x4 over F3
    def Q(x):
        return (x[0] * x[0] + x[1] * x[2] + x[3] * x[4]) % 3

    def B(x, y):  # polar form B(x,y) = Q(x+y) - Q(x) - Q(y)
        return (2 * x[0] * y[0] + x[1] * y[2] + x[2] * y[1] + x[3] * y[4] + x[4] * y[3]) % 3
    pts = [p for p in projective_points(3, 5, None, None) if Q(p) == 0]
    return pts, Q, B


def q43_complement():
    pts, Q, B = q43_points_and_forms()
    n = len(pts)
    A = np.zeros((n, n), dtype=np.int64)
    for i in range(n):
        for j in range(n):
            if i != j and B(pts[i], pts[j]) != 0:
                A[i, j] = 1
    return A


def w3_complement():
    # symplectic W(3): points of PG(3,3), collinear iff symplectically orthogonal
    pts = projective_points(3, 4, None, None)

    def Bs(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % 3
    n = len(pts)
    A = np.zeros((n, n), dtype=np.int64)
    for i in range(n):
        for j in range(n):
            if i != j and Bs(pts[i], pts[j]) != 0:
                A[i, j] = 1
    return A


def f3_orthogonal_cover(dim, Qcoef):
    """Nonzero singular vectors of a quadratic form over F3; Gamma-hat: B(x,y) = 1.
    Returns (signing S on the singular points, number of points)."""
    def Q(x):
        return Qcoef(x) % 3

    def B(x, y):
        s = [(a + b) % 3 for a, b in zip(x, y)]
        return (Q(s) - Q(x) - Q(y)) % 3
    pts = [p for p in projective_points(3, dim, None, None) if Q(p) == 0]
    n = len(pts)
    S = np.zeros((n, n), dtype=np.int64)
    for i in range(n):
        for j in range(n):
            if i != j:
                b = B(pts[i], pts[j])
                S[i, j] = 0 if b == 0 else (1 if b == 1 else -1)
    return S


def h34_complement():
    # Hermitian surface H(3,4): sum x_i^3 = 0 over F4; Hermitian form h(x,y) = sum x_i y_i^2
    pts = []
    for vec in itertools.product(range(4), repeat=4):
        if any(vec):
            first = next(c for c in vec if c != 0)
            if first == 1:
                s = 0
                for c in vec:
                    s = gf4_add(s, gf4_mul(c, gf4_mul(c, c)))
                if s == 0:
                    pts.append(vec)

    def h(x, y):
        s = 0
        for a, b in zip(x, y):
            s = gf4_add(s, gf4_mul(a, gf4_mul(b, b)))
        return s
    n = len(pts)
    A = np.zeros((n, n), dtype=np.int64)
    for i in range(n):
        for j in range(n):
            if i != j and h(pts[i], pts[j]) != 0:
                A[i, j] = 1
    return A


def gewirtz_complement():
    # PG(2,4); hyperovals = 6-sets with no three collinear; one of the three classes
    # (classes: two hyperovals in the same class meet in 0 or 2 points); Gewirtz = disjointness.
    pts = projective_points(4, 3, None, None)
    idx = {p: i for i, p in enumerate(pts)}

    def dot(x, y):
        s = 0
        for a, b in zip(x, y):
            s = gf4_add(s, gf4_mul(a, b))
        return s
    lines = []
    for L in pts:  # lines as dual points
        lines.append(frozenset(i for i, p in enumerate(pts) if dot(L, p) == 0))
    collinear = set()
    for L in lines:
        for t in itertools.combinations(sorted(L), 3):
            collinear.add(t)
    hyper = []
    for six in itertools.combinations(range(21), 6):
        if all(t not in collinear for t in itertools.combinations(six, 3)):
            hyper.append(frozenset(six))
    assert len(hyper) == 168, len(hyper)
    # class of hyperoval 0: all with even intersection
    cls0 = [h for h in hyper if len(h & hyper[0]) % 2 == 0]
    assert len(cls0) == 56, len(cls0)
    assert all(len(a & b) in (0, 2) for a in cls0 for b in cls0 if a != b)
    n = 56
    A = np.zeros((n, n), dtype=np.int64)
    for i in range(n):
        for j in range(n):
            if i != j and len(cls0[i] & cls0[j]) == 0:
                A[i, j] = 1
    assert srg_params(A) == [56, 10, 0, 2]
    return 1 - A - np.eye(n, dtype=np.int64)


# ---------------------------------------------------------------- conference matrices, order 6
def conference6():
    pairs = list(itertools.combinations(range(6), 2))
    sols = []
    for mask in range(1 << 15):
        C = np.zeros((6, 6), dtype=np.int64)
        for b, (i, j) in enumerate(pairs):
            C[i, j] = C[j, i] = -1 if (mask >> b) & 1 else 1
        if ((C @ C) == 5 * np.eye(6, dtype=np.int64)).all():
            sols.append(C)
    return sols


def main():
    bdir, odir = sys.argv[1], sys.argv[2]
    os.makedirs(os.path.join(odir, 'g6'), exist_ok=True)
    os.makedirs(os.path.join(odir, 'dre'), exist_ok=True)
    certs = os.path.join(bdir, 'certs')
    report = {'covers': {}, 'l2_6': [], 'own_graphs': {}}
    relmap = {}
    g6 = {}

    names = ['cover_36_20_10_12_5_5', 'cover_56_45_36_36_18_18', 'cover_40_27_18_18_12_6',
             'cover_45_32_22_24_13_9', 'cover_56_45_36_36_20_16', 'cover_64_27_10_12_8_2']
    for nm in names:
        d = json.load(open(os.path.join(certs, nm + '.json')))
        v, k, lam, mu = d['srg']
        S = np.array(d['S'], dtype=np.int64)
        res = check_signing(S, v, k, lam, mu, d['lam1'], d['lam2'])
        res.update({'name_in_cert': d['name'], 'table_in_cert': d['table'], 'srg': d['srg'],
                    'lam1': d['lam1'], 'lam2': d['lam2'], 'aut_cover_order_in_cert': d['aut_cover_order']})
        report['covers'][nm] = res
        G = cover_graph(S)
        H = with_fibres(G)
        g6[nm + '.cover'] = graph6(G)
        g6[nm + '.coverfib'] = graph6(H)
        g6[nm + '.support'] = graph6((S != 0).astype(np.int64))
        g6[nm + '.minus_cover'] = graph6(cover_graph(-S))
        open(os.path.join(odir, 'dre', nm + '.cover.dre'), 'w').write(dreadnaut_script(G))
        open(os.path.join(odir, 'dre', nm + '.coverfib.dre'), 'w').write(dreadnaut_script(H))
        relmap[nm] = relations(S)[0].tolist()
        print(nm, {k2: res[k2] for k2 in ['entries_ok', 'symmetric', 'zero_diag', 'support_srg_ok',
                                          'S2_identity_ok', 'bose_mesner_closure', 'p_h_11']})

    d10 = json.load(open(os.path.join(certs, 'comp_l2_6_ten_covers.json')))
    for c in d10['covers']:
        S = np.array(c['S'], dtype=np.int64)
        res = check_signing(S, 36, 25, 16, 20, 8, 8)
        Cp = np.array(c['C6_prime'], dtype=np.int64)
        res['C6_prime_is_symmetric_conference'] = bool((Cp == Cp.T).all() and not Cp.diagonal().any()
                                                       and ((Cp @ Cp) == 5 * np.eye(6, dtype=np.int64)).all())
        res['orbit_index'] = c['orbit_index']
        res['orbit_size_in_C6_set'] = c['orbit_size_in_C6_set']
        report['l2_6'].append(res)
        i = c['orbit_index']
        G = cover_graph(S)
        g6['l2_6_%d.cover' % i] = graph6(G)
        g6['l2_6_%d.minus_cover' % i] = graph6(cover_graph(-S))
        g6['l2_6_%d.coverfib' % i] = graph6(with_fibres(G))
        g6['l2_6_%d.minus_coverfib' % i] = graph6(with_fibres(cover_graph(-S)))
        open(os.path.join(odir, 'dre', 'l2_6_%d.coverfib.dre' % i), 'w').write(dreadnaut_script(with_fibres(G)))
    print('ten L2(6)-bar covers:', [(r['orbit_index'], r['support_srg_ok'], r['S2_identity_ok'],
                                     r['bose_mesner_closure'], r['C6_prime_is_symmetric_conference'])
                                    for r in report['l2_6']])

    # separately written constructions of the named graphs
    own = {
        'own_NOminus62_complement': no_minus_6_2_complement(),
        'own_VOminus62': vo_minus_6_2(),
        'own_Q43_complement': q43_complement(),
        'own_W3_complement': w3_complement(),
        'own_H34_complement': h34_complement(),
        'own_Gewirtz_complement': gewirtz_complement(),
    }
    for nm, A in own.items():
        report['own_graphs'][nm] = srg_params(A)
        g6[nm] = graph6(A)
        print(nm, srg_params(A))

    # natural F3 orthogonal covers: Q(4,3) (40 points) and Q+(3,3) (16 points)
    S_q43 = f3_orthogonal_cover(5, lambda x: x[0] * x[0] + x[1] * x[2] + x[3] * x[4])
    S_q33 = f3_orthogonal_cover(4, lambda x: x[0] * x[1] + x[2] * x[3])
    for nm, S in [('f3cover_Q43', S_q43), ('f3cover_Qplus33', S_q33)]:
        A = (S != 0).astype(np.int64)
        p = srg_params(A)
        v, k, lam, mu = p
        l = None
        S2 = S @ S
        # find l with S^2 = kI + lS
        offs = set((S2[S == 1]).tolist())
        if len(offs) == 1:
            l = offs.pop()
        ok = l is not None and bool((S2 == k * np.eye(v, dtype=np.int64) + l * S).all())
        sym = bool((S == S.T).all())
        R = relations(S)
        sch, _ = is_scheme(R)
        lam1, lam2 = ((lam + l) // 2, (lam - l) // 2) if l is not None else (None, None)
        report['own_graphs'][nm] = {'support_srg': p, 'symmetric': sym, 'l': l, 'S2_identity': ok,
                                    'lam1': lam1, 'lam2': lam2, 'scheme': sch}
        print(nm, report['own_graphs'][nm])
        G = cover_graph(S)
        g6[nm + '.cover'] = graph6(G)
        g6[nm + '.minus_cover'] = graph6(cover_graph(-S))
        g6[nm + '.coverfib'] = graph6(with_fibres(G))
        g6[nm + '.support'] = graph6(A)
        open(os.path.join(odir, 'dre', nm + '.coverfib.dre'), 'w').write(dreadnaut_script(with_fibres(G)))
        relmap[nm] = relations(S)[0].tolist()

    # C4 (x) C4 on the complement of L2(4), for comparison with the F3 Q+(3,3) cover
    C4 = np.array([[0, 1, 1, 1], [-1, 0, 1, -1], [-1, -1, 0, 1], [-1, 1, -1, 0]], dtype=np.int64)
    assert (C4 @ C4.T == 3 * np.eye(4, dtype=np.int64)).all() and (C4.T == -C4).all()
    K = np.kron(C4, C4)
    assert (K == K.T).all() and (K @ K == 9 * np.eye(16, dtype=np.int64)).all()
    g6['kron_C4C4.cover'] = graph6(cover_graph(K))
    g6['kron_C4C4.minus_cover'] = graph6(cover_graph(-K))
    g6['kron_C4C4.coverfib'] = graph6(with_fibres(cover_graph(K)))

    # symmetric conference matrices of order 6
    sols = conference6()
    keys = {tuple(C.flatten().tolist()) for C in sols}
    up_to_sign = {min(kk, tuple(-x for x in kk)) for kk in keys}
    # monomial automorphism group of the Paley matrix (QR mod 5 bordered)
    P5 = np.zeros((6, 6), dtype=np.int64)
    for i in range(1, 6):
        P5[0, i] = P5[i, 0] = 1
        for j in range(1, 6):
            if i != j:
                P5[i, j] = 1 if ((i - j) % 5) in (1, 4) else -1
    assert (P5 @ P5 == 5 * np.eye(6, dtype=np.int64)).all()
    auts = []
    for perm in itertools.permutations(range(6)):
        Pm = np.zeros((6, 6), dtype=np.int64)
        for i, p in enumerate(perm):
            Pm[i, p] = 1
        for signs in itertools.product([1, -1], repeat=6):
            M = np.diag(signs) @ Pm
            if (M @ P5 @ M.T == P5).all():
                auts.append(M)
    # action on up-to-sign classes
    def canon(C):
        kk = tuple(C.flatten().tolist())
        return min(kk, tuple(-x for x in kk))
    seen = set()
    orbit_sizes = []
    for kk in sorted(up_to_sign):
        if kk in seen:
            continue
        C = np.array(kk, dtype=np.int64).reshape(6, 6)
        orb = {canon(M @ C @ M.T) for M in auts}
        seen |= orb
        orbit_sizes.append(len(orb))
    # monomial equivalence of all solutions to P5 (sanity: one class up to monomial conjugation)
    conf = {'number_symmetric_conference_order6': len(sols),
            'up_to_overall_sign': len(up_to_sign),
            'monomial_automorphisms_of_paley6_including_minus_identity': len(auts),
            'orbits_on_up_to_sign_classes_under_Aut_mon': sorted(orbit_sizes),
            'number_of_orbits': len(orbit_sizes)}
    print(conf)
    report['conference6'] = conf

    with open(os.path.join(odir, 'covers_check.json'), 'w') as f:
        json.dump(report, f, indent=1, default=str)
    with open(os.path.join(odir, 'relations.json'), 'w') as f:
        json.dump(relmap, f)
    for nm, s in g6.items():
        with open(os.path.join(odir, 'g6', nm + '.g6'), 'w') as f:
            f.write(s + '\n')


if __name__ == '__main__':
    main()
