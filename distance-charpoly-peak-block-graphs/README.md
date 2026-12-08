# Distance Characteristic Polynomial Peaks for Trees and Block Graphs

This module establishes the exact conjectured upper bounds and universal diameter-independent linear lower bounds for the peak location of the coefficients of the distance characteristic polynomial of all trees and all block graphs.

## Main Results (`paper.pdf`)

Let $G$ be a connected graph on $n \ge 3$ vertices with distance matrix $D(G)$ and distance characteristic polynomial
$$\det(D(G) - xI) = \sum_{k=0}^{n} c_k(G)\, x^k.$$

1. **Normalized tree coefficients — Graham–Lovász / Collins–Shor Conjecture (Theorem 1.1):**
   For every tree $T$ on $n \ge 3$ vertices, every peak $k_{\mathrm{norm}}(T)$ of the normalized coefficients $d_k(T) = (-1)^{n-1} c_k(T)/2^{n-k-2}$ ($0 \le k \le n - 2$) satisfies
   $$\left\lfloor \frac{n}{2} \right\rfloor - 2 \;\le\; k_{\mathrm{norm}}(T) \;\le\; \left\lceil \left(1 - \frac{1}{\sqrt{5}}\right) n \right\rceil.$$
   Graham and Lovász (1978, p. 83) originally conjectured unimodality with peak at $\lfloor n/2 \rfloor$; Collins (1989, Conjecture 9, attributed to Peter Shor) posed the interval between $n/2$ and $(1 - 1/\sqrt{5})n$, explained in its rounded form $[\lfloor n/2 \rfloor, \lceil (1 - 1/\sqrt{5}) n \rceil]$ by Aalipour et al. (*Electron. J. Linear Algebra* **34**, 2018, Conjecture 1.2) and Abiad et al. (2024, Conjecture 1.1). Theorem 1.1 proves the exact golden-ratio upper bound (sharpening Aalipour et al.'s $\lceil \frac{2}{3} n \rceil$) and gives a universal diameter-independent lower bound within $2$ of $\lfloor n/2 \rfloor$ (sharpening Aalipour et al.'s $\lfloor (n-2)/(1 + \mathrm{diam}(T)) \rfloor$).

2. **Unnormalized block-graph and tree coefficients — Abiad et al. (2024) Question (Theorem 1.2):**
   For every block graph $G$ on $n \ge 3$ vertices, every peak $k^*(G)$ of $(-1)^{n-1}c_0(G), \dots, (-1)^{n-1}c_{n-2}(G)$ satisfies
   $$\left\lfloor \frac{n}{3} \right\rfloor - 2 \;\le\; k^*(G) \;\le\; \left\lfloor \frac{n}{2} \right\rfloor,$$
   establishing the exact upper bound $\lfloor n/2 \rfloor$ and a universal lower bound within $2$ of $\lfloor n/3 \rfloor$ for the concluding question of Abiad, Brimkov, Hayat, Khramova, and Koolen (*Linear Algebra Appl.* **693** (2024), 63–82). For trees $T$, the unnormalized upper bound sharpens to $k^*(T) \le \lceil (1 - 1/\sqrt{3}) n \rceil$, which is asymptotically attained by paths $P_n$.

3. **Spectral Monotonicity Theorems (Theorems 1.4 and 1.5):**
   - **GTS resolvent monotonicity (Theorem 1.4):** For every $c \in (0, 1]$, $\mathrm{tr}((I + c L(T))^{-1})$ strictly increases under every nontrivial generalized tree shift of Csikvári (2010, 2013), attaining its unique minimum on $P_n$ and unique maximum on $K_{1, n-1}$. Because the $(2n-1)$-vertex subdivision $S(T)$ has weighted mean matching size $\mathrm{av}^c(S(T)) = n - \mathrm{tr}((I + c L(T))^{-1})$ (Andriantiana, Razanajatovo Misanantenaina, and Wagner, *Graphs Combin.* **36**, 2020, Lemma 6.2), their Theorem 6.1 already implies the path-minimum bound for $0 < c \le 1$ and their Lemma 4.2 yields the $c = 1$ path formula of Proposition 3.1(a); however, $S(K_{1, n-1})$ is a subdivided star rather than $K_{1, 2n-2}$, so the star-maximum bound does not follow directly from Theorem 6.1. Theorem 1.4 establishes strict per-shift GTS monotonicity (via the Schur-complement form of Csikvári 2013, Lemma 7.6), yielding both global tree extrema directly.
   - **Block-collapse monotonicity (Theorem 1.5):** For every block graph $G$, collapsing any clique block $K_t$ ($t \ge 3$) into a vertex plus $t - 1$ pendant leaves strictly increases the block-Laplacian resolvent trace $\mathrm{tr}((I + \mathcal{L}(G))^{-1})$, attaining its unique maximum $\frac{2n - 1}{3} + \frac{2}{n + 2}$ at the star $K_{1, n-1}$.

Closing the remaining additive constant gap of $2$ in both lower bounds to exact $\lfloor n/2 \rfloor$ and $\lfloor n/3 \rfloor$ remains open.

## Files

- `paper.pdf`: Complete 16-page manuscript with all proofs (Sections 1–6) and verification summary (Section 7).
- `verify_distance_peaks.py`: Standalone, zero-import exact integer and rational Python verifier (no floating-point arithmetic) checking all six verification families listed in Section 7 of `paper.pdf`.
- `verify.sh`: End-to-end verification script checking PDF integrity, exact Python checks, and SHA-256 checksums.
- `CHECKSUMS.sha256`: SHA-256 manifest for all module files.
- `LICENSE`: MIT License.

## Verification

Run from this directory or any working directory:

```bash
./verify.sh
```
