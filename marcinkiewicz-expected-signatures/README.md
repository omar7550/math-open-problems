# Unitary-Coupled Spectral Obstructions and the Marcinkiewicz Conjecture for Expected Signatures

## Overview

This module provides the compiled manuscript (`paper.pdf`) and exact-integer verification suite (`src/verify_marcinkiewicz.py`) establishing unitary-coupled spectral obstructions for the Marcinkiewicz conjecture on polynomial signature cumulants formulated by Chevyrev, Friz, and Ravot Licheri (*Towards a Marcinkiewicz Theorem for Expected Signatures*, `arXiv:2612.06570v1`, 2026).

### Main Results

Let $V$ be a finite-dimensional real vector space ($d = \dim V \ge 1$) and let $A = \log_\otimes \mathbb{E}[X] \in T(V)$ be the polynomial signature cumulant of a $G(V)$-valued random variable $X$:

1. **Unitary-Coupled Spectral Master Theorem (Theorem 1.1):** For every complex representation $N \colon V \to M_n(\mathbb{C})$ and every skew-Hermitian representation $U \colon V \to \mathfrak{u}(m)$,
   $$e^{2 s((N \otimes U)(\Delta A))} \le \big\|e^{(N \otimes U)(\Delta A)}\big\|_{\mathrm{op}}^2 \le \operatorname{Tr}\!\big(e^{\mathcal{D}_N(A)}(I_n)\big)$$
   with right-hand side independent of $m$ and $U$, and $2 s((N \otimes U)(\Delta A_D)) \le s(\mathcal{D}_N(A_D))$ for every positive weight vector $w$.
2. **Complete Abelian-Shift Structure Theorem (Theorem 1.2):** Exploiting the invariance $\mathcal{D}_{N_\alpha} = \mathcal{D}_N$ of the $m=1$ scalar-shift bound (which also follows from Equation~(4.8) of `arXiv:2612.06570v1`), in the symmetrized PBW expansion $A = \sum_\beta \Xi(e^\beta \odot C_\beta)$ splitting $L_1(V) = V$ from $L_{\ge 2}(V) = [L(V), L(V)]$, one has $C_\beta = 0$ for $|\beta| \ge 3$, $C_\beta \in \mathbb{R} \cdot 1$ with $Q \succeq 0$ for $|\beta| = 2$, $\sum_j \alpha_j C_{e_j} \in \mathbb{R} \cdot 1$ for $\alpha \in \ker Q$, and $\deg_w(\Xi(C_{e_j})) \le \frac{1}{2}\deg_w(A)$ for every positive weight vector $w$. This resolves the explicit open benchmark $A = e_1^2 - e_2^2 [e_1, e_2]^2$ of `arXiv:2612.06570v1` (with an explicit $2 \times 2$ nilpotent matrix witness yielding $\operatorname{Tr}(e^{\mathcal{D}_N(A)}(I_2)) = 2\cos 4 - \frac{3}{2}\sin 4 < -\frac{14156}{93555} < 0$, violating positivity already implicit in Equation~(4.7) of `arXiv:2612.06570v1`).
3. **Step-2 Elimination in the Top Component (Theorem 1.3):** Via spin-$j$ operator-norm contraction, a Duhamel--trace spectral lower bound, and an elementary cyclic-shift non-nilpotency lemma, the top tensor-homogeneous component satisfies $A_D \in \mathfrak{U}(L_{\ge 2}(V))$ for $D \ge 3$ and $A_D \in \mathfrak{U}(L_{\ge 3}(V))$ for $D \ge 5$.
4. **Unconditional Resolutions (Corollaries 1.4--1.6):** Conjecture 1 of `arXiv:2612.06570v1` holds unconditionally for all $A \in T(V)$ of tensor degree $\deg_\otimes(A) \le 6$ in arbitrary dimension $d \ge 1$, for all $A \in \Xi(S(L_1(V) \oplus L_2(V)))$ of arbitrary tensor degree, and at the top homogeneous component $A_D$ for all nonzero $A$ with $\deg_\otimes(A) \le 8$.

## Contents

- `paper.pdf` — Complete self-contained mathematical paper (20 pages).
- `src/verify_marcinkiewicz.py` — Pure-integer, zero-import verification suite checking the cyclic-shift trace identity, PBW shift binomial identity, $2 \times 2$ benchmark witness and alternating-series sign bound, Chevalley spin-$j$ commutation and contraction identities, uniform moment closed form, and exhaustive partition elimination for degrees $\le 8$.
- `verify.sh` — Reproducible verification script (checksums, PDF integrity, and all 5 exact-integer suites).
- `CHECKSUMS.sha256` — SHA-256 checksums for all tracked files.
- `LICENSE` — MIT License.

## Verification

### Prerequisites

- `Bash`
- `sha256sum`
- Poppler utilities (`pdfinfo`, `pdftotext`)
- `Python 3`

### Running the Verifier

Run from this directory:

```bash
./verify.sh
```

The script is location-independent and may also be invoked from any other working directory via `/path/to/verify.sh`.
