# The Exponential Growth Rate of NAC-Colourings in Minimally Rigid and Sparse Graphs

This module provides a self-contained proof and exact-integer verification suite settling the key open question of Clinch, Garamvölgyi, Haslegrave, Huynh, Legerský, and Nixon (*J. Graph Theory* **113** (2026), no. 3, 411--427) on the exponential growth rate
$$\gamma = \lim_{n \to \infty} M_n^{1/n}, \qquad M_n = \max\{\operatorname{NAC}_{\#}(G) : G \text{ minimally rigid},\, |V(G)| = n\}.$$

## Summary of Results

Full statements and complete proofs are given in [`paper.pdf`](paper.pdf).

1. **Universal Matrix-Forest and Spanning-Tree Bound (Theorem 1):** For every $d_0 \ge 3$, every $t \in (0, \tfrac{1}{2}]$, and every simple $n$-vertex graph $G$ with at most $\frac{d_0}{2} n$ edges, $\det(L(G) + t I) \le ((d_0 + t)^2 - d_0)^{n/2}$. In particular, every simple $n$-vertex graph with at most $2n$ edges has at most $(2\sqrt{3})^n$ spanning trees.
2. **Strict Sub-$4^n$ Upper Bound (Theorem 2):** Refuting tightness of the $4^n$ upper bound, every simple $n$-vertex graph $G$ with $|E(G)| \le 2n$ (in particular every minimally rigid graph) satisfies
   $$\operatorname{NAC}_{\#}(G) \le \frac{3}{2} \cdot 2^{\frac{97}{50} n} < \frac{3}{2}(3.8371)^n, \qquad \gamma \le 4^{1 - \delta_*} < 3.8364 < 4,$$
   where $\delta_* = \ln(40 / \sqrt{1281}) / \ln 40 \approx 0.03014$. The same method gives an explicit base $c(d_0) < 4$ for every average degree $d_0 < \frac{1 + \sqrt{65}}{2} \approx 4.5311$ (e.g., $c(\tfrac{9}{2}) < 3.996$).
3. **Analytic Lower Bound via Transfer Matrices (Theorem 3):** Using parallel $0$-extension gadgets attached to an explicit prism--$K_{3,3}$ minimally rigid base graph and governed by a $3 \times 3$ partition-preserving transfer matrix with Perron--Frobenius eigenvalue $80 + 40\sqrt{3}$,
   $$\gamma \ge (80 + 40\sqrt{3})^{1/5} = 2.72145719\ldots > 2.72145,$$
   improving both the $(180\,608)^{1/16} > 2.13$ lower bound of Clinch et al. (*J. Graph Theory* **113**, 2026) and the $(199\,720)^{1/16} = 2.14425\ldots > 2.144$ lower bound of Slyvka, Rubeš, Alves, and Legerský (arXiv:2605.12427, 2026) analytically without computer search.

## Contents

- `paper.pdf` — Complete manuscript with full proofs and bibliography.
- `src/verify_nac_growth.py` — Pure Python 3 exact-integer verification suite (zero floats, zero true division, zero third-party dependencies) checking all algebraic identities, integer certificates, Bareiss Matrix-Forest determinants, Laman pebble-game rigidity of $H_0(m)$, brute-force gadget transfer matrices, and $\mathbb{Z}[\sqrt{3}]$ Binet formulas.
- `verify.sh` — Three-stage reproducible verification script (SHA-256 integrity, PDF check, and exact-integer verification).
- `CHECKSUMS.sha256` — SHA-256 digests of all module artifacts.
- `LICENSE` — MIT License.

## Reproduction

```bash
./verify.sh
```
