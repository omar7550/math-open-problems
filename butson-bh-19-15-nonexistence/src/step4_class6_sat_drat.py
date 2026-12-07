#!/usr/bin/env python3
"""
Step 4 (Class 6): Complete machine-checkable proof that Projection Class 6 cannot lift
to a BH(19, 15).

Produces:
  1. certs/class6_gf5_dual_certs.json:
     Exact GF(5) dual certificates y^T * E_row == w (mod 5) directly from the 531
     row-only Lemma 2.7 linear equations, proving:
       (a) b[i, k] == 0 (mod 5) for all i in {1..5} and k in {9..18} (50 equations),
       (b) the 25 exact GF(5) linear relations satisfied by the 45 variables
           b[i, k] (1 <= i <= 5, 0 <= k <= 8).
  2. certs/class6_rows1to5.cnf:
     Exact DIMACS CNF encoding (ZERO symmetry breaking, ZERO approximation) of:
       - Each b[i, k] in {0, 1, 2, 3, 4} (1 <= i <= 5, 0 <= k <= 8),
       - All 25 certified GF(5) linear equations on b[1..5, 0..8],
       - Each row b[i, 0..8] has multiset {0^1, 1^2, 2^2, 3^2, 4^2},
       - Each pair (i, j) (1 <= i < j <= 5) has difference multiset
         {b[i, k] - b[j, k] mod 5 : k=0..8} == {0^1, 1^2, 2^2, 3^2, 4^2}.

Zero floating-point arithmetic anywhere.
"""
import hashlib
import json
from pathlib import Path
import step4_lift_n19 as s4

BASE_DIR = Path(__file__).resolve().parent.parent


