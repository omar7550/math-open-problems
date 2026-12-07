# Covers of symmetric designs as elliptic semiplanes: sweep for (13,6), (15,6), (16,6), (19,6) cage records

2026-11-30. All paths are relative to the repository root.

## 1. Outcome

No graph smaller than the best known graphs of girth 6 was found, so the records stand: $(13,6)$ on 336 vertices, $(15,6)$ on 462 vertices, $(16,6)$ on 504 vertices, and $(19,6)$ on 720 vertices.

What this work establishes instead:

1. **$(40,13,4)$, target 320 < 336.** For all 28 available designs (points and planes of $\mathrm{PG}(3,3)$, and $A + I$ for the 28 graphs $\mathrm{srg}(40,12,2,4)$, one of which gives $\mathrm{PG}(3,3)$ again) there is no elliptic semiplane $160_{13}$ over the design at all: no regular cover over $\mathbb{Z}_4$ or $\mathbb{Z}_2 \times \mathbb{Z}_2$ and no cover with arbitrary permutation voltages in $S_4$.
2. **$(36,15,6)$, target 432 < 462.** None of the 32,728 incidence matrices from strongly regular graphs (31,451 pairwise non-isomorphic designs) has a balanced signing over $\mathbb{Z}_2$, hence none has a regular cover over $\mathbb{Z}_6$ or $S_3$. This is proved by an exact parity argument with a checkable certificate over $\mathrm{GF}(2)$ per design. Covers with general $S_6$ voltages were not tested.
3. **$(25,16,10)$, target 500 < 504.** This row was only partly decided in this sweep; it is settled in the separate repository [`omar7550/balanced-weighing-matrices-25-16-10`](https://github.com/omar7550/balanced-weighing-matrices-25-16-10).
4. **$(31,16,8)$, $(39,19,9)$:** attempted, no verdict. **$(41,16,6)$, $(49,16,5)$:** not done.

The controls work: Baker's $45_7$ is recovered, and an elliptic semiplane $135_{12}$ with Mathon's parameters is recovered as a $\mathbb{Z}_3$ cover of a $(45,12,3)$ design. That design is not one of the 78 adjacency matrices of $\mathrm{srg}(45,12,3,3)$; it is the point-imprimitive flag-transitive design (section 3).

## 2. Setting and method

A symmetric $2$-$(v,k,\lambda)$ design $D$ has incidence matrix $D$ (rows = points, columns = blocks). An $m$-fold cover puts a voltage on every incidence $(i,c)$.

- **Regular cover over a group $G$ of order $m = \lambda$.** Voltage $g_{ic} \in G$; cover point $(i,a)$, cover line $(c,b)$, incident iff $b = a \cdot g_{ic}$. The cover is a configuration (two points on at most one line) iff for every pair of points $i \ne j$ the $\lambda$ elements $g_{ic} \cdot g_{jc}^{-1}$ over the common blocks $c$ are pairwise distinct. The same convention is used for abelian and non-abelian groups.
- **General cover.** Permutation $p_{ic}$ of $\{0,\dots,m-1\}$; $(i,a)$ is on $(c,b)$ iff $b = p_{ic}(a)$. Condition: for $i \ne j$ and all $a, a'$ exactly one common block $c$ has $p_{ic}(a) = p_{jc}(a')$.

Every elliptic semiplane with classes of size $m$ is a general cover of its quotient design (a point and a class of lines are incident with a perfect matching or not at all), so UNSAT in the general mode means that no elliptic semiplane has that design as quotient. Its incidence graph is $k$-regular, bipartite, of girth 6, on $2mv$ vertices.

**Gauge.** Voltages are the identity on a spanning tree of the incidence graph (BFS from point 0). In addition one non-tree incidence carries the least representative of its $\mathrm{Aut}(G)$-orbit (regular), or a permutation with $p(0) \in \{0,1\}$ (general; this uses up conjugation by $S_m$).

