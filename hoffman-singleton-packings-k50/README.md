# Six edge-disjoint Hoffman-Singleton graphs in K_50: explicit packings with a Lean certificate

The Hoffman–Singleton graph ($\mathrm{HoSi}$) is the unique 7-regular graph of girth 5 on 50 vertices (equivalently, the unique strongly regular graph $\mathrm{srg}(50, 7, 0, 1)$). It has 175 edges, while the complete graph $K_{50}$ has $1{,}225 = 7 \times 175$ edges. **Whether $K_{50}$ decomposes into 7 pairwise edge-disjoint copies of the Hoffman–Singleton graph remains open.** We provide seven explicit plain-text packings of **six** pairwise edge-disjoint copies of $\mathrm{HoSi}$ in $K_{50}$ ([`packings/`](packings/)), representing seven of at least 14 pairwise non-isomorphic six-packings found by an exhaustive search within the family of copies sharing an automorphism of order 7; one of them ([`packings/packing6_A.sol`](packings/packing6_A.sol)) is certified in Lean 4 ([`lean/HoffmanSingletonPacking.lean`](lean/HoffmanSingletonPacking.lean)), and all seven are checked in exact integer arithmetic. We also give results restricting the symmetry and local structure of any 7-copy decomposition.

**Prior work.** Every published source we found, from 2003 to 2025, gives five as the largest known number of pairwise edge-disjoint copies (Šiagiová and Meszka 2003, and later papers). A conference abstract of M. Mačaj (SODO 2020) announces that there is no packing of 7 copies in which all graphs share a non-trivial automorphism, and a complete list of the largest packings sharing an automorphism group of order 7 or 25. The packings given here share an automorphism of order 7, so they lie in the class covered by that announcement. We therefore make no claim of priority for six copies. We found no paper, thesis or data set containing such packings; this repository provides explicit ones with a machine-checked certificate. See [`paper/prior_work.pdf`](paper/prior_work.pdf) for the full literature survey and verbatim abstract quotes.

Full mathematical write-up: [`paper/note.pdf`](paper/note.pdf).

---

## Results

### 1. Explicit six-packings and Lean 4 certificate

Fix the order-7 permutation $\alpha : (r, x) \mapsto (r, x + 1 \bmod 7)$ on vertices $7r + x$ ($r, x \in \mathbb{Z}_7$) with $\alpha(49) = 49$, and let $H_0$ be Robertson's Hoffman–Singleton graph relabelled so that $\alpha \in \mathrm{Aut}(H_0)$. Exhaustive enumeration over the normaliser $N$ of $\langle \alpha \rangle$ in $\mathrm{Sym}(50)$ ([`src/packings/z7fam.c`](src/packings/z7fam.c)) finds $10{,}211{,}442$ copies disjoint from $H_0$, $336$ cyclic six-copy chains $\beta^k(H_0)$ ($k = 0, \dots, 5$) in 4 distinct leftover-invariant classes ([`packings/packing6_A.sol`](packings/packing6_A.sol)–[`packing6_D.sol`](packings/packing6_D.sol)), and—by exhaustively extending all $654{,}264$ distinct 3-chains—$144$ distinct six-packings containing $H_0$ falling into **14** distinct leftover-invariant classes ([`out/z7_extend2_classes.txt`](out/z7_extend2_classes.txt); three non-cyclic representatives are archived as [`packings/packing6_E.sol`](packings/packing6_E.sol)–[`packing6_G.sol`](packings/packing6_G.sol)). Every leftover graph is 7-regular with 175 edges and contains triangles, so none of these six-packings extends to 7 copies.

Packing A ([`packings/packing6_A.sol`](packings/packing6_A.sol)) is certified in Lean 4.33.1 with Mathlib in [`lean/HoffmanSingletonPacking.lean`](lean/HoffmanSingletonPacking.lean), which proves:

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

In plain words, `six_edge_disjoint_srg_50_7_0_1` asserts that there exist six simple graphs `G 0, …, G 5` on the 50-element vertex set `Fin 50` such that each `G i` satisfies Mathlib's strongly regular graph predicate `SimpleGraph.IsSRGWith 50 7 0 1` (50 vertices, 7-regular, $\lambda = 0$ common neighbours for adjacent pairs, $\mu = 1$ common neighbour for distinct non-adjacent pairs—uniquely characterising the Hoffman–Singleton graph up to isomorphism), each `G i` is graph-isomorphic to Robertson's pentagon–pentagram construction `hoffmanSingleton`, and no two distinct copies share an edge (`Disjoint` in the lattice of simple graphs). `six_edge_disjoint_hoffmanSingleton` is the same statement without the `IsSRGWith` conjunct.

