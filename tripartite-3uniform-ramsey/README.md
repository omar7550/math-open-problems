# Exact Two-Color and Multicolor Ramsey Numbers for $K_{1,1,c}^{(3)}$

Complete exact determination of two-color off-diagonal and diagonal $3$-uniform complete tripartite Ramsey numbers $R(K_{1,1,c_1}^{(3)}, K_{1,1,c_2}^{(3)}; 3)$, resolving Conjecture 1 of Mishra and Pal (*JGAA* 17(6), 2013), clarifying Section 7.1(g) of Radziszowski's Dynamic Survey DS1 (rev. #18, 2026), and establishing multicolor large-set characterizations, exact Lu–Teirlinck infinite families, and the complete classification of the $v = 7$ Cayley exceptional locus.

## Main Results (`PAPER.pdf`)

1. **Theorem 1 (Complete 2-Color Off-Diagonal Formula):** For all integers $c_1, c_2 \ge 1$,
   $$
   R\bigl(K_{1,1,c_1}^{(3)}, K_{1,1,c_2}^{(3)}; 3\bigr) =
   \begin{cases}
   c_1 + c_2 & \text{if } (2 \mid c_1 \text{ and } 2 \mid c_2) \text{ or } \{c_1 \bmod 3,\, c_2 \bmod 3\} = \{0, 2\}, \\
   c_1 + c_2 + 1 & \text{otherwise.}
   \end{cases}
   $$
2. **Corollary 2 (Complete Diagonal Formula & Mishra–Pal Conjecture 1):** For all $c \ge 1$, $R(K_{1,1,c}^{(3)}, K_{1,1,c}^{(3)}; 3) = 2c + 1$ for odd $c$ and $2c$ for even $c$, proving Mishra–Pal [MP13b, Conjecture 1] ($R'(1,1,b) \ge 2b$ for $b \ge 3$) and clarifying the discrepancy in DS1 rev. #18 §7.1(g) (where the quoted $c + 2$ values contradict [MP13b]'s own bounds $R'(1, 1, 3) \ge 6$ and $R'(1, 1, 4) \ge 7$).
3. **Theorems 3–4 (Multicolor Large-Set Characterization & Lu–Teirlinck Families):** For $k \ge 2$ colors and $S = \sum_{i=1}^k (c_i - 1) \ge 1$, $R(K_{1,1,c_1}^{(3)}, \dots, K_{1,1,c_k}^{(3)}; 3) \le S + 3$ with equality iff $K_{S+2}^{(3)}$ partitions into $k$ disjoint simple $2$-$(S+2, 3, c_i - 1)$ designs; exact values $S + 3$ whenever $S + 2 \equiv 1, 3 \pmod 6$ ($S \neq 5$) and $S + 2$ whenever $S + 1 \equiv 1, 3 \pmod 6$ with an obstructed color at $S + 2$ (including $S = 6$, e.g. $R_3(K_{1,1,3}^{(3)}; 3) = 8$).
4. **Theorem 5 (Complete $v = 7$ Cayley Locus $S = 5$):** Writing $R(c_1, \dots, c_k) := R(K_{1,1,c_1}^{(3)}, \dots, K_{1,1,c_k}^{(3)}; 3)$, exact values across all six partitions of $5$: $R(5, 2) = R(4, 3) = R(4, 2, 2) = 8$, $R(3, 3, 2) = 7$, $R(3, 2, 2, 2) = 7$, and $R(2, 2, 2, 2, 2) = 6$.

## Verification

Requires Python 3 (standard library only, exact integer arithmetic, zero floats):

```bash
./verify.sh
sha256sum -c --strict CHECKSUMS.sha256
```

## License

MIT License (see `LICENSE`).
