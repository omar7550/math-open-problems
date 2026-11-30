import Seidel7Obstruction

open Finset Matrix

-- The statement exactly as elaborated by Lean.
#check @no_seidel7_small_square
#print axioms no_seidel7_small_square

-- The same statement in curried form: every such 7 x 7 matrix gives False.
theorem audit_curried :
    ∀ M : Matrix (Fin 7) (Fin 7) ℤ, M.IsSymm → (∀ i, M i i = 0) →
      (∀ i j, i ≠ j → M i j = 1 ∨ M i j = -1) →
      (∀ i j, i ≠ j → (M * M) i j = 1 ∨ (M * M) i j = -1) → False :=
  fun M h1 h2 h3 h4 => no_seidel7_small_square ⟨M, h1, h2, h3, h4⟩

-- `*` is matrix multiplication and `IsSymm` means transpose-invariant.
example (M N : Matrix (Fin 7) (Fin 7) ℤ) (i j : Fin 7) :
    (M * N) i j = ∑ k, M i k * N k j := Matrix.mul_apply
example (M : Matrix (Fin 7) (Fin 7) ℤ) : M.IsSymm ↔ Mᵀ = M := Iff.rfl

#print axioms audit_curried
