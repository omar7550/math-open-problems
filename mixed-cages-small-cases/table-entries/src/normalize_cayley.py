#!/usr/bin/env python3
"""Normalize cyclic Cayley witness JSONs so SE/SA are true Z_n residues via CRT.

In run_cayley_sweep.py, abelian_groups_of_order(n) constructs the cyclic group Z_n
as the direct product of its prime-power cyclic factors Z_{p_1^{e_1}} x ... x Z_{p_k^{e_k}}
in lexicographic tuple order, while labeling the group "Z{n}". This script maps
those direct-product indices via the Chinese Remainder Theorem to standard residues
in Z_n = {0, 1, ..., n-1}, rebuilds the circulant directly from those Z_n jumps,
verifies isomorphism with the original graph via nauty canonical_key, and verifies
the normalized graph with both verifier.py and verify_witness_bruteforce.py.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from pathlib import Path
from typing import Dict, List, Tuple

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from verifier import verify_mixed_graph
from verify_witness_bruteforce import check_graph


def factorize(n: int) -> Dict[int, int]:
    res: Dict[int, int] = {}
    d = 2
    x = n
    while d * d <= x:
        while x % d == 0:
            res[d] = res.get(d, 0) + 1
            x //= d
        d += 1
    if x > 1:
        res[x] = res.get(x, 0) + 1
    return res


def crt_value(residues: Tuple[int, ...], mods: List[int]) -> int:
    M = 1
    for m in mods:
        M *= m
    total = 0
    for a, m in zip(residues, mods):
        Mi = M // m
        inv = pow(Mi, -1, m)
        total = (total + a * Mi * inv) % M
    return total


def normalize_cyclic_witness(path: Path) -> bool:
    obj = json.loads(path.read_text(encoding="utf-8"))
    n = obj["n"]
    r = obj["r"]
    z = obj["z"]
    g = obj["g"]
    grp = obj.get("group", "")
    if grp != f"Z{n}":
        # Non-cyclic or non-abelian: verify in place, no CRT relabeling needed
        verify_mixed_graph(n, [tuple(e) for e in obj["edges"]], [tuple(a) for a in obj["arcs"]], r, z, g)
        check_graph(path, r, z, g)
        return False

    fac = factorize(n)
    mods = [p**e for p, e in sorted(fac.items())]
    if len(mods) <= 1:
        # Already prime power: indices ARE Z_n residues
        obj["circulant_SE_mod_n"] = sorted(obj["SE"])
        obj["circulant_SA_mod_n"] = sorted(obj["SA"])
        path.write_text(json.dumps(obj, indent=2) + "\n", encoding="utf-8")
        check_graph(path, r, z, g)
        return False

    elems = list(itertools.product(*(range(m) for m in mods)))
    idx_to_zn = [crt_value(el, mods) for el in elems]
    assert len(set(idx_to_zn)) == n, "CRT map not bijective"

    se_zn = sorted(idx_to_zn[i] for i in obj["SE"])
    sa_zn = sorted(idx_to_zn[i] for i in obj["SA"])

    # Rebuild circulant directly on Z_n
    edges_set = set()
    arcs_set = set()
    for u in range(n):
        for s in se_zn:
            v = (u + s) % n
            edges_set.add((min(u, v), max(u, v)))
        for s in sa_zn:
            arcs_set.add((u, (u + s) % n))
    new_edges = sorted(edges_set)
    new_arcs = sorted(arcs_set)

    # Verify explicit bijection phi(i) = idx_to_zn[i] is an exact graph isomorphism
    mapped_edges = sorted({(min(idx_to_zn[u], idx_to_zn[v]), max(idx_to_zn[u], idx_to_zn[v])) for u, v in obj["edges"]})
    mapped_arcs = sorted({(idx_to_zn[u], idx_to_zn[v]) for u, v in obj["arcs"]})
    assert mapped_edges == new_edges, f"CRT edge isomorphism mismatch on {path.name}"
    assert mapped_arcs == new_arcs, f"CRT arc isomorphism mismatch on {path.name}"

    res = verify_mixed_graph(n, new_edges, new_arcs, r, z, g)
    assert res["girth"] == g

    obj["SE_raw_product_idx"] = obj["SE"]
    obj["SA_raw_product_idx"] = obj["SA"]
    obj["SE"] = se_zn
    obj["SA"] = sa_zn
    obj["circulant_SE_mod_n"] = se_zn
    obj["circulant_SA_mod_n"] = sa_zn
    obj["construction"] = f"Circulant Z_{n}(SE={se_zn}; SA={sa_zn})"
    obj["edges"] = [list(e) for e in new_edges]
    obj["arcs"] = [list(a) for a in new_arcs]
    obj["verification"] = res
    path.write_text(json.dumps(obj, indent=2) + "\n", encoding="utf-8")
    check_graph(path, r, z, g)
    return True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+", type=Path)
    args = ap.parse_args()
    changed = 0
    for p in args.files:
        c = normalize_cyclic_witness(p)
        print(f"OK {'[CRT-norm]' if c else '[checked] '} {p.name}")
        if c:
            changed += 1
    print(f"Processed {len(args.files)} files ({changed} CRT-normalized).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
