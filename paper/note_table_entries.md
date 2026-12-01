# Open Entries in the Mixed Cage Tables of arXiv:2610.14110v1

*Section 10 summarizes what the second check with separately written encoders confirmed, what it did not cover, and the per-entry coverage tables (details in `second-check/table-entries/README.md`).*

## 1. Executive Summary

This work surveys and attacks the `+` entries in Tables 3–10 (excluding $r = 0$) of C. M. De la Cruz and M. Á. Pizaña, *New mixed cages, bounds and computational results* (`arXiv:2610.14110v1`), citing—without re-running—the three exact values from the first part of this repository (`paper/note.md`: `n(2,3,5) = 24`, `n(1,6,5) = 26`, `n(2,3,6) = 30`) and its second check (`second-check/README.md`).

Throughout this report, the **best prior lower bound in print** for an entry is $\max(\text{table entry},\; \text{Theorem 6.3} + \text{odd-}r\text{ parity})$ (Tables 3–10 print algorithmic per-order search bounds, and `arXiv:2610.14110v1` itself notes cells where its search stopped below Theorem 6.3), and the **best upper bound found in print** (as of 2026-11-30) incorporates Tables 1–2 of `arXiv:2610.14110v1`, G. Exoo (*Discrete Math. Theor. Comput. Sci.* 25:2 (2023), `doi:10.46298/dmtcs.11057`, `arXiv:2207.05904`, Theorems 5–7 in both parities), G. Araujo-Pardo, C. De la Cruz, D. González-Moreno (*Discrete Math.* 345(5) (2022) 112792, `arXiv:2009.13709`), T. B. Jajcayová and R. Jajcay (*Art Discrete Appl. Math.* 8(3) (2025) #P3.03, `doi:10.26493/2590-9770.1758.c16`), T. B. Jajcayová, R. Jajcay, G. Kiss, I. Porupsánszki (*Ann. Comb.* 30 (2026), no. 3, 797–815, online 3 November 2025, `doi:10.1007/s00026-025-00788-5`, Section 2 and Corollary 2.2), `arXiv:1702.07255`, `arXiv:2401.14768`, and `arXiv:2503.17152` (statements and abstracts), and `arXiv:2506.20003` (statements and Table 1); further sources read in abstract only or not opened are listed in `second-check/table-entries/README.md`.

Every refutation of this part is at an order at or above the entry printed in the source paper. Orders below a printed entry rest on the exhaustive searches reported there (an entry `N+` means that the search space was exhausted up to $N - 1$), which were not repeated here; the second check confirmed that the authors' published per-order table lists a finished search without a graph at every admissible order below each printed entry used (`second-check/table-entries/out/check_csv_ranges.log`).

**Headline outcomes across the 233 `+` entries in Tables 3–10 ($r \ge 1$):**
- **Exact values determined by computer (subject to the encoders):** **34** entries (31 in Table 4, `(2,6,5) = 30` in Table 5, `(1,4,7) = 26` in Table 7, `(1,4,8) = 30` in Table 8). Every entry has an explicit graph witness in `table-entries/certs/` checked directly against the definition by both `table-entries/src/verifier.py` and `table-entries/src/verify_witness_bruteforce.py`. Of the 34 values, `n(1,9,4) = 30`, `n(1,4,7) = 26`, and `n(1,4,8) = 30` are instances of **Conjecture 2** of `arXiv:2610.14110v1`, and 21 girth-4 values attain the known upper bound $2r + 4z$ outside the range $r \ge 2z - 2$ of Theorem 6.3. For the 33 values requiring a lower-bound advance (`(2,6,4) = 24` already had lower bound 24 in Table 4 and is also refuted at $n = 23$), the last order of every range (and also `(4,4,4)` at 22) was refuted under two option sets of one encoder and earlier orders under one; the separately written encoders of the second check reproduced every order between the printed entry and the value for **30 of the 34** values (with `(2,6,4)` needing none, and `(7,8,4)@44`, `(9,9,4)@52`, `(10,9,4)@55` resting on the primary encoder alone; see `paper/note_followup.md` for a follow-up computation in which the separately written encoder refuted these three orders). Of the 99 admissible orders between the printed Table 4 entries and Theorem 6.3 (+ parity), in 42 entries, 98 (41 entries) were refuted with `table-entries/src/encoder.py` (Option Set A) and checked DRAT proofs (`table-entries/certs/proof_manifest_gap_orders.json`). No exact value or lower bound of this part depends on Theorem 6.3 any more; the remaining order, `(11,6,4)` at 44, was not run here (see `paper/note_followup.md`), so within this part alone the source paper's value $n(11,6,4) = 46$ still rests on its Theorem 6.3.
- **Entries improved on both sides:** **1** (`(2,7,4)`: best bounds in print `[25, 32] -> [27, 28]`; its 28-vertex graph is the published lexicographic-product construction applied to $C_7$, which has girth $> 4$, rather than a separate construction). For `(3,7,4)` and `(4,9,4)`, upper bounds `32` and `40` are already published in Jajcayová–Jajcay–Kiss–Porupsánszki (*Ann. Comb.* 30 (2026), no. 3, 797–815, online 3 November 2025, Section 2), so both are lower-bound improvements only.
- **Additional entries with lower bounds raised by SAT + DRAT:** **26** (10 in Table 4, 7 in Table 5, 6 in Table 6, 3 in Tables 8–10; total **27** raised lower bounds together with `(2,7,4)`). The four $r = 1$ lower bounds `(1,5,6) >= 28`, `(1,3,8) >= 26`, `(1,3,9) >= 28`, `(1,3,10) >= 30` move toward **Conjecture 2** of `arXiv:2610.14110v1`. Across all 60 SAT-based lower bounds of this work (`33` exact values + `27` raised bounds), of the **194** admissible orders needed above $\max(\text{table entry}, \text{Theorem 6.3} + \text{parity})$, the last order of each of the 60 ranges, and also `(4,4,4)` at 22, were refuted under two option sets of one encoder (**61** orders); the remaining **133** orders under one (`second-check/table-entries/src/check_ledger.py` reports `137 of 198` because its loop also counts the 4 orders of `(1,6,5)@24` and `(2,3,6)@27..29` whose proofs reside in `certs/proof_manifest.json`); for **27** of the **64** manifest instances with two option sets, the two differ only in the direction of the lex-leader comparison (`lex_max` vs `lex_min`, both with reversal and totalizer). The separately written encoders of the second check reproduced every order for **21 of the 27** raised bounds (partially for `(8,9,4)` and `(2,5,6)`; `(5,6,5)`, `(3,4,6)`, `(3,5,6)`, `(4,5,6)` rest on the primary encoder alone).
- **Upper bounds below the best bound found in the sources searched as of 2026-11-30:** **12** entries (**9** upper-bound-only: `(3,2,5)@40`, `(3,3,5)@42`, `(4,2,5)@50`, `(4,3,5)@60`, `(5,2,5)@66`, `(3,2,6)@48`, `(3,3,6)@54`, `(2,2,7)@37`, `(2,2,9)@61`; plus **3** exact values: `(2,8,4)@28` improving 32, `(2,9,4)@32` improving 36, `(3,9,4)@36` improving 40). Six additional Cayley graphs in `table-entries/certs/` are **not** improvements over published constructions: **3** equal a published bound in Jajcayová–Jajcay–Kiss–Porupsánszki (*Ann. Comb.* 30 (2026), no. 3, 797–815, online 3 November 2025) (`(3,7,4)@32`, `(3,8,4)@32`, `(4,9,4)@40`), and **3** (`(2,6,4)@24`, `(2,7,4)@28`, `(2,6,5)@30`) are the published lexicographic-product construction of `arXiv:2009.13709` and *Ann. Comb.* 30 (2026) applied to a cycle longer than the girth ($C_6$ or $C_7$; below the literal exact-girth-$g$ printed bounds 28, 32, 50, but the same published construction).
- **Explicit verified graphs, and a proof (Theorem 4.2), for the odd-girth bound $g^2 - 1$ that Exoo's Theorem 6 states without proof:** **3** open entries (`(2,3,7)@48`, `(2,4,7)@48`, `(2,3,9)@80`), complementing `(2,3,5)@24` from the first part (`paper/note.md`). The graphs are totally regular, so the proof gives $n(2,z,g) \le g^2 - 1$, which implies the upper-bound part of Exoo's statement.
- **Unbolded entries already exact from published theorems, odd-$r$ parity, and published upper bounds:** **7** (`(3,6,4)=24`, `(5,4,4)=26`, `(7,5,4)=34`, `(9,6,4)=42`, `(11,7,4)=50`, `(1,5,5)=24`, `(1,3,7)=24`), all given explicit verified witnesses in `table-entries/certs/`; `(1,5,5)@22` and `(1,3,7)@22` are also refuted by `table-entries/src/encoder_r1_high_g.py` (which shares the CNF builder, counters, and lex code of `table-entries/src/encoder.py`).
- **Entries from the first part (`paper/note.md`, cited, not re-run):** **3** (`(2,3,5)=24`, `(1,6,5)=26`, `(2,3,6)=30`).
- **Exact cage count for `(2,3,5)` on $n = 24$ vertices:** **Exactly 24 non-isomorphic cages** (all with edge 2-factor $4 C_6$, 18 isomorphic to their converse). In the primary computation, this is a computer result depending on `table-entries/src/enum_235_2factors.py` (all 25 non-$C_6^4$ 2-factors and the $C_6^4$ exhaustion DRAT-verified, with `table-entries/src/verify_235_blocking.py` removing CaDiCaL from the trusted base). In the second check, a solver-free recount reproduced the exact labeled-model counts (`2,592` and `1,296`) and a separately written 2-factor formula sharing no code with the primary files (`second-check/table-entries/src/own_2factor.py`) refuted all 25 other 2-factors and certified the same 24-class exhaustion on $4 C_6$, so the count no longer rests on one encoder.
- **Exact-order, count-open `+` entries:** **96** (52 in Table 3 where $n(r,z,3) = r+2z+1$ by Theorem 5.1; 44 boldface/shaded entries in Tables 4–10, including the four shaded Theorem 6.3 cells `(6,4,4)=28`, `(8,5,4)=36`, `(10,6,4)=44`, `(11,6,4)=46`).
- **Remaining unknown entries:** **54**.
- **DRAT-verified proofs:** **318** in `table-entries/certs/proof_manifest.json` (`264` cage-encoder proofs on `200` distinct instances + `54` 2-factor proofs), plus **98** gap-order refutations below Theorem 6.3 in `table-entries/certs/proof_manifest_gap_orders.json` (converted from `second-check/table-entries/out/gap_orders_bundle_encoder.jsonl`), all checked by `drat-trim` commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985` with solver `kissat 4.0.4`.

## 2. Prior-Art Comparison, Second-Check Basis, and What Rests on What

### 2.1 Second Check of the Primary Encoders
The second check of the first part (`second-check/README.md`) inspected and tested `src/encoder.py` at girth 5 and 6 and three girth-4 cases with $r + z \le 3$, finding **no unsound symmetry-breaking constraint**. A second encoder written without consulting `src/encoder.py` reproduced, with `drat-trim`-verified proofs: no `(1,6,5)`-graph on 24 vertices (odd orders are impossible by parity, so candidates were `{24, 26}`), no `(2,3,6)`-graph on 27, 28, or 29 vertices, and (in its strongest tier) no `(2,3,5)`-graph on 23 vertices. In this work, `table-entries/src/encoder.py` is kept **byte-for-byte identical** to `src/encoder.py` (SHA-256 `5e9aa3a01de7bf89c1870f569f4e90ff59c6858eb8599adaccc34a3f46613396`). The second check for the table entries (`second-check/table-entries/README.md`) extended soundness testing of `table-entries/src/encoder.py` to girth 4 with large $r$ and $z$, as well as `table-entries/src/encoder_r1_high_g.py` and `table-entries/src/enum_235_2factors.py`, finding no unsound constraint (Section 10).

### 2.2 Sources Searched and Prior-Art Comparison (as of 2026-11-30)
Every upper bound and lower bound was compared against the following sources (as of 2026-11-30):
1. **C. M. De la Cruz, M. Á. Pizaña**, "New mixed cages, bounds and computational results", `arXiv:2610.14110v1`, Tables 1–10, Theorem 2.2 (`[jj1]`, `[jjkp1/2]`), Theorem 4.2 ($M(z,g)$ for $r=1$ giving order $N(z,g) = z(g-1)+2$ for even $z$ and $(z+1)(g-1)$ for odd $z$), **Conjecture 2**: $n(1,z,g) = N(z,g)$, Theorem 5.1 ($g=3$), and Theorem 6.3 ($g=4$: $n(r,z,4) \ge 3r+2z+2$ for $r \le 2z-2$, $n(r,z,4) = 2r+4z$ for $r \ge 2z-2$, except $(1,2)$). Tables 3–10 print algorithmic per-order search lower bounds (exhaustive search up to the printed entry minus one); the paper itself notes cells where its algorithm did not reach Theorem 6.3.
2. **T. B. Jajcayová, R. Jajcay, G. Kiss, I. Porupsánszki**, "Extremal totally regular mixed graphs and partially oriented incidence graphs of projective and biaffine planes", *Ann. Comb.* 30 (2026), no. 3, 797–815 (online 3 November 2025), `doi:10.1007/s00026-025-00788-5` (Section 2 and Corollary 2.2): Starting from any undirected $(r, g)$-graph $\Gamma$ (girth exactly $g$) of order $m \ge z$ and a directed $g$-cycle $\vec{C}_g$, replacing each vertex of $\vec{C}_g$ by $\Gamma$ and deleting $m - z$ disjoint perfect matchings between consecutive layers produces an $(r, z; g)$-graph of order $g \cdot m$; **Corollary 2.2** states $n(r, z; g) \le z g$ whenever an $(r, g)$-graph of order $z$ exists. Tables 1–2 of `arXiv:2610.14110v1` cite this paper for its girth-5 bounds (`[jjkp1]`, `[jjkp2]`) but do not list this bound; they quote the construction only in the case $m = n_0(r,g)$ (`[adg3]`, from `arXiv:2009.13709`). Incorporating it gives published upper bounds `(3,8,4) <= 32` ($Q_3$), `(3,7,4) <= 32` ($Q_3$), `(4,9,4) <= 40` ($K_{5,5} - M$, as no 4-regular triangle-free graph has 9 vertices), `(2,8,4) <= 32` ($2 C_4$), `(2,9,4) <= 36` ($C_4 + C_5$), `(3,9,4) <= 40` (cubic girth-4 graph of order 10), and `(2,6,5) <= 50` ($2 C_5$). Applying the exact same lexicographic-product construction to a single cycle $C_m$ of length $m > g$ (girth $> g$) yields `(2,6,4) <= 24` ($C_6$), `(2,7,4) <= 28` ($C_7$), and `(2,6,5) <= 30` ($C_6$).
3. **G. Exoo**, "On mixed cages", *Discrete Math. Theor. Comput. Sci.* 25:2 (2023), `doi:10.46298/dmtcs.11057`, `arXiv:2207.05904` (v1–v6):
   - **Theorem 5:** $f(2, z, g) \le g^2$ for $z \le g$ (`[e3]`).
   - **Theorem 6 (both parities):** States order **$g^2 - g$ for even $g$** ($z \le g/2$, `[e4]`) and **$g^2 - 1$ for odd $g$** ($z \le (g+1)/2$). The printed proof covers only even $g$ and uses **$g - 1$ cycles of length $g$** with contiguous-half directed arcs between consecutive layers. For odd $g$ (`24` for `(2,3,5)`, `48` for `(2,3,7)` and `(2,4,7)`, `80` for `(2,3,9)`), no construction or proof is printed, and Exoo's $f(r,z,g)$ only requires regular undirected degree and out-degree (not equal in-degrees). In our inventory, those odd-$g$ entries are marked `Exoo Thm 6 odd (arXiv:2207.05904, stated without proof; proved UB g^2 [e3])`, and our circulants in Theorem 4.2 provide explicit verified graphs and a proof of the bound $g^2 - 1$ that Exoo states without proof; the graphs are totally regular, so $n(2,z,g) \le g^2 - 1$, which implies the upper-bound part of Exoo's statement. At `(2,3,6)@30` (even $g = 6$), our twisted-parity circulant $\vec{C}_{30}(\pm 5;\; 1, 11, 21)$ is **non-isomorphic** to Exoo's even-$g$ graph: in Exoo's graph every out-neighborhood $N^+(v)$ spans 2 undirected edges ($P_3$), whereas in our circulant $N^+(v)$ is an independent set (0 undirected edges).
   - **Theorem 7:** $f(2, 2, g) \le \lceil g/2 \rceil \lfloor 3g/2 \rfloor = (3g^2 + 2g - 1)/4$ for odd $g$, which gives **`21`, `40`, `65`** at $g = 5, 7, 9$ (`[e5]`). The known `(2,2,5)`-cage on `19` vertices was found by De la Cruz and Pizaña (cited in Exoo, Section 5, as a mixed orientation of the cubic residue graph mod 19) and is the $m = 2$ member of our Theorem 4.1 family.
4. **Other prior art checked:** G. Araujo-Pardo, C. De la Cruz, D. González-Moreno, "Mixed cages: monotonicity, connectivity and upper bounds", *Discrete Math.* 345(5) (2022) 112792, `arXiv:2009.13709` (`[adg2]`/`[adg3]`; note the `(5,6)`-cage has **42** vertices, so `[adg3]` gives $6 \times 42 = 252$ for `(5,3..5,6)`); T. B. Jajcayová, R. Jajcay, "Totally regular mixed graphs constructed from the CD(n,q) graphs of Lazebnik, Ustimenko and Woldar", *Art Discrete Appl. Math.* 8(3) (2025) #P3.03, `doi:10.26493/2590-9770.1758.c16` (Theorem 3.3: $n(r,z,4) \le 2r + 4z$ for $r \ge 2$); G. Araujo-Pardo, C. Hernández-Cruz, J. J. Montellano-Ballesteros, "Mixed cages", *Graphs Combin.* 35(5) (2019) 989–999, `arXiv:1702.07255` (statements and abstracts); G. Araujo-Pardo, L. M. Mendoza-Cadena, "On mixed cages of girth 6", `arXiv:2401.14768` (statements and abstracts), "A note on mixed cages of girth 5", `arXiv:2503.17152` (`[am1]`, statements and abstracts), and "New upper bounds on the order of mixed cages of girth 6", `arXiv:2506.20003` (`[am2]`, statements and Table 1); further sources read in abstract only or not opened, together with arXiv searches through 2026-11-30, are detailed in `second-check/table-entries/README.md`.

### 2.3 What Rests on What (Trusted Computing Base)

| Claim Class | Verification Artifact | Trusted Computing Base | Reproduced by a Second, Separately Written Encoder? |
|---|---|---|---|
| **Explicit upper bounds & witnesses** (58 files in `table-entries/certs/`, plus 24 cages in `table-entries/certs/enum_235_24_exact24.json`) | Adjacency JSONs checked by both `table-entries/src/verifier.py` and `table-entries/src/verify_witness_bruteforce.py` directly from the definition of an $(r,z,g)$-mixed graph | **No trust in solver, encoder, or search software** (only the elementary graph definition check) | N/A (direct certificate) |
| **Proved infinite families** (Theorems 4.1 and 4.2) and **Remarks 4.3–4.4** | Mathematical proofs in Section 4, checked line by line and tested on 426 parameter sets in `second-check/table-entries/README.md` | Mathematical proof | N/A (analytic proof) |
| **Lower bounds from the first part** (`(1,6,5)@24`, `(2,3,6)@27..29`, `(2,3,5)@23`) | Computer-assisted, with DRAT proofs checked by `drat-trim` | `src/encoder.py` + `drat-trim` | **Yes** — reproduced by a second encoder in `second-check/README.md` |
| **Exact values (33 needing LB) and raised lower bounds (27) in this part** | Computer-assisted, with DRAT proofs checked by `drat-trim` (`table-entries/certs/proof_manifest.json`; the last order of each of the 60 ranges and `(4,4,4)` at 22 under two option sets of one encoder [61 orders], the remaining 133 orders under one [194 needed orders]) + 98 of 99 Theorem 6.3 gap-order refutations (`table-entries/certs/proof_manifest_gap_orders.json`; `(11,6,4)` at 44 not run here) | `table-entries/src/encoder.py` or `table-entries/src/encoder_r1_high_g.py` + `drat-trim` commit `2e3b2dc0` + the source paper's exhaustive searches below its printed entries | **Yes for 30/34 exact values and 21/27 raised bounds** in `second-check/table-entries/README.md` (plus `(2,6,4)` needs none). **Partial or primary-encoder-only** for `(7,8,4)@44`, `(9,9,4)@52`, `(10,9,4)@55`, `(8,9,4)@49`, `(2,5,6)@32..34`, and all orders of `(5,6,5)`, `(3,4,6)`, `(3,5,6)`, `(4,5,6)` (Section 10) |
| **Exact cage count for `(2,3,5)@24` = 24** | Computer-assisted: all 25 non-$C_6^4$ 2-factors and $C_6^4$ final blocked CNF DRAT-refuted; `table-entries/src/verify_235_blocking.py` removes CaDiCaL from the TCB | Primary: `table-entries/src/enum_235_2factors.py` + `drat-trim` + `nauty 2.8.8` (`labelg`). Second check: also reproduced by `second-check/table-entries/src/own_2factor.py` and solver-free recount | **Yes** — all 25 other 2-factors and $4 C_6$ exhaustion reproduced in `second-check/table-entries/README.md` by a formula sharing no code with the primary files |
| **Timeout runs** | SAT solver reached its per-run time limit | N/A — recorded strictly as `unknown`, never as evidence of existence or non-existence | N/A |

### 2.4 Note on the CaDiCaL 3.1.0 Incomplete-Witness Risk
The second check of the first part (`second-check/README.md`) observed CaDiCaL 3.1.0 emitting a partial model (10,421 of 22,153 variables) while `parse_dimacs_solution` defaults unlisted variables to `False`. In an all-solutions enumeration a mis-parsed model could block a wrong assignment or fail to block a valid model. For our `(2,3,5)@24` cage count, `table-entries/src/verify_235_blocking.py` checks the exact `blocked_final.cnf` file whose SHA-256 matches the DRAT-verified refutation from `kissat 4.0.4` + `drat-trim`, confirming that all base clauses match `table-entries/src/enum_235_2factors.py` verbatim, every blocking clause covers all 432 primary arc variables `1..432`, and every negated blocking clause decodes to a valid $(2,3,5)$-mixed graph isomorphic to one of the 24 cages in `table-entries/certs/enum_235_24_exact24.json` (1,296/1,296 in Option Set A; 2,592/2,592 in Option Set B). This script uses the same encoder, canonical form, and verifier as the enumeration, so it removes **CaDiCaL**, not the encoder, from what must be trusted. Subsequently, the second check (`second-check/table-entries/README.md`) performed a solver-free recount of all labeled solutions under $\operatorname{Aut}(4 C_6)$ (`2,592` and `1,296`) and reproduced the exhaustion with a separately written formula sharing no code with the primary files.

## 3. Exact Values Determined by Computer and SAT + DRAT Lower-Bound Improvements

All lower bounds computed in this work are **computer-assisted, with DRAT proofs checked by `drat-trim`, dependent on the encoder**. The option sets recorded in `table-entries/certs/proof_manifest.json` are:
- **Option Set A:** `lex_max`, **with reversal** (`--use-reversal`), totalizer (`tot`) — **200** cage-encoder proofs (`193` `encoder.py`, `7` `encoder_r1_high_g.py`).
- **Option Set B:** `lex_min`, **without reversal**, sequential counter (`seq`) — **37** cage-encoder proofs (`35` `encoder.py`, `2` `encoder_r1_high_g.py`).
- **Option Set B3:** `lex_min`, **with reversal** (`--use-reversal`), totalizer (`tot`) — **27** cage-encoder proofs (`23` `encoder.py`, `4` `encoder_r1_high_g.py`).

The last order of each of the 60 ranges, and also `(4,4,4)` at 22, were refuted under two option sets of one encoder (**61** orders); the remaining **133** orders (out of **194** needed orders across the 60 SAT-based lower bounds of this work above $\max(\text{table entry}, \text{Theorem 6.3} + \text{parity})$; `137 of 198` in `second-check/table-entries/out/check_ledger.log` when also counting the 4 first-part orders of `(1,6,5)` and `(2,3,6)`) were refuted under one (Option Set A). For **27** of the **64** manifest instances with two option sets, the two differ only in the direction of the lex-leader comparison (`lex_max` vs `lex_min`, both with reversal and totalizer). In addition, of the 99 admissible orders between the printed Table 4 entries and Theorem 6.3 (+ parity), in 42 entries, **98** (`41` entries) were refuted using `table-entries/src/encoder.py` (Option Set A) with checked DRAT proofs during the second check (`second-check/table-entries/out/gap_orders_bundle_encoder.jsonl`), collected in `table-entries/certs/proof_manifest_gap_orders.json`. No exact value or lower bound of this part depends on Theorem 6.3 any more; the remaining order, `(11,6,4)` at 44, was not run here (it is addressed in `paper/note_followup.md`), so within this part alone the source paper's value $n(11,6,4) = 46$ still rests on its Theorem 6.3. See Section 10 for the exact per-entry reproduction status from the separately written encoders.

### 3.1 Controls Tested
- **`table-entries/src/encoder.py` tested on Table 4 controls:** `(2,4,4)@15` UNSAT + `drat-trim` VERIFIED (`0.029 s`, `table-entries/out/ctrl_244_n15.json`); `(2,4,4)@16` found 1 cage (`0.072 s`, `table-entries/out/ctrl_244_n16.json`, CaDiCaL exhaustion without final DRAT proof, so at least 1 cage in our log); `(1,6,4)@18` UNSAT + `drat-trim` VERIFIED (`0.036 s`, `table-entries/out/ctrl_164_n18.json`); `(1,6,4)@20` found 1 cage (`2.341 s`, `table-entries/out/ctrl_164_n20.json`, CaDiCaL exhaustion without final DRAT proof, so at least 1 cage in our log).
- **`table-entries/src/encoder_r1_high_g.py` tested on $r = 1, g \in \{7,8\}$ controls:** SAT witnesses found for known exact orders `(1,1,7)@12` (`0.013 s`), `(1,2,7)@14` (`0.028 s`), `(1,1,8)@14` (`0.029 s`), `(1,2,8)@16` (`0.015 s`), and `(1,5,5)@22` and `(1,3,7)@22` were also refuted by `table-entries/src/encoder_r1_high_g.py` (which shares the CNF builder, counters, and lex code of `table-entries/src/encoder.py`).
- **`table-entries/src/enum_235_2factors.py` tested on `(2,2,5)@19` (unique cage in Table 5):** 9 of 10 2-factors certified UNSAT + `drat-trim` VERIFIED (`table-entries/out/tf_ctrl_225_19.json`), and `[19]` exhausted to 1 cage with final blocked CNF certified UNSAT + `drat-trim` VERIFIED (`table-entries/out/tf_ctrl_225_19_enum.json`).

### 3.2 Exact Values Determined by Computer (34 Entries)

`Best bounds in print` uses $\text{LB} = \max(\text{table entry},\; \text{Theorem 6.3} + \text{parity})$ and $\text{UB}$ including Jajcayová–Jajcay–Kiss–Porupsánszki (*Ann. Comb.* 30 (2026), no. 3, 797–815, online 3 November 2025, Section 2 / Corollary 2.2). Note that `n(1,9,4) = 30`, `n(1,4,7) = 26`, and `n(1,4,8) = 30` are instances of **Conjecture 2** of `arXiv:2610.14110v1`.

| $(r,z,g)$ | Best Bounds in Print $[\text{LB},\text{UB}]$ | Raw Table Entry | Exact $n$ | Last UNSAT $n$ (Option Sets) | Second Encoder | Explicit Verified Witness |
|---|---|---:|---:|---|---|---|
| `(1,9,4)` | `[28, 30]` | `28` | **`30`** | `28` (`2`) | 1 of 1 | `table-entries/certs/witness_Mzg_1_9_4_n30.json` |
| `(2,6,4)` | `[24, 28]` | `24` | **`24`** | none needed (also DRAT@23) | 0 of 0 | `table-entries/certs/cayley_2_6_4_n24.json` |
| `(2,8,4)` | `[25, 32]` | `25` | **`28`** | `27` (`2`) | 3 of 3 | `table-entries/certs/cayley_2_8_4_n28.json` |
| `(2,9,4)` | `[27, 36]` | `27` | **`32`** | `31` (`2`) | 5 of 5 | `table-entries/certs/cayley_2_9_4_n32.json` |
| `(3,4,4)` | `[20, 22]` | `20` | **`22`** | `20` (`2`) | 1 of 1 | `table-entries/certs/witness_jj25_3_4_4_n22.json` |
| `(3,5,4)` | `[22, 24]` | `22` | **`24`** | `22` (`2`) | 1 of 1 | `table-entries/certs/witness_adg3_3_5_4_n24.json` |
| `(3,8,4)` | `[28, 32]` | `26` | **`32`** | `30` (`2`) | 3 of 3 | `table-entries/certs/cayley_3_8_4_n32.json` |
| `(3,9,4)` | `[30, 40]` | `28` | **`36`** | `34` (`2`) | 4 of 4 | `table-entries/certs/cayley_3_9_4_n36.json` |
| `(4,4,4)` | `[22, 24]` | `21` | **`24`** | `23` (`2`) | 3 of 3 | `table-entries/certs/witness_jj25_4_4_4_n24.json` |
| `(4,5,4)` | `[24, 28]` | `23` | **`28`** | `27` (`2`) | 5 of 5 | `table-entries/certs/witness_jj25_4_5_4_n28.json` |
| `(4,7,4)` | `[28, 32]` | `27` | **`32`** | `31` (`2`) | 5 of 5 | `table-entries/certs/witness_adg3_4_7_4_n32.json` |
| `(4,8,4)` | `[30, 32]` | `29` | **`32`** | `31` (`2`) | 3 of 3 | `table-entries/certs/witness_adg3_4_8_4_n32.json` |
| `(5,5,4)` | `[28, 30]` | `26` | **`30`** | `28` (`2`) | 2 of 2 | `table-entries/certs/witness_jj25_5_5_4_n30.json` |
| `(5,6,4)` | `[30, 34]` | `28` | **`34`** | `32` (`2`) | 3 of 3 | `table-entries/certs/witness_jj25_5_6_4_n34.json` |
| `(5,9,4)` | `[36, 40]` | `34` | **`40`** | `38` (`2`) | 3 of 3 | `table-entries/certs/witness_adg3_5_9_4_n40.json` |
| `(6,5,4)` | `[30, 32]` | `28` | **`32`** | `31` (`2`) | 4 of 4 | `table-entries/certs/witness_jj25_6_5_4_n32.json` |
| `(6,6,4)` | `[32, 36]` | `29` | **`36`** | `35` (`2`) | 7 of 7 | `table-entries/certs/witness_jj25_6_6_4_n36.json` |
| `(7,6,4)` | `[36, 38]` | `34` | **`38`** | `36` (`2`) | 2 of 2 | `table-entries/certs/witness_jj25_7_6_4_n38.json` |
| `(7,7,4)` | `[38, 42]` | `34` | **`42`** | `40` (`2`) | 4 of 4 | `table-entries/certs/witness_jj25_7_7_4_n42.json` |
| `(7,8,4)` | `[40, 46]` | `34` | **`46`** | `44` (`2`) | 5 of 6 | `table-entries/certs/witness_jj25_7_8_4_n46.json` |
| `(8,6,4)` | `[38, 40]` | `35` | **`40`** | `39` (`2`) | 5 of 5 | `table-entries/certs/witness_jj25_8_6_4_n40.json` |
| `(8,7,4)` | `[40, 44]` | `37` | **`44`** | `43` (`2`) | 7 of 7 | `table-entries/certs/witness_jj25_8_7_4_n44.json` |
| `(8,8,4)` | `[42, 48]` | `36` | **`48`** | `47` (`2`) | 12 of 12 | `table-entries/certs/witness_jj25_8_8_4_n48.json` |
| `(9,7,4)` | `[44, 46]` | `40` | **`46`** | `44` (`2`) | 3 of 3 | `table-entries/certs/witness_jj25_9_7_4_n46.json` |
| `(9,8,4)` | `[46, 50]` | `42` | **`50`** | `48` (`2`) | 4 of 4 | `table-entries/certs/witness_jj25_9_8_4_n50.json` |
| `(9,9,4)` | `[48, 54]` | `40` | **`54`** | `52` (`2`) | 6 of 7 | `table-entries/certs/witness_jj25_9_9_4_n54.json` |
| `(10,7,4)` | `[46, 48]` | `42` | **`48`** | `47` (`2`) | 6 of 6 | `table-entries/certs/witness_jj25_10_7_4_n48.json` |
| `(10,8,4)` | `[48, 52]` | `43` | **`52`** | `51` (`2`) | 9 of 9 | `table-entries/certs/witness_jj25_10_8_4_n52.json` |
| `(10,9,4)` | `[50, 56]` | `44` | **`56`** | `55` (`2`) | 11 of 12 | `table-entries/certs/witness_jj25_10_9_4_n56.json` |
| `(11,8,4)` | `[52, 54]` | `46` | **`54`** | `52` (`2`) | 4 of 4 | `table-entries/certs/witness_jj25_11_8_4_n54.json` |
| `(11,9,4)` | `[54, 58]` | `46` | **`58`** | `56` (`2`) | 6 of 6 | `table-entries/certs/witness_jj25_11_9_4_n58.json` |
| `(2,6,5)` | `[27, 50]` | `27` | **`30`** | `29` (`2`) | 3 of 3 | `table-entries/certs/cayley_2_6_5_n30.json` |
| `(1,4,7)` | `[24, 26]` | `24` | **`26`** | `24` (`2`) | 1 of 1 | `table-entries/certs/witness_Mzg_1_4_7_n26.json` |
| `(1,4,8)` | `[26, 30]` | `26` | **`30`** | `28` (`2`) | 2 of 2 | `table-entries/certs/witness_Mzg_1_4_8_n30.json` |

### 3.3 Entry Improved on Both Sides (1 Entry)

| $(r,z,g)$ | Best Bounds in Print $[\text{LB},\text{UB}]$ | Final $[\text{LB},\text{UB}]$ | Last UNSAT $n$ (Option Sets) | Second Encoder | Explicit Verified Witness | Timeout on Next Order |
|---|---|---|---|---|---|---|
| `(2,7,4)` | `[25, 32]` | **`[27, 28]`** | `26` (`2`) | 2 of 2 | `table-entries/certs/cayley_2_7_4_n28.json` (product with $C_7$) | n=27: 180.01s |

### 3.4 Entries With Lower Bounds Raised via SAT + DRAT (26 Entries)

The four $r = 1$ entries `(1,5,6) >= 28`, `(1,3,8) >= 26`, `(1,3,9) >= 28`, `(1,3,10) >= 30` move toward **Conjecture 2** of `arXiv:2610.14110v1`. For `(3,7,4)` and `(4,9,4)`, our Cayley witnesses (`table-entries/certs/cayley_3_7_4_n32.json` and `table-entries/certs/cayley_4_9_4_n40.json`) match the published upper bounds `32` and `40` of Jajcayová–Jajcay–Kiss–Porupsánszki (*Ann. Comb.* 30 (2026), no. 3, 797–815, online 3 November 2025, Section 2), so only the lower bound is raised.

| $(r,z,g)$ | Best Bounds in Print $[\text{LB},\text{UB}]$ | Raw Table Entry | Final $[\text{LB},\text{UB}]$ | Last UNSAT $n$ (Option Sets) | Second Encoder | Timeout on Next Order |
|---|---|---:|---|---|---|---|
| `(3,7,4)` | `[26, 32]` | `26` | **`[30, 32]`** | `28` (`2`) | 2 of 2 | n=30: 180.01s |
| `(4,6,4)` | `[26, 32]` | `25` | **`[30, 32]`** | `29` (`2`) | 5 of 5 | n=30: 120.05s, n=31: 120.02s |
| `(4,9,4)` | `[32, 40]` | `31` | **`[38, 40]`** | `37` (`2`) | 7 of 7 | n=38: 120.01s |
| `(5,7,4)` | `[32, 38]` | `30` | **`[36, 38]`** | `34` (`2`) | 3 of 3 | n=36: 120.11s |
| `(5,8,4)` | `[34, 40]` | `32` | **`[38, 40]`** | `36` (`2`) | 3 of 3 | n=38: 120.02s |
| `(6,7,4)` | `[34, 40]` | `31` | **`[39, 40]`** | `38` (`2`) | 8 of 8 | n=39: 480.02s |
| `(6,8,4)` | `[36, 44]` | `33` | **`[41, 44]`** | `40` (`2`) | 8 of 8 | n=41: 120.03s |
| `(6,9,4)` | `[38, 48]` | `34` | **`[44, 48]`** | `43` (`2`) | 10 of 10 | n=44: 120.01s |
| `(7,9,4)` | `[42, 50]` | `36` | **`[48, 50]`** | `46` (`2`) | 6 of 6 | n=48: 480.03s |
| `(8,9,4)` | `[44, 52]` | `38` | **`[50, 52]`** | `49` (`2`) | 11 of 12 | n=50: 120.02s |
| `(3,4,5)` | `[30, 50]` | `30` | **`[36, 50]`** | `34` (`2`) | 3 of 3 | n=36: 120.01s |
| `(3,5,5)` | `[30, 50]` | `30` | **`[40, 50]`** | `38` (`2`) | 5 of 5 | n=40: 120.01s |
| `(3,6,5)` | `[32, 50]` | `32` | **`[42, 50]`** | `40` (`2`) | 5 of 5 | n=42: 120.02s |
| `(4,1,5)` | `[31, 34]` | `31` | **`[32, 34]`** | `31` (`2`) | 1 of 1 | n=32: 240.01s, n=33: 240.01s |
| `(4,5,5)` | `[39, 95]` | `39` | **`[49, 95]`** | `48` (`2`) | 10 of 10 | — |
| `(4,6,5)` | `[41, 95]` | `41` | **`[51, 95]`** | `50` (`2`) | 10 of 10 | — |
| `(5,6,5)` | `[52, 150]` | `52` | **`[64, 150]`** | `62` (`2`) | 0 of 6 | — |
| `(1,5,6)` | `[24, 30]` | `24` | **`[28, 30]`** | `26` (`2`) | 2 of 2 | n=28: 240.01s |
| `(2,4,6)` | `[29, 36]` | `29` | **`[32, 36]`** | `31` (`2`) | 3 of 3 | n=32: 180.01s |
| `(2,5,6)` | `[30, 36]` | `30` | **`[35, 36]`** | `34` (`2`) | 2 of 5 | n=35: 180.01s |
| `(3,4,6)` | `[38, 84]` | `38` | **`[46, 84]`** | `44` (`2`) | 0 of 4 | n=46: 120.04s |
| `(3,5,6)` | `[40, 84]` | `40` | **`[48, 84]`** | `46` (`2`) | 0 of 4 | n=48: 120.01s |
| `(4,5,6)` | `[55, 156]` | `55` | **`[61, 156]`** | `60` (`2`) | 0 of 6 | — |
| `(1,3,8)` | `[24, 28]` | `24` | **`[26, 28]`** | `24` (`2`) | 1 of 1 | n=26: 180.01s |
| `(1,3,9)` | `[26, 32]` | `26` | **`[28, 32]`** | `26` (`2`) | 1 of 1 | n=28: 180.03s, n=30: 180.02s |
| `(1,3,10)` | `[28, 36]` | `28` | **`[30, 36]`** | `28` (`2`) | 1 of 1 | n=30: 180.01s, n=32: 180.01s, n=34: 180.02s |

## 4. Cayley Sweep and Algebraic Families

A systematic Cayley search over cyclic groups $\mathbb{Z}_n$, direct products $\mathbb{Z}_a \times \mathbb{Z}_b$, dihedral groups $D_m$, and semidirect products $\mathbb{Z}_a \rtimes_k \mathbb{Z}_b$ (stored in `table-entries/out/cayley_*.json` and normalized/verified in `table-entries/certs/cayley_*.json`) yielded **12 upper bounds below the best bound found in the sources searched as of 2026-11-30** (plus **3** matching published bounds in Jajcayová–Jajcay–Kiss–Porupsánszki, *Ann. Comb.* 30 (2026), no. 3, 797–815, online 3 November 2025, **3** applying that paper's lexicographic-product construction to a cycle longer than the girth, and **3** explicit verified realizations of Exoo's odd-$g$ Theorem 6 stated bound), and led to **two proved infinite families of circulants** (Theorems 4.1 and 4.2) together with two remarks (Remarks 4.3 and 4.4).

### 4.1 Family 1: Centered Hexagonal Circulants for $(2, 2, 2m+1)$
**Theorem 4.1.** *For every integer $m \ge 2$ (odd girth $g = 2m+1 \ge 5$; also valid for $m = 1$), let $n = 3m^2 + 3m + 1 = (3g^2 + 1)/4$. The circulant mixed graph on $\mathbb{Z}_n$ with undirected generators $S_U = \{\pm 1\}$ and directed generators $S_D = \{3m+1, 3m+2\}$ is a $(2, 2, 2m+1)$-mixed graph.*

*Proof.* Define the surjection $\pi : \mathbb{Z}^2 \to \mathbb{Z}_n$ by $\pi(x, y) = x + (3m+1)y \pmod n$. Then $+1 = \pi(1,0)$, $-1 = \pi(-1,0)$, $3m+1 = \pi(0,1)$, and $3m+2 = \pi(1,1)$. The kernel lattice $\Lambda = \ker \pi$ is generated by $u_1 = (2m+1, m)$ and $u_2 = (-m, m+1)$, because $\pi(u_1) = (2m+1) + m(3m+1) = n \equiv 0$, $\pi(u_2) = -m + (m+1)(3m+1) = n \equiv 0$, and $\det(u_1, u_2) = (2m+1)(m+1) + m^2 = 3m^2 + 3m + 1 = n$. Any closed non-backtracking mixed walk of length $L$ using $a$ steps of $+1$, $b$ steps of $-1$, $c$ steps of $3m+1$, and $d$ steps of $3m+2$ lifts to a nonzero lattice vector $(x, y) = (a - b + d,\; c + d) \in \Lambda \setminus \{(0,0)\}$ (nonzero because if $y = c + d = 0$ the walk uses only undirected edges, cannot backtrack, and is therefore monotone) with $y = c + d \ge 0$ and length $L = a + b + c + d \ge \min_{0 \le d \le y}(|x - d| + y) = \max(x, y, y - x) =: \ell(x, y)$. Writing $(x, y) = p u_1 + q u_2$ with $(p, q) \in \mathbb{Z}^2 \setminus \{(0,0)\}$, we have $x = (2m+1)p - mq$, $y = mp + (m+1)q \ge 0$, and $y - x = -(m+1)p + (2m+1)q$. Examining the signs of $p, q$:
- If $p \ge 1, q = 0$, then $x = (2m+1)p \ge 2m+1$.
- If $p = 0, q \ge 1$, then $y - x = (2m+1)q \ge 2m+1$.
- If $p \ge 1, q \ge 1$, then $y = mp + (m+1)q \ge 2m+1$.
- If $p \ge 1, q \le -1$, then $x = (2m+1)p + m|q| \ge 3m+1 > 2m+1$.
- If $p \le -1, q \ge 1$, then $y - x = (m+1)|p| + (2m+1)q \ge 3m+2 > 2m+1$.
- The case $p \le 0, q \le 0$ cannot satisfy $y \ge 0$ for $(p,q) \ne (0,0)$.
Thus every nontrivial closed walk has length $L \ge \ell(x,y) \ge 2m+1$. Conversely, $(2m+1, m) = (m+1)(1,0) + m(1,1)$ gives a closed mixed $(2m+1)$-cycle ($m+1$ steps of $+1$ and $m$ arcs of $+3m+2$), so the girth is exactly $2m+1$. Since $\pm 1, \pm(3m+1), \pm(3m+2)$ are pairwise distinct modulo $3m^2+3m+1$ for $m \ge 2$ (and $m = 1$), the graph is simple with $(r,z,g) = (2,2,2m+1)$. $\square$

*Comparison with Exoo's Theorem 7 and prior art:* Theorem 4.1 gives $n(2, 2, g) \le (3g^2 + 1)/4$, which **is smaller than the bound $(3g^2 + 2g - 1)/4$ of Exoo's Theorem 7 (`21, 40, 65` at $g = 5, 7, 9$) by $(g - 1)/2$ for every odd $g$**; for $g = 5$ ($m = 2$) it gives the known `(2,2,5)`-cage on **19** vertices found by De la Cruz and Pizaña (cited in Exoo, Section 5, as a mixed orientation of the cubic residue graph mod 19, where cubic residues are $\pm 1, \pm 7, \pm 8$), and for $g = 7, 9$ it gives `37` and `61` (verified in `table-entries/certs/cayley_2_2_7_n37.json` and `table-entries/certs/cayley_2_2_9_n61.json`; no earlier statement for $g \ge 7$ was found in the sources searched as of 2026-11-30). The underlying undirected circulant $\mathbb{Z}_n(\pm 1, \pm(3m+1), \pm(3m+2))$ is the classical hexagonal (triple-loop) network; the mixed orientation and the girth statement are what is added.

*Unproved conjecture for $z \ge 3$:* Replacing $3m+1$ by $(z+1)m+1$ and $S_D = \{(z+1)m+1, \dots, (z+1)m+z\}$ on $\mathbb{Z}_n$ with $n = (z+1)m^2 + (z+1)m + 1$ has **no proof here**; it was checked by computer in `84` cases ($z = 2..8, m = 1..12$, all valid in `second-check/table-entries/out/families.json`) and does not improve on known bounds for $z \ge 3$ (it gives order $g^2$ at $z = 3$).

### 4.2 Family 2: Twisted-Parity Circulants for $(2, z, g)$ (Proof of $n(2, z, g) \le g^2 - 1$ for Odd $g$)
**Theorem 4.2.** *For every $g \ge 4$ and $z \ge 1$, let $h' = \max(2\lceil g/2 \rceil, 2z)$ and $n = (g - 1) h'$. The circulant mixed graph $\vec{C}_n(\pm (g - 1);\; \{1 + 2(g - 1)j : 0 \le j < z\})$ is a totally regular $(2, z, g)$-mixed graph.*

*Proof.* Consider the residue $\varphi(x) = x \bmod (g - 1)$. Every undirected step $\pm(g-1)$ preserves $\varphi(x)$ and moves by $\pm 1$ along a cycle $C_{h'}$ of length $h'$. Every directed step $s_j = 1 + 2(g-1)j$ ($0 \le j < z$) advances $\varphi(x)$ by $+1 \pmod{g-1}$. Let $W$ be any non-backtracking closed walk of length $L$ using $d \ge 0$ directed arcs and $u = L - d$ undirected edges:
1. **Case $d = 0$:** $W$ lies inside one undirected cycle $C_{h'}$, so $L \ge h' \ge 2\lceil g/2 \rceil \ge g$.
2. **Case $d > 0$:** Closing the walk requires $(g - 1) \mid d$, so $d \ge g - 1$. If $d \ge g$, then $L \ge g$; if $d = g - 1$ and $u \ge 1$, then $L = d + u \ge g$. If $d = g - 1$ and $u = 0$, the total shift along $g - 1$ arcs $s_{j_1}, \dots, s_{j_{g-1}}$ is $\sum_{t=1}^{g-1} (1 + 2(g-1)j_t) = (g-1)\bigl(1 + 2\sum_{t=1}^{g-1} j_t\bigr) \equiv (g-1)\cdot(\text{odd}) \pmod{(g-1)h'}$. Because $h'$ is even, $h' \nmid (1 + 2\sum j_t)$, so no purely directed $(g-1)$-cycle exists. Hence $L \ge g$.
Exact girth $g$ is attained by $g - 1$ arcs of $s_0 = 1$ followed by one undirected edge $-(g-1)$. Since $h' \ge 2z$ and $g \ge 4$, the generators $\pm(g-1)$ and $\pm s_j$ are pairwise distinct modulo $n$. $\square$

*Consequences:*
- For odd $g$ and $z \le (g+1)/2$, $h' = g + 1$ gives a proof of the bound $g^2 - 1$ that Exoo's Theorem 6 states without proof; the graphs are totally regular, so $n(2, z, g) \le g^2 - 1$, which implies the upper-bound part of Exoo's statement (verified in `table-entries/certs/witness_twisted_2_3_7_n48.json`, `table-entries/certs/witness_twisted_2_4_7_n48.json`, and `table-entries/certs/witness_twisted_2_3_9_n80.json`, matching `n = 24` for `(2,3,5)`).
- For even $g = 6, z = 3$, $h' = 6$ gives $n = 30$ (matching Exoo's $g^2 - g = 30$, and non-isomorphic to Exoo's graph as shown in Section 2.2).

### 4.3 Remark 4.3: Modular-4 Circulants (Published Product Construction With a Circulant Base)
**Remark 4.3.** *Let $h \ge 4$ and $n = 4h$. Choose a triangle-free, symmetric undirected generator set $S_U \subseteq \{4t : 1 \le t \le h-1\}$ of size $r$ (for example, any symmetric subset of $\{4(2j+1)\}$ when $h$ is even, supporting any even $r \le h/2$, and odd $r$ when $h/2$ is odd), and set $S_D = \{4j + 1 : 0 \le j < h\}$ (or a $z$-element subset yielding a 4-cycle). Then $\operatorname{Cay}(\mathbb{Z}_{4h}; S_U, S_D)$ is an $(r, z, 4)$-mixed graph.*

*Proof.* Every undirected step is $0 \pmod 4$ and every directed step is $+1 \pmod 4$, ruling out all closed walks of lengths 2 and 3 (since $S_U/4$ is triangle-free in $\mathbb{Z}_h$). For $S_D = \{4j+1 : 0 \le j < h\}$, the four directed steps $1, 1, 1, 4h-3 \in S_D$ sum to $4h \equiv 0$, giving girth 4. $\square$

*Relation to prior art:* This is the published lexicographic-product construction of `arXiv:2009.13709` and Jajcayová–Jajcay–Kiss–Porupsánszki (*Ann. Comb.* 30 (2026), no. 3, 797–815, online 3 November 2025, Section 2 / Corollary 2.2) specialized to a circulant base graph. Setting $h = z$ yields $n(2, z, 4) \le 4z$ only, which is already in print for $z = 4$ and $z \ge 8$ (Corollary 2.2) and is the same product with $C_5, C_6, C_7$ for $z = 5, 6, 7$. For `(3,7,4)@32` and `(4,9,4)@40`, Remark 4.3 uses $h = 8$ and $h = 10$ and equals published bounds in JJKP25. The `(3,9,4)` certificate on 36 vertices (`table-entries/certs/cayley_3_9_4_n36.json`) is **not** an instance of Remark 4.3 (no 3-regular Cayley graph on $\mathbb{Z}_9$ exists); likewise `(2,8,4)@28` and `(2,9,4)@32` lie below $4z$ via different circulant generator sets. For `(2,6,5) = 30`, the certificate graph `table-entries/certs/cayley_2_6_5_n30.json` is the circulant $\mathbb{Z}_{30}(\pm 5;\; 4, 9, 14, 19, 24, 29)$, which is the lexicographic product of a directed $C_5$ with $C_6$.

### 4.4 Remark 4.4: Parity Corollary to Theorem 6.3 ($g = 4$, Odd $r = 2z - 3 \ge 3$)
**Remark 4.4.** *For every integer $z \ge 3$, $n(2z - 3, z, 4) = 8z - 6$.*

*Proof.* Theorem 6.3 of `arXiv:2610.14110v1` gives $n(r, z, 4) \ge 3r + 2z + 2$ for $r \le 2z - 2$. At $r = 2z - 3$, this yields $n(2z - 3, z, 4) \ge 8z - 7$; because $r$ is odd, the handshaking lemma ($2|E| = rn$) forces $n$ even, so $n(2z - 3, z, 4) \ge 8z - 6$. Theorem 2.2 (`[jj1]`, Jajcayová–Jajcay 2025, Theorem 3.3 for $r \ge 2$) gives $n(r, z, 4) \le 2r + 4z = 8z - 6$. $\square$
This two-line observation (not stated explicitly in `arXiv:2610.14110v1`, which leaves these cells unbolded) accounts for `(5,4,4) = 26`, `(7,5,4) = 34`, `(9,6,4) = 42`, and `(11,7,4) = 50` (all four given explicit verified witnesses in `table-entries/certs/`).

### 4.5 Classification of All 21 Upper-Bound Certificates (12 Below Print, 3 Equal to JJKP25, 3 Longer-Cycle Products, 3 Realizing Exoo's Odd-$g$ Stated Bound)

| $(r,z,g)$ | Best UB Found in Print (Source) | Our Order $n$ | Classification (as of 2026-11-30) | Witness File | Group / Construction |
|---|---|---:|---|---|---|
| `(2,8,4)` | `32` (JJKP25 Cor. 2.2 (Ann. Comb. 30, 2026)) | **`28`** | Below best bound found in print (exact value) | `table-entries/certs/cayley_2_8_4_n28.json` | `Circulant Z_28(SE=[7, 21]; SA=[5, 6, 12, 13, 19, 20, 26, 27])` |
| `(2,9,4)` | `36` (JJKP25 Cor. 2.2 (Ann. Comb. 30, 2026)) | **`32`** | Below best bound found in print (exact value) | `table-entries/certs/cayley_2_9_4_n32.json` | `Cayley(Z32; SE=[4, 28], SA=[1, 5, 9, 13, 17, 20, 21, 25, 29])` |
| `(3,9,4)` | `40` (JJKP25 Sec. 2 (Ann. Comb. 30, 2026)) | **`36`** | Below best bound found in print (exact value) | `table-entries/certs/cayley_3_9_4_n36.json` | `Circulant Z_36(SE=[6, 18, 30]; SA=[1, 2, 7, 13, 14, 19, 25, 26, 31])` |
| `(3,2,5)` | `50` ([adg3] arXiv:2009.13709) | **`40`** | Below best bound found in print | `table-entries/certs/cayley_3_2_5_n40.json` | `Cayley(Z4:k3_Z10; SE=[11, 22, 33], SA=[37, 39])` |
| `(3,3,5)` | `50` ([adg3] arXiv:2009.13709) | **`42`** | Below best bound found in print | `table-entries/certs/cayley_3_3_5_n42.json` | `Cayley(Z7:k6_Z6; SE=[21, 25, 26], SA=[16, 19, 41])` |
| `(4,2,5)` | `95` ([adg3] arXiv:2009.13709) | **`50`** | Below best bound found in print | `table-entries/certs/cayley_4_2_5_n50.json` | `Cayley(Z5:k4_Z10; SE=[16, 22, 33, 36], SA=[21, 24])` |
| `(4,3,5)` | `95` ([adg3] arXiv:2009.13709) | **`60`** | Below best bound found in print | `table-entries/certs/cayley_4_3_5_n60.json` | `Cayley(Z6:k5_Z10; SE=[25, 32, 33, 41], SA=[27, 48, 52])` |
| `(5,2,5)` | `150` ([adg3] arXiv:2009.13709) | **`66`** | Below best bound found in print | `table-entries/certs/cayley_5_2_5_n66.json` | `Cayley(Z3:k2_Z22; SE=[11, 31, 33, 38, 59], SA=[36, 47])` |
| `(3,2,6)` | `84` ([adg3] arXiv:2009.13709) | **`48`** | Below best bound found in print | `table-entries/certs/cayley_3_2_6_n48.json` | `Cayley(Z8:k3_Z6; SE=[3, 5, 24], SA=[10, 14])` |
| `(3,3,6)` | `84` ([adg3] arXiv:2009.13709) | **`54`** | Below best bound found in print | `table-entries/certs/cayley_3_3_6_n54.json` | `Cayley(Z3:k2_Z18; SE=[9, 28, 45], SA=[5, 23, 41])` |
| `(2,2,7)` | `40` (Exoo Thm 7 [e5]) | **`37`** | Below best bound found in print | `table-entries/certs/cayley_2_2_7_n37.json` | `Cayley(Z37; SE=[1, 36], SA=[10, 11])` |
| `(2,2,9)` | `65` (Exoo Thm 7 [e5]) | **`61`** | Below best bound found in print | `table-entries/certs/cayley_2_2_9_n61.json` | `Cayley(Z61; SE=[1, 60], SA=[13, 14])` |
| `(2,6,4)` | `28` (Thm 2.2 [jj1]) | **`24`** | Published lexicographic product with longer cycle ($C_6$ or $C_7$) | `table-entries/certs/cayley_2_6_4_n24.json` | `Circulant Z_24(SE=[4, 20]; SA=[3, 7, 11, 15, 19, 23])` |
| `(2,7,4)` | `32` (Thm 2.2 [jj1]) | **`28`** | Published lexicographic product with longer cycle ($C_6$ or $C_7$) | `table-entries/certs/cayley_2_7_4_n28.json` | `Circulant Z_28(SE=[8, 20]; SA=[1, 5, 9, 13, 17, 21, 25])` |
| `(2,6,5)` | `50` (JJKP25 Sec. 2 (Ann. Comb. 30, 2026)) | **`30`** | Published lexicographic product with longer cycle ($C_6$ or $C_7$) | `table-entries/certs/cayley_2_6_5_n30.json` | `Circulant Z_30(SE=[5, 25]; SA=[4, 9, 14, 19, 24, 29])` |
| `(3,7,4)` | `32` (JJKP25 Sec. 2 (Ann. Comb. 30, 2026)) | **`32`** | Equals published JJKP25 (Ann. Comb. 30, 2026) bound | `table-entries/certs/cayley_3_7_4_n32.json` | `Cayley(Z32; SE=[7, 16, 25], SA=[3, 5, 12, 19, 21, 28, 30])` |
| `(3,8,4)` | `32` (JJKP25 Cor. 2.2 (Ann. Comb. 30, 2026)) | **`32`** | Equals published JJKP25 (Ann. Comb. 30, 2026) bound | `table-entries/certs/cayley_3_8_4_n32.json` | `Cayley(Z32; SE=[12, 16, 20], SA=[3, 7, 11, 15, 19, 23, 27, 31])` |
| `(4,9,4)` | `40` (JJKP25 Sec. 2 (Ann. Comb. 30, 2026)) | **`40`** | Equals published JJKP25 (Ann. Comb. 30, 2026) bound | `table-entries/certs/cayley_4_9_4_n40.json` | `Circulant Z_40(SE=[4, 16, 24, 36]; SA=[3, 7, 11, 15, 23, 27, 31, 35, 39])` |
| `(2,3,7)` | `48` (Exoo Thm 6 odd (arXiv:2207.05904, stated without proof; proved UB g^2 [e3])) | **`48`** | Explicit verified graph for Exoo Thm 6 odd stated bound | `table-entries/certs/cayley_2_3_7_n48.json` | `Circulant Z_48(SE=[18, 30]; SA=[7, 19, 43])` |
| `(2,4,7)` | `48` (Exoo Thm 6 odd (arXiv:2207.05904, stated without proof; proved UB g^2 [e3])) | **`48`** | Explicit verified graph for Exoo Thm 6 odd stated bound | `table-entries/certs/cayley_2_4_7_n48.json` | `Circulant Z_48(SE=[18, 30]; SA=[11, 23, 35, 47])` |
| `(2,3,9)` | `80` (Exoo Thm 6 odd (arXiv:2207.05904, stated without proof; proved UB g^2 [e3])) | **`80`** | Explicit verified graph for Exoo Thm 6 odd stated bound | `table-entries/certs/witness_twisted_2_3_9_n80.json` | `Theorem 4.2 circulant` |

## 5. Complete Enumeration and Certification of `(2,3,5)`-Cages on $n = 24$ Vertices

In the first part (`paper/note.md`), $n(2,3,5) = 24$ was determined and 24 non-isomorphic cages were found without exhausting the search space. Here we complete the exact count: **there are exactly 24 non-isomorphic $(2,3,5)$-cages on 24 vertices**, all with edge 2-factor $4 C_6$ and 18 isomorphic to their converse. In the primary computation, this is a computer result that depends on `table-entries/src/enum_235_2factors.py` (with `table-entries/src/verify_235_blocking.py` removing CaDiCaL from the trusted base). In the second check (`second-check/table-entries/README.md`), a solver-free recount reproduced the exact labeled-solution counts (`2,592` and `1,296`) and a separately written formula sharing no code with the primary files (`second-check/table-entries/src/own_2factor.py`) refuted all 25 other 2-factors and certified the same 24-class exhaustion on $4 C_6$, so the count no longer rests on one encoder.

### 5.1 Method: Exact Partition by Undirected 2-Factor
Every $(2,3,5)$-mixed graph on 24 vertices has a 2-regular undirected subgraph of girth $\ge 5$, i.e., a disjoint union of cycles whose lengths form an integer partition of 24 with all parts $\ge 5$. There are exactly **26** such partitions:
`[24]`, `[19,5]`, `[18,6]`, `[17,7]`, `[16,8]`, `[15,9]`, `[14,10]`, `[14,5,5]`, `[13,11]`, `[13,6,5]`, `[12,12]`, `[12,7,5]`, `[12,6,6]`, `[11,8,5]`, `[11,7,6]`, `[10,9,5]`, `[10,8,6]`, `[10,7,7]`, `[9,9,6]`, `[9,8,7]`, `[9,5,5,5]`, `[8,8,8]`, `[8,6,5,5]`, `[7,7,5,5]`, `[7,6,6,5]`, and `[6,6,6,6]` ($C_6^4$).

### 5.2 Results Under Two Option Sets of `table-entries/src/enum_235_2factors.py`
- **All 25 non-$C_6^4$ 2-factors:** Every one of the 25 partitions other than `[6,6,6,6]` is refuted **UNSAT** by `kissat 4.0.4` with `drat-trim` `s VERIFIED` under Option Set A (`lex_max`, `--use-reversal`, `tot`; `table-entries/out/tf_235_24_checkA.json`), and all 25 are also refuted by the same program with `lex_min`: **27** runs for the 25 2-factors, **19** with reversal and **8** without (**17** of the 25 2-factors only with reversal; `table-entries/out/tf_235_24_checkB*.json`).
- **$C_6^4 = [6,6,6,6]$ Exhaustion (Option Set A: `lex_max`, reversal, `tot`):** Found **24** non-isomorphic cages (`1296` labeled solutions blocked in `30.736 s`). Final blocked CNF (`8352` vars, `32880` clauses, SHA-256 `e4d00e309bc60f18745771ffcfa52907fcd8547635aa0ee2e3b2a65f2817439b`) refuted **UNSAT** by `kissat 4.0.4` (`3.501 s`) and verified by `drat-trim` (`5.293 s`, proof SHA-256 `f5443217de1a1abb2b36229a30abbd544f4813101ffb12973438ee27fa687c15`).
- **$C_6^4 = [6,6,6,6]$ Exhaustion (Option Set B: `lex_min`, no reversal, `tot`):** Found the **exact same 24** non-isomorphic cages (canonical `d6` set matches Option Set A and `certs/mixed_2_3_5_n24_found24.json` 24/24; `2592` labeled solutions blocked in `209.564 s`). Final blocked CNF (`8137` vars, `33530` clauses, SHA-256 `b2f461c4f5bd0e53e7a43deb97e40b5b0e73a8b89cb2845932ddc971ff651c3f`) refuted **UNSAT** by `kissat 4.0.4` (`38.189 s`) and verified by `drat-trim` (`28.372 s`, proof SHA-256 `9f5ad7a9e9ac003c983aed62b88b8f034a0a79a7c22874cccc03f0d655469a1a`).
- **Check of every blocking clause (`table-entries/src/verify_235_blocking.py`):** A second script that uses the same encoder, canonical form, and verifier checked all `31584` base + `1296` blocking clauses in Option Set A (`table-entries/out/verify_235_blocking_A.json`) and all `30938` base + `2592` blocking clauses in Option Set B (`table-entries/out/verify_235_blocking_B.json`). Every blocking clause covers all 432 primary arc variables `1..432` and decodes to a verified $(2,3,5)$-mixed graph isomorphic to one of the 24 cages in `table-entries/certs/enum_235_24_exact24.json` (`all_in_24_cage_set = true` for both). This removes CaDiCaL, not the encoder, from what must be trusted.

| 2-Factor Partition | Option Set A (`lex_max`, rev, `tot`) | Option Set A DRAT Proof SHA-256 (prefix) | Same Program With `lex_min`, `tot` | `lex_min` DRAT Proof SHA-256 (prefix) |
|---|---|---|---|---|
| `[24]` | UNSAT (91.708s, drat=True) | `82b7a166cf93ab81...` | UNSAT (rev, 138.509s, drat=True) | `f5c773780f8698cb...` |
| `[19, 5]` | UNSAT (103.704s, drat=True) | `b2f4f822dcfbcb1e...` | UNSAT (rev, 83.755s, drat=True) | `735fea03ae7c32bd...` |
| `[18, 6]` | UNSAT (71.927s, drat=True) | `50b4c8cdacd9619b...` | UNSAT (rev, 93.004s, drat=True) | `51af8dafa4003e0c...` |
| `[17, 7]` | UNSAT (33.905s, drat=True) | `4020dd26032b1b72...` | UNSAT (rev, 42.764s, drat=True) | `1bc6620ddfc34d18...` |
| `[16, 8]` | UNSAT (21.516s, drat=True) | `8c073d5b43100e5e...` | UNSAT (rev, 52.437s, drat=True) | `7958d2fd67add0ec...` |
| `[15, 9]` | UNSAT (17.88s, drat=True) | `c4a1e2c336a54e3e...` | UNSAT (rev, 74.268s, drat=True) | `21e526a4418e836a...` |
| `[14, 10]` | UNSAT (15.437s, drat=True) | `2ea6a03fe71b2456...` | UNSAT (rev, 47.963s, drat=True) | `c1d66aedec31e031...` |
| `[13, 11]` | UNSAT (13.651s, drat=True) | `a5689e6820081322...` | UNSAT (rev, 64.175s, drat=True) | `1d6d4de20f7342f7...` |
| `[12, 12]` | UNSAT (9.618s, drat=True) | `af9f7e505a6c3aa9...` | UNSAT (rev, 40.302s, drat=True) | `feffa4173b0b5488...` |
| `[14, 5, 5]` | UNSAT (14.994s, drat=True) | `8dc07058a1ab76fc...` | UNSAT (rev, 60.086s, drat=True) | `2b9fa553162d0557...` |
| `[13, 6, 5]` | UNSAT (30.748s, drat=True) | `de7cfc7a1e133814...` | UNSAT (rev, 118.841s, drat=True) | `35d153e238b43bd4...` |
| `[12, 7, 5]` | UNSAT (17.351s, drat=True) | `81beee7d442055e0...` | UNSAT (rev, 35.928s, drat=True) | `76cdf37bf4670822...` |
| `[12, 6, 6]` | UNSAT (8.331s, drat=True) | `2cd9b6da71795e68...` | UNSAT (rev, 45.531s, drat=True) | `a02d28696f421cd7...` |
| `[11, 8, 5]` | UNSAT (17.385s, drat=True) | `a6c1a3864bf1a641...` | UNSAT (no-rev, 154.549s, drat=True) | `ddd178d235945dc8...` |
| `[11, 7, 6]` | UNSAT (9.109s, drat=True) | `ebe552e1d110f196...` | UNSAT (no-rev, 71.261s, drat=True) | `b68adb468d07e6d3...` |
| `[10, 9, 5]` | UNSAT (13.695s, drat=True) | `f07b9dbb680f2492...` | UNSAT (rev, 55.369s, drat=True) | `01f086ae351866f9...` |
| `[10, 8, 6]` | UNSAT (18.559s, drat=True) | `ba11f7e0e63a1188...` | UNSAT (rev, 44.5s, drat=True) | `72a0b360cf0a2992...` |
| `[10, 7, 7]` | UNSAT (5.149s, drat=True) | `1eeed1d598972738...` | UNSAT (rev, 9.261s, drat=True) | `953fc731da02d331...` |
| `[9, 9, 6]` | UNSAT (5.089s, drat=True) | `05c068b3c3077865...` | UNSAT (rev, 64.276s, drat=True) | `68d5f5584f64bac8...` |
| `[9, 8, 7]` | UNSAT (5.225s, drat=True) | `aa8a3086bb47c444...` | UNSAT (no-rev, 79.185s, drat=True) | `293f2368754c8679...` |
| `[8, 8, 8]` | UNSAT (4.274s, drat=True) | `a7df9f0b95a3db2b...` | UNSAT (no-rev, 40.775s, drat=True) | `4778002ebaf60a43...` |
| `[9, 5, 5, 5]` | UNSAT (8.3s, drat=True) | `a73d716ab2909fad...` | UNSAT (no-rev, 32.988s, drat=True) | `d8b5c3112580c3aa...` |
| `[8, 6, 5, 5]` | UNSAT (8.945s, drat=True) | `bcd9b9066fcb1422...` | UNSAT (no-rev, 96.331s, drat=True) | `ca05875a0780d4bb...` |
| `[7, 7, 5, 5]` | UNSAT (3.805s, drat=True) | `9c8f1f325f75bb6f...` | UNSAT (no-rev, 24.009s, drat=True) | `fae6fc924b753510...` |
| `[7, 6, 6, 5]` | UNSAT (7.635s, drat=True) | `638ee8e0e8c0f0b8...` | UNSAT (no-rev, 70.566s, drat=True) | `76aee7be0d2c8fe4...` |
| `[6, 6, 6, 6]` | EXHAUSTED: 24 cages + final UNSAT (3.501s) | `f5443217de1a1abb...` | EXHAUSTED (no rev): 24 cages + final UNSAT (38.189s) | `9f5ad7a9e9ac003c...` |

## 6. Symmetry-Breaking Soundness Arguments

1. **`table-entries/src/encoder.py` (used for all $g \in \{4,5,6\}$ lower bounds):** Byte-for-byte identical to `src/encoder.py` (SHA-256 `5e9aa3a01de7bf89c1870f569f4e90ff59c6858eb8599adaccc34a3f46613396`). Its symmetry-breaking soundness argument is given in `paper/note.md` (Section 3), was checked in `second-check/README.md` (tests at girth 5 and 6 and three girth-4 cases with $r + z \le 3$), and was further tested at girth 4 with large degrees in `second-check/table-entries/README.md` (204 girth-4 acceptance tests, 0 rejections; 58 class-count rows passed, 0 failed).
2. **`table-entries/src/encoder_r1_high_g.py` (used for $r = 1, g \in \{7,8,9,10\}$, and also run on `(1,5,5)@22` and `(1,3,7)@22`):** Shares the `CNFBuilder`, cardinality counters, and lex-leader helper of `table-entries/src/encoder.py`. In any $(1, z, g)$-mixed graph ($g \ge 4$), every vertex is incident with one undirected edge, so a walk is non-backtracking iff it contains no two consecutive undirected edges, and every cycle of length $L \ge 3$ contains at least $\lceil L/2 \rceil \ge 2$ directed arcs. Rotating any cycle so its final step is an arc shows that girth $\ge g$ holds iff no vertex $u$ has a closed non-backtracking walk of length $L \in \{3, \dots, g-1\}$ ending with a directed arc. For symmetry breaking, `build_eb_root_r1` embeds the forced Extended Bound (`EB(1,z,g) = 2(g-2) + 2z`) rooted tree of Theorem 3.1: a directed spine $s_0 \to s_1 \to \dots \to s_{g-3}$ of $g-2$ vertices, the unique undirected matching partner $p_i$ of each spine vertex $s_i$, the $z$ in-neighbors $A$ of $s_0$, and the $z$ out-neighbors $B$ of $s_{g-3}$, with the remaining $n - \mathrm{EB}(1,z,g)$ vertices forming $X$. Generators are adjacent transpositions within $A$, within $B$, and within $X$, and optionally global arc reversal paired with the spine involution ($s_i \leftrightarrow s_{g-3-i}$, $p_i \leftrightarrow p_{g-3-i}$, $A_j \leftrightarrow B_j$, fixing $X$). Option Set A (`lex_max`, reversal, `tot`) and either Option Set B (`lex_min`, no reversal, `seq`) or B3 (`lex_min`, reversal, `tot`) were run on every decisive order; tested in `second-check/table-entries/README.md` (20 acceptance tests, 0 rejections; 47 class-count rows passed, 0 failed).
3. **`table-entries/src/enum_235_2factors.py` (used for `(2,3,5)@24`):** Partitions all $(2,3,5)$-mixed graphs on 24 vertices into the 26 integer partitions of 24 with parts $\ge 5$. Fixing one canonical labeling of the 2-factor $H$, the symmetry-breaking constraints are lex-leader constraints for elements of $\operatorname{Aut}(H)$ (cycle rotations, cycle reflections, exchanges of adjacent equal-length cycles) and optionally global arc reversal. Tested on `(2,2,5)@19` (unique cage, DRAT-verified) and checked in `second-check/table-entries/README.md`.

## 7. Pinned Reproduction Commands

**Pinned tool versions:** `kissat 4.0.4`, `cadical 3.1.0`, `drat-trim` commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985` (`drat-trim.c` SHA-256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`), `nauty 2.8.8` (`labelg`), Python `3.14`. Proof hashes reproduce with `kissat 4.0.4`. Every command below writes **only** to a temporary directory (`TMP=$(mktemp -d)`) and uses the **exact option-set flags recorded in `table-entries/certs/proof_manifest.json`** (Option Set A: `--sym-break lex_max --use-reversal --card-method tot`; Option Set B: `--sym-break lex_min --card-method seq`; Option Set B3: `--sym-break lex_min --use-reversal --card-method tot`).

```bash
# 1. Verify encoder immutability, unit tests, all 58 witnesses, all 24 (2,3,5)@24 cages, and both proof manifests
python3 table-entries/src/verify_all_certs.py --root-dir table-entries --ref-encoder src/encoder.py

# 2. Verify repository checksums and run all automated checks
./verify.sh

# 3. Reproduce (2,6,5)@29 under Option Set A (table-entries/out/sat_2_6_5_n29.json, CNF 26c5eef0be6cd30f...) and Option Set B (table-entries/out/encB_2_6_5_n29.json, CNF 4ce33ba931347189...)
TMP=$(mktemp -d)
python3 table-entries/src/solve_and_enum.py --mode decide --r 2 --z 6 --g 5 --n 29 --root-mode eb --sym-break lex_max --use-reversal --card-method tot --solver kissat --drat-trim drat-trim --work-dir "$TMP/a" --out-json "$TMP/a.json"
python3 table-entries/src/solve_and_enum.py --mode decide --r 2 --z 6 --g 5 --n 29 --root-mode eb --sym-break lex_min --card-method seq --solver kissat --drat-trim drat-trim --work-dir "$TMP/b" --out-json "$TMP/b.json"

# 4. Reproduce (1,4,7)@24 under Option Set A (CNF 9d4aef9557c92b69...) and Option Set B (CNF daf0369abea1a500...)
python3 table-entries/src/encoder_r1_high_g.py --z 4 --g 7 --n 24 --sym-break lex_max --use-reversal --card-method tot --solver kissat --drat-trim drat-trim --work-dir "$TMP/r17a" --out-json "$TMP/r17a.json"
python3 table-entries/src/encoder_r1_high_g.py --z 4 --g 7 --n 24 --sym-break lex_min --card-method seq --solver kissat --drat-trim drat-trim --work-dir "$TMP/r17b" --out-json "$TMP/r17b.json"

# 5. Reproduce (1,4,8)@28 under Option Set A (CNF aa776c17399b7eed...) and Option Set B3 (CNF b5849b0f4f748102...)
python3 table-entries/src/encoder_r1_high_g.py --z 4 --g 8 --n 28 --sym-break lex_max --use-reversal --card-method tot --solver kissat --drat-trim drat-trim --work-dir "$TMP/r18a" --out-json "$TMP/r18a.json"
python3 table-entries/src/encoder_r1_high_g.py --z 4 --g 8 --n 28 --sym-break lex_min --use-reversal --card-method tot --solver kissat --drat-trim drat-trim --work-dir "$TMP/r18b" --out-json "$TMP/r18b.json"

# 6. Reproduce the (2,3,5)@24 C_6^4 exact exhaustion + blocking-clause check + DRAT refutation (Option Set A)
python3 table-entries/src/enum_235_2factors.py --n 24 --z 3 --mode enum --parts 6,6,6,6 --sym-break lex_max --use-reversal --card-method tot --drat-trim drat-trim --work-dir "$TMP/e235" --out-json "$TMP/e235.json"
python3 table-entries/src/verify_235_blocking.py --enum-json "$TMP/e235.json" --blocked-cnf "$TMP/e235/p_6_6_6_6/blocked_final.cnf" --out-json "$TMP/ver235.json"
rm -rf "$TMP"
```

## 8. Entries With Timeouts and What Remains Open

Every timeout below is strictly `unknown` and is not evidence of existence or non-existence.

| $(r,z,g)$ | Final $[\text{LB},\text{UB}]$ | Outcome | Timed-Out Orders (Seconds Spent) | Total SAT Time (s) |
|---|---|---|---|---:|
| `(2,6,4)` | `[24, 24]` | exact (by computer) | n=25 (180.01s), n=26 (180.01s), n=27 (180.03s) | 549.85 |
| `(2,7,4)` | `[27, 28]` | improved both | n=27 (180.01s) | 191.19 |
| `(3,7,4)` | `[30, 32]` | lower bound raised | n=30 (180.01s) | 184.35 |
| `(4,6,4)` | `[30, 32]` | lower bound raised | n=30 (120.05s), n=31 (120.02s) | 262.93 |
| `(4,9,4)` | `[38, 40]` | lower bound raised | n=38 (120.01s) | 239.69 |
| `(5,7,4)` | `[36, 38]` | lower bound raised | n=36 (120.11s) | 132.7 |
| `(5,8,4)` | `[38, 40]` | lower bound raised | n=38 (120.02s) | 127.42 |
| `(6,7,4)` | `[39, 40]` | lower bound raised | n=39 (480.02s) | 537.26 |
| `(6,8,4)` | `[41, 44]` | lower bound raised | n=41 (120.03s) | 150.57 |
| `(6,9,4)` | `[44, 48]` | lower bound raised | n=44 (120.01s) | 294.88 |
| `(7,9,4)` | `[48, 50]` | lower bound raised | n=48 (480.03s) | 593.11 |
| `(8,8,4)` | `[48, 48]` | exact (by computer) | n=47 (240.01s) | 477.62 |
| `(8,9,4)` | `[50, 52]` | lower bound raised | n=50 (120.02s) | 234.79 |
| `(9,9,4)` | `[54, 54]` | exact (by computer) | n=52 (480.03s) | 618.34 |
| `(3,2,5)` | `[28, 40]` | upper bound lowered | n=28 (240.04s), n=30 (240.11s) | 480.15 |
| `(3,4,5)` | `[36, 50]` | lower bound raised | n=36 (120.01s) | 143.86 |
| `(3,5,5)` | `[40, 50]` | lower bound raised | n=40 (120.01s) | 471.29 |
| `(3,6,5)` | `[42, 50]` | lower bound raised | n=42 (120.02s) | 221.01 |
| `(4,1,5)` | `[32, 34]` | lower bound raised | n=32 (240.01s), n=33 (240.01s) | 527.66 |
| `(5,1,5)` | `[42, 50]` | unimproved | n=42 (180.01s) | 180.01 |
| `(6,1,5)` | `[54, 200]` | unimproved | n=54 (180.01s) | 180.01 |
| `(1,5,6)` | `[28, 30]` | lower bound raised | n=28 (240.01s) | 396.02 |
| `(2,4,6)` | `[32, 36]` | lower bound raised | n=32 (180.01s) | 240.96 |
| `(2,5,6)` | `[35, 36]` | lower bound raised | n=35 (180.01s) | 374.55 |
| `(3,4,6)` | `[46, 84]` | lower bound raised | n=46 (120.04s) | 171.54 |
| `(3,5,6)` | `[48, 84]` | lower bound raised | n=48 (120.01s) | 168.48 |
| `(5,1,6)` | `[68, 72]` | unimproved | n=68 (180.02s) | 180.02 |
| `(1,3,8)` | `[26, 28]` | lower bound raised | n=26 (180.01s) | 233.4 |
| `(1,3,9)` | `[28, 32]` | lower bound raised | n=28 (180.03s), n=30 (180.02s) | 413.72 |
| `(1,3,10)` | `[30, 36]` | lower bound raised | n=30 (180.01s), n=32 (180.01s), n=34 (180.02s) | 631.08 |

## 9. Complete Inventory of All 233 `+` Entries in Tables 3–10 ($r \ge 1$)

Every `+` entry from Tables 3–10 (excluding $r = 0$) of `arXiv:2610.14110v1` is listed below with its raw printed table entry, Moore/EB bound, best bounds found in print as of 2026-11-30 ($\text{LB} = \max(\text{table},\; \text{Theorem 6.3} + \text{parity})$ and $\text{UB}$ including JJKP25 *Ann. Comb.* 30 (2026), with bounds stated without proof explicitly marked), final lower/upper bounds, outcome, and evidence. Note that for the four shaded Theorem 6.3 cells `(6,4,4)`, `(8,5,4)`, `(10,6,4)`, `(11,6,4)` where the paper's algorithmic search stopped early (`27, 34, 41, 44`), the exact values are `28, 36, 44, 46`, and for `(5,3..5,6)` the `(5,6)`-cage has 42 vertices so `[adg3]` gives `252`.

In `table-entries/out/summary_ledger.json`, and in the archived programs and logs that read it, the nine outcomes are stored under short keys: `exact_settled` (exact, by computer), `exact_prev_tranche` (exact, first part), `improved_both` (improved both), `improved_lb_sat` (lower bound raised), `improved_ub` (upper bound lowered), `exact_from_paper_thms` (exact from published theorems), `explicit_witness_for_stated_bound` (explicit graph for stated bound), `exact_order_count_open` (exact order, count open), and `unknown` (unimproved).

| Tbl | $(r,z,g)$ | Paper Entry | EB | Best Bounds in Print (UB Source) | Final $[\text{LB},\text{UB}]$ | Outcome | Evidence |
|---:|---|---|---:|---|---|---|---|
| 3 | `(1,3,3)` | `$8_{0}^{20+}$` | 8 | [8, 8] (Thm 5.1 [dp4]) | `[8, 8]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(1,4,3)` | `$10_{0}^{20+}$` | 10 | [10, 10] (Thm 5.1 [dp4]) | `[10, 10]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(1,5,3)` | `$12_{0}^{20+}$` | 12 | [12, 12] (Thm 5.1 [dp4]) | `[12, 12]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(1,6,3)` | `$14_{0}^{20+}$` | 14 | [14, 14] (Thm 5.1 [dp4]) | `[14, 14]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(1,7,3)` | `$16_{0}^{20+}$` | 16 | [16, 16] (Thm 5.1 [dp4]) | `[16, 16]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(1,8,3)` | `$18_{0}^{20+}$` | 18 | [18, 18] (Thm 5.1 [dp4]) | `[18, 18]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(1,9,3)` | `$20_{0}^{20+}$` | 20 | [20, 20] (Thm 5.1 [dp4]) | `[20, 20]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(1,10,3)` | `$22_{0}^{20+}$` | 22 | [22, 22] (Thm 5.1 [dp4]) | `[22, 22]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(2,3,3)` | `$9_{0}^{20+}$` | 9 | [9, 9] (Thm 5.1 [dp4]) | `[9, 9]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(2,4,3)` | `$11_{0}^{20+}$` | 11 | [11, 11] (Thm 5.1 [dp4]) | `[11, 11]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(2,5,3)` | `$13_{0}^{20+}$` | 13 | [13, 13] (Thm 5.1 [dp4]) | `[13, 13]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(2,6,3)` | `$15_{0}^{20+}$` | 15 | [15, 15] (Thm 5.1 [dp4]) | `[15, 15]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(2,7,3)` | `$17_{0}^{20+}$` | 17 | [17, 17] (Thm 5.1 [dp4]) | `[17, 17]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(2,8,3)` | `$19_{0}^{20+}$` | 19 | [19, 19] (Thm 5.1 [dp4]) | `[19, 19]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(2,9,3)` | `$21_{0}^{20+}$` | 21 | [21, 21] (Thm 5.1 [dp4]) | `[21, 21]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(2,10,3)` | `$23_{0}^{20+}$` | 23 | [23, 23] (Thm 5.1 [dp4]) | `[23, 23]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(3,2,3)` | `$8_{0}^{20+}$` | 8 | [8, 8] (Thm 5.1 [dp4]) | `[8, 8]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(3,3,3)` | `$10_{0}^{20+}$` | 10 | [10, 10] (Thm 5.1 [dp4]) | `[10, 10]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(3,4,3)` | `$12_{0}^{20+}$` | 12 | [12, 12] (Thm 5.1 [dp4]) | `[12, 12]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(3,5,3)` | `$14_{0}^{20+}$` | 14 | [14, 14] (Thm 5.1 [dp4]) | `[14, 14]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(3,6,3)` | `$16_{0}^{20+}$` | 16 | [16, 16] (Thm 5.1 [dp4]) | `[16, 16]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(3,7,3)` | `$18_{0}^{20+}$` | 18 | [18, 18] (Thm 5.1 [dp4]) | `[18, 18]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(3,8,3)` | `$20_{0}^{20+}$` | 20 | [20, 20] (Thm 5.1 [dp4]) | `[20, 20]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(3,9,3)` | `$22_{0}^{20+}$` | 22 | [22, 22] (Thm 5.1 [dp4]) | `[22, 22]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(3,10,3)` | `$24_{0}^{20+}$` | 24 | [24, 24] (Thm 5.1 [dp4]) | `[24, 24]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(4,2,3)` | `$9_{0}^{20+}$` | 9 | [9, 9] (Thm 5.1 [dp4]) | `[9, 9]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(4,3,3)` | `$11_{0}^{20+}$` | 11 | [11, 11] (Thm 5.1 [dp4]) | `[11, 11]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(4,4,3)` | `$13_{0}^{20+}$` | 13 | [13, 13] (Thm 5.1 [dp4]) | `[13, 13]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(4,5,3)` | `$15_{0}^{20+}$` | 15 | [15, 15] (Thm 5.1 [dp4]) | `[15, 15]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(4,6,3)` | `$17_{0}^{20+}$` | 17 | [17, 17] (Thm 5.1 [dp4]) | `[17, 17]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(4,7,3)` | `$19_{0}^{20+}$` | 19 | [19, 19] (Thm 5.1 [dp4]) | `[19, 19]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(4,8,3)` | `$21_{0}^{20+}$` | 21 | [21, 21] (Thm 5.1 [dp4]) | `[21, 21]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(4,9,3)` | `$23_{0}^{20+}$` | 23 | [23, 23] (Thm 5.1 [dp4]) | `[23, 23]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(4,10,3)` | `$25_{0}^{20+}$` | 25 | [25, 25] (Thm 5.1 [dp4]) | `[25, 25]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(5,2,3)` | `$10_{0}^{20+}$` | 10 | [10, 10] (Thm 5.1 [dp4]) | `[10, 10]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(5,3,3)` | `$12_{0}^{20+}$` | 12 | [12, 12] (Thm 5.1 [dp4]) | `[12, 12]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(5,4,3)` | `$14_{0}^{20+}$` | 14 | [14, 14] (Thm 5.1 [dp4]) | `[14, 14]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(5,5,3)` | `$16_{0}^{20+}$` | 16 | [16, 16] (Thm 5.1 [dp4]) | `[16, 16]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(5,6,3)` | `$18_{0}^{20+}$` | 18 | [18, 18] (Thm 5.1 [dp4]) | `[18, 18]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(5,7,3)` | `$20_{0}^{20+}$` | 20 | [20, 20] (Thm 5.1 [dp4]) | `[20, 20]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(5,8,3)` | `$22_{0}^{20+}$` | 22 | [22, 22] (Thm 5.1 [dp4]) | `[22, 22]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(5,9,3)` | `$24_{0}^{20+}$` | 24 | [24, 24] (Thm 5.1 [dp4]) | `[24, 24]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(5,10,3)` | `$26_{0}^{20+}$` | 26 | [26, 26] (Thm 5.1 [dp4]) | `[26, 26]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(6,2,3)` | `$11_{0}^{20+}$` | 11 | [11, 11] (Thm 5.1 [dp4]) | `[11, 11]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(6,3,3)` | `$13_{0}^{20+}$` | 13 | [13, 13] (Thm 5.1 [dp4]) | `[13, 13]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(6,4,3)` | `$15_{0}^{20+}$` | 15 | [15, 15] (Thm 5.1 [dp4]) | `[15, 15]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(6,5,3)` | `$17_{0}^{20+}$` | 17 | [17, 17] (Thm 5.1 [dp4]) | `[17, 17]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(6,6,3)` | `$19_{0}^{20+}$` | 19 | [19, 19] (Thm 5.1 [dp4]) | `[19, 19]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(6,7,3)` | `$21_{0}^{20+}$` | 21 | [21, 21] (Thm 5.1 [dp4]) | `[21, 21]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(6,8,3)` | `$23_{0}^{20+}$` | 23 | [23, 23] (Thm 5.1 [dp4]) | `[23, 23]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(6,9,3)` | `$25_{0}^{20+}$` | 25 | [25, 25] (Thm 5.1 [dp4]) | `[25, 25]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 3 | `(6,10,3)` | `$27_{0}^{20+}$` | 27 | [27, 27] (Thm 5.1 [dp4]) | `[27, 27]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 4 | `(1,5,4)` | `$18_{4}^{1+}$` | 14 | [18, 18] ([ahm6]/Thm 4.2) | `[18, 18]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 4 | `(1,7,4)` | `$24_{6}^{+}$` | 18 | [24, 24] ([ahm6]/Thm 4.2) | `[24, 24]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 4 | `(1,8,4)` | `$26_{6}^{1+}$` | 20 | [26, 26] ([ahm7]/Thm 4.2) | `[26, 26]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 4 | `(1,9,4)` | `$28_{6}^{+}$` | 22 | [28, 30] ([ahm6]/Thm 4.2) | `[30, 30]` | exact (by computer) | DRAT UNSAT@28 (2 opt sets); 2nd enc: 1 of 1; wit:witness_Mzg_1_9_4_n30.json |
| 4 | `(2,2,4)` | `$12_{2}^{20+}$` | 10 | [12, 12] (Thm 2.2 [jj1]) | `[12, 12]` | exact order, count open | Exact order 12 by Thm 6.3 (shaded; search stopped at 12); cage count open |
| 4 | `(2,3,4)` | `$16_{4}^{20+}$` | 12 | [16, 16] (Thm 2.2 [jj1]) | `[16, 16]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 4 | `(2,5,4)` | `$20_{4}^{1+}$` | 16 | [20, 24] (Thm 2.2 [jj1]) | `[20, 20]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 4 | `(2,6,4)` | `$24_{6}^{+}$` | 18 | [24, 28] (Thm 2.2 [jj1]) | `[24, 24]` | exact (by computer) | 2nd enc: 0 of 0; wit:cayley_2_6_4_n24.json; TO@25(180.01s),TO@26(180.01s),TO@27(180.03s) |
| 4 | `(2,7,4)` | `$25_{5}^{+}$` | 20 | [25, 32] (Thm 2.2 [jj1]) | `[27, 28]` | improved both | DRAT UNSAT@26 (2 opt sets); 2nd enc: 2 of 2; wit:cayley_2_7_4_n28.json; TO@27(180.01s) |
| 4 | `(2,8,4)` | `$25_{3}^{+}$` | 22 | [25, 32] (JJKP25 Cor. 2.2 (Ann. Comb. 30, 2026)) | `[28, 28]` | exact (by computer) | DRAT UNSAT@27 (2 opt sets); 2nd enc: 3 of 3; wit:cayley_2_8_4_n28.json |
| 4 | `(2,9,4)` | `$27_{3}^{+}$` | 24 | [27, 36] (JJKP25 Cor. 2.2 (Ann. Comb. 30, 2026)) | `[32, 32]` | exact (by computer) | DRAT UNSAT@31 (2 opt sets); 2nd enc: 5 of 5; wit:cayley_2_9_4_n32.json |
| 4 | `(3,2,4)` | `$14_{2}^{20+}$` | 12 | [14, 14] (Thm 2.2 [jj1]) | `[14, 14]` | exact order, count open | Exact order 14 by Thm 6.3 (shaded; search stopped at 14); cage count open |
| 4 | `(3,3,4)` | `$18_{4}^{20+}$` | 14 | [18, 18] (Thm 2.2 [jj1]) | `[18, 18]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 4 | `(3,4,4)` | `$20_{4}^{+}$` | 16 | [20, 22] (Thm 2.2 [jj1]) | `[22, 22]` | exact (by computer) | DRAT UNSAT@20 (2 opt sets); 2nd enc: 1 of 1; wit:witness_jj25_3_4_4_n22.json |
| 4 | `(3,5,4)` | `$22_{4}^{+}$` | 18 | [22, 24] ([adg3] arXiv:2009.13709) | `[24, 24]` | exact (by computer) | DRAT UNSAT@22 (2 opt sets); 2nd enc: 1 of 1; wit:witness_adg3_3_5_4_n24.json |
| 4 | `(3,6,4)` | `$24_{4}^{+}$` | 20 | [24, 24] ([adg3] arXiv:2009.13709) | `[24, 24]` | exact from published theorems | wit:witness_adg3_3_6_4_n24.json |
| 4 | `(3,7,4)` | `$26_{4}^{+}$` | 22 | [26, 32] (JJKP25 Sec. 2 (Ann. Comb. 30, 2026)) | `[30, 32]` | lower bound raised | DRAT UNSAT@28 (2 opt sets); 2nd enc: 2 of 2; wit:cayley_3_7_4_n32.json; TO@30(180.01s) |
| 4 | `(3,8,4)` | `$26_{2}^{+}$` | 24 | [28, 32] (JJKP25 Cor. 2.2 (Ann. Comb. 30, 2026)) | `[32, 32]` | exact (by computer) | DRAT UNSAT@30 (2 opt sets); 1 Thm6.3 gap orders DRAT-refuted; 2nd enc: 3 of 3; wit:cayley_3_8_4_n32.json |
| 4 | `(3,9,4)` | `$28_{2}^{+}$` | 26 | [30, 40] (JJKP25 Sec. 2 (Ann. Comb. 30, 2026)) | `[36, 36]` | exact (by computer) | DRAT UNSAT@34 (2 opt sets); 1 Thm6.3 gap orders DRAT-refuted; 2nd enc: 4 of 4; wit:cayley_3_9_4_n36.json |
| 4 | `(4,2,4)` | `$16_{2}^{20+}$` | 14 | [16, 16] (Thm 2.2 [jj1]) | `[16, 16]` | exact order, count open | Exact order 16 by Thm 6.3 (shaded; search stopped at 16); cage count open |
| 4 | `(4,3,4)` | `$20_{4}^{20+}$` | 16 | [20, 20] (Thm 2.2 [jj1]) | `[20, 20]` | exact order, count open | Exact order 20 by Thm 6.3 (shaded; search stopped at 20); cage count open |
| 4 | `(4,4,4)` | `$21_{3}^{+}$` | 18 | [22, 24] (Thm 2.2 [jj1]) | `[24, 24]` | exact (by computer) | DRAT UNSAT@23 (2 opt sets); 1 Thm6.3 gap orders DRAT-refuted; 2nd enc: 3 of 3; wit:witness_jj25_4_4_4_n24.json |
| 4 | `(4,5,4)` | `$23_{3}^{+}$` | 20 | [24, 28] (Thm 2.2 [jj1]) | `[28, 28]` | exact (by computer) | DRAT UNSAT@27 (2 opt sets); 1 Thm6.3 gap orders DRAT-refuted; 2nd enc: 5 of 5; wit:witness_jj25_4_5_4_n28.json |
| 4 | `(4,6,4)` | `$25_{3}^{+}$` | 22 | [26, 32] (Thm 2.2 [jj1]) | `[30, 32]` | lower bound raised | DRAT UNSAT@29 (2 opt sets); 1 Thm6.3 gap orders DRAT-refuted; 2nd enc: 5 of 5; TO@30(120.05s),TO@31(120.02s) |
| 4 | `(4,7,4)` | `$27_{3}^{+}$` | 24 | [28, 32] ([adg3] arXiv:2009.13709) | `[32, 32]` | exact (by computer) | DRAT UNSAT@31 (2 opt sets); 1 Thm6.3 gap orders DRAT-refuted; 2nd enc: 5 of 5; wit:witness_adg3_4_7_4_n32.json |
| 4 | `(4,8,4)` | `$29_{3}^{+}$` | 26 | [30, 32] ([adg3] arXiv:2009.13709) | `[32, 32]` | exact (by computer) | DRAT UNSAT@31 (2 opt sets); 1 Thm6.3 gap orders DRAT-refuted; 2nd enc: 3 of 3; wit:witness_adg3_4_8_4_n32.json |
| 4 | `(4,9,4)` | `$31_{3}^{+}$` | 28 | [32, 40] (JJKP25 Sec. 2 (Ann. Comb. 30, 2026)) | `[38, 40]` | lower bound raised | DRAT UNSAT@37 (2 opt sets); 1 Thm6.3 gap orders DRAT-refuted; 2nd enc: 7 of 7; wit:cayley_4_9_4_n40.json; TO@38(120.01s) |
| 4 | `(5,2,4)` | `$18_{2}^{20+}$` | 16 | [18, 18] (Thm 2.2 [jj1]) | `[18, 18]` | exact order, count open | Exact order 18 by Thm 6.3 (shaded; search stopped at 18); cage count open |
| 4 | `(5,3,4)` | `$22_{4}^{20+}$` | 18 | [22, 22] (Thm 2.2 [jj1]) | `[22, 22]` | exact order, count open | Exact order 22 by Thm 6.3 (shaded; search stopped at 22); cage count open |
| 4 | `(5,4,4)` | `$24_{4}^{+}$` | 20 | [26, 26] (Thm 2.2 [jj1]) | `[26, 26]` | exact from published theorems | 1 Thm6.3 gap orders DRAT-refuted; wit:witness_jj25_5_4_4_n26.json |
| 4 | `(5,5,4)` | `$26_{4}^{+}$` | 22 | [28, 30] (Thm 2.2 [jj1]) | `[30, 30]` | exact (by computer) | DRAT UNSAT@28 (2 opt sets); 1 Thm6.3 gap orders DRAT-refuted; 2nd enc: 2 of 2; wit:witness_jj25_5_5_4_n30.json |
| 4 | `(5,6,4)` | `$28_{4}^{+}$` | 24 | [30, 34] (Thm 2.2 [jj1]) | `[34, 34]` | exact (by computer) | DRAT UNSAT@32 (2 opt sets); 1 Thm6.3 gap orders DRAT-refuted; 2nd enc: 3 of 3; wit:witness_jj25_5_6_4_n34.json |
| 4 | `(5,7,4)` | `$30_{4}^{+}$` | 26 | [32, 38] (Thm 2.2 [jj1]) | `[36, 38]` | lower bound raised | DRAT UNSAT@34 (2 opt sets); 1 Thm6.3 gap orders DRAT-refuted; 2nd enc: 3 of 3; TO@36(120.11s) |
| 4 | `(5,8,4)` | `$32_{4}^{+}$` | 28 | [34, 40] ([adg3] arXiv:2009.13709) | `[38, 40]` | lower bound raised | DRAT UNSAT@36 (2 opt sets); 1 Thm6.3 gap orders DRAT-refuted; 2nd enc: 3 of 3; TO@38(120.02s) |
| 4 | `(5,9,4)` | `$34_{4}^{+}$` | 30 | [36, 40] ([adg3] arXiv:2009.13709) | `[40, 40]` | exact (by computer) | DRAT UNSAT@38 (2 opt sets); 1 Thm6.3 gap orders DRAT-refuted; 2nd enc: 3 of 3; wit:witness_adg3_5_9_4_n40.json |
| 4 | `(6,2,4)` | `$20_{2}^{20+}$` | 18 | [20, 20] (Thm 2.2 [jj1]) | `[20, 20]` | exact order, count open | Exact order 20 by Thm 6.3 (shaded; search stopped at 20); cage count open |
| 4 | `(6,3,4)` | `$24_{4}^{20+}$` | 20 | [24, 24] (Thm 2.2 [jj1]) | `[24, 24]` | exact order, count open | Exact order 24 by Thm 6.3 (shaded; search stopped at 24); cage count open |
| 4 | `(6,4,4)` | `$27_{5}^{+}$` | 22 | [28, 28] (Thm 2.2 [jj1]) | `[28, 28]` | exact order, count open | Exact order 28 by Thm 6.3 (shaded; search stopped at 27); cage count open |
| 4 | `(6,5,4)` | `$28_{4}^{+}$` | 24 | [30, 32] (Thm 2.2 [jj1]) | `[32, 32]` | exact (by computer) | DRAT UNSAT@31 (2 opt sets); 2 Thm6.3 gap orders DRAT-refuted; 2nd enc: 4 of 4; wit:witness_jj25_6_5_4_n32.json |
| 4 | `(6,6,4)` | `$29_{3}^{+}$` | 26 | [32, 36] (Thm 2.2 [jj1]) | `[36, 36]` | exact (by computer) | DRAT UNSAT@35 (2 opt sets); 3 Thm6.3 gap orders DRAT-refuted; 2nd enc: 7 of 7; wit:witness_jj25_6_6_4_n36.json |
| 4 | `(6,7,4)` | `$31_{3}^{+}$` | 28 | [34, 40] (Thm 2.2 [jj1]) | `[39, 40]` | lower bound raised | DRAT UNSAT@38 (2 opt sets); 3 Thm6.3 gap orders DRAT-refuted; 2nd enc: 8 of 8; TO@39(480.02s) |
| 4 | `(6,8,4)` | `$33_{3}^{+}$` | 30 | [36, 44] (Thm 2.2 [jj1]) | `[41, 44]` | lower bound raised | DRAT UNSAT@40 (2 opt sets); 3 Thm6.3 gap orders DRAT-refuted; 2nd enc: 8 of 8; TO@41(120.03s) |
| 4 | `(6,9,4)` | `$34_{2}^{+}$` | 32 | [38, 48] (Thm 2.2 [jj1]) | `[44, 48]` | lower bound raised | DRAT UNSAT@43 (2 opt sets); 4 Thm6.3 gap orders DRAT-refuted; 2nd enc: 10 of 10; TO@44(120.01s) |
| 4 | `(7,2,4)` | `$22_{2}^{20+}$` | 20 | [22, 22] (Thm 2.2 [jj1]) | `[22, 22]` | exact order, count open | Exact order 22 by Thm 6.3 (shaded; search stopped at 22); cage count open |
| 4 | `(7,3,4)` | `$26_{4}^{20+}$` | 22 | [26, 26] (Thm 2.2 [jj1]) | `[26, 26]` | exact order, count open | Exact order 26 by Thm 6.3 (shaded; search stopped at 26); cage count open |
| 4 | `(7,4,4)` | `$30_{6}^{20+}$` | 24 | [30, 30] (Thm 2.2 [jj1]) | `[30, 30]` | exact order, count open | Exact order 30 by Thm 6.3 (shaded; search stopped at 30); cage count open |
| 4 | `(7,5,4)` | `$32_{6}^{+}$` | 26 | [34, 34] (Thm 2.2 [jj1]) | `[34, 34]` | exact from published theorems | 1 Thm6.3 gap orders DRAT-refuted; wit:witness_jj25_7_5_4_n34.json |
| 4 | `(7,6,4)` | `$34_{6}^{+}$` | 28 | [36, 38] (Thm 2.2 [jj1]) | `[38, 38]` | exact (by computer) | DRAT UNSAT@36 (2 opt sets); 1 Thm6.3 gap orders DRAT-refuted; 2nd enc: 2 of 2; wit:witness_jj25_7_6_4_n38.json |
| 4 | `(7,7,4)` | `$34_{4}^{+}$` | 30 | [38, 42] (Thm 2.2 [jj1]) | `[42, 42]` | exact (by computer) | DRAT UNSAT@40 (2 opt sets); 2 Thm6.3 gap orders DRAT-refuted; 2nd enc: 4 of 4; wit:witness_jj25_7_7_4_n42.json |
| 4 | `(7,8,4)` | `$34_{2}^{+}$` | 32 | [40, 46] (Thm 2.2 [jj1]) | `[46, 46]` | exact (by computer) | DRAT UNSAT@44 (2 opt sets); 3 Thm6.3 gap orders DRAT-refuted; 2nd enc: 5 of 6; wit:witness_jj25_7_8_4_n46.json |
| 4 | `(7,9,4)` | `$36_{2}^{+}$` | 34 | [42, 50] (Thm 2.2 [jj1]) | `[48, 50]` | lower bound raised | DRAT UNSAT@46 (2 opt sets); 3 Thm6.3 gap orders DRAT-refuted; 2nd enc: 6 of 6; TO@48(480.03s) |
| 4 | `(8,2,4)` | `$24_{2}^{20+}$` | 22 | [24, 24] (Thm 2.2 [jj1]) | `[24, 24]` | exact order, count open | Exact order 24 by Thm 6.3 (shaded; search stopped at 24); cage count open |
| 4 | `(8,3,4)` | `$28_{4}^{20+}$` | 24 | [28, 28] (Thm 2.2 [jj1]) | `[28, 28]` | exact order, count open | Exact order 28 by Thm 6.3 (shaded; search stopped at 28); cage count open |
| 4 | `(8,4,4)` | `$32_{6}^{20+}$` | 26 | [32, 32] (Thm 2.2 [jj1]) | `[32, 32]` | exact order, count open | Exact order 32 by Thm 6.3 (shaded; search stopped at 32); cage count open |
| 4 | `(8,5,4)` | `$34_{6}^{+}$` | 28 | [36, 36] (Thm 2.2 [jj1]) | `[36, 36]` | exact order, count open | Exact order 36 by Thm 6.3 (shaded; search stopped at 34); cage count open |
| 4 | `(8,6,4)` | `$35_{5}^{+}$` | 30 | [38, 40] (Thm 2.2 [jj1]) | `[40, 40]` | exact (by computer) | DRAT UNSAT@39 (2 opt sets); 3 Thm6.3 gap orders DRAT-refuted; 2nd enc: 5 of 5; wit:witness_jj25_8_6_4_n40.json |
| 4 | `(8,7,4)` | `$37_{5}^{+}$` | 32 | [40, 44] (Thm 2.2 [jj1]) | `[44, 44]` | exact (by computer) | DRAT UNSAT@43 (2 opt sets); 3 Thm6.3 gap orders DRAT-refuted; 2nd enc: 7 of 7; wit:witness_jj25_8_7_4_n44.json |
| 4 | `(8,8,4)` | `$36_{2}^{+}$` | 34 | [42, 48] (Thm 2.2 [jj1]) | `[48, 48]` | exact (by computer) | DRAT UNSAT@47 (2 opt sets); 6 Thm6.3 gap orders DRAT-refuted; 2nd enc: 12 of 12; wit:witness_jj25_8_8_4_n48.json; TO@47(240.01s) |
| 4 | `(8,9,4)` | `$38_{2}^{+}$` | 36 | [44, 52] (Thm 2.2 [jj1]) | `[50, 52]` | lower bound raised | DRAT UNSAT@49 (2 opt sets); 6 Thm6.3 gap orders DRAT-refuted; 2nd enc: 11 of 12; TO@50(120.02s) |
| 4 | `(9,2,4)` | `$26_{2}^{20+}$` | 24 | [26, 26] (Thm 2.2 [jj1]) | `[26, 26]` | exact order, count open | Exact order 26 by Thm 6.3 (shaded; search stopped at 26); cage count open |
| 4 | `(9,3,4)` | `$30_{4}^{20+}$` | 26 | [30, 30] (Thm 2.2 [jj1]) | `[30, 30]` | exact order, count open | Exact order 30 by Thm 6.3 (shaded; search stopped at 30); cage count open |
| 4 | `(9,4,4)` | `$34_{6}^{20+}$` | 28 | [34, 34] (Thm 2.2 [jj1]) | `[34, 34]` | exact order, count open | Exact order 34 by Thm 6.3 (shaded; search stopped at 34); cage count open |
| 4 | `(9,5,4)` | `$38_{8}^{20+}$` | 30 | [38, 38] (Thm 2.2 [jj1]) | `[38, 38]` | exact order, count open | Exact order 38 by Thm 6.3 (shaded; search stopped at 38); cage count open |
| 4 | `(9,6,4)` | `$38_{6}^{+}$` | 32 | [42, 42] (Thm 2.2 [jj1]) | `[42, 42]` | exact from published theorems | 2 Thm6.3 gap orders DRAT-refuted; wit:witness_jj25_9_6_4_n42.json |
| 4 | `(9,7,4)` | `$40_{6}^{+}$` | 34 | [44, 46] (Thm 2.2 [jj1]) | `[46, 46]` | exact (by computer) | DRAT UNSAT@44 (2 opt sets); 2 Thm6.3 gap orders DRAT-refuted; 2nd enc: 3 of 3; wit:witness_jj25_9_7_4_n46.json |
| 4 | `(9,8,4)` | `$42_{6}^{+}$` | 36 | [46, 50] (Thm 2.2 [jj1]) | `[50, 50]` | exact (by computer) | DRAT UNSAT@48 (2 opt sets); 2 Thm6.3 gap orders DRAT-refuted; 2nd enc: 4 of 4; wit:witness_jj25_9_8_4_n50.json |
| 4 | `(9,9,4)` | `$40_{2}^{+}$` | 38 | [48, 54] (Thm 2.2 [jj1]) | `[54, 54]` | exact (by computer) | DRAT UNSAT@52 (2 opt sets); 4 Thm6.3 gap orders DRAT-refuted; 2nd enc: 6 of 7; wit:witness_jj25_9_9_4_n54.json; TO@52(480.03s) |
| 4 | `(10,1,4)` | `$24_{0}^{20+}$` | 24 | [24, 24] (Thm 2.2 [jj1]) | `[24, 24]` | exact order, count open | Exact order 24 by Thm 6.3 (shaded; search stopped at 24); cage count open |
| 4 | `(10,2,4)` | `$28_{2}^{20+}$` | 26 | [28, 28] (Thm 2.2 [jj1]) | `[28, 28]` | exact order, count open | Exact order 28 by Thm 6.3 (shaded; search stopped at 28); cage count open |
| 4 | `(10,3,4)` | `$32_{4}^{20+}$` | 28 | [32, 32] (Thm 2.2 [jj1]) | `[32, 32]` | exact order, count open | Exact order 32 by Thm 6.3 (shaded; search stopped at 32); cage count open |
| 4 | `(10,4,4)` | `$36_{6}^{20+}$` | 30 | [36, 36] (Thm 2.2 [jj1]) | `[36, 36]` | exact order, count open | Exact order 36 by Thm 6.3 (shaded; search stopped at 36); cage count open |
| 4 | `(10,5,4)` | `$40_{8}^{20+}$` | 32 | [40, 40] (Thm 2.2 [jj1]) | `[40, 40]` | exact order, count open | Exact order 40 by Thm 6.3 (shaded; search stopped at 40); cage count open |
| 4 | `(10,6,4)` | `$41_{7}^{+}$` | 34 | [44, 44] (Thm 2.2 [jj1]) | `[44, 44]` | exact order, count open | Exact order 44 by Thm 6.3 (shaded; search stopped at 41); cage count open |
| 4 | `(10,7,4)` | `$42_{6}^{+}$` | 36 | [46, 48] (Thm 2.2 [jj1]) | `[48, 48]` | exact (by computer) | DRAT UNSAT@47 (2 opt sets); 4 Thm6.3 gap orders DRAT-refuted; 2nd enc: 6 of 6; wit:witness_jj25_10_7_4_n48.json |
| 4 | `(10,8,4)` | `$43_{5}^{+}$` | 38 | [48, 52] (Thm 2.2 [jj1]) | `[52, 52]` | exact (by computer) | DRAT UNSAT@51 (2 opt sets); 5 Thm6.3 gap orders DRAT-refuted; 2nd enc: 9 of 9; wit:witness_jj25_10_8_4_n52.json |
| 4 | `(10,9,4)` | `$44_{4}^{+}$` | 40 | [50, 56] (Thm 2.2 [jj1]) | `[56, 56]` | exact (by computer) | DRAT UNSAT@55 (2 opt sets); 6 Thm6.3 gap orders DRAT-refuted; 2nd enc: 11 of 12; wit:witness_jj25_10_9_4_n56.json |
| 4 | `(11,1,4)` | `$26_{0}^{20+}$` | 26 | [26, 26] (Thm 2.2 [jj1]) | `[26, 26]` | exact order, count open | Exact order 26 by Thm 6.3 (shaded; search stopped at 26); cage count open |
| 4 | `(11,2,4)` | `$30_{2}^{+}$` | 28 | [30, 30] (Thm 2.2 [jj1]) | `[30, 30]` | exact order, count open | Exact order 30 by Thm 6.3 (shaded; search stopped at 30); cage count open |
| 4 | `(11,3,4)` | `$34_{4}^{+}$` | 30 | [34, 34] (Thm 2.2 [jj1]) | `[34, 34]` | exact order, count open | Exact order 34 by Thm 6.3 (shaded; search stopped at 34); cage count open |
| 4 | `(11,4,4)` | `$38_{6}^{+}$` | 32 | [38, 38] (Thm 2.2 [jj1]) | `[38, 38]` | exact order, count open | Exact order 38 by Thm 6.3 (shaded; search stopped at 38); cage count open |
| 4 | `(11,5,4)` | `$42_{8}^{+}$` | 34 | [42, 42] (Thm 2.2 [jj1]) | `[42, 42]` | exact order, count open | Exact order 42 by Thm 6.3 (shaded; search stopped at 42); cage count open |
| 4 | `(11,6,4)` | `$44_{8}^{+}$` | 36 | [46, 46] (Thm 2.2 [jj1]) | `[46, 46]` | exact order, count open | Exact order 46 by Thm 6.3 (shaded; search stopped at 44); cage count open |
| 4 | `(11,7,4)` | `$44_{6}^{+}$` | 38 | [50, 50] (Thm 2.2 [jj1]) | `[50, 50]` | exact from published theorems | 3 Thm6.3 gap orders DRAT-refuted; wit:witness_jj25_11_7_4_n50.json |
| 4 | `(11,8,4)` | `$46_{6}^{+}$` | 40 | [52, 54] (Thm 2.2 [jj1]) | `[54, 54]` | exact (by computer) | DRAT UNSAT@52 (2 opt sets); 3 Thm6.3 gap orders DRAT-refuted; 2nd enc: 4 of 4; wit:witness_jj25_11_8_4_n54.json |
| 4 | `(11,9,4)` | `$46_{4}^{+}$` | 42 | [54, 58] (Thm 2.2 [jj1]) | `[58, 58]` | exact (by computer) | DRAT UNSAT@56 (2 opt sets); 4 Thm6.3 gap orders DRAT-refuted; 2nd enc: 6 of 6; wit:witness_jj25_11_9_4_n58.json |
| 5 | `(1,5,5)` | `$24_{8}^{+}$` | 16 | [24, 24] (Thm 4.2 [dp2/dp3]) | `[24, 24]` | exact from published theorems | wit:witness_Mzg_1_5_5_n24.json |
| 5 | `(1,6,5)` | `$24_{6}^{+}$` | 18 | [24, 26] (Thm 4.2 [dp2/dp3]) | `[26, 26]` | exact (first part) | Determined in the first part (`paper/note.md`) + second check (2 encoders) |
| 5 | `(2,3,5)` | `$24_{7}^{+}$` | 17 | [24, 24] (Exoo Thm 6 odd (arXiv:2207.05904, stated without proof; proved UB g^2 [e3])) | `[24, 24]` | exact (first part) | Determined in the first part (`paper/note.md`) + second check (2 encoders); exact count = 24 cages certified here & reproduced in second check (`table-entries/certs/enum_235_24_exact24.json`) |
| 5 | `(2,4,5)` | `$25_{6}^{+}$` | 19 | [25, 25] (Exoo Thm 5 [e3]) | `[25, 25]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 5 | `(2,5,5)` | `$25_{4}^{1+}$` | 21 | [25, 25] (Exoo Thm 5 [e3]) | `[25, 25]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 5 | `(2,6,5)` | `$27_{4}^{+}$` | 23 | [27, 50] (JJKP25 Sec. 2 (Ann. Comb. 30, 2026)) | `[30, 30]` | exact (by computer) | DRAT UNSAT@29 (2 opt sets); 2nd enc: 3 of 3; wit:cayley_2_6_5_n30.json |
| 5 | `(3,2,5)` | `$28_{6}^{+}$` | 22 | [28, 50] ([adg3] arXiv:2009.13709) | `[28, 40]` | upper bound lowered | wit:cayley_3_2_5_n40.json; TO@28(240.04s),TO@30(240.11s) |
| 5 | `(3,3,5)` | `$32_{8}^{+}$` | 24 | [32, 50] ([adg3] arXiv:2009.13709) | `[32, 42]` | upper bound lowered | wit:cayley_3_3_5_n42.json |
| 5 | `(3,4,5)` | `$30_{4}^{+}$` | 26 | [30, 50] ([adg3] arXiv:2009.13709) | `[36, 50]` | lower bound raised | DRAT UNSAT@34 (2 opt sets); 2nd enc: 3 of 3; TO@36(120.01s) |
| 5 | `(3,5,5)` | `$30_{2}^{+}$` | 28 | [30, 50] ([adg3] arXiv:2009.13709) | `[40, 50]` | lower bound raised | DRAT UNSAT@38 (2 opt sets); 2nd enc: 5 of 5; TO@40(120.01s) |
| 5 | `(3,6,5)` | `$32_{2}^{+}$` | 30 | [32, 50] ([adg3] arXiv:2009.13709) | `[42, 50]` | lower bound raised | DRAT UNSAT@40 (2 opt sets); 2nd enc: 5 of 5; TO@42(120.02s) |
| 5 | `(4,1,5)` | `$31_{2}^{+}$` | 29 | [31, 34] ([e10]) | `[32, 34]` | lower bound raised | DRAT UNSAT@31 (2 opt sets); 2nd enc: 1 of 1; TO@32(240.01s),TO@33(240.01s) |
| 5 | `(4,2,5)` | `$37_{6}^{+}$` | 31 | [37, 95] ([adg3] arXiv:2009.13709) | `[37, 50]` | upper bound lowered | wit:cayley_4_2_5_n50.json |
| 5 | `(4,3,5)` | `$44_{11}^{+}$` | 33 | [44, 95] ([adg3] arXiv:2009.13709) | `[44, 60]` | upper bound lowered | wit:cayley_4_3_5_n60.json |
| 5 | `(4,4,5)` | `$42_{7}^{+}$` | 35 | [42, 95] ([adg3] arXiv:2009.13709) | `[42, 95]` | unimproved | no SAT/Cayley improvement |
| 5 | `(4,5,5)` | `$39_{2}^{+}$` | 37 | [39, 95] ([adg3] arXiv:2009.13709) | `[49, 95]` | lower bound raised | DRAT UNSAT@48 (2 opt sets); 2nd enc: 10 of 10 |
| 5 | `(4,6,5)` | `$41_{2}^{+}$` | 39 | [41, 95] ([adg3] arXiv:2009.13709) | `[51, 95]` | lower bound raised | DRAT UNSAT@50 (2 opt sets); 2nd enc: 10 of 10 |
| 5 | `(5,1,5)` | `$42_{2}^{+}$` | 40 | [42, 50] ([adg2] p=5) | `[42, 50]` | unimproved | TO@42(180.01s) |
| 5 | `(5,2,5)` | `$50_{8}^{+}$` | 42 | [50, 150] ([adg3] arXiv:2009.13709) | `[50, 66]` | upper bound lowered | wit:cayley_5_2_5_n66.json |
| 5 | `(5,3,5)` | `$58_{14}^{+}$` | 44 | [58, 130] ([adg2] p=13) | `[58, 130]` | unimproved | no SAT/Cayley improvement |
| 5 | `(5,4,5)` | `$60_{14}^{+}$` | 46 | [60, 150] ([adg3] arXiv:2009.13709) | `[60, 150]` | unimproved | no SAT/Cayley improvement |
| 5 | `(5,5,5)` | `$58_{10}^{+}$` | 48 | [58, 150] ([adg3] arXiv:2009.13709) | `[58, 150]` | unimproved | no SAT/Cayley improvement |
| 5 | `(5,6,5)` | `$52_{2}^{+}$` | 50 | [52, 150] ([adg3] arXiv:2009.13709) | `[64, 150]` | lower bound raised | DRAT UNSAT@62 (2 opt sets); 2nd enc: 0 of 6 |
| 5 | `(6,1,5)` | `$54_{1}^{+}$` | 53 | [54, 200] ([adg3] arXiv:2009.13709) | `[54, 200]` | unimproved | TO@54(180.01s) |
| 5 | `(6,2,5)` | `$65_{10}^{+}$` | 55 | [65, 200] ([adg3] arXiv:2009.13709) | `[65, 200]` | unimproved | no SAT/Cayley improvement |
| 5 | `(6,3,5)` | `$74_{17}^{+}$` | 57 | [74, 156] ([adg2] p=13) | `[74, 156]` | unimproved | no SAT/Cayley improvement |
| 5 | `(6,4,5)` | `$74_{15}^{+}$` | 59 | [74, 200] ([adg3] arXiv:2009.13709) | `[74, 200]` | unimproved | no SAT/Cayley improvement |
| 5 | `(6,5,5)` | `$74_{13}^{+}$` | 61 | [74, 200] ([adg3] arXiv:2009.13709) | `[74, 200]` | unimproved | no SAT/Cayley improvement |
| 5 | `(6,6,5)` | `$67_{4}^{+}$` | 63 | [67, 200] ([adg3] arXiv:2009.13709) | `[67, 200]` | unimproved | no SAT/Cayley improvement |
| 6 | `(1,3,6)` | `$20_{6}^{1+}$` | 14 | [20, 20] (Thm 4.2 [dp2/dp3]) | `[20, 20]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 6 | `(1,4,6)` | `$22_{6}^{1+}$` | 16 | [22, 22] (Thm 4.2 [dp2/dp3]) | `[22, 22]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 6 | `(1,5,6)` | `$24_{6}^{+}$` | 18 | [24, 30] (Thm 4.2 [dp2/dp3]) | `[28, 30]` | lower bound raised | DRAT UNSAT@26 (2 opt sets); 2nd enc: 2 of 2; TO@28(240.01s) |
| 6 | `(2,3,6)` | `$27_{5}^{+}$` | 22 | [27, 30] (Exoo Thm 6 even [e4]) | `[30, 30]` | exact (first part) | Determined in the first part (`paper/note.md`) + second check (2 encoders) |
| 6 | `(2,4,6)` | `$29_{5}^{+}$` | 24 | [29, 36] (Exoo Thm 5 [e3]) | `[32, 36]` | lower bound raised | DRAT UNSAT@31 (2 opt sets); 2nd enc: 3 of 3; TO@32(180.01s) |
| 6 | `(2,5,6)` | `$30_{4}^{+}$` | 26 | [30, 36] (Exoo Thm 5 [e3]) | `[35, 36]` | lower bound raised | DRAT UNSAT@34 (2 opt sets); 2nd enc: 2 of 5; TO@35(180.01s) |
| 6 | `(3,2,6)` | `$38_{6}^{+}$` | 32 | [38, 84] ([adg3] arXiv:2009.13709) | `[38, 48]` | upper bound lowered | wit:cayley_3_2_6_n48.json |
| 6 | `(3,3,6)` | `$40_{6}^{+}$` | 34 | [40, 84] ([adg3] arXiv:2009.13709) | `[40, 54]` | upper bound lowered | wit:cayley_3_3_6_n54.json |
| 6 | `(3,4,6)` | `$38_{2}^{+}$` | 36 | [38, 84] ([adg3] arXiv:2009.13709) | `[46, 84]` | lower bound raised | DRAT UNSAT@44 (2 opt sets); 2nd enc: 0 of 4; TO@46(120.04s) |
| 6 | `(3,5,6)` | `$40_{2}^{+}$` | 38 | [40, 84] ([adg3] arXiv:2009.13709) | `[48, 84]` | lower bound raised | DRAT UNSAT@46 (2 opt sets); 2nd enc: 0 of 4; TO@48(120.01s) |
| 6 | `(4,1,6)` | `$48_{2}^{2+}$` | 46 | [48, 48] ([e12]/[dp10]) | `[48, 48]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 6 | `(4,2,6)` | `$54_{6}^{+}$` | 48 | [54, 156] ([adg3] arXiv:2009.13709) | `[54, 156]` | unimproved | no SAT/Cayley improvement |
| 6 | `(4,3,6)` | `$62_{12}^{+}$` | 50 | [62, 156] ([adg3] arXiv:2009.13709) | `[62, 156]` | unimproved | no SAT/Cayley improvement |
| 6 | `(4,4,6)` | `$61_{9}^{+}$` | 52 | [61, 156] ([adg3] arXiv:2009.13709) | `[61, 156]` | unimproved | no SAT/Cayley improvement |
| 6 | `(4,5,6)` | `$55_{1}^{+}$` | 54 | [55, 156] ([adg3] arXiv:2009.13709) | `[61, 156]` | lower bound raised | DRAT UNSAT@60 (2 opt sets); 2nd enc: 0 of 6 |
| 6 | `(5,1,6)` | `$68_{2}^{+}$` | 66 | [68, 72] ([e13]) | `[68, 72]` | unimproved | TO@68(180.02s) |
| 6 | `(5,2,6)` | `$76_{8}^{+}$` | 68 | [76, 146] ([jj4] q=8) | `[76, 146]` | unimproved | no SAT/Cayley improvement |
| 6 | `(5,3,6)` | `$86_{16}^{+}$` | 70 | [86, 252] ([adg3] arXiv:2009.13709) | `[86, 252]` | unimproved | no SAT/Cayley improvement |
| 6 | `(5,4,6)` | `$86_{14}^{+}$` | 72 | [86, 252] ([adg3] arXiv:2009.13709) | `[86, 252]` | unimproved | no SAT/Cayley improvement |
| 6 | `(5,5,6)` | `$82_{8}^{+}$` | 74 | [82, 252] ([adg3] arXiv:2009.13709) | `[82, 252]` | unimproved | no SAT/Cayley improvement |
| 6 | `(6,2,6)` | `$102_{10}^{+}$` | 92 | [102, 182] ([jj4] q=9) | `[102, 182]` | unimproved | no SAT/Cayley improvement |
| 6 | `(6,3,6)` | `$108_{14}^{+}$` | 94 | [108, 266] ([jj4] q=11) | `[108, 266]` | unimproved | no SAT/Cayley improvement |
| 6 | `(6,4,6)` | `$109_{13}^{+}$` | 96 | [109, 366] ([jj4] q=13) | `[109, 366]` | unimproved | no SAT/Cayley improvement |
| 6 | `(6,5,6)` | `$108_{10}^{+}$` | 98 | [108, 372] ([adg3] arXiv:2009.13709) | `[108, 372]` | unimproved | no SAT/Cayley improvement |
| 6 | `(7,1,6)` | `$118_{0}^{+}$` | 118 | [118, 146] ([jj4] q=8) | `[118, 146]` | unimproved | no SAT/Cayley improvement |
| 6 | `(7,2,6)` | `$132_{12}^{+}$` | 120 | [132, 540] ([adg3] arXiv:2009.13709) | `[132, 540]` | unimproved | no SAT/Cayley improvement |
| 6 | `(7,3,6)` | `$138_{16}^{+}$` | 122 | [138, 540] ([adg3] arXiv:2009.13709) | `[138, 540]` | unimproved | no SAT/Cayley improvement |
| 6 | `(7,4,6)` | `$138_{14}^{+}$` | 124 | [138, 540] ([adg3] arXiv:2009.13709) | `[138, 540]` | unimproved | no SAT/Cayley improvement |
| 6 | `(7,5,6)` | `$136_{10}^{+}$` | 126 | [136, 540] ([adg3] arXiv:2009.13709) | `[136, 540]` | unimproved | no SAT/Cayley improvement |
| 7 | `(1,3,7)` | `$24_{8}^{+}$` | 16 | [24, 24] (Thm 4.2 [dp2/dp3]) | `[24, 24]` | exact from published theorems | wit:witness_Mzg_1_3_7_n24.json |
| 7 | `(1,4,7)` | `$24_{6}^{+}$` | 18 | [24, 26] (Thm 4.2 [dp2/dp3]) | `[26, 26]` | exact (by computer) | DRAT UNSAT@24 (2 opt sets); 2nd enc: 1 of 1; wit:witness_Mzg_1_4_7_n26.json |
| 7 | `(2,2,7)` | `$33_{6}^{+}$` | 27 | [33, 40] (Exoo Thm 7 [e5]) | `[33, 37]` | upper bound lowered | wit:cayley_2_2_7_n37.json |
| 7 | `(2,3,7)` | `$33_{4}^{+}$` | 29 | [33, 48] (Exoo Thm 6 odd (arXiv:2207.05904, stated without proof; proved UB g^2 [e3])) | `[33, 48]` | explicit graph for stated bound | wit:cayley_2_3_7_n48.json |
| 7 | `(2,4,7)` | `$35_{4}^{+}$` | 31 | [35, 48] (Exoo Thm 6 odd (arXiv:2207.05904, stated without proof; proved UB g^2 [e3])) | `[35, 48]` | explicit graph for stated bound | wit:cayley_2_4_7_n48.json |
| 7 | `(3,1,7)` | `$56_{4}^{+}$` | 52 | [56, 60] ([e14]) | `[56, 60]` | unimproved | no SAT/Cayley improvement |
| 7 | `(3,2,7)` | `$60_{6}^{+}$` | 54 | [60, 168] ([adg3] arXiv:2009.13709) | `[60, 168]` | unimproved | no SAT/Cayley improvement |
| 7 | `(3,3,7)` | `$62_{6}^{+}$` | 56 | [62, 168] ([adg3] arXiv:2009.13709) | `[62, 168]` | unimproved | no SAT/Cayley improvement |
| 7 | `(3,4,7)` | `$62_{4}^{+}$` | 58 | [62, 168] ([adg3] arXiv:2009.13709) | `[62, 168]` | unimproved | no SAT/Cayley improvement |
| 7 | `(4,1,7)` | `$100_{1}^{+}$` | 99 | [100, 469] ([adg3] arXiv:2009.13709) | `[100, 469]` | unimproved | no SAT/Cayley improvement |
| 7 | `(4,2,7)` | `$111_{10}^{+}$` | 101 | [111, 469] ([adg3] arXiv:2009.13709) | `[111, 469]` | unimproved | no SAT/Cayley improvement |
| 7 | `(4,3,7)` | `$115_{12}^{+}$` | 103 | [115, 469] ([adg3] arXiv:2009.13709) | `[115, 469]` | unimproved | no SAT/Cayley improvement |
| 7 | `(4,4,7)` | `$116_{11}^{+}$` | 105 | [116, 469] ([adg3] arXiv:2009.13709) | `[116, 469]` | unimproved | no SAT/Cayley improvement |
| 8 | `(1,3,8)` | `$24_{6}^{+}$` | 18 | [24, 28] (Thm 4.2 [dp2/dp3]) | `[26, 28]` | lower bound raised | DRAT UNSAT@24 (2 opt sets); 2nd enc: 1 of 1; TO@26(180.01s) |
| 8 | `(1,4,8)` | `$26_{6}^{+}$` | 20 | [26, 30] (Thm 4.2 [dp2/dp3]) | `[30, 30]` | exact (by computer) | DRAT UNSAT@28 (2 opt sets); 2nd enc: 2 of 2; wit:witness_Mzg_1_4_8_n30.json |
| 8 | `(2,2,8)` | `$40_{6}^{+}$` | 34 | [40, 48] (Exoo Thm 7 [e5]) | `[40, 48]` | unimproved | no SAT/Cayley improvement |
| 8 | `(2,3,8)` | `$40_{4}^{+}$` | 36 | [40, 56] (Exoo Thm 6 even [e4]) | `[40, 56]` | unimproved | no SAT/Cayley improvement |
| 8 | `(2,4,8)` | `$42_{4}^{+}$` | 38 | [42, 56] (Exoo Thm 6 even [e4]) | `[42, 56]` | unimproved | no SAT/Cayley improvement |
| 8 | `(3,1,8)` | `$76_{2}^{1+}$` | 74 | [76, 76] ([e15]/[dp13]) | `[76, 76]` | exact order, count open | Exact order in paper (Thm 5.1 / bold); cage count open |
| 8 | `(3,2,8)` | `$82_{6}^{+}$` | 76 | [82, 240] ([adg3] arXiv:2009.13709) | `[82, 240]` | unimproved | no SAT/Cayley improvement |
| 8 | `(3,3,8)` | `$84_{6}^{+}$` | 78 | [84, 240] ([adg3] arXiv:2009.13709) | `[84, 240]` | unimproved | no SAT/Cayley improvement |
| 8 | `(3,4,8)` | `$84_{4}^{+}$` | 80 | [84, 240] ([adg3] arXiv:2009.13709) | `[84, 240]` | unimproved | no SAT/Cayley improvement |
| 8 | `(4,1,8)` | `$152_{0}^{+}$` | 152 | [152, 640] ([adg3] arXiv:2009.13709) | `[152, 640]` | unimproved | no SAT/Cayley improvement |
| 8 | `(4,2,8)` | `$163_{9}^{+}$` | 154 | [163, 640] ([adg3] arXiv:2009.13709) | `[163, 640]` | unimproved | no SAT/Cayley improvement |
| 8 | `(4,3,8)` | `$167_{11}^{+}$` | 156 | [167, 640] ([adg3] arXiv:2009.13709) | `[167, 640]` | unimproved | no SAT/Cayley improvement |
| 8 | `(4,4,8)` | `$168_{10}^{+}$` | 158 | [168, 640] ([adg3] arXiv:2009.13709) | `[168, 640]` | unimproved | no SAT/Cayley improvement |
| 9 | `(1,3,9)` | `$26_{6}^{+}$` | 20 | [26, 32] (Thm 4.2 [dp2/dp3]) | `[28, 32]` | lower bound raised | DRAT UNSAT@26 (2 opt sets); 2nd enc: 1 of 1; TO@28(180.03s),TO@30(180.02s) |
| 9 | `(2,2,9)` | `$51_{8}^{+}$` | 43 | [51, 65] (Exoo Thm 7 [e5]) | `[51, 61]` | upper bound lowered | wit:cayley_2_2_9_n61.json |
| 9 | `(2,3,9)` | `$49_{4}^{+}$` | 45 | [49, 80] (Exoo Thm 6 odd (arXiv:2207.05904, stated without proof; proved UB g^2 [e3])) | `[49, 80]` | explicit graph for stated bound | wit:witness_twisted_2_3_9_n80.json |
| 9 | `(3,1,9)` | `$120_{0}^{+}$` | 120 | [120, 522] ([adg3] arXiv:2009.13709) | `[120, 522]` | unimproved | no SAT/Cayley improvement |
| 9 | `(3,2,9)` | `$130_{8}^{+}$` | 122 | [130, 522] ([adg3] arXiv:2009.13709) | `[130, 522]` | unimproved | no SAT/Cayley improvement |
| 9 | `(3,3,9)` | `$132_{8}^{+}$` | 124 | [132, 522] ([adg3] arXiv:2009.13709) | `[132, 522]` | unimproved | no SAT/Cayley improvement |
| 10 | `(1,3,10)` | `$28_{6}^{+}$` | 22 | [28, 36] (Thm 4.2 [dp2/dp3]) | `[30, 36]` | lower bound raised | DRAT UNSAT@28 (2 opt sets); 2nd enc: 1 of 1; TO@30(180.01s),TO@32(180.01s),TO@34(180.02s) |
| 10 | `(2,2,10)` | `$58_{6}^{+}$` | 52 | [58, 75] (Exoo Thm 7 [e5]) | `[58, 75]` | unimproved | no SAT/Cayley improvement |
| 10 | `(2,3,10)` | `$58_{4}^{+}$` | 54 | [58, 90] (Exoo Thm 6 even [e4]) | `[58, 90]` | unimproved | no SAT/Cayley improvement |
| 10 | `(3,1,10)` | `$166_{0}^{+}$` | 166 | [166, 700] ([adg3] arXiv:2009.13709) | `[166, 700]` | unimproved | no SAT/Cayley improvement |
| 10 | `(3,2,10)` | `$176_{8}^{+}$` | 168 | [176, 700] ([adg3] arXiv:2009.13709) | `[176, 700]` | unimproved | no SAT/Cayley improvement |
| 10 | `(3,3,10)` | `$178_{8}^{+}$` | 170 | [178, 700] ([adg3] arXiv:2009.13709) | `[178, 700]` | unimproved | no SAT/Cayley improvement |

## 10. Second Check

### 10.1 What the Second Check Confirmed
The second check (`second-check/table-entries/README.md`) verified the primary certificates, encoders, proofs, and algebra with separately written tools:
- **Encoder soundness:** No unsound constraint was found in `table-entries/src/encoder.py`, `table-entries/src/encoder_r1_high_g.py`, or `table-entries/src/enum_235_2factors.py`, by reading or by test: **356** acceptance tests at real parameters up to $n = 66$ (**204** girth 4, **124** girth 5, **8** girth 6 for `table-entries/src/encoder.py`; **20** for `table-entries/src/encoder_r1_high_g.py`), **0** rejections; and class-count comparisons on small parameter sets (**105** rows passed, **0** failed, **2** limit reached, including `(2,2,4)` on 12 vertices with 69 isomorphism classes of which 20 are not self-converse, testing arc reversal directly).
- **Second-encoder reproduction of lower bounds:** Using separately written encoders (`second-check/table-entries/src/mc_encoder.py`, `second-check/table-entries/src/mc_encoder_plus.py`, `second-check/table-entries/src/mc_encoder_walk.py`) with `kissat 4.0.4` and a freshly built `drat-trim` (`2e3b2dc0ecf938addbd779d42877b6ed69d9a985`), the second check refuted **252** instances with checked DRAT proofs (**261** runs, **15,788 s** solve time, **11,945 s** check time, **11.8 GB** of proofs checked; **0** SAT hits at any order refuted by the primary encoder). This covered all **11** priority instances, **every order between the printed entry and the value for 30 of the 34 exact values** (with `(2,6,4)` needing none), and **every order for 21 of the 27 raised lower bounds**.
- **Closure of Theorem 6.3 gap orders:** Of the **99** admissible orders between the printed Table 4 entries and Theorem 6.3 (+ odd-$r$ parity), in **42** entries, **98** (**41** entries) were refuted using `table-entries/src/encoder.py` (Option Set A) with checked DRAT proofs (`second-check/table-entries/out/gap_orders_bundle_encoder.jsonl`; **244.54 s** solve, **298.52 s** check) and recorded in `table-entries/certs/proof_manifest_gap_orders.json`. No exact value or lower bound of this part depends on Theorem 6.3 any more (for the primary encoder, and also for the separately written encoder on every entry it covers). The remaining order, `(11,6,4)` at 44, was not run in this part (it is refuted with both encoder families in `paper/note_followup.md`).
- **Exact count of 24 `(2,3,5)`-cages on 24 vertices:** A solver-free recount under $\operatorname{Aut}(4 C_6)$ reproduced the exact labeled-copy counts inside the 24 classes (**2,592** for B and **1,296** for A; 18 self-converse; automorphism group orders `4, 8, 8, 12, 16, 16, 24, 24, 24, 48, 48, 48, 72, 96, 128, 144, 144, 144, 144, 288, 432, 576, 864, 10368`) and reproduced both final blocked refutations. In addition, the separately written 2-factor formula (`second-check/table-entries/src/own_2factor.py`, sharing no code with the primary files) refuted all **25/25** other 2-factors and exhausted $4 C_6$ (`900` blocking clauses) with checked DRAT proofs, so the count of **24** graphs no longer rests on one encoder.
- **Section 4 proofs:** Theorems 4.1, 4.2, Remark 4.3, and Remark 4.4 were checked line by line and tested by computer on **426** parameter sets (**40** for Theorem 4.1, **84** for the unproved $z \ge 3$ conjecture, **144** for Theorem 4.2, **101** for Remark 4.3, **57** for $C_g[C_m]$; **0** failures).

### 10.2 What the Second Check Did Not Cover
The following orders were **not** reproduced by the separately written encoders during this second check and therefore rest on `table-entries/src/encoder.py` alone within this part (see `paper/note_followup.md` for follow-up runs covering `(7,8,4)@44`, `(9,9,4)@52`, `(10,9,4)@55`, `(8,9,4)@49`, and `(2,5,6)@32..34` with the separately written encoder) (two option sets at the last order of each range, one at earlier orders):
- **Last order of 3 exact values:** `(7,8,4)` at $n = 44$, `(9,9,4)` at $n = 52$, and `(10,9,4)` at $n = 55$ (each reached the 600 s time limit, `unknown`, not evidence; all earlier orders of these three were reproduced by the separately written encoder).
- **Last order of 1 raised lower bound:** `(8,9,4)` at $n = 49$ (not completed in this pass; orders 38–48 were reproduced).
- **Last three orders of 1 raised lower bound:** `(2,5,6)` at $n = 32, 33, 34$ (not reached; orders 30–31 were reproduced).
- **All orders of 4 raised lower bounds:** `(5,6,5)` (orders 52–62), `(3,4,6)` (38–44), `(3,5,6)` (40–46), and `(4,5,6)` (55–60) — the explicit-cycle formula was too large for $n \ge 38$ at girth 6 or $n > 50$ at girth 5.
- **Weaker symmetry-breaking tiers:** Only 12 instances were refuted in the second check without breaking tree automorphisms (`T1`/`T2`); the larger girth-4 instances used `T3+` (separately written generators, lex-leader code, and variable order, without arc reversal).

### 10.3 Coverage and Summary Tables

The last column of Tables 10.1 and 10.2 gives the state at the end of the second check of this part. The five rows marked "Partial" were completed by the separately written encoder in the follow-up computation (`paper/note_followup.md`).

#### Table 10.1 — The 34 Exact Values Determined by Computer

| $(r,z,g)$ | Exact $n$ | Upper-Bound Source | Note | Second Encoder Reproduced Every Order? |
|---|---:|---|---|---|
| `(1,9,4)` | **`30`** | Published: [ahm6]/Thm 4.2 (`table-entries/certs/witness_Mzg_1_9_4_n30.json`) | Conjecture 2 of arXiv:2610.14110v1 | Yes (1 of 1) |
| `(2,6,4)` | **`24`** | Published lexicographic product with $C_6$ (`table-entries/certs/cayley_2_6_4_n24.json`; literal print UB 28) | LB 24 already in Table 4 | None needed (LB 24 in Table 4) |
| `(2,8,4)` | **`28`** | Added here (`table-entries/certs/cayley_2_8_4_n28.json`, improves 32 from JJKP25 Cor. 2.2 (Ann. Comb. 30, 2026)) | — | Yes (3 of 3) |
| `(2,9,4)` | **`32`** | Added here (`table-entries/certs/cayley_2_9_4_n32.json`, improves 36 from JJKP25 Cor. 2.2 (Ann. Comb. 30, 2026)) | — | Yes (5 of 5) |
| `(3,4,4)` | **`22`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_3_4_4_n22.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (1 of 1) |
| `(3,5,4)` | **`24`** | Published: [adg3] arXiv:2009.13709 (`table-entries/certs/witness_adg3_3_5_4_n24.json`) | — | Yes (1 of 1) |
| `(3,8,4)` | **`32`** | Published: JJKP25 Cor. 2.2 (Ann. Comb. 30, 2026) (`table-entries/certs/cayley_3_8_4_n32.json`) | — | Yes (3 of 3) |
| `(3,9,4)` | **`36`** | Added here (`table-entries/certs/cayley_3_9_4_n36.json`, improves 40 from JJKP25 Sec. 2 (Ann. Comb. 30, 2026)) | — | Yes (4 of 4) |
| `(4,4,4)` | **`24`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_4_4_4_n24.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (3 of 3) |
| `(4,5,4)` | **`28`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_4_5_4_n28.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (5 of 5) |
| `(4,7,4)` | **`32`** | Published: [adg3] arXiv:2009.13709 (`table-entries/certs/witness_adg3_4_7_4_n32.json`) | — | Yes (5 of 5) |
| `(4,8,4)` | **`32`** | Published: [adg3] arXiv:2009.13709 (`table-entries/certs/witness_adg3_4_8_4_n32.json`) | — | Yes (3 of 3) |
| `(5,5,4)` | **`30`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_5_5_4_n30.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (2 of 2) |
| `(5,6,4)` | **`34`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_5_6_4_n34.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (3 of 3) |
| `(5,9,4)` | **`40`** | Published: [adg3] arXiv:2009.13709 (`table-entries/certs/witness_adg3_5_9_4_n40.json`) | — | Yes (3 of 3) |
| `(6,5,4)` | **`32`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_6_5_4_n32.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (4 of 4) |
| `(6,6,4)` | **`36`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_6_6_4_n36.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (7 of 7) |
| `(7,6,4)` | **`38`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_7_6_4_n38.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (2 of 2) |
| `(7,7,4)` | **`42`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_7_7_4_n42.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (4 of 4) |
| `(7,8,4)` | **`46`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_7_8_4_n46.json`) | attains $2r+4z$ outside Thm 6.3 range | Partial (5 of 6; last order $n=44$ primary encoder only) |
| `(8,6,4)` | **`40`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_8_6_4_n40.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (5 of 5) |
| `(8,7,4)` | **`44`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_8_7_4_n44.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (7 of 7) |
| `(8,8,4)` | **`48`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_8_8_4_n48.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (12 of 12) |
| `(9,7,4)` | **`46`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_9_7_4_n46.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (3 of 3) |
| `(9,8,4)` | **`50`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_9_8_4_n50.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (4 of 4) |
| `(9,9,4)` | **`54`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_9_9_4_n54.json`) | attains $2r+4z$ outside Thm 6.3 range | Partial (6 of 7; last order $n=52$ primary encoder only) |
| `(10,7,4)` | **`48`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_10_7_4_n48.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (6 of 6) |
| `(10,8,4)` | **`52`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_10_8_4_n52.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (9 of 9) |
| `(10,9,4)` | **`56`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_10_9_4_n56.json`) | attains $2r+4z$ outside Thm 6.3 range | Partial (11 of 12; last order $n=55$ primary encoder only) |
| `(11,8,4)` | **`54`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_11_8_4_n54.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (4 of 4) |
| `(11,9,4)` | **`58`** | Published: Thm 2.2 [jj1] (`table-entries/certs/witness_jj25_11_9_4_n58.json`) | attains $2r+4z$ outside Thm 6.3 range | Yes (6 of 6) |
| `(2,6,5)` | **`30`** | Published lexicographic product with $C_6$ (`table-entries/certs/cayley_2_6_5_n30.json`; literal print UB 50) | — | Yes (3 of 3) |
| `(1,4,7)` | **`26`** | Published: Thm 4.2 [dp2/dp3] (`table-entries/certs/witness_Mzg_1_4_7_n26.json`) | Conjecture 2 of arXiv:2610.14110v1 | Yes (1 of 1) |
| `(1,4,8)` | **`30`** | Published: Thm 4.2 [dp2/dp3] (`table-entries/certs/witness_Mzg_1_4_8_n30.json`) | Conjecture 2 of arXiv:2610.14110v1 | Yes (2 of 2) |

#### Table 10.2 — The 27 Raised Lower Bounds

| $(r,z,g)$ | Best Print $[\text{LB},\text{UB}]$ | Raised $[\text{LB},\text{UB}]$ | Note | Second Encoder Reproduced Every Order? |
|---|---|---|---|---|
| `(2,7,4)` | `[25, 32]` | **`[27, 28]`** | UB 28 is product with $C_7$ (only entry improved on both sides) | Yes (2 of 2) |
| `(3,7,4)` | `[26, 32]` | **`[30, 32]`** | witness equals published JJKP25 UB | Yes (2 of 2) |
| `(4,6,4)` | `[26, 32]` | **`[30, 32]`** | — | Yes (5 of 5) |
| `(4,9,4)` | `[32, 40]` | **`[38, 40]`** | witness equals published JJKP25 UB | Yes (7 of 7) |
| `(5,7,4)` | `[32, 38]` | **`[36, 38]`** | — | Yes (3 of 3) |
| `(5,8,4)` | `[34, 40]` | **`[38, 40]`** | — | Yes (3 of 3) |
| `(6,7,4)` | `[34, 40]` | **`[39, 40]`** | — | Yes (8 of 8) |
| `(6,8,4)` | `[36, 44]` | **`[41, 44]`** | — | Yes (8 of 8) |
| `(6,9,4)` | `[38, 48]` | **`[44, 48]`** | — | Yes (10 of 10) |
| `(7,9,4)` | `[42, 50]` | **`[48, 50]`** | — | Yes (6 of 6) |
| `(8,9,4)` | `[44, 52]` | **`[50, 52]`** | — | Partial (11 of 12; remaining order(s) primary encoder only) |
| `(3,4,5)` | `[30, 50]` | **`[36, 50]`** | — | Yes (3 of 3) |
| `(3,5,5)` | `[30, 50]` | **`[40, 50]`** | — | Yes (5 of 5) |
| `(3,6,5)` | `[32, 50]` | **`[42, 50]`** | — | Yes (5 of 5) |
| `(4,1,5)` | `[31, 34]` | **`[32, 34]`** | — | Yes (1 of 1) |
| `(4,5,5)` | `[39, 95]` | **`[49, 95]`** | — | Yes (10 of 10) |
| `(4,6,5)` | `[41, 95]` | **`[51, 95]`** | — | Yes (10 of 10) |
| `(5,6,5)` | `[52, 150]` | **`[64, 150]`** | — | No (0 of 6; primary encoder only) |
| `(1,5,6)` | `[24, 30]` | **`[28, 30]`** | moves toward Conjecture 2 | Yes (2 of 2) |
| `(2,4,6)` | `[29, 36]` | **`[32, 36]`** | — | Yes (3 of 3) |
| `(2,5,6)` | `[30, 36]` | **`[35, 36]`** | — | Partial (2 of 5; remaining order(s) primary encoder only) |
| `(3,4,6)` | `[38, 84]` | **`[46, 84]`** | — | No (0 of 4; primary encoder only) |
| `(3,5,6)` | `[40, 84]` | **`[48, 84]`** | — | No (0 of 4; primary encoder only) |
| `(4,5,6)` | `[55, 156]` | **`[61, 156]`** | — | No (0 of 6; primary encoder only) |
| `(1,3,8)` | `[24, 28]` | **`[26, 28]`** | moves toward Conjecture 2 | Yes (1 of 1) |
| `(1,3,9)` | `[26, 32]` | **`[28, 32]`** | moves toward Conjecture 2 | Yes (1 of 1) |
| `(1,3,10)` | `[28, 36]` | **`[30, 36]`** | moves toward Conjecture 2 | Yes (1 of 1) |

#### Table 10.3 — The 12 Upper Bounds Below the Best Bound Found in Print (as of 2026-11-30)

| $(r,z,g)$ | Best Bound Found in Print (Source) | Order $n$ | Witness File | Status |
|---|---|---:|---|---|
| `(2,8,4)` | `32` (JJKP25 Cor. 2.2 (Ann. Comb. 30, 2026)) | **`28`** | `table-entries/certs/cayley_2_8_4_n28.json` | Exact value |
| `(2,9,4)` | `36` (JJKP25 Cor. 2.2 (Ann. Comb. 30, 2026)) | **`32`** | `table-entries/certs/cayley_2_9_4_n32.json` | Exact value |
| `(3,9,4)` | `40` (JJKP25 Sec. 2 (Ann. Comb. 30, 2026)) | **`36`** | `table-entries/certs/cayley_3_9_4_n36.json` | Exact value |
| `(3,2,5)` | `50` ([adg3] arXiv:2009.13709) | **`40`** | `table-entries/certs/cayley_3_2_5_n40.json` | Upper bound only |
| `(3,3,5)` | `50` ([adg3] arXiv:2009.13709) | **`42`** | `table-entries/certs/cayley_3_3_5_n42.json` | Upper bound only |
| `(4,2,5)` | `95` ([adg3] arXiv:2009.13709) | **`50`** | `table-entries/certs/cayley_4_2_5_n50.json` | Upper bound only |
| `(4,3,5)` | `95` ([adg3] arXiv:2009.13709) | **`60`** | `table-entries/certs/cayley_4_3_5_n60.json` | Upper bound only |
| `(5,2,5)` | `150` ([adg3] arXiv:2009.13709) | **`66`** | `table-entries/certs/cayley_5_2_5_n66.json` | Upper bound only |
| `(3,2,6)` | `84` ([adg3] arXiv:2009.13709) | **`48`** | `table-entries/certs/cayley_3_2_6_n48.json` | Upper bound only |
| `(3,3,6)` | `84` ([adg3] arXiv:2009.13709) | **`54`** | `table-entries/certs/cayley_3_3_6_n54.json` | Upper bound only |
| `(2,2,7)` | `40` (Exoo Thm 7 [e5]) | **`37`** | `table-entries/certs/cayley_2_2_7_n37.json` | Upper bound only |
| `(2,2,9)` | `65` (Exoo Thm 7 [e5]) | **`61`** | `table-entries/certs/cayley_2_2_9_n61.json` | Upper bound only |

*(Not included in Table 10.3: `(3,7,4)@32`, `(3,8,4)@32`, `(4,9,4)@40` which equal published bounds of Jajcayová–Jajcay–Kiss–Porupsánszki, *Ann. Comb.* 30 (2026), no. 3, 797–815, online 3 November 2025; and `(2,6,4)@24`, `(2,7,4)@28`, `(2,6,5)@30` which are that paper's lexicographic-product construction applied to $C_6$ or $C_7$.)*

#### Count of 24 Graphs and Infinite Families (Summary)
- **Exact count for `(2,3,5)` on 24 vertices:** **24** non-isomorphic graphs (`table-entries/certs/enum_235_24_exact24.json`), all with edge 2-factor $4 C_6$, 18 isomorphic to their converse; reproduced in full by the solver-free recount and separately written 2-factor formula (`second-check/table-entries/src/own_2factor.py`, all 26 partitions).
- **Infinite families:** Theorem 4.1 gives $n(2, 2, 2m+1) \le 3m^2 + 3m + 1 = (3g^2+1)/4$ (smaller than Exoo Theorem 7 by $(g-1)/2$ for every odd $g$; $m = 2$ is the known 19-vertex cage of De la Cruz and Pizaña; the underlying undirected circulant is the classical hexagonal/triple-loop network; no earlier statement found for $g \ge 7$ as of 2026-11-30). Theorem 4.2 gives totally regular $(2, z, g)$-circulants of order $g^2 - 1$ for odd $g$ and $z \le (g+1)/2$, proving $n(2,z,g) \le g^2 - 1$, which implies the upper-bound part of Exoo's Theorem 6 odd-$g$ statement (no earlier construction found as of 2026-11-30). Remarks 4.3 and 4.4 record the circulant specialization of the published lexicographic product and the two-line parity corollary of Theorem 6.3.
