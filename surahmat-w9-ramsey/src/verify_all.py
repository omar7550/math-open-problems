#!/usr/bin/env python3
"""
Independent computational verification of Lemmas 2.3(1) (m = 5..9), 2.3(2),
2.3(4), 2.3(5), the Lemma 2.3(3) tightness witness, (O1) of Lemma 2.5, the
orbit classifications, the lower-bound constructions, and the 79 explicit
chord, bridge, and small-component witnesses in Lemmas 2.3(4)-(5) and
Sections 3-5 (Lemma 2.4 is verified in src/verify_bipartite_c8.cpp) for:
    R(C_12, W_9) = 23,  R(C_11, W_9) = 21,  R(C_10, W_9) = 19,
where W_9 = K_1 + C_8 is the 9-vertex wheel.
"""

from itertools import combinations
from pathlib import Path
import re
import sys


def has_path_of_order(adj, n, s, t, order):
    """Exact bitmask DFS checking whether a simple (s, t)-path of given vertex order exists."""
    def dfs(u, vis, cnt):
        if cnt == order:
            return u == t
        rem = adj[u] & ~vis
        if cnt == order - 1:
            return bool((rem >> t) & 1)
        rem &= ~(1 << t)
        while rem:
            w = (rem & -rem).bit_length() - 1
            rem &= rem - 1
            if dfs(w, vis | (1 << w), cnt + 1):
                return True
        return False
    return dfs(s, 1 << s, 1)


def has_cycle_of_order(adj, n, order):
    """Exact bitmask DFS checking whether a simple cycle of given vertex order exists."""
    for s in range(n - order + 1):
        allowed = ((1 << n) - 1) ^ ((1 << s) - 1)
        def dfs(u, vis, cnt):
            if cnt == order:
                return bool((adj[u] >> s) & 1)
            rem = adj[u] & allowed & ~vis
            while rem:
                w = (rem & -rem).bit_length() - 1
                rem &= rem - 1
                if dfs(w, vis | (1 << w), cnt + 1):
                    return True
            return False
        if dfs(s, 1 << s, 1):
            return True
    return False


def has_wheel_w9(comp, n):
    """Check whether comp (blue graph) contains W_9 = K_1 + C_8."""
    for hub in range(n):
        sub = comp[hub]
        if sub.bit_count() < 8:
            continue
        verts = [i for i in range(n) if (sub >> i) & 1]
        k = len(verts)
        sub_adj = [0] * k
        for i in range(k):
            for j in range(i + 1, k):
                if (comp[verts[i]] >> verts[j]) & 1:
                    sub_adj[i] |= 1 << j
                    sub_adj[j] |= 1 << i
        if has_cycle_of_order(sub_adj, k, 8):
            return True
    return False


def check_lower_bounds():
    """Verify 2K_{n-1} on 2n-2 vertices is (C_n, W_9)-free for n in {10, 11, 12}."""
    for n in (10, 11, 12):
        N = 2 * n - 2
        adj = [0] * N
        comp = [0] * N
        for i in range(N):
            for j in range(i + 1, N):
                if (i < n - 1 and j < n - 1) or (i >= n - 1 and j >= n - 1):
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i
                else:
                    comp[i] |= 1 << j
                    comp[j] |= 1 << i
        assert not has_cycle_of_order(adj, N, n), f"2K_{n-1} contains C_{n}!"
        assert not has_wheel_w9(comp, N), f"comp(2K_{n-1}) contains W_9!"
    print("[PASS 1] Lower-bound constructions 2K_{n-1} verified (C_n, W_9)-free for n = 10, 11, 12.")


