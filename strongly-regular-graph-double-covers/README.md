# Four-class association scheme double covers of strongly regular graphs

P. Cesarz and J. Williford, *"Four class association scheme double covers of strongly regular graphs"*, [arXiv:2610.05420](https://arxiv.org/abs/2610.05420) (v1, 4 Oct 2026), show that a primitive strongly regular graph $\Gamma = \mathrm{SRG}(v,k,\lambda,\mu)$ admits a 4-class association scheme double cover with parameters $(\lambda_1, \lambda_2)$ ($\lambda_1 + \lambda_2 = \lambda$, $\lambda_1 \ge \lambda_2$) if and only if it admits a symmetric $\{-1, 0, 1\}$ signing $S$ of its adjacency matrix with $S^2 = kI + (\lambda_1 - \lambda_2) S$. Tables 1 and 2 of that paper ($v \le 100$) leave 39 rows marked `?`. These signings are real regular weights in the sense of D. G. Higman and A. D. Sankey; `arXiv:2610.05420` does not cite that literature. For $\lambda_1 = \lambda_2$, signings $W$ of strongly regular graphs with $WW^{\top} = kI$ that need not be symmetric, and the association schemes they give, were studied by Kharaghani, Pender, and Suda (2022, reference 13), with a table for the graphs on at most 29 vertices; none of the rows below is decided there.

This repository gives answers for **11 of the 39 `?` rows** (including all three classified `?` rows of Table 2), upgrades ten triangular-graph `+` rows of Table 2 ($T(5)$ through $T(14)$) to `!`, and states for each result where it stands relative to prior work:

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

Relative to the literature searched (as of 2026-11-30), the results fall into three groups:

- **(a) Already in A. D. Sankey, *"Regular weights of full rank on strongly regular graphs"*, Israel J. Math. 95 (1996), 1–23:** rows 3, 5, 8, and 10 of the table above completely, and row 7 in part (existence of the rank-2 regular weight from $2.L_3(4)$ is stated without its support or parameters).
- **(b) Short consequences of published results:** rows 1 and 2 (for the triangular graphs $T(8)$ and $T(12)$: Theorem 5.9 of Greaves, Koolen, Munemasa, and Szöllősi 2016 after a two-line reduction; the three Chang graphs of row 1 are excluded here by computation); row 4 (Kronecker product of two skew conference matrices of order 8: Hong, Lai, and Liu 2021, Corollary 3.5, and the classical product of weighing matrices); and uniqueness up to switching of the $(n-3,1)$ cover of $T(n)$ (Theorem A.2): for $n = 5, 6$ and every $n \ge 10$ it follows from Stanić's classification of signed line graphs with two eigenvalues (2020, as quoted in Theorem 5.1 of Stanić, *Ars Math. Contemp.* 18 (2020), 105–115; we give the deduction in [`paper/note.pdf`](paper/note.pdf) Section 3.1 and did not find it written out); for $n = 7, 8, 9$ the exceptional root systems have to be excluded, for which no statement was found in the sources searched; the proof given here is direct and covers all $n \ge 5$.
- **(c) No earlier statement found in the sources searched, as of 2026-11-30:** the explicit covers of rows 6, 9, and 11 (parameters `(5,5)` on $\overline{NO^-(6,2)}$, `(13,9)` on $\overline{H(3,4)} = \overline{GQ(4,2)}$, and `(8,2)` on $VO^-(6,2)$), and the twisted product signing $S(C_1, C_2, C_2')$ on the complement of the lattice graph $\overline{L_2(n)}$ (Theorem A.4, with ten pairwise non-isomorphic covers at $n = 6$, not claimed to be all).

**Sources that could not be consulted:** three sources (and Higman 1990) could not be read, and a statement in (c) (or the $n = 7, 8, 9$ cases of Theorem A.2) may be contained in one of them:
1. A. D. Sankey's 1992 PhD thesis (University of Michigan), of which Sankey (1996, §5) writes: *"Feasible parameters have been generated for regular weights of rank 2 or 3 on all srg's with $n \le 400$ ([10]). For most of these parameter sets, existence of a regular weight is unknown."* (Also not accessible: D. G. Higman, *Weights and $t$-graphs*, Bull. Soc. Math. Belg. 42 (1990).)
2. Z. Stanić, *Spectra of signed graphs with two eigenvalues*, Appl. Math. Comput. 364 (2020), 124627 (paywalled; not read itself — its classification of signed line graphs with two eigenvalues is taken from the verbatim quotation as Theorem 5.1 of Stanić, *Notes on exceptional signed graphs*, Ars Math. Contemp. 18 (2020), 105–115; anything else in the 2020 *Appl. Math. Comput.* paper bearing on $n = 7, 8, 9$ is unchecked).
3. A. V. Geramita and J. Seberry, *Orthogonal Designs: Quadratic Forms and Hadamard Matrices* (1979).

Full mathematical write-up (governing reference): [`paper/note.pdf`](paper/note.pdf). First-part write-up (covering the hand proof for $T(8)$ and $T(4s)$, the three Chang graphs, the product covers on $\overline{L_2(6)}, \overline{L_2(8)}, \overline{L_2(10)}$, the control on $\mathrm{SRG}(16,9,4,6)$, and the non-symmetric $W(28,12)$ contrast): [`paper/note_first_part.pdf`](paper/note_first_part.pdf).

---

## Context and Credit

This work addresses open rows and classical-family questions from Section 7 of Cesarz and Williford ([arXiv:2610.05420](https://arxiv.org/abs/2610.05420) v1). Besides settling 11 of the 39 `?` rows in Tables 1 and 2, [`paper/note.pdf`](paper/note.pdf) Section 3 collects results on four classical families:

- **Lemma A.1** (elementary): symmetric $m \times m$ Seidel matrices $M$ with off-diagonal entries of $M^2$ in $\{\pm 1\}$ do not exist for $m$ even or $m \equiv 3 \pmod 4$ with $m \ge 7$, and for $m \equiv 1 \pmod 4$ exist iff a symmetric conference matrix of order $m + 1$ exists. Prime orders $m \equiv 3 \pmod 4$ (including $m = 7, 11$) follow from Greaves, Koolen, Munemasa, and Szöllősi (2016, Theorem 5.9) after a two-line mod-4 reduction, and general $m$ follows routinely from Greaves (2018) plus SRG feasibility.
- **Theorem A.1:** no triangular graph $T(n)$ ($n \ge 5$) admits a $\lambda_1 = \lambda_2$ cover (the imprimitive octahedron $T(4)$ has 64 qualifying signings of 4,096).
- **Theorem A.2:** the $(n-3, 1)$ ordered-pairs cover of $T(n)$ (`arXiv:2610.05420` §2.4; Ramezani 2019, Prop. 3.1; Sankey 1997; Fallat et al. 2024) is unique up to switching for all $n \ge 5$ (status relative to Stanić 2020 in group (b) above), upgrading Table 2's `+` on $T(5)$–$T(14)$ to `!` (with the three Chang graphs excluded computationally at $n = 8$).
- **Theorem A.3:** no lattice graph $L_2(n)$ ($n \ge 3$) admits a 4-class double cover — **credited to Corollary 2 of `arXiv:2610.05420`** (re-checked computationally over $\mathbb{F}_2$ for $n \in \{4,6,7,8,10,12,14\}$).
- **Theorem A.4:** row-block twisted conference signing $S(C_1, C_2, C_2')$ on $\overline{L_2(n)}$ ($n \ge 4$ even), recovering all 3 non-isomorphic covers at $n = 4$ and yielding 10 pairwise non-isomorphic covers at $n = 6$ (remaining pairwise non-isomorphic when $S$ and $-S$ are identified, and not claimed to be all covers of $\overline{L_2(6)}$). The untwisted case $C_1 \otimes C_2$ is already in Sankey (1996, §4.1–4.2) for $n \equiv 2 \pmod 4$ and follows from Hong, Lai, and Liu (2021, Cor. 3.5) and classical Kronecker products of weighing matrices.
- **Theorems A.5 and A.6** (routine applications of standard conditions): the Schur-product absolute bound rules out $Q$-polynomial covers of $\overline{L_2(n)}$ for $n \ge 5$ (admissible $n = b^2 + 1$ with $b$ odd; the only $v \le 100$ case $n = 10$ is already absent from Table 2), and Proposition 6 of Geramita and Seberry Wallis (1974) forces $k = \binom{n-2}{2}$ to be a sum of two squares when $\overline{T(n)}$ has a $\lambda_1 = \lambda_2$ cover ($n \equiv 4 \pmod 8$).

**First-part controls and contrast ([`paper/note_first_part.pdf`](paper/note_first_part.pdf)):**
- Control (a) on $\overline{L_2(4)} = \mathrm{SRG}(16,9,4,6)$ reproduces the paper's 14-dimensional parity space and 3 covers (82 tree-normalized signings in orbits of sizes 2, 32, 48 with $|\mathrm{Aut}(\hat{\Gamma})| = 1152, 72, 48$; $C_4 \otimes C_4$ is isomorphic via `labelg` to the double cover on the 32 nonzero singular vectors of $Q^+(3,3)$ over $\mathbb{F}_3$, with group $GO^+(4,3)$ of order 1152, while $\overline{\text{Shrikhande}}$ is parity-inconsistent).
- Control (d) checks the non-symmetric weighing matrix $W(28,12)$ supported on $T(8)$ from Figure 5 of Kharaghani, Pender, and Suda ([arXiv:2202.01369](https://arxiv.org/abs/2202.01369)), confirming $W W^{\top} = 12I$, $|W| \cong T(8)$, 92/168 asymmetric edge pairs, and the odd-asymmetry triangle $(0, 16, 17)$ proving $W$ cannot be symmetrized by diagonal sign matrices (illustrating that Lemma A.1 uses symmetry).

**Third-party data and quoted tables (not covered by the MIT licence):**
- The `Paper Entry` and `Paper Note` columns of the full 48-row Table 1 and 34-row Table 2 in [`paper/note.pdf`](paper/note.pdf) Section 2 (and the open-row inventory in [`paper/note_first_part.pdf`](paper/note_first_part.pdf) Section 2.5) are quoted verbatim from Cesarz and Williford, `arXiv:2610.05420` v1 (`Antipodal_SRG_preprint.tex`).
- The transcribed $28 \times 28$ matrix in `make_kps_fig5_matrix()` inside [`src/srg_library.py`](src/srg_library.py) is third-party data from Figure 5 of Kharaghani, Pender, and Suda (`arXiv:2202.01369`), reproduced with attribution only because [`src/verify_controls.py`](src/verify_controls.py) reads it for Control (d); it is not covered by the MIT licence. (The standalone JSON copy of that matrix is not included.)

---

## How it was checked

| # | Statement | Basis | Evidence |
|---|---|---|---|
| 1 | Six explicit covers (`(5,5)`, `(18,18)`, `(12,6)`, `(13,9)`, `(20,16)`, `(8,2)`) | Exact integer arithmetic + `nauty` | Checked in exact integers ($S = S^{\top}$, entries in $\{-1,0,1\}$, SRG support parameters, $S^2 = kI + (\lambda_1-\lambda_2)S$, 5-relation Bose–Mesner closure) by [`src/verify_positive_covers.py`](src/verify_positive_covers.py) and separately by [`second-check/second-part/check_covers.py`](second-check/second-part/check_covers.py) (certificates in [`certs/`](certs/)). Automorphism groups, rank-5 Schurian relation-orbit equality, and graph identifications verified with `nauty` (`dreadnaut` 2.9.3, `labelg`) in [`second-check/second-part/out/nauty_summary.json`](second-check/second-part/out/nauty_summary.json). Extraspecial $2^{1+6}_-$ Cayley structure of `(8,2)` checked in [`second-check/second-part/vo_translation.py`](second-check/second-part/vo_translation.py). |
| 2 | Three Kronecker product covers ($C_n \otimes C_n$ for $n = 6, 8, 10$) and ten covers of $\overline{L_2(6)}$ | Exact integer arithmetic + `nauty` | Checked in exact integers by [`src/verify_stretch_table1.py`](src/verify_stretch_table1.py), [`src/verify_positive_covers.py`](src/verify_positive_covers.py), [`second-check/first-part/local_checks.py`](second-check/first-part/local_checks.py), and [`second-check/second-part/check_covers.py`](second-check/second-part/check_covers.py) ([`certs/Comp_L2_6_kron_signing.json`](certs/Comp_L2_6_kron_signing.json), [`certs/Comp_L2_8_kron_signing.json`](certs/Comp_L2_8_kron_signing.json), [`certs/Comp_L2_10_kron_signing.json`](certs/Comp_L2_10_kron_signing.json), [`certs/comp_l2_6_ten_covers.json`](certs/comp_l2_6_ten_covers.json)). Pairwise non-isomorphism of the ten $\overline{L_2(6)}$ covers (also identifying $S$ and $-S$) and automorphism group orders verified with `nauty` (`dreadnaut`, `labelg`). |
| 3 | Non-existence of $\lambda_1 = \lambda_2$ covers on $T(8)$ and $T(12)$ (and all $T(n)$, $n \ge 5$) | Hand proofs (Lemma A.1, Theorem A.1) + SAT/DRAT/LRAT + Lean 4 for $m = 7$ | Hand proofs in [`paper/note.pdf`](paper/note.pdf) §3.1 and [`paper/note_first_part.pdf`](paper/note_first_part.pdf) §4.2. Seven SAT refutations (`t8_33_notree` and `seidel11_k5_{0,2,4,6,8,10}` in [`certs/`](certs/)) have DRAT proofs accepted (`s VERIFIED`, backward and forward) by `drat-trim` (commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`; [`out/drat_trim_verification.txt`](out/drat_trim_verification.txt), [`second-check/second-part/out/drat_check.log`](second-check/second-part/out/drat_check.log)) and LRAT proofs accepted by [`src/verify_lrat.py`](src/verify_lrat.py) and `lrat-check`. Separately written direct-clause CNF ([`second-check/first-part/my_cnf.py`](second-check/first-part/my_cnf.py)) also `kissat` UNSAT + `drat-trim` `s VERIFIED` ([`second-check/first-part/out/run_sat_t8.log`](second-check/first-part/out/run_sat_t8.log)). |
| 4 | $m = 7$ case of Lemma A.1(3) (only Lean-formalised claim) | Lean 4.33.1 + Mathlib + `leanchecker` | [`src/Seidel7Obstruction.lean`](src/Seidel7Obstruction.lean) proves `no_seidel7_small_square` using pure integer arithmetic (no `sorry`, no `native_decide`). Compiled with `Lean (version 4.33.1, arm64-apple-darwin24.6.0, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)` exit 0, `leanchecker` exit 0, axioms `[propext, Classical.choice, Quot.sound]` ([`out/lean_verification.txt`](out/lean_verification.txt)); statement and semantics re-checked by [`second-check/second-part/CheckSeidel7.lean`](second-check/second-part/CheckSeidel7.lean) ([`second-check/second-part/out/lean/`](second-check/second-part/out/lean/)). Everything else is **not** formalised. |
| 5 | Exclusion of the three Chang graphs (`[28,12,6,4]`, both `(3,3)` and `(5,1)`) | Computation ($\mathbb{F}_2$ parity + SAT/DRAT) | Parity inconsistency in [`src/method_a_gf2_search.py`](src/method_a_gf2_search.py) (matching `arXiv:2610.05420`); separately written direct-clause CNFs for all 6 cases (`chang1..3` $\times$ `l=0,4`) UNSAT with `kissat` and `drat-trim` `s VERIFIED` ([`second-check/first-part/out/run_sat_chang.log`](second-check/first-part/out/run_sat_chang.log)). |
| 6 | Uniqueness of $(n-3,1)$ on $T(n)$ ($n \ge 5$), star-clique elimination (223 of 224 even $n \le 2000$), and $\overline{T(n)}$ sum-of-two-squares table | Hand proofs + exact arithmetic / $\mathbb{F}_2$ search | Theorem A.2 hand proof in [`paper/note.pdf`](paper/note.pdf) §3.1, plus exhaustive search for $5 \le n \le 11$ ([`src/verify_part_a.py`](src/verify_part_a.py)) and `kissat` + `drat-trim` blocking-clause check at $n = 8$ ([`second-check/first-part/out/run_sat_t8.log`](second-check/first-part/out/run_sat_t8.log)). The 224 even-$n$ parameter sets (sole survivor $n = 344$) checked by both [`src/verify_part_a.py`](src/verify_part_a.py) and separately by [`second-check/second-part/tn_reduction.py`](second-check/second-part/tn_reduction.py). Sum-of-two-squares table checked in [`src/verify_part_a.py`](src/verify_part_a.py). |
| 7 | Controls (a)–(d) (`SRG(16,9,4,6)`, Clebsch/Wells, 7 negative controls, $T(8)$ `(5,1)`, KPS Fig. 5) | Exact integer & $\mathbb{F}_2$ arithmetic | [`src/verify_controls.py`](src/verify_controls.py), [`src/method_a_gf2_search.py`](src/method_a_gf2_search.py), [`src/verify_k7_obstruction.py`](src/verify_k7_obstruction.py), and [`second-check/first-part/local_checks.py`](second-check/first-part/local_checks.py). |

---

## Verify it yourself

On Linux with Python 3.10+ (standard library only), run:

```bash
chmod +x verify.sh
./verify.sh
```

`verify.sh` writes only to a temporary directory (leaving all repository files untouched) and runs six required checks:

1. Verifies SHA-256 checksums of every file against [`CHECKSUMS.sha256`](CHECKSUMS.sha256).
2. Verifies every cover certificate and product signing in [`certs/`](certs/) in exact integers (symmetry, entries in $\{-1,0,1\}$, zero diagonal, support equal to the adjacency matrix of a strongly regular graph with the stated parameters, and $S^2 = kI + (\lambda_1-\lambda_2)S$), including all 6 covers of the second part, all 10 covers of $\overline{L_2(6)}$, the 3 Kronecker product signings (`n = 6, 8, 10`), and the control certificates (`srg16_9_4_6_covers.json`, `t8_51_signing.json`).
3. Runs [`src/verify_all.py`](src/verify_all.py) (Part A checks, Part B exact Bose–Mesner cover checks, and LRAT verification of all 7 refutations `t8_33_notree` and `seidel11_k5_{0,2,4,6,8,10}` via [`src/verify_lrat.py`](src/verify_lrat.py)).
4. Runs [`src/verify_first_part.py`](src/verify_first_part.py) (Method A exact $\mathbb{F}_2$ searches, Controls (a)–(d), $K_7$ obstruction, deterministic byte-for-byte CNF regeneration match against `certs/*.cnf`, all 8 first-part LRAT proofs including `t8_33_tree.lrat`, and Table 1 Kronecker checks).
5. Runs the separately written star-clique reduction [`second-check/second-part/tn_reduction.py`](second-check/second-part/tn_reduction.py) confirming the 224 admissible even-$n$ parameter sets ($n \le 2000$) and the sole survivor $n = 344$, $(\lambda_1,\lambda_2) = (181,161)$, requiring an $\mathrm{SRG}(343,180,89,100)$.
6. Prints commands (without failing) for optional external checks requiring `drat-trim` / `lrat-check`, `nauty` (`dreadnaut` / `labelg`), Lean 4.33.1 + Mathlib + `leanchecker`, or `numpy` (for three scripts in [`second-check/`](second-check/)).

---

## File Layout

- [`paper/note.pdf`](paper/note.pdf) — Main mathematical write-up (governing reference: 11-row prior-work table, complete 48-row Table 1 and 34-row Table 2 accounting, Theorems A.1–A.6 and Lemma A.1, six positive covers, literature review, Lean 4 proof description, and second-check summary)
- [`paper/note_first_part.pdf`](paper/note_first_part.pdf) — First-part write-up (hand proof for $T(8)$ and $T(4s)$, three Chang graphs, product covers on $\overline{L_2(6)}, \overline{L_2(8)}, \overline{L_2(10)}$, $\mathrm{SRG}(16,9,4,6)$ control, non-symmetric $W(28,12)$ contrast, Method A and Method B)
- [`verify.sh`](verify.sh) — One-command verification script (Linux, Python 3.10+ stdlib only)
- [`CHECKSUMS.sha256`](CHECKSUMS.sha256) — SHA-256 checksums for every file in the tree except itself
- [`certs/`](certs/) — Exact-integer signing certificates (`cover_*.json`, `comp_l2_6_ten_covers.json`, `Comp_L2_{6,8,10}_kron_signing.json`, `srg16_9_4_6_covers.json`, `t8_51_signing.json`), DIMACS CNF files, and DRAT/LRAT unsatisfiability proofs (`t8_33_notree.*`, `t8_33_tree.*`, `seidel11_k5_{0,2,4,6,8,10}.*`)
- [`src/`](src/) — Primary Python 3 (stdlib only) programs ([`src/srg_families.py`](src/srg_families.py), [`src/verify_part_a.py`](src/verify_part_a.py), [`src/verify_positive_covers.py`](src/verify_positive_covers.py), [`src/verify_all.py`](src/verify_all.py), [`src/verify_lrat.py`](src/verify_lrat.py), [`src/srg_library.py`](src/srg_library.py), [`src/method_a_gf2_search.py`](src/method_a_gf2_search.py), [`src/method_b_sat_cnf.py`](src/method_b_sat_cnf.py), [`src/verify_controls.py`](src/verify_controls.py), [`src/verify_k7_obstruction.py`](src/verify_k7_obstruction.py), [`src/verify_stretch_table1.py`](src/verify_stretch_table1.py), [`src/verify_first_part.py`](src/verify_first_part.py)) and the Lean 4.33.1 proof [`src/Seidel7Obstruction.lean`](src/Seidel7Obstruction.lean)
- [`out/`](out/) — Verification logs and result tables ([`out/part_a_report.json`](out/part_a_report.json), [`out/positive_covers_report.json`](out/positive_covers_report.json), [`out/drat_trim_verification.txt`](out/drat_trim_verification.txt), [`out/lrat_verification.txt`](out/lrat_verification.txt), [`out/lean_verification.txt`](out/lean_verification.txt), [`out/controls_report.json`](out/controls_report.json), [`out/k7_obstruction.json`](out/k7_obstruction.json), [`out/method_a_report.json`](out/method_a_report.json), [`out/method_b_report.json`](out/method_b_report.json), [`out/stretch_table1.json`](out/stretch_table1.json), [`out/lrat_verification_first_part.txt`](out/lrat_verification_first_part.txt))
- [`second-check/`](second-check/) — Separately written verification programs and stored outputs for both parts ([`second-check/first-part/`](second-check/first-part/), [`second-check/second-part/`](second-check/second-part/)) and summary report ([`second-check/README.md`](second-check/README.md))
- [`LICENSE`](LICENSE) — MIT licence

---

## What is open

- **Other $\lambda_1 > \lambda_2$ on $T(n)$:** odd $n$ starting at $n = 27$ (`(15,10)` on $\mathrm{SRG}(351,50,25,4)$); the sole surviving even case for $n \le 2000$, namely $n = 344$, $(\lambda_1,\lambda_2) = (181,161)$ (which requires an $\mathrm{SRG}(343,180,89,100)$ on every star clique); and even $n > 2000$ (not tested).
- **Complement of lattice graphs $\overline{L_2(n)}$:** non-$Q$-polynomial $\lambda_1 > \lambda_2$ cases (e.g., $n = 11, 13$); whether a conference matrix of order $n$ is necessary for a $\lambda_1 = \lambda_2$ cover (smallest test case $n = 22$, $v = 484$); and whether $\overline{L_2(6)}$ has covers beyond the 10 produced by Theorem A.4.
- **Complement of triangular graphs $\overline{T(n)}$:** existence of $\lambda_1 = \lambda_2$ covers when $n \equiv 4 \pmod 8$ and $k = \binom{n-2}{2}$ is a sum of two squares ($n \in \{12, 20, 28, 52, 76, 84, 92, 100\}$ for $n \le 100$), and most $\lambda_1 > \lambda_2$ cases.
- **Four classified `?` rows remaining in Table 1** ([`paper/note.pdf`](paper/note.pdf) §4.2; all three classified `?` rows of Table 2 are settled):
  - `[36, 21, 12, 12]` (180 complements of Spence `36-14-4-6`, all 180 parity-consistent, $\dim \ge 72$): unstructured and $H$-invariant / $(H,\chi)$-anti-invariant SAT on top-symmetry graphs found no solution.
  - `[64, 45, 32, 30]` (167 complements of Spence `64-18-2-6`, all 167 parity-consistent, $\dim \in [614, 742]$): $H$-invariant SAT on top-symmetry members found no solution.
  - `[66, 45, 28, 36]` (unique $\overline{T(12)}$, parity-consistent, $\dim = 882$, $45 = 6^2 + 3^2$): $H$-invariant and $(H,\chi)$-anti-invariant SAT under subgroups of $S_{12}$ found no solution.
  - `[100, 77, 60, 56]` (unique $\overline{\text{Higman-Sims}}$, parity-consistent, $\dim = 2136$): $H$-invariant SAT under subgroups of $\mathrm{HS}:2$ found no solution.
- **Unclassified and SRG-unknown `?` rows ($v \le 100$):** 11 unclassified and 3 SRG-unknown rows in Table 1, and 6 unclassified and 4 SRG-unknown rows in Table 2 (28 `?` rows left in total).

---

## Status

This work combines hand proofs with computer-assisted constructions, SAT/DRAT/LRAT refutations, and `nauty` computations. **Only the $m = 7$ case of Lemma A.1(3)** (`no_seidel7_small_square` in [`src/Seidel7Obstruction.lean`](src/Seidel7Obstruction.lean)) is formalised in Lean 4; everything else is **not formalised** in a proof assistant. This work has **not been peer reviewed**. As noted above, three relevant sources (Sankey's 1992 thesis, Stanić's *Appl. Math. Comput.* 2020 paper beyond the quotation in *Ars Math. Contemp.* 2020, and the 1979 book of Geramita and Seberry) as well as Higman (1990) could not be read, and citation-index API checks for `arXiv:2610.05420` were rate-limited.

---

## References

1. P. Cesarz and J. Williford, *Four class association scheme double covers of strongly regular graphs*, [arXiv:2610.05420](https://arxiv.org/abs/2610.05420) (v1, 4 Oct 2026).
2. A. D. Sankey, *Regular weights of full rank on strongly regular graphs*, Israel J. Math. **95** (1996), 1–23.
3. A. D. Sankey, *Regular weights and the Johnson scheme*, Israel J. Math. **97** (1997), 11–28.
4. A. D. Sankey, *On $t$-fold covers of coherent configurations*, Ars Math. Contemp. **14** (2018), 397–413.
5. A. D. Sankey, PhD thesis, University of Michigan (1992) (not consulted); D. G. Higman, *Weights and $t$-graphs*, Bull. Soc. Math. Belg. **42** (1990) (not consulted).
6. G. Greaves, J. Koolen, A. Munemasa, and F. Szöllősi, *Equiangular lines in Euclidean spaces*, J. Combin. Theory Ser. A **138** (2016), 208–235 ([arXiv:1403.2155](https://arxiv.org/abs/1403.2155)).
7. G. Greaves, *Equiangular line systems and switching classes containing regular graphs*, Linear Algebra Appl. **536** (2018), 31–51 (consulted via Belardo et al., [arXiv:1907.04349](https://arxiv.org/abs/1907.04349)).
8. Hong, Lai, and Liu, *Induced subgraphs of product graphs and a generalization of Huang's theorem*, J. Graph Theory **98** (2021), 285–308 ([arXiv:2001.00730](https://arxiv.org/abs/2001.00730)).
9. Z. Stanić, *Notes on exceptional signed graphs*, Ars Math. Contemp. **18** (2020), 105–115 ([doi:10.26493/1855-3974.1933.2df](https://doi.org/10.26493/1855-3974.1933.2df)).
10. Z. Stanić, *Spectra of signed graphs with two eigenvalues*, Appl. Math. Comput. **364** (2020), 124627 ([doi:10.1016/j.amc.2019.124627](https://doi.org/10.1016/j.amc.2019.124627); paywalled, not read directly; Theorem 5.1 of ref. 9 quotes its classification of signed line graphs with two eigenvalues).
11. F. Ramezani, *Some regular signed graphs with only two distinct eigenvalues*, Linear Multilinear Algebra **70** (2022), 517–530 ([arXiv:1909.06817](https://arxiv.org/abs/1909.06817)).
12. P. Wissing and E. R. van Dam, *Unit gain graphs with two distinct eigenvalues and systems of lines in complex space*, Discrete Math. **345** (2022), 112827 ([arXiv:2105.09149](https://arxiv.org/abs/2105.09149)).
13. H. Kharaghani, T. Pender, and S. Suda, *Quasi-balanced weighing matrices, signed strongly regular graphs and association schemes*, Finite Fields Appl. **83** (2022), 102065 ([arXiv:2202.01369](https://arxiv.org/abs/2202.01369)).
14. A. V. Geramita and J. Seberry Wallis, *Orthogonal designs III: Weighing matrices*, Utilitas Math. **6** (1974), 209–236.
15. A. V. Geramita and J. Seberry, *Orthogonal Designs: Quadratic Forms and Hadamard Matrices* (1979) (not consulted).
16. Fallat, Gupta, Herman, and Parenteau, [arXiv:2411.00250](https://arxiv.org/abs/2411.00250) (2024).
17. Belardo, Cioabă, Koolen, and Wang, *Open problems in the spectral theory of signed graphs*, Art Discrete Appl. Math. **1** (2018) ([arXiv:1907.04349](https://arxiv.org/abs/1907.04349)).
18. B. D. McKay and A. Piperno, *Practical graph isomorphism, II*, J. Symbolic Comput. **60** (2014), 94–112 (`nauty`: `dreadnaut`, `labelg`).
19. M. J. H. Heule, W. A. Hunt, Jr., and N. Wetzler, *Trimming while checking clausal proofs*, FMCAD 2013 (`drat-trim`, commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`).

---

## Licence

MIT License — see [`LICENSE`](LICENSE). The licence covers the programs, documentation, and generated outputs of this repository. The `Paper Entry` and `Paper Note` columns quoted from `arXiv:2610.05420` v1 and the transcribed $28 \times 28$ matrix from Figure 5 of Kharaghani, Pender, and Suda (`arXiv:2202.01369`) in `make_kps_fig5_matrix()` of [`src/srg_library.py`](src/srg_library.py) are third-party data reproduced with attribution and are not covered by this licence.
