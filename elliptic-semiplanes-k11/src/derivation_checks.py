#!/usr/bin/env python3
"""Checks of two necessary conditions for an m-fold girth-6 cover of a symmetric
2-(v,k,lam) design with lam = m (an elliptic semiplane with classes of size m).

1. N N^T = A := k I + J - (I_v tensor J_m).  Spectrum of A, checked by exact integer
   identities: k^2 (once), k - m (v - 1 times), k (v(m-1) times); so det A =
   k^(2+v(m-1)) (k-m)^(v-1) must be a square.  Beyond the determinant, A must be
   rationally congruent to the identity: the Hasse invariants c_p(A) = prod_{i<j}
   (d_i,d_j)_p of a rational diagonalisation must all be +1.  (This is the Bose-Connor
   type condition.)  The Hasse code is validated on Bruck-Ryser-Chowla cases.
   The identity N N^T = A is also checked on an explicit cover (Baker's 45_7 witness).
2. For a regular Z_p lift with voltages g_ic, M = (zeta^(g_ic)) restricted to the
   incidences satisfies M M* = k I.  Checked numerically on the Baker Z_3 witness.  For
   p = 5, k = 11 an element alpha of Z[zeta_5] with alpha * conj(alpha) = 11 is exhibited,
   so the norm condition gives no obstruction.

usage: derivation_checks.py [BAKER_ZM_VOLTAGES_JSON] [BAKER_SM_VOLTAGES_JSON]
"""
import cmath
import itertools
import json
import math
import sys
from fractions import Fraction


