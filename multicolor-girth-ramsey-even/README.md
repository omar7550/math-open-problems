# Exact Multicolor Girth Ramsey Numbers $R_\ell(C_{\le \ell+1}) = 2\ell + 3$ for All Even $\ell \ge 14$

This repository contains a self-contained proof and exact-arithmetic computational verification of the following theorem, resolving the open even-$\ell$ cases of Zhu, Sun, Wu, and Zhang (*Graphs and Combinatorics* **36** (2020), 839–852; Radziszowski Dynamic Survey DS1 rev. #18, §6.3.2(r)):

> **Theorem.** For every even integer $\ell \ge 14$, $R_\ell(C_{\le \ell+1}) = 2\ell + 3$.

Combined with the odd-$\ell$ and small even-$\ell$ cases of Zhu–Sun–Wu–Zhang (2020), this completes the exact evaluation of $R_\ell(C_{\le \ell+1})$ for all $\ell \ge 3$ ($12$ for $\ell = 4$, $16$ for $\ell = 6$, and $2\ell + 3$ for $\ell \in \{3, 5\}$ and all $\ell \ge 7$).

## Contents

- `PAPER.pdf` — Complete self-contained proof (upper bound for all $\ell \ge 7$ via Euler's formula and Kuratowski's theorem; lower bound for all even $\ell \ge 14$ via an explicit two-ring $\mathbb{Z}_\ell$-cyclic decomposition of $K_{2\ell + 2}$ into $\ell$ spanning subgraphs of exact girth $\ell + 2$).
- `src/verify_girth_ramsey.py` — Pure-Python, zero-float exact-arithmetic (`int` / `fractions.Fraction`) verification script.
- `verify.sh` — Reproducible verification runner executing `src/verify_girth_ramsey.py` under both `python3 -I -B` and `python3 -I -B -O`.
- `CHECKSUMS.sha256` — SHA-256 manifest of all repository files.
- `LICENSE` — MIT License.

## Running Verification

Requires Python 3 (standard library only, no third-party packages):

```bash
sha256sum -c --strict CHECKSUMS.sha256
./verify.sh
```

What `verify.sh` checks:
1. Exact rational primal and dual LP certificates for all $3$, $15$, and $111$ non-isomorphic connected multigraphs with $\delta \ge 3$ and $e - v \in \{1, 2, 3\}$ (confirming exact minimums $\frac{3}{2}, 2, \frac{9}{4}$ and uniqueness of $K_{3,3}$ below $\frac{5}{2}$).
2. The $\ell = 6$ balanced $K_{3,3}$-subdivision witness ($v = 15$, $e = 18$, exact girth $8$).
3. Full $K_{2\ell + 2}$ edge-partition and exact BFS girth $\ell + 2$ checks across all $\ell$ colors for even $\ell = 14, \dots, 36$, across all three color isomorphism classes for even $\ell = 38, \dots, 120$, and algebraic starter verification for even $\ell = 122, \dots, 400$.
