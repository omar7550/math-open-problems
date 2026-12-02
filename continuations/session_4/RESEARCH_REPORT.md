# Research Report: Tranche `session_4` (`mixed-cages-open-entries`)

Status: **CLOSED (session ended 2026-12-01T17:14:36Z at the 6.5 h driver wall cutoff; J1 complete, J2 complete, J5 complete with all 7 audit cubes replayed identically, J6 3-pair probe completed without progress and not continued, J7 partial with (4,6,4) n=30 audit replay complete and n=31 UNKNOWN, J8 partial with (8,9,4) n=50 refuted on primary and remaining orders UNKNOWN or proof-check interrupted, J3 partial incomplete cover, J4 not started)**

## 1. Problem Definition, Shared Assumptions, and Verification Standard

A mixed `(r, z, g)`-graph `G = (V, E, A)` has undirected degree `r`, out-degree `z`, and in-degree `z` at every vertex, no loops, at most one edge or arc between any two distinct vertices, and girth `g` (shortest cycle length `>= 3` traversing undirected edges in either direction and arcs forward). The mixed cage number `n(r, z, g)` is the least order of a mixed `(r, z, g)`-graph (C. M. De la Cruz and M. A. Pizana, arXiv:2610.14110v1).

Every lower bound established here is **computer-assisted, with DRAT proofs checked by `drat-trim`, dependent on the encoder**. All bounds start at the entry printed by the source paper; below that printed entry, the source paper's own exhaustive searches are used. Two encoder families are tracked per order: **primary** (`encoder.py`, `encoder_r1_high_g.py`) and **second** (`mc_encoder.py`, `mc_encoder_plus.py`, `mc_encoder_walk.py`, and the variant `mc_encoder_p2.py` with two-step girth clauses, audited as sound for girth 5 and 6 in `session_3/audit/AUDIT.md`). These encoder families share the forced tree of Theorem 3.1 of the source paper with its automorphisms broken, the SAT solver (`kissat 4.0.4`, commit `8af8e56f174b778aef3aa45af9f739b2a5f492c2`), and the proof checker (`drat-trim`, commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, `drat-trim.c` SHA-256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`, built with `-O2 -std=gnu99`).

- **Single uninterrupted driver:** `src/run_tranche.py` ran once without modification or restart inside one `compute-server` session (`workers = 4`, at most 2 concurrent `drat-trim` checks for proofs >= 300 MB) from `2026-12-01T10:44:34Z` to `2026-12-01T17:14:36Z` (clean exit at `--max-wall-sec 23400`). `src/queue_initial.jsonl` records the initial 32-job queue; `src/queue.jsonl` records the complete queue including dynamically appended sub-splits and audit-aligned J5/J7/J6/J8 additions (with scratch paths sanitized to `<scratch>`). `src/fill_cpu_from_logs.py` backfilled `solver_cpu_sec` in `out/results.jsonl` verbatim from `out/jobs/<tag>/solver.log` (`c process-time:`) where kissat's formatted duration column (`1s`, `2m 13s`) was not matched by the driver's initial regex.
- **Pre-launch exact-oracle micro-trial (`out/micro_trial.log`):** passed all 10 known SAT/UNSAT checks across `encoder.py`, `encoder_r1_high_g.py`, `mc_encoder_plus.py`, `mc_encoder_walk.py`, and `mc_encoder_p2.py`, plus truth-table tautology verification of a 16-cube pair partition.
- **Proof verification standard:** carriage returns stripped before parsing; `drat_rc == 0`; `drat_verdict_lines == ["s VERIFIED"]`; parsed variable count, clause count, and proof byte count verified equal to the generated CNF and proof files. Full `drat-trim` logs are stored in `out/jobs/<tag>/drat.log`. Both wall-clock solve seconds (`solve_sec`) and solver CPU seconds (`solver_cpu_sec`) are recorded separately for refuted runs and runs without an answer.
- **Cube-and-conquer standard:** an order counts as refuted only if (a) the cube set is a partition verified by truth table over its variables (and any sub-split of a cube is verified to partition that cube), (b) every cube formula is the base formula plus the unit clauses of the cube with matching base CNF SHA-256, and (c) every cube is UNSAT with a verified DRAT proof.
- **No claim rests on an UNKNOWN run or partial cube cover.** Published bounds (including values following from Theorem 6.3 of the source paper, such as `n(11,6,4) = 46`) are never claimed as results. Note also that the 28-vertex graph for `(2,7,4)` is the product construction with a 7-cycle (girth != 4), not a published bound (best bound in print: 32).

### Unchanged Encoder and Verifier Hashes (`src/`)

| File | SHA-256 |
|---|---|
| `src/encoder.py` | `5e9aa3a01de7bf89c1870f569f4e90ff59c6858eb8599adaccc34a3f46613396` |
| `src/encoder_r1_high_g.py` | `1bb41902dd6e7e2bc10da06a67e5fcbe58d64b4fff03f988a9f56ec793c03349` |
| `src/mc_encoder.py` | `d7dde5c9c1c8db8e2fc76f3d2c84afbdb0383dfe7263c7ead3deba34d3718f6d` |
| `src/mc_encoder_plus.py` | `197d142b43b80ee6531a72d4f6d0716228e5f6f6c11afc67f66dfa53a0c1ca94` |
| `src/mc_encoder_walk.py` | `d7d463fd6fea1cab1b40ff91c166535ba7ddf927cda35014c3de5b215978dfb1` |
| `src/mc_encoder_p2.py` | `886c106e7221d839ccf5b5738c0559e419374fa452598221a172e8b60ccc1b3b` |
| `src/mc_graph.py` | `d6b11c9b075eb448ae51514dbf87b7852a77e5d1e801bc81dd796a7be59d215b` |
| `src/verifier.py` | `675528d7a763399a1d87fec039be76b77697211bb8af88374e098e0408160cba` |
| `src/verify_witness_bruteforce.py` | `8677e9829ab5892dfa26120e59197a2a191fca913c5d73d810fc97f3e57a5dd2` |
| `src/canon.py` | `e7831439946aaa077ad136f2ecff7b0098c37952e8dab37c59afed1d171da0d8` |
| `src/cnc.py` | `24c706f76f001af0d4f1d8c4e9f01e7052efc5343a1290c8f4d2570faca9b48a` |

## 2. Goal J1: Second Encoder Family Variant `mc_encoder_p2.py` on the Four Large Lower Bounds

