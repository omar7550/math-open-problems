# Balanced weighing matrices with parameters (25,16,10)

A balanced weighing matrix with parameters $(25,16,10)$ exists: a $25 \times 25$ matrix $M$ over $\{0, 1, -1\}$ with $M M^{\top} = 16 I$ whose non-zero positions form a symmetric $2$-$(25,16,10)$ design, certified by a Lean 4 proof ([`lean/BalancedWeighing25.lean`](lean/BalancedWeighing25.lean), Lean 4.33.1 with Mathlib, `leanchecker` exit 0, axioms `propext`, `Classical.choice`, `Quot.sound`) and by exact integer checks. Exhaustive computer searches over all 78 symmetric $2$-$(25,16,10)$ designs, carried out with two separately written implementations that agree on every design and produce no proof objects, find that exactly one design carries such a matrix, and that there are 16 such matrices up to permutations and negations of rows and columns, 8 if transposition is also allowed. None of the 16 matrices lifts to a regular cover over $\mathbb{Z}_{10}$ or $D_5$ (32 SAT refutations with DRAT proofs checked by `drat-trim`), so this construction gives no elliptic semiplane with 250 points and no 16-regular graph of girth 6 on 500 vertices.

Full mathematical write-up: [`paper/note.pdf`](paper/note.pdf).

---

## Example Matrix

One of the 16 class representatives (`d25_02#s1` in [`data/bw25_classes.jsonl`](data/bw25_classes.jsonl), identical to the matrix formalised in [`lean/BalancedWeighing25.lean`](lean/BalancedWeighing25.lean) and [`data/d25_signed0.jsonl`](data/d25_signed0.jsonl)), supported on the complement of design 2 of Spence's list (`|Aut| = 8`, self-dual):

```text
000000000++++++++++++++++
000+--++-000000+--+-+-+-+
000+++++++-+--+000000+--+
0+-00+-++00+-+-00-+-+00+-
0++00---++-00-+-+00-+-+00
0-+++00+-00+-+--++-00-+00
0+++-00--+-+-00+-00+-00+-
0+--+--00+-00+-+-+-0000-+
0--+++-00+--+0000-++--+00
+0+0+0-+-++0+0+0---0+0-0-
+0-0-0+-++++0+0-0--+0-0-0
-0++0--0+0+++0---0+0-+0-0
-0--0++0-+0++-0--+0-00+0-
-0+-++0-00+0-+++0-0--0+-0
-0-+--0+0+0-0++0+0---+00-
-+00-+-+00+--0+--+0+0-00+
--00+-+-0+0--+0--0+0+0-+0
+-0-0-0++++0--0+0++0--00-
++0+0+0--++-00-0+++-00--0
-+0++0+0+0+-0--+00-++0+0-
--0--0-0-+00---0+-0+++0-0
-+-0+-00-0++0-00+-00---++
--+0-+00++00+0-+00--0--++
+--+00--00+0--00-0--0++++
+++-00++0+0-00--0-00-++++
```

---

## Context and Credit

A balanced weighing matrix with parameters $(v, k, \lambda)$ — equivalently a balanced generalized weighing matrix $\mathrm{BGW}(v, k, \lambda; \mathbb{Z}_2)$ — is a $v \times v$ matrix $M$ with entries in $\{0, 1, -1\}$ satisfying $M M^{\top} = k I_v$ (and hence $M^{\top} M = k I_v$) whose support $|M|$ is the incidence matrix of a symmetric $2$-$(v, k, \lambda)$ design. Equivalently, it is a balanced $\mathbb{Z}_2$-signing of that design. When a symmetric $2$-$(25,16,10)$ design admits a regular cover over a group $G$ of order $\lambda = 10$ (an elliptic semiplane on 250 points, whose Levi graph is a 16-regular bipartite graph of girth 6 on 500 vertices), composing the voltage assignment with the unique surjection $G \to \mathbb{Z}_2$ produces a balanced $\mathbb{Z}_2$-signing.

