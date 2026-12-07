# Referee audit of tranche `session_3` (mixed cages, third session)

Audit of 2026-12-01, {{audit_window}}. Status: **{{status}}**.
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
DRAT proof was accepted by drat-trim. RR = `RESEARCH_REPORT.md`, R = `REPORT.md`.

## Short answer

1. **The 64 refutations are what the records say.** All 89 records agree with their logs
   ({{rvl_checks}} single checks, {{rvl_failed}} failures). All 89 formulas were regenerated here,
   the 12 standalone ones from the encoder files and the 77 cube formulas as base plus unit clauses:
   SHA-256, header and byte count equal to the record in {{regen_ok}} of {{regen_total}}. All eight
   partition files are exact partitions by truth table, and each refined set is a partition of the
   cube it replaces. {{replays_distinct_tags}} of the 64 refutations were re-run here from the
   formula to the checked proof ({{replays_total}} replays on two machines): the same proof, byte
   for byte, in {{replays_good}} of {{replays_total}}, each accepted by this audit's drat-trim with
   the counts of the worker's log.
2. **Claim A stands: n(5,8,4) = 40 has both encoder families at every order.** The 1.38 GB proof of
   order 38 was reproduced {{claim_a_where}}.
3. **Claims B and C are right as stated: in the bundle each rests on one encoder family at order
   30.** All 16 cubes of (3,7,4) and the run of (4,6,4) were reproduced. {{extra_summary}}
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
| A | n(5,8,4) = 40 has both encoder families at every order | **CONFIRMED** | order 38 by `mc_encoder_plus.py`: record agrees with logs, formula regenerated, proof of 1,382,394,106 bytes reproduced byte for byte and accepted here ({{claim_a_where}}); orders 32, 34, 36: both families in session 1; 38 by family B in session 2; odd orders excluded (r odd); 40-vertex graph verified; both families' formulas accept that graph at order 40 |
| B | n(3,7,4) = 32 with one encoder family | **CONFIRMED as stated** (one family, one option set, at order 30){{verdict_b_extra}} | 16 cube formulas regenerated, partition exact, 16 of 16 proofs reproduced and accepted (12 of them are refutations by unit propagation: in effect four cubes); 31 excluded by parity; orders 26, 28: both families in session 1; 32-vertex graph verified by four routines; the bound 32 is in print |
| C | n(4,6,4) >= 31 with one encoder family | **CONFIRMED as stated**{{verdict_c_extra}} | order 30 by `encoder.py`: proof of 408,468,754 bytes reproduced and accepted; orders 26 to 29: both families in session 1 |
| D | `mc_encoder_p2.py`: agreement on 14 cases, four refutations; is it sound, is it a third encoder | refutations and the 14 cases **CONFIRMED**; soundness **PASS** (reading and tests); "third encoder" **REJECTED** | section 5: sound and complete by reading; acceptance {{p2_accept_ok}} of {{p2_accept_tests}} at real parameters including the four entries; labelled model sets identical to `mc_encoder.py` in {{enum_mc_identical}} of {{enum_mc_rows}} comparisons; girth clauses against a brute-force cycle search on {{sem_graphs_g5}} graphs per girth, 0 mismatches; mutants detected; it inherits tree, symmetry breaking, counters and variables from the second encoder |
| E | partial covers are not claims | counts **CONFIRMED** (0 of 16, 7 of 16, 17 of 22, 18 of 19); wording **two passages to change** | `out/partitions.md`; section 9, items 9 and 10 |
| 1 | Records against logs; all formulas; partition files | **PASS** | 89 records, {{rvl_checks}} checks, 0 failures; 89 of 89 formulas regenerated; 8 of 8 partition files exact, 3 of 3 refinements are partitions of the cube they replace; 77 of 77 cube records carry the cube of the file |
| 2 | Replays with own builds | **PASS** | {{replays_good}} of {{replays_total}} replays identical and accepted: A ({{replays_A}}), B (16 cubes, {{replays_B}} replays), C ({{replays_C}}), D ({{replays_D}}), and {{replays_E_tags}} refuted cubes of the partial covers |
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
     {{enum_nonself_sentence}}).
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
   89 runs. The 64 refutations took {{rvl_solve_unsat}} s ({{rvl_cpu_unsat}} CPU seconds); the 25
   runs without an answer took {{rvl_solve_unknown}} s. The byte count and the check time
   ({{rvl_drat}} s) are right. This repeats defect 7 of the second audit.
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
Result: {{rvl_runs}} runs, {{rvl_checks}} checks, **{{rvl_failed}} failures**. {{rvl_unsat}}
refutations (exit code 20, `s UNSATISFIABLE`, one `s VERIFIED`, the nine lines of a clean drat-trim
run), {{rvl_time_limit}} runs ended by their time limit (exit code 0, `s UNKNOWN`), {{rvl_stopped}}
stopped by signal 15 (two of them by the driver's own rule after another cube of the partition had
no answer). In {{rvl_up}} of the 64 refutations the fourth line of the checker is
"UNSAT via unit propagation on the input instance": the cube formula is refuted without the proof.
Totals: proofs {{rvl_bytes}} bytes; solver {{rvl_solve_unsat}} s for the 64 refutations and
{{rvl_solve_unknown}} s for the 25 other runs; checker {{rvl_drat}} s. Three driver starts.

**Formulas.** All 89 regenerated on this host: SHA-256 equal to the record, header equal, and byte
count equal to the count that the worker's solver log reports, in {{regen_ok}} of {{regen_total}}.
For the {{regen_cubes}} cube records the base formula was generated from the encoder file and has
the SHA-256 of the partition file in {{regen_cubes_base_ok}} of {{regen_cubes}}; the cube formula is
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

