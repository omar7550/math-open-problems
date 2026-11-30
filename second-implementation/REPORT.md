# Second Implementation and Cross-Check for Balanced Weighing Matrices (25,16,10)

Date: 2026-11-30. Scope: a separately written second implementation checking every stage of the results in `../paper/note.md`. All programs in `src/` here were written independently of `../src/`. All paths below are relative to `second-implementation/` unless prefixed with `../`.

## Summary Table

| Check | Verdict | Evidence |
|---|---|---|
| A. Lean certificate | PASS | Rebuilt `../lean/BalancedWeighing25.lean` on Lean 4.33.1 (exit 0), `leanchecker` exit 0, axioms `[propext, Classical.choice, Quot.sound]`; full definition for both rows and columns, no `sorry`/`native_decide`, matrix matches `../data/d25_signed0.jsonl`. |
| B. The 78 designs | PASS | All 78 matrices pass symmetric `2-(25,9,3)` complement and `2-(25,16,10)` checks, 78 distinct canonical forms (`dreadnaut` with `f=[0:24|25:49]`), closed under duality (22 self-dual, 28 dual pairs), exact `|Aut|` match; literature confirms 78 (Denniston 1982; Spence). |
| C. Design 2 signings & classes | PASS | Separately written column-oriented solver finds 64 signings (exact match with archived sets); explicit group action of `|Aut|=8` and `|Aut U AntiAut|=16` gives 16 orbits of size 4 and 8 transposition orbits of size 8 (0 self-transpose); all archived matrices pass exact integer checks. |
| D. All 78 designs (including the 77 negative verdicts) | PASS | Mathematical & code review of `../src/rowsearch.c`/`../src/rowsearch2.c` finds no gap or bug; separately written column-oriented star-DFS C solver (`src/bw25_colsolve.c`) validated on `d25_02` (64) & 6 planted controls and completed all 78 designs (all 52 search-only + all 25 CMS-confirmed + `d25_02`) in 68.2 min (7.187T candidates) with 78/78 exact agreement. |
| E. Lifts to Z_10 and D_5 | PASS | Encoder expresses girth-6 regular cover (`autbreak` sound because `ker` is the unique index-2 subgroup of `Z_10` and `D_5`); all 4 first-implementation CNFs for `d25_02#s1` and `d25_02#s7` match archived SHA-256 and pass `kissat` + freshly built `drat-trim`; all 4 second-implementation coset-encoder CNFs (`root=5`, no `autbreak`) also UNSAT + DRAT-verified. |

---

## Check A: Lean Certificate — PASS

- **Plain-language statement of `BalancedWeighing25.exists_balanced_weighing_matrix_25_16_10`:**
  There exists a `25 x 25` integer matrix `M : Matrix (Fin 25) (Fin 25) Z` such that:
  1. Every entry `M i j` belongs to `{0, 1, -1}`.
  2. `M * M^T = 16 * I` (rows are pairwise orthogonal of squared norm 16).
  3. `M^T * M = 16 * I` (columns are pairwise orthogonal of squared norm 16).
  4. Every row has exactly 16 non-zero entries.
  5. Every column has exactly 16 non-zero entries.
  6. Any two distinct rows share exactly 10 non-zero column positions.
  7. Any two distinct columns share exactly 10 non-zero row positions.
