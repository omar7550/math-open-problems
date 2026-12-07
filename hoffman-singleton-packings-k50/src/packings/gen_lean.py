#!/usr/bin/env python3
"""Generate lean/HoffmanSingletonPacking.lean from a verified 6-copy packing file.

For each copy G_i an explicit isomorphism iso_i : Robertson HoSi -> G_i is computed;
the Lean file stores fwd_i = iso_i^{-1} (vertex of K_50 -> Robertson vertex) and
bwd_i = iso_i as packed base-64 naturals, so that G_i = hoffmanSingleton.comap fwd_i.
usage: gen_lean.py <packing.sol> <out.lean>
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hs_common as hc


def main():
    fn, out = sys.argv[1], sys.argv[2]
    lines = [l for l in open(fn).read().splitlines() if l.strip() and not l.startswith("#")]
    k = int(lines[0])
    if k != 6:
        raise SystemExit("expected 6 copies")
    base = hc.robertson()
    fwds, bwds = [], []
    for c in range(k):
        nums = list(map(int, lines[1 + c].split()))
        adj = [set() for _ in range(50)]
        for i in range(175):
            u, v = nums[2 * i], nums[2 * i + 1]
            adj[u].add(v)
            adj[v].add(u)
        iso = hc.find_isomorphism(base, adj)
        if iso is None:
            raise SystemExit("no isomorphism for copy %d" % c)
        inv = [0] * 50
        for w in range(50):
            inv[iso[w]] = w
        for u in range(50):
            for v in range(50):
                if (v in adj[u]) != (inv[v] in base[inv[u]]):
                    raise SystemExit("isomorphism check failed")
        fwds.append(inv)
        bwds.append(iso)
    # exact re-check of pairwise disjointness through the tables
    for i in range(k):
        for j in range(i + 1, k):
            for u in range(50):
                for v in range(50):
                    if fwds[i][v] in base[fwds[i][u]] and fwds[j][v] in base[fwds[j][u]]:
                        raise SystemExit("copies %d %d share an edge" % (i, j))

    def pack(t):
        return sum(t[u] << (6 * u) for u in range(50))

    def tbl(name, ts):
        s = "def %s : ℕ → ℕ\n" % name
        for i in range(5):
            s += "  | %d => 0x%x\n" % (i, pack(ts[i]))
        s += "  | _ => 0x%x\n" % pack(ts[5])
        return s

    lean = r'''/-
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

/-- Packed vertex maps `K₅₀ → Robertson labels`, one per copy: entry `u` of table `i` is
`(fwdTbl i >>> (6 * u)) % 64`. -/
''' + tbl("fwdTbl", fwds) + r'''
/-- Packed inverse maps. -/
''' + tbl("bwdTbl", bwds) + r'''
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

end HoffmanSingletonPacking

#print axioms HoffmanSingletonPacking.six_edge_disjoint_hoffmanSingleton
#print axioms HoffmanSingletonPacking.srgCheck_eq
'''
    with open(out, "w") as f:
        f.write(lean)
    print("wrote", out)


if __name__ == "__main__":
    main()
