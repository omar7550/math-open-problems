# Non-Real-Rooted Local $h$-Polynomials of Barycentric Subdivisions of CW-Regular Subdivisions

## Problem Statement

Christos A. Athanasiadis, *"Local $h$-polynomials, uniform triangulations and real-rootedness"*, **Combinatorica** **45** (2025), Article no. 36 (DOI: `10.1007/s00493-025-00162-2`; `arXiv:2402.06219`), proved that the local $h$-polynomial $\ell_V(\mathrm{sd}(\Gamma), x)$ of the barycentric subdivision of any geometric (or quasi-geometric) triangulation $\Gamma$ of the $(n-1)$-dimensional simplex $2^V$ is real-rooted and interlaced by the Eulerian polynomial $A_n(x)$, and posed the following open question:

> **Question 1.5.** Is $\ell_V(\mathrm{sd}(\Gamma), x)$ real-rooted for every CW-regular subdivision $\Gamma$ of $2^V$?

## Prior Work and New Contributions

Yiheng Fang (*"Nonreal roots of local $h$-polynomials of barycentric subdivisions"*, Zenodo preprint, November 2026, DOI: `10.5281/zenodo.24519857`) answered Question 1.5 in the negative in the least possible dimension $5$ ($n = 6$), constructing a family of subdivisions leaving every proper face of $2^V$ unsubdivided with a $97$-cell counterexample, and noted real-rootedness for dimensions at most $4$ ($n \le 5$).

Complete proofs of our results are contained in [`paper.pdf`](paper.pdf). Beyond Fang's $5$-dimensional counterexample, we establish:

1. **All-dimensions counterexample family and local $\gamma$-log-concavity failure (Theorem 1.1):**
   - For every $n \ge 6$ ($\dim(2^V) \ge 5$), an explicit semi-algebraic family $\{\Gamma_{n,N}\}_{N \ge 1}$ of regular CW decompositions of the standard $(n-1)$-simplex $\Sigma^{n-1} \subset \mathbb{R}^{n-1}$ with $2^n + 2n + 2N - 7$ cells produces non-real-rooted $\ell_V(\mathrm{sd}(\Gamma_{n,N}), x)$ for all $N \ge N_{\mathrm{Newt}}(n)$ and violates log-concavity of the local $\gamma$-vector ($\gamma_2^2 < \gamma_1\gamma_3$) for all $N > (\gamma_2(n)^2/\gamma_3(n) - 1)/2$.
   - In dimension $5$ ($n = 6$), the $79$-cell complex $\Gamma_{6,5}$ improves on Fang's $97$-cell count (subdividing the nested flag faces $\{0,1,2\} \subset \{0,1,2,3\} \subset \{0,1,2,3,4\}$) and yields
     $$\ell_V(\mathrm{sd}(\Gamma_{6,5}), x) = 11x + 95x^2 + 229x^3 + 95x^4 + 11x^5 = 11x(1+x)^4 + 51x^2(1+x)^2 + 61x^3,$$
     whose $\gamma$-quadratic $11 + 51y + 61y^2$ has discriminant $51^2 - 4 \cdot 11 \cdot 61 = -83 < 0$, so all four nonzero roots are nonreal.

2. **Exact closed-form local $h$-polynomial (Theorem 1.2):** For every $n \ge 3$ and $N \ge 1$,
   $$\ell_V(\mathrm{sd}(\Gamma_{n,N}), x) = \mathfrak{d}_n(x) + 2N\,x(1+x)^{n-2} + \sum_{k=3}^{n-1} 2x(1+x)^{k-2}\mathfrak{d}_{n-k}(x),$$
   with $\gamma_1 = 2N + 1$, $\gamma_2 = 2^n - n - 7$ ($n \ge 4$), and $\gamma_3 = 3^n - (5n-7)2^{n-1} + (3n^2 + 13n - 50)/2 > 0$ ($n \ge 6$).

3. **Complete dimension dichotomy for Eulerian interlacing (Theorem 1.3):** $A_n(x) \preceq \ell_V(\mathrm{sd}(\Gamma), x)$ holds for all CW-regular subdivisions when $n \le 3$, but fails already at $n = 4$ (for the $37$-cell $7$-gon dome complex $\Lambda_7$ with $\ell_V = 3x + 31x^2 + 3x^3$) and at $n = 5$ (for $\Gamma_{5,13}$ with $\ell_V = 27x + 101x^2 + 101x^3 + 27x^4$).

## Contents

- `paper.pdf` — Self-contained proof of Theorems 1.1–1.3.
- `verify_cw_local_h.py` — Standalone zero-dependency, exact-integer verification script (no floating-point arithmetic, no `/` division) certifying all derangement identities, explicit finite face posets $P(\Gamma_{n,N})$ and $P(\Lambda_M)$, Eulerian interval axioms, direct chain-counted local $h$-polynomials, primitive-integer Sturm real-root counts for all $1 \le N \le N_{\min}(n)$ ($6 \le n \le 12$), and interlacing thresholds.
- `verify.sh` — Reproducible end-to-end verification script checking `CHECKSUMS.sha256`, `paper.pdf` integrity, and `verify_cw_local_h.py`.
- `CHECKSUMS.sha256` — SHA-256 checksums for all module files.
- `LICENSE` — MIT License.

## Reproduction

### Prerequisites

`Bash`, `grep`, `sha256sum`, Poppler (`pdfinfo`, `pdftotext`), and `Python 3`.

### Running Verification

From this module directory:

```bash
./verify.sh
```

Or from any working directory by invoking `/path/to/verify.sh` directly.
