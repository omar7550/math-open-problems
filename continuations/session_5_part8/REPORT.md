# Tranche Report: `session_5_part8` (`mixed-cages-open-entries`, Part 8)

## Summary

- **Tranche ID:** `session_5_part8`
- **Problem:** `P3` (`J3`) — `(1, 3, 8)` `n = 26` Second Independent Encoder (`mc_encoder_walk.py`, tier `T3 (walk, root=eb, lex=XT)`, `encoder_sha256 = d7d463fd6fea1cab1b40ff91c166535ba7ddf927cda35014c3de5b215978dfb1`, `base_cnf_sha256 = 92c007febc138762a7eff8b7f8263c63e41cccfc35a309ba1c89bc0a8e112111`).
- **Execution:** the compute server (`workers = 4`, `kissat 4.0.4` SHA-256 `8af8e56f...`, `drat-trim` commit `2e3b2dc0...`, `micro_trial.py` `10/10` exact oracle + `16`-cube CnC check passed before launch). Ran from `2026-12-03T01:20:13Z` to clean graceful drain `2026-12-03T05:09:21Z` (`3h 49m`, `STOP=drain`, `0` interrupted `drat-trim` checks, `ZERO_P8_PROCS`).
- **Part 8 New Verified Proofs:**
  - **`149` NEW DRAT-verified UNSAT cubes** (`12,240,800,000+` bytes = **`12.241 GB`** new verified DRAT proofs).
  - **`0` SAT**, **`0` unverified UNSAT**, `64` `UNKNOWN` (`240s` cap; iteratively refined via exact truth-table-checked disjoint splits `refined15 -> refined16 -> refined17 -> refined18 -> refined19`).
- **Cumulative Merged `P3` Status (`verify_p3_chain.py`):**
  - **`340 / 394` (`86.3%`) DRAT-verified UNSAT** across 5 tranches:
    - `session_3`: `17`
    - `session_4`: `22`
    - `session_5_part2`: `2`
    - `session_5_part7`: `150`
    - `session_5_part8`: `149`
  - **Total verified DRAT proof volume:** `32,523,797,029` bytes (**`32.524 GB`**).
  - **Inductive partition chain:** `64` base truth-table rows + `20` exact disjoint refinement steps (`base -> refined1..refined19`) all verified by `src/verify_p3_chain.py`.
  - **Remaining open leaves in `refined19`:** **`54`** (`16` tried `UNKNOWN-240s` + `38` untried), handed off cleanly to Part 9 (`session_5_part9`).
