# Suffix-Maximum Lyapunov Thresholds, Sub-$2$ Irrationality, and Hausdorff-Dimension Phase Transitions for Weighted Erdős–Graham Series

Compiled paper (`paper.pdf`) and standalone exact-integer verification suite addressing the Section 5 weighted irrationality threshold gap between $c_{\mathbf{w}}$ and $\tilde{c}_{\mathbf{w}}$ in K. Barreto, J. Kang, S.-h. Kim, V. Kovač, and S. Zhang (*Irrationality of rapidly converging series: a problem of Erdős and Graham*, *Bull. Lond. Math. Soc.* **58**(8) (2026), e70457, `doi:10.1112/blms.70457`, `arXiv:2601.21442`).

## Overview

- **Theorem 1 (Universal Sub-$2$ Suffix-Lyapunov Irrationality):** Replaces the uniform denominator $(a_1\cdots a_N)^W$ by the suffix-maximum common denominator $D_N^{\mathrm{exact}}$ ($M_r := \max_{r \le j \le d-1} w_j$) and an exact Lyapunov functional $T_N(x)$, defining $c_{\mathbf{w}}^* \in (1, \min(2, c_{\mathbf{w}})]$ with strict improvement $c_{\mathbf{w}}^* < \min(2, c_{\mathbf{w}})$ over both $c_{\mathbf{w}}$ and the base-$2$ Erdős fallback of `[BKKKZ26, Remark 4(4)]` whenever $w_{d-1} < \max_j w_j$, and universal bound $c_{\mathbf{w}}^* < 2$ for every non-degenerate $d \ge 2$ tuple (with $c_{\mathbf{w}}^* = c_{\mathbf{w}} < 2$ when $w_{d-1} = \max_j w_j$), under the hypotheses of Theorem 1(2).
- **Theorem 2 (Sharp $d = 5$ Positivity Classification, Multi-Root Phenomenon, and Unbounded Separation):** Proves $P_{\mathbf{w}}^{\mathrm{exact}}$ has a unique root $c_{\mathbf{w}}^{\mathrm{exact}} \in (1, 2]$ and $c_{\mathbf{w}}^* = c_{\mathbf{w}}^{\mathrm{exact}}$ for all monotone weight tuples and all $d \le 5$; exhibits the exact $d = 6$ sharpness witness $\mathbf{w} = (3, 3, 3, 0, 0, 1)$ ($S_{\mathbf{w}, 3}(c_{\mathbf{w}}^{\mathrm{exact}}) < 0$, $c_{\mathbf{w}}^* = \phi$) and a $d = 101$ three-root witness in $(1, 2)$; and proves the Theorem 3 polynomial root $c_{(W,\dots,W,1)} \sim W^{1/d} \to \infty$ (while the Remark 4(4) fallback stalls at $2$) whereas $c_{(W,\dots,W,1)}^* \uparrow \psi_{d-1} \le 2$ (strictly bounded away from $2$ for $d \ge 3$).
- **Theorem 3 (Hausdorff-Dimension Phase Transition at $\tilde{c}_{\mathbf{w}}$):** Proves $\dim_{\mathrm{H}}(\mathcal{S}_{\mathbf{w}}^{\mathrm{unif}}(c)) \le c^{d-1} / ((c-1)\sum_{j=0}^{d-1} w_j c^j) < 1$ (Lebesgue measure zero, empty interior) for every $c > 1$ with $\widetilde{P}_{\mathbf{w}}(c) > 0$ (in particular every $c > \tilde{c}_{\mathbf{w}}$).
- **Theorem 4 (Exponential Integer Numerators & Sharpness at $c_{(2)}^* = 2$):** Extends Theorem 1 to positive integer numerators $1 \le b_n \le B^n$ under $a_n \ge \exp(n^{1+\varepsilon})$ and applies Duverney's telescoping identity (`J. Math. Sci. Univ. Tokyo` 8(2) (2001), eq. (2.28)), $\sum_{n=0}^{\infty} 4^n / y_n^2 = (m^2 - 4)^{-1}$ ($y_0 = m \ge 3, y_{n+1} = y_n^2 - 2$), to prove exact sharpness at $c_{(2)}^* = 2 > 3/2 = \tilde{c}_{(2)}$.

Full proofs are in `paper.pdf`.

## Files

- `paper.pdf` — Complete typeset manuscript with self-contained proofs of Lemmas 1–2 and Theorems 1–4.
- `src/verify_weighted_irrationality.py` — Pure-Python exact-integer verifier (zero imports, zero floats, zero true division, zero `assert`) covering all six computational suites.
- `verify.sh` — Three-stage deterministic verification harness (inventory/symlink/PDF/SHA-256 checks, exact-arithmetic AST lint, dual `-I -B` / `-I -B -O` execution).
- `CHECKSUMS.sha256` — Strict SHA-256 manifest of the five release files.
- `LICENSE` — MIT License.

## Reproduction

Run the deterministic verification harness from any working directory:

```bash
./verify.sh
```

Requires only `bash`, `sha256sum`, and `python3` (standard library only; plus `git` if verifying inside a standalone Git clone).
