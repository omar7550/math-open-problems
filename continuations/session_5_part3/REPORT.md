# Tranche `session_5_part3` Report (`mixed-cages-open-entries`)

Status: **CLOSED (single uninterrupted `compute-server` driver session, `2026-12-02T06:23:25Z` to `2026-12-02T10:09:47Z`, `3h 46m 22s` wall <= 4 h cap, clean graceful drain exit via `STOP=drain` with 0 interrupted `drat-trim` checks; P1 `(4,6,4)` n=31 primary advanced from `12/22` to `76/90` verified cubes in `k0to5_ml2` / `76/98` in `k0to5_ml3` [partial cover — NOT YET CLOSED, evidence of no new lower bound yet]; `certs/witness_4_6_4_n32.json` 3/3 independently verified; P2A/P2B/P3 unreached within 4 h cap)**

## Executive Summary

Every lower bound established in this project is **computer-assisted, with DRAT proofs checked by `drat-trim`, dependent on the encoder**. Partial cube covers decide nothing and are NOT counted toward any lower bound. Encoders are **byte-for-byte unchanged** from `session_4` and `session_5_part2` (`encoder.py`, `encoder_r1_high_g.py`, `mc_encoder.py`, `mc_encoder_plus.py`, `mc_encoder_walk.py`, `mc_encoder_p2.py`), using pinned `kissat 4.0.4` (commit `8af8e56f174b778aef3aa45af9f739b2a5f492c2`) and `drat-trim` (commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, `drat-trim.c` SHA-256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`, compiled with `-O2 -std=gnu99`). The mandatory pre-launch exact-oracle micro-trial (`out/micro_trial.log`) passed all 10 known SAT/UNSAT cases plus the 16-cube CnC tautology check.

Across **113** JSONL records in `out/results.jsonl` on the compute server (`workers = 4`, at most 2 concurrent `drat-trim` checks for proofs >= 300 MB, `--max-wall-sec 14400`, clean graceful drain via `STOP=drain`):
- **Refuted runs (UNSAT with verified DRAT proofs):** `64` runs, totaling **2.134 GB** (`2,133,741,599` bytes), `1637.44 s` wall-clock solver time (`1574.37 s` solver CPU time), and `1126.08 s` `drat-trim` verification time.
- **SAT runs (triple-verified):** `0` runs.
- **Unverified UNSAT runs (interrupted `drat-trim`):** `0` runs.
- **UNKNOWN runs (time limit reached; evidence of nothing):** `49` runs, `51061.56 s` wall-clock solver time (`50574.85 s` solver CPU time).

## Verified Upper-Bound Witness Constructed & 3/3 Checked

- **`certs/witness_4_6_4_n32.json`** (SHA-256 `1c9f5dc1352efe21ee1d9773012e73b1d70dc9260a9f4f8eab23d318687541f1`): Explicit `(4,6,4)`-mixed graph on **`n = 32`** vertices (`|E| = 64`, `|A| = 192`, regular edge degree `4`, out-degree `6`, in-degree `6`, exact girth `4`, 4-cycle witness `[0, 16, 1, 17]`), constructed via Theorem 3.3 of T. B. Jajcayova and R. Jajcay (*Art Discrete Appl. Math.* 8 (2025) #P3.03; also Theorem 2.2 of arXiv:2610.14110v1, `n = 2r + 4z = 32`).
  - Triple-verified (`out/witness_4_6_4_n32_verify.json`, `all_ok = True`): `verifier.py` PASS, `verify_witness_bruteforce.py` PASS, `mc_graph.py` PASS.

## Priority 1 — `(4,6,4)` n=31 Primary (`encoder.py` Option A): Structural Breakthrough & Partial Cover (Resumable)

Continuing strictly from `session_5_part2/out/p4_4_6_4_n31_primary_cnc_refined1_meta.json` with identical `base_cnf_sha256 = b4de4f704211185ae2e69cb645a289b35f57717c954d55204a717a41bd8bfdaa` (`42,176` vars, `153,389` clauses; unchanged `encoder.py` SHA-256 `5e9aa3a01de7bf89c1870f569f4e90ff59c6858eb8599adaccc34a3f46613396`), this tranche **banked 64 new DRAT-verified cubes** (`2,133,741,599` proof bytes in Part 3; **3,739,838,334 total verified proof bytes** merged across Part 2 + Part 3) and uncovered the exact combinatorial bottleneck governing `(4,6,4)` n=31 under `build_eb_root` + `lex_max`:

1. **Root cause of Part 2's `refined1` stall:** `subsplit_cubes.py` defaulted `tree_size = n - 4 = 27` (because `encoder.py` records `vertex_roles['X'] = [22..30]` rather than `tree_size`), jumping to `(u=2, x=27)` instead of continuing on `x=22`. All 8 `(u=2, x=27)` sub-cubes timed out at `1200 s`.
2. **Exact symmetry collapse on `M1_l1 = [2,3,4,5]` vs `x=22` and `A(0, 22) = 487`:** Splitting the 4 open branches `{c05, c07, c13, c15}` on `(u=4, x=22)` (`e=132, a_xu=1130`) and 3-way on `(u=5, x=22)` (`e=157, a_xu=1131`) refuted **all 24** `S(22, u) = 1` sub-cubes in `14.59 s`–`66.14 s` CPU. Splitting the remaining 8 `u5b2` cubes on `A(0, 22) = 487` refuted **all 8** `-487` (`NOT 0->22`) cubes in `24.75 s`–`45.98 s` CPU (`lex_max` cascades `-487` to forbid all `0 -> X`, and arc-reversal `rev` simultaneously forbids all `X -> 1`).
3. **Exact Boolean complement collapse (`k0to5`, 61 exact disjoint cubes over 16 variables, exhaustively verified over all `2^16 = 65,536` truth assignments with `hits == 1`):** Factored the complement of the 44 verified cubes into 12 trivial `0.02 s`–`0.03 s` 2-cycle mutex cubes plus the single cube `C_487` partitioned by `k = |N^+(0) cap X| in {1..5}` (`A(0, 23..26) = 488..491`).
4. **Spine out-/in-arc partition (`k0to5_m` -> `k0to5_ml` -> `k0to5_ml2` -> `k0to5_ml3`, inductively verified exact disjoint tautology via `src/verify_p1_chain.py`):** Splitting `k1..k4` by `m = |N^+(0) cap M2_l1|` (`A(0, 6..9) = 471..474`) immediately refuted every branch with `b = 5 - k - m >= 2` (and `k3_m1`, `k4_m0`) in `4.43 s`–`255.53 s` CPU, plus all degree-overflow cubes in `0.02 s`–`0.03 s`. Splitting `k5` and `k2_m2/k2_m3/k3_m2` by the reversal-dual `l = |N^-(1) cap M1_l1|` (`A(2..5, 1) = 527, 557, 587, 617`) immediately refuted `k5_l1..l4`, `k2_m2_l3..l4`, `k2_m3_l4` in `0.02 s`–`0.03 s`, `k2_m2_l0` in `64.53 s`, and `k2_m2_l1` in `164.48 s`.

### Merged Cover Status (Partial Cover — NOT Counted Toward Any Lower Bound Yet)

- **Active partition `out/p1_4_6_4_n31_primary_cnc_k0to5_ml2_meta.json` (`90` exact disjoint cubes):** **`76/90` DRAT-verified** (`12` from Part 2 + `64` from Part 3), **`14` open cubes remaining**:
  - `k1_m3` (1 cube, timed out `900s`; pre-split into 5 `l0..l4` cubes in `k0to5_ml3`), `k1_m4` (1 cube, timed out `900s`), `k2_m2_l2` (1 cube, timed out `480s`), `k2_m3_l0..l3` (4 cubes, timed out `480s`), `k3_m2_l0..l4` (5 cubes: `l0, l1` timed out `480s`; `l2, l3, l4` unreached — `l3, l4` likely `0.03s`!), `k4_m1` (1 cube, timed out `600s`; pre-split into 5 `l0..l4` cubes in `k0to5_ml3`), and `k5_l0` (1 cube, timed out `600s`).
- **Pre-split handoff partition `out/p1_4_6_4_n31_primary_cnc_k0to5_ml3_meta.json` (`98` exact disjoint cubes):** **`76/98` DRAT-verified**, **`22` open cubes** (all with `b <= 1` and `k >= 1`; next clean split axis for Part 4 is `|N^-(1) cap X|` via `A(22..26, 1) = 1127, 1157, 1187, 1217, 1247`, which is the exact reversal-dual of `k = |N^+(0) cap X|`).
- **Current verified bound for `(4,6,4)` remains unchanged:** `n(4,6,4) >= 31` (dual-encoder at order `30` with `session_3` audit; upper bound `<= 32` witnessed by `certs/witness_4_6_4_n32.json`). Closing the remaining 14 cubes of `k0to5_ml2` (all sharing `base_cnf_sha256 = b4de4f704211...`) in Part 4 will immediately establish **`n(4,6,4) = 32`** (one encoder family at order `31`).

## Unreached Lower-Priority Goals (Queued, Untouched Within 4 h Cap)

- **P2A — `(4,1,5)` n=33 (primary, `encoder.py` Option A):** Unreached (priority 10). Bound remains `n(4,1,5) >= 33` (one encoder family at order 32; interval `[33, 34]`).
- **P2B — `(4,1,5)` n=32 (second, `mc_encoder_p2.py` T3+):** Unreached (priority 20).
- **P3 — J3 `(1,3,8)` n=26 (second, `mc_encoder_walk.py` T3):** Unreached (priority 30); cumulative cover remains `41/64` verified.

## Complete Run Table (generated from `out/results.jsonl`)

| Tag | Goal | Instance | Encoder family | Encoder file | Result | Exit | Wall (s) | CPU (s) | Check (s) | drat rc | Proof (MB) | Proof bytes | DRAT | CNF SHA-256 (12) | Proof SHA-256 (12) |
|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| `p1_4_6_4_n31_primary_cnc_refined2_c05_s1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.02 | 1199.83 | 0.00 | — | 0.0 | 0 | — | `92c58374e976` | `—` |
| `p1_4_6_4_n31_primary_cnc_refined2_c05_s0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.03 | 1199.94 | 0.00 | — | 0.0 | 0 | — | `ae8a64975dbf` | `—` |
| `p1_4_6_4_n31_primary_cnc_refined2_c05_s2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.02 | 1199.94 | 0.00 | — | 0.0 | 0 | — | `5b40fb973dfa` | `—` |
| `p1_4_6_4_n31_primary_cnc_refined2_c05_s3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.01 | 1199.92 | 0.00 | — | 0.0 | 0 | — | `b4d557307140` | `—` |
| `p1_4_6_4_n31_primary_cnc_refined2_c07_s2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.02 | 1159.71 | 0.00 | — | 0.0 | 0 | — | `1ae925e2b4b6` | `—` |
| `p1_4_6_4_n31_primary_cnc_refined2_c07_s3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.01 | 1159.91 | 0.00 | — | 0.0 | 0 | — | `d8b4bb241420` | `—` |
| `p1_4_6_4_n31_primary_cnc_refined2_c07_s0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.04 | 1156.43 | 0.00 | — | 0.0 | 0 | — | `70033806fc37` | `—` |
| `p1_4_6_4_n31_primary_cnc_refined2_c07_s1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.03 | 1158.93 | 0.00 | — | 0.0 | 0 | — | `aceb90f160c4` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u4_c05_s0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 84.60 | 66.14 | 54.50 | 0 | 61.7 | 61,728,045 | VERIFIED | `63a8f041b125` | `0ce4bde3801e` |
| `p1_4_6_4_n31_primary_cnc_x22_u4_c05_s2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 42.65 | 30.27 | 22.45 | 0 | 29.1 | 29,085,181 | VERIFIED | `e960bfc1da34` | `3922bae93d49` |
| `p1_4_6_4_n31_primary_cnc_x22_u4_c07_s0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 55.13 | 42.30 | 30.82 | 0 | 39.8 | 39,758,335 | VERIFIED | `5e54ada1d16a` | `0efe41eefd62` |
| `p1_4_6_4_n31_primary_cnc_x22_u4_c07_s2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 30.28 | 25.45 | 20.72 | 0 | 27.4 | 27,351,494 | VERIFIED | `854db8c2dce7` | `a886ad4860c9` |
| `p1_4_6_4_n31_primary_cnc_x22_u4_c13_s0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 44.12 | 31.98 | 29.72 | 0 | 30.3 | 30,255,823 | VERIFIED | `e1430b9488c8` | `0374915ef96d` |
| `p1_4_6_4_n31_primary_cnc_x22_u4_c13_s2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 22.99 | 22.42 | 13.83 | 0 | 23.5 | 23,453,076 | VERIFIED | `4738dbaa04ef` | `f85ef41f1769` |
| `p1_4_6_4_n31_primary_cnc_x22_u4_c15_s0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 33.63 | 33.55 | 27.53 | 0 | 40.0 | 39,960,664 | VERIFIED | `8292ee1f63b4` | `49fb1afee715` |
| `p1_4_6_4_n31_primary_cnc_x22_u4_c15_s2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 42.38 | 42.33 | 32.93 | 0 | 56.3 | 56,311,251 | VERIFIED | `6b8172db9168` | `ce5e04705487` |
| `p1_4_6_4_n31_primary_cnc_refined2_c13_s0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.05 | 1108.65 | 0.00 | — | 0.0 | 0 | — | `a1d0c68605b5` | `—` |
| `p1_4_6_4_n31_primary_cnc_refined2_c13_s1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.05 | 1111.98 | 0.00 | — | 0.0 | 0 | — | `403364217a50` | `—` |
| `p1_4_6_4_n31_primary_cnc_refined2_c13_s2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.07 | 1106.97 | 0.00 | — | 0.0 | 0 | — | `a02bcce52485` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u4_c05_s1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.03 | 1199.85 | 0.00 | — | 0.0 | 0 | — | `9fdae8d8f207` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u4_c05_s3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.03 | 1199.94 | 0.00 | — | 0.0 | 0 | — | `b40573c37ab0` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u4_c07_s1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.02 | 1199.94 | 0.00 | — | 0.0 | 0 | — | `3e7553188a74` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u4_c07_s3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.02 | 1199.85 | 0.00 | — | 0.0 | 0 | — | `e9c8bfe63891` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u4_c13_s1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.01 | 1199.88 | 0.00 | — | 0.0 | 0 | — | `f5528e163185` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c05_s1_u5b0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 28.33 | 28.30 | 21.42 | 0 | 44.4 | 44,417,787 | VERIFIED | `3ace143468d4` | `4e10244db0a5` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c05_s1_u5b1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 20.12 | 20.08 | 11.02 | 0 | 28.3 | 28,315,805 | VERIFIED | `450df5f28fa9` | `d89bfdec6359` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c05_s3_u5b0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 29.59 | 29.56 | 13.48 | 0 | 41.5 | 41,475,716 | VERIFIED | `cc685f95fc46` | `7d465917e538` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c05_s3_u5b1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 17.77 | 17.73 | 10.87 | 0 | 28.4 | 28,434,538 | VERIFIED | `54ac315c285e` | `bf35d213162b` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c07_s1_u5b0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 25.57 | 25.52 | 20.62 | 0 | 38.6 | 38,624,506 | VERIFIED | `166164200373` | `6ac72470df52` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c07_s1_u5b1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 20.27 | 20.23 | 11.12 | 0 | 25.2 | 25,187,435 | VERIFIED | `d9ce307e122e` | `ce3b2b7a70ca` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c07_s3_u5b0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 22.72 | 22.71 | 13.23 | 0 | 34.1 | 34,142,843 | VERIFIED | `c533ab8d65da` | `7762037dc60d` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c07_s3_u5b1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 14.63 | 14.59 | 8.48 | 0 | 22.7 | 22,687,007 | VERIFIED | `62dfe084282e` | `22c4d9ec53ca` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c13_s1_u5b0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 26.57 | 26.54 | 14.33 | 0 | 39.0 | 38,968,622 | VERIFIED | `419b11fa37e8` | `157f036f92e7` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c13_s1_u5b1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 21.02 | 20.98 | 10.72 | 0 | 29.1 | 29,095,805 | VERIFIED | `3bdd86667225` | `856aa61509aa` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c13_s3_u5b0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 18.33 | 18.30 | 12.22 | 0 | 29.9 | 29,863,688 | VERIFIED | `4ed975facd7f` | `0abd98c60cb8` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c13_s3_u5b1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 19.04 | 19.01 | 10.27 | 0 | 28.1 | 28,096,113 | VERIFIED | `0c38d2a4ba50` | `28303f0a905b` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c15_s1_u5b0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 27.12 | 27.09 | 18.43 | 0 | 32.0 | 32,000,945 | VERIFIED | `0ccc79dc6e47` | `6d4da2318e5c` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c15_s1_u5b1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 21.37 | 21.32 | 11.17 | 0 | 27.4 | 27,422,022 | VERIFIED | `9b0bb4c01c31` | `86d809a619b1` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c15_s3_u5b0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 20.12 | 20.09 | 13.59 | 0 | 25.1 | 25,135,505 | VERIFIED | `f1835e76e836` | `ea877487e8e9` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c15_s3_u5b1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 17.27 | 17.25 | 13.33 | 0 | 29.8 | 29,818,395 | VERIFIED | `346028b2cb2f` | `83fb0bfe29a7` |
| `p1_4_6_4_n31_primary_cnc_x22_u4_c13_s3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.02 | 1199.93 | 0.00 | — | 0.0 | 0 | — | `76742f701006` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u4_c15_s1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.01 | 1199.88 | 0.00 | — | 0.0 | 0 | — | `226b39bc7c89` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c05_s1_u5b2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.01 | 1199.92 | 0.00 | — | 0.0 | 0 | — | `9d8bf656fbdb` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c05_s3_u5b2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.01 | 1199.82 | 0.00 | — | 0.0 | 0 | — | `b3392e9ccd9d` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c07_s1_u5b2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.04 | 1199.89 | 0.00 | — | 0.0 | 0 | — | `c4d6584e6faf` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c07_s3_u5b2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.06 | 1199.95 | 0.00 | — | 0.0 | 0 | — | `f8f5c6536d79` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_c13_s1_u5b2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.06 | 1199.92 | 0.00 | — | 0.0 | 0 | — | `e8d159fb068a` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_spine_u5i08_sp0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 46.02 | 45.98 | 36.22 | 0 | 74.6 | 74,559,549 | VERIFIED | `d3b458d4c212` | `5a8d1d7f5231` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_spine_u5i12_sp0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 44.68 | 44.64 | 27.63 | 0 | 70.9 | 70,891,100 | VERIFIED | `b98174892849` | `013d056b98bd` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_spine_u5i17_sp0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 41.82 | 41.80 | 31.62 | 0 | 64.5 | 64,519,112 | VERIFIED | `64ef8884b47e` | `c3cb8f2cecda` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_spine_u5i21_sp0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 30.77 | 30.72 | 17.48 | 0 | 49.7 | 49,726,279 | VERIFIED | `702e7810a166` | `de638cc1e419` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_spine_u5i34_sp0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 24.78 | 24.75 | 14.84 | 0 | 40.5 | 40,495,376 | VERIFIED | `7ee927fb9280` | `27cc7e39d33a` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_spine_u5i30_sp0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 29.18 | 29.15 | 23.03 | 0 | 47.5 | 47,499,636 | VERIFIED | `a37086fa3414` | `7858793457c1` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_spine_u5i39_sp0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 29.38 | 29.34 | 22.07 | 0 | 39.1 | 39,069,931 | VERIFIED | `7169ec9bcd39` | `85da4fdaae6b` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_spine_u5i43_sp0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 37.08 | 37.07 | 26.77 | 0 | 54.4 | 54,378,911 | VERIFIED | `9fdee5969222` | `209b877cd796` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_spine_u5i08_sp1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.06 | 1199.83 | 0.00 | — | 0.0 | 0 | — | `cf2927c2b2a5` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_spine_u5i08_sp2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.06 | 1199.95 | 0.00 | — | 0.0 | 0 | — | `fff77b277618` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_spine_u5i12_sp1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.06 | 1199.91 | 0.00 | — | 0.0 | 0 | — | `5069788bc5e3` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_spine_u5i17_sp1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.02 | 1199.93 | 0.00 | — | 0.0 | 0 | — | `727b576f271d` | `—` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_spine_u5i21_sp1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.06 | 1199.94 | 0.00 | — | 0.0 | 0 | — | `e815887cf5bb` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_k1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.02 | 1199.86 | 0.00 | — | 0.0 | 0 | — | `518c988b88b4` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_k2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.01 | 1199.80 | 0.00 | — | 0.0 | 0 | — | `9225c47a06f5` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_mutex_u0_547_1128` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.27 | 0 | 0.0 | 36,255 | VERIFIED | `29787c827e07` | `a8fbae1e714e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_mutex_u0_577_1129` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.07 | 0.03 | 0.22 | 0 | 0.0 | 36,255 | VERIFIED | `72e6ef24be0f` | `a8fbae1e714e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_mutex_u0_607_1130` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.22 | 0 | 0.0 | 36,255 | VERIFIED | `57c4d0dfef47` | `a8fbae1e714e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_mutex_u1_547_1128` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.22 | 0 | 0.0 | 36,161 | VERIFIED | `c4f6a4ccc768` | `8fc1cd7895fd` |
| `p1_4_6_4_n31_primary_cnc_k0to5_mutex_u1_577_1129` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.0 | 36,161 | VERIFIED | `c9b64f361fcf` | `8fc1cd7895fd` |
| `p1_4_6_4_n31_primary_cnc_k0to5_mutex_u2_547_1128` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.22 | 0 | 0.0 | 36,166 | VERIFIED | `308affde12b5` | `ab03db0dd923` |
| `p1_4_6_4_n31_primary_cnc_k0to5_mutex_u2_607_1130` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.22 | 0 | 0.0 | 36,166 | VERIFIED | `0ebaac32c3b3` | `ab03db0dd923` |
| `p1_4_6_4_n31_primary_cnc_k0to5_mutex_u3_547_1128` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.16 | 0 | 0.0 | 36,077 | VERIFIED | `0265ac0c146b` | `610b2467b572` |
| `p1_4_6_4_n31_primary_cnc_k0to5_mutex_u4_577_1129` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.22 | 0 | 0.0 | 36,166 | VERIFIED | `0d516f2b7cbf` | `d959331eab78` |
| `p1_4_6_4_n31_primary_cnc_k0to5_mutex_u4_607_1130` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.16 | 0 | 0.0 | 36,166 | VERIFIED | `31c011d1bafa` | `d959331eab78` |
| `p1_4_6_4_n31_primary_cnc_k0to5_mutex_u5_577_1129` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.22 | 0 | 0.0 | 36,082 | VERIFIED | `aef80abdc82d` | `15081093d77b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_mutex_u6_607_1130` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.22 | 0 | 0.0 | 36,082 | VERIFIED | `256096704227` | `7496a2b2f0c1` |
| `p1_4_6_4_n31_primary_cnc_k0to5_k3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.01 | 1199.83 | 0.00 | — | 0.0 | 0 | — | `6aa6849303a9` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_k4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.02 | 1199.87 | 0.00 | — | 0.0 | 0 | — | `0e21b26b3a49` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_k5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.06 | 1199.92 | 0.00 | — | 0.0 | 0 | — | `36132f69297f` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_m_k3_m0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 8.08 | 8.04 | 9.08 | 0 | 11.6 | 11,626,461 | VERIFIED | `bc9e73406862` | `9852e431a14d` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_spine_u5i30_sp1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.01 | 1199.94 | 0.00 | — | 0.0 | 0 | — | `4cfa4e875398` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_m_k3_m3_ovf` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.22 | 0 | 0.0 | 45,025 | VERIFIED | `07eba688b99d` | `77ae1403c26d` |
| `p1_4_6_4_n31_primary_cnc_x22_u5_spine_u5i34_sp1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 1200.06 | 1199.96 | 0.00 | — | 0.0 | 0 | — | `529513408369` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_m_k2_m0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 4.48 | 4.43 | 7.27 | 0 | 7.9 | 7,861,026 | VERIFIED | `bbde69626b6f` | `ab632d501f2c` |
| `p1_4_6_4_n31_primary_cnc_k0to5_m_k2_m1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 15.37 | 15.35 | 12.47 | 0 | 22.7 | 22,659,520 | VERIFIED | `d978eb5717c4` | `2026ef8c5b52` |
| `p1_4_6_4_n31_primary_cnc_k0to5_m_k3_m1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 255.58 | 255.53 | 171.13 | 0 | 341.2 | 341,151,063 | VERIFIED | `2a77b27b949c` | `fc4407782653` |
| `p1_4_6_4_n31_primary_cnc_k0to5_m_k2_m4_ovf` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.16 | 0 | 0.0 | 45,190 | VERIFIED | `6c28b23f133e` | `cd07a05f7c13` |
| `p1_4_6_4_n31_primary_cnc_k0to5_m_k1_m0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 32.47 | 32.45 | 17.27 | 0 | 53.2 | 53,224,078 | VERIFIED | `0f9ed9c84c38` | `9b9099ee08c5` |
| `p1_4_6_4_n31_primary_cnc_k0to5_m_k1_m1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 9.83 | 9.79 | 7.22 | 0 | 18.4 | 18,358,428 | VERIFIED | `a679ebb3b864` | `cd7b58b4453e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_m_k1_m2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 61.87 | 61.85 | 42.39 | 0 | 85.6 | 85,601,765 | VERIFIED | `6444e0399462` | `6d2353a601fd` |
| `p1_4_6_4_n31_primary_cnc_k0to5_m_k3_m2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 900.04 | 899.90 | 0.00 | — | 0.0 | 0 | — | `e3f003097ad7` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_m_k2_m2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 900.04 | 899.96 | 0.00 | — | 0.0 | 0 | — | `633821b98f60` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_m_k2_m3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 900.04 | 899.96 | 0.00 | — | 0.0 | 0 | — | `f9c8eff4fc85` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml_k4_m0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 30.22 | 30.17 | 23.68 | 0 | 42.7 | 42,653,393 | VERIFIED | `618d47555400` | `d8b4cb0cd56e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml_k4_m2_ovf` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.22 | 0 | 0.0 | 44,860 | VERIFIED | `3dbfbc62267f` | `804866f3da07` |
| `p1_4_6_4_n31_primary_cnc_k0to5_m_k1_m3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 900.04 | 899.92 | 0.00 | — | 0.0 | 0 | — | `0fa816cf5509` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml_k5_l1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.22 | 0 | 0.0 | 46,111 | VERIFIED | `725cf67a2afc` | `601b57353539` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml_k5_l2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.22 | 0 | 0.0 | 46,111 | VERIFIED | `4634aa669bc1` | `601b57353539` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml_k5_l3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.22 | 0 | 0.0 | 46,111 | VERIFIED | `7f6f6294ad07` | `601b57353539` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml_k5_l4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.22 | 0 | 0.0 | 46,111 | VERIFIED | `1721ce4e6d83` | `601b57353539` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml2_k2_m2_l0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 64.59 | 64.53 | 51.37 | 0 | 83.9 | 83,938,828 | VERIFIED | `125dfeeed6fc` | `c0702b65c165` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml_k4_m1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 600.02 | 599.97 | 0.00 | — | 0.0 | 0 | — | `2136302bf20c` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml_k5_l0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 600.02 | 599.95 | 0.00 | — | 0.0 | 0 | — | `1a5d9c7458c2` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml2_k2_m2_l3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.22 | 0 | 0.0 | 45,623 | VERIFIED | `467bd7d20119` | `84228f6bd62d` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml2_k2_m2_l4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.07 | 0.03 | 0.22 | 0 | 0.0 | 45,623 | VERIFIED | `58be85c68a51` | `84228f6bd62d` |
| `p1_4_6_4_n31_primary_cnc_k0to5_m_k1_m4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 900.04 | 899.94 | 0.00 | — | 0.0 | 0 | — | `97bae476bd5d` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml2_k2_m2_l1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 164.54 | 164.48 | 132.73 | 0 | 213.0 | 213,041,763 | VERIFIED | `56c72ba93fbb` | `f97b0d0eedf7` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml2_k2_m2_l2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.01 | 479.95 | 0.00 | — | 0.0 | 0 | — | `5ac9d8cc624f` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml2_k2_m3_l0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.04 | 474.40 | 0.00 | — | 0.0 | 0 | — | `afca66a1c60b` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml2_k2_m3_l4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.13 | 0.03 | 0.52 | 0 | 0.1 | 50,022 | VERIFIED | `e7c4b55f540a` | `53c81295d304` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml2_k2_m3_l1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.03 | 471.42 | 0.00 | — | 0.0 | 0 | — | `ea5ca7add12e` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml2_k2_m3_l2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.03 | 466.47 | 0.00 | — | 0.0 | 0 | — | `568fd14cf6aa` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml2_k2_m3_l3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.03 | 468.16 | 0.00 | — | 0.0 | 0 | — | `b392e5d6e512` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml2_k3_m2_l0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.03 | 475.17 | 0.00 | — | 0.0 | 0 | — | `f430fb881441` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml2_k3_m2_l1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.03 | 479.96 | 0.00 | — | 0.0 | 0 | — | `6b35bf00e8aa` | `—` |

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
