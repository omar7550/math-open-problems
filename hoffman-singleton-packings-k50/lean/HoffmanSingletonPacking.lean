/-
Six pairwise edge-disjoint copies of the Hoffman–Singleton graph in the complete graph `K₅₀`.

The Hoffman–Singleton graph is defined on `Fin 50` by Robertson's pentagon–pentagram
construction.  The six copies are `hoffmanSingleton.comap (perm i)` for six explicit
permutations `perm i` of `Fin 50`, stored as packed base-64 tables.  Every finite check is a
closed Boolean term evaluated by the kernel (`decide +kernel`).
-/
import Mathlib

namespace HoffmanSingletonPacking

/-- Robertson's pentagon–pentagram adjacency of the Hoffman–Singleton graph, as a Boolean
function on `ℕ` (meaningful for arguments `< 50`).  The vertex `5 * i + x` (`i, x < 5`) is the
point `x` of the pentagon `P_i`, and `25 + 5 * j + y` is the point `y` of the pentagram `Q_j`.
Adjacencies: `P_i x ~ P_i (x ± 1)`, `Q_j y ~ Q_j (y ± 2)` and `P_i x ~ Q_j (x + i * j)`,
all indices taken modulo 5. -/
def robAdj (u v : ℕ) : Bool :=
  if u < 25 then
    if v < 25 then
      (u / 5 == v / 5) && (((u % 5 + 1) % 5 == v % 5) || ((v % 5 + 1) % 5 == u % 5))
    else
      (v - 25) % 5 == (u % 5 + (u / 5) * ((v - 25) / 5)) % 5
  else
    if v < 25 then
      (u - 25) % 5 == (v % 5 + (v / 5) * ((u - 25) / 5)) % 5
    else
      (u / 5 == v / 5) && (((u % 5 + 2) % 5 == v % 5) || ((v % 5 + 2) % 5 == u % 5))

/-- The Hoffman–Singleton graph on `Fin 50` (Robertson's construction). -/
def hoffmanSingleton : SimpleGraph (Fin 50) :=
  SimpleGraph.fromRel fun u v => robAdj u.val v.val = true

theorem hoffmanSingleton_adj_iff (a b : Fin 50) :
    hoffmanSingleton.Adj a b ↔
      a ≠ b ∧ (robAdj a.val b.val = true ∨ robAdj b.val a.val = true) := by
  unfold hoffmanSingleton
  exact SimpleGraph.fromRel_adj _ a b

/-- Sanity check of the definition: on `{0, …, 49}` the relation `robAdj` is irreflexive and
symmetric, every vertex has exactly 7 neighbours, two adjacent vertices have no common
neighbour and two distinct non-adjacent vertices have exactly one.  So `robAdj` is the
adjacency of a strongly regular graph with parameters `(50, 7, 0, 1)`, i.e. of a 7-regular
graph of girth 5 on 50 vertices. -/
def srgCheck : Bool :=
  (List.range 50).all fun u =>
    (!robAdj u u) &&
    (((List.range 50).filter fun w => robAdj u w).length == 7) &&
    ((List.range 50).all fun v =>
      (robAdj u v == robAdj v u) &&
      ((u == v) ||
        (((List.range 50).filter fun w => robAdj u w && robAdj v w).length ==
          (if robAdj u v then 0 else 1))))

theorem srgCheck_eq : srgCheck = true := by decide +kernel

theorem srgCheck_spec {u : ℕ} (hu : u < 50) :
    robAdj u u = false ∧
    ((List.range 50).filter fun w => robAdj u w).length = 7 ∧
    ∀ v, v < 50 →
      robAdj u v = robAdj v u ∧
      (u ≠ v →
        ((List.range 50).filter fun w => robAdj u w && robAdj v w).length =
          if robAdj u v then 0 else 1) := by
  have h := srgCheck_eq
  unfold srgCheck at h
  have h1 := List.all_eq_true.mp h u (List.mem_range.mpr hu)
  rw [Bool.and_eq_true, Bool.and_eq_true] at h1
  refine ⟨by simpa using h1.1.1, eq_of_beq h1.1.2, ?_⟩
  intro v hv
  have h2 := List.all_eq_true.mp h1.2 v (List.mem_range.mpr hv)
  rw [Bool.and_eq_true] at h2
  refine ⟨eq_of_beq h2.1, ?_⟩
  intro huv
  rw [Bool.or_eq_true] at h2
  rcases h2.2 with heq | hcnt
  · exact absurd (eq_of_beq heq) huv
  · exact eq_of_beq hcnt

private lemma card_fin50_filter (p : ℕ → Bool) :
    (Finset.univ.filter fun w : Fin 50 => p w.val = true).card =
      ((List.range 50).filter p).length := by
  have hnodup : (List.range 50).Nodup := List.nodup_range
  have h1 : (Finset.univ.filter fun w : Fin 50 => p w.val = true).card =
      ((Finset.range 50).filter fun w => p w = true).card := by
    refine Finset.card_bij (fun (w : Fin 50) _ => w.val) ?_ ?_ ?_
    · intro w hw
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_range] at hw ⊢
      exact ⟨w.isLt, hw⟩
    · intro a _ b _ hab
      exact Fin.ext hab
    · intro n hn
      simp only [Finset.mem_filter, Finset.mem_range] at hn
      exact ⟨⟨n, hn.1⟩, by simp [hn.2], rfl⟩
  rw [h1]
  have h2 : ((Finset.range 50).filter fun w => p w = true) =
      ((List.range 50).filter p).toFinset := by
    ext w
    simp
  rw [h2, List.toFinset_card_of_nodup (hnodup.filter p)]

