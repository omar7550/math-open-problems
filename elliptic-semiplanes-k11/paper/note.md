# There is no elliptic semiplane with k = 11 on 115 points

Paths are relative to the repository root. Every count below is taken from a result file named in its section; `out/summary.txt` is produced from those files by `src/summarize.py`.

## Outcome

No 11-regular graph of girth 6 on at most 238 vertices was found; the record of 240 vertices for the (11,6)-cage stands, and this work does not change the bounds 226 <= n(11,6) <= 240.

**Elliptic semiplanes with k = 11 on 115 points do not exist.** None of the 1106 symmetric 2-(23,11,5) designs has a 5-fold cover whose incidence graph has girth 6, for arbitrary permutation voltages in S_5; in particular none has a Z_5 voltage lift of girth 6. Hence **no elliptic semiplane with k = 11 on 115 points exists**, and the non-collinearity relation of a configuration 115_11 is never transitive. This is a computational result. All 1106 instances are UNSAT with two SAT solvers on the same CNF, and the encoder reproduces an independently known solution count exactly (864). In the initial run 213 instances had a kissat proof checked by drat-trim; in a certified re-run on 2026-11-30 **every one of the 1106 instances has a kissat proof verified by drat-trim**, logged with the SHA-256 of its CNF (`out/results_drat_full.jsonl`; the proof files, 9.3 GB in total, were not kept).

With two published results (no projective plane of order 10: Lam, Thiel, Swiercz 1989; no 112_11: Kaski and Östergård 2008), this gives: **every elliptic semiplane with k = 11 has 120 or 121 points.** The class size m must divide k(k-1) = 110 and be at most k, so m is 1, 2, 5, 10 or 11, and m = 1, 2, 5 are now all excluded.

**Further exclusions.** Three 117-point semiregular orbit-matrix instances left UNKNOWN in earlier work by the same authors are UNSAT, and Z_55 on 115 points with orbits 55, 55, 5 is excluded. Two further cases were treated: no 115_11 has an automorphism of order 23; whether one can have an automorphism of order 11 is reduced to one SAT instance, which stayed UNKNOWN. Orbit matrices with entries 2 for Z_5 with 23 orbits were not treated.

## What is proved, what is certified, what is only computed

| # | statement | basis | evidence |
|---|---|---|---|
| 1 | An elliptic semiplane with k = 11 on 115 points is the same thing as a 5-fold girth-6 cover of a symmetric 2-(23,11,5) design; voltages can be normalised to the identity on a spanning tree | Lemmas 1, 2 below | pen and paper |
| 2 | There are exactly 1106 isomorphism classes of symmetric 2-(23,11,5) designs (points and blocks distinguished) | literature (Spence; the 60 Hadamard matrices of order 24) | rebuilt here: 1106 classes, \|Aut\| distribution identical to the table for Spence's list; the second-implementation check (`second-implementation/REPORT.md`) matched the list exactly to Spence's full catalogue |
| 3 | No design of the 1106 has a girth-6 5-fold cover with S_5 voltages | SAT, encoder A | kissat 4.0.4: 1106 UNSAT. CaDiCaL 3.1.0, same CNF: 1106 UNSAT. DRAT, kissat proof checked by drat-trim: 213 designs in the initial run, and all 1106 in the certified re-run of 2026-11-30 (CNF checksums logged in `out/results_drat_full.jsonl`), all VERIFIED. Second formulation (encoder B, separate code): 267 designs, all UNSAT. Separately written second implementation (`second-implementation/REPORT.md`): 40 designs, all UNSAT |
| 4 | No design of the 1106 has a Z_5 voltage lift of girth 6 | implied by 3; run separately | kissat: 1106 UNSAT; DRAT VERIFIED for all 1106 |
| 5 | On J_5, with fibres of size 5 and in the modes and normalisations tested, encoders A and B return exactly the known number of solutions | exact count | 864 solutions = brute-force count without SAT = count derived from the uniqueness of the plane of order 5 |
| 6 | None of the five (56,11,2) biplanes has a Z_2 signing satisfying the pair equations; every 112_11 is an elliptic semiplane (each point has exactly one non-collinear partner, each line exactly one disjoint partner), so no 112_11 exists | linear algebra over GF(2) | five explicit inconsistency certificates, re-checked. Known (Kaski and Östergård); negative control only |
| 7 | No 117_11 has Z_39 or Z_13:Z_3 acting semiregularly with 3 orbits | SAT, cube-and-conquer; the other orbit matrices were refuted in earlier work by the same authors | 173 cubes, each UNSAT with kissat (DRAT VERIFIED) and with CaDiCaL |
| 8 | No 115_11 has Z_55 acting with point orbits 55, 55, 5 | Lemma 3 + SAT | kissat UNSAT, DRAT VERIFIED; CaDiCaL UNSAT; UNSAT without the multiplier normalisation |
| 9 | No 115_11 has an automorphism of order 23 | such an automorphism is semiregular; counting filter (7 orbit matrices) + SAT | 49 cubes, each UNSAT with kissat (DRAT VERIFIED) and with CaDiCaL |
| 10 | Automorphism of order 11 of a 115_11 | Lemma 4 reduces it to one SAT instance | **UNKNOWN** (kissat: no verdict in 4.3 minutes; CaDiCaL: no verdict in 18.3 minutes; 4 of 504 cubes: no verdict in 100 s each; in a later sizing run, 8 of 504 sample cubes were UNSAT in 450 to 869 s each, and the other 496 were not run) |

