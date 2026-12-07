# Independent Cross-Provider Blind Audit: Tranche `session_4` (`mixed-cages-open-entries`)

- **Check Type:** Independent second check (separate reviewer from the session that produced the records)
- **Audit Date:** 2026-12-01
- **Target Directory:** `continuations/session_4/`
- **Publication Note:** All three minor editorial nits listed in Section 4 were applied when staging `continuations/session_4/` into this repository.

---

## 1. Executive Verdict Summary

| Audit Area / Claim | Verdict | Notes |
|---|---|---|
| `CHECKSUMS.sha256` cryptographic byte verification (`sha256sum -c`) | **PASS** | `sha256sum -c CHECKSUMS.sha256 --quiet` exited `0` on all **255/255** manifest entries; all 11 `src/` encoder/verifier SHA-256s match `REPORT.pdf`, `RESEARCH_REPORT.pdf`, and `session_3/REPORT.pdf` verbatim. |
| `out/results.jsonl` vs. `out/jobs/*/drat.log` & `solver.log` integrity | **PASS** | All 78 records verified: 51 DRAT-verified UNSAT, 3 UNSAT with interrupted `drat-trim` (`drat_rc=-15`, empty `drat.log`, excluded), 24 `UNKNOWN` (excluded). Every aggregate byte/wall/CPU/drat sum in `REPORT.pdf` matches to the exact last digit. |
| **Headline:** `n(5,7,4) = 38` (one encoder family at order `36`; safe two-encoder bound `n(5,7,4) >= 36`) | **PASS** | 22-cube Boolean partition independently proved tautological & disjoint; identical base CNF SHA-256 (`75e027335934...`) across `session_3` (18 cubes) and `session_4` (4 cubes); all 4 new cubes verified in `drat.log`/`solver.log`/`enc.log`; `certs/witness_jj25_5_7_4_n38.json` independently verified from scratch (exact `n=38`, `(5,7)`-regular, exact mixed girth `4`). |
| **J1:** Dual-encoder closure of `n(3,4,6) >= 46`, `n(3,5,6) >= 48`, `n(5,6,5) >= 64`, `n(4,5,6) >= 61` | **PASS WITH CAVEATS** | All 16 remaining admissible orders DRAT-verified UNSAT via `mc_encoder_p2.py` and properly attributed to the second-family variant. **Caveat (scope, disclosed in prior audit):** at girth 6, `mc_encoder_p2.py`'s 5-cycle encoding shares the two-step closed-walk idea with `encoder.py`, and full model-set equivalence was only tested up to `r <= 2, n <= 20` (per `session_3/audit/AUDIT.md` §5.2/§5.6). |
| **J5:** `n(3,7,4) = 32` (`7/7` second-encoder cubes at order `30` replayed) | **PASS** | 7-cube partition independently proved tautological & disjoint; all 7 cubes match `session_3/audit/out/extra.jsonl` byte-for-byte in proof bytes, proof SHA-256, CNF SHA-256, and conflict counts. |
| **J7:** `n(4,6,4) >= 31` (second-encoder order `30` standalone replayed) | **PASS** | Matches `session_3/audit/out/extra.jsonl` byte-for-byte (`1,565,262,935` bytes, proof SHA-256 `610a88c24176...`, `12,671,869` conflicts). Order `31` (`UNKNOWN`) properly excluded. |
| **J8:** `n(8,9,4) >= 51` (one encoder family at order `50`; safe two-encoder bound `n(8,9,4) >= 50`) | **PASS** | `j8_8_9_4_n50_primary_run` verified UNSAT (`1,770,677` conflicts, `573.78 s` CPU, `283,938,105` proof bytes, `s VERIFIED`). Lower orders `38..49` confirmed across `table-entries` + `followup`. Interrupted `(4,1,5)` n=32 and all `UNKNOWN` orders properly excluded. |
| Wording, scope, published-vs-new attribution, zero overclaiming | **PASS** | Zero mathematical errors, zero spin, zero overclaiming. One-encoder vs. two-encoder segregation is strict and accurate. Three minor non-blocking editorial nits noted in §4. |

**Overall Audit Verdict:** **PASS (with explicit J1 girth-6 `mc_encoder_p2.py` scope qualifier)** — all 255/255 SHA-256 checksums, mathematical, logical, witness, Boolean partition, DRAT/solver log, and wording checks pass cleanly.

---

## 2. Audit Methodology

