#!/usr/bin/env python3
"""Build explicit edge lists for the copies beta^k(H0), k = 0..K-1, where H0 is the
Hoffman-Singleton graph in Z_7 coordinates (out/hosi_z7.edges) and
beta : (r,x) -> (s[r], m*x + t[r]) on vertices 7r+x, 49 -> 49.

usage: mk_packing.py <hosi_z7.edges> m s t K <out.sol>
Also reports the leftover graph (complement of the union).
"""
import sys


def main():
    fe, m, s, t, K, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], int(sys.argv[5]), sys.argv[6]
    s = [int(c) for c in s]
    t = [int(c) for c in t]
    beta = [0] * 50
    for r in range(7):
        for x in range(7):
            beta[7 * r + x] = 7 * s[r] + (m * x + t[r]) % 7
    beta[49] = 49
    if sorted(beta) != list(range(50)):
        raise SystemExit("beta is not a permutation")
    H0 = []
    for line in open(fe):
        u, v = map(int, line.split())
        H0.append((u, v))
    copies = []
    cur = list(H0)
    for k in range(K):
        copies.append(list(cur))
        cur = [(beta[u], beta[v]) for (u, v) in cur]
    with open(out, "w") as f:
        f.write("%d\n" % K)
        for c in copies:
            f.write(" ".join("%d %d" % e for e in c) + "\n")
        f.write("# beta: " + " ".join(map(str, beta)) + "\n")
    # order and cycle type of beta
    seen = [False] * 50
    cyc = []
    for i in range(50):
        if not seen[i]:
            L = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = beta[j]
                L += 1
            cyc.append(L)
    print("beta cycle type:", sorted(cyc, reverse=True))
    used = set()
    for c in copies:
        for (u, v) in c:
            used.add((min(u, v), max(u, v)))
    print("union size:", len(used), "expected", 175 * K)
    left = [(u, v) for u in range(50) for v in range(u + 1, 50) if (u, v) not in used]
    adj = [set() for _ in range(50)]
    for (u, v) in left:
        adj[u].add(v)
        adj[v].add(u)
    degs = sorted(set(len(a) for a in adj))
    c3 = sum(1 for u in range(50) for v in adj[u] if v > u for w in adj[v] if w > v and w in adj[u])
    c4x2 = 0
    for u in range(50):
        for w in range(u + 1, 50):
            c = len(adj[u] & adj[w])
            c4x2 += c * (c - 1) // 2
    print("leftover: %d edges, degree set %s, C3=%d, C4=%d" % (len(left), degs, c3, c4x2 // 2))
    # connected components of leftover
    comp = [-1] * 50
    nc = 0
    for i in range(50):
        if comp[i] < 0:
            stack = [i]
            comp[i] = nc
            while stack:
                a = stack.pop()
                for b in adj[a]:
                    if comp[b] < 0:
                        comp[b] = nc
                        stack.append(b)
            nc += 1
    print("leftover components:", sorted([comp.count(c) for c in range(nc)], reverse=True))


if __name__ == "__main__":
    main()
