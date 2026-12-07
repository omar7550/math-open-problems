# Refutation of the Zhang–Chen Wheel–Clique Ramsey Conjecture

This repository contains a self-contained mathematical refutation of Conjecture 1 of Zhang and Chen (`arXiv:2604.13850v1`, April 2026; recorded in Radziszowski's Dynamic Survey DS1 rev. #18, §5.8), which conjectured that for all positive integers $n$,
$$R(W_5, K_n) = 2 R(K_3, K_n) - 1 \qquad \text{and} \qquad R(W_7, K_n) = 2 R(K_4 - e, K_n) - 1,$$
where $W_m := K_1 + C_{m - 1}$ is the wheel graph on $m$ vertices.

## Summary of Main Results (`PAPER.pdf`)

- **Theorem 1.1:** Exact automorphism group $|\mathrm{Aut}(W_m)| = 2(m - 1)$, exact edge-incidence count $c_m(N) = 2(N - 2)_{m - 2}$ (equal spoke and rim orbits), and strict $2$-balancedness $m_2(W_m) = \frac{2m - 3}{m - 2} = 2 + \frac{1}{m - 2}$ (with $d_2(F) \le 2$ for every proper subgraph $F \subsetneq W_m$ on $\ge 3$ vertices) for all $m \ge 5$.
- **Theorem 1.2:** Self-contained explicit Asymmetric Lovász Local Lemma lower bound for $R(W_m, K_n)$ ($m \ge 5$), yielding $R(W_m, K_n) = \Omega_m\!\big((n / \ln n)^{(2m - 3)/(m - 2)}\big)$ with explicit leading constant.
- **Theorem 1.3:** Polynomial refutation of both parts of Conjecture 1 — $\frac{R(W_5, K_n)}{2 R(K_3, K_n) - 1} = \Omega(n^{1/3} / (\ln n)^{4/3})$ and $\frac{R(W_7, K_n)}{2 R(K_4 - e, K_n) - 1} = \Omega(n^{1/5} / (\ln n)^{6/5})$ — and universal polynomial separation for all wheels $W_m$ ($m \ge 5$).
- **Theorem 1.4:** Exact certified finite thresholds:
  - $R(W_5, K_n) > 2 R(K_3, K_n) - 1$ for all integers $n \ge 10^{10}$ (via Shearer 1983), and for all $n \ge 10^{15}$ completely self-contained (via $R(K_3, K_n) \le \binom{n + 1}{2}$);
  - $R(W_7, K_n) > 2 R(K_4 - e, K_n) - 1$ for all integers $n \ge 10^{27}$ completely self-contained (via $R(K_4 - e, K_n) \le n^2$).

## Verification

Run the exact zero-float verification suite from any working directory:

```bash
./verify.sh
sha256sum -c --strict CHECKSUMS.sha256
```

`src/verify_wheel_clique.py` uses only Python's standard library (`fractions`, `itertools`, `sys`) with zero floating-point arithmetic, zero true-division `/` operators, and zero `assert` statements. It exhaustively checks small wheel combinatorics and strict $2$-balancedness for $W_5, W_6, W_7$, builds remainder-certified rational logarithm intervals (all five widths $< 10^{-20}$), and certifies the rational numerical inequalities and threshold bounds entering Theorem 1.4 (while the analytic Local Lemma and derivative/monotonicity arguments are proved in `PAPER.pdf`).

## Files

- `PAPER.pdf` — Full mathematical manuscript and self-contained proofs.
- `src/verify_wheel_clique.py` — Exact zero-float rational and combinatorial verifier.
- `verify.sh` — CWD-independent runner invoking both `python3 -I -B` and `python3 -I -B -O`.
- `CHECKSUMS.sha256` — SHA-256 manifest of all repository files.
- `LICENSE` — MIT License.