- **Read and cross-checked in full:** `REPORT.pdf`, `RESEARCH_REPORT.pdf`, `CHECKSUMS.sha256` (`sha256sum -c CHECKSUMS.sha256` verified `255/255 OK`, exit `0`), `out/results.jsonl` (all 78 records), `certs/witness_jj25_5_7_4_n38.json` (all 1,459 lines), `out/j2_5_7_4_n36_primary_cnc_meta.json`, `out/j5_3_7_4_n30_audit7_cnc_meta.json`, `out/j3_1_3_8_n26_second_cnc_refined7_meta.json`, `out/j6_6_7_4_n39_second_cnc3_meta.json`, `out/witnesses_verification.json`, `out/micro_trial.log`, `out/driver.log`, `src/run_tranche.py`, `src/build_reports.py`, `src/fill_cpu_from_logs.py`, `src/build_witnesses.py`, `src/make_queue.py`, `src/subsplit_cubes.py`, `src/queue.jsonl`, `src/queue_initial.jsonl`, `src/driver.sh`, `src/mc_encoder.py`, and `src/mc_encoder_plus.py`.
- **Logs inspected:** All 54 `out/jobs/*/drat.log` files (51 verified + 3 interrupted), plus `solver.log` and `enc.log` across J1 (hardest orders), J2 (all 4 cubes), J5 (all 7 cubes), J7 (replay), and J8 (`(8,9,4)` n=50 and interrupted `(4,1,5)` n=32).
- **Cross-tranche provenance inspected:** `session_3/out/results.jsonl`, `session_3/audit/out/extra.jsonl`, `session_3/audit/out/extra_3_7_4_n30_partition.json`, `session_3/audit/AUDIT.md`, `table-entries/REPORT.pdf`, `table-entries/audit/AUDIT.md`, and `followup/REPORT.pdf`.

---

## 3. Claim-by-Claim Verification

### 3.1 Run Accounting & DRAT Log Integrity — **PASS**
Across all **78** records in `out/results.jsonl`:
- **51 DRAT-verified `UNSAT` runs** (`16` J1 + `4` J2 + `7` J5 + `1` J7 + `1` J8 + `22` J3):
  - Every single one of the 51 corresponding `out/jobs/<tag>/drat.log` files contains `s VERIFIED`, zero errors, `drat_rc == 0`, `drat_formula_matches == true`, `drat_proof_bytes_match == true`, and exact matching variable count, clause count, and proof byte length.
  - Independent summation across all 51 records matches `REPORT.pdf` line 10 to the exact last digit:
    - Proof bytes: `365,330,393` (J1) + `1,255,500,343` (J2) + `5,711,273,708` (J5) + `1,565,262,935` (J7) + `283,938,105` (J8) + `8,245,554,436` (J3) = **`17,426,859,920`** bytes.
    - Wall-clock solve time: `318.78 + 1715.76 + 7690.21 + 2126.87 + 695.29 + 10215.36` = **`22,762.27 s`**.
    - Solver CPU time: `318.14 + 1715.42 + 7689.31 + 2126.62 + 573.78 + 10005.21` = **`22,428.48 s`**.
    - `drat-trim` time: `935.78 + 1449.63 + 9029.55 + 2392.30 + 378.89 + 20464.55` = **`34,650.70 s`**.
- **3 unverified `UNSAT` runs (interrupted `drat-trim` at 6.5 h cutoff — excluded from all claims):**
  - `j3_1_3_8_n26_second_cnc_refined6_i41_s1` (`solve_sec=350.93`, `cpu=322.37`, `drat_sec=390.18`, `drat_rc=-15`)
  - `j3_1_3_8_n26_second_cnc_refined6_i41_s2` (`solve_sec=358.33`, `cpu=301.78`, `drat_sec=169.83`, `drat_rc=-15`)
  - `j8_4_1_5_n32_primary_run` (`solve_sec=1785.73`, `cpu=1489.87`, `drat_sec=1807.22`, `drat_rc=-15`; `solver.log` shows `10,446,383` conflicts, `c exit 20`)
  - All three have empty `drat.log` (manifest SHA-256 `e3b0c44298fc...`), `drat_verified: false`, `drat_verdict: "NO_VERDICT"`, and exact sums `2494.99 s` wall / `2114.02 s` CPU / `2367.23 s` interrupted `drat-trim` (exact match to `REPORT.pdf` line 12). None is counted toward any bound.
