#!/usr/bin/env python3
"""Separately written reduction for T(n), n even, lambda1 > lambda2 (no code shared with src/).

Derivation (see second-check/README.md).  Let S be a signing of T(n) with S^2 = kI + lS,
k = 2(n-2), lambda = n-2, l = lambda1 - lambda2 > 0, l even (n even), s = l/2.
Restrict S to a star clique C_a (m = n-1 vertices): M = J - I - 2A' after any switching.
For x != y in C_a the only common neighbour outside C_a is z = {b,c}, so
    (M^2 - lM)_xy = -S_xz S_zy  in {+1,-1}.
Mod 4 this forces (M^2 - lM)_xy = chi * (-1)^(d_x + d_y), chi = +1 if 2*lambda2 - 1 = 1 (mod 4)
(lambda2 odd) and chi = -1 if lambda2 even.  Switching by (-1)^(d_x) gives a Seidel matrix T with
    T^2 - lT = (n-2-chi) I + chi J,
so T commutes with J, T = J - I - 2A with A regular of degree d, and
    A^2 + (s+1) A = t I + (d - t) J,  t = (2*lambda2 - 1 - chi)/4,
i.e. A is empty/complete or a strongly regular graph SRG(n-1, d, d-t-s-1, d-t).
This script lists, for even n <= N, the admissible parameter sets (integral u and multiplicity m1)
other than (n-3,1) and tests the basic feasibility of such an A (integral, nonnegative eigenvalue
multiplicities; 0 <= lambda_A, mu_A; trivial graphs handled separately).

Usage: python3 -I tn_reduction.py [N]
"""
import math
import sys
from fractions import Fraction


def isq(x):
    if x < 0:
        return None
    r = math.isqrt(x)
    return r if r * r == x else None


def feasible_A(m, s, t):
    """Is there d such that a graph A on m vertices with A^2 + (s+1)A = tI + (d-t)J passes basic checks?"""
    sols = []
    for d in range(0, m):
        lamA, muA = d - t - s - 1, d - t
        if d == 0:
            if t == 0:
                sols.append(('empty', d))
            continue
        if d == m - 1:
            # complete graph: A^2 + (s+1)A = (m-2)J + I - ... ; requires t = -s and lamA = m-2
            if t == -s:
                sols.append(('complete', d))
            continue
        if lamA < 0 or muA < 0 or lamA > d - 1 or muA > d:
            continue
        if d * (d - lamA - 1) != (m - 1 - d) * muA:
            continue
        if muA == 0:
            continue  # disjoint union of cliques: would need t + s = 0, trivial
        disc = (s + 1) ** 2 + 4 * t
        D = isq(disc)
        if D is None:
            # conference-type: equal multiplicities (m-1)/2 and trace condition
            if (m - 1) % 2 == 0 and Fraction(d) == Fraction((m - 1) * (s + 1), 2):
                sols.append(('conference', d))
            continue
        th1 = Fraction(-(s + 1) + D, 2)
        th2 = Fraction(-(s + 1) - D, 2)
        # f + g = m - 1, d + f th1 + g th2 = 0
        if th1 == th2:
            continue
        f = (-(d) - (m - 1) * th2) / (th1 - th2)
        g = (m - 1) - f
        if f.denominator == 1 and g.denominator == 1 and f >= 0 and g >= 0:
            sols.append(('srg', d, (m, d, lamA, muA), (int(f), int(g))))
    return sols


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    tested = 0
    survivors = []
    examples = []
    for n in range(6, N + 1, 2):
        v, k, lam = n * (n - 1) // 2, 2 * (n - 2), n - 2
        for lam2 in range(0, lam // 2):
            if lam2 == 1:
                continue
            lam1 = lam - lam2
            l = lam1 - lam2
            u = isq(l * l + 4 * k)
            if u is None:
                continue
            if ((u - l) * v) % (2 * u) != 0:
                continue
            tested += 1
            s = l // 2
            chi = 1 if lam2 % 2 == 1 else -1
            t4 = 2 * lam2 - 1 - chi
            assert t4 % 4 == 0
            t = t4 // 4
            sols = feasible_A(n - 1, s, t)
            if sols:
                survivors.append((n, lam1, lam2, sols))
            if len(examples) < 6:
                examples.append((n, lam1, lam2, l, u, s, t, sols))
    print('admissible even-n parameter sets (n <=', N, ', excluding (n-3,1)):', tested)
    print('first few:', examples)
    print('survivors of the star-clique reduction:', survivors)


if __name__ == '__main__':
    main()
