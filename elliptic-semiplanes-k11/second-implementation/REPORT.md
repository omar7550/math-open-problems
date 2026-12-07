# Second implementation and verification report (2026-11-30)

This document records a separately written implementation and check of the main claim that no elliptic semiplane with k = 11 on 115 points exists (rows 1 to 6 of the table in [`paper/note.md`](../paper/note.md)).

| Task | Verdict | Evidence |
|---|---|---|
| A. Proofs | PASS | The reduction works in both directions. The class-size list is complete, and the spanning-tree and cycle-type normalisations preserve existence. |
| B. Design list | PASS | All 1,106 entries are valid and pairwise non-isomorphic with the bipartition fixed. All match Spence's catalogue, and the list is closed under duality. |
| C. Second implementation | PASS | The PG(3,2) control produced a verified girth-6 cover. All 40 sampled designs finished UNSAT and agreed with both solvers of the primary run. |
| D. Certificates | PASS | Fresh kissat proofs verified by drat-trim for five designs sampled outside the initial general-cover proof set, and for one extra draw. |
| E. Biplane certificates | PASS | All listed biplane certificates independently sum to 0 = 1 over GF(2). |
| F. Wording review | PARTIAL (resolved) | The central conclusion is supported as a computational result. Seven sentences of the draft write-up needed more precise wording; they were corrected on 2026-11-30, and a full certified re-run subsequently produced verified DRAT proofs and logged CNF hashes for all 1,106 designs. |

## A. Proofs

Lemma 1. Each point is collinear with 110 distinct other points. If two points parallel to a third lay on a common line, that line would contain two points non-collinear with the third point, violating the axiom. Duality gives transitivity for lines. Thus, on 115 points, both kinds of parallel class have size five. For a non-incident point and line, the number of points on the line non-collinear with the point equals the number of lines through the point disjoint from the line. A point parallel to a point already on the line therefore lies on exactly one line in the same line class. Disjointness and equal class sizes give a perfect matching. In the quotient, each pair of point classes accounts for 25 collinear point pairs, five per common block class, so the quotient parameter is exactly five.

Lemma 2. Each incidence permutation gives a matching. For two different point fibres, the five common block fibres contribute 25 matches among 25 pairs of lifted points. Forbidding 4-cycles makes the matches unique and therefore exhaustive. Each lifted line meets a point fibre at most once. On the dual side, each line meets 110 distinct other lines, and the other four lines in its own fibre already account for all its disjoint lines. This gives both semiplane axioms and identifies both quotient partitions. The graph has a 6-cycle because one can choose three points from different fibres with the third off the line through the other two. Conversely, numbering the classes in Lemma 1 gives the required permutations.

Class sizes and gauge. The general count is n = 110 + m. Since m divides n, it divides 110. Two distinct point classes share exactly m quotient blocks by the same matching count, so m <= 11. The possibilities are 1, 2, 5, 10 and 11. On a spanning tree, a choice of root labelling determines each subsequent labelling uniquely, with no consistency condition from cycles. Tree-preserving relabellings act by simultaneous conjugation. The chosen off-tree edge is a derangement because a fixed label would duplicate a match already supplied by the tree. Keeping one representative of each of the two derangement cycle types therefore preserves existence. For cyclic lifts, tree translations preserve the cyclic form, and multiplication by a unit of Z_5 sends any non-zero selected voltage to 1.

The published exclusions for m = 1 (Lam, Thiel and Swiercz, Canad. J. Math. 41 (1989)) and m = 2 (Kaski and Östergård, J. Combin. Des. 16 (2008)) were checked against the original papers.

## B. Design list

