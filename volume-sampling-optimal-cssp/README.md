# Tightness, Grassmannian Separation, and Exact Variance of Volume Sampling versus Optimal Column Subset Selection

This module resolves Open Problem 4.7 (Section 4.2, scribe Mark Fornace) from the Simons Workshop problem collection *Linear Systems and Eigenvalue Problems: Open Questions from a Simons Workshop* (`arXiv:2602.05394v3`), comparing the minimax optimal trace error $x_k(\lambda)$ of column subset selection (Nyström approximation) with the $k$-DPP volume-sampling expectation $y_k(\lambda) = (k+1) e_{k+1}(\lambda)/e_k(\lambda)$, together with the companion question on the variance of volume sampling.

## Contents

- `paper.pdf` — Complete self-contained research paper containing full proofs of Theorems 1–4 and Lemmas 1–7.
- `src/verify_vscssp.py` — Pure exact-arithmetic Python verification script (zero external imports, zero floating-point arithmetic, zero true-division `/` operators) verifying Theorem 1 equality witnesses, Theorem 2 block Schur–Horn witnesses and 9,100 binomial positivity certificates, the Theorem 3 golden-ratio lower-bound witness $W^*$ in $\mathbb{Q}(\sqrt{5})$, the exact finite-$\Lambda$ formula (including singular submatrices) against direct Nyström residuals, the single-swap Frobenius identity, MaxVol polynomial brackets, repeated-simplex frames, and the exact $k$-DPP variance and Frobenius-error identities of Theorem 4.
- `verify.sh` — Reproducible end-to-end verification script checking SHA-256 integrity, PDF integrity, and all exact-arithmetic verification suites.
- `CHECKSUMS.sha256` — SHA-256 checksums for the five payload files (`LICENSE`, `README.md`, `paper.pdf`, `src/verify_vscssp.py`, `verify.sh`).
- `LICENSE` — MIT License.

## Summary of Results

1. **Complete Exact-Equality Dichotomy (Theorem 1):** $x_k(\lambda) = y_k(\lambda)$ holds identically for all $\lambda \in \mathbb{R}_{>0}^n$ at $k = 1$ (via Schur–Horn on $K^2 - \frac{\operatorname{Tr}(K^2)}{\operatorname{Tr}(K)}K$) and $k = n-1$ (Fornace's Schur–Horn observation on $K^{-1}$), and for all $1 \le k \le n-1$ on rank-$1$ and corank-$1$ spiked spectra; conversely, strict inequality $x_k(\lambda) < y_k(\lambda)$ occurs for every interior dimension $2 \le k \le n-2$.
2. **Constructive Universal Spectral Lower Bound (Theorem 2):** For all $n \ge 2$, $1 \le k \le n-1$, and $\lambda_1 \ge \dots \ge \lambda_n > 0$,
   $$x_k(\lambda) \ge \frac{k+1}{\sum_{i=1}^{k+1} \lambda_i^{-1}} + \sum_{j=k+2}^n \lambda_j \ge \frac{n}{(k+1)(n-k)}\, y_k(\lambda) \ge \frac{1}{\min(k+1, n-k)}\, y_k(\lambda).$$
3. **Grassmannian Reduction, Quantitative Separation, and Exact $(4,2)$ Minimax Value (Theorem 3):** On two-level spectra $(\Lambda^{\times k}, 1^{\times (n-k)})$ as $\Lambda \to \infty$, $x_k$ reduces to the Grassmannian minimax invariant $M(n,k) = \max_{W \in \mathrm{St}(k,n)} \min_{|\mathcal{I}|=k} \operatorname{Tr}((W_{\mathcal{I},:}^\top W_{\mathcal{I},:})^{-1})$ with duality $M(n,k)-k = M(n,n-k)-(n-k)$. Maximum-volume submatrices, an exact single-swap Frobenius identity, and a sharp $2 \times 2$ minor bound prove $\inf_\lambda x_k(\lambda)/y_k(\lambda) < 1 - \frac{(k-1)(n-k-1)}{6(k+1)(n-k)}$ for all $2 \le k \le n-2$. At $(4,2)$, the Plücker identity yields the exact value $M(4,2) = 3 + \sqrt{5}$ and $\lim_{\Lambda\to\infty} x_2(\Lambda,\Lambda,1,1)/y_2(\Lambda,\Lambda,1,1) = (3+\sqrt{5})/6$.
4. **Exact Variance and Frobenius Error of $k$-DPP Sampling (Theorem 4):** Both the trace-error variance and expected squared Frobenius error decompose cleanly as their closed-form diagonal elementary-symmetric values minus the projection deficit $\mathbb{E}[\|P_{\mathcal{I}^\perp} K P_{\mathcal{I}}\|_F^2]$, showing that diagonal matrices uniquely maximize both quantities and yielding the asymptotically sharp universal bound $\operatorname{Var} \le y_k(\lambda)(\operatorname{Tr}(K) - y_k(\lambda))/(k+1)$.

## Reproduction

Prerequisites: Bash, `sha256sum`, Poppler (`pdfinfo`, `pdftotext`), and Python 3.

Run from the module directory or from any working directory:

```bash
./verify.sh
# or from any working directory:
/path/to/verify.sh
```
