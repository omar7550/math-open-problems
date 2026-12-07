# Improved Multicolor Ramsey Bounds for $K_{2, t+1}$ and $H^{(r)}(2, t+1)$

Tightened upper and lower bounds for multicolor Ramsey numbers of complete bipartite graphs $K_{2, t+1}$ and complete $r$-partite $r$-uniform hypergraphs $H^{(r)}(2, t+1)$, improving Theorems 1 and 2 of Lazebnik and Mubayi (*Adv. Appl. Math.* 28, 2002) and the bounds listed in Sections 6.6(b) and 7.5(k) of Radziszowski's Dynamic Survey DS1 (rev. #18, April 2026).

## Main Results (`PAPER.pdf`)

1. **Theorem 1 (Graph Upper Bound):** For all $k \ge 2$ and $t \ge 1$,
   $$
   R_k(K_{2, t+1}) \le t k^2 + k + 1,
   $$
   improving $t k^2 + k + 2$ ([CG75, LM02]) by $1$ for all $t \ge 2$ (and giving a self-contained proof of [CG75, Cor. 1] / [Irv74] at $t = 1$) via exact Jensen–Reiman counting and a zero-trace spectral obstruction on $A^2 = (t(k-1)+1)I + tJ$.
2. **Theorem 2 (Hypergraph Upper Bounds):** Via the link reduction $R_k(H^{(r)}(2, t+1); r) \le R_k(K_{2, t+1}) + r - 2$,
   $$
   R_k\bigl(H^{(r)}(2, t+1); r\bigr) \le t k^2 + k + r - 1 \qquad (\forall\, r \ge 2,\, k \ge 2,\, t \ge 1),
   $$
   together with immediate corollaries from known graph bounds ($4t + r$ for $k = 2$; $k^2 + k + r - 3$ for $t = 1$ and even $k \ge 6$; $9 + r$ and $16 + r$ for $t = 1, k \in \{3, 4\}$).
3. **Theorem 3 (Hypergraph Algebraic Lower Bound via $e_2$):** For all $r \ge 2$ and all $t, k$ powers of the same prime $p$,
   $$
   R_k\bigl(H^{(r)}(2, t+1); r\bigr) \ge t k^2 + 1,
   $$
   improving Lazebnik–Mubayi's lower bound $t k^2 - k + 1$ by $+k$ vertices for every $r \ge 3$ by replacing $\prod_{i=1}^r a_i$ on $\mathbb{F}_q^* \times \mathbb{F}_q$ with $e_2(a_1, \dots, a_r) = \sum_{1 \le i < j \le r} a_i a_j$ on all of $\mathbb{F}_q \times \mathbb{F}_q$.
4. **Theorem 4 (Off-Diagonal Spectral Criterion):** Exact characterization of equality in the off-diagonal Reiman bound, proof of impossibility for $k = 2$, and exhaustive check of $4 \le N \le 5{,}000$.

## Verification

Requires Python 3.10+ (standard library only, exact integer arithmetic, zero floats):

```bash
./verify.sh
sha256sum -c --strict CHECKSUMS.sha256
```

## License

MIT License (see `LICENSE`).