### 2. Constraints on 7-copy decompositions

Let $\mathrm{Aut}(D)$ be the subgroup of $\mathrm{Sym}(50)$ mapping every copy of a 7-copy decomposition $D$ onto a copy of $D$, and let $K \trianglelefteq \mathrm{Aut}(D)$ be the subgroup fixing every copy.

- **No common automorphism of order 7 (Theorem A):** Quotienting by $\alpha$ yields 21 linear row-pair equations $\sum_{i=0}^{6} M_0[s_i^{-1}(u)][s_i^{-1}(v)] = 7$ on row permutations $s_i \in S_7$ alone (independent of vertex shifts). Two separately written exhaustive programs—depth-first search in C ([`src/decomp/z7pattern.c`](src/decomp/z7pattern.c), [`out/z7pattern.log`](out/z7pattern.log)) and NumPy meet-in-the-middle without heptagon constraints ([`src/decomp/z7pattern_check.py`](src/decomp/z7pattern_check.py), [`out/z7pattern_check.log`](out/z7pattern_check.log))—show that these 21 equations have **0 solutions**. As a statement this is covered by Mačaj's unpublished SODO 2020 announcement; our quotient-equation proof is separate and reproducible.
- **No element of order 2 or 3 in $\mathrm{Aut}(D)$ (Lemma B):** A short hand proof from the fixed-point and fixed-edge counts of all $252{,}000$ automorphisms of $\mathrm{HoSi}$ ([`src/decomp/aut_census.py`](src/decomp/aut_census.py), [`out/aut_census.log`](out/aut_census.log)) shows that neither order 2 nor order 3 can occur in $\mathrm{Aut}(D)$.
- **Remaining symmetry types (Corollary C):** Unconditionally (combining Theorem A, Lemma B, and the $\mathbb{Z}_5 \times \mathbb{Z}_5$ hand bound of Section 3.4 of [`paper/note.pdf`](paper/note.pdf)), $|\mathrm{Aut}(D)| \in \{1, 5, 7, 25\}$, leaving four non-trivial symmetry types: `T7` (order-7 cyclic action on the 7 copies, type $7^7 1^1$), `T5K` (common automorphism of order 5, type $5^{10}$), `T5F` (order 5 with 5 fixed points, fixing 2 copies and rotating 5), and `T5R` (order 5, type $5^{10}$, fixing 2 copies and rotating 5). In particular, $D_{14}$, $F_{21}$, $C_7 \times C_2$, $C_7 \times C_3$, and order-49 symmetries are ruled out. Assuming Mačaj's unpublished SODO 2020 computation that $K = 1$ eliminates `T5K` and $|\mathrm{Aut}(D)| = 25$, leaving $|\mathrm{Aut}(D)| \in \{1, 5, 7\}$ and the three cyclic types `T7`, `T5F`, and `T5R`.
- **84 delete-1 SAT refutations:** Rebuilding one verified six-packing representative (`P00`–`P13`, [`out/packs_build.log`](out/packs_build.log)) for each of the 14 classes in [`out/z7_extend2_classes.txt`](out/z7_extend2_classes.txt) and deleting 1 copy to test whether the 14-regular complement of 5 copies decomposes into 2 copies (no symmetry assumed) gives $14 \times 6 = 84$ SAT instances, all **UNSATISFIABLE** with both `kissat` ([`out/lns2_summary.txt`](out/lns2_summary.txt)) and `CaDiCaL` ([`out/lns2_summary_cadical.txt`](out/lns2_summary_cadical.txt)), without DRAT proof objects.

---

## How it was checked

