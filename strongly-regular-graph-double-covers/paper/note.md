# Four-Class Association Scheme Double Covers of Strongly Regular Graphs: Classical Families, Open Table Rows, Prior-Work Review, and Lean 4 Proof

**Source paper:** P. Cesarz and J. Williford, *Four class association scheme double covers of strongly regular graphs*, `arXiv:2610.05420` (v1, 4 Oct 2026), Section 7.  
**Scope:** Main write-up (second part, with summary of the first part; see [`paper/note_first_part.md`](note_first_part.md) for the full write-up of the first part).  
**Verification basis:** Exact integer, $\mathbb{F}_2$, and rational arithmetic; external `drat-trim` (commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`) + 199-line LRAT verifier `src/verify_lrat.py`; external `nauty`/`dreadnaut`/`labelg` for automorphism groups and isomorphism classes; Lean 4.33.1 + Mathlib with external `leanchecker` for the $m = 7$ Seidel obstruction (`src/Seidel7Obstruction.lean`).

---

## 1. Executive Summary

By Theorem 1 (§2.3) of `arXiv:2610.05420`, a primitive strongly regular graph $\Gamma = \mathrm{SRG}(v,k,\lambda,\mu)$ admits a 4-class association scheme double cover with parameters $(\lambda_1, \lambda_2)$ ($\lambda_1 + \lambda_2 = \lambda$, $\lambda_1 \ge \lambda_2$ without loss of generality by swapping $\hat{\Gamma}$ and $\check{\Gamma}$) if and only if $\Gamma$ admits a symmetric $\{-1,0,+1\}$ signing $S$ (support equal to the adjacency matrix $A$ of $\Gamma$) satisfying
$$S^2 = kI + (\lambda_1 - \lambda_2) S.$$
In particular, $\mu$ must be even, and:
- **Table 1 ($\lambda_1 = \lambda_2 = \lambda/2$):** $S^2 = kI$, i.e., $S$ is a symmetric weighing matrix $W(v,k)$ supported on $\Gamma$ (equivalently, a signed graph on $\Gamma$ with spectrum $\{+\sqrt{k}^{v/2}, -\sqrt{k}^{v/2}\}$).
- **Table 2 ($\lambda_1 > \lambda_2$):** by Theorem 4 (§6) of `arXiv:2610.05420`, $(\lambda_1 - \lambda_2)^2 + 4k = u^2$ must be a perfect square, giving integral eigenvalues $\theta_+ = (l+u)/2$ and $\theta_- = (l-u)/2$ (where $l = \lambda_1 - \lambda_2$) of multiplicities $m_1 = \frac{u-l}{2u}v$ and $m_3 = \frac{u+l}{2u}v$.
- **Parity necessary condition:** Theorem 2 (§3) of `arXiv:2610.05420` reduces the congruence $S^2 \equiv kI + lS \pmod 4$ to a linear system over $\mathbb{F}_2$ on the edge set $E(\Gamma)$.

### 1.1 Main Results of the Second Part

1. **Six previously open `?` rows of Tables 1 and 2 are settled positively (`+`)** by explicit exact-integer signing matrices (all verified in exact integers with Bose–Mesner algebra closure and automorphism groups computed by `dreadnaut`). Combined with the five Table 1 rows settled in the first part (`[28,12,6,4]`, `[66,20,10,4]`, `[36,25,16,20]`, `[64,49,36,42]`, `[100,81,64,72]`), **11 of the 39 `?` rows** across Tables 1 and 2 are now settled — including **all three classified `?` rows of Table 2**. As documented in Section 1.2 and Section 5, three of the six covers constructed here (`(12,6)`, `(20,16)`, and the existence of `(18,18)`) already appear as regular weights in A. D. Sankey (*Israel J. Math.* 95 (1996), 1–23):

   | Table | SRG $(v,k,\lambda,\mu)$ | $(\lambda_1,\lambda_2,l,u)$ | Paper Entry & Note (quoted from `arXiv:2610.05420` v1) | Updated Verdict | Realizing Rank-3 SRG | $|\mathrm{Aut}(\hat{\Gamma})|$ / Orbits / Rank | Certificate |
   |---|---|---|---|---|---|---|---|
   | 1 | `[36, 20, 10, 12]` | `(5, 5, 0, —)` | `?` (`3900 feasible`) | **`+`** | $\overline{NO^-(6,2)}$ | $24$ / 4 orbits / non-Schurian | `certs/cover_36_20_10_12_5_5.json` |
   | 1 | `[56, 45, 36, 36]` | `(18, 18, 0, —)` | `?` *(no note)* | **`+`** | $\overline{\text{Gewirtz}}$ (unique) | $40{,}320$ ($2.L_3(4)$) / 1 orbit / **rank 5 (Schurian)** | `certs/cover_56_45_36_36_18_18.json` |
   | 2 | `[40, 27, 18, 18]` | `[12, 6, 6, 12]` | `?` (`all feasible`) | **`+`** | $\overline{Q(4,3)}$ | $103{,}680 = 2|\mathrm{Aut}(Q(4,3))|$ ($GO(5,3)$) / 1 orbit / **rank 5 (Schurian)** | `certs/cover_40_27_18_18_12_6.json` |
   | 2 | `[45, 32, 22, 24]` | `[13, 9, 4, 12]` | `?` (`77 feasible`) | **`+`** | $\overline{H(3,4)} = \overline{GQ(4,2)}$ | $432$ / 4 orbits / non-Schurian | `certs/cover_45_32_22_24_13_9.json` |
   | 2 | `[56, 45, 36, 36]` | `[20, 16, 4, 14]` | `?` (`Gerwitz, feasible`) | **`+`** | $\overline{\text{Gewirtz}}$ (unique) | $161{,}280$ ($2.(L_3(4).2^2)$) / 1 orbit / **rank 5 (Schurian)** | `certs/cover_56_45_36_36_20_16.json` |
   | 2 | `[64, 27, 10, 12]` | `[8, 2, 6, 12]` | `?` *(no note)* | **`+`** | $VO^-(6,2)$ | $165{,}888$ / 1 orbit / **rank 5 (Schurian)** | `certs/cover_64_27_10_12_8_2.json` |

2. **Results on four classical SRG families (Part A):** (Open questions remain in $T(n)$ with $\lambda_1 > \lambda_2$, $\overline{L_2(n)}$, and $\overline{T(n)}$, noted below and in Section 3.)
   - **$T(n)$ ($n \ge 5$):** No $\lambda_1 = \lambda_2$ cover exists for any $n \ge 5$ (the imprimitive octahedron $T(4)$ does have one). The ordered-pairs cover of `arXiv:2610.05420` §2.4 (also Ramezani 2019, Prop. 3.1, and Sankey 1997 as an $A_n$-weight) with $(\lambda_1,\lambda_2) = (n-3,1)$ is **proved unique up to switching for all $n \ge 5$** (a short hand proof, plus exhaustive computational verification for $5 \le n \le 11$; for $n = 5, 6$ and every $n \ge 10$ the uniqueness also follows from Stanić's 2020 classification of signed line graphs with two eigenvalues, see the prior-work paragraph of Section 3.1). This upgrades Table 2's `+` on $T(n)$ for $n = 5, 6, 7, 9, 10, 11, 12, 13, 14$ (where $T(n)$ is the unique SRG with its parameters) to `!`, and together with the computational exclusion of the three Chang graphs upgrades `[28,12,6,4]` `[5,1,4,8]` to `!` (unique up to isomorphism with $\lambda_1 \ge \lambda_2$). A star-clique SRG reduction eliminates 223 of the 224 admissible even-$n$ non-$(n-3,1)$ parameter sets for $n \le 2000$ (sole survivor: $n=344$, $(\lambda_1,\lambda_2) = (181, 161)$, which would require an $\mathrm{SRG}(343, 180, 89, 100)$ on every star clique); odd-$n$ cases starting at $n = 27$ remain open.
   - **$L_2(n)$ ($n \ge 3$):** No 4-class double cover exists for any $n \ge 3$ and any $(\lambda_1, \lambda_2)$ (Corollary 2 of `arXiv:2610.05420`; $\mathbb{F}_2$ parity inconsistency verified computationally for $n \in \{4,6,7,8,10,12,14\}$).
   - **$\overline{L_2(n)}$ ($n \ge 3$):** For $\lambda_1 = \lambda_2$ (admissible iff $n \ge 4$ is even), a row-block twisted signing $S(C_1, C_2, C_2')$ built from any three same-symmetry conference matrices of order $n$ satisfies $S^2 = (n-1)^2 I_{n^2}$. The untwisted case $C_1 \otimes C_2$ is a direct application of known constructions (Sankey 1996 §4.1–4.2 for symmetric conference matrices, $n \equiv 2 \pmod 4$; Hong et al. 2021, Cor. 3.5; classical Kronecker product of weighing matrices). At $n = 4$, $S(C_4, C_4, C_4')$ produces all 3 non-isomorphic covers (proving Kronecker form is not necessary); at $n = 6$, it produces **10 pairwise non-isomorphic covers** of $\overline{L_2(6)}$ (`certs/comp_l2_6_ten_covers.json`, not claimed to be all covers of the graph, remaining pairwise non-isomorphic when $S$ and $-S$ are identified). For $\lambda_1 > \lambda_2$, a routine application of the absolute bound excludes all putative $Q$-polynomial parameter sets ($m_1 = n = b^2 + 1$, $b$ odd) for $n \ge 5$; non-$Q$-polynomial cases and the necessity of a conference matrix for $\lambda_1 = \lambda_2$ (starting at $n = 22$) remain open.
   - **$\overline{T(n)}$ ($n \ge 5$):** For $\lambda_1 = \lambda_2$, no cover exists for any $n \not\equiv 4 \pmod 8$; when $n \equiv 4 \pmod 8$, $v = \binom{n}{2} \equiv 2 \pmod 4$, so by Proposition 6 of Geramita & Seberry Wallis (1974) $k = \binom{n-2}{2}$ must be a sum of two squares (a routine application ruling out $n \in \{36, 44, 60, 68\}$ for $n \le 100$, while $n \in \{12, 20, 28, 52, 76, 84, 92, 100\}$ remain open, as do most $\lambda_1 > \lambda_2$ cases).

3. **External `drat-trim` verification of all 7 SAT refutations:** Both `t8_33_notree` ($T(8)$, $(3,3)$) and `seidel11_k5_{0,2,4,6,8,10}` ($K_{11}$ obstruction for $T(12)$) are checked by `drat-trim` (commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, all `s VERIFIED`) as well as `src/verify_lrat.py` (all `VERIFIED UNSAT`).

4. **Lean 4.33.1 proof of the $m = 7$ case (Part D):** `src/Seidel7Obstruction.lean` proves `no_seidel7_small_square` (the $m = 7$ Seidel-matrix square obstruction underlying $T(8)$) in Lean 4.33.1 + Mathlib using pure integer arithmetic, with no `sorry` and no `native_decide`, depending only on `[propext, Classical.choice, Quot.sound]`, and passing `leanchecker` with exit code 0. Everything else in this work is not formalised in a proof assistant.

### 1.2 Relation to Regular Weights

The signings studied in `arXiv:2610.05420` belong to D. G. Higman's theory of weighted coherent configurations as developed by A. D. Sankey (*Regular weights of full rank on strongly regular graphs*, Israel J. Math. 95 (1996), 1–23; *On $t$-fold covers of coherent configurations*, Ars Math. Contemp. 14 (2018), 397–413). In that framework, a **regular weight** $\omega$ on a strongly regular graph $\Gamma$ assigns roots of unity (or $0$) to ordered pairs of vertices so that the weighted adjacency matrices $A_i^\omega$ close into a weighted Bose–Mesner algebra (with rank-3 weights supported on both relations of the 2-class scheme and rank-2 weights supported on a single relation). A symmetric $\{-1,0,+1\}$ signing $S$ supported on $\Gamma$ with $S^2 = kI + (\lambda_1 - \lambda_2)S$ is precisely a real regular weight supported on $\Gamma$ (either a rank-2 regular weight on $\Gamma$ alone, or the real part on $\Gamma$ of a rank-3 regular weight on the 2-class scheme of $\Gamma$ and $\overline{\Gamma}$), and by Theorem 1 of `arXiv:2610.05420` (or Sankey 2018) yields a 4-class association scheme double cover of $\Gamma$. The source paper `arXiv:2610.05420` does not cite Higman or Sankey. The table below summarises the status of all 11 open rows settled across the first and second parts against Sankey (1996):

| # | Part | Table | SRG $(v,k,\lambda,\mu)$ | $(\lambda_1,\lambda_2)$ | Verdict | Realizing / Excluded SRG | Already in Sankey 1996? |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | `[28, 12, 6, 4]` | `(3, 3)` | **`-`** | $T(8)$ + 3 Chang graphs | **Not found** (non-existence; $m = 7$ case follows from GKMS 2016 Thm. 5.9 after a 2-line reduction; Chang graphs excluded computationally) |
| 2 | 1 | 1 | `[66, 20, 10, 4]` | `(5, 5)` | **`-`** | $T(12)$ (unique) | **Not found** (non-existence; $m = 11$ case follows from GKMS 2016 Thm. 5.9 after a 2-line reduction) |
| 3 | 1 | 1 | `[36, 25, 16, 20]` | `(8, 8)` | **`+`** | $\overline{L_2(6)}$ (unique) | **Yes (§4.1–4.2):** $\omega = (I+C_6)\otimes(I+C_6)$ on $L_2(6)$ gives $A_2^\omega = C_6 \otimes C_6$ on $\overline{L_2(6)}$ with $(A_2^\omega)^2 = 25 A_0$ (the 9 non-Kronecker covers from Theorem A.4 are not in Sankey 1996) |
| 4 | 1 | 1 | `[64, 49, 36, 42]` | `(18, 18)` | **`+`** | $\overline{L_2(8)}$ (unique) | **Not found** (skew conference matrix $C_8 \otimes C_8$ is outside Sankey 1996 §4.2's $\pm 1$ framework; follows directly from classical Kronecker products of weighing matrices) |
| 5 | 1 | 1 | `[100, 81, 64, 72]` | `(32, 32)` | **`+`** | $\overline{L_2(10)}$ (unique) | **Yes (§4.2):** full-support regular $\pm 1$ weights on $L_2(n)$ from conference two-graphs for $n \equiv 2 \pmod 4$ ($C_{10} \otimes C_{10}$) |
| 6 | 2 | 1 | `[36, 20, 10, 12]` | `(5, 5)` | **`+`** | $\overline{NO^-(6,2)}$ | **Not found** |
| 7 | 2 | 1 | `[56, 45, 36, 36]` | `(18, 18)` | **`+`** | $\overline{\text{Gewirtz}}$ (unique) | **Partly (§3.3):** existence of a rank-2 regular weight from $2.L_3(4)$ is stated without its support or parameters |
| 8 | 2 | 2 | `[40, 27, 18, 18]` | `(12, 6)` | **`+`** | $\overline{Q(4,3)}$ | **Yes (§3.2):** $q = 3$ case of the $S_4(q)$ regular weights (also the double cover on the 80 nonzero singular vectors of the parabolic quadric over $\mathbb{F}_3$) |
| 9 | 2 | 2 | `[45, 32, 22, 24]` | `(13, 9)` | **`+`** | $\overline{H(3,4)} = \overline{GQ(4,2)}$ | **Not found** |
| 10 | 2 | 2 | `[56, 45, 36, 36]` | `(20, 16)` | **`+`** | $\overline{\text{Gewirtz}}$ (unique) | **Yes (§3.3):** real part $A_2^\omega$ of the rank-3 weight from $2.L_3(4)$, with $(A_2^\omega)^2 = 45 A_0 + 4 A_2^\omega$ stated explicitly |
| 11 | 2 | 2 | `[64, 27, 10, 12]` | `(8, 2)` | **`+`** | $VO^-(6,2)$ | **Not found** |

---

## 2. Complete Accounting of Tables 1 and 2 of `arXiv:2610.05420`

The legend in Section 5 of `arXiv:2610.05420` explicitly defines `+`, `-`, and `?` (matching Brouwer–Van Maldeghem, *Strongly Regular Graphs*, 2022). The symbols `!` and `3!` appear in the tables without an explicit legend entry; the accompanying notes indicate that they mean "unique" and "exactly 3", respectively. In both tables below, the **Paper Entry** and **Paper Note** columns are quoted verbatim from `arXiv:2610.05420` v1 (`Antipodal_SRG_preprint.tex`), keeping our own additions, graph identifications, and verdicts strictly in the rightmost columns.

### 2.1 Complete Table 1 ($\lambda_1 = \lambda_2$, $v \le 100$, all 48 rows)

| # | Paper Entry (quoted from `arXiv:2610.05420` v1) | SRG $(v,k,\lambda,\mu)$ | Paper Note (quoted from `arXiv:2610.05420` v1) | Current Verdict | Graph Identification & Evidence / Status |
|---|---|---|---|---|---|
| 1 | `!` | `[16, 5, 0, 2]` | `Wells Graph` | `!` | Clebsch graph (unique); unique cover is the Wells graph (BCN). |
| 2 | `-` | `[16, 10, 6, 6]` | `Theorem 2` | `-` | $\overline{\text{Clebsch}}$ (unique); excluded by Theorem 2 ($\mathbb{F}_2$ parity). |
| 3 | `-` | `[16, 6, 2, 2]` | `Theorem 2` | `-` | $L_2(4)$ / Shrikhande (2 graphs); excluded by Theorem 2. |
| 4 | `3!` | `[16, 9, 4, 6]` | `SmallGroup(1152,157478)` | `3!` | $\overline{L_2(4)}$ / $\overline{\text{Shrikhande}}$. Paper states: dim 14, 3 non-isomorphic covers, one Schurian from `SmallGroup(1152,157478)` of order 1152 ("It is not clear if this example generalizes"). Our computation: $C_4 \otimes C_4$ has vertex-transitive $|\mathrm{Aut}| = 1152$ (consistent with that Schurian cover; the second check further verified via `labelg` that $C_4 \otimes C_4$ is isomorphic to the double cover on the 32 nonzero singular vectors of $Q^+(3,3)$ over $\mathbb{F}_3$, group $GO^+(4,3)$), and $S(C_4, C_4, D C_4 D)$ gives all 3 covers with $|\mathrm{Aut}| \in \{1152, 72, 48\}$. |
| 5 | `?` | `[28, 12, 6, 4]` | `only T(8) feasible` | **`-`** | **Settled (first part + Lean 4 + external DRAT).** 4 SRGs: $T(8)$ excluded by Seidel Lemma ($m=7$, hand proof + Lean 4 `no_seidel7_small_square` + `t8_33_notree` DRAT-verified by `drat-trim`); 3 Chang graphs excluded by computation (paper's Magma check, first-part Method A, and second-check DRAT runs). |
| 6 | `-` | `[28, 15, 6, 10]` | `Corollary 7` | `-` | $\overline{T(8)}$ / $\overline{\text{Chang}}$; $k$ odd, $\lambda \equiv 2 \pmod 4$. |
| 7 | `-` | `[36, 10, 4, 2]` | `Corollary 2` | `-` | $L_2(6)$ (unique); excluded by Corollary 2 (grid obstruction). |
| 8 | `?` | `[36, 25, 16, 20]` | *(none)* | **`+`** | **Settled (first part + second part).** $\overline{L_2(6)}$ (unique). $C_6 \otimes C_6$ gives a vertex-transitive cover ($|\mathrm{Aut}|=28{,}800$; already in Sankey 1996, §4.1–4.2); row-block twisting $S(C_6, C_6, C_6')$ gives 10 pairwise non-isomorphic covers (`certs/comp_l2_6_ten_covers.json`; not claimed to be all, and pairwise non-isomorphic even after identifying $S$ with $-S$). |
| 9 | `-` | `[36, 14, 4, 6]` | `Theorem 2` | `-` | 180 Spence graphs `36-14-4-6`; all parity-inconsistent (Theorem 2). |
| 10 | `?` | `[36, 21, 12, 12]` | *(none)* | `?` | **Open (classified).** 180 complements of Spence `36-14-4-6`; all 180 are parity-consistent ($\dim \ge 72$). Symmetry-restricted SAT on top-symmetry members found no solution; full search out of reach. |
| 11 | `-` | `[36, 15, 6, 6]` | `Corollary 7` | `-` | 32,548 Spence graphs `36-15-6-6`; $k$ odd, $\lambda \equiv 2 \pmod 4$. |
| 12 | `?` | `[36, 20, 10, 12]` | `3900 feasible` | **`+`** | **Settled (second part).** 32,548 complements of Spence `36-15-6-6.bz2`; we also checked all 32,548 graphs over $\mathbb{F}_2$ and confirmed exactly 3,900 are parity-consistent ($\dim \in [45, 157]$, unique maximum $\dim=157$ is $\overline{NO^-(6,2)}$). Explicit cover constructed on rank-3 $\overline{NO^-(6,2)}$ (`certs/cover_36_20_10_12_5_5.json`, $|\mathrm{Aut}|=24$, 4 orbits). |
| 13 | `-` | `[40, 12, 2, 4]` | `Theorem 2` | `-` | 28 Spence graphs `40-12-2-4`; excluded by Theorem 2. |
| 14 | `-` | `[40, 27, 18, 18]` | `Corollary 7` | `-` | 28 complements of `40-12-2-4`; $k$ odd, $\lambda \equiv 2 \pmod 4$. |
| 15 | `-` | `[56, 10, 0, 2]` | `BCN p. 278` | `-` | Gewirtz graph (unique); non-existence in BCN p. 278. |
| 16 | `?` | `[56, 45, 36, 36]` | *(none)* | **`+`** | **Settled (second part).** $\overline{\text{Gewirtz}}$ (unique, rank-3). Explicit cover constructed (`certs/cover_56_45_36_36_18_18.json`), vertex-transitive, $|\mathrm{Aut}(\hat{\Gamma})| = 40{,}320$ (non-split central extension $2.L_3(4)$, point stabilizer $A_6$), **rank-5 Schurian**. Existence of this rank-2 regular weight from $2.L_3(4)$ is stated in Sankey (1996, §3.3) without support or parameters. |
| 17 | `-` | `[64, 14, 6, 2]` | `Corollary 2` | `-` | $L_2(8)$ (unique); excluded by Corollary 2. |
| 18 | `?` | `[64, 49, 36, 42]` | *(none)* | **`+`** | **Settled (first part).** $\overline{L_2(8)}$ (unique). Realized by $C_8 \otimes C_8$ (skew conference matrix of order 8), vertex-transitive, $|\mathrm{Aut}| = 225{,}792$. |
| 19 | `-` | `[64, 18, 2, 6]` | `Theorem 2` | `-` | 167 Spence graphs `64-18-2-6`; excluded by Theorem 2. |
| 20 | `?` | `[64, 45, 32, 30]` | *(none)* | `?` | **Open (classified).** 167 complements of Spence `64-18-2-6`; we checked all 167 over $\mathbb{F}_2$ and confirmed all 167 are parity-consistent ($\dim \in [614, 742]$). Symmetry-restricted SAT on top-symmetry members found no solution; full search out of reach. |
| 21 | `?` | `[64, 21, 8, 6]` | *(none)* | `?` | **Open (unclassified).** Known SRGs include Latin square graphs $LS_3(8)$ / bilinear forms; unclassified. |
| 22 | `?` | `[64, 42, 26, 30]` | `no rank 3` | `?` | **Open (unclassified).** Paper notes rank-3 examples fail Theorem 2. |
| 23 | `-` | `[64, 27, 10, 12]` | `Corollary 7` | `-` | $VO^-(6,2)$ and others; $k$ odd, $\lambda \equiv 2 \pmod 4$. |
| 24 | `?` | `[64, 36, 20, 20]` | *(none)* | `?` | **Open (unclassified).** Includes $\overline{VO^-(6,2)}$ (rank-3, parity-consistent, $\dim = 542$); symmetry-restricted SAT found no solution. |
| 25 | `?` | `[64, 28, 12, 12]` | *(none)* | `?` | **Open (unclassified).** Includes $\overline{VO^+(6,2)}$; unclassified. |
| 26 | `-` | `[64, 35, 18, 20]` | `Corollary 7` | `-` | $k$ odd, $\lambda \equiv 2 \pmod 4$. |
| 27 | `?` | `[66, 20, 10, 4]` | *(none)* | **`-`** | **Settled (first part + external DRAT).** $T(12)$ (unique SRG). Excluded by Seidel Lemma ($m=11$, hand proof + GKMS Thm 5.9 reduction + 6 `seidel11_k5_*` CNFs DRAT-verified by `drat-trim`). |
| 28 | `?` | `[66, 45, 28, 36]` | *(none)* | `?` | **Open (classified).** $\overline{T(12)}$ (unique, rank-3). Survives sum-of-two-squares test ($45 = 6^2 + 3^2$) and Theorem 2 ($\dim = 882$). Symmetry-restricted SAT under subgroups of $S_{12}$ found no solution; full search out of reach. |
| 29 | `-` | `[96, 19, 2, 4]` | `Corollary 7` | `-` | $k$ odd, $\lambda \equiv 2 \pmod 4$. |
| 30 | `?` | `[96, 76, 60, 60]` | *(none)* | `?` | **Open (unclassified).** |
| 31 | `?` | `[96, 20, 4, 4]` | *(none)* | `?` | **Open (unclassified).** |
| 32 | `-` | `[96, 75, 58, 60]` | `Corollary 7` | `-` | $k$ odd, $\lambda \equiv 2 \pmod 4$. |
| 33 | `-` | `[96, 35, 10, 14]` | `Corollary 7` | `-` | $k$ odd, $\lambda \equiv 2 \pmod 4$. |
| 34 | `?` | `[96, 60, 38, 36]` | `SRG unknown` | `?` | **Open (SRG existence unknown).** |
| 35 | `-` | `[100, 18, 8, 2]` | `Corollary 2` | `-` | $L_2(10)$ (unique); excluded by Corollary 2. |
| 36 | `?` | `[100, 81, 64, 72]` | *(none)* | **`+`** | **Settled (first part).** $\overline{L_2(10)}$ (unique). Realized by $C_{10} \otimes C_{10}$ (Paley conference matrix of order 10; covered by Sankey 1996, §4.2 for symmetric conference matrices, $n \equiv 2 \pmod 4$), vertex-transitive, $|\mathrm{Aut}| = 4{,}147{,}200$. |
| 37 | `-` | `[100, 22, 0, 6]` | `Corollary 8` | `-` | Higman–Sims graph (unique); excluded by Corollary 8 (`\ref{HS}`). |
| 38 | `?` | `[100, 77, 60, 56]` | *(none)* | `?` | **Open (classified).** $\overline{\text{Higman-Sims}}$ (unique, rank-3). Parity-consistent ($\dim = 2136$). Symmetry-restricted SAT under subgroups of $\mathrm{HS}:2$ found no solution; full search out of reach. |
| 39 | `-` | `[100, 27, 10, 6]` | `Corollary 7` | `-` | $k$ odd, $\lambda \equiv 2 \pmod 4$. |
| 40 | `?` | `[100, 72, 50, 56]` | *(none)* | `?` | **Open (unclassified).** |
| 41 | `?` | `[100, 33, 8, 12]` | `SRG unknown` | `?` | **Open (SRG existence unknown).** |
| 42 | `?` | `[100, 66, 44, 42]` | `SRG unknown` | `?` | **Open (SRG existence unknown).** |
| 43 | `?` | `[100, 36, 14, 12]` | *(none)* | `?` | **Open (unclassified).** Includes the Hall–Janko graph / Latin square graphs. |
| 44 | `-` | `[100, 63, 38, 42]` | `Corollary 7` | `-` | $k$ odd, $\lambda \equiv 2 \pmod 4$. |
| 45 | `?` | `[100, 44, 18, 20]` | *(none)* | `?` | **Open (unclassified).** |
| 46 | `-` | `[100, 55, 30, 30]` | `Corollary 7` | `-` | $k$ odd, $\lambda \equiv 2 \pmod 4$. |
| 47 | `?` | `[100, 45, 20, 20]` | *(none)* | `?` | **Open (unclassified).** |
| 48 | `?` | `[100, 54, 28, 30]` | *(none)* | `?` | **Open (unclassified).** |

*Summary of Table 1:* 48 rows total. The paper had 23 settled (`1 !`, `1 3!`, `21 -`) and 25 `?`. The first part settled 5 `?` rows (`2 -`, `3 +`), and the second part settles 2 more `?` rows (`2 +`: `[36,20,10,12]` and `[56,45,36,36]`), leaving **18 `?` rows** in Table 1: **4 classified** (`[36,21,12,12]`, `[64,45,32,30]`, `[66,45,28,36]`, `[100,77,60,56]`), **11 unclassified** (SRG exists), and **3 SRG-unknown**.

---

### 2.2 Complete Table 2 ($\lambda_1 > \lambda_2$, $v \le 100$, all 34 rows)

| # | Paper Entry (quoted from `arXiv:2610.05420` v1) | SRG $(v,k,\lambda,\mu)$ | $[\lambda_1,\lambda_2,l,u]$ | Paper Note (quoted from `arXiv:2610.05420` v1) | Current Verdict | Graph Identification & Evidence / Status |
|---|---|---|---|---|---|---|
| 1 | `+` | `[10, 6, 3, 4]` | `[2, 1, 1, 5]` | `Section 2.4` | **`!`** | $T(5)$ (unique SRG). Upgraded `+` $\to$ `!` by Theorem A.2 (proved unique up to switching for all $n \ge 5$, checked computationally). |
| 2 | `+` | `[15, 8, 4, 4]` | `[3, 1, 2, 6]` | `Section 2.4` | **`!`** | $T(6)$ (unique SRG). Upgraded `+` $\to$ `!` by Theorem A.2 (proved + checked). |
| 3 | `-` | `[21, 10, 3, 6]` | `[3, 0, 3, 7]` | `Theorem 2` | `-` | $\overline{T(7)}$ (unique); excluded by Theorem 2 (re-checked). |
| 4 | `+` | `[21, 10, 5, 4]` | `[4, 1, 3, 7]` | `Section 2.4` | **`!`** | $T(7)$ (unique SRG). Upgraded `+` $\to$ `!` by Theorem A.2 (proved + checked). |
| 5 | `+` | `[28, 12, 6, 4]` | `[5, 1, 4, 8]` | `Section 2.4` | **`!`** | $T(8)$ + 3 Chang graphs. Upgraded `+` $\to$ `!` (unique up to isomorphism with $\lambda_1 \ge \lambda_2$): $T(8)$ uniqueness proved by Theorem A.2 (and checked computationally + second check); 3 Chang graphs excluded by computation (paper's Magma check, first-part Method A, second-check DRAT runs). |
| 6 | `!` | `[35, 16, 6, 8]` | `[6, 0, 6, 10]` | `$J(8,4)$` | `!` | Odd-graph/folded-Johnson quotient $\overline{O_4}$ / $J(8,4)$ antipodal cover. |
| 7 | `+` | `[36, 14, 7, 4]` | `[6, 1, 5, 9]` | `Section 2.4` | **`!`** | $T(9)$ (unique SRG). Upgraded `+` $\to$ `!` by Theorem A.2 (proved + checked). |
| 8 | `+` | `[36, 20, 10, 12]` | `[9, 1, 8, 12]` | `$Q$-polynomial` | `+` | Known $Q$-polynomial scheme (MMW). |
| 9 | `?` | `[40, 27, 18, 18]` | `[12, 6, 6, 12]` | `all feasible` | **`+`** | **Settled (second part).** 28 complements of Spence `40-12-2-4` (we checked all 28 parity-consistent, $\dim \in [166, 242]$). Explicit cover constructed on rank-3 $\overline{Q(4,3)}$ (`certs/cover_40_27_18_18_12_6.json`), vertex-transitive, $|\mathrm{Aut}(\hat{\Gamma})| = 103{,}680 = 2|\mathrm{Aut}(Q(4,3))|$ ($GO(5,3)$), **rank-5 Schurian**. Already in Sankey (1996, §3.2, $q = 3$; double cover on the 80 nonzero singular vectors of the parabolic quadric over $\mathbb{F}_3$). |
| 10 | `?` | `[45, 32, 22, 24]` | `[13, 9, 4, 12]` | `77 feasible` | **`+`** | **Settled (second part).** 78 complements of Spence `45-12-3-3` (we checked exactly 77/78 parity-consistent, $\dim \in [216, 276]$). Explicit cover constructed on rank-3 $\overline{H(3,4)} = \overline{GQ(4,2)}$ (`certs/cover_45_32_22_24_13_9.json`), $|\mathrm{Aut}(\hat{\Gamma})| = 432$, 4 orbits. |
| 11 | `+` | `[45, 16, 8, 4]` | `[7, 1, 6, 10]` | `Section 2.4` | **`!`** | $T(10)$ (unique SRG). Upgraded `+` $\to$ `!` by Theorem A.2 (proved + checked). |
| 12 | `-` | `[49, 12, 5, 2]` | `[3, 2, 1, 7]` | `Cor 2` | `-` | $L_2(7)$ (unique); excluded by Corollary 2 (re-checked over $\mathbb{F}_2$). |
| 13 | `+` | `[55, 18, 9, 4]` | `[8, 1, 7, 11]` | `Section 2.4` | **`!`** | $T(11)$ (unique SRG). Upgraded `+` $\to$ `!` by Theorem A.2 (proved + checked). |
| 14 | `+` | `[55, 36, 21, 28]` | `[15, 6, 9, 15]` | `From M_11` | `+` | $\overline{T(11)}$ (unique); from $C_2 \times M_{11}$. |
| 15 | `?` | `[56, 45, 36, 36]` | `[20, 16, 4, 14]` | `Gerwitz, feasible` | **`+`** | **Settled (second part).** $\overline{\text{Gewirtz}}$ (unique, rank-3). Explicit cover constructed (`certs/cover_56_45_36_36_20_16.json`), vertex-transitive, $|\mathrm{Aut}(\hat{\Gamma})| = 161{,}280$ (central extension $2.(L_3(4).2^2)$ of $\mathrm{Aut}(\text{Gewirtz}) = L_3(4).2^2$ by the antipodal map), **rank-5 Schurian**. Already in Sankey (1996, §3.3). |
| 16 | `?` | `[57, 32, 16, 20]` | `[10, 6, 4, 12]` | *(none)* | `?` | **Open (unclassified).** (No rank-3 SRG with these parameters.) |
| 17 | `?` | `[63, 32, 16, 16]` | `[10, 6, 4, 12]` | *(none)* | `?` | **Open (unclassified).** Includes $\overline{Sp(6,2)}$ (rank-3, parity-consistent); symmetry-restricted SAT under subgroups tested found no solution. |
| 18 | `+` | `[63, 32, 16, 16]` | `[15, 1, 14, 18]` | `$Q$-polynomial` | `+` | Known $Q$-polynomial scheme (MMW). |
| 19 | `?` | `[64, 27, 10, 12]` | `[8, 2, 6, 12]` | *(none)* | **`+`** | **Settled (second part).** Unclassified family, contains rank-3 $VO^-(6,2)$. Explicit cover constructed on $VO^-(6,2)$ (`certs/cover_64_27_10_12_8_2.json`), vertex-transitive, $|\mathrm{Aut}(\hat{\Gamma})| = 165{,}888$, **rank-5 Schurian**. |
| 20 | `!` | `[64, 28, 12, 12]` | `[12, 0, 12, 16]` | `halved cube` | `!` | Halved 7-cube cover. |
| 21 | `+` | `[66, 20, 10, 4]` | `[9, 1, 8, 12]` | `Section 2.4` | **`!`** | $T(12)$ (unique SRG). Upgraded `+` $\to$ `!` by Theorem A.2. |
| 22 | `+` | `[66, 45, 28, 36]` | `[20, 8, 12, 18]` | `$Q$-polynomial` | `+` | $\overline{T(12)}$ (unique); known $Q$-polynomial scheme (MMW). |
| 23 | `+` | `[78, 22, 11, 4]` | `[10, 1, 9, 13]` | `Section 2.4` | **`!`** | $T(13)$ (unique SRG). Upgraded `+` $\to$ `!` by Theorem A.2. |
| 24 | `-` | `[81, 20, 1, 6]` | `[1, 0, 1, 9]` | `Theorem 3` | `-` | $VO^+(4,3)$ / Brouwer–Haemers; excluded by Theorem 3 (`\ref{Patv2}`). |
| 25 | `?` | `[81, 50, 31, 30]` | `[18, 13, 5, 15]` | *(none)* | `?` | **Open (unclassified).** |
| 26 | `?` | `[85, 64, 48, 48]` | `[30, 18, 12, 20]` | *(none)* | `?` | **Open (unclassified).** Includes $\overline{PG(3,4)}$ / $Sp(4,4)$ complement. |
| 27 | `?` | `[85, 54, 33, 36]` | `[18, 15, 3, 15]` | `SRG unknown` | `?` | **Open (SRG existence unknown).** |
| 28 | `+` | `[91, 24, 12, 4]` | `[11, 1, 10, 14]` | `Section 2.4` | **`!`** | $T(14)$ (unique SRG). Upgraded `+` $\to$ `!` by Theorem A.2. |
| 29 | `?` | `[96, 75, 58, 60]` | `[34, 24, 10, 20]` | *(none)* | `?` | **Open (unclassified).** |
| 30 | `?` | `[96, 35, 10, 14]` | `[6, 4, 2, 12]` | `SRG unknown` | `?` | **Open (SRG existence unknown).** |
| 31 | `?` | `[96, 60, 38, 36]` | `[21, 17, 4, 16]` | `SRG unknown` | `?` | **Open (SRG existence unknown).** |
| 32 | `?` | `[99, 56, 28, 36]` | `[19, 9, 10, 18]` | `SRG unknown` | `?` | **Open (SRG existence unknown).** |
| 33 | `?` | `[100, 27, 10, 6]` | `[8, 2, 6, 12]` | *(none)* | `?` | **Open (unclassified).** |
| 34 | `-` | `[100, 66, 41, 48]` | `[30, 11, 19, 25]` | `$Q$-polynomial, [GV]` | `-` | Excluded via Gavrilyuk–Vidali. |

*Summary of Table 2:* 34 rows total. The paper had 20 settled (`14 +`, `2 !`, `4 -`) and 14 `?`. The second part settles **4 `?` rows** (`4 +`: `[40,27,18,18]`, `[45,32,22,24]`, `[56,45,36,36]`, `[64,27,10,12]`), including **all 3 classified `?` rows of Table 2**, and upgrades all 10 triangular-graph `+` rows ($T(5)$ through $T(14)$) to `!`. Only **10 `?` rows** remain in Table 2: **0 classified**, **6 unclassified**, and **4 SRG-unknown**.

---

## 3. Part A: Results on Four Classical Families

*(Scope note: this section proves complete classifications for $L_2(n)$ and for $\lambda_1 = \lambda_2$ on $T(n)$, plus uniqueness of the $(n-3,1)$ cover on $T(n)$, while leaving open $T(n)$ with other $\lambda_1 > \lambda_2$ for odd $n \ge 27$, for the even case $n = 344$ and for even $n > 2000$ (not tested), non-$Q$-polynomial $\lambda_1 > \lambda_2$ cases and conference-matrix necessity on $\overline{L_2(n)}$, and existence for $\overline{T(n)}$ when $n \equiv 4 \pmod 8$ and $k$ is a sum of two squares as well as most $\lambda_1 > \lambda_2$ cases on $\overline{T(n)}$.)*

### 3.1 Triangular Graphs $T(n) = \mathrm{SRG}\!\left(\binom{n}{2},\, 2(n-2),\, n-2,\, 4\right)$ ($n \ge 5$)

#### Elementary Seidel-Matrix Lemma (with Complete Dichotomy)

**Lemma A.1 (Symmetric Seidel matrices with small off-diagonal squares).** *Let $M$ be a symmetric $m \times m$ matrix with zero diagonal and off-diagonal entries in $\{+1, -1\}$ such that every off-diagonal entry of $M^2$ belongs to $\{+1, -1\}$.*
1. *If $m$ is even, no such $M$ exists.*
2. *If $m \equiv 1 \pmod 4$, such an $M$ exists if and only if there exists a symmetric conference matrix of order $m+1$.*
3. *If $m \equiv 3 \pmod 4$ and $m \ge 7$, no such $M$ exists (for $m = 3$, $M = J_3 - I_3$ works).*

*Proof (mod-4 reduction, checked directly; see also prior-work context in Section 5).*  
Write $M_{ij} = 1 - 2e_{ij}$ for $i \neq j$ with $e_{ij} = e_{ji} \in \{0,1\}$ and $e_{ii} = 0$, and let $d_i = \sum_{l} e_{il}$ be the number of $-1$ entries in row $i$. For any $i \neq j$,
$$(M^2)_{ij} = \sum_{l \notin \{i,j\}} (1 - 2e_{il} - 2e_{lj} + 4e_{il}e_{lj}) \equiv (m-2) - 2(d_i + d_j - 2e_{ij}) \equiv (m-2) - 2(d_i + d_j) \pmod 4.$$
- **Case 1 ($m$ even):** $(M^2)_{ij}$ is even and cannot lie in $\{\pm 1\}$.
- **Case 2 ($m \equiv 1 \pmod 4$):** $m - 2 \equiv -1 \pmod 4$, so $(M^2)_{ij} \in \{\pm 1\}$ forces $(M^2)_{ij} = -(-1)^{d_i + d_j} = -v_i v_j$ where $v_i = (-1)^{d_i}$. Since $(M^2)_{ii} = m - 1 = m - v_i^2$, we get $M^2 = mI - vv^T$. Switching by $D = \mathrm{diag}(v)$ gives a Seidel matrix $T = DMD$ with $T^2 = mI - J$. Then $T^2\mathbf{1} = (m-m)\mathbf{1} = 0 \implies T\mathbf{1} = 0$, so bordering $T$ with a row and column of $1$'s (and $0$ on the diagonal) yields a symmetric conference matrix $C$ of order $m+1$ ($C^2 = mI_{m+1}$). Conversely, normalizing any symmetric conference matrix of order $m+1$ to have initial row/column $(0,1,\dots,1)$ yields a core $T$ with $T^2 = mI - J$.
- **Case 3 ($m \equiv 3 \pmod 4, m \ge 7$):** $m - 2 \equiv +1 \pmod 4$, so $(M^2)_{ij} \in \{\pm 1\}$ forces $(M^2)_{ij} = v_i v_j$, giving $M^2 = (m-2)I + vv^T$. Switching by $D = \mathrm{diag}(v)$ yields a Seidel matrix $T = DMD$ with $T^2 = (m-2)I + J$. Because $T$ commutes with $T^2$, $T$ commutes with $J$, so $T\mathbf{1} = c\mathbf{1}$ with $c^2 = (m-2) + m = 2m - 2$. On $\mathbf{1}^\perp$ (dimension $m-1$), $T^2 = (m-2)I$, so $T$ has eigenvalues $+\sqrt{m-2}$ (multiplicity $a$) and $-\sqrt{m-2}$ (multiplicity $b$), with $a + b = m - 1$. Since $\mathrm{tr}(T) = 0$, $c + (a-b)\sqrt{m-2} = 0$, whence
$$(a-b)^2 = \frac{c^2}{m-2} = \frac{2m-2}{m-2} = 2 + \frac{2}{m-2}.$$
For $m \ge 7$, $m - 2 \ge 5$, so $2 < 2 + \frac{2}{m-2} < 3$, contradicting $(a-b)^2 \in \mathbb{Z}$. $\square$

*(Remark on prior work: As noted in Section 5, the switched matrix $T$ has three distinct eigenvalues, one of them simple, so Case 3 for prime $m \equiv 3 \pmod 4$ — including $m = 7$ and $m = 11$ — already follows from Theorem 5.9 of Greaves–Koolen–Munemasa–Szöllősi 2016, `arXiv:1403.2155`, and for general $m$ follows routinely from Greaves 2018 plus SRG feasibility. Lemma A.1 is therefore an elementary lemma close to known results. In Section 6 we also give a pure-integer Lean 4 proof of Case 3 for $m = 7$ that avoids real eigenvalues entirely.)*

#### Complete Classification of $\lambda_1 = \lambda_2$ on $T(n)$

**Theorem A.1 ($\lambda_1 = \lambda_2$ on $T(n)$).** *For every $n \ge 5$, the triangular graph $T(n)$ admits no symmetric signing $S$ with $S^2 = 2(n-2)I$ (hence no 4-class double cover with $\lambda_1 = \lambda_2$). For $n = 4$, the imprimitive octahedron $T(4) \cong K_{2,2,2}$ does admit such a signing.*

*Proof.*
- **$n$ odd:** $\lambda = n - 2$ is odd, so for an edge $xy$, $(S^2)_{xy}$ is a sum of an odd number of $\pm 1$ terms and cannot equal $0$ (already noted in `arXiv:2610.05420`).
- **$n \equiv 2 \pmod 4$:** $v = \binom{n}{2}$ is odd, whereas $S^2 = kI$ ($k > 0$) with $\mathrm{tr}(S) = 0$ forces equal multiplicities for $+\sqrt{k}$ and $-\sqrt{k}$, so $v$ must be even (already noted in `arXiv:2610.05420`, §5: "the multiplicities force $v$ to be even as well").
- **$n \equiv 0 \pmod 4$, $n \ge 8$:** Restrict $S$ to a star clique $C_a = \{\{a,b\} : b \neq a\} \cong K_{n-1}$ of order $m = n - 1 \equiv 3 \pmod 4$ ($m \ge 7$), giving a symmetric Seidel matrix $M$. For distinct $b, c \neq a$, the common neighbors of $\{a,b\}$ and $\{a,c\}$ in $T(n)$ are the $n-3$ vertices $\{a,d\}$ ($d \notin \{a,b,c\}$) inside $C_a$ plus the single external vertex $\{b,c\}$. Hence $0 = (S^2)_{\{a,b\},\{a,c\}} = (M^2)_{bc} + S_{\{a,b\},\{b,c\}} S_{\{b,c\},\{a,c\}}$, so $(M^2)_{bc} \in \{+1, -1\}$ for all $b \neq c$, contradicting Lemma A.1(3).
- **$n = 4$:** Label the vertices of the octahedron $0, \dots, 5$ with antipodal pairs $\{0,1\}, \{2,3\}, \{4,5\}$. The signing whose negative edges are $03$, $04$, $12$, $14$ satisfies $S^2 = 4I_6$; an enumeration finds 64 such signings among the $2^{12}$ (consistent with $m = 3$ being allowed in Lemma A.1). $\square$

#### Uniqueness of the $(\lambda_1, \lambda_2) = (n-3, 1)$ Cover for All $n \ge 5$

The ordered-pairs cover of `arXiv:2610.05420` §2.4 — which coincides with Ramezani's signed line graph $-\Lambda(K_n^+)$ (`arXiv:1909.06817`, Prop. 3.1, where $S + 2I$ is the Gram matrix of the positive roots $e_i - e_j$ of $A_{n-1}$), with the rank-2 regular weight supported on $T(n)$ noted via monomial representations of $A_n$ in A. D. Sankey (*Regular weights and the Johnson scheme*, Israel J. Math. 97 (1997), 11–28), and also appears in Fallat–Gupta–Herman–Parenteau (`arXiv:2411.00250`) — gives a symmetric signing of $T(n)$ with $S^2 = 2(n-2)I + (n-4)S$, i.e., $(\lambda_1, \lambda_2) = (n-3, 1)$, for all $n \ge 5$.

**Theorem A.2 (Uniqueness of the $(n-3, 1)$ signing on $T(n)$).** *For every $n \ge 5$, the symmetric signing $S$ of $T(n)$ satisfying $S^2 = 2(n-2)I + (n-4)S$ is unique up to vertex switching (and hence the corresponding 4-class double cover of $T(n)$ is unique up to isomorphism with $\lambda_1 \ge \lambda_2$).*

*Proof.* Fix any vertex $a \in \{1,\dots,n\}$ and its star clique $C_a \cong K_{n-1}$. Switch $S$ locally on $C_a$ so that one chosen vertex $x_0 = \{a,b_0\} \in C_a$ has $S_{x_0, y} = +1$ for all $y \in C_a \setminus \{x_0\}$. Let $M$ be the principal submatrix of $S$ on $C_a$ (size $m = n-1 \ge 4$), and write $M = J - I - 2A$ where $A$ is the adjacency matrix of the negative-edge graph $G$ on $C_a$ (so $x_0$ is isolated in $G$). For any distinct $x, y \in C_a$, the unique common neighbor of $x = \{a,b\}$ and $y = \{a,c\}$ outside $C_a$ is $z = \{b,c\}$. The condition $(S^2)_{xy} = (n-4)S_{xy}$ therefore says
$$(M^2)_{xy} + S_{xz} S_{zy} = (n-4) M_{xy}.$$
In particular, since $S_{xz} S_{zy} \in \{\pm 1\}$:
1. For any $y \in C_a \setminus \{x_0\}$, we have $M_{x_0, y} = +1$ and $(M^2)_{x_0, y} = (n-3) - 2d_G(y)$, where $d_G(y)$ is the degree of $y$ in $G$. Thus $(n-3) - 2d_G(y) + S_{x_0 z} S_{z y} = n - 4$, which gives $2d_G(y) = 1 + S_{x_0 z} S_{z y} \in \{0, 2\}$, so $d_G(y) \in \{0, 1\}$ for every $y \in C_a$.
2. Suppose for contradiction that $G$ has an edge $uv$ (so $M_{uv} = -1$ and $d_G(u) = d_G(v) = 1$, meaning neither $u$ nor $v$ has any other negative neighbor in $C_a$). Then for every $w \in C_a \setminus \{u,v\}$, $M_{uw} = M_{vw} = +1$, so $(M^2)_{uv} = n - 3$. Substituting into $(M^2)_{uv} + S_{uz} S_{zv} = (n-4) M_{uv} = -(n-4)$ yields $2n - 7 = -S_{uz} S_{zv} \in \{\pm 1\}$, impossible for $n \ge 5$ (since $2n - 7 \ge 3$).
3. Hence $G = \emptyset$ and $M = J - I$ on $C_a$ (up to switching). That means **every triangle inside every star clique $C_a$ has sign product $+1$** (switching-invariant!).
4. Returning to $(M^2)_{xy} + S_{xz} S_{zy} = (n-4) M_{xy}$ with $M = J - I$ (so $M_{xy} = +1$ and $(M^2)_{xy} = n - 3$), we immediately get $S_{xz} S_{zy} = -1$, so $S_{xy} S_{xz} S_{zy} = -1$: **every non-clique triangle $\{\{a,b\}, \{a,c\}, \{b,c\}\}$ has sign product $-1$**!
5. Finally, the triangles of $T(n)$ generate its cycle space over $\mathbb{F}_2$. The cycle space of any graph is generated by its induced cycles, so it suffices to treat an induced cycle $e_1, \dots, e_r$ of $T(n)$ with $r \ge 4$. Consecutive $e_i$ share a point and non-consecutive ones are disjoint, so there is a cycle $(v_1, \dots, v_r)$ of $K_n$ with $e_i = \{v_i, v_{i+1}\}$ (indices mod $r$). Put $d = \{v_1, v_3\}$. The three triangles $\{e_r, e_1, d\}$ (in the star clique of $v_1$), $\{e_1, e_2, d\}$ (the non-clique triangle on $v_1, v_2, v_3$) and $\{e_2, e_3, d\}$ (in the star clique of $v_3$) have sum $e_r e_1 + e_1 e_2 + e_2 e_3 + d e_r + e_3 d$, so adding them to the given cycle leaves the cycle $d, e_3, \dots, e_r$ of length $r - 1$, which comes from the cycle $(v_1, v_3, \dots, v_r)$ of $K_n$ (for $r = 4$ it is a non-clique triangle). By induction on $r$ every induced cycle is a sum of triangles. Now let $S$ and $S'$ be two signings as in the theorem. By steps 3 and 4 they have the same sign product on every triangle, hence on every cycle, so the entrywise product of $S$ and $S'$ on the edges is $g(x)g(y)$ for a function $g$ on the vertices (the graph is connected): $S'$ is obtained from $S$ by switching. $\square$

*Computational verification (`src/verify_part_a.py`):* Exhaustive spanning-tree-normalized search over the $\mathbb{F}_2$ parity space confirmed **exactly 1** tree-normalized signing for every $n \in \{5, 6, 7, 8, 9, 10, 11\}$ (parity-space dimensions $1, 10, 1, 35, 1, 84, 1$ respectively).

*Prior-work context on uniqueness:* While existence of the $(n-3,1)$ signing is established in `arXiv:2610.05420` §2.4, Ramezani (2019, Prop. 3.1), Sankey (1997), and Fallat et al. (2024), uniqueness was not found stated in those sources. For most $n$ it is nevertheless a short consequence of a published classification. Z. Stanić, *Notes on exceptional signed graphs*, Ars Math. Contemp. 18 (2020), 105–115 (`https://doi.org/10.26493/1855-3974.1933.2df`, open access, consulted on 2026-11-30) quotes as its Theorem 5.1 the result of Z. Stanić, *Spectra of signed graphs with two eigenvalues*, Appl. Math. Comput. 364 (2020), 124627 (paywalled, not read itself): *"A connected signed line graph has 2 eigenvalues if and only if the corresponding signed root graph is switching equivalent to (i) the star $K_{1,n-1}$, (ii) the negative quadrangle or the signed multigraph obtained by inserting the (parallel) negative edge between the vertices of degree 2 of the path $P_4$, (iii) the complete graph $K_n$ or (iv) a signed doubled regular graph with $n$ vertices, in all cases, for $n \ge 3$."* The same paper recalls that a connected signed graph with least eigenvalue at least $-2$ is either a signed line graph (represented in some root system $D_k$) or exceptional (represented in $E_8$ but in no $D_k$), and its Theorem 5.2 shows that an exceptional signed graph with eigenvalues $\lambda$ and $-2$ has the multiplicity of $\lambda$ equal to $6$, $7$ or $8$. Now a signing $S$ of $T(n)$ as in Theorem A.2 has eigenvalues $n - 2$ (multiplicity $n - 1$) and $-2$, so $S + 2I$ is the Gram matrix of norm-$2$ vectors spanning a space of dimension $n - 1$. Hence:
- **$n = 5, 6$ and $n \ge 10$:** $n - 1 \notin \{6, 7, 8\}$, so the signed graph is not exceptional; it is a signed line graph with two eigenvalues and Stanić's theorem applies. Cases (i) and (ii) have a complete or a 4-vertex line graph; in case (iv) the two copies of an edge are non-adjacent vertices with the same neighbours, which does not happen in $T(n)$ for $n \ge 5$ (two non-adjacent vertices have $4 < 2(n-2)$ common neighbours). So the root graph is switching equivalent to $K_n$, and since every automorphism of $T(n)$ comes from a permutation of the $n$ points, $S$ is switching equivalent to the ordered-pairs signing. **For these $n$ Theorem A.2 is therefore a corollary of Stanić's classification** (we give this deduction here; it was not found written out).
- **$n = 7, 8, 9$:** here $n - 1 \in \{6, 7, 8\}$ and a representation in $E_6$, $E_7$ or $E_8$ only has to be excluded. Stanić's Theorems 5.2 to 5.6 do not exclude the corresponding parameters ($(k, \lambda) = (6,5), (7,6), (8,7)$ in the notation there), and no statement that does was found in the sources searched. The direct proof above and the exhaustive computation cover these three cases.

The direct proof of Theorem A.2 is elementary, uniform in $n$, and does not rely on the classification of root systems.

#### Other $\lambda_1 > \lambda_2$ on $T(n)$

Let $l = \lambda_1 - \lambda_2 > 0$ with $l \equiv n - 2 \pmod 2$ and $l^2 + 8(n-2) = u^2$.
- **Even $n$ (star-clique SRG reduction; derivation from the second check, `second-check/README.md`):** Write $l = 2s > 0$ (so $s = l/2$). On a star clique $C_a \cong K_{n-1}$ ($m = n-1$ odd) with principal submatrix $M$, for $x \neq y$ in $C_a$ the unique common neighbor outside $C_a$ is $z = \{b,c\}$, so $(M^2 - lM)_{xy} = -S_{xz} S_{zy} \in \{\pm 1\}$. Writing $M = J - I - 2A'$ with row degrees $d_x$ in $A'$, reducing modulo $4$ gives
  $$(M^2 - lM)_{xy} \equiv (2\lambda_2 - 1) - 2(d_x + d_y) \pmod 4,$$
  forcing $(M^2 - lM)_{xy} = \chi (-1)^{d_x + d_y}$ where $\chi = +1$ if $\lambda_2$ is odd and $\chi = -1$ if $\lambda_2$ is even. Switching $M$ by $\mathrm{diag}((-1)^{d_x})$ gives a Seidel matrix $T$ satisfying $T^2 - lT = (n - 2 - \chi)I + \chi J$. Thus $T$ commutes with $J$, so $T = J - I - 2A$ where $A$ is regular of some degree $d$ and satisfies
  $$A^2 + (s+1)A = tI + (d - t)J, \qquad s = \frac{l}{2}, \qquad t = \frac{2\lambda_2 - 1 - \chi}{4} = \begin{cases} \lambda_2/2 & (\lambda_2\text{ even}), \\ (\lambda_2 - 1)/2 & (\lambda_2\text{ odd}), \end{cases}$$
  matching the definitions of $s$ and $t$ used in `src/verify_part_a.py`. Hence $A$ is either empty ($t = 0$, i.e., $\lambda_2 \in \{0,1\}$), complete ($t = -s$, impossible for $s > 0$), or an $\mathrm{SRG}(n-1, d, d - t - s - 1, d - t)$ whose restricted eigenvalues are the roots of $\theta^2 + (s+1)\theta - t = 0$. If the discriminant $(s+1)^2 + 4t$ is not a perfect square, the two restricted multiplicities are equal, and $\mathrm{tr}(A) = 0$ forces $d = (n-2)(s+1)/2 \ge n - 2$ for $s \ge 1$, so $A$ would be complete (excluded above; this is the case $s = 1$) or would have degree larger than $n - 2$, impossible. Testing integrality of the SRG multiplicities across all 224 admissible even-$n$ non-$(n-3,1)$ parameter sets with $n \le 2000$ (`src/verify_part_a.py`, re-verified by `second-check/second-part/tn_reduction.py`) eliminates **223 of 224**. The sole surviving parameter set is $n = 344$, $(\lambda_1, \lambda_2) = (181, 161)$ ($l = 20, u = 56, s = 10, t = 80$, discriminant $441 = 21^2$), where the degree equation has the two roots $d = 180$ and $d = 152$ and only $d = 180$ gives integral multiplicities, requiring an **$\mathrm{SRG}(343, 180, 89, 100)$** (restricted eigenvalues $5$ and $-16$ with multiplicities $252$ and $90$) on every star clique.
- **Odd $n$:** The smallest admissible odd-$n$ non-$(n-3,1)$ parameter set is $n = 27$ ($v = 351, k = 50, \lambda = 25, \mu = 4$), $(\lambda_1, \lambda_2) = (15, 10)$ ($l = 5, u = 15$), which remains open.

---

### 3.2 Lattice Graphs $L_2(n) = \mathrm{SRG}(n^2, 2(n-1), n-2, 2)$ ($n \ge 3$)

**Theorem A.3 (Non-existence on $L_2(n)$).** *For every $n \ge 3$ and every $(\lambda_1, \lambda_2)$, $L_2(n)$ admits no 4-class association scheme double cover.*

*Proof (Corollary 2 of `arXiv:2610.05420`).* For any non-adjacent vertices $(i,j)$ and $(i',j')$ ($i \neq i'$, $j \neq j'$), their two common neighbors are $(i,j')$ and $(i',j)$, so $(S^2)_{(i,j),(i',j')} = 0$ forces every 4-cycle (rectangle) in $L_2(n)$ to have edge-sign product $-1$. Any $3 \times 3$ subgrid contains $\binom{3}{2}\binom{3}{2} = 9$ rectangles, and every edge of the $3 \times 3$ subgrid lies in exactly $2$ rectangles. Multiplying the 9 rectangle equations yields $+1 = (-1)^9 = -1$, a contradiction. $\square$

*Computational verification (`src/verify_part_a.py`):* Direct $\mathbb{F}_2$ parity inconsistency verified for all admissible $(n, \lambda_1, \lambda_2)$ with $n \in \{4, 6, 7, 8, 10, 12, 14\}$. Note that even when $n \equiv 2 \pmod 4$ (so each row/column $K_n$ supports a symmetric conference matrix), the rectangle parity obstruction holds unconditionally.

---

### 3.3 Complement of Lattice Graphs $\overline{L_2(n)} = \mathrm{SRG}(n^2, (n-1)^2, (n-2)^2, (n-1)(n-2))$ ($n \ge 3$)

#### The Case $\lambda_1 = \lambda_2$: Row-Block Twisted Conference Signing

For $\lambda_1 = \lambda_2$, we need $\lambda = (n-2)^2$ even, i.e., **$n \ge 4$ even** (in which case $\mu = (n-1)(n-2)$ and $v = n^2$ are both even).

**Theorem A.4 (Row-block twisted conference signing on $\overline{L_2(n)}$).** *Let $n \ge 4$ be even, and let $C_1, C_2, C_2'$ be conference matrices of order $n$ (zero diagonal, off-diagonal entries $\pm 1$, $C C^T = (n-1)I_n$) sharing the same symmetry sign $\varepsilon \in \{+1, -1\}$ ($C^T = \varepsilon C$). Define the $n^2 \times n^2$ block matrix $S = S(C_1, C_2, C_2') = (B_{ij})_{0 \le i,j < n}$ by*
$$B_{ii} = 0, \qquad B_{0j} = (C_1)_{0j} C_2, \qquad B_{j0} = (C_1)_{j0} C_2, \qquad B_{ij} = (C_1)_{ij} C_2' \quad (1 \le i, j < n).$$
*Then $S$ is symmetric, has support equal to the adjacency matrix of $\overline{L_2(n)}$, and satisfies $S^2 = (n-1)^2 I_{n^2}$ — hence yields a 4-class double cover of $\overline{L_2(n)}$ with $\lambda_1 = \lambda_2 = (n-2)^2/2$.*

