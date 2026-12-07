#!/usr/bin/env python3
"""Exact zero-float verification for 3-uniform complete tripartite Ramsey numbers
R(K_{1,1,c_1}^{(3)}, K_{1,1,c_2}^{(3)}; 3) and multicolor R(K_{1,1,c_1}^{(3)}, ..., K_{1,1,c_k}^{(3)}; 3).

Checks performed (pure Python stdlib, integer arithmetic only, zero floats,
zero assert statements, zero true-division operators):
  1. Algebraic equivalence of Dehon's (1983) simple 2-(v, 3, lambda) conditions
     with the mod-6 obstruction criterion for all 36 residue pairs and all
     1 <= c_1, c_2 <= 100, plus exact coverage of all obstructed cases by direct
     Dehon designs on v' = c_1 + c_2 - 1 or the 1-vertex cone construction on
     c_1 = c_2 = 0 (mod 6).
  2. Explicit r-regular circulant graph verification for all even m = 4 (mod 6),
     10 <= m <= 70, and all odd 1 <= r <= m - 1, plus explicit 1-vertex cone
     witness on K_11^(3) proving R(K_{1,1,6}^{(3)}, K_{1,1,6}^{(3)}; 3) = 12
     using a cyclic simple 2-(10, 3, 4) design and a 5-regular circulant graph.
  3. Complete exact constructive witnesses and small-case verification for all
     2-color pairs 1 <= c_1 <= c_2 <= 5 (both lower-bound colorings on R - 1
     vertices and non-existence / divisibility upper bounds on R vertices).
  4. Exhaustive classification of all 6 partitions of the v = 7 Cayley locus
     S = sum(c_i - 1) = 5 (c_i >= 2): exact witnesses for (5,2), (4,3), (4,2,2),
     exhaustive proof of non-existence of (2,2,1) on K_7^(3) + witness on K_6^(3)
     giving R(K_{1,1,3}^{(3)}, K_{1,1,3}^{(3)}, K_{1,1,2}^{(3)}; 3) = 7,
     exhaustive proof of no 3 disjoint STS(7) (Cayley 1850) + explicit 4-coloring
     of K_6^(3) giving R(K_{1,1,3}^{(3)}, K_{1,1,2}^{(3)}, K_{1,1,2}^{(3)}, K_{1,1,2}^{(3)}; 3) = 7,
     and exhaustive proof of no 5-Pasch partition of K_6^(3) + cyclic 5-coloring
     of K_5^(3) giving R_5(K_{1,1,2}^{(3)}; 3) = 6.
  5. Explicit 6-class linear partition of K_7^(3) (S = 6) and explicit Z_7-cyclic
     large set LS(2, 3, 9) partitioning K_9^(3) into 7 disjoint STS(9), plus
     exact count and parameter checks of the multicolor Lu-Teirlinck families
     across 2 <= k, c <= 12.
"""

import itertools
import sys


def require(cond, msg):
    if not cond:
        print(f"[FAIL] {msg}", file=sys.stderr)
        sys.exit(1)


def dehon_admissible(v, lam):
    """Dehon (1983) necessary and sufficient conditions for a simple 2-(v, 3, lam)
    design on v >= 3 points (including trivial lam = 0 empty design)."""
    if v < 3:
        return False
    if lam < 0 or lam > v - 2:
        return False
    if (lam * (v - 1)) % 2 != 0:
        return False
    if (lam * v * (v - 1)) % 6 != 0:
        return False
    return True


def is_obstructed_2color(c1, c2):
    both_even = (c1 % 2 == 0) and (c2 % 2 == 0)
    mod3_pair = {c1 % 3, c2 % 3} == {0, 2}
    return both_even or mod3_pair


def exact_2color_formula(c1, c2):
    if is_obstructed_2color(c1, c2):
        return c1 + c2
    return c1 + c2 + 1


def check_2color_coloring(n, red_triples, c1, c2):
    """Verify that red_triples is a valid subset of K_n^(3) such that every pair
    has red codegree <= c1 - 1 and blue codegree <= c2 - 1."""
    all_t = set(itertools.combinations(range(n), 3))
    red_set = set()
    for t in red_triples:
        st = tuple(sorted(t))
        require(len(st) == 3 and st in all_t, f"Invalid triple {t} on n={n}")
        red_set.add(st)
    require(len(red_set) == len(red_triples), f"Duplicate triple in witness on n={n}")
    pair_red = {p: 0 for p in itertools.combinations(range(n), 2)}
    for t in red_set:
        for p in itertools.combinations(t, 2):
            pair_red[p] += 1
    for p, dr in pair_red.items():
        db = (n - 2) - dr
        if dr >= c1 or db >= c2:
            return False
    return True