**Implied block-pair conditions.** In a cover with $m = \lambda$ a cover line $(c,b)$ has $k$ points, each on $k-1$ other lines; these $k(k-1)$ lines are distinct and none lies over $c$. There are $(v-1)m = k(k-1)$ lines over other blocks, so $(c,b)$ meets every one of them exactly once. Hence for blocks $c \ne c_2$ the elements $g_{ic}^{-1} \cdot g_{ic_2}$ over the common points are pairwise distinct (and the analogue for permutations). These clauses are implied; the encoder can add them (default) or leave them out (`--nodual`). Every result quoted individually below was obtained, or repeated, without them, so it does not depend on this lemma.

**Quotient filters.** If $G$ has a homomorphism onto $Q$, a regular $G$-cover gives a balanced $Q$-signing: every element of $Q$ occurs $\lambda/|Q|$ times among the differences of two rows. For $Q = \mathbb{Z}_2$ this is a matrix $M$ with entries $0, 1, -1$ supported on $D$ with $M M^{\top} = k I$, i.e. a balanced weighing matrix $W(v,k)$. Every group of order 4, 6, 8 or 10 has a quotient of order 2.

**Parity filter.** These are the linear constraints of W. de Launey, "Signing balanced incomplete block designs over the group of order two", *J. Combin. Math. Combin. Comput.* 11 (1992) 73–82, equation (3.2): in a signed design the product of the sign products of two rows over their common blocks is $(-1)^{\lambda/2}$. De Launey notes that these constraints alone can rule a design out, and that they cut the search space for $(40,13,4)$ from $2^{468}$ to $2^{43}$. If $\lambda = 2r$ with $r$ odd, two rows of $M$ differ in an odd number $r$ of their common blocks. With $n_{ic} = 1$ iff $M_{ic} = -1$ this is one linear equation over $\mathrm{GF}(2)$ per pair of points,

    sum over common blocks c of (n_ic + n_jc) = 1,

and likewise per pair of blocks. If the system is inconsistent the design has no balanced $\mathbb{Z}_2$-signing. A certificate is an odd set of pairs in which every incidence is counted an even number of times. The smallest certificates are three points with the same $\lambda$ common blocks: the three rows restricted to those blocks would have pairwise an odd number of disagreements, and for three sign vectors the three numbers of disagreements always sum to an even number. As an exclusion test the filter applies to $\lambda = 6$ and $\lambda = 10$; for $\lambda = 4, 8$ the system is homogeneous, so it is always consistent and excludes nothing (it still restricts the search space, as de Launey observed).

**Solvers.** `kissat` 4.0.4, `CaDiCaL` (2.1.2 and 3.1.0), `drat-trim` for DRAT proofs, `CryptoMiniSat` 5.18 for the $\mathbb{Z}_2$ problems (native XOR constraints with Gauss–Jordan elimination; `kissat` could not decide them), `nauty` 2.8.9 for isomorphism classes and group orders.

**Programs** (`src/`): `cover_encode.py` (CNF encoders), `run_cover.py` (batch runner; modes `reg:G`, `bal:Q`, `perm`, `lift:G`), `verify_cover.py` (independent checker of a cover from its edge list), `gf2_filter.py` and `verify_gf2_cert.py` (parity filter and independent certificate check), `z2_cms.py`, `z2_cms_cli.py`, `z2t_cms.py`, `z2_enum.py` (CryptoMiniSat: $\mathbb{Z}_2$-signings, $\mathbb{Z}_2^t$ covers, complete enumeration of signings), `signing_classes.py` (classes of signings under automorphisms and gauge), `verify_signing.py` (integer check $M M^{\top} = M^{\top} M = k I$), `designs.py`, `had40.py`, `gen49.py` (design lists), `make_signed.py`, `canon.py`, `graph_aut.py` (`nauty`), `summarize.py`. Two separately written checkers for the second check are in `second-check/` (`check_parity_certs.py` and `check_bw.py`, documented in `second-check/REPLAY.md`).

