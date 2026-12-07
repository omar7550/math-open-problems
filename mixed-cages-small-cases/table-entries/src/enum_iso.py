#!/usr/bin/env python3
"""Isomorphism-aware exact SAT enumeration of (r, z, 5)-mixed graphs using
interactive CaDiCaL (enum_cadical_io), nauty canonicalization, and verifier.py.

For each found graph G, we verify G from the definition, record its canonical
nauty key, and enumerate all EB-tree labelings of G that satisfy the encoder's
lex-leader constraints (using exact signature-bucket pruning on each orbit),
blocking all of them at once. Every blocked assignment is explicitly isomorphic
to G, so no non-isomorphic graph can ever be lost.
"""

from __future__ import annotations

import argparse
import collections
import itertools
import json
import subprocess
import time
from pathlib import Path
from typing import Dict, Iterable, List, Sequence, Set, Tuple

from canon import canonical_key
from encoder import MixedCageEncoder
from verifier import verify_mixed_graph


def extract_lex_pairs(
    enc: MixedCageEncoder,
) -> List[Tuple[List[Tuple[int, int]], List[Tuple[int, int]], bool]]:
    """Return the exact (vec_a, vec_b, reverse_arcs) lists for every lex-leader generator."""
    assert enc.root is not None
    seq = enc._global_var_sequence()
    checks = []
    actions: List[Tuple[List[int], bool]] = [(p, False) for p in enc.root.direct_gens]
    if enc.use_reversal and enc.root.reversal_perm is not None:
        actions.append((enc.root.reversal_perm, True))
    for perm, rev_arcs in actions:
        va: List[Tuple[int, int]] = []
        vb: List[Tuple[int, int]] = []
        seen = set()
        for u, v in seq:
            v1 = enc.S[(u, v)]
            pu, pv = perm[u], perm[v]
            v2 = enc.S[(pv, pu)] if rev_arcs else enc.S[(pu, pv)]
            if v1 == v2:
                continue
            key = (v1, v2) if v1 < v2 else (v2, v1)
            if key in seen:
                continue
            seen.add(key)
            va.append((u, v))
            vb.append((pv, pu) if rev_arcs else (pu, pv))
        checks.append((va, vb, rev_arcs))
    return checks


def satisfies_lex(
    step_mat: List[List[int]],
    inv_map: List[int],
    checks: Sequence[Tuple[List[Tuple[int, int]], List[Tuple[int, int]], bool]],
    lex_max: bool,
) -> bool:
    """Check whether relabeled graph (label i -> original vertex inv_map[i]) satisfies all lex checks."""
    for va, vb, _ in checks:
        for (u1, v1), (u2, v2) in zip(va, vb):
            b1 = step_mat[inv_map[u1]][inv_map[v1]]
            b2 = step_mat[inv_map[u2]][inv_map[v2]]
            if b1 != b2:
                if lex_max and b1 < b2:
                    return False
                if (not lex_max) and b1 > b2:
                    return False
                break
    return True


def sorted_orbit_perms(
    step_mat: List[List[int]],
    assigned: Dict[int, int],
    orbit_labels: Sequence[int],
    verts: Sequence[int],
    lex_max: bool,
) -> Iterable[Tuple[int, ...]]:
    """Yield all permutations of `verts` that respect the row-major prefix signature
    against all labels strictly smaller than min(orbit_labels).
    Because every adjacent transposition (orbit_labels[j], orbit_labels[j+1]) in a
    contiguous orbit compares row-major entries against rows 0..min(orbit_labels)-1
    first, any lex-leader solution MUST place `verts` in sorted order of their
    prefix signatures (descending for lex_max, ascending for lex_min), permuting
    only within equal-signature buckets.
    """
    if len(verts) <= 1:
        yield tuple(verts)
        return
    limit = min(orbit_labels)
    prefix_orig = [assigned[i] for i in range(limit)]
    buckets: Dict[Tuple[int, ...], List[int]] = collections.defaultdict(list)
    for v in verts:
        sig = tuple(
            bit
            for oi in prefix_orig
            for bit in (step_mat[oi][v], step_mat[v][oi])
        )
        buckets[sig].append(v)
    ordered_keys = sorted(buckets.keys(), reverse=lex_max)
    bucket_perms = [list(itertools.permutations(buckets[k])) for k in ordered_keys]
    for choice in itertools.product(*bucket_perms):
        yield tuple(v for grp in choice for v in grp)


