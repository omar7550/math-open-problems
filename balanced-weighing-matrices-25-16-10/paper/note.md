# Balanced Z_2-signings of all 78 symmetric 2-(25,16,10) designs and their covers over Z_10 and D_5

2026-11-30. All paths are relative to the repository root. Results are stated as computed in this work; section 9 summarises the literature search (`paper/literature_search.md`).

## 1. Outcome

- **All 78 symmetric 2-(25,9,3) designs were generated** (40 from Spence's file, 38 with trivial group generated
  here) and the list passes every control, including a mass formula that accounts for every solution the
  generating search produced. That there are exactly 78 such designs is the published enumeration of Denniston
  (1982), verified by Spence; the controls compare the list with it and do not prove it again.
- **Exactly one of the 78 complementary (25,16,10) designs has a balanced Z_2-signing: number 2 of Spence's list**
  (|Aut| = 8, self-dual). It has exactly 64 signings in tree-normal form, in 16 classes under automorphisms and
  gauge. The other 77 designs have none. These verdicts come from exhaustive searches without proof objects: the
  row-oriented search of the first implementation (`src/`), and a second, separately written column-oriented search
  (`second-implementation/`) that reproduced the verdict for all 78 designs and the 64 signings.
- **No signing lifts.** All 16 class representatives fail to lift to Z_10 and to D_5 (kissat with DRAT proofs
  checked by drat-trim for all 32 instances; cadical: Z_10 13 of 16 UNSAT, 3 without verdict at the time limit of
  3600 s; D_5 14 of 16 UNSAT, 2 stopped unfinished after about 35 minutes). So, given the signing verdicts above,
  no symmetric (25,16,10) design has a regular cover over Z_10 or D_5: this construction gives no elliptic
  semiplane 250_16 and no 16-regular graph of girth 6 on 500 vertices. The known order 504 for (16,6) cages is not
  touched (and was not re-checked, as no candidate arose).
- **Balanced weighing matrices with parameters (25,16,10):** up to signed row and column permutations there are
  16, and up to these and transposition there are 8; all are supported on design 2. Existence is formalised in Lean
  (next item); that the list is complete rests on the exhaustive searches described above.
- **Lean:** `lean/BalancedWeighing25.lean` certifies one such matrix (build exit 0, `leanchecker` exit 0, axioms
  `propext`, `Classical.choice`, `Quot.sound`).
- The (31,16,8) design (complement of PG(4,2)) was not done; section 8 explains why the method of this work does
  not reach it.

How the 77 negative verdicts are supported differs by design, and section 4.5 and the census say so row by row.
In short: every design was decided by the dedicated row-oriented exhaustive search of the first implementation
(two programs, at least two different gauge trees per design, inputs checked by a separately written script) and
independently confirmed by the separately written column-oriented exhaustive search of the second implementation
(a different gauge tree, columns instead of rows, and its own GF(2) elimination); CryptoMiniSat agrees on 26 of the
78 designs; for the remaining 52 designs the SAT solver gave no verdict in the time given, so their verdicts rest on
the two separately written dedicated searches alone. No UNSAT verdict of the signing stage has a proof object.

## 2. Setting

Let D be the incidence matrix of a symmetric 2-(v,k,lambda) design (rows = points, columns = blocks). A balanced
Z_2-signing is a matrix M with entries 0, 1, -1 supported on D with M M^T = k I (equivalently M^T M = k I): a
balanced weighing matrix. A regular cover of D over a group G of order lambda (an elliptic semiplane) induces a
balanced Z_2-signing through every homomorphism of G onto Z_2, and both groups of order 10 (Z_10 and D_5) have a
unique such homomorphism.

**Gauge (tree-normal form).** The bipartite incidence graph of D is connected. Multiplying a row or column of M by
-1 preserves M M^T = k I, so fixing a spanning tree T of the incidence graph (BFS from a chosen root vertex) and
setting the sign to +1 on every edge of T picks a unique representative in every gauge class. Likewise, for a
regular G-cover, setting the group voltage to the identity on T puts every cover into tree-normal form, and its
image under G -> Z_2 is a balanced Z_2-signing in the same tree-normal form. The CNF lift encoders are in
`src/cover_encode.py` and `src/run_cover.py` (first implementation) and
`second-implementation/src/lift_encode_coset.py` (second implementation).

**Parity system.** For lambda = 2r with r odd, two rows of M disagree in an odd number of their common columns,
and likewise two columns. With n_ic = 1 iff M_ic = -1 this is a linear system over GF(2). This is equation (3.2)
of W. de Launey, "Signing balanced incomplete block designs over the group of order two", J. Combin. Math.
Combin. Comput. 11 (1992) 73-82, who also notes that the linear constraints shrink the search space (for
(40,13,4) from 2^468 to 2^43). For every one of the 78 designs the system is consistent and its solution space
has dimension 75 beyond the gauge (`out/gf2_d25.jsonl`), so the parity filter alone excludes nothing in this row.
All 78 incidence matrices have 2-rank 12.

## 3. The 78 designs

Spence's file (`data/spence_25-9-3.txt`) lists the 40 symmetric 2-(25,9,3) designs with a non-trivial automorphism
group. Since no complete published list of all 78 matrices was available in digital form (Spence's page states that
he holds all designs on disc but lists only these 40), the full list of 78 designs was generated.

**Method.** The derived design of a symmetric 2-(25,9,3) design at a block is a 2-(9,3,2) design (24 triples on
the 9 points of the block, repeated triples allowed).

1. `src/gen_derived.py`: all 2-(9,3,2) designs. The eight triples through one point form a 2-regular multigraph
   on the other eight points (seven cycle types); all completions are found by backtracking (3,947 labelled
   completions) and reduced with nauty: **36 isomorphism classes** (`data/t932.jsonl`), the known number.
