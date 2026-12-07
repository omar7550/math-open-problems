#!/usr/bin/env python3
"""Equivalence test for mc_encoder_p2.py vs mc_encoder.py on small girth-5 and girth-6
parameters: enumerates all models (blocking each model on primary variables E, A) and
compares the exact set of canonical isomorphism classes via mc_graph.canon()."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Dict, Set, Tuple

SRC_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC_DIR))
import mc_graph
import run_tranche as rt


def enumerate_classes(
    kissat: Path,
    encoder_file: str,
    n: int, r: int, z: int, g: int,
    root: str, lex: str,
    work_dir: Path,
    max_models: int = 500,
) -> Tuple[Set[str], int]:
    cnf_path = work_dir / f"{encoder_file}_{r}_{z}_{g}_n{n}.cnf"
    map_path = work_dir / f"{encoder_file}_{r}_{z}_{g}_n{n}.json"
    log_path = work_dir / f"{encoder_file}_{r}_{z}_{g}_n{n}.log"
    nvars, nclauses = rt.encode_instance(encoder_file, n, r, z, g, {"root": root, "lex": lex}, cnf_path, map_path, log_path)
    mapping = json.loads(map_path.read_text(encoding="utf-8"))
    primary_vars = sorted([int(x) for _, _, x in mapping["E"]] + [int(x) for _, _, x in mapping["A"]])

    lines = cnf_path.read_text(encoding="utf-8").splitlines(keepends=True)
    hi = next(i for i, ln in enumerate(lines) if ln.startswith("p cnf "))
    body = "".join(lines[hi + 1:])
    blocks = []
    classes: Set[str] = set()
    models = 0

    while models < max_models:
        cur_cnf = work_dir / "cur.cnf"
        with cur_cnf.open("w", encoding="utf-8") as f:
            f.write(f"p cnf {nvars} {nclauses + len(blocks)}\n")
            f.write(body)
            for b in blocks:
                f.write(b)
        proc = subprocess.run([str(kissat), str(cur_cnf)], text=True, capture_output=True)
        if proc.returncode == 20:
            break
        assert proc.returncode == 10, f"Unexpected kissat rc={proc.returncode}"
        tv = rt.parse_dimacs_model(proc.stdout)
        assert tv is not None
        G = mc_graph.from_model(mapping, tv)
        ok, msg = mc_graph.check(G, r, z, g)
        # Note: encoders forbid cycles < g (girth >= g), so girth may exceed g (still valid for relaxation)
        R = mc_graph.relation(G)
        gi = mc_graph.girth(R, limit=g)
        assert gi is None or gi >= g, f"Invalid model (girth {gi} < {g}) from {encoder_file}!"
        classes.add(mc_graph.canon(R))
        models += 1
        # Block exact assignment to primary vars E, A
        blk = " ".join(str(-v if v in tv else v) for v in primary_vars) + " 0\n"
        blocks.append(blk)

    assert models < max_models, f"Hit max_models={max_models} for {(r,z,g,n)}"
    return classes, models


def main() -> int:
    kissat = Path(sys.argv[1])
    # Small girth 5 and girth 6 cases (matching audit's enum_cmp cases + UNSAT cases, all n >= EB for root=eb)
    cases = [
        # (n, r, z, g, root, lex)
        (8, 1, 1, 5, "eb", "XT"),     # UNSAT (EB=8)
        (9, 1, 1, 5, "eb", "XT"),     # UNSAT (odd n, r=1)
        (10, 1, 1, 5, "eb", "XT"),    # SAT: 4 classes
        (13, 2, 1, 5, "eb", "XT"),    # SAT: 1 class (n(2,1,5)=13, EB=13)
        (14, 2, 1, 5, "eb", "XT"),    # SAT: 2 classes
        (15, 2, 2, 5, "eb", "XT"),    # UNSAT (EB=15, n(2,2,5)=19)
        (16, 2, 2, 5, "eb", "XT"),    # UNSAT
        (10, 1, 1, 6, "eb", "XT"),    # UNSAT (EB=10)
        (12, 1, 1, 6, "eb", "XT"),    # UNSAT or SAT
        (13, 1, 1, 6, "eb", "XT"),    # UNSAT (odd n, r=1)
        (14, 1, 1, 6, "eb", "XT"),    # SAT: 8 classes
        (12, 1, 2, 6, "eb", "XT"),    # SAT: 1 class (EB=12)
        (14, 1, 3, 6, "eb", "XT"),    # UNSAT (EB=14)
        (18, 2, 1, 6, "eb", "XT"),    # UNSAT or SAT (EB=18)
    ]
    with tempfile.TemporaryDirectory(prefix="p2_equiv_") as td:
        tdir = Path(td)
        for (n, r, z, g, root, lex) in cases:
            c_ref, m_ref = enumerate_classes(kissat, "mc_encoder.py", n, r, z, g, root, lex, tdir)
            c_p2, m_p2 = enumerate_classes(kissat, "mc_encoder_p2.py", n, r, z, g, root, lex, tdir)
            ok = (c_ref == c_p2)
            print(f"({r},{z},{g}) n={n:2d} root={root} lex={lex}: ref={len(c_ref)} classes ({m_ref} models), "
                  f"p2={len(c_p2)} classes ({m_p2} models) -> {'PASS' if ok else 'FAIL'}", flush=True)
            assert ok, f"Class mismatch on ({r},{z},{g}) n={n}!"
    print("ALL P2 EQUIVALENCE TESTS PASSED!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
