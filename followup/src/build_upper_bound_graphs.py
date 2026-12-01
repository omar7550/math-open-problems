#!/usr/bin/env python3
"""Explicit graphs for the published upper bounds used in the follow-up computation.

  (5,8,4)  on 40 vertices: four copies of K_{5,5} with arcs between consecutive copies
           (G. Araujo-Pardo, C. De la Cruz, D. Gonzalez-Moreno, Discrete Math. 345 (2022)
           112792, arXiv:2009.13709: n(r,z,g) <= g * n(r,0,g) for 1 <= z <= n(r,0,g))
  (6,7,4)  on 40 vertices: bipartite graph on 2(r + 2z) vertices
           (T. B. Jajcayova, R. Jajcay, Art Discrete Appl. Math. 8 (2025) #P3.03, Theorem 3.3;
           explicit rule as in Theorem 2.2 of arXiv:2610.14110)
  (11,6,4) on 46 vertices: the same construction with r = 11, z = 6
  (1,5,6)  on 30 vertices: the circulant M(5,6) of Theorem 4.2 of arXiv:2610.14110
  (1,3,8)  on 28 vertices: the circulant M(3,8) of the same theorem

The constructions are the ones in table-entries/src/build_known_witnesses.py; this script only
calls them at these parameters. Every graph is checked from the definition by
table-entries/src/verifier.py and table-entries/src/verify_witness_bruteforce.py before it is
written.

Usage:  python3 followup/src/build_upper_bound_graphs.py --certs-dir DIR
"""

import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "table-entries" / "src"))

from build_known_witnesses import (  # noqa: E402
    build_adg3_c4_krr,
    build_jj25_g4,
    build_M_zg,
    verify_and_save,
)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--certs-dir", required=True)
    args = ap.parse_args()
    cdir = Path(args.certs_dir)

    n, edges, arcs, meta = build_adg3_c4_krr(5, 8)
    verify_and_save(cdir / f"witness_adg3_5_8_4_n{n}.json", 5, 8, 4, n, edges, arcs, meta)

    for r, z in [(6, 7), (11, 6)]:
        n, edges, arcs, meta = build_jj25_g4(r, z)
        verify_and_save(cdir / f"witness_jj25_{r}_{z}_4_n{n}.json", r, z, 4, n, edges, arcs, meta)

    for z, g in [(5, 6), (3, 8)]:
        n, edges, arcs, meta = build_M_zg(z, g)
        verify_and_save(cdir / f"witness_Mzg_1_{z}_{g}_n{n}.json", 1, z, g, n, edges, arcs, meta)

    print("Saved and verified 5 graphs: (5,8,4) on 40, (6,7,4) on 40, (11,6,4) on 46, "
          "(1,5,6) on 30, (1,3,8) on 28.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
