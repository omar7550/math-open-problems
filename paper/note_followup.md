# Follow-Up Computation on Mixed Cage Open Entries

This note describes a computation run after the main table-entries part (`paper/note_table_entries.md`, `table-entries/`, `second-check/table-entries/`). All of its files are kept separate, in `followup/`. It has its own second check, described in `second-check/followup/README.md`; the wording below follows that check.

In short:

- For 33 of the 34 exact values of the main part, every admissible order from the printed table entry to the value minus one is now refuted by two separately written encoders ($n(2,6,4) = 24$ needs no refutation), and so are 23 of its 27 raised lower bounds.
- $n(2,7,4) = 28$, with both encoder families at orders 25, 26, and 27.
- With one encoder family at the last order (one option set in this computation): $n(5,8,4) = 40$, $n(6,7,4) = 40$, $n(1,5,6) = 30$, and $n(1,3,8) = 28$. With two encoders these four entries have the lower bounds 38, 39, 28, and 26.
- Order 44 of `(11,6,4)` is refuted by both encoder families. This is a check of a published value, not a result: $n(11,6,4) = 46$ is Theorem 6.3 of the source paper.

## 1. Setting and Method

A mixed $(r, z, g)$-graph $G = (V, E, A)$ has undirected degree $r$, out-degree $z$, and in-degree $z$ at every vertex, no loops, at most one edge or arc between any pair of distinct vertices, and girth $g$ (shortest cycle length $\ge 3$ traversing edges in either direction and arcs forward). The mixed cage number $n(r, z, g)$ is the least order of a mixed $(r, z, g)$-graph (C. M. De la Cruz and M. Á. Pizaña, `arXiv:2610.14110v1`, "the source paper").

This computation builds on the main part and its second check, using the prior upper and lower bounds established there, including Section 2 and Corollary 2.2 of T. B. Jajcayová, R. Jajcay, G. Kiss, and I. Porupsánszki (*Ann. Comb.* 30 (2026), no. 3, 797–815, online 3 November 2025, `doi:10.1007/s00026-025-00788-5`) and the explicit graphs in `table-entries/certs/`.

Every lower bound obtained here is **computer-assisted, with DRAT proofs checked by `drat-trim`, dependent on the encoder**. Specifically:

- Solver: `kissat 4.0.4` (tag `rel-4.0.4`), emitting binary DRAT proofs.
- Proof checker: `drat-trim` at commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985` (`drat-trim.c` SHA-256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`), compiled with `-O2 -std=gnu99`.
- Verdict protocol: carriage returns stripped prior to parsing, requiring `drat_verdict_lines == ["s VERIFIED"]` and exact agreement of parsed variable count, clause count, and proof byte count with the generated CNF and proof files.
- Encoder families:
  1. **Primary encoder family** (unchanged from `table-entries/src/`): `table-entries/src/encoder.py` (SHA-256 `5e9aa3a01de7bf89c1870f569f4e90ff59c6858eb8599adaccc34a3f46613396`) and `table-entries/src/encoder_r1_high_g.py` (SHA-256 `1bb41902dd6e7e2bc10da06a67e5fcbe58d64b4fff03f988a9f56ec793c03349`), run under Option Set A (`--root-mode eb --sym-break lex_max --use-reversal --card-method tot`). Unlike the main part, which ran the last order of every range under two option sets, this computation ran one option set only.
  2. **Separately written encoder family** (unchanged from `second-check/table-entries/src/`): `second-check/table-entries/src/mc_encoder_plus.py` (SHA-256 `197d142b43b80ee6531a72d4f6d0716228e5f6f6c11afc67f66dfa53a0c1ca94`, inheriting from `second-check/table-entries/src/mc_encoder.py`, SHA-256 `d7dde5c9c1c8db8e2fc76f3d2c84afbdb0383dfe7263c7ead3deba34d3718f6d`) at tier T3+ (`--root eb --lex XT`, no arc reversal), and `second-check/table-entries/src/mc_encoder_walk.py` (SHA-256 `d7d463fd6fea1cab1b40ff91c166535ba7ddf927cda35014c3de5b215978dfb1`) at tier T3 (`--root eb --lex XT`, no arc reversal) for $r = 1, g \ge 6$.

