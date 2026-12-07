#!/usr/bin/env python3
"""Small finite groups as Cayley tables (elements 0..n-1, mul[a][b] = a*b).

Spec strings (factors joined by 'x' form a direct product):
  Z<n>            cyclic group of order n
  D<n>            dihedral group of order 2n
  Dic<n>          dicyclic group of order 4n (Dic2 = Q8, Dic4 = Q16)
  SD<a>_<b>_<r>   Z_a semidirect Z_b, generator of Z_b acts by x -> r*x (needs r^b = 1 mod a)
  SQ<a>_<n>       Z_a semidirect Dic<n>, Dic<n> acts through its sign character (inversion)
Example: Z3xSD13_3_3 is Z_3 x (Z_13 : Z_3), order 117.
"""
import sys


class Group:
    def __init__(self, name, n, mul, labels=None):
        self.name, self.n, self.mul = name, n, mul
        self.e = next(x for x in range(n) if all(mul[x][y] == y and mul[y][x] == y for y in range(n)))
        self.inv = [next(y for y in range(n) if mul[x][y] == self.e) for x in range(n)]
        self.labels = labels or [str(x) for x in range(n)]
        self.cyclic_order = None  # set for Z_n with natural labelling

    def check(self):
        n, mul = self.n, self.mul
        for a in range(n):
            ma = mul[a]
            for b in range(n):
                mab = mul[ma[b]]
                mb = mul[b]
                for c in range(n):
                    if mab[c] != ma[mb[c]]:
                        raise ValueError(f"{self.name}: not associative at {a},{b},{c}")
        for x in range(n):
            if mul[x][self.inv[x]] != self.e or mul[self.inv[x]][x] != self.e:
                raise ValueError("bad inverse")
        return True

    def order(self, x):
        o, y = 1, x
        while y != self.e:
            y = self.mul[y][x]
            o += 1
        return o

    def involutions(self):
        return sum(1 for x in range(self.n) if x != self.e and self.inv[x] == x)

    def is_abelian(self):
        return all(self.mul[a][b] == self.mul[b][a] for a in range(self.n) for b in range(a + 1, self.n))


def cyclic(n):
    g = Group(f"Z{n}", n, [[(a + b) % n for b in range(n)] for a in range(n)])
    g.cyclic_order = n
    return g


def dihedral(n):  # r^i s^j -> i + n*j
    def m(a, b):
        i, j, k, l = a % n, a // n, b % n, b // n
        return ((i + k) % n if j == 0 else (i - k) % n) + n * (j ^ l)
    N = 2 * n
    return Group(f"D{n}", N, [[m(a, b) for b in range(N)] for a in range(N)])


def dicyclic(n):  # a^i x^j, i in Z_2n, x^2 = a^n, x a x^-1 = a^-1 ; index i + 2n*j
    M2 = 2 * n

    def m(a, b):
        i, j, k, l = a % M2, a // M2, b % M2, b // M2
        if j == 0:
            return (i + k) % M2 + M2 * l
        if l == 0:
            return (i - k) % M2 + M2
        return (i - k + n) % M2
    N = 4 * n
    g = Group(f"Dic{n}", N, [[m(a, b) for b in range(N)] for a in range(N)])
    g.sign = [0 if x < M2 else 1 for x in range(N)]
    return g


def semidirect_cyclic(a, b, r):
    if pow(r, b, a) != 1 % a:
        raise ValueError("r^b != 1 mod a")
    pw = [pow(r, y, a) for y in range(b)]

    def m(u, v):
        x1, y1, x2, y2 = u % a, u // a, v % a, v // a
        return (x1 + pw[y1] * x2) % a + a * ((y1 + y2) % b)
    N = a * b
    return Group(f"SD{a}_{b}_{r}", N, [[m(u, v) for v in range(N)] for u in range(N)])


def semidirect_sign(a, H):
    """Z_a : H where H acts by inversion through H.sign (0/1 character)."""
    h = H.n

    def m(u, v):
        x1, h1, x2, h2 = u % a, u // a, v % a, v // a
        return (x1 + (-x2 if H.sign[h1] else x2)) % a + a * H.mul[h1][h2]
    N = a * h
    return Group(f"Z{a}:{H.name}", N, [[m(u, v) for v in range(N)] for u in range(N)])


def direct(G, H):
    n1, n2 = G.n, H.n
    N = n1 * n2
    mul = [[G.mul[u % n1][v % n1] + n1 * H.mul[u // n1][v // n1] for v in range(N)] for u in range(N)]
    return Group(f"{G.name}x{H.name}", N, mul)


def parse_factor(s):
    if s.startswith("Dic"):
        return dicyclic(int(s[3:]))
    if s.startswith("SD"):
        a, b, r = map(int, s[2:].split("_"))
        return semidirect_cyclic(a, b, r)
    if s.startswith("SQa"):  # Z_a : Dic<n> acting through the a-exponent parity (n even; kernel <a^2, x>)
        a, n = map(int, s[3:].split("_"))
        H = dicyclic(n)
        H.sign = [(x % (2 * n)) % 2 for x in range(H.n)]
        return semidirect_sign(a, H)
    if s.startswith("SQ"):
        a, n = map(int, s[2:].split("_"))
        return semidirect_sign(a, dicyclic(n))
    if s.startswith("D"):
        return dihedral(int(s[1:]))
    if s.startswith("Z"):
        return cyclic(int(s[1:]))
    if s == "S3":
        return dihedral(3)
    raise ValueError(s)


def parse(spec):
    fs = spec.split("x")
    G = parse_factor(fs[0])
    for f in fs[1:]:
        G = direct(G, parse_factor(f))
    G.name = spec
    return G


if __name__ == "__main__":
    for spec in sys.argv[1:]:
        G = parse(spec)
        G.check()
        print(spec, "order", G.n, "abelian", G.is_abelian(), "involutions", G.involutions(),
              "max element order", max(G.order(x) for x in range(G.n)))