- **Assessment:** This is the complete, unweakened definition of a balanced weighing matrix with parameters `(25, 16, 10)` for both rows and columns (explicitly proving both row and column incidence and orthogonality conditions without relying on duality theorems or hidden hypotheses). No `sorry`, no `native_decide`, no custom axioms, no `#` commands; the six finite decidable lemmas use `decide +kernel` and `entry_cases` uses `split_ifs <;> simp`.
- **Independent rebuild:** Rebuilt `../lean/BalancedWeighing25.lean` with Lean 4.33.1 against Mathlib using `lake env lean --root=DIR -o DIR/build/BalancedWeighing25.olean DIR/BalancedWeighing25.lean`: exit code `0`, no output.
- **`leanchecker`:** Ran `leanchecker BalancedWeighing25` with `LEAN_PATH` extended by `DIR/build`: exit code `0`.
- **Axioms:** Appending `#print axioms BalancedWeighing25.exists_balanced_weighing_matrix_25_16_10` to an exact copy reported only `[propext, Classical.choice, Quot.sound]`.
- **Cross-check with archived data:** Decoded `supp` and `neg` from `../lean/BalancedWeighing25.lean` in Python: support equals `d25_02` in `../data/d25.jsonl`, matrix equals `../data/d25_signed0.jsonl` (`d25_02#s0`, identical to `d25_02#s1` in `../data/bw25_classes.jsonl`), and passes all exact integer checks.

---

## Check B: The 78 Designs — PASS

Script: `src/check_designs.py` (uses `dreadnaut` with explicit bipartition `f=[0:24|25:49]` distinguishing points from blocks).

| Quantity | First implementation | Second implementation | Match |
|---|---|---|---|
| Count of designs in `../data/d25.jsonl` | 78 | 78 | Yes |
| Valid symmetric `2-(25,9,3)` complements & `(25,16,10)` matrices | 78/78 | 78/78 | Yes |
| Pairwise non-isomorphic (points/blocks distinguished) | 78 | 78 | Yes |
| `|Aut(D)|` matches `aut` field | 78/78 | 78/78 (0 mismatches) | Yes |
| `|Aut(D)|` distribution `{1,2,3,4,6,8,12,24}` | `{38,10,16,4,2,2,4,2}` | `{38,10,16,4,2,2,4,2}` | Yes |
| Closed under duality (`dual` & `selfdual` exact match) | 78/78 | 78/78 (0 mismatches) | Yes |
| Self-dual / dual pairs (overall) | 22 / 28 | 22 / 28 | Yes |
| Self-dual / dual pairs (designs 1–40 / 41–78) | 14 & 13 / 8 & 15 | 14 & 13 / 8 & 15 | Yes |
| Exact complement match of `d25_01..40` with `../data/spence_25-9-3.txt` | 40/40 | 40/40 | Yes |
| 2-rank of `(25,16,10)` incidence matrices | 12 (all 78) | 12 (all 78; complements have 2-rank 13) | Yes |

- **Literature check:** R. H. F. Denniston, *"Enumeration of symmetric designs (25, 9, 3)"*, Annals of Discrete Mathematics 15 (1982), 111–127, established that there are exactly 78 non-isomorphic symmetric `2-(25,9,3)` designs (subsequently verified computationally by E. Spence).

---

## Check C: Design 2 Signings and Classes — PASS