def check_multicolor_partition(n, color_classes, caps):
    """Verify that color_classes partition all triples of K_n^(3) and class i
    has maximum pair codegree <= caps[i] (i.e. avoids K_{1,1,caps[i]+1}^{(3)})."""
    all_t = set(itertools.combinations(range(n), 3))
    seen = set()
    require(len(color_classes) == len(caps), "Color classes / caps length mismatch")
    for idx, cl in enumerate(color_classes):
        pair_cnt = {p: 0 for p in itertools.combinations(range(n), 2)}
        for t in cl:
            st = tuple(sorted(t))
            require(len(st) == 3 and st in all_t, f"Invalid triple {t} in class {idx}")
            require(st not in seen, f"Overlapping triple {st} in class {idx}")
            seen.add(st)
            for p in itertools.combinations(st, 2):
                pair_cnt[p] += 1
        max_cd = max(pair_cnt.values()) if pair_cnt else 0
        require(
            max_cd <= caps[idx],
            f"Class {idx} on K_{n}^(3) has codegree {max_cd} > cap {caps[idx]}",
        )
    require(len(seen) == len(all_t), f"Partition covered {len(seen)} != {len(all_t)} triples")


def check_1_algebraic_characterization():
    # Verify across all 1 <= c1, c2 <= 100 (which covers all 36 mod-6 classes with margin)
    direct_count = 0
    obstructed_direct_count = 0
    obstructed_cone_count = 0

    for c1 in range(1, 101):
        for c2 in range(1, 101):
            v = c1 + c2
            lam = c1 - 1
            obstructed = is_obstructed_2color(c1, c2)
            # Edge case c1 = c2 = 1 has v = 2 < 3, handled separately: R(K_3^(3), K_3^(3); 3) = 3 = c1 + c2 + 1
            if c1 == 1 and c2 == 1:
                require(not obstructed, "(1, 1) must not be obstructed")
                direct_count += 1
                continue
            adm = dehon_admissible(v, lam)
            require(
                adm == (not obstructed),
                f"Dehon mismatch at (c1={c1}, c2={c2}): adm={adm}, obstructed={obstructed}",
            )
            # Symmetry check: complement has lam2 = c2 - 1
            require(
                dehon_admissible(v, c2 - 1) == adm,
                f"Complement symmetry mismatch at (c1={c1}, c2={c2})",
            )
            if not obstructed:
                direct_count += 1
            else:
                require(c1 >= 2 and c2 >= 2, f"Obstructed pair has c_i = 1: ({c1}, {c2})")
                v_prime = c1 + c2 - 1
                ok1 = dehon_admissible(v_prime, c1 - 1)
                ok2 = dehon_admissible(v_prime, c1 - 2)
                if ok1 or ok2:
                    require(
                        not (c1 % 6 == 0 and c2 % 6 == 0),
                        f"Unexpected direct design at ({c1}, {c2})",
                    )
                    obstructed_direct_count += 1
                else:
                    require(
                        c1 % 6 == 0 and c2 % 6 == 0,
                        f"Non-(0,0) mod 6 pair lacked direct v' design: ({c1}, {c2})",
                    )
                    m = v_prime - 1
                    lam_u = c1 - 2
                    deg_g = c1 - 1
                    require(m % 6 == 4 and m >= 10, f"Cone base m={m} invalid at ({c1}, {c2})")
                    require(
                        dehon_admissible(m, lam_u),
                        f"Cone base design 2-({m}, 3, {lam_u}) not Dehon-admissible",
                    )
                    require(
                        deg_g % 2 == 1 and 1 <= deg_g <= m - 1,
                        f"Cone circulant degree {deg_g} invalid for m={m}",
                    )
                    obstructed_cone_count += 1

    # Verify all 36 residue classes mod 6 explicitly
    mod6_direct = 0
    mod6_vprime = 0
    mod6_cone = 0
    for r1 in range(6):
        for r2 in range(6):
            c1 = r1 if r1 != 0 else 6
            c2 = r2 if r2 != 0 else 6
            if not is_obstructed_2color(c1, c2):
                mod6_direct += 1
            else:
                vp = c1 + c2 - 1
                if dehon_admissible(vp, c1 - 1) or dehon_admissible(vp, c1 - 2):
                    mod6_vprime += 1
                else:
                    require(r1 == 0 and r2 == 0, f"Unexpected residue ({r1}, {r2})")
                    mod6_cone += 1
    require(
        mod6_direct == 21 and mod6_vprime == 14 and mod6_cone == 1,
        f"Mod-6 partition mismatch: {(mod6_direct, mod6_vprime, mod6_cone)}",
    )
    print(
        f"[PASS] Check 1: Dehon equivalence & mod-6 coverage verified on 10000 pairs "
        f"(direct={direct_count}, obstructed_vprime={obstructed_direct_count}, "
        f"obstructed_cone={obstructed_cone_count}; 36 mod-6 classes = 21+14+1)."
    )


