# Uniformity-Independent Linear Bounds for Multicolor Ramsey Numbers of Expanded Hypergraph Trees and Forests

This release proves uniformity-independent linear multicolor Ramsey upper bounds $R_k(T^{(r)}) \le C(T)\, k$ across all uniformities $r \ge 3$ and all $k \ge k_0(r, T)$ for arbitrary $r$-uniform expansions $T^{(r)}$ of finite graph trees and forests $T$ with $\Delta(T) \ge 2$ and cross-cut number $\sigma(T) \ge 2$ (explicitly excluding matchings $\Delta = 1$ and single stars $K_{1,\ell}$, which have $\sigma = 1$ and $O(n^{r - 2})$ Turán number; covering all non-star branching trees $\Delta(T) \ge 3, \sigma(T) \ge 2$), together with an asymptotic $(\Delta(T) + \varepsilon)(\sigma(T) - 1) k$ bound for large uniformity, a $1$-cross-cut Ramsey lower bound separating $\sigma(T) - 1$ from $\tau(T) - 1$ by an arbitrarily large factor, and a tight multi-hub core exponential-rate barrier.

## Headline Results

- **Cross-cut Ramsey lower bound (Proposition 1.2):** For every forest $T$ with $\Delta(T) \ge \sigma(T) - 1$ (all $r \ge 3, k \ge 2$), or every connected tree $T$ at $r = 3$, $R_k(T^{(r)}) \ge (\sigma(T) - 1)(k - 1) + 1$. On symmetric double stars $D_{b,b}^{(r)}$ ($b \ge 2$), this gives $R_k(D_{b,b}^{(r)}) \ge b(k - 1) + 1$ even though $\tau(D_{b,b}) - 1 = 1$.
- **Asymptotic bound for large uniformity (Theorem 1.3):** $R_k(T^{(r)}) \le \lfloor (\Delta(T) + \varepsilon)(\sigma(T) - 1) k \rfloor$ for all $r \ge r_0(T, \varepsilon)$ and $k \ge k_0(r, T, \varepsilon)$, with explicit minimal uniformities for nine flagship trees/forests in Table 1 and a matching multi-hub exponential-rate barrier in Proposition 4.2.
- **Uniformity-independent bound for all $r \ge 3$ (Theorem 1.4):** $R_k(T^{(r)}) \le A_{\mathrm{closed}}(\ell, \Delta)(\sigma(T) - 1) k$ for all $r \ge 3$ and all $k \ge k_0(r, T)$, where $A_{\mathrm{closed}}(\ell, \Delta) = (\frac{7}{10} + o(1))\Delta(2\log_2 \ell + 3\log_2 \Delta)$ is independent of $r$. Flagship certified uniform bounds valid for all $r \ge 3$ and all $k \ge k_0(r, T)$ include $R_k(B_2^{(r)}) \le 46k$, $R_k(D_{2,2}^{(r)}) \le 86k$, $R_k(S_{2,2,2}^{(r)}) \le 88k$, $R_k(D_{3,2}^{(r)}) \le 130k$, $R_k(B_3^{(r)}) \le 188k$, $R_k(D_{3,3}^{(r)}) \le 195k$, $R_k(S_{2,2,2,2}^{(r)}) \le 198k$, $R_k(D_{4,4}^{(r)}) \le 352k$, and $R_k((2P_3)^{(r)}) \le 69k$.

## Files

- `PAPER.pdf` — Complete proofs of all lemmas, propositions, and theorems (self-contained for large uniformities; Theorem 1.4 invokes the external hypergraph Turán bounds of Füredi 2014 and Kostochka–Mubayi–Verstraëte 2017, Theorem 1.1, for small uniformities $3 \le r \le A - 1$).
- `src/verify_linear_trees_ramsey.py` — Standalone zero-float Python verifier (`sys`-only, zero `/`, zero `assert`).
- `verify.sh` — Reproducible verification driver (runs under both `python3 -I -B` and `python3 -I -B -O` and checks byte-identical stdout, empty stderr, and SHA-256 checksums).
- `CHECKSUMS.sha256` — SHA-256 manifest of the five payload files (excluding itself).
- `LICENSE` — MIT License.

## Verification

Run from the repository root or from any other working directory via `/path/to/verify.sh`:

```bash
./verify.sh
# or from any other working directory:
/path/to/verify.sh
```

The general proofs of Proposition 1.2, Theorems 1.3–1.4, Lemma 2.1, and Proposition 4.2 are established analytically in `PAPER.pdf`; `src/verify_linear_trees_ramsey.py` independently certifies the finite checks (invariants of the 9 flagship forests, exact polynomial monotonicity checks, Table 1 and Table 2 minimality and 45 parameter tuples checked via two witness constructions against **(E1)–(E4)**, the 199 finite $(\ell, \Delta)$ pairs for $A_{\mathrm{closed}}$, the 7 fullness embeddings, and the finite exhaustive backtracking colorings—4 full colorings plus the $D_{2,2}^{(4)}$ residual color at $N = 16$—and barrier check).
