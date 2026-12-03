#!/usr/bin/env python3
"""
Standalone verification script for R(C_13, W_11) = 25 and R(C_12, W_11) = 23.
Requires Python 3.10+.

Verifies:
  1. Lower-bound constructions 2K_11 and 2K_12.
  2. Lemma 2.3(1): panconnectedness of K_m - e for m = 5..10.
  3. Lemma 2.3(5)(a)-(b) explicit paths and C_8 distance-{1,4} triangle-freeness.
  4. Lemma 2.3(6): exhaustive check over all 16,384 graphs on B u {s_1, s_2}.
  5. Lemma 2.5 observation (O1) on C_12.
  6. D_12- and D_10-orbit classifications of forbidden-distance sets.
  7. Verbatim token-boundary and edge-level validation of the 160 explicit
     chord, bridge, cycle, and B-join witnesses listed in Section 5 of PAPER.md.
"""

from __future__ import annotations

import itertools
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPER_TEXT = (ROOT / "PAPER.md").read_text(encoding="utf-8")


def check(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILED: {msg}")


def has_path_of_order(adj: dict[int, set[int]], u: int, v: int, order: int) -> bool:
    def dfs(curr: int, vis: int, cnt: int) -> bool:
        if cnt == order - 1:
            return v in adj[curr]
        for nxt in adj[curr]:
            if nxt != v and not (vis & (1 << nxt)):
                if dfs(nxt, vis | (1 << nxt), cnt + 1):
                    return True
        return False

    return dfs(u, 1 << u, 1)


def check_verbatim_in_paper(tokens: list[str], label: str) -> None:
    pattern = r"(?<![A-Za-z0-9_])" + r"\s+".join(re.escape(t) for t in tokens) + r"(?![A-Za-z0-9_{])"
    check(re.search(pattern, PAPER_TEXT) is not None, f"Witness missing verbatim in PAPER.md ({label}): {' '.join(tokens)}")


def verify_path_edges(path: list[str], edges: set[tuple[str, str]], label: str, expected_order: int,
                      endpoints: tuple[str, str] | None = None,
                      endpoint_set: set[str] | None = None,
                      require_edge: tuple[str, str] | None = None) -> None:
    check(len(path) == expected_order, f"{label}: expected order {expected_order}, got {len(path)}")
    check(len(set(path)) == len(path), f"{label}: repeated vertex in {path}")
    if endpoints is not None:
        check({path[0], path[-1]} == set(endpoints), f"{label}: wrong endpoints {path[0]}, {path[-1]}")
    if endpoint_set is not None:
        check(
            path[0] in endpoint_set and path[-1] in endpoint_set and path[0] != path[-1],
            f"{label}: endpoints {path[0]}, {path[-1]} not distinct in {endpoint_set}",
        )
    used_req = False
    for a, b in zip(path, path[1:]):
        check((a, b) in edges or (b, a) in edges, f"{label}: invalid edge ({a}, {b})")
        if require_edge is not None and {a, b} == set(require_edge):
            used_req = True
    if require_edge is not None:
        check(used_req, f"{label}: required edge {require_edge} not used in {path}")
    check_verbatim_in_paper(path, label)


def verify_cycle_edges(cyc: list[str], edges: set[tuple[str, str]], label: str, expected_len: int) -> None:
    check(cyc[0] == cyc[-1], f"{label}: cycle does not close: {cyc}")
    body = cyc[:-1]
    check(len(body) == expected_len, f"{label}: expected length {expected_len}, got {len(body)}")
    check(len(set(body)) == expected_len, f"{label}: repeated vertex in {cyc}")
    for a, b in zip(cyc, cyc[1:]):
        check((a, b) in edges or (b, a) in edges, f"{label}: invalid edge ({a}, {b})")
    check_verbatim_in_paper(cyc, label)


def cycle_edges_str(n: int, prefix: str = "c") -> set[tuple[str, str]]:
    def tok(i: int) -> str:
        return f"{prefix}_{i}" if i < 10 else f"{prefix}_{{{i}}}"

    es: set[tuple[str, str]] = set()
    for i in range(n):
        u, v = tok(i), tok((i + 1) % n)
        es.add((u, v))
        es.add((v, u))
    return es


def ctok(i: int) -> str:
    return f"c_{i}" if i < 10 else f"c_{{{i}}}"


# =============================================================================
# PASS 1: Lower-bound constructions 2K_11 and 2K_12
# =============================================================================
def pass1_lower_bounds() -> None:
    for n_cycle in (12, 13):
        k = n_cycle - 1
        N = 2 * k
        # 2K_k: two disjoint cliques of order k => max cycle order is k < n_cycle.
        # Complement is K_{k, k}, which is bipartite => triangle-free => no W_11 (contains K_3).
        adj = {i: set() for i in range(N)}
        for comp in (range(0, k), range(k, 2 * k)):
            for u, v in itertools.combinations(comp, 2):
                adj[u].add(v)
                adj[v].add(u)
        # Check complement is bipartite (2-colorable) and hence triangle-free
        color = {i: (0 if i < k else 1) for i in range(N)}
        for u in range(N):
            for v in range(u + 1, N):
                if v not in adj[u]:
                    check(color[u] != color[v], "Complement not bipartite!")
        # Check largest connected component of G has order k < n_cycle
        comp0 = {0} | adj[0]
        comp1 = {k} | adj[k]
        check(len(comp0) == k and len(comp1) == k and comp0.isdisjoint(comp1), "Component structure mismatch")
        check(k < n_cycle, "Component size not < n_cycle")
    print("PASS 1: Lower bounds 2K_11 (R(C_12,W_11)>=23) and 2K_12 (R(C_13,W_11)>=25) verified.")


# =============================================================================
# PASS 2: Lemma 2.3(1) — K_m - e panconnected for m = 5..10
# =============================================================================
def pass2_km_minus_e() -> None:
    for m in range(5, 11):
        adj = {i: set(range(m)) - {i} for i in range(m)}
        adj[0].remove(1)
        adj[1].remove(0)
        for u, v in itertools.combinations(range(m), 2):
            for order in range(3, m + 1):
                check(has_path_of_order(adj, u, v, order), f"K_{m}-e failed ({u},{v}) P_{order}")
    print("PASS 2: Lemma 2.3(1) panconnectedness of K_m - e verified for m = 5..10.")


# =============================================================================
# PASS 3: Lemma 2.3(5)(a)-(b) & C_8 distance-{1,4} triangle-freeness
# =============================================================================
def pass3_b_join_and_c8() -> None:
    # Check C_8 distance-{1, 4} graph is triangle-free (used in Theorem 2 Step 3 |A|=8)
    d14 = {i: set() for i in range(8)}
    for i in range(8):
        for j in range(8):
            dist = min(abs(i - j), 8 - abs(i - j))
            if dist in (1, 4):
                d14[i].add(j)
    for a, b, c in itertools.combinations(range(8), 3):
        check(not (b in d14[a] and c in d14[a] and c in d14[b]), f"Triangle in C_8 d14: {(a, b, c)}")

    # Check all D_3 pair orbits on C_6 + w are covered by the 6 printed pairs
    # Automorphisms of C_6 + w (N(w) = {0,2,4}): rotations by 0,2,4 and reflections fixing {0,2,4}
    auts = []
    for r in (0, 2, 4):
        p1 = {i: (i + r) % 6 for i in range(6)}
        p1[6] = 6
        auts.append(p1)
        p2 = {i: (-i + r) % 6 for i in range(6)}
        p2[6] = 6
        auts.append(p2)
    orbits = set()
    for u, v in itertools.combinations(range(7), 2):
        orbits.add(min(tuple(sorted((f[u], f[v]))) for f in auts))
    check(len(orbits) == 6, f"Expected 6 pair orbits on C_6+w, got {len(orbits)}")
    expected_reps = {(0, 1), (0, 2), (0, 3), (1, 3), (0, 6), (1, 6)}
    check(orbits == expected_reps, f"Unexpected C_6+w orbits: {orbits}")
    print("PASS 3: C_8 distance-{1,4} triangle-freeness and C_6+w 6 pair orbits verified.")


# =============================================================================
# PASS 4: Lemma 2.3(6) — exhaustive check over all 16,384 graphs on B u {s1, s2}
# =============================================================================
def pass4_lemma23_6() -> None:
    all_edges = [(i, j) for i in range(4) for j in range(i + 1, 4)] + [
        (b, s) for b in range(4) for s in (4, 5)
    ]
    valid_graphs = 0
    for mask in range(1 << len(all_edges)):
        adj = [0] * 6
        for idx, (u, v) in enumerate(all_edges):
            if mask & (1 << idx):
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        # Each b in 0..3 misses at most 1 edge in (B\{b}) u {4, 5} (so deg >= 4)
        if any(adj[b].bit_count() < 4 for b in range(4)):
            continue
        if (adj[4] & 0xF) == 0 or (adj[5] & 0xF) == 0:
            continue
        valid_graphs += 1
        for k in (2, 3, 4):
            ok = False
            for perm in itertools.permutations(range(4), k):
                if not ((adj[4] >> perm[0]) & 1):
                    continue
                if not ((adj[5] >> perm[-1]) & 1):
                    continue
                if all((adj[perm[i]] >> perm[i + 1]) & 1 for i in range(k - 1)):
                    ok = True
                    break
            check(ok, f"Lemma 2.3(6) failed for mask={mask}, k={k}")
    check(valid_graphs == 136, f"Expected 136 valid graphs, got {valid_graphs}")
    print(f"PASS 4: Lemma 2.3(6) exhaustively verified across all 16,384 graphs ({valid_graphs} valid, 0 failures).")


# =============================================================================
# PASS 5: Lemma 2.5 observation (O1) on C_12
# =============================================================================
def pass5_lemma25_o1() -> None:
    # I(r) = {c_1, c_3, c_5, c_7, c_9}; every chord (c_{2a}, c_{2b}) in E except (c_0, c_10) gives red C_13
    base_adj = {i: {(i - 1) % 12, (i + 1) % 12} for i in range(12)}
    base_adj[12] = {1, 3, 5, 7, 9}
    for v in base_adj[12]:
        base_adj[v].add(12)
    even = [0, 2, 4, 6, 8, 10]
    for a, b in itertools.combinations(even, 2):
        if {a, b} == {0, 10}:
            continue
        adj = {k: set(v) for k, v in base_adj.items()}
        adj[a].add(b)
        adj[b].add(a)
        # Check Hamilton cycle C_13 via DFS from 12
        found = False

        def dfs(curr: int, vis: int, cnt: int) -> None:
            nonlocal found
            if found:
                return
            if cnt == 13:
                if 12 in adj[curr]:
                    found = True
                return
            for nxt in adj[curr]:
                if not (vis & (1 << nxt)):
                    dfs(nxt, vis | (1 << nxt), cnt + 1)

        dfs(12, 1 << 12, 1)
        check(found, f"(O1) failed for chord (c_{a}, c_{b})")
    print("PASS 5: Lemma 2.5 observation (O1) verified for all 14 non-(c_0,c_10) chords of E on C_12.")


# =============================================================================
# PASS 6: Forbidden-distance D_n-orbit classifications
# =============================================================================
def find_orbits(n: int, forb_dist: int, k: int) -> list[tuple[int, ...]]:
    def cdist(a: int, b: int) -> int:
        d = abs(a - b)
        return min(d, n - d)

    def canon(sub: tuple[int, ...]) -> tuple[int, ...]:
        best = None
        for r in range(n):
            s1 = tuple(sorted((x + r) % n for x in sub))
            s2 = tuple(sorted(((-x) + r) % n for x in sub))
            if best is None or s1 < best:
                best = s1
            if s2 < best:
                best = s2
        check(best is not None, "canon failed")
        return best  # type: ignore[return-value]

    orbits = set()
    for sub in itertools.combinations(range(n), k):
        if all(cdist(a, b) != forb_dist for a, b in itertools.combinations(sub, 2)):
            orbits.add(canon(sub))
    return sorted(orbits)


def pass6_orbits() -> None:
    o_234 = find_orbits(10, 2, 3)
    check(o_234 == [(0, 1, 4), (0, 1, 5), (0, 3, 6)], f"Unexpected L2.3(4) orbits: {o_234}")
    o_t1 = find_orbits(12, 3, 5)
    check(o_t1 == [(0, 1, 2, 6, 7), (0, 1, 2, 6, 8), (0, 2, 4, 6, 8)], f"Unexpected Thm1 orbits: {o_t1}")
    o_t2 = find_orbits(10, 2, 4)
    check(o_t2 == [(0, 1, 4, 5), (0, 1, 4, 7), (0, 1, 5, 6)], f"Unexpected Thm2 orbits: {o_t2}")
    print("PASS 6: All D_10 and D_12 forbidden-distance orbit classifications verified (3+3+3 orbits).")


# =============================================================================
# PASS 7: Verbatim & edge-level verification of the 160 witnesses listed in Section 5
# =============================================================================
def pass7_all_printed_witnesses() -> None:
    count = 0

    # --- A. Lemma 2.1(2): 2 blue C_10 cycles ---
    A4 = ["a_1", "a_2", "a_3", "a_4"]
    B6 = ["b_1", "b_2", "b_3", "b_4", "b_5", "b_6"]
    kb = {(a, b) for a in A4 for b in B6}
    verify_cycle_edges(
        "a_1 b_1 b_2 b_3 a_2 b_4 a_3 b_5 a_4 b_6 a_1".split(),
        kb | {("b_1", "b_2"), ("b_2", "b_3")},
        "Lemma 2.1(2) P_3",
        10,
    )
    verify_cycle_edges(
        "a_1 b_1 b_2 a_2 b_3 b_4 a_3 b_5 a_4 b_6 a_1".split(),
        kb | {("b_1", "b_2"), ("b_3", "b_4")},
        "Lemma 2.1(2) 2K_2",
        10,
    )
    count += 2

    # --- B. Lemma 2.3(3): 3 P_5 witnesses in C_6 + w ---
    c6w_edges = cycle_edges_str(6, "q") | {("w", "q_0"), ("w", "q_2"), ("w", "q_4")}
    for label, s in [
        ("Lemma 2.3(3) (q_0,q_2)", "q_0 q_5 q_4 w q_2"),
        ("Lemma 2.3(3) (q_1,q_3)", "q_1 q_0 q_5 q_4 q_3"),
        ("Lemma 2.3(3) (q_1,w)", "q_1 q_0 q_5 q_4 w"),
    ]:
        verify_path_edges(s.split(), c6w_edges, label, 5)
        count += 1

    # --- C. Lemma 2.3(4): 17 single-chord + 2 forced-chord P_9 witnesses on C_10 ---
    c10 = cycle_edges_str(10)
    l234_single = [
        ("L2.3(4) (0,1,4)", {"c_0", "c_1", "c_4"}, ("c_2", "c_0"), "c_1 c_2 c_0 c_9 c_8 c_7 c_6 c_5 c_4"),
        ("L2.3(4) (0,1,4)", {"c_0", "c_1", "c_4"}, ("c_2", "c_4"), "c_0 c_9 c_8 c_7 c_6 c_5 c_4 c_2 c_1"),
        ("L2.3(4) (0,1,4)", {"c_0", "c_1", "c_4"}, ("c_2", "c_5"), "c_0 c_9 c_8 c_7 c_6 c_5 c_2 c_3 c_4"),
        ("L2.3(4) (0,1,4)", {"c_0", "c_1", "c_4"}, ("c_2", "c_6"), "c_1 c_0 c_9 c_8 c_7 c_6 c_2 c_3 c_4"),
        ("L2.3(4) (0,1,4)", {"c_0", "c_1", "c_4"}, ("c_2", "c_9"), "c_0 c_1 c_2 c_9 c_8 c_7 c_6 c_5 c_4"),
        ("L2.3(4) (0,1,5)", {"c_0", "c_1", "c_5"}, ("c_3", "c_0"), "c_1 c_2 c_3 c_0 c_9 c_8 c_7 c_6 c_5"),
        ("L2.3(4) (0,1,5)", {"c_0", "c_1", "c_5"}, ("c_3", "c_1"), "c_0 c_9 c_8 c_7 c_6 c_5 c_4 c_3 c_1"),
        ("L2.3(4) (0,1,5)", {"c_0", "c_1", "c_5"}, ("c_3", "c_5"), "c_0 c_9 c_8 c_7 c_6 c_5 c_3 c_2 c_1"),
        ("L2.3(4) (0,1,5)", {"c_0", "c_1", "c_5"}, ("c_3", "c_6"), "c_1 c_0 c_9 c_8 c_7 c_6 c_3 c_4 c_5"),
        ("L2.3(4) (0,1,5)", {"c_0", "c_1", "c_5"}, ("c_3", "c_9"), "c_0 c_1 c_2 c_3 c_9 c_8 c_7 c_6 c_5"),
        ("L2.3(4) (0,3,6)", {"c_0", "c_3", "c_6"}, ("c_8", "c_1"), "c_0 c_9 c_8 c_1 c_2 c_3 c_4 c_5 c_6"),
        ("L2.3(4) (0,3,6)", {"c_0", "c_3", "c_6"}, ("c_8", "c_2"), "c_0 c_1 c_2 c_8 c_7 c_6 c_5 c_4 c_3"),
        ("L2.3(4) (0,3,6)", {"c_0", "c_3", "c_6"}, ("c_8", "c_4"), "c_3 c_2 c_1 c_0 c_9 c_8 c_4 c_5 c_6"),
        ("L2.3(4) (0,3,6)", {"c_0", "c_3", "c_6"}, ("c_8", "c_5"), "c_0 c_1 c_2 c_3 c_4 c_5 c_8 c_7 c_6"),
        ("L2.3(4) (0,3,6)", {"c_0", "c_3", "c_6"}, ("c_1", "c_5"), "c_0 c_9 c_8 c_7 c_6 c_5 c_1 c_2 c_3"),
        ("L2.3(4) (0,3,6)", {"c_0", "c_3", "c_6"}, ("c_1", "c_8"), "c_0 c_9 c_8 c_1 c_2 c_3 c_4 c_5 c_6"),
        ("L2.3(4) (0,3,6)", {"c_0", "c_3", "c_6"}, ("c_1", "c_9"), "c_0 c_1 c_9 c_8 c_7 c_6 c_5 c_4 c_3"),
    ]
    for label, E, chord, s in l234_single:
        verify_path_edges(s.split(), c10 | {chord}, f"{label} {chord}", 9, endpoint_set=E, require_edge=chord)
        count += 1
    verify_path_edges(
        "c_0 c_9 c_8 c_6 c_5 c_4 c_1 c_2 c_3".split(),
        c10 | {("c_8", "c_6"), ("c_1", "c_4")},
        "L2.3(4) (0,3,6) forced c_1c_4",
        9,
        endpoint_set={"c_0", "c_3", "c_6"},
    )
    verify_path_edges(
        "c_6 c_5 c_4 c_3 c_2 c_1 c_7 c_8 c_0".split(),
        c10 | {("c_8", "c_0"), ("c_1", "c_7")},
        "L2.3(4) (0,3,6) forced c_1c_7",
        9,
        endpoint_set={"c_0", "c_3", "c_6"},
    )
    count += 2

    # --- D. Lemma 2.3(5)(a)-(b): 13 + 8 = 21 B-join path witnesses ---
    c7v = cycle_edges_str(7, "q") | {("v", f"q_{i}") for i in range(7)}
    for ep, s in [
        (("q_0", "q_1"), "q_0 q_6 q_5 q_4 q_3 v q_1"),
        (("q_0", "q_2"), "q_0 q_6 q_5 q_4 q_3 v q_2"),
        (("q_0", "q_3"), "q_0 q_1 q_2 v q_5 q_4 q_3"),
    ]:
        verify_path_edges(s.split(), c7v, f"L2.3(5a) C_7 {ep}", 7, endpoints=ep)
        count += 1

    k4k4_verts = ["x", "a_1", "a_2", "a_3", "b_1", "b_2", "b_3"]
    k4k4 = (
        {(u, w) for u, w in itertools.combinations(["x", "a_1", "a_2", "a_3"], 2)}
        | {(u, w) for u, w in itertools.combinations(["x", "b_1", "b_2", "b_3"], 2)}
        | {("v", u) for u in k4k4_verts}
    )
    for ep, s in [
        (("a_1", "a_2"), "a_1 a_3 x b_1 b_2 v a_2"),
        (("a_1", "x"), "a_1 a_2 a_3 v b_1 b_2 x"),
        (("a_1", "b_1"), "a_1 a_2 a_3 x b_2 v b_1"),
    ]:
        verify_path_edges(s.split(), k4k4, f"L2.3(5a) K4.K4 {ep}", 7, endpoints=ep)
        count += 1

    c6wv = c6w_edges | {("v", f"q_{i}") for i in range(6)} | {("v", "w")}
    for ep, s in [
        (("q_0", "q_1"), "q_0 q_5 q_4 q_3 q_2 v q_1"),
        (("q_0", "q_2"), "q_0 q_5 q_4 w v q_1 q_2"),
        (("q_0", "q_3"), "q_0 q_1 q_2 w v q_4 q_3"),
        (("q_1", "q_3"), "q_1 q_0 w q_4 q_5 v q_3"),
        (("w", "q_0"), "w q_2 q_3 q_4 q_5 v q_0"),
        (("w", "q_1"), "w q_2 q_3 q_4 q_5 v q_1"),
    ]:
        verify_path_edges(s.split(), c6wv, f"L2.3(5a) C6+w {ep}", 7, endpoints=ep)
        count += 1

    c8v = cycle_edges_str(8, "q") | {("v", f"q_{i}") for i in range(8)}
    for ep, order, s in [
        (("q_0", "q_1"), 7, "q_0 q_7 q_6 q_5 q_4 v q_1"),
        (("q_0", "q_2"), 7, "q_0 q_7 q_6 q_5 q_4 v q_2"),
        (("q_0", "q_3"), 7, "q_0 q_7 q_6 q_5 q_4 v q_3"),
        (("q_0", "q_4"), 7, "q_0 q_1 q_2 v q_6 q_5 q_4"),
        (("q_0", "q_1"), 8, "q_0 q_7 q_6 q_5 q_4 q_3 v q_1"),
        (("q_0", "q_2"), 8, "q_0 q_7 q_6 q_5 q_4 q_3 v q_2"),
        (("q_0", "q_3"), 8, "q_0 q_7 q_6 q_5 q_4 v q_2 q_3"),
        (("q_0", "q_4"), 8, "q_0 q_1 q_2 v q_7 q_6 q_5 q_4"),
    ]:
        verify_path_edges(s.split(), c8v, f"L2.3(5b) C_8 {ep} P_{order}", order, endpoints=ep)
        count += 1

    # --- E. Lemma 2.4 explicit C_6, C_8, C_10 bipartite cycles ---
    # Case 1 (C_6)
    verify_cycle_edges(
        "r_i u r_j v_1 r_k v_2 r_i".split(),
        {("r_i", "u"), ("u", "r_j"), ("r_j", "v_1"), ("v_1", "r_k"), ("r_k", "v_2"), ("v_2", "r_i")},
        "L2.4 Case 1 C_6",
        6,
    )
    # Case 2 Subcase 2.1 (C_8)
    c6_bip = {("r_1", "v_1"), ("v_1", "r_2"), ("r_2", "v_2"), ("v_2", "r_3"), ("r_3", "v_3"), ("v_3", "r_1")}
    verify_cycle_edges(
        "r_1 x r_2 v_1 r_4 v_2 r_3 v_3 r_1".split(),
        c6_bip | {("r_1", "x"), ("r_2", "x"), ("r_4", "v_1"), ("r_4", "v_2")},
        "L2.4 Case 2.1 C_8",
        8,
    )
    # Case 3 (5 C_10 cycles)
    c8_bip = {
        ("r_1", "v_1"), ("v_1", "r_2"), ("r_2", "v_2"), ("v_2", "r_3"),
        ("r_3", "v_3"), ("v_3", "r_4"), ("r_4", "v_4"), ("v_4", "r_1"),
    }
    verify_cycle_edges(
        "r_1 y r_5 v_3 r_4 w r_3 v_2 r_2 v_1 r_1".split(),
        c8_bip | {("r_1", "y"), ("r_5", "y"), ("r_5", "v_3"), ("r_4", "w"), ("r_3", "w")},
        "L2.4 Case 3.2 C_10",
        10,
    )
    verify_cycle_edges(
        "r_2 x r_3 v_2 r_5 v_3 r_4 v_4 r_1 v_1 r_2".split(),
        c8_bip | {("r_2", "x"), ("r_3", "x"), ("r_5", "v_2"), ("r_5", "v_3")},
        "L2.4 Case 3.3a-disj C_10",
        10,
    )
    verify_cycle_edges(
        "r_1 v_1 r_4 x r_2 v_2 r_5 v_3 r_3 v_4 r_1".split(),
        c8_bip | {("r_4", "v_1"), ("r_4", "x"), ("r_2", "x"), ("r_5", "v_2"), ("r_5", "v_3"), ("r_3", "v_4")},
        "L2.4 Case 3.3a-final C_10",
        10,
    )
    verify_cycle_edges(
        "r_1 x r_3 v_2 r_2 v_1 r_5 v_3 r_4 v_4 r_1".split(),
        c8_bip | {("r_1", "x"), ("r_3", "x"), ("r_5", "v_1"), ("r_5", "v_3")},
        "L2.4 Case 3.3b-disj C_10",
        10,
    )
    verify_cycle_edges(
        "r_1 x r_2 v_2 r_3 v_1 r_5 v_3 r_4 v_4 r_1".split(),
        c8_bip | {("r_1", "x"), ("r_2", "x"), ("r_3", "v_1"), ("r_5", "v_1"), ("r_5", "v_3")},
        "L2.4 Case 3.3b-final-1 C_10",
        10,
    )
    verify_cycle_edges(
        "r_1 x r_4 v_2 r_2 v_4 r_3 v_1 r_5 v_3 r_1".split(),
        c8_bip | {("r_1", "x"), ("r_4", "x"), ("r_4", "v_2"), ("r_2", "v_4"), ("r_3", "v_4"), ("r_3", "v_1"), ("r_5", "v_1"), ("r_5", "v_3"), ("r_1", "v_3")},
        "L2.4 Case 3.3b-final-2 C_10",
        10,
    )
    count += 8

    # --- F. Lemma 2.5 explicit red C_13 and blue C_10 cycles ---
    c12 = cycle_edges_str(12)
    E_set = [ctok(i) for i in range(0, 12, 2)]
    O_set = [ctok(i) for i in range(1, 12, 2)]
    r1_E = {("r_1", e) for e in E_set}
    r3_O = {("r_3", o) for o in O_set}
    verify_cycle_edges(
        "r c_0 c_{11} c_{10} c_9 c_8 c_7 r_3 c_5 c_4 r_1 c_2 c_3 r".split(),
        c12 | r1_E | r3_O | {("r", "c_0"), ("r", "c_3")},
        "L2.5 (O4) dist 3 C_13",
        13,
    )
    verify_cycle_edges(
        "r c_0 c_{11} c_{10} c_9 c_8 r_1 c_2 c_3 r_3 c_7 c_6 c_5 r".split(),
        c12 | r1_E | r3_O | {("r", "c_0"), ("r", "c_5")},
        "L2.5 (O4) dist 5 C_13",
        13,
    )
    verify_cycle_edges(
        "r r_1 c_0 c_{11} c_{10} c_9 c_8 c_7 c_6 c_5 c_4 c_3 r_3 r".split(),
        c12 | r1_E | r3_O | {("r", "r_1"), ("r", "r_3")},
        "L2.5 (O4) I(r)=empty C_13",
        13,
    )
    verify_cycle_edges(
        "r_4 r_1 c_0 c_{10} c_9 c_8 c_7 c_6 c_5 c_4 c_3 c_2 c_1 r_4".split(),
        c12 | r1_E | {("r_4", "r_1"), ("c_0", "c_{10}"), ("r_4", "c_1")},
        "L2.5 Case (A) |R_1|=3 C_13",
        13,
    )
    # Blue C_10 cycles in Lemma 2.5(1) and 2.5(2)
    e6 = [f"e_{i}" for i in range(1, 7)]
    e6_path = {(e6[i], e6[i + 1]) for i in range(5)}
    e6_clique = set(itertools.combinations(e6, 2))
    verify_cycle_edges(
        "r_4 o_1 o_2 r_5 e_1 e_2 e_3 e_4 e_5 e_6 r_4".split(),
        e6_clique | {("r_4", "o_1"), ("o_1", "o_2"), ("o_2", "r_5")} | {("r_4", e) for e in e6} | {("r_5", e) for e in e6},
        "L2.5 Case (B) blue C_10",
        10,
    )
    verify_cycle_edges(
        "e_1 e_2 e_3 r_2 e_4 r_3 e_5 r_4 e_6 r_5 e_1".split(),
        e6_path | {(r, e) for r in ("r_2", "r_3", "r_4", "r_5") for e in e6},
        "L2.5 Case (A) |R_2|=4 blue C_10",
        10,
    )
    verify_cycle_edges(
        "w r_3 e_1 e_2 e_3 e_4 r_5 e_5 e_6 r_4 w".split(),
        e6_path | {("w", "r_3"), ("w", "r_4")} | {(r, e) for r in ("r_3", "r_4", "r_5") for e in e6},
        "L2.5 Case (A) |R_2|=3 blue C_10",
        10,
    )
    A9 = [f"a_{i}" for i in range(1, 10)]
    B8 = [f"b_{i}" for i in range(1, 9)]
    verify_cycle_edges(
        "a_1 b_1 b_3 b_4 b_5 b_2 a_2 a_3 a_4 a_5 a_1".split(),
        set(itertools.combinations(A9, 2)) | set(itertools.combinations(B8, 2)) | {("a_1", "b_1"), ("a_2", "b_2")},
        "L2.5(2) blue 2K_2 C_10",
        10,
    )
    verify_cycle_edges(
        "x a_2 a_4 a_5 a_6 a_7 a_8 a_9 v a_3 x".split(),
        set(itertools.combinations(A9, 2)) | {("v", a) for a in A9} | {("x", "a_2"), ("x", "a_3")},
        "L2.5(2) x-hub blue C_10",
        10,
    )
    count += 9

    # --- G. Section 3 (Theorem 1): 3-component cycle, small-B cuts, Step 3 matching orbits ---
    S5 = [f"s_{i}" for i in range(1, 6)]
    C2_4 = [f"b_{i}" for i in range(1, 5)]
    C3_4 = [f"c_{i}" for i in range(1, 5)]
    e_1244 = (
        set(itertools.combinations(C2_4, 2))
        | set(itertools.combinations(C3_4, 2))
        | {(s, v) for s in S5 for v in C2_4 + C3_4}
    )
    verify_cycle_edges(
        "s_1 b_1 b_2 s_2 c_1 c_2 s_3 b_3 b_4 s_4 c_3 s_5 c_4 s_1".split(),
        e_1244,
        "Thm 1 (12,4,4) C_13",
        13,
    )
    count += 1

    # Thm 1 Step 2 small-B cut chord witnesses
    thm1_step2_chords = [
        # (16,4) dist 2 (c_0, c_2), hub c_7, forb {7,8,9,10}
        (12, ("c_0", "c_2"), ("c_7", "c_0"), 7, "c_0 c_7 c_6 c_5 c_4 c_3 c_2"),
        (12, ("c_0", "c_2"), ("c_7", "c_1"), 8, "c_0 c_{11} c_{10} c_9 c_8 c_7 c_1 c_2"),
        (12, ("c_0", "c_2"), ("c_7", "c_2"), 7, "c_0 c_{11} c_{10} c_9 c_8 c_7 c_2"),
        (12, ("c_0", "c_2"), ("c_7", "c_3"), 8, "c_0 c_{11} c_{10} c_9 c_8 c_7 c_3 c_2"),
        (12, ("c_0", "c_2"), ("c_7", "c_4"), 9, "c_0 c_{11} c_{10} c_9 c_8 c_7 c_4 c_3 c_2"),
        (12, ("c_0", "c_2"), ("c_7", "c_5"), 10, "c_0 c_{11} c_{10} c_9 c_8 c_7 c_5 c_4 c_3 c_2"),
        (12, ("c_0", "c_2"), ("c_7", "c_9"), 10, "c_0 c_{11} c_{10} c_9 c_7 c_6 c_5 c_4 c_3 c_2"),
        (12, ("c_0", "c_2"), ("c_7", "c_{10}"), 9, "c_0 c_{11} c_{10} c_7 c_6 c_5 c_4 c_3 c_2"),
        (12, ("c_0", "c_2"), ("c_7", "c_{11}"), 8, "c_0 c_{11} c_7 c_6 c_5 c_4 c_3 c_2"),
        # (16,4) dist 1 (c_0, c_1), hub c_6, forb {7,8,9,10} (also reused by (16,3) Subcase 3)
        (12, ("c_0", "c_1"), ("c_6", "c_2"), 9, "c_0 c_{11} c_{10} c_9 c_8 c_7 c_6 c_2 c_1"),
        (12, ("c_0", "c_1"), ("c_6", "c_3"), 10, "c_0 c_{11} c_{10} c_9 c_8 c_7 c_6 c_3 c_2 c_1"),
        (12, ("c_0", "c_1"), ("c_6", "c_9"), 10, "c_0 c_{11} c_{10} c_9 c_6 c_5 c_4 c_3 c_2 c_1"),
        (12, ("c_0", "c_1"), ("c_6", "c_{10}"), 9, "c_0 c_{11} c_{10} c_6 c_5 c_4 c_3 c_2 c_1"),
        (12, ("c_0", "c_1"), ("c_6", "c_{11}"), 8, "c_0 c_{11} c_6 c_5 c_4 c_3 c_2 c_1"),
        # (16,3) dist 2 (c_0, c_2), hub c_6, forb {8,9,10}
        (12, ("c_0", "c_2"), ("c_6", "c_3"), 9, "c_0 c_{11} c_{10} c_9 c_8 c_7 c_6 c_3 c_2"),
        (12, ("c_0", "c_2"), ("c_6", "c_4"), 10, "c_0 c_{11} c_{10} c_9 c_8 c_7 c_6 c_4 c_3 c_2"),
        (12, ("c_0", "c_2"), ("c_6", "c_8"), 10, "c_0 c_{11} c_{10} c_9 c_8 c_6 c_5 c_4 c_3 c_2"),
        (12, ("c_0", "c_2"), ("c_6", "c_9"), 9, "c_0 c_{11} c_{10} c_9 c_6 c_5 c_4 c_3 c_2"),
        (12, ("c_0", "c_2"), ("c_6", "c_{10}"), 8, "c_0 c_{11} c_{10} c_6 c_5 c_4 c_3 c_2"),
        # (16,3) dist 6 (c_0, c_6), hub c_3, forb {8,9,10}
        (12, ("c_0", "c_6"), ("c_3", "c_7"), 10, "c_0 c_{11} c_{10} c_9 c_8 c_7 c_3 c_4 c_5 c_6"),
        (12, ("c_0", "c_6"), ("c_3", "c_8"), 9, "c_0 c_{11} c_{10} c_9 c_8 c_3 c_4 c_5 c_6"),
        (12, ("c_0", "c_6"), ("c_3", "c_9"), 8, "c_0 c_{11} c_{10} c_9 c_3 c_4 c_5 c_6"),
        (12, ("c_0", "c_6"), ("c_3", "c_{10}"), 9, "c_0 c_1 c_2 c_3 c_{10} c_9 c_8 c_7 c_6"),
        (12, ("c_0", "c_6"), ("c_3", "c_{11}"), 10, "c_0 c_1 c_2 c_3 c_{11} c_{10} c_9 c_8 c_7 c_6"),
        # (15,4) dist 1 (c_0, c_1), hub c_5, forb {7,8,9}
        (10, ("c_0", "c_1"), ("c_5", "c_2"), 8, "c_0 c_9 c_8 c_7 c_6 c_5 c_2 c_1"),
        (10, ("c_0", "c_1"), ("c_5", "c_3"), 9, "c_0 c_9 c_8 c_7 c_6 c_5 c_3 c_2 c_1"),
        (10, ("c_0", "c_1"), ("c_5", "c_7"), 9, "c_0 c_9 c_8 c_7 c_5 c_4 c_3 c_2 c_1"),
        (10, ("c_0", "c_1"), ("c_5", "c_8"), 8, "c_0 c_9 c_8 c_5 c_4 c_3 c_2 c_1"),
        (10, ("c_0", "c_1"), ("c_5", "c_9"), 7, "c_0 c_9 c_5 c_4 c_3 c_2 c_1"),
        # (15,4) dist 5 (c_0, c_5), hub c_2, forb {7,8,9}
        (10, ("c_0", "c_5"), ("c_2", "c_6"), 9, "c_0 c_9 c_8 c_7 c_6 c_2 c_3 c_4 c_5"),
        (10, ("c_0", "c_5"), ("c_2", "c_7"), 8, "c_0 c_9 c_8 c_7 c_2 c_3 c_4 c_5"),
        (10, ("c_0", "c_5"), ("c_2", "c_8"), 7, "c_0 c_9 c_8 c_2 c_3 c_4 c_5"),
        (10, ("c_0", "c_5"), ("c_2", "c_9"), 8, "c_0 c_1 c_2 c_9 c_8 c_7 c_6 c_5"),
    ]
    for n, ep, chord, order, s in thm1_step2_chords:
        base = c12 if n == 12 else c10
        verify_path_edges(s.split(), base | {chord}, f"Thm1 Step2 {ep} {chord}", order, endpoints=ep, require_edge=chord)
        count += 1
    verify_path_edges(
        "c_5 c_6 c_7 c_8 c_9 c_0 c_1 c_2 t_i".split(),
        c10 | {("c_2", "t_i")},
        "Thm1 (15,4) T-path",
        9,
        endpoints=("c_5", "t_i"),
    )
    count += 1

    # Thm 1 Step 3 matching bound (23 chord witnesses on C_12, P_10)
    thm1_step3 = [
        # Orbit 1: {0,1,2,6,7}
        ({"c_0", "c_1", "c_2", "c_6", "c_7"}, ("c_3", "c_0"), "c_1 c_2 c_3 c_0 c_{11} c_{10} c_9 c_8 c_7 c_6"),
        ({"c_0", "c_1", "c_2", "c_6", "c_7"}, ("c_3", "c_1"), "c_2 c_3 c_1 c_0 c_{11} c_{10} c_9 c_8 c_7 c_6"),
        ({"c_0", "c_1", "c_2", "c_6", "c_7"}, ("c_3", "c_5"), "c_0 c_{11} c_{10} c_9 c_8 c_7 c_6 c_5 c_3 c_2"),
        ({"c_0", "c_1", "c_2", "c_6", "c_7"}, ("c_3", "c_6"), "c_0 c_{11} c_{10} c_9 c_8 c_7 c_6 c_3 c_2 c_1"),
        ({"c_0", "c_1", "c_2", "c_6", "c_7"}, ("c_3", "c_7"), "c_0 c_{11} c_{10} c_9 c_8 c_7 c_3 c_4 c_5 c_6"),
        ({"c_0", "c_1", "c_2", "c_6", "c_7"}, ("c_3", "c_8"), "c_0 c_{11} c_{10} c_9 c_8 c_3 c_4 c_5 c_6 c_7"),
        ({"c_0", "c_1", "c_2", "c_6", "c_7"}, ("c_3", "c_9"), "c_1 c_0 c_{11} c_{10} c_9 c_3 c_4 c_5 c_6 c_7"),
        ({"c_0", "c_1", "c_2", "c_6", "c_7"}, ("c_3", "c_{10}"), "c_2 c_1 c_0 c_{11} c_{10} c_3 c_4 c_5 c_6 c_7"),
        ({"c_0", "c_1", "c_2", "c_6", "c_7"}, ("c_3", "c_{11}"), "c_0 c_1 c_2 c_3 c_{11} c_{10} c_9 c_8 c_7 c_6"),
        # Orbit 2: {0,1,2,6,8}
        ({"c_0", "c_1", "c_2", "c_6", "c_8"}, ("c_3", "c_0"), "c_1 c_2 c_3 c_0 c_{11} c_{10} c_9 c_8 c_7 c_6"),
        ({"c_0", "c_1", "c_2", "c_6", "c_8"}, ("c_3", "c_1"), "c_2 c_3 c_1 c_0 c_{11} c_{10} c_9 c_8 c_7 c_6"),
        ({"c_0", "c_1", "c_2", "c_6", "c_8"}, ("c_3", "c_5"), "c_0 c_{11} c_{10} c_9 c_8 c_7 c_6 c_5 c_3 c_2"),
        ({"c_0", "c_1", "c_2", "c_6", "c_8"}, ("c_3", "c_6"), "c_0 c_{11} c_{10} c_9 c_8 c_7 c_6 c_3 c_2 c_1"),
        ({"c_0", "c_1", "c_2", "c_6", "c_8"}, ("c_3", "c_7"), "c_0 c_{11} c_{10} c_9 c_8 c_7 c_3 c_4 c_5 c_6"),
        ({"c_0", "c_1", "c_2", "c_6", "c_8"}, ("c_3", "c_8"), "c_1 c_0 c_{11} c_{10} c_9 c_8 c_3 c_4 c_5 c_6"),
        ({"c_0", "c_1", "c_2", "c_6", "c_8"}, ("c_3", "c_9"), "c_0 c_{11} c_{10} c_9 c_3 c_4 c_5 c_6 c_7 c_8"),
        ({"c_0", "c_1", "c_2", "c_6", "c_8"}, ("c_3", "c_{10}"), "c_1 c_0 c_{11} c_{10} c_3 c_4 c_5 c_6 c_7 c_8"),
        ({"c_0", "c_1", "c_2", "c_6", "c_8"}, ("c_3", "c_{11}"), "c_0 c_1 c_2 c_3 c_{11} c_{10} c_9 c_8 c_7 c_6"),
        # Orbit 3: {0,2,4,6,8}
        ({"c_0", "c_2", "c_4", "c_6", "c_8"}, ("c_3", "c_1"), "c_2 c_3 c_1 c_0 c_{11} c_{10} c_9 c_8 c_7 c_6"),
        ({"c_0", "c_2", "c_4", "c_6", "c_8"}, ("c_3", "c_5"), "c_0 c_{11} c_{10} c_9 c_8 c_7 c_6 c_5 c_3 c_4"),
        ({"c_0", "c_2", "c_4", "c_6", "c_8"}, ("c_3", "c_7"), "c_0 c_{11} c_{10} c_9 c_8 c_7 c_3 c_4 c_5 c_6"),
        ({"c_0", "c_2", "c_4", "c_6", "c_8"}, ("c_3", "c_9"), "c_0 c_{11} c_{10} c_9 c_3 c_4 c_5 c_6 c_7 c_8"),
        ({"c_0", "c_2", "c_4", "c_6", "c_8"}, ("c_3", "c_{11}"), "c_0 c_1 c_2 c_3 c_{11} c_{10} c_9 c_8 c_7 c_6"),
    ]
    for E, chord, s in thm1_step3:
        verify_path_edges(s.split(), c12 | {chord}, f"Thm1 Step3 {chord}", 10, endpoint_set=E, require_edge=chord)
        count += 1

    # --- H. Section 4 (Theorem 2): small-B cuts + Step 3 matching orbits ---
    verify_path_edges(
        "c_0 c_1 c_2 t_4 c_7 c_6 c_5".split(),
        c10 | {("c_2", "t_4"), ("c_7", "t_4")},
        "Thm2 (15,3) T-bridge",
        7,
        endpoints=("c_0", "c_5"),
    )
    count += 1

    thm2_step2_chords = [
        # (14,4) d=7 dist 2 (c_0, c_2), hub c_6, forb {6,7,8}
        (("c_0", "c_2"), ("c_6", "c_0"), 6, "c_0 c_6 c_5 c_4 c_3 c_2"),
        (("c_0", "c_2"), ("c_6", "c_1"), 7, "c_0 c_9 c_8 c_7 c_6 c_1 c_2"),
        (("c_0", "c_2"), ("c_6", "c_2"), 6, "c_0 c_9 c_8 c_7 c_6 c_2"),
        (("c_0", "c_2"), ("c_6", "c_3"), 7, "c_0 c_9 c_8 c_7 c_6 c_3 c_2"),
        (("c_0", "c_2"), ("c_6", "c_4"), 8, "c_0 c_9 c_8 c_7 c_6 c_4 c_3 c_2"),
        (("c_0", "c_2"), ("c_6", "c_8"), 8, "c_0 c_9 c_8 c_6 c_5 c_4 c_3 c_2"),
        (("c_0", "c_2"), ("c_6", "c_9"), 7, "c_0 c_9 c_6 c_5 c_4 c_3 c_2"),
        # (14,4) d=7 dist 1 (c_0, c_1), hub c_5, forb {6,7,8}
        (("c_0", "c_1"), ("c_5", "c_0"), 6, "c_0 c_5 c_4 c_3 c_2 c_1"),
        (("c_0", "c_1"), ("c_5", "c_1"), 7, "c_0 c_9 c_8 c_7 c_6 c_5 c_1"),
        (("c_0", "c_1"), ("c_5", "c_2"), 8, "c_0 c_9 c_8 c_7 c_6 c_5 c_2 c_1"),
        (("c_0", "c_1"), ("c_5", "c_8"), 8, "c_0 c_9 c_8 c_5 c_4 c_3 c_2 c_1"),
        (("c_0", "c_1"), ("c_5", "c_9"), 7, "c_0 c_9 c_5 c_4 c_3 c_2 c_1"),
    ]
    for ep, chord, order, s in thm2_step2_chords:
        verify_path_edges(s.split(), c10 | {chord}, f"Thm2 (14,4) {ep} {chord}", order, endpoints=ep, require_edge=chord)
        count += 1
    verify_path_edges(
        "c_1 c_2 c_3 c_4 c_5 t_i".split(),
        c10 | {("c_5", "t_i")},
        "Thm2 (14,4) T-path P_6",
        6,
        endpoints=("c_1", "t_i"),
    )
    verify_path_edges(
        "c_0 c_9 c_8 c_7 c_6 c_5 t_i".split(),
        c10 | {("c_5", "t_i")},
        "Thm2 (14,4) T-path P_7",
        7,
        endpoints=("c_0", "t_i"),
    )
    count += 2

    # Thm 2 Step 3 matching bound (23 chord witnesses + 3 T-bridges on C_10, P_9)
    thm2_step3 = [
        # Orbit 1: {0,1,4,5}, c_2 and c_6
        ({"c_0", "c_1", "c_4", "c_5"}, ("c_2", "c_0"), "c_1 c_2 c_0 c_9 c_8 c_7 c_6 c_5 c_4"),
        ({"c_0", "c_1", "c_4", "c_5"}, ("c_2", "c_4"), "c_0 c_9 c_8 c_7 c_6 c_5 c_4 c_2 c_1"),
        ({"c_0", "c_1", "c_4", "c_5"}, ("c_2", "c_5"), "c_0 c_9 c_8 c_7 c_6 c_5 c_2 c_3 c_4"),
        ({"c_0", "c_1", "c_4", "c_5"}, ("c_2", "c_6"), "c_0 c_9 c_8 c_7 c_6 c_2 c_3 c_4 c_5"),
        ({"c_0", "c_1", "c_4", "c_5"}, ("c_2", "c_7"), "c_1 c_0 c_9 c_8 c_7 c_2 c_3 c_4 c_5"),
        ({"c_0", "c_1", "c_4", "c_5"}, ("c_2", "c_9"), "c_0 c_1 c_2 c_9 c_8 c_7 c_6 c_5 c_4"),
        ({"c_0", "c_1", "c_4", "c_5"}, ("c_6", "c_1"), "c_0 c_9 c_8 c_7 c_6 c_1 c_2 c_3 c_4"),
        ({"c_0", "c_1", "c_4", "c_5"}, ("c_6", "c_2"), "c_0 c_9 c_8 c_7 c_6 c_2 c_3 c_4 c_5"),
        ({"c_0", "c_1", "c_4", "c_5"}, ("c_6", "c_3"), "c_1 c_0 c_9 c_8 c_7 c_6 c_3 c_4 c_5"),
        ({"c_0", "c_1", "c_4", "c_5"}, ("c_6", "c_4"), "c_0 c_9 c_8 c_7 c_6 c_4 c_3 c_2 c_1"),
        ({"c_0", "c_1", "c_4", "c_5"}, ("c_6", "c_8"), "c_0 c_9 c_8 c_6 c_5 c_4 c_3 c_2 c_1"),
        # Orbit 2: {0,1,4,7}, c_2
        ({"c_0", "c_1", "c_4", "c_7"}, ("c_2", "c_0"), "c_1 c_2 c_0 c_9 c_8 c_7 c_6 c_5 c_4"),
        ({"c_0", "c_1", "c_4", "c_7"}, ("c_2", "c_4"), "c_0 c_9 c_8 c_7 c_6 c_5 c_4 c_2 c_1"),
        ({"c_0", "c_1", "c_4", "c_7"}, ("c_2", "c_5"), "c_0 c_9 c_8 c_7 c_6 c_5 c_2 c_3 c_4"),
        ({"c_0", "c_1", "c_4", "c_7"}, ("c_2", "c_6"), "c_1 c_0 c_9 c_8 c_7 c_6 c_2 c_3 c_4"),
        ({"c_0", "c_1", "c_4", "c_7"}, ("c_2", "c_8"), "c_0 c_9 c_8 c_2 c_3 c_4 c_5 c_6 c_7"),
        ({"c_0", "c_1", "c_4", "c_7"}, ("c_2", "c_9"), "c_0 c_1 c_2 c_9 c_8 c_7 c_6 c_5 c_4"),
        # Orbit 3: {0,1,5,6}, c_3
        ({"c_0", "c_1", "c_5", "c_6"}, ("c_3", "c_0"), "c_1 c_2 c_3 c_0 c_9 c_8 c_7 c_6 c_5"),
        ({"c_0", "c_1", "c_5", "c_6"}, ("c_3", "c_1"), "c_0 c_9 c_8 c_7 c_6 c_5 c_4 c_3 c_1"),
        ({"c_0", "c_1", "c_5", "c_6"}, ("c_3", "c_5"), "c_0 c_9 c_8 c_7 c_6 c_5 c_3 c_2 c_1"),
        ({"c_0", "c_1", "c_5", "c_6"}, ("c_3", "c_6"), "c_1 c_0 c_9 c_8 c_7 c_6 c_3 c_4 c_5"),
        ({"c_0", "c_1", "c_5", "c_6"}, ("c_3", "c_7"), "c_1 c_0 c_9 c_8 c_7 c_3 c_4 c_5 c_6"),
        ({"c_0", "c_1", "c_5", "c_6"}, ("c_3", "c_9"), "c_0 c_1 c_2 c_3 c_9 c_8 c_7 c_6 c_5"),
    ]
    for E, chord, s in thm2_step3:
        verify_path_edges(s.split(), c10 | {chord}, f"Thm2 Step3 {chord}", 9, endpoint_set=E, require_edge=chord)
        count += 1

    for label, E, bridge_edges, s in [
        ("Thm2 Step3 Orbit 1 T-bridge", {"c_0", "c_1", "c_4", "c_5"}, {("c_2", "t"), ("c_6", "t")}, "c_4 c_3 c_2 t c_6 c_7 c_8 c_9 c_0"),
        ("Thm2 Step3 Orbit 2 T-bridge", {"c_0", "c_1", "c_4", "c_7"}, {("c_2", "t"), ("c_9", "t")}, "c_0 c_9 t c_2 c_3 c_4 c_5 c_6 c_7"),
        ("Thm2 Step3 Orbit 3 T-bridge", {"c_0", "c_1", "c_5", "c_6"}, {("c_3", "t"), ("c_8", "t")}, "c_0 c_1 c_2 c_3 t c_8 c_7 c_6 c_5"),
    ]:
        verify_path_edges(s.split(), c10 | bridge_edges, label, 9, endpoint_set=E)
        count += 1

    check(count == 160, f"Expected 160 witnesses, verified {count}")
    print(f"PASS 7: Verified {count} explicit chord, bridge, cycle, and B-join witnesses verbatim against PAPER.md.")


def main() -> None:
    pass1_lower_bounds()
    pass2_km_minus_e()
    pass3_b_join_and_c8()
    pass4_lemma23_6()
    pass5_lemma25_o1()
    pass6_orbits()
    pass7_all_printed_witnesses()
    print("\nALL PYTHON VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
