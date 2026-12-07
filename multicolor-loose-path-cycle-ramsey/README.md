# Uniformity-Independent Linear Bounds for Multicolor Loose Path and Cycle Ramsey Numbers

Self-contained manuscript and exact rational/combinatorial verification suite establishing the first uniformity-independent linear upper bounds for multicolor Ramsey numbers of $r$-uniform loose cycles $C_\ell^r$ and loose paths $P_\ell^r$ for all lengths $\ell \ge 4$ across all uniformities $r \ge 3$ (and tightening the $\ell = 3$ uniformity-independent constant to $29k$ for both $C_3^r$ and $P_3^r$).

## Main Results (`PAPER.pdf`)

Let $t := \lfloor (\ell - 1)/2 \rfloor$.

- **Theorem 1.1 (Asymptotic factor-2 bound for large uniformity):** For every $\ell \ge 3$ and $\varepsilon > 0$,
  $$R_k(C_\ell^r), \; R_k(P_\ell^r) \le \left\lfloor (2 + \varepsilon)\left\lfloor \frac{\ell - 1}{2} \right\rfloor k \right\rfloor$$
  for all $r \ge r_0(\ell, \varepsilon)$ and $k \ge k_0(r, \ell, \varepsilon)$, within a factor of $2 + \varepsilon$ of the universal star-coloring lower bound $t(k - 1) + \ell(r - 1)$. Explicit thresholds $r_0(\ell, A)$ are proved for $3 \le \ell \le 10$ and $A \in \{3, 4, 5, 10\}$ (e.g., $R_k(C_4^r), R_k(P_4^r) \le 3k$ for all $r \ge 98$).
- **Theorem 1.2 (Uniformity-independent bound for all $r \ge 3$ and all $\ell \ge 3$):** For every $\ell \ge 3$, every $r \ge 3$, and $k \ge k_0(r, \ell)$,
  $$R_k(C_\ell^r), \; R_k(P_\ell^r) \le A_{\mathrm{closed}}(\ell)\left\lfloor \frac{\ell - 1}{2} \right\rfloor k,$$
  where $A_{\mathrm{closed}}(\ell) = \lceil \log_2 \ell \rceil + 4\lceil \log_2(\lceil \log_2 \ell \rceil + 32) \rceil + 11 = (1 + o(1)) \log_2 \ell$ is independent of the uniformity $r$. For $3 \le \ell \le 10$, exact optimization gives uniform bounds $29k, 31k, 60k, 62k, 93k, 93k, 124k, 128k$ across all $r \ge 3$.

## Verification

```bash
./verify.sh
sha256sum -c --strict CHECKSUMS.sha256
```

`src/verify_loose_paths_cycles.py` uses Python 3 standard library only, with exact integer and `fractions.Fraction` arithmetic (no floating-point arithmetic, no `assert` statements, no `/` true-division). It verifies full minimality over $r \ge 6$ and satisfaction of the Master Inequality (M), the monotonicity polynomial, explicit rational witnesses $(D_\alpha, D_\beta)$ (both midpoint and Proposition 5.1's $(1 + \delta)$ construction) against all original conditions `(E1)–(E4)`, analytic reduction steps for $A_{\mathrm{closed}}(\ell)$ across $506$ lengths up to $10^{18}$, finite-hypergraph builds of Lemma 2.1's edge-subdivision construction, and exhaustive transversal/backtracking $F$-freeness checks of Proposition 1.1's star-coloring on small instances. The infinite asymptotic theorems themselves are proved in `PAPER.pdf`.

## Files

- `PAPER.pdf` — Complete manuscript and proofs.
- `src/verify_loose_paths_cycles.py` — Exact rational and finite-hypergraph verifier.
- `verify.sh` — Reproducible verification runner (`python3 -I -B` and `python3 -I -B -O`).
- `CHECKSUMS.sha256` — SHA-256 checksums of all package files.
- `LICENSE` — MIT License.
