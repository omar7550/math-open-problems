# Symmetric design covers and girth-6 graphs for degrees 13, 15, 16, and 19

An elliptic semiplane that is an $m$-fold cover of a symmetric $2$-$(v,k,m)$ design gives a $k$-regular bipartite graph of girth 6 on $2vm$ vertices. The best known graphs of girth 6 have 336, 462, 504, and 720 vertices for degrees 13, 15, 16, and 19. **No graph smaller than these was found; the records stand.**

What this work establishes instead:

1. **$(40,13,4)$, target 320 vertices (< 336).** For all 28 symmetric $2$-$(40,13,4)$ designs tested—the point-plane design of $\mathrm{PG}(3,3)$ and $A + I$ for the 28 strongly regular graphs $\mathrm{srg}(40,12,2,4)$ (one of which reproduces $\mathrm{PG}(3,3)$)—there is no elliptic semiplane $160_{13}$ over the design: no regular cover over $\mathbb{Z}_4$ or $\mathbb{Z}_2 \times \mathbb{Z}_2$ and no cover with arbitrary permutation voltages in $S_4$. All regular and general exclusions carry `drat-trim`-verified proofs in the encoding without implied block-pair clauses, with solver cross-checks detailed below.
2. **$(36,15,6)$, target 432 vertices (< 462).** None of the 32,728 incidence matrices obtained from strongly regular graphs—$A$ for the 32,548 graphs $\mathrm{srg}(36,15,6,6)$ and $A + I$ for the 180 graphs $\mathrm{srg}(36,14,4,6)$, forming 31,451 pairwise non-isomorphic designs—has a balanced signing over $\mathbb{Z}_2$, hence none has a regular cover over $\mathbb{Z}_6$ or $S_3$. Each exclusion has an explicit parity certificate over $\mathrm{GF}(2)$, and a separately written checker ([`second-check/check_parity_certs.py`](second-check/check_parity_certs.py)) accepts all 32,728 of them ([`second-check/REPLAY.md`](second-check/REPLAY.md)). Covers with general $S_6$ voltages were not tested.
3. **$(25,16,10)$, target 500 vertices (< 504).** This row was only partly decided here; it is settled completely across all 78 symmetric $2$-$(25,16,10)$ designs in the separate repository [`omar7550/balanced-weighing-matrices-25-16-10`](https://github.com/omar7550/balanced-weighing-matrices-25-16-10).
4. **By-products (balanced weighing matrices).** The sweep produced two explicit balanced weighing matrices checked in exact integers ($M M^{\top} = M^{\top} M = k I$ with support equal to the stated symmetric design): a $W(40,13)$ on $\mathrm{PG}(3,3)$ ([`data/d40_signed0.jsonl`](data/d40_signed0.jsonl), [`out/cms_d40.jsonl`](out/cms_d40.jsonl)) and a $W(31,16)$ on the complement of $\mathrm{PG}(4,2)$ ([`data/d31_signed0.jsonl`](data/d31_signed0.jsonl)). The $(31,16,8)$ matrix is known since 1995 (Arasu, Dillon, Jungnickel, and Pott 1995). For $(40,13,4)$, a $\mathrm{BW}(40,13,4)$ was announced by R. Mathon (private communication, cited by de Caen, Gregory, and Pritikin 1993); to our knowledge no explicit matrix has been published ([`paper/literature_search.pdf`](paper/literature_search.pdf)). We claim neither matrix as novel.
5. **Controls.** Baker's elliptic semiplane $45_7$ on 45 points is recovered as a $\mathbb{Z}_3$ cover of $\mathrm{PG}(3,2)$ ([`out/witness/PG32.reg_Z3.edges`](out/witness/PG32.reg_Z3.edges)), and an elliptic semiplane $135_{12}$ with Mathon's parameters is recovered as a $\mathbb{Z}_3$ cover of the point-imprimitive flag-transitive $(45,12,3)$ design ([`data/praeger45.jsonl`](data/praeger45.jsonl), [`out/witness/praeger45_imprimitive.reg_Z3.edges`](out/witness/praeger45_imprimitive.reg_Z3.edges); built from Alavi, Bayat, and Daneshkhah, [arXiv:2002.04948](https://arxiv.org/abs/2002.04948), Example 2.4), not of any adjacency design of $\mathrm{srg}(45,12,3,3)$.

Full mathematical write-up: [`paper/note.pdf`](paper/note.pdf). Literature search on the balanced weighing matrices: [`paper/literature_search.pdf`](paper/literature_search.pdf).

---

## Context and Credit

This repository is the companion of [`omar7550/elliptic-semiplanes-k11`](https://github.com/omar7550/elliptic-semiplanes-k11) and [`omar7550/balanced-weighing-matrices-25-16-10`](https://github.com/omar7550/balanced-weighing-matrices-25-16-10): it uses the same construction (elliptic semiplanes as $m$-fold covers of symmetric $2$-$(v,k,m)$ designs, whose Levi graphs are $k$-regular bipartite graphs of girth 6 on $2vm$ vertices) across other parameter sets targeting the $(13,6)$, $(15,6)$, $(16,6)$, and $(19,6)$ cage bounds.

**Method credit:** The $\mathrm{GF}(2)$ parity conditions used for the $(36,15,6)$ exclusions are equation (3.2) of W. de Launey, *"Signing balanced incomplete block designs over the group of order two"*, *J. Combin. Math. Combin. Comput.* **11** (1992), 73–82. De Launey observed that these linear constraints alone can rule a design out and that they reduce the search space for $(40,13,4)$ from $2^{468}$ to $2^{43}$. The parity filter is de Launey's constraint system, not an original device.

**Credit and third-party data:**
- **Included third-party raw files (not covered by the MIT licence):** [`raw/sr361446.g6`](raw/sr361446.g6) (180 graphs $\mathrm{srg}(36,14,4,6)$) and [`raw/sr361566.g6.gz`](raw/sr361566.g6.gz) (32,548 graphs $\mathrm{srg}(36,15,6,6)$) are reproduced unchanged from B. D. McKay's graph catalogue ([`graphs.html`](https://users.cecs.anu.edu.au/~bdm/data/graphs.html): [`sr361446.g6`](https://users.cecs.anu.edu.au/~bdm/data/sr361446.g6), [`sr361566.g6.gz`](https://users.cecs.anu.edu.au/~bdm/data/sr361566.g6.gz)), based on the enumerations by E. Spence and B. D. McKay. They are included only because [`second-check/check_parity_certs.py`](second-check/check_parity_certs.py) and [`src/designs.py`](src/designs.py) read them directly; they remain third-party data attributed to their authors and are not covered by the MIT licence of this repository.
- **Third-party raw files cited by URL (not redistributed):** McKay's [`sr401224.g6`](https://users.cecs.anu.edu.au/~bdm/data/sr401224.g6) (28 graphs $\mathrm{srg}(40,12,2,4)$), and E. Spence's [`15-7-3`](https://www.maths.gla.ac.uk/~es/symmdes/15-7-3) and [`srgraphs.php`](https://www.maths.gla.ac.uk/~es/srgraphs.php) (78 graphs $\mathrm{srg}(45,12,3,3)$ and 28 graphs $\mathrm{srg}(40,12,2,4)$). The derived design catalogues [`data/d40.jsonl`](data/d40.jsonl), [`data/d36a.jsonl`](data/d36a.jsonl), [`data/d15.jsonl`](data/d15.jsonl), and [`data/d45.jsonl`](data/d45.jsonl) derive from those third-party sources and remain attributed to their original authors.
- The point-imprimitive flag-transitive $(45,12,3)$ design ([`data/praeger45.jsonl`](data/praeger45.jsonl)) is built from the generators and base block in S. H. Alavi, M. Bayat, and A. Daneshkhah, [arXiv:2002.04948](https://arxiv.org/abs/2002.04948), Example 2.4. Baker's $45_7$, the classical projective designs, and the type-L, type-C, and type-D controls are classical.

---

## How it was checked

Every statement in [`paper/note.pdf`](paper/note.pdf) is categorised below by its basis and evidence (matching Sections 4, 9, and 10 of [`paper/note.pdf`](paper/note.pdf)):

| # | Statement | Basis | Evidence |
|---|---|---|---|
| 1 | No regular $\mathbb{Z}_4$ cover exists for any of the 28 $(40,13,4)$ designs in the list (29 matrices) | SAT ([`src/cover_encode.py`](src/cover_encode.py)) | `kissat` 4.0.4 and `CaDiCaL` agree (29/29 UNSAT); `drat-trim` VERIFIED for all 29 in both encodings (`--nodual` and with implied block-pair clauses) ([`out/d40.jsonl`](out/d40.jsonl), [`out/d40_proofs.jsonl`](out/d40_proofs.jsonl), [`out/d40_proofs_nodual.jsonl`](out/d40_proofs_nodual.jsonl)) |
| 2 | No regular $\mathbb{Z}_2 \times \mathbb{Z}_2$ cover exists for the 27 non-classical $(40,13,4)$ designs | SAT ([`src/cover_encode.py`](src/cover_encode.py)) | `kissat` and `CaDiCaL` agree (27/27 UNSAT); `drat-trim` VERIFIED for all 27 in both encodings ([`out/d40.jsonl`](out/d40.jsonl), [`out/d40_proofs.jsonl`](out/d40_proofs.jsonl), [`out/d40_proofs_nodual.jsonl`](out/d40_proofs_nodual.jsonl)) |
| 3 | No regular $\mathbb{Z}_2 \times \mathbb{Z}_2$ cover exists for $\mathrm{PG}(3,3)$ | SAT ([`src/cover_encode.py`](src/cover_encode.py), [`src/z2t_cms.py`](src/z2t_cms.py)) | Encoding without implied clauses: `kissat` UNSAT (132 s and 475 s), `CaDiCaL` 3.1 UNSAT (217 s), `CryptoMiniSat` 5.18 UNSAT (370 s); `drat-trim` VERIFIED (182 MB proof, 132 s) ([`out/d40_proofs_nodual.jsonl`](out/d40_proofs_nodual.jsonl), [`out/pg33_nodual.jsonl`](out/pg33_nodual.jsonl), [`out/cms_d40_nodual.jsonl`](out/cms_d40_nodual.jsonl)) |
| 4 | No general $S_4$ cover (hence no elliptic semiplane $160_{13}$) exists for the 27 non-classical $(40,13,4)$ designs | SAT ([`src/cover_encode.py`](src/cover_encode.py)) | `kissat` and `CaDiCaL` agree in the encoding with implied clauses (27/27 UNSAT, no proofs); `kissat` again without implied clauses with 27/27 `drat-trim` VERIFIED ([`out/d40.jsonl`](out/d40.jsonl), [`out/d40_proofs_nodual.jsonl`](out/d40_proofs_nodual.jsonl)) |
| 5 | No general $S_4$ cover (hence no elliptic semiplane $160_{13}$) exists for $\mathrm{PG}(3,3)$ | SAT ([`src/cover_encode.py`](src/cover_encode.py)) | Encoding without implied clauses: `kissat` UNSAT (882 s in [`out/pg33_nodual.jsonl`](out/pg33_nodual.jsonl); second `kissat` run 691 s with 727 MB proof `drat-trim` VERIFIED in 358 s in [`out/pg33_proofs.jsonl`](out/pg33_proofs.jsonl)); `CaDiCaL` gave no verdict |
| 6 | None of the 32,728 $(36,15,6)$ incidence matrices (31,451 designs) has a balanced $\mathbb{Z}_2$-signing, hence none has a regular cover over $\mathbb{Z}_6$ or $S_3$ | Linear algebra over $\mathrm{GF}(2)$ (de Launey 1992, eq. (3.2); [`src/gf2_filter.py`](src/gf2_filter.py)) | Explicit parity certificate per design ([`out/gf2_d36a.jsonl`](out/gf2_d36a.jsonl), [`out/gf2_d36b.jsonl.gz`](out/gf2_d36b.jsonl.gz)), point pairs only (3 to 419 pairs; 2,340 with 3 pairs), checked by [`src/verify_gf2_cert.py`](src/verify_gf2_cert.py) and accepted 32,728/32,728 by the separately written checker [`second-check/check_parity_certs.py`](second-check/check_parity_certs.py) ([`second-check/REPLAY.md`](second-check/REPLAY.md)); `CryptoMiniSat` agrees on 4 tested designs ([`out/cms_ctl.jsonl`](out/cms_ctl.jsonl), [`out/cms_cli_ctl.jsonl`](out/cms_cli_ctl.jsonl)). General $S_6$ covers were not tested |
| 7 | Explicit balanced weighing matrices $W(40,13)$ on $\mathrm{PG}(3,3)$ and $W(31,16)$ on the complement of $\mathrm{PG}(4,2)$ | Exact integer arithmetic | Checked by [`src/verify_signing.py`](src/verify_signing.py) and the separately written checker [`second-check/check_bw.py`](second-check/check_bw.py): $M M^{\top} = M^{\top} M = k I$ and support equals the stated symmetric design ([`data/d40_signed0.jsonl`](data/d40_signed0.jsonl), [`out/cms_d40.jsonl`](out/cms_d40.jsonl), [`data/d31_signed0.jsonl`](data/d31_signed0.jsonl); second $\mathrm{PG}(3,3)$ signing from `kissat` in [`out/witness/PG33.bal_Z2.json`](out/witness/PG33.bal_Z2.json)) |
| 8 | Controls: Baker's $45_7$, $135_{12}$ over the point-imprimitive flag-transitive $(45,12,3)$ design, and non-existence of $S_3$ covers of the 78 $\mathrm{srg}(45,12,3,3)$ adjacency designs | SAT + independent graph verifier ([`src/verify_cover.py`](src/verify_cover.py)) | Positive witnesses pass [`src/verify_cover.py`](src/verify_cover.py) ([`out/witness/`](out/witness/)); negative controls UNSAT with `kissat` and `CaDiCaL`, DRAT verified (86 for $\mathbb{Z}_3$, 78 for $S_3$ without implied clauses; [`out/controls.jsonl`](out/controls.jsonl), [`out/controls_proofs.jsonl`](out/controls_proofs.jsonl)) |

CNF and DRAT files were deleted after checking (the $\mathrm{PG}(3,3)$ $\mathbb{Z}_2 \times \mathbb{Z}_2$ proof is 182 MB and the $\mathrm{PG}(3,3)$ $S_4$ proof is 727 MB). Every proof line in the result files stores the SHA-256 hash of its CNF, and [`src/cover_encode.py`](src/cover_encode.py) regenerates every CNF deterministically. A DRAT check certifies unsatisfiability of a CNF file; correspondence between the CNF and the geometric problem rests on the encoding specification in [`paper/note.pdf`](paper/note.pdf) and the positive and negative controls in [`out/controls.jsonl`](out/controls.jsonl).

---

## Verify it yourself

On Linux with Python 3.10+ (standard library only), run:

```bash
chmod +x verify.sh
./verify.sh
```

`verify.sh` writes only to a temporary directory (leaving all repository files untouched) and runs six checks:

1. Verifies SHA-256 checksums of every file against [`CHECKSUMS.sha256`](CHECKSUMS.sha256).
2. Re-checks all 32,728 $(36,15,6)$ designs and parity certificates from [`raw/sr361446.g6`](raw/sr361446.g6), [`raw/sr361566.g6.gz`](raw/sr361566.g6.gz), [`data/d36a.jsonl`](data/d36a.jsonl), [`out/gf2_d36a.jsonl`](out/gf2_d36a.jsonl), and [`out/gf2_d36b.jsonl.gz`](out/gf2_d36b.jsonl.gz) with the separately written checker [`second-check/check_parity_certs.py`](second-check/check_parity_certs.py) (about 45 seconds).
3. Verifies the two explicit balanced weighing matrices—$(40,13,4)$ on $\mathrm{PG}(3,3)$ and $(31,16,8)$ on the complement of $\mathrm{PG}(4,2)$—in exact integers ($M M^{\top} = M^{\top} M = k I$ and symmetric design support) using [`second-check/check_bw.py`](second-check/check_bw.py) and [`src/verify_signing.py`](src/verify_signing.py).
4. Verifies in exact integers that all 29 incidence matrices in [`data/d40.jsonl`](data/d40.jsonl) are valid symmetric $2$-$(40,13,4)$ designs (both row and column weights 13 and pairwise intersections 4).
5. Checks the logged DRAT proof tables for $(40,13,4)$ ([`out/d40_proofs_nodual.jsonl`](out/d40_proofs_nodual.jsonl), [`out/pg33_proofs.jsonl`](out/pg33_proofs.jsonl)) and deterministically regenerates 9 representative CNFs (`PG33`, `srg40_01pI`, and `srg40_27pI` across `reg:Z4`, `reg:Z2xZ2`, and `perm`, without implied clauses), matching their logged `cnf_sha256` hashes byte-for-byte.
6. Verifies the control witnesses for Baker's $45_7$ ([`out/witness/PG32.reg_Z3.edges`](out/witness/PG32.reg_Z3.edges)) and $135_{12}$ ([`out/witness/praeger45_imprimitive.reg_Z3.edges`](out/witness/praeger45_imprimitive.reg_Z3.edges)) using [`src/verify_cover.py`](src/verify_cover.py).

At the end, `verify.sh` prints commands for optional checks that require external tools (`kissat`, `cadical`, `drat-trim`, `cryptominisat` / `pycryptosat`, and `nauty`'s `labelg` and `dreadnaut`).

---

## File Layout

- [`paper/note.pdf`](paper/note.pdf) — Complete mathematical write-up, solver and encoding tables, evidence summary, and open cases
- [`paper/literature_search.pdf`](paper/literature_search.pdf) — Literature search on the $(31,16,8)$ and $(40,13,4)$ balanced weighing matrices and de Launey (1992)
- [`verify.sh`](verify.sh) — One-command verification script (Linux, Python 3.10+ stdlib only)
- [`CHECKSUMS.sha256`](CHECKSUMS.sha256) — SHA-256 checksums for every file in the tree except itself
- [`second-check/`](second-check/) — Separately written checkers ([`second-check/check_parity_certs.py`](second-check/check_parity_certs.py), [`second-check/check_bw.py`](second-check/check_bw.py)) and their report ([`second-check/REPLAY.md`](second-check/REPLAY.md))
- [`src/`](src/) — Primary Python programs: CNF encoders ([`src/cover_encode.py`](src/cover_encode.py)), batch runner ([`src/run_cover.py`](src/run_cover.py)), GF(2) parity filter and checker ([`src/gf2_filter.py`](src/gf2_filter.py), [`src/verify_gf2_cert.py`](src/verify_gf2_cert.py)), CryptoMiniSat drivers ([`src/z2_cms.py`](src/z2_cms.py), [`src/z2_cms_cli.py`](src/z2_cms_cli.py), [`src/z2t_cms.py`](src/z2t_cms.py), [`src/z2_enum.py`](src/z2_enum.py)), exact verifiers ([`src/verify_cover.py`](src/verify_cover.py), [`src/verify_signing.py`](src/verify_signing.py)), design builders ([`src/designs.py`](src/designs.py), [`src/had40.py`](src/had40.py), [`src/gen49.py`](src/gen49.py), [`src/make_signed.py`](src/make_signed.py)), group tables ([`src/groups.py`](src/groups.py)), isomorphism/automorphism tools ([`src/canon.py`](src/canon.py), [`src/graph_aut.py`](src/graph_aut.py), [`src/signing_classes.py`](src/signing_classes.py)), and summary script ([`src/summarize.py`](src/summarize.py))
- [`data/`](data/) — Design catalogues ([`data/d40.jsonl`](data/d40.jsonl), [`data/d36a.jsonl`](data/d36a.jsonl), [`data/d31.jsonl`](data/d31.jsonl), [`data/d39.jsonl`](data/d39.jsonl), [`data/d15.jsonl`](data/d15.jsonl), [`data/d45.jsonl`](data/d45.jsonl), [`data/praeger45.jsonl`](data/praeger45.jsonl), [`data/mcf45.jsonl`](data/mcf45.jsonl), [`data/typeL.jsonl`](data/typeL.jsonl), [`data/typeC.jsonl`](data/typeC.jsonl), [`data/typeD.jsonl`](data/typeD.jsonl)), the two explicit balanced weighing matrices ([`data/d40_signed0.jsonl`](data/d40_signed0.jsonl), [`data/d31_signed0.jsonl`](data/d31_signed0.jsonl)), and index-2-subgroup lift inputs for $(31,16,8)$ (`data/d31_signed_*.jsonl`)
- [`raw/`](raw/) — Third-party graph6 files read by `second-check/check_parity_certs.py` and `src/designs.py` ([`raw/sr361446.g6`](raw/sr361446.g6), [`raw/sr361566.g6.gz`](raw/sr361566.g6.gz)); reproduced unchanged with attribution and not covered by the MIT licence
- [`out/`](out/) — Result tables for $(40,13,4)$ ([`out/d40.jsonl`](out/d40.jsonl), [`out/d40_nodual.jsonl`](out/d40_nodual.jsonl), [`out/d40_proofs.jsonl`](out/d40_proofs.jsonl), [`out/d40_proofs_nodual.jsonl`](out/d40_proofs_nodual.jsonl), [`out/pg33_nodual.jsonl`](out/pg33_nodual.jsonl), [`out/pg33_proofs.jsonl`](out/pg33_proofs.jsonl), [`out/pg33_extra.jsonl`](out/pg33_extra.jsonl), [`out/cms_d40.jsonl`](out/cms_d40.jsonl), [`out/cms_d40_nodual.jsonl`](out/cms_d40_nodual.jsonl)), $(36,15,6)$ parity certificates ([`out/gf2_d36a.jsonl`](out/gf2_d36a.jsonl), [`out/gf2_d36b.jsonl.gz`](out/gf2_d36b.jsonl.gz)), $(31,16,8)$ and $(39,19,9)$ runs ([`out/d31.jsonl`](out/d31.jsonl), [`out/cms_d31.jsonl`](out/cms_d31.jsonl), [`out/d31_lift.jsonl`](out/d31_lift.jsonl), [`out/d39.jsonl`](out/d39.jsonl)), controls ([`out/controls.jsonl`](out/controls.jsonl), [`out/controls_proofs.jsonl`](out/controls_proofs.jsonl), [`out/cms_ctl.jsonl`](out/cms_ctl.jsonl), [`out/cms_cli_ctl.jsonl`](out/cms_cli_ctl.jsonl), [`out/gf2_ctl.jsonl`](out/gf2_ctl.jsonl)), `nauty` canonical forms (`out/canon_*.tsv`), control cover witnesses and the `kissat` $\mathrm{PG}(3,3)$ signing witness ([`out/witness/`](out/witness/)), and [`out/summary.txt`](out/summary.txt)
- [`LICENSE`](LICENSE) — MIT licence

---

## What is open

- **$(40,13,4)$:** symmetric $2$-$(40,13,4)$ designs outside the 28-design list (many exist beyond $\mathrm{PG}(3,3)$ and the 27 designs with an all-absolute polarity).
- **$(36,15,6)$:** covers with general $S_6$ voltages (not tested for any design); symmetric $2$-$(36,15,6)$ designs not of the form $A$ or $A + I$ for these strongly regular graphs; whether any symmetric $2$-$(36,15,6)$ design admits a balanced $\mathbb{Z}_2$-signing.
- **$(31,16,8)$:** the complement of $\mathrm{PG}(4,2)$ over the five groups of order 8 (direct runs UNKNOWN at ~495 s; one balanced $\mathbb{Z}_2$-signing gave 17/17 UNSAT lift instances, but the other signings were not enumerated, so the design is UNKNOWN); other symmetric $2$-$(31,16,8)$ designs were not built.
- **$(39,19,9)$:** 2 isomorphism classes built in [`data/d39.jsonl`](data/d39.jsonl); the $\mathbb{Z}_3$ filter on one of them timed out at 7 minutes (UNKNOWN).
- **$(41,16,6)$ and $(49,16,5)$:** no designs constructed, nothing tested.

---

## Status

This work is **computer-assisted**, is **not formalised** in a proof assistant, and has **not been peer reviewed**. No smaller graph of girth 6 was found for degrees 13, 15, 16, or 19, and the known upper bounds of 336, 462, 504, and 720 vertices stand. For the two balanced weighing matrices included here, $(31,16,8)$ is known (Arasu, Dillon, Jungnickel, and Pott 1995), and $(40,13,4)$ was announced by R. Mathon (private communication, cited by de Caen, Gregory, and Pritikin 1993) with no published explicit matrix found in our search ([`paper/literature_search.pdf`](paper/literature_search.pdf)).

---

## References

1. W. de Launey, *Signing balanced incomplete block designs over the group of order two*, J. Combin. Math. Combin. Comput. **11** (1992), 73–82.
2. W. de Launey, *$(O,G)$-designs and applications*, PhD thesis, University of Sydney (1987), Table 3.2.
3. K. T. Arasu, J. F. Dillon, D. Jungnickel, and A. Pott, *The solution of the Waterloo problem*, J. Combin. Theory Ser. A **71** (1995), 316–331.
4. D. de Caen, D. A. Gregory, and D. Pritikin, *Minimum biclique partitions of the complete multigraph and related designs*, in R. Rees (ed.), *Graphs, Matrices, and Designs*, Dekker (1993), 93–119 (excerpt consulted; full text not accessed).
5. D. Jungnickel and H. Kharaghani, *Balanced generalized weighing matrices and their applications*, Le Matematiche **59** (2004), 225–261.
6. H. Kharaghani, T. Pender, and S. Suda, *A family of balanced generalized weighing matrices*, Combinatorica **42** (2022), 881–894 ([arXiv:2103.04583](https://arxiv.org/abs/2103.04583)).
7. S. H. Alavi, M. Bayat, and A. Daneshkhah, *Almost simple groups of Lie type and symmetric designs with $\lambda$ prime*, [arXiv:2002.04948](https://arxiv.org/abs/2002.04948) (2020), Example 2.4.
8. D. M. Gordon, *Cyclic relative difference sets and circulant weighing matrices*, J. Alg. Comb. **63** (2026), 24 ([arXiv:2501.14924](https://arxiv.org/abs/2501.14924)).
9. E. Spence, *Strongly regular graphs* ([`srgraphs.php`](https://www.maths.gla.ac.uk/~es/srgraphs.php)) and *Symmetric $2$-$(15,7,3)$ designs* ([`15-7-3`](https://www.maths.gla.ac.uk/~es/symmdes/15-7-3)).
10. B. D. McKay, *Combinatorial data — strongly regular graphs* ([`graphs.html`](https://users.cecs.anu.edu.au/~bdm/data/graphs.html): [`sr401224.g6`](https://users.cecs.anu.edu.au/~bdm/data/sr401224.g6), [`sr361446.g6`](https://users.cecs.anu.edu.au/~bdm/data/sr361446.g6), [`sr361566.g6.gz`](https://users.cecs.anu.edu.au/~bdm/data/sr361566.g6.gz)).
11. B. D. McKay and A. Piperno, *Practical graph isomorphism, II*, J. Symbolic Comput. **60** (2014), 94–112 (`nauty`: `labelg`, `dreadnaut`).
12. M. J. H. Heule, W. A. Hunt, Jr., and N. Wetzler, *Trimming while checking clausal proofs*, FMCAD 2013 (`drat-trim`).

---

## Licence

MIT License — see [`LICENSE`](LICENSE). The licence applies to the programs, documentation, and generated outputs of this repository. The third-party graph6 files [`raw/sr361446.g6`](raw/sr361446.g6) and [`raw/sr361566.g6.gz`](raw/sr361566.g6.gz) are reproduced unchanged with attribution and are not covered by this licence; the derived design catalogues built from E. Spence's and B. D. McKay's lists remain attributed to their original authors.