theorem hoffmanSingleton_adj_eq (a b : Fin 50) :
    hoffmanSingleton.Adj a b ↔ robAdj a.val b.val = true := by
  rw [hoffmanSingleton_adj_iff]
  have ⟨hirr, _, hsym⟩ := srgCheck_spec a.isLt
  have hba := (hsym b.val b.isLt).1
  constructor
  · rintro ⟨_, h | h⟩
    · exact h
    · rwa [hba]
  · intro h
    refine ⟨?_, Or.inl h⟩
    rintro rfl
    rw [hirr] at h
    exact absurd h (by decide)

/-- The Hoffman–Singleton graph defined above satisfies Mathlib's `SimpleGraph.IsSRGWith 50 7 0 1`
(50 vertices, 7-regular, λ = 0 common neighbours for adjacent pairs, μ = 1 common neighbour for
distinct non-adjacent pairs), which uniquely characterizes the Hoffman–Singleton graph up to
isomorphism. -/
theorem hoffmanSingleton_isSRGWith :
    @SimpleGraph.IsSRGWith (Fin 50) _ hoffmanSingleton (Classical.decRel _) 50 7 0 1 := by
  classical
  refine ⟨Fintype.card_fin 50, ?_, ?_, ?_⟩
  · intro u
    rw [SimpleGraph.degree, show hoffmanSingleton.neighborFinset u =
        Finset.univ.filter (fun w : Fin 50 => robAdj u.val w.val = true) by
      ext w
      simp [SimpleGraph.mem_neighborFinset, hoffmanSingleton_adj_eq]]
    rw [card_fin50_filter]
    exact (srgCheck_spec u.isLt).2.1
  · intro u v huv
    rw [hoffmanSingleton_adj_eq] at huv
    have hne : u.val ≠ v.val := by
      rintro heq
      have hirr := (srgCheck_spec v.isLt).1
      rw [heq] at huv
      rw [hirr] at huv
      exact absurd huv (by decide)
    have hcard : Fintype.card ↑(hoffmanSingleton.commonNeighbors u v) =
        (Finset.univ.filter (fun w : Fin 50 => (robAdj u.val w.val && robAdj v.val w.val) = true)).card := by
      refine Fintype.card_of_subtype _ (fun w => ?_)
      simp [SimpleGraph.commonNeighbors, SimpleGraph.mem_neighborSet,
        hoffmanSingleton_adj_eq, Bool.and_eq_true]
    rw [hcard, card_fin50_filter (fun w => robAdj u.val w && robAdj v.val w)]
    have hcnt := (srgCheck_spec u.isLt).2.2 v.val v.isLt |>.2 hne
    simpa [huv] using hcnt
  · intro u v huv hnotadj
    have hne : u.val ≠ v.val := fun h => huv (Fin.ext h)
    have hfalse : robAdj u.val v.val = false := by
      cases h : robAdj u.val v.val with
      | false => rfl
      | true => exact absurd ((hoffmanSingleton_adj_eq u v).mpr h) hnotadj
    have hcard : Fintype.card ↑(hoffmanSingleton.commonNeighbors u v) =
        (Finset.univ.filter (fun w : Fin 50 => (robAdj u.val w.val && robAdj v.val w.val) = true)).card := by
      refine Fintype.card_of_subtype _ (fun w => ?_)
      simp [SimpleGraph.commonNeighbors, SimpleGraph.mem_neighborSet,
        hoffmanSingleton_adj_eq, Bool.and_eq_true]
    rw [hcard, card_fin50_filter (fun w => robAdj u.val w && robAdj v.val w)]
    have hcnt := (srgCheck_spec u.isLt).2.2 v.val v.isLt |>.2 hne
    simpa [hfalse] using hcnt

