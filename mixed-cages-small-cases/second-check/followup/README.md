# Second Check of the Follow-Up Computation

This directory holds the programs and stored outputs of a second check of the follow-up computation ([`../../paper/note_followup.pdf`](../../paper/note_followup.pdf), [`../../followup/`](../../followup/)), made on 2026-12-01 after that computation had ended. It changed nothing in `followup/`; the wording of the note was corrected afterwards to follow it.

The solver and the proof checker were built separately for this check, on two machines that differ in processor, compiler, and operating system (x86-64 and arm64): `kissat` from tag `rel-4.0.4` (commit `8af8e56f174b778aef3aa45af9f739b2a5f492c2`, the commit printed in the solver logs of the computation) and `drat-trim` from commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985` (`drat-trim.c` SHA-256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`, compiled with `-O2 -std=gnu99`). The machine on which the computation itself had run was not used. Formulas and proofs were deleted after the check; `out/` holds hashes, tables, and logs.

Both the computation and this check come from the same group. This is a second, separately run check, not a check by an outside party.

**Words used in the archived programs and logs.** They are kept as written. "audit" means this second check, and in job names and in the `encoder_family` field it means the separately written encoder family; "bundle" means the files of the follow-up computation, and as an encoder family the primary encoders; "the worker" means the follow-up computation as it was run; "tranche 1" or "first tranche" means the main table-entries part, "tranche 2" or "this tranche" the follow-up computation; "the first audit" means the second check of the main part ([`../table-entries/`](../table-entries/)); "this host" and "the second machine" are the two machines of this check. The programs in `src/` are archived as they were run, except that five comment and help lines naming directories were reworded (`<main part>`). Their arguments expect the layout in which the check was run (the main part and the follow-up computation as two directories, each with `certs/`, `src/`, and `out/`), so they are here to be read; they are not wired to the layout of this repository.

---

## Summary of Checks

| Check | Outcome | Evidence |
|---|---|---|
| Records against logs | Confirmed | All 24 records of `followup/results.jsonl` agree with their `enc.log`, `solver.log`, `drat.log`, and with `driver.log`, in 17 kinds of check (330 checks, 0 failures). Each of the 15 proof checks shows exactly one `s VERIFIED` and the nine lines of a clean `drat-trim` run; the bytes read by `drat-trim` equal the recorded proof size in 15 of 15 (`src/check_records.py`, `out/records_vs_logs.md`). |
| Formulas | Confirmed | All 24 formulas, including those of the nine runs without an answer, were regenerated from the encoder files: SHA-256 equal to the record in 24 of 24, byte count equal to the count the solver log reports in 24 of 24 (`src/regen_cnf.py`, `out/regen_cnf.jsonl`, `out/regen_table.md`). |
| Replays | Confirmed for 11 of the 15 refutations | Re-run from the formula to the checked proof: formula SHA-256 equal, UNSAT, proof size and proof SHA-256 equal to the record, proof accepted by the checker built for this check, and the checker's core, lemma, and resolution counts equal to those in the stored log, in 11 of 11 (`src/replay.py`, `out/replay.jsonl`, `out/replay_table.md`, `out/replay_logs/`). A twelfth refutation, `(7,8,4)` at 44, was re-run as far as the solver and gave the recorded proof (949,541,930 bytes, same SHA-256); its proof check was stopped. Not replayed: `(9,9,4)` at 52, `(10,9,4)` at 55, `(8,9,4)` at 49. |
| Bookkeeping | Confirmed | For the five values, the five entries completed for the main part, and `(11,6,4)`: every admissible order from the best lower bound in print to the claimed number minus one has its own refutation with a checked proof on file; nothing passes from order $n$ to order $n + 1$. Four orders have one encoder family only (table below). Below the printed entries, the authors' published per-order table lists a finished search without a graph at every admissible order (`src/coverage.py`, `out/coverage.md`, `src/check_csv_below_entry.py`, `out/csv_below_entry.md`). |
| Upper bounds | Confirmed | Each cited source applies at the exact parameters. Graphs on 40, 40, 30, and 28 vertices, and on 46 vertices for `(11,6,4)`, were built here from the published constructions and verified by two routines ([`../src/mc_graph.py`](../src/mc_graph.py) and a routine written for this check in `src/build_ub_graphs.py`); the `(2,7,4)` certificate was verified again and identified as four copies of a 7-cycle with all arcs between consecutive copies (`out/ub_graphs/`, `out/ub_graphs_summary.json`). The five graphs of [`../../followup/certs/`](../../followup/certs/) are equal, as labelled graphs, to graphs built here. |
| Primary encoders at the claimed orders | Passed (a necessary condition, not a second encoder) | The formulas of the primary encoders accept the published graphs at the order of the value, under all four option sets, Option Set A among them: 32 of 32 tests (`out/accept_at_claimed_orders.jsonl`, made with [`../table-entries/src/accept_hc.py`](../table-entries/src/accept_hc.py)). The main part's second check had no graphs for these four parameter sets and had not tested them. |
| Second option set at `(5,8,4)`, order 38 | Added by this check | `encoder.py` with `lex_min`, no reversal, sequential counters (the computation used `lex_max`, reversal, totalizer): 258,827 variables, 542,763 clauses, UNSAT after 1200.41 s of solver time, proof of 897,141,466 bytes (SHA-256 `07361a80ef27…`) accepted by `drat-trim` (`out/extra.jsonl`, `out/extra_logs/`). This gives that order the two option sets that the main part gave its last orders. It is the same encoder family, not a second encoder. |
| Preliminary test | Repeated | The test of Section 2 of the note, which had left no log, was run again with the builds of this check: all eight cases and the cube check pass (`out/micro_trial_rerun.log`). |
| Earlier statements | None found for the five values; $n(11,6,4) = 46$ is in print | See "Sources and Searches" below. |

