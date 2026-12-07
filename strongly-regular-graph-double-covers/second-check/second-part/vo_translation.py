#!/usr/bin/env python3
"""Does the translation group F_2^6 of VO^-(6,2) lift to the (8,2) cover, and to which group?

Usage: python3 -I vo_translation.py <bundle_dir>

In the certificate's labelling vertex x (0..63) is a vector of F_2^6 and the support is
x ~ y iff Q(x+y) = 0 for an elliptic quadratic form Q (checked below: translation invariance).
For each b we look for a switching g_b with S[x+b, y+b] S[x, y] = g_b(x) g_b(y) on all edges;
if it exists, t_b : (x, a) -> (x+b, a + h_b(x)) ((-1)^h_b = g_b) is an automorphism of the cover.
We then test whether t_b^2 is the antipodal map exactly for the non-singular b, and whether the
commutator of t_b and t_c is the antipodal map exactly when B(b, c) = 1 (B the polar form of Q).
Together these say that the lifted group (order 128, regular on the cover) is the extraspecial
group 2^{1+6} whose squaring map is Q, i.e. 2^{1+6}_-.
"""
import json
import os
import sys

import numpy as np


def main():
    d = json.load(open(os.path.join(sys.argv[1], 'certs', 'cover_64_27_10_12_8_2.json')))
    S = np.array(d['S'], dtype=np.int64)
    v = S.shape[0]
    A = (S != 0).astype(np.int64)
    inv = all(A[x ^ b, y ^ b] == A[x, y] for b in range(64) for x in range(64) for y in range(64))
    print('support invariant under x -> x+b in the certificate labelling:', inv)
    if not inv:
        return
    singular = {y for y in range(64) if A[0, y]}          # Q(y) = 0, y != 0
    Q = {b: (0 if (b == 0 or b in singular) else 1) for b in range(64)}

    def B(b, c):
        return Q[b ^ c] ^ Q[b] ^ Q[c]
    adj = [np.nonzero(A[x])[0].tolist() for x in range(v)]
    lifts = {}
    for b in range(64):
        g = [0] * v
        g[0] = 1
        stack, seen, ok = [0], {0}, True
        while stack and ok:
            x = stack.pop()
            for y in adj[x]:
                val = S[x ^ b, y ^ b] * S[x, y]
                if y not in seen:
                    g[y] = g[x] * val
                    seen.add(y)
                    stack.append(y)
                elif g[y] != g[x] * val:
                    ok = False
                    break
        if not ok:
            print('translation by', b, 'does not lift')
            return
        lifts[b] = g
    print('all 64 translations lift to the cover')

    def h(b, x):
        return 0 if lifts[b][x] == 1 else 1
    sq_ok = True
    n4 = 0
    for b in range(1, 64):
        vals = {h(b, x) ^ h(b, x ^ b) for x in range(64)}
        if len(vals) != 1:
            sq_ok = False
            continue
        s = vals.pop()
        n4 += s
        if s != Q[b]:
            sq_ok = False
    print('t_b^2 is constant and equals antipode^Q(b) for every b:', sq_ok, '(order-4 lifts:', n4, 'of 63)')
    comm_ok = True
    noncomm = 0
    for b in range(1, 64):
        for c in range(1, 64):
            vals = {h(b, x) ^ h(b, x ^ c) ^ h(c, x) ^ h(c, x ^ b) for x in range(64)}
            if len(vals) != 1:
                comm_ok = False
                continue
            s = vals.pop()
            noncomm += s
            if s != B(b, c):
                comm_ok = False
    print('[t_b, t_c] is constant and equals antipode^B(b,c) for all b, c:', comm_ok,
          '(non-commuting ordered pairs:', noncomm, ')')


if __name__ == '__main__':
    main()