private theorem isSRGWith_comap {V W : Type*} [Fintype V] [Fintype W]
    {G : SimpleGraph W} {n k ℓ μ : ℕ}
    (e : V ≃ W)
    (hG : @SimpleGraph.IsSRGWith W _ G (Classical.decRel _) n k ℓ μ) :
    @SimpleGraph.IsSRGWith V _ (G.comap e) (Classical.decRel _) n k ℓ μ := by
  classical
  refine ⟨(Fintype.card_congr e).trans hG.card, ?_, ?_, ?_⟩
  · intro u
    have hdeg : (G.comap e).degree u = G.degree (e u) := by
      simp only [SimpleGraph.degree]
      refine Finset.card_bij (fun w _ => e w) ?_ ?_ ?_
      · intro w hw
        simp only [SimpleGraph.mem_neighborFinset, SimpleGraph.comap_adj] at hw ⊢
        exact hw
      · intro a _ b _ hab
        exact e.injective hab
      · intro y hy
        simp only [SimpleGraph.mem_neighborFinset] at hy
        refine ⟨e.symm y, ?_, e.apply_symm_apply y⟩
        simp only [SimpleGraph.mem_neighborFinset, SimpleGraph.comap_adj, Equiv.apply_symm_apply]
        exact hy
    exact hdeg.trans (hG.regular (e u))
  · intro u v huv
    have hcn : Fintype.card ↑((G.comap e).commonNeighbors u v) =
        Fintype.card ↑(G.commonNeighbors (e u) (e v)) := by
      refine Fintype.card_congr
        { toFun := fun ⟨w, hw⟩ => ⟨e w, hw⟩
          invFun := fun ⟨y, hy⟩ => ⟨e.symm y, by
            simp only [SimpleGraph.commonNeighbors, Set.mem_inter_iff, SimpleGraph.mem_neighborSet,
              SimpleGraph.comap_adj, Equiv.apply_symm_apply] at hy ⊢
            exact hy⟩
          left_inv := fun ⟨w, _⟩ => Subtype.ext (e.symm_apply_apply w)
          right_inv := fun ⟨y, _⟩ => Subtype.ext (e.apply_symm_apply y) }
    exact hcn.trans (hG.of_adj (e u) (e v) huv)
  · intro u v huv hnotadj
    have hcn : Fintype.card ↑((G.comap e).commonNeighbors u v) =
        Fintype.card ↑(G.commonNeighbors (e u) (e v)) := by
      refine Fintype.card_congr
        { toFun := fun ⟨w, hw⟩ => ⟨e w, hw⟩
          invFun := fun ⟨y, hy⟩ => ⟨e.symm y, by
            simp only [SimpleGraph.commonNeighbors, Set.mem_inter_iff, SimpleGraph.mem_neighborSet,
              SimpleGraph.comap_adj, Equiv.apply_symm_apply] at hy ⊢
            exact hy⟩
          left_inv := fun ⟨w, _⟩ => Subtype.ext (e.symm_apply_apply w)
          right_inv := fun ⟨y, _⟩ => Subtype.ext (e.apply_symm_apply y) }
    exact hcn.trans (hG.of_not_adj (fun h => huv (e.injective h)) hnotadj)

/-- Packed vertex maps `K₅₀ → Robertson labels`, one per copy: entry `u` of table `i` is
`(fwdTbl i >>> (6 * u)) % 64`. -/
def fwdTbl : ℕ → ℕ
  | 0 => 0xb66a2590e4272911e35cd3e07a12f1b9359cb19a5b20452b0897da762543a8505832fc12180
  | 1 => 0x517712450c160dfc5ab5ba0b18c1eb8458e0367a4f24ab242137a555866a9a2b8238406f740
  | 2 => 0x52d0cd6e025a3dfa27a63c45412ae545330279d1b0722a95626b9984e1ca20bbc4b165e4040
  | 3 => 0x14286d71d455a238ac2a4b8361269b7afc6b95f19926a2cc34e994c174d05a03c81299c11c0
  | 4 => 0x32435b8adacb9dc0941a9c5d7f0a233de95981814a5d11120ea9ac06e1c8bd5693849396400
  | _ => 0xa98c69bebb4521530695746848950bb0259b1e79268cd81071e89ac1984404e4df76e28f0c0

