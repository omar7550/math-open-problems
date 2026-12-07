#!/usr/bin/env python3
"""Build a packing file from group elements g = (m, s, t) of the normaliser of alpha:
g : (r,x) -> (s[r], m*x + t[r]) on vertices 7r+x, 49 -> 49; copy = g(H0).

usage: mk_general.py <hosi_z7.edges> <out.sol> spec [spec ...]
  spec "chain:m:s:t:K"  -> the K copies beta^k(H0), k = 0..K-1
  spec "copy:m:s:t"     -> the single copy g(H0)
Prints invariants of the leftover graph.
"""
import sys


def perm_of(m, s, t):
    m = int(m)
    s = [int(c) for c in s]
    t = [int(c) for c in t]
    p = [0] * 50
    for r in range(7):
        for x in range(7):
            p[7 * r + x] = 7 * s[r] + (m * x + t[r]) % 7
    p[49] = 49
    if sorted(p) != list(range(50)):
        raise SystemExit("not a permutation")
    return p


def main():
    fe, out = sys.argv[1], sys.argv[2]
    H0 = [tuple(map(int, l.split())) for l in open(fe)]
    copies = []
    for spec in sys.argv[3:]:
        parts = spec.split(":")
        if parts[0] == "chain":
            p = perm_of(parts[1], parts[2], parts[3])
            cur = list(H0)
            for _ in range(int(parts[4])):
                copies.append(list(cur))
                cur = [(p[u], p[v]) for (u, v) in cur]
        elif parts[0] == "copy":
            p = perm_of(parts[1], parts[2], parts[3])
            copies.append([(p[u], p[v]) for (u, v) in H0])
        else:
            raise SystemExit("bad spec " + spec)
    with open(out, "w") as f:
        f.write("%d\n" % len(copies))
        for c in copies:
            f.write(" ".join("%d %d" % e for e in c) + "\n")
        f.write("# specs: " + " ".join(sys.argv[3:]) + "\n")
    used = set()
    for c in copies:
        for (u, v) in c:
            used.add((min(u, v), max(u, v)))
    print("copies:", len(copies), "union size:", len(used), "expected", 175 * len(copies))
    adj = [set() for _ in range(50)]
    for u in range(50):
        for v in range(u + 1, 50):
            if (u, v) not in used:
                adj[u].add(v)
                adj[v].add(u)
    c3 = sum(1 for u in range(50) for v in adj[u] if v > u for w in adj[v] if w > v and w in adj[u])
    c4 = sum(len(adj[u] & adj[w]) * (len(adj[u] & adj[w]) - 1) // 2 for u in range(50) for w in range(u + 1, 50)) // 2
    comp = [-1] * 50
    nc = 0
    for i in range(50):
        if comp[i] < 0:
            st = [i]
            comp[i] = nc
            while st:
                a = st.pop()
                for b in adj[a]:
                    if comp[b] < 0:
                        comp[b] = nc
                        st.append(b)
            nc += 1
    print("leftover: %d edges, degree set %s, C3=%d, C4=%d, components %s" % (
        sum(len(a) for a in adj) // 2, sorted(set(len(a) for a in adj)), c3, c4,
        sorted([comp.count(c) for c in range(nc)], reverse=True)))


if __name__ == "__main__":
    main()