def build_odd_regular_circulant(m, r):
    """Construct a simple r-regular circulant graph on Z_m for even m and odd 1 <= r <= m - 1."""
    require(m % 2 == 0 and r % 2 == 1 and 1 <= r <= m - 1, f"Invalid circulant params m={m}, r={r}")
    half_m = m // 2
    k_steps = (r - 1) // 2
    steps = set()
    for s in range(1, k_steps + 1):
        steps.add(s)
        steps.add(m - s)
    steps.add(half_m)
    require(len(steps) == r, f"Step set size {len(steps)} != {r}")
    edges = set()
    for u in range(m):
        for s in steps:
            v = (u + s) % m
            require(u != v, "Self-loop in circulant")
            edges.add((u, v) if u < v else (v, u))
    deg = [0] * m
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    require(all(d == r for d in deg), f"Circulant not {r}-regular on m={m}")
    require(len(edges) * 2 == m * r, f"Edge count mismatch on m={m}, r={r}")
    return edges


def check_2_circulants_and_cone_6_6():
    # Verify circulant construction for all m = 4 (mod 6), 10 <= m <= 70, all odd 1 <= r <= m - 1
    circulant_count = 0
    for m in range(10, 71, 6):
        for r in range(1, m, 2):
            build_odd_regular_circulant(m, r)
            circulant_count += 1

    # Explicit 1-vertex cone construction on K_11^(3) proving R(K_{1,1,6}^{(3)}, K_{1,1,6}^{(3)}; 3) = 12
    # Base simple 2-(10, 3, 4) design on Z_10 generated by 6 cyclic base blocks (60 triples)
    base_blocks_10 = [
        (0, 1, 2),
        (0, 1, 3),
        (0, 1, 5),
        (0, 2, 5),
        (0, 2, 6),
        (0, 3, 6),
    ]
    design_10 = set()
    for blk in base_blocks_10:
        for shift in range(10):
            design_10.add(tuple(sorted(((x + shift) % 10) for x in blk)))
    require(len(design_10) == 60, f"Expected 60 blocks in 2-(10,3,4), got {len(design_10)}")

    # Verify design_10 is an exact simple 2-(10, 3, 4) design
    pair_cnt_10 = {p: 0 for p in itertools.combinations(range(10), 2)}
    for t in design_10:
        for p in itertools.combinations(t, 2):
            pair_cnt_10[p] += 1
    require(all(v == 4 for v in pair_cnt_10.values()), "Base 2-(10,3,4) failed codegree 4 check")

    # 5-regular circulant graph on Z_10
    edges_10 = build_odd_regular_circulant(10, 5)
    require(len(edges_10) == 25, f"Expected 25 edges in 5-regular graph on 10 vertices, got {len(edges_10)}")

    # Cone with apex vertex 10
    red_11 = list(design_10) + [(u, v, 10) for u, v in sorted(edges_10)]
    require(len(red_11) == 85, f"Expected 85 red triples on K_11^(3), got {len(red_11)}")
    require(
        check_2color_coloring(11, red_11, 6, 6),
        "Cone witness on K_11^(3) failed K_{1,1,6}^{(3)}-freeness",
    )

    # Verify exact codegree range {4, 5} on all 55 pairs of K_11^(3)
    pair_red_11 = {p: 0 for p in itertools.combinations(range(11), 2)}
    for t in red_11:
        for p in itertools.combinations(t, 2):
            pair_red_11[p] += 1
    vals_11 = set(pair_red_11.values())
    require(vals_11 == {4, 5}, f"Expected red codegrees {{4, 5}}, got {vals_11}")
    # Confirm no 2-(12, 3, 5) or 2-(11, 3, 5) or 2-(11, 3, 4) design exists
    require(not dehon_admissible(12, 5), "2-(12,3,5) should be inadmissible")
    require(not dehon_admissible(11, 5), "2-(11,3,5) should be inadmissible")
    require(not dehon_admissible(11, 4), "2-(11,3,4) should be inadmissible")

    print(
        f"[PASS] Check 2: Verified {circulant_count} odd-regular circulants (m=10..70) and "
        f"explicit K_11^(3) cone witness (85 red / 80 blue triples, all 55 pairs have codegree in {{4,5}}) "
        f"for R(K_{{1,1,6}}^{{(3)}}, K_{{1,1,6}}^{{(3)}}; 3) = 12."
    )


