# Multicolor Path Ramsey Numbers: Refutation of the Omidi–Raeisi Conjectures and Off-Diagonal Threshold Bounds

Self-contained mathematical paper and exact-integer verification suite addressing the multicolor path Ramsey conjectures of Omidi and Raeisi (*Electron. J. Combin.* 18(1), 2011, #P24; listed in Radziszowski's Dynamic Survey DS1 rev. #18, §6.4.2(e)).

## Main Results (`PAPER.pdf`)

1. **Theorem 1 (Complete Refutation for All $t \ge 4$, All $n \ge 2$).** Modifying the affine-plane blow-up construction of Bierbrauer and Gyárfás (1987) with a $4$-cap weighting of $AG(2,3)$ extended by star layers, we prove
   $$R_t(P_{2n}) \ge (t + 2)n - t + 2 \cdot \mathbf{1}_{n \equiv 2 \pmod 3}$$
   for all $t \ge 4$ and $n \ge 2$, refuting both Conjecture 1 and Conjecture 2 of Omidi–Raeisi across every diagonal pair $(t, n)$ with $t \ge 4, n \ge 2$ by a margin of at least $2$, and refuting their $t = 4$ estimate at $n = 2$ and every $n \ge 4$. Combining the general prime-power $AG(2, q)$ blow-up of Bierbrauer–Gyárfás ($q \le t - 1$) with star-layer extension gives $R_t(P_{2n}) \ge (t + q - 1)n - (q^2 - q + t - 2)$, separating the true growth from the conjectured formula by an asymptotic factor approaching $2$.
2. **Theorem 2 & Corollary 3.2 (Quadratic Barrier in the Number of Colors).** We give an explicit closed-form cyclic bijection constructing a star-forest ($P_4$-free) $t$-edge-coloring of $K_{a, t+1}$ with $a = t\lfloor (t-2)/2 \rfloor$ for all $t \ge 5$ (Lemma 3.1). Blowing up this coloring proves that for all $t \ge 6$, $n \ge 2$, and $t(n - 1) + 2 \le k \le t(n - 1)\lfloor (t - 2)/2 \rfloor + 1$,
   $$R(\underbrace{P_{2n}, \dots, P_{2n}}_t, P_k) \ge k + t(n - 1) + 1,$$
   ruling out any linear threshold $k = O(\Sigma)$ uniform in $t$. For $n = 2$, this combines with Bielak (2009) to pin the exact threshold $k_0(t)$ for $R(P_4, \dots, P_4, P_k) = k + t$ to
   $$t\left\lfloor \frac{t - 2}{2} \right\rfloor + 2 \le k_0(t) \le t^2 + t + 2.$$
3. **Theorem 3 (Explicit Linear Three-Color Threshold Across All Parities).** Extending the symmetric color-merging linear bound $8(\Sigma + 1)$ (from Khoeini–Dzido 2019, Theorem 1 and Pokrovskiy–Sudakov 2017, Corollary 1.3 in the symmetric regimes (FS1)–(FS2)) to the **asymmetric** complete bipartite hosts $K_{m_1, m_2}$ of Faudree–Schelp (1975) via Pokrovskiy–Sudakov (2017, Theorem 1.2) covers the remaining odd-even ($s \ge m - 1$) and both-odd regimes (FS3)–(FS5), proving
   $$R(P_k, P_{n_1}, P_{n_2}) = R(C_{\ge k}, P_{n_1}, P_{n_2}) = k + \left\lfloor \frac{n_1}{2} \right\rfloor + \left\lfloor \frac{n_2}{2} \right\rfloor - 2$$
   for all $n_1, n_2 \ge 2$ (all parities) and all $k \ge K(n_1, n_2) \le 8\Sigma + 14$, where $\Sigma = \lfloor n_1/2 \rfloor + \lfloor n_2/2 \rfloor - 2$.

## Verification

Run the exact-integer verification suite (requires Python 3.8+, standard library only):

```bash
chmod +x verify.sh
./verify.sh
sha256sum -c --strict CHECKSUMS.sha256
```

The general theorems are proved analytically in `PAPER.pdf`. `src/verify_omidi_raeisi.py` performs finite witness, bijection, exhaustive small bipartite Ramsey, and threshold-comparison checks using exact integer arithmetic only (no floating-point arithmetic, no true division `/`, and no `assert` statements).

## Contents

- `PAPER.pdf` — full mathematical proofs and references
- `src/verify_omidi_raeisi.py` — exact-integer verification script
- `verify.sh` — reproducible runner (`-I -B` and `-I -B -O`)
- `CHECKSUMS.sha256` — SHA-256 checksums of all package files
- `LICENSE` — MIT License