/-- Packed inverse maps. -/
def bwdTbl : ℕ → ℕ
  | 0 => 0x78311dc594895efab0bad98c8223e135a58e60695b2d3702a2b8ec9057e94159c12142911c0
  | 1 => 0x9eb08795378a5e36093926c875aa0f06f9262ccc2a37142eb6c5856608945517e1704a460c0
  | 2 => 0x8d61cfc057d396799078291436ca19615b6a3910c44b1720761a4cb9b20aac92d7886bda040
  | 3 => 0x6cd723ba66941290cf664a27bc861db2d79f5a1309a8e2e0aca1d04524e5546057c458b0080
  | 4 => 0x8e024cb0ead091fa4f6f07ad15985c8a8b87698542226192501743bf1a9610a2e55d3467340
  | _ => 0xbcdb44addb31ba261695754f2d319015168e33091ba1f1e18d2088527783829666a8a05c240

/-- Entry `u` of the `i`-th forward table. -/
def fwdN (i u : ℕ) : ℕ := (fwdTbl i >>> (6 * u)) % 64 % 50

/-- Entry `u` of the `i`-th inverse table. -/
def bwdN (i u : ℕ) : ℕ := (bwdTbl i >>> (6 * u)) % 64 % 50

/-- The two tables of each copy are mutually inverse on `{0, …, 49}`. -/
def invCheck : Bool :=
  (List.range 6).all fun i => (List.range 50).all fun u =>
    (bwdN i (fwdN i u) == u) && (fwdN i (bwdN i u) == u)

theorem invCheck_eq : invCheck = true := by decide +kernel

/-- For `i < j`, no pair `{u, v}` is an edge of both the `i`-th and the `j`-th copy. -/
def disjCheck : Bool :=
  (List.range 6).all fun i => (List.range 6).all fun j => Nat.ble j i ||
    (List.range 50).all fun u => (List.range 50).all fun v =>
      !((robAdj (fwdN i u) (fwdN i v) || robAdj (fwdN i v) (fwdN i u)) &&
        (robAdj (fwdN j u) (fwdN j v) || robAdj (fwdN j v) (fwdN j u)))

theorem disjCheck_eq : disjCheck = true := by decide +kernel

theorem invCheck_spec {i u : ℕ} (hi : i < 6) (hu : u < 50) :
    bwdN i (fwdN i u) = u ∧ fwdN i (bwdN i u) = u := by
  have h := invCheck_eq
  unfold invCheck at h
  have h1 := List.all_eq_true.mp h i (List.mem_range.mpr hi)
  have h2 := List.all_eq_true.mp h1 u (List.mem_range.mpr hu)
  rw [Bool.and_eq_true] at h2
  exact ⟨eq_of_beq h2.1, eq_of_beq h2.2⟩

theorem disjCheck_spec {i j u v : ℕ} (hi : i < 6) (hj : j < 6) (hij : i < j)
    (hu : u < 50) (hv : v < 50) :
    ¬ ((robAdj (fwdN i u) (fwdN i v) = true ∨ robAdj (fwdN i v) (fwdN i u) = true) ∧
       (robAdj (fwdN j u) (fwdN j v) = true ∨ robAdj (fwdN j v) (fwdN j u) = true)) := by
  rintro ⟨hA, hB⟩
  have h := disjCheck_eq
  unfold disjCheck at h
  have h1 := List.all_eq_true.mp h i (List.mem_range.mpr hi)
  have h2 := List.all_eq_true.mp h1 j (List.mem_range.mpr hj)
  rw [Bool.or_eq_true] at h2
  rcases h2 with h3 | h3
  · have h6 := Nat.le_of_ble_eq_true h3
    omega
  · have h4 := List.all_eq_true.mp h3 u (List.mem_range.mpr hu)
    have h5 := List.all_eq_true.mp h4 v (List.mem_range.mpr hv)
    have hA' : (robAdj (fwdN i u) (fwdN i v) || robAdj (fwdN i v) (fwdN i u)) = true := by
      rcases hA with hA | hA <;> simp [hA]
    have hB' : (robAdj (fwdN j u) (fwdN j v) || robAdj (fwdN j v) (fwdN j u)) = true := by
      rcases hB with hB | hB <;> simp [hB]
    rw [hA', hB'] at h5
    exact absurd h5 (by decide)

