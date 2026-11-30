import Mathlib.Data.Matrix.Basic
import Mathlib.Data.Matrix.Mul
import Mathlib.Tactic

open Finset Matrix

/-- No symmetric 7 x 7 integer matrix with zero diagonal and off-diagonal entries in {1, -1}
has all off-diagonal entries of its square in {1, -1}.

Proof outline (pure integer arithmetic, no real eigenvalues or brute-force case splitting):
1. Switch row/column 0 to all +1 off-diagonal by setting `N i j = M 0 (i.succ) * M (i.succ) (j.succ) * M 0 (j.succ)`
   for `i, j : Fin 6`, and define the (0, 1) adjacency matrix `A i j = if i = j then 0 else (1 - N i j) / 2`.
2. Row 0 of `M * M` forces each row sum `d i = ∑ j, A i j` into `{2, 3}`; put `u i = d i - 2 ∈ {0, 1}`
   and `k = ∑ i, u i ∈ {0, ..., 6}`.
3. For every `i ≠ j : Fin 6`, the entry `(M * M) i.succ j.succ ∈ {1, -1}` reduces modulo 4 to
   `(∑ l, A i l * A l j) + A i j = 1 + u i * u j`; on the diagonal it equals `d i = 2 + u i = 1 + 1 + u i * u i`.
   Hence `∀ i j : Fin 6, (∑ l, A i l * A l j) + A i j = (if i = j then 1 else 0) + 1 + u i * u j`.
4. Summing over `j : Fin 6` yields `∀ i : Fin 6, ∑ l, A i l * u l = 1 + (k - 3) * u i`.
5. Evaluating `∑ i, ∑ j, u i * ((∑ l, A i l * A l j) + A i j) * u j` in two ways gives
   `k + 2 * k ^ 2 = k ^ 3 - 3 * k ^ 2 + k + 6`, i.e., `k ^ 3 - 5 * k ^ 2 + 6 = 0`, which has no
   integer solution with `0 ≤ k ≤ 6`.