An order is stated as **refuted by two encoders** only when both families finished that order with a verified DRAT proof. The two families are two separately written programs that turn "there is an $(r,z,g)$-graph on $n$ vertices" into a formula. They are not independent in every respect: both fix the tree of Theorem 3.1 of the source paper and break its automorphisms, both formulas go to the same solver, and all proofs go to the same checker. Orders below the entries printed in the source paper rest on the exhaustive searches reported there, which were not repeated.

**How the runs were made.** The 24 runs were queued by a job driver with at most four solver or checker processes at a time; per-run time limits were wall-clock limits on a machine that was also running other work. The driver was changed and restarted once during the computation (second `Driver started` line in `followup/driver.log`, at 02:13:46 UTC), so that large proof checks could run in parallel; after the restart, four proof checks were run from the proofs already saved (`RESUME_DRAT` lines: `(2,7,4)` at 27 and `(5,8,4)` at 38 with `encoder.py`, `(9,9,4)` at 52, `(10,9,4)` at 55). For these four runs the recorded solve time is the solver's CPU time; for the other twenty it is wall-clock time. The driver itself is not archived; every run can be repeated with the commands of Section 5. The stored proof-check logs (`followup/jobs/*/drat.log`) hold the last 30 non-empty lines of the checker's output after carriage returns were removed; for all 15 they begin with the first line `drat-trim` prints.

## 2. Preliminary Test on Small Known Cases

Before the main runs began, a preliminary test exercised all four encoders, binary DRAT proof checking, the decoding of satisfying assignments with all three verifiers (`table-entries/src/verifier.py`, `table-entries/src/verify_witness_bruteforce.py`, `second-check/table-entries/src/mc_graph.py`), and a 16-cube partition, on small known parameters:

- `(2,2,4)` at $n = 11$: UNSAT, DRAT VERIFIED under both `mc_encoder_plus.py` (T3+) and `encoder.py` (Option A).
- `(2,2,4)` at $n = 12$: SAT, all three verifiers PASS under both `mc_encoder_plus.py` (T3+) and `encoder.py` (Option A).
- `(1,3,6)` at $n = 14$: UNSAT, DRAT VERIFIED under both `mc_encoder_walk.py` (T3) and `encoder_r1_high_g.py` (Option A).
- `(1,2,6)` at $n = 12$: SAT, all three verifiers PASS under both `mc_encoder_walk.py` (T3) and `encoder_r1_high_g.py` (Option A).
- 16-cube 4-way pair partition on `(2,2,4)` at $n = 11$: passed an exhaustive truth-table tautology check.

The original run of this test left no log. It was repeated in the second check with the same outcome in all eight cases and the cube check (`second-check/followup/out/micro_trial_rerun.log`).

## 3. Results (`followup/results.jsonl`)

The 15 refutations took 21,084 s of solver time and 23,334 s of proof checking and produced 11.194 GB of proofs; the nine runs without an answer took another 11,904 s.

### 3.1 Order 44 of `(11,6,4)`: A Check of a Published Value

$n(11,6,4) = 46$ is Theorem 6.3 of the source paper ($r = 11 \ge 2z - 2 = 10$, so $n = 2r + 4z$). Its Table 4 prints `44+`, a computed lower bound, and its Section 7 notes that for this and three other cells the search did not reach the value known from the theorem (`45` is impossible because $r = 11$ is odd). Order 44, the one admissible order between the table and the theorem, had not been run in the main part. Both encoder families refuted it with checked DRAT proofs:

- Primary encoder (`table-entries/src/encoder.py`, Option A): UNSAT, `97,469` vars, `417,924` clauses, `0.67 s` solve, `0.77 s` check, `2.4 MB` proof, CNF `e833c2815979`, proof `e4b0988a3cc7`, `s VERIFIED`.
- Separately written encoder (`second-check/table-entries/src/mc_encoder_plus.py`, T3+): UNSAT, `411,411` vars, `866,817` clauses, `0.67 s` solve, `1.42 s` check, `4.3 MB` proof, CNF `ff1519b7d628`, proof `bd51ec9d4ea0`, `s VERIFIED`.

This agrees with the theorem. With the source paper's searches up to order 43 and the 46-vertex graph of its Theorem 2.2 (`followup/certs/witness_jj25_11_6_4_n46.json`) it gives 46 without the proof of Theorem 6.3. Nothing is claimed for this entry.

### 3.2 Second-Encoder Completion for Three Exact Values of the Main Part

