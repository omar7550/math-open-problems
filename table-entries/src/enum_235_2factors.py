#!/usr/bin/env python3
"""Exact fixed-2-factor SAT solver and enumerator for (2, z, 5)-mixed graphs.

Every (2, z, 5)-mixed graph on n vertices has an undirected 2-regular subgraph H
of girth >= 5, i.e., a disjoint union of cycles C_{l_1} + ... + C_{l_k} with
l_1 >= ... >= l_k >= 5 and sum(l_i) = n.

For each 2-factor partition H:
  - Undirected edges E(H) are fixed constants.
  - Arc variables A[u, v] exist only for ordered pairs with dist_H(u, v) >= 4
    (since dist_H <= 3 immediately creates a loop, edge-arc overlap, 3-cycle,
    or 4-cycle).
  - Clauses enforce:
      1. No antiparallel arcs: ~A[u,v] v ~A[v,u].
      2. Exact out-degree z and in-degree z at every vertex.
      3. No mixed 3-cycles and no mixed 4-cycles (via exact 2-arc-path vars P2[a,c]).
      4. Optional sound lex-leader symmetry breaking on generators of Aut(H)
         (and optional arc reversal tau).

Supports:
  - --mode check : solve all 2-factors of (2, z, 5) on n vertices, verifying every
                   UNSAT case with drat-trim.
  - --mode enum  : enumerate all non-isomorphic (2, z, 5)-mixed graphs for a given
                   2-factor (or all 2-factors), blocking isomorphic embeddings and
                   certifying exhaustion with Kissat + drat-trim on the blocked CNF.
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import itertools
import json
import subprocess
import sys
import time
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Set, Tuple

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from canon import canonical_key
from encoder import CNFBuilder
from verifier import verify_mixed_graph


def partitions_min_part(n: int, min_part: int = 5) -> List[Tuple[int, ...]]:
    """All integer partitions of n into parts >= min_part, in non-increasing order."""
    out: List[Tuple[int, ...]] = []

    def rec(rem: int, max_p: int, cur: List[int]) -> None:
        if rem == 0:
            out.append(tuple(cur))
            return
        for p in range(min(rem, max_p), min_part - 1, -1):
            cur.append(p)
            rec(rem - p, p, cur)
            cur.pop()

    rec(n, n, [])
    return out


def build_2factor(parts: Sequence[int]) -> Tuple[int, List[Tuple[int, int]], List[List[int]], List[List[int]]]:
    """Build vertex-labeled 2-factor H = C_{p_1} + ... + C_{p_k}.
    Returns (n, edges, cycles, dist_matrix).
    """
    n = sum(parts)
    edges: List[Tuple[int, int]] = []
    cycles: List[List[int]] = []
    adj: List[List[int]] = [[] for _ in range(n)]
    off = 0
    for p in parts:
        cyc = list(range(off, off + p))
        cycles.append(cyc)
        for i in range(p):
            u = cyc[i]
            v = cyc[(i + 1) % p]
            edges.append((min(u, v), max(u, v)))
            adj[u].append(v)
            adj[v].append(u)
        off += p
    edges.sort()
    # Exact shortest-path distances in H
    INF = 999
    dist = [[INF] * n for _ in range(n)]
    for s in range(n):
        dist[s][s] = 0
        q = collections.deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if dist[s][v] == INF:
                    dist[s][v] = dist[s][u] + 1
                    q.append(v)
    return n, edges, cycles, dist


def aut_generators(parts: Sequence[int], cycles: Sequence[Sequence[int]]) -> List[List[int]]:
    """Generating set of Aut(H): shift & reflection per cycle, plus adjacent equal-cycle swaps."""
    n = sum(parts)
    gens: List[List[int]] = []
    # Shift and reflection for each cycle
    for cyc in cycles:
        p = len(cyc)
        # Shift +1
        perm = list(range(n))
        for i in range(p):
            perm[cyc[i]] = cyc[(i + 1) % p]
        gens.append(perm)
        # Reflection i -> (-i) mod p
        perm = list(range(n))
        for i in range(p):
            perm[cyc[i]] = cyc[(-i) % p]
        gens.append(perm)
    # Swap adjacent equal-length cycles
    for idx in range(len(cycles) - 1):
        if len(cycles[idx]) == len(cycles[idx + 1]):
            perm = list(range(n))
            for u, v in zip(cycles[idx], cycles[idx + 1]):
                perm[u] = v
                perm[v] = u
            gens.append(perm)
    return gens


class Fixed2FactorEncoder:
    def __init__(
        self,
        parts: Sequence[int],
        z: int,
        sym_break: str = "lex_max",
        use_reversal: bool = True,
        card_method: str = "tot",
    ) -> None:
        self.parts = tuple(parts)
        self.n, self.edges, self.cycles, self.dist = build_2factor(parts)
        self.z = z
        self.sym_break = sym_break
        self.use_reversal = use_reversal
        self.card_method = card_method
        self.cnf = CNFBuilder()

        # Allowed arc variables A[(u, v)] for dist_H(u, v) >= 4
        self.A: Dict[Tuple[int, int], int] = {}
        self.allowed_pairs: List[Tuple[int, int]] = []
        for u in range(self.n):
            for v in range(self.n):
                if self.dist[u][v] >= 4:
                    self.A[(u, v)] = self.cnf.new_var()
                    self.allowed_pairs.append((u, v))
        self.max_arc_var = self.cnf.num_vars

        # 2-arc-path auxiliary vars P2[(a, c)] for distinct a, c where exists b with (a,b),(b,c) allowed
        self.P2: Dict[Tuple[int, int], int] = {}
        self.out_allowed: List[List[int]] = [[] for _ in range(self.n)]
        self.in_allowed: List[List[int]] = [[] for _ in range(self.n)]
        for u, v in self.allowed_pairs:
            self.out_allowed[u].append(v)
            self.in_allowed[v].append(u)

        self._encode_all()

    def _encode_all(self) -> None:
        n = self.n
        A = self.A
        dist = self.dist

        # 1. No antiparallel arcs
        for u, v in self.allowed_pairs:
            if u < v and (v, u) in A:
                self.cnf.add_clause([-A[(u, v)], -A[(v, u)]])

        # 2. Exact out-degree z and in-degree z
        for u in range(n):
            self.cnf.add_exact_k([A[(u, v)] for v in self.out_allowed[u]], self.z, method=self.card_method)
            self.cnf.add_exact_k([A[(v, u)] for v in self.in_allowed[u]], self.z, method=self.card_method)

        # 3. 2-arc paths and all 2-arc mixed 3-cycles / 4-cycles
        # Also forbid direct 2-arc + 1-edge (3-cycle) and 2-arc + 2-edge adjacent (4-cycle):
        # if a -> b -> c and dist_H(c, a) in {1, 2}, then ~A[a,b] v ~A[b,c]!
        # Wait: check dist_H(c, a) == 2: path c - w - a. Could w == b?
        # No, because dist_H(a, b) >= 4 while dist_H(a, w) == 1! So a, b, c, w are distinct!
        for a in range(n):
            for b in self.out_allowed[a]:
                for c in self.out_allowed[b]:
                    if c == a:
                        continue
                    d_ca = dist[c][a]
                    if d_ca <= 2:
                        # 3-cycle (d_ca=1) or 4-cycle (d_ca=2)
                        self.cnf.add_clause([-A[(a, b)], -A[(b, c)]])
                    else:
                        if (a, c) not in self.P2:
                            self.P2[(a, c)] = self.cnf.new_var()
                        self.cnf.add_clause([-A[(a, b)], -A[(b, c)], self.P2[(a, c)]])

        # 4. Opposite 2-arc + 2-edge 4-cycles: a -> b - c -> d - a
        # i.e. dist(b, c) == 1 and dist(d, a) == 1, with a,b,c,d distinct.
        # Could a == c? Then dist(a,b)=1, impossible since dist(a,b)>=4.
        # Could b == d? Then dist(a,b)=1, impossible.
        # Could a == d or b == c? Impossible since dist==1.
        # So ANY (a,b) allowed and (c,d) allowed with dist(b,c)==1 and dist(d,a)==1 has 4 distinct vertices!
        adj_h = [[v for v in range(n) if dist[u][v] == 1] for u in range(n)]
        for a, b in self.allowed_pairs:
            for c in adj_h[b]:
                for d in adj_h[a]:
                    if (c, d) in A and (a, b) < (c, d):
                        self.cnf.add_clause([-A[(a, b)], -A[(c, d)]])

        # 5. 3-arc 3-cycles (a -> b -> c -> a) and 3-arc + 1-edge 4-cycles (a -> b -> c -> d - a)
        # Using P2[(a, c)]:
        for (a, c), pvar in self.P2.items():
            # 3-cycle: P2[a,c] & A[c,a]
            if (c, a) in A:
                self.cnf.add_clause([-pvar, -A[(c, a)]])
            # 4-cycle: P2[a,c] & A[c,d] for d in N_H(a)
            # Note: can intermediate vertex b equal d? No, dist(a,b)>=4 while dist(a,d)=1!
            for d in adj_h[a]:
                if (c, d) in A:
                    self.cnf.add_clause([-pvar, -A[(c, d)]])

        # 6. 4-arc 4-cycles: P2[a,c] & P2[c,a] for a < c
        # Note: if a->b->c and c->d->a, can b==d? No, would need A[b,c] & A[c,b] (forbidden antiparallel).
        for (a, c), pvar in self.P2.items():
            if a < c and (c, a) in self.P2:
                self.cnf.add_clause([-pvar, -self.P2[(c, a)]])

        # 7. Symmetry breaking on generators of Aut(H) (+ optional arc reversal)
        if self.sym_break != "none":
            self.lex_checks: List[Tuple[List[Tuple[int, int]], List[Tuple[int, int]], bool]] = []
            gens = aut_generators(self.parts, self.cycles)
            actions: List[Tuple[List[int], bool]] = [(g, False) for g in gens]
            if self.use_reversal:
                actions.append((list(range(n)), True))
            for perm, rev in actions:
                va_vars: List[int] = []
                vb_vars: List[int] = []
                va_pairs: List[Tuple[int, int]] = []
                vb_pairs: List[Tuple[int, int]] = []
                seen: Set[Tuple[int, int]] = set()
                for u, v in self.allowed_pairs:
                    v1 = A[(u, v)]
                    pu, pv = perm[u], perm[v]
                    p2 = (pv, pu) if rev else (pu, pv)
                    v2 = A[p2]
                    if v1 == v2:
                        continue
                    key = (v1, v2) if v1 < v2 else (v2, v1)
                    if key in seen:
                        continue
                    seen.add(key)
                    va_vars.append(v1)
                    vb_vars.append(v2)
                    va_pairs.append((u, v))
                    vb_pairs.append(p2)
                if self.sym_break == "lex_max":
                    self.cnf.add_lex_geq(va_vars, vb_vars)
                elif self.sym_break == "lex_min":
                    self.cnf.add_lex_geq(vb_vars, va_vars)
                else:
                    raise ValueError(f"Unknown sym_break: {self.sym_break}")
                self.lex_checks.append((va_pairs, vb_pairs, rev))
        else:
            self.lex_checks = []

    def decode_arcs(self, true_vars: Set[int]) -> List[Tuple[int, int]]:
        return [(u, v) for (u, v), var in self.A.items() if var in true_vars]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_kissat_drat(
    cnf_path: Path,
    proof_path: Path,
    timeout: int,
    drat_trim_bin: Optional[str],
) -> Dict:
    t0 = time.monotonic()
    cmd = ["kissat", "--no-binary", str(cnf_path), str(proof_path)]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        elapsed = round(time.monotonic() - t0, 3)
    except subprocess.TimeoutExpired:
        return {"status": "TIMEOUT", "elapsed_sec": round(time.monotonic() - t0, 3)}
    if proc.returncode == 10:
        true_vars: Set[int] = set()
        for line in proc.stdout.splitlines():
            if line.startswith("v "):
                for tok in line.split()[1:]:
                    v = int(tok)
                    if v > 0:
                        true_vars.add(v)
        return {"status": "SAT", "elapsed_sec": elapsed, "true_vars": true_vars}
    elif proc.returncode == 20:
        rec = {
            "status": "UNSAT",
            "elapsed_sec": elapsed,
            "cnf_sha256": sha256_file(cnf_path),
            "proof_sha256": sha256_file(proof_path),
            "proof_bytes": proof_path.stat().st_size,
            "drat_verified": False,
        }
        if drat_trim_bin:
            td = time.monotonic()
            dp = subprocess.run([drat_trim_bin, str(cnf_path), str(proof_path)], capture_output=True, text=True)
            rec["drat_elapsed_sec"] = round(time.monotonic() - td, 3)
            rec["drat_verified"] = (dp.returncode == 0 and "s VERIFIED" in dp.stdout)
            rec["drat_tail"] = "\n".join(dp.stdout.strip().splitlines()[-5:])
        # Remove large proof file after hashing/verifying if > 50MB
        if proof_path.exists() and proof_path.stat().st_size > 40_000_000:
            proof_path.unlink()
        return rec
    else:
        return {"status": f"ERROR({proc.returncode})", "elapsed_sec": elapsed, "stderr": proc.stderr[-500:]}


def enum_single_2factor(
    parts: Sequence[int],
    z: int,
    enum_io_bin: str,
    drat_trim_bin: Optional[str],
    work_dir: Path,
    use_reversal: bool = True,
    sym_break: str = "lex_max",
    card_method: str = "tot",
    timeout_cert: int = 300,
    max_solves: int = 50000,
) -> Dict:
    enc = Fixed2FactorEncoder(parts, z, sym_break=sym_break, use_reversal=use_reversal, card_method=card_method)
    work_dir.mkdir(parents=True, exist_ok=True)
    cnf_path = work_dir / "base.cnf"
    enc.cnf.write_dimacs(cnf_path)

    proc = subprocess.Popen(
        [enum_io_bin, str(cnf_path), "1", str(enc.max_arc_var)],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        text=True,
        bufsize=1,
    )
    assert proc.stdin is not None and proc.stdout is not None

    unique_graphs: Dict[str, Dict] = {}
    blocked_clauses: List[str] = []
    solve_calls = 0
    exhausted = False
    t0 = time.monotonic()
    arc_items = list(enc.A.items())
    lex_max = (sym_break == "lex_max")

    # Helper: given arc matrix, block current assignment + any quick Aut(H) shifts/reflections
    # that satisfy lex_checks (sound because every blocked assignment is explicitly isomorphic to G).
    def block_current_and_cheap_aut(arcs: List[Tuple[int, int]], true_vars: Set[int]) -> List[str]:
        clauses: List[str] = []
        seen_keys: Set[Tuple[int, ...]] = set()

        def emit_from_arc_set(aset: Set[Tuple[int, int]]) -> None:
            key = tuple(1 if pair in aset else 0 for pair, _ in arc_items)
            if key in seen_keys:
                return
            seen_keys.add(key)
            lits = [(-var if pair in aset else var) for pair, var in arc_items]
            clauses.append(" ".join(str(x) for x in lits))

        cur_aset = set(arcs)
        emit_from_arc_set(cur_aset)
        # Also block arc-reversal if use_reversal
        if use_reversal:
            rev_aset = {(v, u) for u, v in arcs}
            # Check if rev_aset satisfies lex_checks
            ok = True
            for va, vb, _ in enc.lex_checks:
                for p1, p2 in zip(va, vb):
                    b1 = 1 if p1 in rev_aset else 0
                    b2 = 1 if p2 in rev_aset else 0
                    if b1 != b2:
                        if (lex_max and b1 < b2) or ((not lex_max) and b1 > b2):
                            ok = False
                        break
                if not ok:
                    break
            if ok:
                emit_from_arc_set(rev_aset)
        return clauses

    try:
        while solve_calls < max_solves:
            proc.stdin.write("SOLVE\n")
            proc.stdin.flush()
            resp = proc.stdout.readline().strip()
            solve_calls += 1
            if resp == "UNSAT":
                exhausted = True
                break
            if not resp.startswith("SAT"):
                raise RuntimeError(f"Unexpected solver response: {resp}")
            true_vars = {int(x) for x in resp.split()[1:]}
            arcs = enc.decode_arcs(true_vars)
            info = verify_mixed_graph(enc.n, enc.edges, arcs, r=2, z=z, g=5, exact_girth=True)
            key = canonical_key(enc.n, enc.edges, arcs)
            is_new = key not in unique_graphs
            if is_new:
                unique_graphs[key] = {
                    "n": enc.n,
                    "r": 2,
                    "z": z,
                    "g": 5,
                    "parts": list(parts),
                    "edges": [list(e) for e in enc.edges],
                    "arcs": [list(a) for a in arcs],
                    "canonical_d6": key,
                    "girth_verified": info["girth"],
                    "witness_cycle": info["witness_cycle"],
                }
            if use_reversal:
                rev_arcs = [(v, u) for u, v in arcs]
                rev_key = canonical_key(enc.n, enc.edges, rev_arcs)
                if rev_key not in unique_graphs:
                    rev_info = verify_mixed_graph(enc.n, enc.edges, rev_arcs, r=2, z=z, g=5, exact_girth=True)
                    unique_graphs[rev_key] = {
                        "n": enc.n,
                        "r": 2,
                        "z": z,
                        "g": 5,
                        "parts": list(parts),
                        "edges": [list(e) for e in enc.edges],
                        "arcs": [list(a) for a in rev_arcs],
                        "canonical_d6": rev_key,
                        "girth_verified": rev_info["girth"],
                        "witness_cycle": rev_info["witness_cycle"],
                    }

            new_cls = block_current_and_cheap_aut(arcs, true_vars)
            for cl in new_cls:
                proc.stdin.write("BLOCK " + cl + "\n")
                blocked_clauses.append(cl)
            proc.stdin.flush()
            if is_new or solve_calls % 50 == 0:
                print(
                    f"  parts={list(parts)} solve#{solve_calls} unique={len(unique_graphs)} "
                    f"blocked={len(blocked_clauses)} elapsed={time.monotonic()-t0:.1f}s",
                    flush=True,
                )
    finally:
        proc.stdin.write("QUIT\n")
        proc.stdin.flush()
        proc.wait(timeout=10)

    elapsed = round(time.monotonic() - t0, 3)
    res: Dict = {
        "parts": list(parts),
        "n": enc.n,
        "r": 2,
        "z": z,
        "g": 5,
        "sym_break": sym_break,
        "use_reversal": use_reversal,
        "card_method": card_method,
        "num_vars": enc.cnf.num_vars,
        "num_clauses_base": len(enc.cnf.clauses),
        "solve_calls": solve_calls,
        "blocked_clauses_count": len(blocked_clauses),
        "exhausted": exhausted,
        "non_isomorphic_count": len(unique_graphs),
        "elapsed_sec": elapsed,
        "graphs": list(unique_graphs.values()),
    }

    # Certify exhaustion with Kissat + drat-trim on base + blocked clauses
    if exhausted:
        blocked_cnf = work_dir / "blocked_final.cnf"
        with blocked_cnf.open("w", encoding="utf-8") as f:
            f.write(f"p cnf {enc.cnf.num_vars} {len(enc.cnf.clauses) + len(blocked_clauses)}\n")
            for cl in enc.cnf.clauses:
                f.write(" ".join(str(x) for x in cl) + " 0\n")
            for cl in blocked_clauses:
                f.write(cl + " 0\n")
        cert = run_kissat_drat(blocked_cnf, work_dir / "blocked_final.drat", timeout_cert, drat_trim_bin)
        res["final_unsat_cert"] = cert
    return res


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--z", type=int, required=True)
    ap.add_argument("--mode", choices=["check", "enum"], required=True)
    ap.add_argument("--parts", type=str, default=None, help="Comma-separated single partition, e.g. 6,6,6,6")
    ap.add_argument("--sym-break", choices=["lex_max", "lex_min", "none"], default="lex_max")
    ap.add_argument("--use-reversal", action="store_true")
    ap.add_argument("--card-method", choices=["tot", "seq"], default="tot")
    ap.add_argument("--timeout", type=int, default=180)
    ap.add_argument("--drat-trim", type=str, default=None)
    ap.add_argument("--enum-io-bin", type=str, default="./enum_cadical_io")
    ap.add_argument("--work-dir", type=Path, required=True)
    ap.add_argument("--out-json", type=Path, required=True)
    args = ap.parse_args()

    if args.parts:
        all_parts = [tuple(int(x) for x in args.parts.split(","))]
    else:
        all_parts = partitions_min_part(args.n, 5)

    args.work_dir.mkdir(parents=True, exist_ok=True)
    results = []

    if args.mode == "check":
        t0 = time.monotonic()
        for parts in all_parts:
            tag = "_".join(str(x) for x in parts)
            wdir = args.work_dir / f"p_{tag}"
            wdir.mkdir(parents=True, exist_ok=True)
            enc = Fixed2FactorEncoder(
                parts, args.z, sym_break=args.sym_break, use_reversal=args.use_reversal, card_method=args.card_method
            )
            cnf_path = wdir / "instance.cnf"
            proof_path = wdir / "proof.drat"
            enc.cnf.write_dimacs(cnf_path)
            r = run_kissat_drat(cnf_path, proof_path, args.timeout, args.drat_trim)
            entry = {
                "parts": list(parts),
                "num_vars": enc.cnf.num_vars,
                "num_clauses": len(enc.cnf.clauses),
                "status": r["status"],
                "elapsed_sec": r["elapsed_sec"],
            }
            if r["status"] == "SAT":
                arcs = enc.decode_arcs(r["true_vars"])
                info = verify_mixed_graph(enc.n, enc.edges, arcs, r=2, z=args.z, g=5, exact_girth=True)
                entry["verified"] = True
                entry["girth"] = info["girth"]
                entry["canonical_d6"] = canonical_key(enc.n, enc.edges, arcs)
            elif r["status"] == "UNSAT":
                entry.update({k: v for k, v in r.items() if k not in ("status", "elapsed_sec")})
            results.append(entry)
            print(
                f"[CHECK] parts={list(parts)} vars={entry['num_vars']} cl={entry['num_clauses']} "
                f"-> {entry['status']} ({entry['elapsed_sec']}s) drat={entry.get('drat_verified')}",
                flush=True,
            )
        summary = {
            "n": args.n,
            "r": 2,
            "z": args.z,
            "g": 5,
            "mode": "check",
            "sym_break": args.sym_break,
            "use_reversal": args.use_reversal,
            "card_method": args.card_method,
            "total_partitions": len(all_parts),
            "sat_partitions": [x["parts"] for x in results if x["status"] == "SAT"],
            "unsat_partitions": [x["parts"] for x in results if x["status"] == "UNSAT"],
            "timeout_partitions": [x["parts"] for x in results if x["status"] == "TIMEOUT"],
            "elapsed_total_sec": round(time.monotonic() - t0, 3),
            "results": results,
        }
        args.out_json.parent.mkdir(parents=True, exist_ok=True)
        args.out_json.write_text(json.dumps(summary, indent=2) + "\n")
    else:
        for parts in all_parts:
            tag = "_".join(str(x) for x in parts)
            wdir = args.work_dir / f"enum_{tag}"
            res = enum_single_2factor(
                parts,
                args.z,
                args.enum_io_bin,
                args.drat_trim,
                wdir,
                use_reversal=args.use_reversal,
                sym_break=args.sym_break,
                card_method=args.card_method,
                timeout_cert=args.timeout,
            )
            results.append(res)
            print(
                f"[ENUM DONE] parts={list(parts)} unique={res['non_isomorphic_count']} "
                f"exhausted={res['exhausted']} drat={res.get('final_unsat_cert', {}).get('drat_verified')} "
                f"elapsed={res['elapsed_sec']}s",
                flush=True,
            )
        args.out_json.parent.mkdir(parents=True, exist_ok=True)
        args.out_json.write_text(json.dumps({"results": results}, indent=2) + "\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