The $\mathrm{GF}(2)$ parity conditions used here are equation (3.2) of W. de Launey, *"Signing balanced incomplete block designs over the group of order two"*, *J. Combin. Math. Combin. Comput.* **11** (1992), 73–82, and searching inside their linear solution space (which has dimension 75 beyond a spanning-tree gauge for every one of the 78 designs) is the approach described there. The 78 symmetric $2$-$(25,16,10)$ designs are the complements of the 78 symmetric $2$-$(25,9,3)$ designs enumerated by R. H. F. Denniston (1982) and verified by E. Spence, whose file of the 40 designs with non-trivial automorphism group is included in [`data/spence_25-9-3.txt`](data/spence_25-9-3.txt). That file is E. Spence's published list, reproduced unchanged for convenience; it is his work and is not covered by the licence of this repository.

---

## How it was checked

- **Existence (Lean 4 and exact integer arithmetic).** [`lean/BalancedWeighing25.lean`](lean/BalancedWeighing25.lean) proves `BalancedWeighing25.exists_balanced_weighing_matrix_25_16_10`, stating the full definition for both rows and columns (entries in $\{0, 1, -1\}$, $M M^{\top} = 16 I$, $M^{\top} M = 16 I$, row and column weight 16, pairwise row and column intersection 10). The six finite decidable lemmas use `decide +kernel`, with no `sorry`, no `native_decide`, and no custom axioms. Building with Lean 4.33.1 + Mathlib exits 0 ([`lean/build.log`](lean/build.log)), `leanchecker` exits 0 ([`lean/leanchecker.log`](lean/leanchecker.log)), and `#print axioms` reports only `[propext, Classical.choice, Quot.sound]` ([`lean/axioms.log`](lean/axioms.log)). All 64 signings and 16 class representatives are also verified in exact integer arithmetic.
- **The 78 symmetric designs.** We generated all 78 symmetric $2$-$(25,9,3)$ designs from the 36 derived $2$-$(9,3,2)$ designs ([`src/gen_derived.py`](src/gen_derived.py), [`src/ext25.c`](src/ext25.c), [`src/gen25.py`](src/gen25.py)) and checked the resulting list of 78 complementary $2$-$(25,16,10)$ designs ([`data/d25.jsonl`](data/d25.jsonl)) against Denniston's and Spence's counts, duality closure (22 self-dual, 28 dual pairs), Spence's 40 non-trivial-group matrices, and an exact 36-equation mass formula ([`src/d1_controls.py`](src/d1_controls.py), [`logs/d1_controls.log`](logs/d1_controls.log)), and independently verified all 78 matrices, automorphism group orders, and canonical forms with `dreadnaut` ([`second-implementation/src/check_designs.py`](second-implementation/src/check_designs.py)). Completeness of the list of 78 rests on Denniston (1982) and Spence.
- **Exhaustive signing search across all 78 designs (two separately written implementations, no proof objects).**
  - *First implementation* ([`src/rowsearch_prep.py`](src/rowsearch_prep.py), [`src/rowsearch.c`](src/rowsearch.c), [`src/rowsearch2.c`](src/rowsearch2.c)): row-oriented exhaustive search inside de Launey's 75-dimensional $\mathrm{GF}(2)$ parity solution space, run across all 78 designs with two programs and at least two distinct BFS gauge trees per design, checked on planted permuted copies of design 2, with inputs checked separately ([`src/check_inputs.py`](src/check_inputs.py)) and level-by-level survivor counts matched between the two programs ([`src/compare_runs.py`](src/compare_runs.py), [`logs/compare_runs.log`](logs/compare_runs.log)). CryptoMiniSat 5.18 additionally confirms 26 of the 78 designs (23 monolithic, 3 via complete cube sets; see [`paper/note.pdf`](paper/note.pdf), section 4.5).
  - *Second implementation* ([`second-implementation/src/bw25_colsolve.c`](second-implementation/src/bw25_colsolve.c)): standalone column-oriented C solver with a star-DFS gauge tree rooted at a column and its own 400-bit $\mathrm{GF}(2)$ elimination, validated on design 2 (64 signings) and 6 planted controls, and run across all 78 designs (7.187 trillion candidates; [`second-implementation/out/check_d_summary.tsv`](second-implementation/out/check_d_summary.tsv)). Both implementations agree on all 78 designs: 64 gauge-distinct signings for design 2, and 0 for the other 77.