### The 11 Replays

| Instance | Encoder | Machine | Proof bytes | Proof SHA-256 equal to the record |
|---|---|---|---:|---|
| `(11,6,4)` at 44 | `encoder.py` | first | 2,418,401 | yes |
| `(11,6,4)` at 44 | `mc_encoder_plus.py` | first | 4,250,914 | yes |
| `(2,7,4)` at 27 | `encoder.py` | first | 411,692,195 | yes |
| `(2,7,4)` at 27 | `mc_encoder_plus.py` | first | 793,086,524 | yes |
| `(2,5,6)` at 32 | `mc_encoder_plus.py` | first | 70,633,447 | yes |
| `(2,5,6)` at 33 | `mc_encoder_plus.py` | first | 103,892,345 | yes |
| `(2,5,6)` at 34 | `mc_encoder_plus.py` | second | 192,956,796 | yes |
| `(5,8,4)` at 38 | `encoder.py` | first | 417,034,027 | yes |
| `(6,7,4)` at 39 | `encoder.py` | second | 697,107,897 | yes |
| `(1,5,6)` at 28 | `encoder.py` | second | 1,587,616,852 | yes |
| `(1,3,8)` at 26 | `encoder_r1_high_g.py` | second | 1,440,580,116 | yes |

"First" is the machine called "this host" in the logs. The proofs are byte-identical on both machines, so the recorded proofs are what the solver writes for these formulas. Solver and checker times are in `out/replay_table.md`.

### The Four Orders With One Encoder Family

| Entry | Best lower bound in print | Orders needing a refutation | Both encoder families | One encoder family only |
|---|---:|---|---|---|
| `(5,8,4)` | 34 (Theorem 6.3 gives 33; $r$ is odd) | 34, 36, 38 | 34, 36 | 38 (two option sets, the second from this check) |
| `(6,7,4)` | 34 | 34 to 39 | 34 to 38 | 39 (one option set) |
| `(1,5,6)` | 24 | 24, 26, 28 | 24, 26 | 28 (one option set) |
| `(1,3,8)` | 24 | 24, 26 | 24 | 26 (one option set) |

`(2,7,4)` at 25, 26, and 27, and all orders of the entries completed for the main part, have both families. Two attempts of this check to obtain a second encoder's answer, at `(5,8,4)` order 38 and `(1,3,8)` order 26, were stopped after about 590 s of solver time each without an answer, because of other work on that machine (`out/replay_logs/the_second_machine/*_stopped_attempt/`). A run without an answer is evidence of nothing.

---

## What the Results Are, After This Check

