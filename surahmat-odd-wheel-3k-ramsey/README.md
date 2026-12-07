# Cycle–Odd-Wheel Ramsey Numbers Beyond $n \ge 3k + 1$

Self-contained combinatorial proofs and standalone zero-float verification suite establishing:

- **Theorem 1:** $R(C_{3k}, W_{2k+1}) = 6k - 1$ for every integer $k \ge 6$.
- **Theorem 2:** $R(C_{3k-1}, W_{2k+1}) = 6k - 3$ for every odd integer $k \ge 7$.

Here $W_s = K_1 + C_{s-1}$ denotes the wheel of order $s$ (vertex-order convention, matching Radziszowski's Dynamic Survey DS1 §4.3(j)). Combined with Chen, Cheng, Miao, and Ng (2009) ($n \ge 3k + 1$), Theorem 1 establishes $R(C_n, W_{2k+1}) = 2n - 1$ for all $k \ge 6$ and all $n \ge 3k$ (providing the first published proofs for all $495$ previously open cases $k \in \{6, \dots, 499\} \cup \{501\}$). Combined with Theorem 1, Chen et al. (2009), and Shao and Jiang (2026) ($k \in \{3, 5\}$), Theorem 2 establishes $R(C_n, W_{2k+1}) = 2n - 1$ for every odd $k \ge 3$ and every $n \ge 3k - 1$ (providing the first published proofs for all $247$ previously open cases of odd $k \in \{7, \dots, 499\}$).

## Contents

- `PAPER.pdf` — Complete, self-contained pure combinatorial proofs of Theorems 1 and 2.
- `verify.sh` — One-command verification script (`python3 -I src/verify_general_k.py`).
- `src/verify_general_k.py` — Standalone zero-float, zero-`assert` Python verifier checking the lower-bound structure properties ($2K_{3k-1}, 2K_{3k-2}$), Lemma 2.1(2) blue-$C_{2k}$ cycles ($k = 3 \dots 50$), Lemma 2.2(1)–(2) path constructions, the Lemma 2.3 tight boundary ($32{,}768$ labeled $6$-vertex graphs), small-$k$ exhaustive checks of Lemmas 2.4 and 2.5, and the Step 2 ($s \ge 2, |B| \ge 2k - 1$) and Step 3 cut-parameter arithmetic across $k \le 100$.
- `CHECKSUMS.sha256` — SHA-256 digests of all release files.
- `LICENSE` — MIT License.

## Running Verification

```bash
sha256sum -c --strict CHECKSUMS.sha256
./verify.sh
```

Requirements: Python 3.10+. Runtime is under 2 seconds.
