#!/usr/bin/env python3
"""Exact integer and exhaustive combinatorial verifier for:
'Refuting the Balister-Lehel-Schelp Bipartite-Chord Conjecture at Diameter Four
and Classifying Bipartite Chords of High-Degree Diameter-Four Trees'.

Pure Python 3 standard library; exact integer arithmetic only (no floats, no
true division, no assertions).

What this script verifies:
  1. Exact bipartite-chord orbit classification for T_Delta (4 <= Delta <= 10:
     exactly 4 automorphism orbits, whose 4 chord-added graphs are pairwise
     non-isomorphic) and U_Delta (4 <= Delta <= 10: exactly 2 orbits, pairwise
     non-isomorphic).
  2. Explicit graph isomorphisms witnessing U_Delta + e1^U ~= (T_Delta + e1) - x1'
     and U_Delta + e2^U ~= (T_Delta + e1) - x2 for 4 <= Delta <= 12.
  3. Exact finite-graph verification of G1(Delta) on 2*Delta vertices
     (4 <= Delta <= 10): regularity, exact exhaustive backtracking non-existence
     of T_Delta + e2 and T_Delta + e3 in both colors, and explicit edge-verified
     embeddings of T_Delta, T_Delta + e1, T_Delta + e4, U_Delta + e1^U, and
     U_Delta + e2^U in G1(Delta).
  4. Exact finite-graph verification of G2(Delta) on 2*Delta - 1 vertices
     (even 6 <= Delta <= 14): simplicity, exact red/blue degree sequences,
     exact exhaustive backtracking non-existence of T_Delta + e4 in both colors,
     and explicit edge-verified embeddings of T_Delta and T_Delta + e1 in G2(Delta).
  5. Exact integer verification of the listed arithmetic threshold inequalities
     in the proofs of Theorems 1.1 (Delta >= 23), 1.2 (Delta >= 32), 1.3
     (Delta >= 34), and Corollary 1.4 (Delta >= 32) for Delta <= 200, plus the
     proof-threshold boundary at Delta_0 - 1 where each controlling inequality
     stops holding.
"""

import sys