def check_km_minus_e():
    """Verify K_m - e is panconnected (has P_l between every pair for 3 <= l <= m) for m in {5, 6, 7, 8, 9}."""
    for m in (5, 6, 7, 8, 9):
        adj = [((1 << m) - 1) ^ (1 << i) for i in range(m)]
        adj[0] ^= 1 << 1
        adj[1] ^= 1 << 0
        for u in range(m):
            for v in range(u + 1, m):
                for l in range(3, m + 1):
                    assert has_path_of_order(adj, m, u, v, l), f"K_{m}-e missing P_{l} between {u},{v}"
    print("[PASS 2] K_m - e panconnectedness (all P_l, 3 <= l <= m) verified for m = 5, 6, 7, 8, 9.")


def check_7v_delta4_p5():
    """Exhaustively verify all 15,796 labeled 7-vertex graphs with delta >= 4 have P_5 between every pair."""
    cnt = 0
    comp = [0] * 7
    deg = [0] * 7

    def gen(u, v):
        nonlocal cnt
        if u == 6:
            cnt += 1
            adj = [((1 << 7) - 1) ^ (1 << i) ^ comp[i] for i in range(7)]
            for a in range(7):
                for b in range(a + 1, 7):
                    assert has_path_of_order(adj, 7, a, b, 5), f"7v delta>=4 failed P_5 on ({a},{b})"
            return
        nu = u + 1 if v == 6 else u
        nv = u + 2 if v == 6 else v + 1
        gen(nu, nv)
        if deg[u] < 2 and deg[v] < 2:
            comp[u] |= 1 << v
            comp[v] |= 1 << u
            deg[u] += 1
            deg[v] += 1
            gen(nu, nv)
            comp[u] ^= 1 << v
            comp[v] ^= 1 << u
            deg[u] -= 1
            deg[v] -= 1

    gen(0, 1)
    assert cnt == 15796, f"Expected 15796 graphs, got {cnt}"
    print(f"[PASS 3] All {cnt} labeled 7-vertex graphs with delta >= 4 have P_5 between every pair.")


def check_8v_c8_delta3_p456():
    """Exhaustively verify all 17,361 graphs on C_8 (no chords incident to c_0) with delta(H - c_0) >= 3."""
    inner_chords = [(u, v) for u in range(1, 8) for v in range(u + 2, 8)]
    assert len(inner_chords) == 15
    base_adj = [0] * 8
    for i in range(8):
        j = (i + 1) % 8
        base_adj[i] |= 1 << j
        base_adj[j] |= 1 << i
    checked = 0
    sub_mask = ((1 << 8) - 1) ^ 1
    for mask in range(1 << 15):
        adj = base_adj[:]
        for idx, (u, v) in enumerate(inner_chords):
            if (mask >> idx) & 1:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        if any((adj[u] & sub_mask).bit_count() < 3 for u in range(1, 8)):
            continue
        checked += 1
        for y in range(1, 8):
            ok = (
                has_path_of_order(adj, 8, 0, y, 4)
                or has_path_of_order(adj, 8, 0, y, 5)
                or has_path_of_order(adj, 8, 0, y, 6)
            )
            assert ok, f"Lemma 2.3(4) failed at mask={mask}, y={y}"
    assert checked == 17361, f"Expected 17361 graphs, got {checked}"
    print(f"[PASS 4] All {checked} graphs on C_8 (reduced, no c_0-chords) with delta(H - c_0) >= 3 satisfy Lemma 2.3(4).")


def check_6v_delta3_join_v_p5():
    """Exhaustively verify Lemma 2.3(5): every 6-vertex Q with delta(Q) >= 3 joined to v has P_5 on every pair of Q."""
    edges = [(u, v) for u in range(6) for v in range(u + 1, 6)]
    assert len(edges) == 15
    checked = 0
    for mask in range(1 << 15):
        adj = [0] * 7
        for idx, (u, v) in enumerate(edges):
            if (mask >> idx) & 1:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        if any(adj[u].bit_count() < 3 for u in range(6)):
            continue
        # Join universal vertex v = 6 to all 0..5
        for u in range(6):
            adj[u] |= 1 << 6
            adj[6] |= 1 << u
        checked += 1
        for a in range(6):
            for b in range(a + 1, 6):
                assert has_path_of_order(adj, 7, a, b, 5), f"Lemma 2.3(5) failed at mask={mask}, ({a},{b})"
    print(f"[PASS 5] All {checked} labeled 6-vertex graphs Q with delta(Q) >= 3 joined to v satisfy Lemma 2.3(5).")


