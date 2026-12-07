# Cycle–Odd-Wheel Ramsey Numbers for $W_{11}$: $R(C_n, W_{11}) = 2n - 1$ for All $n > 11$

Self-contained combinatorial proofs and standalone verification scripts establishing the final two open cases of Surahmat's surveyed cycle–odd-wheel Ramsey conjecture ($n > 11$, Radziszowski *Small Ramsey Numbers*, Revision #18, §4.3(j)) for the eleven-vertex wheel $W_{11} = K_1 + C_{10}$:

$$R(C_{13}, W_{11}) = 25, \qquad R(C_{12}, W_{11}) = 23.$$

Combined with Chen, Cheng, Miao, and Ng (2009) ($n \ge 16$) and Shao and Jiang (2026) ($n \in \{14, 15\}$), this proves $R(C_n, W_{11}) = 2n - 1$ for every integer $n \ge 12$, completely settling the surveyed conjecture ($n > 11$) for $W_{11}$. (Under the broader $n \ge 2k$ formulation of Surahmat, Baskoro, and Tomescu (2008), $R(C_{10}, W_{11})$ and $R(C_{11}, W_{11})$ remain open.)

## Contents

- `PAPER.pdf` — Complete, self-contained combinatorial proofs of Theorems 1–2 and Structural Lemmas 2.1–2.5.
- `verify.sh` — One-command verification script (runs in under 2 seconds; requires `g++` with C++17 and `python3` 3.10+).
- `src/verify_bipartite_c10.cpp` — C++17 exhaustive checker for Lemma 2.3(5)(a) (all $236{,}926$ labeled $7$-vertex graphs with $\delta \ge 3$) and two $C_{12}$-complement sub-domains of Lemma 2.4 (all $850{,}668$ unordered $5$-tuples with $|B_i| \in \{6, 7\}$ and all $237{,}336$ unordered $5$-tuples of maximal independent-set complements).
- `src/verify_all.py` — Python verifier for the lower-bound constructions ($2K_{11}, 2K_{12}$), Lemma 2.3(1) ($m = 5, \dots, 10$), Lemma 2.3(6) (all $16{,}384$ graphs), $C_8$ distance-$\{1, 4\}$ triangle-freeness and $C_6 + w$ pair orbits, Lemma 2.5(O1), all forbidden-distance orbit classifications, and verbatim edge-level checks of the $160$ explicit witnesses listed in Section 5 of `PAPER.pdf`.
- `CHECKSUMS.sha256` — SHA-256 checksums for all release files.
- `LICENSE` — MIT License.

## Quick Verification

```bash
sha256sum -c --strict CHECKSUMS.sha256
./verify.sh
```
