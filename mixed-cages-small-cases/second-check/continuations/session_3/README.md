# Referee audit of tranche `session_3` (mixed cages, third session)

Audit of 2026-12-01, 10:38 to 12:50 UTC. Status: **FINISHED**.
Everything written by this audit is inside `audit/`; no other file of the bundle was changed
(`CHECKSUMS.sha256`: 287 of 287 OK at the start and at the end). Formulas and proofs were kept in
scratch directories on two machines and deleted at the end; `audit/out/` holds hashes, tables,
graphs and logs only.

Hosts: "this host" (x86-64, gcc 15.2.0) ran at most two single-core jobs at a time at low priority.
"The second machine" (arm64, clang 17.0.0, another operating system) ran at most four. The compute
server of the session was not used. Solver and checker were built for this audit on both machines:
kissat from tag `rel-4.0.4` (commit `8af8e56f174b778aef3aa45af9f739b2a5f492c2`, the commit printed
in the worker's solver logs) and drat-trim from commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`
(`drat-trim.c` SHA-256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`,
compiled with `-O2 -std=gnu99`).

Vocabulary, as in the second audit: family **B** = the bundle's encoders (`encoder.py`,
`encoder_r1_high_g.py`); family **A** = the encoders written by the first two audits
(`mc_encoder.py`, `mc_encoder_plus.py`, `mc_encoder_walk.py`). Sessions: 1 = `table-entries`,
2 = `followup`, 3 = this bundle. "Refuted" always means: a SAT run that ended UNSAT and whose
DRAT proof was accepted by drat-trim. RR = `RESEARCH_REPORT.pdf`, R = `REPORT.pdf`.

## Short answer

1. **The 64 refutations are what the records say.** All 89 records agree with their logs
   (1,452 single checks, 0 failures). All 89 formulas were regenerated here,
   the 12 standalone ones from the encoder files and the 77 cube formulas as base plus unit clauses:
   SHA-256, header and byte count equal to the record in 89 of 89. All eight
   partition files are exact partitions by truth table, and each refined set is a partition of the
   cube it replaces. 29 of the 64 refutations were re-run here from the
   formula to the checked proof (30 replays on two machines): the same proof, byte
   for byte, in 30 of 30, each accepted by this audit's drat-trim with
   the counts of the worker's log.
2. **Claim A stands: n(5,8,4) = 40 has both encoder families at every order.** The 1.38 GB proof of
   order 38 was reproduced on both machines.
3. **Claims B and C are right as stated: in the bundle each rests on one encoder family at order
   30.** All 16 cubes of (3,7,4) and the run of (4,6,4) were reproduced. An extra run of this audit refuted (4,6,4) at order 30 with the second encoder family, so n(4,6,4) >= 31 now has both families at every order. Extra runs of this audit refuted (3,7,4) at order 30 with the second encoder family through a complete set of cubes, so n(3,7,4) = 32 now has both families at every order.
4. **`mc_encoder_p2.py` is sound for girth 5 and 6 as far as reading and tests can show, and it is not a third encoder.** It is a subclass of the second encoder's class: it keeps
   the variables, the counters, the tree and the symmetry breaking, and replaces only the cycle
   clauses. Its 5-cycle clause uses the same device and the same argument as the primary
   `encoder.py`. Its refutations may be counted as refutations by the second encoder family, in a
   variant whose girth clauses were checked here; they may not be called "a third, separately
   written encoder" (section 5).
5. **The four refutations of claim D are true and nearly empty.** They are 1 or 2 vertices above
   the forced tree, need 14 to 48 conflicts, and their checked cores hold 529 to 1491 of 0.8 to 2.5
   million clauses. They show that the program runs; the evidence for its soundness is in section 5.
6. **No earlier statement** of n(3,7,4) = 32, of n(4,6,4) >= 31 or of n(5,8,4) = 40 was found.
   The upper bound 32 for (3,7,4) is in print (not in the source paper, whose bounds give 34);
   Theorem 6.3 of the source paper gives only n(3,7,4) >= 25 at these parameters.
7. **Defects** (section 2): the status of `mc_encoder_p2.py` is overstated in the reports and
   outside them ("separately written", "equivalence", "third encoder"); the driver was restarted
   twice with changed files and the versions that wrote the first ten records, among them the
   record of claim A, are not in the bundle; a time total and the status line repeat two defects of
   the second audit. None of them changes a number.

**The lead's checks, repeated here.** `CHECKSUMS.sha256` passes (287 of 287). The eleven encoder
and verifier files of `src/` are byte-identical to those of `../followup/src/` (and ten of
them to the files of the first session and the first audit; `mc_encoder_p2.py` exists since the
second session only). The six standalone formulas and the 16 cube formulas of (3,7,4) were
regenerated with the recorded SHA-256, as part of all 89. The 89 solver logs carry "the compute
server" in place of a machine name; nothing checked here depends on the replaced text.

Source paper: C. M. De la Cruz, M. Á. Pizaña, "New mixed cages, bounds and computational results",
arXiv:2610.14110v1 (LaTeX source `mtcagesg4-15.tex`, SHA-256 `8e81324e...758af`, fetched again for
this audit; the file the first two audits read).

## 1. Verdict table

| # | Claim or point | Verdict | Evidence in one line |
|---|---|---|---|
| A | n(5,8,4) = 40 has both encoder families at every order | **CONFIRMED** | order 38 by `mc_encoder_plus.py`: record agrees with logs, formula regenerated, proof of 1,382,394,106 bytes reproduced byte for byte and accepted here (on both machines); orders 32, 34, 36: both families in session 1; 38 by family B in session 2; odd orders excluded (r odd); 40-vertex graph verified; both families' formulas accept that graph at order 40 |
| B | n(3,7,4) = 32 with one encoder family | **CONFIRMED as stated** (one family, one option set, at order 30); and the second family refuted order 30 by cubes in extra runs of this audit, so the value now has both families at every order | 16 cube formulas regenerated, partition exact, 16 of 16 proofs reproduced and accepted (12 of them are refutations by unit propagation: in effect four cubes); 31 excluded by parity; orders 26, 28: both families in session 1; 32-vertex graph verified by four routines; the bound 32 is in print |
| C | n(4,6,4) >= 31 with one encoder family | **CONFIRMED as stated**; and the second family refuted order 30 in an extra run of this audit, so the bound now has both families at every order | order 30 by `encoder.py`: proof of 408,468,754 bytes reproduced and accepted; orders 26 to 29: both families in session 1 |
| D | `mc_encoder_p2.py`: agreement on 14 cases, four refutations; is it sound, is it a third encoder | refutations and the 14 cases **CONFIRMED**; soundness **PASS** (reading and tests); "third encoder" **REJECTED** | section 5: sound and complete by reading; acceptance 64 of 64 at real parameters including the four entries; labelled model sets identical to `mc_encoder.py` in 45 of 45 comparisons; girth clauses against a brute-force cycle search on 188,934 graphs per girth, 0 mismatches; mutants detected; it inherits tree, symmetry breaking, counters and variables from the second encoder |
| E | partial covers are not claims | counts **CONFIRMED** (0 of 16, 7 of 16, 17 of 22, 18 of 19); wording **two passages to change** | `out/partitions.md`; section 9, items 9 and 10 |
| 1 | Records against logs; all formulas; partition files | **PASS** | 89 records, 1,452 checks, 0 failures; 89 of 89 formulas regenerated; 8 of 8 partition files exact, 3 of 3 refinements are partitions of the cube they replace; 77 of 77 cube records carry the cube of the file |
| 2 | Replays with own builds | **PASS** | 30 of 30 replays identical and accepted: A (2), B (16 cubes, 16 replays), C (1), D (4), and 7 refuted cubes of the partial covers |
| 3 | Soundness of `mc_encoder_p2.py` | **PASS**, not independent of `mc_encoder.py`, and at girth 6 not independent in idea of `encoder.py` | section 5 |
| 4 | Bookkeeping | **PASS** | section 6: no order missing; after this session only n(5,8,4) of the four has two families at every order |
| 5 | Upper bounds | **PASS**, with one remark | section 7: the 32-vertex graph passes four routines; the published construction at (3,7,4) rebuilt on 32 vertices; the four witness files are the same graphs as the earlier bundle's files but not the same bytes |
| 6 | Prior art | **nothing found** for the three statements | section 8 |
| 7 | Wording | **PARTIAL** | section 9: 16 passages with corrected sentences |
| 8 | What can be said publicly | see section 10 | |

## 2. Defects, ranked by severity

1. **`mc_encoder_p2.py` is presented as more separate, and more tested, than it is**
   (R:7, RR:9 "reproduced by a separately written encoder ... the audit encoder family
   (`mc_encoder_plus.py`, `mc_encoder_walk.py`, or `mc_encoder_p2.py`)"; R:26 "COMPLETE (equivalence
   14/14 PASS ...)"; RR:76, RR:78 "Equivalence Verification"; outside the reports: the commit
   message of the bundle and the lab's list of findings say "a third encoder").
   - It is a subclass of the second encoder's class (`src/mc_encoder_p2.py:31`, `:34`): variables,
     counters, tree, symmetry breaking and the writer are inherited; only `base()` is replaced,
     and of `base()` only the cycle clauses differ (`src/mc_encoder_p2.py:62-117` against
     `src/mc_encoder.py:127-135`).
   - It was written in a session, not by a referee, and no referee had read it (the second audit
     lists it under "not read").
   - Its 5-cycle clause uses the two-step variable `P2` and the argument "a closed 5-walk in a graph
     without 3-cycles is a 5-cycle", exactly the device of the primary encoder
     (`src/encoder.py:507-532`). So at girth 6 the two formulas of an order share an idea, which
     `encoder.py` and `mc_encoder_plus.py` do not.
   - "Equivalence" rests on 14 cases with r <= 2 and n <= 18, five of them without any graph, one
     symmetry setting, and no graph that is not isomorphic to its converse (`out/p2_equiv.log`;
     of the 31 cases of section 5.3 (b), 20 have graphs and none has a class that is not isomorphic to its converse; the test of section 5.4 covers such graphs).
   Effect: none on the numbers of this bundle. It decides how the 16 orders of the running session
   may be worded (sections 5 and 10).
2. **The four refutations of H4 are reported as a result of the encoder** (R:28-32, RR:100-109
   "All four smallest orders ... were reproduced UNSAT"). They are true, and they are refutations
   of orders 2, 2, 2 and 1 above the size of the forced tree: 29, 46, 48 and 14 conflicts, cores of
   1115, 1491, 557 and 529 clauses out of 807,616 to 2,491,810 (table in section 5.5). Two of the
   four cores contain no clause against 4-cycles of edges, one contains no 5-cycle clause because
   its girth is 5. A reader takes "reproduced" for a test of the encoder; it is not one.
3. **The driver was started three times, with files changed in between, and the reports do not say
   so** (`out/driver.log:1`, `:31`, `:194`: starts at 04:40:41, 07:44:01 and 10:03:32 UTC, each
   after a signal 15). In this copy `src/run_tranche.py` was last modified at 07:43:17 UTC,
   `src/make_queue.py` at 07:43:43 and `src/queue.jsonl` at 07:43:50. So the ten records of the
   first driver period (04:40:41 to 07:43:50 UTC), among them the record of claim A
   (`h1_5_8_4_n38_audit`, 06:32:38 UTC), come from versions of the script and of the queue that are
   not in the bundle, and the repository has
   one commit for the directory. `src/queue.jsonl` is not the queue of the later periods either:
   15 records (the four re-runs `_r2` and the eleven sub-cubes `_s*`, `_t0`) have no job line in it,
   the run of claim C ran with a limit of 900 s (`out/driver.log:211`, record) where the file says
   7200 s, and the four runs of H4 with 600 s where the file says 3600 s. This repeats defect 4 of
   the second audit. Effect on the claims: none found; every verdict of section 3 is re-derived
   from the stored logs and every claimed refutation was reproduced from the encoder files.
4. **Time totals mix the runs with and without an answer** (R:9: "64 runs finished UNSAT ...
   (`9,471,803,056` bytes; `64873.30 s` total solver time, ...)"). 64,873.30 s is the sum over all
   89 runs. The 64 refutations took 11,100.61 s (11,053.51 CPU seconds); the 25
   runs without an answer took 53,772.69 s. The byte count and the check time
   (17,471.90 s) are right. This repeats defect 7 of the second audit.
5. **"Status: COMPLETE"** (R:3) for a session with 25 of 89 runs without an answer, one of four
   orders of H1 decided, two of five orders of H2 decided, and H3 not run. Repeats defect 9 of the
   second audit.
6. **A one-encoder value under a heading without the qualifier, and three one-encoder values in one
   list with the two-encoder value** (RR:51-58: "`n(6,7,4) = 40` — STILL SINGLE-FAMILY ...",
   "`n(1,3,8) = 28` — ... (17/22 REFINED CUBES VERIFIED)" as items 2 to 4 of the list whose item 1
   is n(5,8,4) = 40). The qualifier is there, but the rule of the second audit is "never in one
   list", and a count of cubes of an unfinished partition does not belong next to a value.
7. **(2,7,4) is described as a published construction** (R:13 "All five explicit graphs were
   constructed from the published constructions"; R:42, RR:37, RR:45 "Sec. 2 applied to C_7").
   The published statement asks for an (r,g)-graph, here girth exactly 4; the graph uses C_7.
   The bound 28 is the lab's (best bound found in print: 32), as both earlier audits said.
8. **Partial covers worded as nearly done** (R:23 "leaving only sub-cube `c07_s0` unresolved";
   RR:57 heading). The open cube of (5,7,4) at order 36 got 900 s and one of its four sub-cubes
   142 s. An order with an unanswered cube is undecided; here it can still hold a graph (the best
   upper bound in print for (5,7,4) is 38).
9. **A log line that says the opposite of what happened** (`out/driver.log:58`, `:94`:
   "CNC_COMPLETE ...: all 16 cubes resolved (sat=False)", written by `src/run_tranche.py:745-746`
   when a partition is given up after a cube without an answer; 6 and 10 cubes were refuted at
   those moments). No record is derived from the line.
10. **"A prepared 16-cube partition"** (R:21, RR:65) of (3,7,4): the two split pairs join the first
    vertex outside the tree to the two spine vertices, whose edges and half of whose arcs are
    already fixed by the tree. 12 of the 16 cubes are refuted by unit propagation on the formula
    (0 conflicts, cores of 7 to 20 clauses); the work is in four cubes. The reports give the times
    per cube, so this is a matter of wording ("16 of 16" is true).
11. **Limits are wall-clock seconds on a loaded machine** (R:17-19, RR:54-58; `host_load_start` up
    to 29.51 in the records): the three standalone runs got 10,470, 10,474 and 10,469 CPU seconds
    of 10,800; the cubes `c00` and `c01` of (6,7,4) 1,733 and 1,527 of 1,800. Repeats defect 8 of
    the second audit. Not evidence either way.
12. **File names repeated with other bytes.** The four witness files of `certs/` have the names of
    files in `../followup/certs/` and other SHA-256 values (other metadata fields); they are
    the same graphs, edge for edge (section 7). The hashes of R:38-41 identify this bundle's files.
13. **Citations** (R:38, RR:41 "(order 8r for z <= 2r)"): the statement is n(r,z,g) <= g·n(r,0,g)
    for 1 <= z <= n(r,0,g) (arXiv:2009.13709, upper-bound theorem; Theorem 11 in the arXiv
    numbering); 8r is its value at girth 4. For (3,7,4) the reports rightly cite Section 2 of
    Jajcayová, Jajcay, Kiss and Porupsánszki and not its Corollary 2.2, which needs a cubic graph
    of girth 4 on z = 7 vertices and so does not apply.
14. **RR:49** "Each of the four last orders ... spawning a ... partition beside the standalone run
    at 90 minutes": three partitions were made; (5,8,4) had finished.
15. **Robustness, not soundness** (`src/mc_encoder.py:160-170` against `:201-203`, inherited by
    `mc_encoder_p2.py`): for an order below the size of the tree the program stops with a `KeyError`
    at the first tree variable that does not exist, before it reaches the line that writes the
    empty clause. No run of any session is below the tree size.

## 3. Point 1: records against logs, all formulas, partition files (PASS)

Programs: `src/check_records.py` (output `out/records_vs_logs.md`, `.json`), `src/regen_cnf.py`
(`out/regen_cnf.jsonl`), `src/check_partitions.py` (`out/partitions.md`, `.json`).

**Records.** Twenty kinds of check (18 apply to a refutation, 12 to a run without an answer),
those of the second audit plus: for a cube record the
line `cube_of=base.cnf cube=[...]` of `enc.log` equals the record's cube; the encoder hash of the
record equals the file in `src/`; a run without an answer at exit code 0 has used its time limit.
Result: 89 runs, 1,452 checks, **0 failures**. 64
refutations (exit code 20, `s UNSATISFIABLE`, one `s VERIFIED`, the nine lines of a clean drat-trim
run), 13 runs ended by their time limit (exit code 0, `s UNKNOWN`), 12
stopped by signal 15 (two of them by the driver's own rule after another cube of the partition had
no answer). In 26 of the 64 refutations the fourth line of the checker is
"UNSAT via unit propagation on the input instance": the cube formula is refuted without the proof.
Totals: proofs 9,471,803,056 bytes; solver 11,100.61 s for the 64 refutations and
53,772.69 s for the 25 other runs; checker 17,471.90 s. Three driver starts.

**Formulas.** All 89 regenerated on this host: SHA-256 equal to the record, header equal, and byte
count equal to the count that the worker's solver log reports, in 89 of 89.
For the 77 cube records the base formula was generated from the encoder file and has
the SHA-256 of the partition file in 77 of 77; the cube formula is
the base with the header raised and one unit clause per literal, as `src/run_tranche.py:808-816`
writes it. The base formulas of (5,8,4) at 38, (6,7,4) at 39, (1,5,6) at 28, (1,3,8) at 26,
(3,7,4) at 30 and (4,6,4) at 30 are the formulas that the second session ran without an answer
(same SHA-256 in its records).

**Partition files.** For each of the eight files every assignment of the split variables satisfies
exactly one cube (16 cubes on 6 variables; the three refined files 22, 19 and 22 cubes on 9, 9
and 12 variables). Each refined file is its parent's list with the split cubes replaced in place by
blocks of four, and for each block the truth table shows: the replaced cube is true exactly when
one, and then only one, of its sub-cubes is true. The two prepared files in `src/` equal the files
of the second session and the files this session wrote. Every one of the 77 cube records has, in
order, the literals of the cube at the index of its tag. Counting each cube once, whatever the
number of records for it:

| partition | instance | encoder | cubes with a checked refutation | open cubes |
|---|---|---|---|---|
| `h2_3_7_4_n30_bundle_cnc` | (3,7,4) n=30 | `encoder.py` | **16 of 16** | none |
| `h2_5_7_4_n36_bundle_cnc` | (5,7,4) n=36 | `encoder.py` | 15 of 16; refined 18 of 19; second refinement 18 of 22 | `c07_s0` (900 s), of its sub-cubes one ran 142 s |
| `h1_1_3_8_n26_audit_cnc` | (1,3,8) n=26 | `mc_encoder_walk.py` | 14 of 16 (two of them at the second run); refined 17 of 22 | `c14_s3` (1200 s), `c15_s0`, `c15_s1` (stopped), two never run |
| `h1_1_5_6_n28_audit_cnc` | (1,5,6) n=28 | `mc_encoder_walk.py` | 7 of 16 | `c05`, `c07` (600 s), `c09` (stopped), six never run |
| `h1_6_7_4_n39_audit_cnc` | (6,7,4) n=39 | `mc_encoder_plus.py` | 0 of 16 | all |

These are the counts of the reports.

## 4. Point 2: replays with builds made for this audit (PASS)

Program: `src/replay.py`, run by `src/lane.sh`. For each run it regenerates the formula (for a cube:
base plus unit clauses), compares it with the record, runs the solver with the worker's command
line, hashes the proof, runs drat-trim with the worker's command line, keeps the full checker log
and compares everything with the record. Logs: `out/replay_logs/<host>/<run>/`; results:
`out/replay.jsonl`.

| claim | run | instance | encoder file | host | formula SHA-256 equal | solver (exit code) | conflicts here / worker | solver CPU s here / record | proof bytes here | proof SHA-256 equal | drat-trim here | check s here / record | checker counts equal to the worker's log |
|---|---|---|---|---|---|---|---:|---:|---:|---|---|---:|---|
| A | `h1_5_8_4_n38_audit` | (5,8,4) n=38 | `mc_encoder_plus.py` | the second machine | yes | UNSAT (20) | 10514883 / 10514883 | 730.58 / 3135.69 | 1382394106 | **equal** | VERIFIED | 811.26 / 3578.45 | yes |
| A | `h1_5_8_4_n38_audit` | (5,8,4) n=38 | `mc_encoder_plus.py` | this host | yes | UNSAT (20) | 10514883 / 10514883 | 2044.98 / 3135.69 | 1382394106 | **equal** | VERIFIED | 2356.60 / 3578.45 | yes |
| B | `h2_3_7_4_n30_bundle_cnc_c00` | (3,7,4) n=30 | `encoder.py` | this host | yes | UNSAT (20) | 0 / 0 | 0.03 / 0.03 | 29135 | **equal** | VERIFIED | 0.15 / 0.23 | yes |
| B | `h2_3_7_4_n30_bundle_cnc_c01` | (3,7,4) n=30 | `encoder.py` | this host | yes | UNSAT (20) | 0 / 0 | 0.03 / 0.07 | 29135 | **equal** | VERIFIED | 0.15 / 0.25 | yes |
| B | `h2_3_7_4_n30_bundle_cnc_c02` | (3,7,4) n=30 | `encoder.py` | this host | yes | UNSAT (20) | 0 / 0 | 0.03 / 0.03 | 29135 | **equal** | VERIFIED | 0.14 / 0.22 | yes |
| B | `h2_3_7_4_n30_bundle_cnc_c03` | (3,7,4) n=30 | `encoder.py` | this host | yes | UNSAT (20) | 0 / 0 | 0.03 / 0.03 | 29135 | **equal** | VERIFIED | 0.14 / 0.22 | yes |
| B | `h2_3_7_4_n30_bundle_cnc_c04` | (3,7,4) n=30 | `encoder.py` | this host | yes | UNSAT (20) | 0 / 0 | 0.03 / 0.03 | 30877 | **equal** | VERIFIED | 0.14 / 0.27 | yes |
| B | `h2_3_7_4_n30_bundle_cnc_c05` | (3,7,4) n=30 | `encoder.py` | this host | yes | UNSAT (20) | 0 / 0 | 0.03 / 0.03 | 30877 | **equal** | VERIFIED | 0.14 / 0.22 | yes |
| B | `h2_3_7_4_n30_bundle_cnc_c06` | (3,7,4) n=30 | `encoder.py` | the second machine | yes | UNSAT (20) | 4601463 / 4601463 | 217.45 / 496.15 | 608677949 | **equal** | VERIFIED | 149.84 / 411.24 | yes |
| B | `h2_3_7_4_n30_bundle_cnc_c07` | (3,7,4) n=30 | `encoder.py` | the second machine | yes | UNSAT (20) | 6292506 / 6292506 | 318.55 / 756.81 | 830851793 | **equal** | VERIFIED | 221.40 / 611.67 | yes |
| B | `h2_3_7_4_n30_bundle_cnc_c08` | (3,7,4) n=30 | `encoder.py` | this host | yes | UNSAT (20) | 0 / 0 | 0.03 / 0.04 | 29988 | **equal** | VERIFIED | 0.15 / 0.22 | yes |
| B | `h2_3_7_4_n30_bundle_cnc_c09` | (3,7,4) n=30 | `encoder.py` | this host | yes | UNSAT (20) | 0 / 0 | 0.03 / 0.03 | 29988 | **equal** | VERIFIED | 0.14 / 0.22 | yes |
| B | `h2_3_7_4_n30_bundle_cnc_c10` | (3,7,4) n=30 | `encoder.py` | this host | yes | UNSAT (20) | 0 / 0 | 0.03 / 0.03 | 29988 | **equal** | VERIFIED | 0.15 / 0.22 | yes |
| B | `h2_3_7_4_n30_bundle_cnc_c11` | (3,7,4) n=30 | `encoder.py` | this host | yes | UNSAT (20) | 0 / 0 | 0.03 / 0.03 | 29988 | **equal** | VERIFIED | 0.15 / 0.22 | yes |
| B | `h2_3_7_4_n30_bundle_cnc_c12` | (3,7,4) n=30 | `encoder.py` | this host | yes | UNSAT (20) | 0 / 0 | 0.03 / 0.03 | 29988 | **equal** | VERIFIED | 0.14 / 0.22 | yes |
| B | `h2_3_7_4_n30_bundle_cnc_c13` | (3,7,4) n=30 | `encoder.py` | this host | yes | UNSAT (20) | 0 / 0 | 0.03 / 0.03 | 29988 | **equal** | VERIFIED | 0.15 / 0.17 | yes |
| B | `h2_3_7_4_n30_bundle_cnc_c14` | (3,7,4) n=30 | `encoder.py` | the second machine | yes | UNSAT (20) | 210805 / 210805 | 8.87 / 17.83 | 29395255 | **equal** | VERIFIED | 4.19 / 12.13 | yes |
| B | `h2_3_7_4_n30_bundle_cnc_c15` | (3,7,4) n=30 | `encoder.py` | the second machine | yes | UNSAT (20) | 514324 / 514324 | 19.90 / 46.73 | 62815581 | **equal** | VERIFIED | 8.88 / 26.95 | yes |
| C | `h2_4_6_4_n30_bundle` | (4,6,4) n=30 | `encoder.py` | the second machine | yes | UNSAT (20) | 2877690 / 2877690 | 147.27 / 376.40 | 408468754 | **equal** | VERIFIED | 98.55 / 318.30 | yes |
| D | `h4_3_4_6_n38_p2` | (3,4,6) n=38 | `mc_encoder_p2.py` | this host | yes | UNSAT (20) | 29 / 29 | 0.48 / 0.47 | 5794281 | **equal** | VERIFIED | 0.78 / 1.62 | yes |
| D | `h4_3_5_6_n40_p2` | (3,5,6) n=40 | `mc_encoder_p2.py` | this host | yes | UNSAT (20) | 46 / 46 | 0.56 / 0.52 | 6646877 | **equal** | VERIFIED | 0.98 / 1.62 | yes |
| D | `h4_4_5_6_n55_p2` | (4,5,6) n=55 | `mc_encoder_p2.py` | this host | yes | UNSAT (20) | 14 / 14 | 1.48 / 1.37 | 18165225 | **equal** | VERIFIED | 2.52 / 4.54 | yes |
| D | `h4_5_6_5_n52_p2` | (5,6,5) n=52 | `mc_encoder_p2.py` | this host | yes | UNSAT (20) | 48 / 48 | 1.37 / 1.37 | 9593007 | **equal** | VERIFIED | 1.79 / 3.05 | yes |
| E | `h1_1_3_8_n26_audit_cnc_c10` | (1,3,8) n=26 | `mc_encoder_walk.py` | the second machine | yes | UNSAT (20) | 2637235 / 2637235 | 110.00 / 341.01 | 314373128 | **equal** | VERIFIED | 189.35 / 668.72 | yes |
| E | `h1_1_3_8_n26_audit_cnc_c11_r2` | (1,3,8) n=26 | `mc_encoder_walk.py` | the second machine | yes | UNSAT (20) | 5521549 / 5521549 | 274.21 / 634.18 | 676395989 | **equal** | VERIFIED | 290.83 / 1053.15 | yes |
| E | `h1_1_3_8_n26_audit_cnc_c13_r2` | (1,3,8) n=26 | `mc_encoder_walk.py` | the second machine | yes | UNSAT (20) | 8182164 / 8182164 | 394.69 / 946.64 | 988024754 | **equal** | VERIFIED | 499.76 / 1712.32 | yes |
| E | `h1_1_3_8_n26_audit_cnc_c14_s2` | (1,3,8) n=26 | `mc_encoder_walk.py` | the second machine | yes | UNSAT (20) | 3882170 / 3882170 | 182.56 / 495.15 | 464663886 | **equal** | VERIFIED | 276.59 / 904.99 | yes |
| E | `h1_1_5_6_n28_audit_cnc_c08` | (1,5,6) n=28 | `mc_encoder_walk.py` | the second machine | yes | UNSAT (20) | 2417972 / 2417972 | 98.86 / 266.89 | 304440669 | **equal** | VERIFIED | 176.21 / 653.02 | yes |
| E | `h2_5_7_4_n36_bundle_cnc_c06` | (5,7,4) n=36 | `encoder.py` | the second machine | yes | UNSAT (20) | 3822526 / 3822526 | 212.34 / 672.18 | 475696976 | **equal** | VERIFIED | 131.70 / 475.88 | yes |
| E | `h2_5_7_4_n36_bundle_cnc_c07_s3` | (5,7,4) n=36 | `encoder.py` | the second machine | yes | UNSAT (20) | 4092801 / 4092801 | 237.61 / 588.61 | 486148781 | **equal** | VERIFIED | 140.25 / 383.11 | yes |

- **Formula** SHA-256 equal to the record in every replay. **Proof**: size and SHA-256 equal in
  30 of 30, on two machines with different processors, compilers and
  operating systems. The solver's conflict count equals the worker's in 30 of
  30.
- **Checker:** this audit's drat-trim accepted every proof (one `s VERIFIED`, no other verdict, no
  warning; formula size and bytes read equal to the files) and printed the numbers of core
  clauses, core lemmas and resolution steps of the worker's stored log.
- **Claim A**, the heavy run: on this host the solver needed 2044.98 CPU seconds (worker: 3,135.27) and 10,514,883 conflicts (worker: 10,514,883) and wrote a proof of 1,382,394,106 bytes with SHA-256 `593813db269c0942db90e2bdbb83876c062f02705ab9ecd411e92c9b85bbe6ce`, equal to the record; this audit's drat-trim accepted it in 2357 s; on the second machine the solver needed 730.58 CPU seconds (worker: 3,135.27) and 10,514,883 conflicts (worker: 10,514,883) and wrote a proof of 1,382,394,106 bytes with SHA-256 `593813db269c0942db90e2bdbb83876c062f02705ab9ecd411e92c9b85bbe6ce`, equal to the record; this audit's drat-trim accepted it in 811 s. The checker reports 144,109 core clauses, 3,755,359 of 12,326,980 lemmas in the core and 452,393,213 resolution steps, the numbers of the worker's log.
- **Not replayed:** 35 of the 64 refutations, all of them cubes of the partial covers, which are not claims: 13 cubes of (1,3,8) at 26 (1 of them refuted by unit propagation or within a second); 6 cubes of (1,5,6) at 28 (1 of them refuted by unit propagation or within a second); 16 cubes of (5,7,4) at 36 (12 of them refuted by unit propagation or within a second). Their records and logs pass section 3 and their formulas were regenerated. The 25 runs without an answer were not re-run
  (their formulas were regenerated); no claim rests on them.
- Solver times here are 0.23 to 0.65 times the worker's CPU time, checker times
  0.23 to 0.66 times the recorded check time (the second machine is the faster one).

### Extra runs made by this audit (not part of the session, not in the brief)

| run | instance | encoder file and options | host | formula (variables, clauses, SHA-256 first 12) | result | conflicts | solver CPU s | proof bytes, SHA-256 (12) | drat-trim | check s |
|---|---|---|---|---|---|---:|---:|---|---|---:|
| `extra_3_7_4_n30_mc_encoder_plus_eb_XT_cube_457_m1075` | (3,7,4) n=30 | `mc_encoder_plus.py` {"root": "eb", "lex": "XT"} cube [457, -1075] | the second machine | 127862, 271392, `f83f3cfecd2f` | UNSAT (20) | 1 | 0.02 | 197271, `5e750cecc0b6` | VERIFIED | 0.1 |
| `extra_3_7_4_n30_mc_encoder_plus_eb_XT_cube_457_1075` | (3,7,4) n=30 | `mc_encoder_plus.py` {"root": "eb", "lex": "XT"} cube [457, 1075] | the second machine | 127862, 271392, `1c39e4b56b9c` | UNSAT (20) | 1 | 0.02 | 197271, `5e750cecc0b6` | VERIFIED | 0.1 |
| `extra_3_7_4_n30_mc_encoder_plus_eb_XT_cube_m457_1075` | (3,7,4) n=30 | `mc_encoder_plus.py` {"root": "eb", "lex": "XT"} cube [-457, 1075] | the second machine | 127862, 271392, `30d628572399` | UNSAT (20) | 2063385 | 109.66 | 238280922, `051f903fae05` | VERIFIED | 110.98 |
| `extra_4_6_4_n30_mc_encoder_plus_eb_XT` | (4,6,4) n=30 | `mc_encoder_plus.py` {"root": "eb", "lex": "XT"} | the second machine | 127862, 271390, `dd29174ce86d` | UNSAT (20) | 12671869 | 780.1 | 1565262935, `610a88c24176` | VERIFIED | 718.72 |
| `extra_3_7_4_n30_mc_encoder_plus_eb_XT_cube_m457_m1075_m77_515` | (3,7,4) n=30 | `mc_encoder_plus.py` {"root": "eb", "lex": "XT"} cube [-457, -1075, -77, 515] | the second machine | 127862, 271394, `e6d48ff30aba` | UNSAT (20) | 4327158 | 263.94 | 554742490, `cb4ee8eab457` | VERIFIED | 250.78 |
| `extra_3_7_4_n30_mc_encoder_plus_eb_XT_cube_m457_m1075` | (3,7,4) n=30 | `mc_encoder_plus.py` {"root": "eb", "lex": "XT"} cube [-457, -1075] | the second machine | 127862, 271392, `50a0b90b80bb` | stopped (-15) | 25491593 | 1818.82 |  |  |  |
| `extra_3_7_4_n30_mc_encoder_plus_eb_XT_cube_m457_m1075_77` | (3,7,4) n=30 | `mc_encoder_plus.py` {"root": "eb", "lex": "XT"} cube [-457, -1075, 77] | the second machine | 127862, 271393, `62fadc6b6545` | UNSAT (20) | 2827923 | 164.43 | 352688760, `15938b1abc87` | VERIFIED | 172.84 |
| `extra_3_7_4_n30_mc_encoder_plus_eb_XT_cube_m457_m1075_m77_m515_1076` | (3,7,4) n=30 | `mc_encoder_plus.py` {"root": "eb", "lex": "XT"} cube [-457, -1075, -77, -515, 1076] | the second machine | 127862, 271395, `1f934eb6cae9` | UNSAT (20) | 13908997 | 900.01 | 1768531010, `87c20bb82775` | VERIFIED | 744.87 |
| `extra_3_7_4_n30_mc_encoder_plus_eb_XT_cube_m457_m1075_m77_m515_m1076` | (3,7,4) n=30 | `mc_encoder_plus.py` {"root": "eb", "lex": "XT"} cube [-457, -1075, -77, -515, -1076] | the second machine | 127862, 271395, `1bad118e1d04` | UNSAT (20) | 20836534 | 1527.27 | 2796635984, `cfa010c88ca5` | VERIFIED | 1328.74 |
| `extra_3_7_4_n30_mc_encoder_plus_eb_XT_cube_457_m1075` | (3,7,4) n=30 | `mc_encoder_plus.py` {"root": "eb", "lex": "XT"} cube [457, -1075] | this host | 127862, 271392, `f83f3cfecd2f` | UNSAT (20) | 1 | 0.05 | 197271, `5e750cecc0b6` | VERIFIED | 0.22 |
| `extra_3_7_4_n30_mc_encoder_plus_eb_XT_cube_457_1075` | (3,7,4) n=30 | `mc_encoder_plus.py` {"root": "eb", "lex": "XT"} cube [457, 1075] | this host | 127862, 271392, `1c39e4b56b9c` | UNSAT (20) | 1 | 0.06 | 197271, `5e750cecc0b6` | VERIFIED | 0.23 |
| `extra_3_7_4_n30_mc_encoder_plus_eb_XT_cube_m457_1075` | (3,7,4) n=30 | `mc_encoder_plus.py` {"root": "eb", "lex": "XT"} cube [-457, 1075] | this host | 127862, 271392, `30d628572399` | UNSAT (20) | 2063385 | 237.93 | 238280922, `051f903fae05` | VERIFIED | 272.64 |
| `extra_3_7_4_n30_mc_encoder_plus_eb_XT_cube_m457_m1075_77` | (3,7,4) n=30 | `mc_encoder_plus.py` {"root": "eb", "lex": "XT"} cube [-457, -1075, 77] | this host | 127862, 271393, `62fadc6b6545` | UNSAT (20) | 2827923 | 375.11 | 352688760, `15938b1abc87` | VERIFIED | 425.32 |
| `extra_3_7_4_n30_mc_encoder_plus_eb_XT_cube_m457_m1075_m77_515` | (3,7,4) n=30 | `mc_encoder_plus.py` {"root": "eb", "lex": "XT"} cube [-457, -1075, -77, 515] | this host | 127862, 271394, `e6d48ff30aba` | UNSAT (20) | 4327158 | 594.79 | 554742490, `cb4ee8eab457` | VERIFIED | 579.93 |

**(4,6,4) at order 30, second encoder family.** `mc_encoder_plus.py` (root=eb, lex=XT, the setting of the sessions): 127,862 variables, 271,390 clauses, formula SHA-256 `dd29174ce86d`; UNSAT after 780.10 CPU seconds and 12,671,869 conflicts; proof 1,565,262,935 bytes, SHA-256 `610a88c24176`; accepted by this audit's drat-trim in 719 s (one `s VERIFIED`, formula and bytes read equal to the files). With the session's refutation by `encoder.py` this order now has both encoder families, and so has every order of n(4,6,4) >= 31. The run was made once, on the second machine, with this audit's builds; nobody has repeated it.

**(3,7,4) at order 30, second encoder family, by cubes.** The formula of `mc_encoder_plus.py` (SHA-256 `1b9d84d8e2ef`, the formula the session ran for 2,793 CPU seconds without an answer) was split on the variables 457 and 1075 (the arc from the first spine vertex to the first vertex outside the tree, and the arc from that vertex to the second spine vertex; two of the six variables of the session's partition of the primary encoder's formula, since the two encoders number the edge and arc variables alike), and the cube with both false was split again on the pair of vertices 2 and 22 (edge 77, arcs 515 and 1076). Cubes: [457, 1075]: refuted at once (1 conflict, proof 197,271 bytes, accepted); [457, -1075]: refuted at once (1 conflict, proof 197,271 bytes, accepted); [-457, 1075]: refuted, 2,063,385 conflicts, 110 CPU s, proof 238,280,922 bytes, accepted in 111 s; [-457, -1075]: stopped by this audit after 1819 CPU s without an answer (made redundant by its sub-cubes); [-457, -1075, 77]: refuted, 2,827,923 conflicts, 164 CPU s, proof 352,688,760 bytes, accepted in 173 s; [-457, -1075, -77, 515]: refuted, 4,327,158 conflicts, 264 CPU s, proof 554,742,490 bytes, accepted in 251 s; [-457, -1075, -77, -515, 1076]: refuted, 13,908,997 conflicts, 900 CPU s, proof 1,768,531,010 bytes, accepted in 745 s; [-457, -1075, -77, -515, -1076]: refuted, 20,836,534 conflicts, 1527 CPU s, proof 2,796,635,984 bytes, accepted in 1329 s. The 7 refuted cubes are a partition of the assignments of the five split variables: every assignment satisfies exactly one of them (truth table, `src/make_final_text.py`: exact); each cube formula is the base formula plus unit clauses, and each proof was accepted by this audit's drat-trim (one `s VERIFIED`, formula and bytes read equal to the files). So the formula is refuted: **order 30 of (3,7,4) now has both encoder families, and n(3,7,4) = 32 has two encoder families at every order.** The runs were made on the second machine with this audit's builds; 5 of them ([457, -1075], [457, 1075], [-457, 1075], [-457, -1075, 77], [-457, -1075, -77, 515]) were repeated on this host with the same formula and the same proof, byte for byte. Nobody outside this audit has repeated any of them.

## 5. Point 3: soundness of `mc_encoder_p2.py`

### 5.1 The file against the definition, line by line

The formula says: there is a mixed graph on vertices 0..n-1 with at most one edge or arc per pair,
exactly r edges, z out-arcs and z in-arcs at every vertex, and no cycle of length 3..g-1, for g = 5
or 6 (`:37` refuses other girths). S(u,v) is "step from u to v": an edge, or the arc u -> v.

| lines | clauses | reading |
|---|---|---|
| 39-44 | at most one of E{u,v}, A(u,v), A(v,u) | the definition; same text as `mc_encoder.py:106-112` |
| 46-52 | S(u,v) <=> E{u,v} or A(u,v) | same text as `mc_encoder.py:113-120` |
| 54-60 | exactly r edges, z out-arcs, z in-arcs; exactly r+z out-steps and in-steps | the last two follow from the first three and exclusivity (as in `mc_encoder_plus.py`); counters are `Formula.exactly` |
| 62-88 | S(u,w) and S(w,v) -> P2(u,v); A(u,w) and S(w,v) -> P2_A(u,v); S(u,w) and A(w,v) -> P2_A(u,v), for distinct u, w, v | one direction only. The new variables occur positively here and negatively everywhere else, so for a given graph the clauses can be satisfied exactly when they hold with P2 = "some two-step walk" and P2_A = "some two-step walk with an arc" |
| 94 | not S(u,v) or not P2(v,u) | a step u -> v and a walk v -> w -> u with w outside {u,v}: three distinct vertices, a 3-cycle; every 3-cycle violates it. Exact |
| 95 | not P2_A(u,v) or not P2(v,u) | a closed walk u -> w -> v -> w' -> u with an arc in its first half. If w = w', both pairs {u,w} and {w,v} carry steps in both directions, so both are edges (exclusivity), against the arc. So w and w' differ and the walk is a 4-cycle with an arc. Conversely a 4-cycle with an arc, read from the tail of an arc, violates the clause. Exact |
| 98-107 | C(u,v,w) forced by E{u,w} and E{w,v}; at most one C(u,v,.) for u < v | two common edge-neighbours are a 4-cycle of edges and conversely. Exact. The closed walk u - w - v - w - u along two edges, which line 95 must not forbid, is not forbidden here either |
| 110-117 | for g = 6: not P2(u,v) or not P2(v,w) or not S(w,u), for u < v, u < w, v != w | a closed 5-walk u -> a -> v -> b -> w -> u. Consecutive vertices of a walk differ. If two of the five coincide they are two apart on the walk, which cuts it into a closed 2-walk and a closed 3-walk, and a closed 3-walk is a 3-cycle. So without 3-cycles the five vertices are distinct: the clause forbids 5-cycles only. Conversely a 5-cycle read from its smallest vertex has v and w larger than u. Exact, given line 94 |

So for g = 5 and g = 6 the clauses of `base()` can be satisfied exactly by the (r,z)-regular
mixed graphs without cycles of length 3..g-1: nothing valid is lost (what an UNSAT answer needs)
and nothing invalid is admitted. The argument of the docstring (`:19-20`) is right, and it is
needed: section 5.4 shows that the 5-cycle clause alone also rejects graphs that have a triangle
and no 4- or 5-cycle.

### 5.2 What it inherits, what it replaces, what it shares

- **Inherited from `mc_encoder.py`** (`from mc_encoder import Formula`, `class P2Formula(Formula)`):
  the numbering of the edge, arc and step variables; the sequential counter `at_most` and
  `exactly`; the tree of Theorem 3.1 (`root_eb`); the lex-leader clauses (`lex`,
  `lex_leq_involution`, `var_order`); the writer. The first audit's argument for tree and
  symmetry breaking needs only that the base clauses describe a set of graphs closed under
  relabelling, which 5.1 gives.
- **Replaced:** the cycle clauses only. In `mc_encoder.py` they are one clause per cyclic sequence
  of 3 to g-1 vertices (`:127-135`), the one part of that encoder written straight from the
  definition. Here they are the 3n(n-1)(n-2) forcing clauses and the clauses of lines 94 to 117.
- **Shared with the primary encoder `encoder.py`:** the idea of a two-step variable and the
  closed-walk argument for 5-cycles (`src/encoder.py:507-532`, which states the same argument in
  its comment). The clause shapes differ (there P2 and three steps, here P2, P2 and one step), and
  3- and 4-cycles are listed one by one there. Both were written on the session side.
- **Shared by all three:** the tree of Theorem 3.1 of the source paper as a mathematical object,
  the solver and the checker.

### 5.3 Tests of the whole formula

Programs: `src/p2lib.py` (helpers; it subclasses the bundle's classes and only records which
section wrote each clause; the traced formula is byte-identical to the bundle's, SHA-256 equal to
the record for the four runs), `src/p2_accept.py`, `src/p2_enum.py`, `src/p2_mutation.py`,
`src/p2_cross.py`, `src/p2_girth_semantics.py`, `src/p2_core.py`.

**(a) Acceptance at real parameters** (the first audit's method: embed the forced tree into a known
graph, move the labelled copy by the formula's own generators to a lex-leader, fix every edge and
arc variable, ask the solver; the witness must list every variable and decode to the copy; several
labelled copies per graph). Graphs of girth 5 and 6 from the certificates of the first session,
and for the four entries the published construction of arXiv:2009.13709 (g copies of an r-regular
graph of girth g, arcs from each copy to the next) on the Heawood graph, the incidence graph of
PG(2,3) and a (5,5)-cage built here as the Hoffman-Singleton graph minus two Petersen subgraphs;
every graph is checked from the definition by two routines first.

| graph | parameters | order | formula: variables, clauses | tree size | lex generators | trials | accepted | moves to a lex-leader (min to max) |
|---|---|---:|---|---:|---:|---:|---:|---|
| `cayley_2_6_5_n30` | (2,6,5) | 30 | 153009, 383513 | 23 | 19 | 5 | 5 | 17 to 20 |
| `cayley_3_2_5_n40` | (3,2,5) | 40 | 369180, 925449 | 22 | 28 | 5 | 5 | 66 to 96 |
| `cayley_3_3_5_n42` | (3,3,5) | 42 | 428294, 1073570 | 24 | 30 | 5 | 5 | 78 to 116 |
| `cayley_4_2_5_n50` | (4,2,5) | 50 | 728487, 1826103 | 31 | 37 | 5 | 5 | 96 to 121 |
| `cayley_4_3_5_n60` | (4,3,5) | 60 | 1265417, 3170920 | 33 | 47 | 5 | 5 | 146 to 228 |
| `cayley_5_2_5_n66` | (5,2,5) | 66 | 1690236, 4235736 | 42 | 52 | 5 | 5 | 161 to 219 |
| `cayley_3_2_6_n48` | (3,2,6) | 48 | 642347, 1644247 | 32 | 31 | 5 | 5 | 57 to 86 |
| `cayley_3_3_6_n54` | (3,3,6) | 54 | 918341, 2350534 | 34 | 37 | 5 | 5 | 93 to 136 |
| `witness_Mzg_1_5_5_n24` | (1,5,5) | 24 | 77067, 193179 | 16 | 15 | 5 | 5 | 20 to 27 |
| `witness_Mzg_1_5_6_n30` | (1,5,6) | 30 | 152851, 391154 | 18 | 19 | 5 | 5 | 26 to 50 |
| `adg22_heawood_3_4_6_n84` | (3,4,6) | 84 | 3494951, 8942141 | 36 | 67 | 5 | 5 | 490 to 604 |
| `adg22_heawood_3_5_6_n84` | (3,5,6) | 84 | 3494951, 8942143 | 38 | 67 | 5 | 5 | 470 to 563 |
| `adg22_cage55_5_6_5_n150` | (5,6,5) | 150 | 20070864, 50232002 | 50 | 136 | 2 | 2 | 2227 to 2673 |
| `adg22_pg23_4_5_6_n156` | (4,5,6) | 156 | 22582001, 57754263 | 54 | 137 | 2 | 2 | 2517 to 2531 |

**64 of 64 accepted.** So at the parameters (r,z,g) of the four
entries the formula does not lose the known graph. The orders differ from those of the runs (84,
84, 150, 156 against 38 to 62): tree and generators depend on (r,z,g) only, the number of vertices
outside the tree is larger here. Of the 14 graphs, 2 are not isomorphic to their converse (`cayley_5_2_5_n66`, `adg22_cage55_5_6_5_n150`), 11 are, and 1 is undecided within the time limit (canonical forms of the graph and of its converse, `out/converse_check.json`); so the test contains graphs on which a reversal of arcs would show.

**(b) Model sets on small parameters.** For each parameter set all models, projected on the edge
and arc variables, of `mc_encoder.py` (reference), of `mc_encoder_p2.py` and of `encoder.py`, by
blocking clauses. The two `mc_` programs number these variables alike (checked), so their two sets
of labelled graphs must be identical, which is more than equal class counts. Every model is
checked from the definition; classes by `mc_graph.canon`.

| parameters | order | classes | classes not isomorphic to their converse | tree only: labelled graphs ref / p2, sets identical | tree + lex XT: labelled graphs ref / p2, sets identical | `encoder.py` tree only: labelled, classes | lex_max | lex_min + seq | lex_max + reversal (classes up to converse) | verdict |
|---|---:|---:|---:|---|---|---|---|---|---|---|
| (1,1,5) | 8 | 1 | 0 | 1 / 1, yes | 1 / 1, yes | 1, 1: pass | 1, 1: pass | 1, 1: pass | 1, 1: pass | all finished rows pass |
| (1,1,5) | 9 | 0 | 0 | 0 / 0, yes | 0 / 0, yes | 0, 0: pass | 0, 0: pass | 0, 0: pass | 0, 0: pass | all finished rows pass |
| (1,1,5) | 10 | 4 | 0 | 18 / 18, yes | 9 / 9, yes | 18, 4: pass | 9, 4: pass | 9, 4: pass | 7, 4: pass | all finished rows pass |
| (1,1,5) | 12 | 13 | 0 | more than 40, not compared (cap) | 103 / 103, yes | more than 40, not compared (cap) | 103, 13: pass | 103, 13: pass | 76, 13: pass | all finished rows pass |
| (1,2,5) | 10 | 1 | 0 | 1 / 1, yes | 1 / 1, yes | 1, 1: pass | 1, 1: pass | 1, 1: pass | 1, 1: pass | all finished rows pass |
| (1,2,5) | 11 | 0 | 0 | 0 / 0, yes | 0 / 0, yes | 0, 0: pass | 0, 0: pass | 0, 0: pass | 0, 0: pass | all finished rows pass |
| (1,2,5) | 12 | 1 | 0 | 1 / 1, yes | 1 / 1, yes | 1, 1: pass | 1, 1: pass | 1, 1: pass | 1, 1: pass | all finished rows pass |
| (1,3,5) | 16 | 1 | 0 | more than 40, not compared (cap) | 6 / 6, yes | more than 40, not compared (cap) | 5, 1: pass | 5, 1: pass | 4, 1: pass | all finished rows pass |
| (1,3,5) | 18 | not determined |  | more than 40, not compared (cap) | more than 400, not compared (cap) |  |  |  |  | no comparison (too many labelled graphs for the caps) |
| (1,4,5) | 18 | 1 | 0 | more than 40, not compared (cap) | 4 / 4, yes | more than 40, not compared (cap) | 6, 1: pass | 4, 1: pass | 4, 1: pass | all finished rows pass |
| (2,1,5) | 13 | 1 | 0 | 8 / 8, yes | 1 / 1, yes | 8, 1: pass | 2, 1: pass | 2, 1: pass | 2, 1: pass | all finished rows pass |
| (2,1,5) | 14 | 2 | 0 | 16 / 16, yes | 2 / 2, yes | 16, 2: pass | 4, 2: pass | 4, 2: pass | 3, 2: pass | all finished rows pass |
| (2,1,5) | 15 | 4 | 0 | more than 40, not compared (cap) | 8 / 8, yes | more than 40, not compared (cap) | 10, 4: pass | 10, 4: pass | 7, 4: pass | all finished rows pass |
| (2,2,5) | 15 | 0 | 0 | 0 / 0, yes | 0 / 0, yes | 0, 0: pass | 0, 0: pass | 0, 0: pass | 0, 0: pass | all finished rows pass |
| (2,2,5) | 16 | 0 | 0 | 0 / 0, yes | 0 / 0, yes | 0, 0: pass | 0, 0: pass | 0, 0: pass | 0, 0: pass | all finished rows pass |
| (2,2,5) | 19 | 1 | 0 | more than 40, not compared (cap) | 4 / 4, yes | more than 40, not compared (cap) | 4, 1: pass | 4, 1: pass | 4, 1: pass | all finished rows pass |
| (2,2,5) | 20 | 0 | 0 | a solver call without an answer in 300 s, not compared | 0 / 0, yes | a solver call without an answer, not compared | 0, 0: pass | 0, 0: pass | a solver call without an answer, not compared | all finished rows pass |
| (3,1,5) | 24 | not determined |  | more than 40, not compared (cap) | stopped by the time cap after 54, not compared |  |  |  |  | no comparison (too many labelled graphs for the caps) |
| (1,1,6) | 10 | 1 | 0 | 1 / 1, yes | 1 / 1, yes | 1, 1: pass | 1, 1: pass | 1, 1: pass | 1, 1: pass | all finished rows pass |
| (1,1,6) | 12 | 3 | 0 | 8 / 8, yes | 4 / 4, yes | 8, 3: pass | 4, 3: pass | 4, 3: pass | 4, 3: pass | all finished rows pass |
| (1,1,6) | 13 | 0 | 0 | 0 / 0, yes | 0 / 0, yes | 0, 0: pass | 0, 0: pass | 0, 0: pass | 0, 0: pass | all finished rows pass |
| (1,1,6) | 14 | 8 | 0 | more than 40, not compared (cap) | 41 / 41, yes | more than 40, not compared (cap) | 41, 8: pass | 41, 8: pass | 32, 8: pass | all finished rows pass |
| (1,1,6) | 16 | not determined |  | more than 40, not compared (cap) | more than 400, not compared (cap) |  |  |  |  | no comparison (too many labelled graphs for the caps) |
| (1,2,6) | 12 | 1 | 0 | 1 / 1, yes | 1 / 1, yes | 1, 1: pass | 1, 1: pass | 1, 1: pass | 1, 1: pass | all finished rows pass |
| (1,2,6) | 14 | 1 | 0 | 1 / 1, yes | 1 / 1, yes | 1, 1: pass | 1, 1: pass | 1, 1: pass | 1, 1: pass | all finished rows pass |
| (1,2,6) | 16 | 2 | 0 | more than 40, not compared (cap) | 17 / 17, yes | more than 40, not compared (cap) | 17, 2: pass | 17, 2: pass | 11, 2: pass | all finished rows pass |
| (1,3,6) | 14 | 0 | 0 | 0 / 0, yes | 0 / 0, yes | 0, 0: pass | 0, 0: pass | 0, 0: pass | 0, 0: pass | all finished rows pass |
| (1,3,6) | 20 | 1 | 0 | more than 40, not compared (cap) | 18 / 18, yes | more than 40, not compared (cap) | 14, 1: pass | 16, 1: pass | 10, 1: pass | all finished rows pass |
| (2,1,6) | 18 | 3 | 0 | more than 40, not compared (cap) | 3 / 3, yes | more than 40, not compared (cap) | 5, 3: pass | 5, 3: pass | 5, 3: pass | all finished rows pass |
| (2,1,6) | 19 | 0 | 0 | 0 / 0, yes | 0 / 0, yes | 0, 0: pass | 0, 0: pass | 0, 0: pass | 0, 0: pass | all finished rows pass |
| (2,1,6) | 20 | 3 | 0 | more than 40, not compared (cap) | 5 / 5, yes | more than 40, not compared (cap) | 8, 3: pass | 8, 3: pass | 7, 3: pass | all finished rows pass |

**31 parameter sets** were run; 28 gave a comparison (r = 1 and 2; n up to 20; girth 5 and 6), 20 of these have graphs. `mc_encoder_p2.py` against `mc_encoder.py`: 45 comparisons finished (287 labelled graphs in all), **the two sets of labelled graphs are identical in 45 of 45**; 17 comparisons were not made because there are more labelled graphs than the cap (14 of them in the tree-only setting) or a solver call ran into its limit. `encoder.py`: 100 of 100 finished rows have the reference's classes (with reversal: up to converse). Every model of every formula is a valid graph. The 14 lines of the session's `out/p2_equiv.log` are among these rows, with the same numbers of classes and models. **No class of any of these cases differs from its converse**: the small mixed cages of girth 5 and 6 found here are all isomorphic to their converses, so this comparison alone would not see an error that reverses arcs. The test of section 5.4 does: 2,924 of its 4,096 graphs on 4 vertices, and 1,148 of the 1,606 without short cycles, are not isomorphic to their converse. Without any comparison (too many labelled graphs for the caps): (1,3,5) at 18, (3,1,5) at 24, (1,1,6) at 16.

**Cross-acceptance where the full enumeration is too slow (r = 3).** `src/p2_cross.py` finds up to
40 labelled graphs of each formula, one after the other, and fixes each in the other formula.

| parameters | order | clauses: reference, p2 | labelled graphs of `mc_encoder.py` found | valid | accepted by `mc_encoder_p2.py` | labelled graphs of `mc_encoder_p2.py` found | valid | accepted by `mc_encoder.py` | enumerations complete | verdict |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---|
| (3,1,5) | 24 | 150,875, 193,375 | 40 (sample) | 40 | 40 | 40 (sample) | 40 | 40 | no | pass |
| (3,1,6) | 30 | 3,755,988, 392,274 | 3 (all there are) | 3 | 3 | 3 (all there are) | 3 | 3 | yes, and the two sets are identical | pass |
| (2,2,6) | 27 | 2,165,380, 281,806 | 1 (then a solver call reached its 600 s limit) | 1 | 1 | 0 (then a solver call reached its 600 s limit) | 0 | 0 | no | pass as far as it goes: one direction has no graph to test |

In 3 of 3 parameter sets nothing fails: every labelled graph found for one formula is a valid graph and is accepted by the other (87 of 87). The full comparison of (3,1,5) at 24 on this host was stopped by its time cap after 54 labelled graphs of the reference (about 17 s each). (3,1,6) at 30 is a complete comparison at r = 3 and girth 6, the regime of (3,4,6) and (3,5,6): three labelled graphs on each side, the same three. (3,1,5) at 24 is a sample of 40 in each direction. (2,2,6) at 27 says little: one labelled graph of the reference was found and accepted before a solver call reached its limit, and no model of the other formula was found in 600 s. A fourth case, (3,1,5) at 26, was stopped at the cut-off of this audit without a result.

**(c) Mutation: can these tests fail?** Mutants are made from the clauses the unchanged encoder
wrote, by removing one group or adding clauses (`src/p2_mutation.py`).

| mutant | parameters, order | setting | labelled graphs: reference | mutant | models of the mutant that are not valid graphs | sets identical | detected |
|---|---|---|---:|---:|---:|---|---|
| `drop_c3` | (1,1,5) at 10 | root=eb lex=- | 18 | 58 | 40 | no | **yes** |
| `drop_c3` | (1,1,5) at 10 | root=eb lex=XT | 9 | 29 | 20 | no | **yes** |
| `drop_c3` | (2,1,5) at 14 | root=eb lex=- | 16 | 600 (stopped at the limit) | 598 | no | **yes** |
| `drop_c3` | (2,1,5) at 14 | root=eb lex=XT | 2 | 600 (stopped at the limit) | 599 | no | **yes** |
| `drop_c4arc` | (1,1,5) at 10 | root=eb lex=- | 18 | 150 | 132 | no | **yes** |
| `drop_c4arc` | (1,1,5) at 10 | root=eb lex=XT | 9 | 75 | 66 | no | **yes** |
| `drop_c4arc` | (2,1,5) at 14 | root=eb lex=- | 16 | 600 (stopped at the limit) | 599 | no | **yes** |
| `drop_c4arc` | (2,1,5) at 14 | root=eb lex=XT | 2 | 600 (stopped at the limit) | 600 | no | **yes** |
| `drop_c4edge` | (1,1,5) at 10 | root=eb lex=- | 18 | 18 | 0 | yes | no |
| `drop_c4edge` | (1,1,5) at 10 | root=eb lex=XT | 9 | 9 | 0 | yes | no |
| `drop_c4edge` | (2,1,5) at 14 | root=eb lex=- | 16 | 16 | 0 | yes | no |
| `drop_c4edge` | (2,1,5) at 14 | root=eb lex=XT | 2 | 2 | 0 | yes | no |
| `add_p2sym` | (1,1,5) at 10 | root=eb lex=- | 18 | 18 | 0 | yes | no |
| `add_p2sym` | (1,1,5) at 10 | root=eb lex=XT | 9 | 9 | 0 | yes | no |
| `add_p2sym` | (2,1,5) at 14 | root=eb lex=- | 16 | 0 | 0 | no | **yes** |
| `add_p2sym` | (2,1,5) at 14 | root=eb lex=XT | 2 | 0 | 0 | no | **yes** |
| `amo_steps` | (1,1,5) at 10 | root=eb lex=- | 18 | 4 | 0 | no | **yes** |
| `amo_steps` | (1,1,5) at 10 | root=eb lex=XT | 9 | 2 | 0 | no | **yes** |
| `amo_steps` | (2,1,5) at 14 | root=eb lex=- | 16 | 0 | 0 | no | **yes** |
| `amo_steps` | (2,1,5) at 14 | root=eb lex=XT | 2 | 0 | 0 | no | **yes** |
| `drop_c3` | (1,1,6) at 14 | root=eb lex=XT | 41 | 41 | 0 | yes | no |
| `drop_c3` | (2,1,6) at 18 | root=eb lex=- | 40 | 40 | 0 | yes | no |
| `drop_c3` | (2,1,6) at 18 | root=eb lex=XT | 3 | 3 | 0 | yes | no |
| `drop_c4arc` | (2,1,6) at 18 | root=eb lex=- | 40 | 90 (stopped at the limit) | 90 | no | **yes** |
| `drop_c4arc` | (2,1,6) at 18 | root=eb lex=XT | 3 | 300 (stopped at the limit) | 300 | no | **yes** |
| `drop_c4arc` | (1,2,6) at 12 | root=eb lex=- | 1 | 60 (stopped at the limit) | 59 | no | **yes** |
| `drop_c4arc` | (1,2,6) at 12 | root=eb lex=XT | 1 | 300 (stopped at the limit) | 299 | no | **yes** |
| `drop_c4arc` | (1,1,6) at 12 | root=eb lex=- | 8 | 60 (stopped at the limit) | 55 | no | **yes** |
| `drop_c4arc` | (1,1,6) at 12 | root=eb lex=XT | 4 | 108 | 104 | no | **yes** |
| `drop_c5` | (2,1,6) at 18 | root=eb lex=- | 40 | 90 (stopped at the limit) | 90 | no | **yes** |
| `drop_c5` | (2,1,6) at 18 | root=eb lex=XT | 3 | 300 (stopped at the limit) | 298 | no | **yes** |
| `drop_c5` | (1,2,6) at 12 | root=eb lex=- | 1 | 1 | 0 | yes | no |
| `drop_c5` | (1,2,6) at 12 | root=eb lex=XT | 1 | 1 | 0 | yes | no |
| `drop_c5` | (1,1,6) at 12 | root=eb lex=- | 8 | 60 (stopped at the limit) | 55 | no | **yes** |
| `drop_c5` | (1,1,6) at 12 | root=eb lex=XT | 4 | 76 | 72 | no | **yes** |
| `add_p2sym` | (2,1,6) at 18 | root=eb lex=- | 40 | 0 | 0 | no | **yes** |
| `add_p2sym` | (2,1,6) at 18 | root=eb lex=XT | 3 | 0 | 0 | no | **yes** |
| `add_p2sym` | (1,2,6) at 12 | root=eb lex=- | 1 | 1 | 0 | yes | no |
| `add_p2sym` | (1,2,6) at 12 | root=eb lex=XT | 1 | 1 | 0 | yes | no |
| `add_p2sym` | (1,1,6) at 12 | root=eb lex=- | 8 | 8 | 0 | yes | no |
| `add_p2sym` | (1,1,6) at 12 | root=eb lex=XT | 4 | 4 | 0 | yes | no |
| `amo_steps` | (2,1,6) at 18 | root=eb lex=- | 40 | 0 | 0 | no | **yes** |
| `amo_steps` | (2,1,6) at 18 | root=eb lex=XT | 3 | 0 | 0 | no | **yes** |
| `amo_steps` | (1,2,6) at 12 | root=eb lex=- | 1 | 0 | 0 | no | **yes** |
| `amo_steps` | (1,2,6) at 12 | root=eb lex=XT | 1 | 0 | 0 | no | **yes** |
| `amo_steps` | (1,1,6) at 12 | root=eb lex=- | 8 | 0 | 0 | no | **yes** |
| `amo_steps` | (1,1,6) at 12 | root=eb lex=XT | 4 | 0 | 0 | no | **yes** |
| `drop_c4edge` | (2,1,6) at 18 | root=eb lex=- | 40 | 40 | 0 | yes | no |
| `drop_c4edge` | (2,1,6) at 18 | root=eb lex=XT | 3 | 3 | 0 | yes | no |
| `drop_c4edge` | (1,2,6) at 12 | root=eb lex=- | 1 | 1 | 0 | yes | no |
| `drop_c4edge` | (1,2,6) at 12 | root=eb lex=XT | 1 | 1 | 0 | yes | no |
| `drop_c4edge` | (1,1,6) at 12 | root=eb lex=- | 8 | 8 | 0 | yes | no |
| `drop_c4edge` | (1,1,6) at 12 | root=eb lex=XT | 4 | 4 | 0 | yes | no |

By the model-set comparison: `drop_c3`: detected on (1,1,5) at 10, (2,1,5) at 14; not detected on (1,1,6) at 14, (2,1,6) at 18; `drop_c4arc`: detected on (1,1,5) at 10, (1,1,6) at 12, (1,2,6) at 12, (2,1,5) at 14, (2,1,6) at 18; `drop_c4edge`: detected on no case; not detected on (1,1,5) at 10, (1,1,6) at 12, (1,2,6) at 12, (2,1,5) at 14, (2,1,6) at 18; `add_p2sym`: detected on (2,1,5) at 14, (2,1,6) at 18; not detected on (1,1,5) at 10, (1,1,6) at 12, (1,2,6) at 12; `amo_steps`: detected on (1,1,5) at 10, (1,1,6) at 12, (1,2,6) at 12, (2,1,5) at 14, (2,1,6) at 18; `drop_c5`: detected on (1,1,6) at 12, (2,1,6) at 18; not detected on (1,2,6) at 12. What the comparison cannot see is as instructive. `drop_c4edge` changes nothing on these cases: a 4-cycle of edges needs r >= 2, and where r = 2 the mutant has exactly the labelled graphs of the reference. `drop_c3` changes nothing at girth 6: when every vertex has an edge, a triangle and an edge at its smallest vertex make a closed 5-walk that one of the 5-cycle clauses forbids, so the 5-cycle clauses alone already exclude every triangle. Both mutants are caught by the test of section 5.4 (at girth 5, on the graphs with at most five used pairs on 5 vertices: 195 and 26,430 graphs with a short cycle accepted). By the acceptance test, mutant `add_p2sym`: 4 of 6 tests rejected ((2,6,5) at 30, (3,2,6) at 48); accepted where every vertex has one edge only, where the added clause cannot bite ((1,5,6) at 30). So each of the three kinds of test can fail, and the cases with r >= 2 are the ones that carry the comparison.

### 5.4 The girth clauses against the definition, on arbitrary mixed graphs

`src/p2_girth_semantics.py` takes the clauses the encoder writes for n vertices without tree and
without the degree counters, fixes all edge and arc variables to a labelled mixed graph (regular
or not) and decides the rest by unit propagation on the encoder's own clause list (every remaining
clause is Horn, checked; 3,600 verdicts were compared with kissat, 0
disagreements). The expected verdict comes from a brute-force search for cycles of length 3..g-1.

| girth | graph set | graphs | without a cycle shorter than g | mismatches of the real formula | mismatches of the four weakened mutants | weakened mutants: graphs with a short cycle accepted (c3, c4arc, c4edge, c5) | strengthened mutants: graphs without short cycle rejected (p2sym, amo_steps) | compared with kissat (disagreements) |
|---:|---|---:|---:|---:|---:|---|---|---|
| 5 | n=4, all 4096 labelled graphs | 4096 | 1606 | 0 | 0 | 1296, 90, 3, 0 | 196, 354 | 300 (0) |
| 5 | n=5, all graphs with at most 5 used pairs | 81922 | 46657 | 0 | 0 | 26430, 5850, 195, 0 | 10817, 7200 | 300 (0) |
| 5 | n=5, all 2916 graphs that are one 5-cycle with each pair an edge or an arc | 2916 | 2916 | 0 | 0 | 0, 0, 0, 0 | 1092, 0 | 300 (0) |
| 5 | n=5, random, 6 to 10 used pairs | 40000 | 1341 | 0 | 0 | 4422, 673, 42, 0 | 441, 1022 | 300 (0) |
| 5 | n=6, random, 4 to 9 used pairs | 40000 | 13380 | 0 | 0 | 9208, 2489, 263, 0 | 7108, 1991 | 300 (0) |
| 5 | n=7, random, 5 to 10 used pairs | 20000 | 6329 | 0 | 0 | 4871, 1633, 170, 0 | 3960, 1146 | 300 (0) |
| 6 | n=4, all 4096 labelled graphs | 4096 | 1606 | 0 | 0 | 533, 90, 3, 0 | 196, 354 | 300 (0) |
| 6 | n=5, all graphs with at most 5 used pairs | 81922 | 45901 | 0 | 0 | 9013, 5850, 195, 756 | 10325, 7200 | 300 (0) |
| 6 | n=5, all 2916 graphs that are one 5-cycle with each pair an edge or an arc | 2916 | 2160 | 0 | 0 | 0, 0, 0, 756 | 600, 0 | 300 (0) |
| 6 | n=5, random, 6 to 10 used pairs | 40000 | 1424 | 0 | 0 | 779, 410, 44, 0 | 463, 1093 | 300 (0) |
| 6 | n=6, random, 4 to 9 used pairs | 40000 | 12943 | 0 | 0 | 1452, 2123, 231, 372 | 6700, 1919 | 300 (0) |
| 6 | n=7, random, 5 to 10 used pairs | 20000 | 5823 | 0 | 0 | 656, 1365, 132, 318 | 3549, 1029 | 300 (0) |

- **The real formula agrees with the definition on every graph: 0 mismatches**
  on 188,934 labelled graphs per girth, among them all 4096 graphs on 4 vertices, all
  81,922 graphs on 5 vertices with at most five used pairs, and all 2916 ways to make one 5-cycle
  of edges and arcs on 5 labelled vertices. 72,229 (g = 5) and 69,857 (g = 6) of
  the graphs have no short cycle and all of these are accepted: nothing valid is lost.
- Each weakened mutant accepts graphs with a short cycle of exactly the kind whose clauses were
  removed, and no other (0 mismatches against the expected verdicts); each strengthened mutant
  rejects graphs without short cycles. So the test can fail in both directions.
- With the 3-cycle clauses removed at g = 6, the formula rejects 32,167 graphs
  that have a triangle and neither a 4-cycle nor a 5-cycle: the 5-cycle clause forbids closed
  5-walks, and it is the 3-cycle clause that makes this the same as forbidding 5-cycles.

### 5.5 What the four refutations of claim D use

| run | tree size, vertices beyond the tree | conflicts | clauses in the formula | clauses in the checked core | tree | lex | excl | stepdef | deg | p2_force | p2a_force | c3 | c4arc | c4edge_def | c4edge_amo | c5 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `h4_3_4_6_n38_p2` (3,4,6) n=38 | 36, 2 | 29 | 807616 | 1115 | 35 of 35 | 30 of 18492 | 18 of 2109 | 155 of 4218 | 476 of 512810 | 143 of 50616 | 21 of 101232 | 12 of 1406 | 12 of 1406 | 11 of 25308 | 168 of 73112 | 34 of 16872 |
| `h4_3_5_6_n40_p2` (3,5,6) n=40 | 38, 2 | 46 | 944329 | 1491 | 37 of 37 | 20 of 20912 | 14 of 2340 | 171 of 4680 | 686 of 600200 | 301 of 59280 | 40 of 118560 | 15 of 1560 | 28 of 1560 | 6 of 29640 | 102 of 85800 | 71 of 19760 |
| `h4_5_6_5_n52_p2` (5,6,5) n=52 | 50, 2 | 48 | 2061131 | 557 | 47 of 49 | 42 of 47408 | 24 of 3978 | 102 of 7956 | 145 of 1338740 | 91 of 132600 | 61 of 265200 | 12 of 2652 | 33 of 2652 | 0 of 66300 | 0 of 193596 | 0 of 0 |
| `h4_4_5_6_n55_p2` (4,5,6) n=55 | 54, 1 | 14 | 2491810 | 529 | 53 of 53 | 30 of 50472 | 19 of 4455 | 89 of 8910 | 154 of 1588400 | 123 of 157410 | 24 of 314820 | 9 of 2970 | 8 of 2970 | 0 of 78705 | 0 of 230175 | 20 of 52470 |

(The checked proof was written again here and its core printed by drat-trim; every core clause was
matched with the section of the encoder that wrote it.) The refutations are short counting
arguments about one or two vertices outside the tree. They use a few dozen of the new girth
clauses each; the runs of (5,6,5) and (4,5,6) use none of the clauses against 4-cycles of edges.

### 5.6 Verdict on `mc_encoder_p2.py`

- **Sound for g = 5 and 6:** yes, by reading (5.1) and by tests (a), (b) and 5.4. No defect found.
- **May its refutations be quoted as "a third, separately written encoder"?** No. It is the second
  encoder with its cycle clauses rewritten. Tree, symmetry breaking, counters and variables are
  the second encoder's own code, so an error there would be common to both; and at girth 6 its
  5-cycle clause shares its idea with the primary encoder.
- **May they count as the second encoder family at an order?** Yes, with this sentence: "refuted by
  `encoder.py` and by `mc_encoder_p2.py`, a variant of the second encoder whose girth clauses use
  two-step variables; the variant was checked against the definition in the audit of
  `session_3`". For the entries (3,4,6), (3,5,6), (5,6,5), (4,5,6) this is the only second
  formula there is, because `mc_encoder_plus.py` is too large at these orders.
- **For the 16 remaining orders of the running session:** their refutations by this file count on
  the same terms, once records, formulas and proofs are checked as in sections 3 and 4. They are
  larger runs than the four here and will use many more girth clauses; that makes the acceptance
  test at their parameters ((a), all passed) the relevant evidence, not the four runs of claim D.
- **Limits of this verdict:** the full model-set comparison reaches r <= 2 and n <=
  20; for r = 3 there are the cross-acceptance cases only, and for r = 4 and 5 the
  acceptance tests only; acceptance uses the published graphs, which have more vertices than the
  orders of the runs; no proof assistant was used. The inherited part rests on the first audit.

## 6. Point 4: bookkeeping (PASS)

Program: `src/coverage.py` (output `out/coverage.md`, one table per triple with every order, and
`out/coverage.json`). "Best lower bound in print" is the larger of the printed entry and Theorem
6.3, raised to the next even order when r is odd. B1, A1: session 1 and first audit; B2: session 2;
R2: the second audit's extra run; B3, A3: this session; A3p: `mc_encoder_p2.py`, this session;
X3: extra run of this audit.

| triple | printed entry | Theorem 6.3 | best lower bound in print | claimed | orders that need a refutation | family B | family A |
|---|---:|---|---:|---|---|---|---|
| (5,8,4) | 32+ | n >= 33 | 34 | = 40 | 34, 36, 38 | 34, 36: B1; 38: B2, second option set R2 | 34, 36: A1; **38: A3** |
| (6,7,4) | 31+ | n >= 34 | 34 | = 40 | 34 to 39 | 34 to 38: B1; 39: B2 | 34 to 38: A1; **39: none** (0 of 16 cubes) |
| (1,5,6) | 24+ | girth 6 | 24 | = 30 | 24, 26, 28 | 24, 26: B1; 28: B2 | 24, 26: A1; **28: none** (7 of 16 cubes) |
| (1,3,8) | 24+ | girth 8 | 24 | = 28 | 24, 26 | 24: B1; 26: B2 | 24: A1; **26: none** (17 of 22 cubes) |
| (3,7,4) | 26+ | n >= 25 | 26 | = 32 | 26, 28, 30 | 26, 28: B1; 30: B3, 16 cubes, one option set | 26, 28: A1; 30: **X3: `mc_encoder_plus.py`, extra runs of this audit, a partition into 7 cubes** |
| (4,6,4) | 25+ | n >= 26 | 26 | >= 31 | 26 to 30 | 26 to 29: B1; 30: B3, one option set | 26 to 29: A1; 30: **X3: `mc_encoder_plus.py`, extra run of this audit** |
| (5,7,4) | 30+ | n >= 31 | 32 | >= 36 | 32, 34 | B1 | A1; order 36 itself: not refuted (18 of 19 cubes, family B) |
| (3,4,6) | 38+ | girth 6 | 38 | >= 46 | 38, 40, 42, 44 | B1 | **38: A3p**; 40, 42, 44: none |
| (3,5,6) | 40+ | girth 6 | 40 | >= 48 | 40, 42, 44, 46 | B1 | **40: A3p**; 42, 44, 46: none |
| (5,6,5) | 52+ | girth 5 | 52 | >= 64 | 52, 54, ..., 62 | B1 | **52: A3p**; 54 to 62: none |
| (4,5,6) | 55+ | girth 6 | 55 | >= 61 | 55 to 60 | B1 | **55: A3p**; 56 to 60: none |

- **No order is missing.** Odd orders are excluded for odd r. Every other order of the table has
  its own refutation on file. Nothing uses "a graph on n vertices gives one on n+1".
- **The question of the brief.** After this session, of n(5,8,4), n(6,7,4), n(1,5,6), n(1,3,8):
  **only n(5,8,4) = 40 has two encoder families at every order** (34, 36, 38; also 32, which
  Theorem 6.3 makes unnecessary). n(6,7,4) = 40, n(1,5,6) = 30 and n(1,3,8) = 28 still have family
  B alone at their last order (39, 28, 26), with one option set.
- **(3,7,4) and (4,6,4)**, in the bundle: one option set of family B at order 30, which is less
  than the first session gave its last orders (two option sets). With the extra runs of this audit (section 4) both orders now also have family A, so n(3,7,4) = 32 and n(4,6,4) >= 31 have two encoder families at every order.
- **Below the printed entry** the bound is the source paper's. The authors' online table (unchanged,
  section 8) has for (3,7,4) finished searches at 22 and 24 and an unfinished one at 26, and for
  (4,6,4) finished searches at 22, 23, 24 and an unfinished one at 25.

## 7. Point 5: upper bounds (PASS)

Program: `src/check_upper_bounds.py`; output `out/upper_bounds.md`, `.json`; graphs built here in
`out/ub_graphs/`. Four routines per graph: `mc_graph.check` (first audit), `p2lib.own_check`
(written for this audit: degrees by counting, girth by breadth-first search from every step) and
the bundle's `verifier.py` and `verify_witness_bruteforce.py`.

- **The 32-vertex graph of (3,7,4)**, `../table-entries/certs/cayley_3_7_4_n32.json` (SHA-256
  `bc91147b14b6...`, as in that bundle's manifest): the circulant on Z_32 with edge jumps 7, 16, 25
  and arc jumps 3, 5, 12, 19, 21, 28, 30; the file equals the graph rebuilt from these jumps;
  48 edges, 224 arcs; (3,7)-regular of girth 4 by all four routines.
- **Which published statement gives 32 at exactly r = 3, z = 7, g = 4?** Section 2 of Jajcayová,
  Jajcay, Kiss and Porupsánszki (Ann. Comb. 30 (2026) 797-815), the paragraph before Corollary
  2.2: an (r,g)-graph of order m >= z in place of every vertex of a directed g-cycle, all arcs
  between consecutive copies, minus m - z perfect matchings, "is clearly an (r,z;g)-graph of
  order" m·g. With the cube (cubic, girth 4, m = 8 >= 7): order 32. Built here with the cube and
  with the Möbius ladder on 8 vertices; both pass the four routines. Not Corollary 2.2 (it needs
  an (r,g)-graph of order z = 7, and no cubic graph has 7 vertices). Not arXiv:2009.13709 (its
  statement needs z <= n(3,0,4) = 6). Not Theorem 2.2 of the source paper (2r + 4z = 34). The
  certificate is a different graph from the published construction (its arc jumps are not all
  1 mod 4); it proves the same bound.
- **(4,6,4) on 32**, the upper bound next to claim C: Theorem 2.2 of the source paper (explicit
  rule, 2r + 4z = 32) and the construction of arXiv:2009.13709 with K_{4,4} (z = 6 <= 8): both
  built and verified.
- **Do the formulas keep these graphs at the claimed orders?** `encoder.py`, by the first audit's
  `accept_hc.py` unchanged: 24 of 24 accepted (three graphs
  of (3,7,4) at 32, two of (4,6,4) at 32, (5,8,4) at 40; four option sets each, among them set A).
  `mc_encoder_plus.py`, by `src/p2_accept.py --which plus`: 18 of
  18 ((3,7,4) at 32, (4,6,4) at 32, (5,8,4) at 40, (6,7,4) at 40). A necessary condition for soundness at these
  parameters; not a second encoder.
- **The five files of this bundle's `certs/`** against `../followup/certs/`:

| file | four routines | byte-identical to the earlier file | same graph as the earlier file | same graph as the one the second audit built |
|---|---|---|---|---|
| `cayley_2_7_4_n28.json` (earlier: `../table-entries/certs/`) | pass | yes (`533b68de920f`) | yes | yes |
| `witness_adg3_5_8_4_n40.json` | pass | no (`b7ec2a284ed4` here, `5c3f73a39fac` there) | yes | yes |
| `witness_jj25_6_7_4_n40.json` | pass | no (`3da1cc1b53dd`, `42b48b042299`) | yes | yes: the graph of the rule in the proof of Theorem 2.2 of the source paper (not the graph built along an Eulerian trail) |
| `witness_Mzg_1_5_6_n30.json` | pass | no (`5576aa8e77a5`, `17eb0d7f3721`) | yes | yes |
| `witness_Mzg_1_3_8_n28.json` | pass | no (`ffd19c5b81c5`, `10c38bc5ff5c`) | yes | yes |

  The earlier bundle has a fifth witness, `witness_jj25_11_6_4_n46.json`, that this bundle does
  not copy (no claim of this session uses it).

## 8. Point 6: prior art

Search record: `prior_art/searches_2026-12-01.txt`. Run 2026-12-01, 11:05 to 11:15 UTC.

**In print, read at the statements.**

- *Source paper*, https://arxiv.org/abs/2610.14110 . Table 4: (3,7,4) `26+` (excess 4),
  (4,6,4) `25+` (excess 3), (5,8,4) `32+`; none in boldface, so lower bounds only.
  - **Theorem 6.3 at r = 3, z = 7:** r <= 2z - 2 = 12, so the theorem gives n(3,7,4) >= 3r + 2z + 2
    = 25, hence 26 because r is odd. It gives the value 2r + 4z only for r >= 2z - 2, which fails
    here. **So 32 is not a value the source paper gives by a theorem.** Its own upper bounds at
    these parameters are 2r + 4z = 34 (Theorem 2.2); its literature table lists arXiv:2009.13709
    only in the form z <= n(r,0,g) and does not list the construction of the Ann. Comb. paper.
    So n(3,7,4) = 32 is below every bound the source paper states.
  - At r = 4, z = 6: n(4,6,4) >= 26 (Theorem 6.3) and <= 32 (Theorem 2.2).
  - The paper has two conjectures (Behzad-Chartrand-Wall for r = 0, and n(1,z,g) = N(z,g)); neither
    concerns these triples.
- *Authors' online table* (`table.csv`, "Version 11. September 1, 2026", SHA-256 `75c42891...768f`,
  unchanged since the first audit): (3,7,4) exhausted at 22 and 24, unfinished at 26;
  (4,6,4) exhausted at 22, 23, 24, unfinished at 25; (5,8,4) exhausted at 28, 30, unfinished at 32.
  No graph and no bound beyond the printed entries.
- *Exoo, "On mixed cages"*, https://arxiv.org/abs/2207.05904 : theorems for r <= 2 and for z = 1,
  one table of ten rows (read by the earlier audits); none of the three triples occurs.
- *arXiv:2009.13709* (Discrete Math. 345 (2022) 112792): upper bounds only; gives 40 for (5,8,4)
  and 32 for (4,6,4), nothing for (3,7,4).
- *Jajcayová and Jajcay*, Art Discrete Appl. Math. 8 (2025) #P3.03, Theorem 3.3:
  n(r,z;4) <= 2(r + 2z), which is 34, 32 and 42 for the three triples.
- *Jajcayová, Jajcay, Kiss, Porupsánszki*, Ann. Comb. 30 (2026) 797-815: Section 2 as above;
  upper bounds only in what was read (sections 2 and 3 to Theorem 3.1).

**Outside the journals.** Zenodo API, 24 queries: every quoted phrase ("mixed cage", "mixed cages",
"totally regular mixed", the arXiv number, ...) returns 0 records; the parameter strings
"n(3,7,4)", "n(4,6,4)", "n(5,8,4)" are split into numbers and return 9, 7 and 3 unrelated records,
all read by title; a control query returns what it should. arXiv API, 7 queries: the nine known
items, nothing after the source paper (2026-10-09). OpenAlex: the source paper has no citing work;
a search for "mixed cage" girth returns 20 works, among them one not named by the earlier audits,
"Constructions of Small Regular Mixed Graphs with Girth 5 and 6" (Procedia Computer Science, 2025,
doi:10.1016/j.procs.2025.10.298), which by its title concerns upper bounds at girth 5 and 6 and was
not read. aiXiv, 12 queries, 228 distinct items read by title, 13 mention girth or cages, none
mixed graphs with arcs. GitHub, 6 repository and 9 code queries: besides the lab's own
repositories, three outside repositories mention mixed cages and were read: a Lean library that
formalises the definition of n(r,z,g), the case g = 3 and the upper bound for r = 1 from the source
paper; a list of open record tables that names the mixed-cage table without any value; and a
results ledger in which the words occur separately. None states a value or bound for the three
triples.

**Verdict per statement.**

| statement | found in print or online? |
|---|---|
| n(3,7,4) = 32 | no. In print: 26 <= n <= 32 (lower: the source paper's table; upper: Ann. Comb. paper, Section 2; the source paper itself states only <= 34) |
| n(4,6,4) >= 31 | no. In print: 26 <= n <= 32 |
| n(5,8,4) = 40 | no, nothing new since the second audit. In print: 34 <= n <= 40 |

## 9. Point 7: wording: passages that claim more than the evidence

| # | where | sentence | corrected sentence |
|---|---|---|---|
| 1 | R:7, RR:9 | "An order is stated as **reproduced by a separately written encoder** only where the audit encoder family (`mc_encoder_plus.py`, `mc_encoder_walk.py`, or `mc_encoder_p2.py`) finished that order with a verified DRAT proof." | "... only where `mc_encoder_plus.py` or `mc_encoder_walk.py`, the encoders written by the first two audits, finished that order with a verified DRAT proof. `mc_encoder_p2.py` is a variant of that encoder written in a session: it inherits variables, counters, tree and symmetry breaking and replaces the cycle clauses; an order it refutes is stated as 'refuted by the second encoder family in the variant `mc_encoder_p2.py`'. All encoders fix the tree of Theorem 3.1 of the source paper and break its automorphisms, and all share the solver and the proof checker." |
| 2 | R:26 | "H4 (scalable second encoder `mc_encoder_p2.py`) — COMPLETE (equivalence 14/14 PASS + 4/4 smallest orders UNSAT VERIFIED)" | "H4 (`mc_encoder_p2.py`, a variant of the second encoder with O(n^3) girth clauses): on 14 small cases it has the classes of `mc_encoder.py`; it refuted the first order of four entries. Not audited in this session." |
| 3 | R:27, RR:76, RR:78, RR:80 | "Equivalence comparison ... passed 14/14 ...", "Equivalence Verification", "agreed ... on all 14/14" | "Comparison on 14 small parameter sets (r <= 2, n <= 18, tree and lex-leader on; 5 of the 14 have no graph): the same isomorphism classes and the same numbers of models as `mc_encoder.py`. This is agreement on these cases, not a proof of equivalence." |
| 4 | R:28-32, RR:102 | "All four smallest orders of the four large entries were reproduced UNSAT with verified DRAT proofs by `mc_encoder_p2.py`" | add: "These orders are 2, 2, 2 and 1 above the size of the forced tree; the solver needs 29, 46, 48 and 14 conflicts. The runs show that the first order of each entry is refuted by a second formula; they are not a test of the new encoder." |
| 5 | R:3 | "Status: **COMPLETE**" | "Status: **CLOSED** (H0 complete; H1: one of four orders decided; H2: two of five orders decided, both with one encoder family; H3 not run; H4: see the audit)" |
| 6 | R:9 | "64 runs finished UNSAT ... (`9,471,803,056` bytes; `64873.30 s` total solver time, `17471.90 s` total `drat-trim` verification time)" | "... (9,471,803,056 bytes; 11,100.61 s of solver time and 17,471.90 s of proof checking); the 25 runs without an answer took another 53,772.69 s. Time limits are wall-clock seconds on a loaded machine." |
| 7 | R:13, RR:37 | "All five explicit graphs were constructed from the published constructions" / "generated from their published constructions" | "Four graphs are the published constructions at the exact parameters. The fifth, for (2,7,4), is the lab's 28-vertex graph (the product construction with a 7-cycle, whose girth is not 4; the best bound found in print is 32)." |
| 8 | R:16, RR:51-52 | "`n(5,8,4) = 40` now has both encoder families covering every admissible order" | keep, and add once: "Both families fix the tree of Theorem 3.1 of the source paper and break its automorphisms, and they share the solver and the proof checker; orders below 32 rest on the source paper's searches. The run of the second encoder at order 38 was made once, on one machine." (After this audit: "and was reproduced with the same proof by the referee.") |
| 9 | R:23 | "after sub-splitting cube `7`, `18/19` refined cubes UNSAT verified, leaving only sub-cube `c07_s0` unresolved at session end" | "18 of the 19 cubes of the refined partition are refuted; the cube `c07_s0` has no answer after 900 s. The order 36 of (5,7,4) is undecided." |
| 10 | RR:51-58 | the list "1. `n(5,8,4) = 40` — BOTH ENCODER FAMILIES ...", "2. `n(6,7,4) = 40` — STILL SINGLE-FAMILY AT `n = 39`", "3. ...", "4. `n(1,3,8) = 28` — STILL SINGLE-FAMILY AT `n = 26` (17/22 REFINED CUBES VERIFIED)" | two lists. First: "n(5,8,4) = 40: both encoder families at every order." Second, under "second encoder: no answer at the last order": "(6,7,4) at 39; (1,5,6) at 28; (1,3,8) at 26", each with its runs; the values of these three stay as the second audit worded them. No cube count in a heading. |
| 11 | R:21 | "this determines **`n(3,7,4) = 32`** on the bundle encoder family" | "With one encoder family at the last order: n(3,7,4) = 32. Order 30 is refuted by `encoder.py` with one option set, through a partition into 16 cubes of which four need search; the second encoder ran 2,793 CPU seconds without an answer." |
| 12 | RR:64-65 | "### 4.1 Verified H2 Completions ... this determines `n(3,7,4) = 32` on the bundle encoder family" | as item 11; heading "4.1 Two orders refuted by one encoder family" |
| 13 | R:21, RR:65 | "(order 32, matching Jajcayova-Jajcay-Kiss-Porupsanszki, Ann. Comb. 30 (2026) 797-815, Sec. 2)" | "(order 32; the bound 32 is published: Section 2 of ..., the construction before Corollary 2.2 with a cubic graph of girth 4 on 8 vertices; the certificate is another graph of the same order)" |
| 14 | R:22, RR:66-67 | "Raises the lower bound to **`n(4,6,4) >= 31`** on the bundle encoder family" | "n(4,6,4) >= 31 with one encoder family at order 30 (one option set); with both families n(4,6,4) >= 30." |
| 15 | R:38, RR:41 | "arXiv:2009.13709 (order 8r for z <= 2r)" | "arXiv:2009.13709, upper-bound theorem (Theorem 11 in the arXiv numbering): n(r,z,g) <= g·n(r,0,g) for 1 <= z <= n(r,0,g); here 4·10 = 40" |
| 16 | RR:49 | "Each of the four last orders was run ... spawning a ... partition beside the standalone run at 90 minutes" | "... for the three orders whose standalone run was still going after 90 minutes" ; and add to RR section 1 or R: "The driver was started three times (04:40, 07:44 and 10:03 UTC) with a changed script and queue; the versions used before 07:44 UTC are [added as ... / not kept]." |

Items 11, 12 and 14 are the sentences that the bundle's own evidence supports. With the extra runs of this audit (section 4) a revision may use the sentences of section 10 instead, naming the audit as the source of the second encoder's refutation of order 30 of (3,7,4) and of (4,6,4).

Not found: "first", "record" or "new" for a published bound; "independent" for the same program;
a claim resting on a run without an answer. The qualifier "computer-assisted, with DRAT proofs
checked by drat-trim, dependent on the encoder" is in both reports (R:7, RR:9).

## 10. Point 8: what can be said publicly after this session

"Two encoders" means two separately written programs that turn "there is an (r,z,g)-graph on n
vertices" into a formula. They are not independent in every respect: both fix the tree of Theorem
3.1 of the source paper and break its automorphisms, both formulas go to the same solver, and all
proofs go to the same checker. A public text should say this once.

**n(5,8,4) = 40.**
"n(5,8,4) = 40. The 40-vertex graph is the published construction of Araujo-Pardo, De la Cruz and
González-Moreno (four copies of K_{5,5} with eight of the ten arc matchings between consecutive
copies). Orders 34, 36 and 38 are refuted by two separately written encoders, each refutation a
SAT run whose DRAT proof was accepted by drat-trim; odd orders are excluded because r is odd;
orders below 34 are the searches and Theorem 6.3 of De la Cruz and Pizaña. No earlier statement of
the value was found (source paper and its authors' online table, Exoo, arXiv:2009.13709, the two
papers of Jajcayová and Jajcay with co-authors, Zenodo, GitHub, aiXiv and arXiv, as of
2026-12-01)."
It may now stand in one list with n(2,7,4) = 28 and the 33 earlier two-encoder values.

**n(3,7,4) = 32.**
"n(3,7,4) = 32. A 32-vertex graph exists (a circulant on Z_32; the bound 32 is also the construction of Section 2 of Jajcayová, Jajcay, Kiss and Porupsánszki with the cube). Orders 26, 28 and 30 are refuted by two separately written encoders, each refutation a SAT run, or a complete set of cubes, whose DRAT proofs were accepted by drat-trim; odd orders are excluded because r is odd; orders below 26 are the searches of De la Cruz and Pizaña. The value is 2 below 2r + 4z. No earlier statement of the value was found (same sources as above)."
To be said with it: at order 30 the primary encoder's refutation is a partition into 16 cubes made in the session (reproduced by the referee), and the second encoder's refutation is a partition into 7 cubes made by the referee on one machine (5 of the 7 cubes were repeated on a second machine with the same proofs). This is the footing of the earlier two-encoder values, whose second-encoder runs were made by the first audit. Until the cubes are repeated by someone else, the careful form is: "n(3,7,4) = 32; the last order, 30, is refuted by one encoder in the session and by a second encoder in the audit."

**n(4,6,4) >= 31.**
"n(4,6,4) >= 31, hence n(4,6,4) is 31 or 32. Orders 26 to 30 are refuted by two separately written encoders, each refutation a SAT run whose DRAT proof was accepted by drat-trim; orders below 26 are Theorem 6.3 and the searches of De la Cruz and Pizaña. The upper bound 32 is published (2r + 4z; also four copies of K_{4,4})."
To be said with it: the second encoder's refutation of order 30 was made by the referee, once, on one machine (proof 1,565,262,935 bytes), which is the footing of the earlier two-encoder bounds. Order 31 was not run by anyone.

**The three values that still have one encoder at the last order** (unchanged from the second
audit): "With one encoder at the last order: n(6,7,4) = 40, n(1,5,6) = 30, n(1,3,8) = 28." The
partial covers of this session add nothing that can be said: a partition with an open cube decides
nothing. Not to be written: "17 of 22 cubes", "only one cube left", or any count of cubes, as
progress toward these values or toward (5,7,4).

**The second formula for girth 5 and 6.**
"For the entries (3,4,6), (3,5,6), (5,6,5) and (4,5,6) the first order above the printed entry
(38, 40, 52, 55) is now refuted by two formulas: the primary encoder and a variant of the second
encoder that writes the girth condition with two-step variables. The variant shares the tree, the
symmetry breaking and the counters with the second encoder, and the two-step idea for 5-cycles
with the primary encoder; its girth clauses were checked against the definition (all mixed graphs
on 4 vertices, large samples on 5 to 7, the published graphs at the real parameters)."
The bounds n(3,4,6) >= 46, n(3,5,6) >= 48, n(5,6,5) >= 64, n(4,5,6) >= 61 stay one-encoder bounds
until the remaining orders are refuted by the variant and audited.
Not to be written: "a third encoder", "a third, separately written encoder", "equivalence
verified", "reproduced by an independent encoder".

## 11. What was not checked, and what was not reached

- **Refutations not replayed:** 35 of the 64 refutations, all of them cubes of the partial covers, which are not claims: 13 cubes of (1,3,8) at 26 (1 of them refuted by unit propagation or within a second); 6 cubes of (1,5,6) at 28 (1 of them refuted by unit propagation or within a second); 16 cubes of (5,7,4) at 36 (12 of them refuted by unit propagation or within a second). Their records and logs pass section 3 and their formulas were regenerated.
- **The 25 runs without an answer** were not re-run (formulas regenerated, hashes equal). No claim rests on them.
- **The extra runs of this audit** (section 4) were made on the second machine with this audit's builds of solver and checker; 5 of the runs were repeated on this host with identical proofs, the others were made once. Nobody outside this audit has replayed them. Their logs are in `out/extra_logs/`; their proofs were deleted with the scratch directories, so a replay has to write them again (the formulas are determined by the encoder file, the parameters and the cube).
- **Soundness of `encoder.py`, `encoder_r1_high_g.py`, `mc_encoder.py`, `mc_encoder_plus.py`, `mc_encoder_walk.py`** was not audited again; sections B and C of the first audit are relied on. New here: the acceptance tests at (3,7,4), (4,6,4) and (5,8,4) of section 7 and the comparison rows of `encoder.py` in section 5.3.
- **`mc_encoder_p2.py`:** no machine-checked proof; the full comparison of model sets stops at r = 2 and n = 20 (17 comparisons were skipped for size), and for r = 3 there are the cross-acceptance samples of section 5.3 only; no case with r = 4 or 5 other than the acceptance tests; the acceptance graphs of the four entries have 84 to 156 vertices, more than the orders of the runs (38 to 62), because no graph is known at those orders.
- **The driver before 07:43:50 UTC** is not available (defect 3). Of `src/run_tranche.py` as it stands, `encode_instance`, `check_drat_log`, `verify_tautology`, `select_cnc_cubes`, the two functions that set up cube jobs, `_update_cnc_progress` and `run_single_job` were read. Not read: `build_reports.py`, `generate_final_summary.py`, `render_tranche_reports.py`, `make_queue.py`, `subsplit_cubes.py` (its three output files were checked by truth table), `micro_trial.py`, `build_h0_witnesses.py` (its five graphs were verified), `cnc.py`.
- **`out/micro_trial.log`, `out/p2_equiv.log`, `out/h0_verification.json`** were not re-run as such. The 14 cases of the second are rows of section 5.3 (b) with the same numbers; the five graphs of the third were verified directly.
- **The running session `session_4`** was not looked at.
- **Not attempted:** (4,6,4) at order 31, the one order left for that entry; a second encoder for (6,7,4) at 39, (1,5,6) at 28, (1,3,8) at 26 (the session spent three hours on each without an answer); a repeat of the extra run of (4,6,4) on this host.
- **Proofs of theorems:** Theorems 3.1 and 6.3 of the source paper and the construction of Section 2 of the Ann. Comb. paper were not re-read; the graphs were checked by computer at these parameters. Theorem 6.3 enters only the column "best lower bound in print".
- **Prior art:** the 2025 Procedia paper on girth 5 and 6 was not read (it cannot bear on girth 4, but it may hold smaller graphs for the four entries of claim D); section 4 of the Ann. Comb. paper, the journal version of arXiv:2009.13709, arXiv:2401.14768, 2503.17152 and 2506.20003 as in the second audit. Google Scholar, MathSciNet, zbMATH and conference abstracts were not queried. The Zenodo and aiXiv searches see titles and abstracts, not full texts.
- **The source paper's searches** below the printed entries are taken as published.
- **Naming.** Machine names and home paths were removed from every stored log by the programs that copied them (`src/replay.py`, `src/collect.py`); the audit directory was searched for them afterwards.

## 12. Files

- `AUDIT.md`: this file (assembled by `src/finalize.py` from `src/AUDIT.template.md`, the sentences
  that `src/make_final_text.py` derives from the result files (`src/final_text.json`) and the
  tables in `out/tables/`).
- Point 1: `src/check_records.py`, `src/regen_cnf.py`, `src/check_partitions.py`;
  `out/records_vs_logs.md`, `.json`, `out/regen_cnf.jsonl`, `out/partitions.md`, `.json`.
- Point 2: `src/replay.py`, `src/lane.sh`, `src/run_extra.py`, `src/collect.py`; `out/replay.jsonl`,
  `out/replay_this_host.jsonl`, `out/replay_second_machine.jsonl`,
  `out/replay_logs/<host>/<run>/{enc.log,solver.log,drat.log}`, `out/extra.jsonl`,
  `out/extra_logs/`, `out/extra_3_7_4_n30_partition.json` (the cubes of the extra run and their results),
  `src/lanes_as_run.sh.txt` (the job scripts as they were run), `out/lanes.txt` (lane logs and the process numbers recorded at launch and at
  each stop).
- Point 3: `src/p2lib.py`, `src/p2_accept.py`, `src/p2_enum.py`, `src/p2_cross.py`,
  `src/p2_mutation.py`, `src/p2_girth_semantics.py`, `src/p2_core.py`, `src/converse_check.py`;
  `out/p2_accept.jsonl`, `out/p2_accept_big.jsonl`,
  `out/p2_accept_mutant.jsonl`, `out/p2_enum.jsonl`, `out/p2_cross.jsonl`, `out/p2_enum_mutants.jsonl`,
  `out/p2_girth_semantics.json`, `.log`, `out/p2_core.json`, `out/built_graphs/` (the four graphs
  of the acceptance test built here).
- Point 4: `src/coverage.py`; `out/coverage.md`, `.json`.
- Point 5: `src/check_upper_bounds.py`; `out/upper_bounds.md`, `.json`, `out/ub_graphs/`,
  `out/accept_primary_at_claimed_orders.jsonl`, `out/accept_plus.jsonl`.
- Point 6: `prior_art/searches_2026-12-01.txt`, `prior_art/source_paper_excerpts.txt`.
- Tables of this file: `out/tables/`, numbers: `out/final_numbers.json`.