`verify_cover.py` reads only an edge list and checks: simple, $k$-regular, bipartite with equal sides, any two vertices have at most one common neighbour, girth exactly 6 by BFS from every vertex plus an explicit 6-cycle, non-collinearity classes all of size $m$, and the fibre quotient equal to the base design.

## 3. Controls

All positive controls are SAT and pass `verify_cover.py`; all negative controls with a known answer are UNSAT.

| control | instance | result |
|---|---|---|
| Baker $45_7$ | $\mathbb{Z}_3$ cover of $\mathrm{PG}(3,2)$ points/planes, $2$-$(15,7,3)$ | SAT, 0.005 s (`kissat`), also `cadical`; 90 vertices, 7-regular, girth 6, classes of size 3; incidence graph has $\|\mathrm{Aut}\| = 15120$ |
| other $2$-$(15,7,3)$ designs | the four non-classical designs (Spence list), and duals | $\mathbb{Z}_3$ UNSAT, `kissat` and `cadical`, DRAT verified |
| $(45,12,3)$, graph designs | $A$ for the 78 $\mathrm{srg}(45,12,3,3)$ (75 non-isomorphic designs) | $\mathbb{Z}_3$: 78 UNSAT (`kissat`, `cadical`, 78 DRAT proofs verified). General $S_3$: 78 UNSAT (`kissat`, `cadical`, 78 DRAT proofs verified) |
| $(45,12,3)$, McFarland | development of the difference set in $\mathbb{Z}_3^2 \times \mathbb{Z}_5$ | $\mathbb{Z}_3$ UNSAT (`kissat`, `cadical`) |
| **$135_{12}$** | $\mathbb{Z}_3$ cover of the point-imprimitive flag-transitive $(45,12,3)$ design | **SAT**, 0.43 s `kissat`, 0.11 s `cadical`; also SAT in general mode (7.9 s); 270 vertices, 12-regular, girth 6, classes of size 3; incidence graph has $\|\mathrm{Aut}\| = 58320$ |
| type L | covers of $J - I$ on $n+1$ points with fibre $n-1$ | SAT over $\mathbb{Z}_2, \mathbb{Z}_3, \mathbb{Z}_4, \mathbb{Z}_6, \mathbb{Z}_7, \mathbb{Z}_8, Q_8, \mathbb{Z}_{10}$ ($n = 3,4,5,7,8,9,9,11$); general mode SAT for $n = 3,4,5,7$ |
| type L, negatives | $\mathbb{Z}_2 \times \mathbb{Z}_2$ over $J_6 - I$; $S_3$ over $J_8 - I$ | UNSAT (DRAT verified), as the planes of order 5 and 7 are unique |
| type C | covers of $J_n$ with fibre $n$ | SAT over $\mathbb{Z}_3, \mathbb{Z}_2^2, \mathbb{Z}_5, \mathbb{Z}_2^3, \mathbb{Z}_3^2$ ($n = 3,4,5,8,9$); general mode SAT for $n = 4, 5$ |
| type L, no verdict | $\mathbb{Z}_4 \times \mathbb{Z}_2, D_4, \mathbb{Z}_2^3$ over $J_{10} - I$; $D_5$ over $J_{12} - I$ | UNKNOWN at 300 s (`kissat`) |
| CryptoMiniSat paths | `bal:Z2` on $J - I$ ($n = 3,5,7,9,11$) SAT; on four $(36,15,6)$ designs with a parity certificate UNSAT; $\mathbb{Z}_2^2$ on $J_6 - I$ UNSAT | agree with `kissat` and with the parity filter |

