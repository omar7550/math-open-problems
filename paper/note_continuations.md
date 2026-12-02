# Continuation Computations on Mixed Cage Open Entries (Sessions 3–5)

This note describes the continuation computations carried out after the follow-up computation (`paper/note_followup.md`, `followup/`, `second-check/followup/`). Their files are archived under `continuations/` (`session_3/`, `session_4/`, and `session_5_part2/` through `session_5_part6/`), with independent second checks in `second-check/continuations/`.

In short:

- **With two independently implemented encoder families at every admissible order:**
  - **$n(5,8,4) = 40$** (promoted from one encoder to two: order `38` refuted by `mc_encoder_plus.py` T3+ in `session_3` and replayed on two machines in the second check).
  - **$n(3,7,4) = 32$** (order `30` refuted by `encoder.py` Option A via a 16-cube partition in `session_3` and by `mc_encoder_plus.py` T3+ via a 7-cube partition in the `session_3` second check, with all 7 cubes replayed byte-for-byte in `session_4`; explicit 32-vertex graph in `table-entries/certs/cayley_3_7_4_n32.json`; upper bound `32` is published in Section 2 of Jajcayová, Jajcay, Kiss, and Porupsánszki, *Ann. Comb.* 30 (2026) 797–815).
  - **$n(4,6,4) \ge 31$** (interval tightened from `[30, 32]` to `[31, 32]`: order `30` refuted by `encoder.py` Option A in `session_3` and by `mc_encoder_plus.py` T3+ in the `session_3` second check, replayed byte-for-byte in `session_4`; explicit 32-vertex upper-bound graph `continuations/session_5_part6/certs/witness_4_6_4_n32.json`, credited to Theorem 3.3 of Jajcayová and Jajcay 2025).
  - **$n(4,1,5) \ge 33$** (interval tightened from `[32, 34]` to `[33, 34]`: order `32` refuted by `encoder.py` Option A single-shot in `session_5_part2` and by `mc_encoder_p2.py` T3+ via an exact 124-cube disjoint Boolean partition across `session_5_part5` and `session_5_part6`; lower admissible orders `29, 30, 31` also freshly DRAT-verified on both encoders in the second check, and orders `< 29` ruled out by the extended-bound tree theorem).
  - **Four large raised lower bounds (`n(3,4,6) \ge 46`, `n(3,5,6) \ge 48`, `n(5,6,5) \ge 64`, `n(4,5,6) \ge 61`):** every admissible order from the printed table entry (`38`, `40`, `52`, `55`) up to bound minus one is now refuted by both the primary encoder (`table-entries/`) and the second encoder family in the variant `mc_encoder_p2.py` (two-step girth clauses, audited as sound for girth 5 and 6; first order of each in `session_3`, remaining 16 orders in `session_4`). With this closure, all 27 raised lower bounds of `paper/note_table_entries.md` have second-family coverage at every order (retaining the girth-6 scope qualifier below for `mc_encoder_p2.py`).
- **With one encoder family at the last order (listed separately from two-encoder results):**
  - **$n(5,7,4) = 38$** with one encoder family (`encoder.py` Option A) at order `36` via an exact 22-cube partition across `session_3` (18 cubes) and `session_4` (4 cubes), paired with the published 38-vertex graph `continuations/session_4/certs/witness_jj25_5_7_4_n38.json` (Theorem 3.3 of Jajcayová and Jajcay 2025). Safe two-encoder form: **$n(5,7,4) \ge 36$** with two encoder families, and equality **$n(5,7,4) = 38$** with one encoder family at order `36`.
  - **$n(8,9,4) \ge 51$** with one encoder family (`encoder.py` Option A) at order `50` in `session_4`. Safe two-encoder form: **$n(8,9,4) \ge 50$** with two encoder families, and **$n(8,9,4) \ge 51$** with one encoder family at order `50`.
- **Unchanged one-encoder values from `paper/note_followup.md`:** $n(6,7,4) = 40$, $n(1,5,6) = 30$, and $n(1,3,8) = 28$ remain one-encoder values at their last orders (`39`, `28`, and `26`), with safe two-encoder bounds `39`, `28`, and `26`.
- **Open partial cube covers (deciding nothing and excluded from all lower-bound claims):** `(4,6,4)` at order `31` (`encoder.py` Option A, `488/665` cubes verified across `session_5_part2`–`part6`), `(4,1,5)` at order `33` (`encoder.py` Option A, `7/16` cubes verified in `session_5_part5`), `(1,3,8)` at order `26` (`mc_encoder_walk.py` T3, `41/64` cubes verified across `session_3`, `session_4`, and `session_5_part2`), and `(5,7,4)` at order `36` (`mc_encoder_plus.py` T3+, `6/25` cubes verified in `session_5_part2`).