- **Equivalence classes (16 and 8).** Classified independently by double-cover graph canonical forms with `nauty` (`labelg`, [`src/bw_classes.py`](src/bw_classes.py)) and by explicit action of the verified automorphism group ($|\mathrm{Aut}(D)| = 8$) and full duality group ($|\mathrm{Aut}(D) \cup \mathrm{AntiAut}(D)| = 16$) on the 64 signings ([`second-implementation/src/check_design2.py`](second-implementation/src/check_design2.py)): 16 orbits of size 4 under signed permutations, pairing into 8 orbits of size 8 when transposition is allowed (0 self-transpose).
- **Non-existence of lifts to $\mathbb{Z}_{10}$ and $D_5$.** All 32 lift instances (16 class representatives $\times$ $\{\mathbb{Z}_{10}, D_5\}$) are UNSAT with `kissat` 4.0.4 and DRAT proofs verified by `drat-trim` ([`out/lift_all.jsonl`](out/lift_all.jsonl)); `cadical` 3.1.0 confirms 13 of 16 for $\mathbb{Z}_{10}$ and 14 of 16 for $D_5$ within its limits. The second implementation independently regenerated 4 instances (exact CNF SHA-256 match) and checked 4 instances with a separately written half-size coset encoder on a different spanning tree without symmetry breaking ([`second-implementation/src/lift_encode_coset.py`](second-implementation/src/lift_encode_coset.py), [`second-implementation/out/check_e_results.jsonl`](second-implementation/out/check_e_results.jsonl)): all 8 UNSAT with DRAT proofs verified by `drat-trim`.

---

## Verify it yourself

On Linux with Python 3.10+ (standard library only) and `gcc`, run:

```bash
chmod +x verify.sh
./verify.sh
```

`verify.sh` writes only to a temporary directory (leaving all repository files untouched) and performs four checks:

1. Verifies SHA-256 checksums of every file against [`CHECKSUMS.sha256`](CHECKSUMS.sha256).
2. Checks in exact integer arithmetic that all 16 class representatives ([`data/bw25_classes.jsonl`](data/bw25_classes.jsonl), [`data/d25_02_reps.jsonl`](data/d25_02_reps.jsonl), [`data/d25_02_reps_E2.jsonl`](data/d25_02_reps_E2.jsonl)) and all 64 signings ([`data/d25_02_signings_E2.jsonl`](data/d25_02_signings_E2.jsonl), [`data/d25_02_signings.jsonl`](data/d25_02_signings.jsonl)) satisfy $M M^{\top} = M^{\top} M = 16 I$ with support equal to design 2, and decodes the packed bit tables of [`lean/BalancedWeighing25.lean`](lean/BalancedWeighing25.lean) to confirm that the formalised matrix equals `d25_02#s1` (one of the 16 representatives and one of the 64 signings).
3. Verifies in exact integer arithmetic that all 78 matrices in [`data/d25.jsonl`](data/d25.jsonl) are symmetric $2$-$(25,16,10)$ designs (both row and column weights 16 and pairwise intersections 10).
4. Compiles the second implementation ([`second-implementation/src/bw25_colsolve.c`](second-implementation/src/bw25_colsolve.c)) and runs it on design 2 (checking that it prints `solutions=64`) and on design 1 (checking that it prints `solutions=0`).

At the end, `verify.sh` prints the exact commands for optional checks requiring additional tools: Lean 4 build and `leanchecker`, the full run of `bw25_colsolve.c` over all 78 designs (with expected duration), DRAT replay of the lift refutations with `kissat` and `drat-trim`, and canonical-form / group-action checks with `nauty` (`dreadnaut` / `labelg`).

---

## File Layout

