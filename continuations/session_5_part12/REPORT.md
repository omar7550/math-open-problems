# Part 12 Tranche Report (`session_5_part12`)

- **Host:** the compute server (`the compute server`, `workers = 4`, `--max-wall-sec 14400`, graceful `STOP=drain` at `22:12:07Z`, `ZERO_P12_PROCS` at `22:14:52Z`, `0` interrupted `drat-trim` checks).
- **P3 (`(1, 3, 8) n = 26`, Second Independent Encoder `mc_encoder_walk.py` T3, `base_cnf_sha256 = 92c007febc138762a7eff8b7f8263c63e41cccfc35a309ba1c89bc0a8e112111`):**
  - **This tranche:** `121` NEW DRAT-verified UNSAT leaves (`0` SAT, `0` unverified UNSAT; `3` mid-run `UNKNOWN-240s` `v19n` leaves live-split into `refined29` yielding `18/21` verified children).
  - **Cumulative (`verify_p3_chain.py`, `j3_1_3_8_n26_second_cnc_refined29_meta.json`):** **`1,065 / 1,069` VERIFIED (`99.63%`)**, **`OPEN = 4`**, `69,872,884,589` total verified DRAT proof bytes (`69.87 GB`), `64 base rows + 30 inductive exact-disjoint refinement steps`.
  - **Remaining 4 open leaves (for Part 13 closure):** `idx 453` (`r7i58...w11n_w12n`), `idx 547` (`r7i59...w11n_w12n`), `idx 757` (`r7i62...w11n_w12n`), `idx 1062` (`r7i63...u17b`).
- **P1 (`(4, 6, 4) n = 31`, Primary Encoder `encoder.py` Option A):**
  - **This tranche:** `23` NEW DRAT-verified UNSAT leaves (`17` `UNKNOWN-240s`, `0` SAT, `0` unverified UNSAT).
