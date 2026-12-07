# No Butson Hadamard matrix BH(19,15) exists

We give a computer-assisted proof that no $19 \times 19$ Butson Hadamard matrix over the 15th roots of unity exists: $\mathrm{BH}(19, 15) = \emptyset$. The proof is backed by exact arithmetic recomputations, linear dual certificates over $\mathbb{F}_5$, verified DRAT proofs, two separately written implementations, and a `nauty`-free orbit-stabiliser double-counting validation.

Full mathematical write-up: [`paper/note.pdf`](paper/note.pdf).

---

## Context and Credit

A Butson Hadamard matrix $H \in \mathrm{BH}(n, q)$ is an $n \times n$ matrix with entries in the group $\Omega_q$ of $q$th roots of unity satisfying $H H^* = n I_n$. In the classification table of P. Lampio, P. Östergård and F. Szöllősi on the Aalto University *Butson Home* wiki, the cell $(19, 15)$ was listed as unknown (`U`) as of its 2026-11-23 update.

The method used here is that of W. Bruzda, D. Czifra, I. Nagy and F. Szöllősi ([arXiv:2611.24322](https://arxiv.org/abs/2611.24322), 2026), who combined cube-root power projections, Gram-graph structure, and finite-field lifting to settle $\mathrm{BH}(16, 15)$ and $\mathrm{BH}(17, 15)$. This work applies their method to order $19$.

---

## Proof Outline

Writing a normal-form $H \in \mathrm{BH}(19, 15)$ as $H = \overline{A} \circ B$ with cube-root projection $A = H^{\circ 5} \in \Omega_3^{19\times 19}$ and fifth-root factor $B = H^{\circ 6} \in \Omega_5^{19\times 19}$, the nonexistence proof proceeds in four steps (detailed in [`paper/note.pdf`](paper/note.pdf)):

1. **Admissible Gram graphs (19 graphs).** Orthogonality of any two rows of $H$ uniquely decomposes into three $3$-cycles and two $5$-cycles ($19 = 3 \cdot 3 + 5 \cdot 2$), forcing $A A^* = 24 I_{19} - 5 J_{19} + 15 M$ for a simple 19-vertex graph $M$ whose edges mark row pairs with inner product $+10$. Using eight exact negative-determinant forbidden induced subgraphs and a cograph/cotree characterisation, exact integer and rational arithmetic shows that out of 127 candidates with $\alpha(M) \le 4$, 43 are positive semidefinite and **19** also satisfy the Eisenstein norm determinant condition—all block-diagonal $K_a + K_b + K_c$ with $\alpha(M) \le 3$ and largest block $a \ge 8$.
2. **No 14 rows with pairwise inner product $+10$.** Exhaustive extension with isomorph rejection classifies all $+10$-cliques of sizes $k = 1, \dots, 14$ (1,220 classes up to monomial equivalence across $k = 1, \dots, 13$) and finds **0** cliques of size $14$ ($a_{\max} = 13$). This eliminates the 6 admissible Gram graphs with $a \ge 14$.
3. **Complete classification of cube-root projections (12 classes, 6 up to conjugation).** Exhaustive clique search in the compatibility graph $\Gamma_-(S)$ across all 415 seeds of sizes $a \in \{8, 9, 10, 11, 12, 13\}$ finds 660,240 completions and **12** projection classes up to monomial equivalence—**6** up to monomial equivalence and conjugation ([`out/n19_projections.txt`](out/n19_projections.txt)): **3** of Gram type `(11, 8)` and **3** of Gram type `(10, 9)`, and **0** for all other 17 admissible Gram graphs. Every equivalence used lifts to a normal-form Butson matrix (Lemma 4.1 and Corollary 4.2 of [`paper/note.pdf`](paper/note.pdf)), so testing one representative per class suffices.
4. **$\mathbb{F}_5$ lifting obstruction (5 linear certificates + 1 refuted 45-variable system).** Every normal-form lift $B$ satisfies a homogeneous $531 \times 342$ linear system over $\mathbb{F}_5$.
   - **Classes 1–5** (ranks 318, 338, 326, 330, 330) are excluded directly by exact $\mathbb{F}_5$ dual certificates ([`certs/step4_gf5_dual_certs.json`](certs/step4_gf5_dual_certs.json)): on a $+10$ row pair, 7 (Class 1) or all 13 (Classes 2–5) coordinates of $I(i,j,0)$ are forced to zero difference, leaving fewer than the mandatory 8 non-zeros.
   - **Class 6** (type `(10, 9)`, rank 304, nullity 38) reduces via 50 forced-zero and 25 linear-relation dual certificates ([`certs/class6_gf5_dual_certs.json`](certs/class6_gf5_dual_certs.json)) to a **45-variable** problem in a 20-dimensional subspace of $\mathbb{F}_5^{45}$ where every row and pairwise difference has exact multiset $\{0^1, 1^2, 2^2, 3^2, 4^2\}$. This system has **0** solutions, established by direct exhaustive search over the 20D subspace ([`second-implementation/step4_audit.py`](second-implementation/step4_audit.py)) and by SAT refutations (Kissat 4.0.4 and CaDiCaL 3.1.0) of two independent CNF encodings with DRAT proofs verified by `drat-trim` ([`certs/class6_rows1to5.drat.bin`](certs/class6_rows1to5.drat.bin) and [`second-implementation/sat/audit_class6.kissat.drat`](second-implementation/sat/audit_class6.kissat.drat)).

---

## How it was checked

- **Two separately written implementations:** Every computational stage for $n = 19$ (Step 2 Gram enumeration, Step 3 classification and completions, Step 4 $\mathbb{F}_5$ ranks, dual-certificate checks, Class 6 exhaustive search, and Class 6 SAT/DRAT refutation) was implemented twice in separate codebases ([`src/`](src/) and [`second-implementation/`](second-implementation/)) and produced identical numbers at every stage. See [`second-implementation/REPORT.pdf`](second-implementation/REPORT.pdf).
- **Exact double counting without `nauty`:** Although the classification programs use `nauty` 2.9.3 for isomorph rejection (with two different graph encodings), completeness and irredundancy of all 1,220 seed classes ($k = 1, \dots, 13$), nonexistence at $k = 14$, and completeness and irredundancy of all 12 final projection classes are validated in [`validation/`](validation/) by exact rational orbit-stabiliser double counting, direct backtracking irredundancy tests, and a separate `nauty`-free completion recount across all 415 seeds (`1/1760` for $a \in \{11, 8\}$, `1/432` for $a \in \{10, 9\}$, `0` for $a \in \{12, 13\}$). See [`validation/REPORT.pdf`](validation/REPORT.pdf).
- **Order-16 control:** Before running $n = 19$, we reproduced the $n = 16$ computation of Bruzda–Czifra–Nagy–Szöllősi ([`src/step1_control_n16.cpp`](src/step1_control_n16.cpp), [`out/step1_control_n16.txt`](out/step1_control_n16.txt)), matching Lemma 2.4 (9 Gram types), Table 1, Proposition 2.6 (14 matrices / 1 class of type `(8, 7, 1)`), and Proposition 2.8 ($\mathbb{F}_5$ rank 240/240).

---

## Verify it yourself

On Linux with Python 3.10+ (standard library only) and `gcc`, run:

```bash
chmod +x verify.sh
./verify.sh
```

`verify.sh` writes only to a temporary directory (never modifying files in the repository) and performs four checks:

1. Verifies SHA-256 checksums of every file against [`CHECKSUMS.sha256`](CHECKSUMS.sha256).
2. Runs [`src/verify_all_certs.py`](src/verify_all_certs.py) to rebuild all six $531 \times 342$ systems over $\mathbb{F}_5$ from [`out/n19_projections.txt`](out/n19_projections.txt), check all 59 dual certificates for Classes 1–5 and all 75 dual certificates for Class 6, and verify the archived CNF/DRAT hashes.
3. Reruns exact Step 2 Gram-graph enumeration ([`second-implementation/step2_audit.py`](second-implementation/step2_audit.py)) and compares byte-for-byte with [`second-implementation/step2_audit.out`](second-implementation/step2_audit.out).
4. Compiles and runs the `nauty`-free double-counting validation ([`validation/count_ext.c`](validation/count_ext.c), [`validation/recount_comp.c`](validation/recount_comp.c), [`validation/validate_nonauty.py`](validation/validate_nonauty.py)) and compares all outputs against the stored files in [`validation/`](validation/).

At the end, `verify.sh` also prints exact commands for optional checks requiring additional tools (`drat-trim` for the two archived DRAT proofs, `numpy` for [`second-implementation/step4_audit.py`](second-implementation/step4_audit.py), `nauty` for full reclassification and the $n = 16$ control, and `pynauty` for [`validation/crosscheck_nauty.py`](validation/crosscheck_nauty.py)).

---

## File Layout

- [`paper/note.pdf`](paper/note.pdf) — Complete mathematical write-up, lemmas, tables, and trusted-computing-base accounting
- [`paper/literature_search_2026-11-30.pdf`](paper/literature_search_2026-11-30.pdf) — Literature search performed on 2026-11-30
- [`verify.sh`](verify.sh) — One-command verification script (Python 3.10+ stdlib and `gcc`)
- [`CHECKSUMS.sha256`](CHECKSUMS.sha256) — SHA-256 checksums for all files in the tree
- [`src/`](src/) — Programs of the primary implementation (Steps 1–4 and certificate checker)
- [`out/`](out/) — Stored outputs of the primary implementation, including [`out/n19_projections.txt`](out/n19_projections.txt) and [`out/step2_admissible_M.json`](out/step2_admissible_M.json)
- [`certs/`](certs/) — $\mathbb{F}_5$ dual certificates ([`certs/step4_gf5_dual_certs.json`](certs/step4_gf5_dual_certs.json), [`certs/class6_gf5_dual_certs.json`](certs/class6_gf5_dual_certs.json)), Class 6 CNF ([`certs/class6_rows1to5.cnf`](certs/class6_rows1to5.cnf)), and Kissat binary DRAT proof ([`certs/class6_rows1to5.drat.bin`](certs/class6_rows1to5.drat.bin))
- [`logs/`](logs/) — Solver and `drat-trim` verification logs for [`certs/class6_rows1to5.cnf`](certs/class6_rows1to5.cnf)
- [`second-implementation/`](second-implementation/) — Separately written programs, outputs, second Class 6 CNF and Kissat DRAT proof ([`second-implementation/sat/audit_class6.kissat.drat`](second-implementation/sat/audit_class6.kissat.drat)), re-run logs ([`second-implementation/rerun/`](second-implementation/rerun/)), and report ([`second-implementation/REPORT.pdf`](second-implementation/REPORT.pdf))
- [`validation/`](validation/) — `nauty`-free orbit-stabiliser double-counting programs, outputs, optional `pynauty` comparison, and report ([`validation/REPORT.pdf`](validation/REPORT.pdf))
- [`LICENSE`](LICENSE) — MIT licence

---

## Status

This is a **computer-assisted proof**. It is **not formalised in a proof assistant** and has **not been peer reviewed**. A literature search on 2026-11-30 found no earlier proof or claim of this case (see [`paper/literature_search_2026-11-30.pdf`](paper/literature_search_2026-11-30.pdf)).

---

## References

1. W. Bruzda, D. Czifra, I. Nagy, and F. Szöllősi, *Power projections, Gram structures, and finite-field lifting of Butson Hadamard matrices*, [arXiv:2611.24322](https://arxiv.org/abs/2611.24322) (2026).
2. P. H. J. Lampio, P. R. J. Östergård, and F. Szöllősi, *Orderly generation of Butson Hadamard matrices*, Math. Comp. **89** (2020), 313–331 ([arXiv:1707.02287](https://arxiv.org/abs/1707.02287)), and the Aalto University *Butson Home* wiki, [*Matrices up to monomial equivalence*](https://wiki.aalto.fi/spaces/Butson/pages/120482304/Matrices+up+to+monomial+equivalence).
3. T. Y. Lam and K. H. Leung, *On vanishing sums of roots of unity*, J. Algebra **224** (2000), 91–109.
4. B. D. McKay and A. Piperno, *Practical graph isomorphism, II*, J. Symbolic Comput. **60** (2014), 94–112 (`nauty` 2.9.3).
5. M. J. H. Heule, W. A. Hunt, Jr., and N. Wetzler, *Trimming while checking clausal proofs*, FMCAD 2013 (`drat-trim`, commit `2e3b2dc0`).

---

## Licence

MIT License — see [`LICENSE`](LICENSE).