**About Mathon's $135_{12}$.** None of the 78 adjacency designs of $\mathrm{srg}(45,12,3,3)$ has a 3-fold cover of any kind (general $S_3$ voltages, two solvers), and $A + I$ is not a design for these graphs ($(A+I)^2 = 10 I + 2A + 3J$). There are exactly two flag-transitive $(45,12,3)$ designs (Praeger); the point-primitive one is the generalized-quadrangle graph design (in the list, no cover), and the point-imprimitive one, with full group $3^4:(\mathrm{SL}_2(5):2)$ of order 19440, does have a $\mathbb{Z}_3$ cover. It was built from the generators and base block $\{1,2,3,4,6,11,19,28,36,40,41,45\}$ printed in Alavi, Bayat, and Daneshkhah, [arXiv:2002.04948](https://arxiv.org/abs/2002.04948), Example 2.4 (`data/praeger45.jsonl`; it is self-dual, $|\mathrm{Aut}| = 19440$ confirmed by `nauty`). We did not compare the resulting semiplane with Mathon's own description (not available to us), so whether it is isomorphic to Mathon's semiplane is not checked here; that it is an elliptic semiplane $135_{12}$ is checked.

## 4. (40,13,4): target $160_{13}$, a graph on 320 vertices

Designs: points/planes of $\mathrm{PG}(3,3)$, and $A + I$ for the 28 graphs $\mathrm{srg}(40,12,2,4)$ (McKay). `nauty`: 29 matrices (`data/d40.jsonl`), 28 isomorphism classes (`out/canon_d40.tsv`); graph 28 gives $\mathrm{PG}(3,3)$ ($|\mathrm{Aut}| = 12,130,560$).

| stage | designs | SAT | UNSAT | UNKNOWN | evidence |
|---|---|---|---|---|---|
| regular, $\mathbb{Z}_4$ | 29 (28 classes) | 0 | 29 | 0 | `kissat` and `cadical` agree; DRAT verified for all 29, in both encodings (`out/d40_proofs.jsonl`, `out/d40_proofs_nodual.jsonl`) |
| regular, $\mathbb{Z}_2 \times \mathbb{Z}_2$ | 27 non-classical | 0 | 27 | 0 | `kissat` and `cadical` agree; DRAT verified for all 27, in both encodings (`out/d40_proofs.jsonl`, `out/d40_proofs_nodual.jsonl`) |
| regular, $\mathbb{Z}_2 \times \mathbb{Z}_2$ | $\mathrm{PG}(3,3)$ | 0 | 1 | 0 | `kissat` 132 s and 475 s (two runs), `cadical` 3.1 217 s, `CryptoMiniSat` 370 s; DRAT proof (182 MB) verified by `drat-trim` in 132 s (`out/d40_proofs_nodual.jsonl`, `out/pg33_nodual.jsonl`, `out/cms_d40_nodual.jsonl`) |
| general, $S_4$ | 27 non-classical | 0 | 27 | 0 | `kissat` and `cadical` agree (encoding with implied clauses, `out/d40.jsonl`); `kissat` again without them, with 27 of 27 DRAT proofs verified (`out/d40_proofs_nodual.jsonl`) |
| general, $S_4$ | $\mathrm{PG}(3,3)$ | 0 | 1 | 0 | `kissat` 882 s (`out/pg33_nodual.jsonl`); DRAT proof verified by `drat-trim` (second `kissat` run 691 s, check 358 s, 727 MB, `out/pg33_proofs.jsonl`); encoding without implied clauses |

Encoding note: with the implied block-pair clauses the two $\mathrm{PG}(3,3)$ instances were UNKNOWN ($\mathbb{Z}_2 \times \mathbb{Z}_2$: `kissat` 558 s, `cadical` 498 s and 276 s; $S_4$: `kissat` 900 s and 738 s, `cadical` 1015 s; all stopped); without them `kissat` finished. The implied clauses double the formula and did not help.

$\mathrm{PG}(3,3)$ does admit a balanced $\mathbb{Z}_2$-signing (`kissat` 0.37 s, `CryptoMiniSat` 0.47 s; verified): a balanced weighing matrix $W(40,13)$ supported on $\mathrm{PG}(3,3)$ (`out/cms_d40.jsonl`, self-contained copy in `data/d40_signed0.jsonl`; another signing from `kissat` in `out/witness/PG33.bal_Z2.json`). So the $\mathbb{Z}_2$ filter alone does not exclude $\mathrm{PG}(3,3)$; the $\mathbb{Z}_2 \times \mathbb{Z}_2$ instance does.

