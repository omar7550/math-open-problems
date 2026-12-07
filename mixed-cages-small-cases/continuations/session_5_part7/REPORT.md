# Tranche `session_5_part7` Report (`mixed-cages-open-entries`)

Status: **CLOSED (single uninterrupted compute-server driver session, `2026-12-02T21:50:15Z` to `2026-12-03T01:06:14Z`, `3h 15m 59s` wall = `11,759 s` inside `12,600 s` cap; graceful `STOP=drain` issued at `01:00:04Z`, clean exit with `ZERO_P7_PROCS` confirmed and `0` interrupted `drat-trim` checks; NO NEW BOUND CLOSED YET — all three active partitions remain partial covers; P3 J3 `(1,3,8)` n=26 second independent encoder (`mc_encoder_walk.py` T3) advanced from `41/64` to **`191/238`** DRAT-verified UNSAT in `refined15` (`+150` new verified cubes in Part 7, `7.905 GB` proofs in Part 7 / `20.283 GB` merged across 4 tranches, `47` open leaves remaining: `4` tried `UNKNOWN` + `43` untried) [partial cover - NOT YET CLOSED, evidence of no new dual-encoder lower bound yet]; P2A `(4,1,5)` n=33 primary (`encoder.py` Option A) advanced from `7/16` to **`14/25`** DRAT-verified UNSAT in `refined2` (`+7` new verified cubes in Part 7, `52.19 MB` proofs in Part 7 / `56.91 MB` merged; remaining `11` open leaves hit `300 s` wall across `c03` 7-way staircase, `c11_u7n`, `c12`, `c14`, `c15` — pivoted cleanly to P3) [partial cover - NOT YET CLOSED]; P1 `(4,6,4)` n=31 primary (`encoder.py` Option A) unreached within 3.5 h cap (`488/665` in `k0to5_ml22`, `177` open leaves; `certs/witness_4_6_4_n32.json` 3/3 independently verified))**

## Executive Summary