- **Lean 4 kernel and `leanchecker`:** [`lean/HoffmanSingletonPacking.lean`](lean/HoffmanSingletonPacking.lean) compiles cleanly under Lean 4.33.1 with Mathlib (no warnings, no `sorry`, no `admit`, no custom axioms, no `native_decide`; all finite checks use `decide +kernel`). `#print axioms` ([`lean/build.log`](lean/build.log)) shows only `[propext, Classical.choice, Quot.sound]` for the packing and `IsSRGWith` theorems and no axioms for `srgCheck_eq`. `leanchecker` exited 0 with no output ([`lean/leanchecker.log`](lean/leanchecker.log)).
- **Exact integer arithmetic and Lean table cross-check:** [`src/verify_packings.py`](src/verify_packings.py) checks every archived packing in [`packings/`](packings/) by exact integer matrix arithmetic ($A^2 + A - 6I = J$, 7-regularity, 175 edges, pairwise disjointness) and decodes `fwdTbl`/`bwdTbl` directly from [`lean/HoffmanSingletonPacking.lean`](lean/HoffmanSingletonPacking.lean), confirming exact equality with [`packings/packing6_A.sol`](packings/packing6_A.sol). Independently, [`src/packings/verify.py`](src/packings/verify.py) checks direct triangle/4-cycle counts and constructs an explicit graph isomorphism from Robertson's graph for every copy.
- **Two separate programs for Theorem A:** [`src/decomp/z7pattern.c`](src/decomp/z7pattern.c) (C depth-first search) and [`src/decomp/z7pattern_check.py`](src/decomp/z7pattern_check.py) (NumPy meet-in-the-middle without heptagon constraints or lower-bound pruning) both find 0 solutions. [`src/decomp/zeta_check.py`](src/decomp/zeta_check.py) checks the multiplier-3 automorphism $\zeta$ directly ([`out/zeta_check.log`](out/zeta_check.log)).
- **Exact automorphism census and two SAT solvers:** [`src/decomp/aut_census.py`](src/decomp/aut_census.py) and [`src/decomp/order5.py`](src/decomp/order5.py) enumerate all $252{,}000$ automorphisms of $\mathrm{HoSi}$ and all $3{,}906$ order-5 subgroups. All 84 delete-1 instances were solved independently by both `kissat` 4.0.4 and `CaDiCaL` 3.1.0 (84/84 UNSAT each; no DRAT proofs were produced).

---

## Verify it yourself

On Linux with Python 3.10+ (standard library only) and `gcc`, run:

```bash
chmod +x verify.sh
./verify.sh
```

`verify.sh` writes only to a temporary directory (never modifying files in the repository) and performs five checks:

