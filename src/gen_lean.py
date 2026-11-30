#!/usr/bin/env python3
"""Generate lean/BalancedWeighing25.lean from one signed design (a line with "rows" and "z2").

The matrix M (25 x 25, entries 0, 1, -1) is stored as two packed tables: bit j of supp i is set iff the entry
(i, j) is non-zero, and bit j of neg i is set iff it is -1.  Before writing, the tables are decoded again the way
the Lean file decodes them and every property stated in the Lean file is checked in integer arithmetic.
usage: gen_lean.py SIGNED.jsonl OUT.lean [LINE_INDEX]
"""
import json
import sys


def main():
    src, out = sys.argv[1], sys.argv[2]
    idx = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    rec = [json.loads(l) for l in open(src) if l.strip()][idx]
    rows, z2 = rec["rows"], rec["z2"]
    n = 25
    supp = [sum(1 << j for j in range(n) if rows[i][j] == "1") for i in range(n)]
    neg = [sum(1 << j for j in range(n) if rows[i][j] == "1" and z2["%d,%d" % (i, j)]) for i in range(n)]

    def ent(i, j):
        if (supp[i] >> j) % 2 == 1:
            return -1 if (neg[i] >> j) % 2 == 1 else 1
        return 0

    M = [[ent(i, j) for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            if M[i][j] not in (0, 1, -1):
                raise SystemExit("bad entry")
            want = 16 if i == j else 0
            if sum(M[i][c] * M[j][c] for c in range(n)) != want or sum(M[c][i] * M[c][j] for c in range(n)) != want:
                raise SystemExit("not a weighing matrix")
            nz_r = sum(1 for c in range(n) if M[i][c] != 0 and M[j][c] != 0)
            nz_c = sum(1 for c in range(n) if M[c][i] != 0 and M[c][j] != 0)
            if (nz_r, nz_c) != ((16, 16) if i == j else (10, 10)):
                raise SystemExit("support is not a symmetric (25,16,10) design")

    def tbl(name, t):
        s = "def %s : ℕ → ℕ\n" % name
        for i in range(n - 1):
            s += "  | %d => 0x%07x\n" % (i, t[i])
        s += "  | _ => 0x%07x\n" % t[n - 1]
        return s

    lean = r'''/-
A balanced weighing matrix with parameters `(25, 16, 10)`.

`M` is a `25 × 25` integer matrix with entries `0`, `1`, `-1` such that `M * Mᵀ = Mᵀ * M = 16 • 1`,
every row and every column has exactly 16 non-zero entries, and any two distinct rows (columns) have
exactly 10 common non-zero positions.  So the support of `M` is the incidence matrix of a symmetric
`2-(25, 16, 10)` design and `M` is a balanced signing of it.

The matrix is stored as two packed tables of 25-bit numbers.  The orthogonality and the counting
statements are closed decidable statements evaluated by the kernel (`decide +kernel`).
-/
import Mathlib

namespace BalancedWeighing25

/-- Support table: bit `j` of `supp i` is set iff the entry `(i, j)` is non-zero. -/
''' + tbl("supp", supp) + r'''
/-- Sign table: bit `j` of `neg i` is set iff the entry `(i, j)` is `-1`. -/
''' + tbl("neg", neg) + r'''
/-- The entry `(i, j)` as an integer (meaningful for `i, j < 25`). -/
def ent (i j : ℕ) : ℤ :=
  if (supp i >>> j) % 2 = 1 then (if (neg i >>> j) % 2 = 1 then -1 else 1) else 0

/-- The matrix. -/
def M : Matrix (Fin 25) (Fin 25) ℤ := fun i j => ent i.val j.val

/-- Every entry is `0`, `1` or `-1`. -/
theorem entry_cases : ∀ i j : Fin 25, M i j = 0 ∨ M i j = 1 ∨ M i j = -1 := by
  intro i j
  show ent i.val j.val = 0 ∨ ent i.val j.val = 1 ∨ ent i.val j.val = -1
  unfold ent
  split_ifs <;> simp

/-- The rows are pairwise orthogonal of squared length 16. -/
theorem row_inner : ∀ i j : Fin 25,
    (∑ k : Fin 25, M i k * M j k) = if i = j then 16 else 0 := by
  decide +kernel

/-- The columns are pairwise orthogonal of squared length 16. -/
theorem col_inner : ∀ i j : Fin 25,
    (∑ k : Fin 25, M k i * M k j) = if i = j then 16 else 0 := by
  decide +kernel

/-- Every row has exactly 16 non-zero entries. -/
theorem row_weight : ∀ i : Fin 25, (Finset.univ.filter fun j => M i j ≠ 0).card = 16 := by
  decide +kernel

/-- Every column has exactly 16 non-zero entries. -/
theorem col_weight : ∀ j : Fin 25, (Finset.univ.filter fun i => M i j ≠ 0).card = 16 := by
  decide +kernel

/-- Two distinct rows have exactly 10 common non-zero positions. -/
theorem row_meet : ∀ i i' : Fin 25, i ≠ i' →
    (Finset.univ.filter fun j => M i j ≠ 0 ∧ M i' j ≠ 0).card = 10 := by
  decide +kernel

/-- Two distinct columns have exactly 10 common non-zero positions. -/
theorem col_meet : ∀ j j' : Fin 25, j ≠ j' →
    (Finset.univ.filter fun i => M i j ≠ 0 ∧ M i j' ≠ 0).card = 10 := by
  decide +kernel

theorem mul_transpose : M * M.transpose = (16 : ℤ) • (1 : Matrix (Fin 25) (Fin 25) ℤ) := by
  ext i j
  rw [Matrix.mul_apply, Matrix.smul_apply, Matrix.one_apply]
  simp only [Matrix.transpose_apply]
  rw [row_inner i j]
  split_ifs <;> simp

theorem transpose_mul : M.transpose * M = (16 : ℤ) • (1 : Matrix (Fin 25) (Fin 25) ℤ) := by
  ext i j
  rw [Matrix.mul_apply, Matrix.smul_apply, Matrix.one_apply]
  simp only [Matrix.transpose_apply]
  rw [col_inner i j]
  split_ifs <;> simp

/-- **A balanced weighing matrix with parameters `(25, 16, 10)` exists.**  There is a `25 × 25`
integer matrix `M` with entries in `{0, 1, -1}` such that `M * Mᵀ = 16 • 1` and `Mᵀ * M = 16 • 1`,
every row and every column has exactly 16 non-zero entries, and any two distinct rows, and any
two distinct columns, have exactly 10 common non-zero positions. -/
theorem exists_balanced_weighing_matrix_25_16_10 :
    ∃ M : Matrix (Fin 25) (Fin 25) ℤ,
      (∀ i j, M i j = 0 ∨ M i j = 1 ∨ M i j = -1) ∧
      M * M.transpose = (16 : ℤ) • (1 : Matrix (Fin 25) (Fin 25) ℤ) ∧
      M.transpose * M = (16 : ℤ) • (1 : Matrix (Fin 25) (Fin 25) ℤ) ∧
      (∀ i, (Finset.univ.filter fun j => M i j ≠ 0).card = 16) ∧
      (∀ j, (Finset.univ.filter fun i => M i j ≠ 0).card = 16) ∧
      (∀ i i', i ≠ i' → (Finset.univ.filter fun j => M i j ≠ 0 ∧ M i' j ≠ 0).card = 10) ∧
      (∀ j j', j ≠ j' → (Finset.univ.filter fun i => M i j ≠ 0 ∧ M i j' ≠ 0).card = 10) :=
  ⟨M, entry_cases, mul_transpose, transpose_mul, row_weight, col_weight, row_meet, col_meet⟩

end BalancedWeighing25
'''
    if '"' in lean:
        raise SystemExit("double quote in the Lean source")
    with open(out, "w") as f:
        f.write(lean)
    print("wrote", out, "from", rec.get("name"), "entries -1:", sum(bin(x).count("1") for x in neg))


if __name__ == "__main__":
    main()
