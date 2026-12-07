# Refuting the Balister–Lehel–Schelp Bipartite-Chord Conjecture at Diameter Four

This repository accompanies the paper **`PAPER.pdf`**, which refutes **Conjecture 5** of Balister, Lehel, and Schelp (*J. Graph Theory* **51** (2006), 22–32; Radziszowski Dynamic Survey DS1 rev. #18, §§5.4(h), 5.18(d)) at the minimum possible diameter $\operatorname{diam}(T) = 4$, proves **Conjecture 4** for the same infinite family of trees, classifies all four bipartite-chord automorphism orbits of $T_\Delta := T(2, 1; \Delta - 2)$, and proves **Conjecture 5** for the diameter-$4$ unbalanced spider family $U_\Delta := T(1, 1; \Delta - 2)$.

## Summary of Main Results

For $\Delta \ge 4$, let $T_\Delta := T(2, 1; \Delta - 2)$ be the diameter-$4$ tree of order $n = \Delta + 4$ with center $c$ of degree $\Delta$, internal neighbors $b_1$ (with two leaves $x_1, x_1'$) and $b_2$ (with one leaf $x_2$), and $\Delta - 2$ leaves $y_1, \dots, y_{\Delta - 2}$ on $c$. Up to automorphism, $T_\Delta$ has exactly four bipartite chords: $e_1 = x_1 y_1$, $e_2 = x_1 b_2$, $e_3 = x_2 y_1$, and $e_4 = x_2 b_1$.

1. **Theorem 1.1 (Baseline $R(T_\Delta)$ and refutation of Conjecture 5):**
   - For every $\Delta \ge 4$ and both $e \in \{e_2, e_3\}$, $R(T_\Delta + e) \ge 2\Delta + 1$ via $G_1(\Delta) = (K_\Delta \sqcup K_\Delta) + M$.
   - Sun (*Czechoslovak Math. J.* **71** (2021), 351–372, Theorem 3.1) proved $R(T_\Delta) = R(K_{1, \Delta})$ for odd $\Delta \ge 19$ and even $\Delta \ge 26$; Theorem 1.1(1) gives a short, self-contained proof for all $\Delta \ge 23$ that additionally closes the even case $\Delta = 24$ ($n = 28$).
   - Hence $R(T_\Delta + e_2) > R(T_\Delta)$ and $R(T_\Delta + e_3) > R(T_\Delta)$ for every $\Delta \in \{19, 21\}$ and every $\Delta \ge 23$ (orders $n \in \{23, 25\}$ and all $n \ge 27$, both parities), refuting Conjecture 5 at diameter $4$.
2. **Theorem 1.2 (Positive resolution of Conjecture 4 for $T_\Delta$):** For every $\Delta \ge 32$ ($n \ge 36$), $R(T_\Delta + e_1) = R(T_\Delta) = R(K_{1, \Delta})$. Thus $T_\Delta$ is Ramsey unsaturated while failing Conjecture 5.
3. **Theorem 1.3 (Exact parity-sensitive Ramsey number for $e_4$):** For every even $\Delta \ge 6$, an explicit coloring $G_2(\Delta)$ of $K_{2\Delta - 1}$ proves $R(T_\Delta + e_4) \ge 2\Delta$, and for every $\Delta \ge 34$, $R(T_\Delta + e_4) = 2\Delta$ (strictly larger than $R(T_\Delta)$ for even $\Delta$, equal for odd $\Delta$).
4. **Corollary 1.4 (Conjecture 5 for diameter-$4$ unbalanced spiders $U_\Delta$):** For $U_\Delta := T(1, 1; \Delta - 2)$ ($n = \Delta + 3$), both bipartite-chord supergraphs are induced subgraphs of $T_\Delta + e_1$, so $R(U_\Delta + e) = R(U_\Delta) = R(K_{1, \Delta})$ for every bipartite chord $e$ and every $\Delta \ge 32$.
5. **Proposition 1.5:** Generalizes the $G_1(\Delta)$ obstruction to arbitrary multi-branch diameter-$4$ trees $T(d_1, \dots, d_m; \Delta - m)$.

## Repository Layout

| File | Description |
|---|---|
| `PAPER.pdf` | Self-contained mathematical paper with complete proofs of Theorems 1.1–1.3, Corollary 1.4, and Proposition 1.5 |
| `src/verify_bls_trees.py` | Pure Python 3 standard-library exact integer and exhaustive bitmask verifier |
| `verify.sh` | Reproducible runner executing the verifier under both `python3 -I -B` and `python3 -I -B -O` |
| `CHECKSUMS.sha256` | SHA-256 manifest for all repository files |
| `LICENSE` | MIT License |

## Verification Scope and Quick Start

`src/verify_bls_trees.py` uses exact integer arithmetic only (no floating-point operations, no true division, no `assert` statements) and checks:
- exact bipartite-chord orbit counts and pairwise non-isomorphism for $T_\Delta$ ($4$ orbits) and $U_\Delta$ ($2$ orbits) over $4 \le \Delta \le 10$;
- explicit graph isomorphisms for Corollary 1.4 over $4 \le \Delta \le 12$;
- exhaustive bitmask backtracking checks of $G_1(\Delta)$ ($4 \le \Delta \le 10$) and $G_2(\Delta)$ (even $6 \le \Delta \le 14$), together with edge-verified positive embeddings; and
- the listed integer threshold inequalities and proof-threshold boundaries ($\Delta_0 = 23, 32, 34$, checked up to $\Delta = 200$).

The general theorems for all $\Delta \ge \Delta_0$ rest on the analytic proofs in `PAPER.pdf`.

```sh
sha256sum -c --strict CHECKSUMS.sha256
./verify.sh
```