1. Verifies SHA-256 checksums of every file against [`CHECKSUMS.sha256`](CHECKSUMS.sha256).
2. Runs [`src/verify_packings.py`](src/verify_packings.py) on all seven archived packings in [`packings/`](packings/)—checking simple 7-regular graphs with 175 edges, $A^2 + A - 6I = J$ in exact integers, pairwise edge-disjointness, and leftover degrees—and decodes [`lean/HoffmanSingletonPacking.lean`](lean/HoffmanSingletonPacking.lean) to confirm equality with [`packings/packing6_A.sol`](packings/packing6_A.sol).
3. Runs [`src/packings/verify.py`](src/packings/verify.py) on all seven archived packings (direct $C_3 = 0, C_4 = 0$ counts and explicit isomorphism from Robertson's graph).
4. Regenerates $H_0$ and $\zeta$ via [`src/packings/hs_common.py`](src/packings/hs_common.py), compiles and runs [`src/decomp/z7pattern.c`](src/decomp/z7pattern.c) with `gcc`, and diffs its output byte-for-byte against [`out/z7pattern.log`](out/z7pattern.log).
5. Runs [`src/decomp/zeta_check.py`](src/decomp/zeta_check.py), [`src/decomp/aut_census.py`](src/decomp/aut_census.py), and [`src/decomp/order5.py`](src/decomp/order5.py) and diffs their outputs byte-for-byte against [`out/zeta_check.log`](out/zeta_check.log), [`out/aut_census.log`](out/aut_census.log), and [`out/order5.log`](out/order5.log).

At the end, `verify.sh` prints the exact commands for the optional checks requiring extra tools (Lean 4.33.1 with Mathlib and `leanchecker`, NumPy for [`src/decomp/z7pattern_check.py`](src/decomp/z7pattern_check.py), `kissat`/`CaDiCaL` for the 84 delete-1 SAT instances, and the remaining search programs).

---

## File layout

- [`paper/note.pdf`](paper/note.pdf) — Complete mathematical write-up (packings, Lean certificate, Theorem A, Lemma B, Corollary C, SAT/annealing experiments, spectral notes)
- [`paper/prior_work.pdf`](paper/prior_work.pdf) — Chronological prior-work survey with verbatim quotes and URLs (checked 2026-11-30)
- [`packings/`](packings/) — Seven archived six-packings (`packing6_A.sol`–`packing6_G.sol`) and format specification ([`packings/FORMAT.md`](packings/FORMAT.md))
- [`lean/`](lean/) — Lean 4 certificate ([`lean/HoffmanSingletonPacking.lean`](lean/HoffmanSingletonPacking.lean)) and verification logs ([`lean/build.log`](lean/build.log), [`lean/leanchecker.log`](lean/leanchecker.log))
- [`src/verify_packings.py`](src/verify_packings.py) — Exact integer matrix verifier ($A^2 + A - 6I = J$) and Lean table decoder
- [`src/packings/`](src/packings/) — Six-packing search, classification, verification, and Lean generation programs (`hs_common.py`, `z7fam.c`, `classify.py`, `classify_ext.py`, `mk_packing.py`, `mk_general.py`, `verify.py`, `gen_lean.py`, `hs_anneal.c`)
- [`src/decomp/`](src/decomp/) — Decomposition-analysis programs (`z7pattern.c`, `z7pattern_check.py`, `aut_census.py`, `order5.py`, `zeta_check.py`, `prongs.py`, `mkcnf.py`, `decode.py`, `enum_copies.py`, `z7assign_anneal.c`, `lns2_one.sh`, `lns3_one.sh`, `runbg.sh`) and [`src/decomp/MANIFEST.md`](src/decomp/MANIFEST.md)
- [`out/`](out/) — Cited computational outputs (`z7_extend2_classes.txt`, `z7pattern.log`, `z7pattern_check.log`, `aut_census.log`, `order5.log`, `zeta_check.log`, `packs_build.log`, `lns2_summary.txt`, `lns2_summary_cadical.txt`)
- [`verify.sh`](verify.sh) — One-command verification script (Python 3.10+ stdlib and `gcc`)
- [`CHECKSUMS.sha256`](CHECKSUMS.sha256) — SHA-256 checksums for every file in the tree
- [`LICENSE`](LICENSE) — MIT licence

---

## What is open

- **The 7-copy decomposition problem itself remains open:** we have neither a decomposition of $K_{50}$ into 7 Hoffman–Singleton graphs nor an impossibility proof.
- **Symmetry types `T7`, `T5F`, and `T5R` remain undecided** (our plain SAT instances timed out without a verdict); type `T5K` is announced excluded by Mačaj (unpublished) and was not independently decided here.
- **Complete classification of $\alpha$-invariant six-packings** beyond those containing a 3-chain was not run, and the delete-1 SAT test covers only our 14 six-packing representatives (84 five-packings).

---

## Status

This is **computer-assisted work** and has **not been peer reviewed**. One six-packing ([`packings/packing6_A.sol`](packings/packing6_A.sol)) is **certified in Lean 4.33.1** and checked by `leanchecker`. All seven archived packings are verified in exact integer arithmetic. The exclusion results (Theorem A, the $\mathrm{Aut}(\mathrm{HoSi})$ census, and the 84 delete-1 SAT refutations) are computations without formal proof objects (no Lean proof and no DRAT proofs).

---

## References

1. A. Rosa (2002), problem posed at the Fourth Cracow Conference on Graph Theory (Czorsztyn, 2002), in R. Kalinowski and M. Meszka, *Research problems from the Fourth Cracow Conference (Czorsztyn, 2002)*, Discrete Math. **307** (2007), 1545–1549.
2. J. Šiagiová and M. Meszka, *A covering construction for packing disjoint copies of the Hoffman-Singleton graph into $K_{50}$*, J. Combin. Des. **11** (2003), 408–412, `doi:10.1002/jcd.10049`.
3. D. B. West, *Open Problems in Graph Theory*: "Hoffman–Singleton Decomposition of $K_{50}$", http://dwest.web.illinois.edu/openp/hoffsing.html.
4. E. R. van Dam, M. Klin, and M. Muzychuk (presented by A. Kézdy), "Packing Disjoint Hoffman-Singleton Graphs into $K_{50}$", UofL Summer 2009 REGS problem sheet, problem 7, http://dwest.web.illinois.edu/regs/09probl2.pdf.
5. E. R. van Dam and M. Muzychuk, *Some implications on amorphic association schemes*, J. Combin. Theory Ser. A **117** (2010), 111–127.
6. P. J. Cameron and S. M. Cioabă, *A graph partition problem*, Amer. Math. Monthly **122** (2015), 972–982 ([arXiv:1408.0371](https://arxiv.org/abs/1408.0371)).
7. M. Mačaj, "On packings of disjoint copies of the Hoffman-Singleton graph into $K_{50}$", WL2018 *Symmetry vs. Regularity* (Pilsen, July 2018), book of abstracts pp. 27–28; and "On packings of the Hoffman Singleton graph with a non-trivial automorphism", SODO 2020 (Rotorua, 10 February 2020), [abstract booklet](https://www.math.auckland.ac.nz/~conder/SODO-2020/Abstracts-SODO-2020-Booklet.pdf), p. 8.
8. D. Wilsch and M. Mačaj, "Hoffman-Singleton graph and ovals in the projective plane of order 5", 11th PhD Summer School in Discrete Mathematics (Primorska, 2023) / CSGT 2024; and D. Wilsch, *McKay-Miller-Širáň graphs*, PhD thesis, Comenius University (supervisor M. Mačaj, 2025).

---

## Licence

MIT License — see [`LICENSE`](LICENSE).
