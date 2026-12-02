# Tranche `session_5_part2` Report (`mixed-cages-open-entries`)

Status: **CLOSED (single uninterrupted `compute-server` driver session, `2026-12-02T02:16:15Z` to `2026-12-02T06:08:02Z`, `3h 51m 47s` wall <= 4 h cap, clean graceful drain exit with 0 interrupted `drat-trim` checks; P3 Primary `(4,1,5)` n=32 VERIFIED -> `n(4,1,5) >= 33` with one encoder family at order 32; P1 `(5,7,4)` n=36 second partial `6/25` verified; P4 `(4,6,4)` n=31 primary partial `12/22` verified; P5 `(1,3,8)` n=26 second reclaimed `2` interrupted cubes advancing cumulative cover to `41/64`; P2 `(8,9,4)` n=50 second and P3 Second `(4,1,5)` n=32 `UNKNOWN`)**

## Executive Summary

Every lower bound established here is **computer-assisted, with DRAT proofs checked by `drat-trim`, dependent on the encoder**. All bounds start at the entry printed by C. M. De la Cruz and M. A. Pizana (arXiv:2610.14110v1); below the printed entry, the source paper's own exhaustive searches are used. Encoders are **byte-for-byte unchanged** from `session_4` (`encoder.py`, `encoder_r1_high_g.py`, `mc_encoder.py`, `mc_encoder_plus.py`, `mc_encoder_walk.py`, `mc_encoder_p2.py`), using pinned `kissat 4.0.4` (commit `8af8e56f174b778aef3aa45af9f739b2a5f492c2`) and `drat-trim` (commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, `drat-trim.c` SHA-256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`, compiled with `-O2 -std=gnu99`). The mandatory pre-launch exact-oracle micro-trial (`out/micro_trial.log`) passed all 10 known SAT/UNSAT cases plus the 16-cube CnC tautology check.

Across **44** JSONL records in `out/results.jsonl` on the compute server (`workers = 4`, at most 2 concurrent `drat-trim` checks for proofs >= 300 MB, `--max-wall-sec 14400`, clean graceful drain via `STOP=drain`):
- **Refuted runs (UNSAT with verified DRAT proofs):** `21` runs, totaling **8.513 GB** (`8,513,424,599` bytes), `10507.35 s` wall-clock solver time (`10505.84 s` solver CPU time), and `11443.29 s` `drat-trim` verification time.
- **SAT runs (triple-verified):** `0` runs.
- **Unverified UNSAT runs (interrupted `drat-trim`):** `0` runs.
- **UNKNOWN runs (time limit reached; evidence of nothing):** `23` runs, `31680.97 s` wall-clock solver time (`31677.39 s` solver CPU time).

## New Verified Bound Established in This Tranche

### Statement Holding With One Encoder Family at the Last Order

- **`n(4,1,5) >= 33` with one encoder family (primary `encoder.py` Option A) at order `32`** (safe two-encoder form: **`n(4,1,5) >= 32` with two encoder families**, narrowed to interval **`[33, 34]`** with primary at order `32`).
  - **Prior order coverage (`< 32`):** Printed entry in arXiv:2610.14110v1 is `[31, 34]`. Order `31` was refuted with verified DRAT proofs by **both** the primary encoder (`encoder.py`, 2 option sets: `table-entries/out/sat_4_1_5_n31.json` and `encB3_4_1_5_n31.json`) and the second encoder (`mc_encoder_plus.py` T3+: `table-entries/audit/out/results_mac.jsonl`, tag `q415_31_T3p`).
  - **Order `32` refutation (`p3_4_1_5_n32_primary_run`):** `encoder.py` Option A (`39,626` variables, `364,606` clauses, CNF SHA-256 `fb59623c03e02fd1...`), `UNSAT` (`solver_rc=20`) in `1047.10 s` wall (`1046.96 s` CPU), DRAT proof `1,113,257,072` bytes (SHA-256 `8e63b50b0373...`), verified by `drat-trim` in `1764.81 s` (`drat_rc=0`, `s VERIFIED`).
  - **Byte-for-byte reproduction of `session_4`'s interrupted run:** Matches `session_4` `j8_4_1_5_n32_primary_run` identically in CNF SHA-256 (`fb59623c03e0`), proof size (`1,113,257,072` bytes), and proof SHA-256 (`8e63b50b0373`), now completing `drat-trim` cleanly without interruption.
  - **Second encoder at order `32`:** `p3_4_1_5_n32_second_run` (`mc_encoder_p2.py` T3+, `tl=2400s`) reached `UNKNOWN` at `2400.05 s` wall (`2399.79 s` CPU) and is NOT counted.

