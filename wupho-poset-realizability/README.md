# Realizability of Weak Upper Homogeneous Posets

Complete resolution of Problem 5.22 of P. Brändén and L. Saud Maia Leite (*Totally nonnegative matrices, chain enumeration and zeros of polynomials*, Adv. Math. 487 (2026), Art. 110760, `arXiv:2412.06595v3`) across finite quasi-rank, graded and least-element wupho posets, and infinite quasi-rank.

## Main Results

- **Finite quasi-rank (Theorem 1.2):** A lower unitriangular nonnegative integer matrix $\overline{R} = (\overline{r}_{n,k})_{n,k=0}^N$ ($N \in \mathbb{N}$) is realized by a finite wupho poset if and only if $\overline{r}_{n,k} \ge \overline{r}_{n,k+1}$ for all $0 \le k < n \le N$. In particular, Problem 5.22 holds affirmatively for every finite $N$, and total nonnegativity ($\mathrm{TN}$) is not required.
- **Graded and least-element wupho posets (Theorems 1.3–1.4, Proposition 4.1):** For $N \le 2$, row-monotonicity and $\mathrm{TN}$ are both necessary and sufficient for graded (equivalently, least-element) wupho realizability. Starting at $N = 3$, every wupho poset satisfies a nonlinear three-step level-growth bound that rules out both graded and least-element realizations for an explicit parametric family of $4 \times 4$ strictly row-monotone $\mathrm{TN}$ matrices $A(b)$ ($b \ge 2$), beginning with $A(2)$ of bottom row $(7,5,4,1)$. Each $A(b)$ admits a sharp $2$-minimal-element non-graded wupho realization on $2b^2 + 4b + 8$ elements ($24$ elements for $b = 2$).
- **Infinite quasi-rank (Theorem 1.5):** The overlapping infinite block product $\overline{R}_\infty(b)$ of $A(b)$ is strictly row-monotone and $\mathrm{TN}$, yet every finite wupho realization of its $(3m+1) \times (3m+1)$ leading principal submatrix requires at least $\lceil ((2b^2-b+1)/(b^2+2))^m \rceil$ minimal elements ($|P_0| \ge \lceil (7/6)^m \rceil$ for $b = 2$). Hence no infinite wupho poset realizes $\overline{R}_\infty(b)$, disproving the $N = \infty$ analogue of Problem 5.22 even under total nonnegativity.

## Contents

- `paper.pdf` — Complete mathematical paper with all proofs and constructions.
- `verify_wupho.py` — Zero-import, exact-integer computational verification script (fraction-free Bareiss determinants and direct from-scratch quasi-rank verification across five suites).
- `verify.sh` — End-to-end integrity, PDF, and computational verification runner.
- `CHECKSUMS.sha256` — SHA-256 manifest covering the other five package files (`LICENSE`, `README.md`, `paper.pdf`, `verify.sh`, `verify_wupho.py`).
- `LICENSE` — MIT License.

## Reproduction

### Prerequisites

- `Bash`
- `grep`
- `sha256sum`
- Poppler utilities (`pdfinfo`, `pdftotext`)
- `Python 3` (standard installation; no third-party packages required)

### Run verification

From this directory:

```bash
./verify.sh
```

The script resolves its own directory automatically and can also be invoked from any working directory via `/path/to/verify.sh`.
