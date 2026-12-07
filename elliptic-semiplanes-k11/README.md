# No elliptic semiplane with k = 11 on 115 points exists

We give a computational proof that none of the 1,106 symmetric $2$-$(23,11,5)$ designs admits a 5-fold cover whose incidence graph has girth 6 for arbitrary permutation voltages in $S_5$, so no elliptic semiplane with $k = 11$ on 115 points exists. Combined with the published exclusions of the projective plane of order 10 (Lam, Thiel, and Swiercz 1989) and of symmetric configurations $112_{11}$ (Kaski and Östergård 2008), every elliptic semiplane with $k = 11$ has 120 or 121 points. The computation is backed by hand-proved reductions, two SAT solvers (`kissat` 4.0.4 and `CaDiCaL` 3.1.0), `drat-trim`-verified proofs for all 1,106 instances with logged CNF SHA-256 hashes ([`out/results_drat_full.jsonl`](out/results_drat_full.jsonl)), a second formulation on 267 designs, a separately written second implementation on 40 designs, and an exact-count control reproducing 864 solutions.

Full mathematical write-up: [`paper/note.pdf`](paper/note.pdf).

---

## Context and Credit

A symmetric configuration $n_k$ has $n$ points and $n$ lines, $k$ points on each line, $k$ lines through each point, and at most one line through any two points; its incidence graph is a $k$-regular bipartite graph of girth at least 6 on $2n$ vertices. The motivation for this work is the $(11,6)$-cage problem: the smallest known 11-regular graph of girth 6 has 240 vertices, and a 115-point elliptic semiplane would have given an 11-regular girth-6 graph on 230 vertices. **This result does not change the bounds $226 \le n(11,6) \le 240$** (the lower bound $n(11,6) \ge 226$ follows from Biggs and Ito 1980 together with Kaski and Östergård 2008).

In an elliptic semiplane with line size $k = 11$ on $n$ points, each point is collinear with $k(k-1) = 110$ others, so parallel classes have size $m = n - 110$. Because $m$ divides $n = 110 + m$, it divides 110, and two distinct point classes share $m$ quotient blocks, so $m \le 11$. Hence $m \in \{1, 2, 5, 10, 11\}$, corresponding to $n \in \{111, 112, 115, 120, 121\}$. The cases $m = 1$ ($n = 111$, projective plane of order 10) and $m = 2$ ($n = 112$, symmetric configuration $112_{11}$) are excluded in the literature; eliminating $m = 5$ ($n = 115$) leaves $n = 120$ and $n = 121$ as the only possible orders.