2. `src/ext25.c`: for a fixed derived design T, a symmetric design with that derived design is a set of 16
   "columns" (one per point outside the block), each a set of 9 of the 24 blocks covering every point of the block
   three times, any two columns sharing exactly three blocks. All such sets are enumerated (exact cover with
   multiplicities, every solution once).
3. `src/canonfilter.c`, `src/gen25.py`: canonical forms with nauty; `data/gen25_classes.jsonl` and
   `out/gen25_log.jsonl`.

| derived designs | with extensions | solutions of the search, summed | isomorphism classes |
|---|---|---|---|
| 36 | 29 | 1,820,862 | 78 |

For the doubled affine plane (1,769,472 solutions = the order of its automorphism group as a block-labelled
structure) only the first 30,000 solutions were canonicalised one by one; that no class occurring among the
solutions of the search was lost in this step, for it and for every other derived design, follows from control 4.
Control 4 says nothing about solutions the search itself might have missed: that the list of 78 is complete rests
on the published enumeration (Denniston 1982, verified by Spence), with which controls 1 and 2 agree.

**Controls** (`src/d1_controls.py`, `logs/d1_controls.log`), all PASS:

1. 78 generated matrices, 78 isomorphism classes with points and blocks distinguished.
2. Exactly 40 classes have a non-trivial group, and they are the 40 classes of Spence's matrices; group orders
   1, 2, 3, 4, 6, 8, 12, 24 occur 38, 10, 16, 4, 2, 2, 4, 2 times, as in Spence's summary.
3. Closed under duality: 22 self-dual designs and 28 dual pairs. Among the 40 listed designs 14 are self-dual and
   26 form 13 dual pairs; among the 38 others 8 are self-dual and 30 form 15 pairs.
4. Mass formula. For each of the 36 derived designs T, the number of solutions found by the search equals
   |Aut(T)| times the sum over the 78 designs D of (number of blocks of D with derived design isomorphic to T) /
   |Aut(D)|. All 36 equalities hold in exact arithmetic. The left side counts what the search produced, the right
   side what the final list predicts, so a class that occurs among the solutions but was dropped in the
   canonicalisation, or a partly missed orbit of a listed class, would break an equality. A class missed entirely by
   the search would be absent from both sides and would not be detected.

`data/d25.jsonl` holds the 78 complements (25,16,10): names `d25_01` to `d25_78`; 1 to 40 are Spence's designs in
file order, 41 to 78 the designs with trivial group ordered by canonical hash; fields `aut`, `dual`, `selfdual`
(summary table in `out/d25_census_d1.tsv`).

## 4. The signing question

### 4.1 SAT route

`src/bw_sat.py` builds three encodings: E1 (`src/z2_cms.py`: each disagreement variable as an XOR constraint), E2
(one XOR constraint per pair of rows or columns over its 20 sign variables, i.e. the parity system itself, plus
direct cardinality clauses), and E3 (pure CNF: the parity system in reduced echelon form as clause chains).
CryptoMiniSat 5.18 (`pycryptosat`) runs E1 and E2 with native XOR reasoning; it cannot write a proof in this mode.

- Calibration: E2 is 2 to 3 times faster than E1; without the implied column-pair constraints neither decides
  designs 1, 2, 8 in 1500 s.
- Sweep over all 78 designs (E2, 1200 s per design): design 2 SAT (7 s); UNSAT for the 13 other designs with
  |Aut| >= 4 (60 to 330 s) and for `d25_18` (959 s); 63 designs without verdict. Difficulty follows the number of
  point triples lying in three common blocks of the 2-(25,9,3) design: 16 to 28 such triples for |Aut| >= 4, 12
  or 14 for |Aut| = 2, at most 11 otherwise.
- Second encoding and second gauge for the designs decided in the initial sweep: E1 with the tree rooted at point
  12 gave UNSAT for designs 1, 3, 4, 6, 9, 10, 11, 12, 22 (9 designs); designs 5, 7, 8, 17 (4 designs) were
  stopped unfinished after about 90 minutes.
- Designs with |Aut| = 2: monolithic E2 runs with tree root 5 and cube runs (section 4.3) gave monolithic UNSAT
  for `d25_18` (initial sweep, 959 s) and, with root 5, for 13, 14, 15, 16, 20, 21, 23, 24 (8 designs: 2830,
  2863, 2668, 3330, 3438, 1955, 3446, 4029 s); no verdict within the limit for 19 (1 design).
- kissat 4.0.4 on E3 with DRAT (1500 s): design 2 SAT after 882 s; designs 1 and 8 no verdict (proof files of
  0.6 to 2.1 GB at the time limit). So a pure-CNF DRAT route is not available at these limits.

### 4.2 Dedicated search inside the parity solution space

For the designs with |Aut| in {1,3} the SAT route stalled (no verdict in the monolithic runs of 1200 s, and almost
no cube finished, section 4.3). All designs were therefore decided by an exhaustive search that uses de Launey's
linear constraints directly.

**Search** (`src/rowsearch_prep.py`, `src/rowsearch.c`). Fix a root point and the tree gauge. The solutions of the
parity system in this gauge form an affine space n0 + U over GF(2) with dim U = 75, and every balanced signing in
tree-normal form lies in it. Order the rows greedily from the root (always the row that enlarges the restriction
of the space least) and bring a basis of U into echelon form for this order, so that the vectors of level p vanish
on the earlier rows. The search fixes the rows in order: at level p it tries all 2^delta_p combinations of the
level-p vectors, which makes row p final, and keeps a candidate iff row p differs from every earlier row in
exactly 5 of their 10 common columns. Nothing else is pruned, so the search visits every element of the affine
space whose rows are pairwise orthogonal, i.e. every signing in tree-normal form, and prints it. The second
program `src/rowsearch2.c` walks the same tree; it only generates the candidates of a node from a cached list
(the combinations that pass the tests against the first two rows, which depend only on the current content of
the row).