## Exact Replay Reclamations for Prior Interrupted Runs (`session_4`)

| Run in this tranche | Prior interrupted tag (`session_4`) | Instance / Encoder | CNF SHA-256 (12) | Proof bytes | Proof SHA-256 (12) | Identical proof | New `drat-trim` (s) | Status |
|---|---|---|---|---:|---|---|---:|---|
| `p3_4_1_5_n32_primary_run` | `j8_4_1_5_n32_primary_run` | `(4,1,5)` n=32 (`encoder.py` Option A) | `fb59623c03e0` | 1,113,257,072 | `8e63b50b0373` | **yes** | 1764.81 | **VERIFIED** |
| `p5_1_3_8_n26_second_cnc_i41_s1` | `j3_1_3_8_n26_second_cnc_refined6_i41_s1` | `(1,3,8)` n=26 (`mc_encoder_walk.py` T3, idx 45/64) | `04daa4e2f7c3` | 266,560,451 | `53702d138b53` | **yes** | 511.85 | **VERIFIED** |
| `p5_1_3_8_n26_second_cnc_i41_s2` | `j3_1_3_8_n26_second_cnc_refined6_i41_s2` | `(1,3,8)` n=26 (`mc_encoder_walk.py` T3, idx 46/64) | `f7f94c762481` | 241,035,225 | `445ba9ed3d0d` | **yes** | 485.35 | **VERIFIED** |

## Unresolved Goals & Partial Cube Covers (Evidence of Nothing; Cleanly Resumable)

A partial cube cover or `UNKNOWN` run decides nothing and is NOT counted toward any lower bound or two-encoder promotion.

- **P1 — `(5,7,4)` n=36 (second, `mc_encoder_plus.py` T3+):** **Unresolved partial cover (`6/25` verified cubes).**
  - Partition file: `out/p1_5_7_4_n36_second_cnc_refined2_meta.json` (`25` cubes, truth-table tautology & sub-splits verified, base CNF SHA-256 `a7d6d7c6156a56e40e6fc5083fc3aa90fa7c19c8c4067a0d649d460d31af5032`, `223,295` vars, `472,179` clauses).
  - Verified (`6`): `c00, c01, c02, c03, c04, c06` (`5,286,475,116` proof bytes, all `s VERIFIED`).
  - Timed out (`8` at `1800s`): `c05, c07, c08` (already sub-split on fresh pair `(u=4, x=26)` in `refined2`), plus `c09, c10, c11, c12, c13`. Unreached: `c14, c15` and the 12 sub-cubes of `c05, c07, c08`. Headline exact value `n(5,7,4) = 38` remains one-encoder-family (primary) at order `36` (safe two-encoder bound `>= 36`).
- **P2 — `(8,9,4)` n=50 (second, `mc_encoder_plus.py` T3+):** **Unresolved (`0/16` verified cubes).**
  - Standalone `p2_8_9_4_n50_second_run` hit `2400.04 s UNKNOWN`; auto-generated 16-cube tautological CnC partition `out/p2_8_9_4_n50_second_cnc_meta.json` (base CNF SHA-256 `a56efc2ca8b6...`); cubes `c00..c04` hit `1200 s UNKNOWN`. Bound `n(8,9,4) >= 51` remains one-encoder-family (primary) at order `50` (safe two-encoder bound `>= 50`).