class CNFBuilder:
    def __init__(self):
        self.nvars = 0
        self.clauses = []

    def new_var(self):
        self.nvars += 1
        return self.nvars

    def add(self, *lits):
        self.clauses.append(list(lits))

    def new_mod5_var(self):
        # One-hot encoding: 5 booleans [v0, v1, v2, v3, v4], exactly one true.
        vs = [self.new_var() for _ in range(5)]
        self.add(*vs)
        for a in range(5):
            for b in range(a + 1, 5):
                self.add(-vs[a], -vs[b])
        return vs

    def add_mod5_sum_eq(self, x_vs, y_vs, z_vs):
        """Enforce z == (x + y) mod 5."""
        for a in range(5):
            for b in range(5):
                c = (a + b) % 5
                self.add(-x_vs[a], -y_vs[b], z_vs[c])

    def add_mod5_diff_eq(self, x_vs, y_vs, d_vs):
        """Enforce d == (x - y) mod 5."""
        for a in range(5):
            for b in range(5):
                c = (a - b) % 5
                self.add(-x_vs[a], -y_vs[b], d_vs[c])

    def add_linear_eq_mod5(self, terms):
        """
        Enforce sum_t coeff_t * var_t == 0 (mod 5), where terms is a list of (var_vs, coeff).
        Uses chain of auxiliary mod-5 partial sum variables.
        """
        assert len(terms) >= 2
        # Scale a var_vs by nonzero c mod 5 via simple permutation of the 5 literals:
        # (c * x == v) <=> (x == c^{-1} * v)
        def scaled(vs, c):
            inv = s4.INV5[c % 5]
            return [vs[(v * inv) % 5] for v in range(5)]

        cur = scaled(terms[0][0], terms[0][1])
        for idx in range(1, len(terms) - 1):
            nxt_term = scaled(terms[idx][0], terms[idx][1])
            nxt_sum = self.new_mod5_var()
            self.add_mod5_sum_eq(cur, nxt_term, nxt_sum)
            cur = nxt_sum
        # Final term: cur + last_term == 0 (mod 5) <=> last_term == -cur (mod 5)
        last_term = scaled(terms[-1][0], terms[-1][1])
        for a in range(5):
            b = (-a) % 5
            # cur == a => last_term == b
            self.add(-cur[a], last_term[b])

    def add_exact_count_in_9(self, lits9, target):
        """
        Exact sequential counter (Sinz) enforcing sum(lits9) == target over 9 booleans.
        target in {1, 2}.
        """
        assert len(lits9) == 9
        if target == 1:
            # At least 1
            self.add(*lits9)
            # At most 1 (pairwise: 36 clauses)
            for i in range(9):
                for j in range(i + 1, 9):
                    self.add(-lits9[i], -lits9[j])
            return
        assert target == 2
        # Sequential counter s[i][c] meaning "at least c of lits9[0..i] are true" for c in {1, 2, 3}
        # Exact count == 2 iff s[8][2] is true AND s[8][3] is false (i.e. at most 2 and at least 2).
        # Build s[i][c] for i=0..8, c=1..3 with exact iff semantics (or clean DP counter).
        # Even cleaner: exact sum in {0,1,2,3+} via DP state dp[i][k] (k in 0..2), forbidding k=3!
        # dp[i][k] means exact count among lits9[0..i] is k (0, 1, or 2), and >2 is forbidden!
        # Let's use Sinz unary counter for AT-MOST-2 and AT-LEAST-2 separately (100% standard & tiny):
        # At most 2: u[i][c] (c=1,2) for i=0..8
        u = [[self.new_var() for _ in range(2)] for _ in range(9)]
        # i = 0
        self.add(-lits9[0], u[0][0])
        self.add(-u[0][1])
        for i in range(1, 9):
            self.add(-lits9[i], u[i][0])
            self.add(-u[i - 1][0], u[i][0])
            self.add(-lits9[i], -u[i - 1][0], u[i][1])
            self.add(-u[i - 1][1], u[i][1])
            # Forbid 3rd true literal:
            self.add(-lits9[i], -u[i - 1][1])
        # At least 2: equivalent to at most 7 false literals!
        # Or directly: v[i][c] (c=1,2) with v[i][c] => (count among 0..i >= c), and assert v[8][2]:
        v = [[self.new_var() for _ in range(2)] for _ in range(9)]
        # i = 0: v[0][0] => lits9[0]; v[0][1] is false
        self.add(-v[0][0], lits9[0])
        self.add(-v[0][1])
        for i in range(1, 9):
            # v[i][0] => v[i-1][0] OR lits9[i]
            self.add(-v[i][0], v[i - 1][0], lits9[i])
            # v[i][1] => v[i-1][1] OR (v[i-1][0] AND lits9[i])
            # CNF: (-v[i][1] v v[i-1][1] v v[i-1][0]) AND (-v[i][1] v v[i-1][1] v lits9[i])
            self.add(-v[i][1], v[i - 1][1], v[i - 1][0])
            self.add(-v[i][1], v[i - 1][1], lits9[i])
        self.add(v[8][1])

    def add_multiset_12222(self, vec9_vs):
        """Enforce that the 9 mod-5 vars take value 0 once and values 1,2,3,4 twice each."""
        self.add_exact_count_in_9([x[0] for x in vec9_vs], 1)
        for val in (1, 2, 3, 4):
            self.add_exact_count_in_9([x[val] for x in vec9_vs], 2)

    def write_dimacs(self, path):
        with open(path, "w") as f:
            f.write(f"p cnf {self.nvars} {len(self.clauses)}\n")
            for cl in self.clauses:
                f.write(" ".join(str(x) for x in cl) + " 0\n")


