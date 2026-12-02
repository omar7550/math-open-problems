#!/usr/bin/env python3
"""Specialized SAT encoder for (1, z, g)-mixed graphs of arbitrary girth g >= 4.

Uses the exact r=1 non-backtracking walk characterization:
In any (1, z)-regular mixed graph, every vertex is incident with exactly one
undirected edge. Hence a walk is non-backtracking iff it contains no two
consecutive undirected edges. Moreover, every cycle of length L >= 3 contains at
least one directed arc (at least ceil(L/2) arcs), so rotating any cycle so its
final step is an arc yields a closed non-backtracking walk of length L ending
with an arc. Conversely, any closed non-backtracking walk of length L >= 3
contains a simple cycle of length <= L.

Therefore, girth >= g holds iff no vertex u has a non-backtracking walk of
length L in {3, ..., g-1} from u to u ending with a directed arc.

Leaves src/encoder.py completely untouched.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from canon import canonical_key
from encoder import CNFBuilder, extended_bound, parse_dimacs_solution
from verifier import verify_mixed_graph


def build_eb_root_r1(n: int, z: int, g: int) -> Tuple[List[Tuple[int, int]], List[Tuple[int, int]], List[List[int]], List[int]]:
    eb = extended_bound(1, z, g)
    if n < eb:
        raise ValueError(f"n={n} < EB(1,{z},{g})={eb}")
    nxt = 0
    def alloc(c: int) -> List[int]:
        nonlocal nxt
        res = list(range(nxt, nxt + c))
        nxt += c
        return res

    spine_len = g - 2
    spine = alloc(spine_len)
    partners = alloc(spine_len)  # Unique edge neighbor of each spine vertex (MB(1, gamma)=2).
    A = alloc(z)
    B = alloc(z)
    assert nxt == eb
    X = alloc(n - eb)

    fixed_edges = [(spine[i], partners[i]) for i in range(spine_len)]
    fixed_arcs = [(spine[i], spine[i + 1]) for i in range(spine_len - 1)]
    for a in A:
        fixed_arcs.append((a, spine[0]))
    for b in B:
        fixed_arcs.append((spine[-1], b))

    direct_gens: List[List[int]] = []
    def add_swap(u: int, v: int) -> None:
        perm = list(range(n))
        perm[u], perm[v] = v, u
        direct_gens.append(perm)

    for j in range(len(A) - 1):
        add_swap(A[j], A[j + 1])
    for j in range(len(B) - 1):
        add_swap(B[j], B[j + 1])
    for j in range(len(X) - 1):
        add_swap(X[j], X[j + 1])

    rev = list(range(n))
    for i in range(spine_len):
        j = spine_len - 1 - i
        rev[spine[i]] = spine[j]
        rev[partners[i]] = partners[j]
    for idx in range(z):
        rev[A[idx]] = B[idx]
        rev[B[idx]] = A[idx]
    for v in range(n):
        assert rev[rev[v]] == v

    return fixed_edges, fixed_arcs, direct_gens, rev


class R1HighGEncoder:
    def __init__(
        self,
        n: int,
        z: int,
        g: int,
        sym_break: str = "lex_max",
        use_reversal: bool = False,
        card_method: str = "tot",
    ) -> None:
        self.n = n
        self.r = 1
        self.z = z
        self.g = g
        self.sym_break = sym_break
        self.use_reversal = use_reversal
        self.card_method = card_method

        self.cnf = CNFBuilder()
        self.E: Dict[Tuple[int, int], int] = {}
        self.A: Dict[Tuple[int, int], int] = {}
        self.S: Dict[Tuple[int, int], int] = {}

        for u in range(n):
            for v in range(u + 1, n):
                self.E[(u, v)] = self.cnf.new_var()
        for u in range(n):
            for v in range(n):
                if u != v:
                    self.A[(u, v)] = self.cnf.new_var()
        for u in range(n):
            for v in range(n):
                if u != v:
                    self.S[(u, v)] = self.cnf.new_var()

        # Disjointness and S <=> E OR A.
        for u in range(n):
            for v in range(u + 1, n):
                e = self.E[(u, v)]
                auv, avu = self.A[(u, v)], self.A[(v, u)]
                suv, svu = self.S[(u, v)], self.S[(v, u)]
                self.cnf.add_clause([-e, -auv])
                self.cnf.add_clause([-e, -avu])
                self.cnf.add_clause([-auv, -avu])
                self.cnf.add_clause([-e, suv])
                self.cnf.add_clause([-auv, suv])
                self.cnf.add_clause([-suv, e, auv])
                self.cnf.add_clause([-e, svu])
                self.cnf.add_clause([-avu, svu])
                self.cnf.add_clause([-svu, e, avu])

        # Exact regularity (r=1, out-deg=z, in-deg=z, step deg=z+1).
        for u in range(n):
            e_lits = [self.e_var(u, v) for v in range(n) if v != u]
            a_out = [self.A[(u, v)] for v in range(n) if v != u]
            a_in = [self.A[(v, u)] for v in range(n) if v != u]
            s_out = [self.S[(u, v)] for v in range(n) if v != u]
            s_in = [self.S[(v, u)] for v in range(n) if v != u]
            self.cnf.add_exact_k(e_lits, 1, method=card_method)
            self.cnf.add_exact_k(a_out, z, method=card_method)
            self.cnf.add_exact_k(a_in, z, method=card_method)
            self.cnf.add_exact_k(s_out, z + 1, method=card_method)
            self.cnf.add_exact_k(s_in, z + 1, method=card_method)

        # Exact r=1 non-backtracking walk reachability up to length g-2.
        # R_A[k][(u, v)] : non-backtracking walk of length k from u to v ending in an arc.
        # R_E[k][(u, v)] : non-backtracking walk of length k from u to v ending in an edge.
        R_A: Dict[int, Dict[Tuple[int, int], int]] = {1: dict(self.A)}
        R_E: Dict[int, Dict[Tuple[int, int], int]] = {
            1: {(u, v): self.e_var(u, v) for u in range(n) for v in range(n) if u != v}
        }

        for k in range(2, g - 1):
            ra_prev = R_A[k - 1]
            re_prev = R_E[k - 1]
            ra_cur: Dict[Tuple[int, int], int] = {}
            re_cur: Dict[Tuple[int, int], int] = {}
            for u in range(n):
                for v in range(n):
                    if u == v:
                        continue
                    va = self.cnf.new_var()
                    ve = self.cnf.new_var()
                    ra_cur[(u, v)] = va
                    re_cur[(u, v)] = ve
                    for w in range(n):
                        if w == u or w == v:
                            continue
                        awv = self.A[(w, v)]
                        ewv = self.e_var(w, v)
                        # Extend by arc from either R_A or R_E.
                        self.cnf.add_clause([-ra_prev[(u, w)], -awv, va])
                        self.cnf.add_clause([-re_prev[(u, w)], -awv, va])
                        # Extend by edge ONLY from R_A (no two consecutive edges).
                        self.cnf.add_clause([-ra_prev[(u, w)], -ewv, ve])
            R_A[k] = ra_cur
            R_E[k] = re_cur

        # Forbid closed non-backtracking walks of length L in 3..g-1 ending with an arc w -> u.
        for L in range(3, g):
            ra_prev = R_A[L - 1]
            re_prev = R_E[L - 1]
            for u in range(n):
                for w in range(n):
                    if w == u:
                        continue
                    awu = self.A[(w, u)]
                    self.cnf.add_clause([-ra_prev[(u, w)], -awu])
                    self.cnf.add_clause([-re_prev[(u, w)], -awu])

        # Fixed EB tree and lex-leader symmetry breaking.
        fixed_edges, fixed_arcs, direct_gens, rev = build_eb_root_r1(n, z, g)
        for u, v in fixed_edges:
            self.cnf.add_clause([self.e_var(u, v)])
        for u, v in fixed_arcs:
            self.cnf.add_clause([self.A[(u, v)]])

        if sym_break != "none":
            seq = [(i, j) for i in range(n) for j in range(i + 1, n)]
            seq_full = [pair for (i, j) in seq for pair in ((i, j), (j, i))]
            for perm in direct_gens:
                self._add_lex(seq_full, perm, reverse_arcs=False)
            if use_reversal:
                self._add_lex(seq_full, rev, reverse_arcs=True)

    def e_var(self, u: int, v: int) -> int:
        return self.E[(u, v) if u < v else (v, u)]

    def _add_lex(self, seq: Sequence[Tuple[int, int]], perm: Sequence[int], reverse_arcs: bool) -> None:
        va: List[int] = []
        vb: List[int] = []
        seen = set()
        for u, v in seq:
            v1 = self.S[(u, v)]
            pu, pv = perm[u], perm[v]
            v2 = self.S[(pv, pu)] if reverse_arcs else self.S[(pu, pv)]
            if v1 == v2:
                continue
            key = (v1, v2) if v1 < v2 else (v2, v1)
            if key in seen:
                continue
            seen.add(key)
            va.append(v1)
            vb.append(v2)
        if self.sym_break == "lex_max":
            self.cnf.add_lex_geq(va, vb)
        elif self.sym_break == "lex_min":
            self.cnf.add_lex_geq(vb, va)
        else:
            raise ValueError(self.sym_break)

    def decode_model(self, true_vars: set[int]) -> Dict[str, object]:
        edges = [[u, v] for (u, v), var in sorted(self.E.items()) if var in true_vars]
        arcs = [[u, v] for (u, v), var in sorted(self.A.items()) if var in true_vars]
        return {"n": self.n, "r": 1, "z": self.z, "g": self.g, "edges": edges, "arcs": arcs}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Solve (1, z, g)-mixed graph instances for g >= 4.")
    parser.add_argument("--n", type=int, required=True)
    parser.add_argument("--z", type=int, required=True)
    parser.add_argument("--g", type=int, required=True)
    parser.add_argument("--sym-break", choices=["lex_max", "lex_min", "none"], default="lex_max")
    parser.add_argument("--use-reversal", action="store_true")
    parser.add_argument("--card-method", choices=["seq", "tot"], default="tot")
    parser.add_argument("--solver", default="kissat")
    parser.add_argument("--drat-trim", default=None)
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--work-dir", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, required=True)
    args = parser.parse_args()

    enc = R1HighGEncoder(
        n=args.n,
        z=args.z,
        g=args.g,
        sym_break=args.sym_break,
        use_reversal=args.use_reversal,
        card_method=args.card_method,
    )
    args.work_dir.mkdir(parents=True, exist_ok=True)
    cnf_path = args.work_dir / "instance.cnf"
    enc.cnf.write_dimacs(cnf_path)
    cnf_sha = sha256_file(cnf_path)
    proof_path = (args.work_dir / "proof.drat") if args.drat_trim else None

    exe = shutil.which(args.solver)
    assert exe is not None
    cmd = [exe, "--no-binary", str(cnf_path), str(proof_path)] if proof_path else [exe, str(cnf_path)]
    t0 = time.monotonic()
    try:
        proc = subprocess.run(cmd, text=True, capture_output=True, timeout=args.timeout)
        status = "SAT" if proc.returncode == 10 else ("UNSAT" if proc.returncode == 20 else f"ERR({proc.returncode})")
        out = proc.stdout + "\n" + proc.stderr
    except subprocess.TimeoutExpired:
        status, out = "TIMEOUT", ""
    elapsed = time.monotonic() - t0

    res: Dict[str, object] = {
        "encoder": "encoder_r1_high_g.py",
        "n": args.n, "r": 1, "z": args.z, "g": args.g,
        "solver": args.solver, "root_mode": "eb", "sym_break": args.sym_break,
        "use_reversal": args.use_reversal, "card_method": args.card_method,
        "num_vars": enc.cnf.num_vars, "num_clauses": len(enc.cnf.clauses),
        "cnf_sha256": cnf_sha, "status": status, "elapsed_sec": round(elapsed, 3),
    }

    if status == "SAT":
        tv = parse_dimacs_solution(out)
        assert tv is not None
        graph = enc.decode_model(tv)
        info = verify_mixed_graph(graph["n"], graph["edges"], graph["arcs"], r=1, z=args.z, g=args.g, exact_girth=True)
        res["verified"] = True
        res["verification"] = info
        res["graph"] = graph
        if shutil.which("labelg"):
            res["canonical_d6"] = canonical_key(graph["n"], graph["edges"], graph["arcs"])
    elif status == "UNSAT" and proof_path is not None:
        res["proof_sha256"] = sha256_file(proof_path)
        res["proof_bytes"] = proof_path.stat().st_size
        t1 = time.monotonic()
        tp = subprocess.run([args.drat_trim, str(cnf_path), str(proof_path)], text=True, capture_output=True)
        res["drat_elapsed_sec"] = round(time.monotonic() - t1, 3)
        tout = tp.stdout + "\n" + tp.stderr
        res["drat_verified"] = (tp.returncode == 0) and ("s VERIFIED" in tout)
        res["drat_tail"] = "\n".join(tout.strip().splitlines()[-5:])
        proof_path.unlink(missing_ok=True)
        if not res["drat_verified"]:
            print(f"DRAT FAIL:\n{tout}", file=sys.stderr)
            return 2

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "graph"}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
