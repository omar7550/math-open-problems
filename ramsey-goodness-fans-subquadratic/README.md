# Subquadratic Ramsey Goodness of Fans and Generalized Fans

Self-contained proof and exact-integer verification suite establishing subquadratic Ramsey goodness thresholds for generalized fans $K_1 + nH$ and ordinary fans $F_n = K_1 + nK_2$ versus complete graphs $K_p$.

## Main Results

Let $H$ be any graph of order $h \ge 2$, let $p \ge 3$, and let $\ell = r(K_p, H)$.

- **Theorem 1 (Generalized fans $K_1 + nH$):** If $\ell \le h$, then $r(K_p, K_1 + nH) = (p - 1)nh + 1$ for every $n \ge 1$. If $\ell \ge h + 1$, then $r(K_p, K_1 + nH) = (p - 1)nh + 1$ whenever
  $$n \ge \max\!\left\{\frac{\min(p + 2,\ \sqrt{6(p - 1)} + 4)(\ell - h) + 2}{h},\ \ \mathbf{1}_{h \ge 4}\frac{3(h - 1)(\ell - 1) + 4}{2h},\ \ p - 1\right\},$$
  breaking the $\Theta(p\ell/h)$ barrier of Chung–Lin (2025) and Zhang–Chen (2026) by a $\Theta(\sqrt{p})$ factor for fixed $H$ (or $h = O(\sqrt{p})$) as $p$ grows, and by $\Theta(p/h)$ for $\sqrt{p} \ll h \ll p$ (for $3 \le p \le 15$, or for $h \ge 4$ when the secondary term dominates, Zhang–Chen's disjunction $n \ge 2p\ell/h$ or $n \ge \max\{((p + 2)(\ell - h) - 2)/h,\ \ell - h,\ p - 1\}$ can be smaller).
- **Theorem 2 (Ordinary fans $F_n = K_1 + nK_2$):** For every $p \ge 3$, $r(K_p, F_n) = 2(p - 1)n + 1$ whenever
  $$n \ge \min\!\left\{\frac{p^2 - p - 2}{2},\ \sqrt{\frac{3}{2}}\,p^{3/2} + 2p\right\},$$
  strictly improving the quadratic $(p^2 - p - 2)/2$ barrier for all $p \ge 15$. Furthermore, the exact adaptive-deficit minimax bound $n^*(p)$ strictly improves $(p^2 - p - 2)/2$ for every open clique order $p \ge 7$ (beginning with $r(K_7, F_n) = 12n + 1$ for $n \ge 19$, $r(K_8, F_n) = 14n + 1$ for $n \ge 25$, $r(K_9, F_n) = 16n + 1$ for $n \ge 32$, $r(K_{10}, F_n) = 18n + 1$ for $n \ge 37$, and $r(K_{100}, F_n) = 198n + 1$ for $n \ge 1348$ vs. $4949$).
- **Corollary 3 (Disjoint unions):** $r(K_p, t(K_1 + nH)) = nh(p + t - 2) + t$ for all $t \ge 1$ and every graph $H$ of order $h \ge 2$ (not necessarily connected) under the same threshold as Theorem 1.

## Repository Contents

- `PAPER.pdf` — Complete, self-contained mathematical proof (including a self-contained proof of Haxell's independent transversal theorem).
- `src/verify_fans.py` — Zero-float, zero-`assert` exact-integer verification suite covering Theorem 1 inequalities & monotonicity ($p \in [3, 5000]$), Theorem 2(a) inequalities & monotonicity ($p \in [3, 5000]$), Theorem 2(b) exact minimax $n^*(p)$ ($p \in [3, 100]$, plus $p = 7$ hand-proof check), lower-bound structure checks, and structured + random tests of the Lemma 2.1 Haxell augmentation algorithm.
- `verify.sh` — Runs the full verification suite under standard Python and under `PYTHONOPTIMIZE=1`.
- `CHECKSUMS.sha256` — SHA-256 digests of all release files.

## Verification

```bash
sha256sum -c --strict CHECKSUMS.sha256
./verify.sh
```
