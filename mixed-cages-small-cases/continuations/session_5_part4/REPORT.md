# Tranche `session_5_part4` Report (`mixed-cages-open-entries`)

Status: **CLOSED (single uninterrupted `compute-server` driver session, `2026-12-02T10:24:37Z` to `2026-12-02T14:15:21Z`, `3h 50m 44s` wall <= 4 h cap, clean graceful drain exit via `STOP=drain` at `14:11:08Z` with 0 interrupted `drat-trim` checks; P1 `(4,6,4)` n=31 primary advanced from `76/98` to `310/346` DRAT-verified cubes in `k0to5_ml15` (`295/322` in `k0to5_ml14`, `+234` new verified cubes in Part 4, `17.641 GB` proofs in Part 4 / `21.381 GB` merged across Part 2 + Part 3 + Part 4) [partial cover — 36 open leaves remaining, NOT YET CLOSED, evidence of no new lower bound yet]; `certs/witness_4_6_4_n32.json` 3/3 independently verified; P2A/P2B/P3 unreached within 4 h cap)**

## Executive Summary

Every lower bound established in this project is **computer-assisted, with DRAT proofs checked by `drat-trim`, dependent on the encoder**. Partial cube covers decide nothing and are NOT counted toward any lower bound. Encoders are **byte-for-byte unchanged** from `session_4`, `session_5_part2`, and `session_5_part3` (`encoder.py`, `encoder_r1_high_g.py`, `mc_encoder.py`, `mc_encoder_plus.py`, `mc_encoder_walk.py`, `mc_encoder_p2.py`), using pinned `kissat 4.0.4` (commit `8af8e56f174b778aef3aa45af9f739b2a5f492c2`) and `drat-trim` (commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, `drat-trim.c` SHA-256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`, compiled with `-O2 -std=gnu99`). The mandatory pre-launch exact-oracle micro-trial (`out/micro_trial.log`) passed all 10 known SAT/UNSAT cases plus the 16-cube CnC tautology check.

Across **304** JSONL records in `out/results.jsonl` on the compute server (`workers = 4`, at most 2 concurrent `drat-trim` checks for proofs >= 300 MB, `--max-wall-sec 14400`, clean graceful drain via `STOP=drain`):
- **Refuted runs (UNSAT with verified DRAT proofs):** `234` runs, totaling **17.641 GB** (`17,641,182,383` bytes), `15265.86 s` wall-clock solver time (`15237.05 s` solver CPU time), and `11203.28 s` `drat-trim` verification time.
- **SAT runs (triple-verified):** `0` runs.
- **Unverified UNSAT runs (interrupted `drat-trim`):** `0` runs.
- **UNKNOWN runs (time limit reached; evidence of nothing):** `70` runs, `28321.59 s` wall-clock solver time (`28070.05 s` solver CPU time).

## Priority 1 — `(4,6,4)` n=31 Primary (`encoder.py` Option A): `310/346` Verified (`+234` New Cubes, Resumable Partial Cover)

Continuing strictly from `session_5_part3/out/p1_4_6_4_n31_primary_cnc_k0to5_ml3_meta.json` with verbatim `base_cnf_sha256 = b4de4f704211185ae2e69cb645a289b35f57717c954d55204a717a41bd8bfdaa` (`42,176` vars, `153,389` clauses; unchanged `encoder.py` SHA-256 `5e9aa3a01de7bf89c1870f569f4e90ff59c6858eb8599adaccc34a3f46613396`), this tranche **banked 234 new DRAT-verified cubes** (`17,641,182,383` proof bytes in Part 4; **21,381,020,717 total verified proof bytes** merged across Part 2 + Part 3 + Part 4) across 12 dynamically verified exact disjoint refinement steps (`k0to5_ml3 -> k0to5_ml4 -> ... -> k0to5_ml15`, all 16 inductive steps from `k0to5`'s `2^16 = 65,536`-row base tautology verified by `src/verify_p1_chain.py`):

1. **Reversal-dual `a = |N^-(1) cap A|` collapse (`A(10..15, 1) = 767..917`):** Every single `a >= 2` cube across `k1_m3`, `k1_m4`, `k2_m2`, `k2_m3`, `k3_m2`, and `k4_m1` refuted in `0.02 s`–`91 s` CPU (exact dual of Part 3's `b >= 2` collapse), while `m == l` with `b = 0` forced `a = 0` directly.
2. **Reversal-dual `p = |N^-(1) cap X_out|` collapse (`A(22..26, 1) = 1127..1247`):** Refuted all `p >= 2` (and many `p = 1`) leaves in `1.3 s`–`227 s` CPU, completely closing `k1_m3`, `k1_m4_l0..l1`, `k2_m2`, `k2_m3_l0`, `k2_m3_l1_a1`, `k3_m2_l0`, and the **entire `k4` branch** (`k4_m0`, `k4_m1_l0..l4`, `k4_m2_ovf`).
3. **Symmetry-root `|N^+(2) cap B|` and `|N^+(3) cap B|` collapse (`A(2,16..21) = 541..546`, `A(3,16..21) = 571..576`):** Whenever `b = 0` and `2 -> 1` (`l >= 1`), `A(2, 16..21)` is the exact first distinguishing prefix for `B = [16..21]`. Every `b2 >= 2` and `b3 >= 2` sub-cube refuted in `0.02 s`–`50 s` CPU, and almost every `b2 = 1` / `b3 = 1` refuted in `21 s`–`353 s`.
4. **Symmetry-root 4-way pair splits `(2,6)` `[63,531,648]` and `(2,7)` `[64,532,678]` on `k5_l0`:** Collapsed all `26f`, `26b`, `26n`, `27f`, `27b`, and `27n` leaves of `k5_l0_p1..p3` in `15 s`–`385 s` CPU, leaving only the three `26e_27e` (`E(2,6)=1, E(2,7)=1`) corners (already pre-split on `(2,8)` `[65,533,708]` for `p1, p2` in `ml15`).

### Merged Cover Status (Partial Cover — NOT Counted Toward Any Lower Bound Yet)

- **Active handoff partition `out/p1_4_6_4_n31_primary_cnc_k0to5_ml15_meta.json` (`346` exact disjoint cubes):** **`310/346` DRAT-verified** (`12` Part 2 + `64` Part 3 + `234` Part 4), **`36` open leaves remaining** (`15` timed-out `UNKNOWN` at `240s`–`360s` + `21` untried):
  - **Timed-out `UNKNOWN` leaves to split 1 more level in Part 5 (15):** `ml14_k1_m4_l2_a0_p0_b2_0_b3_0` (`240s`), `ml13_k2_m3_l1_a0_p0_b2_0_d2` (`360s`), `ml13_k2_m3_l1_a0_p0_b2_0_d3` (`360s`), `ml14_k2_m3_l2_a0_p0_b2_0_b3_0` (`240s`), `ml14_k2_m3_l2_a0_p0_b2_0_b3_1` (`240s`), `ml14_k2_m3_l2_a0_p0_b2_1_d2` (`240s`), `ml14_k2_m3_l2_a0_p0_b2_1_d3` (`240s`), `ml14_k2_m3_l3_p0_d2_b2_0_b3_0` (`240s`), `ml14_k2_m3_l3_p0_d3_b2_0_b3_0` (`240s`), `ml13_k3_m2_l2_p0_b2_0_b3_0` (`360s`), `ml13_k3_m2_l2_p0_b2_0_b3_1` (`360s`), `ml13_k3_m2_l2_p0_b2_1_d1` (`360s`), `ml13_k3_m2_l2_p0_b2_1_d2` (`360s`), `ml13_k3_m2_l2_p1_b2_0_b3_0` (`360s`), `ml12_k5_l0_p3_26e_27e` (`360s`).
  - **Untried leaves ready to run directly in Part 5 (21):** `ml15_k1_m4_l3_a0_p0_b2_0_b3_0`, `ml15_k1_m4_l3_a0_p0_b2_0_b3_1`, `ml15_k1_m4_l4_p0_d3_b2_0_b3_0`, `ml15_k1_m4_l4_p0_d3_b2_0_b3_1`, `ml15_k1_m4_l4_p0_d4_b2_0_b3_0`, `ml15_k1_m4_l4_p0_d4_b2_0_b3_1`, `ml14_k3_m2_l1_a0_p0_b2_0_d1`, `ml14_k3_m2_l1_a0_p0_b2_0_d2`, `ml14_k3_m2_l1_a0_p0_b2_0_d3`, `ml14_k3_m2_l1_a0_p1_b2_0_d0`, `ml14_k3_m2_l1_a0_p1_b2_0_d1`, `ml14_k3_m2_l1_a0_p1_b2_0_d2`, `ml14_k3_m2_l1_a0_p1_b2_0_d3`, `ml15_k5_l0_p1_26e_27e_28e`, `ml15_k5_l0_p1_26e_27e_28f`, `ml15_k5_l0_p1_26e_27e_28b`, `ml15_k5_l0_p1_26e_27e_28n`, `ml15_k5_l0_p2_26e_27e_28e`, `ml15_k5_l0_p2_26e_27e_28f`, `ml15_k5_l0_p2_26e_27e_28b`, `ml15_k5_l0_p2_26e_27e_28n`.
- **Recommended Part 5 split axes for the 15 `UNKNOWN` leaves:**
  - `k5_l0_p3_26e_27e` -> 4-way pair `(2,8)` `[65, 533, 708]` (matching `p1/p2` in `ml15`).
  - `b3_0` leaves with `l >= 3` (`k2_m3_l3_p0_d2/d3_b2_0_b3_0`) -> `A(4, 16..21) = [601..606]` (exact symmetry prefix for `B` on vertex `4`).
  - `b3_0/b3_1` leaves without `d` fixed (`k1_m4_l2_a0_p0_b2_0_b3_0`, `k2_m3_l2_a0_p0_b2_0_b3_0/1`, `k3_m2_l2_p0/p1_b2_0_b3_0/1`) -> `A(2, 6..8) = [531..533]` (or `[531, 532]`).
  - `d1/d2/d3` leaves (`k2_m3_l1_a0_p0_b2_0_d2/d3`, `k2_m3_l2_a0_p0_b2_1_d2/d3`, `k3_m2_l2_p0_b2_1_d1/d2`) -> `A(3, 6..8) = [561..563]` or `E(2, X_non)`.
- **Current verified bound for `(4,6,4)` remains unchanged:** `n(4,6,4) >= 31` (dual-encoder at order `30` with `session_3` audit; upper bound `<= 32` witnessed by `certs/witness_4_6_4_n32.json`, SHA-256 `1c9f5dc1352efe21ee1d9773012e73b1d70dc9260a9f4f8eab23d318687541f1`, 3/3 verified `all_ok = True`). Closing the final 36 tiny leaves of `k0to5_ml15` in Part 5 will immediately establish **`n(4,6,4) = 32`** (one encoder family at order `31`).

## Unreached Lower-Priority Goals (Queued, Untouched Within 4 h Cap)

- **P2A — `(4,1,5)` n=33 (primary, `encoder.py` Option A):** Unreached (priority 10). Bound remains `n(4,1,5) >= 33` (one encoder family at order 32; interval `[33, 34]`).
- **P2B — `(4,1,5)` n=32 (second, `mc_encoder_p2.py` T3+):** Unreached (priority 20).
- **P3 — J3 `(1,3,8)` n=26 (second, `mc_encoder_walk.py` T3):** Unreached (priority 30); cumulative cover remains `41/64` verified.

## Complete Run Table (generated from `out/results.jsonl`)

| Tag | Goal | Instance | Encoder family | Encoder file | Result | Exit | Wall (s) | CPU (s) | Check (s) | drat rc | Proof (MB) | Proof bytes | DRAT | CNF SHA-256 (12) | Proof SHA-256 (12) |
|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k1_m3_l4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.22 | 0 | 0.0 | 46,674 | VERIFIED | `7216f30202d7` | `7650e35f2e11` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m2_l2_a2p` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.27 | 0 | 0.0 | 49,946 | VERIFIED | `ed3d282cd4ce` | `e6b515926cef` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l0_a5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.17 | 0.16 | 0.32 | 0 | 0.8 | 827,839 | VERIFIED | `477d7b5506df` | `ec4eda59c9ce` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l0_a4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.22 | 0.18 | 0.32 | 0 | 0.8 | 817,233 | VERIFIED | `b0ed6561ec76` | `d05e04ec0be9` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l1_a3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.72 | 0.71 | 2.07 | 0 | 1.4 | 1,443,055 | VERIFIED | `442db0c5b814` | `f6147c47cdc2` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l1_a4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.17 | 0.15 | 0.37 | 0 | 0.8 | 819,025 | VERIFIED | `9be91f4f820a` | `dd0423c1efeb` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l0_a3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 5.03 | 5.02 | 5.47 | 0 | 5.5 | 5,526,423 | VERIFIED | `3d61dca5fe40` | `c431dfaf0458` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l2_a3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.62 | 0.60 | 2.13 | 0 | 1.6 | 1,572,624 | VERIFIED | `e895eb05578a` | `fcab922305be` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l2_a2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 16.57 | 16.53 | 13.08 | 0 | 21.9 | 21,888,933 | VERIFIED | `a554837f796d` | `02fbb553119c` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k3_m2_l0_a3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.22 | 0.17 | 0.32 | 0 | 0.8 | 824,104 | VERIFIED | `b4e9e22b4229` | `2587cf83518e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k3_m2_l0_a4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.16 | 0.15 | 0.32 | 0 | 0.8 | 841,418 | VERIFIED | `c1a42cad0323` | `b8738d01ec95` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k3_m2_l0_a5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.17 | 0.15 | 0.32 | 0 | 0.8 | 842,913 | VERIFIED | `62e63d5cdfa9` | `1a74f8ea9069` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k3_m2_l0_a2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 16.17 | 16.16 | 15.62 | 0 | 16.6 | 16,576,628 | VERIFIED | `42f4893776d7` | `b055c0b87b85` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k3_m2_l1_a3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.22 | 0.20 | 0.32 | 0 | 0.8 | 839,508 | VERIFIED | `270968f48864` | `3925b3d3ea38` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k3_m2_l1_a4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.11 | 0.07 | 0.32 | 0 | 0.7 | 749,177 | VERIFIED | `8aed766bee39` | `cae1da5456ac` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k3_m2_l3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.07 | 0.03 | 0.22 | 0 | 0.0 | 48,997 | VERIFIED | `a63b4fda3ef3` | `8efddff42158` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k3_m2_l4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.27 | 0 | 0.0 | 48,997 | VERIFIED | `1138862d13b4` | `8efddff42158` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k4_m1_l2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.07 | 0.04 | 0.22 | 0 | 0.0 | 47,667 | VERIFIED | `c856357aa055` | `e80de734c404` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k4_m1_l3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.07 | 0.03 | 0.27 | 0 | 0.0 | 47,667 | VERIFIED | `1ced7a20074f` | `e80de734c404` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k4_m1_l4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.07 | 0.04 | 0.22 | 0 | 0.0 | 47,667 | VERIFIED | `707e757579d3` | `e80de734c404` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k5_l0_p0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.0 | 46,441 | VERIFIED | `9290e3f3249b` | `5187f5da99d3` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k3_m2_l1_a2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 7.13 | 7.07 | 8.50 | 0 | 9.3 | 9,288,543 | VERIFIED | `0aa784d3f62f` | `5fbe62751c28` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l1_a2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 28.64 | 28.62 | 24.44 | 0 | 36.2 | 36,244,543 | VERIFIED | `7c32f6e5785d` | `ac26a01b2cf1` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l0_a2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 91.03 | 90.97 | 76.33 | 0 | 87.8 | 87,757,730 | VERIFIED | `4d19a98972b8` | `2251ef4aa125` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k1_m3_l0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 107.99 | 107.93 | 65.47 | 0 | 103.1 | 103,100,716 | VERIFIED | `08514d7ede33` | `eafc175bba24` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k1_m3_l1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 206.68 | 206.63 | 142.54 | 0 | 209.5 | 209,529,901 | VERIFIED | `23384c3cea07` | `7d9937641628` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k1_m3_l2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.02 | 336.79 | 0.00 | — | 0.0 | 0 | — | `f7f9b65a2f09` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k1_m3_l3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.02 | 340.05 | 0.00 | — | 0.0 | 0 | — | `583922b48e2b` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k1_m4_l0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 228.81 | 207.92 | 166.43 | 0 | 212.2 | 212,214,780 | VERIFIED | `bc4e3ac5209d` | `4bf461dccf20` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k1_m4_l1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.01 | 359.98 | 0.00 | — | 0.0 | 0 | — | `949f2f674fcc` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k1_m4_l2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.03 | 359.98 | 0.00 | — | 0.0 | 0 | — | `b0d2ab37979b` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k1_m4_l3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.01 | 359.99 | 0.00 | — | 0.0 | 0 | — | `251b88a81093` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k1_m4_l4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.06 | 359.67 | 0.00 | — | 0.0 | 0 | — | `1d6bd1129a1d` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k3_m2_l2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.01 | 344.29 | 0.00 | — | 0.0 | 0 | — | `3b190e21863e` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k4_m1_l0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.02 | 340.70 | 0.00 | — | 0.0 | 0 | — | `b80cd9ec0e80` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k4_m1_l1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.03 | 341.69 | 0.00 | — | 0.0 | 0 | — | `cfe1e7341d2b` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l0_a0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 149.15 | 149.10 | 108.67 | 0 | 145.6 | 145,585,184 | VERIFIED | `21fa717d26f9` | `9e6110b54bfe` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m2_l2_a1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 165.08 | 165.03 | 117.97 | 0 | 173.5 | 173,508,769 | VERIFIED | `01cf456263bf` | `f1524a738d8d` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m2_l2_a0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.04 | 430.01 | 0.00 | — | 0.0 | 0 | — | `266058e17f16` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l0_a1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.03 | 437.33 | 0.00 | — | 0.0 | 0 | — | `6c0ba867de00` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l1_a0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.03 | 453.49 | 0.00 | — | 0.0 | 0 | — | `74f8995c06cf` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l1_a1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.04 | 457.58 | 0.00 | — | 0.0 | 0 | — | `ebc721bae670` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m3_l2_a3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 2.28 | 2.24 | 1.82 | 0 | 4.5 | 4,461,642 | VERIFIED | `931f20c47484` | `285b398f242d` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m3_l3_a2p` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 50,754 | VERIFIED | `31f252e6e63b` | `f9aecf8f62d9` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m3_l2_a2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 16.72 | 16.69 | 11.77 | 0 | 26.4 | 26,395,022 | VERIFIED | `55d4765ebae1` | `572426c505ec` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m4_l1_a3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 2.42 | 2.41 | 2.22 | 0 | 4.8 | 4,833,168 | VERIFIED | `8fd8b132a5f9` | `f6923f350594` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m4_l1_a4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.22 | 0.17 | 0.37 | 0 | 0.8 | 805,096 | VERIFIED | `da976505136f` | `b7a6d49b5380` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m4_l1_a2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 16.52 | 16.50 | 12.98 | 0 | 26.1 | 26,060,402 | VERIFIED | `2f2d926223f1` | `ff373906b325` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m4_l2_a3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 2.22 | 2.21 | 1.62 | 0 | 4.5 | 4,481,925 | VERIFIED | `794bc94893e1` | `bb41ee10530b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m4_l2_a2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 14.99 | 14.97 | 9.14 | 0 | 23.5 | 23,517,118 | VERIFIED | `53475acae1d2` | `3bd6d306b014` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k4_m1_l0_a2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.22 | 0 | 0.1 | 54,275 | VERIFIED | `1e33a9bdc0b3` | `d2121277b874` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k4_m1_l0_a3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.27 | 0 | 0.1 | 54,275 | VERIFIED | `bc9f2768e448` | `d2121277b874` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k4_m1_l0_a4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 54,275 | VERIFIED | `39271c29f1d5` | `d2121277b874` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k4_m1_l0_a5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.22 | 0 | 0.1 | 54,275 | VERIFIED | `8ede3fcbef47` | `d2121277b874` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m4_l3_a2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 5.82 | 5.80 | 4.18 | 0 | 10.4 | 10,387,418 | VERIFIED | `881d490e4c50` | `200f06a5d998` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l2_a0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.03 | 470.50 | 0.00 | — | 0.0 | 0 | — | `f314a5a231ad` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l3_p2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 8.48 | 8.46 | 6.42 | 0 | 11.5 | 11,477,035 | VERIFIED | `af2a00dadc85` | `20f837a48ca0` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l3_p1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 215.63 | 215.57 | 179.51 | 0 | 260.5 | 260,526,888 | VERIFIED | `fa8ef594bbac` | `64eaf89e4c1e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l3_p0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.97 | 0.00 | — | 0.0 | 0 | — | `41cfe8b2aaae` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k2_m3_l2_a1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 356.49 | 356.42 | 331.24 | 0 | 397.8 | 397,847,321 | VERIFIED | `cf08078634e2` | `1238cef22c6a` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k3_m2_l0_a0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 426.61 | 426.53 | 305.99 | 0 | 420.5 | 420,468,684 | VERIFIED | `16508c095b53` | `b08329dd01d7` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k3_m2_l1_a0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.96 | 0.00 | — | 0.0 | 0 | — | `a195a12a068b` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k3_m2_l0_a1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 346.09 | 346.04 | 225.38 | 0 | 335.5 | 335,464,533 | VERIFIED | `1a5df472e162` | `9cfb0656a8c8` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k3_m2_l1_a1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 354.87 | 354.84 | 311.24 | 0 | 339.7 | 339,707,071 | VERIFIED | `20369356c2cd` | `632dcbbbf1e2` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k5_l0_p1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.03 | 479.97 | 0.00 | — | 0.0 | 0 | — | `7bf906c9884f` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k5_l0_p5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 42.43 | 42.37 | 34.04 | 0 | 53.2 | 53,161,320 | VERIFIED | `fe3dd308294a` | `edcee0c0a9f6` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k5_l0_p2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.94 | 0.00 | — | 0.0 | 0 | — | `dad59aad7edb` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k5_l0_p3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.03 | 479.98 | 0.00 | — | 0.0 | 0 | — | `253811daafca` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml5_k5_l0_p4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 226.94 | 226.89 | 163.35 | 0 | 245.8 | 245,823,747 | VERIFIED | `0ab09adbd427` | `0b09ffae20f1` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m3_l2_a1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 93.85 | 93.80 | 65.77 | 0 | 103.6 | 103,565,510 | VERIFIED | `688bd4da0e18` | `22f1107e9cef` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m3_l2_a0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 207.99 | 207.95 | 163.24 | 0 | 227.3 | 227,318,985 | VERIFIED | `ed26a6b63209` | `066c75bb2c36` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m3_l3_a1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 93.24 | 93.22 | 64.29 | 0 | 96.1 | 96,078,371 | VERIFIED | `e3dcfb102c18` | `a415c5d6222e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m4_l1_a1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 197.09 | 197.04 | 148.20 | 0 | 235.9 | 235,874,208 | VERIFIED | `122aea041b3d` | `134d7bdc14bf` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m3_l3_a0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 335.59 | 335.52 | 259.50 | 0 | 371.3 | 371,250,200 | VERIFIED | `ca22921c7edb` | `ca76be0f34f7` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m4_l1_a0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 287.25 | 287.18 | 161.13 | 0 | 322.4 | 322,362,100 | VERIFIED | `cd9ef919c269` | `bcbce078967d` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m4_l2_a0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.93 | 0.00 | — | 0.0 | 0 | — | `8c76b545c3e7` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m4_l3_a1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 150.43 | 150.40 | 119.00 | 0 | 198.6 | 198,632,407 | VERIFIED | `30668e392a84` | `3c9bbf5ec7db` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m4_l4_p1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 69.29 | 69.25 | 55.52 | 0 | 86.0 | 86,039,128 | VERIFIED | `6872b5243b82` | `487affbb3c06` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m4_l2_a1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 241.79 | 241.74 | 174.90 | 0 | 278.2 | 278,220,473 | VERIFIED | `954b8992e663` | `5c62c7fe15c8` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m4_l3_a0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.03 | 479.96 | 0.00 | — | 0.0 | 0 | — | `0f0f29739049` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k2_m2_l2_a0_p2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 6.02 | 6.01 | 4.39 | 0 | 9.5 | 9,527,304 | VERIFIED | `3e7bfea5fa3c` | `ecf4dea46f60` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k2_m2_l2_a0_p1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 59.79 | 59.77 | 39.69 | 0 | 72.5 | 72,461,366 | VERIFIED | `c296b814fc1a` | `692238444987` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k1_m4_l4_p0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.03 | 479.98 | 0.00 | — | 0.0 | 0 | — | `b4195b112e22` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k3_m2_l2_p2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 67.88 | 67.82 | 44.19 | 0 | 66.3 | 66,348,362 | VERIFIED | `33e6f9f8a646` | `069c55bef01f` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k3_m2_l2_p3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 4.89 | 4.84 | 4.58 | 0 | 6.7 | 6,652,141 | VERIFIED | `9e1598fe641a` | `bbf02d2bc215` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k3_m2_l2_p0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.99 | 0.00 | — | 0.0 | 0 | — | `50b8dca6aae0` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k3_m2_l2_p1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.92 | 0.00 | — | 0.0 | 0 | — | `593ed52ba257` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k4_m1_l0_a1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 53.83 | 53.78 | 44.79 | 0 | 71.9 | 71,892,611 | VERIFIED | `78ea2e536749` | `46c5b6b23ee4` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k2_m2_l2_a0_p0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 450.20 | 450.08 | 287.24 | 0 | 507.4 | 507,365,489 | VERIFIED | `5f7e91cf5964` | `f44a111a0e4a` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k4_m1_l1_p2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 148.04 | 148.01 | 120.63 | 0 | 184.1 | 184,055,436 | VERIFIED | `c985d7a80f01` | `cbcb5dd6dc19` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k4_m1_l1_p3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 11.68 | 11.63 | 9.13 | 0 | 15.7 | 15,652,466 | VERIFIED | `a1cdd2e9640e` | `b33edb8e31c8` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k4_m1_l1_p4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.37 | 1.34 | 1.47 | 0 | 2.0 | 1,980,289 | VERIFIED | `987c93dc5640` | `f3b5b8bdc77b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k4_m1_l1_p0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.98 | 0.00 | — | 0.0 | 0 | — | `3595549ce59f` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k4_m1_l1_p1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.03 | 479.95 | 0.00 | — | 0.0 | 0 | — | `0ff68ac648e3` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml6_k4_m1_l0_a0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 479.96 | 479.87 | 356.34 | 0 | 543.5 | 543,479,048 | VERIFIED | `51b78b2eae84` | `58f92cfdf2e5` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml7_k2_m3_l0_a1_p2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 23.03 | 22.98 | 15.03 | 0 | 33.4 | 33,411,649 | VERIFIED | `b15288507c67` | `c824bd02811b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml7_k2_m3_l0_a1_p1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 102.68 | 102.61 | 68.84 | 0 | 114.7 | 114,672,754 | VERIFIED | `164bc932e3f4` | `4d07900eb22b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml7_k2_m3_l1_a0_p2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 27.38 | 27.33 | 19.68 | 0 | 35.8 | 35,786,704 | VERIFIED | `cee969611c97` | `cb37f9d4550e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml7_k2_m3_l1_a0_p1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 192.94 | 192.91 | 125.02 | 0 | 237.6 | 237,556,846 | VERIFIED | `04c4284cb902` | `f19caf9c3663` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml7_k2_m3_l0_a1_p0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 261.64 | 261.59 | 219.35 | 0 | 314.4 | 314,432,425 | VERIFIED | `763e4d99642a` | `06884df3de92` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml7_k2_m3_l1_a1_p2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 4.18 | 4.16 | 3.98 | 0 | 6.7 | 6,707,679 | VERIFIED | `0071181282be` | `acde6943a02d` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml7_k2_m3_l1_a1_p1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 52.48 | 52.44 | 40.17 | 0 | 66.3 | 66,316,478 | VERIFIED | `5b3ec27a806e` | `794e1e361cbc` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml7_k2_m3_l1_a0_p0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.96 | 0.00 | — | 0.0 | 0 | — | `7b40bfa8f330` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml7_k2_m3_l2_a0_p2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 23.98 | 23.95 | 17.73 | 0 | 32.2 | 32,202,108 | VERIFIED | `e14d7f76af46` | `2cb09fea8244` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml7_k2_m3_l3_p0_d0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 38.93 | 38.89 | 32.68 | 0 | 57.5 | 57,527,407 | VERIFIED | `3bb1204a543b` | `8f6ab1c24d8a` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k3_m2_l2_p0_b2_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 52,095 | VERIFIED | `ae67fa33f0fa` | `6d3aca85e490` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k3_m2_l2_p1_b2_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.07 | 0.03 | 0.22 | 0 | 0.1 | 53,835 | VERIFIED | `faf85d112331` | `fe90cede2058` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k4_m1_l1_p0_b2_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 50,522 | VERIFIED | `f28a09357d20` | `eb481ba2da2b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k4_m1_l1_p1_b2_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.07 | 0.03 | 0.22 | 0 | 0.1 | 52,192 | VERIFIED | `7ab0e9b8c505` | `8abf1eda3567` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml7_k2_m3_l2_a0_p0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.97 | 0.00 | — | 0.0 | 0 | — | `1cf76615026c` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml7_k2_m3_l1_a1_p0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 424.81 | 424.73 | 307.20 | 0 | 498.3 | 498,271,342 | VERIFIED | `0a4f538d98c5` | `fdd89a755d2c` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml7_k2_m3_l2_a0_p1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 324.21 | 324.12 | 176.48 | 0 | 378.9 | 378,892,731 | VERIFIED | `28d336eb2c14` | `b818139abd1b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml7_k2_m3_l3_p0_d1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 342.25 | 342.20 | 225.89 | 0 | 435.7 | 435,708,974 | VERIFIED | `6dcc6aa149e7` | `7c36454530c8` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml7_k2_m3_l3_p0_d2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.94 | 0.00 | — | 0.0 | 0 | — | `4996136431ea` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml7_k2_m3_l3_p0_d3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.03 | 479.97 | 0.00 | — | 0.0 | 0 | — | `1d918cef29b1` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml8_k3_m2_l1_a0_p3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 7.47 | 7.46 | 5.77 | 0 | 13.1 | 13,088,144 | VERIFIED | `8b4ac7265ae6` | `2c157c9a94d7` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml8_k3_m2_l1_a0_p0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.98 | 0.00 | — | 0.0 | 0 | — | `7e86c970820a` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml8_k3_m2_l1_a0_p2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 81.88 | 81.83 | 62.83 | 0 | 98.0 | 98,018,558 | VERIFIED | `e415e958c330` | `e8c36a882be4` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml8_k5_l0_p1_26b` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 17.27 | 17.26 | 13.43 | 0 | 25.2 | 25,243,128 | VERIFIED | `965454a8f194` | `88c80ee71fe4` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml8_k5_l0_p1_26n` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 19.65 | 19.61 | 11.43 | 0 | 24.0 | 23,977,632 | VERIFIED | `190b9133b8cf` | `88fef23161c5` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml8_k3_m2_l1_a0_p1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.98 | 0.00 | — | 0.0 | 0 | — | `0e1f3cf2e842` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml8_k5_l0_p1_26e` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.03 | 479.96 | 0.00 | — | 0.0 | 0 | — | `c7139c685af5` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml8_k5_l0_p1_26f` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 245.64 | 245.59 | 187.34 | 0 | 247.9 | 247,916,975 | VERIFIED | `c636cc0e4dc2` | `be63ba98cbb5` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l1_a0_p0_b2_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.0 | 49,888 | VERIFIED | `27ec4558bb25` | `4be95d41e3e7` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l2_a0_p0_b2_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.22 | 0 | 0.1 | 51,556 | VERIFIED | `9a8b82dc9075` | `62b43988da2e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l3_p0_d2_b2_4p` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 52,411 | VERIFIED | `649f417368b1` | `e6abfde8d165` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l3_p0_d3_b2_3p` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.21 | 0 | 0.1 | 52,431 | VERIFIED | `522f97dfb9d9` | `0ea4bca0e12f` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k3_m2_l1_a0_p0_b2_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 50,094 | VERIFIED | `cb486d45ffb6` | `77351720194d` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k3_m2_l1_a0_p1_b2_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.21 | 0 | 0.1 | 51,816 | VERIFIED | `8d34b8838c07` | `3eac00aa395b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml8_k5_l0_p2_26b` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 23.08 | 23.04 | 15.78 | 0 | 29.8 | 29,769,152 | VERIFIED | `72e3de02bb73` | `c85cc66c0920` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml8_k5_l0_p2_26n` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 27.58 | 27.53 | 14.13 | 0 | 39.3 | 39,297,051 | VERIFIED | `baf4bc6403a2` | `a7d82255fb1c` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml8_k5_l0_p2_26e` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.96 | 0.00 | — | 0.0 | 0 | — | `245df188a48f` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml8_k5_l0_p3_26b` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 14.69 | 14.67 | 12.02 | 0 | 20.0 | 20,037,549 | VERIFIED | `6f7535e74afe` | `c7fd4a56bd8b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml8_k5_l0_p3_26n` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 19.44 | 19.39 | 13.88 | 0 | 25.5 | 25,474,562 | VERIFIED | `f7df2ecf1747` | `e34c0da2c9df` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml8_k5_l0_p3_26f` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 170.28 | 170.26 | 113.18 | 0 | 193.7 | 193,695,417 | VERIFIED | `d2b6f103c280` | `36967f7f4177` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml8_k5_l0_p2_26f` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 385.45 | 385.38 | 263.25 | 0 | 413.3 | 413,293,426 | VERIFIED | `9df945d175ae` | `95c409b31588` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml8_k5_l0_p3_26e` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.03 | 479.98 | 0.00 | — | 0.0 | 0 | — | `90a96daef16b` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml9_k1_m4_l2_a0_p1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 113.24 | 113.20 | 82.54 | 0 | 143.9 | 143,892,893 | VERIFIED | `de3346ad6632` | `facf9e06a7e9` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml9_k1_m4_l4_p0_d0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.72 | 0.71 | 1.32 | 0 | 1.2 | 1,217,796 | VERIFIED | `5dc428046608` | `148b1d4521b5` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml9_k1_m4_l4_p0_d1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 19.69 | 19.66 | 17.13 | 0 | 28.9 | 28,942,315 | VERIFIED | `16e2e618f046` | `d38c0eae9da6` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml9_k1_m4_l3_a0_p1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 109.90 | 109.87 | 77.39 | 0 | 130.4 | 130,359,254 | VERIFIED | `e3300105c4d4` | `eae53ed3e1a5` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml9_k1_m4_l2_a0_p0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.93 | 0.00 | — | 0.0 | 0 | — | `7a84818abf7e` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml9_k1_m4_l4_p0_d2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 217.90 | 217.86 | 113.99 | 0 | 281.7 | 281,734,659 | VERIFIED | `c00940d7cb2c` | `e56e68143b84` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml9_k1_m4_l3_a0_p0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.98 | 0.00 | — | 0.0 | 0 | — | `c1739be3dc2d` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml9_k1_m4_l4_p0_d3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.95 | 0.00 | — | 0.0 | 0 | — | `148a57bc9120` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml9_k1_m4_l4_p0_d4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.98 | 0.00 | — | 0.0 | 0 | — | `966a5e64d86c` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k3_m2_l2_p0_b2_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 5.00 | 4.99 | 5.17 | 0 | 8.9 | 8,879,780 | VERIFIED | `10f03c999178` | `9a5d844d10db` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k3_m2_l2_p0_b2_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.77 | 0.72 | 1.22 | 0 | 1.5 | 1,532,582 | VERIFIED | `7b7546dfdc21` | `ba76bd6e2d77` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k3_m2_l2_p0_b2_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.22 | 0.20 | 0.32 | 0 | 1.0 | 1,041,963 | VERIFIED | `5737a10b6f1b` | `c42f34883c29` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k3_m2_l2_p0_b2_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 48.03 | 47.98 | 37.28 | 0 | 60.8 | 60,778,441 | VERIFIED | `01533173420b` | `4e2d9e3020bc` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k3_m2_l2_p0_b2_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.03 | 479.95 | 0.00 | — | 0.0 | 0 | — | `72e6ecb8a504` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l2_a0_p0_b2_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 51,271 | VERIFIED | `312c947f18dc` | `65dfac072774` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l3_a0_p0_b2_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 52,844 | VERIFIED | `f8e86f2c5b4d` | `5bcffe8a9f86` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l4_p0_d3_b2_3p` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 53,206 | VERIFIED | `ddbbf8b65654` | `181b7d1ee3e5` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l4_p0_d4_b2_2p` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 53,230 | VERIFIED | `b6d5d0690910` | `6f6807b08044` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k3_m2_l2_p1_b2_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 9.78 | 9.77 | 6.32 | 0 | 15.1 | 15,094,006 | VERIFIED | `e1c5fb963fae` | `7f8ecf4d70d9` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k3_m2_l2_p1_b2_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.12 | 1.10 | 1.32 | 0 | 2.0 | 2,013,718 | VERIFIED | `83814ee8a002` | `29c5918befee` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k3_m2_l2_p1_b2_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.27 | 0.24 | 0.67 | 0 | 1.2 | 1,158,048 | VERIFIED | `d9b5053d16a7` | `56e404c9ccc3` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k3_m2_l2_p1_b2_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.22 | 0.17 | 0.32 | 0 | 1.0 | 1,027,692 | VERIFIED | `c230bc2da4f2` | `920d7f62a486` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k3_m2_l2_p0_b2_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.94 | 0.00 | — | 0.0 | 0 | — | `87ce421aed9b` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k3_m2_l2_p1_b2_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 162.39 | 162.31 | 116.18 | 0 | 183.2 | 183,224,770 | VERIFIED | `b2c78c099f7c` | `683faaf14bbb` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k4_m1_l1_p0_b2_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 12.17 | 12.16 | 10.47 | 0 | 17.9 | 17,892,229 | VERIFIED | `2c9a47d4d4f3` | `03a00d3e4123` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k4_m1_l1_p0_b2_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.82 | 1.77 | 1.88 | 0 | 2.2 | 2,188,925 | VERIFIED | `b5b1f1d7d454` | `89287dafabb5` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k4_m1_l1_p0_b2_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.27 | 0.23 | 0.42 | 0 | 1.1 | 1,133,012 | VERIFIED | `a900dcf5f304` | `3ba345e73855` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k4_m1_l1_p0_b2_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.22 | 0.20 | 0.32 | 0 | 1.1 | 1,102,990 | VERIFIED | `e1fa65fec072` | `761dd5d02c48` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k3_m2_l2_p1_b2_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 480.02 | 479.97 | 0.00 | — | 0.0 | 0 | — | `a58240b983d4` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k4_m1_l1_p0_b2_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 231.60 | 231.56 | 210.05 | 0 | 285.8 | 285,819,435 | VERIFIED | `3499a8c42cf3` | `6867eca789ba` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k4_m1_l1_p1_b2_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 9.83 | 9.80 | 8.78 | 0 | 18.4 | 18,392,107 | VERIFIED | `f3480fee3bc5` | `3793df322ee3` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k4_m1_l1_p1_b2_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.72 | 1.72 | 2.08 | 0 | 2.0 | 2,039,923 | VERIFIED | `9c2857bb087d` | `93b12f8c94c4` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k4_m1_l1_p1_b2_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.27 | 0.22 | 0.42 | 0 | 1.2 | 1,163,671 | VERIFIED | `71a4039c2431` | `0b6fbf472cb1` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k4_m1_l1_p1_b2_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.27 | 0.23 | 0.32 | 0 | 1.1 | 1,091,638 | VERIFIED | `17a871de41d2` | `8bc1920dfe52` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k4_m1_l1_p1_b2_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 183.84 | 183.79 | 123.89 | 0 | 201.8 | 201,802,289 | VERIFIED | `bd8f04142b03` | `4c43e6b65e02` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k4_m1_l1_p1_b2_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 355.55 | 355.47 | 261.69 | 0 | 376.8 | 376,775,189 | VERIFIED | `69a9e4c7485a` | `18234e8a176c` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l1_a0_p0_b2_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 36.52 | 36.47 | 27.33 | 0 | 44.0 | 44,016,416 | VERIFIED | `fae3b98a225a` | `530c220297c2` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l1_a0_p0_b2_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.02 | 359.98 | 0.00 | — | 0.0 | 0 | — | `534c82bee5fc` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml10_k4_m1_l1_p0_b2_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 454.51 | 454.44 | 391.43 | 0 | 475.3 | 475,307,960 | VERIFIED | `2d6af902f595` | `138e1c1b825f` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l1_a0_p0_b2_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.47 | 1.45 | 3.73 | 0 | 2.6 | 2,609,830 | VERIFIED | `b4b8d5561eec` | `2ecdba2cd5c4` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l1_a0_p0_b2_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 10.82 | 10.79 | 8.48 | 0 | 16.1 | 16,052,354 | VERIFIED | `d5d3fd93b292` | `5d10753bdfbe` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l1_a0_p0_b2_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 7.13 | 7.10 | 5.32 | 0 | 11.0 | 11,019,181 | VERIFIED | `75d38a1e18bc` | `e552e974c717` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l2_a0_p0_b2_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 49.94 | 49.90 | 34.23 | 0 | 65.5 | 65,525,032 | VERIFIED | `2db99483d459` | `c4e512ffee87` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l2_a0_p0_b2_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 7.17 | 7.14 | 7.07 | 0 | 12.6 | 12,629,350 | VERIFIED | `2c07cf092dfb` | `00197e03e85b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l2_a0_p0_b2_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.67 | 1.63 | 1.82 | 0 | 3.9 | 3,880,777 | VERIFIED | `00c2dab638da` | `da01a54f8017` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l2_a0_p0_b2_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.48 | 1.46 | 1.92 | 0 | 2.4 | 2,366,927 | VERIFIED | `97d200835b5c` | `940cf03447d8` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l1_a0_p0_b2_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 275.94 | 275.87 | 200.53 | 0 | 302.1 | 302,117,415 | VERIFIED | `fa5e382e000e` | `bdc467567bb6` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p0_b2_0_b3_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 52,239 | VERIFIED | `401a21bfb23a` | `bc1336196d18` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p1_b2_0_b3_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.22 | 0 | 0.1 | 53,989 | VERIFIED | `b0a48bd45c92` | `6c5b34acc571` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l2_a0_p0_b2_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.02 | 359.96 | 0.00 | — | 0.0 | 0 | — | `9158e525f167` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l2_a0_p0_b2_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.01 | 359.95 | 0.00 | — | 0.0 | 0 | — | `4c6f0657b0b5` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l3_p0_d2_b2_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.27 | 0.22 | 0.47 | 0 | 1.0 | 951,120 | VERIFIED | `7ca506616278` | `ec5d4169ce42` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l3_p0_d2_b2_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 7.12 | 7.08 | 6.22 | 0 | 12.0 | 12,015,667 | VERIFIED | `f218b08033dd` | `7520b27901ed` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l3_p0_d2_b2_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.04 | 359.99 | 0.00 | — | 0.0 | 0 | — | `5e676d3ca599` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l3_p0_d3_b2_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 5.67 | 5.64 | 5.57 | 0 | 7.8 | 7,793,666 | VERIFIED | `8aea89119bf0` | `06ccb5f4687a` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l3_p0_d2_b2_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 168.95 | 168.89 | 107.94 | 0 | 209.2 | 209,210,247 | VERIFIED | `0a3c9c200d99` | `73337e806173` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l3_p0_d3_b2_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 159.20 | 159.15 | 132.93 | 0 | 200.1 | 200,125,655 | VERIFIED | `6def1cfa8f3b` | `9ce004a67e56` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k2_m3_l3_p0_d3_b2_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.03 | 359.95 | 0.00 | — | 0.0 | 0 | — | `314179fe554b` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k3_m2_l1_a0_p0_b2_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 35.77 | 35.75 | 36.03 | 0 | 48.3 | 48,257,479 | VERIFIED | `6aa50c97cbdb` | `bdf31537d327` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k3_m2_l1_a0_p0_b2_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 5.82 | 5.80 | 6.33 | 0 | 7.7 | 7,747,214 | VERIFIED | `3571ee2ba1e0` | `c6eed6f57a8f` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k3_m2_l1_a0_p0_b2_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.37 | 0.32 | 0.52 | 0 | 1.1 | 1,068,363 | VERIFIED | `352b7655d141` | `e68453a361d4` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k3_m2_l1_a0_p0_b2_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.92 | 0.92 | 1.78 | 0 | 1.7 | 1,690,998 | VERIFIED | `907ef512deeb` | `25cfbb88d354` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k3_m2_l1_a0_p0_b2_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.01 | 359.93 | 0.00 | — | 0.0 | 0 | — | `57f64e8e62a1` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k3_m2_l1_a0_p1_b2_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 14.94 | 14.92 | 12.07 | 0 | 22.5 | 22,516,754 | VERIFIED | `1fc4373f1ce1` | `f20de77055f7` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k3_m2_l1_a0_p1_b2_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 2.78 | 2.73 | 1.62 | 0 | 5.2 | 5,191,879 | VERIFIED | `c57abe245b05` | `f93a8e01153b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k3_m2_l1_a0_p1_b2_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.72 | 0.68 | 1.02 | 0 | 1.4 | 1,374,855 | VERIFIED | `701688bbf7df` | `0485c20aedcb` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k3_m2_l1_a0_p1_b2_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.22 | 0.17 | 0.37 | 0 | 1.0 | 1,036,743 | VERIFIED | `2c64f36bb518` | `144608f9e29d` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k3_m2_l1_a0_p1_b2_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 147.54 | 147.52 | 85.42 | 0 | 164.2 | 164,245,009 | VERIFIED | `4f40825e6143` | `545cef0084ea` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k3_m2_l1_a0_p0_b2_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 353.36 | 353.30 | 240.78 | 0 | 335.6 | 335,571,305 | VERIFIED | `b99b552df67c` | `29019fef51fd` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l2_a0_p0_b2_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 8.53 | 8.48 | 7.88 | 0 | 13.6 | 13,578,197 | VERIFIED | `bbb5ee1d0635` | `b3c1e8c6c124` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml11_k3_m2_l1_a0_p1_b2_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.03 | 359.96 | 0.00 | — | 0.0 | 0 | — | `09c63893fa01` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l2_a0_p0_b2_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 3.94 | 3.91 | 4.08 | 0 | 7.4 | 7,365,078 | VERIFIED | `1f03a94e4e22` | `d072f81f7577` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l2_a0_p0_b2_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.97 | 0.95 | 1.52 | 0 | 1.6 | 1,633,929 | VERIFIED | `e8a9cb6114c5` | `1f0b026064e3` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l2_a0_p0_b2_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 3.33 | 3.32 | 2.27 | 0 | 6.1 | 6,112,285 | VERIFIED | `f1df750e1204` | `15dd3b8e0f7b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l2_a0_p0_b2_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 131.28 | 131.26 | 105.47 | 0 | 159.5 | 159,477,836 | VERIFIED | `1419c931d1e4` | `0466480d23c0` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l3_a0_p0_b2_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 6.47 | 6.45 | 5.47 | 0 | 9.7 | 9,679,450 | VERIFIED | `8ac96dc854b7` | `8e38ca244ef2` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l3_a0_p0_b2_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.32 | 1.30 | 1.37 | 0 | 1.5 | 1,472,059 | VERIFIED | `d32d666cacf5` | `0c819db6f186` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l3_a0_p0_b2_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.37 | 0.33 | 0.52 | 0 | 1.0 | 1,007,707 | VERIFIED | `587428daf1c7` | `0ae1accab25c` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l3_a0_p0_b2_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.32 | 0.26 | 0.52 | 0 | 0.9 | 913,082 | VERIFIED | `456f78fa54b9` | `f460ab966a6b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l2_a0_p0_b2_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.01 | 359.94 | 0.00 | — | 0.0 | 0 | — | `6f1424e8e6d0` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l4_p0_d3_b2_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 36.07 | 36.04 | 18.73 | 0 | 43.8 | 43,849,616 | VERIFIED | `be2a7a355830` | `f2498623386d` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l4_p0_d3_b2_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.77 | 0.76 | 1.12 | 0 | 1.4 | 1,445,802 | VERIFIED | `ee2df8ebbad1` | `aabdb5fe690e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l3_a0_p0_b2_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 131.33 | 131.29 | 101.58 | 0 | 167.4 | 167,417,475 | VERIFIED | `56f9fb86f2ad` | `522e976ea276` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k1_m4_l2_a0_p0_b2_0_b3_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.27 | 0 | 0.1 | 51,425 | VERIFIED | `5ff64022bb46` | `d9e61d624c92` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l2_a0_p0_b2_0_b3_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.03 | 0.27 | 0 | 0.1 | 51,715 | VERIFIED | `ebf33e279ba7` | `80079ecea436` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l3_p0_d2_b2_0_b3_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.22 | 0 | 0.1 | 54,040 | VERIFIED | `0efcdf67f46c` | `35e7fdcb0331` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l3_p0_d3_b2_0_b3_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.22 | 0 | 0.1 | 54,132 | VERIFIED | `f4de36ca6571` | `97e811da9088` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l4_p0_d4_b2_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 21.12 | 21.08 | 15.07 | 0 | 31.0 | 30,995,196 | VERIFIED | `f2358f98997c` | `eafd3d994242` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l3_a0_p0_b2_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.02 | 359.96 | 0.00 | — | 0.0 | 0 | — | `4211e19a5926` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l4_p0_d3_b2_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.02 | 359.98 | 0.00 | — | 0.0 | 0 | — | `bc07e821332b` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k1_m4_l4_p0_d4_b2_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.02 | 359.97 | 0.00 | — | 0.0 | 0 | — | `f1810814374e` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k5_l0_p1_26e_27e` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.01 | 359.98 | 0.00 | — | 0.0 | 0 | — | `e23cd4dc6a4b` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k5_l0_p1_26e_27n` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 65.57 | 65.52 | 44.74 | 0 | 92.1 | 92,137,638 | VERIFIED | `0a433b5e56a9` | `f6e79f4e34a2` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k5_l0_p1_26e_27b` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 114.74 | 114.71 | 73.73 | 0 | 151.6 | 151,622,106 | VERIFIED | `b1cfc3beb321` | `8cfa9404b7a8` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k5_l0_p1_26e_27f` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 256.49 | 256.41 | 188.64 | 0 | 326.7 | 326,740,859 | VERIFIED | `c9256afdf470` | `997a10f9f762` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k5_l0_p2_26e_27n` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 100.17 | 100.11 | 77.18 | 0 | 137.8 | 137,837,469 | VERIFIED | `14f05375510d` | `17e3aa346d3f` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k5_l0_p2_26e_27e` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.01 | 359.94 | 0.00 | — | 0.0 | 0 | — | `17cefa37a89a` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k5_l0_p2_26e_27f` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 227.59 | 227.55 | 189.24 | 0 | 292.6 | 292,553,291 | VERIFIED | `8603720c0afe` | `a6a4879579b8` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k5_l0_p2_26e_27b` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 247.74 | 247.68 | 164.55 | 0 | 327.3 | 327,335,691 | VERIFIED | `ba327db5262c` | `c6533c97b7be` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k5_l0_p3_26e_27n` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 46.12 | 46.07 | 35.27 | 0 | 63.6 | 63,635,338 | VERIFIED | `520a85a411d8` | `4bfc4e19f6e9` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l3_a0_p0_b2_0_b3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 5.32 | 5.31 | 4.79 | 0 | 9.4 | 9,391,673 | VERIFIED | `88c5b846ecf1` | `dbf90ce43409` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l3_a0_p0_b2_0_b3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.07 | 1.02 | 1.07 | 0 | 1.6 | 1,589,891 | VERIFIED | `98eba83a07fd` | `028635376f5a` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l3_a0_p0_b2_0_b3_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.62 | 0.58 | 0.52 | 0 | 1.2 | 1,168,804 | VERIFIED | `b4d292d0791f` | `2e9cc3b2870b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l3_a0_p0_b2_0_b3_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.67 | 0.61 | 0.62 | 0 | 1.2 | 1,222,826 | VERIFIED | `1d9a2a4e52e9` | `07fdad5d5f7e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l3_a0_p0_b2_0_b3_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.06 | 0.03 | 0.27 | 0 | 0.1 | 52,948 | VERIFIED | `7807bcda6fe9` | `b50fb3bc6eb0` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l4_p0_d3_b2_0_b3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.47 | 1.42 | 1.42 | 0 | 1.9 | 1,856,980 | VERIFIED | `5896f9706f1c` | `c87d0f4149ff` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l4_p0_d3_b2_0_b3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.52 | 0.47 | 0.42 | 0 | 1.1 | 1,118,987 | VERIFIED | `1223b7aff64e` | `a00eac3e1b90` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l4_p0_d3_b2_0_b3_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.27 | 0.21 | 0.37 | 0 | 0.9 | 921,050 | VERIFIED | `3408d0fe2197` | `140937b78b8e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l4_p0_d3_b2_0_b3_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.22 | 0.18 | 0.32 | 0 | 0.9 | 902,414 | VERIFIED | `180f33f9b49a` | `c8c15092940b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l4_p0_d3_b2_0_b3_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.22 | 0 | 0.1 | 55,658 | VERIFIED | `93e1e3def6ff` | `eecc3b2f7bdc` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l4_p0_d4_b2_0_b3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.22 | 1.20 | 1.37 | 0 | 1.8 | 1,795,770 | VERIFIED | `1ebab8ec97c9` | `db795f794f59` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l4_p0_d4_b2_0_b3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.32 | 0.28 | 0.32 | 0 | 1.0 | 972,185 | VERIFIED | `230f3acef71b` | `453fbd472c03` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k5_l0_p3_26e_27f` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 109.94 | 109.89 | 87.93 | 0 | 144.9 | 144,894,301 | VERIFIED | `5bb10cd0d1dd` | `980650cda79c` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l4_p0_d4_b2_0_b3_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.27 | 0.22 | 0.37 | 0 | 0.9 | 920,359 | VERIFIED | `5983a76c3117` | `f8c980d07e9d` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l4_p0_d4_b2_0_b3_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.16 | 0.16 | 0.42 | 0 | 0.9 | 909,190 | VERIFIED | `04c7c3901c39` | `2439934382ed` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml15_k1_m4_l4_p0_d4_b2_0_b3_6` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.03 | 0.02 | 0.22 | 0 | 0.1 | 55,837 | VERIFIED | `8128f412a37e` | `60261b870bc2` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k2_m3_l1_a0_p0_b2_0_d0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 7.98 | 7.96 | 7.17 | 0 | 10.9 | 10,949,365 | VERIFIED | `9c7d6aaecf0f` | `461417c8039d` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k5_l0_p3_26e_27b` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 115.42 | 115.40 | 80.92 | 0 | 150.7 | 150,724,160 | VERIFIED | `8b099fe08f69` | `0245ffc77116` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml12_k5_l0_p3_26e_27e` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.02 | 359.99 | 0.00 | — | 0.0 | 0 | — | `71c9e2dad448` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k2_m3_l1_a0_p0_b2_0_d1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 95.62 | 95.60 | 72.64 | 0 | 131.3 | 131,263,800 | VERIFIED | `27d0b5ba903e` | `d36d682cd4ae` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k2_m3_l1_a0_p0_b2_0_d2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.01 | 359.93 | 0.00 | — | 0.0 | 0 | — | `2f7c3c91c859` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k2_m3_l1_a0_p0_b2_0_d3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.02 | 359.97 | 0.00 | — | 0.0 | 0 | — | `e4fa0e57abba` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p0_b2_0_b3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 38.94 | 38.92 | 30.77 | 0 | 47.3 | 47,273,343 | VERIFIED | `91b6d6e7acff` | `48606f9815fd` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p0_b2_0_b3_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.72 | 1.68 | 2.13 | 0 | 1.8 | 1,791,838 | VERIFIED | `79d4caad28c5` | `b594be064557` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p0_b2_0_b3_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.42 | 0.41 | 1.02 | 0 | 1.1 | 1,078,200 | VERIFIED | `a9d54c370321` | `8299e19145f3` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p0_b2_0_b3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 9.64 | 9.61 | 7.83 | 0 | 12.9 | 12,895,893 | VERIFIED | `bcfcc3df2b9d` | `cf1c19ab9a16` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p0_b2_0_b3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.02 | 359.98 | 0.00 | — | 0.0 | 0 | — | `f99588c3285c` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p0_b2_0_b3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.02 | 359.95 | 0.00 | — | 0.0 | 0 | — | `0a1a486029c2` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p0_b2_1_d0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 128.79 | 128.76 | 98.35 | 0 | 164.7 | 164,686,918 | VERIFIED | `b04265c9e1fb` | `ad2d3e786e7a` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p0_b2_1_d3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 87.99 | 87.96 | 71.43 | 0 | 110.8 | 110,759,253 | VERIFIED | `17218adf54a1` | `4152d5dc84a7` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p0_b2_1_d1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.03 | 359.98 | 0.00 | — | 0.0 | 0 | — | `85f4a4b0b1de` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p1_b2_0_b3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 7.13 | 7.08 | 7.84 | 0 | 10.1 | 10,095,943 | VERIFIED | `a97bc9983ad2` | `fa909014f1bc` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p1_b2_0_b3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.92 | 0.89 | 1.48 | 0 | 1.5 | 1,510,360 | VERIFIED | `fccca9101ff8` | `35a4e83979b9` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p1_b2_0_b3_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.83 | 0.80 | 1.17 | 0 | 1.3 | 1,290,801 | VERIFIED | `216d5361bd6c` | `50787167041f` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p1_b2_0_b3_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.37 | 0.36 | 0.67 | 0 | 1.0 | 1,035,384 | VERIFIED | `fafa0a1d85ac` | `835cffd66c59` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p0_b2_1_d2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.03 | 359.97 | 0.00 | — | 0.0 | 0 | — | `af02c34af55a` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p1_b2_0_b3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 145.98 | 145.94 | 114.30 | 0 | 147.6 | 147,554,192 | VERIFIED | `d47a3132c867` | `f117ef2ca97b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k1_m4_l2_a0_p0_b2_0_b3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 11.07 | 11.04 | 9.39 | 0 | 14.6 | 14,553,080 | VERIFIED | `7eeb89441645` | `38ca6536c176` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k1_m4_l2_a0_p0_b2_0_b3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 7.13 | 7.08 | 7.08 | 0 | 9.5 | 9,528,719 | VERIFIED | `f4390a6f04f1` | `fc463dce01cb` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k1_m4_l2_a0_p0_b2_0_b3_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 6.37 | 6.32 | 7.14 | 0 | 9.3 | 9,260,652 | VERIFIED | `f1b8e9591285` | `d2e6827948c8` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k1_m4_l2_a0_p0_b2_0_b3_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 5.98 | 5.97 | 3.95 | 0 | 7.2 | 7,154,259 | VERIFIED | `78630e12bd7e` | `cbbf38972ae1` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml13_k3_m2_l2_p1_b2_0_b3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 360.02 | 359.98 | 0.00 | — | 0.0 | 0 | — | `a09ab1f05168` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k1_m4_l2_a0_p0_b2_0_b3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 240.02 | 239.98 | 0.00 | — | 0.0 | 0 | — | `81738740540d` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l2_a0_p0_b2_0_b3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 54.44 | 54.42 | 37.08 | 0 | 61.1 | 61,133,996 | VERIFIED | `2dba3fcdea3e` | `634d4a6a79d6` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l2_a0_p0_b2_0_b3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 9.89 | 9.85 | 9.03 | 0 | 14.2 | 14,169,953 | VERIFIED | `87516496829e` | `78d3e339de06` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l2_a0_p0_b2_0_b3_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 3.28 | 3.26 | 2.52 | 0 | 6.0 | 6,005,847 | VERIFIED | `0988ac127646` | `4bd6cd92afa7` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l2_a0_p0_b2_0_b3_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 2.73 | 2.68 | 3.03 | 0 | 4.7 | 4,718,481 | VERIFIED | `a164a0602c6c` | `5138737e7b34` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k1_m4_l2_a0_p0_b2_0_b3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 227.10 | 227.06 | 135.38 | 0 | 215.3 | 215,285,100 | VERIFIED | `dc080732d9d5` | `6c1a9f08937e` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l2_a0_p0_b2_0_b3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 240.02 | 239.97 | 0.00 | — | 0.0 | 0 | — | `9ceca66dac06` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l2_a0_p0_b2_1_d0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 27.93 | 27.90 | 22.18 | 0 | 38.3 | 38,280,661 | VERIFIED | `a5e79826613e` | `695897f98be4` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l2_a0_p0_b2_0_b3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 240.02 | 239.96 | 0.00 | — | 0.0 | 0 | — | `3ad93d3e2ac2` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l2_a0_p0_b2_1_d2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 240.02 | 239.99 | 0.00 | — | 0.0 | 0 | — | `b13bb8c6f2a7` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l2_a0_p0_b2_1_d3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 240.02 | 239.98 | 0.00 | — | 0.0 | 0 | — | `4c2e5395a86f` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l2_a0_p0_b2_1_d1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 159.50 | 159.43 | 101.02 | 0 | 195.0 | 195,025,389 | VERIFIED | `5fe3177c3a1e` | `c588540fb3ab` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l3_p0_d2_b2_0_b3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.12 | 1.10 | 1.07 | 0 | 1.7 | 1,741,115 | VERIFIED | `33861d1f88dd` | `c94cb41c7370` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l3_p0_d2_b2_0_b3_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.47 | 0.43 | 0.52 | 0 | 1.1 | 1,125,102 | VERIFIED | `583be26660fd` | `7ac4a9ca2218` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l3_p0_d2_b2_0_b3_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.52 | 0.51 | 0.72 | 0 | 1.2 | 1,178,180 | VERIFIED | `97e5f168f47c` | `d747456112db` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l3_p0_d2_b2_0_b3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 7.18 | 7.16 | 5.17 | 0 | 12.5 | 12,546,384 | VERIFIED | `f7ec8215cda4` | `1ca71e1d6ef0` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l3_p0_d2_b2_0_b3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 240.02 | 239.96 | 0.00 | — | 0.0 | 0 | — | `3ec9181f473f` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l3_p0_d3_b2_0_b3_2` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 6.52 | 6.51 | 4.84 | 0 | 11.5 | 11,541,489 | VERIFIED | `4292aee92260` | `ed6aaba0f5ab` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l3_p0_d3_b2_0_b3_3` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 1.07 | 1.01 | 1.12 | 0 | 1.9 | 1,883,192 | VERIFIED | `bfb2866f4dd8` | `ba86aff9ad95` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l3_p0_d3_b2_0_b3_4` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.62 | 0.57 | 0.92 | 0 | 1.3 | 1,315,351 | VERIFIED | `48552e138352` | `f127aee6458b` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l3_p0_d3_b2_0_b3_5` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 0.67 | 0.64 | 0.82 | 0 | 1.2 | 1,213,754 | VERIFIED | `bdf4d91ca879` | `fe23a789e255` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l3_p0_d2_b2_0_b3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 137.73 | 137.68 | 93.29 | 0 | 177.4 | 177,390,058 | VERIFIED | `2b6307c9b49b` | `7c2ceee98ed2` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k3_m2_l1_a0_p0_b2_0_d0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 105.22 | 105.21 | 89.19 | 0 | 131.1 | 131,090,580 | VERIFIED | `3fc54e8eb0a2` | `6e7004017cb5` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l3_p0_d3_b2_0_b3_0` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNKNOWN | 0 | 240.02 | 239.99 | 0.00 | — | 0.0 | 0 | — | `7c7301d313af` | `—` |
| `p1_4_6_4_n31_primary_cnc_k0to5_ml14_k2_m3_l3_p0_d3_b2_0_b3_1` | P1 | (4,6,4) n=31 | primary | `encoder.py` | UNSAT | 20 | 227.74 | 227.70 | 178.85 | 0 | 264.9 | 264,902,231 | VERIFIED | `f4e413d6708f` | `14004bcdffb5` |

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