def find_simple_design(v, lam):
    """Exact backtracking finder for a simple 2-(v, 3, lam) design on small v <= 10."""
    if lam == 0:
        return []
    triples = list(itertools.combinations(range(v), 3))
    if lam == v - 2:
        return triples
    if lam * 2 > v - 2:
        comp = set(find_simple_design(v, (v - 2) - lam))
        return [t for t in triples if t not in comp]
    pairs = list(itertools.combinations(range(v), 2))
    pidx = {p: i for i, p in enumerate(pairs)}
    t_pairs = [tuple(pidx[p] for p in itertools.combinations(t, 2)) for t in triples]
    p_triples = [[] for _ in range(len(pairs))]
    for ti, ps in enumerate(t_pairs):
        for p in ps:
            p_triples[p].append(ti)

    used = [False] * len(triples)
    deg = [0] * len(pairs)
    chosen = []
    solution = []

    def backtrack():
        if solution:
            return
        best_p = -1
        best_cands = None
        for p in range(len(pairs)):
            if deg[p] < lam:
                cands = [
                    ti
                    for ti in p_triples[p]
                    if (not used[ti]) and all(deg[q] < lam for q in t_pairs[ti])
                ]
                need = lam - deg[p]
                if len(cands) < need:
                    return
                if best_cands is None or len(cands) < len(best_cands):
                    best_p = p
                    best_cands = cands
        if best_p == -1:
            solution.extend(chosen)
            return
        need = lam - deg[best_p]
        for comb in itertools.combinations(best_cands, need):
            ok = True
            for ti in comb:
                for q in t_pairs[ti]:
                    deg[q] += 1
                    if deg[q] > lam:
                        ok = False
                used[ti] = True
                chosen.append(ti)
            if ok:
                backtrack()
                if solution:
                    return
            for ti in comb:
                for q in t_pairs[ti]:
                    deg[q] -= 1
                used[ti] = False
                chosen.pop()

    backtrack()
    require(bool(solution), f"Failed to construct simple 2-({v}, 3, {lam}) design")
    return [triples[ti] for ti in solution]


def check_3_small_2color_table():
    # Verify exact R(K_{1,1,c1}^{(3)}, K_{1,1,c2}^{(3)}; 3) for all 1 <= c1 <= c2 <= 5
    verified_pairs = 0
    diagonal_vals = {}
    for c1 in range(1, 6):
        for c2 in range(c1, 6):
            r_val = exact_2color_formula(c1, c2)
            n_witness = r_val - 1
            if n_witness < 3:
                # Only (1, 1): R = 3, witness K_2^(3) has 0 triples
                require(c1 == 1 and c2 == 1 and r_val == 3, f"Unexpected n_witness < 3 at {(c1, c2)}")
            else:
                if not is_obstructed_2color(c1, c2):
                    # Exact simple 2-(c1+c2, 3, c1-1) design on n_witness = c1 + c2 vertices
                    red = find_simple_design(n_witness, c1 - 1)
                else:
                    # Obstructed: n_witness = c1 + c2 - 1; pick admissible lam in {c1 - 1, c1 - 2}
                    if dehon_admissible(n_witness, c1 - 1):
                        red = find_simple_design(n_witness, c1 - 1)
                    else:
                        require(
                            dehon_admissible(n_witness, c1 - 2),
                            f"No direct witness for small pair {(c1, c2)}",
                        )
                        red = find_simple_design(n_witness, c1 - 2)
                require(
                    check_2color_coloring(n_witness, red, c1, c2),
                    f"Witness failed at (c1={c1}, c2={c2}), n={n_witness}",
                )
            # Upper bound check at r_val:
            # Either r_val = c1 + c2 + 1 (pigeonhole: r_val - 2 = c1 + c2 - 1 > (c1-1)+(c2-1)),
            # or r_val = c1 + c2 and Dehon admissibility fails at (c1 + c2, c1 - 1).
            if r_val == c1 + c2 + 1:
                require(r_val - 2 > (c1 - 1) + (c2 - 1), "Pigeonhole upper bound check failed")
            else:
                require(
                    r_val == c1 + c2 and (not dehon_admissible(c1 + c2, c1 - 1)),
                    f"Obstructed upper bound check failed at {(c1, c2)}",
                )
            if c1 == c2:
                diagonal_vals[c1] = r_val
            verified_pairs += 1

    require(
        diagonal_vals == {1: 3, 2: 4, 3: 7, 4: 8, 5: 11},
        f"Diagonal values mismatch: {diagonal_vals}",
    )
    print(
        f"[PASS] Check 3: All {verified_pairs} off-diagonal & diagonal 2-color pairs (1 <= c_1 <= c_2 <= 5) "
        f"constructively verified; diagonal R(K_{{1,1,c}}^{{(3)}}, K_{{1,1,c}}^{{(3)}}; 3) for c=1..5 = [3, 4, 7, 8, 11]."
    )