**Statement.** No elliptic semiplane with 160 points, lines of size 13 and classes of size 4 has any of these 28 designs as quotient. Not covered: symmetric $(40,13,4)$ designs outside this list (many are known; the list is $\mathrm{PG}(3,3)$ plus the designs with a polarity all of whose points are absolute).

## 5. (25,16,10): target $250_{16}$, a graph on 500 vertices

This row was only partly decided in this sweep; it is settled completely across all 78 symmetric $2$-$(25,16,10)$ designs in the separate repository [`omar7550/balanced-weighing-matrices-25-16-10`](https://github.com/omar7550/balanced-weighing-matrices-25-16-10).

## 6. (36,15,6): target $216_{15}$, a graph on 432 vertices

Designs: $A$ for the 32,548 graphs $\mathrm{srg}(36,15,6,6)$ and $A + I$ for the 180 graphs $\mathrm{srg}(36,14,4,6)$ (McKay's files `raw/sr361566.g6.gz`, `raw/sr361446.g6`). `nauty`: the 32,548 matrices $A$ are 31,284 non-isomorphic designs (`out/canon_d36b.tsv`), the 180 matrices $A + I$ are 180 (`out/canon_d36a.tsv`), and the union has 31,451 isomorphism classes (13 designs occur in both lists).

| stage | designs entering | decided here | survivors |
|---|---|---|---|
| parity filter over $\mathrm{GF}(2)$ (`src/gf2_filter.py`) | 32,728 | 32,728: no balanced $\mathbb{Z}_2$-signing | 0 |
| $\mathbb{Z}_2$ signing by SAT | 0 | not needed | |
| full $\mathbb{Z}_6$ and $S_3$ instances | 0 | not needed | |

Both groups of order 6 map onto $\mathbb{Z}_2$, so **none of the 32,728 matrices (31,451 designs) has a regular cover over $\mathbb{Z}_6$ or over $S_3$.** Each design has its own certificate (`out/gf2_d36a.jsonl`, `out/gf2_d36b.jsonl.gz`), re-checked by `src/verify_gf2_cert.py` and by the separately written checker `second-check/check_parity_certs.py` (`second-check/REPLAY.md`): 32,728 valid, 0 invalid. All certificates use pairs of points only, so they do not depend on the block-pair lemma. Sizes range from 3 to 419 pairs; for 2,340 designs the certificate returned has 3 pairs (three points with the same 6 common blocks: 7 in the small list and 2,333 in the large list). Cross-check by SAT: `CryptoMiniSat` reports UNSAT for `bal:Z2` on four of the designs (10 to 53 s, `out/cms_ctl.jsonl` and `out/cms_cli_ctl.jsonl`); `kissat` is unsuitable for these parity-driven instances.

That every one of the 32,728 fails suggests a general reason. We did not find one: the certificates are local and differ from design to design, and the obvious global sets of pairs (all pairs, the pairs inside a block or its complement, the edges or non-edges of the graph) are even. Whether some symmetric $(36,15,6)$ design has a balanced $\mathbb{Z}_2$-signing is left open here.

Not covered: covers with general $S_6$ voltages (not run for any design); $(36,15,6)$ designs that are not of the form $A$ or $A + I$ for these graphs.

## 7. The remaining rows

- **$(31,16,8)$**, complement of $\mathrm{PG}(4,2)$ ($|\mathrm{Aut}| = 9,999,360$), the only design built (`data/d31.jsonl`). Regular covers over $\mathbb{Z}_8$, $\mathbb{Z}_4 \times \mathbb{Z}_2$, $\mathbb{Z}_2^3$, $D_4$, $Q_8$ by `kissat`: UNKNOWN, stopped at about 495 s each (`out/d31.jsonl`). `CryptoMiniSat` on the $\mathbb{Z}_2^3$ cover: stopped after about 12 minutes without a result line, UNKNOWN. `CryptoMiniSat` on the $\mathbb{Z}_2$ filter (`bal:Z2`, $\lambda/2 = 4$): SAT in 2304 s (`out/cms_d31.jsonl`; verified signing in `data/d31_signed0.jsonl`: a balanced $W(31,16)$ on this design). That one signing was then fixed and lifted (`lift:G`) to each of the five groups through each of their subgroups of index 2 ($1 + 3 + 7 + 3 + 3 = 17$ instances, inputs in `data/d31_signed_*.jsonl`): 17 of 17 UNSAT, `kissat`, at most 1.4 s each (`out/d31_lift.jsonl`). The other balanced signings of this design were not enumerated, so the design is not decided: UNKNOWN for all five groups. The other $2$-$(31,15,7)$ designs (from Hadamard matrices of order 32) were not built.
- **$(39,19,9)$**: 16 matrices from $H_2 \otimes H_{20}$ (Paley) by choice of the normalising row and column (`src/had40.py`, `data/d39.jsonl`); `nauty`: 2 isomorphism classes ($|\mathrm{Aut}| = 171$ and 9), both self-dual (`out/canon_d39.tsv`). The $\mathbb{Z}_3$ filter (`bal:Z3`) on one of them was stopped after 7 minutes (`kissat`, `out/d39.jsonl`) without a verdict. UNKNOWN.
- **$(49,16,5)$**: we tried to construct designs with a semiregular automorphism of order 7 by SAT (`src/gen49.py`); three runs of 240 s found none. No design, nothing tested.
- **$(41,16,6)$**: no design constructed, nothing tested.

## 8. By-products

1. **Balanced weighing matrices.** A balanced $\mathbb{Z}_2$-signing of a symmetric $(v,k,\lambda)$ design is a balanced weighing matrix. Alongside the $(25,16,10)$ matrices settled in [`omar7550/balanced-weighing-matrices-25-16-10`](https://github.com/omar7550/balanced-weighing-matrices-25-16-10), this sweep produced two explicit balanced weighing matrices:
   - **$W(40,13)$ on $\mathrm{PG}(3,3)$**, parameters $(40,13,4)$ (`out/cms_d40.jsonl`, self-contained copy in `data/d40_signed0.jsonl`). Checked in exact integers by `src/verify_signing.py` and by the separately written checker `second-check/check_bw.py` ($M M^{\top} = M^{\top} M = 13 I$, 258 entries equal to $-1$). These parameters do not belong to the classical family $((q^{d+1}-1)/(q-1), q^d, q^d - q^{d-1})$. As documented in `paper/literature_search.md`, a $\mathrm{BW}(40,13,4)$ was announced by R. Mathon (private communication, cited by de Caen, Gregory and Pritikin 1993); to our knowledge no explicit matrix has been published.
   - **$W(31,16)$ on the complement of $\mathrm{PG}(4,2)$**, parameters $(31,16,8)$ (`data/d31_signed0.jsonl`). Checked the same way ($M M^{\top} = M^{\top} M = 16 I$, 244 entries equal to $-1$). This parameter set is classical and known since 1995: a circulant balanced weighing matrix on this support exists by Arasu, Dillon, Jungnickel and Pott, *J. Combin. Theory Ser. A* 71 (1995) 316–331 (`paper/literature_search.md`).
2. **The base design of the $135_{12}$** is the point-imprimitive flag-transitive $(45,12,3)$ design, not a graph design.
3. **Solver choice.** For $\mathbb{Z}_2$ problems CDCL without XOR reasoning (`kissat`, `CaDiCaL`) gave no verdict in 10 minutes where `CryptoMiniSat` with Gauss–Jordan elimination finished, and plain $\mathrm{GF}(2)$ elimination decided all 32,728 $(36,15,6)$ cases in 90 s. The implied block-pair clauses made the $\mathrm{PG}(3,3)$ instances harder, not easier.
4. **Two-stage search for $\lambda = 8$ and $10$.** Fixing a balanced $\mathbb{Z}_2$-signing and then lifting makes the full cover instance much easier: for $(31,16,8)$ the 17 lift instances took 0.1 to 1.4 s, while the same covers attacked directly were UNKNOWN after about 495 s. The cost is in finding, and for a negative answer in enumerating completely, the $\mathbb{Z}_2$-signings. (The full two-stage search for $(25,16,10)$ is carried out in [`omar7550/balanced-weighing-matrices-25-16-10`](https://github.com/omar7550/balanced-weighing-matrices-25-16-10).)

## 9. Proved, certified, searched

| claim | scope | status |
|---|---|---|
| no regular cover over $\mathbb{Z}_4$ | all 28 $(40,13,4)$ designs of the list | DRAT proofs verified by `drat-trim` (`kissat`); `cadical` agrees |
| no regular cover over $\mathbb{Z}_2 \times \mathbb{Z}_2$ | all 28 | DRAT proofs verified; `cadical` agrees; $\mathrm{PG}(3,3)$ also by `CryptoMiniSat` |
| no general $S_4$ cover | the 27 non-classical $(40,13,4)$ designs | `kissat` and `cadical` agree; DRAT verified for 27 of 27 in the encoding without implied clauses |
| no general $S_4$ cover | $\mathrm{PG}(3,3)$ | `kissat` 882 s; DRAT proof verified by `drat-trim` (second `kissat` run 691 s, check 358 s, 727 MB) |
| no balanced $\mathbb{Z}_2$-signing, hence no regular cover over $\mathbb{Z}_6$ or $S_3$ | 32,728 $(36,15,6)$ matrices = 31,451 designs | proved: parity certificates over $\mathrm{GF}(2)$, re-checked by a separately written checker |
| explicit balanced weighing matrices $W(40,13)$ and $W(31,16)$ | $\mathrm{PG}(3,3)$ and complement of $\mathrm{PG}(4,2)$ | checked in exact integers ($M M^{\top} = M^{\top} M = k I$ and support check) by `src/verify_signing.py` and `second-check/check_bw.py` |
| general $S_3$ covers of the 78 graph $(45,12,3)$ designs do not exist | 78 matrices, 75 designs | `kissat` and `cadical` agree; DRAT verified for 78 of 78 without implied clauses |
| UNKNOWN | $\mathrm{PG}(4,2)$ complement over the five groups of order 8; the $(39,19,9)$ designs | no verdict; a timeout is not evidence |

"Regular cover" always means: voltages in the named group, the group acting regularly on every fibre. "General cover" means permutation voltages, which is every elliptic semiplane over that design.

## 10. Certificates and cross-checks

| instance family | encoding | solvers agreeing | DRAT verified |
|---|---|---|---|
| $(40,13,4)$ $\mathbb{Z}_4$, 29 matrices | with implied clauses | `kissat`, `cadical` | 29 |
| $(40,13,4)$ $\mathbb{Z}_4$, 29 matrices | without | `kissat` | 29 |
| $(40,13,4)$ $\mathbb{Z}_2 \times \mathbb{Z}_2$, 27 non-classical | with implied clauses | `kissat`, `cadical` | 27 |
| $(40,13,4)$ $\mathbb{Z}_2 \times \mathbb{Z}_2$, 27 non-classical + $\mathrm{PG}(3,3)$ | without | `kissat` (+ `cadical`, `CryptoMiniSat` for $\mathrm{PG}(3,3)$) | 28 |
| $(40,13,4)$ $S_4$, 27 non-classical | with implied clauses | `kissat`, `cadical` | 0 |
| $(40,13,4)$ $S_4$, 27 non-classical | without | `kissat` | 27 |
| $(40,13,4)$ $S_4$, $\mathrm{PG}(3,3)$ | without | `kissat` | 1 |
| $(36,15,6)$ parity, 32,728 matrices | exact $\mathrm{GF}(2)$ elimination | separately written checker (`second-check/check_parity_certs.py`) | n/a: 32,728 parity certificates valid |
| controls: $2$-$(15,7,3)$ $\mathbb{Z}_3$ (8 UNSAT), $(45,12,3)$ $\mathbb{Z}_3$ (78 UNSAT) | with implied clauses | `kissat`, `cadical` | 86 |
| controls: $(45,12,3)$ $S_3$ (78 UNSAT) | with / without | `kissat`, `cadical` | 78 (without) |

CNF and DRAT files were deleted after checking (the $\mathrm{PG}(3,3)$ $\mathbb{Z}_2 \times \mathbb{Z}_2$ proof alone is 182 MB and the $\mathrm{PG}(3,3)$ $S_4$ proof is 727 MB); every proof line in the result files stores the SHA-256 of the CNF, and `src/run_cover.py` (via `src/cover_encode.py`) regenerates the CNF deterministically.

## 11. Not done

- $(36,15,6)$: general $S_6$ covers; designs outside the two strongly regular graph lists.
- $(40,13,4)$: designs outside the 28-design list.
- $(31,16,8)$, $(39,19,9)$: no verdict. $(41,16,6)$, $(49,16,5)$: no designs.
- $(25,16,10)$: settled separately in [`omar7550/balanced-weighing-matrices-25-16-10`](https://github.com/omar7550/balanced-weighing-matrices-25-16-10).
- Not formalised in a proof assistant and not peer reviewed.

## 12. Files

- `src/`: all Python programs (`cover_encode.py`, `run_cover.py`, `verify_cover.py`, `gf2_filter.py`, `verify_gf2_cert.py`, `z2_cms.py`, `z2_cms_cli.py`, `z2t_cms.py`, `z2_enum.py`, `signing_classes.py`, `verify_signing.py`, `designs.py`, `had40.py`, `gen49.py`, `make_signed.py`, `groups.py`, `canon.py`, `graph_aut.py`, `summarize.py`).
- `second-check/`: the two separately written checkers (`check_parity_certs.py`, `check_bw.py`) and their report (`REPLAY.md`).
- `data/`: design lists as JSON lines (`d15.jsonl`, `d45.jsonl`, `praeger45.jsonl`, `mcf45.jsonl`, `typeL.jsonl`, `typeC.jsonl`, `typeD.jsonl`, `d40.jsonl`, `d36a.jsonl`, `d39.jsonl`, `d31.jsonl`), the two explicit balanced weighing matrices (`d40_signed0.jsonl`, `d31_signed0.jsonl`), and the index-2-subgroup lift inputs for $(31,16,8)$ (`d31_signed_*.jsonl`). The 49 MB file of 32,548 $(36,15,6)$ adjacency designs is not stored: `python3 src/designs.py d36b raw /tmp/d36b.jsonl` rebuilds it from `raw/sr361566.g6.gz` (SHA-256 of the rebuilt file: `a331bfdceae709e5d1ab1c362250d22ccba79408c51e447df37cc32d38a3cd1f`).
- `raw/`: the two third-party graph6 files read by `second-check/check_parity_certs.py` and `src/designs.py` (`sr361446.g6`, `sr361566.g6.gz`), reproduced unchanged with attribution and not covered by the MIT licence.
- `out/`: result tables (`*.jsonl`, `gf2_d36b.jsonl.gz`), `nauty` canonical forms and group orders (`canon_*.tsv`), control cover witnesses and the `kissat` $\mathrm{PG}(3,3)$ signing witness (`witness/`), and `summary.txt` (the output of `src/summarize.py`).
- `paper/`: this write-up (`note.md`) and the prior-art search for the balanced weighing matrices (`literature_search.md`).
- `verify.sh`, `CHECKSUMS.sha256`, `LICENSE`.