def enumerate_eb_embeddings_g5(
    n: int,
    r: int,
    z: int,
    edges: Sequence[Tuple[int, int]],
    arcs: Sequence[Tuple[int, int]],
    enc: MixedCageEncoder,
    checks: Sequence[Tuple[List[Tuple[int, int]], List[Tuple[int, int]]]],
) -> List[List[int]]:
    """Return all inv_map (label -> orig vertex) of G matching the EB(r,z,5) root
    and satisfying the encoder's lex-leader constraints.
    """
    undir: List[Set[int]] = [set() for _ in range(n)]
    out_a: List[Set[int]] = [set() for _ in range(n)]
    in_a: List[Set[int]] = [set() for _ in range(n)]
    step_mat = [[0] * n for _ in range(n)]
    for u, v in edges:
        undir[u].add(v)
        undir[v].add(u)
        step_mat[u][v] = 1
        step_mat[v][u] = 1
    for u, v in arcs:
        out_a[u].add(v)
        in_a[v].add(u)
        step_mat[u][v] = 1

    roles = enc.root.vertex_roles
    assert roles["spine"] == [0, 1, 2]
    p1_idx = roles["M1_l1"]
    m2_l1_idx = roles["M2_l1"]
    m2_l2_idx = roles["M2_l2"]
    p3_idx = roles["M3_l1"]
    a_idx = roles["A"]
    b_idx = roles["B"]
    x_idx = roles["X"]
    lex_max = enc.sym_break == "lex_max"

    results: List[List[int]] = []
    seen_s_keys: Set[Tuple[int, ...]] = set()

    for s1 in range(n):
        for s0 in sorted(in_a[s1]):
            for s2 in sorted(out_a[s1]):
                if s0 == s2:
                    continue
                P1 = sorted(undir[s0])
                P2 = sorted(undir[s1])
                Q2 = {p: sorted(undir[p] - {s1}) for p in P2}
                P3 = sorted(undir[s2])
                A = sorted(in_a[s0])
                B = sorted(out_a[s2])
                tree_set = {s0, s1, s2} | set(P1) | set(P2) | set(P3) | set(A) | set(B)
                for p in P2:
                    tree_set.update(Q2[p])
                if len(tree_set) != n - len(x_idx):
                    continue
                X = sorted(set(range(n)) - tree_set)

                base = {0: s0, 1: s1, 2: s2}

                for p1_perm in sorted_orbit_perms(step_mat, base, p1_idx, P1, lex_max):
                    d1 = dict(base)
                    for lbl, v in zip(p1_idx, p1_perm):
                        d1[lbl] = v

                    for p2_perm in itertools.permutations(P2):
                        d2a = dict(d1)
                        for lbl, v in zip(m2_l1_idx, p2_perm):
                            d2a[lbl] = v
                        # Leaf swaps inside each branch of M2_l2.
                        q_lists = []
                        for b_i, p in enumerate(p2_perm):
                            off = b_i * (r - 1)
                            lbls = m2_l2_idx[off : off + (r - 1)]
                            q_lists.append(
                                list(sorted_orbit_perms(step_mat, d2a, lbls, Q2[p], lex_max))
                            )
                        for q_choice in itertools.product(*q_lists):
                            d2 = dict(d2a)
                            flat_q = [q for grp in q_choice for q in grp]
                            for lbl, v in zip(m2_l2_idx, flat_q):
                                d2[lbl] = v

                            for p3_perm in sorted_orbit_perms(step_mat, d2, p3_idx, P3, lex_max):
                                d3 = dict(d2)
                                for lbl, v in zip(p3_idx, p3_perm):
                                    d3[lbl] = v

                                for a_perm in sorted_orbit_perms(step_mat, d3, a_idx, A, lex_max):
                                    d4 = dict(d3)
                                    for lbl, v in zip(a_idx, a_perm):
                                        d4[lbl] = v

                                    for b_perm in sorted_orbit_perms(step_mat, d4, b_idx, B, lex_max):
                                        d5 = dict(d4)
                                        for lbl, v in zip(b_idx, b_perm):
                                            d5[lbl] = v

                                        for x_perm in sorted_orbit_perms(step_mat, d5, x_idx, X, lex_max):
                                            d6 = dict(d5)
                                            for lbl, v in zip(x_idx, x_perm):
                                                d6[lbl] = v
                                            inv_map = [d6[i] for i in range(n)]
                                            if satisfies_lex(step_mat, inv_map, checks, lex_max):
                                                sig = tuple(
                                                    step_mat[inv_map[u]][inv_map[v]]
                                                    for u in range(n)
                                                    for v in range(n)
                                                    if u != v
                                                )
                                                if sig not in seen_s_keys:
                                                    seen_s_keys.add(sig)
                                                    results.append(inv_map)
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Isomorphism-aware exact enumeration for g=5.")
    parser.add_argument("--n", type=int, required=True)
    parser.add_argument("--r", type=int, required=True)
    parser.add_argument("--z", type=int, required=True)
    parser.add_argument("--card-method", choices=["seq", "tot"], default="tot")
    parser.add_argument("--enum-io-bin", default="./enum_cadical_io")
    parser.add_argument("--work-dir", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, required=True)
    parser.add_argument("--max-cages", type=int, default=1000)
    parser.add_argument("--use-reversal", action="store_true")
    args = parser.parse_args()

    enc = MixedCageEncoder(
        n=args.n,
        r=args.r,
        z=args.z,
        g=5,
        root_mode="eb",
        sym_break="lex_max",
        use_reversal=args.use_reversal,
        card_method=args.card_method,
    )
    args.work_dir.mkdir(parents=True, exist_ok=True)
    cnf_path = args.work_dir / "instance.cnf"
    enc.cnf.write_dimacs(cnf_path)
    blocked_clauses_path = args.work_dir / "blocked_clauses.txt"
    blocked_clauses_path.write_text("", encoding="utf-8")
    max_ea = max(max(enc.E.values()), max(enc.A.values()))
    checks = extract_lex_pairs(enc)

    proc = subprocess.Popen(
        [args.enum_io_bin, str(cnf_path), "1", str(max_ea)],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        text=True,
        bufsize=1,
    )
    assert proc.stdin is not None and proc.stdout is not None

    unique_graphs: Dict[str, Dict[str, object]] = {}
    solve_calls = 0
    total_blocked = 0
    exhausted = False
    t0 = time.monotonic()

    ea_vars_e = sorted(enc.E.items())
    ea_vars_a = sorted(enc.A.items())

    def save_checkpoint(is_exhausted: bool) -> None:
        out = {
            "n": args.n,
            "r": args.r,
            "z": args.z,
            "g": 5,
            "exhausted": is_exhausted,
            "solve_calls": solve_calls,
            "total_blocked_embeddings": total_blocked,
            "non_isomorphic_count": len(unique_graphs),
            "elapsed_sec": round(time.monotonic() - t0, 3),
            "graphs": list(unique_graphs.values()),
        }
        args.out_json.parent.mkdir(parents=True, exist_ok=True)
        args.out_json.write_text(json.dumps(out, indent=2), encoding="utf-8")

    try:
        while len(unique_graphs) < args.max_cages:
            proc.stdin.write("SOLVE\n")
            proc.stdin.flush()
            resp = proc.stdout.readline().strip()
            solve_calls += 1
            if resp == "UNSAT":
                exhausted = True
                break
            if not resp.startswith("SAT"):
                raise RuntimeError(f"Unexpected response: {resp}")
            true_vars = {int(x) for x in resp.split()[1:]}
            graph = enc.decode_model(true_vars)
            info = verify_mixed_graph(
                graph["n"], graph["edges"], graph["arcs"], r=args.r, z=args.z, g=5, exact_girth=True
            )
            key = canonical_key(graph["n"], graph["edges"], graph["arcs"])
            is_new = key not in unique_graphs
            if is_new:
                graph["girth_verified"] = info["girth"]
                graph["witness_cycle"] = info["witness_cycle"]
                graph["canonical_d6"] = key
                unique_graphs[key] = graph

            graphs_to_block = [graph]
            if args.use_reversal:
                rev_arcs = [[v, u] for u, v in graph["arcs"]]
                rev_key = canonical_key(graph["n"], graph["edges"], rev_arcs)
                if rev_key != key:
                    rev_graph = {
                        "n": graph["n"],
                        "r": args.r,
                        "z": args.z,
                        "g": 5,
                        "edges": graph["edges"],
                        "arcs": rev_arcs,
                    }
                    rev_info = verify_mixed_graph(
                        rev_graph["n"], rev_graph["edges"], rev_graph["arcs"],
                        r=args.r, z=args.z, g=5, exact_girth=True,
                    )
                    if rev_key not in unique_graphs:
                        rev_graph["girth_verified"] = rev_info["girth"]
                        rev_graph["witness_cycle"] = rev_info["witness_cycle"]
                        rev_graph["canonical_d6"] = rev_key
                        unique_graphs[rev_key] = rev_graph
                    graphs_to_block.append(rev_graph)

            new_clauses: List[str] = []
            cur_block = [(-v if v in true_vars else v) for v in range(1, max_ea + 1)]
            new_clauses.append(" ".join(str(x) for x in cur_block))

            total_emb = 0
            for gg in graphs_to_block:
                embeddings = enumerate_eb_embeddings_g5(
                    args.n, args.r, args.z, gg["edges"], gg["arcs"], enc, checks
                )
                total_emb += len(embeddings)
                edge_set = {(min(u, v), max(u, v)) for u, v in gg["edges"]}
                arc_set = {(u, v) for u, v in gg["arcs"]}
                for inv_map in embeddings:
                    lits: List[int] = []
                    for (u, v), var in ea_vars_e:
                        ou, ov = inv_map[u], inv_map[v]
                        present = (min(ou, ov), max(ou, ov)) in edge_set
                        lits.append(-var if present else var)
                    for (u, v), var in ea_vars_a:
                        ou, ov = inv_map[u], inv_map[v]
                        present = (ou, ov) in arc_set
                        lits.append(-var if present else var)
                    new_clauses.append(" ".join(str(x) for x in lits))

            with blocked_clauses_path.open("a", encoding="utf-8") as bf:
                for cl_str in new_clauses:
                    proc.stdin.write("BLOCK " + cl_str + "\n")
                    bf.write(cl_str + " 0\n")
            proc.stdin.flush()
            total_blocked += len(new_clauses)
            save_checkpoint(False)
            print(
                f"solve #{solve_calls}: new={is_new}, total_unique={len(unique_graphs)}, "
                f"blocked_embeddings={total_emb}, elapsed={time.monotonic()-t0:.1f}s",
                flush=True,
            )
    finally:
        proc.stdin.write("QUIT\n")
        proc.stdin.flush()
        proc.wait(timeout=10)

    save_checkpoint(exhausted)
    elapsed = time.monotonic() - t0
    print(
        f"DONE ENUM_ISO ({args.r},{args.z},5) n={args.n}: "
        f"non_iso={len(unique_graphs)}, exhausted={exhausted}, solve_calls={solve_calls}, "
        f"blocked={total_blocked}, time={elapsed:.2f}s"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