- **P3 Second — `(4,1,5)` n=32 (second, `mc_encoder_p2.py` T3+):** **Unresolved (`2400.05 s UNKNOWN`).**
- **P4 — `(4,6,4)` n=31 (primary, `encoder.py` Option A):** **Unresolved partial cover (`12/22` verified cubes; promising continuation target!).**
  - Partition file: `out/p4_4_6_4_n31_primary_cnc_refined1_meta.json` (`22` cubes, truth-table tautology & sub-splits verified, base CNF SHA-256 `b4de4f704211185ae2e69cb645a289b35f57717c954d55204a717a41bd8bfdaa`, `42,083` vars, `154,193` clauses).
  - Verified (`12`): `c00, c01, c02, c03, c04, c06, c08, c09, c10, c11, c12, c14` (`1,606,096,735` proof bytes, solving in `19.35 s`–`598.22 s` CPU, all `s VERIFIED`).
  - Remaining unverified: `c05` (sub-split into `r1_i05_s0..s3`, which hit `420 s UNKNOWN` during final drain), `c07` (sub-split into `r1_i07_s0..s3`, unreached), and `c13, c15` (`1200 s UNKNOWN`). Refuting the remaining 4 branches would establish `n(4,6,4) >= 32` (matching published upper bound `32`).
- **P5 — `(1,3,8)` n=26 (second, `mc_encoder_walk.py` T3):** **Unresolved partial cover (`41/64` cumulative verified cubes across `session_3`, `session_4`, and `session_5_part2`).**
  - Partition file: `out/p5_1_3_8_n26_second_cnc_meta.json` (verbatim base CNF SHA-256 `92c007febc13...` matching `j3_1_3_8_n26_second_cnc_refined7_meta.json`). Reclaimed `i41_s1` (`idx 45`) and `i41_s2` (`idx 46`) with `s VERIFIED`; `23` cubes remain unverified.

## Complete Run Table (generated from `out/results.jsonl`)