- [`paper/note.pdf`](paper/note.pdf) — Complete mathematical write-up, census of all 78 designs, evidence table, and caveats
- [`paper/literature_search.pdf`](paper/literature_search.pdf) — Literature search performed on 2026-11-30
- [`verify.sh`](verify.sh) — One-command verification script (Python 3.10+ stdlib and `gcc`)
- [`CHECKSUMS.sha256`](CHECKSUMS.sha256) — SHA-256 checksums for every file in the tree
- [`lean/`](lean/) — Lean 4 existence proof ([`lean/BalancedWeighing25.lean`](lean/BalancedWeighing25.lean)) and its build, `leanchecker`, and axiom logs
- [`data/`](data/) — The 78 designs ([`data/d25.jsonl`](data/d25.jsonl)), the 64 signings of design 2 ([`data/d25_02_signings_E2.jsonl`](data/d25_02_signings_E2.jsonl), [`data/d25_02_signings.jsonl`](data/d25_02_signings.jsonl)), the 16 class representatives ([`data/bw25_classes.jsonl`](data/bw25_classes.jsonl), [`data/d25_02_reps.jsonl`](data/d25_02_reps.jsonl), [`data/d25_02_reps_E2.jsonl`](data/d25_02_reps_E2.jsonl)), the Lean-certified matrix ([`data/d25_signed0.jsonl`](data/d25_signed0.jsonl)), derived designs ([`data/t932.jsonl`](data/t932.jsonl)), Spence's 40 designs ([`data/spence_25-9-3.txt`](data/spence_25-9-3.txt)), and supporting data
- [`src/`](src/) — Programs of the first implementation (design generation and controls, GF(2) parity filter, SAT encoders, row-oriented exhaustive search, canonical-form classification, Lean generator, and lift encoder)
- [`second-implementation/`](second-implementation/) — Separately written programs ([`second-implementation/src/`](second-implementation/src/)), stored outputs ([`second-implementation/out/`](second-implementation/out/)), and report ([`second-implementation/REPORT.pdf`](second-implementation/REPORT.pdf))
- [`out/`](out/) — Supporting result tables and hashes: census ([`out/census.tsv`](out/census.tsv)), lift results and CNF SHA-256 hashes ([`out/lift_all.jsonl`](out/lift_all.jsonl)), GF(2) dimensions ([`out/gf2_d25.jsonl`](out/gf2_d25.jsonl)), row-search status and prep summaries, cube progress, and class tables
- [`logs/`](logs/) — Control, cross-run comparison, and planted-control logs
- [`LICENSE`](LICENSE) — MIT licence

---

## Status

To our knowledge no balanced weighing matrix with these parameters appears in the literature. The case is undecided in Table 3.2 of de Launey's 1987 thesis and absent from the lists of Jungnickel and Kharaghani (2004) and Kharaghani, Pender and Suda (2022). One source that could be relevant, Gibbons and Mathon, *Ars Combinatoria* 23A (1987), could not be consulted. See [`paper/literature_search.pdf`](paper/literature_search.pdf) for the full record of sources checked and not accessed.

This work is **computer-assisted**: the existence statement is formalised in Lean ([`lean/BalancedWeighing25.lean`](lean/BalancedWeighing25.lean)), while the classification across the 78 designs is not formalised in a proof assistant and has no proof objects for its negative verdicts. It has **not been peer reviewed**.

---

## References

1. W. de Launey, *$(O,G)$-designs and applications*, PhD thesis, University of Sydney (1987), Table 3.2.
2. W. de Launey, *Signing balanced incomplete block designs over the group of order two*, J. Combin. Math. Combin. Comput. **11** (1992), 73–82.
3. R. H. F. Denniston, *Enumeration of symmetric designs $(25,9,3)$*, Annals of Discrete Mathematics **15** (1982), 111–127.
4. E. Spence, *Symmetric $2$-$(25,9,3)$ designs* (online catalogue of the 40 designs with non-trivial automorphism group and summary of all 78).
5. D. Jungnickel and H. Kharaghani, *Balanced generalized weighing matrices and their applications*, Le Matematiche **59** (2004), 225–261.
6. H. Kharaghani, T. Pender, and S. Suda, *A family of balanced generalized weighing matrices*, Combinatorica **42** (2022), 881–894 ([arXiv:2103.04583](https://arxiv.org/abs/2103.04583)).
7. P. B. Gibbons and R. Mathon, *Group signings of symmetric balanced incomplete block designs*, Ars Combinatoria **23A** (1987), 123–134 (not consulted directly).
8. R. Ben-Av, G. Dula, A. Goldberger, I. Kotsireas, and Y. Strassler, *New weighing matrices via partitioned group actions*, Discrete Math. **347** (2024), 113908.
9. B. D. McKay and A. Piperno, *Practical graph isomorphism, II*, J. Symbolic Comput. **60** (2014), 94–112 (`nauty`).
10. M. J. H. Heule, W. A. Hunt, Jr., and N. Wetzler, *Trimming while checking clausal proofs*, FMCAD 2013 (`drat-trim`).

---

## Licence

MIT License — see [`LICENSE`](LICENSE). The licence covers the programs, data and text produced for this work; [`data/spence_25-9-3.txt`](data/spence_25-9-3.txt) is third-party data (see *Context and Credit*).
