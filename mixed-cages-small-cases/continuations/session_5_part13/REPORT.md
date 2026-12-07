# Part 13 Final Closure Report (`session_5_part13`) — 100% DRAT-Verified Dual-Encoder Refutation of `n(1, 3, 8) <= 26`

- **Host:** the compute server (`the compute server`, `workers = 4`, `--max-wall-sec 3600`, finished cleanly at `2026-12-03T23:06:54Z` in `46m 42s`, `ZERO_P13_PROCS`, `P13_SCRATCH_WIPED`).
- **Target:** `P3` (`(1, 3, 8)` `n = 26`, Second Independent Encoder `mc_encoder_walk.py` T3, `encoder_sha256 = d7d463fd6fea1cab1b40ff91c166535ba7ddf927cda35014c3de5b215978dfb1`, `base_cnf_sha256 = 92c007febc138762a7eff8b7f8263c63e41cccfc35a309ba1c89bc0a8e112111`).
- **Part 13 Results:** **`25 / 25` `UNSAT` + `drat-trim VERIFIED`** (`0` `SAT`, `0` `UNKNOWN`, `0` unverified `UNSAT`).
- **Cumulative Inductive Verification (`verify_p3_chain.py`, `j3_1_3_8_n26_second_cnc_refined30_meta.json`):**
  - **`1,090 / 1,090` cubes = `100.00%` DRAT-verified UNSAT (`OPEN = 0`)**.
  - **Inductive exact-disjoint partition:** `64` exhaustive base truth-table rows (`h1_1_3_8_n26_audit_cnc_meta.json`) + `31` exact-disjoint truth-table-verified refinement steps (`refined` through `refined30`), all pinned to identical `base_cnf_sha256` and `encoder_sha256`.
  - **Tranche breakdown:** `session_3`: 17, `session_4`: 22, `session_5_part2`: 2, `session_5_part7`: 150, `session_5_part8`: 149, `session_5_part9`: 240, `session_5_part10`: 201, `session_5_part11`: 163, `session_5_part12`: 121, `session_5_part13`: 25.
  - **Total verified DRAT proof bytes:** `71,561,983,037` bytes (`71.56 GB`).
  - **`complete_refutation_n26_second`: `True`**.
  - **`two_independent_encoders_n_1_3_8_ge_27`: `True`** (combined with the earlier primary-encoder DRAT refutation of `n = 26` and the parity bound `r = 1, z = 3 => n` even + verified `n = 28` mixed cage witness, this certifies **`n(1, 3, 8) = 28`** independently on two distinct CNF encoders).
