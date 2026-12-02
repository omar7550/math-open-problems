# Tranche `session_5_part5` Report (`mixed-cages-open-entries`)

Status: **CLOSED (single uninterrupted compute-server driver session, `2026-12-02T14:27:48Z` to `2026-12-02T18:27:49Z`, `4h 00m 01s` wall = `14,400 s` cap; graceful `STOP=drain` issued at `18:12:10Z`, clean exit with `ZERO_P5_PROCS` confirmed, `2` in-flight `drat-trim` checks interrupted at the 4 h wall cap and conservatively excluded as unverified UNSAT; P1 `(4,6,4)` n=31 primary advanced from `310/346` to `447/477` DRAT-verified cubes in `k0to5_ml17` (`+137` new verified cubes in Part 5, `12.884 GB` proofs in Part 5 / `34.265 GB` merged across Parts 2-5; `30` remaining `ml17` open leaves pre-split into `129` exact disjoint leaves in `k0to5_ml18` [`447/576` verified]) [partial cover - NOT YET CLOSED, evidence of no new lower bound yet]; P2B `(4,1,5)` n=32 second encoder (`mc_encoder_p2.py` T3+) reached `43/55` DRAT-verified cubes in `refined3` (`4.033 GB` verified proofs, `12` open leaves remaining) [partial cover - NOT YET CLOSED, evidence of no new lower bound yet]; P2A `(4,1,5)` n=33 primary reached `7/16` DRAT-verified cubes [partial cover]; P3 J3 `(1,3,8)` n=26 second unreached within 4 h cap; `certs/witness_4_6_4_n32.json` 3/3 independently verified)**

## Executive Summary

