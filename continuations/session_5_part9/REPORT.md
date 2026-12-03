# Tranche Report: `session_5_part9` (`mixed-cages-open-entries`, Part 9)

## Summary

- **Tranche ID:** `session_5_part9`
- **Problem:** `P3` (`J3`) — `(1, 3, 8)` `n = 26` Second Independent Encoder (`mc_encoder_walk.py`, tier `T3 (walk, root=eb, lex=XT)`, `encoder_sha256 = d7d463fd6fea1cab1b40ff91c166535ba7ddf927cda35014c3de5b215978dfb1`, `base_cnf_sha256 = 92c007febc138762a7eff8b7f8263c63e41cccfc35a309ba1c89bc0a8e112111`).
- **Execution:** the compute server (`workers = 4`, `kissat 4.0.4`, `drat-trim` commit `2e3b2dc0...`, `micro_trial.py` `10/10` exact oracle + `16`-cube CnC check passed before launch). Ran from `2026-12-03T05:19:18Z` to clean graceful drain `2026-12-03T09:12:47Z` (`3h 53m`, `STOP=drain`, `0` interrupted `drat-trim` checks, `ZERO_P9_PROCS`).
- **Part 9 New Verified Proofs:**
  - **`+240` NEW DRAT-verified UNSAT cubes** (**`8.398 GB`** new verified DRAT proofs).
  - **`0` SAT**, **`0` unverified UNSAT**, `73` `UNKNOWN` (`240s` cap; iteratively refined via exact truth-table-checked disjoint splits `refined19 -> refined20 -> refined21 -> refined22 -> refined23`, including 2-level staircase splits on negative-tail spines).
- **Cumulative Merged `P3` Status (`verify_p3_chain.py`):**
  - **`580 / 670` (`86.6%`) DRAT-verified UNSAT** across 6 tranches:
    - `session_3`: `17`
    - `session_4`: `22`
    - `session_5_part2`: `2`
    - `session_5_part7`: `150`
    - `session_5_part8`: `149`
    - `session_5_part9`: `240`
  - **Total verified DRAT proof volume:** `40,921,861,708` bytes (**`40.922 GB`**).
  - **Inductive partition chain:** `64` base truth-table rows + `24` exact disjoint refinement steps (`base -> refined1..refined23`) all verified by `src/verify_p3_chain.py`.
  - **Remaining open leaves in `refined23`:** **`90`** (`17` tried `UNKNOWN-240s` + `73` untried), handed off cleanly to Part 10 (`session_5_part10`).