- **24 `UNKNOWN` runs (excluded from all claims):**
  - 23 solver wall-limit exits (`solver_rc=0`) + 1 driver-cutoff exit (`j3_..._i41_s3`, `solver_rc=-15`).
  - Independent summation matches `REPORT.pdf` line 13 exactly: **`27,518.10 s`** wall, **`25,795.88 s`** CPU.
- **Encoder/verifier provenance:** All 11 `src/` encoder/verifier SHA-256 hashes listed in `REPORT.pdf` lines 149–159 and `RESEARCH_REPORT.pdf` lines 21–31 match `CHECKSUMS.sha256` and `session_3/REPORT.pdf` verbatim.

### 3.2 Headline Claim: `n(5,7,4) = 38` (One Encoder Family at Order `36`; Safe Two-Encoder Bound `>= 36`) — **PASS**
1. **Lower orders (`30, 32, 34`) & parity (`37`):** Confirmed refuted by both encoder families in `table-entries/REPORT.pdf`; `n = 37` is impossible because `r = 5` is odd (`r * n` must be even).
2. **Base CNF identity at order `36`:** Base formula generated by `encoder.py` Option A (`60,350` variables, `235,165` clauses) has identical SHA-256 `75e0273359348a89e86cc89ec2e38c3ce7e1f323d607d9165c63f3e02474f79b` across `session_3/out/results.jsonl`, `out/j2_5_7_4_n36_primary_cnc_meta.json`, and all 4 J2 `enc.log` / `results.jsonl` records.
3. **22-cube Boolean partition tautology (independently proved):**
   Let $T_1 = (26, 656, 1541)$, $T_2 = (60, 691, 1542)$, $T_3 = (99, 732, 1753)$, $T_4 = (131, 767, 1754)$. For any triple $(a,b,c)$, the 4 clauses $\{a\}$, $\{\neg a, b\}$, $\{\neg a, \neg b, c\}$, $\{\neg a, \neg b, \neg c\}$ form an exact disjoint Boolean partition (complete decision tree) of $\{0,1\}^3$.
   - The 4 variable triples are pairwise disjoint.
   - Level 1–2 (`T_1 × T_2`) yields 16 disjoint leaves partitioning $\{0,1\}^6$.
   - Leaf 7 (`[-26, 656, -60, -691, -1542]`) is partitioned 4-way on $T_3$ into `s0` (`[..., 99]`), `s1` (`[..., -99, 732]`), `s2` (`[..., -99, -732, 1753]`), `s3` (`[..., -99, -732, -1753]`).
   - Branch `s0` is partitioned 4-way on $T_4$ into `t0` (`[..., 99, 131]`), `t1` (`[..., 99, -131, 767]`), `t2` (`[..., 99, -131, -767, 1754]`), `t3` (`[..., 99, -131, -767, -1754]`).
   - Replacing 1 leaf by 4, then 1 of those by 4, yields $16 - 1 + 4 - 1 + 4 = 22$ pairwise-disjoint cubes whose disjunction is identically $\top$.
4. **22/22 cube refutations verified:**
   - 18 cubes verified in `session_3/out/results.jsonl` (`h2_5_7_4_n36_bundle_cnc_c00..c06`, `c07_s1..s3`, `c08..c15`), exact literal and metric match to `RESEARCH_REPORT.pdf` lines 70–91.
   - 4 remaining cubes verified in `session_4` (`drat.log` = `s VERIFIED`, `solver.log` = `s UNSATISFIABLE` / `c exit 20`, matching clause counts `235,165 + |cube|`):
     - `c07_s0_t0`: `5,849,740` conflicts, `1002.58 s` CPU, `686,213,059` proof bytes (`cee6b2ecf7fc`)
     - `c07_s0_t1`: `2,040,473` conflicts, `316.82 s` CPU, `238,697,016` proof bytes (`0139754e54a3`)
     - `c07_s0_t2`: `1,360,493` conflicts, `199.13 s` CPU, `165,587,894` proof bytes (`c43014d1c7c3`)
     - `c07_s0_t3`: `1,344,869` conflicts, `196.89 s` CPU, `165,002,374` proof bytes (`ebc6956917ba`)
