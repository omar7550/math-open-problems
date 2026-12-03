# Mixed-cages audit of Parts 7–13 (`n(1,3,8) = 28` Second-Encoder Closure)

Audit date 2026-12-03. Scope covers the completion of the second-encoder (`mc_encoder_walk.py` T3) refutation of `(1,3,8)` at `n = 26` across Parts 7–13 (`continuations/session_5_part7/` through `continuations/session_5_part13/`) together with the earlier contributing tranches (`session_3`, `session_4`, and `session_5_part2`).

## Verdict: PASS

All 1,090 leaves of the final partition `refined30` are independently verified UNSAT with `drat-trim` `s VERIFIED` proofs (`71,561,983,037` merged proof bytes across 10 tranches, `0` open leaves). Combined with the primary-encoder (`encoder_r1_high_g.py` Option A) refutation of `n = 26` in `followup/`, the $r = 1$ parity argument, the lower even-order refutations at `n = 18, 20, 22, 24`, and the triple-verified 28-vertex witness $M(3,8)$, this establishes **$n(1,3,8) = 28$** with two independently implemented encoders at every admissible order.

## Independent Verification Summary

1. **Checksums and encoder provenance.**
   - `sha256sum -c --strict` passed on Part 13 (`171` entries) and Part 12 (`574` entries).
   - `mc_encoder_walk.py` has identical SHA-256 `d7d463fd6fea1cab1b40ff91c166535ba7ddf927cda35014c3de5b215978dfb1` across all 10 contributing tranches, and its imported base `mc_encoder.py` has identical SHA-256 `d7dde5c9c1c8db8ec81aa8aa4f239d1249a3a8370542f01e1c30482699252d6a` across all 10.
   - Regenerating `(1,3,8)` at `n = 26` with `mc_encoder_walk.py --n 26 --r 1 --z 3 --g 8 --root eb --lex XT` reproduces the exact base CNF SHA-256 `92c007febc138762a7eff8b7f8263c63e41cccfc35a309ba1c89bc0a8e112111` (`82,226` variables, `463,298` clauses).

2. **Soundness of `mc_encoder_walk.py` T3 and `n = 28` witness check.**
   - Re-proved the $r = 1$ no-backtracking walk encoding, the 18-vertex Theorem 3.1 tree (no mixed cycle of length $\le 7$), and the lex-leader symmetry break under the tree and excess-vertex swap generators.
   - Cross-checked `mc_encoder_walk.py` against cycle-enumeration `mc_encoder.py` across 42 small parameter sets with `0` mismatches.
   - Verified that `mc_encoder_walk.py --n 28 --r 1 --z 3 --g 8 --root eb --lex XT` is **SAT** and admits the published 28-vertex witness $M(3,8)$ (`followup/certs/witness_Mzg_1_3_8_n28.json`: girth 8, 14 undirected edges, 84 directed arcs).

3. **Direct Boolean partition and 31-step refinement chain.**
   - Independently verified all `1,090` final leaves in `j3_1_3_8_n26_second_cnc_refined30_meta.json` directly without relying on the refinement chain: `0` overlapping pairs across all $\binom{1090}{2}$ pairs and exact rational Boolean measure $\sum_i 2^{-|C_i|} = 1$.
   - Independently verified the 16-cube base partition (`h1_1_3_8_n26_audit_cnc_meta.json`) and all 31 consecutive refinements (`16 -> 22 -> 25 -> ... -> 1,090`).

4. **All 1,090 cube CNF hashes and DRAT logs across 10 tranches.**
   - Rebuilt `base.cnf + cube` (updating the DIMACS clause header by $+|C_i|$ and appending unit clauses in cube order) for all **1,090 / 1,090** UNSAT records across all 10 tranches: `session_3` (`17`), `session_4` (`22`), `session_5_part2` (`2`), `session_5_part7` (`150`), `session_5_part8` (`149`), `session_5_part9` (`240`), `session_5_part10` (`201`), `session_5_part11` (`163`), `session_5_part12` (`121`), and `session_5_part13` (`25`).
   - All `1,090 / 1,090` regenerated cube CNF SHA-256 hashes matched the recorded hashes verbatim (including all 17 legacy `session_3` records whose earlier schema omitted `base_cnf_sha256` and `drat_rc`, each confirmed via exact cube CNF regeneration and on-disk `drat.log` containing a unique `s VERIFIED`).
   - The two interrupted `session_4` records (`refined6_i41_s1` and `refined6_i41_s2`, `drat_rc = -15`) are excluded; both cubes are covered by valid `s VERIFIED` records.
   - Merged verified proof size: `71,561,983,037` bytes (`71.56 GB`).

5. **Lower admissible orders and parity.**
   - Because $r = 1$, the undirected edges form a perfect matching (every vertex has odd undirected degree $1$), so every $(1,3,8)$-graph has even order $n$ (ruling out $n = 27$ and all odd $n$).
   - Orders $n < 18$ are ruled out by the 18-vertex Theorem 3.1 tree.
   - Freshly re-solved and DRAT-verified `n = 18, 20, 22, 24` UNSAT (`s VERIFIED`) under `mc_encoder_walk.py`.

## Scope Qualifiers

- **Independence wording:** `encoder_r1_high_g.py` Option A and `mc_encoder_walk.py` T3 are **two independently implemented encoders** with distinct cardinality encodings, walk variables, and lex orders; they share the $r = 1$ no-backtracking walk lemma, the 18-vertex Theorem 3.1 tree, its swap generators, `kissat 4.0.4`, and `drat-trim`.
- **Legacy `session_3` schema:** The 17 verified `session_3` records predate the `base_cnf_sha256` and `drat_rc` JSONL fields and are verified here via exact `base.cnf + cube` SHA-256 regeneration, solver exit `20`, and on-disk `drat.log` (`s VERIFIED`).
- **Partial covers withheld:** Partial progress on `(4,6,4)` at order `31` (`511/665`, Part 12) and `(4,1,5)` at order `33` (`14/25`, Part 7) remains open and establishes no lower bound.
