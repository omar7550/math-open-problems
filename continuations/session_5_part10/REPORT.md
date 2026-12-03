# Tranche Report: `session_5_part10` (`mixed-cages-open-entries`, Part 10)

## Summary

- **Tranche ID:** `session_5_part10`
- **Problem:** `P3` (`J3`) — `(1, 3, 8)` `n = 26` Second Independent Encoder (`mc_encoder_walk.py`, tier `T3 (walk, root=eb, lex=XT)`, `encoder_sha256 = d7d463fd6fea1cab1b40ff91c166535ba7ddf927cda35014c3de5b215978dfb1`, `base_cnf_sha256 = 92c007febc138762a7eff8b7f8263c63e41cccfc35a309ba1c89bc0a8e112111`).
- **Execution:** the compute server (`workers = 4`, `kissat 4.0.4`, `drat-trim` commit `2e3b2dc0...`, `micro_trial.py` `10/10` exact oracle + `16`-cube CnC check passed before launch). Ran from `2026-12-03T09:16:52Z` to clean graceful drain `2026-12-03T13:05:02Z` (`3h 48m`, `STOP=drain`, `0` interrupted `drat-trim` checks, `ZERO_P10_PROCS`).
- **Part 10 New Verified Proofs:**
  - **`+201` NEW DRAT-verified UNSAT cubes** (**`10.004 GB`** new verified DRAT proofs).
  - **`0` SAT**, **`0` unverified UNSAT**, `44` `UNKNOWN` (`240s` cap across `refined24` and `refined25`; `21` `refined24` `UNKNOWN` leaves dynamically split live into `refined25` via exact truth-table-checked disjoint splits, leaving `23` `UNKNOWN` + `55` untried open leaves in `refined25`).
- **Cumulative Merged `P3` Status (`verify_p3_chain.py`):**
  - **`781 / 859` (`90.9%`) DRAT-verified UNSAT** across 7 tranches:
    - `session_3`: `17`
    - `session_4`: `22`
    - `session_5_part2`: `2`
    - `session_5_part7`: `150`
    - `session_5_part8`: `149`
    - `session_5_part9`: `240`
    - `session_5_part10`: `201`
  - **Total verified DRAT proof volume:** `50,926,128,157` bytes (**`50.926 GB`**).
  - **Inductive partition chain:** `64` base truth-table rows + `26` exact disjoint refinement steps (`base -> refined1..refined25`) all verified by `src/verify_p3_chain.py`.
  - **Remaining open leaves in `refined25`:** **`78`** (`23` tried `UNKNOWN-240s` + `55` untried), handed off cleanly to Part 11 (`session_5_part11`).
