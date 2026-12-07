# Triangular Faces in Convex, Generic, and Regular Drawings of $K_n$

Self-contained mathematical proof (`paper.pdf`) and exact zero-dependency integer/algebraic-field verification suite resolving the growth-rate and structural questions of Problem 3 of M. Balko, A. Brötzner, F. Klute, and J. Tkadlec (*European J. Combin.* 130 (2025), 104217).

## Summary of Results

- **Theorem 1 (Universal Boundary $3$-Faces and Exact Euler Deficit):** For every convex drawing $D$ of $K_n$ ($n \ge 4$), all $n(n-3)$ boundary-incident faces are $3$-faces and
  $$\sum_{k \ge 5} (k - 4) f_k(D) + 2 \sum_{v \in \mathrm{int}(D)} (m_v - 2) = (n - 4) + f_3^{\mathrm{int}}(D).$$
  In particular, Euler's formula combined with the $n(n-3)$ boundary $3$-faces already yields $\sum_{k \ge 5}(k-4)f_k(D) \ge n - 4$ for every generic convex drawing ($n \ge 5$).
- **Theorem 2 (Exact Face Vector of the Stretched Moment-Curve Drawing $D_n$):** Providing an explicit parabola realization $p_i = (t_i, t_i^2)$ ($t_0 = 0$, $t_1 = 1$, $t_{k+1} \ge 4 t_k^2$) and complete face-vector enumeration of the stretched-cup construction of Balko et al., $D_n$ is generic with $f_3(D_n) = \frac{3}{2} n^2 - \frac{15}{2} n + 10$, $f_5(D_n) = \binom{n-3}{2}$, $f_k(D_n) = 0$ ($k \ge 6$), and $f_4(D_n) = \binom{n}{4} - \frac{3}{2} n^2 + \frac{19}{2} n - 15$ for all $n \ge 5$, establishing $\Theta(n^2)$ minimum growth for both arbitrary and generic convex drawings.
- **Theorem 3 (Quadratic Generic Lower Bound & Non-Generic Improvement):** Every diagonal of cyclic distance $\ge 3$ in a generic convex drawing of $K_n$ ($n \ge 6$) bounds at least one interior $3$-face, yielding $f_3(D) \ge n(n-3) + \lceil n(n-5)/6 \rceil$ and $\sum_{k \ge 5}(k-4)f_k(D) \ge \lceil (n^2 + n - 24)/6 \rceil$ (exact for $n = 6, 7$). Collapsing a single pentagon-surrounded interior triangle of $D_n$ gives an explicit rational non-generic drawing $D_n^*$ with $f_3(D_n^*) = \frac{3}{2} n^2 - \frac{15}{2} n + 9 = f_3(D_n) - 1$ for every $n \ge 6$ (yielding the strict separation $f_3^{\min}(6) = 18 < 19 = f_3^{\min,\mathrm{gen}}(6)$ at $n = 6$).
- **Theorem 4 (Quartic Phase Separation for Regular Drawings):** Regular drawings $\operatorname{Reg}_n$ satisfy $f_3(\operatorname{Reg}_n) = \Theta(n^4)$ ($10^{-10} n^4 \le f_3(\operatorname{Reg}_n) \le \binom{n}{4} + \binom{n-1}{2}$ for all $n \ge 10^9$), establishing an $n^2$-factor separation between regular drawings and the convex minima $f_3^{\min}(n), f_3^{\min,\mathrm{gen}}(n) = \Theta(n^2)$.

## Reproduction

Run from the module directory (or from any working directory via its full path):

```bash
./verify.sh
```

`verify.sh` checks SHA-256 integrity (`CHECKSUMS.sha256`), validates `paper.pdf`, and executes all six exact verification suites in `src/verify_convex_kn_3faces.py` (pure Python 3 standard built-ins, zero external packages, zero floating-point arithmetic).