Scripts: `src/bw25_colsolve.c` (column-oriented star-DFS solver) + `src/check_design2.py` (explicit group-action orbit classification, independent of the first implementation's double-cover `labelg` method). Stored solutions: `out/d25_02_col_sols.txt`.

| Quantity | First implementation | Second implementation | Match |
|---|---|---|---|
| Gauge-distinct balanced signings of `d25_02` | 64 | 64 (at `root_col=9` in 0.70 s and `root_col=0` in 15.11 s) | Yes |
| Exact set match with `../data/d25_02_signings.jsonl` and `_E2.jsonl` | 64/64 | 64/64 (after re-normalizing to root-0 BFS tree) | Yes |
| `|Aut(d25_02)|` and `|Aut U AntiAut|` | 8 and 16 | 8 and 16 (every permutation verified directly on `D`) | Yes |
| Classes under `Aut(D)` + row/col negations | 16 (size 4 each) | 16 (size 4 each) | Yes |
| Classes under `Aut(D)` + transposition + row/col negations | 8 (0 self-transpose) | 8 (size 8 each, 0 self-transpose) | Yes |
| Archived matrices passing exact integer check `M M^T = M^T M = 16 I` | all | `bw25_classes` 16/16, `d25_02_reps*` 16/16, `d25_02_signings*` 64/64, `d25_signed0` 1/1 | Yes |
| `../data/bw25_classes.jsonl` covers all 16 classes & exact 8 transpose pairs | 16 & 8 | 16 distinct `Aut`-orbits, `pair` field matches our 8 transposition orbits 1-to-1 | Yes |

---

## Check D: All 78 Designs (Including the 77 Negative Verdicts) — PASS

### D(i) Mathematical and code review of `../src/rowsearch.c` / `../src/rowsearch2.c`

Let `D` be the `25 x 25` incidence matrix of a symmetric `2-(25,16,10)` design (`400` incidences), and write a candidate signing as `M_{ic} = (-1)^{n_{ic}}` for `D_{ic} = 1` with `n_{ic} in GF(2)`.

1. **Row and column orthogonality:** `M M^T = 16 I` iff every pair of distinct rows disagrees on exactly `lambda/2 = 5` of their `10` common columns. Over `Q`, `M (M^T / 16) = I` implies `(M^T / 16) M = I`, so `M^T M = 16 I` holds automatically, forcing every pair of distinct columns to disagree on exactly `5` of their `10` common rows.
2. **de Launey (1992) parity system:** Since `5 = 1 (mod 2)`, every balanced signing satisfies all `C(25,2) + C(25,2) = 600` linear equations over `GF(2)` stating that the sum of the `20` sign bits on the common support of any row pair or column pair equals `1 (mod 2)`.
3. **Tree gauge normal form:** The bipartite incidence graph of `D` is connected (every point and block has degree 16, and any two points share 10 blocks). Row and column sign flips (`n_{ic} -> n_{ic} xor alpha_i xor beta_c`) preserve orthogonality. Fixing any spanning tree `T` (49 edges) and setting `alpha_{r_0} = 0` determines unique `alpha_i, beta_c` forcing `n_{ic} = 0` on all `(i, c) in T`. Thus balanced signings in `T`-normal form are in exact bijection with gauge-equivalence classes of balanced signings, and every such signing lies in the affine solution space `n_0 + U subset GF(2)^400` of the `600` parity equations plus `49` tree equations (which has `dim U = 75` for all 78 designs).
4. **Echelonization and exhaustive traversal:** Given any row order `r_0, ..., r_24`, `../src/rowsearch_prep.py` performs Gaussian elimination on a basis of `U` with pivots ordered so earlier rows occupy higher bits, yielding a basis partitioned into `levels[0..24]` where every vector in `levels[p]` vanishes on rows `r_0, ..., r_{p-1}`. Hence every `x in n_0 + U` has a unique representation `x = n_0 xor sum_p v_p` with `v_p in span(levels[p])`, and row `r_p` is fully determined once levels `0..p` are chosen. `../src/rowsearch.c` enumerates all `2^{delta_p}` combinations at each level `p`, pruning solely when `popcount((r xor X[s]) & cm[s][p]) != 5` for some `s < p`, and `../src/rowsearch2.c` walks the identical search tree while caching per-`base` subsets of level-`p` combinations that pass rows `r_0` and `r_1`.
5. **Implementation review:** Line-by-line review of `../src/rowsearch_prep.py`, `../src/rowsearch.c`, and `../src/rowsearch2.c` found no mathematical gap, bit-width overflow (`V=25 < 32`, `MAXD=16` fits `uint16_t` masks `0..65535`), premature `complete=1` bug, or OpenMP data race (`get_list` uses lock + acquire/release atomic publication on `lready[p][key]`, and `free_lists` runs outside the parallel region). `../out/rowsearch_status.jsonl` confirms all 78 designs have complete runs under both `rowsearch` and `rowsearch2` across at least 2 distinct roots.

### D(ii) Second solver (`src/bw25_colsolve.c`) and validation

Written standalone in C (`src/bw25_colsolve.c`), differing from the first implementation in orientation, tree, linear algebra, and search engine:
- Reads `../data/d25.jsonl` directly (no Python preparation or shared input format).
- **Column-by-column** orientation checking `M^T M = 16 I` directly.
- **Star-DFS spanning tree** rooted at a column `c_0` (16 star edges in reverse row order + reverse-order DFS for the remaining 33 vertices), verified acyclic and spanning by union-find.
- Independent 400-bit `GF(2)` RREF solver verifying all 649 equations on `x_0`, basis, and column-echelonized basis inside C before searching (summary over all 78 designs in `out/prep_all78.txt`).
- POSIX `pthreads` + optional ARM64 4-wide SIMD vectorized filtering (with portable scalar `__builtin_popcount` fallback on other architectures) against the first 3–4 fixed columns (no 65536-entry cache).
- Full integer verification of `M M^T = 16 I`, `M^T M = 16 I`, and `support(M) = D` for every solution.

Validation results (all PASS):
- `d25_02` (`root_col=9`): `SAT`, `64` solutions (0.70 s); `d25_02` (`root_col=0`): `SAT`, `64` solutions (15.11 s).
- `d25_01` (`root_col=9`): `UNSAT`, `0` solutions (0.56 s).
- Planted controls (`out/planted_controls.jsonl`, seed `20261130`, random row & column permutations): 4 permuted copies of `d25_02` gave `64, 64, 64, 64` solutions (0.71–1.49 s); 2 permuted copies of `d25_01` gave `0, 0` solutions (0.39–1.39 s).

### D(iii) Runs across all 78 designs (`d25_01`, all 52 search-only, and all remaining 25)

Execution order (`src/run_check_d.sh`): `d25_01` first, then all 52 "search-only" designs in a deterministic random permutation generated by `random.Random(20261130)` (covering `|Aut| = 1`, `|Aut| = 2`, and `|Aut| = 3`), followed by the remaining 25 designs (`d25_02` and the 24 other CMS-confirmed designs). Runs 1–9 used 4 threads; runs 10–78 used 6 threads. Stored log and summary: `out/check_d_results.log`, `out/check_d_summary.tsv`.

- **Completion:** **78 of 78 designs finished** (`77/77` negative verdicts + `d25_02`).
- **Agreement:** **78 of 78 exact agreement** (`0` disagreements): `d25_02` = `SAT` (`64` signings, all verified in exact integers); all 77 other designs (including all 52 search-only designs) = `UNSAT` (`0` signings).
- **Totals:** `4,092.2 s` (`68.20 min`) total solve time (`4,006.3 s` / `66.77 min` for the 52 search-only designs); `7,187,102,001,806` (`7.187` trillion) candidates evaluated.

| Design | `|Aut|` | First-impl. support | Exec # | Root col | Verdict | Sols | Runtime (s) | Threads | Candidates | Agreement |
|---|---|---|---|---|---|---|---|---|---|---|
| `d25_01` | 8 | CMS+search | 1 | 9 | UNSAT | 0 | 0.56 | 4 | 919,826,545 | PASS |
| `d25_02` | 8 | CMS+search | 54 | 9 | SAT | 64 | 0.44 | 6 | 794,173,923 | PASS |
| `d25_03` | 24 | CMS+search | 55 | 2 | UNSAT | 0 | 0.34 | 6 | 614,031,087 | PASS |
| `d25_04` | 24 | CMS+search | 56 | 2 | UNSAT | 0 | 0.27 | 6 | 495,179,005 | PASS |
| `d25_05` | 4 | CMS+search | 57 | 9 | UNSAT | 0 | 0.68 | 6 | 1,458,446,375 | PASS |
| `d25_06` | 12 | CMS+search | 58 | 19 | UNSAT | 0 | 0.74 | 6 | 1,321,624,131 | PASS |
| `d25_07` | 4 | CMS+search | 59 | 9 | UNSAT | 0 | 0.62 | 6 | 1,349,710,309 | PASS |
| `d25_08` | 12 | CMS+search | 60 | 9 | UNSAT | 0 | 0.39 | 6 | 767,827,137 | PASS |
| `d25_09` | 12 | CMS+search | 61 | 9 | UNSAT | 0 | 1.31 | 6 | 2,456,642,433 | PASS |
| `d25_10` | 12 | CMS+search | 62 | 9 | UNSAT | 0 | 1.31 | 6 | 2,446,385,793 | PASS |
| `d25_11` | 4 | CMS+search | 63 | 17 | UNSAT | 0 | 1.17 | 6 | 2,284,932,857 | PASS |
| `d25_12` | 4 | CMS+search | 64 | 9 | UNSAT | 0 | 1.37 | 6 | 2,493,178,817 | PASS |
| `d25_13` | 2 | CMS+search | 65 | 9 | UNSAT | 0 | 1.14 | 6 | 2,423,510,333 | PASS |
| `d25_14` | 2 | CMS+search | 66 | 9 | UNSAT | 0 | 1.13 | 6 | 1,955,049,281 | PASS |
| `d25_15` | 2 | CMS+search | 67 | 9 | UNSAT | 0 | 0.88 | 6 | 1,627,406,005 | PASS |
| `d25_16` | 2 | CMS+search | 68 | 9 | UNSAT | 0 | 0.96 | 6 | 1,750,021,569 | PASS |
| `d25_17` | 6 | CMS+search | 69 | 9 | UNSAT | 0 | 2.11 | 6 | 3,863,698,753 | PASS |
| `d25_18` | 2 | CMS+search | 70 | 9 | UNSAT | 0 | 2.44 | 6 | 4,280,172,817 | PASS |
| `d25_19` | 2 | search-only | 40 | 9 | UNSAT | 0 | 1.14 | 6 | 1,740,494,593 | PASS |
| `d25_20` | 2 | CMS+search | 71 | 9 | UNSAT | 0 | 0.95 | 6 | 1,773,900,593 | PASS |
| `d25_21` | 2 | CMS+search | 72 | 9 | UNSAT | 0 | 1.82 | 6 | 4,280,143,025 | PASS |
| `d25_22` | 6 | CMS+search | 73 | 9 | UNSAT | 0 | 2.20 | 6 | 3,863,360,257 | PASS |
| `d25_23` | 2 | CMS+search | 74 | 9 | UNSAT | 0 | 1.02 | 6 | 1,749,579,769 | PASS |
| `d25_24` | 2 | CMS+search | 75 | 9 | UNSAT | 0 | 1.10 | 6 | 1,920,902,393 | PASS |
| `d25_25` | 3 | search-only | 14 | 16 | UNSAT | 0 | 41.12 | 6 | 76,658,526,931 | PASS |
| `d25_26` | 3 | search-only | 25 | 11 | UNSAT | 0 | 38.68 | 6 | 66,509,665,077 | PASS |
| `d25_27` | 3 | search-only | 50 | 3 | UNSAT | 0 | 4.14 | 6 | 6,930,366,641 | PASS |
| `d25_28` | 3 | search-only | 33 | 3 | UNSAT | 0 | 3.97 | 6 | 6,926,678,901 | PASS |
| `d25_29` | 3 | search-only | 46 | 19 | UNSAT | 0 | 24.40 | 6 | 38,267,175,595 | PASS |
| `d25_30` | 3 | search-only | 38 | 10 | UNSAT | 0 | 153.58 | 6 | 236,571,814,103 | PASS |
| `d25_31` | 3 | search-only | 6 | 3 | UNSAT | 0 | 114.97 | 4 | 162,996,598,467 | PASS |
| `d25_32` | 3 | search-only | 52 | 3 | UNSAT | 0 | 7.71 | 6 | 11,411,136,096 | PASS |
| `d25_33` | 3 | search-only | 12 | 0 | UNSAT | 0 | 551.19 | 6 | 1,114,926,748,560 | PASS |
| `d25_34` | 3 | search-only | 42 | 0 | UNSAT | 0 | 120.95 | 6 | 184,581,718,635 | PASS |
| `d25_35` | 3 | search-only | 11 | 9 | UNSAT | 0 | 158.73 | 6 | 308,277,192,849 | PASS |
| `d25_36` | 3 | search-only | 23 | 7 | UNSAT | 0 | 1273.13 | 6 | 2,346,509,200,308 | PASS |
| `d25_37` | 3 | search-only | 39 | 24 | UNSAT | 0 | 7.43 | 6 | 11,263,228,293 | PASS |
| `d25_38` | 3 | search-only | 4 | 10 | UNSAT | 0 | 93.03 | 4 | 119,471,526,729 | PASS |
| `d25_39` | 3 | search-only | 37 | 19 | UNSAT | 0 | 176.41 | 6 | 311,644,322,446 | PASS |
| `d25_40` | 3 | search-only | 34 | 24 | UNSAT | 0 | 5.94 | 6 | 10,638,314,784 | PASS |
| `d25_41` | 1 | search-only | 9 | 0 | UNSAT | 0 | 91.82 | 4 | 130,924,776,310 | PASS |
| `d25_42` | 1 | search-only | 30 | 9 | UNSAT | 0 | 38.32 | 6 | 65,350,075,142 | PASS |
| `d25_43` | 1 | search-only | 47 | 10 | UNSAT | 0 | 38.78 | 6 | 62,473,248,877 | PASS |
| `d25_44` | 1 | search-only | 10 | 23 | UNSAT | 0 | 18.76 | 6 | 38,445,068,534 | PASS |
| `d25_45` | 1 | search-only | 49 | 15 | UNSAT | 0 | 34.75 | 6 | 62,416,751,202 | PASS |
| `d25_46` | 1 | search-only | 48 | 1 | UNSAT | 0 | 2.25 | 6 | 3,547,292,243 | PASS |
| `d25_47` | 1 | search-only | 19 | 23 | UNSAT | 0 | 65.08 | 6 | 120,579,736,254 | PASS |
| `d25_48` | 1 | search-only | 35 | 24 | UNSAT | 0 | 33.66 | 6 | 62,369,366,428 | PASS |
| `d25_49` | 1 | search-only | 32 | 12 | UNSAT | 0 | 8.39 | 6 | 15,018,999,829 | PASS |
| `d25_50` | 1 | search-only | 31 | 10 | UNSAT | 0 | 93.16 | 6 | 170,932,350,836 | PASS |
| `d25_51` | 1 | search-only | 17 | 22 | UNSAT | 0 | 5.19 | 6 | 9,167,676,558 | PASS |
| `d25_52` | 1 | search-only | 28 | 14 | UNSAT | 0 | 4.76 | 6 | 8,441,019,231 | PASS |
| `d25_53` | 1 | CMS+search | 76 | 12 | UNSAT | 0 | 18.55 | 6 | 34,179,157,334 | PASS |
| `d25_54` | 1 | search-only | 16 | 20 | UNSAT | 0 | 20.39 | 6 | 38,121,841,122 | PASS |
| `d25_55` | 1 | search-only | 18 | 0 | UNSAT | 0 | 21.17 | 6 | 38,000,443,479 | PASS |
| `d25_56` | 1 | search-only | 13 | 0 | UNSAT | 0 | 113.33 | 6 | 223,177,551,252 | PASS |
| `d25_57` | 1 | search-only | 29 | 1 | UNSAT | 0 | 1.69 | 6 | 2,972,379,062 | PASS |
| `d25_58` | 1 | search-only | 8 | 1 | UNSAT | 0 | 1.31 | 4 | 1,855,531,807 | PASS |
| `d25_59` | 1 | search-only | 15 | 12 | UNSAT | 0 | 20.65 | 6 | 39,574,825,984 | PASS |
| `d25_60` | 1 | search-only | 2 | 9 | UNSAT | 0 | 51.93 | 4 | 66,216,031,595 | PASS |
| `d25_61` | 1 | search-only | 24 | 1 | UNSAT | 0 | 1.99 | 6 | 3,466,523,154 | PASS |
| `d25_62` | 1 | search-only | 51 | 12 | UNSAT | 0 | 24.82 | 6 | 39,117,154,166 | PASS |
| `d25_63` | 1 | CMS+search | 77 | 23 | UNSAT | 0 | 21.08 | 6 | 39,136,949,235 | PASS |
| `d25_64` | 1 | search-only | 26 | 8 | UNSAT | 0 | 33.36 | 6 | 55,023,495,709 | PASS |
| `d25_65` | 1 | search-only | 27 | 15 | UNSAT | 0 | 70.51 | 6 | 119,371,160,919 | PASS |
| `d25_66` | 1 | search-only | 43 | 13 | UNSAT | 0 | 41.39 | 6 | 65,579,181,504 | PASS |
| `d25_67` | 1 | search-only | 22 | 13 | UNSAT | 0 | 22.09 | 6 | 38,154,047,422 | PASS |
| `d25_68` | 1 | search-only | 45 | 22 | UNSAT | 0 | 6.56 | 6 | 9,339,546,370 | PASS |
| `d25_69` | 1 | search-only | 44 | 23 | UNSAT | 0 | 25.20 | 6 | 39,762,467,005 | PASS |
| `d25_70` | 1 | search-only | 20 | 1 | UNSAT | 0 | 1.96 | 6 | 3,443,606,684 | PASS |
| `d25_71` | 1 | search-only | 41 | 1 | UNSAT | 0 | 2.30 | 6 | 3,566,694,909 | PASS |
| `d25_72` | 1 | CMS+search | 78 | 23 | UNSAT | 0 | 21.29 | 6 | 38,409,059,427 | PASS |
| `d25_73` | 1 | search-only | 21 | 10 | UNSAT | 0 | 9.33 | 6 | 17,430,836,528 | PASS |
| `d25_74` | 1 | search-only | 36 | 12 | UNSAT | 0 | 17.57 | 6 | 32,307,743,765 | PASS |
| `d25_75` | 1 | search-only | 53 | 10 | UNSAT | 0 | 102.43 | 6 | 178,463,938,909 | PASS |
| `d25_76` | 1 | search-only | 3 | 14 | UNSAT | 0 | 194.95 | 4 | 235,815,220,409 | PASS |
| `d25_77` | 1 | search-only | 7 | 1 | UNSAT | 0 | 2.42 | 4 | 3,393,141,469 | PASS |
| `d25_78` | 1 | search-only | 5 | 22 | UNSAT | 0 | 7.50 | 4 | 9,342,698,928 | PASS |

---

## Check E: Lifts to `Z_10` and `D_5` — PASS

### Mathematical assessment of the encoding

Let `D` be a symmetric `2-(25,16,10)` design and `G` a group of order `lambda = 10`. A regular `G`-cover of the Levi graph of `D` has 250 points `(i, a)` and 250 lines `(c, b)` (`a, b in G`), with `(i, a)` incident to `(c, a * g_{ic})` for each incidence `(i, c)`.
- **Girth 6 equivalence:** Since the cover is bipartite and 16-regular on 500 vertices (below the bipartite Moore bound `2(1 + 16 + 16*15 + 16*15^2) = 7714` for girth 8), girth equals 6 iff there are no 4-cycles. No two points in the same fibre share a line. Distinct points `(i, a)` and `(j, a')` (`i != j`) share a cover line over common block `c` iff `a * g_{ic} = a' * g_{jc}`, i.e. `g_{ic} g_{jc}^{-1} = a^{-1} a'`. Thus there are no 4-cycles iff for every `i < j`, the 10 products `{g_{ic} g_{jc}^{-1} : c in C_{ij}}` are pairwise distinct (equivalently each `d in G` occurs once). `../src/cover_encode.py` (`encode_balanced` with `r = 1`) encodes exactly this condition.
- **Gauge normalization (including non-abelian `D_5`):** Relabelling `(i, a) -> (i, a u_i)` and `(c, b) -> (c, b v_c)` replaces `g_{ic}` by `u_i^{-1} g_{ic} v_c`, yielding an isomorphic regular `G`-cover. Traversing any spanning tree `T` fixes unique `u_i, v_c` (with `u_0 = e`) making `g_{ic} = e` on `T`. Under the unique surjection `pi: G -> G/ker = Z_2`, this maps to a balanced `Z_2`-signing in `T`-normal form.
- **Symmetry breaking (`autbreak=True`):** `encode_balanced` restricts one non-tree edge to its least `Aut(G)`-orbit representative. In `lift:` mode, where `pi(g_{ic})` is fixed, applying `phi in Aut(G)` preserves `pi(g_{ic})` **only if `phi(ker) = ker`**. Direct verification confirms that `ker` is the **unique** subgroup of index 2 in both `Z_10` (the even residues `= Z_5`) and `D_5` (the rotation subgroup `<r> = Z_5`), so `ker` is characteristic and `autbreak=True` is sound for both groups.
- **Tree-normal form check:** All 16 representatives in `../data/d25_02_reps.jsonl` vanish on all 49 edges of the root-0 BFS tree (`0` violations), so no representative is spuriously conflicted by the tree unit clauses.
- **Group tables (`../src/groups.py`):** Verified `Z10` and `D5` Cayley tables are associative with exact group structure; the second encoder (`src/lift_encode_coset.py`) uses an independently constructed `D_5` numbering (`2i + j` vs `i + 5j`), a different spanning tree (`root = 5`), **no `autbreak`**, and a half-size coset encoding (5 variables per incidence), first validated on 4-row sub-designs of `d25_02` over both `Z_10` and `D_5` (both SAT, decoded cover graphs verified 4-cycle-free with exact `Z_2` projection).

### Independent SAT + DRAT verification (`drat-trim` built from `github.com/marijnheule/drat-trim`)

All 8 instances (`src/run_check_e.py`, `out/check_e_results.jsonl`: classes `d25_02#s7` and `d25_02#s1` x groups `Z_10`, `D_5` x first and second encoders) solved with `kissat` and DRAT-checked with a freshly compiled `drat-trim`:

| Class | Group | Encoder | Vars | Clauses | CNF SHA-256 (prefix) | Matches `../out/lift_all.jsonl` | Verdict | `kissat` s | `drat-trim` s | Proof bytes | DRAT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `d25_02#s7` | `Z10` | first | 34,000 | 1,196,455 | `af21b57d042e` | Yes (exact + bytes) | UNSAT | 11.49 | 64.06 | 31,929,802 | VERIFIED |
| `d25_02#s7` | `D5` | first | 34,000 | 1,196,456 | `6062342ea590` | Yes (exact + bytes) | UNSAT | 27.24 | 86.59 | 65,510,708 | VERIFIED |
| `d25_02#s1` | `Z10` | first | 34,000 | 1,196,455 | `d5b40971266f` | Yes (exact + bytes) | UNSAT | 34.72 | 95.15 | 72,743,531 | VERIFIED |
| `d25_02#s1` | `D5` | first | 34,000 | 1,196,456 | `1bcfd4a65737` | Yes (exact + bytes) | UNSAT | 28.23 | 84.91 | 62,571,427 | VERIFIED |
| `d25_02#s7` | `Z10` | second | 17,000 | 295,449 | `61a837678ff0` | n/a (second encoder) | UNSAT | 17.46 | 17.14 | 33,429,073 | VERIFIED |
| `d25_02#s7` | `D5` | second | 17,000 | 295,449 | `070ccb0201fa` | n/a (second encoder) | UNSAT | 13.52 | 16.65 | 29,761,035 | VERIFIED |
| `d25_02#s1` | `Z10` | second | 17,000 | 295,449 | `3e06730632b6` | n/a (second encoder) | UNSAT | 31.94 | 25.99 | 71,557,338 | VERIFIED |
| `d25_02#s1` | `D5` | second | 17,000 | 295,449 | `f531407f322d` | n/a (second encoder) | UNSAT | 19.48 | 20.52 | 34,411,959 | VERIFIED |