Refuted by the second encoder family in the variant `mc_encoder_p2.py` (two-step girth clauses), audited as sound for girth 5 and 6 in `session_3/audit/AUDIT.md`.

- `(3,4,6)` (`n(3,4,6) >= 46`): **COMPLETE** — every admissible order from the printed entry `38` to `45` is refuted by the primary encoder (`table-entries`) and refuted by the second encoder family in the variant `mc_encoder_p2.py` (two-step girth clauses), audited as sound for girth 5 and 6 (`n = 38` in `session_3` `h4_3_4_6_n38_p2`; `n = 40, 42, 44` here).
- `(3,5,6)` (`n(3,5,6) >= 48`): **COMPLETE** — every admissible order from the printed entry `40` to `47` is refuted by the primary encoder (`table-entries`) and refuted by the second encoder family in the variant `mc_encoder_p2.py` (two-step girth clauses), audited as sound for girth 5 and 6 (`n = 40` in `session_3` `h4_3_5_6_n40_p2`; `n = 42, 44, 46` here).
- `(5,6,5)` (`n(5,6,5) >= 64`): **COMPLETE** — every admissible order from the printed entry `52` to `63` is refuted by the primary encoder (`table-entries`) and refuted by the second encoder family in the variant `mc_encoder_p2.py` (two-step girth clauses), audited as sound for girth 5 and 6 (`n = 52` in `session_3` `h4_5_6_5_n52_p2`; `n = 54, 56, 58, 60, 62` here).
- `(4,5,6)` (`n(4,5,6) >= 61`): **COMPLETE** — every admissible order from the printed entry `55` to `60` is refuted by the primary encoder (`table-entries`) and refuted by the second encoder family in the variant `mc_encoder_p2.py` (two-step girth clauses), audited as sound for girth 5 and 6 (`n = 55` in `session_3` `h4_4_5_6_n55_p2`; `n = 56, 57, 58, 59, 60` here).

| Entry | Order | Encoder | Vars | Clauses | Wall (s) | CPU (s) | Check (s) | Proof (MB) | Proof bytes | CNF SHA-256 (12) | Proof SHA-256 (12) | Status |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| `(3,4,6)` | 40 | second (`mc_encoder_p2.py`) | 368,883 | 944,327 | 0.92 | 0.90 | 1.97 | 6.4 | 6,425,982 | `d349f42e51d6` | `dff1ffee1f50` | VERIFIED |
| `(3,4,6)` | 42 | second (`mc_encoder_p2.py`) | 427,985 | 1,095,610 | 8.18 | 8.15 | 3.63 | 7.4 | 7,374,021 | `359b01b058d4` | `dfbaaa3dc6fb` | VERIFIED |
| `(3,4,6)` | 44 | second (`mc_encoder_p2.py`) | 493,071 | 1,262,201 | 41.48 | 41.43 | 129.51 | 37.5 | 37,523,955 | `da2de04d438c` | `ddece92eda46` | VERIFIED |
| `(3,5,6)` | 42 | second (`mc_encoder_p2.py`) | 427,985 | 1,095,612 | 1.23 | 1.19 | 2.33 | 7.5 | 7,453,929 | `f768deadb9ef` | `031052bfef9d` | VERIFIED |
| `(3,5,6)` | 44 | second (`mc_encoder_p2.py`) | 493,071 | 1,262,203 | 5.47 | 5.44 | 5.37 | 8.6 | 8,591,269 | `2d3f43a7ed66` | `bce81aa875dc` | VERIFIED |
| `(3,5,6)` | 46 | second (`mc_encoder_p2.py`) | 564,429 | 1,444,838 | 38.93 | 38.89 | 153.82 | 37.2 | 37,199,529 | `c94ad081608b` | `ff3923005277` | VERIFIED |
| `(5,6,5)` | 54 | second (`mc_encoder_p2.py`) | 921,456 | 2,310,290 | 1.87 | 1.83 | 3.73 | 10.3 | 10,266,027 | `5b9b05af2f86` | `6c08f09337cc` | VERIFIED |
| `(5,6,5)` | 56 | second (`mc_encoder_p2.py`) | 1,028,626 | 2,578,749 | 3.43 | 3.41 | 4.43 | 11.2 | 11,206,571 | `57b5912efcb2` | `a4e5cec5b45d` | VERIFIED |
| `(5,6,5)` | 58 | second (`mc_encoder_p2.py`) | 1,143,796 | 2,867,228 | 8.94 | 8.90 | 6.67 | 12.1 | 12,090,064 | `7a7311a5b3da` | `37e330ce1cd5` | VERIFIED |
| `(5,6,5)` | 60 | second (`mc_encoder_p2.py`) | 1,267,254 | 3,176,447 | 54.96 | 54.90 | 18.59 | 14.2 | 14,158,912 | `9153045c2bd6` | `96fb0c1fc969` | VERIFIED |
| `(5,6,5)` | 62 | second (`mc_encoder_p2.py`) | 1,399,288 | 3,507,126 | 139.05 | 138.98 | 571.73 | 111.5 | 111,497,718 | `ab185bb7fce9` | `6f0cb6168e5c` | VERIFIED |
| `(4,5,6)` | 56 | second (`mc_encoder_p2.py`) | 1,027,701 | 2,631,413 | 1.62 | 1.59 | 5.12 | 18.8 | 18,790,791 | `b402df1d4436` | `d152c9ee352e` | VERIFIED |
| `(4,5,6)` | 57 | second (`mc_encoder_p2.py`) | 1,084,250 | 2,776,131 | 1.72 | 1.68 | 5.17 | 19.7 | 19,658,851 | `289830044c00` | `6d0127fd0ae9` | VERIFIED |
| `(4,5,6)` | 58 | second (`mc_encoder_p2.py`) | 1,142,835 | 2,926,056 | 1.92 | 1.87 | 6.47 | 20.2 | 20,177,010 | `0ea39e6e9edf` | `33a7b21e4af3` | VERIFIED |
| `(4,5,6)` | 59 | second (`mc_encoder_p2.py`) | 1,203,492 | 3,081,280 | 2.37 | 2.34 | 6.87 | 21.0 | 21,035,862 | `21a95c25175b` | `d3e68dfc0706` | VERIFIED |
| `(4,5,6)` | 60 | second (`mc_encoder_p2.py`) | 1,266,257 | 3,241,895 | 6.69 | 6.64 | 10.37 | 21.9 | 21,879,902 | `5166f4e7ad43` | `d0cea4ced9be` | VERIFIED |