def main():
    cls6 = s4.CLASSES[5]
    A = s4.parse_mat(cls6["rows"])
    nvars_full = 18 * 19
    eqs, eq_meta = s4.build_gf5_equations(A, include_cols=False)
    rref, pivots, T = s4.rref_gf5_with_transform(eqs, nvars_full)
    _, basis = s4.nullspace_basis(rref, pivots, nvars_full)

    # 1. Verify & export exact GF(5) dual certificates for all 50 forced zeros b[1..5, 9..18] == 0
    zero_certs = {}
    for i in range(1, 6):
        for k in range(9, 19):
            idx = (i - 1) * 19 + k
            assert all(bv[idx] == 0 for bv in basis)
            w = [0] * nvars_full
            w[idx] = 1
            y = s4.solve_dual_cert(rref, pivots, T, w, eqs)
            zero_certs[f"b[{i},{k}]"] = y

    # 2. Extract and verify exact GF(5) dual certificates for the 25 linear equations on b[1..5, 0..8]
    sub_vecs = [[bv[(i - 1) * 19 + k] for i in range(1, 6) for k in range(9)] for bv in basis]
    sub_rref, sub_pivs, _ = s4.rref_gf5_with_transform(sub_vecs, 45)
    assert len(sub_pivs) == 20
    _, eq25 = s4.nullspace_basis(sub_rref, sub_pivs, 45)
    eq25_rref, _, _ = s4.rref_gf5_with_transform(eq25, 45)
    assert len(eq25_rref) == 25

    lin25_certs = []
    for idx, w45 in enumerate(eq25_rref):
        w_full = [0] * nvars_full
        terms = []
        for pos in range(45):
            if w45[pos] != 0:
                r = pos // 9 + 1
                c = pos % 9
                w_full[(r - 1) * 19 + c] = w45[pos]
                terms.append([r, c, w45[pos]])
        y = s4.solve_dual_cert(rref, pivots, T, w_full, eqs)
        lin25_certs.append({"eq_id": idx, "terms": terms, "dual_y": y})

    certs_path = BASE_DIR / "certs" / "class6_gf5_dual_certs.json"
    with open(certs_path, "w") as f:
        json.dump(
            {
                "class_id": 6,
                "blocks": [10, 9],
                "mode": "row_only",
                "num_orig_eqs": len(eqs),
                "num_forced_zero_certs": len(zero_certs),
                "num_lin25_certs": len(lin25_certs),
                "forced_zero_certs": zero_certs,
                "lin25_certs": lin25_certs,
            },
            f,
        )
    print(f"Verified & saved 50 forced-zero + 25 linear GF(5) dual certificates to {certs_path.name}")

    # 3. Build exact DIMACS CNF for Class 6 rows 1..5, cols 0..8 (ZERO symmetry breaking!)
    cnf = CNFBuilder()
    b = [[cnf.new_mod5_var() for _ in range(9)] for _ in range(5)]  # b[r][c] = b_{r+1, c}

    # Add all 25 verified GF(5) linear equations
    for rec in lin25_certs:
        terms = [(b[r - 1][c], coeff) for r, c, coeff in rec["terms"]]
        cnf.add_linear_eq_mod5(terms)

    # Add exact {0^1, 1^2, 2^2, 3^2, 4^2} multiset constraint on each row 1..5
    for r in range(5):
        cnf.add_multiset_12222(b[r])

    # Add exact {0^1, 1^2, 2^2, 3^2, 4^2} multiset constraint on each pairwise difference (r1, r2)
    for r1 in range(5):
        for r2 in range(r1 + 1, 5):
            diffs = []
            for c in range(9):
                d_vs = cnf.new_mod5_var()
                cnf.add_mod5_diff_eq(b[r1][c], b[r2][c], d_vs)
                diffs.append(d_vs)
            cnf.add_multiset_12222(diffs)

    cnf_path = BASE_DIR / "certs" / "class6_rows1to5.cnf"
    cnf.write_dimacs(cnf_path)
    sha = hashlib.sha256(cnf_path.read_bytes()).hexdigest()
    print(f"Wrote {cnf_path.name}: {cnf.nvars} vars, {len(cnf.clauses)} clauses, sha256={sha}")


if __name__ == "__main__":
    main()