-/
theorem no_seidel7_small_square :
    ¬ ∃ M : Matrix (Fin 7) (Fin 7) ℤ,
      M.IsSymm ∧
      (∀ i, M i i = 0) ∧
      (∀ i j, i ≠ j → M i j = 1 ∨ M i j = -1) ∧
      (∀ i j, i ≠ j → (M * M) i j = 1 ∨ (M * M) i j = -1) := by
  rintro ⟨M, hsym, hdiag, hoff, hsq⟩
  have hsym' : ∀ i j, M j i = M i j := fun i j => congrFun (congrFun hsym i) j
  -- Helper: square of +-1 is 1
  have hsq1 : ∀ i j, i ≠ j → M i j * M i j = 1 := by
    intro i j hij
    rcases hoff i j hij with h | h <;> simp [h]
  -- Define normalized 6x6 entries N i j and (0,1)-matrix A i j
  let N : Fin 6 → Fin 6 → ℤ := fun i j => M 0 i.succ * M i.succ j.succ * M 0 j.succ
  let A : Fin 6 → Fin 6 → ℤ := fun i j => if i = j then 0 else (1 - N i j) / 2
  have hN_sym : ∀ i j, N j i = N i j := by
    intro i j
    dsimp [N]
    rw [hsym' i.succ j.succ]
    ring
  have hN_pm1 : ∀ i j, i ≠ j → N i j = 1 ∨ N i j = -1 := by
    intro i j hij
    dsimp [N]
    have h1 := hoff 0 i.succ (Fin.succ_ne_zero i).symm
    have h2 := hoff i.succ j.succ (fun h => hij (Fin.succ_inj.mp h))
    have h3 := hoff 0 j.succ (Fin.succ_ne_zero j).symm
    rcases h1 with h1 | h1 <;> rcases h2 with h2 | h2 <;> rcases h3 with h3 | h3 <;>
      simp [h1, h2, h3]
  have hA_sym : ∀ i j, A j i = A i j := by
    intro i j
    dsimp [A]
    by_cases h : i = j
    · subst h; simp
    · have h' : j ≠ i := Ne.symm h
      simp [h, h', hN_sym i j]
  have hA_01 : ∀ i j, A i j = 0 ∨ A i j = 1 := by
    intro i j
    dsimp [A]
    by_cases h : i = j
    · left; simp [h]
    · simp only [h, ↓reduceIte]
      rcases hN_pm1 i j h with hN | hN <;> simp [hN]
  have hN_from_A : ∀ i j, i ≠ j → N i j = 1 - 2 * A i j := by
    intro i j hij
    dsimp [A]
    simp only [hij, ↓reduceIte]
    rcases hN_pm1 i j hij with hN | hN <;> simp [hN]
  have hA_diag : ∀ i, A i i = 0 := fun i => by simp [A]
  have hA_sq_self : ∀ i j, A i j * A i j = A i j := by
    intro i j
    rcases hA_01 i j with h | h <;> simp [h]
  -- Row sums d i = ∑ j, A i j
  let d : Fin 6 → ℤ := fun i => ∑ j : Fin 6, A i j
  -- Step 1: Row 0 of M * M forces d i ∈ {2, 3}
  have hd_range : ∀ i : Fin 6, d i = 2 ∨ d i = 3 := by
    intro i
    have hi0 : (0 : Fin 7) ≠ i.succ := (Fin.succ_ne_zero i).symm
    have hM0i := hsq 0 i.succ hi0
    have hmul : (M * M) 0 i.succ = ∑ l : Fin 6, M 0 l.succ * M l.succ i.succ := by
      rw [Matrix.mul_apply, Fin.sum_univ_succ]
      simp [hdiag 0]
    have hprod : M 0 i.succ * (M * M) 0 i.succ = ∑ l : Fin 6, N l i := by
      rw [hmul, Finset.mul_sum]
      refine Finset.sum_congr rfl ?_
      intro l _
      dsimp [N]
      ring
    have hN_ii : N i i = 0 := by simp [N, hdiag i.succ]
    have hsumN : ∑ l : Fin 6, N l i = 5 - 2 * d i := by
      have h1 : ∀ l : Fin 6, N l i = (if l = i then 0 else 1) - 2 * A i l := by
        intro l
        by_cases hli : l = i
        · subst hli; simp [hN_ii, hA_diag]
        · rw [hN_sym i l, hN_from_A i l (Ne.symm hli)]
          simp [hli]
      calc ∑ l : Fin 6, N l i
          = ∑ l : Fin 6, ((if l = i then (0 : ℤ) else 1) - 2 * A i l) :=
            Finset.sum_congr rfl (fun l _ => h1 l)
        _ = (∑ l : Fin 6, if l = i then (0 : ℤ) else 1) - 2 * ∑ l : Fin 6, A i l := by
            rw [Finset.sum_sub_distrib, ← Finset.mul_sum]
        _ = 5 - 2 * d i := by
            have hconst : (∑ l : Fin 6, if l = i then (0 : ℤ) else 1) = 5 := by
              have h1 := Finset.add_sum_erase (s := (Finset.univ : Finset (Fin 6)))
                (f := fun l => if l = i then (0 : ℤ) else 1) (a := i) (Finset.mem_univ i)
              have h2 : ∑ l ∈ Finset.univ.erase i, (if l = i then (0 : ℤ) else 1) =
                  ∑ _l ∈ Finset.univ.erase i, (1 : ℤ) :=
                Finset.sum_congr rfl (fun l hl => by simp [(Finset.mem_erase.mp hl).1])
              rw [← h1, h2, Finset.sum_const, Finset.card_erase_of_mem (Finset.mem_univ i)]
              simp
            rw [hconst]
    have hpm : M 0 i.succ * (M * M) 0 i.succ = 1 ∨ M 0 i.succ * (M * M) 0 i.succ = -1 := by
      rcases hoff 0 i.succ hi0 with h1 | h1 <;> rcases hM0i with h2 | h2 <;> simp [h1, h2]
    rw [hprod, hsumN] at hpm
    omega
  -- Define u i = d i - 2 ∈ {0, 1} and k = ∑ i, u i
  let u : Fin 6 → ℤ := fun i => d i - 2
  have hu_01 : ∀ i : Fin 6, u i = 0 ∨ u i = 1 := by
    intro i; dsimp [u]; rcases hd_range i with h | h <;> omega
  have hu_sq : ∀ i : Fin 6, u i * u i = u i := by
    intro i; rcases hu_01 i with h | h <;> simp [h]
  have hd_eq : ∀ i : Fin 6, d i = 2 + u i := fun i => by dsimp [u]; ring
  let k : ℤ := ∑ i : Fin 6, u i
  have hk_bounds : 0 ≤ k ∧ k ≤ 6 := by
    constructor
    · exact Finset.sum_nonneg (fun i _ => by rcases hu_01 i with h | h <;> omega)
    · calc k = ∑ i : Fin 6, u i := rfl
        _ ≤ ∑ _i : Fin 6, (1 : ℤ) :=
            Finset.sum_le_sum (fun i _ => by rcases hu_01 i with h | h <;> omega)
        _ = 6 := by simp
  -- Step 2: Key matrix identity (A^2 + A)_{ij} = δ_{ij} + 1 + u_i * u_j
  have hAA : ∀ i j : Fin 6,
      (∑ l : Fin 6, A i l * A l j) + A i j = (if i = j then 1 else 0) + 1 + u i * u j := by
    intro i j
    by_cases hij : i = j
    · subst hij
      have h1 : ∑ l : Fin 6, A i l * A l i = d i := by
        dsimp [d]
        refine Finset.sum_congr rfl ?_
        intro l _
        rw [hA_sym i l, hA_sq_self]
      rw [h1, hA_diag, hd_eq, hu_sq]
      simp
    · simp only [hij, ↓reduceIte, zero_add]
      have hij' : i.succ ≠ j.succ := fun h => hij (Fin.succ_inj.mp h)
      have hMij := hsq i.succ j.succ hij'
      have h0i : (0 : Fin 7) ≠ i.succ := (Fin.succ_ne_zero i).symm
      have h0j : (0 : Fin 7) ≠ j.succ := (Fin.succ_ne_zero j).symm
      -- Multiply (M * M) i.succ j.succ by M 0 i.succ * M 0 j.succ
      have hprod : M 0 i.succ * (M * M) i.succ j.succ * M 0 j.succ =
          1 + ∑ l : Fin 6, N i l * N l j := by
        rw [Matrix.mul_apply, Fin.sum_univ_succ, mul_add, add_mul]
        have hhead : M 0 i.succ * (M i.succ 0 * M 0 j.succ) * M 0 j.succ = 1 := by
          rw [hsym' 0 i.succ]
          calc M 0 i.succ * (M 0 i.succ * M 0 j.succ) * M 0 j.succ
              = (M 0 i.succ * M 0 i.succ) * (M 0 j.succ * M 0 j.succ) := by ring
            _ = 1 * 1 := by rw [hsq1 0 i.succ h0i, hsq1 0 j.succ h0j]
            _ = 1 := by ring
        rw [hhead]
        congr 1
        rw [Finset.mul_sum, Finset.sum_mul]
        refine Finset.sum_congr rfl ?_
        intro l _
        dsimp [N]
        have h0l : (0 : Fin 7) ≠ l.succ := (Fin.succ_ne_zero l).symm
        calc M 0 i.succ * (M i.succ l.succ * M l.succ j.succ) * M 0 j.succ
            = M 0 i.succ * M i.succ l.succ * (M 0 l.succ * M 0 l.succ) * M l.succ j.succ * M 0 j.succ := by
              rw [hsq1 0 l.succ h0l]; ring
          _ = M 0 i.succ * M i.succ l.succ * M 0 l.succ * (M 0 l.succ * M l.succ j.succ * M 0 j.succ) := by ring
      -- Expand ∑ l, N i l * N l j in terms of A
      have hsumNN : ∑ l : Fin 6, N i l * N l j =
          4 - 2 * (d i + d j - 2 * A i j) + 4 * ∑ l : Fin 6, A i l * A l j := by
        have hterm : ∀ l : Fin 6,
            N i l * N l j =
              (if l = i ∨ l = j then (0 : ℤ) else 1)
              - 2 * (if l = j then (0 : ℤ) else A i l)
              - 2 * (if l = i then (0 : ℤ) else A l j)
              + 4 * (A i l * A l j) := by
          intro l
          by_cases hli : l = i
          · subst hli
            have hNi : N l l = 0 := by simp [N, hdiag l.succ]
            simp [hNi, hA_diag]
          · by_cases hlj : l = j
            · subst hlj
              have hNj : N l l = 0 := by simp [N, hdiag l.succ]
              simp [hNj, hA_diag]
            · simp only [hli, hlj, or_self, ↓reduceIte]
              rw [hN_from_A i l (Ne.symm hli), hN_from_A l j hlj]
              ring
        rw [Finset.sum_congr rfl (fun l _ => hterm l)]
        simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
        have hc1 : (∑ l : Fin 6, if l = i ∨ l = j then (0 : ℤ) else 1) = 4 := by
          rw [Finset.sum_ite, Finset.sum_const_zero, zero_add, Finset.sum_const]
          have hpair : (Finset.univ.filter (fun l : Fin 6 => l = i ∨ l = j)) = {i, j} := by
            ext x; simp
          have hcard2 : ({i, j} : Finset (Fin 6)).card = 2 := Finset.card_pair hij
          have htot := Finset.card_filter_add_card_filter_not
            (s := (Finset.univ : Finset (Fin 6))) (p := fun l => l = i ∨ l = j)
          rw [hpair, hcard2] at htot
          have hcard4 : (Finset.univ.filter (fun l : Fin 6 => ¬(l = i ∨ l = j))).card = 4 := by
            simp only [Finset.card_univ, Fintype.card_fin] at htot
            omega
          rw [nsmul_eq_mul, mul_one, hcard4]
          norm_num
        have hc2 : (∑ l : Fin 6, if l = j then (0 : ℤ) else A i l) = d i - A i j := by
          have := Finset.add_sum_erase (s := (Finset.univ : Finset (Fin 6))) (f := fun l => A i l) (a := j) (Finset.mem_univ j)
          have hite : (∑ l : Fin 6, if l = j then (0 : ℤ) else A i l) = ∑ l ∈ Finset.univ.erase j, A i l := by
            rw [Finset.sum_ite, Finset.sum_const_zero, zero_add]
            congr 1
            ext x; simp [Finset.mem_erase]
          rw [hite]; dsimp [d]; linarith
        have hc3 : (∑ l : Fin 6, if l = i then (0 : ℤ) else A l j) = d j - A i j := by
          have := Finset.add_sum_erase (s := (Finset.univ : Finset (Fin 6))) (f := fun l => A l j) (a := i) (Finset.mem_univ i)
          have hite : (∑ l : Fin 6, if l = i then (0 : ℤ) else A l j) = ∑ l ∈ Finset.univ.erase i, A l j := by
            rw [Finset.sum_ite, Finset.sum_const_zero, zero_add]
            congr 1
            ext x; simp [Finset.mem_erase]
          have hdj : ∑ l : Fin 6, A l j = d j := by
            dsimp [d]; exact Finset.sum_congr rfl (fun l _ => hA_sym j l)
          rw [hite]; linarith
        rw [hc1, hc2, hc3]; ring
      have hpm : M 0 i.succ * (M * M) i.succ j.succ * M 0 j.succ = 1 ∨
                 M 0 i.succ * (M * M) i.succ j.succ * M 0 j.succ = -1 := by
        rcases hoff 0 i.succ h0i with h1 | h1 <;> rcases hMij with h2 | h2 <;>
          rcases hoff 0 j.succ h0j with h3 | h3 <;> simp [h1, h2, h3]
      rw [hprod, hsumNN, hd_eq i, hd_eq j] at hpm
      rcases hu_01 i with hui | hui <;> rcases hu_01 j with huj | huj <;>
        simp only [hui, huj] at hpm ⊢ <;> rcases hpm with hpm | hpm <;> omega
  -- Step 3: Summing hAA over j yields ∑ l, A i l * u l = 1 + (k - 3) * u i
  have hAu : ∀ i : Fin 6, ∑ l : Fin 6, A i l * u l = 1 + (k - 3) * u i := by
    intro i
    have hsum_rhs : ∑ j : Fin 6, ((if i = j then (1 : ℤ) else 0) + 1 + u i * u j) = 7 + k * u i := by
      simp only [Finset.sum_add_distrib, ← Finset.mul_sum]
      have h1 : (∑ j : Fin 6, if i = j then (1 : ℤ) else 0) = 1 := by simp
      have h2 : (∑ _j : Fin 6, (1 : ℤ)) = 6 := by simp
      rw [h1, h2]; dsimp [k]; ring
    have hsum_lhs : ∑ j : Fin 6, ((∑ l : Fin 6, A i l * A l j) + A i j) =
        6 + 3 * u i + ∑ l : Fin 6, A i l * u l := by
      rw [Finset.sum_add_distrib, Finset.sum_comm]
      have hinner : ∀ l : Fin 6, ∑ j : Fin 6, A i l * A l j = A i l * (2 + u l) := by
        intro l; rw [← Finset.mul_sum]; exact congrArg (A i l * ·) (hd_eq l)
      rw [Finset.sum_congr rfl (fun l _ => hinner l)]
      have hsplit : ∑ l : Fin 6, A i l * (2 + u l) = 2 * d i + ∑ l : Fin 6, A i l * u l := by
        have : ∀ l : Fin 6, A i l * (2 + u l) = 2 * A i l + A i l * u l := fun l => by ring
        rw [Finset.sum_congr rfl (fun l _ => this l), Finset.sum_add_distrib, ← Finset.mul_sum]
      rw [hsplit]
      have hd_i : ∑ j : Fin 6, A i j = d i := rfl
      rw [hd_i, hd_eq i]
      ring
    have heq : ∑ j : Fin 6, ((∑ l : Fin 6, A i l * A l j) + A i j) =
               ∑ j : Fin 6, ((if i = j then (1 : ℤ) else 0) + 1 + u i * u j) :=
      Finset.sum_congr rfl (fun j _ => hAA i j)
    rw [hsum_lhs, hsum_rhs] at heq
    linarith
  -- Step 4: Evaluate Q = ∑ i, ∑ j, u i * ((∑ l, A i l * A l j) + A i j) * u j in two ways
  have hQ_rhs :
      ∑ i : Fin 6, ∑ j : Fin 6, u i * ((if i = j then (1 : ℤ) else 0) + 1 + u i * u j) * u j =
      k + 2 * k ^ 2 := by
    have hinner : ∀ i : Fin 6,
        ∑ j : Fin 6, u i * ((if i = j then (1 : ℤ) else 0) + 1 + u i * u j) * u j =
        u i + 2 * k * u i := by
      intro i
      have hterm : ∀ j : Fin 6,
          u i * ((if i = j then (1 : ℤ) else 0) + 1 + u i * u j) * u j =
          (if i = j then u i else 0) + (u i + u i) * u j := by
        intro j
        by_cases h : i = j
        · subst h; simp only [↓reduceIte]; have := hu_sq i; nlinarith
        · simp only [h, ↓reduceIte]; have := hu_sq i; have := hu_sq j; nlinarith
      rw [Finset.sum_congr rfl (fun j _ => hterm j), Finset.sum_add_distrib, ← Finset.mul_sum]
      have h1 : (∑ j : Fin 6, if i = j then u i else 0) = u i := by simp
      rw [h1]; dsimp [k]; ring
    rw [Finset.sum_congr rfl (fun i _ => hinner i), Finset.sum_add_distrib, ← Finset.mul_sum]
    dsimp [k]; ring
  have hQ_lhs :
      ∑ i : Fin 6, ∑ j : Fin 6, u i * ((∑ l : Fin 6, A i l * A l j) + A i j) * u j =
      k ^ 3 - 3 * k ^ 2 + k + 6 := by
    have hsplit :
        ∑ i : Fin 6, ∑ j : Fin 6, u i * ((∑ l : Fin 6, A i l * A l j) + A i j) * u j =
        (∑ l : Fin 6, (∑ i : Fin 6, A l i * u i) * (∑ j : Fin 6, A l j * u j)) +
        (∑ i : Fin 6, u i * (∑ j : Fin 6, A i j * u j)) := by
      have h1 : ∀ i : Fin 6,
          ∑ j : Fin 6, u i * ((∑ l : Fin 6, A i l * A l j) + A i j) * u j =
          (∑ j : Fin 6, ∑ l : Fin 6, (A l i * u i) * (A l j * u j)) +
          u i * (∑ j : Fin 6, A i j * u j) := by
        intro i
        have hstep : ∀ j : Fin 6,
            u i * ((∑ l : Fin 6, A i l * A l j) + A i j) * u j =
            (∑ l : Fin 6, (A l i * u i) * (A l j * u j)) + u i * (A i j * u j) := by
          intro j
          rw [mul_add, add_mul, Finset.mul_sum, Finset.sum_mul]
          congr 1
          · refine Finset.sum_congr rfl ?_
            intro l _; rw [hA_sym i l]; ring
          · ring
        rw [Finset.sum_congr rfl (fun j _ => hstep j), Finset.sum_add_distrib, ← Finset.mul_sum]
      rw [Finset.sum_congr rfl (fun i _ => h1 i), Finset.sum_add_distrib]
      congr 1
      have hcomm :
          ∑ i : Fin 6, ∑ j : Fin 6, ∑ l : Fin 6, (A l i * u i) * (A l j * u j) =
          ∑ l : Fin 6, ∑ i : Fin 6, ∑ j : Fin 6, (A l i * u i) * (A l j * u j) := by
        calc ∑ i : Fin 6, ∑ j : Fin 6, ∑ l : Fin 6, (A l i * u i) * (A l j * u j)
            = ∑ i : Fin 6, ∑ l : Fin 6, ∑ j : Fin 6, (A l i * u i) * (A l j * u j) :=
              Finset.sum_congr rfl (fun i _ => Finset.sum_comm)
          _ = ∑ l : Fin 6, ∑ i : Fin 6, ∑ j : Fin 6, (A l i * u i) * (A l j * u j) :=
              Finset.sum_comm
      rw [hcomm]
      refine Finset.sum_congr rfl ?_
      intro l _
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl ?_
      intro i _
      rw [Finset.mul_sum]
    rw [hsplit]
    have hterm1 : ∑ l : Fin 6, (∑ i : Fin 6, A l i * u i) * (∑ j : Fin 6, A l j * u j) =
        6 + k * (k - 3) * (k - 1) := by
      have ht : ∀ l : Fin 6,
          (∑ i : Fin 6, A l i * u i) * (∑ j : Fin 6, A l j * u j) =
          1 + ((k - 3) * (k - 1)) * u l := by
        intro l
        rw [hAu l]
        have := hu_sq l
        nlinarith
      rw [Finset.sum_congr rfl (fun l _ => ht l), Finset.sum_add_distrib, ← Finset.mul_sum]
      have h6 : (∑ _l : Fin 6, (1 : ℤ)) = 6 := by simp
      rw [h6]; dsimp [k]; ring
    have hterm2 : ∑ i : Fin 6, u i * (∑ j : Fin 6, A i j * u j) = k * (k - 2) := by
      have ht : ∀ i : Fin 6, u i * (∑ j : Fin 6, A i j * u j) = (k - 2) * u i := by
        intro i
        rw [hAu i]
        have := hu_sq i
        nlinarith
      rw [Finset.sum_congr rfl (fun i _ => ht i), ← Finset.mul_sum]
      dsimp [k]; ring
    rw [hterm1, hterm2]
    ring
  have hQ_eq :
      ∑ i : Fin 6, ∑ j : Fin 6, u i * ((∑ l : Fin 6, A i l * A l j) + A i j) * u j =
      ∑ i : Fin 6, ∑ j : Fin 6, u i * ((if i = j then (1 : ℤ) else 0) + 1 + u i * u j) * u j :=
    Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => by rw [hAA i j]))
  rw [hQ_lhs, hQ_rhs] at hQ_eq
  have hpoly : k ^ 3 - 5 * k ^ 2 + 6 = 0 := by linarith
  obtain ⟨hk0, hk6⟩ := hk_bounds
  interval_cases k <;> norm_num at hpoly

#print axioms no_seidel7_small_square