## 3. Complete Cube-and-Conquer Covers (Per-Cube Provenance)

### J2: (5,7,4) n=36 (primary, `encoder.py`) — COMPLETE COVER

- Partition file: `out/j2_5_7_4_n36_primary_cnc_meta.json` (`22` cubes, truth-table tautology verified: `True`)
- Base CNF SHA-256: `75e0273359348a89e86cc89ec2e38c3ce7e1f323d607d9165c63f3e02474f79b` (`60,350` variables, `235,165` clauses)

| Cube idx | Session | Verified run tag | Wall (s) | CPU (s) | Check (s) | Proof (MB) | Proof bytes | Literals |
|---:|---|---|---:|---:|---:|---:|---:|---|
| 00 | session_3 | `h2_5_7_4_n36_bundle_cnc_c00` | 0.07 | — | 0.32 | 0.0 | 48,100 | `[26, 60]` |
| 01 | session_3 | `h2_5_7_4_n36_bundle_cnc_c01` | 0.07 | — | 0.32 | 0.0 | 48,100 | `[26, -60, 691]` |
| 02 | session_3 | `h2_5_7_4_n36_bundle_cnc_c02` | 0.06 | — | 0.27 | 0.0 | 48,100 | `[26, -60, -691, 1542]` |
| 03 | session_3 | `h2_5_7_4_n36_bundle_cnc_c03` | 0.07 | — | 0.27 | 0.0 | 48,100 | `[26, -60, -691, -1542]` |
| 04 | session_3 | `h2_5_7_4_n36_bundle_cnc_c04` | 0.07 | — | 0.32 | 0.1 | 50,420 | `[-26, 656, 60]` |
| 05 | session_3 | `h2_5_7_4_n36_bundle_cnc_c05` | 0.13 | — | 0.32 | 0.1 | 50,420 | `[-26, 656, -60, 691]` |
| 06 | session_3 | `h2_5_7_4_n36_bundle_cnc_c06` | 672.18 | — | 475.88 | 475.7 | 475,696,976 | `[-26, 656, -60, -691, 1542]` |
| 07 | session_4 | `j2_5_7_4_n36_primary_cnc_c07_s0_t0` | 1002.74 | 1002.58 | 805.35 | 686.2 | 686,213,059 | `[-26, 656, -60, -691, -1542, 99, 131]` |
| 08 | session_4 | `j2_5_7_4_n36_primary_cnc_c07_s0_t1` | 316.90 | 316.82 | 301.55 | 238.7 | 238,697,016 | `[-26, 656, -60, -691, -1542, 99, -131, 767]` |
| 09 | session_4 | `j2_5_7_4_n36_primary_cnc_c07_s0_t2` | 199.17 | 199.13 | 168.60 | 165.6 | 165,587,894 | `[-26, 656, -60, -691, -1542, 99, -131, -767, 1754]` |
| 10 | session_4 | `j2_5_7_4_n36_primary_cnc_c07_s0_t3` | 196.95 | 196.89 | 174.13 | 165.0 | 165,002,374 | `[-26, 656, -60, -691, -1542, 99, -131, -767, -1754]` |
| 11 | session_3 | `h2_5_7_4_n36_bundle_cnc_c07_s1` | 417.00 | — | 287.94 | 333.1 | 333,123,299 | `[-26, 656, -60, -691, -1542, -99, 732]` |
| 12 | session_3 | `h2_5_7_4_n36_bundle_cnc_c07_s2` | 378.56 | — | 281.34 | 306.1 | 306,051,126 | `[-26, 656, -60, -691, -1542, -99, -732, 1753]` |
| 13 | session_3 | `h2_5_7_4_n36_bundle_cnc_c07_s3` | 588.61 | — | 383.11 | 486.1 | 486,148,781 | `[-26, 656, -60, -691, -1542, -99, -732, -1753]` |
| 14 | session_3 | `h2_5_7_4_n36_bundle_cnc_c08` | 0.07 | — | 0.40 | 0.0 | 49,271 | `[-26, -656, 1541, 60]` |
| 15 | session_3 | `h2_5_7_4_n36_bundle_cnc_c09` | 0.07 | — | 0.37 | 0.0 | 49,271 | `[-26, -656, 1541, -60, 691]` |
| 16 | session_3 | `h2_5_7_4_n36_bundle_cnc_c10` | 0.07 | — | 0.35 | 0.0 | 49,271 | `[-26, -656, 1541, -60, -691, 1542]` |
| 17 | session_3 | `h2_5_7_4_n36_bundle_cnc_c11` | 0.07 | — | 0.37 | 0.0 | 49,271 | `[-26, -656, 1541, -60, -691, -1542]` |
| 18 | session_3 | `h2_5_7_4_n36_bundle_cnc_c12` | 0.07 | — | 0.32 | 0.0 | 49,271 | `[-26, -656, -1541, 60]` |
| 19 | session_3 | `h2_5_7_4_n36_bundle_cnc_c13` | 0.07 | — | 0.38 | 0.0 | 49,271 | `[-26, -656, -1541, -60, 691]` |
| 20 | session_3 | `h2_5_7_4_n36_bundle_cnc_c14` | 44.20 | — | 23.87 | 27.0 | 27,010,672 | `[-26, -656, -1541, -60, -691, 1542]` |
| 21 | session_3 | `h2_5_7_4_n36_bundle_cnc_c15` | 21.86 | — | 18.42 | 21.3 | 21,318,205 | `[-26, -656, -1541, -60, -691, -1542]` |

### J5: (3,7,4) n=30 (second, `mc_encoder_plus.py`, audit 7-cube partition) — COMPLETE COVER

- Partition file: `out/j5_3_7_4_n30_audit7_cnc_meta.json` (`7` cubes, truth-table tautology verified: `True`)
- Base CNF SHA-256: `1b9d84d8e2ef435f8b96d51dd779873d37c5ec2a4b286363a34a50c0c6f4037a` (`127,862` variables, `271,390` clauses)