{{TABLE replay}}

- **Formula** SHA-256 equal to the record in every replay. **Proof**: size and SHA-256 equal in
  {{replays_good}} of {{replays_total}}, on two machines with different processors, compilers and
  operating systems. The solver's conflict count equals the worker's in {{conflicts_equal}} of
  {{replays_total}}.
- **Checker:** this audit's drat-trim accepted every proof (one `s VERIFIED`, no other verdict, no
  warning; formula size and bytes read equal to the files) and printed the numbers of core
  clauses, core lemmas and resolution steps of the worker's stored log.
- **Claim A**, the heavy run: {{claim_a_detail}}
- **Not replayed:** {{unsat_not_replayed_sentence}} The 25 runs without an answer were not re-run
  (their formulas were regenerated); no claim rests on them.
- Solver times here are {{ratio_solver}} times the worker's CPU time, checker times
  {{ratio_checker}} times the recorded check time (the second machine is the faster one).

### Extra runs made by this audit (not part of the session, not in the brief)

{{TABLE extra}}

{{extra_text}}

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

{{TABLE p2_accept}}

**{{p2_accept_ok}} of {{p2_accept_tests}} accepted.** So at the parameters (r,z,g) of the four
entries the formula does not lose the known graph. The orders differ from those of the runs (84,
84, 150, 156 against 38 to 62): tree and generators depend on (r,z,g) only, the number of vertices
outside the tree is larger here. {{accept_converse_sentence}}

**(b) Model sets on small parameters.** For each parameter set all models, projected on the edge
and arc variables, of `mc_encoder.py` (reference), of `mc_encoder_p2.py` and of `encoder.py`, by
blocking clauses. The two `mc_` programs number these variables alike (checked), so their two sets
of labelled graphs must be identical, which is more than equal class counts. Every model is
checked from the definition; classes by `mc_graph.canon`.

{{TABLE p2_enum}}

{{enum_text}}

**Cross-acceptance where the full enumeration is too slow (r = 3).** `src/p2_cross.py` finds up to
40 labelled graphs of each formula, one after the other, and fixes each in the other formula.

{{TABLE p2_cross}}

{{cross_text}}

**(c) Mutation: can these tests fail?** Mutants are made from the clauses the unchanged encoder
wrote, by removing one group or adding clauses (`src/p2_mutation.py`).

{{TABLE p2_mutants_enum}}

{{mutants_text}}

### 5.4 The girth clauses against the definition, on arbitrary mixed graphs

`src/p2_girth_semantics.py` takes the clauses the encoder writes for n vertices without tree and
without the degree counters, fixes all edge and arc variables to a labelled mixed graph (regular
or not) and decides the rest by unit propagation on the encoder's own clause list (every remaining
clause is Horn, checked; {{sem_kissat}} verdicts were compared with kissat, {{sem_kissat_dis}}
disagreements). The expected verdict comes from a brute-force search for cycles of length 3..g-1.

{{TABLE p2_semantics}}

- **The real formula agrees with the definition on every graph: {{sem_mismatch_true}} mismatches**
  on {{sem_graphs_g5}} labelled graphs per girth, among them all 4096 graphs on 4 vertices, all
  81,922 graphs on 5 vertices with at most five used pairs, and all 2916 ways to make one 5-cycle
  of edges and arcs on 5 labelled vertices. {{sem_good_g5}} (g = 5) and {{sem_good_g6}} (g = 6) of
  the graphs have no short cycle and all of these are accepted: nothing valid is lost.
- Each weakened mutant accepts graphs with a short cycle of exactly the kind whose clauses were
  removed, and no other (0 mismatches against the expected verdicts); each strengthened mutant
  rejects graphs without short cycles. So the test can fail in both directions.
- With the 3-cycle clauses removed at g = 6, the formula rejects {{sem_dropc3_g6_tolerated}} graphs
  that have a triangle and neither a 4-cycle nor a 5-cycle: the 5-cycle clause forbids closed
  5-walks, and it is the 3-cycle clause that makes this the same as forbidding 5-cycles.

### 5.5 What the four refutations of claim D use

{{TABLE p2_core}}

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
- **Limits of this verdict:** the full model-set comparison reaches r <= {{enum_max_r}} and n <=
  {{enum_max_n}}; for r = 3 there are the cross-acceptance cases only, and for r = 4 and 5 the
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
| (3,7,4) | 26+ | n >= 25 | 26 | = 32 | 26, 28, 30 | 26, 28: B1; 30: B3, 16 cubes, one option set | 26, 28: A1; 30: {{bk_374_A}} |
| (4,6,4) | 25+ | n >= 26 | 26 | >= 31 | 26 to 30 | 26 to 29: B1; 30: B3, one option set | 26 to 29: A1; 30: {{bk_464_A}} |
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
  than the first session gave its last orders (two option sets). {{bk_extra_sentence}}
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
  `accept_hc.py` unchanged: {{primary_accept_ok}} of {{primary_accept_tests}} accepted (three graphs
  of (3,7,4) at 32, two of (4,6,4) at 32, (5,8,4) at 40; four option sets each, among them set A).
  `mc_encoder_plus.py`, by `src/p2_accept.py --which plus`: {{plus_accept_ok}} of
  {{plus_accept_tests}} ({{plus_accept_graphs}}). A necessary condition for soundness at these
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

Items 11, 12 and 14 are the sentences that the bundle's own evidence supports. {{wording_extra_note}}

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
{{public_374}}

**n(4,6,4) >= 31.**
{{public_464}}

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

{{not_checked}}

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
