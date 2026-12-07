# Six edge-disjoint Hoffman–Singleton graphs in $K_{50}$ and symmetry constraints on 7-copy decompositions

## 1. Overview and prior work

The **Hoffman–Singleton graph** ($\mathrm{HoSi}$) is the unique 7-regular graph of girth 5 on 50 vertices—equivalently, the unique strongly regular graph with parameters $\mathrm{srg}(50, 7, 0, 1)$. It has 175 edges, while the complete graph $K_{50}$ has $\binom{50}{2} = 1{,}225 = 7 \times 175$ edges. A **packing** of $k$ copies of $\mathrm{HoSi}$ in $K_{50}$ is a collection of $k$ pairwise edge-disjoint subgraphs of $K_{50}$, each isomorphic to $\mathrm{HoSi}$; a packing of 7 copies is a **decomposition** of $K_{50}$. Whether $K_{50}$ decomposes into 7 copies of $\mathrm{HoSi}$—a problem posed by A. Rosa (2002) and listed on D. West's *Open Problems in Graph Theory* page—**remains open**.

| Question / target | Status |
|---|---|
| 6 pairwise edge-disjoint $\mathrm{HoSi}$ copies in $K_{50}$ | **Explicitly constructed and checked** (exact integer arithmetic for all 7 archived packing files; Lean 4.33.1 kernel proof for packing A); at least 14 pairwise non-isomorphic six-packings |
| 7-copy decomposition of $K_{50}$ | **Not found; remains open** |
| Unconditional impossibility proof for 7 copies | **Not obtained** |
| Symmetry and local-refitting exclusions for 7-copy decompositions | **Theorem A, Lemma B, Corollary C, and 84 delete-1 SAT refutations** (Sections 4–7) |

**Prior work.** Every published source we found, from 2003 to 2025, gives five as the largest known number of pairwise edge-disjoint copies (Šiagiová and Meszka 2003, and later papers). A conference abstract of M. Mačaj (SODO 2020) announces that there is no packing of 7 copies in which all graphs share a non-trivial automorphism, and a complete list of the largest packings sharing an automorphism group of order 7 or 25. The packings given here share an automorphism of order 7, so they lie in the class covered by that announcement. We therefore make no claim of priority for six copies. We found no paper, thesis or data set containing such packings; this repository provides explicit ones with a machine-checked certificate. Full citations, verbatim abstract quotes, and a source-by-source comparison appear in [`paper/prior_work.md`](prior_work.md).

**Summary of results on 7-copy decompositions.** Let $\mathrm{Aut}(D)$ denote the subgroup of $\mathrm{Sym}(50)$ consisting of vertex permutations that map every copy of a 7-copy decomposition $D$ onto a copy of $D$.

1. **Theorem A (Section 4).** No 7-copy decomposition of $K_{50}$ has a common automorphism of order 7. Proved by reducing to 21 quotient row-pattern equations $(*)$ and showing they have no solution with two separately written programs ([`src/decomp/z7pattern.c`](../src/decomp/z7pattern.c) and [`src/decomp/z7pattern_check.py`](../src/decomp/z7pattern_check.py)). As a statement this is covered by Mačaj's unpublished SODO 2020 announcement; our proof is separate and reproducible.
2. **Lemma B (Section 5.2).** For every 7-copy decomposition $D$, $\mathrm{Aut}(D)$ contains no element of order 2 and no element of order 3. Short hand proof from the fixed-point and fixed-edge data of $\mathrm{Aut}(\mathrm{HoSi})$ (all 252,000 automorphisms recomputed in [`src/decomp/aut_census.py`](../src/decomp/aut_census.py)). This was not found in the literature and does not follow from Mačaj's announcement.
3. **Corollary C (Section 5.3).** Unconditionally (using Theorem A, Lemma B, and the $\mathbb{Z}_5 \times \mathbb{Z}_5$ hand argument of Section 3.4), $|\mathrm{Aut}(D)| \in \{1, 5, 7, 25\}$, leaving exactly four non-trivial symmetry types (`T7`, `T5K`, `T5F`, `T5R`). In particular, $D_{14}$, $F_{21}$, $C_7 \times C_2$, $C_7 \times C_3$, and order-49 symmetries cannot occur. If Mačaj's unpublished SODO 2020 announcement (that the common-automorphism subgroup $K$ is trivial) is also assumed, then $|\mathrm{Aut}(D)| \in \{1, 5, 7\}$, eliminating $|\mathrm{Aut}(D)| = 25$ and type `T5K`, and leaving only `T7`, `T5F`, and `T5R`.
4. **Delete-1 SAT exclusion (Section 7).** No 7-copy decomposition shares five copies with any of our 14 six-packing representatives: all $14 \times 6 = 84$ "delete 1 copy, refit 2" instances are UNSATISFIABLE according to both `kissat` and `CaDiCaL` (without DRAT proof objects).

---

## 2. Explicit six-packings and the Lean 4 certificate

### 2.1 Coordinates and packing A

Label the 50 vertices of $K_{50}$ as $7r + x$ for a row $r \in \mathbb{Z}_7$ and coordinate $x \in \mathbb{Z}_7$, together with $49 = \infty$. Define the order-7 permutation
$$\alpha : (r, x) \mapsto (r, x + 1 \bmod 7), \qquad \alpha(\infty) = \infty,$$
which has cycle type $7^7 1^1$. Let $H_0$ be the Hoffman–Singleton graph relabelled from Robertson's pentagon–pentagram construction by [`src/packings/hs_common.py`](../src/packings/hs_common.py) so that $\alpha \in \mathrm{Aut}(H_0)$ and the neighbourhood of $\infty$ is row 0 (vertices $0, \dots, 6$). Running `hs_common.py` deterministically produces `hosi_z7.edges` (SHA-256 `a52d5bb703e0aeb789bd260da64be9858a34cb121a45eb727acf0b11b8f25d73`) and an order-6 normalising automorphism `zeta_z7.perm` (SHA-256 `04a8561c6ed1dd1d93bb0f37f764ac93fed49caa5f61a50b21e388524f5c3277`).

**Packing A** ([`packings/packing6_A.sol`](../packings/packing6_A.sol), certified in Lean) consists of the six copies $\beta^k(H_0)$ for $k = 0, \dots, 5$, where
$$\beta(r, x) = (s(r),\, 4x + t_r \bmod 7), \quad s = (1, 2, 3, 6, 0, 5, 4), \quad t = (0, 2, 1, 3, 4, 6, 4), \quad \beta(\infty) = \infty.$$
Explicitly, as a permutation of $\{0, \dots, 49\}$:
```text
beta = [7,11,8,12,9,13,10, 16,20,17,14,18,15,19, 22,26,23,27,24,21,25, 45,42,46,43,47,44,48,
        4,1,5,2,6,3,0, 41,38,35,39,36,40,37, 32,29,33,30,34,31,28, 49]
```

