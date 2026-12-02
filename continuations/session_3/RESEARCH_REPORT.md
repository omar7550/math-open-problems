# Research Report: Tranche `session_3` (`mixed-cages-open-entries`)

## 1. Problem Context and Verification Standard

A mixed `(r, z, g)`-graph `G = (V, E, A)` has undirected degree `r`, out-degree `z`, and in-degree `z` at every vertex, no loops, at most one edge or arc between any pair of distinct vertices, and girth `g` (shortest cycle length `>= 3` traversing undirected edges in either direction and arcs forward). The mixed cage number `n(r, z, g)` is the least order of a mixed `(r, z, g)`-graph (C. M. De la Cruz and M. Á. Pizaña, arXiv:2610.14110v1).

This tranche builds strictly on the read-only directories `table-entries/` (including `audit/AUDIT.md` Sections 1, 2, C, and E.3, and `RESEARCH_REPORT.md` Section 10) and `followup/`. Prior upper bounds incorporate Section 2 (including the construction before Corollary 2.2) of T. B. Jajcayová, R. Jajcay, G. Kiss, and I. Porupsánszki (*Ann. Comb.* 30 (2026) 797–815), Theorem 11 (in the arXiv numbering) of G. Araujo-Pardo, C. M. De la Cruz, and D. González-Moreno (*Discrete Math.* 345 (2022) 112792, arXiv:2009.13709), Theorem 3.3 of T. B. Jajcayová and R. Jajcay (*Art Discrete Appl. Math.* 8 (2025) #P3.03), and Theorems 2.2 and 4.2 of arXiv:2610.14110v1.

Every lower bound obtained here is **computer-assisted, with DRAT proofs checked by `drat-trim`, dependent on the encoder**. An order is stated as **reproduced by a separately written encoder** only where `mc_encoder_plus.py` or `mc_encoder_walk.py`, the encoders written by the first two audits, finished that order with a verified DRAT proof. `mc_encoder_p2.py` is a variant of the second encoder written in a session: it inherits variables, counters, tree, and symmetry breaking from `mc_encoder.py` and replaces only the cycle clauses using two-step variables (its 5-cycle clause shares its closed-walk idea with the primary `encoder.py`); an order it refutes is stated as "refuted by the second encoder family in the variant `mc_encoder_p2.py`". All encoders fix the tree of Theorem 3.1 of the source paper and break its automorphisms, and all share the solver (`kissat 4.0.4`) and the proof checker (`drat-trim`); orders below the printed entries rest on the source paper's searches.

- **Solver:** `kissat 4.0.4` (tag `rel-4.0.4`), binary DRAT proofs.
- **Proof checker:** `drat-trim` at commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985` (`drat-trim.c` SHA-256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`), built with `-O2 -std=gnu99` on the compute server.
- **Verdict cross-checks:** carriage returns stripped before parsing; `drat_verdict_lines == ["s VERIFIED"]`; parsed variable count, clause count, and proof byte count verified equal to the generated CNF and proof files.
- **SAT witness verification:** any explicit or SAT-decoded graph is verified from the definition by all three verifiers (`src/verifier.py`, `src/verify_witness_bruteforce.py`, `src/mc_graph.py`).
- **Pre-launch exact-oracle micro-trial (`out/micro_trial.log`):** passed all 8 known SAT/UNSAT checks across `encoder.py`, `encoder_r1_high_g.py`, `mc_encoder_plus.py`, and `mc_encoder_walk.py`, plus truth-table tautology verification of 16-cube pair partitions.
- **Session totals (`out/results.jsonl`):** across **89** runs, **64** finished UNSAT with checked binary DRAT proofs totaling **9.472 GB** (`9,471,803,056` bytes) in `11,100.61 s` of solver wall-clock time (`11,053.51 s` solver CPU) and `17,471.90 s` of proof checking (`26` closed by unit propagation on the input formula); **0** returned SAT; and **25** ended without an answer (`13` at wall-clock time limits, `12` stopped by signal 15), taking another `53,772.69 s` wall-clock (`52,259.48 s` solver CPU). Time limits are wall-clock seconds on a loaded machine. A run without an answer is evidence of nothing.

### Unchanged Encoder and Verifier Hashes

All eleven encoder and verifier modules were copied verbatim from `followup/src/`:

| File | SHA-256 |
|---|---|
| `src/encoder.py` | `5e9aa3a01de7bf89c1870f569f4e90ff59c6858eb8599adaccc34a3f46613396` |
| `src/encoder_r1_high_g.py` | `1bb41902dd6e7e2bc10da06a67e5fcbe58d64b4fff03f988a9f56ec793c03349` |
| `src/mc_encoder.py` | `d7dde5c9c1c8db8e2fc76f3d2c84afbdb0383dfe7263c7ead3deba34d3718f6d` |
| `src/mc_encoder_plus.py` | `197d142b43b80ee6531a72d4f6d0716228e5f6f6c11afc67f66dfa53a0c1ca94` |
| `src/mc_encoder_walk.py` | `d7d463fd6fea1cab1b40ff91c166535ba7ddf927cda35014c3de5b215978dfb1` |
| `src/mc_encoder_p2.py` | `886c106e7221d839ccf5b5738c0559e419374fa452598221a172e8b60ccc1b3b` |
| `src/verifier.py` | `675528d7a763399a1d87fec039be76b77697211bb8af88374e098e0408160cba` |
| `src/verify_witness_bruteforce.py` | `8677e9829ab5892dfa26120e59197a2a191fca913c5d73d810fc97f3e57a5dd2` |
| `src/mc_graph.py` | `d6b11c9b075eb448ae51514dbf87b7852a77e5d1e801bc81dd796a7be59d215b` |
| `src/canon.py` | `e7831439946aaa077ad136f2ecff7b0098c37952e8dab37c59afed1d171da0d8` |
| `src/cnc.py` | `24c706f76f001af0d4f1d8c4e9f01e7052efc5343a1290c8f4d2570faca9b48a` |

## 2. H0: Explicit Upper-Bound Witnesses for the Five Values of `followup`

Four graphs are the published constructions at the exact parameters (`src/build_h0_witnesses.py`): `(5,8,4)` on `40`, `(6,7,4)` on `40`, `(1,5,6)` on `30`, and `(1,3,8)` on `28`. The fifth, for `(2,7,4)`, is the lab's 28-vertex graph (copied byte-identically from `table-entries/certs/cayley_2_7_4_n28.json`): the published product construction with a 7-cycle `C_7` in place of a graph of girth exactly 4 (the best bound found in print is `32`; it is not a published bound). All five graphs are stored in `certs/` and checked from the definition by all three verifiers (`out/h0_verification.json`):

