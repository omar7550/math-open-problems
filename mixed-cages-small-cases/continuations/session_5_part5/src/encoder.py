#!/usr/bin/env python3
"""SAT encoder for (r, z, g)-mixed graphs of order n (g in {4, 5, 6}).

Primary variables:
  - E(u, v) for 0 <= u < v < n : undirected edge u - v
  - A(u, v) for u != v         : directed arc u -> v
Auxiliary step variables:
  - S(u, v) for u != v         : S(u, v) <=> (E(min(u,v), max(u,v)) OR A(u, v))

Constraints:
  - Disjointness: at most one of E(u,v), A(u,v), A(v,u) for every u < v.
  - Regularity: exact edge-degree r, out-degree z, in-degree z at every vertex
    (plus redundant exact step out/in-degree r + z).
  - Girth >= g: no cycles of length 3..g-1 in the step relation S.
  - Root tree fixing (WLOG):
      * 'eb': Extended Bound tree from Theorem 3.1 of De la Cruz & Pizana
              (arXiv:2610.14110v1).
      * 'vertex_star': vertex v0 with N(v0), N+(v0), N-(v0), and depth-2
              edge neighbors of N(v0) (for g >= 5).
      * 'none': no fixed subgraph.
  - Symmetry breaking: Crawford-Ginsberg-Luks-Roy lex-leader constraints for
    generators of the automorphism group of the fixed tree + excess vertices
    (and optionally the arc-reversal duality involution, for existence/UNSAT
    checks only, never for isomorphism enumeration).
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple


class CNFBuilder:
    def __init__(self) -> None:
        self.num_vars: int = 0
        self.clauses: List[List[int]] = []

    def new_var(self) -> int:
        self.num_vars += 1
        return self.num_vars

    def add_clause(self, lits: Sequence[int]) -> None:
        self.clauses.append(list(lits))

    def add_at_most_k_seq(self, lits: Sequence[int], k: int) -> None:
        """Sinz (2005) sequential counter encoding of sum(lits) <= k."""
        m = len(lits)
        if k < 0:
            self.add_clause([])
            return
        if k == 0:
            for x in lits:
                self.add_clause([-x])
            return
        if k >= m:
            return
        s = [[self.new_var() for _ in range(k)] for _ in range(m - 1)]
        self.add_clause([-lits[0], s[0][0]])
        for j in range(1, k):
            self.add_clause([-s[0][j]])
        for i in range(1, m - 1):
            self.add_clause([-lits[i], s[i][0]])
            self.add_clause([-s[i - 1][0], s[i][0]])
            for j in range(1, k):
                self.add_clause([-lits[i], -s[i - 1][j - 1], s[i][j]])
                self.add_clause([-s[i - 1][j], s[i][j]])
            self.add_clause([-lits[i], -s[i - 1][k - 1]])
        self.add_clause([-lits[m - 1], -s[m - 2][k - 1]])

    def add_exact_k_seq(self, lits: Sequence[int], k: int) -> None:
        self.add_at_most_k_seq(lits, k)
        self.add_at_most_k_seq([-x for x in lits], len(lits) - k)

    def _totalizer_tree(self, lits: Sequence[int], bound: int) -> List[int]:
        """Bailleux-Boufkhad (2003) totalizer tree truncated at bound."""
        if len(lits) == 1:
            return [lits[0]]
        mid = len(lits) // 2
        left = self._totalizer_tree(lits[:mid], bound)
        right = self._totalizer_tree(lits[mid:], bound)
        out_len = min(len(left) + len(right), bound)
        out = [self.new_var() for _ in range(out_len)]
        for i in range(len(left) + 1):
            for j in range(len(right) + 1):
                if i == 0 and j == 0:
                    continue
                s = i + j
                if s <= out_len:
                    cl: List[int] = []
                    if i > 0:
                        cl.append(-left[i - 1])
                    if j > 0:
                        cl.append(-right[j - 1])
                    cl.append(out[s - 1])
                    self.add_clause(cl)
                else:
                    # Exceeds bound: forbid this combination.
                    if s == bound + 1:
                        cl = []
                        if i > 0:
                            cl.append(-left[i - 1])
                        if j > 0:
                            cl.append(-right[j - 1])
                        self.add_clause(cl)
        return out

    def add_at_most_k_tot(self, lits: Sequence[int], k: int) -> None:
        m = len(lits)
        if k < 0:
            self.add_clause([])
            return
        if k == 0:
            for x in lits:
                self.add_clause([-x])
            return
        if k >= m:
            return
        self._totalizer_tree(lits, k)

    def add_exact_k(self, lits: Sequence[int], k: int, method: str = "seq") -> None:
        if method == "seq":
            self.add_exact_k_seq(lits, k)
        elif method == "tot":
            self.add_at_most_k_tot(lits, k)
            self.add_at_most_k_tot([-x for x in lits], len(lits) - k)
        else:
            raise ValueError(f"Unknown cardinality encoding method: {method}")

    def add_lex_geq(self, vec_a: Sequence[int], vec_b: Sequence[int]) -> None:
        """Encode vec_a >=_lex vec_b (True > False)."""
        assert len(vec_a) == len(vec_b)
        m = len(vec_a)
        if m == 0:
            return
        self.add_clause([-vec_b[0], vec_a[0]])
        if m == 1:
            return
        eq_prev = self.new_var()
        self.add_clause([-vec_a[0], -vec_b[0], eq_prev])
        self.add_clause([vec_a[0], vec_b[0], eq_prev])
        for i in range(1, m):
            self.add_clause([-eq_prev, -vec_b[i], vec_a[i]])
            if i < m - 1:
                eq_cur = self.new_var()
                self.add_clause([-eq_prev, -vec_a[i], -vec_b[i], eq_cur])
                self.add_clause([-eq_prev, vec_a[i], vec_b[i], eq_cur])
                eq_prev = eq_cur

    def write_dimacs(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as f:
            f.write(f"p cnf {self.num_vars} {len(self.clauses)}\n")
            for cl in self.clauses:
                f.write(" ".join(str(x) for x in cl) + " 0\n")


def moore_bound(r: int, g: int) -> int:
    assert g >= 3 and g % 2 == 1
    d = (g - 1) // 2
    if d == 0:
        return 1
    total = 1 + r
    cur = r
    for _ in range(1, d):
        cur *= r - 1
        total += cur
    return total


def extended_bound(r: int, z: int, g: int) -> int:
    total = 2 * z
    for i in range(1, g - 1):
        gamma = min(2 * i + 1, 2 * g - 2 * i - 1)
        total += moore_bound(r, gamma)
    return total


@dataclass
class RootSpec:
    fixed_edges: List[Tuple[int, int]]
    fixed_arcs: List[Tuple[int, int]]
    direct_gens: List[List[int]]
    reversal_perm: Optional[List[int]]
    vertex_roles: Dict[str, List[int]]


def build_eb_root(n: int, r: int, z: int, g: int) -> RootSpec:
    eb = extended_bound(r, z, g)
    if n < eb:
        raise ValueError(f"n={n} < EB({r},{z},{g})={eb}")
    if g not in (4, 5, 6):
        raise ValueError(f"EB root supports g in {{4, 5, 6}}, got {g}")

    nxt = 0
    def alloc(count: int) -> List[int]:
        nonlocal nxt
        res = list(range(nxt, nxt + count))
        nxt += count
        return res

    spine_len = g - 2
    spine = alloc(spine_len)
    fixed_edges: List[Tuple[int, int]] = []
    fixed_arcs: List[Tuple[int, int]] = []
    for i in range(spine_len - 1):
        fixed_arcs.append((spine[i], spine[i + 1]))

    # Undirected Moore trees at each spine vertex.
    moore_l1: List[List[int]] = []
    moore_l2: List[List[List[int]]] = []
    for i in range(spine_len):
        depth = min(i + 1, g - 1 - (i + 1))
        assert depth in (1, 2)
        c1 = alloc(r)
        moore_l1.append(c1)
        for u in c1:
            fixed_edges.append((spine[i], u))
        if depth == 2:
            c2_groups: List[List[int]] = []
            for u in c1:
                c2 = alloc(r - 1)
                c2_groups.append(c2)
                for w in c2:
                    fixed_edges.append((u, w))
            moore_l2.append(c2_groups)
        else:
            moore_l2.append([])

    A = alloc(z)
    for a in A:
        fixed_arcs.append((a, spine[0]))
    B = alloc(z)
    for b in B:
        fixed_arcs.append((spine[-1], b))

    assert nxt == eb
    X = alloc(n - eb)
    assert nxt == n

    # Direct automorphism generators of (T, X).
    direct_gens: List[List[int]] = []

    def add_swap(pairs: Sequence[Tuple[int, int]]) -> None:
        perm = list(range(n))
        for u, v in pairs:
            perm[u], perm[v] = v, u
        direct_gens.append(perm)

    # Adjacent swaps within each spine vertex's Moore tree.
    for i in range(spine_len):
        c1 = moore_l1[i]
        c2_groups = moore_l2[i]
        if not c2_groups:
            for j in range(len(c1) - 1):
                add_swap([(c1[j], c1[j + 1])])
        else:
            # Grandchildren swaps inside each branch.
            for grp in c2_groups:
                for k in range(len(grp) - 1):
                    add_swap([(grp[k], grp[k + 1])])
            # Simultaneous branch swaps.
            for j in range(len(c1) - 1):
                pairs = [(c1[j], c1[j + 1])]
                for k in range(len(c2_groups[j])):
                    pairs.append((c2_groups[j][k], c2_groups[j + 1][k]))
                add_swap(pairs)

    for j in range(len(A) - 1):
        add_swap([(A[j], A[j + 1])])
    for j in range(len(B) - 1):
        add_swap([(B[j], B[j + 1])])
    for j in range(len(X) - 1):
        add_swap([(X[j], X[j + 1])])

    # Arc-reversal involution tau: maps spine[i] <-> spine[spine_len-1-i],
    # corresponding Moore trees, A <-> B, fixes X.
    rev = list(range(n))
    for i in range(spine_len):
        j = spine_len - 1 - i
        rev[spine[i]] = spine[j]
        for idx in range(r):
            rev[moore_l1[i][idx]] = moore_l1[j][idx]
            if moore_l2[i]:
                for k in range(r - 1):
                    rev[moore_l2[i][idx][k]] = moore_l2[j][idx][k]
    for idx in range(z):
        rev[A[idx]] = B[idx]
        rev[B[idx]] = A[idx]
    # Verify tau is an involution.
    for v in range(n):
        assert rev[rev[v]] == v

    roles: Dict[str, List[int]] = {
        "spine": spine,
        "A": A,
        "B": B,
        "X": X,
    }
    for i in range(spine_len):
        roles[f"M{i+1}_l1"] = moore_l1[i]
        if moore_l2[i]:
            roles[f"M{i+1}_l2"] = [w for grp in moore_l2[i] for w in grp]

    return RootSpec(
        fixed_edges=fixed_edges,
        fixed_arcs=fixed_arcs,
        direct_gens=direct_gens,
        reversal_perm=rev,
        vertex_roles=roles,
    )


def build_vertex_star_root(n: int, r: int, z: int, g: int) -> RootSpec:
    if g < 5:
        raise ValueError("vertex_star root requires g >= 5")
    min_n = 1 + r + r * (r - 1) + 2 * z
    if n < min_n:
        raise ValueError(f"n={n} < vertex_star size {min_n}")

    nxt = 0
    def alloc(count: int) -> List[int]:
        nonlocal nxt
        res = list(range(nxt, nxt + count))
        nxt += count
        return res

    v0 = alloc(1)[0]
    U = alloc(r)
    U2: List[List[int]] = [alloc(r - 1) for _ in range(r)]
    W = alloc(z)  # N+(v0)
    Y = alloc(z)  # N-(v0)
    X = alloc(n - nxt)

    fixed_edges: List[Tuple[int, int]] = []
    fixed_arcs: List[Tuple[int, int]] = []
    for j, u in enumerate(U):
        fixed_edges.append((v0, u))
        for q in U2[j]:
            fixed_edges.append((u, q))
    for w in W:
        fixed_arcs.append((v0, w))
    for y in Y:
        fixed_arcs.append((y, v0))

    direct_gens: List[List[int]] = []
    def add_swap(pairs: Sequence[Tuple[int, int]]) -> None:
        perm = list(range(n))
        for u, v in pairs:
            perm[u], perm[v] = v, u
        direct_gens.append(perm)

    for grp in U2:
        for k in range(len(grp) - 1):
            add_swap([(grp[k], grp[k + 1])])
    for j in range(r - 1):
        pairs = [(U[j], U[j + 1])]
        for k in range(r - 1):
            pairs.append((U2[j][k], U2[j + 1][k]))
        add_swap(pairs)
    for j in range(z - 1):
        add_swap([(W[j], W[j + 1])])
    for j in range(z - 1):
        add_swap([(Y[j], Y[j + 1])])
    for j in range(len(X) - 1):
        add_swap([(X[j], X[j + 1])])

    rev = list(range(n))
    for idx in range(z):
        rev[W[idx]] = Y[idx]
        rev[Y[idx]] = W[idx]

    return RootSpec(
        fixed_edges=fixed_edges,
        fixed_arcs=fixed_arcs,
        direct_gens=direct_gens,
        reversal_perm=rev,
        vertex_roles={
            "v0": [v0],
            "U": U,
            "U2": [q for grp in U2 for q in grp],
            "W_out": W,
            "Y_in": Y,
            "X": X,
        },
    )


class MixedCageEncoder:
    def __init__(
        self,
        n: int,
        r: int,
        z: int,
        g: int,
        root_mode: str = "eb",
        sym_break: str = "lex_max",
        use_reversal: bool = False,
        card_method: str = "seq",
        redundant_step_deg: bool = True,
        lex_pair_order: str = "row_major",
    ) -> None:
        self.n = n
        self.r = r
        self.z = z
        self.g = g
        self.root_mode = root_mode
        self.sym_break = sym_break
        self.use_reversal = use_reversal
        self.card_method = card_method
        self.redundant_step_deg = redundant_step_deg
        self.lex_pair_order = lex_pair_order

        self.cnf = CNFBuilder()
        self.E: Dict[Tuple[int, int], int] = {}
        self.A: Dict[Tuple[int, int], int] = {}
        self.S: Dict[Tuple[int, int], int] = {}
        self.root: Optional[RootSpec] = None

        self._allocate_vars()
        self._encode_base()
        self._encode_girth()
        self._encode_root_and_symmetry()

    def e_var(self, u: int, v: int) -> int:
        return self.E[(u, v) if u < v else (v, u)]

    def _allocate_vars(self) -> None:
        n = self.n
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

    def _encode_base(self) -> None:
        n = self.n
        # Disjointness and S(u, v) <=> E(u, v) OR A(u, v).
        for u in range(n):
            for v in range(u + 1, n):
                e = self.E[(u, v)]
                auv = self.A[(u, v)]
                avu = self.A[(v, u)]
                suv = self.S[(u, v)]
                svu = self.S[(v, u)]
                self.cnf.add_clause([-e, -auv])
                self.cnf.add_clause([-e, -avu])
                self.cnf.add_clause([-auv, -avu])

                self.cnf.add_clause([-e, suv])
                self.cnf.add_clause([-auv, suv])
                self.cnf.add_clause([-suv, e, auv])

                self.cnf.add_clause([-e, svu])
                self.cnf.add_clause([-avu, svu])
                self.cnf.add_clause([-svu, e, avu])

        # Exact regularity constraints at every vertex.
        for u in range(n):
            e_lits = [self.e_var(u, v) for v in range(n) if v != u]
            a_out = [self.A[(u, v)] for v in range(n) if v != u]
            a_in = [self.A[(v, u)] for v in range(n) if v != u]
            self.cnf.add_exact_k(e_lits, self.r, method=self.card_method)
            self.cnf.add_exact_k(a_out, self.z, method=self.card_method)
            self.cnf.add_exact_k(a_in, self.z, method=self.card_method)
            if self.redundant_step_deg:
                s_out = [self.S[(u, v)] for v in range(n) if v != u]
                s_in = [self.S[(v, u)] for v in range(n) if v != u]
                self.cnf.add_exact_k(s_out, self.r + self.z, method=self.card_method)
                self.cnf.add_exact_k(s_in, self.r + self.z, method=self.card_method)

    def _encode_girth(self) -> None:
        n = self.n
        S = self.S
        if self.g >= 4:
            # Forbid all 3-cycles (a, b, c) with a = min(a, b, c).
            for a in range(n):
                for b in range(a + 1, n):
                    sab = S[(a, b)]
                    for c in range(a + 1, n):
                        if c == b:
                            continue
                        self.cnf.add_clause([-sab, -S[(b, c)], -S[(c, a)]])

        if self.g >= 5:
            # Forbid all 4-cycles (a, b, c, d) with a = min(a, b, c, d).
            for a in range(n):
                for b in range(a + 1, n):
                    sab = S[(a, b)]
                    for c in range(a + 1, n):
                        if c == b:
                            continue
                        sbc = S[(b, c)]
                        for d in range(a + 1, n):
                            if d == b or d == c:
                                continue
                            self.cnf.add_clause([-sab, -sbc, -S[(c, d)], -S[(d, a)]])

        if self.g >= 6:
            # Forbid all 5-cycles using 2-step reachability P2(u, w):
            # S(u, v) AND S(v, w) => P2(u, w) for v not in {u, w}.
            # With no 3-cycles, P2(a, c) AND S(c, d) AND S(d, e) AND S(e, a)
            # with a, c, d, e distinct forces the intermediate vertex b != d, e,
            # hence a genuine simple 5-cycle.
            P2: Dict[Tuple[int, int], int] = {}
            for u in range(n):
                for w in range(n):
                    if u != w:
                        p = self.cnf.new_var()
                        P2[(u, w)] = p
                        for v in range(n):
                            if v != u and v != w:
                                self.cnf.add_clause([-S[(u, v)], -S[(v, w)], p])
            for a in range(n):
                for c in range(a + 1, n):
                    pac = P2[(a, c)]
                    for d in range(a + 1, n):
                        if d == c:
                            continue
                        scd = S[(c, d)]
                        for e in range(a + 1, n):
                            if e == c or e == d:
                                continue
                            self.cnf.add_clause([-pac, -scd, -S[(d, e)], -S[(e, a)]])

        if self.g > 6:
            raise ValueError(f"Girth g={self.g} > 6 not implemented")

    def _global_var_sequence(self) -> List[Tuple[int, int]]:
        """Fixed global ordering of ordered pairs (u, v) for lex-leader symmetry breaking."""
        n = self.n
        seq: List[Tuple[int, int]] = []
        if self.lex_pair_order == "row_major":
            for i in range(n):
                for j in range(i + 1, n):
                    seq.append((i, j))
                    seq.append((j, i))
        elif self.lex_pair_order == "rev_row_major":
            for i in range(n - 1, -1, -1):
                for j in range(n - 1, i, -1):
                    seq.append((i, j))
                    seq.append((j, i))
        else:
            raise ValueError(f"Unknown lex_pair_order: {self.lex_pair_order}")
        return seq

    def _add_lex_for_action(
        self,
        seq: Sequence[Tuple[int, int]],
        perm: Sequence[int],
        reverse_arcs: bool,
    ) -> None:
        vec_a: List[int] = []
        vec_b: List[int] = []
        seen_unordered = set()
        for u, v in seq:
            v1 = self.S[(u, v)]
            pu, pv = perm[u], perm[v]
            v2 = self.S[(pv, pu)] if reverse_arcs else self.S[(pu, pv)]
            if v1 == v2:
                continue
            key = (v1, v2) if v1 < v2 else (v2, v1)
            if key in seen_unordered:
                continue
            seen_unordered.add(key)
            vec_a.append(v1)
            vec_b.append(v2)

        if self.sym_break == "lex_max":
            self.cnf.add_lex_geq(vec_a, vec_b)
        elif self.sym_break == "lex_min":
            self.cnf.add_lex_geq(vec_b, vec_a)
        else:
            raise ValueError(f"Unknown sym_break: {self.sym_break}")

    def _encode_root_and_symmetry(self) -> None:
        if self.root_mode == "none":
            return
        elif self.root_mode == "eb":
            self.root = build_eb_root(self.n, self.r, self.z, self.g)
        elif self.root_mode == "vertex_star":
            self.root = build_vertex_star_root(self.n, self.r, self.z, self.g)
        else:
            raise ValueError(f"Unknown root_mode: {self.root_mode}")

        for u, v in self.root.fixed_edges:
            self.cnf.add_clause([self.e_var(u, v)])
        for u, v in self.root.fixed_arcs:
            self.cnf.add_clause([self.A[(u, v)]])

        if self.sym_break == "none":
            return

        seq = self._global_var_sequence()
        for perm in self.root.direct_gens:
            self._add_lex_for_action(seq, perm, reverse_arcs=False)
        if self.use_reversal and self.root.reversal_perm is not None:
            self._add_lex_for_action(seq, self.root.reversal_perm, reverse_arcs=True)

    def decode_model(self, true_vars: set[int]) -> Dict[str, object]:
        edges: List[List[int]] = []
        arcs: List[List[int]] = []
        for (u, v), var in sorted(self.E.items()):
            if var in true_vars:
                edges.append([u, v])
        for (u, v), var in sorted(self.A.items()):
            if var in true_vars:
                arcs.append([u, v])
        return {
            "n": self.n,
            "r": self.r,
            "z": self.z,
            "g": self.g,
            "edges": edges,
            "arcs": arcs,
        }

    def metadata(self) -> Dict[str, object]:
        return {
            "n": self.n,
            "r": self.r,
            "z": self.z,
            "g": self.g,
            "root_mode": self.root_mode,
            "sym_break": self.sym_break,
            "use_reversal": self.use_reversal,
            "card_method": self.card_method,
            "redundant_step_deg": self.redundant_step_deg,
            "lex_pair_order": self.lex_pair_order,
            "num_vars": self.cnf.num_vars,
            "num_clauses": len(self.cnf.clauses),
            "vertex_roles": self.root.vertex_roles if self.root else {},
            "E_vars": {f"{u},{v}": var for (u, v), var in self.E.items()},
            "A_vars": {f"{u},{v}": var for (u, v), var in self.A.items()},
        }


def parse_dimacs_solution(text: str) -> Optional[set[int]]:
    sat = False
    true_vars: set[int] = set()
    for line in text.splitlines():
        if line.startswith("s "):
            if "SATISFIABLE" in line and "UNSATISFIABLE" not in line:
                sat = True
            elif "UNSATISFIABLE" in line:
                return None
        elif line.startswith("v "):
            for tok in line.split()[1:]:
                val = int(tok)
                if val > 0:
                    true_vars.add(val)
    return true_vars if sat else None


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate DIMACS CNF for mixed (r, z, g)-graphs.")
    parser.add_argument("--n", type=int, required=True)
    parser.add_argument("--r", type=int, required=True)
    parser.add_argument("--z", type=int, required=True)
    parser.add_argument("--g", type=int, default=5)
    parser.add_argument("--root-mode", choices=["eb", "vertex_star", "none"], default="eb")
    parser.add_argument("--sym-break", choices=["lex_max", "lex_min", "none"], default="lex_max")
    parser.add_argument("--use-reversal", action="store_true")
    parser.add_argument("--card-method", choices=["seq", "tot"], default="seq")
    parser.add_argument("--no-redundant-step-deg", action="store_true")
    parser.add_argument("--lex-pair-order", choices=["row_major", "rev_row_major"], default="row_major")
    parser.add_argument("--out-cnf", type=Path, required=True)
    parser.add_argument("--out-meta", type=Path, default=None)
    args = parser.parse_args()

    enc = MixedCageEncoder(
        n=args.n,
        r=args.r,
        z=args.z,
        g=args.g,
        root_mode=args.root_mode,
        sym_break=args.sym_break,
        use_reversal=args.use_reversal,
        card_method=args.card_method,
        redundant_step_deg=not args.no_redundant_step_deg,
        lex_pair_order=args.lex_pair_order,
    )
    enc.cnf.write_dimacs(args.out_cnf)
    meta = enc.metadata()
    if args.out_meta is not None:
        args.out_meta.parent.mkdir(parents=True, exist_ok=True)
        args.out_meta.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(
        f"Wrote {args.out_cnf}: vars={meta['num_vars']}, clauses={meta['num_clauses']}, "
        f"root={args.root_mode}, sym={args.sym_break}, rev={args.use_reversal}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