5. **Witness `certs/witness_jj25_5_7_4_n38.json` (independently verified from scratch across all 1,459 lines):**
   - Vertex set $V = A \sqcup B$ with $A = \{0,\dots,18\}$, $B = \{19,\dots,37\}$ ($|V| = 38$).
   - Every edge and arc connects $A$ and $B$ (bipartite; zero loops; zero intra-part edges/arcs).
   - Indexing $a = i \in \{0,\dots,18\}$ and $b = 19 + k$ ($k \in \{0,\dots,18\}$), let $\delta = (k - i) \bmod 19$:
     - **Undirected edges (95):** exact set $\{(i,\, 19 + (i+\delta)\bmod 19) : i \in \mathbb{Z}_{19},\, \delta \in \{0,1,2,3,4\}\}$. Gives undirected degree exactly $5$ at every vertex in $A$ and $B$.
     - **Forward arcs $A \to B$ (133):** exact set $\{(i,\, 19 + (i+\delta)\bmod 19) : i \in \mathbb{Z}_{19},\, \delta \in \{5,6,7,8,9,10,11\}\}$. Gives out-degree $7$ on $A$, in-degree $7$ on $B$.
     - **Backward arcs $B \to A$ (133):** exact set $\{(19+k,\, (k+s)\bmod 19) : k \in \mathbb{Z}_{19},\, s \in \{1,2,3,4,5,6,7\}\}$, which corresponds to $\delta = (k - (k+s)) \bmod 19 = (-s) \bmod 19 \in \{12,13,14,15,16,17,18\}$. Gives out-degree $7$ on $B$, in-degree $7$ on $A$.
   - **Simplicity & no 2-cycles:** $\{0..4\} \sqcup \{5..11\} \sqcup \{12..18\} = \mathbb{Z}_{19}$ is an exact partition, so every cross-pair $(a,b) \in A \times B$ carries **exactly one** relation (either an undirected edge, or $a\to b$, or $b\to a$); no parallel edges, no edge+arc overlaps, no anti-parallel arc pairs (no 2-cycles).
   - **Exact mixed girth 4:** Bipartiteness forbids all odd-length cycles (no 3-cycles, hence girth $\ge 4$). Explicit undirected 4-cycle: $0 - 20 - 1 - 21 - 0$ (all four undirected edges $[0,20], [1,20], [1,21], [0,21]$ are verified present: $\delta \in \{1,0,1,2\} \subset \{0..4\}$). Hence exact mixed girth is **$4$**.
   - **Attribution:** Correctly attributed to Theorem 3.3 of Jajcayová & Jajcay (*Art Discrete Appl. Math.* 8 (2025) #P3.03; also Thm 2.2 of arXiv:2610.14110v1) and accurately segregated in §6.2 as one-encoder-family at order `36` (safe two-encoder bound `>= 36`).

### 3.3 Goal J1: Second-Family Variant `mc_encoder_p2.py` on Four Large Lower Bounds — **PASS WITH CAVEATS**
- **Completeness:** All 16 remaining admissible orders across `(3,4,6)` (`40, 42, 44`), `(3,5,6)` (`42, 44, 46`), `(5,6,5)` (`54, 56, 58, 60, 62`), and `(4,5,6)` (`56, 57, 58, 59, 60`) have `drat.log` = `s VERIFIED` with non-trivial proof cores and conflict counts (e.g., `(3,4,6)` n=44: `117,878` conflicts; `(3,5,6)` n=46: `75,043` conflicts; `(5,6,5)` n=62: `170,972` conflicts; `(4,5,6)` n=60: `1,776` conflicts), pairing with the first order of each range in `session_3` (`h4_*_p2`) and the primary `encoder.py` refutations in `table-entries`.
- **Attribution check:** Both reports explicitly note that `out/results.jsonl` retains the legacy tag `encoder_family: "third"` written before the `session_3` audit, and consistently report `mc_encoder_p2.py` as a variant of the second encoder family.
- **Substantive scope caveat (from `session_3/audit/AUDIT.md` §5.2 & §5.6):** At girth 6 (`(3,4,6)`, `(3,5,6)`, `(4,5,6)`), `mc_encoder_p2.py`'s 5-cycle clause shares the two-step closed-walk idea with `encoder.py`, and full model-set equivalence of `mc_encoder_p2.py` was exhaustively verified only up to `r <= 2, n <= 20` (supplemented by witness cross-acceptance checks at `n = 84..156`). The report's phrasing *"second encoder family in the variant `mc_encoder_p2.py` (two-step girth clauses), audited as sound for girth 5 and 6"* is accurate, and commit 3 should retain this exact qualifier.

### 3.4 Goals J5 (`n(3,7,4) = 32`) & J7 (`n(4,6,4) >= 31`) Audit Proof Replays — **PASS**
- **Exact structural check of `(127,862 vars, 271,390 clauses)`:** Verified directly from `src/mc_encoder.py` and `src/mc_encoder_plus.py` that both `(3,7,4)` n=30 and `(4,6,4)` n=30 legitimately yield identical formula dimensions (`127,862` vars, `271,390` clauses) with distinct CNFs (`1b9d84d8e2ef...` vs. `dd29174ce86d...`): `Formula.exactly(m, k)` emits `at_most(m, k)` + `at_most(m, m-k)` whose auxiliary-variable and clause sums depend only on `m` (not `k`), and `root_eb()` at `g = 4` yields `tree_size = 2 + 2(r+z) = 22` and `gens = 2(r+z-2) = 16` for both `(r,z) = (3,7)` and `(4,6)` (`r+z = 10`).
- **J5 7-cube Boolean partition (independently proved):** Complete disjoint binary decision tree on `{457, 1075, 77, 515, 1076}`:
  - `c0=[457,1075]`, `c1=[457,-1075]` cover `457`;
  - `c2=[-457,1075]` covers `[-457,1075]`;
  - `c3=[-457,-1075,77]` covers `[-457,-1075,77]`;
  - `c4=[-457,-1075,-77,515]` covers `[-457,-1075,-77,515]`;
  - `c5=[-457,-1075,-77,-515,1076]`, `c6=[-457,-1075,-77,-515,-1076]` cover `[-457,-1075,-77,-515]`.
- **Byte-for-byte reproduction:** All 7 J5 cubes (including `c6`: `20,836,534` conflicts, `3978.90 s` CPU, `2,796,635,984` proof bytes, SHA-256 `cfa010c88ca5...`) and the J7 standalone run (`12,671,869` conflicts, `2126.62 s` CPU, `1,565,262,935` proof bytes, SHA-256 `610a88c24176...`) reproduce `session_3/audit/out/extra.jsonl` byte-for-byte.
- **Published bound attribution:** Correctly cites Section 2 of Jajcayová, Jajcay, Kiss & Porupsánszki (*Ann. Comb.* 30 (2026) 797–815) for the upper bound `32` on `(3,7,4)`.

### 3.5 Goal J8: `(8,9,4)` n=50 Primary Refutation — **PASS**
- `j8_8_9_4_n50_primary_run`: `encoder.py` Option A (`130,309` vars, `598,206` clauses, CNF SHA-256 `e540471f30e4...`), `1,770,677` conflicts, `573.78 s` CPU (`695.29 s` wall), `283,938,105` proof bytes (`5425f11ad1e9...`), `drat.log` = `s VERIFIED`.
- Lower orders `38..49` confirmed covered by both encoder families across `table-entries` (`38..48`) and `followup` (`49`).
- Properly segregated under one-encoder-family statements (`n(8,9,4) >= 51` primary at `50`; safe two-encoder bound `>= 50`).

---

## 4. Defect & Caveat List

### Substantive Scope Caveat (Retain Explicit Qualification in Public Docs)
1. **J1 girth-6 `mc_encoder_p2.py` qualification:** Keep the exact wording *"second encoder family in the variant `mc_encoder_p2.py` (two-step girth clauses), audited as sound for girth 5 and 6"* (noting the shared two-step closed-walk idea at girth 6 and bounded `r <= 2, n <= 20` exhaustive equivalence domain per `session_3/audit/AUDIT.md` §5.2/§5.6).

### Minor Non-Blocking Editorial Polish Items
2. **Missing `(Option A)` tag on J8 `(8,9,4)` n=50:** `REPORT.pdf` line 24 and `RESEARCH_REPORT.pdf` line 138 write `primary` without `(Option A)`, whereas `(5,7,4)` n=36 on the preceding line specifies `encoder.py (Option A)`.
3. **Backfill/queue disclosure asymmetry:** `RESEARCH_REPORT.pdf` line 11 properly discloses `src/fill_cpu_from_logs.py` (backfilling `solver_cpu_sec` verbatim from `solver.log`) and dynamic `src/queue.jsonl` appends; `REPORT.pdf` omits that two-sentence note.
4. **Minor grammar typo:** `REPORT.pdf` line 59 and `RESEARCH_REPORT.pdf` line 147 read ``(`1` UNKNOWN runs`` (singular/plural mismatch).