def check_c10_chords_gap_a():
    """Verify 9 of 10 chords of E={0,2,4,6,8} on C_10 give C_11 with vertex r joined to O\\{9}={1,3,5,7}."""
    E = [0, 2, 4, 6, 8]
    O_minus_9 = {1, 3, 5, 7}
    for i in range(len(E)):
        for j in range(i + 1, len(E)):
            u, v = E[i], E[j]
            adj = [0] * 11
            for k in range(10):
                adj[k] |= 1 << ((k + 1) % 10)
                adj[(k + 1) % 10] |= 1 << k
            adj[u] |= 1 << v
            adj[v] |= 1 << u
            for x in O_minus_9:
                adj[10] |= 1 << x
                adj[x] |= 1 << 10
            found = has_cycle_of_order(adj, 11, 11)
            if (u, v) == (0, 8):
                assert not found
            else:
                assert found, f"Chord ({u},{v}) failed to produce C_11!"
    print("[PASS 6] C_10 even-chord lemma (O1) for Lemma 2.5: 9/10 chords give C_11, unique exception (c_0, c_8).")


def check_konig_orbits():
    """Verify Konig matching orbit classifications for n=12, 11, 10."""
    # n = 12: C_10 distance-2 graph is C_5 u C_5, alpha = 4
    d2_max = 0
    for sz in range(1, 6):
        for E in combinations(range(10), sz):
            if all(min((b - a) % 10, (a - b) % 10) != 2 for a, b in combinations(E, 2)):
                d2_max = max(d2_max, sz)
    assert d2_max == 4

    # n = 11: C_10 size-4 no-dist-3 subsets have exactly 3 D_10-orbits
    d10 = [tuple((i + r) % 10 for i in range(10)) for r in range(10)] + [
        tuple((-i + r) % 10 for i in range(10)) for r in range(10)
    ]
    orbs11 = set()
    for E in combinations(range(10), 4):
        if all(min((b - a) % 10, (a - b) % 10) != 3 for a, b in combinations(E, 2)):
            orbs11.add(min(tuple(sorted(g[i] for i in E)) for g in d10))
    assert orbs11 == {(0, 1, 2, 6), (0, 1, 5, 6), (0, 2, 4, 6)}, f"Unexpected orbits: {orbs11}"

    # n = 10: C_8 size-3 no-dist-2 subsets have unique D_8-orbit (0, 1, 4)
    d8 = [tuple((i + r) % 8 for i in range(8)) for r in range(8)] + [
        tuple((-i + r) % 8 for i in range(8)) for r in range(8)
    ]
    orbs10 = set()
    for E in combinations(range(8), 3):
        if all(min((b - a) % 8, (a - b) % 8) != 2 for a, b in combinations(E, 2)):
            orbs10.add(min(tuple(sorted(g[i] for i in E)) for g in d8))
    assert orbs10 == {(0, 1, 4)}, f"Unexpected C_8 orbits: {orbs10}"
    print("[PASS 7] Konig matching orbit classifications verified for n = 12, 11, 10.")


def check_9v_delta5_p4_or_p5():
    """Verify tightness witness for Lemma 2.3(3): 9-vertex delta = 5 graph where P_4 fails but P_5 holds."""
    adj = [0] * 9
    def add(u, v):
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    add(0, 1); add(0, 2); add(1, 2)
    for x in (3, 4, 5):
        add(2, x)
        for x2 in (3, 4, 5):
            if x < x2: add(x, x2)
        for y in (6, 7, 8):
            add(x, y)
    for y in (6, 7, 8):
        add(0, y); add(1, y)
    assert all(adj[i].bit_count() >= 5 for i in range(9))
    assert not has_path_of_order(adj, 9, 0, 1, 4), "Expected P_4 to fail on counterexample"
    assert has_path_of_order(adj, 9, 0, 1, 5), "Expected P_5 to hold on counterexample"
    print("[PASS 8] 9-vertex delta >= 5 P_4-vs-P_5 tightness witness verified.")