Every lower bound established in this project is **computer-assisted, with DRAT proofs checked by `drat-trim`, dependent on the encoder(s)**. Partial cube covers decide nothing and are **NOT** counted toward any lower bound. `UNKNOWN` runs (time limit reached) and unverified UNSAT runs (interrupted `drat-trim`) are evidence of nothing. All 11 encoders and verifiers in `src/` are **byte-for-byte unchanged** from `session_4`, `session_5_part2`, `session_5_part3`, and `session_5_part4`, using pinned `kissat 4.0.4` (commit `8af8e56f174b778aef3aa45af9f739b2a5f492c2`) and `drat-trim` (commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, `drat-trim.c` SHA-256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`, compiled with `-O2 -std=gnu99`). The mandatory pre-launch exact-oracle micro-trial (`out/micro_trial.log`) passed all 10 known SAT/UNSAT cases plus the 16-cube CnC tautology check.

Across **253** JSONL records in `out/results.jsonl` on the compute server (`workers = 4`, at most 2 concurrent `drat-trim` checks for proofs >= 300 MB, `--max-wall-sec 14400`, graceful `STOP=drain` issued at `18:12:10Z`):
- **Refuted runs (UNSAT with verified DRAT proofs):** `187` runs (every run confirmed `drat_rc = 0`, `drat_verdict = VERIFIED`, `drat_formula_matches = True`, `drat_proof_bytes_match = True`, and on-disk `s VERIFIED` in `out/jobs/<tag>/drat.log`), totaling **16.922 GB** (`16,922,175,854` bytes), `14423.18 s` wall-clock solver time (`14393.55 s` solver CPU time), and `17183.70 s` `drat-trim` verification time.
- **SAT runs (triple-verified):** `0` runs.
- **Unverified UNSAT runs (interrupted `drat-trim` at 4 h wall cap; NOT counted as verified):** `2` runs (`785,023,539` bytes unverified proof data: `p2b_4_1_5_n32_second_cnc_c15_5n_6e_x30n_x31e` (`drat_rc=-15`), `p2b_4_1_5_n32_second_cnc_c15_5n_6e_x30e` (`drat_rc=-15`)).
- **UNKNOWN runs (time limit reached; evidence of nothing):** `64` runs, `22441.28 s` wall-clock solver time (`22380.22 s` solver CPU time).

## Bound Status Ledger (Strict Exact-Oracle Accounting)

| Instance | Established Bound (Prior) | New Bound Closed in Part 5? | Active Status |
|---|---|---|---|
| `(4, 6, 4)` | `n(4,6,4) >= 31` (dual-encoder at order `30`, computer-assisted, DRAT-checked); `n(4,6,4) <= 32` (`certs/witness_4_6_4_n32.json`, 3/3 verified, SHA-256 `1c9f5dc1352e...`) | **No** (partial cover) | Primary `n=31` (`encoder.py` Option A): **`447/477`** verified in `k0to5_ml17` (`30` open pre-split into `129` leaves in `k0to5_ml18`: `447/576` verified). |
| `(4, 1, 5)` | `n(4,1,5) >= 33` (one encoder family, `encoder.py` Option A at order `32`, computer-assisted, DRAT-checked); interval `[33, 34]` | **No** (partial covers) | Second encoder `n=32` (`mc_encoder_p2.py` T3+): **`43/55`** verified in `refined3` (`12` open). Primary `n=33` (`encoder.py` Option A): **`7/16`** verified (`9` open). |
| `(1, 3, 8)` | `n(1,3,8) >= 27` (primary `encoder_r1_high_g.py` at order `26`, computer-assisted, DRAT-checked) | **No** (unreached) | Second encoder `n=26` (`mc_encoder_walk.py` T3): remains `41/64` verified from earlier tranches (`23` open). |

## Priority 1 - `(4,6,4)` n=31 Primary (`encoder.py` Option A): `447/477` Verified in `ml17` (`+137` New Cubes, Resumable Partial Cover)

Continuing strictly from `session_5_part4/out/p1_4_6_4_n31_primary_cnc_k0to5_ml15_meta.json` with verbatim `base_cnf_sha256 = b4de4f704211185ae2e69cb645a289b35f57717c954d55204a717a41bd8bfdaa` (`42,176` vars, `153,389` clauses; unchanged `encoder.py` SHA-256 `5e9aa3a01de7bf89c1870f569f4e90ff59c6858eb8599adaccc34a3f46613396`), Part 5 **banked 137 new DRAT-verified cubes** (`12,884,014,913` proof bytes in Part 5; **34,265,035,630 total verified proof bytes** merged across Part 2 [`12`] + Part 3 [`64`] + Part 4 [`234`] + Part 5 [`137`]) across three exact disjoint refinement steps (`k0to5_ml15 -> k0to5_ml16 -> k0to5_ml17 -> k0to5_ml18`; all 19 inductive steps from `k0to5`'s `2^16 = 65,536`-row base tautology verified by `src/verify_p1_chain.py`, written to `out/p1_4_6_4_n31_merged_cover_status.json`).

- **`k0to5_ml17` (`477` exact disjoint cubes):** `447/477` DRAT-verified (`30` open `UNKNOWN` leaves remaining).
- **Active handoff partition `out/p1_4_6_4_n31_primary_cnc_k0to5_ml18_meta.json` (`576` exact disjoint cubes):** `447/576` DRAT-verified, **`129` open leaves** (`6` timed-out `UNKNOWN` at `180 s` + `123` untried and ready to resume immediately on the same `base_cnf_sha256`).
- **Witness check:** `certs/witness_4_6_4_n32.json` (SHA-256 `1c9f5dc1352efe21ee1d9773012e73b1d70dc9260a9f4f8eab23d318687541f1`) remains 3/3 independently verified (`out/witness_4_6_4_n32_verify.json`, `all_ok = True`). Closing the remaining `129` leaves of `k0to5_ml18` will establish `n(4,6,4) = 32` (computer-assisted, DRAT-checked, primary encoder family at order `31`).

## Priority 2B - `(4,1,5)` n=32 Second Encoder (`mc_encoder_p2.py` T3+): `43/55` Verified in `refined3` (Resumable Partial Cover)

Generated exact 16-cube `pair_4way` CnC on `mc_encoder_p2.py` (`T3+`, `root=eb`, `lex=XT`, unchanged SHA-256 `886c106e7221d839ccf5b5738c0559e419374fa452598221a172e8b60ccc1b3b`, `base_cnf_sha256 = 4731b485cb8b621f66ee4e17da4c141f24d0b7aa50c804a6cd9b3be15d864d2e`, `187,389` vars, `470,134` clauses; `2^6 = 64`-row base tautology verified). Fifteen of the original 16 base cubes (`c00`-`c14`) were DRAT-verified UNSAT (`c12` verified at `461.2 MB`, `c13` at `182.3 MB`). The sole remaining base cube `c15` was refined across three verified exact disjoint staircase steps (`meta -> refined1 [28 cubes, 4,096 rows] -> refined2 [37 cubes, 512 rows] -> refined3 [55 cubes, 2 x 512 rows]`, full inductive partition chain verified and written to `out/p2b_4_1_5_n32_cover_status.json`):

- **Verified cubes in `refined3`:** **`43/55` DRAT-verified UNSAT**, totaling **4.033 GB** (`4,033,439,620` bytes) of verified proofs (including `c15_5e` verified at `787.4 MB`).
- **Remaining `12` open leaves in `refined3` (NOT YET CLOSED - partial cover, NOT counted as a dual-encoder bound):**
  - **Interrupted `drat-trim` at 4 h wall cap (re-run / verify cleanly in next tranche; `2`):** `p2b_4_1_5_n32_second_cnc_c15_5n_6e_x30e` (idx `18`), `p2b_4_1_5_n32_second_cnc_c15_5n_6e_x30n_x31e` (idx `21`).
  - **Timed-out `UNKNOWN` (`2`):** `p2b_4_1_5_n32_second_cnc_c15_5n_6e_x30n_x31n_u3x30n` (idx `27`, `480s`), `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7n_8n` (idx `54`, `900s`).
  - **Untried `refined3` leaves (`8`):** `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7e_x30e` (idx `30`), `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7e_x30n_x31e` (idx `33`), `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7e_x30n_x31n_u3x30e` (idx `36`), `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7e_x30n_x31n_u3x30n` (idx `39`), `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7n_8e_x30e` (idx `42`), `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7n_8e_x30n_x31e` (idx `45`), `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7n_8e_x30n_x31n_u3x30e` (idx `48`), `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7n_8e_x30n_x31n_u3x30n` (idx `51`).

## Priority 2A & Priority 3 Status

- **P2A - `(4,1,5)` n=33 Primary (`encoder.py` Option A):** Single-shot `300 s` probe returned `UNKNOWN`; auto-fallback generated 16-cube `pair_4way` CnC (`base_cnf_sha256 = 16d0957a7711e99e7222adb507c83410785dc5f1f20f42f43bd681e9d2ac626f`, `64`-row tautology verified) and DRAT-verified **`7/16`** cubes (`4,721,321` proof bytes), with `1` `UNKNOWN` (`c03`, `1200 s`) and `8` untried cubes remaining (partial cover; evidence of no new lower bound yet).
- **P3 - J3 `(1,3,8)` n=26 Second (`mc_encoder_walk.py` T3):** Unreached within 4 h cap (cumulative cover remains `41/64` verified from earlier tranches).

## Complete Run Table (generated from `out/results.jsonl`)

| Tag | Goal | Instance | Encoder family | Encoder file | Result | Exit | Wall (s) | CPU (s) | Check (s) | drat rc | Proof (MB) | Proof bytes | DRAT | CNF SHA-256 (12) | Proof SHA-256 (12) |
|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k1_m4_l2_a0_p0_b2_0_b3_0_d0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.22 | 0.18 | 0.42 | 0 | 0.9 | 946,617 | VERIFIED | `aec60f4c722e` | `b9eddefb984b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_0_b3_1_d0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.72 | 0.68 | 0.72 | 0 | 1.3 | 1,261,445 | VERIFIED | `39f3efb59307` | `00f52b9c308c` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_1_d2_b3p_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.77 | 1.72 | 2.37 | 0 | 4.1 | 4,064,264 | VERIFIED | `32c74c9582be` | `0edf0ec73938` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_1_d2_b3p_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.52 | 0.50 | 0.82 | 0 | 1.6 | 1,602,271 | VERIFIED | `d27877516c07` | `6aa7dad852ce` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_1_d2_b3p_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 3.93 | 3.88 | 2.98 | 0 | 7.8 | 7,820,005 | VERIFIED | `fc9f040e6054` | `ea180f9e4279` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_1_d2_b3p_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 5.72 | 5.69 | 4.88 | 0 | 9.5 | 9,530,736 | VERIFIED | `950efd17573c` | `b50382269761` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_1_d3_b3p_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 2.82 | 2.79 | 3.34 | 0 | 5.9 | 5,882,917 | VERIFIED | `680bac2db5ec` | `12dd2139692a` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_1_d3_b3p_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 2.23 | 2.21 | 2.83 | 0 | 4.5 | 4,481,421 | VERIFIED | `c7f1238c188d` | `146aa3692162` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_1_d3_b3p_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.92 | 0.88 | 1.17 | 0 | 1.5 | 1,546,222 | VERIFIED | `581d756c8cef` | `62aa86c272b1` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_1_d3_b3p_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 6.32 | 6.27 | 5.27 | 0 | 9.1 | 9,128,912 | VERIFIED | `741a55a8a5c7` | `ec7a4d0c9a2d` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l3_p0_d2_b2_0_b3_0_b4_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.87 | 1.86 | 2.02 | 0 | 3.8 | 3,813,716 | VERIFIED | `5938d32cb246` | `41e2a8f66524` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l3_p0_d2_b2_0_b3_0_b4_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.67 | 0.64 | 0.67 | 0 | 1.2 | 1,242,077 | VERIFIED | `fa930ad1b93a` | `c8e5ac9753ce` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l3_p0_d2_b2_0_b3_0_b4_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 54,182 | VERIFIED | `438faecb9c07` | `d927cf0ffc56` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l3_p0_d2_b2_0_b3_0_b4_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.82 | 0.81 | 0.77 | 0 | 1.3 | 1,273,983 | VERIFIED | `939af7d7be9e` | `a8f63f3a6acf` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l3_p0_d3_b2_0_b3_0_b4_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.97 | 1.94 | 2.77 | 0 | 4.4 | 4,382,075 | VERIFIED | `f778c8d5ce5f` | `9253a1edf2ad` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l3_p0_d3_b2_0_b3_0_b4_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.72 | 0.67 | 0.62 | 0 | 1.3 | 1,304,582 | VERIFIED | `e0dd07fcbaa2` | `8dce9fcddcff` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_0_b3_0_d0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 14.25 | 14.23 | 13.93 | 0 | 22.0 | 21,959,343 | VERIFIED | `ea6fdac3ca8a` | `afa87a191068` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l3_p0_d3_b2_0_b3_0_b4_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 54,259 | VERIFIED | `a72f266feb71` | `68a1a83541c9` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l3_p0_d3_b2_0_b3_0_b4_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.22 | 1.19 | 1.02 | 0 | 1.6 | 1,600,289 | VERIFIED | `114008177d16` | `ed09fe1009be` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l3_p0_d2_b2_0_b3_0_b4_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 14.49 | 14.47 | 10.72 | 0 | 21.1 | 21,130,519 | VERIFIED | `7940163969f6` | `396c51faacc7` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l3_p0_d3_b2_0_b3_0_b4_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 15.17 | 15.14 | 12.37 | 0 | 20.3 | 20,308,754 | VERIFIED | `97e6f443f50b` | `0646cd614ec5` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_1_d1_b3p_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 6.32 | 6.31 | 6.02 | 0 | 10.9 | 10,896,309 | VERIFIED | `0534f575a00b` | `6237838bca5b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_1_d1_b3p_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.77 | 0.75 | 1.92 | 0 | 1.6 | 1,561,480 | VERIFIED | `4f1b3fbacb52` | `3e9e794acd91` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_1_d1_b3p_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.37 | 0.32 | 0.87 | 0 | 1.1 | 1,063,017 | VERIFIED | `08de884a9330` | `79ef78c70596` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_1_d1_b3p_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.27 | 0.22 | 0.52 | 0 | 1.0 | 1,031,336 | VERIFIED | `05bf6361e631` | `396dda445edd` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_1_d2_b3p_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 5.72 | 5.69 | 5.67 | 0 | 10.2 | 10,211,888 | VERIFIED | `9499f2861e03` | `3b3b96dffc21` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_1_d2_b3p_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.47 | 1.46 | 1.77 | 0 | 1.9 | 1,906,297 | VERIFIED | `5c197b3b3361` | `696ef61debd3` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_1_d2_b3p_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.37 | 0.36 | 0.77 | 0 | 1.1 | 1,081,853 | VERIFIED | `2672af60c36a` | `5cf7080ec78f` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_1_d2_b3p_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.27 | 0.25 | 0.62 | 0 | 1.1 | 1,070,450 | VERIFIED | `83baaed10489` | `f7dc190fb1d5` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_0_b3_1_d0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 23.94 | 23.91 | 21.32 | 0 | 34.6 | 34,587,181 | VERIFIED | `226f56721b85` | `4b4c4eeb3b09` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k3_m2_l1_a0_p1_b2_0_d0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 69.69 | 69.64 | 57.78 | 0 | 82.3 | 82,271,323 | VERIFIED | `ae8b4e2a482e` | `e7ba2c235f73` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p1_b2_0_b3_0_d0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 50.62 | 50.58 | 42.19 | 0 | 62.1 | 62,056,899 | VERIFIED | `0218416cc1aa` | `774491658815` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_0_b3_0_d0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 240.02 | 239.99 | 0.00 | - | 0.0 | 0 | - | `10113533bce4` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k5_l0_p1_26e_27e_28b` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 184.70 | 184.67 | 98.08 | 0 | 224.7 | 224,703,279 | VERIFIED | `406c9aaf2a75` | `d75faf46fed1` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k5_l0_p2_26e_27e_28b` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 240.02 | 239.99 | 0.00 | - | 0.0 | 0 | - | `6fee5becae30` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k5_l0_p1_26e_27e_28n` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 195.34 | 195.28 | 138.24 | 0 | 223.4 | 223,420,080 | VERIFIED | `104bc715fa7b` | `3fdb4013ef63` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k1_m4_l2_a0_p0_b2_0_b3_0_d1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 14.90 | 14.88 | 16.68 | 0 | 19.8 | 19,832,474 | VERIFIED | `4bd100f51d98` | `87e67a61fc44` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k5_l0_p3_26e_27e_28b` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 240.02 | 239.99 | 0.00 | - | 0.0 | 0 | - | `182e26c14a8d` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k5_l0_p3_26e_27e_28n` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 126.83 | 126.81 | 80.57 | 0 | 132.5 | 132,517,216 | VERIFIED | `5e7a84c4f745` | `cc1e4f84080d` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k5_l0_p2_26e_27e_28n` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 200.53 | 200.48 | 166.13 | 0 | 226.0 | 226,001,138 | VERIFIED | `88aeb8f91ec8` | `2b351eed7ee5` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k1_m4_l2_a0_p0_b2_0_b3_0_d2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 148.14 | 148.10 | 89.09 | 0 | 184.6 | 184,567,468 | VERIFIED | `24da4f6e6bda` | `7a0de50c03a8` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k1_m4_l2_a0_p0_b2_0_b3_0_d3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.03 | 299.96 | 0.00 | - | 0.0 | 0 | - | `159565ffcd47` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k1_m4_l2_a0_p0_b2_0_b3_0_d4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.97 | 0.00 | - | 0.0 | 0 | - | `f787978ca41f` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l3_a0_p0_b2_0_b3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.03 | 300.00 | 0.00 | - | 0.0 | 0 | - | `bef7dc411ddf` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l4_p0_d3_b2_0_b3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 23.70 | 23.67 | 15.27 | 0 | 28.4 | 28,406,098 | VERIFIED | `b591867742c2` | `42d89ea81c67` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l3_a0_p0_b2_0_b3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 125.88 | 125.85 | 94.45 | 0 | 130.3 | 130,257,825 | VERIFIED | `b8e780f87437` | `af59f50cce6f` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l4_p0_d4_b2_0_b3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 17.48 | 17.46 | 12.78 | 0 | 22.4 | 22,355,248 | VERIFIED | `c9d6b82f2929` | `5cf596b48bdb` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l1_a0_p0_b2_0_d2_e3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 80.87 | 80.84 | 44.79 | 0 | 91.8 | 91,766,724 | VERIFIED | `5ef53a66e123` | `fa928c5d1c8e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l4_p0_d3_b2_0_b3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.99 | 0.00 | - | 0.0 | 0 | - | `728c1c26d264` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l4_p0_d4_b2_0_b3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.97 | 0.00 | - | 0.0 | 0 | - | `90bd770320be` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l1_a0_p0_b2_0_d3_e3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 33.38 | 33.33 | 25.32 | 0 | 45.6 | 45,586,039 | VERIFIED | `505f736bd259` | `92c42a4a1084` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l1_a0_p0_b2_0_d3_e3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 24.23 | 24.22 | 21.73 | 0 | 39.5 | 39,507,850 | VERIFIED | `7e768614cc81` | `121108eeb5ed` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l1_a0_p0_b2_0_d2_e3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 206.28 | 206.25 | 148.80 | 0 | 252.9 | 252,923,589 | VERIFIED | `6714c2d0bc90` | `392a9ab698ab` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l1_a0_p0_b2_0_d2_e3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 184.09 | 184.05 | 146.59 | 0 | 239.9 | 239,897,030 | VERIFIED | `7a0d1e750400` | `98ca086d9782` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l1_a0_p0_b2_0_d2_e3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 200.08 | 200.06 | 122.74 | 0 | 242.5 | 242,505,533 | VERIFIED | `ea7605891207` | `e2a71527c395` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l1_a0_p0_b2_0_d3_e3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.03 | 299.98 | 0.00 | - | 0.0 | 0 | - | `3c0d7db8f5b9` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l1_a0_p0_b2_0_d3_e3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.97 | 0.00 | - | 0.0 | 0 | - | `1f3cdf88f3e6` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_0_b3_1_d1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 59.04 | 58.99 | 37.73 | 0 | 74.1 | 74,062,951 | VERIFIED | `006487865a50` | `f96bd372e8f8` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_0_b3_0_d2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.01 | 299.99 | 0.00 | - | 0.0 | 0 | - | `ad7203b9ab4d` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_0_b3_0_d1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 240.89 | 240.84 | 166.88 | 0 | 266.2 | 266,202,116 | VERIFIED | `b0df98a0e081` | `c27f92d8f774` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_0_b3_0_d3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.04 | 299.99 | 0.00 | - | 0.0 | 0 | - | `e40dd2a0de93` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_1_d2_b3p_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 24.11 | 24.05 | 17.68 | 0 | 28.9 | 28,931,094 | VERIFIED | `86e16712a13a` | `4db374b4d32e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_0_b3_1_d3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.96 | 0.00 | - | 0.0 | 0 | - | `b18863af632b` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_1_d3_b3p_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 20.22 | 20.17 | 14.69 | 0 | 30.9 | 30,910,586 | VERIFIED | `6a10addc4c2b` | `be8e28fc6f60` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_0_b3_1_d2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 255.09 | 255.06 | 183.30 | 0 | 283.5 | 283,491,157 | VERIFIED | `e46886d860ca` | `4cab8b271576` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_1_d2_b3p_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 268.25 | 268.17 | 151.68 | 0 | 291.7 | 291,734,689 | VERIFIED | `95d019adc242` | `05e28a185670` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l2_a0_p0_b2_1_d3_b3p_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.99 | 0.00 | - | 0.0 | 0 | - | `d162a284bdca` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l3_p0_d2_b2_0_b3_0_b4_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 137.38 | 137.33 | 107.13 | 0 | 180.6 | 180,647,780 | VERIFIED | `0344fb612a42` | `f80193248401` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l3_p0_d2_b2_0_b3_0_b4_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.99 | 0.00 | - | 0.0 | 0 | - | `89baffcfeca1` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l3_p0_d3_b2_0_b3_0_b4_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.01 | 299.99 | 0.00 | - | 0.0 | 0 | - | `ad5ca266ae5c` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k2_m3_l3_p0_d3_b2_0_b3_0_b4_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 222.20 | 222.14 | 162.84 | 0 | 267.7 | 267,705,030 | VERIFIED | `5e23e003a045` | `411ae2357bcb` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k3_m2_l1_a0_p0_b2_0_d1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.98 | 0.00 | - | 0.0 | 0 | - | `4f4d80b4323e` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k3_m2_l1_a0_p0_b2_0_d2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.96 | 0.00 | - | 0.0 | 0 | - | `f0ffd1352c79` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k3_m2_l1_a0_p0_b2_0_d3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 300.00 | 0.00 | - | 0.0 | 0 | - | `0c104fe221aa` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k3_m2_l1_a0_p1_b2_0_d1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 193.74 | 193.72 | 117.08 | 0 | 224.5 | 224,487,123 | VERIFIED | `1d5be3e28a43` | `4b92afc171c4` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k3_m2_l1_a0_p1_b2_0_d3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 154.39 | 154.33 | 95.87 | 0 | 191.7 | 191,728,514 | VERIFIED | `c1737617d228` | `b5f59d0d2a54` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k3_m2_l1_a0_p1_b2_0_d2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 220.53 | 220.47 | 147.08 | 0 | 264.1 | 264,102,302 | VERIFIED | `a4bbc0a7162a` | `d04066a1f896` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_0_b3_0_d1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.01 | 299.98 | 0.00 | - | 0.0 | 0 | - | `5ee037f2e5c0` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_0_b3_0_d2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.96 | 0.00 | - | 0.0 | 0 | - | `9f36e01dfd4f` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_0_b3_0_d3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.01 | 299.99 | 0.00 | - | 0.0 | 0 | - | `d5dd94c39327` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_0_b3_1_d2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.99 | 0.00 | - | 0.0 | 0 | - | `db6410eb2467` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_1_d1_b3p_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 30.62 | 30.57 | 25.17 | 0 | 39.1 | 39,143,721 | VERIFIED | `5bf008c06b4b` | `7f1e519484a4` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_0_b3_1_d1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 222.19 | 222.14 | 212.19 | 0 | 280.2 | 280,230,948 | VERIFIED | `ac8e7bf8ae24` | `a03a5e2e0ad4` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_0_b3_1_d3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 137.59 | 137.55 | 136.23 | 0 | 173.2 | 173,178,295 | VERIFIED | `2cf69a9af295` | `3718096f5138` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_1_d2_b3p_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 36.02 | 35.98 | 29.39 | 0 | 49.3 | 49,263,857 | VERIFIED | `21f5fb4385a9` | `6cd1913d3da8` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_1_d1_b3p_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.98 | 0.00 | - | 0.0 | 0 | - | `37eaa2e8438c` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p0_b2_1_d2_b3p_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.97 | 0.00 | - | 0.0 | 0 | - | `faac347c839f` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p1_b2_0_b3_0_d3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 163.74 | 163.69 | 106.63 | 0 | 204.1 | 204,085,264 | VERIFIED | `25b3a17ec4c3` | `097d82d97e2e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p1_b2_0_b3_0_d1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 218.30 | 218.28 | 152.09 | 0 | 251.1 | 251,140,622 | VERIFIED | `9111e6a84f94` | `9f561552b436` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k3_m2_l2_p1_b2_0_b3_0_d2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 198.30 | 198.29 | 166.29 | 0 | 206.0 | 206,020,769 | VERIFIED | `75e83dfeb8fa` | `ea5e1614387f` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k5_l0_p1_26e_27e_28e` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.01 | 299.99 | 0.00 | - | 0.0 | 0 | - | `6a66556b24c2` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k5_l0_p1_26e_27e_28f` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.01 | 299.98 | 0.00 | - | 0.0 | 0 | - | `3c4e6debd0df` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k5_l0_p2_26e_27e_28e` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.98 | 0.00 | - | 0.0 | 0 | - | `a84952b1a4fd` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k5_l0_p2_26e_27e_28f` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.96 | 0.00 | - | 0.0 | 0 | - | `cddcf730b521` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l2_a0_p0_b2_0_b3_0_d4_e3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.27 | 0.26 | 0.47 | 0 | 1.0 | 999,689 | VERIFIED | `b54c38af8b51` | `15d87169435a` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l3_a0_p0_b2_0_b3_0_b4_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 11.63 | 11.62 | 9.44 | 0 | 13.6 | 13,590,113 | VERIFIED | `7b4d3b2ddf6a` | `920418bd8388` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l3_a0_p0_b2_0_b3_0_b4_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 2.88 | 2.84 | 3.53 | 0 | 5.8 | 5,802,189 | VERIFIED | `059bda73273f` | `d923b9424a75` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l3_a0_p0_b2_0_b3_0_b4_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.62 | 0.56 | 0.52 | 0 | 1.2 | 1,209,967 | VERIFIED | `9eaafdedf2ae` | `7e347bfd17e8` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l3_a0_p0_b2_0_b3_0_b4_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.92 | 0.89 | 1.12 | 0 | 1.3 | 1,325,205 | VERIFIED | `17e14987a08a` | `6823763909da` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l3_a0_p0_b2_0_b3_0_b4_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 53,119 | VERIFIED | `cbd250ade8ab` | `5036429851fa` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l4_p0_d3_b2_0_b3_0_b4_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 3.23 | 3.22 | 4.43 | 0 | 5.4 | 5,375,942 | VERIFIED | `417f6775077f` | `63859d7e0b49` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l2_a0_p0_b2_0_b3_0_d3_e3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 44.29 | 44.25 | 30.57 | 0 | 57.8 | 57,762,596 | VERIFIED | `7bd219b89fee` | `d126913ebdf9` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l4_p0_d3_b2_0_b3_0_b4_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.47 | 0.45 | 0.42 | 0 | 1.2 | 1,154,469 | VERIFIED | `adba5471f00a` | `ff299c39e169` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l4_p0_d3_b2_0_b3_0_b4_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.47 | 0.42 | 0.37 | 0 | 1.2 | 1,154,802 | VERIFIED | `38c066bdec70` | `f6f5315ed671` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l4_p0_d3_b2_0_b3_0_b4_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 55,684 | VERIFIED | `3576deb5de06` | `aa55feec304d` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l4_p0_d3_b2_0_b3_0_b4_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.22 | 0.16 | 0.37 | 0 | 0.9 | 933,052 | VERIFIED | `76c34f62cd74` | `2651f10a5e80` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l4_p0_d4_b2_0_b3_0_b4_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.32 | 0.29 | 0.47 | 0 | 1.1 | 1,101,275 | VERIFIED | `d095b1a4f095` | `78c1b7d0c8ef` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l4_p0_d4_b2_0_b3_0_b4_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.32 | 0.31 | 0.52 | 0 | 0.9 | 945,397 | VERIFIED | `d9973ef72a70` | `07848d946ff8` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l4_p0_d4_b2_0_b3_0_b4_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.27 | 0.26 | 0.37 | 0 | 1.0 | 1,007,460 | VERIFIED | `beb70db651c4` | `1101f31cdb06` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l4_p0_d4_b2_0_b3_0_b4_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.22 | 0 | 0.1 | 55,808 | VERIFIED | `02b8d7cbdd09` | `353cadd5b8df` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l1_a0_p0_b2_0_d3_e3_2_a2_3p` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.27 | 0 | 0.0 | 49,381 | VERIFIED | `a0d326be0b77` | `229d2cd6a86f` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l1_a0_p0_b2_0_d3_e3_3_a2_3p` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.07 | 0.03 | 0.22 | 0 | 0.0 | 49,492 | VERIFIED | `89b9e49fb75c` | `7a75eeb86d30` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l4_p0_d4_b2_0_b3_0_b4_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.98 | 1.95 | 2.64 | 0 | 4.5 | 4,459,730 | VERIFIED | `df9851711f7b` | `cde1bc595578` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l2_a0_p0_b2_0_b3_0_d3_e3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 75.57 | 75.53 | 39.29 | 0 | 103.7 | 103,744,887 | VERIFIED | `306b0cbc4478` | `7c9bf05becf4` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k5_l0_p3_26e_27e_28f` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 177.69 | 177.67 | 119.99 | 0 | 198.5 | 198,505,430 | VERIFIED | `3854eccdb100` | `e221e94f5c67` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l2_a0_p0_b2_0_b3_1_d3_e3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 66.78 | 66.73 | 49.59 | 0 | 81.9 | 81,878,315 | VERIFIED | `1912ef7771e0` | `3fceb8a5ff2a` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l2_a0_p0_b2_0_b3_0_d2_e3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 240.02 | 239.99 | 0.00 | - | 0.0 | 0 | - | `68bc7c9c0f14` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml16_k5_l0_p3_26e_27e_28e` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 252.20 | 252.17 | 172.18 | 0 | 272.3 | 272,281,923 | VERIFIED | `e1e5b3e8f845` | `0fef20373b85` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l2_a0_p0_b2_1_d3_b3p_0_e3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 39.34 | 39.31 | 23.84 | 0 | 53.6 | 53,621,685 | VERIFIED | `bd0fc0eee583` | `c08f8ec00100` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l3_p0_d3_b2_0_b3_0_b4_0_e3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 35.27 | 35.26 | 21.12 | 0 | 52.4 | 52,402,542 | VERIFIED | `4654302a5196` | `ef3074a41965` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l1_a0_p0_b2_0_d2_e3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 63.58 | 63.53 | 44.69 | 0 | 78.3 | 78,311,507 | VERIFIED | `0cdb4f26da48` | `2afef9cb8fb3` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l1_a0_p0_b2_0_d3_e3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 73.24 | 73.20 | 51.83 | 0 | 79.4 | 79,366,001 | VERIFIED | `5143e3793da0` | `0c1f4f505882` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l3_p0_d2_b2_0_b3_0_b4_0_e3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 240.02 | 239.99 | 0.00 | - | 0.0 | 0 | - | `16fb93ad5e07` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l1_a0_p0_b2_0_d1_e3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 189.20 | 189.16 | 160.58 | 0 | 207.6 | 207,610,072 | VERIFIED | `ea21088c6510` | `6ba6a7d04acc` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l2_p0_b2_0_b3_0_d0_e3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 240.02 | 239.99 | 0.00 | - | 0.0 | 0 | - | `a75880ce5fc6` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k5_l0_p2_26e_27e_28b_29b` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 86.07 | 86.02 | 58.03 | 0 | 136.6 | 136,637,018 | VERIFIED | `0d9609a6a3fa` | `702fba53314c` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l2_p0_b2_0_b3_0_d1_e3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 240.02 | 239.99 | 0.00 | - | 0.0 | 0 | - | `984e77beb45d` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k5_l0_p3_26e_27e_28b_29b` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 94.85 | 94.80 | 70.27 | 0 | 128.6 | 128,639,618 | VERIFIED | `22e1d7e421d9` | `af4151f928ef` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k5_l0_p3_26e_27e_28b_29n` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 81.28 | 81.25 | 63.04 | 0 | 100.8 | 100,835,411 | VERIFIED | `db55220e5ad0` | `89ba1b94bb5f` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k5_l0_p2_26e_27e_28b_29n` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 120.23 | 120.17 | 89.74 | 0 | 152.1 | 152,147,072 | VERIFIED | `854a793505ac` | `f5e3bf6cffdf` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l2_a0_p0_b2_0_b3_0_d3_e3_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 51,372 | VERIFIED | `aca45acd3d6d` | `38d23bce791e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l2_a0_p0_b2_0_b3_0_d4_e3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 32.58 | 32.55 | 20.32 | 0 | 44.5 | 44,548,486 | VERIFIED | `bbfb4fbeef09` | `2d312d127b89` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l2_a0_p0_b2_0_b3_0_d3_e3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 205.18 | 205.11 | 125.47 | 0 | 254.5 | 254,505,741 | VERIFIED | `42e94e88db77` | `f68c0c34327d` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l2_a0_p0_b2_0_b3_0_d3_e3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 300.00 | 0.00 | - | 0.0 | 0 | - | `453eae33cb74` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l2_a0_p0_b2_0_b3_0_d3_e3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 241.24 | 241.17 | 168.09 | 0 | 309.2 | 309,170,895 | VERIFIED | `d098c136377b` | `f7b7bf67e19f` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l2_a0_p0_b2_0_b3_0_d4_e3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 243.34 | 243.31 | 175.28 | 0 | 324.5 | 324,537,937 | VERIFIED | `dd2accfaa570` | `3a53c8ff400d` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l2_a0_p0_b2_0_b3_0_d4_e3_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.04 | 300.01 | 0.00 | - | 0.0 | 0 | - | `bb2ed0a98017` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l3_a0_p0_b2_0_b3_0_b4_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.95 | 0.00 | - | 0.0 | 0 | - | `c3591d26a627` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l3_a0_p0_b2_0_b3_0_b4_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 135.98 | 135.94 | 88.94 | 0 | 128.5 | 128,466,642 | VERIFIED | `00d6e29eda11` | `1edc1ffb9061` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l4_p0_d3_b2_0_b3_0_b4_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 31.93 | 31.89 | 27.98 | 0 | 45.6 | 45,589,810 | VERIFIED | `a5cec7eec8f2` | `6e7a623a636f` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l4_p0_d4_b2_0_b3_0_b4_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 15.87 | 15.83 | 10.87 | 0 | 22.8 | 22,793,137 | VERIFIED | `46479d9d60ff` | `2947a482f522` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l2_a0_p0_b2_0_b3_0_d4_e3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 298.10 | 298.06 | 292.29 | 0 | 395.6 | 395,616,680 | VERIFIED | `f7866787f1fb` | `297972f415aa` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l1_a0_p0_b2_0_d3_e3_2_a2_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.22 | 0 | 0.0 | 49,381 | VERIFIED | `f9c6597de283` | `229d2cd6a86f` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l1_a0_p0_b2_0_d3_e3_2_a2_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.0 | 49,381 | VERIFIED | `7f62e6ec2361` | `229d2cd6a86f` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l4_p0_d3_b2_0_b3_0_b4_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 300.00 | 0.00 | - | 0.0 | 0 | - | `41f562a306c8` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l1_a0_p0_b2_0_d3_e3_3_a2_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.22 | 0 | 0.0 | 49,492 | VERIFIED | `ac4666884df2` | `7a75eeb86d30` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l1_a0_p0_b2_0_d3_e3_3_a2_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.22 | 0 | 0.0 | 49,492 | VERIFIED | `afe5e4decee3` | `7a75eeb86d30` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k1_m4_l4_p0_d4_b2_0_b3_0_b4_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.01 | 299.99 | 0.00 | - | 0.0 | 0 | - | `ee3b8b51927f` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l1_a0_p0_b2_0_d3_e3_3_a2_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.98 | 0.00 | - | 0.0 | 0 | - | `5bd4b0386960` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l2_a0_p0_b2_0_b3_0_d2_e3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.27 | 0 | 0.1 | 51,190 | VERIFIED | `6d90beecbafb` | `dc6a719a28d5` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l2_a0_p0_b2_0_b3_0_d2_e3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.99 | 0.00 | - | 0.0 | 0 | - | `0175120bede6` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l1_a0_p0_b2_0_d3_e3_2_a2_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 272.40 | 272.32 | 172.79 | 0 | 314.6 | 314,614,872 | VERIFIED | `3d72f16c8fea` | `2dffe1085b0f` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l2_a0_p0_b2_0_b3_0_d2_e3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.01 | 299.98 | 0.00 | - | 0.0 | 0 | - | `4b8520997edc` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l2_a0_p0_b2_0_b3_0_d3_e3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.03 | 299.99 | 0.00 | - | 0.0 | 0 | - | `4d787d982430` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l2_a0_p0_b2_0_b3_0_d3_e3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.99 | 0.00 | - | 0.0 | 0 | - | `bd24c4290fed` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l2_a0_p0_b2_0_b3_0_d3_e3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.99 | 0.00 | - | 0.0 | 0 | - | `4657ebd107d7` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l2_a0_p0_b2_0_b3_1_d3_e3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 186.89 | 186.81 | 134.40 | 0 | 184.2 | 184,202,062 | VERIFIED | `b9fad793256d` | `33ee6cf400ba` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l2_a0_p0_b2_0_b3_1_d3_e3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 237.79 | 237.75 | 137.99 | 0 | 242.9 | 242,938,711 | VERIFIED | `27c655f20e7f` | `17262683a65f` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l2_a0_p0_b2_0_b3_1_d3_e3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 181.39 | 181.37 | 121.13 | 0 | 187.7 | 187,666,946 | VERIFIED | `cc6108239b83` | `0258624bc7ce` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l2_a0_p0_b2_1_d3_b3p_0_e3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 163.09 | 163.07 | 112.08 | 0 | 199.5 | 199,466,914 | VERIFIED | `edd88daa09cb` | `cb564f14605d` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l2_a0_p0_b2_1_d3_b3p_0_e3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 243.85 | 243.76 | 183.29 | 0 | 282.1 | 282,141,744 | VERIFIED | `1bb4f24d66f8` | `cec89667d1f3` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l3_p0_d2_b2_0_b3_0_b4_0_e3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 53,198 | VERIFIED | `1d876de2fb87` | `1b9b434c79f2` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l3_p0_d2_b2_0_b3_0_b4_0_e3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 300.00 | 0.00 | - | 0.0 | 0 | - | `d9e56e243e85` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l3_p0_d2_b2_0_b3_0_b4_0_e3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.98 | 0.00 | - | 0.0 | 0 | - | `2549f1c180c3` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l2_a0_p0_b2_1_d3_b3p_0_e3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 209.75 | 209.68 | 125.93 | 0 | 231.0 | 231,035,273 | VERIFIED | `b44e43b45f9f` | `97382b9c9c1e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l3_p0_d3_b2_0_b3_0_b4_0_e3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.01 | 299.99 | 0.00 | - | 0.0 | 0 | - | `474d3d2d84df` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l3_p0_d3_b2_0_b3_0_b4_0_e3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.99 | 0.00 | - | 0.0 | 0 | - | `49510eb5e92e` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l1_a0_p0_b2_0_d1_e3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 194.95 | 194.92 | 147.73 | 0 | 246.2 | 246,212,921 | VERIFIED | `b7abec7e63b3` | `7477fe6f65c5` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k2_m3_l3_p0_d3_b2_0_b3_0_b4_0_e3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 288.80 | 288.77 | 205.73 | 0 | 381.9 | 381,917,112 | VERIFIED | `d12dece8ff93` | `d1f349de31bc` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l1_a0_p0_b2_0_d1_e3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 176.33 | 176.28 | 140.68 | 0 | 239.6 | 239,553,391 | VERIFIED | `8660e7795f1a` | `d4c544726989` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l1_a0_p0_b2_0_d2_e3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 177.78 | 177.74 | 122.18 | 0 | 240.2 | 240,202,542 | VERIFIED | `562f6d1a83c0` | `3f54eff12865` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l1_a0_p0_b2_0_d1_e3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 230.48 | 230.43 | 189.90 | 0 | 289.6 | 289,630,920 | VERIFIED | `8f71375998ef` | `15ae4c77e32c` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l1_a0_p0_b2_0_d2_e3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.02 | 299.96 | 0.00 | - | 0.0 | 0 | - | `5add1cee792e` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l1_a0_p0_b2_0_d2_e3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 160.43 | 160.37 | 117.18 | 0 | 199.4 | 199,389,047 | VERIFIED | `34995fd90d17` | `79f50d0e8576` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l2_p0_b2_0_b3_0_d0_e3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.22 | 0 | 0.1 | 51,155 | VERIFIED | `681cc79911b0` | `46fa137439df` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l2_p0_b2_0_b3_0_d0_e3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 51,155 | VERIFIED | `c09115332d7d` | `46fa137439df` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l2_p0_b2_0_b3_0_d0_e3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 51,155 | VERIFIED | `6efb877e94be` | `46fa137439df` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l1_a0_p0_b2_0_d3_e3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 149.70 | 149.68 | 97.08 | 0 | 191.1 | 191,082,299 | VERIFIED | `83db09c9b1d6` | `51368feb5101` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l2_p0_b2_0_b3_0_d1_e3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.07 | 0.04 | 0.27 | 0 | 0.1 | 51,275 | VERIFIED | `9d5fac2a3b74` | `de7f79a27f66` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l2_p0_b2_0_b3_0_d1_e3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.22 | 0 | 0.1 | 51,275 | VERIFIED | `d47a9c721188` | `de7f79a27f66` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k5_l0_p2_26e_27e_28b_29e` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 51,454 | VERIFIED | `c777d489f124` | `d2be000f40e1` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k5_l0_p2_26e_27e_28b_29f` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.22 | 0 | 0.1 | 51,454 | VERIFIED | `2815bcade29c` | `d2be000f40e1` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k5_l0_p3_26e_27e_28b_29e` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.22 | 0 | 0.1 | 53,160 | VERIFIED | `5f03dc41014e` | `6db5bd6244c6` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k5_l0_p3_26e_27e_28b_29f` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.07 | 0.03 | 0.22 | 0 | 0.1 | 53,160 | VERIFIED | `1f2fb8d3b429` | `6db5bd6244c6` |
| `p2b_4_1_5_n32_second_cnc_c00` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 0.11 | 0.08 | 0.42 | 0 | 0.5 | 490,898 | VERIFIED | `42a88170e0c5` | `1a116f3587d1` |
| `p2b_4_1_5_n32_second_cnc_c01` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 0.12 | 0.11 | 0.42 | 0 | 0.5 | 492,085 | VERIFIED | `13472b9e6303` | `0fa564d5775b` |
| `p2b_4_1_5_n32_second_cnc_c02` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 0.12 | 0.09 | 0.52 | 0 | 0.5 | 492,021 | VERIFIED | `3440e980ca1a` | `76c4c75db98c` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l1_a0_p0_b2_0_d3_e3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 156.58 | 156.54 | 128.95 | 0 | 194.4 | 194,357,710 | VERIFIED | `662126c1e4f3` | `71255b6517d9` |
| `p2b_4_1_5_n32_second_cnc_c04` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 0.17 | 0.11 | 0.52 | 0 | 0.5 | 471,854 | VERIFIED | `cc22981f8b67` | `841c786a1127` |
| `p2b_4_1_5_n32_second_cnc_c05` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 0.12 | 0.08 | 0.52 | 0 | 0.5 | 471,854 | VERIFIED | `28d9a727126b` | `841c786a1127` |
| `p2b_4_1_5_n32_second_cnc_c06` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 0.12 | 0.09 | 0.52 | 0 | 0.5 | 471,854 | VERIFIED | `3891ee2f3a4e` | `841c786a1127` |
| `p2b_4_1_5_n32_second_cnc_c07` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 0.11 | 0.08 | 0.52 | 0 | 0.5 | 471,854 | VERIFIED | `b1a4c34db4e9` | `841c786a1127` |
| `p2b_4_1_5_n32_second_cnc_c03` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 43.63 | 43.60 | 108.34 | 0 | 49.1 | 49,093,461 | VERIFIED | `4a1bffbf23cc` | `de48a3e44d59` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l1_a0_p0_b2_0_d3_e3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 198.54 | 198.52 | 165.48 | 0 | 248.0 | 248,046,490 | VERIFIED | `662e99306d7b` | `8b763c732672` |
| `p2b_4_1_5_n32_second_cnc_c10` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 0.11 | 0.08 | 0.47 | 0 | 0.5 | 505,883 | VERIFIED | `fa098befc0c7` | `8ba4dbfc6abe` |
| `p2b_4_1_5_n32_second_cnc_c09` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 10.32 | 10.30 | 32.83 | 0 | 13.0 | 13,041,271 | VERIFIED | `98f48efdd914` | `95458e0f8ded` |
| `p2b_4_1_5_n32_second_cnc_c08` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 22.53 | 22.50 | 67.53 | 0 | 27.1 | 27,065,420 | VERIFIED | `9b5864178c3f` | `34d82221f99a` |
| `p2b_4_1_5_n32_second_cnc_c11` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 28.29 | 28.28 | 75.17 | 0 | 32.9 | 32,864,416 | VERIFIED | `10389baa5f55` | `7a40c3b8714a` |
| `p2b_4_1_5_n32_second_cnc_c14` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 0.12 | 0.09 | 0.52 | 0 | 0.5 | 473,606 | VERIFIED | `9bd50e4b7778` | `eeed9905453b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml17_k3_m2_l2_p0_b2_0_b3_0_d1_e3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 300.01 | 299.98 | 0.00 | - | 0.0 | 0 | - | `9f983e30022a` | `-` |
| `p2a_4_1_5_n33_primary` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNKNOWN | 0 | 300.01 | 299.95 | 0.00 | - | 0.0 | 0 | - | `16d0957a7711` | `-` |
| `p2a_4_1_5_n33_primary_cnc_c00` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNSAT | 20 | 0.12 | 0.07 | 0.42 | 0 | 0.1 | 96,368 | VERIFIED | `7820cbdf085b` | `39de6858591c` |
| `p2a_4_1_5_n33_primary_cnc_c01` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNSAT | 20 | 0.12 | 0.07 | 0.42 | 0 | 0.1 | 96,368 | VERIFIED | `a98d0e5f117f` | `39de6858591c` |
| `p2a_4_1_5_n33_primary_cnc_c02` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNSAT | 20 | 0.12 | 0.08 | 0.42 | 0 | 0.1 | 96,368 | VERIFIED | `f196240f5bbb` | `39de6858591c` |
| `p2b_4_1_5_n32_second_cnc_c13` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 172.84 | 172.81 | 439.76 | 0 | 182.3 | 182,293,547 | VERIFIED | `b7462e3f0198` | `c744942f2d22` |
| `p2a_4_1_5_n33_primary_cnc_c04` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNSAT | 20 | 0.11 | 0.06 | 0.42 | 0 | 0.1 | 101,338 | VERIFIED | `260fce198e5a` | `9cb6a6c4d1f0` |
| `p2a_4_1_5_n33_primary_cnc_c05` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNSAT | 20 | 0.12 | 0.06 | 0.42 | 0 | 0.1 | 101,338 | VERIFIED | `76270f721187` | `9cb6a6c4d1f0` |
| `p2a_4_1_5_n33_primary_cnc_c06` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNSAT | 20 | 0.11 | 0.06 | 0.42 | 0 | 0.1 | 101,338 | VERIFIED | `2761aa411aed` | `9cb6a6c4d1f0` |
| `p2a_4_1_5_n33_primary_cnc_c07` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNSAT | 20 | 1.47 | 1.44 | 1.22 | 0 | 4.1 | 4,128,203 | VERIFIED | `fa93be45a399` | `f4cb8854b107` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml18_k1_m4_l2_a0_p0_b2_0_b3_0_d3_e3_2_e4_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 180.01 | 179.99 | 0.00 | - | 0.0 | 0 | - | `83c2e28d661c` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml18_k1_m4_l2_a0_p0_b2_0_b3_0_d3_e3_2_e4_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 180.01 | 179.97 | 0.00 | - | 0.0 | 0 | - | `cde1b4870e13` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml18_k1_m4_l2_a0_p0_b2_0_b3_0_d4_e3_4_e4_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 180.02 | 179.98 | 0.00 | - | 0.0 | 0 | - | `da236336a6c4` | `-` |
| `p2b_4_1_5_n32_second_cnc_c15` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNKNOWN | 0 | 1200.02 | 1199.95 | 0.00 | - | 0.0 | 0 | - | `334ce821c925` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml18_k1_m4_l2_a0_p0_b2_0_b3_0_d4_e3_4_e4_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 180.02 | 180.00 | 0.00 | - | 0.0 | 0 | - | `0bfadbaeb30a` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml18_k1_m4_l3_a0_p0_b2_0_b3_0_b4_0_d4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 180.01 | 179.99 | 0.00 | - | 0.0 | 0 | - | `bca535cd2be9` | `-` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml18_k1_m4_l4_p0_d3_b2_0_b3_0_b4_0_e3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 180.01 | 179.99 | 0.00 | - | 0.0 | 0 | - | `2a336affe1bd` | `-` |
| `p2a_4_1_5_n33_primary_cnc_c03` | P2A | (4,1,5) n=33 | primary | `encoder.py` | UNKNOWN | 0 | 1200.02 | 1199.93 | 0.00 | - | 0.0 | 0 | - | `0e92000e05ff` | `-` |
| `p2b_4_1_5_n32_second_cnc_c12` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 496.93 | 496.82 | 1160.75 | 0 | 461.2 | 461,215,962 | VERIFIED | `ca10882d3571` | `6f94e349a06d` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6f` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 18.18 | 18.15 | 56.93 | 0 | 25.2 | 25,203,707 | VERIFIED | `6ada612a0575` | `c1573f0f435f` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7f` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 2.68 | 2.66 | 1.37 | 0 | 4.2 | 4,224,150 | VERIFIED | `abc9d4ab0e4d` | `95b8e6e968e9` |
| `p2b_4_1_5_n32_second_cnc_c15_5b` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 69.70 | 69.66 | 200.00 | 0 | 83.8 | 83,806,071 | VERIFIED | `2fdb88dd1a01` | `411ce970a30f` |
| `p2b_4_1_5_n32_second_cnc_c15_5f` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 129.29 | 129.28 | 347.35 | 0 | 140.6 | 140,615,891 | VERIFIED | `fb04079a7157` | `210409f77e43` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6b` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 83.14 | 83.10 | 252.20 | 0 | 88.0 | 87,998,440 | VERIFIED | `9b3db8586877` | `d26d0620923b` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7b` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 93.70 | 93.68 | 278.93 | 0 | 97.1 | 97,120,389 | VERIFIED | `b1ec7ea5b5b0` | `2e1d0847453a` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7n_8b` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 102.13 | 102.06 | 205.83 | 0 | 94.9 | 94,865,323 | VERIFIED | `e0a7396ad50c` | `8af0ac583bf2` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7n_8f` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 190.44 | 190.38 | 382.45 | 0 | 162.9 | 162,905,432 | VERIFIED | `6be3c4834a66` | `dd5a886c01b4` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6e` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNKNOWN | 0 | 900.02 | 899.95 | 0.00 | - | 0.0 | 0 | - | `ca238dc982f0` | `-` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7e` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNKNOWN | 0 | 900.05 | 889.52 | 0.00 | - | 0.0 | 0 | - | `862c39deb7db` | `-` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7n_8e` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNKNOWN | 0 | 900.03 | 888.75 | 0.00 | - | 0.0 | 0 | - | `c600ca7f7ec3` | `-` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6e_x30f` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 111.05 | 107.83 | 302.81 | 0 | 112.8 | 112,791,563 | VERIFIED | `070f7392681b` | `7041f45d56f2` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6e_x30b` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 143.85 | 123.93 | 295.24 | 0 | 126.4 | 126,357,784 | VERIFIED | `7e1048c38005` | `19d1c657d5e5` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7n_8n` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNKNOWN | 0 | 900.05 | 863.12 | 0.00 | - | 0.0 | 0 | - | `ceac10f3cf6c` | `-` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6e_x30n_x31n_u3x30f` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 0.17 | 0.11 | 0.57 | 0 | 0.5 | 483,325 | VERIFIED | `e798e1c75239` | `72b26bb42599` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6e_x30n_x31f` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 84.09 | 84.07 | 224.20 | 0 | 101.9 | 101,854,382 | VERIFIED | `f1ed699dcea2` | `8009e885b9ca` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6e_x30n_x31n_u3x30b` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 35.92 | 35.86 | 87.13 | 0 | 36.4 | 36,429,881 | VERIFIED | `188a0522714b` | `91f9b6630f2e` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6e_x30n_x31b` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 91.18 | 91.14 | 244.95 | 0 | 111.8 | 111,794,651 | VERIFIED | `b503c7ea34f2` | `b25877d4c03b` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7e_x30f` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 123.19 | 123.14 | 311.24 | 0 | 133.0 | 132,994,877 | VERIFIED | `8bfdc8ef81b8` | `f1e1ddb55c94` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7e_x30b` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 129.79 | 129.74 | 346.45 | 0 | 152.6 | 152,555,775 | VERIFIED | `3f82f6dd6dae` | `6b4b5b8914e0` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7e_x30n_x31n_u3x30f` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 0.12 | 0.11 | 0.57 | 0 | 0.5 | 483,313 | VERIFIED | `ca861f99a3cb` | `281ba8de3d02` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7e_x30n_x31f` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 128.19 | 128.13 | 299.97 | 0 | 143.2 | 143,152,353 | VERIFIED | `3783716886ae` | `b8f0694bc07d` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7e_x30n_x31n_u3x30b` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 35.62 | 35.57 | 95.77 | 0 | 45.3 | 45,299,421 | VERIFIED | `6be057d2a1a2` | `2a7faa835938` |
| `p2b_4_1_5_n32_second_cnc_c15_5e` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 762.57 | 762.43 | 1838.78 | 0 | 787.4 | 787,436,220 | VERIFIED | `1f25e32671e2` | `6a6a5983d533` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7e_x30n_x31b` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 94.74 | 94.71 | 244.30 | 0 | 114.4 | 114,356,572 | VERIFIED | `7eca03a29d8b` | `cd766d70c548` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7n_8e_x30f` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 103.13 | 103.11 | 252.84 | 0 | 127.7 | 127,720,500 | VERIFIED | `6c2e5a357f78` | `4dd372b1ece3` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7n_8e_x30n_x31n_u3x30f` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 0.12 | 0.08 | 0.57 | 0 | 0.5 | 483,296 | VERIFIED | `022471c1c73d` | `c2eb540006cd` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7n_8e_x30n_x31n_u3x30b` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 35.72 | 35.67 | 90.82 | 0 | 38.8 | 38,806,916 | VERIFIED | `b515b6e1cbb2` | `0bccc2e28ef9` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7n_8e_x30n_x31f` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 97.33 | 97.30 | 295.44 | 0 | 131.3 | 131,298,862 | VERIFIED | `3e5a3c242d2d` | `80c749e3790e` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7n_8e_x30n_x31b` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 95.92 | 95.89 | 285.89 | 0 | 127.7 | 127,655,685 | VERIFIED | `a9e55cd97847` | `e8d9807bd9d5` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6n_7n_8e_x30b` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 150.78 | 150.72 | 427.72 | 0 | 192.0 | 192,041,484 | VERIFIED | `f5d6c04e609c` | `dc09fe6e278e` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6e_x30n_x31n_u3x30e` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 70.32 | 70.30 | 224.08 | 0 | 82.8 | 82,787,371 | VERIFIED | `467ef03ceae6` | `2808de93014b` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6e_x30n_x31n_u3x30n` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNKNOWN | 0 | 480.02 | 479.96 | 0.00 | - | 0.0 | 0 | - | `222346c6f83d` | `-` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6e_x30n_x31e` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 426.07 | 426.01 | 693.05 | -15 | 388.4 | 388,391,533 | NO_VERDICT | `c4c5eb5e4249` | `f8e4971d5957` |
| `p2b_4_1_5_n32_second_cnc_c15_5n_6e_x30e` | P2B | (4,1,5) n=32 | second | `mc_encoder_p2.py` | UNSAT | 20 | 418.61 | 418.55 | 705.19 | -15 | 396.6 | 396,632,006 | NO_VERDICT | `abf886ac3af9` | `04a95ab28d6c` |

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