**The root matters.** With root 0 the estimated number of candidates is 2^32.7 to 2^37.5 for the designs with a
group of order at least 4, 2^37.1 to 2^39.1 for those with a group of order 2, and 2^37.3 to 2^47.3 for those with
a group of order 1 or 3 (`out/rowsearch_prep_root0.jsonl`); with the best of the 25 roots every design has at most
2^41 and most have 2^29 to 2^37 (`out/rowsearch_prep_rank0.jsonl`, `out/rowsearch_prep_bestroot.json`; the
estimate assumes that a pair of rows passes with probability 252/512; at root 0 the measured counts differ from it
by 0.12 bit for design 1 and 0.02 bit for design 2).

**Runs of the first implementation** (every run prints the complete list; `out/rowsearch_status.jsonl`):

| run | program | gauge tree | designs | result |
|---|---|---|---|---|
| R1 | `rowsearch` | root 0 | 28 (stopped when better roots were found) | `d25_02`: 64; the others 0 |
| A | `rowsearch2` | best root | 78 of 78 | `d25_02`: 64; the others 0 |
| B | `rowsearch` | second-best root | 78 of 78 | `d25_02`: 64; the others 0 |
| C | `rowsearch` | best root | 78 of 78 | `d25_02`: 64; the others 0 |

**Checks of the search.**

1. Design 2: each of the runs R1, A, B, C returns exactly 64 signings, all passing the integer check
   M M^T = M^T M = 16 I; the R1 list (root 0) is the same set as the two CryptoMiniSat enumerations (section 5).
2. Planted control (`src/planted_control.py`, `data/planted.jsonl`, `out/planted_prep.jsonl`,
   `logs/rs_planted_rowsearch.log`, `logs/rs_planted_rowsearch2.log`): four copies of design 2 with randomly
   permuted rows and columns, two of them run at root 7 and the other two at the best root: 64 signings each, with
   both programs (four runs per program).
3. `src/check_inputs.py`, written separately from the preparation and sharing no code with it, recomputes for
   every input block of every run the 600 parity equations and the tree and checks that the file is exactly a
   basis of the solution space in echelon form on the support of the right design: all blocks passed.
4. `src/compare_runs.py`: the two programs have identical survivor counts at every level on every common input
   (78 designs), and all complete runs of a design report the same number of signings
   (`logs/compare_runs.log`).
5. Agreement with CryptoMiniSat on every design the solver decided (section 4.5).
6. Agreement across all 78 designs with the separately written column-oriented search of the second implementation
   (`second-implementation/src/bw25_colsolve.c`; section 10).

### 4.3 SAT cross-check of the search verdicts by cubes

CryptoMiniSat under assumptions (`src/run_cubes.py`): the cubes are all sign patterns of one or two rows on their
common columns with the root row (126 per row; pairs that already violate their own condition are dropped), so
every signing in tree-normal form lies in exactly one cube and a design is UNSAT iff all cubes are.

- Root 0, second row (126 cubes), designs with |Aut| = 2: all 126 cubes UNSAT for 20 (1 design); partial for 13
  (119 of 126), 14 (19 of 126), 15 (104 of 126), 16 (38 of 126), 18 (115 of 126), 19 (25 of 126), 21 (90 of 126),
  23 (93 of 126), 24 (27 of 126). The same cubes on the designs with |Aut| in {1,3} (60 s per cube on four
  designs, then up to 1500 s per cube on all 54, stopped after 16 minutes) finished 6 cubes in total.
- Best root, second and third row of the search order (13,650 or 15,270 cubes), designs with |Aut| in {1,3}:
  every cube UNSAT for 53, 63, 72 (3 designs); for the other 22 designs tried only part of the cubes finished
  (between 0 and 2,143 cubes).

For most hard designs the solver needs tens of seconds per cube even in this arrangement, so the SAT confirmation
stays partial there. Complete cube sets appear in the census as `cubes:`; the counts for all designs are in
`out/cube_progress.tsv`, the single cube results in `out/results_all.cubes.jsonl.gz`. Two further attempts gave
nothing: monolithic runs with the best root on the 54 hard designs (no verdict in 7 minutes, stopped), and a SAT
check restricted to the first rows of the search order (`src/subinstance.py`, no verdict in 120 s on three test
designs, `out/firstrows_test.jsonl`).

### 4.4 Verdicts

**SAT: `d25_02`. UNSAT: the other 77 designs. UNKNOWN: none.** These are verdicts of exhaustive searches; none has
a proof object. Section 4.5 says what each rests on in the first implementation; the separately written
column-oriented search of the second implementation (`second-implementation/`) reproduced all 78.

A balanced signing of D transposes to one of the dual design, so D and its dual have the same answer; the census
uses this only as an additional line (`dual:`), since every design was also decided on its own.

### 4.5 What each verdict rests on

| first implementation support | second implementation (`bw25_colsolve.c`) | designs |
|---|---|---|
| CryptoMiniSat, monolithic, with two encodings or two gauge trees + dedicated row search | confirmed (all 11) | 1, 2, 3, 4, 6, 8, 9, 10, 11, 12, 22 (11 designs) |
| CryptoMiniSat, monolithic, one encoding and tree + dedicated row search | confirmed (all 12) | 5, 7, 13, 14, 15, 16, 17, 18, 20, 21, 23, 24 (12 designs) |
| CryptoMiniSat, complete cube set + dedicated row search | confirmed (all 3) | 53, 63, 72 (3 designs) |
| dedicated row search only (two programs, two or three gauge trees) | confirmed (all 52) | 19, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 54, 55, 56, 57, 58, 59, 60, 61, 62, 64, 65, 66, 67, 68, 69, 70, 71, 73, 74, 75, 76, 77, 78 (52 designs) |