| Instance | Order | Certificate | SHA-256 (12) | Edges | Arcs | Construction and Source | Verification (3/3) |
|---|---:|---|---|---:|---:|---|---|
| `(5,8,4)` | 40 | `certs/witness_adg3_5_8_4_n40.json` | `b7ec2a284ed4` | 100 | 320 | C_4[K_{r,r}] minus (2r - z) inter-fiber perfect matchings (G. Araujo-Pardo, C. M. De la Cruz, D. González-Moreno, *Discrete Math.* 345 (2022) 112792, arXiv:2009.13709, upper-bound theorem (Theorem 11 in the arXiv numbering): `n(r,z,g) <= g*n(r,0,g)` for `1 <= z <= n(r,0,g)`; here `4*10 = 40`, value `8r` at girth 4) | `verifier.py`: PASS (girth 4); `bruteforce`: PASS; `mc_graph.py`: `ok: n=40, (5,8)-regular, girth 4` |
| `(6,7,4)` | 40 | `certs/witness_jj25_6_7_4_n40.json` | `3da1cc1b53dd` | 120 | 280 | Bipartite mixed `(r, z, 4)`-graph on `2(r + 2z)` vertices (T. B. Jajcayová and R. Jajcay, *Art Discrete Appl. Math.* 8 (2025) #P3.03, Theorem 3.3, requiring `r >= 2`; also Theorem 2.2 in arXiv:2610.14110v1) | `verifier.py`: PASS (girth 4); `bruteforce`: PASS; `mc_graph.py`: `ok: n=40, (6,7)-regular, girth 4` |
| `(1,5,6)` | 30 | `certs/witness_Mzg_1_5_6_n30.json` | `5576aa8e77a5` | 15 | 150 | Circulant `M(5, 6)` on `Z_30` (C. M. De la Cruz and M. Á. Pizaña, arXiv:2610.14110v1, Theorem 4.2) | `verifier.py`: PASS (girth 6); `bruteforce`: PASS; `mc_graph.py`: `ok: n=30, (1,5)-regular, girth 6` |
| `(1,3,8)` | 28 | `certs/witness_Mzg_1_3_8_n28.json` | `ffd19c5b81c5` | 14 | 84 | Circulant `M(3, 8)` on `Z_28` (C. M. De la Cruz and M. Á. Pizaña, arXiv:2610.14110v1, Theorem 4.2) | `verifier.py`: PASS (girth 8); `bruteforce`: PASS; `mc_graph.py`: `ok: n=28, (1,3)-regular, girth 8` |
| `(2,7,4)` | 28 | `certs/cayley_2_7_4_n28.json` | `533b68de920f` | 28 | 196 | Circulant `Z_28(SE=[8, 20]; SA=[1, 5, 9, 13, 17, 21, 25])`: the published product construction with a 7-cycle `C_7` in place of a graph of girth exactly 4 (best bound found in print is `32`; not a published bound); byte-identical copy of `table-entries/certs/cayley_2_7_4_n28.json` | `verifier.py`: PASS (girth 4); `bruteforce`: PASS; `mc_graph.py`: `ok: n=28, (2,7)-regular, girth 4` |

The four witness files `certs/witness_adg3_5_8_4_n40.json` (`b7ec2a284ed4` here vs `5c3f73a39fac` in `../followup/certs/`), `certs/witness_jj25_6_7_4_n40.json` (`3da1cc1b53dd` here vs `42b48b042299` in `../followup/certs/`), `certs/witness_Mzg_1_5_6_n30.json` (`5576aa8e77a5` here vs `17eb0d7f3721` in `../followup/certs/`), `certs/witness_Mzg_1_3_8_n28.json` (`ffd19c5b81c5` here vs `10c38bc5ff5c` in `../followup/certs/`) are the same graphs (edge for edge and arc for arc) as the files of the same names in `../followup/certs/`, but not the same bytes (different metadata fields and therefore different SHA-256 digests; the digests in the table identify this bundle's files). Only `certs/cayley_2_7_4_n28.json` (`533b68de920f`) is byte-identical to `../table-entries/certs/cayley_2_7_4_n28.json`.

## 3. H1: Second-Encoder Coverage of the Four Single-Family Exact Values

Each of the four last orders was started on the compute server with a 3-hour (`10,800 s`) wall-clock standalone limit, automatically spawning a verified 16-cube tautological cube-and-conquer partition beside the standalone run at 90 minutes (`5,400 s`) for the three orders whose standalone run was still going after 90 minutes (`(5,8,4)` at `n = 38` had already finished solving).

### 3.1 Value Now Holding with Both Encoder Families at Every Admissible Order

- **`n(5,8,4) = 40`: both encoder families at every admissible order.**
  `mc_encoder_plus.py` T3+ refuted `(5,8,4)` at `n = 38` standalone: `263,322` vars, `556,248` clauses, CNF `9d000d02303f` (identical to `followup`), `solve = 3135.69 s` wall (`3135.27 s` solver CPU, `10,514,883` conflicts), `check = 3578.45 s`, proof `1382.4 MB` (`1,382,394,106` bytes, SHA-256 `593813db269c`), `s VERIFIED`. Orders `34, 36` (and `32`) were covered by both families in `table-entries/audit/AUDIT.md` Section C; `38` was refuted by `encoder.py` in `followup`; `39` is impossible (`r = 5` odd); and `certs/witness_adg3_5_8_4_n40.json` witnesses order `40`. Both families fix the tree of Theorem 3.1 of the source paper and break its automorphisms, and they share the solver and the proof checker; orders below 32 (and below 34 via Theorem 6.3) rest on the source paper's searches. The run of the second encoder at order 38 was made once, on one machine, in this session (and was reproduced with the same proof on two machines by the referee; see Section 9).

### 3.2 Second Encoder: No Answer at the Last Order (Single-Family Values Unchanged)

The three entries below are listed separately from `n(5,8,4) = 40`. For all three, the second encoder ended `UNKNOWN` at the last order (run details and partial-cover counts are in Section 4.2 below; a run without an answer is evidence of nothing, and a partition with an open cube decides nothing). Their values stay as stated after the second audit ("with one encoder family, one option set, at the last order: `n(6,7,4) = 40`, `n(1,5,6) = 30`, `n(1,3,8) = 28`; safer form: lower bounds `39`, `28`, and `26` with both encoder families, equality with the published upper bounds with one"):

- **`(6,7,4)` at `n = 39` (`mc_encoder_plus.py` T3+):** `UNKNOWN` (earlier orders `34..38` covered by both families; `n(6,7,4) = 40` stays single-family at `n = 39`).
- **`(1,5,6)` at `n = 28` (`mc_encoder_walk.py` T3):** `UNKNOWN` (earlier orders `24, 26` covered by both families; `n(1,5,6) = 30` stays single-family at `n = 28`).
- **`(1,3,8)` at `n = 26` (`mc_encoder_walk.py` T3):** `UNKNOWN` (earlier order `24` covered by both families; `n(1,3,8) = 28` stays single-family at `n = 26`).

## 4. H2 and H3: Undecided Orders Below Best Upper Bounds in Print

### 4.1 Two Orders Refuted by One Encoder Family

The two refutations below rest on one encoder family (`encoder.py`, Option Set A) at order `30` within this bundle (see Section 9 for the referee audit's extra runs with `mc_encoder_plus.py` outside this session).

- **With one encoder family at the last order: `n(3,7,4) = 32`.**
  Order `30` is refuted by `encoder.py` with one option set (Option Set A), through the prepared 16-cube tautological partition from `followup/out/g3_3_7_4_n30_bundle_cnc_meta.json` (copied to `src/prebuilt_3_7_4_n30_bundle_cnc_meta.json`; base CNF hash `0354c7dbb16a` and tautological cover re-verified in `out/h2_3_7_4_n30_bundle_cnc_meta.json`). All `16/16` cubes finished UNSAT with verified DRAT proofs: `12` cubes are refuted by unit propagation (`0` conflicts, `0.03–0.07 s` each), and four cubes need search (`c14` in `17.83 s`, `c15` in `46.73 s`, `c06` in `496.15 s`, `c07` in `756.81 s`), totaling `1317.93 s` wall (`1317.56 s` CPU) solve, `1064.67 s` check, and `1532.1 MB` (`1,532,098,800` bytes). The second encoder (`mc_encoder_plus.py` T3+, `h2_3_7_4_n30_audit`) ran `2819.43 s` wall (`2792.88 s` solver CPU) without an answer. Paired with `31` impossible (`r = 3` odd), earlier orders `26, 28` covered by both families in `table-entries`, orders below `26` resting on the source paper's searches, and the explicit graph `table-entries/certs/cayley_3_7_4_n32.json` (order 32; the bound `32` is published: Section 2 of T. B. Jajcayová, R. Jajcay, G. Kiss, and I. Porupsánszki, *Ann. Comb.* 30 (2026) 797–815, the construction before Corollary 2.2 with a cubic graph of girth 4 on 8 vertices, such as the cube `Q_3`; the certificate is another graph of the same order, `32`, which is 2 below `2r + 4z = 34` from Theorem 2.2 of the source paper).
- **`n(4,6,4) >= 31` with one encoder family at order `30` (one option set); with both families in this bundle, `n(4,6,4) >= 30`.**
  `encoder.py` Option Set A refuted `(4,6,4)` at `n = 30` standalone: `39,256` vars, `140,513` clauses, CNF `9eada6c6e5ac`, `solve = 376.40 s` wall (`376.33 s` CPU, `2,877,690` conflicts), `check = 318.30 s`, proof `408.5 MB` (`408,468,754` bytes, SHA-256 `f5f12354bc8d`), `s VERIFIED`. Orders `26..29` were refuted by both families in `table-entries` (orders below `26` rest on Theorem 6.3 and the source paper's searches; the published upper bound `32` is `2r + 4z` from Theorem 2.2 of the source paper and also four copies of `K_{4,4}` from arXiv:2009.13709). Neither `h2_4_6_4_n30_audit` nor `n = 31` was reached within this session's 6-hour wall budget.

### 4.2 Runs Without an Answer (`UNKNOWN`) and Unreached H3 Entries

A run without an answer is evidence of nothing. A partition with an open cube decides nothing; the partial-cover cube counts below are reported for completeness of the run log only and are not progress toward any value or bound. Time limits are wall-clock seconds on a loaded machine (`host_load_start` up to `29.51`); solver CPU seconds from `out/jobs/<tag>/solver.log` are given alongside wall-clock seconds. Across the session, the **25** runs without an answer (`13` at wall-clock time limits, `12` stopped by signal 15) took `53,772.69 s` wall-clock (`52,259.48 s` solver CPU):

- **H1 `(6,7,4)` at `n = 39` (`mc_encoder_plus.py` T3+):** standalone reached the `10,800 s` wall-clock limit (`10800.12 s` wall, `10469.36 s` CPU, CNF `45538a5d9d65`). Under its 16-cube tautological partition (`out/h1_6_7_4_n39_audit_cnc_meta.json`), **0 of 16** cubes were refuted: `c00` (`1800.06 s` wall, `1732.88 s` CPU) and `c01` (`1800.15 s` wall, `1527.26 s` CPU) reached the `1,800 s` limit, `c02..c05` were stopped by signal 15, and ten cubes were never run.
- **H1 `(1,5,6)` at `n = 28` (`mc_encoder_walk.py` T3):** standalone reached the `10,800 s` wall-clock limit (`10800.06 s` wall, `10473.98 s` CPU, CNF `e682a9ef7309`). Under its 16-cube tautological partition (`out/h1_1_5_6_n28_audit_cnc_meta.json`), **7 of 16** cubes (`c00, c01, c02, c03, c04, c06, c08`) were refuted before `c05` (`600.04 s` wall) and `c07` (`600.03 s` wall) hit the `600 s` cube limit, `c09` was stopped at `55.01 s`, and six cubes were never run.
- **H1 `(1,3,8)` at `n = 26` (`mc_encoder_walk.py` T3):** standalone reached the `10,800 s` wall-clock limit (`10800.04 s` wall, `10470.76 s` CPU, CNF `92c007febc13`). Under its 16-cube tautological partition (`out/h1_1_3_8_n26_audit_cnc_meta.json`), **14 of 16** cubes (`c00..c13`, two of them on their second attempt `_r2`) were refuted; after sub-splitting cubes `c14` and `c15` on pair `(u=8, x=18)` (`out/h1_1_3_8_n26_audit_cnc_refined_meta.json`), **17 of 22** cubes were refuted (`c14_s0`, `c14_s1`, `c14_s2`), while `c14_s3` reached `1200.02 s` wall (`1199.93 s` CPU), `c15_s0` (`280.59 s`) and `c15_s1` (`90.42 s`) were stopped by signal 15, and two sub-cubes were never run.
- **H2 `(3,7,4)` at `n = 30` (`mc_encoder_plus.py` T3+):** standalone stopped by signal 15 at `2819.43 s` wall (`2792.88 s` CPU, CNF `1b9d84d8e2ef`). (Refuted in this bundle by `encoder.py` Option Set A only; see After the Audit for the referee's extra second-encoder runs.)
- **H2 `(5,7,4)` at `n = 36` (`encoder.py` Option Set A):** under the prepared 16-cube partition (`out/h2_5_7_4_n36_bundle_cnc_meta.json`, base CNF `75e027335934`), **15 of 16** cubes were refuted (`c07` timed out at `1800.04 s` wall). After sub-splitting `c07` on pair `(u=2, x=32)` (`out/h2_5_7_4_n36_bundle_cnc_refined_meta.json`), **18 of the 19** cubes of the refined partition are refuted; the cube `c07_s0` has no answer after `900.04 s` wall (`899.87 s` CPU), and in the second refinement to 22 cubes (`out/h2_5_7_4_n36_bundle_cnc_refined2_meta.json`, **18 of 22** refuted) one of its four sub-cubes (`c07_s0_t0`) was stopped after `141.83 s` wall (`141.80 s` CPU) at session close. **The order `36` of `(5,7,4)` is undecided** (it can still hold a graph; the best upper bound in print for `(5,7,4)` is `38`).
- **H2 `(7,9,4)` at `n = 48` (`encoder.py` Option Set A):** stopped by signal 15 at `2795.42 s` wall (`2768.97 s` CPU); undecided.
- **H2 `(2,5,6)` at `n = 35` (`encoder.py` Option Set A):** stopped by signal 15 at `860.82 s` wall (`860.67 s` CPU) at session close; undecided.
- **H3 (`(4,9,4)` at `38, 39`; `(8,9,4)` at `50, 51`; `(4,1,5)` at `32, 33`; `(1,3,9)` at `28, 30`) and `(4,6,4)` at `n = 31`:** not reached within the 6-hour wall budget.

## 5. H4: Variant of the Second Encoder (`mc_encoder_p2.py`)

`src/mc_encoder_p2.py` is **a variant of the second encoder (`mc_encoder_p2.py`) whose girth clauses use two-step variables**. It is a subclass of `mc_encoder.Formula` (`class P2Formula(Formula)`): it inherits the edge, arc, and step variable numbering, the sequential cardinality counters, the forced tree of Theorem 3.1, the lex-leader symmetry breaking, and the DIMACS writer from `mc_encoder.py`, and replaces only the cycle clauses for `g = 5` and `g = 6`. Its 5-cycle clause uses the two-step variable `P2` and the argument "a closed 5-walk in a graph without 3-cycles is a 5-cycle", sharing that idea with the primary `encoder.py`. It was written in a session, not by a referee, and was not audited during this session; see Section 9 and `audit/AUDIT.md` Section 5 for the referee audit's soundness reading and tests.

### 5.1 Comparison on 14 Small Parameter Sets (`src/test_p2_equiv.py`, `out/p2_equiv.log`)

Comparison on 14 small parameter sets (`r <= 2`, `n <= 18`, tree and lex-leader on; 5 of the 14 have no graph): `mc_encoder_p2.py` has the same isomorphism classes and the same numbers of models as `mc_encoder.py`. This is agreement on these cases, not a proof of equivalence (none of these 14 cases contains a graph non-isomorphic to its converse; see `audit/AUDIT.md` Section 5 for the audit's soundness evidence, despite the script's summary line below):

```text
(1,1,5) n= 8 root=eb lex=XT: ref=1 classes (1 models), p2=1 classes (1 models) -> PASS
(1,1,5) n= 9 root=eb lex=XT: ref=0 classes (0 models), p2=0 classes (0 models) -> PASS
(1,1,5) n=10 root=eb lex=XT: ref=4 classes (9 models), p2=4 classes (9 models) -> PASS
(2,1,5) n=13 root=eb lex=XT: ref=1 classes (1 models), p2=1 classes (1 models) -> PASS
(2,1,5) n=14 root=eb lex=XT: ref=2 classes (2 models), p2=2 classes (2 models) -> PASS
(2,2,5) n=15 root=eb lex=XT: ref=0 classes (0 models), p2=0 classes (0 models) -> PASS
(2,2,5) n=16 root=eb lex=XT: ref=0 classes (0 models), p2=0 classes (0 models) -> PASS
(1,1,6) n=10 root=eb lex=XT: ref=1 classes (1 models), p2=1 classes (1 models) -> PASS
(1,1,6) n=12 root=eb lex=XT: ref=3 classes (4 models), p2=3 classes (4 models) -> PASS
(1,1,6) n=13 root=eb lex=XT: ref=0 classes (0 models), p2=0 classes (0 models) -> PASS
(1,1,6) n=14 root=eb lex=XT: ref=8 classes (41 models), p2=8 classes (41 models) -> PASS
(1,2,6) n=12 root=eb lex=XT: ref=1 classes (1 models), p2=1 classes (1 models) -> PASS
(1,3,6) n=14 root=eb lex=XT: ref=0 classes (0 models), p2=0 classes (0 models) -> PASS
(2,1,6) n=18 root=eb lex=XT: ref=3 classes (3 models), p2=3 classes (3 models) -> PASS
ALL P2 EQUIVALENCE TESTS PASSED!
```

### 5.2 Four Refutations at the First Order of Four Entries

The first order of each of four large entries was refuted UNSAT with verified binary DRAT proofs by `mc_encoder_p2.py` (T3+, `root=eb, lex=XT`), a variant of the second encoder whose girth clauses use two-step variables. These orders are `2`, `2`, `2`, and `1` vertices above the size of the forced tree (`36`, `38`, `50`, and `54`); the solver needs `29`, `46`, `48`, and `14` conflicts, and their checked cores contain `1,115`, `1,491`, `557`, and `529` clauses out of `807,616` to `2,491,810` (two cores use no clause against 4-cycles of edges, and `(5,6,5)` has girth 5 so no 5-cycle clause). The runs show that the program runs and that the first order of each entry is refuted by a second formula; they are not a test of the variant's soundness (for the evidence of soundness, see `audit/AUDIT.md` Section 5). **The four bounds `n(3,4,6) >= 46`, `n(3,5,6) >= 48`, `n(5,6,5) >= 64`, and `n(4,5,6) >= 61` stay one-encoder bounds in this bundle** (their remaining orders `40..44`, `42..46`, `54..62`, and `56..60` still rest on `encoder.py` alone).

| Entry | Order | Tree size | Excess | Conflicts | Core clauses | Vars | Clauses | Wall (s) | CPU (s) | Check (s) | Proof (MB) | Proof bytes | CNF SHA-256 (12) | Proof SHA-256 (12) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| `(3,4,6)` | 38 | 36 | 2 | 29 | 1,115 | 315,477 | 807,616 | 0.47 | 0.44 | 1.62 | 5.8 | 5,794,281 | `dd03edfdb037` | `bbd445fdce91` |
| `(3,5,6)` | 40 | 38 | 2 | 46 | 1,491 | 368,883 | 944,329 | 0.52 | 0.49 | 1.62 | 6.6 | 6,646,877 | `be1839b9edd8` | `833f160ec81a` |
| `(5,6,5)` | 52 | 50 | 2 | 48 | 557 | 821,998 | 2,061,131 | 1.37 | 1.33 | 3.05 | 9.6 | 9,593,007 | `e0d47ff61c67` | `c40219c089a7` |
| `(4,5,6)` | 55 | 54 | 1 | 14 | 529 | 973,152 | 2,491,810 | 1.37 | 1.33 | 4.54 | 18.2 | 18,165,225 | `eb65e79d1f6c` | `a6775abd6a98` |

## 6. Bookkeeping and Footing of Values (This Bundle Alone)

The table below states what this bundle together with `table-entries` and `followup` supports on its own, without counting the referee audit's extra runs (see Section 9 for what the audit's extra runs would add). Abbreviations follow `audit/AUDIT.md` Section 6: B1/A1 = session 1 and first audit; B2 = session 2; R2 = second audit's extra option-set run; B3/A3 = this session; A3p = `mc_encoder_p2.py`, this session.

| Triple | Printed entry | Theorem 6.3 | Best lower bound in print | Claimed (bundle footing) | Orders needing refutation | Family B (bundle encoders) | Family A (audit encoders / variant) |
|---|---:|---|---:|---|---|---|---|
| `(5,8,4)` | 32+ | `n >= 33` | 34 | `= 40` (**both families**) | 34, 36, 38 | 34, 36: B1; 38: B2 (and R2) | 34, 36: A1; **38: A3** (`mc_encoder_plus.py`) |
| `(6,7,4)` | 31+ | `n >= 34` | 34 | `= 40` (one family at 39) | 34..39 | 34..38: B1; 39: B2 | 34..38: A1; **39: none** (`UNKNOWN`) |
| `(1,5,6)` | 24+ | girth 6 | 24 | `= 30` (one family at 28) | 24, 26, 28 | 24, 26: B1; 28: B2 | 24, 26: A1; **28: none** (`UNKNOWN`) |
| `(1,3,8)` | 24+ | girth 8 | 24 | `= 28` (one family at 26) | 24, 26 | 24: B1; 26: B2 | 24: A1; **26: none** (`UNKNOWN`) |
| `(3,7,4)` | 26+ | `n >= 25` | 26 | `= 32` (one family at 30) | 26, 28, 30 | 26, 28: B1; **30: B3** (16 cubes, one option set) | 26, 28: A1; **30: none in this bundle** (`UNKNOWN`; see Section 9 for audit extra runs) |
| `(4,6,4)` | 25+ | `n >= 26` | 26 | `>= 31` (one family at 30) | 26..30 | 26..29: B1; **30: B3** (one option set) | 26..29: A1; **30: none in this bundle** (not run; see Section 9 for audit extra run) |
| `(5,7,4)` | 30+ | `n >= 31` | 32 | `>= 36` (both families) | 32, 34 | 32, 34: B1; 36: `UNKNOWN` | 32, 34: A1; 36: not run |
| `(3,4,6)` | 38+ | girth 6 | 38 | `>= 46` (one family) | 38, 40, 42, 44 | 38..44: B1 | **38: A3p**; 40, 42, 44: none |
| `(3,5,6)` | 40+ | girth 6 | 40 | `>= 48` (one family) | 40, 42, 44, 46 | 40..46: B1 | **40: A3p**; 42, 44, 46: none |
| `(5,6,5)` | 52+ | girth 5 | 52 | `>= 64` (one family) | 52, 54..62 | 52..62: B1 | **52: A3p**; 54..62: none |
| `(4,5,6)` | 55+ | girth 6 | 55 | `>= 61` (one family) | 55..60 | 55..60: B1 | **55: A3p**; 56..60: none |

Separated by footing (never mixing one-encoder and two-encoder values in one list):

- **Exact values with both encoder families at every admissible order (36 total, adding `n(5,8,4) = 40` to the 35 of `followup`):** Both families fix the tree of Theorem 3.1 of the source paper and break its automorphisms, and they share the solver and the proof checker; orders below the printed entries rest on the source paper's searches (`(2,6,4) = 24` needs no refutation).
  `(1,9,4)=30`, `(2,6,4)=24`, `(2,7,4)=28`, `(2,8,4)=28`, `(2,9,4)=32`, `(3,4,4)=22`, `(3,5,4)=24`, `(3,8,4)=32`, `(3,9,4)=36`, `(4,4,4)=24`, `(4,5,4)=28`, `(4,7,4)=32`, `(4,8,4)=32`, `(5,5,4)=30`, `(5,6,4)=34`, **`(5,8,4)=40`**, `(5,9,4)=40`, `(6,5,4)=32`, `(6,6,4)=36`, `(7,6,4)=38`, `(7,7,4)=42`, `(7,8,4)=46`, `(8,6,4)=40`, `(8,7,4)=44`, `(8,8,4)=48`, `(9,7,4)=46`, `(9,8,4)=50`, `(9,9,4)=54`, `(10,7,4)=48`, `(10,8,4)=52`, `(10,9,4)=56`, `(11,8,4)=54`, `(11,9,4)=58`, `(2,6,5)=30`, `(1,4,7)=26`, `(1,4,8)=30`.
  (`(11,6,4) = 46` is Theorem 6.3 of the source paper, not counted above.)
- **Exact values resting on one encoder family (one option set) at the last order in this bundle (4, listed separately):** `n(3,7,4) = 32` (order `30` in this bundle; safer form `>= 30` with two encoders, `= 32` with one; see Section 9 for the audit's extra runs), `n(6,7,4) = 40`, `n(1,5,6) = 30`, `n(1,3,8) = 28` (orders `39, 28, 26` in `followup`; safer form `>= 39, >= 28, >= 26` with two encoders, equality with one).
- **Lower bound raised with one encoder family at the last order in this bundle (1, listed separately):** `n(4,6,4) >= 31` (order `30` in this bundle; with both families in this bundle `n(4,6,4) >= 30`; see Section 9 for the audit's extra run).
- **Large girth-5/6 lower bounds that stay one-encoder bounds in this bundle (4):** `n(3,4,6) >= 46`, `n(3,5,6) >= 48`, `n(5,6,5) >= 64`, `n(4,5,6) >= 61` (only the first order of each — `38, 40, 52, 55` — is refuted in this bundle by `mc_encoder_p2.py`, a variant of the second encoder).

## 7. Complete Run Table (`out/results.jsonl`, All 89 Entries)

| Tag | Goal | Instance | Family | Encoder | Result | Wall (s) | CPU (s) | Check (s) | Proof (MB) | Proof bytes | DRAT | CNF SHA-256 (12) | Proof SHA-256 (12) |
|---|---|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|
| `h1_5_8_4_n38_audit` | H1 | (5,8,4) n=38 | audit | `mc_encoder_plus.py` | UNSAT | 3135.69 | 3135.27 | 3578.45 | 1382.4 | 1,382,394,106 | VERIFIED | `9d000d02303f` | `593813db269c` |
| `h1_6_7_4_n39_audit_cnc_c00` | H1 | (6,7,4) n=39 | audit | `mc_encoder_plus.py` | UNKNOWN | 1800.06 | 1732.88 | 0.00 | 0.0 | 0 | — | `a54358fcccb2` | `—` |
| `h1_6_7_4_n39_audit_cnc_c01` | H1 | (6,7,4) n=39 | audit | `mc_encoder_plus.py` | UNKNOWN | 1800.15 | 1527.26 | 0.00 | 0.0 | 0 | — | `3521b0db9e8f` | `—` |
| `h1_1_3_8_n26_audit` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNKNOWN | 10800.04 | 10470.76 | 0.00 | 0.0 | 0 | — | `92c007febc13` | `—` |
| `h1_1_5_6_n28_audit` | H1 | (1,5,6) n=28 | audit | `mc_encoder_walk.py` | UNKNOWN | 10800.06 | 10473.98 | 0.00 | 0.0 | 0 | — | `e682a9ef7309` | `—` |
| `h1_6_7_4_n39_audit` | H1 | (6,7,4) n=39 | audit | `mc_encoder_plus.py` | UNKNOWN | 10800.12 | 10469.36 | 0.00 | 0.0 | 0 | — | `45538a5d9d65` | `—` |
| `h1_6_7_4_n39_audit_cnc_c04` | H1 | (6,7,4) n=39 | audit | `mc_encoder_plus.py` | UNKNOWN | 187.49 | 187.44 | 0.00 | 0.0 | 0 | — | `8d78845e56c7` | `—` |
| `h1_6_7_4_n39_audit_cnc_c05` | H1 | (6,7,4) n=39 | audit | `mc_encoder_plus.py` | UNKNOWN | 187.48 | 187.43 | 0.00 | 0.0 | 0 | — | `f9d780c2ad5d` | `—` |
| `h1_6_7_4_n39_audit_cnc_c03` | H1 | (6,7,4) n=39 | audit | `mc_encoder_plus.py` | UNKNOWN | 187.59 | 187.51 | 0.00 | 0.0 | 0 | — | `1f82889a6a35` | `—` |
| `h1_6_7_4_n39_audit_cnc_c02` | H1 | (6,7,4) n=39 | audit | `mc_encoder_plus.py` | UNKNOWN | 670.91 | 670.78 | 0.00 | 0.0 | 0 | — | `49be8c86eb3e` | `—` |
| `h2_3_7_4_n30_bundle_cnc_c00` | H2 | (3,7,4) n=30 | bundle | `encoder.py` | UNSAT | 0.03 | 0.03 | 0.23 | 0.0 | 29,135 | VERIFIED | `a3ab7da6e8e5` | `33f20636289f` |
| `h2_3_7_4_n30_bundle_cnc_c01` | H2 | (3,7,4) n=30 | bundle | `encoder.py` | UNSAT | 0.07 | 0.02 | 0.25 | 0.0 | 29,135 | VERIFIED | `2ba4581895a7` | `33f20636289f` |
| `h1_1_5_6_n28_audit_cnc_c00` | H1 | (1,5,6) n=28 | audit | `mc_encoder_walk.py` | UNSAT | 0.12 | 0.08 | 0.45 | 0.1 | 145,854 | VERIFIED | `d699a4d9d52f` | `49a5ca3928b9` |
| `h1_1_5_6_n28_audit_cnc_c04` | H1 | (1,5,6) n=28 | audit | `mc_encoder_walk.py` | UNSAT | 55.58 | 55.56 | 271.28 | 77.2 | 77,243,704 | VERIFIED | `84471f351bf9` | `3c34737851ab` |
| `h1_1_5_6_n28_audit_cnc_c01` | H1 | (1,5,6) n=28 | audit | `mc_encoder_walk.py` | UNSAT | 53.53 | 53.52 | 274.21 | 74.2 | 74,232,194 | VERIFIED | `0fe896955f4c` | `a2cb5b4488b0` |
| `h1_1_5_6_n28_audit_cnc_c02` | H1 | (1,5,6) n=28 | audit | `mc_encoder_walk.py` | UNSAT | 46.13 | 46.09 | 285.48 | 62.6 | 62,615,328 | VERIFIED | `2980ea9dedca` | `d1f9cede359e` |
| `h1_1_5_6_n28_audit_cnc_c03` | H1 | (1,5,6) n=28 | audit | `mc_encoder_walk.py` | UNSAT | 109.04 | 108.99 | 384.05 | 159.6 | 159,590,494 | VERIFIED | `c9202b44477d` | `fee745c5f9ea` |
| `h1_1_5_6_n28_audit_cnc_c06` | H1 | (1,5,6) n=28 | audit | `mc_encoder_walk.py` | UNSAT | 124.54 | 124.52 | 421.10 | 155.9 | 155,863,417 | VERIFIED | `de4df292041b` | `3cd1cb19aab5` |
| `h1_1_5_6_n28_audit_cnc_c05` | H1 | (1,5,6) n=28 | audit | `mc_encoder_walk.py` | UNKNOWN | 600.04 | 599.93 | 0.00 | 0.0 | 0 | — | `d7e5a31ee3cb` | `—` |
| `h1_1_3_8_n26_audit_cnc_c00` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNSAT | 0.12 | 0.06 | 0.47 | 0.1 | 148,785 | VERIFIED | `18458b643e8c` | `cb9dcb173a93` |
| `h1_1_5_6_n28_audit_cnc_c09` | H1 | (1,5,6) n=28 | audit | `mc_encoder_walk.py` | UNKNOWN | 55.01 | 55.00 | 0.00 | 0.0 | 0 | — | `bfc128d5885e` | `—` |
| `h1_1_5_6_n28_audit_cnc_c07` | H1 | (1,5,6) n=28 | audit | `mc_encoder_walk.py` | UNKNOWN | 600.03 | 599.97 | 0.00 | 0.0 | 0 | — | `7b43e22ffa62` | `—` |
| `h1_1_3_8_n26_audit_cnc_c01` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNSAT | 19.64 | 19.59 | 218.10 | 25.3 | 25,326,283 | VERIFIED | `551051fa982c` | `47469b173972` |
| `h1_1_3_8_n26_audit_cnc_c02` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNSAT | 27.73 | 27.68 | 262.25 | 37.5 | 37,455,832 | VERIFIED | `fcfe5071db5a` | `1138b645e6e0` |
| `h1_1_3_8_n26_audit_cnc_c03` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNSAT | 35.04 | 35.03 | 274.36 | 45.9 | 45,863,827 | VERIFIED | `93fbc81b60b6` | `2416e7cde239` |
| `h1_1_5_6_n28_audit_cnc_c08` | H1 | (1,5,6) n=28 | audit | `mc_encoder_walk.py` | UNSAT | 266.89 | 266.80 | 653.02 | 304.4 | 304,440,669 | VERIFIED | `de28dc9ae548` | `789c0e57c17e` |
| `h1_1_3_8_n26_audit_cnc_c04` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNSAT | 20.42 | 20.37 | 227.75 | 29.9 | 29,876,256 | VERIFIED | `c8ee019ea46a` | `80e96a23d187` |
| `h1_1_3_8_n26_audit_cnc_c06` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNSAT | 34.30 | 34.28 | 262.90 | 38.5 | 38,536,686 | VERIFIED | `ce6abb9a472e` | `2e2545df08d2` |
| `h1_1_3_8_n26_audit_cnc_c08` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNSAT | 39.44 | 39.42 | 320.39 | 50.0 | 50,018,410 | VERIFIED | `49738328e41a` | `efbedada1fc8` |
| `h1_1_3_8_n26_audit_cnc_c05` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNSAT | 116.63 | 116.60 | 443.04 | 135.1 | 135,051,106 | VERIFIED | `7e27707d2b74` | `8bb776e49447` |
| `h1_1_3_8_n26_audit_cnc_c09` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNSAT | 48.14 | 48.08 | 327.41 | 53.7 | 53,679,461 | VERIFIED | `72ba31b8349b` | `f395796ef2fc` |
| `h1_1_3_8_n26_audit_cnc_c07` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNSAT | 193.40 | 193.37 | 576.82 | 212.1 | 212,108,091 | VERIFIED | `c0cc26d69e19` | `40747ac70dc6` |
| `h1_1_3_8_n26_audit_cnc_c11` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNKNOWN | 600.05 | 599.91 | 0.00 | 0.0 | 0 | — | `7ebc72197991` | `—` |
| `h1_1_3_8_n26_audit_cnc_c13` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNKNOWN | 195.02 | 194.99 | 0.00 | 0.0 | 0 | — | `d53defe37130` | `—` |
| `h2_3_7_4_n30_bundle_cnc_c02` | H2 | (3,7,4) n=30 | bundle | `encoder.py` | UNSAT | 0.03 | 0.03 | 0.22 | 0.0 | 29,135 | VERIFIED | `bd8e062f434b` | `33f20636289f` |
| `h2_3_7_4_n30_bundle_cnc_c03` | H2 | (3,7,4) n=30 | bundle | `encoder.py` | UNSAT | 0.03 | 0.03 | 0.22 | 0.0 | 29,135 | VERIFIED | `412dcd434c5f` | `33f20636289f` |
| `h2_3_7_4_n30_bundle_cnc_c04` | H2 | (3,7,4) n=30 | bundle | `encoder.py` | UNSAT | 0.03 | 0.03 | 0.27 | 0.0 | 30,877 | VERIFIED | `57001bb845ef` | `3e91feee1202` |
| `h2_3_7_4_n30_bundle_cnc_c05` | H2 | (3,7,4) n=30 | bundle | `encoder.py` | UNSAT | 0.03 | 0.02 | 0.22 | 0.0 | 30,877 | VERIFIED | `1f5b69cf9d77` | `3e91feee1202` |
| `h1_1_3_8_n26_audit_cnc_c12` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNSAT | 258.22 | 258.15 | 559.62 | 262.5 | 262,537,306 | VERIFIED | `6b2947755c29` | `aa05379abb01` |
| `h2_3_7_4_n30_bundle_cnc_c08` | H2 | (3,7,4) n=30 | bundle | `encoder.py` | UNSAT | 0.04 | 0.03 | 0.22 | 0.0 | 29,988 | VERIFIED | `b9463e259bd0` | `de6976bc0ae0` |
| `h2_3_7_4_n30_bundle_cnc_c09` | H2 | (3,7,4) n=30 | bundle | `encoder.py` | UNSAT | 0.03 | 0.02 | 0.22 | 0.0 | 29,988 | VERIFIED | `5b97c9be384a` | `de6976bc0ae0` |
| `h2_3_7_4_n30_bundle_cnc_c10` | H2 | (3,7,4) n=30 | bundle | `encoder.py` | UNSAT | 0.03 | 0.03 | 0.22 | 0.0 | 29,988 | VERIFIED | `e77b58cb7162` | `de6976bc0ae0` |
| `h2_3_7_4_n30_bundle_cnc_c11` | H2 | (3,7,4) n=30 | bundle | `encoder.py` | UNSAT | 0.03 | 0.02 | 0.22 | 0.0 | 29,988 | VERIFIED | `bace27b58f6f` | `de6976bc0ae0` |
| `h2_3_7_4_n30_bundle_cnc_c12` | H2 | (3,7,4) n=30 | bundle | `encoder.py` | UNSAT | 0.03 | 0.02 | 0.22 | 0.0 | 29,988 | VERIFIED | `0fe595a616e8` | `de6976bc0ae0` |
| `h2_3_7_4_n30_bundle_cnc_c13` | H2 | (3,7,4) n=30 | bundle | `encoder.py` | UNSAT | 0.03 | 0.02 | 0.17 | 0.0 | 29,988 | VERIFIED | `af93add041e5` | `de6976bc0ae0` |
| `h2_3_7_4_n30_bundle_cnc_c14` | H2 | (3,7,4) n=30 | bundle | `encoder.py` | UNSAT | 17.83 | 17.77 | 12.13 | 29.4 | 29,395,255 | VERIFIED | `e855359a58e6` | `9ce0625e0f67` |
| `h1_1_3_8_n26_audit_cnc_c10` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNSAT | 341.01 | 340.93 | 668.72 | 314.4 | 314,373,128 | VERIFIED | `d694b092ac64` | `a1ebf28e0988` |
| `h2_3_7_4_n30_bundle_cnc_c06` | H2 | (3,7,4) n=30 | bundle | `encoder.py` | UNSAT | 496.15 | 496.10 | 411.24 | 608.7 | 608,677,949 | VERIFIED | `b28e97a821a0` | `ffd896f0460c` |
| `h2_3_7_4_n30_bundle_cnc_c07` | H2 | (3,7,4) n=30 | bundle | `encoder.py` | UNSAT | 756.81 | 756.71 | 611.67 | 830.9 | 830,851,793 | VERIFIED | `3162cb84931e` | `0cc1f790791b` |
| `h1_1_3_8_n26_audit_cnc_c11_r2` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNSAT | 634.18 | 634.07 | 1053.15 | 676.4 | 676,395,989 | VERIFIED | `7ebc72197991` | `f23b0d85fc3a` |
| `h2_3_7_4_n30_bundle_cnc_c15` | H2 | (3,7,4) n=30 | bundle | `encoder.py` | UNSAT | 46.73 | 46.68 | 26.95 | 62.8 | 62,815,581 | VERIFIED | `8b1332288b7a` | `e37afb83d214` |
| `h2_5_7_4_n36_bundle_cnc_c00` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 0.07 | 0.04 | 0.32 | 0.0 | 48,100 | VERIFIED | `9cbbd9a92871` | `d9c985a542dc` |
| `h2_5_7_4_n36_bundle_cnc_c01` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 0.07 | 0.04 | 0.32 | 0.0 | 48,100 | VERIFIED | `5dbe0628e492` | `d9c985a542dc` |
| `h2_5_7_4_n36_bundle_cnc_c02` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 0.06 | 0.03 | 0.27 | 0.0 | 48,100 | VERIFIED | `855d7d9baabe` | `d9c985a542dc` |
| `h2_5_7_4_n36_bundle_cnc_c03` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 0.07 | 0.04 | 0.27 | 0.0 | 48,100 | VERIFIED | `29fc33927541` | `d9c985a542dc` |
| `h2_5_7_4_n36_bundle_cnc_c04` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 0.07 | 0.04 | 0.32 | 0.1 | 50,420 | VERIFIED | `6f03108c3ee8` | `8b14d89cac38` |
| `h2_5_7_4_n36_bundle_cnc_c05` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 0.13 | 0.08 | 0.32 | 0.1 | 50,420 | VERIFIED | `39c5f6c098ba` | `8b14d89cac38` |
| `h1_1_3_8_n26_audit_cnc_c14_r2` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNKNOWN | 1800.01 | 1787.38 | 0.00 | 0.0 | 0 | — | `47a305092ccf` | `—` |
| `h1_1_3_8_n26_audit_cnc_c13_r2` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNSAT | 946.64 | 946.44 | 1712.32 | 988.0 | 988,024,754 | VERIFIED | `d53defe37130` | `a1851d298691` |
| `h2_5_7_4_n36_bundle_cnc_c08` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 0.07 | 0.05 | 0.40 | 0.0 | 49,271 | VERIFIED | `c68f175e8154` | `4676c577add6` |
| `h2_5_7_4_n36_bundle_cnc_c09` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 0.07 | 0.05 | 0.37 | 0.0 | 49,271 | VERIFIED | `2f981616f933` | `4676c577add6` |
| `h2_5_7_4_n36_bundle_cnc_c10` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 0.07 | 0.06 | 0.35 | 0.0 | 49,271 | VERIFIED | `745cec621ed1` | `4676c577add6` |
| `h2_5_7_4_n36_bundle_cnc_c11` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 0.07 | 0.05 | 0.37 | 0.0 | 49,271 | VERIFIED | `6f6c99bafb24` | `4676c577add6` |
| `h2_5_7_4_n36_bundle_cnc_c12` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 0.07 | 0.05 | 0.32 | 0.0 | 49,271 | VERIFIED | `3cafebe360b3` | `4676c577add6` |
| `h2_5_7_4_n36_bundle_cnc_c13` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 0.07 | 0.04 | 0.38 | 0.0 | 49,271 | VERIFIED | `ddd0cf077ea8` | `4676c577add6` |
| `h2_5_7_4_n36_bundle_cnc_c14` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 44.20 | 30.38 | 23.87 | 27.0 | 27,010,672 | VERIFIED | `9ad68aa9b722` | `cc14df353987` |
| `h1_1_3_8_n26_audit_cnc_c15_r2` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNKNOWN | 1800.02 | 1748.24 | 0.00 | 0.0 | 0 | — | `c7a8bb1dbce6` | `—` |
| `h2_5_7_4_n36_bundle_cnc_c15` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 21.86 | 20.24 | 18.42 | 21.3 | 21,318,205 | VERIFIED | `722b5df0f241` | `d522ed6d6160` |
| `h2_5_7_4_n36_bundle_cnc_c06` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 672.18 | 643.95 | 475.88 | 475.7 | 475,696,976 | VERIFIED | `7d0f61511f5a` | `b6d293eeeba3` |
| `h1_1_3_8_n26_audit_cnc_c14_s0` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNSAT | 156.75 | 156.15 | 450.89 | 141.4 | 141,442,466 | VERIFIED | `5b085f90cc3b` | `80baa3098f03` |
| `h1_1_3_8_n26_audit_cnc_c14_s1` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNSAT | 120.92 | 120.86 | 472.31 | 149.1 | 149,070,155 | VERIFIED | `386329e0593b` | `437362908548` |
| `h2_5_7_4_n36_bundle_cnc_c07` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNKNOWN | 1800.04 | 1731.66 | 0.00 | 0.0 | 0 | — | `5da611a86a77` | `—` |
| `h1_1_3_8_n26_audit_cnc_c14_s3` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNKNOWN | 1200.02 | 1199.93 | 0.00 | 0.0 | 0 | — | `d64f2bdc70de` | `—` |
| `h1_1_3_8_n26_audit_cnc_c14_s2` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNSAT | 495.15 | 495.06 | 904.99 | 464.7 | 464,663,886 | VERIFIED | `70f0a82a4118` | `bdaa8e0b40a7` |
| `h1_1_3_8_n26_audit_cnc_c15_s1` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNKNOWN | 90.42 | 90.36 | 0.00 | 0.0 | 0 | — | `6fe63693b2d7` | `—` |
| `h1_1_3_8_n26_audit_cnc_c15_s0` | H1 | (1,3,8) n=26 | audit | `mc_encoder_walk.py` | UNKNOWN | 280.59 | 280.52 | 0.00 | 0.0 | 0 | — | `350fc20e3540` | `—` |
| `h2_7_9_4_n48_bundle` | H2 | (7,9,4) n=48 | bundle | `encoder.py` | UNKNOWN | 2795.42 | 2768.97 | 0.00 | 0.0 | 0 | — | `1091e1ddbc02` | `—` |
| `h2_3_7_4_n30_audit` | H2 | (3,7,4) n=30 | audit | `mc_encoder_plus.py` | UNKNOWN | 2819.43 | 2792.88 | 0.00 | 0.0 | 0 | — | `1b9d84d8e2ef` | `—` |
| `h2_5_7_4_n36_bundle_cnc_c07_s2` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 378.56 | 378.50 | 281.34 | 306.1 | 306,051,126 | VERIFIED | `e0ef9760adc0` | `1c07cb86a508` |
| `h4_3_4_6_n38_p2` | H4 | (3,4,6) n=38 | second (variant) | `mc_encoder_p2.py` | UNSAT | 0.47 | 0.44 | 1.62 | 5.8 | 5,794,281 | VERIFIED | `dd03edfdb037` | `bbd445fdce91` |
| `h4_3_5_6_n40_p2` | H4 | (3,5,6) n=40 | second (variant) | `mc_encoder_p2.py` | UNSAT | 0.52 | 0.49 | 1.62 | 6.6 | 6,646,877 | VERIFIED | `be1839b9edd8` | `833f160ec81a` |
| `h4_5_6_5_n52_p2` | H4 | (5,6,5) n=52 | second (variant) | `mc_encoder_p2.py` | UNSAT | 1.37 | 1.33 | 3.05 | 9.6 | 9,593,007 | VERIFIED | `e0d47ff61c67` | `c40219c089a7` |
| `h4_4_5_6_n55_p2` | H4 | (4,5,6) n=55 | second (variant) | `mc_encoder_p2.py` | UNSAT | 1.37 | 1.33 | 4.54 | 18.2 | 18,165,225 | VERIFIED | `eb65e79d1f6c` | `a6775abd6a98` |
| `h2_5_7_4_n36_bundle_cnc_c07_s1` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 417.00 | 416.95 | 287.94 | 333.1 | 333,123,299 | VERIFIED | `7114cb884f6e` | `634fef1cd809` |
| `h2_5_7_4_n36_bundle_cnc_c07_s0` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNKNOWN | 900.04 | 899.87 | 0.00 | 0.0 | 0 | — | `0c02e842bfda` | `—` |
| `h2_5_7_4_n36_bundle_cnc_c07_s3` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNSAT | 588.61 | 588.47 | 383.11 | 486.1 | 486,148,781 | VERIFIED | `f3c3702e4487` | `ac11bd678996` |
| `h2_4_6_4_n30_bundle` | H2 | (4,6,4) n=30 | bundle | `encoder.py` | UNSAT | 376.40 | 376.33 | 318.30 | 408.5 | 408,468,754 | VERIFIED | `9eada6c6e5ac` | `f5f12354bc8d` |
| `h2_5_7_4_n36_bundle_cnc_c07_s0_t0` | H2 | (5,7,4) n=36 | bundle | `encoder.py` | UNKNOWN | 141.83 | 141.80 | 0.00 | 0.0 | 0 | — | `065aa4e07908` | `—` |
| `h2_2_5_6_n35_bundle` | H2 | (2,5,6) n=35 | bundle | `encoder.py` | UNKNOWN | 860.82 | 860.67 | 0.00 | 0.0 | 0 | — | `c8be6ca82f1e` | `—` |

## 8. Execution Notes, Directory Inventory, and Integrity

- **Driver restarts and missing early files:** The driver was started **three times** with changed files (`out/driver.log` lines `1`, `31`, and `194` at `2026-12-01T04:40:41Z`, `2026-12-01T07:44:01Z`, and `2026-12-01T10:03:32Z`, each restart following a signal 15):
  - Start 1 (`2026-12-01T04:40:41Z` to `2026-12-01T07:43:50Z`, `out/driver.log:1`): wrote **10 records** (lines `1..10` of `out/results.jsonl`: `h1_5_8_4_n38_audit` through `h1_6_7_4_n39_audit_cnc_c02`, including the `(5,8,4)` order-38 refutation, the three 3-hour H1 standalone timeouts, and six cubes `c00..c05` of `(6,7,4)` at `39`).
  - Start 2 (`2026-12-01T07:44:01Z` to `2026-12-01T10:03:32Z`, `out/driver.log:31`): wrote **68 records** (lines `11..78`: `h2_3_7_4_n30_bundle_cnc_c00` through `h2_3_7_4_n30_audit`).
  - Start 3 (`2026-12-01T10:03:32Z` to `2026-12-01T10:29:15Z`, `out/driver.log:194`): wrote **11 records** (lines `79..89`: `h2_5_7_4_n36_bundle_cnc_c07_s2` through `h2_2_5_6_n35_bundle`, including the four H4 runs and `h2_4_6_4_n30_bundle`).
  - The versions of `src/run_tranche.py`, `src/make_queue.py`, and `src/queue.jsonl` used before `07:44 UTC` — which wrote the first 10 records, among them the record of `n(5,8,4)` at order `38` (`h1_5_8_4_n38_audit`) — are **not in the bundle** (the files in `src/` were last modified at `07:43:17`, `07:43:43`, and `07:43:50 UTC`).
  - `src/queue.jsonl` is not the final queue either: **15 records** (the four `_r2` re-runs and the eleven `_s*`/`_t0` sub-cubes) have no job line in it; `h2_4_6_4_n30_bundle` ran with a `900 s` limit (`out/driver.log:211`, record) where `src/queue.jsonl` says `7200 s`; and the four H4 runs ran with `600 s` where `src/queue.jsonl` says `3600 s`.
- **Misleading `CNC_COMPLETE` log lines (`out/driver.log` lines `58, 94`):** `src/run_tranche.py` printed `CNC_COMPLETE ...: all 16 cubes resolved (sat=False)` when fail-fast abandoned the `(1,5,6)` and `(1,3,8)` partitions after an `UNKNOWN` cube (6 and 10 cubes had been refuted at those moments; no record is derived from that log line).
- **Separated solver times and wall-clock limits under load:** the `64` checked refutations took `11,100.61 s` of solver wall-clock time (`11,053.51 s` solver CPU time) and `17,471.90 s` of `drat-trim` checking (`9,471,803,056` bytes total proofs; `26` of the `64` closed by unit propagation on the input formula); the `25` runs without an answer (`13` at wall-clock limits, `12` stopped by signal 15) took another `53,772.69 s` wall-clock (`52,259.48 s` solver CPU). Time limits are wall-clock seconds on a loaded machine (`host_load_start` up to `29.51`): for example, the three `10,800 s` H1 standalone runs received `10,469.36 s`, `10,473.98 s`, and `10,470.76 s` of solver CPU time, and cubes `c00` and `c01` of `(6,7,4)` received `1,732.88 s` and `1,527.26 s` of `1,800 s`.
- **Witness files (`certs/`):** The four witness files `certs/witness_adg3_5_8_4_n40.json` (`b7ec2a284ed4` here vs `5c3f73a39fac` in `../followup/certs/`), `certs/witness_jj25_6_7_4_n40.json` (`3da1cc1b53dd` here vs `42b48b042299` in `../followup/certs/`), `certs/witness_Mzg_1_5_6_n30.json` (`5576aa8e77a5` here vs `17eb0d7f3721` in `../followup/certs/`), `certs/witness_Mzg_1_3_8_n28.json` (`ffd19c5b81c5` here vs `10c38bc5ff5c` in `../followup/certs/`) are the same graphs (edge for edge and arc for arc) as the files of the same names in `../followup/certs/`, but not the same bytes (different metadata fields and therefore different SHA-256 digests; the digests in the table identify this bundle's files). Only `certs/cayley_2_7_4_n28.json` (`533b68de920f`) is byte-identical to `../table-entries/certs/cayley_2_7_4_n28.json`.
- **Report generation:** `REPORT.md` and `RESEARCH_REPORT.md` are generated programmatically by `src/build_reports.py` from `out/results.jsonl`, `out/*_meta.json`, `out/h0_verification.json`, `out/p2_equiv.log`, `out/driver.log`, `out/jobs/*/{solver.log,drat.log}`, `src/queue.jsonl`, `certs/`, and (for Section 9 / After the Audit) `audit/out/`.
- **Directory inventory:**
  - `REPORT.md`, `RESEARCH_REPORT.md`, `CHECKSUMS.sha256` (SHA-256 manifest of every file in this bundle outside `audit/`).
  - `src/`: eleven unchanged encoders/verifiers/helpers (`encoder.py`, `encoder_r1_high_g.py`, `mc_encoder.py`, `mc_encoder_plus.py`, `mc_encoder_walk.py`, `mc_encoder_p2.py`, `verifier.py`, `verify_witness_bruteforce.py`, `mc_graph.py`, `canon.py`, `cnc.py`), driver and queue scripts (`run_tranche.py`, `driver.sh`, `make_queue.py`, `queue.jsonl`, `enqueue_rem_cubes.py`, `subsplit_cubes.py`, `prebuilt_3_7_4_n30_bundle_cnc_meta.json`, `prebuilt_5_7_4_n36_bundle_cnc_meta.json`, `build_h0_witnesses.py`, `micro_trial.py`, `test_p2_equiv.py`), and report scripts (`build_reports.py`, `render_tranche_reports.py`, `generate_final_summary.py`).
  - `out/`: `results.jsonl` (`89` JSON lines), `driver.log`, `h0_verification.json`, `micro_trial.log`, `p2_equiv.log`, eight `*_cnc*_meta.json` partition files, and `jobs/<tag>/{enc.log,solver.log,drat.log}` for all `89` runs.
  - `certs/`: the five explicit upper-bound graph files verified in Section 2.
  - `audit/`: read-only referee audit report (`audit/AUDIT.md`), scripts (`audit/src/`), prior-art search logs (`audit/prior_art/`), and check/replay/extra-run outputs (`audit/out/`).

## 9. After the Audit (The Audit's Work, Not This Session's)

After this session closed, a referee audit (`audit/AUDIT.md`, finished 2026-12-01) checked the records, regenerated all formulas, replayed proofs on two other machines with `kissat 4.0.4` and `drat-trim` built for the audit, audited `mc_encoder_p2.py`, and ran extra second-encoder computations. **Everything in this section is the audit's work, made outside this session, and is stored under `audit/`.**

- **Records, formulas, and partitions (`audit/out/records_vs_logs.md`, `audit/out/regen_cnf.jsonl`, `audit/out/partitions.md`, `audit/AUDIT.md` Section 3):** all `89` records agree with their logs (`1,452` single checks, `0` failures); all `89` of `89` formulas were regenerated with matching SHA-256, header, and byte count (all `77` cube formulas equal their base formula plus unit clauses); all 8 partition files are exact partitions by truth table, and all 3 refinements are exact partitions of the cubes they replace.
- **Replays with identical proofs (`audit/out/replay.jsonl`, `audit/out/replay_logs/`, `audit/AUDIT.md` Section 4):** **30 of 30** replays across **29 of the 64** refutations produced the exact same formula SHA-256, exact same conflict count, and byte-for-byte identical DRAT proof SHA-256, each accepted (`s VERIFIED`) with the checker counts of the worker's log:
  - `(5,8,4)` at `n = 38` (`h1_5_8_4_n38_audit`, `mc_encoder_plus.py`): replayed on **two machines** (`2044.98 s` CPU solve / `2356.60 s` check (audit host 1), `730.58 s` CPU solve / `811.26 s` check (audit host 2)), both reproducing the `1,382,394,106`-byte proof (`593813db269c`, `10,514,883` conflicts).
  - `(3,7,4)` at `n = 30` (`encoder.py`, Option Set A): all **16 of 16** cubes replayed with identical proofs and accepted.
  - `(4,6,4)` at `n = 30` (`h2_4_6_4_n30_bundle`, `encoder.py`): replayed with identical `408,468,754`-byte proof (`f5f12354bc8d`) and accepted.
  - H4 runs (`mc_encoder_p2.py`): all **4 of 4** replayed with identical proofs and accepted.
  - Partial-cover cubes: **7** cubes replayed and accepted (the remaining 35 cubes of partial covers, which are not claims, were not replayed; the 25 runs without an answer were not re-run).
- **Verdict and soundness tests on `mc_encoder_p2.py` (`audit/AUDIT.md` Section 5; `audit/out/p2_accept.jsonl`, `audit/out/p2_accept_big.jsonl`, `audit/out/p2_enum.jsonl`, `audit/out/p2_cross.jsonl`, `audit/out/p2_enum_mutants.jsonl`, `audit/out/p2_accept_mutant.jsonl`, `audit/out/p2_girth_semantics.json`, `audit/out/p2_core.json`):**
  - **Verdict:** sound for girth `g = 5` and `g = 6` as far as line-by-line reading and tests can show; **not** a separate encoder family (it subclasses `mc_encoder.Formula`, inherits variables, counters, tree, and symmetry breaking, replaces only the cycle clauses, and its 5-cycle clause shares the two-step closed-walk idea with `encoder.py`). Its refutations may count as refutations by the second encoder family in the variant `mc_encoder_p2.py` whose girth clauses were checked against the definition.
  - **Test counts:** acceptance at real parameters across `14` graphs (including `(3,4,6)` at `84`, `(3,5,6)` at `84`, `(5,6,5)` at `150`, `(4,5,6)` at `156`, two graphs non-isomorphic to their converse): **64 of 64** accepted; full labelled model-set comparison against `mc_encoder.py` (`r <= 2`, `n <= 20`, girth 5 and 6): **45 of 45** finished comparisons identical (`287` labelled graphs across `28` of `31` parameter sets; `17` hit caps; `100` of `100` finished `encoder.py` rows matched classes); `r = 3` cross-acceptance across `3` cases: **87 of 87** labelled graphs accepted (complete 3-graph equality at `(3,1,6)` order `30`); girth-clause semantics against brute-force cycle search on arbitrary mixed graphs: **0 mismatches** on **188,934** labelled graphs per girth (`g = 5` and `g = 6`, including all `4,096` graphs on 4 vertices, all `81,922` graphs on 5 vertices with at most 5 used pairs, and all `2,916` 5-cycles; `72,229` cycle-free for `g = 5` and `69,857` for `g = 6` all accepted; `3,600` verdicts cross-checked with `kissat`, `0` disagreements); weakened and strengthened mutants detected (`0` mismatches against expected mutant verdicts in girth semantics; `4` of `6` acceptance mutant tests rejected).
  - **Upper-bound acceptance at the claimed girth-4 orders (`audit/out/accept_primary_at_claimed_orders.jsonl`, `audit/out/accept_plus.jsonl`, `audit/AUDIT.md` Section 7):** **24 of 24** accepted for `encoder.py` (`(3,7,4)` at `32`, `(4,6,4)` at `32`, `(5,8,4)` at `40`) and **18 of 18** accepted for `mc_encoder_plus.py` (those three plus `(6,7,4)` at `40`).
- **Audit's extra runs with the second encoder (`audit/out/extra.jsonl`, `audit/out/extra_logs/`, `audit/out/extra_3_7_4_n30_partition.json`, `audit/AUDIT.md` Section 4):**
  - **`(4,6,4)` at order `30` (`mc_encoder_plus.py`, `root=eb`, `lex=XT`):** one run on the second audit machine (`127,862` vars, `271,390` clauses, CNF SHA-256 `dd29174ce86d`): UNSAT in `780.10` CPU s (`12,671,869` conflicts), proof **`1,565,262,935` bytes** (SHA-256 `610a88c24176`), accepted (`s VERIFIED`) by `drat-trim` in `718.72 s`. Made once, on one machine; nobody outside the audit has repeated it.
  - **`(3,7,4)` at order `30` (`mc_encoder_plus.py`, `root=eb`, `lex=XT`, base CNF SHA-256 `1b9d84d8e2ef`):** partitioned into **7 cubes** on five split variables (`457, 1075, 77, 515, 1076`), verified an exact partition by truth table (`refuted_cubes_form_an_exact_partition = True`); **all 7 of 7 cubes** were refuted UNSAT and accepted (`s VERIFIED`) by `drat-trim` (one intermediate cube `[-457, -1075]` was stopped after `1818.82` CPU s and replaced by its sub-cubes). **5 of the 7** cubes were repeated on the other audit host with byte-for-byte identical proofs. Nobody outside the audit has repeated them.
- **What these extra runs would add if counted:** these extra runs are the audit's runs, made outside this session. Within this bundle alone, `n(3,7,4) = 32` and `n(4,6,4) >= 31` rest on one encoder family (`encoder.py`, Option Set A) at order `30`. If the audit's extra runs are counted alongside this bundle and `table-entries`, then both **`n(3,7,4) = 32`** and **`n(4,6,4) >= 31`** have **both encoder families at every admissible order** (order `30` refuted by one encoder in this session and by the second encoder in the audit; order `31` of `(4,6,4)` was not run by anyone).
