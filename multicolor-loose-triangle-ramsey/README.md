# Uniformity-Independent Linear Upper Bounds for Multicolor Loose Triangle Ramsey Numbers

Self-contained mathematical paper and exact rational/integer verification suite establishing uniformity-independent linear upper bounds for the $k$-color Ramsey number $R_k(C_3^r)$ of $r$-uniform loose triangles (extending Gyárfás–Raeisi, *Electron. J. Combin.* 19(2), 2012, #P30; Radziszowski's Dynamic Survey DS1 rev. #18, §7.2.2(a)).

## Main Results (`PAPER.pdf`)

1. **Theorem 1 (Uniform Bound Across All Uniformities).** For every integer $r \ge 3$, there exists $k_0(r)$ such that for every integer $k \ge k_0(r)$,
   $$R_k(C_3^r) \le 30k.$$
   (Even without extremal uniqueness in the Turán bound for $r \le 30$, $R_k(C_3^r) \le 31k$ holds unconditionally for all $r \ge 3$ and $k \ge k_0(r)$.)
2. **Theorem 2 (Asymptotic $(2 + \varepsilon)k$ Bound and Explicit Low-Constant Thresholds).** For every $\varepsilon > 0$, there exists $r_0(\varepsilon)$ such that for every integer $r \ge r_0(\varepsilon)$ and every integer $k \ge k_0(r, \varepsilon)$,
   $$R_k(C_3^r) \le (2 + \varepsilon)k.$$
   Explicitly, for all $k \ge k_0(r)$:
   - $R_k(C_3^r) \le 10k$ for all $r \ge 36$,
   - $R_k(C_3^r) \le 5k$ for all $r \ge 50$,
   - $R_k(C_3^r) \le 4k$ for all $r \ge 62$,
   - $R_k(C_3^r) \le 3k$ for all $r \ge 95$.

## Key Ingredients

- **Shadow bound via sharp $(2r - 2)$-fullness (Lemma 2.1):** Every $C_3^r$-free $r$-graph $\mathcal{H}$ ($r \ge 3$) satisfies $|\partial \mathcal{H}| \ge |\mathcal{H}|/(2r - 3)$, with $(2r - 2)$-fullness sharp on $K_{3r - 4}^{(r)}$.
- **Star dominance via $C_3^{r - 1}$-free extensions (Proposition 3.1):** Any $C_3^r$-free $r$-graph with a high-degree vertex $v$ has at most $(r + 2)(1 - \theta_F)^{r - 2}\binom{n - 1}{r - 1} + O_r(n)$ edges avoiding $v$.
- **Two-set intersection + link-core rainbow $C_3^{r - 1}$ construction (Proposition 4.1):** Lowers the density threshold $\alpha$ down to $1/2 + \delta$, driving the Ramsey constant to $30$ uniformly and $2 + \varepsilon$ asymptotically.

## Verification

Run the exact rational/integer verification suite (requires Python 3.8+, standard library only):

```bash
chmod +x verify.sh
./verify.sh
sha256sum -c --strict CHECKSUMS.sha256
```

The general theorems are proved analytically in `PAPER.pdf`. `src/verify_loose_triangles.py` verifies all rational parameter certificates and one-step ratio inequalities at $r_0$ (with monotonicity of those ratios proved analytically in Lemma 5.1), finite sharpness witnesses for Lemma 2.1, lower-bound colorings, and algebraic inequalities using exact `int` and `fractions.Fraction` arithmetic only (zero floating-point arithmetic, zero true division `/`, and zero `assert` statements).

## Contents

- `PAPER.pdf` — full mathematical proofs and references
- `src/verify_loose_triangles.py` — exact rational/integer verification script
- `verify.sh` — reproducible runner (`-I -B` and `-I -B -O`)
- `CHECKSUMS.sha256` — SHA-256 checksums of all package files
- `LICENSE` — MIT License