def cover_gram(v, k, m):
    n = v * m
    return [[(k if i == j else 0) + 1 - (1 if i // m == j // m else 0) for j in range(n)] for i in range(n)]


def matmul(A, B):
    n = len(A)
    Bt = list(zip(*B))
    return [[sum(x * y for x, y in zip(r, c)) for c in Bt] for r in A]


def spectrum_check(v, k, m):
    A = cover_gram(v, k, m)
    n = v * m
    ones = all(sum(r) == k * k for r in A)

    def shift(s):
        return [[A[i][j] - (s if i == j else 0) for j in range(n)] for i in range(n)]
    P = matmul(matmul(shift(k), shift(k - m)), shift(k * k))
    minpoly = all(x == 0 for r in P for x in r)
    tr = sum(A[i][i] for i in range(n))
    tr2 = sum(A[i][j] * A[j][i] for i in range(n) for j in range(n))
    exp_tr = k * k + (v - 1) * (k - m) + v * (m - 1) * k
    exp_tr2 = k ** 4 + (v - 1) * (k - m) ** 2 + v * (m - 1) * k * k
    det = k ** (2 + v * (m - 1)) * (k - m) ** (v - 1)
    r = math.isqrt(det)
    return {"row_sums_k2": ones, "minimal_polynomial_ok": minpoly, "trace_ok": tr == exp_tr,
            "trace_sq_ok": tr2 == exp_tr2, "det_is_square": r * r == det}


def ldl_diagonal(A):
    """Exact diagonalisation of a positive definite integer matrix (no pivoting needed)."""
    n = len(A)
    M = [[Fraction(x) for x in r] for r in A]
    d = []
    for i in range(n):
        p = M[i][i]
        assert p > 0
        d.append(p)
        for r in range(i + 1, n):
            if M[r][i] != 0:
                f = M[r][i] / p
                Mi, Mr = M[i], M[r]
                for c in range(i, n):
                    if Mi[c] != 0:
                        Mr[c] -= f * Mi[c]
    return d


def squarefree_part(fr):
    n = fr.numerator * fr.denominator
    s, p = 1, 2
    sign = -1 if n < 0 else 1
    n = abs(n)
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e % 2:
            s *= p
        p += 1
    return sign * s * n


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def hilbert(a, b, p):
    def split(x):
        e = 0
        while x % p == 0:
            x //= p
            e += 1
        return e, x
    al, u = split(a)
    be, w = split(b)
    if p == 2:
        eps = lambda x: ((x - 1) // 2) % 2  # noqa: E731
        om = lambda x: ((x * x - 1) // 8) % 2  # noqa: E731
        return -1 if (eps(u) * eps(w) + al * om(w) + be * om(u)) % 2 else 1
    r = 1
    if al % 2 and be % 2 and ((p - 1) // 2) % 2:
        r = -r
    if be % 2:
        r *= legendre(u, p)
    if al % 2:
        r *= legendre(w, p)
    return r


def primes_of(n):
    n = abs(n)
    out, p = set(), 2
    while p * p <= n:
        while n % p == 0:
            out.add(p)
            n //= p
        p += 1
    if n > 1:
        out.add(n)
    return out


def hasse_invariants(d):
    sq = [squarefree_part(x) for x in d]
    ps = {2}
    for s in sq:
        ps |= primes_of(s)
    res = {}
    for p in sorted(ps):
        c, D = 1, 1
        for s in sq:
            c *= hilbert(D, s, p)
            D = squarefree_part(Fraction(D * s))
        res[p] = c
    disc = 1
    for s in sq:
        disc = squarefree_part(Fraction(disc * s))
    return res, disc


def congruent_to_identity(A):
    d = ldl_diagonal(A)
    inv, disc = hasse_invariants(d)
    return {"disc_squarefree": disc, "hasse": {str(p): c for p, c in inv.items()},
            "congruent_to_identity": disc == 1 and all(c == 1 for c in inv.values())}


def design_gram(v, k, lam):
    return [[(k - lam if i == j else 0) + lam for j in range(v)] for i in range(v)]


def main():
    out = {}
    # validation of the Hasse code on Bruck-Ryser-Chowla
    brc = {}
    expected = {(7, 3, 1): True, (11, 5, 2): True, (16, 6, 2): True, (13, 4, 1): True, (21, 5, 1): True,
                (43, 7, 1): False, (22, 7, 2): False, (29, 8, 2): False, (111, 11, 1): True, (15, 7, 3): True,
                (23, 11, 5): True, (45, 12, 3): True, (56, 11, 2): True, (37, 9, 2): True}
    for (v, k, lam), exp in expected.items():
        got = congruent_to_identity(design_gram(v, k, lam))["congruent_to_identity"]
        brc["%d,%d,%d" % (v, k, lam)] = {"expected": exp, "got": got}
    out["brc_validation"] = brc
    out["brc_validation_ok"] = all(x["expected"] == x["got"] for x in brc.values())
    print("BRC validation of the Hasse code:", out["brc_validation_ok"], brc, flush=True)
    for name, (v, k, m) in {"Baker_45_7": (15, 7, 3), "Mathon_135_12": (45, 12, 3), "target_115_11": (23, 11, 5),
                            "typeD_78_9": (13, 9, 6), "typeL_120_11": (12, 11, 10), "typeC_121_11": (11, 11, 11),
                            "biplane_lift_112_11": (56, 11, 2), "biplane_lift_22_5": (11, 5, 2),
                            "typeL_order6_35_6": (7, 6, 5)}.items():
        res = spectrum_check(v, k, m)
        if k == m:
            res["note"] = "k = m: the eigenvalue k - m is 0, the form is singular, no congruence test"
        else:
            res.update(congruent_to_identity(cover_gram(v, k, m)))
        out[name] = res
        print(name, (v, k, m), json.dumps(res), flush=True)
    # explicit covers
    for path in sys.argv[1:]:
        w = json.load(open(path))
        m, k = w["m"], w["k"]
        v = len(w["rows"])
        N = [[0] * (v * m) for _ in range(v * m)]
        for key, p in w["perms"].items():
            i, c = map(int, key.split(","))
            for a in range(m):
                N[m * i + a][m * c + p[a]] = 1
        G = matmul(N, [list(r) for r in zip(*N)])
        ok = G == cover_gram(v, k, m)
        rec = {"NNT_equals_A": ok}
        cyc = all(all((p[a] - a) % m == (p[0]) % m for a in range(m)) for p in w["perms"].values())
        if cyc:
            z = cmath.exp(2j * cmath.pi / m)
            worst = 0.0
            for e in range(1, m):
                Mx = [[0j] * v for _ in range(v)]
                for key, p in w["perms"].items():
                    i, c = map(int, key.split(","))
                    Mx[i][c] = z ** (e * p[0])
                for i in range(v):
                    for j in range(v):
                        s = sum(Mx[i][c] * Mx[j][c].conjugate() for c in range(v))
                        worst = max(worst, abs(s - (k if i == j else 0)))
            rec["character_matrix_MMstar_minus_kI_max_abs"] = worst
        out[path.split("/")[-1]] = rec
        print(path.split("/")[-1], rec, flush=True)
    # alpha in Z[zeta_5] with alpha * conj(alpha) = 11
    z = cmath.exp(2j * cmath.pi / 5)
    found = None
    for co in itertools.product(range(-3, 4), repeat=4):
        vals = [abs(sum(c * (z ** (e * t)) for t, c in enumerate(co))) ** 2 for e in (1, 2)]
        if all(abs(x - 11) < 1e-9 for x in vals):
            found = co
            break
    out["alpha_in_Z_zeta5_with_norm_11"] = found
    print("alpha = sum c_t zeta^t with c =", found, "has alpha*conj(alpha) = 11 in both real embeddings")
    json.dump(out, open("out/derivation_checks.json", "w"), indent=1)


if __name__ == "__main__":
    main()