| Cube idx | Session | Verified run tag | Wall (s) | CPU (s) | Check (s) | Proof (MB) | Proof bytes | Literals |
|---:|---|---|---:|---:|---:|---:|---:|---|
| 00 | session_4 | `j5_3_7_4_n30_audit7_cnc_c0_457_1075` | 0.06 | 0.05 | 0.37 | 0.2 | 197,271 | `[457, 1075]` |
| 01 | session_4 | `j5_3_7_4_n30_audit7_cnc_c1_457_m1075` | 0.07 | 0.05 | 0.32 | 0.2 | 197,271 | `[457, -1075]` |
| 02 | session_4 | `j5_3_7_4_n30_audit7_cnc_c2_m457_1075` | 263.62 | 263.58 | 336.71 | 238.3 | 238,280,922 | `[-457, 1075]` |
| 03 | session_4 | `j5_3_7_4_n30_audit7_cnc_c3_m457_m1075_77` | 445.67 | 445.60 | 483.26 | 352.7 | 352,688,760 | `[-457, -1075, 77]` |
| 04 | session_4 | `j5_3_7_4_n30_audit7_cnc_c4_m457_m1075_m77_515` | 660.97 | 660.84 | 686.68 | 554.7 | 554,742,490 | `[-457, -1075, -77, 515]` |
| 05 | session_4 | `j5_3_7_4_n30_audit7_cnc_c5_m457_m1075_m77_m515_1076` | 2340.66 | 2340.29 | 2152.50 | 1768.5 | 1,768,531,010 | `[-457, -1075, -77, -515, 1076]` |
| 06 | session_4 | `j5_3_7_4_n30_audit7_cnc_c6_m457_m1075_m77_m515_m1076` | 3979.16 | 3978.90 | 5369.71 | 2796.6 | 2,796,635,984 | `[-457, -1075, -77, -515, -1076]` |

## 4. Audit Proof Replay Comparisons (J5 and J7)

| Goal / Item | Cube / Instance | Audit proof bytes | Audit proof SHA-256 (12) | Our tag | Our proof bytes | Our proof SHA-256 (12) | Identical proof |
|---|---|---:|---|---|---:|---|---|
| J5 cube 0 | `[457, 1075]` | 197,271 | `5e750cecc0b6` | `j5_3_7_4_n30_audit7_cnc_c0_457_1075` | 197,271 | `5e750cecc0b6` | **yes** |
| J5 cube 1 | `[457, -1075]` | 197,271 | `5e750cecc0b6` | `j5_3_7_4_n30_audit7_cnc_c1_457_m1075` | 197,271 | `5e750cecc0b6` | **yes** |
| J5 cube 2 | `[-457, 1075]` | 238,280,922 | `051f903fae05` | `j5_3_7_4_n30_audit7_cnc_c2_m457_1075` | 238,280,922 | `051f903fae05` | **yes** |
| J5 cube 3 | `[-457, -1075, 77]` | 352,688,760 | `15938b1abc87` | `j5_3_7_4_n30_audit7_cnc_c3_m457_m1075_77` | 352,688,760 | `15938b1abc87` | **yes** |
| J5 cube 4 | `[-457, -1075, -77, 515]` | 554,742,490 | `cb4ee8eab457` | `j5_3_7_4_n30_audit7_cnc_c4_m457_m1075_m77_515` | 554,742,490 | `cb4ee8eab457` | **yes** |
| J5 cube 5 | `[-457, -1075, -77, -515, 1076]` | 1,768,531,010 | `87c20bb82775` | `j5_3_7_4_n30_audit7_cnc_c5_m457_m1075_m77_m515_1076` | 1,768,531,010 | `87c20bb82775` | **yes** |
| J5 cube 6 | `[-457, -1075, -77, -515, -1076]` | 2,796,635,984 | `cfa010c88ca5` | `j5_3_7_4_n30_audit7_cnc_c6_m457_m1075_m77_m515_m1076` | 2,796,635,984 | `cfa010c88ca5` | **yes** |
| J7 `(4,6,4)` n=30 | standalone | 1,565,262,935 | `610a88c24176` | `j7_4_6_4_n30_second_replay` | 1,565,262,935 | `610a88c24176` | **yes** |

## 5. Explicit Upper-Bound Graphs (`certs/`)