---

## 1. Shared Method, Encoders, and Scope Qualifiers

Every lower bound established here is **computer-assisted, with binary DRAT proofs checked by `drat-trim`, dependent on the encoder(s)**. All bounds start at the entry printed by C. M. De la Cruz and M. Á. Pizaña (`arXiv:2610.14110v1`); below the printed entry, the source paper's exhaustive searches are used (except for `(4,1,5)`, where orders `< 29` are ruled out by the extended-bound tree theorem and orders `29, 30, 31` were freshly DRAT-verified on both encoders in the second check).

All 11 encoder and verifier programs are byte-for-byte identical across `continuations/session_3/` through `continuations/session_5_part6/` and the earlier repository copies (`table-entries/src/`, `second-check/table-entries/src/`, `followup/src/mc_encoder_p2.py`):

- **Primary encoder family:** `encoder.py` (`5e9aa3a01de7bf89...`) and `encoder_r1_high_g.py` (`1bb41902dd6e7e2b...`), run under Option Set A (`--root-mode eb --sym-break lex_max --use-reversal --card-method tot`).
- **Second encoder family:** `mc_encoder.py` (`d7dde5c9c1c8db8e...`), `mc_encoder_plus.py` (`197d142b43b80ee6...`, T3+, `--root eb --lex XT`), `mc_encoder_walk.py` (`d7d463fd6fea1cab...`, T3, `--root eb --lex XT`), and the variant `mc_encoder_p2.py` (`886c106e7221d839...`, T3+, `--root eb --lex XT`).
- **Solver and proof checker:** `kissat 4.0.4` (commit `8af8e56f174b778aef3aa45af9f739b2a5f492c2`) and `drat-trim` (commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, `drat-trim.c` SHA-256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`, compiled with `-O2 -std=gnu99`).

**Important scope qualifiers:**

1. **What "two independently implemented encoders" share:** `encoder.py` Option A and `mc_encoder_plus.py` / `mc_encoder_p2.py` T3+ are independently implemented programs with distinct cardinality constraints (truncated totalizer vs. Sinz sequential counter), tree vertex labelings, symmetry-breaking encodings, and girth-5 cycle constraints. They share the mixed-graph model, the extended-bound tree theorem (Theorem 3.1 of `arXiv:2610.14110v1`), the lex-leader symmetry-breaking principle, the SAT solver (`kissat 4.0.4`), and the proof checker (`drat-trim`).
2. **Status of `mc_encoder_p2.py`:** `mc_encoder_p2.py` is a **variant of the second encoder family**, not a third encoder family (`second-check/continuations/session_3/README.md` Section 5): it subclasses `mc_encoder.Formula`, inherits variables, Sinz counters, EB tree, and lex-leader constraints, and replaces only the cycle clauses using two-step reachability variables (`P2`, `P2_A`). Its girth-5 and girth-6 clauses were checked by line-by-line reading, 64/64 acceptance tests at actual parameters up to $n = 156$, 45/45 labelled model-set equality checks against `mc_encoder.py` (exhaustively tested up to $r \le 2, n \le 20$), 87/87 $r=3$ cross-acceptance checks, and 0 mismatches on 188,934 mixed graphs per girth against brute-force cycle search. At girth 6 (`(3,4,6)`, `(3,5,6)`, `(4,5,6)`), its 5-cycle clause shares the two-step closed-walk idea with `encoder.py`; at girth 5 (`(5,6,5)`, `(4,1,5)`), the 5-cycle block is disabled and the two encoders' girth-5 encodings differ substantially.
3. **Cube-and-conquer standard:** A cube-and-conquer refutation is accepted only when (a) every cube is consistent (no duplicate or opposite literals), (b) every unordered pair of cubes contains an opposed literal and the exact rational Boolean measure $\sum_i 2^{-|C_i|} = 1$ (proving the disjunction is a tautology over all assignments), (c) every cube formula is the base formula with clause count increased by $|C_i|$ and the unit clauses of $C_i$ appended, and (d) every final leaf has a `drat-trim` `s VERIFIED` proof with matching formula dimensions and proof byte length.

---

## 2. Two-Encoder Results Closed in Sessions 3–5

| Entry | Prior $[\text{LB}, \text{UB}]$ (after `followup/`) | New Result (Two Encoders) | Order(s) Refuted & Method | Witness / Upper-Bound Source |
|---|---|---|---|---|
| `(5,8,4)` | `[38, 40]` (`= 40` one-encoder) | **$n(5,8,4) = 40$** | Order `38`: `encoder.py` (`followup/` + second option set in `second-check/followup/`); `mc_encoder_plus.py` T3+ (`session_3`, `1,382,394,106` B, replayed on two machines in `second-check/continuations/session_3/`); `39` impossible ($r$ odd) | Published: $4 \cdot n(5,0,4) = 40$ (`arXiv:2009.13709`); `followup/certs/witness_adg3_5_8_4_n40.json` |
| `(3,7,4)` | `[30, 32]` | **$n(3,7,4) = 32$** | Order `30`: `encoder.py` Option A (`session_3`, 16-cube exact partition, `1,532,098,800` B, all 16 replayed); `mc_encoder_plus.py` T3+ (7-cube exact partition in `second-check/continuations/session_3/`, all 7 replayed byte-for-byte in `session_4`, `5,711,273,708` B); `31` impossible ($r$ odd) | Published UB `32` (Jajcayová–Jajcay–Kiss–Porupsánszki, *Ann. Comb.* 30 (2026) 797–815, Sec. 2); explicit graph `table-entries/certs/cayley_3_7_4_n32.json` |
| `(4,6,4)` | `[30, 32]` | **$n(4,6,4) \ge 31$** (`[31, 32]`) | Order `30`: `encoder.py` Option A (`session_3`, `408,468,754` B, replayed); `mc_encoder_plus.py` T3+ (`second-check/continuations/session_3/`, replayed byte-for-byte in `session_4`, `1,565,262,935` B) | Published UB `32` (Jajcayová & Jajcay 2025, Thm 3.3); explicit triple-verified graph `continuations/session_5_part6/certs/witness_4_6_4_n32.json` |
| `(4,1,5)` | `[32, 34]` | **$n(4,1,5) \ge 33$** (`[33, 34]`) | Order `32`: `encoder.py` Option A single-shot (`session_5_part2`, `39,626` vars, `364,606` clauses, CNF `fb59623c03e02fd1...`, `1,113,257,072` B, proof `8e63b50b0373...`) and `mc_encoder_p2.py` T3+ exact 124-cube disjoint cover `refined6` (`session_5_part5` 43 leaves + `session_5_part6` 81 leaves, `10,840,157,536` B, base CNF `4731b485cb8b...`, `187,389` vars, `470,134` clauses; 5/5 leaves + orders `29–31` freshly replayed in second check) | Published UB `34` (`arXiv:2610.14110v1`, Table 5) |
| `(3,4,6)` | `[46, 84]` (primary only) | **$n(3,4,6) \ge 46$** (both families*) | Orders `38, 40, 42, 44`: primary (`table-entries/`) + `mc_encoder_p2.py` T3+ (`n=38` in `session_3`, `n=40,42,44` in `session_4`) | Published UB `84` |
| `(3,5,6)` | `[48, 84]` (primary only) | **$n(3,5,6) \ge 48$** (both families*) | Orders `40, 42, 44, 46`: primary (`table-entries/`) + `mc_encoder_p2.py` T3+ (`n=40` in `session_3`, `n=42,44,46` in `session_4`) | Published UB `84` |
| `(5,6,5)` | `[64, 150]` (primary only) | **$n(5,6,5) \ge 64$** (both families*) | Orders `52, 54, 56, 58, 60, 62`: primary (`table-entries/`) + `mc_encoder_p2.py` T3+ (`n=52` in `session_3`, `n=54..62` in `session_4`) | Published UB `150` |
| `(4,5,6)` | `[61, 156]` (primary only) | **$n(4,5,6) \ge 61$** (both families*) | Orders `55..60`: primary (`table-entries/`) + `mc_encoder_p2.py` T3+ (`n=55` in `session_3`, `n=56..60` in `session_4`) | Published UB `156` |

*\*Second encoder family in the variant `mc_encoder_p2.py` (two-step girth clauses), audited as sound for girth 5 and 6 (`second-check/continuations/session_3/README.md` Section 5; at girth 6 its 5-cycle clause shares the two-step closed-walk idea with `encoder.py`, and exhaustive labelled model-set equality was checked up to $r \le 2, n \le 20$).*

---

## 3. One-Encoder-Family Results Closed in Sessions 3–5 (Segregated)

These results rest on one encoder family (`encoder.py` Option A) at their decisive last order and are kept strictly separate from the two-encoder table above:

| Entry | Safe Two-Encoder Bound | One-Encoder Result at Last Order | Decisive Order & Evidence | Witness / Upper-Bound Source |
|---|---|---|---|---|
| `(5,7,4)` | **$n(5,7,4) \ge 36$** | **$n(5,7,4) = 38$** (one encoder at `36`) | Order `36`: `encoder.py` Option A exact 22-cube disjoint partition (`base_cnf_sha256 = 75e0273359348a89...`, `60,350` vars, `235,165` clauses; `18` cubes in `session_3` + `4` cubes in `session_4`, all `22/22` `s VERIFIED`); `37` impossible ($r = 5$ odd); orders `30, 32, 34` refuted by both families in `table-entries/` | Published: $2r + 4z = 38$ (Jajcayová & Jajcay 2025, Thm 3.3); explicit triple-verified graph `continuations/session_4/certs/witness_jj25_5_7_4_n38.json` |
| `(8,9,4)` | **$n(8,9,4) \ge 50$** | **$n(8,9,4) \ge 51$** (one encoder at `50`) | Order `50`: `encoder.py` Option A (`session_4`, tag `j8_8_9_4_n50_primary_run`, `130,309` vars, `598,206` clauses, CNF `e540471f30e4...`, `283,938,105` B, proof `5425f11ad1e9...`, `s VERIFIED`); orders `38..49` refuted by both families in `table-entries/` and `followup/` | Published UB `52` (`arXiv:2610.14110v1`, Table 4) |

---

## 4. Open Partial Covers (Not Counted Toward Any Bound)

The following incomplete cube-and-conquer partitions are archived in `continuations/session_5_part2/` through `session_5_part6/` for full provenance and resumability only. Because each partition still has unresolved leaves, **none of them establishes a lower bound**:

- **`(4,6,4)` at order `31` (`encoder.py` Option A):** `488/665` leaves DRAT-verified in `k0to5_ml22` (`37,389,509,858` bytes merged across Parts 2–6; `177` open leaves remain). Order `31` remains undecided.
- **`(4,1,5)` at order `33` (`encoder.py` Option A):** `7/16` leaves DRAT-verified in `session_5_part5` (`9` open leaves remain). Order `33` remains undecided.
- **`(1,3,8)` at order `26` (`mc_encoder_walk.py` T3):** `41/64` leaves DRAT-verified cumulatively across `session_3` (`17`), `session_4` (`22`), and `session_5_part2` (`2`); `23` open leaves remain. The one-encoder value $n(1,3,8) = 28$ continues to rest solely on `encoder_r1_high_g.py` from `followup/`.
- **`(5,7,4)` at order `36` (`mc_encoder_plus.py` T3+):** `6/25` leaves DRAT-verified in `session_5_part2`; `19` open leaves remain. The one-encoder value $n(5,7,4) = 38$ continues to rest solely on `encoder.py` Option A.

---

## 5. Independent Second Checks

Every session in `continuations/` underwent a separate second check archived under `second-check/continuations/`:

- **`second-check/continuations/session_3/README.md`:** 89/89 records verified against logs (1,452 single checks, 0 failures), 89/89 formulas regenerated with matching SHA-256, 8/8 partition files exact, 30/30 fresh replays on two machines byte-identical and `s VERIFIED`, extensive soundness verification of `mc_encoder_p2.py` (188,934 mixed graphs per girth, 64/64 acceptance, 45/45 labelled model-set equality), plus extra second-encoder refutations of `(3,7,4)` at `30` (7 cubes) and `(4,6,4)` at `30`.
- **`second-check/continuations/session_4/README.md`:** 255/255 checksums verified, all 78 records and 54 `drat.log` files checked (51 verified UNSAT, 3 interrupted excluded, 24 `UNKNOWN` excluded), 22-cube `(5,7,4)` n=36 and 7-cube `(3,7,4)` n=30 Boolean partitions independently proved tautological and disjoint, `witness_jj25_5_7_4_n38.json` verified from scratch, and all J5/J7 replays confirmed byte-identical to `session_3` audit proofs.
- **`second-check/continuations/session_5_parts2_to_6/README.md`:** 2,643/2,643 checksums verified, 55/55 baseline encoder/verifier files byte-identical, full soundness proof of `encoder.py` Option A and `mc_encoder_p2.py` T3+ at `(4,1,5)` n=32, independent exact `Fraction` verification of the 124-cube `refined6` cover and all 6 inductive refinements (124/124 verified leaves matched with zero gaps), 5/5 fresh `kissat 4.0.4` + `drat-trim` cube replays matching archived proof SHA-256s byte-for-byte, fresh DRAT-verified refutations of `(4,1,5)` at orders `29, 30, 31` on both encoders, and standalone verification of `witness_4_6_4_n32.json`.