/-- The `i`-th vertex map as a function on `Fin 50`. -/
def fwd (i : Fin 6) (u : Fin 50) : Fin 50 :=
  ⟨fwdN i.val u.val, by unfold fwdN; exact Nat.mod_lt _ (by decide)⟩

/-- The inverse of the `i`-th vertex map. -/
def bwd (i : Fin 6) (u : Fin 50) : Fin 50 :=
  ⟨bwdN i.val u.val, by unfold bwdN; exact Nat.mod_lt _ (by decide)⟩

/-- The `i`-th vertex map as a permutation of `Fin 50`. -/
def perm (i : Fin 6) : Fin 50 ≃ Fin 50 where
  toFun := fwd i
  invFun := bwd i
  left_inv u := Fin.ext (invCheck_spec i.isLt u.isLt).1
  right_inv u := Fin.ext (invCheck_spec i.isLt u.isLt).2

theorem perm_val (k : Fin 6) (w : Fin 50) : ((perm k) w).val = fwdN k.val w.val := rfl

theorem no_common_edge {i j : Fin 6} (hij : i ≠ j) (u v : Fin 50) :
    ¬ (hoffmanSingleton.Adj (perm i u) (perm i v) ∧
       hoffmanSingleton.Adj (perm j u) (perm j v)) := by
  rintro ⟨h1, h2⟩
  rw [hoffmanSingleton_adj_iff] at h1 h2
  simp only [perm_val] at h1 h2
  have hne : i.val ≠ j.val := fun h => hij (Fin.ext h)
  rcases Nat.lt_or_gt_of_ne hne with h | h
  · exact disjCheck_spec i.isLt j.isLt h u.isLt v.isLt ⟨h1.2, h2.2⟩
  · exact disjCheck_spec j.isLt i.isLt h u.isLt v.isLt ⟨h2.2, h1.2⟩

/-- **Six pairwise edge-disjoint Hoffman–Singleton graphs in `K₅₀`.**  There are six simple
graphs on the vertex set `Fin 50`, each isomorphic to the Hoffman–Singleton graph, such that
no two of them have an edge in common (`Disjoint` in the lattice of simple graphs). -/
theorem six_edge_disjoint_hoffmanSingleton :
    ∃ G : Fin 6 → SimpleGraph (Fin 50),
      (∀ i, Nonempty (G i ≃g hoffmanSingleton)) ∧
      ∀ i j, i ≠ j → Disjoint (G i) (G j) := by
  refine ⟨fun i => hoffmanSingleton.comap (perm i),
    fun i => ⟨SimpleGraph.Iso.comap (perm i) hoffmanSingleton⟩, ?_⟩
  intro i j hij
  rw [disjoint_iff_inf_le]
  intro u v h
  have h' := (SimpleGraph.inf_adj _ _ _ _).mp h
  exact (no_common_edge hij u v ⟨h'.1, h'.2⟩).elim

/-- **Six pairwise edge-disjoint Hoffman–Singleton (`srg(50, 7, 0, 1)`) graphs in `K₅₀`.**
There exist six simple graphs on `Fin 50` such that each satisfies Mathlib's
`SimpleGraph.IsSRGWith 50 7 0 1`, each is isomorphic to `hoffmanSingleton`, and no two share an
edge (`Disjoint`). -/
theorem six_edge_disjoint_srg_50_7_0_1 :
    ∃ G : Fin 6 → SimpleGraph (Fin 50),
      (∀ i, @SimpleGraph.IsSRGWith (Fin 50) _ (G i) (Classical.decRel _) 50 7 0 1) ∧
      (∀ i, Nonempty (G i ≃g hoffmanSingleton)) ∧
      ∀ i j, i ≠ j → Disjoint (G i) (G j) := by
  refine ⟨fun i => hoffmanSingleton.comap (perm i),
    fun i => isSRGWith_comap (perm i) hoffmanSingleton_isSRGWith,
    fun i => ⟨SimpleGraph.Iso.comap (perm i) hoffmanSingleton⟩, ?_⟩
  intro i j hij
  rw [disjoint_iff_inf_le]
  intro u v h
  have h' := (SimpleGraph.inf_adj _ _ _ _).mp h
  exact (no_common_edge hij u v ⟨h'.1, h'.2⟩).elim

end HoffmanSingletonPacking

#print axioms HoffmanSingletonPacking.six_edge_disjoint_hoffmanSingleton
#print axioms HoffmanSingletonPacking.six_edge_disjoint_srg_50_7_0_1
#print axioms HoffmanSingletonPacking.hoffmanSingleton_isSRGWith
#print axioms HoffmanSingletonPacking.srgCheck_eq