Checked properties of packing A:
- $\beta$ has order 6 and cycle type $6^7 3^2 1^2$, with $\beta \alpha \beta^{-1} = \alpha^4$. Thus $\langle \alpha, \beta \rangle$ has order 42: $\alpha$ is an automorphism of every copy, and $\beta$ permutes the six copies cyclically.
- The six copies cover $6 \times 175 = 1{,}050$ of the 1,225 edges of $K_{50}$.
- The 175 uncovered edges form a 7-regular leftover graph with two connected components of sizes 42 and 8; the 8-vertex component is $K_8$ on $\text{row } 5 \cup \{\infty\} = \{35, \dots, 41, 49\}$. The leftover graph contains 84 triangles and 357 four-cycles, so it is not isomorphic to $\mathrm{HoSi}$: **packing A does not extend to 7 copies**.

Seven explicit six-packing files are archived in [`packings/`](../packings/) (format documented in [`packings/FORMAT.md`](../packings/FORMAT.md)):

| File | Construction | Leftover $C_3$ / $C_4$ | Components | SHA-256 |
|---|---|---:|---|---|
| [`packings/packing6_A.sol`](../packings/packing6_A.sol) | Cyclic $\beta^k(H_0)$ | 84 / 357 | 42 + 8 ($K_8$) | `1d878e5c3d0b433c6b7aeded523214baab5a301fcf9eb4a4b6a343d8d572485e` |
| [`packings/packing6_B.sol`](../packings/packing6_B.sol) | Cyclic $\beta^k(H_0)$ | 56 / 567 | 42 + 8 ($K_8$) | `e76e0918f6b1564764991b963342b11c0cc16cfd148df374cf779eea82339099` |
| [`packings/packing6_C.sol`](../packings/packing6_C.sol) | Cyclic $\beta^k(H_0)$ | 98 / 651 | 42 + 8 ($K_8$) | `bc8efcf76f3f7c36cf401915af65da7081d15b5762372498ba2b2f97dde424a7` |
| [`packings/packing6_D.sol`](../packings/packing6_D.sol) | Cyclic $\beta^k(H_0)$ | 56 / 525 | 42 + 8 ($K_8$) | `56ffb06a5665ab865a4a64b307500276c09824c64ec2b210276cdf562f072d43` |
| [`packings/packing6_E.sol`](../packings/packing6_E.sol) | 3-chain + 3 extra | 21 / 168 | 50 (connected) | `079803598077a170cbe4be62dc55f31965bcad7bcdb34404398f7049a6ec0306` |
| [`packings/packing6_F.sol`](../packings/packing6_F.sol) | 3-chain + 3 extra | 63 / 126 | 50 (connected) | `9332a5f15b29f2f49474f7b094ad57dd32a4cecfe464e0c09961bad540220ac6` |
| [`packings/packing6_G.sol`](../packings/packing6_G.sol) | 3-chain + 3 extra | 105 / 336 | 42 + 8 ($K_8$) | `dd933bc94768c838847789332f2e883ac6b80c38cbbbebd7788d2f5802965b39` |

### 2.2 Exact verification and Lean 4 certificate

Every archived packing is checked in two independent ways:

1. **Exact integer arithmetic** ([`src/verify_packings.py`](../src/verify_packings.py) and [`src/packings/verify.py`](../src/packings/verify.py)): for every copy of every packing, we verify that it is a simple 7-regular graph on $\{0, \dots, 49\}$ with 175 edges, that its $50 \times 50$ integer adjacency matrix satisfies $A^2 + A - 6I = J$ (making it $\mathrm{srg}(50, 7, 0, 1)$, hence $\mathrm{HoSi}$ by uniqueness), that direct counts give $C_3 = 0$ and $C_4 = 0$, that an explicit graph isomorphism from Robertson's graph reproduces its exact edge set, and that the six copies are pairwise edge-disjoint with union of size 1,050.
2. **Lean 4 kernel certificate for packing A** ([`lean/HoffmanSingletonPacking.lean`](../lean/HoffmanSingletonPacking.lean), SHA-256 `27837e7e32967f07e2990d9f1df21c2724bf9fc57c7e9b108b3d3379b124cc7b`, built with Lean 4.33.1 and Mathlib). The file proves:

```lean
theorem six_edge_disjoint_srg_50_7_0_1 :
    ∃ G : Fin 6 → SimpleGraph (Fin 50),
      (∀ i, @SimpleGraph.IsSRGWith (Fin 50) _ (G i) (Classical.decRel _) 50 7 0 1) ∧
      (∀ i, Nonempty (G i ≃g hoffmanSingleton)) ∧
      ∀ i j, i ≠ j → Disjoint (G i) (G j)

theorem six_edge_disjoint_hoffmanSingleton :
    ∃ G : Fin 6 → SimpleGraph (Fin 50),
      (∀ i, Nonempty (G i ≃g hoffmanSingleton)) ∧
      ∀ i j, i ≠ j → Disjoint (G i) (G j)
```

In plain words, `six_edge_disjoint_srg_50_7_0_1` asserts that there exist six simple graphs on `Fin 50` such that each satisfies Mathlib's strongly regular graph predicate `SimpleGraph.IsSRGWith 50 7 0 1` (50 vertices, 7-regular, $\lambda = 0$ common neighbours for adjacent vertices, $\mu = 1$ common neighbour for distinct non-adjacent vertices), each is graph-isomorphic to Robertson's pentagon–pentagram model `hoffmanSingleton`, and no two distinct copies share an edge (`Disjoint` in the lattice of simple graphs). `six_edge_disjoint_hoffmanSingleton` is the same statement without the `IsSRGWith` conjunct.

- `hoffmanSingleton` is defined as `SimpleGraph.fromRel (fun u v => robAdj u.val v.val = true)`, where `robAdj` is Robertson's pentagon–pentagram adjacency. `srgCheck_eq` certifies by kernel evaluation (`decide +kernel`) that `robAdj` is irreflexive, symmetric, 7-regular with $\lambda = 0$ and $\mu = 1$ on $\{0, \dots, 49\}$, and `hoffmanSingleton_isSRGWith` lifts this to Mathlib's `SimpleGraph.IsSRGWith 50 7 0 1`.
- The six copies are `hoffmanSingleton.comap (perm i)` for six explicit permutations packed as base-64 integers (`fwdTbl`, `bwdTbl`). Decoding those tables in [`src/verify_packings.py`](../src/verify_packings.py) reproduces [`packings/packing6_A.sol`](../packings/packing6_A.sol) exactly.
- Build and external kernel check: `lake env lean` exited 0 with no warnings; `#print axioms` ([`lean/build.log`](../lean/build.log)) reports only the standard Lean axioms `[propext, Classical.choice, Quot.sound]` for `six_edge_disjoint_hoffmanSingleton`, `six_edge_disjoint_srg_50_7_0_1`, and `hoffmanSingleton_isSRGWith`, and no axioms for `srgCheck_eq`. `leanchecker` exited 0 with no output ([`lean/leanchecker.log`](../lean/leanchecker.log)). There is no `sorry`, `admit`, custom axiom, or compiler-trusting decision tactic (`native_decide`); all finite checks use `decide +kernel`.

