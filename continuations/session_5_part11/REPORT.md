# Part 11 Tranche Report: `session_5_part11` (`mixed-cages-open-entries`)

- **Target:** `P3` (`J3`) `(1, 3, 8)` `n = 26` Second Independent Encoder (`mc_encoder_walk.py` T3, `encoder_sha256 = d7d463fd6fea1cab1b40ff91c166535ba7ddf927cda35014c3de5b215978dfb1`, `base_cnf_sha256 = 92c007febc138762a7eff8b7f8263c63e41cccfc35a309ba1c89bc0a8e112111`)
- **Host / Config:** `the compute server` (`workers = 4`, `kissat 4.0.4`, `drat-trim` commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, `--max-wall-sec 14400`, `--keep-alive`)
- **Run Window:** `2026-12-03T13:11:53Z` (`08:11:53 EST`) to clean `STOP=drain` after `2026-12-03T16:54:38Z` (`11:54:38 EST`), `0` interrupted `drat-trim` checks, `ZERO_P11_PROCS`.

## Part 11 Results
- **Pre-split (`refined25 -> refined26`):** Split the `23` Part-10 `UNKNOWN-240s` leaves (`6` `...n` leaves by 2-level `staircase` + `17` non-`n` leaves by 1-level `pair4` = `110` children at `prio 2`) plus `55` untried `refined25` leaves (`prio 1`) -> `946` total `P3` leaves (`165` open).
- **Live Split (`refined26 -> refined27` at `10:48 EST`):** Split `14` `UNKNOWN-240s` `P3` leaves (`10` `...n` leaves by 2-level `staircase` + `4` non-`n` leaves by 1-level `pair4` = `86` children at `prio 3`, `tl=240s`) -> `1,018` total `P3` leaves.
- **New DRAT-Verified UNSAT Cubes:** **`+163`** (`50` at `prio 1`, `93` at `prio 2`, `20/20` at `prio 3`; **`10,697,851,123` bytes / `10.698 GB`**), `0` SAT, `0` unverified UNSAT, `22` `UNKNOWN-240s` (`14` already split into `refined27`, `8` remaining in `refined27`).

## Cumulative Merged `P3` Chain Verification (`verify_p3_chain.py`)
- **Latest Partition:** `j3_1_3_8_n26_second_cnc_refined27_meta.json` (`1,018` cubes)
- **Inductive Exact-Disjoint Partition:** Verified (`64` base rows + `28` exact disjoint refinement steps)
- **Verified Cubes:** **`944 / 1,018` (`92.7%`)** across 8 tranches:
  - `session_3`: `17`
  - `session_4`: `22`
  - `session_5_part2`: `2`
  - `session_5_part7`: `150`
  - `session_5_part8`: `149`
  - `session_5_part9`: `240`
  - `session_5_part10`: `201`
  - `session_5_part11`: `163`
- **Cumulative Verified DRAT Proof Bytes:** **`61,623,979,280` bytes (`61.624 GB`)**
- **Remaining Open Leaves (`OPEN = 74`):** `66` untried `prio 3` leaves (note `20/20` = `100%` UNSAT rate on `prio 3` so far) + `8` `UNKNOWN-240s` `prio 2` leaves -> handing off directly to **Part 12 (`session_5_part12`, `refined28`)** for final **100% DRAT-verified UNSAT** closure.
