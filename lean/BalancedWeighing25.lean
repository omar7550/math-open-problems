/-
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
def supp : ℕ → ℕ
  | 0 => 0x1fffe00
  | 1 => 0x1ff81f8
  | 2 => 0x1e07ff8
  | 3 => 0x19e79e6
  | 4 => 0x079e7e6
  | 5 => 0x067f99e
  | 6 => 0x1999f9e
  | 7 => 0x187e67e
  | 8 => 0x07e1e7e
  | 9 => 0x15757d5
  | 10 => 0x0aeafd5
  | 11 => 0x0b5dd6d
  | 12 => 0x14bbb6d
  | 13 => 0x0daf4bd
  | 14 => 0x13d6abd
  | 15 => 0x12bdcf3
  | 16 => 0x0d5baf3
  | 17 => 0x136b7ab
  | 18 => 0x0cf4fab
  | 19 => 0x15ced5b
  | 20 => 0x0bb735b
  | 21 => 0x1f32d37
  | 22 => 0x1ecd337
  | 23 => 0x1ed34cf
  | _ => 0x1f2cacf

/-- Sign table: bit `j` of `neg i` is set iff the entry `(i, j)` is `-1`. -/
def neg : ℕ → ℕ
  | 0 => 0x0000000
  | 1 => 0x0ab0130
  | 2 => 0x0c03400
  | 3 => 0x10a5044
  | 4 => 0x028a4e0
  | 5 => 0x024d102
  | 6 => 0x1111590
  | 7 => 0x085446c
  | 8 => 0x0320c46
  | 9 => 0x1470140
  | 10 => 0x0a68094
  | 11 => 0x091c061
  | 12 => 0x109a10d
  | 13 => 0x09a1089
  | 14 => 0x11c0835
  | 15 => 0x0219851
  | 16 => 0x04198a3
  | 17 => 0x130302a
  | 18 => 0x0c84980
  | 19 => 0x1046801
  | 20 => 0x082715b
  | 21 => 0x0722125
  | 22 => 0x06c4013
  | 23 => 0x00d30c6
  | _ => 0x012c808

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