---

## 3. Exhaustive search within the $\alpha$-invariant family

### 3.1 Normaliser reduction and cyclic chains

We search the family of $\mathrm{HoSi}$ copies invariant under the fixed order-7 automorphism $\alpha$. Because $|\mathrm{Aut}(\mathrm{HoSi})| = 252{,}000 = 2^5 \cdot 3^2 \cdot 5^3 \cdot 7$, the subgroups of order 7 are Sylow 7-subgroups and hence conjugate in $\mathrm{Aut}(\mathrm{HoSi})$. Every $\alpha$-invariant copy is therefore $g(H_0)$ for some $g$ in the normaliser $N$ of $\langle \alpha \rangle$ in $\mathrm{Sym}(50)$:
$$g = (s, t, m) : (r, x) \mapsto (s(r),\, m \cdot x + t_r \bmod 7), \quad g(\infty) = \infty,$$
where $s \in S_7$, $t \in \mathbb{Z}_7^7$, $m \in \mathbb{Z}_7^\times$, so $|N| = 7! \cdot 7^7 \cdot 6 = 24{,}903{,}940{,}320$. Moreover $N \cap \mathrm{Aut}(H_0) \supseteq \langle \alpha, \zeta \rangle$ has order 42 ($\zeta$ has multiplier 3, a primitive root modulo 7; checked by [`src/decomp/zeta_check.py`](../src/decomp/zeta_check.py) in [`out/zeta_check.log`](../out/zeta_check.log)). Thus every $\alpha$-invariant copy has a normalised representative with $m = 1$ and $t_0 = 0$ ($5040 \cdot 7^6 = 592{,}950{,}960$ normalised elements). Each copy is a set of 25 of the 175 $\alpha$-orbits on unordered pairs of vertices, so disjointness is a 175-bit mask test.

Using [`src/packings/z7fam.c`](../src/packings/z7fam.c):

1. **Copies disjoint from $H_0$ (`z7fam count`).** Depth-first enumeration of all normalised $g$ with $g(H_0) \cap H_0 = \emptyset$ yields exactly **$|D| = 10{,}211{,}442$** copies.
2. **All cyclic chains (`z7fam cyclic`).** For every $\beta \in N$ with $\beta(H_0) \cap H_0 = \emptyset$ (all $42 \times 10{,}211{,}442 = 428{,}880{,}564$ such elements), we compute the largest $L$ such that $\beta^k(H_0) \cap H_0 = \emptyset$ for $k = 1, \dots, L$. Then $H_0, \beta H_0, \dots, \beta^L H_0$ are pairwise edge-disjoint:

   | $L$ | Copies ($L + 1$) | Number of $\beta \in N$ |
   |---:|---:|---:|
   | 1 | 2 | 424,300,716 |
   | 2 | 3 | 4,571,196 |
   | 3 | 4 | 8,232 |
   | 4 | 5 | 84 |
   | 5 | **6** | **336** |
   | 6 | 7 | **0** |

3. **Classification of cyclic six-packings (`src/packings/classify.py`).** All 336 six-copy chains were rebuilt as explicit edge sets and re-checked in exact Python (336/336 verified). Grouping by invariants of the 7-regular leftover graph yields four classes:

   | Leftover $C_3$ / $C_4$ | Number of $\beta$ | Cycle types of $\beta$ | Archived file |
   |---:|---:|---|---|
   | 84 / 357 | 84 | $6^7 3^2 1^2$ | [`packings/packing6_A.sol`](../packings/packing6_A.sol) |
   | 56 / 567 | 84 | $6^7 1^8$ (12), $42 \cdot 7 \cdot 1$ (72) | [`packings/packing6_B.sol`](../packings/packing6_B.sol) |
   | 98 / 651 | 84 | $6^7 1^8$ (12), $42 \cdot 7 \cdot 1$ (72) | [`packings/packing6_C.sol`](../packings/packing6_C.sol) |
   | 56 / 525 | 84 | $6^7 3^2 1^2$ | [`packings/packing6_D.sol`](../packings/packing6_D.sol) |

   The counts include the $K_8$ component (56 triangles, 210 four-cycles). Distinct leftover invariants establish at least 4 pairwise non-isomorphic cyclic six-packings (we did not prove that each row is a single isomorphism class). In all four rows the leftover is $K_8$ plus a 7-regular graph on 42 vertices, so none extends to 7 copies. The $L = 6$ count of 0 establishes that no $\beta \in N$ generates 7 pairwise edge-disjoint copies $\beta^k(H_0)$ (a special case of Theorem A).

### 3.2 Extensions of 4-chains and 3-chains