def enumerate_all_sts7():
    """Enumerate all STS(7) (Fano planes) on {0, ..., 6} directly by backtracking."""
    triples = list(itertools.combinations(range(7), 3))
    pairs = list(itertools.combinations(range(7), 2))
    pidx = {p: i for i, p in enumerate(pairs)}
    t_pairs = [tuple(pidx[p] for p in itertools.combinations(t, 2)) for t in triples]
    p_triples = [[] for _ in range(len(pairs))]
    for ti, ps in enumerate(t_pairs):
        for p in ps:
            p_triples[p].append(ti)

    deg = [0] * 21
    chosen = []
    results = []

    def backtrack():
        best_p = -1
        for p in range(21):
            if deg[p] == 0:
                best_p = p
                break
        if best_p == -1:
            results.append(frozenset(triples[ti] for ti in chosen))
            return
        for ti in p_triples[best_p]:
            ps = t_pairs[ti]
            if deg[ps[0]] == 0 and deg[ps[1]] == 0 and deg[ps[2]] == 0:
                for q in ps:
                    deg[q] = 1
                chosen.append(ti)
                backtrack()
                chosen.pop()
                for q in ps:
                    deg[q] = 0

    backtrack()
    return results


def check_4_cayley_v7_locus():
    # Enumerate ALL STS(7) on {0..6} directly (no symmetry assumption)
    all_sts7 = enumerate_all_sts7()
    require(len(all_sts7) == 30, f"Expected 30 STS(7), got {len(all_sts7)}")

    # Verify S_7 acts transitively on all 30 STS(7)
    f0 = frozenset(tuple(sorted(((x + i) % 7) for x in (0, 1, 3))) for i in range(7))
    require(f0 in all_sts7, "Cyclic Fano plane not in enumerated STS(7)")
    orbit_f0 = set()
    for perm in itertools.permutations(range(7)):
        orbit_f0.add(frozenset(tuple(sorted((perm[a], perm[b], perm[c]))) for a, b, c in f0))
    require(orbit_f0 == set(all_sts7), "S_7 did not act transitively on all 30 STS(7)")

    # Disjointness graph among all 30 STS(7): verify max clique size is 2 (Cayley 1850)
    disjoint_from_f0 = [f for f in all_sts7 if f.isdisjoint(f0)]
    require(len(disjoint_from_f0) == 8, f"Expected 8 STS(7) disjoint from f0, got {len(disjoint_from_f0)}")
    has_triple_disjoint = False
    for i in range(len(disjoint_from_f0)):
        for j in range(i + 1, len(disjoint_from_f0)):
            if disjoint_from_f0[i].isdisjoint(disjoint_from_f0[j]):
                has_triple_disjoint = True
    require(not has_triple_disjoint, "Found 3 mutually disjoint STS(7), contradicting Cayley 1850")

    all_t7 = set(itertools.combinations(range(7), 3))
    f1 = disjoint_from_f0[0]
    comp_f0 = sorted(all_t7 - f0)
    comp_f0_f1 = sorted(all_t7 - f0 - f1)

    # Partition 1: (4, 1) -> c = (5, 2), R = 8
    check_multicolor_partition(7, [comp_f0, sorted(f0)], [4, 1])
    # Partition 2: (3, 2) -> c = (4, 3), R = 8
    check_multicolor_partition(7, [comp_f0_f1, sorted(f0 | f1)], [3, 2])
    # Partition 3: (3, 1, 1) -> c = (4, 2, 2), R = 8
    check_multicolor_partition(7, [comp_f0_f1, sorted(f0), sorted(f1)], [3, 1, 1])

    # Partition 4: (2, 2, 1) -> c = (3, 3, 2): exhaustively prove NO partition of K_7^(3) into (2,2,1)
    # By S_7-transitivity on STS(7), WLOG the lambda=1 class is f0; search all 2-(7,3,2) in all_t7 - f0.
    rem28 = sorted(all_t7 - f0)
    pairs7 = list(itertools.combinations(range(7), 2))
    pidx7 = {p: i for i, p in enumerate(pairs7)}
    t_pairs28 = [tuple(pidx7[p] for p in itertools.combinations(t, 2)) for t in rem28]
    p_triples28 = [[] for _ in range(21)]
    for pos, ps in enumerate(t_pairs28):
        for p in ps:
            p_triples28[p].append(pos)
    used28 = [False] * 28
    deg28 = [0] * 21
    found_221 = False

    def search_221():
        nonlocal found_221
        if found_221:
            return
        best_p = -1
        best_cands = None
        for p in range(21):
            if deg28[p] < 2:
                cands = [
                    pos
                    for pos in p_triples28[p]
                    if (not used28[pos]) and all(deg28[q] < 2 for q in t_pairs28[pos])
                ]
                need = 2 - deg28[p]
                if len(cands) < need:
                    return
                if best_cands is None or len(cands) < len(best_cands):
                    best_p = p
                    best_cands = cands
        if best_p == -1:
            found_221 = True
            return
        need = 2 - deg28[best_p]
        for comb in itertools.combinations(best_cands, need):
            ok = True
            for pos in comb:
                for q in t_pairs28[pos]:
                    deg28[q] += 1
                    if deg28[q] > 2:
                        ok = False
                used28[pos] = True
            if ok:
                search_221()
                if found_221:
                    return
            for pos in comb:
                for q in t_pairs28[pos]:
                    deg28[q] -= 1
                used28[pos] = False

    search_221()
    require(not found_221, "Unexpected (2, 2, 1) partition of K_7^(3) found")

    # Explicit K_6^(3) witness for (2, 2, 1) -> R(K_{1,1,3}, K_{1,1,3}, K_{1,1,2}; 3) = 7
    d6_1 = [
        (0, 1, 2), (0, 1, 3), (0, 2, 4), (0, 3, 5), (0, 4, 5),
        (1, 2, 5), (1, 3, 4), (1, 4, 5), (2, 3, 4), (2, 3, 5),
    ]
    all_t6 = set(itertools.combinations(range(6), 3))
    d6_2 = sorted(all_t6 - set(d6_1))
    check_multicolor_partition(6, [d6_1, d6_2, []], [2, 2, 1])

    # Partition 5: (2, 1, 1, 1) -> c = (3, 2, 2, 2):
    # Upper bound R <= 7 follows from no 3 mutually disjoint STS(7) (checked above).
    # Explicit K_6^(3) witness: d6_1 (codegree 2) + three linear classes partitioning d6_2 (sizes 4, 3, 3)
    lin6_0 = [(0, 1, 4), (0, 2, 3), (1, 3, 5), (2, 4, 5)]
    lin6_1 = [(0, 1, 5), (0, 3, 4), (1, 2, 3)]
    lin6_2 = [(0, 2, 5), (1, 2, 4), (3, 4, 5)]
    check_multicolor_partition(6, [d6_1, lin6_0, lin6_1, lin6_2], [2, 1, 1, 1])

    # Partition 6: (1, 1, 1, 1, 1) -> c = (2, 2, 2, 2, 2) (kite, k = 5):
    # First prove directly that max linear 3-graph on K_6^(3) has size 4, and enumerate ALL size-4 linear 3-graphs on K_6^(3).
    t6_list = sorted(all_t6)
    t6_masks = []
    pairs6 = list(itertools.combinations(range(6), 2))
    pidx6 = {p: i for i, p in enumerate(pairs6)}
    for t in t6_list:
        m = 0
        for p in itertools.combinations(t, 2):
            m |= 1 << pidx6[p]
        t6_masks.append(m)

    # Every linear 3-graph on 6 vertices has at most floor((6/3)*floor(5/2)) = 4 edges;
    # confirm no size-5 linear 3-graph exists and collect all size-4 linear 3-graphs (Pasch configurations).
    pasch_list = []
    has_lin5 = False

    def enum_lin6(start_idx, used_mask, cur):
        nonlocal has_lin5
        if len(cur) == 4:
            pasch_list.append(frozenset(cur))
            for nxt in range(start_idx, 20):
                if (used_mask & t6_masks[nxt]) == 0:
                    has_lin5 = True
            return
        rem_need = 4 - len(cur)
        for nxt in range(start_idx, 20 - rem_need + 1):
            if (used_mask & t6_masks[nxt]) == 0:
                cur.append(nxt)
                enum_lin6(nxt + 1, used_mask | t6_masks[nxt], cur)
                cur.pop()

    enum_lin6(0, 0, [])
    require(not has_lin5, "Unexpected 5-edge linear 3-graph on K_6^(3)")
    require(len(pasch_list) == 30, f"Expected 30 Pasch configs on K_6^(3), got {len(pasch_list)}")

    # Verify S_6 acts transitively on all 30 Pasch configs
    p0_triples = frozenset(t6_list[i] for i in pasch_list[0])
    orbit_p0 = set()
    for perm in itertools.permutations(range(6)):
        orbit_p0.add(frozenset(tuple(sorted((perm[a], perm[b], perm[c]))) for a, b, c in p0_triples))
    all_pasch_triples = {frozenset(t6_list[i] for i in ps) for ps in pasch_list}
    require(orbit_p0 == all_pasch_triples, "S_6 did not act transitively on all 30 Pasch configs")

    # Since 5 * 4 = 20 = C(6, 3), any 5-color kite-free coloring of K_6^(3) must partition
    # K_6^(3) into 5 disjoint Pasch configs; WLOG first is pasch_list[0].
    p0 = pasch_list[0]
    disj_p0 = [p for p in pasch_list if p.isdisjoint(p0)]
    require(len(disj_p0) == 15, f"Expected 15 Pasch configs disjoint from p0, got {len(disj_p0)}")
    found_5pasch = False
    for i, p1 in enumerate(disj_p0):
        r1 = [p for p in disj_p0[i + 1 :] if p.isdisjoint(p1)]
        for j, p2 in enumerate(r1):
            r2 = [p for p in r1[j + 1 :] if p.isdisjoint(p2)]
            for k_idx, p3 in enumerate(r2):
                for p4 in r2[k_idx + 1 :]:
                    if p3.isdisjoint(p4):
                        found_5pasch = True
    require(not found_5pasch, "Unexpected 5-Pasch partition of K_6^(3)")

    # Explicit cyclic 5-coloring of K_5^(3) (5 classes of 2 triples each) -> R_5(K_{1,1,2}^{(3)}; 3) = 6
    cyc5 = [
        [
            tuple(sorted(((0 + s) % 5, (1 + s) % 5, (2 + s) % 5))),
            tuple(sorted(((1 + s) % 5, (3 + s) % 5, (4 + s) % 5))),
        ]
        for s in range(5)
    ]
    check_multicolor_partition(5, cyc5, [1, 1, 1, 1, 1])

    print(
        "[PASS] Check 4: Complete v=7 Cayley locus (all 6 partitions of S=5) exhaustively verified: "
        "R(5,2)=8, R(4,3)=8, R(4,2,2)=8, R(3,3,2)=7, R(3,2,2,2)=7, R(2,2,2,2,2)=6."
    )