- For 33 exact values of the main part, every admissible order from the entry printed by De la Cruz and Pizaña up to the value minus one is refuted by two separately written encoders, each refutation with a DRAT proof accepted by `drat-trim`. A 34th, $n(2,6,4) = 24$, needs no refutation: its lower bound is their printed entry. The second encoder's refutations of `(7,8,4)` at 44, `(9,9,4)` at 52, and `(10,9,4)` at 55 were run once.
- 23 of the 27 raised lower bounds are refuted at every order by both encoders, now including $n(8,9,4) \ge 50$ and $n(2,5,6) \ge 35$. Four, $n(5,6,5) \ge 64$, $n(3,4,6) \ge 46$, $n(3,5,6) \ge 48$, and $n(4,5,6) \ge 61$, rest on one encoder.
- $n(2,7,4) = 28$, with both encoder families at orders 25, 26, and 27; orders up to 24 are excluded by the searches of De la Cruz and Pizaña. The upper bound is this repository's graph; the best bound found in print is 32.
- With one encoder at the last order: $n(5,8,4) = 40$, $n(6,7,4) = 40$, $n(1,5,6) = 30$, and $n(1,3,8) = 28$. The upper bounds are published constructions, rebuilt and verified. These four should not be listed with the values that have two encoders. A safer form until a second encoder finishes: $\ge 38$, $\ge 39$, $\ge 28$, $\ge 26$ with two encoders, and equality with the published upper bounds with one.
- $n(11,6,4) = 46$ is a theorem of De la Cruz and Pizaña; their table lists 44. Order 44 was refuted here by two encoders, in agreement with the theorem. It is not a result of this repository.

"Two encoders" means two separately written programs that turn "there is an $(r,z,g)$-graph on $n$ vertices" into a formula. They are not independent in every respect: both fix the tree of Theorem 3.1 of the source paper and break its automorphisms, both formulas go to the same solver, and all proofs go to the same checker.

**Corrections that this check led to in the write-up.** The first version of the note stated the four one-encoder values in two sentences without the qualifier, had no graph files for their upper bounds, presented order 44 of `(11,6,4)` as a closed gap without saying that the value is in print, counted 34 instead of 33 values with both encoder families, did not mention that the job driver had been changed and restarted during the computation, and gave time totals that mixed two clocks. None of this changed a number; all of it is corrected in [`../../paper/note_followup.pdf`](../../paper/note_followup.pdf).

---

## Sources and Searches (as of 2026-12-01)

Read at the statements:

- C. M. De la Cruz and M. Á. Pizaña, `arXiv:2610.14110v1`: Table 4 prints `(2,7,4)` `25+`, `(5,8,4)` `32+`, `(6,7,4)` `31+`, `(11,6,4)` `44+`; Table 6 prints `(1,5,6)` `24+`; Table 8 prints `(1,3,8)` `24+`; none in boldface. Its Section 7 explains that an entry `N+` means that the search space was exhausted up to $N - 1$, and notes four cells of Table 4, `(11,6,4)` among them, where the search did not reach the value known from Theorem 6.3. Theorem 4.2 gives $n(1,z,g) \le N(z,g)$, and Conjecture 2 states $n(1,z,g) = N(z,g)$; so 30 and 28 are the conjectured values of $n(1,5,6)$ and $n(1,3,8)$. The authors' published per-order table ("Version 11. September 1, 2026") lists, for each of the six entries, an unfinished search at the printed order and no graph.
- G. Exoo, *On mixed cages*, `arXiv:2207.05904` (v6): none of the six entries occurs in its theorems or its table; its bound $g^2$ for $r = 2$ needs $z \le g$ and does not apply to `(2,7,4)`.
- G. Araujo-Pardo, C. De la Cruz, and D. González-Moreno, `arXiv:2009.13709` (*Discrete Math.* 345 (2022) 112792): $n(r,z,g) \le g \cdot n(r,0,g)$ for $1 \le z \le n(r,0,g)$ (Theorem 11 in the numbering of the arXiv version), which gives $n(5,8,4) \le 40$.
- T. B. Jajcayová, R. Jajcay, G. Kiss, and I. Porupsánszki, *Ann. Comb.* 30 (2026) 797–815, `doi:10.1007/s00026-025-00788-5`: Section 2 to Corollary 2.2 and Section 3 to the statement of Theorem 3.2; upper bounds only in what was read.
- T. B. Jajcayová and R. Jajcay, *Art Discrete Appl. Math.* 8 (2025) #P3.03, `doi:10.26493/2590-9770.1758.c16`: Theorem 3.3, $n(r,z;4) \le 2(r+2z)$ for all $r \ge 2$, $z \ge 1$; Theorem 3.4 gives 36 and 32 for `(1,5,6)` and `(1,3,8)`, above Theorem 4.2 of the source paper.

