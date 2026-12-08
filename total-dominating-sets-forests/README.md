# Refuting the Extremality and Stability Questions for Minimum Total Dominating Sets in Forests

This module resolves both open questions in Section 4 (Questions 4.1 and 4.2) of Jan Petr, Julien Portier, and Leo Versteegen, *"On the number of minimum dominating sets and total dominating sets in forests"* (*Journal of Graph Theory* **106**(4), 2024, 976–993, `doi:10.1002/jgt.23107`; preprint `arXiv:2206.13182v1`):

- **Question 4.1:** *"Let $\mathcal{F}$ be the set of all forests and $\mathcal{F}'$ be the set of forests in which each tree is a $G(k,l,m)$-tree. Is it true that $\sup_{F \in \mathcal{F}} \lambda(F) = \sup_{F \in \mathcal{F}'} \lambda(F)$?"*
- **Question 4.2:** *"Does there exist for every $\varepsilon > 0$ a constant $c < \sup_{F \in \mathcal{F}} \lambda(F)$ such that every forest $F$ with $\lambda(F) > c$ contains a subforest $F' \in \mathcal{F}'$ with $\lambda(F') \ge \lambda(F)$ and $|V(F')| \ge (1-\varepsilon)|V(F)|$?"*

## Summary of Results

For any nonempty finite isolate-free forest $F$ of order $n$, total domination number $\gamma_t$, and $\Gamma_t(F)$ minimum total dominating sets, define
$$\lambda(F) := \Gamma_t(F)^{1/\gamma_t} \left(\frac{n - \gamma_t/2}{\gamma_t/2}\right)^{-1/2}.$$
Let $\mathcal{F}$ be the class of all nonempty finite isolate-free forests and $\mathcal{F}' \subset \mathcal{F}$ the class of forests whose components are $G(k,l,m)$-trees.

1. **Reduction to trees (Theorem 1.1):** $\lambda(F_1 \sqcup F_2) \le \max(\lambda(F_1), \lambda(F_2))$ for all $F_1, F_2 \in \mathcal{F}$, reducing both $\sup_{\mathcal{F}} \lambda$ and $\sup_{\mathcal{F}'} \lambda$ to trees.
2. **Exact supremum on $\mathcal{F}'$ (Theorem 1.2):** Purely analytically, $\sup_{F \in \mathcal{F}'} \lambda(F) < e^{0.005} < 1.00502$. Combining analytic tail bounds with exact-integer certification over the finite box $[3,36] \times [1,54] \times [2,24]$ shows that $G(5,28,6)$ is the unique maximizer in $\{G(k,l,m)\}$, with $\lambda(G(5,28,6)) \approx 1.00101068$.
3. **Refutation of Question 4.1 and minimum-order uniqueness (Theorem 1.4):** Double-hub trees $D(l_1, l_2; m)$ have $\Gamma_t = (2(m+1)^{l_1}-m^{l_1})(2(m+1)^{l_2}-m^{l_2})$. In particular, the $19$-vertex tree $D(2,3;1)$ gives $\lambda(D(2,3;1)) \approx 1.00123585 > \sup_{\mathcal{F}'} \lambda$—and exhaustive exact-integer enumeration of all $522{,}958$ non-isomorphic trees on $2 \le n \le 19$ certifies that $D(2,3;1)$ is the unique minimum-order tree with $\lambda(T) > 1$—while the $28$-vertex tree $D(4,4;1)$ gives $\lambda(D(4,4;1)) \approx 1.00797859 > 1.00502$ (a computer-free refutation of Question 4.1).
4. **Hub-to-hub chains, $4$-ary block trees, and refutation of Question 4.2 (Theorem 1.6, Corollary 1.7, Proposition 1.9):** Connecting $N$ copies of $D(l,l;m)$ hub-to-hub yields trees $C_N(l,m)$ with $\Gamma_t = S_N(l,m)^2$ governed by a $2 \times 2$ transfer matrix; for $(l,m)=(3,1)$, $\lambda(C_N(3,1))$ increases strictly to $(8+\sqrt{56})^{1/7}(15/7)^{-1/2} \approx 1.01037817$, refuting published Question 4.2 unconditionally for every $\varepsilon > 0$ and every $c < \sup_{\mathcal{F}} \lambda$ (and refuting the `arXiv:2206.13182v1` wording under every non-vacuous threshold $c < \sup_{\mathcal{F}} \lambda$). Complete $4$-ary trees of $P_4$-blocks push the global lower bound further to $\sup_{F \in \mathcal{F}} \lambda(F) > 1.01049$.

## Contents

- `paper.pdf` — Complete mathematical paper with all proofs.
- `verify_tds.py` — Standalone zero-dependency, exact-integer Python verifier (no imports, no floating-point arithmetic, no division operators, no `assert` statements).
- `verify.sh` — End-to-end verification script.
- `CHECKSUMS.sha256` — SHA-256 digests of all module files.
- `LICENSE` — MIT License.

## Verification

Prerequisites: `Bash`, `grep`, `sha256sum`, Poppler (`pdfinfo`, `pdftotext`), and `Python 3`.

Run from this directory (or from any working directory via `/path/to/verify.sh`):

```bash
./verify.sh
```