*Proof.*
- **Symmetry:** $B_{ij}^T = (C_1)_{ij} (C_2^*)^T = (\varepsilon (C_1)_{ji})(\varepsilon C_2^*) = (C_1)_{ji} C_2^* = B_{ji}$ (since $\varepsilon^2 = 1$).
- **Support:** $(B_{ij})_{ab} \neq 0 \iff i \neq j$ and $a \neq b$, which is exact adjacency in $K_n \times K_n \cong \overline{L_2(n)}$.
- **Orthogonality ($S^2 = (n-1)^2 I_{n^2}$):** Note that $C_2^2 = \varepsilon C_2 C_2^T = \varepsilon (n-1) I_n$ and $(C_2')^2 = \varepsilon (n-1) I_n$. Compute block $(i, j)$ of $S^2$:
  - $(0,0)$: $\sum_{r=1}^{n-1} (C_1)_{0r}(C_1)_{r0} C_2^2 = \varepsilon(n-1) \cdot \varepsilon(n-1) I_n = (n-1)^2 I_n$.
  - $(0,j)$ ($j \ge 1$): $\sum_{r \notin \{0,j\}} (C_1)_{0r}(C_1)_{rj} C_2 C_2' = (C_1^2)_{0j} C_2 C_2' = 0 \cdot C_2 C_2' = 0$. (Symmetrically $(j,0)$ is $0$.)
  - $(i,i)$ ($i \ge 1$): $(C_1)_{i0}(C_1)_{0i} C_2^2 + \sum_{r \notin \{0,i\}} (C_1)_{ir}(C_1)_{ri} (C_2')^2 = \varepsilon \cdot \varepsilon(n-1) I_n + \varepsilon(n-2) \cdot \varepsilon(n-1) I_n = (n-1)^2 I_n$.
  - $(i,j)$ ($1 \le i \neq j$): $(C_1)_{i0}(C_1)_{0j} C_2^2 + \sum_{r \notin \{0,i,j\}} (C_1)_{ir}(C_1)_{rj} (C_2')^2 = (C_1)_{i0}(C_1)_{0j} \varepsilon(n-1)I_n + ((C_1^2)_{ij} - (C_1)_{i0}(C_1)_{0j})\varepsilon(n-1)I_n = (C_1^2)_{ij} \varepsilon(n-1)I_n = 0$! $\square$

**Consequences and computational checks (`src/verify_part_a.py`, `certs/comp_l2_6_ten_covers.json`):**
1. **Untwisted case $C_2' = C_2$ ($S = C_1 \otimes C_2$):** For symmetric conference matrices ($n \equiv 2 \pmod 4$), this construction is already in A. D. Sankey (*Israel J. Math.* 95 (1996), §4.1–4.2), who explicitly constructs $\omega = (I + C_6) \otimes (I + C_6)$ on $L_2(6)$ with $A_2^\omega = C_6 \otimes C_6$ satisfying $(A_2^\omega)^2 = 25 A_0$ and proves that every non-trivial full-support regular $\pm 1$ weight on $L_2(n)$ is a tensor product $\omega_1 \otimes \omega_2$ (with conference two-graphs for $n \equiv 2 \pmod 4$, covering both `[36,25,16,20]` and `[100,81,64,72]`). More generally, $C_1 \otimes C_2$ is a direct application of Hong, Lai & Liu (2021, `arXiv:2001.00730`, Cor. 3.5) and the classical Kronecker product of weighing matrices (also noted in Ramezani 2019, `arXiv:1909.06817`, §3), which additionally handles the skew conference orders $n \equiv 0 \pmod 4$ (outside Sankey 1996's $\pm 1$ framework, including `[64,49,36,42]`). Checked in exact integers for $n \in \{4, 6, 8, 10, 12, 14\}$.
2. **$n = 4$ (relation to `arXiv:2610.05420`):** The paper notes for `[16, 9, 4, 6]` that brute-force search over the 14-dimensional parity space gave 3 non-isomorphic covers, only one of which is Schurian ("from a transitive action of an order 1152 group which is small group number 157478 in magma's database. It is not clear if this example generalizes."). Our computation confirms that $C_4 \otimes C_4$ has a vertex-transitive automorphism group of order 1152 (consistent with being that Schurian example; the second check additionally verified via `labelg` that $C_4 \otimes C_4$ is isomorphic to the double cover on the 32 nonzero singular vectors of the hyperbolic quadric $Q^+(3,3)$ over $\mathbb{F}_3$, with group $GO^+(4,3)$ of order $1152$, whose next member in the $\mathbb{F}_3$ quadric family, $Q(4,3)$, is the `(12,6)` cover in Section 4.1), and taking $C_2' = D C_4 D$ in $S(C_4, C_4, C_2')$ generates **all 3** non-isomorphic covers (`|Aut| = 1152, 72, 48`). Thus Kronecker form $C_1 \otimes C_2$ is **not necessary** for a cover of $\overline{L_2(n)}$ (the two non-Schurian covers vanish on $L_2(4)$ edges, placing them outside Sankey 1996 §4.2's full-support theorem, and fail the Kronecker block-ratio invariant).
3. **$n = 6$ (ten non-isomorphic covers):** There are 192 symmetric conference matrices of order 6 (up to overall sign), splitting into 10 orbits under the monomial automorphism group $\mathrm{Aut}_{\text{mon}}(C_6)$ of order 120. Evaluating $S(C_6, C_6, C_6')$ on one representative $C_6'$ per orbit yields **10 pairwise non-isomorphic 4-class double covers of $\overline{L_2(6)}$** (verified in exact integers and classified by `dreadnaut`; `certs/comp_l2_6_ten_covers.json`):
   $$|\mathrm{Aut}(\hat{\Gamma})| \in \{28{,}800\text{ (1 orb)},\; 800\text{ (3)},\; 480\text{ (2)},\; 240\text{ (2)},\; 160\text{ (4)},\; 160\text{ (4)},\; 120\text{ (2)},\; 80\text{ (4)},\; 80\text{ (6)},\; 40\text{ (6)}\}.$$
   These 10 covers are **not claimed to be all** 4-class double covers of $\overline{L_2(6)}$. The two pairs of identical group orders $160$ and $80$ were verified pairwise non-isomorphic via `dreadnaut` canonical labellings, and the second check confirmed via `labelg` that all 10 schemes remain pairwise non-isomorphic when $S$ and $-S$ are identified (i.e., even when $R_1$ and $R_3$ are allowed to swap).
4. **Open question:** Does $\overline{L_2(n)}$ admit a $\lambda_1 = \lambda_2$ cover when no conference matrix of order $n$ exists? The smallest test case is $n = 22$ ($v = 484$, since $21 = 3 \cdot 7$ is not a sum of two squares, so no conference matrix of order 22 exists).

#### The Case $\lambda_1 > \lambda_2$ on $\overline{L_2(n)}$

For $\overline{L_2(n)}$, the nontrivial SRG eigenvalues are $r = 1$ (multiplicity $f = (n-1)^2$) and $s = -(n-1)$ (multiplicity $g = 2(n-1)$). Putting $l = \lambda_1 - \lambda_2 > 0$ and $u = \sqrt{l^2 + 4(n-1)^2}$:
- From $L_1^*$ in §6 of `arXiv:2610.05420`, the $Q$-polynomial vanishing condition $q^4_{11} = 0$ holds if and only if $(u-l)^2 + 4s = 0$, i.e., $b := (u-l)/2 = \sqrt{n-1}$ (so $n = b^2 + 1$). Since $u^2 - l^2 = 4(n-1)^2 = 4b^4$, this forces $u + l = 2b^3$, hence $u = bn$, $l = b(n-2)$, and $m_1 = \frac{u-l}{2u} n^2 = n$.
- **Theorem A.5 (Routine absolute-bound exclusion of $Q$-polynomial covers of $\overline{L_2(n)}$ for $n \ge 5$).** *In any putative 4-class double cover of $\overline{L_2(n)}$ with $m_1 = n$, the Schur-product absolute bound $\mathrm{rank}(E_1 \circ E_1) \le \binom{m_1 + 1}{2}$ fails for all $n \ge 5$.*
  *Proof.* Because $E_1$ is supported on the antisymmetric eigenspace of the double cover, $E_1 \circ E_1$ lies in $\mathrm{span}(E_0, E_2, E_4)$. From $L_1^*$ in §6 of `arXiv:2610.05420`, the Krein parameter $q^2_{11}$ has factor $(u-l)^2 + 4r = 4b^2 + 4 = 4n > 0$ (and $q^0_{11} > 0$), so both $E_0$ (rank $1$) and $E_2$ (rank $f = (n-1)^2$) appear with strictly positive coefficients in $E_1 \circ E_1$. Thus $\mathrm{rank}(E_1 \circ E_1) \ge 1 + f = (n-1)^2 + 1$, whereas $\binom{m_1 + 1}{2} = \frac{n(n+1)}{2}$. For all $n \ge 5$,
  $$(n-1)^2 + 1 - \frac{n(n+1)}{2} = \frac{n^2 - 5n + 4}{2} = \frac{(n-1)(n-4)}{2} > 0,$$
  violating the absolute bound. $\square$
- *(Note: This is a routine application of the standard absolute bound. Integrality of $\lambda_1 = (\lambda + l)/2$ further requires $b$ to be odd, so the admissible $Q$-polynomial orders are $n = b^2 + 1 \in \{10, 26, 50, \dots\}$. The only case with $v \le 100$ is $n = 10$, $(\lambda_1, \lambda_2) = (44, 20)$ on `[100,81,64,72]`, which is already absent from Table 2 of `arXiv:2610.05420`. For non-$Q$-polynomial $(\lambda_1, \lambda_2)$ with $m_1 > n$, the absolute bound does not rule out all parameter sets; e.g., $n = 11$ or $n = 13$ have larger admissible $m_1$ values that remain open.)*

---

### 3.4 Complement of Triangular Graphs $\overline{T(n)} = \mathrm{SRG}\!\left(\binom{n}{2},\, \binom{n-2}{2},\, \binom{n-4}{2},\, \binom{n-3}{2}\right)$ ($n \ge 5$)

**Theorem A.6 (Routine necessary conditions for $\lambda_1 = \lambda_2$ on $\overline{T(n)}$).** *Let $n \ge 5$. If $\overline{T(n)}$ admits a 4-class double cover with $\lambda_1 = \lambda_2$, then:*
1. *$n \equiv 4 \pmod 8$; and*
2. *$k = \binom{n-2}{2}$ is a sum of two integer squares (equivalently, every prime $p \equiv 3 \pmod 4$ divides $\binom{n-2}{2}$ to an even power).*

*Proof.*
1. Check $n \pmod 8$:
   - If $n \equiv 1, 2 \pmod 4$, then $\mu = \binom{n-3}{2}$ is odd (impossible).
   - If $n \equiv 3 \pmod 4$, then $v = \binom{n}{2}$ is odd (impossible for $S^2 = kI$).
   - If $n \equiv 0 \pmod 8$, then $k = \binom{n-2}{2} = \frac{(n-2)(n-3)}{2}$ is odd and $\lambda = \binom{n-4}{2} = \frac{(n-4)(n-5)}{2} \equiv 2 \pmod 4$, which is excluded by Corollary 7 of `arXiv:2610.05420`.
   - Thus $n \equiv 4 \pmod 8$ is forced.
2. When $n \equiv 4 \pmod 8$, $v = \binom{n}{2} \equiv 2 \pmod 4$. A symmetric signing $S$ with $S^2 = kI_v$ is a weighing matrix $W(v, k)$ of order $v \equiv 2 \pmod 4$. By Proposition 6 of A. V. Geramita and J. Seberry Wallis (*"Orthogonal designs III: Weighing matrices"*, Utilitas Math. 6 (1974), 209–236, p. 213: *"A $W(n,k)$ can only exist for $n \equiv 2 \pmod 4$ where $k$ is the sum of two integer squares"*), $k = \binom{n-2}{2}$ must be a sum of two squares. $\square$

*Computational check (`src/verify_part_a.py`):* For $n \equiv 4 \pmod 8$, $n \le 100$:
- **Ruled out** by Theorem A.6(2): $n = 36$ ($k = 561 = 3 \cdot 11 \cdot 17$), $n = 44$ ($k = 861 = 3 \cdot 7 \cdot 41$), $n = 60$ ($k = 1653 = 3 \cdot 19 \cdot 29$), $n = 68$ ($k = 2145 = 3 \cdot 5 \cdot 11 \cdot 13$).
- **Surviving** for $n \le 100$: $n = 12$ ($k = 45 = 3^2 \cdot 5$), $n = 20$ ($k = 153 = 3^2 \cdot 17$), $n = 28$ ($k = 325 = 5^2 \cdot 13$), $n = 52$ ($k = 1225 = 35^2$), $n = 76$ ($k = 2701 = 37 \cdot 73$), $n = 84$ ($k = 3321 = 3^4 \cdot 41$), $n = 92$ ($k = 4005 = 3^2 \cdot 5 \cdot 89$), $n = 100$ ($k = 4753 = 7^2 \cdot 97$). Note that $n = 12$ ($\overline{T(12)}$, Table 1 `[66,45,28,36]`) survives and remains open.

For **$\lambda_1 > \lambda_2$ on $\overline{T(n)}$**: $\mu = \binom{n-3}{2}$ is even iff $n \equiv 0, 3 \pmod 4$. At $n = 7$, `(3,0)` fails Theorem 2 (`Table 2` row 3, re-checked); at $n = 11$, `(15,6)` exists (from $C_2 \times M_{11}$, Table 2 row 14); at $n = 12$, `(20,8)` exists ($Q$-polynomial, Table 2 row 22).

---

## 4. Part B: Settled Rows, Spence Catalog Screening, and Remaining Open Rows

### 4.1 The Six Constructed Positive Covers

Every cover below was constructed via symmetry-restricted SAT (fixing a subgroup $H \le \mathrm{Aut}(\Gamma)$ and either $H$-invariance or $(H,\chi)$-anti-invariance for a quadratic character $\chi : H \to \{\pm 1\}$) and then verified from scratch in exact integer arithmetic by `src/verify_positive_covers.py` (checking exact SRG parameters of $|S|$, symmetry $S = S^T$, exact $S^2 = kI + (\lambda_1 - \lambda_2)S$, and full closure of all 25 products $A_i A_j$ of the 5-relation Bose–Mesner algebra of the $2v$-vertex double cover $\hat{\Gamma}$). Automorphism group orders, vertex orbits, and point-stabilizer orbit counts (rank) were computed by the external tool `nauty`/`dreadnaut`, and confirmed together with graph identifications in the second check (`second-check/README.md`).

1. **Table 1 `[36, 20, 10, 12]` (`3900 feasible`) $\implies$ `+` (`certs/cover_36_20_10_12_5_5.json`):**
   - **Base SRG:** $\overline{NO^-(6,2)}$, defined on the 36 non-isotropic points $x \in \mathbb{F}_2^6$ with $q^-(x) = 1$ (where $q^-(x) = x_0 x_1 + x_2 x_3 + x_4^2 + x_4 x_5 + x_5^2$), adjacent iff $B(x,y) = 1$ (non-orthogonal). Verified rank-3 $\mathrm{SRG}(36, 20, 10, 12)$.
   - **Signing:** Exact $S^2 = 20 I_{36}$ ($\lambda_1 = \lambda_2 = 5$).
   - **Symmetry:** $|\mathrm{Aut}(\hat{\Gamma})| = 24$, 4 vertex orbits on 72 vertices (non-Schurian).
   - **Catalog screening:** We directly screened all 32,548 graphs in Spence's catalog `36-15-6-6.bz2` (taking complements) over $\mathbb{F}_2$ and confirmed the paper's exact count of **3,900 parity-consistent graphs** ($\dim \in [45, 157]$, with $\overline{NO^-(6,2)}$ the unique graph achieving the maximum dimension $157$).

2. **Table 1 `[56, 45, 36, 36]` (unique $\overline{\text{Gewirtz}}$) $\implies$ `+` (`certs/cover_56_45_36_36_18_18.json`):**
   - **Base SRG:** Complement of the unique Gewirtz graph $\mathrm{SRG}(56, 10, 0, 2)$, constructed explicitly via one of the three $L_3(4)$-orbits of 56 hyperovals in $\mathrm{PG}(2,4)$.
   - **Signing:** Exact $S^2 = 45 I_{56}$ ($\lambda_1 = \lambda_2 = 18$).
   - **Symmetry & prior work:** $|\mathrm{Aut}(\hat{\Gamma})| = 40{,}320$, **1 orbit** on 112 vertices, point-stabilizer $A_6$ of order $360$ with **5 orbits** $\implies$ **rank-5 Schurian 4-class association scheme**; the automorphism group is the non-split central extension **$2.L_3(4)$**. As identified in the second check, Sankey (1996, §3.3) states the existence of this rank-2 regular weight from $2.L_3(4)$ (for $A \cong A_6$ meeting class $4B$ or $4C$) without giving its support or parameters.

3. **Table 2 `[40, 27, 18, 18]` `[12, 6, 6, 12]` (`all feasible`) $\implies$ `+` (`certs/cover_40_27_18_18_12_6.json`):**
   - **Base SRG:** $\overline{Q(4,3)}$, the complement of the collinearity graph of the generalized quadrangle $Q(4,3)$ (40 isotropic 1-spaces of the parabolic quadric in $\mathbb{F}_3^5$, identified as Spence `40-12-2-4` #5 via `dreadnaut`; the signing was transported onto the explicit algebraic labeling in `src/srg_families.py`).
   - **Signing:** Exact $S^2 = 27 I_{40} + 6 S$ ($\lambda_1 = 12, \lambda_2 = 6$).
   - **Symmetry & prior work:** $|\mathrm{Aut}(\hat{\Gamma})| = 103{,}680 = 2|\mathrm{Aut}(Q(4,3))|$ ($GO(5,3)$), **1 orbit** on 80 vertices, point-stabilizer order $1{,}296$ with **5 orbits** $\implies$ **rank-5 Schurian**. As identified in the second check, this is the $q = 3$ case of Sankey (1996, §3.2, $S_4(q)$ regular weights) and is isomorphic (checked via `labelg`) to the double cover on the 80 nonzero singular vectors of the parabolic quadric over $\mathbb{F}_3$ with $\hat{\Gamma}$ given by $B(x,y) = -1$.
   - **Catalog screening:** Confirmed all 28/28 complements of Spence `40-12-2-4` are parity-consistent ($\dim \in [166, 242]$).

4. **Table 2 `[45, 32, 22, 24]` `[13, 9, 4, 12]` (`77 feasible`) $\implies$ `+` (`certs/cover_45_32_22_24_13_9.json`):**
   - **Base SRG:** $\overline{H(3,4)} = \overline{GQ(4,2)}$, the complement of the collinearity graph of the Hermitian generalized quadrangle $H(3,4)$ (45 isotropic 1-spaces of $\sum x_i^3 = 0$ in $\mathbb{F}_4^4$, identified as Spence `45-12-3-3` #4 via `dreadnaut`; transported onto the explicit algebraic labeling in `src/srg_families.py`).
   - **Signing:** Exact $S^2 = 32 I_{45} + 4 S$ ($\lambda_1 = 13, \lambda_2 = 9$).
   - **Symmetry:** $|\mathrm{Aut}(\hat{\Gamma})| = 432$, 4 vertex orbits on 90 vertices (non-Schurian).
   - **Catalog screening:** Confirmed exactly **77 of 78** complements of Spence `45-12-3-3` are parity-consistent ($\dim \in [216, 276]$).

5. **Table 2 `[56, 45, 36, 36]` `[20, 16, 4, 14]` (`Gerwitz, feasible`) $\implies$ `+` (`certs/cover_56_45_36_36_20_16.json`):**
   - **Base SRG:** $\overline{\text{Gewirtz}}$ (unique, rank-3).
   - **Signing:** Exact $S^2 = 45 I_{56} + 4 S$ ($\lambda_1 = 20, \lambda_2 = 16$).
   - **Symmetry & prior work:** $|\mathrm{Aut}(\hat{\Gamma})| = 161{,}280$, **1 orbit** on 112 vertices, point-stabilizer order $1{,}440$ with **5 orbits** $\implies$ **rank-5 Schurian**. The automorphism group is a central extension $2.(L_3(4).2^2)$ of $\mathrm{Aut}(\text{Gewirtz}) = L_3(4).2^2$ by the antipodal map, containing $2.L_3(4)$ transitively. As identified in the second check, this signing is explicitly the real part $A_2^\omega$ of the rank-3 regular weight in Sankey (1996, §3.3).

6. **Table 2 `[64, 27, 10, 12]` `[8, 2, 6, 12]` (paper note: none; realized on rank-3 $VO^-(6,2)$) $\implies$ `+` (`certs/cover_64_27_10_12_8_2.json`):**
   - **Base SRG:** $VO^-(6,2)$ (rank-3 affine orthogonal graph on $\mathbb{F}_2^6$, adjacent iff $q^-(x+y) = 0$, $x \neq y$).
   - **Signing:** Exact $S^2 = 27 I_{64} + 6 S$ ($\lambda_1 = 8, \lambda_2 = 2$).
   - **Symmetry & group structure:** $|\mathrm{Aut}(\hat{\Gamma})| = 165{,}888$, **1 orbit** on 128 vertices, point-stabilizer order $1{,}296$ with **5 orbits** $\implies$ **rank-5 Schurian**. As found in the second check (`second-check/second-part/vo_translation.py`), all 64 translations of $\mathbb{F}_2^6$ lift to a regular extraspecial group $2^{1+6}_-$ of order $128$, so $\hat{\Gamma}$ is a Cayley graph on $2^{1+6}_-$ with 27 involutions over the singular vectors (only an index-40 subgroup of $\mathrm{Aut}(VO^-(6,2))$ lifts).

### 4.2 Remaining Open Classified Rows and Why They Remain Open

All 3 classified `?` rows of Table 2 are now settled. Exactly **4 classified `?` rows remain open**, all in Table 1:

| Table 1 Row | Classified Graphs | $\mathbb{F}_2$ Parity Screening | Obstacles & What Was Tried |
|---|---|---|---|
| `[36, 21, 12, 12]` | 180 complements of Spence `36-14-4-6` | 180/180 consistent ($\dim \ge 72$) | Unstructured SAT and $H$-invariant / $(H,\chi)$-anti-invariant SAT on top-symmetry graphs found no solution. A negative proof requires ruling out all 180 graphs across $\ge 72$-dim parity spaces. |
| `[64, 45, 32, 30]` | 167 complements of Spence `64-18-2-6` | 167/167 consistent ($\dim \in [614, 742]$) | Very dense ($k=45$); $H$-invariant SAT on top-symmetry members found no solution. Full search over all 167 graphs ($\dim \ge 614$) is far out of reach. |
| `[66, 45, 28, 36]` | Unique $\overline{T(12)}$ (rank-3) | Consistent ($\dim = 882$) | Survives Theorem A.6 ($45 = 6^2+3^2$). $H$-invariant and $(H,\chi)$-anti-invariant SAT under subgroups of $S_{12}$ found no solution; full 882-dim space is far beyond brute force, and local clique restrictions have order $10$ (where conference matrices exist, so no Lemma A.1 obstruction applies). |
| `[100, 77, 60, 56]` | Unique $\overline{\text{Higman-Sims}}$ (rank-3) | Consistent ($\dim = 2136$) | Extremely dense ($k=77$, $3850$ edges); $H$-invariant SAT under subgroups of $\mathrm{HS}:2$ found no solution; full search is far out of reach. |

---

## 5. Part C: Literature Review and Prior-Work Accounting

We searched the literature on regular weights of coherent configurations / strongly regular graphs (as identified during the second check), signed graphs with two distinct eigenvalues, Seidel matrices with three distinct eigenvalues, weighing matrices and Kronecker products of conference matrices, and works citing `arXiv:2610.05420`.

### 5.1 Sources Searched and Exact Quotes

1. **A. D. Sankey (1996, 1997, 2010, 2015, 2018, 2021)** — regular weights on strongly regular graphs and coherent configurations (identified in the second check, `second-check/README.md`):
   - **A. D. Sankey (1996)**, *Regular weights of full rank on strongly regular graphs*, Israel J. Math. 95 (1996), 1–23:
     - **§3.2 ("Regular weights associated with $S_4(q)$"):** For $G = PSp_4(q)$ acting on the totally isotropic lines of $W(q)$ (the collinearity graph of $Q(4,q)$), the matrix $A_2^\omega$ on disjoint lines (the complement of the $Q(4,q)$ graph) satisfies $(A_2^\omega)^2 = q^3 A_0 \pm q(q-1) A_2^\omega$ (*"`+` if $q \equiv 1 \pmod 4$ and `−` if $q \equiv 3 \pmod 4$"*). For $q = 3$, $(A_2^\omega)^2 = 27I - 6 A_2^\omega$, so $-A_2^\omega$ is the `(12,6)` signing of $\overline{Q(4,3)}$ (`[40,27,18,18]`), which is also the double cover on the 80 nonzero singular vectors of the parabolic quadric over $\mathbb{F}_3$ (group $GO(5,3)$ of order $103{,}680$).
     - **§3.3 ("Regular weights associated with $2.L_3(4)$"):** For $A \cong A_6$ meeting class $4A$, the weight has rank 3 with *"$A_1^\omega$ has entries $0, \pm i$ and $A_2^\omega$ has entries $0, \pm 1$"* and $(A_2^\omega)^2 = 45 A_0 + 4 A_2^\omega$, which is explicitly our `(20,16)` cover of $\overline{\text{Gewirtz}}$ (`[56,45,36,36]`). For the `(18,18)` cover, §3.3 states: *"(It has rank 2 if $A$ meets $4B$ or $4C$.) It follows that there are regular weights of rank 2 and rank 3 on $\Gamma$."* No support or parameters are given for this rank-2 weight; our cover with group $2.L_3(4)$ of rank 5 on 112 points is that weight.
     - **§4.1 and §4.2:** §4.1 constructs $\omega = (I + C) \otimes (I + C)$ on $L_2(6)$ with $C$ a conference matrix of order 6, whose part $A_2^\omega = C \otimes C$ on $\overline{L_2(6)}$ satisfies *"$(A_2^\omega)^2 = 25 A_0$"* (first-part row `[36,25,16,20]`). §4.2 proves that every non-trivial full-support regular weight with values $\{+1,-1\}$ on $L_2(n)$ is a tensor product $\omega_1 \otimes \omega_2$ with $\delta\omega_1, \delta\omega_2$ regular two-graphs of the same parameters (case (i): conference two-graphs for $n \equiv 2 \pmod 4$, covering `[100,81,64,72]` as well; the skew conference cases $n = 4, 8$ lie outside this $\pm 1$ framework).
   - **A. D. Sankey (1997)**, *Regular weights and the Johnson scheme*, Israel J. Math. 97 (1997), 11–28: notes that monomial representations of $A_n$ give *"many rank 2 regular weights on triangular graphs"* (the rank-2 weight supported on $T(n)$ is the $(n-3,1)$ signing).
   - **A. D. Sankey (2018)**, *On $t$-fold covers of coherent configurations*, Ars Math. Contemp. 14 (2018), 397–413 (relates regular weights directly to covering configurations, corresponding to 4-class double covers). Also searched by keyword in the second check: Sankey, *Type-II matrices in weighted Bose–Mesner algebras of ranks 2 and 3*, J. Algebraic Combin. 32 (2010); *Weighted association schemes, fusions, and minimal coherent closures*, J. Algebraic Combin. 41 (2015), 785–815; *On strongly regular designs admitting fusion to strongly regular decomposition*, J. Combin. Des. 29 (2021); and the unpublished manuscript *Quotients of coherent configurations*.

2. **Greaves, Koolen, Munemasa & Szöllősi (2016)**, *Equiangular lines in Euclidean spaces*, J. Combin. Theory Ser. A 138 (2016), 208–235, `https://arxiv.org/abs/1403.2155` (TeX source inspected directly):
   - **Theorem 5.9 (verbatim):** *"There exists a Seidel matrix of order $n\geq 3$ with exactly three distinct eigenvalues if and only if $n\neq 4$ and $n$ is not a prime $p\equiv 3\ (\mathrm{mod}\ 4)$."*
   - **Relation to Lemma A.1:** Any counterexample $M$ of order $m \equiv 3 \pmod 4$ switches to $T$ with $T^2 = (m-2)I + J$, which has three distinct eigenvalues $\pm\sqrt{2m-2}$ (simple) and $\pm\sqrt{m-2}$. Thus Theorem 5.9 already excludes every prime $m \equiv 3 \pmod 4$, including $m = 7$ ($T(8)$) and $m = 11$ ($T(12)$). Combined with Greaves (2018), *Equiangular line systems and switching classes containing regular graphs*, Linear Algebra Appl. 536 (2018), 31–51 (as summarized in Belardo et al. `arXiv:1907.04349`, p. 21: *"if the Seidel matrix $S$ of a graph $\Gamma$ has three distinct eigenvalues of which at least one is simple, then the switching class of $\Gamma$ contains a strongly regular graph"*), the general $m = 4t+3$ statement follows routinely from SRG feasibility. Lemma A.1 is therefore presented as an elementary lemma close to known results.

3. **Hong, Lai & Liu (2021)**, *Induced subgraphs of product graphs and a generalization of Huang's theorem*, J. Graph Theory 98 (2021), 285–308, `https://arxiv.org/abs/2001.00730` (TeX source inspected directly):
   - **Corollary 3.5 (`\label{cor-kron-eig}`, verbatim):** *"For $i=1,2$, let $\Gamma_i=(G_i,\sigma_i)$ be a connected signed graph with exactly two distinct eigenvalues $\pm\theta_i$, respectively. If at least one of $G_1$ and $G_2$ is non-bipartite, then $\Gamma_1\times \Gamma_2$ is a connected signed graph with exactly two distinct eigenvalues $\pm\theta_1\theta_2$."*
   - **Relation to $\overline{L_2(n)}$:** Together with Sankey (1996, §4.1–4.2) for symmetric conference matrices ($n \equiv 2 \pmod 4$) and the classical fact that the Kronecker product of weighing matrices is a weighing matrix (also noted verbatim in Ramezani 2019, `arXiv:1909.06817`, §3: *"Moreover it is well-known that the Kronecker product of two weighing matrices of orders $m, n$, and weights $\alpha, \beta$, respectively, yields an orthogonal matrix of order $mn$, with weight $\alpha\beta$"*), $C \otimes C$ is a direct application of known product constructions to the $\overline{L_2(n)}$ rows.

4. **Ramezani (2015, 2018, 2019):**
   - F. Ramezani, *On the signed graphs with two distinct eigenvalues*, `https://arxiv.org/abs/1511.03511` (TeX inspected): bipartite and Kronecker/weighing-matrix constructions.
   - F. Ramezani, *Some regular signed graphs with only two distinct eigenvalues*, Linear Multilinear Algebra 70 (2022), 517–530 (online 2020), `https://arxiv.org/abs/1909.06817` (TeX inspected). Also listed, by title only: F. Ramezani, *Constructing signed strongly regular graphs via star complement technique*, Math. Sci. 12(3) (2018), 157–161. From the first of these:
     - **Proposition 3.1 (verbatim):** *"Let $\Sigma$ be the all positive signed graph on the complete graph $K_n$, that is $K_n^+$. Then $\Lambda(K_n^+)$ is a signed graph with the following spectrum. $[(2-n)^{n-1}, 2^{\binom{n}{2}-n+1}]$. Moreover the spectrum of the signed graph $-\Lambda(K_n^+)$ is $[(n-2)^{n-1}, (-2)^{\binom{n}{2}-n+1}]$."*
     - **Relation to $T(n)$:** $-\Lambda(K_n^+)$ is precisely the $(n-3, 1)$ signing on $T(n)$ (and the ordered-pairs cover of `arXiv:2610.05420` §2.4).

5. **Wissing & van Dam (2022)**, *Unit gain graphs with two distinct eigenvalues and systems of lines in complex space*, Discrete Math. 345 (2022), 112827, `https://arxiv.org/abs/2105.09149` (TeX inspected):
   - Notes (p. 9) that Ramezani's construction *"is actually a member of an infinite family of signed graphs with two distinct eigenvalues on the triangular graphs $\Delta(m)$."* Does not treat symmetric-spectrum ($\pm\sqrt{k}$) signings of $T(n)$ or prove uniqueness of the $(n-3,1)$ signing.

6. **Kharaghani, Pender & Suda (2022)**, *Quasi-balanced weighing matrices, signed strongly regular graphs and association schemes*, Finite Fields Appl. 83 (2022), 102065, `https://arxiv.org/abs/2202.01369` (PDF read again by us on 2026-11-30):
   - This is earlier work on the case $\lambda_1 = \lambda_2$ without the symmetry condition. It studies signings $W$ of the adjacency matrix of a strongly regular graph with $WW^{\top} = kI$ (over $\{\pm 1\}$ or over roots of unity; $W$ need not be symmetric), and its Theorem 4.1 shows that such a $W$ gives an association scheme with 7 classes on $4v$ points. Its Table 1 treats the strongly regular graphs on at most 29 vertices: signings over $\{\pm 1\}$ exist for the parameters 16-5-0-2 (unique), 16-9-4-6 and 28-12-6-4, do not exist for 15-8-4-4, 16-6-2-2 and 16-10-6-6, and are left undecided for 27-16-10-8 and 28-15-6-10. A symmetric $W$ is exactly a signing in the sense of `arXiv:2610.05420` with $\lambda_1 = \lambda_2$. `arXiv:2610.05420` does not cite this paper. None of the rows treated here is decided in it: its positive answer for 28-12-6-4 is the non-symmetric matrix of its Figure 5, and its graphs have at most 29 vertices.
   - Table 1 (SRGs up to 29 vertices) / Figure 5 constructs a **non-symmetric** weighing matrix $W(28,12)$ whose support is $T(8)$ ($WW^T = 12I$, $W \neq W^T$). Symmetry is used in Lemma A.1 (without symmetry, a skew conference core of order 7 satisfies $MM^T = 7I - J$, so the local $K_7$ obstruction does not apply; this observation notes only that our obstruction requires symmetry, and does not by itself explain why $W$ exists). KPS do not treat symmetric signings of $T(8)$ or 4-class double covers on $2v$ vertices.

7. **Other literature searched:**
   - **A. V. Geramita & J. Seberry Wallis (1974)**, *"Orthogonal designs III: Weighing matrices"*, Utilitas Math. 6 (1974), 209–236, Proposition 6 (p. 213) — classical sum-of-two-squares necessity for $W(v,k)$ with $v \equiv 2 \pmod 4$ (also restated in Harada–Munemasa, `arXiv:1011.5382`, citing Chan–Rodger–Seberry, Ars Combin. 21 (1986), 299–333).
   - **Fallat, Gupta, Herman & Parenteau (2024)**, `https://arxiv.org/abs/2411.00250` — signed Johnson graphs with two eigenvalues (keyword search only in the second check).
   - **Z. Stanić (2020)**, *Notes on exceptional signed graphs*, Ars Math. Contemp. 18 (2020), 105–115, `https://doi.org/10.26493/1855-3974.1933.2df` (open access; consulted on 2026-11-30). Its Theorem 5.1 quotes the classification of connected signed line graphs with two eigenvalues from Stanić's Appl. Math. Comput. paper of 2020 (verbatim in Section 3.1), and its Theorems 5.2 to 5.6 treat exceptional signed graphs with two eigenvalues. **Relation to Theorem A.2:** for $n = 5, 6$ and $n \ge 10$ the uniqueness of the $(n-3,1)$ signing follows from this classification (deduction in Section 3.1); for $n = 7, 8, 9$ it does not.
   - **Stanić (2024)**, *Linear ternary codes of strongly regular signed graphs*, Discrete Math. 347 (2024), 113714 (its examples come from 3-class schemes; quotes Stanić 2020 on signed line graphs with two eigenvalues); **Ramezani & Bagheri (2026)**, Ars Combin. 168 (2026).
   - **Hou, Tang & Wang (2019)**, *On signed graphs with just two distinct adjacency eigenvalues*, Discrete Math. 342(12) (2019), 111615, `https://doi.org/10.1016/j.disc.2019.111615` — classifies connected signed graphs with $\Delta \le 4$ and two distinct eigenvalues (abstract/summary inspected; outside the degree range of our SRGs).
   - **Greaves & Stanić (2022)**, *Signed $(0,2)$-graphs with few eigenvalues*, `https://arxiv.org/abs/2107.11556` (TeX inspected) — $(0,2)$-graphs (distinct from $T(n)$ and our settled rows).
   - **Belardo, Cioabă, Koolen & Wang (2018)**, *Open problems in the spectral theory of signed graphs*, Art Discrete Appl. Math. 1 (2018), `https://arxiv.org/abs/1907.04349` (TeX inspected) — surveys Problem 3.9 (signed graphs with two distinct eigenvalues) and Greaves (2018).
   - **Greaves & Suda (2017)** (`https://arxiv.org/abs/1601.02769`), **Szöllősi & Östergård (2018)** (`https://arxiv.org/abs/1703.02943`), **Haemers & Parsaei Majd** (*Spectral symmetry in conference matrices*, `https://arxiv.org/abs/2004.05829`) — Seidel matrices with three eigenvalues / symmetric spectra.
   - **Brouwer's graph pages** (Sims–Gewirtz, $VO^-(6,2)$, $VO$, $Sp$, $GQ(2,2)$, $M_{22}$) and **Hanaki–Miyamoto's association-scheme tables** (orders up to about 34–40, below the 72–128 vertices here).

8. **Sources that could not be consulted:**
   - **A. D. Sankey's 1992 thesis** (University of Michigan, 1992), which per Sankey (1996) tabulates feasible rank-2 and rank-3 weight parameters on all SRGs with $n \le 400$ (also not accessible: D. G. Higman, *Weights and $t$-graphs*, Bull. Soc. Math. Belg. 42 (1990)). What the 1996 paper says about it (Section 5, consulted on 2026-11-30 in the author's copy): *"Feasible parameters have been generated for regular weights of rank 2 or 3 on all srg's with $n \le 400$ ([10]). For most of these parameter sets, existence of a regular weight is unknown."* The list of rank 3 candidates in Section 3.1 of the 1996 paper (Atlas groups with a rank 3 action whose point stabilizer has a subgroup of index 2) has graphs on 10, 40, 56, 120, 126, 136, 156, 280, 351, 2016, 3510 and 137632 points, with examples stated as known for $A_5$, $S_4(3)$, $L_3(4)$, $A_{10}$ and $S_4(5)$; no graph on 36, 45 or 64 points is on it. We also searched the author's copies of the 1996, 1997, 2010 and 2018 papers and of the manuscript on quotients for the parameters and names of the three graphs of rows 6, 9 and 11, without a hit.
   - **Z. Stanić**, *Spectra of signed graphs with two eigenvalues*, Appl. Math. Comput. 364 (2020), 124627 (`https://doi.org/10.1016/j.amc.2019.124627`, paywalled; the full paper was not read. Seen: the abstract, a quotation in Stanić 2024, and the verbatim statement of its classification of signed line graphs with two eigenvalues as Theorem 5.1 of Stanić's Ars Math. Contemp. paper listed above. Anything else in it that bears on Theorem A.2 for $n = 7, 8, 9$ is unchecked).
   - **The 1979 Geramita–Seberry book** (*Orthogonal Designs: Quadratic Forms and Hadamard Matrices*, 1979; not accessible).

### 5.2 Citation Search for `arXiv:2610.05420`

We repeated the search for works citing `arXiv:2610.05420` (*Four class association scheme double covers of strongly regular graphs*):
- **Reachable:** Web search (`"2610.05420"` and the exact title) returned only the paper itself at `https://arxiv.org/abs/2610.05420` (v1, 4 Oct 2026) and no citing work (in the second check, the Semantic Scholar citations endpoint also returned an empty list).
- **Not reachable (rate-limited):** In our run, the Semantic Scholar REST API returned HTTP 429 (`Too Many Requests`), and the OpenAlex REST API returned rate-limit exceeded (`Insufficient budget` on the shared unauthenticated daily quota; the OpenAlex `cites:` filter was likewise rate-limited during the second check). Consequently, "no citing work found" is incomplete and cannot be taken as a full citation-index check.

### 5.3 Summary of Prior Work

Based strictly on the sources searched (Sections 5.1–5.2 above) and the three unconsulted sources noted in Section 5.1(8) (as of 2026-11-30):
- **Already in the literature (prior work):**
  - **`[40,27,18,18]` `(12,6)` on $\overline{Q(4,3)}$:** the $q = 3$ case of Sankey (1996, §3.2) ($S_4(q)$ regular weights; also the double cover on the 80 nonzero singular vectors of the parabolic quadric over $\mathbb{F}_3$).
  - **`[56,45,36,36]` `(20,16)` on $\overline{\text{Gewirtz}}$:** explicitly the real part $A_2^\omega$ of the rank-3 regular weight from $2.L_3(4)$ in Sankey (1996, §3.3).
  - **`[56,45,36,36]` `(18,18)` on $\overline{\text{Gewirtz}}$:** Sankey (1996, §3.3) states the existence of this rank-2 regular weight from $2.L_3(4)$ without giving its support or parameters; this repository writes down the explicit signing, support, and parameters.
  - **`C_6 \otimes C_6` on $\overline{L_2(6)}$ (`[36,25,16,20]`) and symmetric conference products $C_n \otimes C_n$ ($n \equiv 2 \pmod 4$, covering `[100,81,64,72]`):** already in Sankey (1996, §4.1–4.2), which proves that every non-trivial full-support regular $\pm 1$ weight on $L_2(n)$ is a tensor product; the general Kronecker product (including the skew case $n = 8$, which lies outside Sankey's $\pm 1$ framework) follows directly from Hong et al. (2021, Cor. 3.5) and classical Kronecker products of weighing matrices.
  - **Lemma A.1:** prime orders $m \equiv 3 \pmod 4$ (including $m = 7, 11$) follow from GKMS (2016, Thm. 5.9) after a 2-line mod-4 reduction, and general $m$ follows routinely from Greaves (2018) plus SRG feasibility.
  - **Existence of the $(n-3,1)$ signing on $T(n)$:** `arXiv:2610.05420` §2.4, Ramezani (2019, Prop. 3.1), Sankey (1997), and Fallat et al. (2024).
  - **Uniqueness of that signing (Theorem A.2) for $n = 5, 6$ and $n \ge 10$:** a short consequence of Stanić's classification of signed line graphs with two eigenvalues (Appl. Math. Comput. 2020, as quoted in Theorem 5.1 of Stanić, Ars Math. Contemp. 18 (2020), 105–115); we give the deduction in Section 3.1 and did not find it written out.
  - **Theorems A.5 and A.6:** routine applications of standard conditions (the Schur-product absolute bound, with the only $v \le 100$ case $n = 10$ already absent from Table 2; and Proposition 6 of Geramita & Seberry Wallis 1974).
  - Because `arXiv:2610.05420` does not cite the regular-weight literature, for `[40,27,18,18]` `(12,6)`, `[56,45,36,36]` `(20,16)`, `[56,45,36,36]` `(18,18)`, `[36,25,16,20]`, and `[100,81,64,72]` the contribution to the paper's tables is observing that published constructions settle those open rows (and writing down the explicit signing and parameters for `(18,18)`).
- **Not found in the sources searched** (the paper, Sankey's accessible 1996–2021 papers and manuscript, GKMS 2016, Hong et al. 2021, Ramezani 2015/2018/2019, Wissing–van Dam 2022, KPS 2022, Fallat et al. 2024, Hou–Tang–Wang 2019, Stanić 2020 Ars Math. Contemp., Stanić 2024, Ramezani–Bagheri 2026, Greaves–Stanić 2022, Belardo et al. 2018, Greaves–Suda 2017, Szöllősi–Östergård 2018, Haemers–Parsaei Majd, Brouwer's graph pages, Hanaki–Miyamoto's tables, and web searches; noting the three unconsulted sources in Section 5.1(8), any of which may contain a statement listed below):
  1. The `(5,5)` cover of $\overline{NO^-(6,2)}$ (`[36,20,10,12]`), the `(13,9)` cover of $\overline{GQ(4,2)} = \overline{H(3,4)}$ (`[45,32,22,24]`), and the `(8,2)` cover of $VO^-(6,2)$ (`[64,27,10,12]`, noting no dedicated search was made under "extraspecial", "Clifford group", or "$\mathbb{Z}_4$-lifts of quadrics").
  2. The cases **$n = 7, 8, 9$** of the uniqueness statement in **Theorem A.2** (where signed graphs represented only in $E_6$, $E_7$, $E_8$ have to be excluded), and the elementary proof that covers all $n \ge 5$ at once. For the other $n$ see the list above.
  3. The row-block twisted signing $S(C_1, C_2, C_2')$ in **Theorem A.4** (which vanishes on $L_2(n)$ edges, lying outside Sankey 1996 §4.2's full-support theorem, and produces non-Kronecker covers: 3 at $n = 4$ and 10 at $n = 6$).

---

## 6. Part D: Lean 4.33.1 Proof of the $m = 7$ Seidel Obstruction

The file `src/Seidel7Obstruction.lean` proves the $m = 7$ case of Lemma A.1(3) (underlying the $T(8)$ obstruction) in Lean 4.33.1 + Mathlib:

```lean
theorem no_seidel7_small_square :
    ¬ ∃ M : Matrix (Fin 7) (Fin 7) ℤ,
      M.IsSymm ∧
      (∀ i, M i i = 0) ∧
      (∀ i j, i ≠ j → M i j = 1 ∨ M i j = -1) ∧
      (∀ i j, i ≠ j → (M * M) i j = 1 ∨ (M * M) i j = -1)
```

**Proof architecture (zero real eigenvalues, zero `sorry`, zero `native_decide`):**
1. Normalize row/column `0` by setting $N_{ij} = M_{0, i+1} M_{i+1, j+1} M_{0, j+1}$ on `Fin 6` and $A_{ij} = (1 - N_{ij})/2 \in \{0,1\}$ for $i \neq j$ ($A_{ii} = 0$).
2. Prove row degrees $d_i = \sum_l A_{il} \in \{2, 3\}$ from $(M^2)_{0, i+1} \in \{\pm 1\}$; set $u_i = d_i - 2 \in \{0,1\}$ and $k = \sum_i u_i \in \{0,1,2,3,4,5,6\}$.
3. Expand $(M^2)_{i+1, j+1} \in \{\pm 1\}$ to obtain the exact integer identity $(A^2 + A)_{ij} = 1 + u_i u_j$ for all $i \neq j$ (and $(A^2)_{ii} = d_i = 2 + u_i$).
4. Summing $(A^2 + A)_{ij} = \delta_{ij} + 1 + u_i u_j$ over $j$ gives $A u = \mathbf{1} + (k - 3) u$. Evaluating the quadratic form $Q = u^T (A^2 + A) u = \|Au\|^2 + u^T A u$ in two ways (via $Au = \mathbf{1} + (k-3)u$ on the left and $A^2 + A = I + J + uu^T$ on the right) yields $k^3 - 3k^2 + k + 6 = k + 2k^2$, hence $k^3 - 5k^2 + 6 = 0$ with $0 \le k \le 6$, which is discharged by `interval_cases k <;> norm_num`.
5. **Verification (`out/lean_verification.txt`):**
   - Compiler: `Lean (version 4.33.1, arm64-apple-darwin24.6.0, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)` — exit code `0`.
   - `#print axioms no_seidel7_small_square`: `'no_seidel7_small_square' depends on axioms: [propext, Classical.choice, Quot.sound]`.
   - Kernel verifier: `lake env leanchecker Seidel7Obstruction` — exit code `0`.

Only this $m = 7$ case of Lemma A.1(3) is formalised in Lean; all other theorems and computations in this repository are not formalised in a proof assistant.

---

## 7. Epistemic Accounting & Trust Boundaries

| Claim / Result | Status | Depends On | Notes |
|---|---|---|---|
| Lemma A.1 ($m$ even / $1 \bmod 4$ / $3 \bmod 4$) | **Human proof** (plus Lean 4 for $m=7$) | Standard linear algebra; Lean 4.33.1 kernel + `leanchecker` for $m=7$ | Shorter mod-4 proof checked by hand; $m=7$ proved in Lean 4 in `src/Seidel7Obstruction.lean`. |
| Theorem A.1 ($T(n)$ $\lambda_1=\lambda_2$, $n \ge 5$) | **Human proof** | Lemma A.1 + `arXiv:2610.05420` parity/trace | For Table 1 `[28,12,6,4]`, excluding the 3 Chang graphs is **computational** (paper's Magma check, first-part Method A, second-check DRAT runs). |
| Theorem A.2 ($T(n)$ $(n-3,1)$ uniqueness, $n \ge 5$) | **Human proof** + checked $5 \le n \le 11$ | Direct elementary algebra + triangle cycle-space spanning | Upgrades Table 2 `+` $\to$ `!` for $T(n)$ ($n \ge 5$); for `[28,12,6,4]` Chang exclusion is computational. |
| Theorems A.3, A.4, A.5, A.6 ($L_2$, $\overline{L_2}$, $\overline{T}$) | **Human proofs** + exact integer checks | Block matrix algebra, absolute bound, Geramita & Seberry Wallis (1974, Prop. 6) | Exact integer verification in `src/verify_part_a.py`; A.5 and A.6 are routine applications of standard conditions. |
| 6 positive covers + 10 $\overline{L_2(6)}$ covers | **Exact integer certificates** | `src/verify_positive_covers.py` (exact `int`), `nauty`/`dreadnaut`/`labelg` for `|Aut|` / rank / isomorphism | All 6 Part B certificates and all 10 $\overline{L_2(6)}$ covers verified in exact integers with Bose–Mesner closure; confirmed by separately written `second-check/second-part/check_covers.py`. |
| 7 SAT refutations (`t8_33_notree`, `seidel11_k5_*`) | **Machine-checked UNSAT proofs** | External `drat-trim` (commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`) + bundled 199-line `src/verify_lrat.py` | Note: `src/verify_lrat.py` was written by the same author as the CNF generator, so it is a second check rather than a separate implementation; `drat-trim` and `lrat-check` are external third-party checkers. |
| Spence catalog $\mathbb{F}_2$ counts (`36-15-6-6`, `40-12-2-4`, `45-12-3-3`, `36-14-4-6`, `64-18-2-6`) | **Computation** | Exact GF(2) Gaussian elimination on Spence's public catalog files | Matches the paper's stated feasible counts (`3900`, `all 28`, `77`). |

---

## 8. Reproduction Commands

All verification commands below run from the repository root without modifying any file in the tree (temporary files are created only inside a fresh temporary directory). For a single-command check covering both parts, run `./verify.sh`.

```bash
# 1. Verify integrity of all repository files
sha256sum -c CHECKSUMS.sha256

# 2. Run all Part A, Part B, and LRAT verifiers (writes only to a temp dir)
PYTHONDONTWRITEBYTECODE=1 python3 src/verify_all.py

# 3. Optional: also re-verify all 7 .drat.gz proofs using an external drat-trim binary
#    (built from https://github.com/marijnheule/drat-trim at commit 2e3b2dc0ecf938addbd779d42877b6ed69d9a985)
PYTHONDONTWRITEBYTECODE=1 python3 src/verify_all.py --drat-trim /path/to/drat-trim

# 4. Optional: re-verify Lean 4.33.1 proof in a Mathlib 4.33.1 project directory
#    (writing the .olean only to a temporary directory)
TMP_LEAN=$(mktemp -d)
lake env lean --root=src -o "$TMP_LEAN/Seidel7Obstruction.olean" src/Seidel7Obstruction.lean
LEAN_PATH="$TMP_LEAN:$(lake env printenv LEAN_PATH)" lake env leanchecker Seidel7Obstruction
rm -rf "$TMP_LEAN"
```

---

## 9. Second Check

The mathematics, certificates, Lean file, DRAT/LRAT proofs, and prior work were checked separately (details and separately written programs in [`second-check/README.md`](../second-check/README.md)):

- **Re-derived and recomputed separately:**
  - All six Part B cover certificates and all ten $\overline{L_2(6)}$ covers (`second-check/second-part/check_covers.py`, `second-check/second-part/parse_nauty.py`): symmetry, entries in $\{-1,0,1\}$, strongly regular support with stated parameters, $S^2 = kI + (\lambda_1-\lambda_2)S$, full 5-relation Bose–Mesner closure, `nauty`/`dreadnaut` automorphism groups and rank-5 Schurian relation-orbit equality, `labelg` pairwise non-isomorphism of the ten $\overline{L_2(6)}$ covers (including when $S$ and $-S$ are identified), and `labelg` isomorphism of each support against separately constructed copies of $\overline{NO^-(6,2)}$, $\overline{\text{Gewirtz}}$, $\overline{Q(4,3)}$ (distinguished from $\overline{W(3)}$), $\overline{H(3,4)}$, and $VO^-(6,2)$.
  - Algebraic structure of covers found in the second check: the `labelg` isomorphism of $C_4 \otimes C_4$ with the double cover on the 32 nonzero singular vectors of $Q^+(3,3)$ over $\mathbb{F}_3$ (group $GO^+(4,3)$, order 1152); the `labelg` isomorphism of the `(12,6)` cover with the double cover on the 80 nonzero singular vectors of $Q(4,3)$ over $\mathbb{F}_3$ (group $GO(5,3)$, order 103,680); and the extraspecial Cayley group structure $2^{1+6}_-$ of the `(8,2)` cover on $VO^-(6,2)$ (`second-check/second-part/vo_translation.py`).
  - Proofs and arithmetic: Lemma A.1 and Theorems A.1–A.6 re-derived and arithmetic checked (including an $\mathbb{F}_2$ rank check that the triangles generate the cycle space of $T(n)$ for $n = 5, \dots, 9$, enumeration of all $2^{12}$ signings of the octahedron $T(4)$ finding 64 with $S^2 = 4I_6$, and the separately written star-clique reduction `second-check/second-part/tn_reduction.py` reproducing all 224 even-$n$ parameter sets for $n \le 2000$ and the unique survivor $n = 344$ with roots $d = 180, 152$ of the degree equation, of which only $d = 180$ yields integral multiplicities).
  - SAT proofs and Lean: all seven `.drat.gz` proofs accepted by `drat-trim` (commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`) in both backward and forward modes, and all seven `.lrat.gz` files accepted by `lrat-check` (`second-check/second-part/out/drat_check.log`); `src/Seidel7Obstruction.lean` compiled under Lean 4.33.1 + Mathlib and checked with `leanchecker` and `second-check/second-part/CheckSeidel7.lean` (`second-check/second-part/out/lean/`).
  - Literature: identification of A. D. Sankey (1996, §3.2, §3.3, §4.1–4.2) and the regular-weight framework, incorporated into Sections 1.2 and 5 above.
- **Not separately re-derived or recomputed in the second check:**
  - The `seidel11_k5_*` CNF reduction (the generator was read rather than re-derived; $T(12)$ is already covered by Lemma A.1 and GKMS 2016 Theorem 5.9).
  - The Spence catalog $\mathbb{F}_2$ parity counts (compared only against the counts printed in `arXiv:2610.05420`).
  - The three unconsulted sources listed in Section 5.1(8) (Sankey's 1992 thesis, Stanić 2020, and the 1979 Geramita–Seberry book) and Higman (1990).