4. **All 4-chains (`z7fam extend 3`).** Up to right multiplication of $\beta$ by powers of $\alpha$ (which leaves the chain unchanged), there are **1,236** distinct 4-chains $H_0, \beta H_0, \beta^2 H_0, \beta^3 H_0$. For each, every copy in the $\alpha$-invariant family disjoint from all four was enumerated and the largest pairwise disjoint subset computed: **1,044** admit no further copy, **144** reach 5 copies, **48** reach 6 copies (precisely the $336 / 7 = 48$ cyclic six-chains), and **0** reach 7 copies.
5. **All 3-chains (`z7fam extend 2`).** For all **654,264** distinct 3-chains $H_0, \beta H_0, \beta^2 H_0$, every compatible copy of the family was listed (at least 6 exist for every chain) and the largest pairwise disjoint set computed exhaustively:

   | Best total | Number of 3-chains |
   |---|---:|
   | 4 copies | 29,784 |
   | 5 copies | 624,144 |
   | 6 copies | 336 |
   | 7 copies | **0** |

   Of the 336 six-copy cases, 48 are the cyclic six-chains above and 288 are non-chains. [`src/packings/classify_ext.py`](../src/packings/classify_ext.py) rebuilt all 288 as explicit edge sets and verified pairwise disjointness (288/288); they represent **144** distinct six-packings containing $H_0$, partitioning into **14 classes** by leftover invariants ([`out/z7_extend2_classes.txt`](../out/z7_extend2_classes.txt)):

   | Leftover $C_3$ / $C_4$ | Leftover components | Lines in extension output | Archived file / class tag |
   |---:|---|---:|---|
   | 21 / 168 | 50 (connected) | 24 | [`packings/packing6_E.sol`](../packings/packing6_E.sol) (`P00`) |
   | 21 / 210 | 50 (connected) | 24 | `P01` |
   | 35 / 147 | 50 (connected) | 24 | `P02` |
   | 42 / 168 | 50 (connected) | 24 | `P03` |
   | 42 / 189 | 50 (connected) | 24 | `P04` |
   | 42 / 210 | 50 (connected) | 24 | `P05` |
   | 56 / 525 | 42 + 8 ($K_8$) | 12 | [`packings/packing6_D.sol`](../packings/packing6_D.sol) (`P06`, cyclic) |
   | 56 / 567 | 42 + 8 ($K_8$) | 12 | [`packings/packing6_B.sol`](../packings/packing6_B.sol) (`P07`, cyclic) |
   | 63 / 126 | 50 (connected) | 24 | [`packings/packing6_F.sol`](../packings/packing6_F.sol) (`P08`) |
   | 77 / 168 | 50 (connected) | 24 | `P09` |
   | 84 / 231 | 50 (connected) | 24 | `P10` |
   | 84 / 357 | 42 + 8 ($K_8$) | 12 | [`packings/packing6_A.sol`](../packings/packing6_A.sol) (`P11`, cyclic) |
   | 98 / 651 | 42 + 8 ($K_8$) | 12 | [`packings/packing6_C.sol`](../packings/packing6_C.sol) (`P12`, cyclic) |
   | 105 / 336 | 42 + 8 ($K_8$) | 24 | [`packings/packing6_G.sol`](../packings/packing6_G.sol) (`P13`) |

   Hence **at least 14 pairwise non-isomorphic six-packings** exist—9 with a connected leftover graph and 10 not generated by a single $\beta$. Every leftover contains triangles, so none extends to 7 copies. This enumeration covers only six-packings containing a 3-chain; it is not a complete classification of all six-packings with a common order-7 automorphism.

### 3.3 Simulated annealing and expectation heuristic

Short simulated annealing runs over vertex permutations ([`src/packings/hs_anneal.c`](../src/packings/hs_anneal.c), energy = number of pairs of copies sharing an edge, summed over edges) gave no additional packings:

| Setting | Iterations per run | Best energy |
|---|---|---|
| Unrestricted, 3 copies | — | 0 |
| Unrestricted, 4 copies | — | 0 |
| Unrestricted, 5 copies | $6 \cdot 10^7$ (1 run) | 16 shared edges |
| Unrestricted, 6 copies | $6 \cdot 10^7$ (1 run) | 62 shared edges |
| 5 copies permuted regularly by order-5 ($5^{10}$) | $4 \cdot 10^7$ ($2 \times 2$ runs) | 3 conflicting edge-orbits |
| 6 copies permuted regularly by order-6 ($6^8 1^2$) | $4 \cdot 10^7$ ($2 \times 2$ runs) | 9.5 conflicting edge-orbits |

Inside the $\alpha$-invariant family (`z7fam anneal`), 5 copies were found immediately, while 6 copies never reached energy 0 in two runs (best 2 shared pair-orbits). Since annealing missed the six-packings found exhaustively above, these energies provide no evidence against existence.

As a heuristic only, treating each $\mathrm{HoSi}$ copy as a random 175-edge subset of $K_{50}$ gives an expected count of roughly $10^{80}$ ordered six-packings, but roughly $10^{-77}$ ordered 7-decompositions; any 7-decomposition, if one exists, requires algebraic structure, though this expectation is not evidence in either direction.

### 3.4 Hand bound for $\mathbb{Z}_5 \times \mathbb{Z}_5$ with two regular orbits