For SAT (design 2): the signings are checked by `src/verify_signing.py`, by the separately written numpy line
`src/check_bw_oneline.py`, and by `second-implementation/src/check_design2.py` (64 of 64 pass all three).

Nothing here is a proof object for UNSAT. The dedicated searches are exhaustive by construction and were validated
as described, and the two implementations agree on all 78 designs, but for the 52 designs in the last row of the
table no established SAT solver confirms the verdict.

## 5. Design 2

- **All signings.** CryptoMiniSat with blocking clauses: E1 (`data/d25_02_signings.jsonl`) and E2 (41 s,
  `data/d25_02_signings_E2.jsonl`) both end with UNSAT after 64 signings and give the same set; the dedicated row
  search gives the same 64 at root 0 and 64 at two other roots; the second implementation (`bw25_colsolve.c`)
  independently finds the same 64 signings (`second-implementation/out/d25_02_col_sols.txt`).
- **Classes.** `src/signing_classes.py` (nauty on the double cover with the point side marked): 16 classes of 4
  under automorphisms and gauge (`data/d25_02_reps_E2.jsonl`; the class hashes are those of the archived
  representatives `data/d25_02_reps.jsonl`, which are the ones lifted below). Confirmed independently by explicit
  action of Aut(D) and Aut(D) union AntiAut(D) in `second-implementation/src/check_design2.py`.
- **Lifts.** One representative per class, signing fixed, groups Z_10 and D_5, encoding without the implied
  column-pair clauses (`out/lift_all.jsonl`):

| group | kissat 4.0.4 | DRAT proof checked by drat-trim | cadical 3.1.0 |
|---|---|---|---|
| Z_10 | 16 of 16 UNSAT | 16 of 16 verified | 13 of 16 UNSAT, 3 without verdict at the time limit of 3600 s |
| D_5 | 16 of 16 UNSAT | 16 of 16 verified | 14 of 16 UNSAT, 2 stopped unfinished after about 35 minutes |

  Each proof line in `out/lift_all.jsonl` records the SHA-256 hash of its CNF. Equivalent signings lift or fail
  together, a regular cover in tree-normal form induces one of the 64 signings, so **design 2 has no regular cover
  over Z_10 or D_5**. Besides the 32 DRAT proofs this conclusion uses two things. The list of 64 signings is
  complete (exhaustive searches, no proof object). And the symmetry breaking of the first encoder (`autbreak`,
  which restricts one non-tree incidence to a representative under Aut(G)) loses no solution next to the fixed
  Z_2-signing, because the kernel of the map to Z_2 is the unique subgroup of index 2 of Z_10 and of D_5 and is
  therefore invariant under Aut(G). The second implementation repeated four of the instances with a coset encoder
  that has no such symmetry breaking (`second-implementation/REPORT.md`, Check E).

## 6. Lean certificate

`lean/BalancedWeighing25.lean` (Lean 4.33.1, Mathlib; SHA-256 in `CHECKSUMS.sha256`), matrix = signing 0 of
design 2 (`data/d25_signed0.jsonl`, identical to representative `d25_02#s1` in `data/bw25_classes.jsonl`), stored
as two tables of 25-bit masks. Main statement:

```lean
theorem exists_balanced_weighing_matrix_25_16_10 :
    ∃ M : Matrix (Fin 25) (Fin 25) ℤ,
      (∀ i j, M i j = 0 ∨ M i j = 1 ∨ M i j = -1) ∧
      M * M.transpose = (16 : ℤ) • (1 : Matrix (Fin 25) (Fin 25) ℤ) ∧
      M.transpose * M = (16 : ℤ) • (1 : Matrix (Fin 25) (Fin 25) ℤ) ∧
      (∀ i, (Finset.univ.filter fun j => M i j ≠ 0).card = 16) ∧
      (∀ j, (Finset.univ.filter fun i => M i j ≠ 0).card = 16) ∧
      (∀ i i', i ≠ i' → (Finset.univ.filter fun j => M i j ≠ 0 ∧ M i' j ≠ 0).card = 10) ∧
      (∀ j j', j ≠ j' → (Finset.univ.filter fun i => M i j ≠ 0 ∧ M i j' ≠ 0).card = 10)
```

The six orthogonality and counting lemmas are closed decidable statements proved by `decide +kernel`; the entry
lemma by case analysis. No `native_decide`, no `sorry`, no auxiliary axioms, no double quotes, no `#` commands.

- Build: `lake env lean --root=DIR -o DIR/build/BalancedWeighing25.olean DIR/BalancedWeighing25.lean`, exit 0, no
  output (`lean/build.log`).
- `leanchecker BalancedWeighing25`: exit 0 (`lean/leanchecker.log`).
- Axioms: a copy of the file with three `#print axioms` lines appended (and otherwise identical, checked with
  diff) reports `[propext, Classical.choice, Quot.sound]` for the main theorem (`lean/axioms.log`).
- `src/gen_lean.py` regenerates the file; before writing it decodes the tables the way the Lean file does and
  checks every stated property in integers.

## 7. Census

One row per design; "confirmed by" lists every way in which the verdict was obtained for the design itself in the
first implementation (`mono:` monolithic CryptoMiniSat run with encoding and tree root; `cubes:` complete cube
set; `kissat:`; `rowsearch`, `rowsearch2` with the tree root; `dual:` the dual design was decided on its own).
Every one of the 78 rows was additionally confirmed by the separately written column-oriented search of the second
implementation (`second-implementation/REPORT.md`, `second-implementation/out/check_d_summary.tsv`).
Machine-readable: `out/census.tsv`.