def check_5_multicolor_S6_and_LS9():
    # Explicit 6-class linear partition of K_7^(3) (sizes 7, 7, 5, 6, 5, 5)
    k7_6lin = [
        [(0, 1, 3), (0, 2, 6), (0, 4, 5), (1, 2, 4), (1, 5, 6), (2, 3, 5), (3, 4, 6)],
        [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)],
        [(0, 1, 4), (0, 2, 3), (1, 2, 5), (1, 3, 6), (4, 5, 6)],
        [(0, 1, 5), (0, 2, 4), (0, 3, 6), (1, 2, 3), (2, 5, 6), (3, 4, 5)],
        [(0, 1, 6), (0, 2, 5), (1, 3, 4), (2, 4, 6), (3, 5, 6)],
        [(0, 3, 5), (0, 4, 6), (1, 2, 6), (1, 4, 5), (2, 3, 4)],
    ]
    check_multicolor_partition(7, k7_6lin, [1, 1, 1, 1, 1, 1])

    # Demonstrate grouping for S = 6 obstructed tuples:
    # (3, 3, 3) -> caps (2, 2, 2), v=8 fails 6 | 2*8*7 => R_3(K_{1,1,3}^{(3)}; 3) = 8
    require(not dehon_admissible(8, 2), "2-(8,3,2) should be inadmissible")
    check_multicolor_partition(
        7,
        [k7_6lin[0] + k7_6lin[1], k7_6lin[2] + k7_6lin[3], k7_6lin[4] + k7_6lin[5]],
        [2, 2, 2],
    )
    # (4, 3, 2) -> caps (3, 2, 1), v=8 fails 2 | 3*7 => R(K_{1,1,4}, K_{1,1,3}, K_{1,1,2}; 3) = 8
    require(not dehon_admissible(8, 3), "2-(8,3,3) should be inadmissible")
    check_multicolor_partition(
        7,
        [k7_6lin[0] + k7_6lin[1] + k7_6lin[2], k7_6lin[3] + k7_6lin[4], k7_6lin[5]],
        [3, 2, 1],
    )

    # Explicit Z_7-cyclic LS(2, 3, 9): 7 disjoint STS(9) partitioning K_9^(3) (84 triples)
    base_sts9 = [
        (0, 1, 6), (0, 2, 5), (0, 3, 4), (0, 7, 8),
        (1, 2, 4), (1, 3, 8), (1, 5, 7), (2, 3, 7),
        (2, 6, 8), (3, 5, 6), (4, 5, 8), (4, 6, 7),
    ]
    ls9 = []
    for s in range(7):
        sts_s = [
            tuple(sorted(((x + s) % 7 if x < 7 else x) for x in blk))
            for blk in base_sts9
        ]
        ls9.append(sts_s)
    check_multicolor_partition(9, ls9, [1, 1, 1, 1, 1, 1, 1])

    # Demonstrate LS(2, 3, 9) grouping on S = 7 (v = 9) -> R(K_{1,1,4}, K_{1,1,3}, K_{1,1,3}; 3) = 10
    check_multicolor_partition(
        9,
        [ls9[0] + ls9[1] + ls9[2], ls9[3] + ls9[4], ls9[5] + ls9[6]],
        [3, 2, 2],
    )
    # Demonstrate LS(2, 3, 9) grouping on S = 8 (v' = 9, v = 10 obstructed for lam = 3)
    # -> R(K_{1,1,4}, K_{1,1,4}, K_{1,1,3}; 3) = 10
    require(not dehon_admissible(10, 3), "2-(10,3,3) should be inadmissible")
    check_multicolor_partition(
        9,
        [ls9[0] + ls9[1] + ls9[2], ls9[3] + ls9[4] + ls9[5], ls9[6]],
        [3, 3, 2],
    )

    # Exact count and parameter check of diagonal multicolor Lu-Teirlinck families across 2 <= k, c <= 12
    top_hits = 0
    mid_hits = 0
    for k in range(2, 13):
        for c in range(2, 13):
            s_val = k * (c - 1)
            v = s_val + 2
            vp = s_val + 1
            if v % 6 in (1, 3) and v != 7:
                require(dehon_admissible(v, c - 1), f"LS(2,3,{v}) should be admissible for c={c}")
                top_hits += 1
            elif vp % 6 in (1, 3) and vp != 7 and (not dehon_admissible(v, c - 1)):
                require(vp >= 3 and dehon_admissible(vp, 1), f"LS(2,3,{vp}) should be STS-admissible")
                mid_hits += 1
    require(
        top_hits == 11 and mid_hits == 41,
        f"Unexpected Lu-Teirlinck family counts: top_hits={top_hits}, mid_hits={mid_hits}",
    )

    print(
        f"[PASS] Check 5: Verified explicit 6-class linear partition of K_7^(3) (S=6), "
        f"explicit Z_7-cyclic LS(2,3,9) (7 disjoint STS(9) = 84 triples), and "
        f"diagonal multicolor Lu-Teirlinck families on 2 <= k, c <= 12 "
        f"(exact S+3 hits={top_hits}, exact S+2 hits={mid_hits})."
    )


def main():
    check_1_algebraic_characterization()
    check_2_circulants_and_cone_6_6()
    check_3_small_2color_table()
    check_4_cayley_v7_locus()
    check_5_multicolor_S6_and_LS9()
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
