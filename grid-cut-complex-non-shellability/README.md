# Refuting the Grid-Graph Cut-Complex Shellability Conjecture

Self-contained mathematical paper and exact-integer verification suite refuting Conjecture 5.9 of Bayer, Denker, Jelić Milutinović, Sundaram, and Xue (*SIAM J. Discrete Math.* **39**(2), 2025, `doi:10.1137/24M1676077`), classifying shellability and Cohen–Macaulayness of $\Delta_{mn - 3}(G(m, n))$, and determining the exact $f$-vector and homotopy type of $\Delta_{mn - 3}(G(m, n))$ for all $m, n \ge 4$ with $(m, n) \ne (4, 4)$.

## Summary of Results

- **Theorem 1 (Disproof of Conjecture 5.9).** Combining Bayer et al.'s induced-subgraph link identity (`[BDJRSX24, Lemma 4.5]`) with `[BDJMSX25, Proposition 5.3]` directly yields disconnected $1$-dimensional links whenever $k = pq - 2$ for a proper rectangular subgrid $G(p, q) \subsetneq G(m, n)$ with $3 \le p \le q$ and $(p, q) \ne (3, 3)$ (in particular via $G(3, 4) \subsetneq G(3, 5)$ at $k = 10$). Extending this obstruction via explicit $2$-connected subgrid decompositions, we prove that for every rectangular grid $G(m, n)$ with $3 \le m \le n$ and $(m, n) \notin \{(3, 3), (3, 4)\}$ and every $k \in \{10\} \cup \{12, 13, \dots, mn - 3\}$, $\Delta_k(G(m, n))$ has a face whose link is a nonempty disconnected $1$-dimensional complex, so $\Delta_k(G(m, n))$ is not Cohen–Macaulay over any field (hence not shellable, not constructible, and not vertex-decomposable).
- **Theorem 2 (Exact Classification at $k = mn - 3$).** For $2 \le m \le n$ with $mn \ge 6$, $\Delta_{mn - 3}(G(m, n))$ is shellable (equivalently, Cohen–Macaulay) if and only if $m = 2$ (Chandrakar–Hazra–Rout–Singh, *SIAM J. Discrete Math.* **40**(2) (2026), 760–788, Theorem 5.6) or $(m, n) \in \{(3, 3), (3, 4)\}$ (explicitly shelled here: $h = (1, 6, 21, 8)$ and $h = (1, 9, 32, 18)$).
- **Theorem 3 (Exact $f$-Vector and Homotopy Type for $m, n \ge 4$).** For all $m, n \ge 4$, $f(\Delta_{mn - 3}(G(m, n))) = (mn,\; 8mn - 40 + 4\cdot\mathbf{1}_{m \ge 5,\, n \ge 5} + 2\sigma(m) + 2\sigma(n),\; 4mn + 2(m + n) - 8)$ with $\sigma(4) = 0$, $\sigma(5) = 4$, and $\sigma(L) = 3L - 12$ ($L \ge 6$). For every $(m, n) \ne (4, 4)$, an explicit five-stage elementary simplicial collapse proves
  $$\Delta_{mn - 3}(G(m, n)) \;\simeq\; \left(\bigvee_{6} \mathbb{S}^2\right) \;\vee\; \left(\bigvee_{\beta_1(m, n)} \mathbb{S}^1\right)$$
  with $\beta_1(m, n) = 3mn - 2(m + n) - 25 + 4\cdot\mathbf{1}_{m \ge 5,\, n \ge 5} + 2\sigma(m) + 2\sigma(n) \ge 25$. For $G(4, 4)$, exact integer Smith Normal Form gives torsion-free reduced homology $\tilde{H}_*(\Delta_{13}(G(4, 4)); \mathbb{Z}) \cong (0, \mathbb{Z}^8, \mathbb{Z}^7)$.

## Repository Layout

- `PAPER.pdf` — Complete mathematical proofs of Theorems 1–3 and Lemmas 1–4.
- `src/verify_grid_cut_complex.py` — Pure-Python exact-integer verifier (`itertools.combinations` only; zero floating-point operations or assertions) covering all six verification suites.
- `verify.sh` — Three-stage deterministic verification harness performing file-inventory/manifest/SHA-256 integrity checks (including clean-checkout `.git` hygiene), exact-arithmetic AST lint on the verifier, and dual `python3 -I -B` / `python3 -I -B -O` reproducibility checks.
- `CHECKSUMS.sha256` — Strict SHA-256 manifest of the five release files.
- `LICENSE` — MIT License.

## Verification

Run the deterministic verification harness from any working directory:

```bash
./verify.sh
```

Requires only `bash`, `sha256sum`, `python3` (standard library only), and `git` when running inside a Git clone; completes in about 1 second.