| no. | \|Aut\| | self-dual | signing | confirmed by / state | signings | classes | lift Z_10 | lift D_5 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8 | yes | UNSAT | mono:E1/r0, mono:E1/r12, mono:E2/r0, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17 | 0 | 0 | none (no signing) | none (no signing) |
| 2 | 8 | yes | SAT | enum:E2/r0, kissat:E3, mono:E1/r0, mono:E2/r0, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17 | 64 | 16 | UNSAT 16/16 (two solvers 13, DRAT 16) | UNSAT 16/16 (two solvers 14, DRAT 16) |
| 3 | 24 | yes | UNSAT | mono:E1/r12, mono:E2/r0, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17 | 0 | 0 | none (no signing) | none (no signing) |
| 4 | 24 | yes | UNSAT | mono:E1/r12, mono:E2/r0, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17 | 0 | 0 | none (no signing) | none (no signing) |
| 5 | 4 | dual of 11 | UNSAT | mono:E2/r0, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17, dual:d25_11 | 0 | 0 | none (no signing) | none (no signing) |
| 6 | 12 | dual of 9 | UNSAT | mono:E1/r12, mono:E2/r0, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17, dual:d25_09 | 0 | 0 | none (no signing) | none (no signing) |
| 7 | 4 | dual of 12 | UNSAT | mono:E2/r0, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17, dual:d25_12 | 0 | 0 | none (no signing) | none (no signing) |
| 8 | 12 | dual of 10 | UNSAT | mono:E1/r0, mono:E2/r0, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17, dual:d25_10 | 0 | 0 | none (no signing) | none (no signing) |
| 9 | 12 | dual of 6 | UNSAT | mono:E1/r12, mono:E2/r0, rowsearch/r0, rowsearch/r15, rowsearch/r16, rowsearch2/r15, dual:d25_06 | 0 | 0 | none (no signing) | none (no signing) |
| 10 | 12 | dual of 8 | UNSAT | mono:E1/r12, mono:E2/r0, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17, dual:d25_08 | 0 | 0 | none (no signing) | none (no signing) |
| 11 | 4 | dual of 5 | UNSAT | mono:E1/r12, mono:E2/r0, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17, dual:d25_05 | 0 | 0 | none (no signing) | none (no signing) |
| 12 | 4 | dual of 7 | UNSAT | mono:E1/r12, mono:E2/r0, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17, dual:d25_07 | 0 | 0 | none (no signing) | none (no signing) |
| 13 | 2 | dual of 18 | UNSAT | mono:E2/r5, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17, dual:d25_18 | 0 | 0 | none (no signing) | none (no signing) |
| 14 | 2 | yes | UNSAT | mono:E2/r5, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17 | 0 | 0 | none (no signing) | none (no signing) |
| 15 | 2 | dual of 21 | UNSAT | mono:E2/r5, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17, dual:d25_21 | 0 | 0 | none (no signing) | none (no signing) |
| 16 | 2 | dual of 20 | UNSAT | mono:E2/r5, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17, dual:d25_20 | 0 | 0 | none (no signing) | none (no signing) |
| 17 | 6 | yes | UNSAT | mono:E2/r0, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17 | 0 | 0 | none (no signing) | none (no signing) |
| 18 | 2 | dual of 13 | UNSAT | mono:E2/r0, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17, dual:d25_13 | 0 | 0 | none (no signing) | none (no signing) |
| 19 | 2 | yes | UNSAT | rowsearch/r0, rowsearch/r7, rowsearch/r8, rowsearch2/r7 | 0 | 0 | none (no signing) | none (no signing) |
| 20 | 2 | dual of 16 | UNSAT | cubes:E2/r0/d1, mono:E2/r5, rowsearch/r0, rowsearch/r10, rowsearch/r9, rowsearch2/r9, dual:d25_16 | 0 | 0 | none (no signing) | none (no signing) |
| 21 | 2 | dual of 15 | UNSAT | mono:E2/r5, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17, dual:d25_15 | 0 | 0 | none (no signing) | none (no signing) |
| 22 | 6 | yes | UNSAT | mono:E1/r12, mono:E2/r0, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17 | 0 | 0 | none (no signing) | none (no signing) |
| 23 | 2 | yes | UNSAT | mono:E2/r5, rowsearch/r0, rowsearch/r10, rowsearch/r9, rowsearch2/r9 | 0 | 0 | none (no signing) | none (no signing) |
| 24 | 2 | yes | UNSAT | mono:E2/r5, rowsearch/r0, rowsearch/r17, rowsearch/r18, rowsearch2/r17 | 0 | 0 | none (no signing) | none (no signing) |
| 25 | 3 | dual of 27 | UNSAT | rowsearch/r10, rowsearch/r9, rowsearch2/r9, dual:d25_27 | 0 | 0 | none (no signing) | none (no signing) |
| 26 | 3 | dual of 28 | UNSAT | rowsearch/r1, rowsearch/r12, rowsearch2/r12, dual:d25_28 | 0 | 0 | none (no signing) | none (no signing) |
| 27 | 3 | dual of 25 | UNSAT | rowsearch/r6, rowsearch/r7, rowsearch2/r6, dual:d25_25 | 0 | 0 | none (no signing) | none (no signing) |
| 28 | 3 | dual of 26 | UNSAT | rowsearch/r6, rowsearch/r7, rowsearch2/r6, dual:d25_26 | 0 | 0 | none (no signing) | none (no signing) |
| 29 | 3 | dual of 31 | UNSAT | rowsearch/r0, rowsearch/r13, rowsearch/r7, rowsearch2/r13, dual:d25_31 | 0 | 0 | none (no signing) | none (no signing) |
| 30 | 3 | yes | UNSAT | rowsearch/r0, rowsearch/r13, rowsearch/r7, rowsearch2/r13 | 0 | 0 | none (no signing) | none (no signing) |
| 31 | 3 | dual of 29 | UNSAT | rowsearch/r20, rowsearch/r7, rowsearch2/r20, dual:d25_29 | 0 | 0 | none (no signing) | none (no signing) |
| 32 | 3 | yes | UNSAT | rowsearch/r20, rowsearch/r7, rowsearch2/r20 | 0 | 0 | none (no signing) | none (no signing) |
| 33 | 3 | dual of 34 | UNSAT | rowsearch/r14, rowsearch/r15, rowsearch2/r14, dual:d25_34 | 0 | 0 | none (no signing) | none (no signing) |
| 34 | 3 | dual of 33 | UNSAT | rowsearch/r12, rowsearch/r14, rowsearch2/r12, dual:d25_33 | 0 | 0 | none (no signing) | none (no signing) |
| 35 | 3 | yes | UNSAT | rowsearch/r2, rowsearch/r3, rowsearch2/r2 | 0 | 0 | none (no signing) | none (no signing) |
| 36 | 3 | dual of 37 | UNSAT | rowsearch/r13, rowsearch/r6, rowsearch2/r13, dual:d25_37 | 0 | 0 | none (no signing) | none (no signing) |
| 37 | 3 | dual of 36 | UNSAT | rowsearch/r18, rowsearch/r19, rowsearch2/r18, dual:d25_36 | 0 | 0 | none (no signing) | none (no signing) |
| 38 | 3 | dual of 40 | UNSAT | rowsearch/r15, rowsearch/r24, rowsearch2/r15, dual:d25_40 | 0 | 0 | none (no signing) | none (no signing) |
| 39 | 3 | yes | UNSAT | rowsearch/r0, rowsearch/r15, rowsearch/r17, rowsearch2/r15 | 0 | 0 | none (no signing) | none (no signing) |
| 40 | 3 | dual of 38 | UNSAT | rowsearch/r15, rowsearch/r24, rowsearch2/r15, dual:d25_38 | 0 | 0 | none (no signing) | none (no signing) |
| 41 | 1 | dual of 71 | UNSAT | rowsearch/r3, rowsearch/r7, rowsearch2/r7, dual:d25_71 | 0 | 0 | none (no signing) | none (no signing) |
| 42 | 1 | dual of 75 | UNSAT | rowsearch/r14, rowsearch/r6, rowsearch2/r14, dual:d25_75 | 0 | 0 | none (no signing) | none (no signing) |
| 43 | 1 | dual of 51 | UNSAT | rowsearch/r21, rowsearch/r23, rowsearch2/r21, dual:d25_51 | 0 | 0 | none (no signing) | none (no signing) |
| 44 | 1 | yes | UNSAT | rowsearch/r6, rowsearch/r8, rowsearch2/r6 | 0 | 0 | none (no signing) | none (no signing) |
| 45 | 1 | dual of 48 | UNSAT | rowsearch/r1, rowsearch/r8, rowsearch2/r1, dual:d25_48 | 0 | 0 | none (no signing) | none (no signing) |
| 46 | 1 | dual of 64 | UNSAT | rowsearch/r1, rowsearch/r13, rowsearch2/r13, dual:d25_64 | 0 | 0 | none (no signing) | none (no signing) |
| 47 | 1 | dual of 68 | UNSAT | rowsearch/r24, rowsearch/r9, rowsearch2/r24, dual:d25_68 | 0 | 0 | none (no signing) | none (no signing) |
| 48 | 1 | dual of 45 | UNSAT | rowsearch/r1, rowsearch/r7, rowsearch2/r1, dual:d25_45 | 0 | 0 | none (no signing) | none (no signing) |
| 49 | 1 | yes | UNSAT | rowsearch/r2, rowsearch/r7, rowsearch2/r2 | 0 | 0 | none (no signing) | none (no signing) |
| 50 | 1 | dual of 66 | UNSAT | rowsearch/r6, rowsearch/r8, rowsearch2/r6, dual:d25_66 | 0 | 0 | none (no signing) | none (no signing) |
| 51 | 1 | dual of 43 | UNSAT | rowsearch/r6, rowsearch/r8, rowsearch2/r8, dual:d25_43 | 0 | 0 | none (no signing) | none (no signing) |
| 52 | 1 | dual of 72 | UNSAT | rowsearch/r1, rowsearch/r12, rowsearch2/r1, dual:d25_72 | 0 | 0 | none (no signing) | none (no signing) |
| 53 | 1 | dual of 61 | UNSAT | cubes:E2/r16/d2, rowsearch/r16, rowsearch/r18, rowsearch2/r16, dual:d25_61 | 0 | 0 | none (no signing) | none (no signing) |
| 54 | 1 | dual of 67 | UNSAT | rowsearch/r10, rowsearch/r9, rowsearch2/r9, dual:d25_67 | 0 | 0 | none (no signing) | none (no signing) |
| 55 | 1 | yes | UNSAT | rowsearch/r16, rowsearch/r6, rowsearch2/r16 | 0 | 0 | none (no signing) | none (no signing) |
| 56 | 1 | yes | UNSAT | rowsearch/r2, rowsearch/r23, rowsearch2/r2 | 0 | 0 | none (no signing) | none (no signing) |
| 57 | 1 | dual of 69 | UNSAT | rowsearch/r1, rowsearch/r13, rowsearch2/r1, dual:d25_69 | 0 | 0 | none (no signing) | none (no signing) |
| 58 | 1 | yes | UNSAT | rowsearch/r6, rowsearch/r7, rowsearch2/r7 | 0 | 0 | none (no signing) | none (no signing) |
| 59 | 1 | yes | UNSAT | rowsearch/r10, rowsearch/r9, rowsearch2/r9 | 0 | 0 | none (no signing) | none (no signing) |
| 60 | 1 | dual of 76 | UNSAT | rowsearch/r22, rowsearch/r7, rowsearch2/r22, dual:d25_76 | 0 | 0 | none (no signing) | none (no signing) |
| 61 | 1 | dual of 53 | UNSAT | rowsearch/r12, rowsearch/r9, rowsearch2/r12, dual:d25_53 | 0 | 0 | none (no signing) | none (no signing) |
| 62 | 1 | yes | UNSAT | rowsearch/r16, rowsearch/r19, rowsearch2/r19 | 0 | 0 | none (no signing) | none (no signing) |
| 63 | 1 | dual of 77 | UNSAT | cubes:E2/r20/d2, rowsearch/r20, rowsearch/r6, rowsearch2/r20, dual:d25_77 | 0 | 0 | none (no signing) | none (no signing) |
| 64 | 1 | dual of 46 | UNSAT | rowsearch/r13, rowsearch/r7, rowsearch2/r7, dual:d25_46 | 0 | 0 | none (no signing) | none (no signing) |
| 65 | 1 | dual of 78 | UNSAT | rowsearch/r18, rowsearch/r21, rowsearch2/r18, dual:d25_78 | 0 | 0 | none (no signing) | none (no signing) |
| 66 | 1 | dual of 50 | UNSAT | rowsearch/r12, rowsearch/r14, rowsearch2/r12, dual:d25_50 | 0 | 0 | none (no signing) | none (no signing) |
| 67 | 1 | dual of 54 | UNSAT | rowsearch/r16, rowsearch/r18, rowsearch2/r16, dual:d25_54 | 0 | 0 | none (no signing) | none (no signing) |
| 68 | 1 | dual of 47 | UNSAT | rowsearch/r14, rowsearch/r9, rowsearch2/r14, dual:d25_47 | 0 | 0 | none (no signing) | none (no signing) |
| 69 | 1 | dual of 57 | UNSAT | rowsearch/r0, rowsearch/r16, rowsearch/r21, rowsearch2/r21, dual:d25_57 | 0 | 0 | none (no signing) | none (no signing) |
| 70 | 1 | dual of 74 | UNSAT | rowsearch/r16, rowsearch/r19, rowsearch2/r19, dual:d25_74 | 0 | 0 | none (no signing) | none (no signing) |
| 71 | 1 | dual of 41 | UNSAT | rowsearch/r6, rowsearch/r7, rowsearch2/r7, dual:d25_41 | 0 | 0 | none (no signing) | none (no signing) |
| 72 | 1 | dual of 52 | UNSAT | cubes:E2/r18/d2, rowsearch/r18, rowsearch/r6, rowsearch2/r18, dual:d25_52 | 0 | 0 | none (no signing) | none (no signing) |
| 73 | 1 | yes | UNSAT | rowsearch/r19, rowsearch/r21, rowsearch2/r21 | 0 | 0 | none (no signing) | none (no signing) |
| 74 | 1 | dual of 70 | UNSAT | rowsearch/r10, rowsearch/r9, rowsearch2/r9, dual:d25_70 | 0 | 0 | none (no signing) | none (no signing) |
| 75 | 1 | dual of 42 | UNSAT | rowsearch/r22, rowsearch/r9, rowsearch2/r22, dual:d25_42 | 0 | 0 | none (no signing) | none (no signing) |
| 76 | 1 | dual of 60 | UNSAT | rowsearch/r16, rowsearch/r22, rowsearch2/r22, dual:d25_60 | 0 | 0 | none (no signing) | none (no signing) |
| 77 | 1 | dual of 63 | UNSAT | rowsearch/r1, rowsearch/r13, rowsearch2/r1, dual:d25_63 | 0 | 0 | none (no signing) | none (no signing) |
| 78 | 1 | dual of 65 | UNSAT | rowsearch/r14, rowsearch/r8, rowsearch2/r14, dual:d25_65 | 0 | 0 | none (no signing) | none (no signing) |