**Credit and third-party data:**
- The classification of the 1,106 symmetric $2$-$(23,11,5)$ designs is E. Spence's ([`hadamard.php`](https://www.maths.gla.ac.uk/~es/hadamard/hadamard.php), [`23-11-5.gz`](https://www.maths.gla.ac.uk/~es/symmdes/23-11-5.gz)); the 60 Hadamard matrices of order 24 from which we rebuilt [`data/designs_23_11_5.jsonl`](data/designs_23_11_5.jsonl) are from N. J. A. Sloane's library ([`neilsloane.com/hadamard`](http://neilsloane.com/hadamard/)). Spence's 78 strongly regular graphs $\mathrm{srg}(45,12,3,3)$ ([`srgraphs.php`](https://www.maths.gla.ac.uk/~es/srgraphs.php)) were used in the Mathon control attempt.
- The five $(56,11,2)$ biplanes and smaller control biplanes used in the negative-control GF(2) check come from G. Royle's biplane list (archived copy of 2008).
- The control objects—Baker's elliptic semiplane $45_7$ on 45 points and the affine/projective plane of order 5—are classical.
- Third-party raw input files (Sloane's Hadamard matrices, Spence's raw files, and Royle's raw biplane text files) are cited by URL rather than redistributed. The derived design catalogue [`data/designs_23_11_5.jsonl`](data/designs_23_11_5.jsonl) and the incidence matrices embedded inside [`cert/biplanes/`](cert/biplanes/) are reproduced from those third-party sources with attribution and are not claimed under this repository's MIT licence.

---

## How it was checked

Every claim in [`paper/note.pdf`](paper/note.pdf) is categorised below by its basis and evidence (corresponding to rows 1 to 10 of the table in [`paper/note.pdf`](paper/note.pdf)):

| # | Statement | Basis | Evidence |
|---|---|---|---|
| 1 | An elliptic semiplane with $k = 11$ on 115 points is equivalent to a 5-fold girth-6 cover of a symmetric $2$-$(23,11,5)$ design; voltages normalise to the identity on a spanning tree | Lemmas 1 and 2 of [`paper/note.pdf`](paper/note.pdf) | Proved by hand |
| 2 | There are 1,106 isomorphism classes of symmetric $2$-$(23,11,5)$ designs (points and blocks distinguished) | Literature (Spence; 60 Hadamard matrices of order 24) | Rebuilt in [`data/designs_23_11_5.jsonl`](data/designs_23_11_5.jsonl) (58 self-dual, 524 dual pairs; 909 trivial and 197 non-trivial automorphism groups matching Spence's distribution); matched exactly to Spence's full catalogue in [`second-implementation/REPORT.pdf`](second-implementation/REPORT.pdf) |
| 3 | None of the 1,106 designs has a girth-6 5-fold cover with $S_5$ voltages | SAT, encoder A ([`src/cover_sat.py`](src/cover_sat.py)) | `kissat` 4.0.4: 1,106 UNSAT. `CaDiCaL` 3.1.0, same CNF: 1,106 UNSAT. `kissat` + `drat-trim`: all 1,106 VERIFIED in [`out/results_drat_full.jsonl`](out/results_drat_full.jsonl) with logged CNF SHA-256 hashes (proof files, 9.3 GB total, were not kept; 213 designs had also been checked in an earlier pass). Second formulation, encoder B ([`src/cover_naive.py`](src/cover_naive.py)): 267 designs, all UNSAT. Separately written second implementation ([`second-implementation/REPORT.pdf`](second-implementation/REPORT.pdf)): 40 designs, all UNSAT |
| 4 | None of the 1,106 designs has a $\mathbb{Z}_5$ voltage lift of girth 6 | Implied by row 3; also run separately | `kissat`: 1,106 UNSAT; `drat-trim` VERIFIED for all 1,106 ([`out/results_drat.jsonl`](out/results_drat.jsonl)) |
| 5 | On $J_5$ with fibres of size 5, in the modes and normalisations tested, encoders A and B return the exact known number of solutions | Exact count ([`src/validate_encoders.py`](src/validate_encoders.py)) | 864 solutions = brute-force count without SAT = theoretical count from the uniqueness of the plane of order 5 ([`out/validate_encoders.json`](out/validate_encoders.json), [`out/naive_controls.jsonl`](out/naive_controls.jsonl), [`out/second_controls.jsonl`](out/second_controls.jsonl)) |
| 6 | **Control (known result):** none of the five $(56,11,2)$ biplanes has a $\mathbb{Z}_2$ signing satisfying the pair equations, reproducing Kaski and Östergård (2008) that no $112_{11}$ exists | Linear algebra over $\mathrm{GF}(2)$ ([`src/biplane_gf2.py`](src/biplane_gf2.py)) | Five explicit inconsistency certificates (27, 29, 17, 17, and 9 point pairs summing to $0 = 1$) in [`cert/biplanes/`](cert/biplanes/), re-checked by the second implementation; negative control only, not a claimed result |
| 7 | No $117_{11}$ has $\mathbb{Z}_{39}$ or $\mathbb{Z}_{13} : \mathbb{Z}_3$ acting semiregularly with 3 orbits, for the three orbit matrices treated here (the other orbit matrices were refuted in earlier work by the same authors) | SAT, cube-and-conquer ([`src/orbit_eo.py`](src/orbit_eo.py)) | 173 cubes (`[[5,3,3],[3,5,3],[3,3,5]]` for $\mathbb{Z}_{39}$, and `[[5,4,2],[4,2,5],[2,5,4]]`, `[[5,3,3],[3,5,3],[3,3,5]]` for $\mathbb{Z}_{13} : \mathbb{Z}_3$), each UNSAT with `kissat` (`drat-trim` VERIFIED) and `CaDiCaL` ([`out/cc117_drat.jsonl`](out/cc117_drat.jsonl), [`out/cc117_cadical.jsonl`](out/cc117_cadical.jsonl)) |
| 8 | No $115_{11}$ has $\mathbb{Z}_{55}$ acting with point orbits 55, 55, 5 | Lemma 3 + SAT ([`src/zpm_action.py`](src/zpm_action.py)) | `kissat` UNSAT, `drat-trim` VERIFIED (7.2 MB); `CaDiCaL` UNSAT; UNSAT without multiplier normalisation ([`out/zpm/`](out/zpm/)) |
| 9 | No $115_{11}$ has an automorphism of order 23 | Semiregularity + counting filter (7 orbit matrices, [`src/orbit_matrices.py`](src/orbit_matrices.py)) + SAT | 49 cubes, each UNSAT with `kissat` (`drat-trim` VERIFIED) and `CaDiCaL` ([`out/cc115_z23.jsonl`](out/cc115_z23.jsonl), [`out/cc115_z23_cadical.jsonl`](out/cc115_z23_cadical.jsonl)) |
| 10 | **Open:** automorphism of order 11 of a $115_{11}$ | Lemma 4 reduces the case to one SAT instance ([`src/zp_fixed.py`](src/zp_fixed.py)) | **UNKNOWN** (see [What is open](#what-is-open) below) |

A DRAT check certifies unsatisfiability of a CNF file; correspondence between the CNF and the geometric problem rests on the hand-proved reductions, the exact-count and positive controls (Baker's $45_7$ on $\mathrm{PG}(3,2)$ and 864 on $J_5$), the prefix-relaxation probe ([`out/relaxation_probe.jsonl`](out/relaxation_probe.jsonl)), encoder B, and the separately written second implementation ([`second-implementation/REPORT.pdf`](second-implementation/REPORT.pdf)).

---

## Verify it yourself

On Linux with Python 3.10+ (standard library only), run:

```bash
chmod +x verify.sh
./verify.sh
```

`verify.sh` writes only to a temporary directory (never modifying files in the repository) and performs five checks:

1. Verifies SHA-256 checksums of every file against [`CHECKSUMS.sha256`](CHECKSUMS.sha256).
2. Verifies that [`data/designs_23_11_5.jsonl`](data/designs_23_11_5.jsonl) contains 1,106 valid symmetric $2$-$(23,11,5)$ designs (and valid duals) that are pairwise distinct as matrices.
3. Verifies that [`out/results_drat_full.jsonl`](out/results_drat_full.jsonl) has 1,106 records covering all 1,106 distinct designs, each UNSAT with `drat-verified` and a distinct CNF SHA-256 hash.
4. Regenerates the CNFs of `d0001`, `d1106`, and 20 designs chosen with fixed seed `20261130` using [`src/cover_sat.py`](src/cover_sat.py), and checks that every regenerated CNF matches its logged SHA-256 in [`out/results_drat_full.jsonl`](out/results_drat_full.jsonl) byte-for-byte.
5. Re-checks all five $(56,11,2)$ GF(2) biplane inconsistency certificates (and the 10 additional control certificates) in [`cert/biplanes/`](cert/biplanes/) using pure Python ([`src/biplane_gf2.py`](src/biplane_gf2.py)).

At the end, `verify.sh` prints commands for optional checks requiring external tools (`kissat` and `drat-trim` for replaying the full 1,106-design proof sweep or a single design, `kissat`/`cadical`/`numpy` for positive controls and exact counts, and `nauty`'s `labelg` for the colour-preserving isomorphism check of the 1,106 designs).

---

## File Layout

- [`paper/note.pdf`](paper/note.pdf) — Complete mathematical write-up, proofs of Lemmas 1–4, evidence tables, caveats, and summary of what was not done
- [`verify.sh`](verify.sh) — One-command verification script (Linux, Python 3.10+ stdlib only)
- [`CHECKSUMS.sha256`](CHECKSUMS.sha256) — SHA-256 checksums for all files in the tree
- [`data/`](data/) — The 1,106 symmetric $2$-$(23,11,5)$ designs ([`data/designs_23_11_5.jsonl`](data/designs_23_11_5.jsonl)), control designs ([`data/controls.jsonl`](data/controls.jsonl), [`data/j5.jsonl`](data/j5.jsonl)), and sample design-id lists
- [`src/`](src/) — Primary encoders, drivers, design builder, GF(2) biplane checker, algebraic condition checker, cube-and-conquer solvers, independent graph verifier, and summary script
- [`sizing/`](sizing/) — Cube-sampling driver ([`sizing/sizing_driver.py`](sizing/sizing_driver.py)) for the open order-11 instance
- [`out/`](out/) — Logged result tables, including [`out/results_drat_full.jsonl`](out/results_drat_full.jsonl), [`out/results_covers.jsonl`](out/results_covers.jsonl), [`out/results_drat.jsonl`](out/results_drat.jsonl), [`out/second_all.jsonl`](out/second_all.jsonl), [`out/cc117_drat.jsonl`](out/cc117_drat.jsonl), [`out/cc115_z23.jsonl`](out/cc115_z23.jsonl), [`out/zpm/`](out/zpm/), [`out/zpfixed/`](out/zpfixed/) (including [`out/zpfixed/order11_sizing.cubes.jsonl`](out/zpfixed/order11_sizing.cubes.jsonl)), and [`out/summary.txt`](out/summary.txt)
- [`cert/`](cert/) — Self-contained GF(2) inconsistency certificates for the biplane negative control ([`cert/biplanes/`](cert/biplanes/))
- [`witness/`](witness/) — Verified control witnesses (Baker's $45_7$, $48_7$, and $120_{11}$ on 240 vertices)
- [`logs/`](logs/) — Run log of the full 1,106-design certified DRAT sweep ([`logs/sweep_sm_free_drat_full.log`](logs/sweep_sm_free_drat_full.log))
- [`second-implementation/`](second-implementation/) — Report of the separately written second implementation and verification ([`second-implementation/REPORT.pdf`](second-implementation/REPORT.pdf))
- [`LICENSE`](LICENSE) — MIT licence

---

## Status

Two literature searches in November 2026 found no earlier decision on the existence of an elliptic semiplane with k = 11 on 115 points; the parameters pass the Bose-Connor conditions. The result is computer-assisted, is not formalised in a proof assistant, and has not been peer reviewed.

---

## What is open

- **Automorphism of order 11 of a $115_{11}$:** Lemma 4 in [`paper/note.pdf`](paper/note.pdf) reduces this to one SAT instance of 116,080 variables and 352,969 clauses ([`src/zp_fixed.py`](src/zp_fixed.py)). Neither `kissat` (4.3 minutes) nor `CaDiCaL` (18.3 minutes) returned a verdict, and 4 cubes timed out at 100 s each ([`out/zpfixed/`](out/zpfixed/)). Splitting on the 504 normal-form base lines of $\Lambda_1$, a sizing run ([`sizing/sizing_driver.py`](sizing/sizing_driver.py), [`out/zpfixed/order11_sizing.cubes.jsonl`](out/zpfixed/order11_sizing.cubes.jsonl)) solved 8 sample cubes (indices 50, 113, 176, 239, 302, 365, 428, 491) with `kissat`: all 8 were UNSAT in 450 to 869 s each (mean 681 s, no proofs produced), projecting about 95 core-hours for all 504 cubes. The other 496 cubes were not run, so the case remains open.
- **Semiregular $\mathbb{Z}_5$ action on $115_{11}$ with orbit-matrix entries equal to 2:** not searched (see the structural condition in [`paper/note.pdf`](paper/note.pdf)).
- **Symmetric configurations $115_{11}$ that are not elliptic semiplanes, and the orders 114, 116, 118 and 119:** not treated here.

---

## References

1. C. W. H. Lam, L. Thiel, and S. Swiercz, *The non-existence of finite projective planes of order 10*, Canad. J. Math. **41** (1989), 1117–1123.
2. P. Kaski and P. R. J. Östergård, *There are exactly five biplanes with $k = 11$*, J. Combin. Des. **16** (2008), 117–127.
3. N. L. Biggs and T. Ito, *Graphs with even girth and small excess*, Math. Proc. Cambridge Philos. Soc. **88** (1980), 1–10.
4. P. Dembowski, *Finite Geometries*, Springer, 1968.
5. D. Jungnickel, *On automorphism groups of divisible designs*, Canad. J. Math. **34** (1982), 257–297 (Prop. 1.8, Bose–Connor conditions).
6. M. Buratti and D. R. Stinson, *New results on modular Golomb rulers, optical orthogonal codes and related structures*, Ars Math. Contemp. **20** (2021) ([arXiv:2007.01908](https://arxiv.org/abs/2007.01908)), Theorem 2.3(9) and Table 1.
7. E. Spence, *Hadamard matrices and symmetric $2$-$(23,11,5)$ designs* ([`hadamard.php`](https://www.maths.gla.ac.uk/~es/hadamard/hadamard.php), [`23-11-5.gz`](https://www.maths.gla.ac.uk/~es/symmdes/23-11-5.gz)) and *Strongly regular graphs* ([`srgraphs.php`](https://www.maths.gla.ac.uk/~es/srgraphs.php)).
8. N. J. A. Sloane, *A Library of Hadamard Matrices* ([`neilsloane.com/hadamard`](http://neilsloane.com/hadamard/)).
9. B. D. McKay and A. Piperno, *Practical graph isomorphism, II*, J. Symbolic Comput. **60** (2014), 94–112 (`nauty`: `labelg`, `dreadnaut`).
10. M. J. H. Heule, W. A. Hunt, Jr., and N. Wetzler, *Trimming while checking clausal proofs*, FMCAD 2013 ([`drat-trim`](https://github.com/marijnheule/drat-trim)).

---

## Licence

MIT License — see [`LICENSE`](LICENSE) (applies to the code, documentation, and generated outputs of this repository; third-party mathematical catalogues cited above remain attributed to their original authors).