The three last orders that had reached the `600 s` limit in the second check of the main part (`second-check/table-entries/README.md`) were run with `second-check/table-entries/src/mc_encoder_plus.py` at tier T3+ (`3 h` limit each). Each generated CNF has the SHA-256 that `second-check/table-entries/out/results.jsonl` records for the earlier run of the same order, and all three finished UNSAT with checked DRAT proofs, once each:

| Entry | Order | Encoder / Tier | Vars | Clauses | Solve (s) | Check (s) | Proof (MB) | CNF SHA-256 (12) | Proof SHA-256 (12) |
|---|---:|---|---:|---:|---:|---:|---:|---|---|
| `(7,8,4)` | 44 | `mc_encoder_plus.py` T3+ | 411,411 | 866,813 | 2178.44 | 3138.15 | 949.5 | `7c14f07827df` | `14218b577ecd` |
| `(9,9,4)` | 52 | `mc_encoder_plus.py` T3+ | 683,175 | 1,435,591 | 3051.46 | 3948.41 | 1192.5 | `9f7bc75ee004` | `8491267b6830` |
| `(10,9,4)` | 55 | `mc_encoder_plus.py` T3+ | 809,787 | 1,700,258 | 8078.34 | 7633.15 | 2870.3 | `e296cccd6a8e` | `ed3b557f2906` |

**Consequence:** For 33 of the 34 exact values of `paper/note_table_entries.md`, every admissible order from the printed entry to the value minus one is now refuted by both encoder families; $n(2,6,4) = 24$ needs no refutation, because its lower bound is the printed entry.

### 3.3 Second-Encoder Completion of the Raised Lower Bounds for `(8,9,4)` and `(2,5,6)`

All four remaining orders finished UNSAT with checked DRAT proofs under `second-check/table-entries/src/mc_encoder_plus.py` at tier T3+:

| Entry | Order | Encoder / Tier | Vars | Clauses | Solve (s) | Check (s) | Proof (MB) | CNF SHA-256 (12) | Proof SHA-256 (12) |
|---|---:|---|---:|---:|---:|---:|---:|---|---|
| `(8,9,4)` | 49 | `mc_encoder_plus.py` T3+ | 570,486 | 1,199,877 | 1526.79 | 2062.98 | 460.8 | `3148d1ee059b` | `575d5a7a5e2e` |
| `(2,5,6)` | 32 | `mc_encoder_plus.py` T3+ | 154,697 | 5,375,701 | 41.67 | 61.32 | 70.6 | `e88921d81651` | `9f6ffad37269` |
| `(2,5,6)` | 33 | `mc_encoder_plus.py` T3+ | 170,038 | 6,300,755 | 91.57 | 151.72 | 103.9 | `093832ee7a01` | `02acf9808800` |
| `(2,5,6)` | 34 | `mc_encoder_plus.py` T3+ | 186,356 | 7,349,864 | 416.71 | 384.92 | 193.0 | `23b9c1a55993` | `23e1cf465a46` |

**Consequence:** Both $n(8,9,4) \ge 50$ (all 12 orders `38..49`) and $n(2,5,6) \ge 35$ (all 5 orders `30..34`) are now refuted at every admissible order by both encoder families. Combined with `second-check/table-entries/README.md`, 23 of the 27 raised lower bounds of `paper/note_table_entries.md` hold with both encoder families; $n(5,6,5) \ge 64$, $n(3,4,6) \ge 46$, $n(3,5,6) \ge 48$, and $n(4,5,6) \ge 61$ still rest on the primary encoder alone.

### 3.4 Entries With One Undecided Order

Prior upper bounds were recomputed for all 14 targeted entries from the tables of the source paper, Section 2 and Corollary 2.2 of Jajcayová–Jajcay–Kiss–Porupsánszki, and the explicit graphs in `table-entries/certs/`. Every listed undecided order is strictly below the best known upper bound.

Five entries with one undecided order were refuted with checked DRAT proofs. For `(2,7,4)` both encoder families refuted it, so $n(2,7,4) = 28$. For the other four, one encoder family (one option set) refuted the last order and the second has no answer: $n(5,8,4) = 40$, $n(6,7,4) = 40$, $n(1,5,6) = 30$, and $n(1,3,8) = 28$ hold with one encoder family at the last order.