Every lower bound established in this project is **computer-assisted, with DRAT proofs checked by `drat-trim`, dependent on the encoder(s)**. Partial cube covers decide nothing and are **NOT** counted toward any lower bound. `UNKNOWN` runs (time limit reached) are evidence of nothing. Unverified UNSAT runs are never counted. All 11 encoders and verifiers in `src/` are **byte-for-byte unchanged** from `session_4`, `session_5_part2`, `session_5_part3`, `session_5_part4`, `session_5_part5`, and `session_5_part6`, using pinned `kissat 4.0.4` (commit `8af8e56f174b778aef3aa45af9f739b2a5f492c2`) and `drat-trim` (commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, `drat-trim.c` SHA-256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`, compiled with `-O2 -std=gnu99`). The mandatory pre-launch exact-oracle micro-trial (`out/micro_trial.log`) passed all 10 known SAT/UNSAT cases plus the 16-cube CnC tautology check.

Across **206** JSONL records in `out/results.jsonl` on the compute server (`workers = 4`, at most 2 concurrent `drat-trim` checks for proofs >= 300 MB, `--max-wall-sec 12600`, graceful `STOP=drain` issued at `01:00:04Z`, clean driver exit at `01:06:14Z`):
- **Refuted runs (UNSAT with verified DRAT proofs):** `157` runs (`7` P2A + `150` P3; every run confirmed `drat_rc = 0`, `drat_verdict = VERIFIED`, `drat_formula_matches = True`, `drat_proof_bytes_match = True`, and on-disk `s VERIFIED` in `out/jobs/<tag>/drat.log`), totaling **7.958 GB** (`7,957,513,781` bytes), `7027.62 s` wall-clock solver time (`6450.13 s` solver CPU time), and `26265.69 s` `drat-trim` verification time.
- **SAT runs (triple-verified):** `0` runs.
- **Unverified UNSAT runs (interrupted `drat-trim`):** `0` runs (clean graceful drain).
- **UNKNOWN runs (time limit reached; evidence of nothing):** `49` runs (`12` P2A + `37` P3 [of which `33` were subsequently split via exact disjoint refinements `refined8 -> refined15`]), `13321.25 s` wall-clock solver time (`12056.40 s` solver CPU time).

## Bound Status Ledger (Strict Exact-Oracle Accounting)

| Instance | Established Bound (Prior) | New Bound Closed in Part 7? | Active Status |
|---|---|---|---|
| `(4, 1, 5)` | `n(4,1,5) >= 33` (dual-encoder certified at order `32` across Parts 2, 5, 6: `encoder.py` Option A + `mc_encoder_p2.py` T3+; computer-assisted, DRAT-checked); upper bound `n(4,1,5) <= 34` | **No** (partial cover) | Primary `n=33` (`encoder.py` Option A): **`14/25`** DRAT-verified in `refined2` (`7` Part 5 + `7` Part 7, `56.91 MB` merged verified proofs, `11` open leaves hit `300 s` wall). |
| `(1, 3, 8)` | `n(1,3,8) >= 27` (one encoder family: primary `encoder_r1_high_g.py` at order `26`, computer-assisted, DRAT-checked) | **No** (partial cover — 47 leaves left) | Second independent encoder `n=26` (`mc_encoder_walk.py` T3): **`191/238` (`80.3%`)** DRAT-verified in `refined15` (`+150` new cubes in Part 7; `20.283 GB` merged verified proofs; `47` open leaves: `4` tried `UNKNOWN-240s` + `43` untried). |
| `(4, 6, 4)` | `n(4,6,4) >= 31` (dual-encoder at order `30`, computer-assisted, DRAT-checked); `n(4,6,4) <= 32` (`certs/witness_4_6_4_n32.json`, 3/3 verified, SHA-256 `1c9f5dc1352e...`) | **No** (unreached) | Primary `n=31` (`encoder.py` Option A): remains **`488/665`** verified in `k0to5_ml22` (`177` open leaves; `37.390 GB` merged verified proofs across Parts 2-6). |

## Priority 1 - P2A `(4,1,5)` n=33 Primary (`encoder.py` Option A): `14/25` Verified in `refined2` (`+7` New Cubes, Hard-Wall Pivot)

Continuing strictly from `session_5_part5/out/p2a_4_1_5_n33_primary_cnc_meta.json` (`7/16` verified in Part 5) with verbatim `base_cnf_sha256 = 16d0957a7711e99e7222adb507c83410785dc5f1f20f42f43bd681e9d2ac626f` (`42,384` vars, `407,261` clauses; unchanged `encoder.py` SHA-256 `5e9aa3a01de7bf89c1870f569f4e90ff59c6858eb8599adaccc34a3f46613396`), Part 7 verified **`7` new cubes** (`c08`, `c09`, `c10` in `0.12-0.13 s`, `c13` in `52.90 s` / `51.6 MB`, and `c11_u7e`, `c11_u7f`, `c11_u7b` in `0.12-0.27 s`; `52,191,496` proof bytes in Part 7, `56,912,817` merged across Parts 5 and 7) across two exact disjoint truth-table-verified refinement steps (`meta [16] -> refined1 [22] -> refined2 [25]`):

- **Inductive exact disjoint tautology (`src/verify_p2a_chain.py` -> `out/p2a_4_1_5_n33_merged_cover_status.json`):** `2^6 = 64` exhaustive base truth-table rows + `2` verified inductive refinement steps (`meta -> refined1 -> refined2`), every single row hitting `hits == 1`.
- **Hard-wall empirical finding (pivot justification):** All `7` children of `c03`'s 2-level `(29,30)+(29,31)` staircase (`c03_x30e/f/b`, `c03_x30n_x31e/f/b/n`) timed out at `300 s` (`0/7`), as did `c11_u7n`, `c12`, `c14`, and `c15` (`0/11` open leaves closed at `300 s`). Rather than stalling the 3.5 h budget on `n=33`'s steep boundary wall, the driver pivoted cleanly at `T+15m` to Priority 2 (`P3`). Partial cover — evidence of no new lower bound yet (`n(4,1,5)` remains in `[33, 34]`).

## Priority 2 - P3 J3 `(1,3,8)` n=26 Second Independent Encoder (`mc_encoder_walk.py` T3): `191/238` Verified in `refined15` (`+150` New Cubes, `47` Open Leaves Left)

Continuing strictly from `j3_1_3_8_n26_second_cnc_refined7_meta.json` (`41/64` verified across `session_3` [`17`], `session_4` [`22`], and `session_5_part2` [`2`]) with verbatim `base_cnf_sha256 = 92c007febc138762a7eff8b7f8263c63e41cccfc35a309ba1c89bc0a8e112111` (`59,484` vars, `406,942` clauses; unchanged `mc_encoder_walk.py` SHA-256 `d7d463fd6fea1cab1b40ff91c166535ba7ddf927cda35014c3de5b215978dfb1`), Part 7 **banked `150` new DRAT-verified cubes** (`7,905,322,285` proof bytes [`7.905 GB`] in Part 7; **`20,283,044,818` total verified proof bytes [`20.283 GB`]** merged across all 4 tranches) across eight dynamic exact disjoint truth-table-verified refinement steps (`refined7 [64] -> refined8 [73] -> refined9 [82] -> refined10 [112] -> refined11 [148] -> refined12 [178] -> refined13 [187] -> refined14 [214] -> refined15 [238]`):

- **Inductive exact disjoint tautology (`src/verify_p3_chain.py` -> `out/p3_1_3_8_n26_merged_cover_status.json`):** `2^6 = 64` exhaustive base truth-table rows (`h1_1_3_8_n26_audit_cnc_meta.json`) + **`16` verified inductive refinement steps** (`h1_base -> h1_ref -> refined -> refined2 -> ... -> refined15`), every single row hitting `hits == 1`, and all `191` verified cubes confirmed on-disk `s VERIFIED` in `drat.log`.
- **Active handoff partition `out/j3_1_3_8_n26_second_cnc_refined15_meta.json` (`238` exact disjoint cubes):** **`191/238` DRAT-verified**, **`47` open leaves** (`4` tried `UNKNOWN-240s` + `43` untried and ready to resume immediately on the exact same `base_cnf_sha256`). Partial cover — NOT YET CLOSED, evidence of no new dual-encoder lower bound yet; closing the final `47` leaves in Part 8 will upgrade `n(1,3,8) >= 27` to full two-independent-encoder certification.

## Priority 3 - P1 `(4,6,4)` n=31 Primary (`encoder.py` Option A): Unreached (`488/665` Verified in `ml22`)

- Unreached within the 3.5 h window while Part 7 poured throughput into closing P3 (`+150` verified P3 leaves). Verified inductive chain (`src/verify_p1_chain.py` -> `out/p1_4_6_4_n31_merged_cover_status.json`, `2^16 = 65,536` base rows + `23` steps) confirms **`488/665`** DRAT-verified cubes across Parts 2-6 (`177` open leaves, `37.390 GB` merged verified proofs). `certs/witness_4_6_4_n32.json` (SHA-256 `1c9f5dc1352efe21ee1d9773012e73b1d70dc9260a9f4f8eab23d318687541f1`) remains 3/3 independently verified (`out/witness_4_6_4_n32_verify.json`, `all_ok = True`).

## Complete Run Table (generated from `out/results.jsonl`)

| Tag | Goal | Instance | Encoder family | Encoder file | Result | Exit | Wall (s) | CPU (s) | Check (s) | drat rc | Proof (MB) | Proof bytes | DRAT | CNF SHA-256 (12) | Proof SHA-256 (12) |
|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| `p2a_4_1_5_n33_primary_cnc_c09` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNSAT | 20 | 0.12 | 0.08 | 0.47 | 0 | 0.1 | 99,370 | VERIFIED | `72d2d275b6dc` | `f17874ce9293` |
| `p2a_4_1_5_n33_primary_cnc_c10` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNSAT | 20 | 0.12 | 0.09 | 0.47 | 0 | 0.1 | 99,370 | VERIFIED | `c96afd694f5e` | `f17874ce9293` |
| `p2a_4_1_5_n33_primary_cnc_c08` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNSAT | 20 | 0.13 | 0.07 | 0.58 | 0 | 0.1 | 99,370 | VERIFIED | `b557e2c6aff9` | `f17874ce9293` |
| `p2a_4_1_5_n33_primary_cnc_c13` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNSAT | 20 | 52.90 | 50.34 | 91.43 | 0 | 51.6 | 51,570,243 | VERIFIED | `679f6c7de0f2` | `f5b5e9017bed` |
| `p2a_4_1_5_n33_primary_cnc_c11` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 288.79 | 0.00 | - | 0.0 | 0 | - | `b97b68dd2db2` | `-` |
| `p2a_4_1_5_n33_primary_cnc_c12` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNKNOWN | 0 | 300.01 | 291.45 | 0.00 | - | 0.0 | 0 | - | `e24597962088` | `-` |
| `p2a_4_1_5_n33_primary_cnc_c14` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNKNOWN | 0 | 300.01 | 288.47 | 0.00 | - | 0.0 | 0 | - | `24a9c7507573` | `-` |
| `p2a_4_1_5_n33_primary_cnc_c15` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNKNOWN | 0 | 300.04 | 281.20 | 0.00 | - | 0.0 | 0 | - | `64b5b65a4d9a` | `-` |
| `p2a_4_1_5_n33_primary_cnc_c03_x30e` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNKNOWN | 0 | 300.05 | 267.37 | 0.00 | - | 0.0 | 0 | - | `2f02907a5d8b` | `-` |
| `p2a_4_1_5_n33_primary_cnc_c03_x30f` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNKNOWN | 0 | 300.04 | 267.63 | 0.00 | - | 0.0 | 0 | - | `6c8ddcf4c8ce` | `-` |
| `p2a_4_1_5_n33_primary_cnc_c03_x30b` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNKNOWN | 0 | 300.05 | 266.15 | 0.00 | - | 0.0 | 0 | - | `586e2c13399a` | `-` |
| `p2a_4_1_5_n33_primary_cnc_c03_x30n_x31e` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNKNOWN | 0 | 300.01 | 255.55 | 0.00 | - | 0.0 | 0 | - | `4817094adc9c` | `-` |
| `p2a_4_1_5_n33_primary_cnc_c11_u7f` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNSAT | 20 | 0.27 | 0.09 | 0.81 | 0 | 0.1 | 124,299 | VERIFIED | `6956b512022b` | `636ee67abf0f` |
| `p2a_4_1_5_n33_primary_cnc_c11_u7b` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNSAT | 20 | 0.12 | 0.08 | 0.79 | 0 | 0.1 | 99,474 | VERIFIED | `f8ab3414dbbd` | `617437b4131e` |
| `p2a_4_1_5_n33_primary_cnc_c11_u7e` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNSAT | 20 | 0.12 | 0.07 | 0.62 | 0 | 0.1 | 99,370 | VERIFIED | `13bc6d20f2f2` | `f17874ce9293` |
| `p2a_4_1_5_n33_primary_cnc_c03_x30n_x31f` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNKNOWN | 0 | 300.01 | 270.49 | 0.00 | - | 0.0 | 0 | - | `e307818a2e80` | `-` |
| `p2a_4_1_5_n33_primary_cnc_c03_x30n_x31n` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 271.01 | 0.00 | - | 0.0 | 0 | - | `02a645a76117` | `-` |
| `p2a_4_1_5_n33_primary_cnc_c03_x30n_x31b` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNKNOWN | 0 | 300.01 | 270.35 | 0.00 | - | 0.0 | 0 | - | `3c373a702465` | `-` |
| `p2a_4_1_5_n33_primary_cnc_c11_u7n` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNKNOWN | 0 | 300.01 | 257.98 | 0.00 | - | 0.0 | 0 | - | `70df04b331d8` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i29` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 300.03 | 264.23 | 0.00 | - | 0.0 | 0 | - | `7ebdda13d0b1` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i48` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.13 | 0.07 | 0.78 | 0 | 0.2 | 150,267 | VERIFIED | `c4bb05efae44` | `6aa8a680923b` |
| `p3_1_3_8_n26_second_cnc_r7i27` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 175.96 | 133.73 | 521.78 | 0 | 122.6 | 122,556,371 | VERIFIED | `bc5f181f1b04` | `71edac8a435e` |
| `p3_1_3_8_n26_second_cnc_r7i49` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 300.04 | 242.21 | 0.00 | - | 0.0 | 0 | - | `c7f37fa86544` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i28` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 235.94 | 189.85 | 710.33 | 0 | 154.3 | 154,331,735 | VERIFIED | `2318526ca85d` | `5276683b492e` |
| `p3_1_3_8_n26_second_cnc_r7i50` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 300.05 | 227.02 | 0.00 | - | 0.0 | 0 | - | `88a9a466f463` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i51` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 300.02 | 229.00 | 0.00 | - | 0.0 | 0 | - | `9858473f66be` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.33 | 0.09 | 1.16 | 0 | 0.1 | 146,741 | VERIFIED | `e49ba1913d67` | `4ab71473cee6` |
| `p3_1_3_8_n26_second_cnc_r7i26` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 285.54 | 239.34 | 815.01 | 0 | 217.2 | 217,178,537 | VERIFIED | `a89211434202` | `c932a9cdcd1a` |
| `p3_1_3_8_n26_second_cnc_r7i52` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 300.06 | 236.19 | 0.00 | - | 0.0 | 0 | - | `27f34dfa94b6` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i53` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 300.03 | 236.13 | 0.00 | - | 0.0 | 0 | - | `30b240838341` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 300.06 | 240.75 | 0.00 | - | 0.0 | 0 | - | `1f94bfb4a9bf` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 300.02 | 232.31 | 0.00 | - | 0.0 | 0 | - | `78a72bf75645` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.18 | 0.08 | 0.58 | 0 | 0.1 | 146,741 | VERIFIED | `aba928dd9e5e` | `4ab71473cee6` |
| `p3_1_3_8_n26_second_cnc_r7i49_u11e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.08 | 0.47 | 0 | 0.2 | 151,190 | VERIFIED | `6e1df79c3f0b` | `1fcafbc9d76a` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.07 | 0.58 | 0 | 0.2 | 151,111 | VERIFIED | `9752f9ccb2e6` | `6e98cec9bd69` |
| `p3_1_3_8_n26_second_cnc_r7i49_u11b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 100.24 | 80.43 | 507.34 | 0 | 72.3 | 72,335,272 | VERIFIED | `ac5ed6059b19` | `2e33574a3393` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 115.80 | 85.48 | 468.44 | 0 | 75.9 | 75,860,261 | VERIFIED | `5ba7bd0373de` | `3f9b41755a0e` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 300.05 | 246.77 | 0.00 | - | 0.0 | 0 | - | `68287891dde6` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i49_u11f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 234.98 | 185.72 | 671.96 | 0 | 136.5 | 136,519,014 | VERIFIED | `c55e66371d80` | `8b8871c5c401` |
| `p3_1_3_8_n26_second_cnc_r7i49_u11n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 300.02 | 255.40 | 0.00 | - | 0.0 | 0 | - | `585ca7ed8186` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 300.03 | 260.51 | 0.00 | - | 0.0 | 0 | - | `b9d15518100f` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12b_u13f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.06 | 0.42 | 0 | 0.1 | 147,001 | VERIFIED | `a85802712969` | `e3d98aacb690` |
| `p3_1_3_8_n26_second_cnc_r7i54` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 300.04 | 273.71 | 0.00 | - | 0.0 | 0 | - | `6fb6587c6517` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12n_u13f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.07 | 0.42 | 0 | 0.1 | 146,971 | VERIFIED | `4d69b75acb83` | `36948c1b621d` |
| `p3_1_3_8_n26_second_cnc_r7i55` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 300.03 | 290.61 | 0.00 | - | 0.0 | 0 | - | `8e28d753a34e` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12n_u13n_u14f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.07 | 0.42 | 0 | 0.1 | 147,201 | VERIFIED | `d6565e8ccb54` | `1b0b79ac72e4` |
| `p3_1_3_8_n26_second_cnc_r7i56` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 300.02 | 299.99 | 0.00 | - | 0.0 | 0 | - | `78e950b51503` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12n_u13n_u14b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 16.07 | 16.02 | 170.08 | 0 | 25.1 | 25,106,943 | VERIFIED | `130171ad2b85` | `c3ad29ae5c3f` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11b_u12f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 4.88 | 4.87 | 61.58 | 0 | 9.1 | 9,078,954 | VERIFIED | `7e920e95f4d1` | `340158d6138d` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12b_u13b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 92.13 | 92.07 | 343.85 | 0 | 127.5 | 127,460,558 | VERIFIED | `4cac0aa40168` | `10f0daf19948` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.02 | 239.96 | 0.00 | - | 0.0 | 0 | - | `10ce4c5b8214` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12n_u13b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 132.63 | 132.59 | 402.15 | 0 | 169.8 | 169,778,557 | VERIFIED | `8bcd7849590a` | `6224d79e02e1` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11b_u12b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 71.08 | 71.03 | 278.70 | 0 | 91.2 | 91,195,438 | VERIFIED | `ebe681343421` | `776fc2f95da2` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.02 | 240.00 | 0.00 | - | 0.0 | 0 | - | `cb8ed1ac7d37` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 139.69 | 139.63 | 456.36 | 0 | 167.6 | 167,560,692 | VERIFIED | `831b40df7dce` | `f268a5957e9a` |
| `p3_1_3_8_n26_second_cnc_r7i52_u11f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 112.88 | 112.84 | 505.12 | 0 | 144.1 | 144,139,927 | VERIFIED | `1742c6e6c362` | `2ae00f4ac08e` |
| `p3_1_3_8_n26_second_cnc_r7i52_u11b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 50.00 | 49.99 | 407.79 | 0 | 70.1 | 70,132,643 | VERIFIED | `40367bcedb28` | `e53cd88fa344` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 216.24 | 216.17 | 690.31 | 0 | 266.7 | 266,708,884 | VERIFIED | `5130fd92e8bd` | `25bd46267015` |
| `p3_1_3_8_n26_second_cnc_r7i52_u11n_u12f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 49.37 | 39.14 | 255.69 | 0 | 40.8 | 40,819,954 | VERIFIED | `6cbb28495c96` | `3d47521429e9` |
| `p3_1_3_8_n26_second_cnc_r7i53_u11b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 43.39 | 41.99 | 241.63 | 0 | 51.1 | 51,071,410 | VERIFIED | `60ccfd189fca` | `765975b12bf1` |
| `p3_1_3_8_n26_second_cnc_r7i53_u11n_u12f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 17.88 | 17.85 | 165.17 | 0 | 27.7 | 27,707,762 | VERIFIED | `50239c0b0396` | `ae46f2c50181` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12b_u13e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.08 | 0.37 | 0 | 0.1 | 147,001 | VERIFIED | `c7e5b03512f9` | `e3d98aacb690` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12n_u13e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.06 | 0.06 | 0.37 | 0 | 0.1 | 146,971 | VERIFIED | `374db94bfb2a` | `36948c1b621d` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12n_u13n_u14e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.06 | 0.42 | 0 | 0.1 | 147,201 | VERIFIED | `3c707156761f` | `1b0b79ac72e4` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11b_u12e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.08 | 0.47 | 0 | 0.2 | 151,945 | VERIFIED | `71a681f1f9ba` | `7e96d3a59e45` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.08 | 0.37 | 0 | 0.2 | 150,727 | VERIFIED | `5f6978b4be0a` | `75c4e9bf272b` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.06 | 0.06 | 0.37 | 0 | 0.2 | 151,187 | VERIFIED | `1088bdef5112` | `eea257f3e8e9` |
| `p3_1_3_8_n26_second_cnc_r7i52_u11e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.08 | 0.37 | 0 | 0.2 | 151,196 | VERIFIED | `0f1469f33eea` | `157479e73ca9` |
| `p3_1_3_8_n26_second_cnc_r7i52_u11n_u12e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.06 | 0.42 | 0 | 0.2 | 151,656 | VERIFIED | `38fa16d9648e` | `53c13e865935` |
| `p3_1_3_8_n26_second_cnc_r7i52_u11n_u12b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 165.48 | 140.87 | 346.94 | 0 | 160.8 | 160,776,275 | VERIFIED | `c153364090c5` | `5d9da1a04c4d` |
| `p3_1_3_8_n26_second_cnc_r7i53_u11n_u12e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.08 | 0.42 | 0 | 0.1 | 146,773 | VERIFIED | `dc6062364d4a` | `844c75a0cc74` |
| `p3_1_3_8_n26_second_cnc_r7i53_u11f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 137.44 | 122.81 | 392.90 | 0 | 153.1 | 153,119,186 | VERIFIED | `50cc1df2b4e7` | `8f23e3a849ad` |
| `p3_1_3_8_n26_second_cnc_r7i53_u11n_u12b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 91.33 | 91.31 | 311.79 | 0 | 124.5 | 124,482,240 | VERIFIED | `337c3befb218` | `cb2fc804fca0` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12b_u13n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.01 | 239.99 | 0.00 | - | 0.0 | 0 | - | `52b404de79cc` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i53_u11e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 67.38 | 67.34 | 324.65 | 0 | 85.9 | 85,874,627 | VERIFIED | `311779aed2df` | `64bb2405f520` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12n_u13n_u14n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.02 | 239.99 | 0.00 | - | 0.0 | 0 | - | `f45c4cb6a5f5` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.02 | 227.76 | 0.00 | - | 0.0 | 0 | - | `12fd570ecce7` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i52_u11n_u12n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.02 | 219.53 | 0.00 | - | 0.0 | 0 | - | `a11370bbdb2c` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i53_u11n_u12n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.02 | 216.62 | 0.00 | - | 0.0 | 0 | - | `c9742df7fda0` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i49_u11n_u12n_u13f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 21.57 | 14.42 | 134.40 | 0 | 15.2 | 15,164,079 | VERIFIED | `d29a28672175` | `4c17a614d0cc` |
| `p3_1_3_8_n26_second_cnc_r7i49_u11n_u12f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 56.09 | 38.98 | 261.36 | 0 | 39.7 | 39,700,765 | VERIFIED | `fc36ab7b31f2` | `866a67d725b1` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 14.38 | 10.74 | 138.03 | 0 | 13.3 | 13,286,317 | VERIFIED | `fb449500ce0d` | `3f21a34bd326` |
| `p3_1_3_8_n26_second_cnc_r7i49_u11n_u12n_u13b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 39.00 | 31.75 | 245.62 | 0 | 37.3 | 37,311,982 | VERIFIED | `13695d099daa` | `aac31286f6ee` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11b_u12n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 142.29 | 142.27 | 619.22 | 0 | 177.7 | 177,681,641 | VERIFIED | `a2c8b3014fe7` | `3f514a33f545` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12n_u13f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 12.52 | 7.66 | 97.25 | 0 | 10.1 | 10,134,353 | VERIFIED | `be81b990a31f` | `8e3e21fa0975` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.03 | 180.82 | 0.00 | - | 0.0 | 0 | - | `95e36a53465d` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i49_u11n_u12b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 211.72 | 158.52 | 518.36 | 0 | 162.1 | 162,105,199 | VERIFIED | `dde2b03a7d86` | `86f24ea9aed2` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12b_u13f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.07 | 0.52 | 0 | 0.2 | 159,615 | VERIFIED | `5613678bfc46` | `e82e81fb1d2e` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12n_u13b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 43.40 | 34.37 | 237.21 | 0 | 36.9 | 36,942,358 | VERIFIED | `90ef6a5714b0` | `bd2c5fd6affd` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11f_u12f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 38.85 | 31.25 | 207.05 | 0 | 34.5 | 34,526,061 | VERIFIED | `1d72fe4d7138` | `c6d2c11ecc4a` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12b_u13b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 38.95 | 34.04 | 204.66 | 0 | 45.5 | 45,455,015 | VERIFIED | `c0c893005bcb` | `7ec535cf6411` |
| `p3_1_3_8_n26_second_cnc_r7i54_u11n_u12f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 9.72 | 8.21 | 96.14 | 0 | 11.6 | 11,604,162 | VERIFIED | `0bfd522d3273` | `b85dba490851` |
| `p3_1_3_8_n26_second_cnc_r7i54_u11f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 32.83 | 32.54 | 293.67 | 0 | 49.8 | 49,813,507 | VERIFIED | `1cb96572363b` | `ba34e926d911` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11f_u12b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 131.33 | 117.60 | 408.98 | 0 | 145.0 | 145,035,038 | VERIFIED | `e475275e88a1` | `f14b12ee0729` |
| `p3_1_3_8_n26_second_cnc_r7i54_u11b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 107.89 | 93.65 | 395.36 | 0 | 118.6 | 118,623,134 | VERIFIED | `88384d3a3e53` | `0f31742065e9` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.02 | 239.60 | 0.00 | - | 0.0 | 0 | - | `c3decc50fd4c` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11n_u12f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 41.97 | 41.95 | 218.44 | 0 | 58.0 | 58,012,136 | VERIFIED | `c55d7512ed11` | `e4da6f2c4e63` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11n_u12b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.02 | 239.99 | 0.00 | - | 0.0 | 0 | - | `80300f92e24a` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i54_u11n_u12b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 172.95 | 171.34 | 420.29 | 0 | 202.1 | 202,077,074 | VERIFIED | `962f507e2b61` | `290c9a0e6b0c` |
| `p3_1_3_8_n26_second_cnc_r7i56_u11n_u12f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 7.18 | 7.14 | 77.53 | 0 | 11.5 | 11,496,207 | VERIFIED | `bb90509b8493` | `5a145e64c4ef` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 162.18 | 162.16 | 433.20 | 0 | 191.1 | 191,073,121 | VERIFIED | `c7ce06d6a88a` | `5f8fd165d77e` |
| `p3_1_3_8_n26_second_cnc_r7i49_u11n_u12e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.07 | 0.42 | 0 | 0.2 | 151,660 | VERIFIED | `072c9cd1a3fc` | `df485cdd57f3` |
| `p3_1_3_8_n26_second_cnc_r7i49_u11n_u12n_u13e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.08 | 0.37 | 0 | 0.2 | 152,120 | VERIFIED | `8b1e7d5ec1ad` | `1cb79ae9fdae` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.06 | 0.37 | 0 | 0.2 | 151,586 | VERIFIED | `075546fcdbe5` | `51b30f8b552e` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12n_u13e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.06 | 0.06 | 0.42 | 0 | 0.2 | 152,046 | VERIFIED | `2960a70d7a37` | `1e3e313e0997` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11f_u12e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.06 | 0.37 | 0 | 0.2 | 151,660 | VERIFIED | `bdfe670d8030` | `fe12f97c84c6` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12b_u13e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.06 | 0.06 | 0.37 | 0 | 0.2 | 159,615 | VERIFIED | `3aab84f1ba0e` | `e82e81fb1d2e` |
| `p3_1_3_8_n26_second_cnc_r7i56_u11f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 51.12 | 51.08 | 245.53 | 0 | 72.8 | 72,840,824 | VERIFIED | `85349a771235` | `af2f9ed63d12` |
| `p3_1_3_8_n26_second_cnc_r7i54_u11n_u12e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.07 | 0.37 | 0 | 0.1 | 147,367 | VERIFIED | `e8a3c6e2ef8b` | `d74c7b10f870` |
| `p3_1_3_8_n26_second_cnc_r7i54_u11e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 47.12 | 47.07 | 228.74 | 0 | 72.3 | 72,279,438 | VERIFIED | `54836059399e` | `706147f5e8da` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11n_u12e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.06 | 0.37 | 0 | 0.1 | 146,714 | VERIFIED | `453c3f5b09a2` | `870f9d665b7e` |
| `p3_1_3_8_n26_second_cnc_r7i56_u11e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.07 | 0.42 | 0 | 0.2 | 151,112 | VERIFIED | `6b166e66c3e9` | `fa6793da06ef` |
| `p3_1_3_8_n26_second_cnc_r7i56_u11n_u12e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.07 | 0.42 | 0 | 0.2 | 151,572 | VERIFIED | `0f0678e5dc73` | `1dc05b7a565d` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.02 | 240.00 | 0.00 | - | 0.0 | 0 | - | `940b9d0bcb3f` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i56_u11b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 157.89 | 157.82 | 431.29 | 0 | 220.9 | 220,897,120 | VERIFIED | `b0b537778459` | `469a4689e196` |
| `p3_1_3_8_n26_second_cnc_r7i56_u11n_u12b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 153.59 | 153.53 | 373.60 | 0 | 202.8 | 202,788,743 | VERIFIED | `3bb9ccba9556` | `94a32458bb8e` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12n_u13n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.01 | 239.99 | 0.00 | - | 0.0 | 0 | - | `30edf698be21` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12b_u13n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.02 | 239.99 | 0.00 | - | 0.0 | 0 | - | `100e0f047e86` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11n_u12n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.02 | 239.99 | 0.00 | - | 0.0 | 0 | - | `cfb71e12648c` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i49_u11n_u12n_u13n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 189.09 | 189.04 | 561.66 | 0 | 261.2 | 261,163,508 | VERIFIED | `ddac686b66b0` | `d0ab02a49ee4` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12b_u13n_u14f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.08 | 0.42 | 0 | 0.1 | 147,231 | VERIFIED | `cfb0f066f931` | `66d16444c119` |
| `p3_1_3_8_n26_second_cnc_r7i56_u11n_u12n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.01 | 239.99 | 0.00 | - | 0.0 | 0 | - | `8996ea17a6b7` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12b_u13n_u14n_u15f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.07 | 0.42 | 0 | 0.1 | 147,461 | VERIFIED | `97d26d68e5f7` | `3d29c0b4e867` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12b_u13n_u14b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 13.33 | 13.29 | 158.34 | 0 | 19.5 | 19,453,114 | VERIFIED | `04eb2b71e936` | `8a0920b72e0f` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12n_u13n_u14n_u15f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.06 | 0.42 | 0 | 0.1 | 147,431 | VERIFIED | `a4bff35349a4` | `9dea9e2e04f9` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11f_u12n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 225.03 | 225.01 | 661.61 | 0 | 337.8 | 337,826,794 | VERIFIED | `2aba3b7558cd` | `012db7f1b255` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12b_u13n_u14n_u15b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 8.43 | 8.40 | 100.72 | 0 | 14.1 | 14,055,086 | VERIFIED | `b0e9d0be554e` | `517f22b11dd1` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12n_u13n_u14n_u15b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 12.37 | 12.33 | 131.03 | 0 | 17.7 | 17,734,637 | VERIFIED | `aca5bd7f7b43` | `5e010098352d` |
| `p3_1_3_8_n26_second_cnc_r7i54_u11n_u12n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 218.90 | 218.85 | 594.32 | 0 | 254.1 | 254,126,564 | VERIFIED | `2ce6043b0fa6` | `302dd5046caf` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12n_u13n_u14n_u15n_u16b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 13.68 | 13.63 | 126.33 | 0 | 18.7 | 18,694,194 | VERIFIED | `90e333eb9e2f` | `87cc9c5c0bec` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12n_u13n_u14n_u15n_u16f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 49.79 | 49.76 | 254.30 | 0 | 64.8 | 64,774,427 | VERIFIED | `8ec2635fc187` | `967d5fbe8d8e` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12n_u13n_u14b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.06 | 0.47 | 0 | 0.2 | 152,337 | VERIFIED | `10c8e904ab7f` | `81a2966cfd9b` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12n_u13b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 30.07 | 30.03 | 198.14 | 0 | 45.9 | 45,931,150 | VERIFIED | `be2b013c5544` | `858c31c98a3f` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12n_u13f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 42.33 | 42.28 | 261.59 | 0 | 61.2 | 61,221,747 | VERIFIED | `3a334ad77f94` | `7656ca2b3705` |
| `p3_1_3_8_n26_second_cnc_r7i52_u11n_u12n_u13f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 11.02 | 10.97 | 113.20 | 0 | 14.0 | 14,013,121 | VERIFIED | `727eec6a2de1` | `44e948077823` |
| `p3_1_3_8_n26_second_cnc_r7i52_u11n_u12n_u13n_u14b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.10 | 0.52 | 0 | 0.2 | 152,806 | VERIFIED | `a1cc3872aa7e` | `bbc983099e52` |
| `p3_1_3_8_n26_second_cnc_r7i52_u11n_u12n_u13n_u14f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 8.29 | 8.27 | 74.49 | 0 | 10.7 | 10,671,516 | VERIFIED | `d898b8f13c72` | `411487f62546` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12n_u13n_u14f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 36.57 | 36.52 | 263.05 | 0 | 54.2 | 54,177,360 | VERIFIED | `94b78dc38c28` | `3ce4959b601b` |
| `p3_1_3_8_n26_second_cnc_r7i53_u11n_u12n_u13f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 8.74 | 8.69 | 70.57 | 0 | 11.1 | 11,068,070 | VERIFIED | `4c5c4d60b38a` | `f1427642b991` |
| `p3_1_3_8_n26_second_cnc_r7i53_u11n_u12n_u13n_u14b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.07 | 0.42 | 0 | 0.1 | 147,923 | VERIFIED | `52eb3ad115bc` | `9c9583e4c859` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12b_u13n_u14e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.07 | 0.47 | 0 | 0.1 | 147,231 | VERIFIED | `63a73c7b4543` | `66d16444c119` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12b_u13n_u14n_u15e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.06 | 0.42 | 0 | 0.1 | 147,461 | VERIFIED | `e6bb33f7d940` | `3d29c0b4e867` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12n_u13n_u14n_u15e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.08 | 0.47 | 0 | 0.1 | 147,431 | VERIFIED | `b963472da433` | `9dea9e2e04f9` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12n_u13n_u14n_u15n_u16e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.06 | 0.47 | 0 | 0.1 | 147,661 | VERIFIED | `6d66c414d5be` | `4609d44ece93` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12n_u13e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.08 | 0.42 | 0 | 0.2 | 151,647 | VERIFIED | `88c60d47c502` | `d315de21d30f` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12n_u13n_u14e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.07 | 0.42 | 0 | 0.2 | 152,107 | VERIFIED | `caeaf8506ffe` | `d0d1903fbd64` |
| `p3_1_3_8_n26_second_cnc_r7i52_u11n_u12n_u13e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.06 | 0.42 | 0 | 0.2 | 152,116 | VERIFIED | `91b5a13691b7` | `4e7e5c8ff5d3` |
| `p3_1_3_8_n26_second_cnc_r7i52_u11n_u12n_u13n_u14e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.06 | 0.42 | 0 | 0.2 | 152,576 | VERIFIED | `e3fe59a5aa8a` | `967390a8c498` |
| `p3_1_3_8_n26_second_cnc_r7i53_u11n_u12n_u13e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.06 | 0.42 | 0 | 0.1 | 147,233 | VERIFIED | `0b89a171cd4e` | `481d40380564` |
| `p3_1_3_8_n26_second_cnc_r7i53_u11n_u12n_u13n_u14e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.06 | 0.47 | 0 | 0.1 | 147,693 | VERIFIED | `3679963d7342` | `33c45d845070` |
| `p3_1_3_8_n26_second_cnc_r7i53_u11n_u12n_u13n_u14f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 4.78 | 4.76 | 35.17 | 0 | 8.5 | 8,514,010 | VERIFIED | `abb2883c26e5` | `9224b2fb2e94` |
| `p3_1_3_8_n26_second_cnc_r7i52_u11n_u12n_u13b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 30.98 | 30.94 | 212.39 | 0 | 37.3 | 37,265,457 | VERIFIED | `a65f4e7b0f70` | `829719d1d736` |
| `p3_1_3_8_n26_second_cnc_r7i53_u11n_u12n_u13b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 20.97 | 20.94 | 177.94 | 0 | 30.3 | 30,334,515 | VERIFIED | `b7c580e1ea45` | `343c08ddf1ca` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12b_u13n_u14n_u15n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.02 | 239.99 | 0.00 | - | 0.0 | 0 | - | `b59c66bf3d75` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12n_u13n_u14n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.02 | 239.99 | 0.00 | - | 0.0 | 0 | - | `7f020035f72f` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12b_u13f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.06 | 0.05 | 0.42 | 0 | 0.2 | 160,014 | VERIFIED | `862f19b2a6bd` | `dc76bbdea3ac` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12b_u13b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 21.48 | 21.44 | 151.28 | 0 | 34.5 | 34,515,424 | VERIFIED | `7341e8d9623b` | `4353df9aed3c` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12n_u13n_u14n_u15n_u16n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 172.44 | 172.37 | 388.80 | 0 | 203.8 | 203,801,479 | VERIFIED | `8db843087bb6` | `8b5a395c54ba` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11f_u12f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 20.77 | 20.76 | 164.59 | 0 | 32.5 | 32,487,461 | VERIFIED | `5a1a6ea879aa` | `a71993ffe879` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11n_u12b_u13f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.06 | 0.37 | 0 | 0.2 | 155,232 | VERIFIED | `37b778bc2319` | `55098318b813` |
| `p3_1_3_8_n26_second_cnc_r7i53_u11n_u12n_u13n_u14n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 88.69 | 88.64 | 338.70 | 0 | 147.2 | 147,226,976 | VERIFIED | `89ddff921aae` | `e0f99ba94f5b` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12b_u13e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.06 | 0.42 | 0 | 0.2 | 160,014 | VERIFIED | `8510850284bb` | `dc76bbdea3ac` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11f_u12e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.07 | 0.42 | 0 | 0.1 | 146,788 | VERIFIED | `1b8c8c790fb5` | `90cb8c93a01f` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11n_u12b_u13e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.06 | 0.06 | 0.37 | 0 | 0.2 | 155,232 | VERIFIED | `d701ac549cb0` | `55098318b813` |
| `p3_1_3_8_n26_second_cnc_r7i52_u11n_u12n_u13n_u14n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 153.49 | 153.43 | 437.00 | 0 | 223.1 | 223,148,529 | VERIFIED | `bdf9fb05a37f` | `6c126ba4198b` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11n_u12b_u13b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 44.23 | 44.18 | 215.43 | 0 | 73.4 | 73,434,737 | VERIFIED | `855014620a37` | `e582d293895b` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11f_u12b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 82.13 | 82.11 | 287.79 | 0 | 119.1 | 119,080,704 | VERIFIED | `ab9b36c0f852` | `a47723a8e9d5` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11f_u12n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.02 | 223.61 | 0.00 | - | 0.0 | 0 | - | `d5a5903c81ca` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12n_u13n_u14b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.17 | 0.07 | 0.88 | 0 | 0.2 | 152,736 | VERIFIED | `b140355fad8f` | `9ebdcd559b75` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11n_u12b_u13n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.02 | 188.09 | 0.00 | - | 0.0 | 0 | - | `c368ef81b1cf` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12n_u13n_u14n_u15b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.08 | 0.63 | 0 | 0.2 | 152,966 | VERIFIED | `44afe15ed0e5` | `7128fc985a83` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12b_u13n_u14f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.08 | 0.68 | 0 | 0.2 | 159,845 | VERIFIED | `203a52bb6d1d` | `999d1cb5dd9a` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12b_u13n_u14b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.17 | 0.10 | 0.63 | 0 | 0.2 | 159,845 | VERIFIED | `e6bf9c138eef` | `999d1cb5dd9a` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12b_u13n_u14n_u15f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.09 | 0.52 | 0 | 0.2 | 159,845 | VERIFIED | `0553c7fb59b4` | `999d1cb5dd9a` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12b_u13n_u14n_u15b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.22 | 0.08 | 0.67 | 0 | 0.2 | 159,845 | VERIFIED | `9f79d1f71240` | `999d1cb5dd9a` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12n_u13n_u14f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 40.62 | 32.30 | 296.78 | 0 | 37.4 | 37,424,312 | VERIFIED | `7045758eb389` | `2f4a5e503718` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12b_u13n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 136.48 | 136.45 | 571.37 | 0 | 182.1 | 182,077,207 | VERIFIED | `cb6fc21fb5a7` | `f4f892e1cfbe` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11e_u12b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.04 | 179.87 | 0.00 | - | 0.0 | 0 | - | `4f03328f51ba` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11e_u12f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 73.11 | 55.44 | 335.57 | 0 | 47.5 | 47,501,568 | VERIFIED | `e28752a3fd51` | `572fc4de0ed3` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11n_u12n_u13f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 23.07 | 16.22 | 202.89 | 0 | 19.1 | 19,111,327 | VERIFIED | `3e57b7c009da` | `9612601dbbed` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11n_u12n_u13n_u14b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.06 | 0.92 | 0 | 0.1 | 147,864 | VERIFIED | `ccffc3767bf0` | `fe32ebe9a88c` |
| `p3_1_3_8_n26_second_cnc_r7i56_u11n_u12n_u13f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 10.63 | 8.32 | 92.60 | 0 | 11.5 | 11,478,289 | VERIFIED | `8557cbeb8351` | `89ad47eec1c9` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11n_u12n_u13n_u14f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 13.20 | 10.26 | 120.23 | 0 | 13.0 | 13,009,414 | VERIFIED | `f1fc551cca92` | `7971ffee0fec` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12n_u13n_u14n_u15f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 159.53 | 124.90 | 568.77 | 0 | 132.9 | 132,949,762 | VERIFIED | `fc5216a448a8` | `24088c2d7d90` |
| `p3_1_3_8_n26_second_cnc_r7i56_u11n_u12n_u13n_u14b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.06 | 0.47 | 0 | 0.2 | 152,722 | VERIFIED | `ad5fe7e755c6` | `bbfe467884d8` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12n_u13n_u14e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.07 | 0.42 | 0 | 0.2 | 152,506 | VERIFIED | `6bcfc84a8315` | `cee6e9089e14` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12n_u13n_u14n_u15e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.07 | 0.42 | 0 | 0.2 | 152,736 | VERIFIED | `f9e053a42321` | `9ebdcd559b75` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12b_u13n_u14e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.07 | 0.42 | 0 | 0.2 | 159,845 | VERIFIED | `30e335a922ac` | `999d1cb5dd9a` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12b_u13n_u14n_u15e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.07 | 0.48 | 0 | 0.2 | 159,845 | VERIFIED | `029d982746d1` | `999d1cb5dd9a` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11e_u12e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.06 | 0.57 | 0 | 0.2 | 151,657 | VERIFIED | `5614477999fc` | `b4bf940ed80e` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11n_u12n_u13e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.17 | 0.07 | 0.73 | 0 | 0.1 | 147,174 | VERIFIED | `8fb6a554df7e` | `9c5cd423b579` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11n_u12n_u13n_u14e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.06 | 0.47 | 0 | 0.1 | 147,634 | VERIFIED | `280f9b89c278` | `3fcd4bce0d3e` |
| `p3_1_3_8_n26_second_cnc_r7i56_u11n_u12n_u13e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.11 | 0.08 | 0.52 | 0 | 0.2 | 152,032 | VERIFIED | `59e2004b277c` | `09f66c2789ac` |
| `p3_1_3_8_n26_second_cnc_r7i56_u11n_u12n_u13n_u14e` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 0.12 | 0.07 | 0.42 | 0 | 0.2 | 152,492 | VERIFIED | `c03d8256cc3f` | `a43dd02342c5` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11n_u12n_u13b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 84.84 | 65.04 | 285.75 | 0 | 71.5 | 71,459,031 | VERIFIED | `65c58d223190` | `30293c5bf67c` |
| `p3_1_3_8_n26_second_cnc_r7i56_u11n_u12n_u13b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 40.42 | 34.28 | 183.55 | 0 | 38.6 | 38,570,419 | VERIFIED | `116046085524` | `ecabb340459e` |
| `p3_1_3_8_n26_second_cnc_r7i50_u11n_u12n_u13n_u14n_u15n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.02 | 216.95 | 0.00 | - | 0.0 | 0 | - | `3a8409b619d2` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i56_u11n_u12n_u13n_u14f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 55.63 | 49.87 | 242.70 | 0 | 56.2 | 56,156,157 | VERIFIED | `ff7fc3d95f25` | `c735be5ae011` |
| `p3_1_3_8_n26_second_cnc_r7i51_u11n_u12b_u13n_u14n_u15n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.03 | 232.42 | 0.00 | - | 0.0 | 0 | - | `2d5d41fff970` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i56_u11n_u12n_u13n_u14n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNKNOWN | 0 | 240.02 | 239.99 | 0.00 | - | 0.0 | 0 | - | `dfe123632938` | `-` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12b_u13n_u14n_u15n_u16f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 23.07 | 23.05 | 160.48 | 0 | 38.4 | 38,401,983 | VERIFIED | `784cf9100044` | `97780a2c85f8` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12b_u13n_u14n_u15n_u16b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 9.63 | 9.58 | 100.32 | 0 | 17.9 | 17,881,310 | VERIFIED | `98fec6e8b103` | `8b9b76c42091` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12b_u13n_u14n_u15n_u16n_u17b` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 14.12 | 11.50 | 129.86 | 0 | 15.4 | 15,402,480 | VERIFIED | `6673fa2a0124` | `5486e144026a` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11n_u12n_u13n_u14n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 179.14 | 179.09 | 567.52 | 0 | 269.9 | 269,888,404 | VERIFIED | `95625b2f435f` | `c573761935c6` |
| `p3_1_3_8_n26_second_cnc_r7i55_u11e_u12n` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 214.25 | 211.17 | 623.53 | 0 | 310.2 | 310,200,098 | VERIFIED | `6d33d2fb16a8` | `64ad9d4e78a1` |
| `p3_1_3_8_n26_second_cnc_r7i29_u12b_u13n_u14n_u15n_u16n_u17f` | P3 | (1,3,8) n=26 | second | `mc_encoder_walk.py` | UNSAT | 20 | 129.72 | 101.44 | 342.91 | 0 | 116.5 | 116,452,269 | VERIFIED | `0bcf75231c0c` | `8d5cab1b5941` |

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