| Tag | Goal | Instance | Encoder family | Encoder file | Result | Exit | Wall (s) | CPU (s) | Check (s) | drat rc | Proof (MB) | Proof bytes | DRAT | CNF SHA-256 (12) | Proof SHA-256 (12) |
|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| `p1_5_7_4_n36_second_cnc_c00` | P1 | (5,7,4) n=36 | second | `mc_encoder_plus.py` | UNSAT | 20 | 945.33 | 945.24 | 967.50 | 0 | 641.3 | 641,338,030 | VERIFIED | `24d0777b03b1` | `6f3611fae85c` |
| `p1_5_7_4_n36_second_cnc_c01` | P1 | (5,7,4) n=36 | second | `mc_encoder_plus.py` | UNSAT | 20 | 1193.54 | 1193.33 | 1284.93 | 0 | 793.6 | 793,609,904 | VERIFIED | `bf1009e447f5` | `2f485dedbbf0` |
| `p1_5_7_4_n36_second_cnc_c02` | P1 | (5,7,4) n=36 | second | `mc_encoder_plus.py` | UNSAT | 20 | 1200.96 | 1200.87 | 1157.00 | 0 | 797.3 | 797,327,298 | VERIFIED | `8de8622bba52` | `b27863888fb8` |
| `p1_5_7_4_n36_second_cnc_c03` | P1 | (5,7,4) n=36 | second | `mc_encoder_plus.py` | UNSAT | 20 | 1553.60 | 1553.43 | 1446.60 | 0 | 967.4 | 967,400,989 | VERIFIED | `5d50cef9af07` | `3ac4d05212b3` |
| `p1_5_7_4_n36_second_cnc_c05` | P1 | (5,7,4) n=36 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 1800.05 | 1799.96 | 0.00 | — | 0.0 | 0 | — | `1c57ac957391` | `—` |
| `p1_5_7_4_n36_second_cnc_c04` | P1 | (5,7,4) n=36 | second | `mc_encoder_plus.py` | UNSAT | 20 | 1284.31 | 1284.17 | 1488.62 | 0 | 998.9 | 998,859,415 | VERIFIED | `12fc80f86a34` | `02e6c4296d89` |
| `p1_5_7_4_n36_second_cnc_c07` | P1 | (5,7,4) n=36 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 1800.06 | 1799.87 | 0.00 | — | 0.0 | 0 | — | `e51209d739f3` | `—` |
| `p1_5_7_4_n36_second_cnc_c06` | P1 | (5,7,4) n=36 | second | `mc_encoder_plus.py` | UNSAT | 20 | 1377.02 | 1376.91 | 1349.66 | 0 | 1087.9 | 1,087,939,480 | VERIFIED | `619fab171f0f` | `fdf2c60c3502` |
| `p1_5_7_4_n36_second_cnc_c08` | P1 | (5,7,4) n=36 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 1800.05 | 1799.80 | 0.00 | — | 0.0 | 0 | — | `dcec2a0db391` | `—` |
| `p1_5_7_4_n36_second_cnc_c09` | P1 | (5,7,4) n=36 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 1800.04 | 1799.85 | 0.00 | — | 0.0 | 0 | — | `314048ede84e` | `—` |
| `p1_5_7_4_n36_second_cnc_c10` | P1 | (5,7,4) n=36 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 1800.09 | 1799.95 | 0.00 | — | 0.0 | 0 | — | `15977a3b93ac` | `—` |
| `p1_5_7_4_n36_second_cnc_c11` | P1 | (5,7,4) n=36 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 1800.05 | 1799.89 | 0.00 | — | 0.0 | 0 | — | `a8f7ec32c995` | `—` |
| `p1_5_7_4_n36_second_cnc_c12` | P1 | (5,7,4) n=36 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 1800.05 | 1799.85 | 0.00 | — | 0.0 | 0 | — | `3b9800af9d34` | `—` |
| `p2_8_9_4_n50_second_run` | P2 | (8,9,4) n=50 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 2400.04 | 2399.79 | 0.00 | — | 0.0 | 0 | — | `a56efc2ca8b6` | `—` |
| `p1_5_7_4_n36_second_cnc_c13` | P1 | (5,7,4) n=36 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 1800.06 | 1799.73 | 0.00 | — | 0.0 | 0 | — | `33545199ef61` | `—` |
| `p3_4_1_5_n32_second_run` | P3 | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNKNOWN | 0 | 2400.05 | 2399.79 | 0.00 | — | 0.0 | 0 | — | `4731b485cb8b` | `—` |
| `p2_8_9_4_n50_second_cnc_c00` | P2 | (8,9,4) n=50 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 1200.03 | 1199.91 | 0.00 | — | 0.0 | 0 | — | `884784f54a9b` | `—` |
| `p3_4_1_5_n32_primary_run` | P3 | (4,1,5) n=32 | primary | `encoder.py` | UNSAT | 20 | 1047.10 | 1046.96 | 1764.81 | 0 | 1113.3 | 1,113,257,072 | VERIFIED | `fb59623c03e0` | `8e63b50b0373` |
| `p2_8_9_4_n50_second_cnc_c01` | P2 | (8,9,4) n=50 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 1200.03 | 1199.87 | 0.00 | — | 0.0 | 0 | — | `e9a7f30d9816` | `—` |
| `p2_8_9_4_n50_second_cnc_c02` | P2 | (8,9,4) n=50 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 1200.06 | 1199.87 | 0.00 | — | 0.0 | 0 | — | `3d1f530890c7` | `—` |
| `p2_8_9_4_n50_second_cnc_c03` | P2 | (8,9,4) n=50 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 1200.03 | 1199.93 | 0.00 | — | 0.0 | 0 | — | `28ee6c659810` | `—` |
| `p4_4_6_4_n31_primary_cnc_c01` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 148.25 | 148.21 | 93.28 | 0 | 149.7 | 149,677,903 | VERIFIED | `a13750b55049` | `02c123a7183f` |
| `p4_4_6_4_n31_primary_cnc_c02` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 148.24 | 148.21 | 97.78 | 0 | 151.8 | 151,824,208 | VERIFIED | `41f88051ad3f` | `113168fb5daf` |
| `p2_8_9_4_n50_second_cnc_c04` | P2 | (8,9,4) n=50 | second | `mc_encoder_plus.py` | UNKNOWN | 0 | 1200.11 | 1199.93 | 0.00 | — | 0.0 | 0 | — | `883dba6f4a9b` | `—` |
| `p4_4_6_4_n31_primary_cnc_c03` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 63.98 | 63.93 | 46.17 | 0 | 94.9 | 94,910,628 | VERIFIED | `78ee83e4b82e` | `cab79b2a1246` |
| `p4_4_6_4_n31_primary_cnc_c06` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 19.38 | 19.35 | 13.28 | 0 | 27.8 | 27,764,772 | VERIFIED | `66d405a70a5d` | `bdb9cf3690e0` |
| `p4_4_6_4_n31_primary_cnc_c04` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 60.88 | 60.86 | 42.33 | 0 | 90.6 | 90,588,049 | VERIFIED | `30d5b97d4643` | `c922f6d78dbc` |
| `p4_4_6_4_n31_primary_cnc_c08` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 83.23 | 83.20 | 62.08 | 0 | 110.1 | 110,058,999 | VERIFIED | `17f0cf462df2` | `481dffd2a754` |
| `p4_4_6_4_n31_primary_cnc_c09` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 23.33 | 23.28 | 18.43 | 0 | 29.5 | 29,510,774 | VERIFIED | `e186540e46f7` | `64fa23bb201a` |
| `p4_4_6_4_n31_primary_cnc_c00` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 598.27 | 598.22 | 357.14 | 0 | 571.1 | 571,078,559 | VERIFIED | `bba26db236d5` | `e706dc840733` |
| `p4_4_6_4_n31_primary_cnc_c11` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 74.04 | 73.97 | 60.07 | 0 | 87.4 | 87,435,199 | VERIFIED | `836ec9bd9ae1` | `4ccc80822aac` |
| `p4_4_6_4_n31_primary_cnc_c12` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 54.49 | 54.45 | 44.74 | 0 | 66.1 | 66,095,406 | VERIFIED | `3b8bf8e195ad` | `2907b584da05` |
| `p4_4_6_4_n31_primary_cnc_c10` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 137.83 | 137.81 | 118.49 | 0 | 154.9 | 154,900,315 | VERIFIED | `2db9d962bc8f` | `5ea4b9cc4212` |
| `p4_4_6_4_n31_primary_cnc_c14` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 64.79 | 64.77 | 33.18 | 0 | 72.3 | 72,251,923 | VERIFIED | `20d4d145b8b1` | `dcde23f87013` |
| `p4_4_6_4_n31_primary_cnc_c05` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.03 | 1199.93 | 0.00 | — | 0.0 | 0 | — | `00a4a021ae8a` | `—` |
| `p4_4_6_4_n31_primary_cnc_c07` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.02 | 1199.84 | 0.00 | — | 0.0 | 0 | — | `96a53e4d0f2e` | `—` |
| `p4_4_6_4_n31_primary_cnc_c13` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.02 | 1199.84 | 0.00 | — | 0.0 | 0 | — | `8bf9e8edef6c` | `—` |
| `p4_4_6_4_n31_primary_cnc_c15` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.02 | 1199.94 | 0.00 | — | 0.0 | 0 | — | `ecb060f64b07` | `—` |
| `p5_1_3_8_n26_second_cnc_i41_s2` | P5 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 196.49 | 196.47 | 485.35 | 0 | 241.0 | 241,035,225 | VERIFIED | `f7f94c762481` | `445ba9ed3d0d` |
| `p5_1_3_8_n26_second_cnc_i41_s1` | P5 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 232.29 | 232.20 | 511.85 | 0 | 266.6 | 266,560,451 | VERIFIED | `04daa4e2f7c3` | `53702d138b53` |
| `p4_4_6_4_n31_primary_cnc_r1_i05_s0` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 420.02 | 419.95 | 0.00 | — | 0.0 | 0 | — | `ae8a64975dbf` | `—` |
| `p4_4_6_4_n31_primary_cnc_r1_i05_s1` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 420.02 | 419.98 | 0.00 | — | 0.0 | 0 | — | `92c58374e976` | `—` |
| `p4_4_6_4_n31_primary_cnc_r1_i05_s2` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 420.02 | 419.96 | 0.00 | — | 0.0 | 0 | — | `5b40fb973dfa` | `—` |
| `p4_4_6_4_n31_primary_cnc_r1_i05_s3` | P4 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 420.02 | 419.96 | 0.00 | — | 0.0 | 0 | — | `b4d557307140` | `—` |

## Unchanged Encoders and Verifiers in `src/`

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