| Entry | Prior $[\text{LB}, \text{UB}]$ | Refuted order | Value | Upper bound: source and graph | Encoder families finished at this order |
|---|---|---:|---:|---|---|
| `(2,7,4)` | `[27, 28]` | 27 | **28** | `table-entries/certs/cayley_2_7_4_n28.json`: four copies of a 7-cycle with all arcs from each copy to the next (the published lexicographic-product construction with a 7-cycle in place of a graph of girth exactly 4; the best bound found in print is 32) | **Both** (`encoder.py` Option A and `mc_encoder_plus.py` T3+; orders `25, 26` also both) |
| `(5,8,4)` | `[38, 40]` | 38 | **40**, one encoder | $n(r,z,g) \le g \cdot n(r,0,g)$ for $1 \le z \le n(r,0,g)$ (Araujo-Pardo, De la Cruz, González-Moreno, *Discrete Math.* 345 (2022) 112792, `arXiv:2009.13709`), here $4 \cdot 10 = 40$; graph `followup/certs/witness_adg3_5_8_4_n40.json`; `39` impossible ($r$ odd) | **One** (`encoder.py` Option A; `mc_encoder_plus.py` T3+ without an answer at the 1800 s wall-clock limit, 1630.65 s of solver time; earlier orders `32, 34, 36` both) |
| `(6,7,4)` | `[39, 40]` | 39 | **40**, one encoder | $n(r,z,4) \le 2r + 4z$ for $r \ge 2$ (Jajcayová and Jajcay, *Art Discrete Appl. Math.* 8 (2025) #P3.03, Theorem 3.3); graph `followup/certs/witness_jj25_6_7_4_n40.json` | **One** (`encoder.py` Option A; `mc_encoder_plus.py` T3+ without an answer at the 1800 s wall-clock limit, 1689.51 s of solver time; earlier orders `31..38` both) |
| `(1,5,6)` | `[28, 30]` | 28 | **30**, one encoder | $n(1,z,g) \le N(z,g) = (z+1)(g-1)$ for odd $z$ (Theorem 4.2 of the source paper), here $N(5,6) = 30$; graph `followup/certs/witness_Mzg_1_5_6_n30.json`; `29` impossible ($r$ odd) | **One** (`encoder.py` Option A; `mc_encoder_walk.py` T3 without an answer at the 1800 s wall-clock limit, 1739.16 s of solver time; earlier orders `24, 26` both) |
| `(1,3,8)` | `[26, 28]` | 26 | **28**, one encoder | the same theorem, $N(3,8) = 28$; graph `followup/certs/witness_Mzg_1_3_8_n28.json`; `27` impossible ($r$ odd) | **One** (`encoder_r1_high_g.py` Option A; `mc_encoder_walk.py` T3 stopped after `637.25 s`, when the computation ended; earlier order `24` both) |

With one encoder family at the last order, $n(1,5,6) = 30$ and $n(1,3,8) = 28$ are the values predicted by Conjecture 2 of the source paper, and $n(6,7,4) = 40$ equals $2r + 4z$ outside the range $r \ge 2z - 2$ of its Theorem 6.3. The five graphs in `followup/certs/` (these four and the 46-vertex graph of Section 3.1) are built by `followup/src/build_upper_bound_graphs.py` from the published constructions and verified from the definition by all three verifiers; the second check rebuilt them separately.

The second check added two things for these four entries (`second-check/followup/README.md`): a refutation of `(5,8,4)` at order 38 under a second option set of the same encoder (`lex_min`, no reversal, sequential counters; proof of 897,141,466 bytes accepted by `drat-trim`), which gives that order the two option sets that the main part gave its last orders, and a test that the formulas of the primary encoders accept the published graphs at the four values under all four option sets (32 of 32). Neither is a second encoder.

A safer way to state the four one-encoder entries: $n(5,8,4) \ge 38$, $n(6,7,4) \ge 39$, $n(1,5,6) \ge 28$, and $n(1,3,8) \ge 26$ with two encoders, and equality with the published upper bounds 40, 40, 30, and 28 with one.

No satisfying assignment was found in any run of this computation.

### 3.5 Runs Without an Answer

Nine of the 24 runs ended without an answer. They are recorded as `UNKNOWN` and are evidence of nothing.

- Five reached the wall-clock limit of `1800 s`: `(3,7,4)` at $n = 30$ and `(5,7,4)` at $n = 36$ under `encoder.py` Option A (1681.43 s and 1757.98 s of solver time), and the three second-encoder attempts of Section 3.4 at `(5,8,4)` $n = 38$, `(6,7,4)` $n = 39$, and `(1,5,6)` $n = 28$. For the first two, 16-cube 4-way pair partitions on the earliest live pairs of the first excess vertex were generated and checked to be tautological (`followup/g3_3_7_4_n30_bundle_cnc_meta.json`, `followup/g3_5_7_4_n36_bundle_cnc_meta.json`), but their cubes were not run before the time limit of this computation.
- Four were stopped when the computation ended: `(7,9,4)` at $n = 48$ (`1547.28 s`), `(2,5,6)` at $n = 35$ (`674.38 s`), and `(4,6,4)` at $n = 30$ (`44.81 s`) under `encoder.py` Option A, and `(1,3,8)` at $n = 26$ under `mc_encoder_walk.py` (`637.25 s`).
- The remaining two-order entries (`(4,9,4)` at `38, 39`; `(8,9,4)` at `50, 51`; `(4,1,5)` at `32, 33`; `(1,3,9)` at `28, 30`; and `(4,6,4)` at `31`) were not reached in this computation.

### 3.6 Drafted $O(n^3)$ Separately Written Encoder (`followup/src/mc_encoder_p2.py`, Not Yet Run)

To address the explicit-cycle blow-up of `mc_encoder.py` on `(5,6,5)`, `(3,4,6)`, `(3,5,6)`, and `(4,5,6)`, `followup/src/mc_encoder_p2.py` encodes girth $\ge 5$ and $\ge 6$ in $O(n^3)$ clauses using two 2-step reachability predicates per ordered pair $(u, v)$:

- `P2(u, v)`: exists $w \ne u, v$ with `S(u, w)` and `S(w, v)`.
- `P2_A(u, v)`: exists $w \ne u, v$ with `(A(u, w) and S(w, v))` or `(S(u, w) and A(w, v))`.

Then:

- 3-cycles are forbidden by `-S(u, v) v -P2(v, u)`.
- 4-cycles with at least one arc are forbidden by `-P2_A(u, v) v -P2(v, u)` (if both paths shared the same middle vertex $w$, pair exclusivity would force both pairs $\{u, w\}$ and $\{w, v\}$ to be undirected edges, contradicting `P2_A`).
- Purely undirected 4-cycles are forbidden by a Sinz `at_most_1` counter over common edge-neighbors $w$ of each $\{u, v\}$.
- For $g = 6$, once 3-cycles are forbidden, every closed 5-walk has 5 pairwise distinct vertices (any distance-2 coincidence splits a 5-walk into a backtracking 2-walk and a 3-cycle), so 5-cycles are forbidden by `-P2(u, v) v -P2(v, w) v -S(w, u)` for $u < v, u < w, v \ne w$.

Formula sizes: `(3,4,6)` at $n = 38$ has `315,477` vars and `807,616` clauses; `(5,6,5)` at $n = 52$ has `821,998` vars and `2,061,131` clauses; `(4,5,6)` at $n = 55$ has `973,152` vars and `2,491,810` clauses. This encoder is a draft: it has not been tested against `mc_encoder.py` and no result in this repository uses it.

## 4. Combined Coverage

Combining `second-check/table-entries/README.md` and `followup/results.jsonl`:

- **Exact values with every admissible order from the printed entry to the value minus one refuted by both encoder families (34; with $n(2,6,4) = 24$, which needs none, 35):**
  `(1,9,4)=30`, **`(2,7,4)=28`**, `(2,8,4)=28`, `(2,9,4)=32`, `(3,4,4)=22`, `(3,5,4)=24`, `(3,8,4)=32`, `(3,9,4)=36`, `(4,4,4)=24`, `(4,5,4)=28`, `(4,7,4)=32`, `(4,8,4)=32`, `(5,5,4)=30`, `(5,6,4)=34`, `(5,9,4)=40`, `(6,5,4)=32`, `(6,6,4)=36`, `(7,6,4)=38`, `(7,7,4)=42`, **`(7,8,4)=46`**, `(8,6,4)=40`, `(8,7,4)=44`, `(8,8,4)=48`, `(9,7,4)=46`, `(9,8,4)=50`, **`(9,9,4)=54`**, `(10,7,4)=48`, `(10,8,4)=52`, **`(10,9,4)=56`**, `(11,8,4)=54`, `(11,9,4)=58`, `(2,6,5)=30`, `(1,4,7)=26`, `(1,4,8)=30`.
  (`(11,6,4)`: the value 46 is in print; its order 44 is now also refuted by both encoder families.)
- **Values with one encoder family at the last order (4):**
  `(5,8,4)=40`, `(6,7,4)=40`, `(1,5,6)=30`, `(1,3,8)=28` (all earlier orders of each are refuted by both families).
- **Lower bounds of the main part with both encoder families at every order (22, not counting `(2,7,4)`, which is now a value; for `(5,8,4)`, `(6,7,4)`, `(1,5,6)`, and `(1,3,8)` one encoder family also refutes the next order, see above):**
  `(3,7,4)>=30`, `(4,6,4)>=30`, `(4,9,4)>=38`, `(5,7,4)>=36`, `(5,8,4)>=38`, `(6,7,4)>=39`, `(6,8,4)>=41`, `(6,9,4)>=44`, `(7,9,4)>=48`, **`(8,9,4)>=50`**, `(3,4,5)>=36`, `(3,5,5)>=40`, `(3,6,5)>=42`, `(4,1,5)>=32`, `(4,5,5)>=49`, `(4,6,5)>=51`, `(1,5,6)>=28`, `(2,4,6)>=32`, **`(2,5,6)>=35`**, `(1,3,8)>=26`, `(1,3,9)>=28`, `(1,3,10)>=30`.

## 5. Reproduction

Each run is a formula written by one encoder program, a `kissat` run that writes a binary DRAT proof, and a `drat-trim` check. With `kissat` 4.0.4 and `drat-trim` (commit above) on `PATH`, and `R`, `Z`, `G`, `N`, `LIMIT` replaced by the values of the run (`followup/results.jsonl` records them together with the expected SHA-256 of the formula and the proof):

```bash
TMP=$(mktemp -d)
# Primary encoder, Option Set A (encoder.py)
python3 table-entries/src/encoder.py --n N --r R --z Z --g G --root-mode eb --sym-break lex_max --card-method tot --lex-pair-order row_major --use-reversal --out-cnf "$TMP/f.cnf" --out-meta "$TMP/map.json"
# Primary encoder for (1,3,8) at 26 (encoder_r1_high_g.py)
python3 -c "import sys; sys.path.insert(0, 'table-entries/src'); from pathlib import Path; from encoder_r1_high_g import R1HighGEncoder; R1HighGEncoder(n=26, z=3, g=8, sym_break='lex_max', use_reversal=True, card_method='tot').cnf.write_dimacs(Path('$TMP/f.cnf'))"
# Separately written encoder, tier T3+ (mc_encoder_plus.py), or tier T3 for r = 1, g >= 6 (mc_encoder_walk.py, same arguments)
python3 second-check/table-entries/src/mc_encoder_plus.py --n N --r R --z Z --g G --root eb --lex XT --out "$TMP/f.cnf" --map "$TMP/map.json"
# Solver and proof check
sha256sum "$TMP/f.cnf"
kissat --time=LIMIT "$TMP/f.cnf" "$TMP/proof.drat"
sha256sum "$TMP/proof.drat"
drat-trim "$TMP/f.cnf" "$TMP/proof.drat" -t 40000
rm -rf "$TMP"
```

`verify.sh` regenerates the formulas of four of the runs (`(11,6,4)` at 44 and `(2,7,4)` at 27, each with both encoder families) and compares their SHA-256 with the records; the second check regenerated all 24 and re-ran 11 of the 15 refutations, with the recorded proofs reproduced byte for byte on two machines (`second-check/followup/README.md`).

## 6. Files of This Computation

- `followup/results.jsonl` — 24 JSON lines recording every run (15 DRAT-verified UNSAT runs and 9 runs without an answer). In its `encoder_family` field and in the job names, `bundle` means the primary encoder family (`table-entries/src/`) and `audit` means the separately written encoder family (`second-check/table-entries/src/`); `host` is not a machine name
- `followup/jobs/` — per-job `enc.log`, `solver.log`, and (for the 15 refutations) `drat.log`
- `followup/driver.log` — job-queue log, as written
- `followup/certs/` — five graphs for published upper bounds, built by `followup/src/build_upper_bound_graphs.py`
- `followup/g3_3_7_4_n30_bundle_cnc_meta.json`, `followup/g3_5_7_4_n36_bundle_cnc_meta.json` — 16-cube partitions prepared for `(3,7,4)` at $n=30$ and `(5,7,4)` at $n=36$ (not run)
- `followup/src/mc_encoder_p2.py` — drafted $O(n^3)$ separately written encoder (not tested, not run)