**Balanced weighing matrices with parameters (25,16,10).** The support of such a matrix is a symmetric
(25,16,10) design, the complement of one of the 78 designs. By the census (exhaustive searches without proof
objects, reproduced in `second-implementation/`) only design 2 has signings, and its 64 signings in tree-normal
form are all of them up to sign changes of rows and columns. `src/bw_classes.py` (nauty on the double cover: with
the point side marked for signed row and column permutations, unmarked for signed permutations and transposition;
the fibres of the double cover are recognisable, see the program text) and `second-implementation/src/check_design2.py`
(explicit action of Aut(D) and Aut(D) union AntiAut(D)) both give:

| equivalence | classes |
|---|---|
| signed row and column permutations | 16 |
| signed row and column permutations and transposition | 8 |

No class is equivalent to its own transpose (checked separately by canonical forms of the 16 transposed
representatives and by explicit action of the 8 anti-automorphisms). All classes are supported on design 2. None of
these matrices is equivalent to the W(25,16) of Ben-Av, Dula, Goldberger, Kotsireas and Strassler (Discrete Math.
347 (2024)) or to a symmetric W(25,16) posted in a public repository in October 2026, because those are not
balanced (their supports have row intersections 8, 10 and 12; see `paper/literature_search.md`).

## 8. What was not done

