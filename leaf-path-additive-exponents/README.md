# Breaking the $2/3$ Barrier and Tightening Sum–Difference Exponents for Leaf-to-Leaf Path Lengths in $1$–$3$ Trees

Self-contained mathematical paper and exact-integer verification suite addressing Problems D and E and the accompanying sum–difference exponent question of Section 5 in F. Di Braccio, K. Katsamaktsis, J. Ma, A. Malekshahian, and Z. Zhao (*Leaf-to-leaf paths and cycles in degree-critical graphs*, *Combinatorica* **46**(2) (2026), Article 11, `doi:10.1007/s00493-026-00205-2`, `arXiv:2504.11656`).

## Summary of Results

- **Theorem 1 (Three-Block Petridis–Ruzsa Telescoping Bound — Breaking $2/3$ to $3/4$ for Problem E).** Using a self-contained three-block Petridis–Ruzsa inequality $|X_1||Y_3||Y_2 - X_2| \le |X_1 + Y_2||X_1 + Y_3||X_2 + Y_3|$ (Lemma 1), we prove for $S(a) = \{a_i + a_j + (j - i) : 1 \le i < j \le n\}$:
  - for arbitrary unbounded $(a_1, \dots, a_n) \in \mathbb{R}^n$, $|S(a)| \ge \frac{1}{12} n^{2/3} / (\log_2(2n))^{2/3}$ (improving the $\sqrt{n}$ bound of `[DKMMZ26, Lemma 9]` for $m > n/2$);
  - for bounded real sequences $(a_1, \dots, a_n) \in [0, m]_{\mathbb{R}}^n$, $|S(a)| = \Omega\bigl(\max\{\frac{n}{m^{1/3}\ln(2m)}, \frac{n^{2/3}}{(\log_2(2n))^{2/3}}\}\bigr)$, proving $c' \ge \frac{3}{4}$ and breaking `[DKMMZ26]`'s $\frac{2}{3}$ barrier.
- **Theorem 2 (Leaf-to-Leaf Path Lengths in $1$–$3$ Trees — Breaking $2/3$ to $3/4$ for Problem D).** Under the `[DKMMZ26]` convention that a single leaf witnesses length $0$, every tree with no degree-$2$ vertices and a path of length $\ge N/2$ (in particular, every $n$-vertex $1$–$3$ tree with $n \ge 2^{N/2}$ even) contains $\Omega\bigl(N^{3/4} / (\ln N)^{3/4}\bigr)$ distinct leaf-to-leaf path lengths in $[0, N]$, proving $c^* \ge c' \ge \frac{3}{4}$ and strictly surpassing the $O(N^{2/3})$ single-leaf witness barrier of `[DKMMZ26, Theorem 5(ii)]`.
- **Theorem 3 (Interval-Covering Transfer Theorem & Upper Bounds).** For the constant-factor range version $U + V \subseteq [1, C m]$ with $[1, m] \subseteq U - V$ of `[DKMMZ26, Proposition 10]` (which preserves the exact exponent $\frac{1}{2 - \beta}$, Lemma 2), we adapt the random-projection-and-translates paradigm of Green and Ruzsa (`[GR19]`, *Periodica Mathematica Hungarica* **78**(2) (2019), 135–151, Proposition 2.1 and Appendix A) to the full-sumset interval-covering setting via Cartesian powers, pairwise-independent linear hashing, greedy shift covering, and a signed-digit base-$p$ lemma (Lemmas 3–4), proving $\beta_{\mathrm{int}}^{\mathrm{rel}} = \beta_{\mathrm{SD}} := \inf \frac{\ln |A + B|}{\ln |A - B|}$. Combining this transfer with the Hennecart–Robert–Yudin lattice simplex (`[HRY99]`, *Astérisque* **258** (1999), 173–178) gives $\beta_{\mathrm{int}}^{\mathrm{rel}} = \beta_{\mathrm{SD}} \le \beta_{\mathrm{HRY}} := \frac{\ln 2}{\ln(1 + \sqrt{2})} \approx 0.786440$, slashing the upper bound on both $c'$ and $c^*$ from $0.907204$ down to $0.824022$:
  $$\frac{3}{4} \;=\; 0.75 \;\le\; c' \;\le\; c^* \;\le\; \frac{1}{2 - \beta_{\mathrm{HRY}}} \;\approx\; 0.824022.$$
- **Theorem 4 (Diameter Rigidity at $C = 1$ & Explicit Deterministic Improvements).** Literal $C = 1$ ($U + V \subseteq [1, m] \subseteq U - V$) forces $U - V = [1, m]$ with zero slack; even under literal $C = 1$, the $5$-element base-$19$ difference basis $A = \{0, 1, 2, 6, 9\}$ achieves $\beta_{19} = \frac{\ln 14}{\ln 19} \approx 0.896285$ and $c' \le c^* \le 0.906031$ (strictly beating `[DKMMZ26]`'s base-$13$ construction). Under signed-digit expansion (zero probability), the Singer difference set for $\mathrm{PG}(2, 7)$ (`[Sin38]`, $B = 57$, $|A| = 8$, $|A + A| = 36$) yields finite-level exponents $\frac{k}{k - 1}\beta_{57}$ approaching $\beta_{57} = \frac{\ln 36}{\ln 57} \approx 0.886340$ as $k \to \infty$ and the deterministic bound $c' \le c^* \le 0.897940 < 0.90$. Exact values of $c'$, $c^*$, $\beta_{\mathrm{SD}}$, and literal-$C = 1$ $\beta_{\mathrm{int}}$ (as well as `[DKMMZ26, Problem F]`) remain open.

## Repository Layout

- `PAPER.pdf` — Complete mathematical proofs of Lemmas 1–4 and Theorems 1–4.
- `src/verify_leaf_path_additive.py` — Pure-Python exact-integer verifier (zero imports, zero floating-point operations, zero true-division (`/`), zero `assert` statements) covering all six verification suites.
- `verify.sh` — Three-stage deterministic verification harness performing file-inventory/manifest/SHA-256 integrity checks (including read-only clean-checkout `.git` hygiene), exact-arithmetic AST lint on the verifier, and dual `python3 -I -B` / `python3 -I -B -O` reproducibility checks.
- `CHECKSUMS.sha256` — Strict SHA-256 manifest of the five release files.
- `LICENSE` — MIT License.

## Verification

Run the deterministic verification harness from any working directory:

```bash
./verify.sh
```

Requires only `bash`, `sha256sum`, `python3` (standard library only), and `git` when running inside a Git clone; completes in a few seconds.
