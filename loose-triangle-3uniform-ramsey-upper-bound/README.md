# A Sub-$3k$ Upper Bound for the Multicolor Ramsey Number of the $3$-Uniform Loose Triangle

This repository contains the complete proof manuscript (`PAPER.pdf`) and standalone exact integer/rational verification suite (`src/verify_loose_triangle_ramsey.py`) establishing the first general asymptotic upper bound strictly below $3k$ for the multicolor Ramsey number $R_k(C_3^3)$ of the $3$-uniform loose triangle $C_3^3$.

## Main Results

- **Theorem 1 (Master Directed-Shadow Theorem):** Every $C_3^3$-free $3$-graph $\mathcal{H}$ on $N$ vertices admits an exact simple directed-shadow digraph $D^*$ with $|E(D^*)| = 2 |\mathcal{H}_{\mathrm{heavy}}|$ (zero collisions, no arcs on pairs of codegree $\ge 4$) whose every directed $3$-cycle lies inside a single vertex link $L_{\mathcal{H}}(a)$ with arc-type pattern `(S2, S2, S2)` or `(S2, H1B_real, H1B_ph)`.
- **Corollary 1a & 1b (Weighted-Degree Bound and Sharp Sub-Star Turán Threshold):** $2 |\mathcal{H}^{(1)}| + |E(S_2)| \le \frac{N^2 + N}{2}$ for all $N \ge 1$ (without removal lemmas), and every $C_3^3$-free $3$-graph with $\Delta_1(\mathcal{H}) = o(N^2)$ satisfies $|\mathcal{H}| \le (\frac{1}{4} + o(1)) N^2$, asymptotically sharp via the transitive-tournament matching system $F_T$ of Frankl, Füredi, Goorevitch, Holzman, and Simonyi (*Electron. J. Combin.* **33**(2) 2026, #P2.34, Corollary 9).
- **Theorem 2 (Closed-Form Degree-Turán Stability):** Writing $d := \max_{v \in V} |E(S_2^{(v)})| = |E(S_2^{(y)})|$ and $x := \sqrt{2d}/N \in [0, 1]$, we have $|\mathcal{H}_{\mathrm{heavy}}| \le \Phi(x) N^2 + \frac{7}{2} N$ for all $x \in [0, 1]$ (where $\Phi(x) := \frac{13}{32}$ on $[0, \frac{3}{4}]$ and $\Phi(x) := \frac{1 - x + x^2}{2}$ on $[\frac{3}{4}, 1]$), and $|\mathcal{H}_{\mathrm{heavy}} \setminus \mathcal{H}_y| \le \frac{1 - x}{2} N^2 + \frac{1}{2} N$ for all $x \in [\frac{1}{4}, 1]$ (without digraph removal).
- **Theorem 3 (Sub-$3k$ Asymptotic Upper Bound on $R_k(C_3^3)$):** Improving the classical Gyárfás–Raeisi (*Electron. J. Combin.* **19**(2) 2012, #P30; Radziszowski DS1 rev. #18, §7.2.2(a); Bohman–Zhu *SIAM J. Discrete Math.* **37**(3) 2023, §5) upper bound $R_k(C_3^3) \le 3k$, we prove
  $$R_k(C_3^3) \le (c^* + o(1)) k, \qquad c^* \in (2.5405122, 2.5405123),$$
  and in particular $R_k(C_3^3) \le \lfloor 2.541 k \rfloor$ (and $\lfloor 2.540513 k \rfloor$) for all sufficiently large $k$.

## Verification

Requires only Python 3 (standard library only; exact `int` and `fractions.Fraction` arithmetic, zero floats, zero `assert`, zero true division):

```bash
./verify.sh
sha256sum -c --strict CHECKSUMS.sha256
```

## Files

- `PAPER.pdf` — Complete self-contained proof manuscript and verified bibliography.
- `src/verify_loose_triangle_ramsey.py` — Exact integer/rational verification script.
- `verify.sh` — One-command CWD-independent verification runner (`python3 -I -B` and `python3 -I -B -O`).
- `CHECKSUMS.sha256` — SHA-256 manifest for all 5 content files.
- `LICENSE` — MIT License.
