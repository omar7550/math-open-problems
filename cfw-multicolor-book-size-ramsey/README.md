# Homomorphic Turán–Ramsey Lower Bounds and Refutation of Conlon–Fox–Wigderson Conjecture 5.3 on Multicolor Book Size Ramsey Numbers

This repository contains the proof manuscript (`PAPER.pdf`) and a standalone, zero-float exact Python verification script (`src/verify_book_size_ramsey.py`) establishing:

1. **Multicolor Homomorphic Turán–Ramsey Lower Bound (Theorem 1):** For every connected graph $H$ with $|V(H)| \ge 2$ and every integer $q \ge 2$,
   $$\hat{r}(H; q) \ge \binom{r_{\mathrm{hom}}(H; q - 1) - 1}{2}\,\Delta(H)\,\bigl(|V(H)| - 1\bigr),$$
   where $r_{\mathrm{hom}}(H; q - 1)$ is the $(q - 1)$-color homomorphic Ramsey number satisfying $r_{\mathrm{hom}}(H; 1) = \chi(H)$ and $r(K_{\omega(H)}; c) \le r_{\mathrm{hom}}(H; c) \le r(K_{\chi(H)}; c)$ (with exponential separation when $\omega(H) < \chi(H)$: $r_{\mathrm{hom}}(C_5; 2) = 5 < 6 = r(K_3; 2)$ and $r_{\mathrm{hom}}(C_{2t+1}; c) = 2^c + 1$ for $t \ge 2^{c-1}$ versus Schur's $r(K_3; c) \ge (3^c + 3)/2$).
2. **Exponential Refutation of Conlon–Fox–Wigderson Conjecture 5.3 (Theorem 2):** For every $q \ge 2$, $k \ge 2$, and $n \ge 1$,
   $$\hat{r}\bigl(B_n^{(k)}; q\bigr) \ge \binom{r(K_{k+1}; q - 1) - 1}{2}(n + k - 1)^2,$$
   exceeding the conjectured order $q^k n^2 r(K_k; q - 1)$ of Conlon–Fox–Wigderson (*Combinatorica* 43 (2023), Conjecture 5.3) by at least $\frac{5}{18} r(K_{k+1}; q - 1) / q^k = 2^{\Omega_q(k)}$ for every fixed $q \ge 11$ (via Wigderson's multicolor Ramsey bound) and by a completely self-contained elementary proof for every fixed $q \ge 19$. For triangle-books ($k = 2$), this yields $\hat{r}(B_n^{(2)}; q) = \Omega((3.199)^{2q} n^2)$ (and elementarily $\Omega(9^q n^2)$) versus $2 q^2 n^2$.
3. **Book-Host Spine Barrier and Explicit Multicolor Upper Bound (Theorem 3):** Any generalized book host $B_N^{(K)} = K_K + \overline{K_N}$ that is $q$-Ramsey for $B_n^{(k)}$ requires spine size $K \ge (r(K_k; q - 1) - 1)(n + k - 1) + 1$ regardless of $N$, and $r(B_n^{(k_1)}, \dots, B_n^{(k_q)}) \le \bigl(n - 1 + \frac{1}{q-1}\bigr)\binom{k_1+\dots+k_q}{k_1,\dots,k_q} + 1 - \frac{1}{q-1} \le n \binom{k_1+\dots+k_q}{k_1,\dots,k_q}$.

## Files

- `PAPER.pdf` — Full self-contained mathematical paper with proofs of Theorems 1–3.
- `src/verify_book_size_ramsey.py` — Pure Python 3 standard-library exact-arithmetic verification script (zero floats, zero `/` division operators, zero `assert` statements).
- `verify.sh` — Reproducible verification entry point (checks SHA-256 checksums and runs deterministic `-I -B` and `-I -B -O` verification passes).
- `CHECKSUMS.sha256` — SHA-256 integrity manifest for the repository files.
- `LICENSE` — MIT License.

## Verification

Requires Python 3.10+ (for `int.bit_count`) and `sha256sum`. Run from the repository root (or from any other working directory via `/path/to/verify.sh`):

```bash
./verify.sh
# or from any other working directory:
/path/to/verify.sh
```

The general proofs of Theorems 1–3 are established analytically in `PAPER.pdf`; the script independently certifies the finite homomorphic Ramsey separation $r_{\mathrm{hom}}(C_5; 2) = 5 < 6 \le r(K_3; 2)$ (all $1024$ $K_5$ colorings, $K_4 = P_4 \sqcup P_4$, and triangle-free $K_5 = C_5 \sqcup C_5$) and Schur's inductive construction lengths $s(c) = (3^c - 1)/2$ for $1 \le c \le 5$ (sum-free verified exhaustively for $1 \le c \le 4$), four adversarial Theorem 1 peeling/max-cut test graphs, exact integer Erdős (1947) certificates for $3 \le t \le 40$ alongside the analytic threshold checks, exact integer threshold certificates for $q \ge 19$ (elementary) and $q \ge 11$ (Wigderson), the Theorem 3(1) $B_{15}^{(20)}$ 3-coloring witness, and the exact multinomial book-Ramsey recurrence for $q \in \{2, 3, 4\}$.
