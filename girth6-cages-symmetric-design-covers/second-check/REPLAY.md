# Second check of the parity certificates and balanced weighing matrices (2026-11-30)

Two checkers written separately from the main programs in `src/`, run on the stored files only.

## 1. Parity certificates for the (36,15,6) designs (`check_parity_certs.py`)

For every design the checker verifies that the matrix is a symmetric $2$-$(36,15,6)$ design (row sums, column sums, all pairwise row intersections) and that its certificate is an odd set of distinct point pairs in which every incidence is toggled an even number of times. The graphs are decoded from the raw graph6 files with a decoder written for this check.

| list | matrices | not a design | certificates valid | invalid | pairs per certificate |
|---|---|---|---|---|---|
| $A + I$ for $\mathrm{srg}(36,14,4,6)$ (`raw/sr361446.g6`, `data/d36a.jsonl`, `out/gf2_d36a.jsonl`) | 180 | 0 | 180 | 0 | 3 to 391 |
| $A$ for $\mathrm{srg}(36,15,6,6)$ (`raw/sr361566.g6.gz`, `out/gf2_d36b.jsonl.gz`) | 32,548 | 0 | 32,548 | 0 | 3 to 419 |

All 180 matrices of the smaller list equal $A + I$ of a graph in `raw/sr361446.g6`. In the larger list, entry `srg36b_NNNNN` belongs to graph number `NNNNN` (counted from 1) of `raw/sr361566.g6.gz`; 2,333 of its certificates have three pairs (together with 7 in the smaller list, 2,340 in total). So none of the 32,728 matrices has a balanced $\mathbb{Z}_2$-signing, as [`paper/note.md`](../paper/note.md) states.

## 2. The two explicit balanced weighing matrices (`check_bw.py`)

| matrix | parameters | support is a symmetric design | $M M^{\top} = k I$ | $M^{\top} M = k I$ | entries $-1$ |
|---|---|---|---|---|---|
| $\mathrm{PG}(3,3)$, `out/cms_d40.jsonl` (self-contained copy in `data/d40_signed0.jsonl`) | $(40,13,4)$ | yes | yes | yes | 258 |
| $\mathrm{PG}(4,2)$ complement, `data/d31_signed0.jsonl` | $(31,16,8)$ | yes | yes | yes | 244 |

Neither matrix is symmetric or skew-symmetric. The $(25,16,10)$ balanced weighing matrices are settled in the separate repository [`omar7550/balanced-weighing-matrices-25-16-10`](https://github.com/omar7550/balanced-weighing-matrices-25-16-10). Prior art for the $(40,13,4)$ and $(31,16,8)$ matrices is documented in [`paper/literature_search.md`](../paper/literature_search.md).

Usage (from the repository root):

```bash
python3 second-check/check_parity_certs.py .
python3 second-check/check_bw.py .
```