Every row and column weight, every pairwise intersection on both sides, and all 1,106 identifiers were checked. The 46-vertex incidence graphs and their transposes were canonicalised with `labelg -fa^23b^23`: all 1,106 canonical forms are distinct, and every recorded dual identifier matches. There are 58 self-dual classes and 524 dual pairs. `dreadnaut` reproduced every recorded automorphism group order. Spence states that "the correct number of pairwise non-isomorphic 2-(23,11,5) designs is 1106" (https://www.maths.gla.ac.uk/~es/hadamard/hadamard.php); his catalogue (https://www.maths.gla.ac.uk/~es/symmdes/23-11-5.gz) and the list here (`data/designs_23_11_5.jsonl`) give exactly the same set of colour-preserving canonical forms.

## C. Second implementation

This encoder was written before either encoder in `src/` was opened. It uses inverse incidence permutations, exactly-one constraints for the common-block matches, and a spanning tree rooted at the last point. PG(3,2) was generated from the non-zero binary 4-vectors; kissat found a cover in 0.02 s and a separate checker verified 90 vertices, 315 edges, connectedness, bipartiteness, degree seven and girth exactly six. A separate exhaustive enumeration also recovered 864 tree-normalised covers of the all-ones 5 x 5 pattern.

Sample: all six designs with automorphism group of order at least 55, the initial ten with a smaller non-trivial group in file order, and 24 with trivial group from `random.Random(115).sample`. Every one is UNSAT and agrees with both verdicts in `out/results_covers.jsonl`; no timeouts. kissat wall seconds:

| Design | Aut order | Seconds | Design | Aut order | Seconds |
|---|---:|---:|---|---:|---:|
| d0091 | 660 | 3.86 | d0668 | 1 | 2.43 |
| d0105 | 60 | 3.07 | d0162 | 1 | 3.96 |
| d0117 | 60 | 3.18 | d0419 | 1 | 5.70 |
| d0932 | 253 | 10.46 | d0939 | 1 | 6.68 |
| d1093 | 55 | 2.70 | d1082 | 1 | 1.84 |
| d1106 | 55 | 2.80 | d1065 | 1 | 0.71 |
| d0004 | 4 | 1.48 | d0682 | 1 | 1.14 |
| d0005 | 4 | 1.25 | d0368 | 1 | 2.39 |
| d0010 | 2 | 3.17 | d0849 | 1 | 1.79 |
| d0011 | 2 | 1.53 | d0801 | 1 | 0.77 |
| d0015 | 3 | 1.79 | d0360 | 1 | 0.77 |
| d0021 | 2 | 2.63 | d0858 | 1 | 1.67 |
| d0029 | 3 | 7.79 | d0429 | 1 | 2.71 |
| d0032 | 12 | 5.83 | d0612 | 1 | 1.08 |
| d0033 | 2 | 1.83 | d0094 | 1 | 0.71 |
| d0035 | 12 | 3.02 | d0680 | 1 | 9.80 |
| d0359 | 1 | 7.63 | d0684 | 1 | 0.71 |
| d0260 | 1 | 2.80 | d0200 | 1 | 1.05 |
| d0965 | 1 | 7.54 | d0211 | 1 | 5.21 |
| d0164 | 1 | 1.76 | d0066 | 1 | 2.01 |

## D. Certificates

With `random.Random(2026)` on the file-ordered complement of the 213 designs that had a general-cover proof check in the initial run, CNFs were regenerated with a scratch copy of the primary driver (`sm_free --nodual --lam 5 --proof`), kissat returned UNSAT, and a `drat-trim` built from upstream printed `s VERIFIED` for each. These checks verify solver output for the regenerated CNFs; the correspondence between the CNFs and the geometry is the subject of A and C.

| Design | Verdict | Encode s | kissat s | Check s |
|---|---|---:|---:|---:|
| d0152 | VERIFIED | 0.28 | 2.40 | 24.74 |
| d0406 | VERIFIED | 0.23 | 0.78 | 9.08 |
| d0636 | VERIFIED | 0.23 | 0.82 | 13.83 |
| d0648 | VERIFIED | 0.21 | 1.96 | 15.69 |
| d0819 | VERIFIED | 0.20 | 3.93 | 18.93 |
| d0818 (extra draw) | VERIFIED | 0.18 | 2.21 | 16.16 |

## E. Biplane certificates

For every listed point pair the two common blocks were reconstructed and the four incidence coefficients toggled. Every final coefficient is zero and every pair count is odd: `d11.5.2A` 9; `d16.6.2A/B/C` 15/15/11; `d37.9.2A/B/C` 13/31/17; `d56.11.2A/B/C/D/E` 27/29/17/17/9; `d79.13.2A` 11; `QR11_11_5_2` 9; `HLW_56_11_2` 23 (the last two matrices match `d11.5.2A` and `d56.11.2A`).

## F. Wording

No contradiction to the central result was found. The primary logs contain all 1,106 UNSAT verdicts from each solver and 267 from encoder B, and the general-cover encoder of the primary run, read after the second implementation was written, implements the stated reduction. Seven sentences of the draft write-up said more than the evidence supported at that stage and were corrected: "Z_5 voltage lift" needs "of girth 6" (zero voltages always give five disjoint copies of the base); "1106 designs" means isomorphism classes with points and blocks distinguished; "DRAT proofs checked" means the run logged successful checks, the proof files were not kept and no per-instance CNF hashes existed at that stage (the subsequent full certified re-run in `out/results_drat_full.jsonl` added verified DRAT checks and logged CNF SHA-256 checksums for all 1,106 designs); the J_5 count validates the tested modes only; the biplane statement needs the pair equations and the step from signings to all 112_11; "rests on two solvers" understated the corroboration (215 of the 893 also had an encoder B verdict); and "for most designs" in the prefix probe was 11 of 18 designs tested.

For the other claims in `paper/note.md`, the orbit matrices and cube representatives were enumerated separately and matched to the logged counts (49 cubes for order 23, 173 cubes for the 117-point cases); those SAT searches were not re-run. The order-11 instance remains UNKNOWN.

## Summary

> The evidence supports the computational conclusion that no elliptic semiplane with line size 11 exists on 115 points. The geometric reduction is sound, the design catalogue is complete, both solver logs cover every design, and all 40 cases in the second-implementation sample agreed. Six fresh general-cover DRAT checks verified successfully (and the subsequent certified re-run verified DRAT proofs for all 1,106 designs with logged CNF checksums). Together with the published exclusions at 111 and 112 points, the result leaves 120 and 121 as the only possible orders for an elliptic semiplane with line size 11. The exclusion concerns elliptic semiplanes and leaves the general 115-point configuration problem open.