- **(31,16,8), complement of PG(4,2): not done.** Here lambda/2 = 4 is even, the parity system is homogeneous and
  its solution space has dimension 190 beyond the gauge (`src/profile31.py`, `data/d31.jsonl`); the same row search
  would have about 2^46 partial solutions at its widest level (2^56 candidates), and all roots are equivalent
  because the group is transitive. The number of signings in tree-normal form may itself be large, since the group
  has order 9,999,360. A search for this design needs the group; none was attempted.
- General covers with S_10 voltages of the (25,16,10) designs (elliptic semiplanes that are not regular covers)
  were not attempted.
- No proof objects for the UNSAT verdicts of the signing stage.
- The known order 504 for (16,6) cages was not re-checked against external tables, as no candidate arose.

## 9. Prior art

To our knowledge no balanced weighing matrix with parameters (25,16,10) appears in the literature. What was
consulted and what was not is recorded in `paper/literature_search.md`: the case is undecided in Table 3.2 of de
Launey's 1987 thesis and absent from the lists of Jungnickel and Kharaghani (2004) and Kharaghani, Pender and Suda
(2022); the known W(25,16) matrices are not balanced and no circulant W(25,16) exists; one source that could be
relevant, Gibbons and Mathon, Ars Combinatoria 23A (1987), could not be consulted (secondary sources credit it
with v <= 19 only), nor the Handbook chapter, Ionin and Shrikhande, de Launey and Flannery, or the full chapter of
de Caen, Gregory and Pritikin. The parity system is de Launey's (1992), and searching inside its solution space is
the approach he describes there. The enumeration of the 78 designs is due to Denniston (1982) and was verified by
Spence; it is re-derived here only as a control.

