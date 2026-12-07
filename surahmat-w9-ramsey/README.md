# Cycle–Odd-Wheel Ramsey Numbers for $W_9$: $R(C_n, W_9) = 2n - 1$ for All $n > 9$

This repository contains the complete, self-contained combinatorial proofs and independent computational verification suite establishing the three remaining open cases of the surveyed cycle–odd-wheel Ramsey conjecture ($n > 2k + 1$, Radziszowski DS1.18 §4.3(j)) for the nine-vertex wheel $W_9 = K_1 + C_8$:

$$R(C_{12}, W_9) = 23, \qquad R(C_{11}, W_9) = 21, \qquad R(C_{10}, W_9) = 19.$$

Combined with Chen, Cheng, Miao, and Ng (*Appl. Math. Lett.* 22, 2009, 1875–1876), who proved $R(C_n, W_{2k+1}) = 2n - 1$ for all $n \ge 3k + 1$, this proves $R(C_n, W_9) = 2n - 1$ for every $n \ge 10$, completely settling the surveyed conjecture ($n > 9$) for $W_9$. (Under the broader $n \ge 2k$ formulation of Surahmat, Baskoro, and Tomescu, *Graphs Combin.* 24, 2008, $n = 8$ was proved by Shao and Jiang, arXiv:2609.39508, and $R(C_9, W_9)$ remains open.)

## Contents

- `PAPER.pdf` — Complete, purely combinatorial, self-contained proofs of Theorems 1–3 and all supporting structural lemmas (Lemmas 2.1–2.5).
- `verify.sh` — One-command independent verification script (runs in ~2 seconds; requires `g++` with C++17 and `Python 3.10+`).
- `src/verify_bipartite_c8.cpp` — Exhaustive C++17 verifier for Lemma 2.4 (Bipartite $C_8$ Lemma on $(4, 10)$) across the full domain ($414{,}929$ $S_{10}$-equivalence classes with all $|B_i| \ge 5$), all $2{,}699{,}004$ unordered triples of $5$-subsets of $[10]$ (with $B_0$ fixed), and all $10{,}009{,}125$ unordered $4$-tuples of complements of independent sets of $C_{10}$.
- `src/verify_all.py` — Independent Python verifier for lower-bound constructions ($2K_9, 2K_{10}, 2K_{11}$), finite small-graph path lemmas (Lemma 2.3(1) for $m = 5, \dots, 9$, Lemma 2.3(2), (4), (5), plus the tightness witness for Lemma 2.3(3)), observation (O1) of Lemma 2.5, $D_{10}$/$D_8$ König matching orbits, and verbatim edge/distinctness validation of the $79$ explicit chord, bridge, and small-component witnesses in Lemmas 2.3(4)–(5) and Sections 3–5.
- `CHECKSUMS.sha256` — SHA-256 checksums for verification of repository integrity.

## Quick Verification

```bash
./verify.sh
```

## License

MIT License (see `LICENSE`).
