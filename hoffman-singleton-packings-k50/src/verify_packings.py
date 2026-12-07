#!/usr/bin/env python3
"""Exact integer verification of all archived packings and Lean table decoding.

Uses only the Python 3.10+ standard library and performs no bare assertions
(safe under python3 -O).

Checks performed:
  1. For every packing file packings/*.sol:
     - Each copy is a simple graph on 50 vertices ({0..49}), 7-regular, with 175 edges.
     - Its 50x50 integer adjacency matrix A satisfies A^2 + A - 6*I = J in exact integer
       arithmetic, which establishes srg(50, 7, 0, 1) (hence the Hoffman-Singleton graph
       by uniqueness).
     - All copies in the packing are pairwise edge-disjoint (union size = 175 * k).
     - Reports the number of copies, union size, and the degree (and triangle/component
       summary) of the leftover graph K_50 \\ union.
  2. Decodes fwdTbl and bwdTbl directly from lean/HoffmanSingletonPacking.lean, verifies
     that they are mutually inverse bijections on {0..49}, reconstructs the six copies via
     Robertson's pentagon-pentagram adjacency robAdj as defined in the Lean file, and
     confirms that the resulting 6-packing equals one of the archived packings.
"""
import glob
import os
import re
import sys


def die(msg: str) -> None:
    print(f"VERIFY FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def parse_packing(path: str) -> list[frozenset[tuple[int, int]]]:
    with open(path, encoding="utf-8") as fh:
        lines = [line.strip() for line in fh if line.strip() and not line.lstrip().startswith("#")]
    if not lines:
        die(f"{path}: empty file")
    try:
        k = int(lines[0])
    except ValueError as exc:
        die(f"{path}: invalid copy count {lines[0]!r}: {exc}")
    if len(lines) != 1 + k:
        die(f"{path}: expected {k} copy lines, found {len(lines) - 1}")
    copies: list[frozenset[tuple[int, int]]] = []
    for idx in range(k):
        toks = lines[1 + idx].split()
        if len(toks) != 350:
            die(f"{path} copy {idx}: expected 350 integers, got {len(toks)}")
        nums = [int(t) for t in toks]
        edges: set[tuple[int, int]] = set()
        for j in range(175):
            u, v = nums[2 * j], nums[2 * j + 1]
            if not (0 <= u < 50 and 0 <= v < 50) or u == v:
                die(f"{path} copy {idx}: invalid edge ({u}, {v})")
            e = (u, v) if u < v else (v, u)
            if e in edges:
                die(f"{path} copy {idx}: duplicate edge {e}")
            edges.add(e)
        if len(edges) != 175:
            die(f"{path} copy {idx}: expected 175 edges, got {len(edges)}")
        copies.append(frozenset(edges))
    return copies


def verify_srg_matrix(edges: frozenset[tuple[int, int]], label: str) -> None:
    """Check 7-regularity and A^2 + A - 6*I = J in exact Python integers."""
    A = [[0] * 50 for _ in range(50)]
    for u, v in edges:
        A[u][v] = 1
        A[v][u] = 1
    for u in range(50):
        if A[u][u] != 0:
            die(f"{label}: loop at vertex {u}")
        deg = sum(A[u])
        if deg != 7:
            die(f"{label}: vertex {u} has degree {deg}, expected 7")
    # Compute A^2 + A - 6*I in exact integers and compare with J (all ones).
    for u in range(50):
        Au = A[u]
        for v in range(50):
            Av = A[v]
            a2_uv = 0
            for w in range(50):
                a2_uv += Au[w] * Av[w]
            val = a2_uv + Au[v] - (6 if u == v else 0)
            if val != 1:
                die(f"{label}: (A^2 + A - 6I)[{u}][{v}] = {val}, expected 1")


def leftover_summary(union_edges: set[tuple[int, int]]) -> tuple[list[int], int, int, list[int]]:
    adj = [set() for _ in range(50)]
    n_left = 0
    for u in range(50):
        for v in range(u + 1, 50):
            if (u, v) not in union_edges:
                adj[u].add(v)
                adj[v].add(u)
                n_left += 1
    degs = sorted(set(len(adj[v]) for v in range(50)))
    c3 = 0
    for u in range(50):
        for v in adj[u]:
            if v > u:
                for w in adj[v]:
                    if w > v and w in adj[u]:
                        c3 += 1
    comp = [-1] * 50
    nc = 0
    for start in range(50):
        if comp[start] < 0:
            stack = [start]
            comp[start] = nc
            while stack:
                a = stack.pop()
                for b in adj[a]:
                    if comp[b] < 0:
                        comp[b] = nc
                        stack.append(b)
            nc += 1
    comp_sizes = sorted((comp.count(c) for c in range(nc)), reverse=True)
    return degs, n_left, c3, comp_sizes


def rob_adj(u: int, v: int) -> bool:
    """Robertson's pentagon-pentagram adjacency, matching robAdj in HoffmanSingletonPacking.lean."""
    if u < 25:
        if v < 25:
            return (u // 5 == v // 5) and (((u % 5 + 1) % 5 == v % 5) or ((v % 5 + 1) % 5 == u % 5))
        return (v - 25) % 5 == (u % 5 + (u // 5) * ((v - 25) // 5)) % 5
    if v < 25:
        return (u - 25) % 5 == (v % 5 + (v // 5) * ((u - 25) // 5)) % 5
    return (u // 5 == v // 5) and (((u % 5 + 2) % 5 == v % 5) or ((v % 5 + 2) % 5 == u % 5))


def extract_lean_table(text: str, name: str) -> list[int]:
    pattern = re.compile(
        rf"def\s+{re.escape(name)}\s*:\s*ℕ\s*→\s*ℕ\s*\n((?:\s*\|[^\n]+\n)+)",
        re.MULTILINE,
    )
    m = pattern.search(text)
    if not m:
        die(f"could not find definition of {name} in Lean file")
    block = m.group(1)
    entries = re.findall(r"\|\s*(?:(\d+)|_)\s*=>\s*(0x[0-9a-fA-F]+)", block)
    if len(entries) != 6:
        die(f"{name}: expected 6 cases, found {len(entries)}")
    vals: list[int] = []
    for i, (idx_str, hex_str) in enumerate(entries):
        if i < 5 and idx_str != str(i):
            die(f"{name}: expected case {i}, got {idx_str!r}")
        if i == 5 and idx_str != "":
            die(f"{name}: expected wildcard case for entry 5, got {idx_str!r}")
        vals.append(int(hex_str, 16))
    return vals


def decode_lean_packing(lean_path: str) -> list[frozenset[tuple[int, int]]]:
    with open(lean_path, encoding="utf-8") as fh:
        text = fh.read()
    fwd_tbl = extract_lean_table(text, "fwdTbl")
    bwd_tbl = extract_lean_table(text, "bwdTbl")
    copies: list[frozenset[tuple[int, int]]] = []
    for i in range(6):
        fwd = [((fwd_tbl[i] >> (6 * u)) % 64) % 50 for u in range(50)]
        bwd = [((bwd_tbl[i] >> (6 * u)) % 64) % 50 for u in range(50)]
        if sorted(fwd) != list(range(50)) or sorted(bwd) != list(range(50)):
            die(f"Lean table {i}: not a bijection on 0..49")
        for u in range(50):
            if bwd[fwd[u]] != u or fwd[bwd[u]] != u:
                die(f"Lean table {i}: fwd and bwd are not inverses at {u}")
        edges: set[tuple[int, int]] = set()
        for u in range(50):
            for v in range(u + 1, 50):
                if rob_adj(fwd[u], fwd[v]):
                    edges.add((u, v))
        if len(edges) != 175:
            die(f"Lean copy {i}: expected 175 edges, got {len(edges)}")
        copies.append(frozenset(edges))
    return copies


def main() -> None:
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    packing_paths = sorted(glob.glob(os.path.join(root, "packings", "*.sol")))
    if not packing_paths:
        die("no packing files found under packings/*.sol")

    archived: dict[str, list[frozenset[tuple[int, int]]]] = {}
    for path in packing_paths:
        rel = os.path.relpath(path, root)
        copies = parse_packing(path)
        union_edges: set[tuple[int, int]] = set()
        for idx, edges in enumerate(copies):
            verify_srg_matrix(edges, f"{rel} copy {idx}")
            overlap = union_edges & edges
            if overlap:
                die(f"{rel}: copy {idx} shares {len(overlap)} edge(s) with earlier copies")
            union_edges |= edges
        if len(union_edges) != 175 * len(copies):
            die(f"{rel}: union size {len(union_edges)} != {175 * len(copies)}")
        degs, n_left, c3, comp_sizes = leftover_summary(union_edges)
        deg_str = f"{degs[0]}-regular" if len(degs) == 1 else f"degrees {degs}"
        print(
            f"  OK {rel}: {len(copies)} copies, each 7-regular with 175 edges and A^2+A-6I=J, "
            f"pairwise edge-disjoint ({len(union_edges)}/1225 edges); "
            f"leftover: {n_left} edges, {deg_str}, C3={c3}, components={comp_sizes}"
        )
        archived[rel] = copies

    lean_path = os.path.join(root, "lean", "HoffmanSingletonPacking.lean")
    lean_copies = decode_lean_packing(lean_path)
    for idx, edges in enumerate(lean_copies):
        verify_srg_matrix(edges, f"Lean copy {idx}")
    lean_union: set[tuple[int, int]] = set()
    for idx, edges in enumerate(lean_copies):
        if lean_union & edges:
            die(f"Lean packing: copy {idx} overlaps earlier copy")
        lean_union |= edges

    exact_matches = [rel for rel, copies in archived.items() if copies == lean_copies]
    set_matches = [rel for rel, copies in archived.items() if set(copies) == set(lean_copies)]
    if not exact_matches and not set_matches:
        die("Lean packing does not match any archived packing in packings/*.sol")
    if exact_matches:
        print(
            f"  OK lean/HoffmanSingletonPacking.lean: decoded 6 copies match "
            f"{exact_matches[0]} exactly (same copy order and edge sets)."
        )
    else:
        print(
            f"  OK lean/HoffmanSingletonPacking.lean: decoded 6 copies match "
            f"{set_matches[0]} as an unordered set of copies."
        )


if __name__ == "__main__":
    main()