Rows 3, 4 and 7 to 9 depend on SAT solvers. A DRAT check certifies that a CNF file is unsatisfiable; that the CNF says what is claimed rests on the validation of the encoders (positive controls and exact counts, described for each encoder below). Row 3 had no DRAT proof for the remaining 1106 - 213 = 893 designs in the initial run: 215 of them also had an UNSAT verdict from encoder B, and the other 678 rested on the two solvers with encoder A. The certified re-run of 2026-11-30 closed that gap: all 1106 instances now have a verified proof with logged CNF checksums. Row 5 is strong evidence for that control; the correctness of the general encoding rests on the reduction above and on the separately written second implementation (`second-implementation/REPORT.md`).

## Setting and reduction

A configuration n_k has n points and n lines, k points on every line, k lines through every point, and at most one line through two points. Its incidence graph is k-regular, bipartite, of girth at least 6, on 2n vertices. For k = 11, n <= 119 would improve on the record of 240 vertices.

**Elliptic semiplanes.** Two points are parallel if they are equal or not collinear, two lines if they are equal or disjoint. A configuration is an elliptic semiplane if for every non-incident pair (p, L) at most one point of L is not collinear with p and at most one line through p misses L.

*Lemma 1 (Dembowski).* In an elliptic semiplane with k = 11 on 115 points, parallelism is an equivalence relation on points and on lines, all classes have 5 elements, the incidences between a point class and a line class are empty or a perfect matching, and the class quotient is a symmetric 2-(23,11,5) design.

*Proof.* A point is collinear with 11 * 10 = 110 others, so it has 4 non-collinear points. If p is parallel to q and q to r, with p, r distinct and joined by a line L, then q is not on L and two points of L are not collinear with q, a contradiction. So the classes have size 5, and dually for lines. For p not on L, the lines through p that meet L correspond bijectively to the points of L collinear with p, so if one point of L is not collinear with p, exactly one line through p misses L. Let P be a point class, C a line class, p in P on L in C, and p' in P different from p. Then p' is not on L and not collinear with p, so exactly one line through p' misses L, and it lies in C. Lines of C are pairwise disjoint, so p' lies on exactly one line of C; dually every line of C contains exactly one point of P. A point class meets 11 line classes. Two point classes give 25 pairs of points, each on one line, and every common line class accounts for 5 of them: 5 common line classes. QED

*Lemma 2 (covers).* Let D be a symmetric 2-(23,11,5) design and p_ic a permutation of {0..4} for every incidence (i, c) of D. Put point (i, a) on block (c, x) iff i is in c and p_ic(a) = x. The result is a configuration iff for all points i != j of D and all a, b exactly one of the 5 common blocks c has p_ic(a) = p_jc(b). It is then an elliptic semiplane with quotient D, and every elliptic semiplane of Lemma 1 arises this way.

*Proof.* Points of one fibre never share a block, since p_ic is a permutation. For i != j, each common block matches every a with one b, so the 25 pairs (a, b) receive 5 * 5 = 25 coincidences; "at most one for every pair" is the same as "exactly one". The fibres are then the non-collinearity classes; a line meets a fibre in at most one point, which gives both axioms. The last sentence is Lemma 1 with the classes numbered. QED

The same argument shows: if the non-collinearity graph of a 115_11 is a disjoint union of copies of K_5, the configuration is an elliptic semiplane.

*Gauge.* Renumbering the fibre over point i by alpha_i and over block c by beta_c replaces p_ic by beta_c p_ic alpha_i^-1. Along a spanning tree of the incidence graph of D all voltages can be made the identity. What remains is simultaneous conjugation by one element of S_5. With the breadth-first tree rooted at point 0, every block through point 0 and one block through 0 for every other point j carry the identity, so the voltages p_jc on the other four common blocks of 0 and j are derangements. One of them can be conjugated to a fixed representative of its cycle type (a 5-cycle, or a 3-cycle times a transposition). For regular lifts (p_ic a translation by g_ic in Z_5) the five differences g_ic - g_jc must be distinct, and the remaining freedom is multiplication by a unit, which makes one non-zero voltage equal to 1.

A cover of D gives a cover of the dual design. The list of 1106 is closed under duality, both orientations are tested, and the verdicts of dual designs agree.