def check_printed_witnesses_verbatim():
    """
    Verify the 79 explicit chord, bridge, and small-component witnesses printed
    in Lemmas 2.3(4)-(5) and Sections 3-5 of PAPER.md verbatim:
    confirms the exact printed string occurs in PAPER.md, every vertex is distinct,
    the vertex order and endpoints match the claim, and every consecutive pair is
    either a cycle edge or the exact assumed chord(s).
    """
    paper = (Path(__file__).resolve().parent.parent / "PAPER.md").read_text(encoding="utf-8")

    def assert_exact_in_paper(seq_str):
        pat = r"(?<![A-Za-z0-9_])" + re.escape(seq_str) + r"(?![A-Za-z0-9_])"
        assert re.search(pat, paper), f"Printed witness missing with exact boundaries from PAPER.md: {seq_str!r}"

    def check_cycle_path(n_cyc, seq_str, extra_edges, expected_order, allowed_endpairs):
        assert_exact_in_paper(seq_str)
        toks = seq_str.split()
        assert len(toks) == expected_order, f"{seq_str}: len={len(toks)} != {expected_order}"
        assert len(set(toks)) == expected_order, f"{seq_str}: repeated vertex!"
        allowed = set()
        for i in range(n_cyc):
            j = (i + 1) % n_cyc
            allowed.add((f"c_{i}", f"c_{j}"))
            allowed.add((f"c_{j}", f"c_{i}"))
        for u, v in extra_edges:
            allowed.add((u, v))
            allowed.add((v, u))
        for a, b in zip(toks, toks[1:]):
            assert (a, b) in allowed, f"{seq_str}: invalid edge ({a}, {b})!"
        ends = (toks[0], toks[-1])
        assert ends in allowed_endpairs or (ends[1], ends[0]) in allowed_endpairs, (
            f"{seq_str}: endpoints {ends} not in {allowed_endpairs}"
        )

    total = 0

    # 1. Lemma 2.3(4): all 17 printed fallback paths on C_8
    l234 = [
        ("c_0 c_7 c_6 c_1", [("c_1", "c_6")], 4, ("c_0", "c_1")),
        ("c_0 c_7 c_6 c_5 c_1", [("c_1", "c_5")], 5, ("c_0", "c_1")),
        ("c_0 c_7 c_6 c_5 c_4 c_1", [("c_1", "c_4")], 6, ("c_0", "c_1")),
        ("c_0 c_7 c_2 c_1", [("c_7", "c_2")], 4, ("c_0", "c_1")),
        ("c_0 c_7 c_3 c_2 c_1", [("c_7", "c_3")], 5, ("c_0", "c_1")),
        ("c_0 c_7 c_4 c_3 c_2 c_1", [("c_7", "c_4")], 6, ("c_0", "c_1")),
        ("c_0 c_7 c_5 c_4 c_3 c_1", [("c_7", "c_5"), ("c_1", "c_3")], 6, ("c_0", "c_1")),
        ("c_0 c_7 c_6 c_2", [("c_2", "c_6")], 4, ("c_0", "c_2")),
        ("c_0 c_7 c_6 c_5 c_2", [("c_2", "c_5")], 5, ("c_0", "c_2")),
        ("c_0 c_7 c_6 c_5 c_4 c_2", [("c_2", "c_4")], 6, ("c_0", "c_2")),
        ("c_0 c_7 c_3 c_2", [("c_7", "c_3")], 4, ("c_0", "c_2")),
        ("c_0 c_7 c_4 c_3 c_2", [("c_7", "c_4")], 5, ("c_0", "c_2")),
        ("c_0 c_7 c_5 c_4 c_3 c_2", [("c_7", "c_5")], 6, ("c_0", "c_2")),
        ("c_0 c_7 c_1 c_3 c_2", [("c_7", "c_1"), ("c_1", "c_3")], 5, ("c_0", "c_2")),
        ("c_0 c_7 c_1 c_4 c_3 c_2", [("c_7", "c_1"), ("c_1", "c_4")], 6, ("c_0", "c_2")),
        ("c_0 c_7 c_6 c_5 c_1 c_2", [("c_1", "c_5")], 6, ("c_0", "c_2")),
        ("c_0 c_7 c_6 c_1 c_2", [("c_1", "c_6")], 5, ("c_0", "c_2")),
    ]
    for s, ch, L, pair in l234:
        check_cycle_path(8, s, ch, L, {pair})
        total += 1

    # 2. Theorem 1 (14, 3): 8 single-chord paths on C_10
    t1_14_3 = [
        ("c_0 c_9 c_8 c_7 c_6 c_5 c_2 c_1", [("c_5", "c_2")], 8, {("c_0", "c_1")}),
        ("c_0 c_9 c_8 c_7 c_6 c_5 c_3 c_2 c_1", [("c_5", "c_3")], 9, {("c_0", "c_1")}),
        ("c_0 c_9 c_8 c_7 c_5 c_4 c_3 c_2 c_1", [("c_5", "c_7")], 9, {("c_0", "c_1")}),
        ("c_0 c_9 c_8 c_5 c_4 c_3 c_2 c_1", [("c_5", "c_8")], 8, {("c_0", "c_1")}),
        ("c_0 c_9 c_8 c_7 c_6 c_2 c_3 c_4 c_5", [("c_2", "c_6")], 9, {("c_0", "c_5")}),
        ("c_0 c_9 c_8 c_7 c_2 c_3 c_4 c_5", [("c_2", "c_7")], 8, {("c_0", "c_5")}),
        ("c_0 c_9 c_8 c_2 c_3 c_4 c_5", [("c_2", "c_8")], 7, {("c_0", "c_5")}),
        ("c_0 c_1 c_2 c_9 c_8 c_7 c_6 c_5", [("c_2", "c_9")], 8, {("c_0", "c_5")}),
    ]
    for s, ch, L, pairs in t1_14_3:
        check_cycle_path(10, s, ch, L, pairs)
        total += 1

    # 3. Theorem 2 (13, 3): 12 single-chord paths on C_10
    t2_13_3 = [
        ("c_0 c_6 c_5 c_4 c_3 c_2", [("c_6", "c_0")], 6, {("c_0", "c_2")}),
        ("c_0 c_9 c_8 c_7 c_6 c_1 c_2", [("c_6", "c_1")], 7, {("c_0", "c_2")}),
        ("c_0 c_9 c_8 c_7 c_6 c_2", [("c_6", "c_2")], 6, {("c_0", "c_2")}),
        ("c_0 c_9 c_8 c_7 c_6 c_3 c_2", [("c_6", "c_3")], 7, {("c_0", "c_2")}),
        ("c_0 c_9 c_8 c_7 c_6 c_4 c_3 c_2", [("c_6", "c_4")], 8, {("c_0", "c_2")}),
        ("c_0 c_9 c_8 c_6 c_5 c_4 c_3 c_2", [("c_6", "c_8")], 8, {("c_0", "c_2")}),
        ("c_0 c_9 c_6 c_5 c_4 c_3 c_2", [("c_6", "c_9")], 7, {("c_0", "c_2")}),
        ("c_0 c_5 c_4 c_3 c_2 c_1", [("c_5", "c_0")], 6, {("c_0", "c_1")}),
        ("c_0 c_9 c_8 c_7 c_6 c_5 c_1", [("c_5", "c_1")], 7, {("c_0", "c_1")}),
        ("c_0 c_9 c_8 c_7 c_6 c_5 c_2 c_1", [("c_5", "c_2")], 8, {("c_0", "c_1")}),
        ("c_0 c_9 c_8 c_5 c_4 c_3 c_2 c_1", [("c_5", "c_8")], 8, {("c_0", "c_1")}),
        ("c_0 c_9 c_5 c_4 c_3 c_2 c_1", [("c_5", "c_9")], 7, {("c_0", "c_1")}),
        ("c_0 c_9 c_8 c_7 c_6 c_5 t_i", [("c_5", "t_i")], 7, {("c_0", "t_i")}),
    ]
    for s, ch, L, pairs in t2_13_3:
        check_cycle_path(10, s, ch, L, pairs)
        total += 1

    # 4. Theorem 2 Step 3 (3 orbits): 16 single-chord P_8 paths on C_10 + 1 T-bridge P_8
    e1 = set(combinations(["c_0", "c_1", "c_2", "c_6"], 2))
    e2 = set(combinations(["c_0", "c_1", "c_5", "c_6"], 2))
    e3 = set(combinations(["c_0", "c_2", "c_4", "c_6"], 2))
    t2_step3 = [
        ("c_1 c_2 c_3 c_0 c_9 c_8 c_7 c_6", [("c_3", "c_0")], 8, e1),
        ("c_2 c_3 c_1 c_0 c_9 c_8 c_7 c_6", [("c_3", "c_1")], 8, e1),
        ("c_0 c_9 c_8 c_7 c_6 c_5 c_3 c_2", [("c_3", "c_5")], 8, e1),
        ("c_0 c_9 c_8 c_7 c_6 c_3 c_2 c_1", [("c_3", "c_6")], 8, e1),
        ("c_0 c_9 c_8 c_7 c_3 c_4 c_5 c_6", [("c_3", "c_7")], 8, e1),
        ("c_1 c_0 c_9 c_8 c_3 c_4 c_5 c_6", [("c_3", "c_8")], 8, e1),
        ("c_0 c_1 c_2 c_3 c_9 c_8 c_7 c_6", [("c_3", "c_9")], 8, e1),
        ("c_1 c_2 c_3 c_0 c_9 c_8 c_7 c_6", [("c_3", "c_0")], 8, e2),
        ("c_0 c_9 c_8 c_7 c_6 c_3 c_4 c_5", [("c_3", "c_6")], 8, e2),
        ("c_0 c_9 c_8 c_7 c_3 c_4 c_5 c_6", [("c_3", "c_7")], 8, e2),
        ("c_0 c_1 c_2 c_3 c_8 c_7 c_6 c_5", [("c_3", "c_8")], 8, e2),
        ("c_0 c_1 c_2 c_3 c_9 c_8 c_7 c_6", [("c_3", "c_9")], 8, e2),
        ("c_0 c_9 c_8 t c_3 c_4 c_5 c_6", [("c_8", "t"), ("t", "c_3")], 8, e2),
        ("c_2 c_3 c_1 c_0 c_9 c_8 c_7 c_6", [("c_3", "c_1")], 8, e3),
        ("c_0 c_9 c_8 c_7 c_6 c_5 c_3 c_4", [("c_3", "c_5")], 8, e3),
        ("c_0 c_1 c_2 c_3 c_7 c_6 c_5 c_4", [("c_3", "c_7")], 8, e3),
        ("c_0 c_1 c_2 c_3 c_9 c_8 c_7 c_6", [("c_3", "c_9")], 8, e3),
    ]
    for s, ch, L, pairs in t2_step3:
        check_cycle_path(10, s, ch, L, pairs)
        total += 1

    # 5. Theorem 3 (12, 3): 7 single-chord paths on C_8
    t3_12_3 = [
        ("c_0 c_4 c_3 c_2 c_1", [("c_4", "c_0")], 5, {("c_0", "c_1")}),
        ("c_0 c_7 c_6 c_5 c_4 c_1", [("c_4", "c_1")], 6, {("c_0", "c_1")}),
        ("c_0 c_7 c_6 c_5 c_4 c_2 c_1", [("c_4", "c_2")], 7, {("c_0", "c_1")}),
        ("c_0 c_7 c_6 c_4 c_3 c_2 c_1", [("c_4", "c_6")], 7, {("c_0", "c_1")}),
        ("c_0 c_7 c_4 c_3 c_2 c_1", [("c_4", "c_7")], 6, {("c_0", "c_1")}),
        ("c_0 c_6 c_5 c_4 c_3 c_2 c_1", [("c_0", "c_6")], 7, {("c_0", "c_1")}),
        ("c_0 c_7 c_6 c_2 c_1", [("c_6", "c_2")], 5, {("c_0", "c_1")}),
    ]
    for s, ch, L, pairs in t3_12_3:
        check_cycle_path(8, s, ch, L, pairs)
        total += 1

    # 6. Theorem 3 Step 3: 10 single-chord P_7 paths on C_8 + 1 T-bridge P_7
    e4 = set(combinations(["c_0", "c_1", "c_4"], 2))
    t3_step3 = [
        ("c_1 c_2 c_0 c_7 c_6 c_5 c_4", [("c_2", "c_0")], 7, e4),
        ("c_0 c_7 c_6 c_5 c_4 c_2 c_1", [("c_2", "c_4")], 7, e4),
        ("c_0 c_7 c_6 c_5 c_2 c_3 c_4", [("c_2", "c_5")], 7, e4),
        ("c_1 c_0 c_7 c_6 c_2 c_3 c_4", [("c_2", "c_6")], 7, e4),
        ("c_0 c_1 c_2 c_7 c_6 c_5 c_4", [("c_2", "c_7")], 7, e4),
        ("c_0 c_6 c_5 c_4 c_3 c_2 c_1", [("c_6", "c_0")], 7, e4),
        ("c_0 c_7 c_6 c_1 c_2 c_3 c_4", [("c_6", "c_1")], 7, e4),
        ("c_1 c_0 c_7 c_6 c_2 c_3 c_4", [("c_6", "c_2")], 7, e4),
        ("c_0 c_1 c_2 c_3 c_6 c_5 c_4", [("c_6", "c_3")], 7, e4),
        ("c_0 c_7 c_6 c_4 c_3 c_2 c_1", [("c_6", "c_4")], 7, e4),
        ("c_0 c_7 c_6 t c_2 c_3 c_4", [("c_6", "t"), ("t", "c_2")], 7, e4),
    ]
    for s, ch, L, pairs in t3_step3:
        check_cycle_path(8, s, ch, L, pairs)
        total += 1

    # 7. Explicit paths/cycles printed in Lemma 2.3(5), Thm 2 Step 2, Thm 3 Step 2 (3-comp & blue C_8)
    # Lemma 2.3(5): C_6 = q_0..q_5 joined to universal vertex v
    l235_edges = set()
    for i in range(6):
        j = (i + 1) % 6
        l235_edges.add(frozenset({f"q_{i}", f"q_{j}"}))
        l235_edges.add(frozenset({f"q_{i}", "v"}))
    for p_str, exp_ends in (
        ("q_0 q_5 q_4 v q_1", ("q_0", "q_1")),
        ("q_0 q_5 q_4 v q_2", ("q_0", "q_2")),
        ("q_0 q_1 q_2 v q_3", ("q_0", "q_3")),
    ):
        assert_exact_in_paper(p_str)
        toks = p_str.split()
        assert len(toks) == 5 and len(set(toks)) == 5 and (toks[0], toks[-1]) == exp_ends
        for a, b in zip(toks, toks[1:]):
            assert frozenset({a, b}) in l235_edges, f"Lemma 2.3(5) invalid edge ({a},{b}) in {p_str}"
        total += 1

    # Theorem 2 Step 2 (10, 3, 3): C_2 = {b_1,b_2,b_3} = K_3 and C_3 = {c_1,c_2,c_3} = K_3 red-complete to S = {s_1..s_5}
    s5 = [f"s_{i}" for i in range(1, 6)]
    b3 = ["b_1", "b_2", "b_3"]
    c3 = ["c_1", "c_2", "c_3"]
    t2_3comp_edges = (
        {frozenset(p) for p in combinations(b3, 2)}
        | {frozenset(p) for p in combinations(c3, 2)}
        | {frozenset({s, x}) for s in s5 for x in b3 + c3}
    )
    cyc_t2 = "s_1 b_1 b_2 s_2 c_1 s_3 b_3 s_4 c_2 s_5 c_3 s_1"
    assert_exact_in_paper(cyc_t2)
    toks = cyc_t2.split()
    assert len(toks) == 12 and toks[0] == toks[-1] and len(set(toks[:-1])) == 11
    for a, b in zip(toks, toks[1:]):
        assert frozenset({a, b}) in t2_3comp_edges, f"Thm 2 3-comp cycle invalid edge ({a},{b})"
    total += 1

    # Theorem 3 Step 2 (9, 3, 3): C_2 = K_3 and C_3 = K_3 red-complete to S = {s_1..s_4}
    s4 = [f"s_{i}" for i in range(1, 5)]
    t3_3comp_edges = (
        {frozenset(p) for p in combinations(b3, 2)}
        | {frozenset(p) for p in combinations(c3, 2)}
        | {frozenset({s, x}) for s in s4 for x in b3 + c3}
    )
    cyc_t3 = "s_1 b_1 b_2 s_2 c_1 c_2 s_3 b_3 s_4 c_3 s_1"
    assert_exact_in_paper(cyc_t3)
    toks = cyc_t3.split()
    assert len(toks) == 11 and toks[0] == toks[-1] and len(set(toks[:-1])) == 10
    for a, b in zip(toks, toks[1:]):
        assert frozenset({a, b}) in t3_3comp_edges, f"Thm 3 3-comp cycle invalid edge ({a},{b})"
    total += 1

    blue_c8 = "b_1 - c_0 - c_6 - c_2 - b_2 - c_1 - b_3 - c_7 - b_1"
    assert_exact_in_paper(blue_c8)
    toks = [x.strip() for x in blue_c8.split("-")]
    assert len(toks) == 9 and toks[0] == toks[-1] and len(set(toks[:-1])) == 8
    # Verify all 8 vertices are in N_blue(c_4) and all 8 edges are blue
    blue_hub_nbrs = {"b_1", "b_2", "b_3", "c_0", "c_1", "c_2", "c_6", "c_7"}
    assert set(toks[:-1]) == blue_hub_nbrs
    blue_edges = {
        frozenset({b, c}) for b in ("b_1", "b_2", "b_3") for c in ("c_0", "c_1", "c_2", "c_6", "c_7")
    } | {frozenset({"c_0", "c_6"}), frozenset({"c_6", "c_2"})}
    for a, b in zip(toks, toks[1:]):
        assert frozenset({a, b}) in blue_edges, f"Blue C_8 edge ({a},{b}) not guaranteed blue!"
    total += 1

    print(f"[PASS 9] All {total} explicit chord, bridge, and small-component witnesses in Lemmas 2.3(4)-(5) and Sections 3-5 verified verbatim (with edge checks).")


def main():
    check_lower_bounds()
    check_km_minus_e()
    check_7v_delta4_p5()
    check_8v_c8_delta3_p456()
    check_6v_delta3_join_v_p5()
    check_c10_chords_gap_a()
    check_konig_orbits()
    check_9v_delta5_p4_or_p5()
    check_printed_witnesses_verbatim()
    print("\nALL 9 INDEPENDENT VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
