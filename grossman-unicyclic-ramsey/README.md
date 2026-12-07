# Exact Diagonal Ramsey Numbers for Hairy Odd Cycles, Odd Sun Graphs, and Odd-Girth Tadpoles

This repository contains self-contained combinatorial proofs and an exact-integer verification script for four theorems advancing **Grossman's 1979 Unicyclic Ramsey Conjecture** ($R(G, G) = 2|V(G)| - 1$ for every connected unicyclic graph $G$ of odd girth on $n \ge 4$ vertices; Radziszowski Dynamic Survey DS1, rev. 18, §5.11).

## Main Results (`PAPER.pdf`)

1. **Theorem 1 (General Hairy Odd Cycles):** For every odd $g = 2k + 1 \ge 5$ and every hairy odd cycle $G = C_g(a_1, \dots, a_g)$ with $m = \sum_{i=1}^g a_i$ pendant leaves,
   $$R(G, G) = 2(g + m) - 1$$
   whenever $m \ge 1$ ($k = 2$), $m \ge 6$ ($k = 3$; with $m \ge 8$ proved without Brandt's theorem), or $m \ge 2k(k - 2)$ ($k \ge 4$). In particular, every generalized odd sun $S_{2k+1}(r)$ with $r \ge \max(1, k - 2)$ satisfies $R(S_{2k+1}(r), S_{2k+1}(r)) = 2(r + 1)(2k + 1) - 1$ (Corollary 1.1).
2. **Theorem 2 (All Hairy $5$-Cycles):** Every hairy $5$-cycle $G = C_5(a_1, a_2, a_3, a_4, a_5)$ with $m = \sum_{i=1}^5 a_i \ge 1$ satisfies $R(G, G) = 2m + 9$.
3. **Theorem 3 (First Four Open Odd Sun Graphs):**
   $$R(S_5, S_5) = 19, \qquad R(S_7, S_7) = 27, \qquad R(S_9, S_9) = 35, \qquad R(S_{11}, S_{11}) = 43,$$
   sharpening the bounds $4g - 1 \le R(S_g, S_g) \le 15g - 13$ of Xu, Wei, Lai, and Mao (*Discrete Appl. Math.* **362**, 2025) to exact equality for $g \in \{5, 7, 9, 11\}$.
4. **Theorem 4 (Odd Tadpoles and Bicyclic Theta Graphs via Multiplicative Order):** Whenever $g = 2k + 1 \ge 5$ is odd, $m \ge 1$, and $n = g + m$ satisfies $(g - 1)^r \equiv \pm 1 \pmod n$ for some odd $r \ge 1$, every spanning connected subgraph $H$ of the chorded cycle $\Theta(1, g - 1, m + 1)$ containing $C_g$—including the odd tadpole $T_{g, m}$ and $\Theta(1, g - 1, m + 1)$ itself—satisfies $R(H, H) = 2n - 1$ (resolving explicit small-tail cases not covered by any explicit prior result, including $T_{5,8}$ and $T_{11,2}$ at $n = 13$). In particular (Corollary 4.1), $R(T_{g, p^e - g}, T_{g, p^e - g}) = 2p^e - 1$ for every prime power $p^e$ with $p \equiv 3 \pmod 4$ and every odd $g \in \{5, 7, \dots, p^e - 2\}$ with $p \nmid (g - 1)$, resolving infinitely many further small-tail tadpoles (e.g. $T_{5,2}$, $T_{5,4}$, $T_{5,6}$, $T_{7,4}$, $T_{9,2}$).

## Verification

All proofs in [`PAPER.pdf`](PAPER.pdf) are human-readable combinatorial proofs. The standalone exact-integer script [`src/verify_grossman.py`](src/verify_grossman.py) (Python 3 standard library only, zero floats, zero `assert` statements) independently checks the lower-bound colorings, all finite parameter reductions and arithmetic inequalities in Theorems 1–3, the $K_{11, 9, 12}$ embedding of $S_{11}$, and all Theorem 4 / Corollary 4.1 cases up to $n \le 200$.

```bash
chmod +x verify.sh
./verify.sh
```

## Files

- [`PAPER.pdf`](PAPER.pdf) — Complete paper with all proofs and references
- [`src/verify_grossman.py`](src/verify_grossman.py) — Standalone exact-integer verification script
- [`verify.sh`](verify.sh) — One-command checksum and verification runner
- [`CHECKSUMS.sha256`](CHECKSUMS.sha256) — SHA-256 manifest for all files except itself
- [`LICENSE`](LICENSE) — MIT License