*Hand argument (not machine-checked; consistent with the Šiagiová–Meszka setting and Wilsch's 2025 thesis, see [`paper/prior_work.md`](prior_work.md)):* Suppose all copies in a packing are invariant under a group $G \cong \mathbb{Z}_5 \times \mathbb{Z}_5$ acting on the 50 vertices with two regular orbits $P$ and $Q$ of size 25. Each copy induces on $P$ a Cayley graph of $\mathbb{Z}_5^2$ with symmetric connection set $S = -S \subseteq \mathbb{Z}_5^2 \setminus \{0\}$. Two distinct inverse pairs $\pm s, \pm t \in S$ produce the 4-cycle $(0, s, s+t, t)$, forbidden in $\mathrm{HoSi}$, so $|S| \le 2$; if $|S| = 0$ then the same holds on $Q$ (each copy is 7-regular and $P$–$Q$ edges would have degree 7, leaving $Q$ empty as well and making the copy bipartite, impossible since $\mathrm{HoSi}$ contains 5-cycles). Thus $|S| = 2$, so every vertex in $P$ has 2 neighbours in $P$ and $7 - 2 = 5$ neighbours in $Q$. Consequently every copy uses exactly 5 of the 25 $G$-orbits of $P$–$Q$ edges, so at most $25 / 5 = 5$ pairwise edge-disjoint copies can be packed, and after 5 copies the leftover graph has no $P$–$Q$ edges and is disconnected.

---

## 4. Theorem A: no 7-copy decomposition has a common automorphism of order 7

**Theorem A.** *Let $\alpha \in \mathrm{Sym}(50)$ be a permutation of order 7. There is no decomposition of $K_{50}$ into seven Hoffman–Singleton graphs all of which have $\alpha$ as an automorphism.*

**Proof (computer-assisted).**

1. By the complete census of $\mathrm{Aut}(\mathrm{HoSi})$ (Section 5.1), every element of order 7 in $\mathrm{Aut}(\mathrm{HoSi})$ has cycle type $7^7 1^1$, so after relabelling we may take $\alpha : (r, x) \mapsto (r, x + 1 \bmod 7)$, $\alpha(\infty) = \infty$, in the coordinates of Section 2.1.
2. Since $|\mathrm{Aut}(\mathrm{HoSi})| = 252{,}000 = 2^5 \cdot 3^2 \cdot 5^3 \cdot 7$, the subgroups of order 7 are Sylow 7-subgroups and are conjugate in $\mathrm{Aut}(\mathrm{HoSi})$. If $\varphi(H_0) = H$ and $\alpha \in \mathrm{Aut}(H)$, then $\langle \varphi^{-1}\alpha\varphi \rangle = \tau \langle \alpha \rangle \tau^{-1}$ for some $\tau \in \mathrm{Aut}(H_0)$, so $g = \varphi \tau$ maps $H_0$ to $H$ and lies in the normaliser $N$ of $\langle \alpha \rangle$ in $\mathrm{Sym}(50)$, of the form $g : (r, x) \mapsto (s(r),\, m \cdot x + t_r \bmod 7)$, $g(\infty) = \infty$. Because $\zeta \in \mathrm{Aut}(H_0) \cap N$ has multiplier 3 (a primitive root mod 7; checked by [`src/decomp/zeta_check.py`](../src/decomp/zeta_check.py), output [`out/zeta_check.log`](../out/zeta_check.log)), we may assume $m = 1$ (note that the row-pair counts below do not even depend on $m$).
3. The action of $\alpha$ partitions the 1,225 unordered pairs of vertices into 175 orbits of size 7: 7 orbits of type $(\infty, \text{row } r)$, 21 within-row orbits $(\text{row } r, \pm d)$ for $d \in \{1, 2, 3\}$, and 7 between-row orbits for each of the 21 unordered pairs of distinct rows $\{u, v\}$. Each $\alpha$-invariant copy uses 25 orbits. Let $M_0[a][b]$ be the number of pair-orbits of $H_0$ between rows $a$ and $b$:
   ```text
   M0 = 0 1 1 1 1 1 1    row 0 = neighbours of inf
        1 0 3 1 1 0 1
        1 3 0 1 1 0 1
        1 1 1 0 0 2 0    rows 3, 4, 6 carry the heptagons (differences 2, 1, 3)
        1 1 1 0 0 2 0
        1 0 0 2 2 0 2
        1 1 1 0 0 2 0
   ```
   The copy $g(H_0)$ uses exactly $M_0[s^{-1}(u)][s^{-1}(v)]$ pair-orbits between rows $u \ne v$ (since the shifts $t_r$ and multiplier $m$ permute the 7 differences bijectively) and contains the unique $(\infty, \text{row})$ orbit $(\infty, \text{row } s(0))$.
4. In a 7-copy decomposition every pair-orbit lies in exactly one copy. Hence the seven copies have seven distinct $\infty$-rows (index copy $i$ so that $s_i(0) = i$), and for every pair of distinct rows $\{u, v\}$:
   $$\sum_{i=0}^{6} M_0[s_i^{-1}(u)][s_i^{-1}(v)] = 7. \tag{$*$}$$
   Applying $g_0^{-1} \in N$ to the entire decomposition normalises copy 0 to $H_0$ ($s_0 = \mathrm{id}$).
5. The system $(*)$ has **no solution** $(s_1, \dots, s_6)$. This is a finite search over row permutations only; vertex shifts $t_r$ do not enter.

**Independent verification of Step 5.** Both programs compute $M_0$ directly from `hosi_z7.edges`:

- [`src/decomp/z7pattern.c`](../src/decomp/z7pattern.c) (depth-first search; output [`out/z7pattern.log`](../out/z7pattern.log)): generates 360 candidates $s_i$ per copy $i \in \{1, \dots, 6\}$ with $s_i(0) = i$ and $s_i(1) < s_i(2)$ (valid because swapping rows 1 and 2 of $H_0$ leaves $M_0$ and the heptagon rows unchanged, checked at runtime), prunes by valid partial-sum upper and lower bounds (each future copy $j > i$ contributes 1 to a row pair containing $j$ and at most $\max M_0 = 3$ otherwise), and enforces that the heptagon rows of the seven copies are distinct for each difference $d \in \{1, 2, 3\}$. Nodes per level: `1, 213, 26166, 1369220, 4869224, 24704, 0`; **0 solutions**. Six copies pass (24,704 partial assignments), consistent with the six-packings of Section 3.
- [`src/decomp/z7pattern_check.py`](../src/decomp/z7pattern_check.py) (separately written NumPy meet-in-the-middle check; output [`out/z7pattern_check.log`](../out/z7pattern_check.log)): no lower-bound pruning and **no heptagon conditions** (so it also does not depend on reducing to $m = 1$). It verifies over all 5,040 row permutations that swapping rows 1 and 2 of $H_0$ changes 0 contributions, then enumerates all **33,710,256** admissible triples $(s_1, s_2, s_3)$ and all **33,044,544** admissible triples $(s_4, s_5, s_6)$, finding **0** complementary pairs. Thus the 21 equations $(*)$ alone are inconsistent.

Theorem A is a symmetry-restricted statement, not an impossibility proof for the full problem. As noted in Section 1, the statement is covered by M. Mačaj's unpublished SODO 2020 announcement.

---

## 5. Automorphism group of a 7-copy decomposition

### 5.1 Complete census of $\mathrm{Aut}(\mathrm{HoSi})$

[`src/decomp/aut_census.py`](../src/decomp/aut_census.py) generates all **252,000** automorphisms of $H_0$ as the closure of three verified generators and tabulates for each element $g$: order, cycle type, number of fixed points $f = |\mathrm{Fix}(g)|$, $a_1(g) = |\{v : g(v) \sim v\}|$, and for prime-order elements the subgraph induced on $\mathrm{Fix}(g)$ ([`out/aut_census.log`](../out/aut_census.log)):

| Order | Cycle type | Count | Fixed points | Edges inside $\mathrm{Fix}(g)$ | $a_1(g)$ |
|---:|---|---:|---:|---|---:|
| 2 | $1^6 2^{22}$ | 1,050 | 6 | 5 (star $K_{1,5}$) | 12 |
| 2 | $1^{10} 2^{20}$ | 525 | 10 | 15 (3-regular: Petersen) | 0 |
| 3 | $1^5 3^{15}$ | 3,500 | 5 | 4 (star $K_{1,4}$) | 0 |
| 5 | $1^5 5^9$ | 5,040 | 5 | 5 (pentagon $C_5$) | 10 |
| 5 | $5^{10}$ | 10,080 | 0 | — | 0 (and $a_1(g^2) = 0$) |
| 5 | $5^{10}$ | 504 | 0 | — | 25 (and $a_1(g^2) = 25$) |
| 7 | $1^1 7^7$ | 36,000 | 1 | 0 | 7 |

The element orders occurring in $\mathrm{Aut}(\mathrm{HoSi})$ are $1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 20$ (in particular, **no element of order 25**). As an independent sanity check on the prime-order rows, the eigenvalue character equations $f = 1 + \chi_2 + \chi_{-3}$ and $a_1 = 7 + 2\chi_2 - 3\chi_{-3}$ give integer characters with $\chi \equiv \dim \pmod p$ and non-negative multiplicities for every row, and every vertex of each fixed subgraph has degree $\equiv 7 \pmod p$.

[`src/decomp/order5.py`](../src/decomp/order5.py) classifies the **3,906** subgroups of order 5 in $\mathrm{Aut}(\mathrm{HoSi})$ into exactly **three conjugacy classes** ([`out/order5.log`](../out/order5.log)):
- 1,260 subgroups with 5 fixed points, $a_1(g) = a_1(g^2) = 10$ (normaliser order 200);
- 126 fixed-point-free subgroups with $a_1(g) = a_1(g^2) = 25$ (normaliser order 2,000);
- 2,520 fixed-point-free subgroups with $a_1(g) = a_1(g^2) = 0$ (normaliser order 100).

### 5.2 Lemma B (hand proof)

**Lemma B.** *Let $D$ be a 7-copy decomposition of $K_{50}$ and let $g \in \mathrm{Aut}(D)$. Then $g$ cannot have order 2 or order 3.*

**Proof.** Any edge of $K_{50}$ fixed setwise by $g$ must lie in a copy of $D$ fixed by $g$, and $g$ restricts to an automorphism of every copy it fixes.

- **Order 2 is impossible.** Since 7 is odd, an involution $g \in \mathrm{Aut}(D)$ fixes an odd number $c \ge 1$ of copies, so $g$ is an involution in $\mathrm{Aut}(\mathrm{HoSi})$ and has one of the two cycle types in Section 5.1.
  - If $g$ has type $1^6 2^{22}$: the $\binom{6}{2} = 15$ edges inside $\mathrm{Fix}(g)$ are fixed by $g$, and each fixed copy contains 5 of them, giving $5c = 15$, hence $c = 3$. On the other hand, the 22 edges $\{v, g(v)\}$ are fixed by $g$, and each fixed copy contains $a_1(g)/2 = 6$ of them, giving $6c = 22$, a contradiction.
  - If $g$ has type $1^{10} 2^{20}$: the $\binom{10}{2} = 45$ edges inside $\mathrm{Fix}(g)$ give $15c = 45$, so $c = 3$. On the other hand, the 20 edges $\{v, g(v)\}$ are fixed by $g$, whereas each fixed copy contains $a_1(g)/2 = 0$ of them, giving $0 \cdot c = 20$, a contradiction.
- **Order 3 is impossible.** Since $7 \equiv 1 \pmod 3$, an element $g$ of order 3 fixes $c \in \{1, 4, 7\}$ copies, so $g$ has type $1^5 3^{15}$. The $\binom{5}{2} = 10$ edges inside $\mathrm{Fix}(g)$ are fixed by $g$, and each fixed copy contains 4 of them, giving $4c = 10$, a contradiction. $\square$

Applying the same fixed-edge counting to elements of order 7 and order 5 gives:
- **Order 7.** If $g$ fixes every copy it is a common automorphism of order 7, excluded by Theorem A. Otherwise $g$ permutes the 7 copies cyclically; then no edge of $K_{50}$ is fixed, so $g$ has at most one fixed vertex, forcing cycle type $7^7 1^1$.
- **Order 5, fixing every copy.** If $g$ had 5 fixed points, the 10 edges inside $\mathrm{Fix}(g)$ would have to supply 5 edges to each of 7 copies ($35 > 10$), impossible. Thus $g$ is fixed-point-free (type $5^{10}$). The 20 pair-orbits inside the ten 5-cycles of $g$ are covered 10 at a time by copies in which $g$ has $a_1 = 25$ and not at all by copies with $a_1 = 0$, so exactly **2** copies have $a_1 = 25$ and **5** copies have $a_1 = 0$.
- **Order 5, not fixing every copy.** Then $g$ fixes 2 copies and permutes the remaining 5 cyclically. Both fixed-point counts $f = 0$ and $f = 5$ pass the edge counts (for $f = 5$, the two fixed copies carry a pentagon and the complementary pentagram on $\mathrm{Fix}(g)$).

### 5.3 Corollary C: possible symmetry types of a decomposition

**Corollary C.** *For every 7-copy decomposition $D$ of $K_{50}$:*
1. *(Unconditional, using Theorem A, Lemma B, and Section 3.4):* $|\mathrm{Aut}(D)| \in \{1, 5, 7, 25\}$, and any non-trivial symmetry of $D$ belongs to one of exactly four types (`T7`, `T5K`, `T5F`, `T5R`).
2. *(Conditional on M. Mačaj's unpublished SODO 2020 announcement that $K = 1$):* $|\mathrm{Aut}(D)| \in \{1, 5, 7\}$, eliminating $|\mathrm{Aut}(D)| = 25$ and `T5K`, and leaving only the three cyclic types `T7`, `T5F`, and `T5R`.

**Proof.** Let $p$ be a prime dividing $|\mathrm{Aut}(D)|$. By Lemma B, $p \notin \{2, 3\}$. If $p > 7$, an element of order $p$ cannot have a $p$-cycle on the 7 copies, so it fixes all 7 copies and lies in $\mathrm{Aut}(H_0)$, whose order is $2^5 \cdot 3^2 \cdot 5^3 \cdot 7$, impossible. Hence $|\mathrm{Aut}(D)| = 5^a \cdot 7^b$.

Let $K \trianglelefteq \mathrm{Aut}(D)$ be the subgroup fixing every copy. By Theorem A, $7 \nmid |K|$, so $K$ is a 5-group. Every non-identity element of $K$ is fixed-point-free (Section 5.2), so $|K|$ divides 50, giving $|K| \in \{1, 5, 25\}$. Since $\mathrm{Aut}(\mathrm{HoSi})$ has no element of order 25, $|K| = 25$ would force $K \cong \mathbb{Z}_5 \times \mathbb{Z}_5$ acting with two regular orbits of size 25, which allows at most 5 copies (Section 3.4). Therefore $|K| \in \{1, 5\}$.

The quotient $\mathrm{Aut}(D)/K$ embeds into $\mathrm{Sym}(7)$, which has no subgroup of order 25 or 35 (a group of order 35 is cyclic, and a 5-cycle plus a disjoint 7-cycle needs 12 points), so $|\mathrm{Aut}(D)/K| \in \{1, 5, 7\}$. If $|\mathrm{Aut}(D)| = 35$, the group would be cyclic, generated by a fixed-point-free element of order 5 commuting with an element of order 7 with a unique fixed vertex; the former would have to fix that unique vertex, a contradiction. Hence $|\mathrm{Aut}(D)| \in \{1, 5, 7, 25\}$. When $|\mathrm{Aut}(D)| = 25$, an element of order 25 would fix at least two copies (impossible as $\mathrm{Aut}(\mathrm{HoSi})$ has no element of order 25), so $\mathrm{Aut}(D) \cong \mathbb{Z}_5 \times \mathbb{Z}_5$ containing a `T5K` element. In particular, $D_{14}$, $F_{21}$, $C_7 \times C_2$, $C_7 \times C_3$, and subgroups of order 49 cannot occur.

If Mačaj's unpublished SODO 2020 result ($K = 1$) is assumed, then $\mathrm{Aut}(D)$ embeds in $\mathrm{Sym}(7)$ with $|\mathrm{Aut}(D)| = 5^a \cdot 7^b$, forcing $|\mathrm{Aut}(D)| \in \{1, 5, 7\}$ and removing `T5K` and $|\mathrm{Aut}(D)| = 25$. $\square$

| Type | Symmetry | SAT instance(s) | Status |
|---|---|---|---|
| `T7` | $\sigma$ of order 7, cycle type $7^7 1^1$, permuting the 7 copies cyclically ($\mathrm{Aut}(D) = \langle \sigma \rangle$) | `p1_plain` | Open (SAT undecided) |
| `T5K` | $g$ of order 5, cycle type $5^{10}$, automorphism of all 7 copies (2 with $a_1 = 25$, 5 with $a_1 = 0$) | `o5_common_c1_f0_a25` | Announced excluded by Mačaj (unpublished); our SAT run undecided |
| `T5F` | $g$ of order 5 with 5 fixed points, fixing 2 copies, 5-cycle on the other 5 | `o5_rot_c0_f5_a10` | Open (SAT undecided) |
| `T5R` | $g$ of order 5, cycle type $5^{10}$, fixing 2 copies, 5-cycle on the other 5 | `o5_rot_c1_f0_a25`, `o5_rot_c2_f0_a0` | Open (SAT undecided) |

---

## 6. SAT and annealing experiments on the remaining symmetry types

### 6.1 SAT formulation and results

[`src/decomp/mkcnf.py`](../src/decomp/mkcnf.py) encodes the problem of colouring the edges of a host graph with `ncol` colours so that every colour class is 7-regular (via unary counters, exact degree 7) with no triangle and no 4-cycle (one clause per triangle or 4-cycle of the host), invariant under a symmetry group given by generators acting on vertices and colours (variables correspond to group orbits on $(\text{colour}, \text{edge})$ pairs). Any 7-regular graph on 50 vertices with no $C_3$ or $C_4$ is $\mathrm{HoSi}$. The optional `"mu": true` flag adds the implied clauses asserting that any two vertices are adjacent or share a common neighbour. Instances are generated by [`src/decomp/prongs.py`](../src/decomp/prongs.py) and tested with `kissat` (4.0.4) and `CaDiCaL` (3.1.0).

For the order-5 types, copy $A = H_0$ is fixed without loss of generality (one instance per conjugacy class of order-5 subgroups of $\mathrm{Aut}(H_0)$); for `T7`, translations normalise the neighbours of $\infty$ in copy 0 to $(r, 0)$.

| Instance | Type | Primary variables | Clauses | Verdict |
|---|---|---:|---:|---|
| `p1_plain` | `T7` (175 seven-way choices) | 1,225 | 784,407 | **Undecided** (`kissat` and `CaDiCaL`, timed out) |
| `o5_common_c1_f0_a25` | `T5K` | 1,260 | 529,360 | **Undecided** (`kissat`, timed out) |
| `o5_rot_c0_f5_a10` | `T5F` | 1,264 | 531,575 | **Undecided** (`kissat`, timed out) |
| `o5_rot_c1_f0_a25` | `T5R`, copy $A$ of kind $a_1 = 25$ | 1,260 | 529,975 | **Undecided** (`kissat`, timed out) |
| `o5_rot_c2_f0_a0` | `T5R`, copy $A$ of kind $a_1 = 0$ | 1,260 | 529,305 | **Undecided** (`kissat`, timed out) |
| `p1_d14` | `T7` + involution (sanity) | 631 | 388,897 | UNSAT (`kissat` and `CaDiCaL`) |
| `p1_f21` | `T7` + order 3 (sanity) | 415 | 259,832 | UNSAT (`kissat` and `CaDiCaL`) |
| `ctl2` | Control: union of 2 known copies, 2 colours | 700 | 40,126 | SAT (`kissat`), decoded and verified |
| `ctl3` | Control: union of 3 known copies, 3 colours | 1,575 | 148,788 | **UNKNOWN** (timed out) |
| `ctl3mu` | Same with `mu` clauses | 1,575 | 215,463 | SAT (`kissat`), decoded and verified (planted triple) |

The two sanity instances (`p1_d14`, `p1_f21`) agree with Lemma B. The controls calibrate the limit of the plain SAT encoding: recovering a planted 3-copy decomposition of a 21-regular host already requires the `mu` clauses and substantial search. The five undecided runs therefore say nothing about existence. No DRAT proofs were produced; UNSAT verdicts rest on the two solvers.

### 6.2 Simulated annealing for type `T7`

| Formulation | Runs and schedule | Best energy |
|---|---|---|
| 175 residues in $\mathbb{Z}_7$ (one edge per $\sigma$-orbit); energy $= 3\sum(\deg - 7)^2 + \#C_3 + \#C_4$ ([`src/decomp/z7assign_anneal.c`](../src/decomp/z7assign_anneal.c)) | $4 \times 3 \cdot 10^9$ moves, $T : 1.2 \to 0.12$ | 104 (all degrees 7, e.g. $24\, C_3 + 81\, C_4$) |
| Same, penalty weight 2 | $4 \times 3 \cdot 10^9$ moves, $T : 0.8 \to 0.08$ | 91 (all degrees 7, e.g. $24\, C_3 + 68\, C_4$) |
| Fixed $\mathrm{HoSi}$, relabelled by a vertex permutation; energy = shared edges among $\sigma^k(H)$ ([`src/packings/hs_anneal.c`](../src/packings/hs_anneal.c) with `1 7 7x7,1x1`) | $1 \times 2 \cdot 10^9$ swaps, $T : 1.0 \to 0.05$ | 105 (15 pairs of edges of $H$ in a common $\sigma$-orbit) |

An expected-count estimate—$50!/252{,}000 \approx 10^{59.1}$ labelled copies treated as random 175-sets, multiplied by the probability $7^{175}/\binom{1225}{175} \approx 10^{-68.8}$ of hitting each $\sigma$-orbit once—gives roughly $10^{-9.7}$ expected solutions of type `T7`. Thus a `T7` solution, if it exists, would not be found by unguided annealing, and these energies are not evidence against existence.

---

## 7. Local re-decomposition around the 14 six-packing representatives

From [`out/z7_extend2_classes.txt`](../out/z7_extend2_classes.txt), we rebuilt one verified six-packing representative (`P00`–`P13`) for each of the 14 leftover classes of Section 3.2 using [`src/packings/mk_general.py`](../src/packings/mk_general.py) (rebuilding script in [`src/decomp/MANIFEST.md`](../src/decomp/MANIFEST.md); verification log in [`out/packs_build.log`](../out/packs_build.log), where `P00` is the class of `packing6_E.sol` and `P08` is the class of `packing6_F.sol`).

- **Delete 1 copy, refit 2 (exhaustive for all 14 representatives).** Deleting any 1 of the 6 copies leaves a 14-regular complement of 5 copies (350 edges, 700 SAT variables, no symmetry assumed). All $14 \times 6 = \mathbf{84}$ instances are **UNSATISFIABLE** with both `kissat` ([`out/lns2_summary.txt`](../out/lns2_summary.txt)) and `CaDiCaL` ([`out/lns2_summary_cadical.txt`](../out/lns2_summary_cadical.txt)). Hence no 7-copy decomposition of $K_{50}$ contains five of the six copies of any of these 14 six-packing representatives. No DRAT proof objects were produced; the conclusion rests on agreement of the two independent solvers and applies to these 14 representatives, not to all six-packings.
- **Delete 2 copies, refit 3.** Deleting 2 copies leaves a 21-regular host (525 edges, 1,575 variables, with `mu` clauses). Five of the 15 instances for `P00` timed out UNKNOWN; no conclusion was obtained, in line with the `ctl3mu` calibration of Section 6.1.
- **Single-colour subgraph enumeration** ([`src/decomp/enum_copies.py`](../src/decomp/enum_copies.py)): on the 14-regular control host it enumerates all $\mathrm{HoSi}$ subgraphs (finding exactly the 2 planted copies), but on the 21-regular control host it timed out without finding a copy.

---

## 8. Spectral observations (no obstruction found)

We also checked whether elementary spectral or triangle-counting identities obstruct a 7-copy decomposition; none was found:

- The orthogonal projection onto the $(-3)$-eigenspace of a copy $A_i$ is $Q_i = \frac{1}{5}(2I - A_i) + \frac{1}{50}J$ (satisfying $Q_i \mathbf{1} = 0$, $Q_i = 0$ on the 2-eigenspace, $Q_i = I$ on the $(-3)$-eigenspace, $\mathrm{tr}(Q_i) = 21$).
- The identity $\sum_{i=0}^{6} Q_i = 3(I - \frac{1}{50}J)$ is algebraically equivalent to $\sum_{i=0}^{6} A_i = J - I$ and holds automatically (ranks match: $7 \cdot 21 = 3 \cdot 49$).
- The eigenspace-intersection argument that rules out three Petersen graphs in $K_{10}$ does not transfer: two copies share a 2-eigenspace of dimension $\ge 7$, on which the remaining five adjacency matrices must sum to $-5I$, which five operators with spectrum $\{2, -3\}$ can achieve. Indeed, seven rank-21 projections in $\mathbb{R}^{49}$ can sum to $3I$ (take seven blocks of dimension 7 indexed by the lines of the Fano plane), so linear algebra alone gives no contradiction.
- Squaring $A_i^2 = 6I + J - A_i$ yields $\sum_{i \ne j} A_i A_j = 42(J - I)$, also automatic: any two vertices joined by an edge of colour $c$ have exactly one monochromatic 2-path in each of the other 6 colours. Consequently every triangle of $K_{50}$ is either rainbow (12,250 triangles) or has exactly two edges of one colour (7,350 triangles).
- For type `T7`, the condition of using one edge per $\sigma$-orbit is equivalent to the compression of $A_0$ to each of the six non-trivial isotypic components of $\sigma$ equalling $-\frac{1}{7}I$. No contradiction was found.
- Not examined: Terwilliger-algebra / three-point conditions, or lattice and integrality obstructions.

---

## 9. What remains open

1. **Existence of a 7-copy decomposition of $K_{50}$** remains completely open.
2. **Remaining symmetry types.** Types `T7`, `T5F`, and `T5R` are undecided. Type `T5K` is announced excluded by Mačaj (unpublished) and was not independently decided here; deciding `T7`, `T5F`, and `T5R` would, together with Mačaj's announcement (or an independent check of `T5K`), prove that every 7-copy decomposition is asymmetric. The quotient method of Section 4 transfers naturally to `T5K` (quotient by $g$ of type $5^{10}$: 10 rows, 245 pair-orbits; roughly $1.4 \cdot 10^{12}$ copies of the $a_1 = 0$ kind). For `T7` no small relaxation was found (a direct labelling search has roughly $> 10^{20}$ nodes by hand estimate).
3. **Complete classification of $\alpha$-invariant six-packings.** Only six-packings containing a 3-chain were enumerated in Section 3.2; a full search for 5-cliques in the disjointness graph on $|D| = 10{,}211{,}442$ copies (rough estimate $10^{11}$–$10^{12}$ node visits) was not run.
4. **Larger delete-1 SAT sweeps.** The delete-1 test of Section 7 was applied to 84 five-packings only; `z7fam` can generate hundreds of thousands of $\alpha$-invariant five-packings that were not tested.

---

## 10. Status and reproducibility

This work is **computer-assisted** and has **not been peer reviewed**:
- **Packing A** ([`packings/packing6_A.sol`](../packings/packing6_A.sol)) is **certified in Lean 4.33.1** ([`lean/HoffmanSingletonPacking.lean`](../lean/HoffmanSingletonPacking.lean), checked by `leanchecker`).
- **All seven archived packings** (`packing6_A.sol`–`packing6_G.sol`) are verified in exact integer arithmetic by [`verify.sh`](../verify.sh) (invoking [`src/verify_packings.py`](../src/verify_packings.py)), which also decodes the Lean tables and confirms equality with `packing6_A.sol`, compiles and runs [`src/decomp/z7pattern.c`](../src/decomp/z7pattern.c), and re-runs [`src/decomp/aut_census.py`](../src/decomp/aut_census.py), [`src/decomp/order5.py`](../src/decomp/order5.py), and [`src/decomp/zeta_check.py`](../src/decomp/zeta_check.py) against the stored outputs in [`out/`](../out/).
- **The exclusion results** (Theorem A via `z7pattern.c` / `z7pattern_check.py`, the `Aut(HoSi)` census, and the 84 delete-1 SAT UNSAT results) are computer-assisted computations without formal proof objects (no Lean formalisation and no DRAT proofs).

Full source manifests and step-by-step instructions for optional checks (Lean + `leanchecker`, NumPy `z7pattern_check.py`, `z7fam.c`, and the 84 `kissat`/`CaDiCaL` SAT instances) are given in [`README.md`](../README.md) and [`src/decomp/MANIFEST.md`](../src/decomp/MANIFEST.md).