## The 1106 designs

`src/hadamard_designs.py`. Input: the 60 Hadamard matrices of order 24 from N. J. A. Sloane's library (http://neilsloane.com/hadamard/). For every matrix and every (row, column) the matrix is normalised to +1 in that row and column, the row and column are deleted and +1 becomes incidence: 60 * 576 = 34560 matrices, each checked to be a 2-(23,11,5) design. They are classified with nauty (`labelg`) on the incidence graph plus one vertex joined to all points, so that points and blocks cannot be exchanged.

- **1106 isomorphism classes**, as in the literature (E. Spence, https://www.maths.gla.ac.uk/~es/hadamard/hadamard.php and https://www.maths.gla.ac.uk/~es/symmdes/23-11-5.gz). A design and its dual are counted separately when they are not isomorphic: 58 classes are self-dual, 1048 form 524 dual pairs, and no dual falls outside the list.
- **909 have a trivial automorphism group and 197 a non-trivial one**, with |Aut| distribution 2:110, 3:35, 4:17, 5:10, 6:14, 11:1, 12:4, 55:2, 60:2, 253:1, 660:1, identical to Spence's list. The 197 designs with non-trivial automorphism group in Spence's file map to 197 distinct classes of the list, and the second-implementation check (`second-implementation/REPORT.md`) matched all 1106 classes to Spence's full catalogue.
- No class arises from two Hadamard matrices, and the class sizes add up to 34560.

File: `data/designs_23_11_5.jsonl`, ids d0001 .. d1106, with source matrix, row, column, |Aut|, id of the dual and index in Spence's file; SHA-256 `6634ebf42963a70f119564acb0341308d47bf92d77976e00be2c7fa7a2f7a118`. Every sweep re-checks that its input is a 2-(23,11,5) design before encoding (`--lam 5`).

## Encoders

**Encoder A** (`src/cover_sat.py`, driver `src/sweep.py`).
- `encode_sm`: a 5 x 5 permutation matrix of variables for every incidence; for every pair of points and every common block, variables y[a][b] equivalent to "p_ic(a) = p_jc(b)"; for every pair the 5 layers y form a Latin square. Gauge as above. 37950 variables, 711173 clauses per design. The dual (block-pair) constraints are redundant and were left out in the sweep (`--nodual`); on the 13 designs tried with them the verdicts were the same and kissat was slower.
- `encode_zm`: one-hot g_ic in Z_5, difference variables, every difference on exactly one common block. Gauge: 0 on the tree, one voltage equal to 1.

**Encoder B** (`src/cover_naive.py`, no code shared with A). Permutation-matrix variables and, in its pure form, one clause of length 4 for every potential quadrilateral (1.6 million clauses), no auxiliary variables. This form is correct but impractical on the 2-(23,11,5) designs: the solver has to rediscover that 25 coincidences fill 25 cells, and 8 designs ran 5 minutes without a verdict (aborted). The variant used (`--strong --tree bfs`) adds pair variables w equivalent to "(i,a) and (j,b) meet over block c", at most one c per cell and at least one, and that every layer is a permutation matrix. Its gauge is a breadth-first tree rooted at the last point, with no cycle-type normal form, so it fixes other voltages than encoder A and breaks less symmetry. With a depth-first tree the same variant gave no verdict in 6 minutes on 6 designs; the choice of tree matters for speed only.

## Validation of the encoders

1. **Exact counts** (`src/validate_encoders.py`, `out/validate_encoders.json`). On the trivial design J_5 (v = k = lambda = 5) the girth-6 covers with fibres of size 5 are the semiplanes 25_5 of the plane of order 5. Three numbers agree:
   - theory: the plane of order 5 is unique; the stabiliser of a direction in its affine group has order 2000 and acts on the 5 + 5 classes as a group of order 400 with a kernel of 5 translations, so there are 120^2 / 400 = 36 class-labelled structures with 120 / 5 = 24 tree-normalised voltage assignments each: **864**;
   - brute force without SAT (the 1344 ordered sharply transitive 5-tuples containing the identity for each of 4 points, pairwise compatibility tested directly): **864**;
   - all-solutions enumeration of encoder A without the cycle-type normal form: **864**, with and without the dual constraints, every model checked on the explicit graph.
   With the cycle-type normal form encoder A returns 36 solutions, exactly those of the 864 whose star voltage is in normal form. The Z_5 encoder returns 144 = brute force 144. J_3 (2, 1, 2) and J_4 (12, 4, and 0 for Z_4) agree as well. Encoder B returns 864 in all three forms tried (pure, pair variables with either tree; `out/naive_controls.jsonl`, `out/second_controls.jsonl`).
2. **Positive control, Baker's 45_7** (`out/controls.jsonl`): found as a Z_3 lift and as an S_3 cover of the 2-(15,7,3) design of points and planes of PG(3,2), by the same code path and options as the sweep, with kissat and CaDiCaL, and by encoder B. Every witness is checked twice (`check_cover` in `src/cover_sat.py`, and `src/verify_graph.py`: 90 vertices, 7-regular, bipartite, girth 6).
3. **Mathon's 135_12: positive control not obtained.** Spence's site has no list of 2-(45,12,3) designs. The adjacency matrices of the 78 strongly regular graphs srg(45,12,3,3) of his list (https://www.maths.gla.ac.uk/~es/srgraphs.php, converted by `src/srg_to_designs.py`) are 2-(45,12,3) designs (A^2 = 9I + 3J); **none of the 78 has a Z_3 lift or an S_3 cover** (78 + 78 UNSAT, `out/mathon.jsonl`). So Mathon's semiplane, whose quotient is some 2-(45,12,3) design, does not cover a design of this kind. No other 2-(45,12,3) designs were at hand.
4. **Negative controls**: QR(23) has no Z_5 lift (0.4 s; same verdict as in earlier work by the same authors) and no S_5 cover (7.8 s). The Hall–Lane–Wales biplane and the 2-(11,5,2) biplane have no Z_2 signing, as in the GF(2) computation.
5. **Satisfiable direction on the real inputs** (`src/relaxation_probe.py`, `out/relaxation_probe.jsonl`): the cover conditions restricted to the pairs among the initial t points. For 18 designs (the six with |Aut| >= 55 and 12 with trivial group) the relaxation was solved for increasing t, and every SAT model was checked directly on its voltages: all valid. The smallest UNSAT prefix is t = 8 for 11 designs, t = 9 for 2 designs, t = 13 for 3 designs; for 2 designs the run at t = 8 reached its 150 s limit (UNKNOWN). Every design is SAT up to t = 7. So the obstruction is fairly local in the designs probed: for 11 of these 18 the initial 8 points of the design file, with all 23 blocks, already admit no consistent voltages. This says nothing about how often that happens in the full list. No other subsets of points were tried.

## Results on the 1106 designs

`out/results_covers.jsonl`, `out/results_drat.jsonl`, `out/results_drat_full.jsonl`, `out/second_all.jsonl`.

| stage | solver | designs | SAT | UNSAT | UNKNOWN | solver seconds per design (min / median / max) |
|---|---|---|---|---|---|---|
| general S_5 cover, encoder A | kissat 4.0.4 | 1106 | 0 | 1106 | 0 | 0.8 / 2.1 / 17.2 |
| general S_5 cover, encoder A, same CNF | CaDiCaL 3.1.0 | 1106 | 0 | 1106 | 0 | 0.5 / 2.8 / 246.7 |
| general S_5 cover, encoder A, with DRAT | kissat + drat-trim | 213 | 0 | 213 | 0 | proofs 6 to 21 MB, all VERIFIED |
| general S_5 cover, encoder A, certified re-run of 2026-11-30 | kissat + drat-trim | 1106 | 0 | 1106 | 0 | 0.9 / 2.4 / 18.1; proofs 5.9 to 36.0 MB, all VERIFIED; check 3.5 / 29.8 / 90.8 s |
| general S_5 cover, encoder B | kissat 4.0.4 | 267 | 0 | 267 | 0 | 13 / 31 / 180, including the encoding in Python |
| Z_5 regular lift, encoder A | kissat 4.0.4 | 1106 | 0 | 1106 | 0 | 0.1 / 0.3 / 1.2 |
| Z_5 regular lift, with DRAT | kissat + drat-trim | 1106 | 0 | 1106 | 0 | proofs 1 to 3 MB, all VERIFIED |

- **General covers: 1106 UNSAT, 0 SAT, 0 UNKNOWN**, for 909 designs with trivial group and 197 with non-trivial group alike.
- **Z_5 lifts: 1106 UNSAT.** This covers the 909 designs not tested before and repeats the 197 from earlier work by the same authors with a different encoder.
- No relaxation stage was needed, since the full instance takes seconds.
- CaDiCaL finished within 60 s on 1105 designs and needed 247 s on one.
- The initial DRAT sample consists of every 8th design of the list, the six designs with |Aut| >= 55 (d0091, d0105, d0117, d0932, d1093, d1106), three pilot designs and a second sample of 67 designs (every 16th, offset 4). No two consecutive certified designs in that sample are more than 8 places apart in the list.
- Encoder B was run in an order that spreads over the list (index * 367 mod 1106) and was stopped at the end of the session; it reached 267 designs, all UNSAT.

*Certified re-run (2026-11-30; `out/results_drat_full.jsonl`, `logs/sweep_sm_free_drat_full.log`).* Because the proof files of the initial run were not kept and no per-instance CNF checksums had been logged, `src/sweep.py` was extended by one field (`cnf_sha256`, the SHA-256 of the CNF file as written) and the general-cover stage was run again for all 1106 designs with `--proof`: 1106 records, 1106 distinct designs (the same set as the design list), 1106 UNSAT, 1106 proofs VERIFIED by drat-trim, 1106 distinct CNF checksums. Every instance has 37,950 variables and 711,173 clauses. Solver time 3,279 s and proof checking 34,855 s in total. The encoder is deterministic, so the checksums identify the formulas: `python3 src/sweep.py sm_free data/designs_23_11_5.jsonl OUT --nodual --lam 5 --proof --keep-cnf` regenerates them.

*Parity quotient (prepared as a relaxation, not needed).* A sharply transitive set of 5 permutations of 5 points contains 0, 1, 4 or 5 odd permutations (all 56 sets containing the identity enumerated). So the signs of the voltages form a signing of D in which two points disagree on 0, 1, 4 or 5 of their common blocks. For QR(23) this quotient has at least 200 tree-normalised solutions, so it does not explain the non-existence.

## Biplanes (negative control, known result)

`src/biplane_gf2.py`, `out/biplane_gf2.jsonl`, certificates in `cert/biplanes/`. A 112_11 is a Z_2 signing of a (56,11,2) biplane: signs x_ic with x_ia + x_ja + x_ib + x_jb = 1 for every pair of points i, j with common blocks a, b; a linear system over GF(2) with 616 unknowns and 1540 equations. The five biplanes are from G. Royle's biplane list (archived copy of 2008); their incidence matrices are included inside `cert/biplanes/d56.11.2*.gf2cert.json` alongside the inconsistency certificates. Their automorphism groups have orders 80640, 288, 64, 144, 24, as in the literature. The Hall–Lane–Wales biplane built by `src/make_controls.py` has the same group order as `d56.11.2A` and is inconsistent as well.

**All five systems are inconsistent.** The certificates are sets of 27, 29, 17, 17 and 9 point pairs whose equations add up to 0 = 1, re-checked by a separate function that recomputes every equation from the design. The same code finds signings for the 2-(4,3,2) and 2-(7,4,2) biplanes (8_3 and 14_4, built and checked to have girth 6) and none for 2-(11,5,2), the three 2-(16,6,2), the three known 2-(37,9,2) and the known 2-(79,13,2) biplane. This reproduces the statement of Kaski and Östergård (2008) that no 112_11 exists and serves as a negative control.

## Algebraic necessary conditions checked

`src/derivation_checks.py`, `out/derivation_checks.json`.

1. For a cover with fibres of size m = lambda of a symmetric 2-(v,k,lambda) design, N N^T = A = k I + J - (I_v tensor J_m). **Verified.** Checked by exact integer identities for (15,7,3), (45,12,3), (23,11,5): A has row sums k^2, minimal polynomial (x - k)(x - (k - m))(x - k^2), and the traces of A and A^2 that belong to multiplicities 1, v - 1 and v(m - 1). So det A = k^(2 + v(m-1)) (k - m)^(v-1), a square in all three cases. On the two explicit Baker witnesses N N^T = A holds exactly. **No obstruction for (23,11,5).** The script also tests the stronger condition that A is rationally congruent to the identity (Hasse invariants of an exact diagonalisation; the code reproduces Bruck–Ryser–Chowla on 14 parameter sets, rejecting (43,7,1), (22,7,2), (29,8,2)). (23,11,5) passes, as do Baker's and Mathon's parameters, type D (13,9,6) and type L (12,11,10). The order-6 type L parameters (7,6,5) and the biplane lift (11,5,2) fail, as they must. This agrees with the Bose–Connor conditions for (11,5,115) (Jungnickel, Canad. J. Math. 1982, Prop. 1.8).
2. For a regular Z_p lift, M = (zeta^(g_ic)) satisfies M M* = k I. **Verified**: on the Baker Z_3 witnesses the largest deviation is 2e-15. For p = 5, k = 11 the element alpha = -3 - zeta + zeta^2 - zeta^3 of Z[zeta_5] has alpha * conj(alpha) = 11 in both real embeddings, so 11 is a relative norm and there is **no obstruction**.

## Three previously open 117-point orbit matrices

`src/orbit_eo.py` (group tables: `src/groups.py`), `out/cc117.jsonl`, `out/cc117_drat.jsonl`, `out/cc117_cadical.jsonl`, `out/calib_eo.jsonl`, `out/calib_eo_q8z3.jsonl`.

Setting (following earlier work by the same authors): G of order 39 acts semiregularly with 3 point and 3 line orbits, point (i, x) is on line (j, y) iff x^-1 y is in S_ij, and |S_ij| = A_ij.

*Cubes.* The problem is invariant under S_ij -> a_i^-1 phi(S_ij) b_j (a_i, b_j in G, phi in Aut(G)). The base block S_00 has pairwise distinct quotients s t^-1. Among the sets containing e, the class of S_00 is { phi(s^-1 S_00) : phi in Aut(G), s in S_00 }: the set a^-1 phi(S) b contains e iff a = phi(s) b for some s, and then it is an inner automorphism applied to phi(s^-1 S). One representative per class is enough. After fixing S_00 the usual normalisation e in S_i0, e in S_0j stays available through a_i (i >= 1) and b_j (j >= 1). The Aut(G) symmetry-breaking clause used in an earlier encoder is dropped, because it is a different normal form. The program checks that the class sizes add up to the number of admissible sets. The encoding also adds an at-least-one clause where counting forces every difference to occur.

| instance | orbit matrix | classes of S_00 | kissat | DRAT | CaDiCaL |
|---|---|---|---|---|---|
| Z_39, b = 3 | [[5,3,3],[3,5,3],[3,3,5]] | 133 | 133 UNSAT (at most 10 s each) | 133 VERIFIED | 133 UNSAT |
| Z_13:Z_3, b = 3 | [[5,4,2],[4,2,5],[2,5,4]] | 20 | 20 UNSAT (under 1 s each) | 20 VERIFIED | 20 UNSAT |
| Z_13:Z_3, b = 3 | [[5,3,3],[3,5,3],[3,3,5]] | 20 | 20 UNSAT (at most 10 s each) | 20 VERIFIED | 20 UNSAT |

Each of these instances had survived 25 minutes of kissat without cubes.

*Calibration of the cube mechanism.* Baker's 45_7 (Z_15, [[3,3,1],[3,1,3],[1,3,3]]): one of 4 cubes SAT, witness verified; SAT without cubes as well. Z_15 with [[4,2,1],[2,1,4],[1,4,2]]: 3 cubes, all UNSAT (agrees with earlier work). Z_39 with [[5,4,2],[4,2,5],[2,5,4]]: 133 cubes, all UNSAT in 8 s wall (earlier work: UNSAT without cubes in 206 s). 120_11 with Z_40 and [[4,4,3],[4,3,4],[3,4,4]], on which kissat without cubes had timed out: a cube is SAT in 0.2 s, and the witness is a verified 11-regular graph of girth 6 on 240 vertices (`witness/c120_Z40_M5_c15.edges`, matching the known record of 240 vertices). Non-abelian control: Q_8 x Z_3 acting on the type L semiplane 48_7 with orbit matrices [[4,3],[3,4]], [[5,2],[2,5]], [[3,4],[4,3]]: SAT cubes, witnesses verified (96 vertices, 7-regular, girth 6).

**Result.** Together with earlier work by the same authors, which refuted the other orbit matrices, no 117_11 admits Z_39 or the Frobenius group Z_13:Z_3 acting semiregularly with 3 orbits.

## Non-semiregular Z_55 action on 115 points (orbits 55, 55, 5)

`src/zpm_action.py`, `out/zpm/`.

*Lemma 3 (forced structure).* Let Z_55 act on a 115_11 with point orbits of sizes 55, 55, 5. Let H be the subgroup of order 11 and F the short orbit, the 5 points fixed by H.
1. A line fixed by H contains no point of F: its 11 points are all fixed or form one H-orbit, and only 5 points are fixed. So the 11 lines through a point of F form one H-orbit, two points of F are never collinear (a common line would have 11 images through both), and the 55 lines through F are distinct. The subgroup K of order 5 has no fixed point, so it fixes no line (5 does not divide 11). Hence these 55 lines form one regular orbit L1, and every point of F is collinear with all 110 other points.
2. The number of H-fixed lines is 5 mod 11. Distinct H-fixed lines carry distinct non-trivial H-orbits of points, of which there are 10. So exactly 5 lines are fixed by H; they form one orbit FL, their 55 points form one regular point orbit P1, and the other 55 lines form a regular orbit L2. Call P2 the other regular point orbit.
3. Counting: every line of L1 has one point of F, 5 of P1 and 5 of P2 (a point is joined to each point of F by exactly one line of L1); every line of L2 has 5 points of P1 and 6 of P2; a line of FL is a coset of H in P1.
So the configuration is given by base blocks S11, S12 in P1 = Z_55 and S21, S22 in P2 = Z_55 of sizes 5, 5, 5, 6 such that: S11, S12, S21 each meet every residue class mod 5 once; the differences inside S11 and S12 together are distinct; the differences inside S21 and S22 together are distinct; S11 - S21 together with S12 - S22 covers Z_55 exactly once. Normalisation: 0 in S11, S12, S21, and the element of S11 that is 1 mod 5 is 1 or 11 (multipliers that are 1 mod 5).

*Positive control.* The same analysis for k = 7 gives Z_21 on 45 points with orbits 21, 21, 3. The encoder finds S11 = {0,1,5}, S12 = {0,2,10}, S21 = {0,2,10}, S22 = {8,13,14,17}, a verified 7-regular graph of girth 6 on 90 vertices (Baker's 45_7), with kissat and CaDiCaL.

**Result for k = 11: UNSAT.** kissat 1.2 s; kissat with DRAT, drat-trim VERIFIED (7.2 MB); CaDiCaL 1.7 s; kissat without the multiplier normalisation 14 s. No 115_11 admits Z_55 with point orbits 55, 55, 5.

## Automorphisms of prime order p >= 11 of a 115_11

**Order 23: excluded.** An automorphism of prime order p > 11 that fixes a point fixes its 11 lines and then all 110 points collinear with it, and the 4 remaining points cannot form an orbit: it is trivial. So an automorphism of order 23 is semiregular with 5 point and 5 line orbits. The counting filter (`src/orbit_matrices.py 5 11 23 0`) leaves 7 orbit matrices up to row and column permutations and transposition. Each has A_00 = 4, and there are 7 classes of S_00. **All 49 cubes are UNSAT, each with a DRAT proof VERIFIED by drat-trim** (`out/cc115_z23.jsonl`; 4 to 55 s wall per matrix), and UNSAT again with CaDiCaL (`out/cc115_z23_cadical.jsonl`). Hence no 115_11 has an automorphism of order 23.

**Order 11: reduced to one instance, UNKNOWN.**

*Lemma 4.* An automorphism h of order 11 of a 115_11 has exactly 5 fixed points and 5 fixed lines, and the structure is as follows. A fixed line has all its points fixed or none, and dually. If a fixed point x lay on a fixed line, all 11 lines through x would be fixed and so would the 110 points collinear with x, and h would be trivial. So fixed points and fixed lines are never incident; every fixed line is one regular point orbit, and the 11 lines through a fixed point f_i form one line orbit Lam_i. Two fixed points are not collinear, so these orbits are distinct and 11 f <= 115 - g for f fixed points and g fixed lines; with f = g = 5 mod 11 this forces f = g = 5. There are 10 regular point orbits: 5 are the fixed lines (type P1), 5 are not (type P2). Every line of Lam_i has exactly one point in each of the 10 orbits, because f_i is joined to every other point by one line. The other 55 lines form 5 regular orbits M_c; each of their lines has one point in every P1 orbit (two points of a P1 orbit are already joined by the fixed line, and a P1 point lies on 11 - 1 - 5 = 5 such lines) and 6 points in the P2 orbits.

`src/zp_fixed.py` encodes this (shifts for the single points, subsets for the P2 orbits, free 5 x 5 distribution matrix with row and column sums 6, orbits sorted to break symmetry). The case of Lemma 3 is contained in it. *Positive control:* for k = 7 (order 7, 3 fixed points, 45 points) it finds Baker's 45_7, with and without the sorting clauses and in the cube mode (2 of 20 cubes SAT, witnesses verified).

For k = 11: the instance (116080 variables, 352969 clauses) was run with kissat for 4.3 minutes and with CaDiCaL for 18.3 minutes without a verdict. In the cube mode (the 504 possible base lines of Lam_1 in normal form) 4 cubes spread over the list were tried and none finished in 100 s. **No verdict.** A SAT answer would yield a 115_11 (a 230-vertex 11-regular graph of girth 6, improving on the record of 240 vertices); an UNSAT answer would show that 11 does not divide the order of the automorphism group of a 115_11.

*Sizing run (2026-11-30, `sizing/sizing_driver.py`, `out/zpfixed/order11_sizing.cubes.jsonl`).* Eight cubes spread over the list (indices 50, 113, 176, 239, 302, 365, 428, 491) were run with kissat and a limit of 1800 s each. **All eight are UNSAT**, in 450 to 869 s (mean 681 s); no proofs were produced. At that rate the 504 cubes would require about 95 core-hours. The instance as a whole is still undecided: 8 of 504 cubes are refuted by one solver, and the 4 cubes tried earlier with a 100 s limit gave no verdict.

## Semiregular Z_5 action with entries 2: not done

Only a structural remark. Let Z_5 act semiregularly on a 115_11 with orbit matrix A (23 x 23, row and column sums 11). Entries are at most 2, a row has e_i <= 2 entries equal to 2, and (A A^T)_ij = 5 - D_ij for i != j, where D_ij >= 0 is the number of points of orbit j not collinear with a given point of orbit i. The row sums of D are 2 e_i, so

    A A^T = 6 I + 5 J + L(D),

where L(D) is the Laplacian of the multigraph D on the 23 orbits. If no entry is 2 then D = 0, A is a 2-(23,11,5) design and the case is closed by the 5-fold cover exclusion above. Otherwise det(6 I + L(D)) / 6 must be a perfect square. This excludes, for example, a single double edge and every even cycle as D, and allows triangles and other odd cycles. The number of admissible matrices A is unknown and no search was run. A 115_11 with a semiregular automorphism of order 5 that is not an elliptic semiplane therefore stays open.

## Related literature

- Two literature searches in November 2026 found no earlier decision on the existence of an elliptic semiplane with k = 11 on 115 points. Its parameters pass the Bose–Connor conditions (Jungnickel, Canad. J. Math. 1982, Prop. 1.8); the Hasse invariant computation above agrees.
- Buratti and Stinson (arXiv:2007.01908, Theorem 2.3(9) and Table 1) report that no (v,11) modular Golomb ruler exists for 111 <= v <= 119. Cyclic one-orbit exclusions for these orders are therefore prior results.
- Biggs and Ito (1980) together with Kaski and Östergård (2008) give n(11,6) >= 226. Tables that list 224 as the lower bound are out of date.

## What was not done

- Semiregular Z_5 actions with orbit-matrix entries equal to 2 (see above).
- The order-11 instance has no verdict (8 of 504 sample cubes UNSAT in the sizing run; the remaining 496 were not run).
- Mathon's 135_12 as a positive control (no suitable 2-(45,12,3) design at hand).
- Encoder B covered 267 of the 1106 designs (all 1106 are covered by encoder A with kissat, CaDiCaL, and verified DRAT proofs in `out/results_drat_full.jsonl`, and 40 by the separately written second implementation in `second-implementation/REPORT.md`).
- Orbit-matrix enumeration for Z_19 on 114 points and Z_17 on 119 points was tried with `src/orbit_matrices.py` and did not finish in 150 s; not pursued.
- Configurations 115_11 that are not elliptic semiplanes in general, and n = 114, 116, 118, 119 beyond earlier work by the same authors. The negative results here do not bear on the upper bound of n(11,6), except by removing these constructions from the list of candidates.

## Files and software

- `src/`: `hadamard_designs.py` (design enumeration); `cover_sat.py`, `sweep.py` (encoder A and driver); `cover_naive.py` (encoder B); `validate_encoders.py` (exact counts); `relaxation_probe.py`; `make_controls.py`, `srg_to_designs.py` (control designs); `biplane_gf2.py`; `derivation_checks.py`; `orbit_eo.py` (cube-and-conquer) with `groups.py` and `orbit_matrices.py`; `zpm_action.py` (Lemma 3); `zp_fixed.py` (Lemma 4); `verify_graph.py` (independent graph verifier); `summarize.py`.
- `sizing/sizing_driver.py`: sizing driver for the order-11 cube sample.
- `data/`: `designs_23_11_5.jsonl` (the 1106 designs), `controls.jsonl`, `j5.jsonl`, and sample id lists (`ids_drat_sample.txt`, `ids_drat_sample2.txt`, `ids_sample12.txt`). Third-party raw input catalogues (Sloane's 60 Hadamard matrices of order 24, Spence's 2-(23,11,5) and srg(45,12,3,3) files, and Royle's archived biplane files) are cited by source rather than redistributed.
- `out/results_covers.jsonl`: one line per design, stage and solver (general covers with kissat and CaDiCaL, Z_5 lifts with kissat). `out/results_drat.jsonl`: initial runs with DRAT proofs (211 + 1106 records; the other two of the 213 designs certified in the initial runs are in `out/timing_test.jsonl`). `out/results_drat_full.jsonl`: full certified general-cover re-run (all 1106 designs with CNF SHA-256 and drat-trim verdicts). `out/second_all.jsonl`: encoder B. `out/timing_test.jsonl`: pilot runs. `out/controls.jsonl`, `out/naive_controls.jsonl`, `out/second_controls.jsonl`, `out/mathon.jsonl`, `out/relaxation_probe.jsonl`, `out/validate_encoders.json`, `out/derivation_checks.json`, `out/biplane_gf2.jsonl`, `out/cc117.jsonl`, `out/cc117_drat.jsonl`, `out/cc117_cadical.jsonl`, `out/cc115_z23.jsonl`, `out/cc115_z23_cadical.jsonl`, `out/calib_eo.jsonl`, `out/calib_eo_q8z3.jsonl`, `out/zpm/`, `out/zpfixed/`, `out/summary.txt`.
- `cert/biplanes/*.gf2cert.json`: self-contained GF(2) inconsistency certificates (negative control).
- `witness/`: verified control witnesses only (Baker's 45_7 in several forms, 48_7, and 120_11 from the Z_40 calibration).
- `logs/sweep_sm_free_drat_full.log`: log of the full 1106-design certified DRAT re-run.
- `second-implementation/REPORT.md`: report of the separately written second implementation and verification.
- CNF files and DRAT proofs were deleted after each run; they are regenerated by the drivers in seconds (a general-cover proof is 5.9 to 36.0 MB, 9.3 GB in total across all 1106 designs).
- Solvers and tools used: kissat 4.0.4 (tag `rel-4.0.4`), CaDiCaL 3.1.0, nauty (`labelg`, `dreadnaut`), and `drat-trim` built from https://github.com/marijnheule/drat-trim (SHA-256 of `drat-trim.c`: `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`).