def fail(msg):
    sys.stderr.write("VERIFICATION FAILURE: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def add_edge(adj, u, v):
    if u == v:
        fail("self-loop attempted on vertex " + str(u))
    adj[u] |= 1 << v
    adj[v] |= 1 << u


def edge_count(adj):
    total = 0
    for mask in adj:
        total += mask.bit_count()
    check(total % 2 == 0, "odd sum of degrees")
    return total // 2


def complement_adj(n, adj):
    full = (1 << n) - 1
    return [(full ^ adj[i]) & ~(1 << i) for i in range(n)]


def check_simple_symmetric(n, adj, label):
    check(len(adj) == n, label + ": wrong adjacency length")
    for u in range(n):
        check((adj[u] & (1 << u)) == 0, label + ": self-loop at " + str(u))
        for v in range(u + 1, n):
            uv = (adj[u] >> v) & 1
            vu = (adj[v] >> u) & 1
            check(uv == vu, label + ": asymmetric adjacency between " + str(u) + "," + str(v))


def verify_embedding(n_pat, pat_adj, n_host, host_adj, mapping, label):
    """Verify mapping is an injective graph homomorphism from pat into host."""
    check(len(mapping) == n_pat, label + ": mapping length mismatch")
    seen = set()
    for u in range(n_pat):
        hu = mapping[u]
        check(0 <= hu < n_host, label + ": target out of range")
        check(hu not in seen, label + ": mapping not injective")
        seen.add(hu)
    for u in range(n_pat):
        for v in range(u + 1, n_pat):
            if (pat_adj[u] >> v) & 1:
                hu = mapping[u]
                hv = mapping[v]
                check(((host_adj[hu] >> hv) & 1) == 1, label + ": missing image edge")


def verify_isomorphism(n, adj1, adj2, mapping, label):
    """Verify mapping is an exact graph isomorphism between adj1 and adj2."""
    check(len(mapping) == n, label + ": bijection length mismatch")
    check(len(set(mapping)) == n, label + ": mapping not bijective")
    for u in range(n):
        hu = mapping[u]
        check(0 <= hu < n, label + ": target out of range")
        for v in range(u + 1, n):
            e1 = (adj1[u] >> v) & 1
            e2 = (adj2[hu] >> mapping[v]) & 1
            check(e1 == e2, label + ": non-isomorphic edge pair")


def graphs_isomorphic(n, adj1, adj2):
    """Exact backtracking graph isomorphism test (exact on small orders)."""
    if len(adj1) != n or len(adj2) != n:
        return False
    deg1 = [m.bit_count() for m in adj1]
    deg2 = [m.bit_count() for m in adj2]
    if sorted(deg1) != sorted(deg2):
        return False
    # Invariant signature: (deg(u), sorted neighbor degrees)
    sig1 = [(deg1[u], tuple(sorted(deg1[v] for v in range(n) if (adj1[u] >> v) & 1))) for u in range(n)]
    sig2 = [(deg2[u], tuple(sorted(deg2[v] for v in range(n) if (adj2[u] >> v) & 1))) for u in range(n)]
    if sorted(sig1) != sorted(sig2):
        return False

    # Group candidates by signature and order vertices by smallest candidate bucket
    buckets = {}
    for v in range(n):
        buckets.setdefault(sig2[v], []).append(v)
    order = sorted(range(n), key=lambda u: (len(buckets[sig1[u]]), -deg1[u], u))

    mapping = [-1] * n
    used = [False] * n

    def backtrack(idx):
        if idx == n:
            return True
        u = order[idx]
        for v in buckets[sig1[u]]:
            if used[v]:
                continue
            ok = True
            for prev_idx in range(idx):
                pu = order[prev_idx]
                pv = mapping[pu]
                if ((adj1[u] >> pu) & 1) != ((adj2[v] >> pv) & 1):
                    ok = False
                    break
            if ok:
                mapping[u] = v
                used[v] = True
                if backtrack(idx + 1):
                    return True
                used[v] = False
                mapping[u] = -1
        return False

    return backtrack(0)


# ---------------------------------------------------------------------------
# Tree constructors: T_Delta = T(2, 1; Delta - 2) and U_Delta = T(1, 1; Delta - 2)
# ---------------------------------------------------------------------------

def build_T_delta(delta, chord=None):
    """Build T_Delta (or T_Delta + chord).
    Vertex numbering:
      0 = c
      1 = b1, 2 = b2
      3..delta = y_1..y_{delta-2}  (V2 = {1..delta})
      delta+1 = x1, delta+2 = x1', delta+3 = x2  (V1 = {0, delta+1, delta+2, delta+3})
    """
    n = delta + 4
    adj = [0] * n
    c = 0
    b1, b2 = 1, 2
    y_list = list(range(3, delta + 1))
    x1, x1p, x2 = delta + 1, delta + 2, delta + 3
    for w in range(1, delta + 1):
        add_edge(adj, c, w)
    add_edge(adj, b1, x1)
    add_edge(adj, b1, x1p)
    add_edge(adj, b2, x2)
    if chord is not None:
        u, v = chord
        add_edge(adj, u, v)
    v1 = [c, x1, x1p, x2]
    v2 = [b1, b2] + y_list
    return n, adj, v1, v2, {"c": c, "b1": b1, "b2": b2, "y": y_list, "x1": x1, "x1p": x1p, "x2": x2}


def build_U_delta(delta, chord=None):
    """Build U_Delta = T(1, 1; Delta - 2) (or U_Delta + chord).
    Vertex numbering:
      0 = c
      1 = b1, 2 = b2
      3..delta = y_1..y_{delta-2}  (V2 = {1..delta})
      delta+1 = x1, delta+2 = x2   (V1 = {0, delta+1, delta+2})
    """
    n = delta + 3
    adj = [0] * n
    c = 0
    b1, b2 = 1, 2
    y_list = list(range(3, delta + 1))
    x1, x2 = delta + 1, delta + 2
    for w in range(1, delta + 1):
        add_edge(adj, c, w)
    add_edge(adj, b1, x1)
    add_edge(adj, b2, x2)
    if chord is not None:
        u, v = chord
        add_edge(adj, u, v)
    v1 = [c, x1, x2]
    v2 = [b1, b2] + y_list
    return n, adj, v1, v2, {"c": c, "b1": b1, "b2": b2, "y": y_list, "x1": x1, "x2": x2}


# ---------------------------------------------------------------------------
# Check 1: Bipartite-chord orbit classification for T_Delta and U_Delta
# ---------------------------------------------------------------------------

def verify_chord_orbits():
    print("[1/5] Verifying bipartite-chord automorphism orbits for T_Delta and U_Delta (4 <= Delta <= 10)...")
    for delta in range(4, 11):
        # --- T_Delta ---
        n, adj, v1, v2, idx = build_T_delta(delta)
        check_simple_symmetric(n, adj, f"T_{delta}")
        check(edge_count(adj) == n - 1, f"T_{delta} not a tree by edge count")
        # Verify bipartition
        for part in (v1, v2):
            for i in range(len(part)):
                for j in range(i + 1, len(part)):
                    check(((adj[part[i]] >> part[j]) & 1) == 0, f"T_{delta} bipartition violation")
        # Enumerate all bipartite non-edges
        chords = []
        for u in v1:
            for v in v2:
                if ((adj[u] >> v) & 1) == 0:
                    chords.append((u, v))
        check(len(chords) == 3 * delta - 3, f"T_{delta} wrong bipartite chord count")

        # Generators of Aut(T_Delta): swap(x1, x1'), adjacent transpositions on y_list
        gens = []
        # Swap x1 <-> x1'
        p_swap = list(range(n))
        p_swap[idx["x1"]], p_swap[idx["x1p"]] = idx["x1p"], idx["x1"]
        verify_isomorphism(n, adj, adj, p_swap, f"Aut(T_{delta}) swap x1,x1'")
        gens.append(p_swap)
        # Adjacent transpositions on y_list
        y_list = idx["y"]
        for i in range(len(y_list) - 1):
            p_y = list(range(n))
            p_y[y_list[i]], p_y[y_list[i + 1]] = y_list[i + 1], y_list[i]
            verify_isomorphism(n, adj, adj, p_y, f"Aut(T_{delta}) swap y")
            gens.append(p_y)

        # Compute orbits of chords under generated subgroup
        chord_set = set(chords)
        unvisited = set(chords)
        orbits = []
        while unvisited:
            start = min(unvisited)
            queue = [start]
            orb = {start}
            unvisited.remove(start)
            while queue:
                u, v = queue.pop()
                for g in gens:
                    img = (g[u], g[v])
                    check(img in chord_set, "automorphism left bipartite chord set")
                    if img not in orb:
                        orb.add(img)
                        unvisited.remove(img)
                        queue.append(img)
            orbits.append(orb)

        check(len(orbits) == 4, f"T_{delta}: expected 4 orbits, got {len(orbits)}")
        expected_reps = [
            ("e1", (idx["x1"], idx["y"][0]), 2 * (delta - 2)),
            ("e2", (idx["x1"], idx["b2"]), 2),
            ("e3", (idx["x2"], idx["y"][0]), delta - 2),
            ("e4", (idx["x2"], idx["b1"]), 1),
        ]
        rep_graphs = []
        matched_orbits = set()
        for name, rep, exp_size in expected_reps:
            found_idx = -1
            for oi, orb in enumerate(orbits):
                if rep in orb:
                    found_idx = oi
                    check(len(orb) == exp_size, f"T_{delta} {name}: wrong orbit size {len(orb)} != {exp_size}")
                    break
            check(found_idx != -1 and found_idx not in matched_orbits, f"T_{delta} {name}: orbit mismatch")
            matched_orbits.add(found_idx)
            _, g_adj, _, _, _ = build_T_delta(delta, chord=rep)
            rep_graphs.append((name, g_adj))
        # Verify the 4 representative graphs are pairwise NON-isomorphic
        for i in range(4):
            for j in range(i + 1, 4):
                iso = graphs_isomorphic(n, rep_graphs[i][1], rep_graphs[j][1])
                check(not iso, f"T_{delta}: {rep_graphs[i][0]} and {rep_graphs[j][0]} unexpectedly isomorphic")

        # --- U_Delta ---
        ns, adjs, sv1, sv2, sidx = build_U_delta(delta)
        check_simple_symmetric(ns, adjs, f"U_{delta}")
        check(edge_count(adjs) == ns - 1, f"U_{delta} not a tree by edge count")
        schords = []
        for u in sv1:
            for v in sv2:
                if ((adjs[u] >> v) & 1) == 0:
                    schords.append((u, v))
        check(len(schords) == 2 * delta - 2, f"U_{delta} wrong bipartite chord count")

        sgens = []
        p_br = list(range(ns))
        p_br[sidx["b1"]], p_br[sidx["b2"]] = sidx["b2"], sidx["b1"]
        p_br[sidx["x1"]], p_br[sidx["x2"]] = sidx["x2"], sidx["x1"]
        verify_isomorphism(ns, adjs, adjs, p_br, f"Aut(U_{delta}) swap branches")
        sgens.append(p_br)
        sy = sidx["y"]
        for i in range(len(sy) - 1):
            p_y = list(range(ns))
            p_y[sy[i]], p_y[sy[i + 1]] = sy[i + 1], sy[i]
            verify_isomorphism(ns, adjs, adjs, p_y, f"Aut(U_{delta}) swap y")
            sgens.append(p_y)

        schord_set = set(schords)
        sunvis = set(schords)
        sorbits = []
        while sunvis:
            start = min(sunvis)
            queue = [start]
            orb = {start}
            sunvis.remove(start)
            while queue:
                u, v = queue.pop()
                for g in sgens:
                    img = (g[u], g[v])
                    check(img in schord_set, "automorphism left U_Delta chord set")
                    if img not in orb:
                        orb.add(img)
                        sunvis.remove(img)
                        queue.append(img)
            sorbits.append(orb)

        check(len(sorbits) == 2, f"U_{delta}: expected 2 orbits, got {len(sorbits)}")
        sexp = [
            ("e1^U", (sidx["x1"], sidx["y"][0]), 2 * (delta - 2)),
            ("e2^U", (sidx["x1"], sidx["b2"]), 2),
        ]
        srep_graphs = []
        smatched = set()
        for name, rep, exp_size in sexp:
            found_idx = -1
            for oi, orb in enumerate(sorbits):
                if rep in orb:
                    found_idx = oi
                    check(len(orb) == exp_size, f"U_{delta} {name}: wrong orbit size")
                    break
            check(found_idx != -1 and found_idx not in smatched, f"U_{delta} {name}: orbit mismatch")
            smatched.add(found_idx)
            _, sg_adj, _, _, _ = build_U_delta(delta, chord=rep)
            srep_graphs.append((name, sg_adj))
        check(not graphs_isomorphic(ns, srep_graphs[0][1], srep_graphs[1][1]),
              f"U_{delta}: e1^U and e2^U unexpectedly isomorphic")

    print("  OK: T_Delta has exactly 4 non-isomorphic bipartite chord orbits and U_Delta has exactly 2 (4 <= Delta <= 10).")


# ---------------------------------------------------------------------------
# Check 2: Subgraph isomorphisms for Corollary 1.4
# ---------------------------------------------------------------------------

def induced_delete_vertex(n, adj, drop_v):
    """Return (n - 1, new_adj, old_to_new) after deleting drop_v."""
    old_to_new = {}
    new_idx = 0
    for u in range(n):
        if u != drop_v:
            old_to_new[u] = new_idx
            new_idx += 1
    new_adj = [0] * (n - 1)
    for u in range(n):
        if u == drop_v:
            continue
        nu = old_to_new[u]
        for v in range(u + 1, n):
            if v == drop_v:
                continue
            if (adj[u] >> v) & 1:
                add_edge(new_adj, nu, old_to_new[v])
    return n - 1, new_adj, old_to_new


def verify_corollary_subgraphs():
    print("[2/5] Verifying Corollary 1.4 exact isomorphisms U_Delta + e_i^U ~= (T_Delta + e1) - v (4 <= Delta <= 12)...")
    for delta in range(4, 13):
        nt, _, _, _, tidx = build_T_delta(delta)
        _, h1_adj, _, _, _ = build_T_delta(delta, chord=(tidx["x1"], tidx["y"][0]))

        ns, _, _, _, sidx = build_U_delta(delta)
        _, se1_adj, _, _, _ = build_U_delta(delta, chord=(sidx["x1"], sidx["y"][0]))
        _, se2_adj, _, _, _ = build_U_delta(delta, chord=(sidx["x1"], sidx["b2"]))

        # Isomorphism 1: U_Delta + e1^U -> (T_Delta + e1) - x1'
        n1, sub1, o2n1 = induced_delete_vertex(nt, h1_adj, tidx["x1p"])
        check(n1 == ns, "vertex count mismatch for H1 - x1'")
        map1 = [0] * ns
        map1[sidx["c"]] = o2n1[tidx["c"]]
        map1[sidx["b1"]] = o2n1[tidx["b1"]]
        map1[sidx["b2"]] = o2n1[tidx["b2"]]
        for i in range(delta - 2):
            map1[sidx["y"][i]] = o2n1[tidx["y"][i]]
        map1[sidx["x1"]] = o2n1[tidx["x1"]]
        map1[sidx["x2"]] = o2n1[tidx["x2"]]
        verify_isomorphism(ns, se1_adj, sub1, map1, f"Delta={delta} U+e1^U ~= H1-x1'")

        # Isomorphism 2: U_Delta + e2^U -> (T_Delta + e1) - x2
        # Relabeling: (b1, b2, y1, y2..y_{d-2}, x1, x2) <- (y1, b1, b2, y2..y_{d-2}, x1, x1')
        n2, sub2, o2n2 = induced_delete_vertex(nt, h1_adj, tidx["x2"])
        check(n2 == ns, "vertex count mismatch for H1 - x2")
        map2 = [0] * ns
        map2[sidx["c"]] = o2n2[tidx["c"]]
        map2[sidx["b1"]] = o2n2[tidx["y"][0]]
        map2[sidx["b2"]] = o2n2[tidx["b1"]]
        map2[sidx["y"][0]] = o2n2[tidx["b2"]]
        for i in range(1, delta - 2):
            map2[sidx["y"][i]] = o2n2[tidx["y"][i]]
        map2[sidx["x1"]] = o2n2[tidx["x1"]]
        map2[sidx["x2"]] = o2n2[tidx["x1p"]]
        verify_isomorphism(ns, se2_adj, sub2, map2, f"Delta={delta} U+e2^U ~= H1-x2")

    print("  OK: Both U_Delta + e1^U and U_Delta + e2^U verified isomorphic to induced subgraphs of T_Delta + e1 (4 <= Delta <= 12).")


# ---------------------------------------------------------------------------
# Exact exhaustive subgraph detector for T_Delta + chord
# ---------------------------------------------------------------------------

def has_pattern(n, adj, delta, pattern):
    """Exact exhaustive bitmask search for pattern in host graph (n, adj)."""
    for c in range(n):
        nc = adj[c]
        if nc.bit_count() < delta:
            continue
        c_bit = 1 << c
        b1_mask = nc
        while b1_mask:
            b1_bit = b1_mask & -b1_mask
            b1 = b1_bit.bit_length() - 1
            b1_mask ^= b1_bit
            nb1 = adj[b1] & ~c_bit

            if pattern == "T+e2":
                # b1 adjacent to x1, x1'; b2 in nc\{b1} adjacent to x1, x2 (all distinct from c,b1,b2)
                if nb1.bit_count() < 2:
                    continue
                b2_mask = nc & ~b1_bit
                while b2_mask:
                    b2_bit = b2_mask & -b2_mask
                    b2 = b2_bit.bit_length() - 1
                    b2_mask ^= b2_bit
                    nb2 = adj[b2] & ~c_bit & ~b1_bit
                    x1_cand = nb1 & nb2
                    while x1_cand:
                        x1_bit = x1_cand & -x1_cand
                        x1_cand ^= x1_bit
                        rem_b1 = nb1 & ~(b2_bit | x1_bit)
                        rem_b2 = nb2 & ~x1_bit
                        m1 = rem_b1
                        while m1:
                            x1p_bit = m1 & -m1
                            m1 ^= x1p_bit
                            m2 = rem_b2 & ~x1p_bit
                            while m2:
                                x2_bit = m2 & -m2
                                m2 ^= x2_bit
                                used = b1_bit | b2_bit | x1_bit | x1p_bit | x2_bit
                                if (nc & ~used).bit_count() >= delta - 2:
                                    return True

            elif pattern == "T+e3":
                # b1 adjacent to x1, x1'; distinct b2, y1 in nc\{b1} share neighbor x2
                if nb1.bit_count() < 2:
                    continue
                b2_mask = nc & ~b1_bit
                while b2_mask:
                    b2_bit = b2_mask & -b2_mask
                    b2 = b2_bit.bit_length() - 1
                    b2_mask ^= b2_bit
                    y1_mask = b2_mask
                    while y1_mask:
                        y1_bit = y1_mask & -y1_mask
                        y1 = y1_bit.bit_length() - 1
                        y1_mask ^= y1_bit
                        x2_cand = adj[b2] & adj[y1] & ~c_bit & ~b1_bit
                        while x2_cand:
                            x2_bit = x2_cand & -x2_cand
                            x2_cand ^= x2_bit
                            rem_b1 = nb1 & ~(b2_bit | y1_bit | x2_bit)
                            if rem_b1.bit_count() < 2:
                                continue
                            # Choose 2 vertices in rem_b1 minimizing overlap with nc
                            out_nc = rem_b1 & ~nc
                            needed_in_nc = max(0, 2 - out_nc.bit_count())
                            used_in_nc = 3 + (1 if (x2_bit & nc) else 0) + needed_in_nc
                            if nc.bit_count() - used_in_nc >= delta - 3:
                                return True

            elif pattern == "T+e4":
                # b1 adjacent to x1, x1', x2; b2 in nc\{b1} adjacent to x2
                if nb1.bit_count() < 3:
                    continue
                b2_mask = nc & ~b1_bit
                while b2_mask:
                    b2_bit = b2_mask & -b2_mask
                    b2 = b2_bit.bit_length() - 1
                    b2_mask ^= b2_bit
                    x2_cand = nb1 & adj[b2]
                    while x2_cand:
                        x2_bit = x2_cand & -x2_cand
                        x2_cand ^= x2_bit
                        rem_b1 = nb1 & ~(b2_bit | x2_bit)
                        if rem_b1.bit_count() < 2:
                            continue
                        out_nc = rem_b1 & ~nc
                        needed_in_nc = max(0, 2 - out_nc.bit_count())
                        used_in_nc = 2 + (1 if (x2_bit & nc) else 0) + needed_in_nc
                        if nc.bit_count() - used_in_nc >= delta - 2:
                            return True
            else:
                fail("unknown pattern: " + pattern)
    return False


# ---------------------------------------------------------------------------
# Check 3: G1(Delta) construction and exhaustive checks (4 <= Delta <= 10)
# ---------------------------------------------------------------------------

def build_G1(delta):
    n = 2 * delta
    adj = [0] * n
    for i in range(delta):
        for j in range(i + 1, delta):
            add_edge(adj, i, j)
            add_edge(adj, delta + i, delta + j)
        add_edge(adj, i, delta + i)
    return n, adj


def verify_G1():
    print("[3/5] Verifying G1(Delta) on 2*Delta vertices (4 <= Delta <= 10)...")
    for delta in range(4, 11):
        n, red = build_G1(delta)
        blue = complement_adj(n, red)
        check_simple_symmetric(n, red, f"G1({delta}) red")
        check_simple_symmetric(n, blue, f"G1({delta}) blue")

        # Regularity checks
        for u in range(n):
            check(red[u].bit_count() == delta, f"G1({delta}): red not Delta-regular")
            check(blue[u].bit_count() == delta - 1, f"G1({delta}): blue not (Delta-1)-regular")

        # Exhaustive non-existence of T+e2 and T+e3 in both red and blue
        for pat in ("T+e2", "T+e3"):
            check(not has_pattern(n, red, delta, pat), f"G1({delta}) red unexpectedly contains {pat}")
            check(not has_pattern(n, blue, delta, pat), f"G1({delta}) blue unexpectedly contains {pat}")

        # Explicit constructive embeddings in G1(Delta) red:
        # Place c=0 (in A), w=delta (in B, partner of 0), A\{0} = {1..delta-1}, B\{w} = {delta+1..2*delta-1}
        nt, t_adj, _, _, tidx = build_T_delta(delta)
        # Map b1 -> w=delta, b2 -> 1, y_1 -> 2, y_2..y_{d-2} -> 3..delta-1;
        # x1 -> delta+2 (partner of 2=y_1), x2 -> delta+1 (partner of 1=b2), x1' -> delta+3.
        # This single embedding works simultaneously for T, T+e1, AND T+e4!
        map_t = [0] * nt
        map_t[tidx["c"]] = 0
        map_t[tidx["b1"]] = delta
        map_t[tidx["b2"]] = 1
        for i in range(delta - 2):
            map_t[tidx["y"][i]] = 2 + i
        map_t[tidx["x1"]] = delta + 2
        map_t[tidx["x1p"]] = delta + 3
        map_t[tidx["x2"]] = delta + 1

        verify_embedding(nt, t_adj, n, red, map_t, f"G1({delta}) contains T")
        _, te1_adj, _, _, _ = build_T_delta(delta, chord=(tidx["x1"], tidx["y"][0]))
        verify_embedding(nt, te1_adj, n, red, map_t, f"G1({delta}) contains T+e1")
        _, te4_adj, _, _, _ = build_T_delta(delta, chord=(tidx["x2"], tidx["b1"]))
        verify_embedding(nt, te4_adj, n, red, map_t, f"G1({delta}) contains T+e4")

        # Explicit embeddings of U+e1^U and U+e2^U in G1(Delta)
        ns, _, _, _, sidx = build_U_delta(delta)
        _, se1_adj, _, _, _ = build_U_delta(delta, chord=(sidx["x1"], sidx["y"][0]))
        _, se2_adj, _, _, _ = build_U_delta(delta, chord=(sidx["x1"], sidx["b2"]))
        map_s1 = [0] * ns
        map_s1[sidx["c"]] = 0
        map_s1[sidx["b1"]] = delta
        map_s1[sidx["b2"]] = 1
        for i in range(delta - 2):
            map_s1[sidx["y"][i]] = 2 + i
        map_s1[sidx["x1"]] = delta + 2
        map_s1[sidx["x2"]] = delta + 1
        verify_embedding(ns, se1_adj, n, red, map_s1, f"G1({delta}) contains U+e1^U")

        map_s2 = [0] * ns
        map_s2[sidx["c"]] = 0
        map_s2[sidx["b1"]] = 1
        map_s2[sidx["b2"]] = delta
        for i in range(delta - 2):
            map_s2[sidx["y"][i]] = 2 + i
        map_s2[sidx["x1"]] = delta + 1
        map_s2[sidx["x2"]] = delta + 2
        verify_embedding(ns, se2_adj, n, red, map_s2, f"G1({delta}) contains U+e2^U")

    print("  OK: G1(Delta) verified (T+e2, T+e3)-free in both colors and containing T, T+e1, T+e4, U+e1^U, U+e2^U (4 <= Delta <= 10).")


# ---------------------------------------------------------------------------
# Check 4: G2(Delta) construction and exhaustive checks (even 6 <= Delta <= 14)
# ---------------------------------------------------------------------------

def build_G2(delta):
    check(delta >= 6 and delta % 2 == 0, "G2 requires even Delta >= 6")
    n = 2 * delta - 1
    adj = [0] * n
    v = 0
    R = [1 + i for i in range(delta)]
    B = [1 + delta + i for i in range(delta - 2)]

    # 1. v red to all of R
    for w in R:
        add_edge(adj, v, w)

    # 2. B is red clique
    for i in range(len(B)):
        for j in range(i + 1, len(B)):
            add_edge(adj, B[i], B[j])

    # 3. H_blue on R: C_delta + (delta/2 - 2) diametral chords
    blue_R = set()
    for i in range(delta):
        a, b = i, (i + 1) % delta
        e = (a, b) if a < b else (b, a)
        check(e not in blue_R, "duplicate cycle edge in H_blue")
        blue_R.add(e)
    half = delta // 2
    for i in range(half - 2):
        a, b = i, i + half
        e = (a, b) if a < b else (b, a)
        check(e not in blue_R, "diametral chord collided with cycle edge in H_blue")
        blue_R.add(e)

    deg_h = [0] * delta
    for a, b in blue_R:
        deg_h[a] += 1
        deg_h[b] += 1
    R1 = [R[i] for i in range(delta) if deg_h[i] == 2]
    R2 = [R[i] for i in range(delta) if deg_h[i] == 3]
    check(len(R1) == 4 and len(R2) == delta - 4, "H_blue degree partition mismatch")

    for i in range(delta):
        for j in range(i + 1, delta):
            if (i, j) not in blue_R:
                add_edge(adj, R[i], R[j])

    # 4. Bipartite red graph J between B and R
    j_edges = set()
    def add_j(u, w):
        check((u, w) not in j_edges, "duplicate edge in J")
        j_edges.add((u, w))
        add_edge(adj, u, w)

    add_j(B[0], R1[0])
    add_j(B[0], R1[1])
    add_j(B[1], R1[2])
    add_j(B[1], R1[3])
    m = delta - 4
    for j in range(m):
        w1 = R2[j]
        w2 = R2[(j + 1) % m]
        check(w1 != w2, "parallel edge in J")
        add_j(B[2 + j], w1)
        add_j(B[2 + j], w2)

    return n, adj, v, R, B, R1, R2


def verify_G2():
    print("[4/5] Verifying G2(Delta) on 2*Delta - 1 vertices (even 6 <= Delta <= 14)...")
    for delta in range(6, 15, 2):
        n, red, v, R, B, R1, R2 = build_G2(delta)
        blue = complement_adj(n, red)
        check_simple_symmetric(n, red, f"G2({delta}) red")
        check_simple_symmetric(n, blue, f"G2({delta}) blue")

        # Verify exact degree sequences
        check(red[v].bit_count() == delta, f"G2({delta}): red deg(v) != Delta")
        check(blue[v].bit_count() == delta - 2, f"G2({delta}): blue deg(v) != Delta - 2")
        for u in range(1, n):
            check(red[u].bit_count() == delta - 1, f"G2({delta}): red deg({u}) != Delta - 1")
            check(blue[u].bit_count() == delta - 1, f"G2({delta}): blue deg({u}) != Delta - 1")

        # Exhaustive non-existence of T+e4 in both colors
        check(not has_pattern(n, red, delta, "T+e4"), f"G2({delta}) red unexpectedly contains T+e4")
        check(not has_pattern(n, blue, delta, "T+e4"), f"G2({delta}) blue unexpectedly contains T+e4")

        # Explicit constructive embedding of T+e1 (hence also T) in G2(Delta) red:
        # Center c = v, N(c) = R. In J:
        #   R2[0] is adjacent to B[2] and B[2 + (m - 1)] (distinct since m = delta - 4 >= 2);
        #   R2[1] is adjacent to B[2] (forming P4: B[2+m-1] - R2[0] - B[2] - R2[1]);
        #   R1[0] is adjacent to B[0] (disjoint K2, since B[0] != B[2], B[2+m-1]).
        m = delta - 4
        nt, t_adj, _, _, tidx = build_T_delta(delta)
        _, te1_adj, _, _, _ = build_T_delta(delta, chord=(tidx["x1"], tidx["y"][0]))
        map_g2 = [0] * nt
        map_g2[tidx["c"]] = v
        map_g2[tidx["b1"]] = R2[0]
        map_g2[tidx["y"][0]] = R2[1]
        map_g2[tidx["b2"]] = R1[0]
        used_R = {R2[0], R2[1], R1[0]}
        rem_R = [w for w in R if w not in used_R]
        check(len(rem_R) == delta - 3, "G2 remaining R count mismatch")
        for i in range(1, delta - 2):
            map_g2[tidx["y"][i]] = rem_R[i - 1]
        map_g2[tidx["x1"]] = B[2]
        map_g2[tidx["x1p"]] = B[2 + m - 1]
        map_g2[tidx["x2"]] = B[0]

        verify_embedding(nt, t_adj, n, red, map_g2, f"G2({delta}) contains T")
        verify_embedding(nt, te1_adj, n, red, map_g2, f"G2({delta}) contains T+e1")

    print("  OK: G2(Delta) verified (T+e4)-free in both colors, exact degree sequences, and containing T and T+e1 (even 6 <= Delta <= 14).")


# ---------------------------------------------------------------------------
# Check 5: Exact integer threshold inequalities (Theorems 1.1, 1.2, 1.3, Cor. 1.4)
# ---------------------------------------------------------------------------

def verify_thresholds():
    print("[5/5] Verifying listed integer threshold inequalities for Theorems 1.1, 1.2, 1.3, and Corollary 1.4...")

    # Theorem 1.1 (Delta >= 23):
    # Controlling inequality in Case 2a: 2*(Delta - 8) > Delta + 6  <=>  Delta >= 23
    check(not (2 * (22 - 8) > 22 + 6), "Theorem 1.1 proof-threshold check failed at Delta = 22")
    for d in range(23, 201):
        m_min = d + 7
        b_min = d - 8
        check(m_min - 5 >= d - 2, f"Thm 1.1 Step 1 red at d={d}")
        check(m_min - 3 >= d + 4, f"Thm 1.1 Step 1a blue clique at d={d}")
        check(m_min - 7 >= d - 2 and m_min - 7 >= 1, f"Thm 1.1 Step 1b greedy at d={d}")
        check(b_min >= 4, f"Thm 1.1 |B| >= 4 at d={d}")
        check(2 * b_min > d + 6, f"Thm 1.1 Case 2a average degree < 2 at d={d}")
        check(7 <= d - 2, f"Thm 1.1 Case 2a sum <= Delta - 2 at d={d}")
        check(b_min - 2 >= 4 and 3 <= d - 2, f"Thm 1.1 Case 2b at d={d}")

    # Theorem 1.2 and Corollary 1.4 (Delta >= 32):
    # Controlling inequality in Case I: (Delta - 9) - floor((Delta + 7)/2) >= 4  <=>  Delta >= 32
    check(not ((31 - 9) - ((31 + 7) // 2) >= 4), "Theorem 1.2 proof-threshold check failed at Delta = 31")
    for d in range(32, 201):
        m_min = d + 8
        b_min = d - 9
        check(m_min - 6 >= d - 3, f"Thm 1.2 Step 1 red at d={d}")
        check(m_min - 4 >= d + 4, f"Thm 1.2 Step 1a blue clique at d={d}")
        # 4*|U| >= 3*m_min -> |U| >= ceil(3*m_min/4) = (3*m_min + 3)//4
        u_min = (3 * m_min + 3) // 4
        check(u_min - 12 >= 1, f"Thm 1.2 Step 1b |U| at d={d}")
        check(m_min - 9 >= d - 3, f"Thm 1.2 Step 1b leaves at d={d}")
        # Case I
        b_le1_min = b_min - ((d + 7) // 2)
        check(b_le1_min >= 4 and 3 <= d - 3, f"Thm 1.2 Case I at d={d}")
        # Case II
        bp_min = b_min - 2
        check(bp_min >= 5, f"Thm 1.2 Case II |B'| >= 5 at d={d}")
        check(d - 6 >= 3, f"Thm 1.2 Case IIc R' leaves at d={d}")
        # Degree sum on W = {b1, y1}: ceil((3*d - 5)/2) >= d + 8  <=>  3*d - 5 >= 2*(d + 8) - 1
        check(3 * d - 5 >= 2 * (d + 8) - 1, f"Thm 1.2 Case IIc degree sum at d={d}")

    # Theorem 1.3 (Delta >= 34):
    # Controlling inequality in Subcase B1(i): 3*(Delta - 7) > 2*(Delta + 6)  <=>  Delta >= 34
    check(not (3 * (33 - 7) > 2 * (33 + 6)), "Theorem 1.3 proof-threshold check failed at Delta = 33")
    for d in range(34, 201):
        m_min = d + 7
        b_min = d - 7
        check(m_min - 5 >= d - 2, f"Thm 1.3 Step 1 red at d={d}")
        # 5*|U| >= 4*m_min -> |U| >= ceil(4*m_min/5) = (4*m_min + 4)//5
        u_min = (4 * m_min + 4) // 5
        check(u_min - 11 >= 1, f"Thm 1.3 Step 1 |U| at d={d}")
        check(m_min - 9 >= d - 2, f"Thm 1.3 Step 1 leaves at d={d}")
        # Case A
        check(3 <= d - 2, f"Thm 1.3 Case A at d={d}")
        # Subcase B0: 3*(2*d + 15) <= (d - 2)*(d - 8)
        check(3 * (2 * d + 15) <= (d - 2) * (d - 8), f"Thm 1.3 Subcase B0 at d={d}")
        # Subcase B1(i): 3*(d - 7) > 2*(d + 6) and 3*(2*d + 12) <= (d - 2)*(d - 8)
        check(3 * b_min > 2 * (d + 6), f"Thm 1.3 Subcase B1(i) B2 nonempty at d={d}")
        check(3 * (2 * d + 12) <= (d - 2) * (d - 8), f"Thm 1.3 Subcase B1(i) sum at d={d}")
        # Subcase B1(ii)
        check(d - 3 >= 5, f"Thm 1.3 Subcase B1(ii) |B2| >= 5 at d={d}")
        check(d - 7 >= 2, f"Thm 1.3 Subcase B1(ii) blue neighbor in B at d={d}")
        check(d - 8 >= 3, f"Thm 1.3 Subcase B1(ii) w in R at d={d}")

    print("  OK: Listed threshold inequalities and proof-threshold boundaries verified (Delta_0 = 23, 32, 34; checked up to Delta = 200).")


def main():
    verify_chord_orbits()
    verify_corollary_subgraphs()
    verify_G1()
    verify_G2()
    verify_thresholds()
    print("\nALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