Searches outside the journals, 2026-12-01: Zenodo (24 queries), GitHub (5 repository and 10 code queries), aiXiv (10 queries, 300 result lines read), arXiv (5 queries; nothing on mixed cages after the source paper of 2026-10-09), OpenAlex (no work citing the source paper). Nothing on mixed cages was found other than this repository.

| Statement | Found in print? |
|---|---|
| $n(2,7,4) = 28$ | no; printed bounds $25 \le n \le 32$ |
| $n(5,8,4) = 40$ | no; printed bounds $34 \le n \le 40$ |
| $n(6,7,4) = 40$ | no; printed bounds $34 \le n \le 40$ |
| $n(1,5,6) = 30$ | no as a theorem; yes as an instance of Conjecture 2; printed bounds $24 \le n \le 30$ |
| $n(1,3,8) = 28$ | no as a theorem; yes as an instance of Conjecture 2; printed bounds $24 \le n \le 28$ |
| $n(11,6,4) = 46$ | yes: Theorem 6.3 of the source paper, pointed out in its Section 7 |

---

## What Was Not Checked

- **A second encoder at the four last orders** (`(5,8,4)` at 38, `(6,7,4)` at 39, `(1,5,6)` at 28, `(1,3,8)` at 26) was not obtained.
- **Proofs not replayed:** `(9,9,4)` at 52, `(10,9,4)` at 55, `(8,9,4)` at 49; their records and logs pass the first check of the table above and their formulas were regenerated. `(7,8,4)` at 44: solver only.
- **The nine runs without an answer** were not re-run (their formulas were regenerated). No statement rests on them.
- **Soundness of the encoders** was not examined again; the second checks of the first part and of the main part are relied on. New here is only the acceptance test at the claimed orders.
- **The job driver** as it was before its restart is not available; of the later version, the functions that write formulas, check proof logs, and run one job were read.
- **Not read or not run:** `followup/src/mc_encoder_p2.py` and the two prepared cube partitions. No statement rests on them.
- **Proofs of theorems:** Theorems 3.1, 4.2, and 6.3 of the source paper and Theorem 3.3 of Jajcayová and Jajcay were not re-read. Theorem 6.3 enters only the column "best lower bound in print" and the statement about `(11,6,4)`; the graphs were checked by computer.
- **Sources not read:** Section 4 of the *Ann. Comb.* paper; the journal version of `arXiv:2009.13709`; `arXiv:2401.14768`, `arXiv:2503.17152`, and `arXiv:2506.20003` (the source paper's Table 2 gives their ranges, which exclude $r = 1, 2, 5, 6$ with these $z$; that table was relied on). Conference abstracts, Google Scholar, MathSciNet, and zbMATH were not queried. The Zenodo and aiXiv searches see titles and abstracts, not full texts.
- **The source paper's searches** below the printed entries are taken as published.

---

## Files in This Directory

- `src/check_records.py` — records against logs
- `src/regen_cnf.py` — regeneration of all 24 formulas
- `src/replay.py`, `src/lane.sh`, `src/lane_after.sh` — replays from formula to checked proof
- `src/run_extra.py` — the run with a second option set at `(5,8,4)`, order 38
- `src/coverage.py`, `src/check_csv_below_entry.py` — bookkeeping per entry and per order
- `src/build_ub_graphs.py` — graphs for the upper bounds, with a second verification routine
- `src/finalize.py` — collects the outputs of the two machines into the tables of `out/`
- `out/records_vs_logs.md`, `out/records_vs_logs.json` — 330 checks on the 24 records
- `out/regen_cnf.jsonl`, `out/regen_table.md` — regenerated formulas
- `out/replay.jsonl`, `out/replay_table.md`, `out/replay_logs/` — 11 replays, the solver-only re-run of `(7,8,4)` at 44, and the two stopped attempts
- `out/extra.jsonl`, `out/extra_logs/` — second option set at `(5,8,4)`, order 38
- `out/coverage.md`, `out/coverage.json`, `out/csv_below_entry.md`, `out/csv_below_entry.json` — bookkeeping tables
- `out/ub_graphs/`, `out/ub_graphs_summary.json` — nine graph files and their verification
- `out/accept_at_claimed_orders.jsonl` — 32 acceptance tests
- `out/micro_trial_rerun.log` — repeated preliminary test