| Instance | Order | Certificate | SHA-256 (12) | Edges | Arcs | Construction and Source | Verification (3/3) |
|---|---:|---|---|---:|---:|---|---|
| `(5,7,4)` | 38 | `certs/witness_jj25_5_7_4_n38.json` | `becba5673cd6` | 95 | 266 | Bipartite mixed (r,z,4)-graph on 2(r+2z) vertices (T. B. Jajcayova and R. Jajcay, Art Discrete Appl. Math. 8 (2025) #P3.03, Theorem 3.3 (also Theorem 2.2 of arXiv:2610.14110v1)) | `verifier.py`: PASS (girth 4); `verify_witness_bruteforce.py`: PASS; `mc_graph.py`: `ok: n=38, (5,7)-regular, girth 4` |

## 6. Safe Statements Now Holding

### 6.1 Two-Encoder-Family Statements

- **Four large lower bounds (`n(3,4,6) >= 46`, `n(3,5,6) >= 48`, `n(5,6,5) >= 64`, `n(4,5,6) >= 61`):** Every admissible order from the printed entry (`38`, `40`, `52`, `55`) up to bound minus one is refuted by the primary encoder (`encoder.py`, `table-entries`) and refuted by the second encoder family in the variant `mc_encoder_p2.py` (two-step girth clauses), audited as sound for girth 5 and 6 (first order of each in `session_3`, remaining 16 orders in `session_4`).
- **`n(3,7,4) = 32` (both encoder families at every order; audit 7-cube partition replayed):** Orders `26, 28` refuted by both families (`table-entries`); order `30` refuted by primary (`session_3`, 16 cubes) and by second (`mc_encoder_plus.py` T3+, 7-cube partition of `session_3/audit/out/extra_3_7_4_n30_partition.json`, `7/7` cubes re-run here with identical proofs); `31` is impossible (`r = 3` odd); explicit 32-vertex graph `table-entries/certs/cayley_3_7_4_n32.json` (the bound 32 is also published in Section 2 of Jajcayova, Jajcay, Kiss and Porupsanszki, Ann. Comb. 30 (2026) 797-815, with a cubic graph of girth 4 on 8 vertices).
- **`n(4,6,4) >= 31` (both encoder families at every order; order `30` second-encoder proof replayed):** Orders `25..29` refuted by both families (`table-entries`); order `30` refuted by primary (`session_3`) and by second (`mc_encoder_plus.py` T3+, `session_3/audit` and replayed here: identical proof `yes`).

### 6.2 One-Encoder-Family Statements (Never Listed With Two-Encoder Values)

- **`n(5,7,4) = 38` with one encoder family (primary) at the last order `36`** (safe form: **`n(5,7,4) >= 36` with two encoder families**, and equality `n(5,7,4) = 38` with one encoder family at order `36`). Orders `30, 32, 34` are refuted by both families (`table-entries`); order `36` is refuted by `encoder.py` (Option A) via a verified 22-cube partition across `session_3` and `session_4`; `37` is impossible (`r = 5` odd); explicit upper-bound graph on `38 = 2r + 4z` vertices (`certs/witness_jj25_5_7_4_n38.json`, Theorem 3.3 of Jajcayova and Jajcay 2025, triple-verified).
- **`n(8,9,4) >= 51` with one encoder family (primary, `encoder.py` Option A) at order `50`** (safe form: **`n(8,9,4) >= 50` with two encoder families** (`38..49` refuted by both families in `table-entries` and `followup`), and `n(8,9,4) >= 51` with one encoder family (primary, `encoder.py` Option A) at order `50`, tag `j8_8_9_4_n50_primary_run`).

## 7. Runs Without an Answer and Incomplete Partitions (Evidence of Nothing)

No lower bound or exact value rests on any run or incomplete partition in this section.

- **J3 ((1,3,8) n=26 (second, `mc_encoder_walk.py`)):** Unresolved (no answer; partial covers establish no lower bound). Partition `out/j3_1_3_8_n26_second_cnc_refined7_meta.json` (base CNF SHA-256 `92c007febc13`): `39` of `64` cubes refuted (`22` in this session); remaining cubes timed out, had proof checks interrupted at the wall cutoff, or were not reached.
- **J4 ((1,5,6) n=28 (second, `mc_encoder_walk.py`)):** Not started in this session (not reached within the 6.5 h driver wall budget).
- **J6 ((6,7,4) n=39 (second, `mc_encoder_plus.py`)):** Unresolved (no answer; partial covers establish no lower bound). Partition `out/j6_6_7_4_n39_second_cnc3_meta.json` (base CNF SHA-256 `45538a5d9d65`): `0` of `64` cubes refuted (`0` in this session); remaining cubes timed out, had proof checks interrupted at the wall cutoff, or were not reached.
- **J7 `(4,6,4)` at order `31` (primary / second):** Unresolved (`1` UNKNOWN run; primary hit 2400 s wall limit, second not reached).
- **J8 unresolved orders:** `1` verified refutation (`(8,9,4)` n=50 primary); unverified interrupted `drat-trim`: `j8_4_1_5_n32_primary_run` (solver UNSAT in 1785.73s wall / 1489.87s CPU, `drat-trim` interrupted at 1807.22s with rc=-15, NOT verified); UNKNOWN: `j8_4_9_4_n38_primary_run` (UNKNOWN at 1800.09s wall / 1502.42s CPU), `j8_1_3_9_n28_primary_run` (UNKNOWN at 1800.03s wall / 1508.40s CPU), `j8_8_9_4_n51_primary_run` (UNKNOWN at 1800.05s wall / 1496.35s CPU); remaining second orders (`(4,9,4)` n=39, `(4,1,5)` n=33, `(1,3,9)` n=30) not reached.

### Incomplete partition record: J3 — (1,3,8) n=26 (second, `mc_encoder_walk.py`)

- Partition file: `out/j3_1_3_8_n26_second_cnc_refined7_meta.json` (`64` cubes, truth-table tautology verified: `True`)
- Base CNF SHA-256: `92c007febc138762a7eff8b7f8263c63e41cccfc35a309ba1c89bc0a8e112111`
- Verified cubes: `39` of `64` (incomplete; order remains undecided)

### Incomplete partition record: J6 — (6,7,4) n=39 (second, `mc_encoder_plus.py`)

- Partition file: `out/j6_6_7_4_n39_second_cnc3_meta.json` (`64` cubes, truth-table tautology verified: `True`)
- Base CNF SHA-256: `45538a5d9d652a4e4e1363f006bb896ca156d03ef6160f8e4cecac01b4e43c3a`
- Verified cubes: `0` of `64` (incomplete; order remains undecided)

## 8. Complete Run Table (`out/results.jsonl`)

| Tag | Goal | Instance | Encoder family | Encoder file | Result | Exit | Wall (s) | CPU (s) | Check (s) | drat rc | Proof (MB) | Proof bytes | DRAT | CNF SHA-256 (12) | Proof SHA-256 (12) |
|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| `j1_3_4_6_n40_third` | J1 | (3,4,6) n=40 | second (variant `mc_encoder_p2.py`) | `mc_encoder_p2.py` | UNSAT | 20 | 0.92 | 0.90 | 1.97 | 0 | 6.4 | 6,425,982 | VERIFIED | `d349f42e51d6` | `dff1ffee1f50` |
| `j1_3_5_6_n42_third` | J1 | (3,5,6) n=42 | second (variant `mc_encoder_p2.py`) | `mc_encoder_p2.py` | UNSAT | 20 | 1.23 | 1.19 | 2.33 | 0 | 7.5 | 7,453,929 | VERIFIED | `f768deadb9ef` | `031052bfef9d` |
| `j1_5_6_5_n54_third` | J1 | (5,6,5) n=54 | second (variant `mc_encoder_p2.py`) | `mc_encoder_p2.py` | UNSAT | 20 | 1.87 | 1.83 | 3.73 | 0 | 10.3 | 10,266,027 | VERIFIED | `5b9b05af2f86` | `6c08f09337cc` |
| `j1_4_5_6_n56_third` | J1 | (4,5,6) n=56 | second (variant `mc_encoder_p2.py`) | `mc_encoder_p2.py` | UNSAT | 20 | 1.62 | 1.59 | 5.12 | 0 | 18.8 | 18,790,791 | VERIFIED | `b402df1d4436` | `d152c9ee352e` |
| `j1_3_5_6_n44_third` | J1 | (3,5,6) n=44 | second (variant `mc_encoder_p2.py`) | `mc_encoder_p2.py` | UNSAT | 20 | 5.47 | 5.44 | 5.37 | 0 | 8.6 | 8,591,269 | VERIFIED | `2d3f43a7ed66` | `bce81aa875dc` |
| `j1_3_4_6_n42_third` | J1 | (3,4,6) n=42 | second (variant `mc_encoder_p2.py`) | `mc_encoder_p2.py` | UNSAT | 20 | 8.18 | 8.15 | 3.63 | 0 | 7.4 | 7,374,021 | VERIFIED | `359b01b058d4` | `dfbaaa3dc6fb` |
| `j1_5_6_5_n56_third` | J1 | (5,6,5) n=56 | second (variant `mc_encoder_p2.py`) | `mc_encoder_p2.py` | UNSAT | 20 | 3.43 | 3.41 | 4.43 | 0 | 11.2 | 11,206,571 | VERIFIED | `57b5912efcb2` | `a4e5cec5b45d` |
| `j1_4_5_6_n57_third` | J1 | (4,5,6) n=57 | second (variant `mc_encoder_p2.py`) | `mc_encoder_p2.py` | UNSAT | 20 | 1.72 | 1.68 | 5.17 | 0 | 19.7 | 19,658,851 | VERIFIED | `289830044c00` | `6d0127fd0ae9` |
| `j1_4_5_6_n58_third` | J1 | (4,5,6) n=58 | second (variant `mc_encoder_p2.py`) | `mc_encoder_p2.py` | UNSAT | 20 | 1.92 | 1.87 | 6.47 | 0 | 20.2 | 20,177,010 | VERIFIED | `0ea39e6e9edf` | `33a7b21e4af3` |
| `j1_5_6_5_n58_third` | J1 | (5,6,5) n=58 | second (variant `mc_encoder_p2.py`) | `mc_encoder_p2.py` | UNSAT | 20 | 8.94 | 8.90 | 6.67 | 0 | 12.1 | 12,090,064 | VERIFIED | `7a7311a5b3da` | `37e330ce1cd5` |
| `j1_4_5_6_n59_third` | J1 | (4,5,6) n=59 | second (variant `mc_encoder_p2.py`) | `mc_encoder_p2.py` | UNSAT | 20 | 2.37 | 2.34 | 6.87 | 0 | 21.0 | 21,035,862 | VERIFIED | `21a95c25175b` | `d3e68dfc0706` |
| `j1_5_6_5_n60_third` | J1 | (5,6,5) n=60 | second (variant `mc_encoder_p2.py`) | `mc_encoder_p2.py` | UNSAT | 20 | 54.96 | 54.90 | 18.59 | 0 | 14.2 | 14,158,912 | VERIFIED | `9153045c2bd6` | `96fb0c1fc969` |
| `j1_3_4_6_n44_third` | J1 | (3,4,6) n=44 | second (variant `mc_encoder_p2.py`) | `mc_encoder_p2.py` | UNSAT | 20 | 41.48 | 41.43 | 129.51 | 0 | 37.5 | 37,523,955 | VERIFIED | `da2de04d438c` | `ddece92eda46` |
| `j1_3_5_6_n46_third` | J1 | (3,5,6) n=46 | second (variant `mc_encoder_p2.py`) | `mc_encoder_p2.py` | UNSAT | 20 | 38.93 | 38.89 | 153.82 | 0 | 37.2 | 37,199,529 | VERIFIED | `c94ad081608b` | `ff3923005277` |
| `j2_5_7_4_n36_primary_cnc_c07_s0_t2` | J2 | (5,7,4) n=36 | primary | `encoder.py` | UNSAT | 20 | 199.17 | 199.13 | 168.60 | 0 | 165.6 | 165,587,894 | VERIFIED | `d1af3999919d` | `c43014d1c7c3` |
| `j2_5_7_4_n36_primary_cnc_c07_s0_t3` | J2 | (5,7,4) n=36 | primary | `encoder.py` | UNSAT | 20 | 196.95 | 196.89 | 174.13 | 0 | 165.0 | 165,002,374 | VERIFIED | `406e4b972eed` | `ebc6956917ba` |
| `j1_4_5_6_n60_third` | J1 | (4,5,6) n=60 | second (variant `mc_encoder_p2.py`) | `mc_encoder_p2.py` | UNSAT | 20 | 6.69 | 6.64 | 10.37 | 0 | 21.9 | 21,879,902 | VERIFIED | `5166f4e7ad43` | `d0cea4ced9be` |
| `j2_5_7_4_n36_primary_cnc_c07_s0_t1` | J2 | (5,7,4) n=36 | primary | `encoder.py` | UNSAT | 20 | 316.90 | 316.82 | 301.55 | 0 | 238.7 | 238,697,016 | VERIFIED | `a908c0472908` | `0139754e54a3` |
| `j1_5_6_5_n62_third` | J1 | (5,6,5) n=62 | second (variant `mc_encoder_p2.py`) | `mc_encoder_p2.py` | UNSAT | 20 | 139.05 | 138.98 | 571.73 | 0 | 111.5 | 111,497,718 | VERIFIED | `ab185bb7fce9` | `6f0cb6168e5c` |
| `j2_5_7_4_n36_primary_cnc_c07_s0_t0` | J2 | (5,7,4) n=36 | primary | `encoder.py` | UNSAT | 20 | 1002.74 | 1002.58 | 805.35 | 0 | 686.2 | 686,213,059 | VERIFIED | `065aa4e07908` | `cee6b2ecf7fc` |
| `j3_1_3_8_n26_second_cnc_c15_s1` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 1200.02 | 1199.86 | 0.00 | — | 0.0 | 0 | — | `6fe63693b2d7` | `—` |
| `j3_1_3_8_n26_second_cnc_c15_s2` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 1200.02 | 1199.86 | 0.00 | — | 0.0 | 0 | — | `5d21d07b8b4b` | `—` |
| `j3_1_3_8_n26_second_cnc_c15_s0` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 777.50 | 777.39 | 1350.08 | 0 | 667.7 | 667,650,586 | VERIFIED | `350fc20e3540` | `8546f045a5de` |
| `j3_1_3_8_n26_second_cnc_refined_i17_s0` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 342.48 | 342.39 | 788.01 | 0 | 285.1 | 285,097,517 | VERIFIED | `d207771db5d5` | `16bae3d0cc0f` |
| `j3_1_3_8_n26_second_cnc_c15_s3` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 1200.04 | 1199.84 | 0.00 | — | 0.0 | 0 | — | `28a5cad37a50` | `—` |
| `j3_1_3_8_n26_second_cnc_refined_i17_s1` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 508.05 | 507.89 | 948.63 | 0 | 394.9 | 394,894,429 | VERIFIED | `0d523716ebbe` | `eb0337fd6e52` |
| `j3_1_3_8_n26_second_cnc_refined_i17_s2` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 1200.03 | 1199.74 | 0.00 | — | 0.0 | 0 | — | `4a8b344ff7d2` | `—` |
| `j3_1_3_8_n26_second_cnc_refined_i17_s3` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 1200.02 | 1199.84 | 0.00 | — | 0.0 | 0 | — | `9542d2605b5a` | `—` |
| `j3_1_3_8_n26_second_cnc_refined2_i22_s0` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 737.83 | 737.77 | 1285.45 | 0 | 607.6 | 607,575,070 | VERIFIED | `36bae0deb650` | `89400dbf0499` |
| `j3_1_3_8_n26_second_cnc_refined2_i22_s1` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 1200.03 | 1199.86 | 0.00 | — | 0.0 | 0 | — | `90ac30143a2d` | `—` |
| `j3_1_3_8_n26_second_cnc_refined2_i22_s3` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 1200.04 | 1199.90 | 0.00 | — | 0.0 | 0 | — | `629aa008abc2` | `—` |
| `j3_1_3_8_n26_second_cnc_refined3_i26_s0` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 252.24 | 252.19 | 561.21 | 0 | 236.0 | 236,024,579 | VERIFIED | `f25425b69d82` | `9975f80cb987` |
| `j3_1_3_8_n26_second_cnc_refined2_i22_s2` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 772.46 | 772.32 | 1217.69 | 0 | 610.2 | 610,152,591 | VERIFIED | `4ff1a9da690c` | `14b77d69f521` |
| `j3_1_3_8_n26_second_cnc_refined3_i26_s1` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 380.30 | 380.22 | 760.72 | 0 | 365.0 | 365,043,702 | VERIFIED | `7801bf726409` | `6fc77b47cb71` |
| `j3_1_3_8_n26_second_cnc_refined3_i26_s2` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 507.56 | 507.52 | 1101.65 | 0 | 528.7 | 528,702,785 | VERIFIED | `797a40473aad` | `e968adef1913` |
| `j3_1_3_8_n26_second_cnc_refined3_i26_s3` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 1200.03 | 1199.85 | 0.00 | — | 0.0 | 0 | — | `04a69fe26be7` | `—` |
| `j3_1_3_8_n26_second_cnc_refined3_i27_s0` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 1200.05 | 1199.88 | 0.00 | — | 0.0 | 0 | — | `bfae1c31de73` | `—` |
| `j3_1_3_8_n26_second_cnc_refined3_i27_s1` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 1200.05 | 1199.83 | 0.00 | — | 0.0 | 0 | — | `3b2dcc087334` | `—` |
| `j3_1_3_8_n26_second_cnc_refined4_i19_s0` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 169.45 | 169.41 | 522.62 | 0 | 177.2 | 177,204,437 | VERIFIED | `a836a34c76dc` | `223d2b701e92` |
| `j5_3_7_4_n30_audit7_cnc_c0_457_1075` | J5 | (3,7,4) n=30 | second | `mc_encoder_plus.py` | UNSAT | 20 | 0.06 | 0.05 | 0.37 | 0 | 0.2 | 197,271 | VERIFIED | `1c39e4b56b9c` | `5e750cecc0b6` |
| `j5_3_7_4_n30_audit7_cnc_c1_457_m1075` | J5 | (3,7,4) n=30 | second | `mc_encoder_plus.py` | UNSAT | 20 | 0.07 | 0.05 | 0.32 | 0 | 0.2 | 197,271 | VERIFIED | `f83f3cfecd2f` | `5e750cecc0b6` |
| `j3_1_3_8_n26_second_cnc_refined4_i19_s1` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 137.03 | 136.98 | 478.68 | 0 | 135.0 | 134,973,996 | VERIFIED | `ac2e07b57c65` | `5109b3210f0f` |
| `j3_1_3_8_n26_second_cnc_refined3_i27_s2` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 1200.05 | 1199.93 | 0.00 | — | 0.0 | 0 | — | `6ed83faa2bed` | `—` |
| `j3_1_3_8_n26_second_cnc_refined3_i27_s3` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 1200.05 | 1199.93 | 0.00 | — | 0.0 | 0 | — | `f68b9afc8c9d` | `—` |
| `j5_3_7_4_n30_audit7_cnc_c2_m457_1075` | J5 | (3,7,4) n=30 | second | `mc_encoder_plus.py` | UNSAT | 20 | 263.62 | 263.58 | 336.71 | 0 | 238.3 | 238,280,922 | VERIFIED | `30d628572399` | `051f903fae05` |
| `j5_3_7_4_n30_audit7_cnc_c3_m457_m1075_77` | J5 | (3,7,4) n=30 | second | `mc_encoder_plus.py` | UNSAT | 20 | 445.67 | 445.60 | 483.26 | 0 | 352.7 | 352,688,760 | VERIFIED | `62fadc6b6545` | `15938b1abc87` |
| `j5_3_7_4_n30_audit7_cnc_c4_m457_m1075_m77_515` | J5 | (3,7,4) n=30 | second | `mc_encoder_plus.py` | UNSAT | 20 | 660.97 | 660.84 | 686.68 | 0 | 554.7 | 554,742,490 | VERIFIED | `e6d48ff30aba` | `cb4ee8eab457` |
| `j3_1_3_8_n26_second_cnc_refined4_i19_s2` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 215.84 | 215.77 | 596.41 | 0 | 225.8 | 225,837,146 | VERIFIED | `9154aeb91acd` | `9ebe75aee98e` |
| `j3_1_3_8_n26_second_cnc_refined4_i19_s3` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 465.15 | 465.06 | 859.71 | 0 | 461.7 | 461,748,262 | VERIFIED | `2b4580df99ad` | `ef9a11500471` |
| `j5_3_7_4_n30_audit7_cnc_c5_m457_m1075_m77_m515_1076` | J5 | (3,7,4) n=30 | second | `mc_encoder_plus.py` | UNSAT | 20 | 2340.66 | 2340.29 | 2152.50 | 0 | 1768.5 | 1,768,531,010 | VERIFIED | `1f934eb6cae9` | `87c20bb82775` |
| `j3_1_3_8_n26_second_cnc_refined4_i20_s0` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 350.06 | 350.03 | 742.35 | 0 | 295.9 | 295,906,779 | VERIFIED | `9e0e184d5a64` | `6aaa46aed99f` |
| `j3_1_3_8_n26_second_cnc_refined4_i20_s1` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 345.95 | 345.91 | 765.79 | 0 | 293.8 | 293,806,954 | VERIFIED | `095b8e5c37eb` | `20a434f5f12f` |
| `j7_4_6_4_n30_second_replay` | J7 | (4,6,4) n=30 | second | `mc_encoder_plus.py` | UNSAT | 20 | 2126.87 | 2126.62 | 2392.30 | 0 | 1565.3 | 1,565,262,935 | VERIFIED | `dd29174ce86d` | `610a88c24176` |
| `j3_1_3_8_n26_second_cnc_refined5_i29_s0` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 247.87 | 247.79 | 652.19 | 0 | 209.6 | 209,595,205 | VERIFIED | `38dd5e4a50f0` | `4b057c9dbad8` |
| `j3_1_3_8_n26_second_cnc_refined4_i20_s3` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 1200.03 | 1186.07 | 0.00 | — | 0.0 | 0 | — | `7d63c1a25a4d` | `—` |
| `j3_1_3_8_n26_second_cnc_refined4_i20_s2` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 561.27 | 561.20 | 1119.06 | 0 | 453.7 | 453,733,586 | VERIFIED | `d430a72b23c3` | `08990a8fcb2a` |
| `j3_1_3_8_n26_second_cnc_refined5_i29_s2` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 98.76 | 95.84 | 439.58 | 0 | 90.5 | 90,481,876 | VERIFIED | `4c3cda9ff215` | `8e84bf8f9066` |
| `j3_1_3_8_n26_second_cnc_refined5_i29_s1` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 241.85 | 229.87 | 590.08 | 0 | 196.1 | 196,112,351 | VERIFIED | `f6e854866fb2` | `ad82386aec5f` |
| `j3_1_3_8_n26_second_cnc_refined5_i29_s3` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 1200.07 | 1165.42 | 0.00 | — | 0.0 | 0 | — | `608c2249a220` | `—` |
| `j3_1_3_8_n26_second_cnc_refined5_i31_s0` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 870.66 | 838.07 | 1552.84 | 0 | 575.4 | 575,379,048 | VERIFIED | `71fd318818b8` | `a0ae8e744c27` |
| `j5_3_7_4_n30_audit7_cnc_c6_m457_m1075_m77_m515_m1076` | J5 | (3,7,4) n=30 | second | `mc_encoder_plus.py` | UNSAT | 20 | 3979.16 | 3978.90 | 5369.71 | 0 | 2796.6 | 2,796,635,984 | VERIFIED | `1bad118e1d04` | `cfa010c88ca5` |
| `j6_6_7_4_n39_second_cnc3_c00` | J6 | (6,7,4) n=39 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 300.06 | 299.79 | 0.00 | — | 0.0 | 0 | — | `4db580c8cfc6` | `—` |
| `j6_6_7_4_n39_second_cnc3_c21` | J6 | (6,7,4) n=39 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 300.02 | 299.97 | 0.00 | — | 0.0 | 0 | — | `fcb6c4c8e74e` | `—` |
| `j6_6_7_4_n39_second_cnc3_c42` | J6 | (6,7,4) n=39 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 300.04 | 280.45 | 0.00 | — | 0.0 | 0 | — | `1744e5b269ad` | `—` |
| `j6_6_7_4_n39_second_cnc3_c63` | J6 | (6,7,4) n=39 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 300.04 | 264.07 | 0.00 | — | 0.0 | 0 | — | `e4a9d4081de5` | `—` |
| `j3_1_3_8_n26_second_cnc_refined5_i31_s1` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 973.42 | 939.21 | 1590.95 | 0 | 642.6 | 642,597,963 | VERIFIED | `c949bf0fc1bd` | `7f8661bcc8c1` |
| `j3_1_3_8_n26_second_cnc_refined5_i31_s2` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 910.88 | 837.55 | 1645.24 | 0 | 550.0 | 549,975,777 | VERIFIED | `810be7e18820` | `a29988a94637` |
| `j8_8_9_4_n50_primary_run` | J8 | (8,9,4) n=50 | primary | `encoder.py` | UNSAT | 20 | 695.29 | 573.78 | 378.89 | 0 | 283.9 | 283,938,105 | VERIFIED | `e540471f30e4` | `5425f11ad1e9` |
| `j7_4_6_4_n31_primary_run` | J7 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 2400.06 | 2005.93 | 0.00 | — | 0.0 | 0 | — | `b4de4f704211` | `—` |
| `j8_4_9_4_n38_primary_run` | J8 | (4,9,4) n=38 | primary | `encoder.py` | UNKNOWN | 0 | 1800.09 | 1502.42 | 0.00 | — | 0.0 | 0 | — | `30a2fab7ff9b` | `—` |
| `j8_1_3_9_n28_primary_run` | J8 | (1,3,9) n=28 | primary | `encoder_r1_high_g.py` | UNKNOWN | 0 | 1800.03 | 1508.40 | 0.00 | — | 0.0 | 0 | — | `db64fc42e65f` | `—` |
| `j3_1_3_8_n26_second_cnc_refined5_i31_s3` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 1200.03 | 976.07 | 0.00 | — | 0.0 | 0 | — | `949c9a29b6a8` | `—` |
| `j8_8_9_4_n51_primary_run` | J8 | (8,9,4) n=51 | primary | `encoder.py` | UNKNOWN | 0 | 1800.05 | 1496.35 | 0.00 | — | 0.0 | 0 | — | `8109d8117fb8` | `—` |
| `j3_1_3_8_n26_second_cnc_refined6_i41_s0` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 348.75 | 294.83 | 895.61 | 0 | 243.1 | 243,059,797 | VERIFIED | `00fd4e2f8c04` | `f42cf9c12678` |
| `j3_1_3_8_n26_second_cnc_refined6_i41_s3` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | -15 | 517.15 | 412.62 | 0.00 | — | 0.0 | 0 | — | `88ae970cc4c5` | `—` |
| `j3_1_3_8_n26_second_cnc_refined6_i41_s1` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 350.93 | 322.37 | 390.18 | -15 | 266.6 | 266,560,451 | NO_VERDICT | `04daa4e2f7c3` | `53702d138b53` |
| `j3_1_3_8_n26_second_cnc_refined6_i41_s2` | J3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 358.33 | 301.78 | 169.83 | -15 | 241.0 | 241,035,225 | NO_VERDICT | `f7f94c762481` | `445ba9ed3d0d` |
| `j8_4_1_5_n32_primary_run` | J8 | (4,1,5) n=32 | primary | `encoder.py` | UNSAT | 20 | 1785.73 | 1489.87 | 1807.22 | -15 | 1113.3 | 1,113,257,072 | NO_VERDICT | `fb59623c03e0` | `8e63b50b0373` |