## 10. Second implementation and cross-checks

`second-implementation/REPORT.md` reports a separately written second implementation covering every stage:

- **Lean certificate:** the final theorem states the full definition for rows and columns; rebuilt with Lean 4.33.1
  and Mathlib, `leanchecker` exit 0, axioms `propext`, `Classical.choice`, `Quot.sound`.
- **The 78 designs:** all valid, 78 distinct canonical forms (`dreadnaut` with explicit bipartition
  `f=[0:24|25:49]`), closed under duality (22 self-dual, 28 dual pairs), group orders as listed
  (`second-implementation/src/check_designs.py`).
- **Design 2:** the separately written column-oriented solver finds the same 64 signings; an explicit action of the
  8 automorphisms (16 with the anti-automorphisms) gives 16 classes of size 4, and 8 classes of size 8 with
  transposition (0 self-transpose; `second-implementation/src/check_design2.py`).
- **All 78 designs (including the 77 negative verdicts):** a separately written column-oriented search
  (`second-implementation/src/bw25_colsolve.c`: star-DFS gauge tree rooted at a column, columns instead of rows,
  its own 400-bit GF(2) elimination) was validated on design 2 (64 signings) and on six planted controls
  (`second-implementation/out/planted_controls.jsonl`) and then run on all 78 designs: 78 of 78 verdicts agree
  (7,187,102,001,806 candidates evaluated; `second-implementation/out/check_d_summary.tsv`). There is still no
  proof object for these verdicts; they rest on two separately written exhaustive searches.
- **Lifts:** four instances regenerated with the first encoder (same CNF SHA-256 hashes as in `out/lift_all.jsonl`)
  and four with a second half-size coset encoder without symmetry breaking (`second-implementation/src/lift_encode_coset.py`);
  all eight UNSAT with DRAT proofs accepted by a freshly built `drat-trim` (`second-implementation/out/check_e_results.jsonl`).

## 11. Files

- `data/`: `data/d25.jsonl` (the 78 designs), `data/gen25_classes.jsonl`, `data/t932.jsonl`, `data/spence_25-9-3.txt`,
  `data/planted.jsonl`, `data/d31.jsonl`; signings: `data/d25_02_signings_E2.jsonl`, `data/d25_02_signings.jsonl`
  (E1 enumeration), `data/d25_02_reps_E2.jsonl`, `data/d25_02_reps.jsonl`, `data/rowsearch_signings.jsonl` (the
  256 signings printed by the four row-search runs), `data/d25_signed0.jsonl`; `data/bw25_classes.jsonl` (16
  matrices, one per class, with the transposition pairing).
- `out/`: `out/results_all.jsonl` (one line per design, stage and solver; CryptoMiniSat lines carry the SHA-256 of
  the formula in extended DIMACS; `src/bw_sat.py` regenerates it; cube sets are summarised, one line per set, and
  the single cubes are in `out/results_all.cubes.jsonl.gz`); `out/rowsearch_status.jsonl`; `out/census.tsv`;
  `out/d25_census_d1.tsv`; `out/cube_progress.tsv`; `out/bw_classes_d25_02.tsv`, `out/bw_classes_rowsearch.tsv`
  (classes of the 256 signings printed by the four row-search runs: the same 16 and 8); `out/lift_all.jsonl`;
  `out/gf2_d25.jsonl`; `out/rowsearch_prep_root0.jsonl`, `out/rowsearch_prep_rank0.jsonl`,
  `out/rowsearch_prep_rank1.jsonl`, `out/rowsearch_prep_bestroot.json`; `out/gen25_log.jsonl`;
  `out/planted_prep.jsonl`; `out/firstrows_test.jsonl`; `out/signing_summary.json`.
- `logs/`: `logs/d1_controls.log`, `logs/compare_runs.log`, `logs/rs_planted_rowsearch.log`,
  `logs/rs_planted_rowsearch2.log`.
- `lean/`: `lean/BalancedWeighing25.lean` and its three verification logs (`lean/build.log`, `lean/leanchecker.log`,
  `lean/axioms.log`).
- `src/`: programs of the first implementation.
- `second-implementation/`: programs (`second-implementation/src/`), outputs (`second-implementation/out/`), and
  report (`second-implementation/REPORT.md`) of the second implementation.
- `paper/`: this note (`paper/note.md`) and the literature search (`paper/literature_search.md`).
- `verify.sh`, `CHECKSUMS.sha256`, `LICENSE`.
