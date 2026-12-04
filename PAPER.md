# Exact Two-Color and Multicolor Ramsey Numbers for 3-Uniform Complete Tripartite Hypergraphs $K_{1,1,c}^{(3)}$

**Author:** Omar  
**Date:** December 2026

---

## Abstract

Let $K_{1,1,c}^{(3)}$ denote the $3$-uniform complete tripartite hypergraph with parts of sizes $1, 1, c$—equivalently, $c$ triples sharing a common pair of vertices (also called a $3$-uniform tight star, $2$-star, or $F(c, 2)$, with $K_{1,1,2}^{(3)}$ known as the kite). We completely determine the two-color off-diagonal Ramsey number $R(K_{1,1,c_1}^{(3)}, K_{1,1,c_2}^{(3)}; 3)$ for all positive integers $c_1, c_2 \ge 1$:
$$
R\bigl(K_{1,1,c_1}^{(3)}, K_{1,1,c_2}^{(3)}; 3\bigr) =
\begin{cases}
c_1 + c_2 & \text{if } (2 \mid c_1 \text{ and } 2 \mid c_2) \text{ or } \{c_1 \bmod 3,\, c_2 \bmod 3\} = \{0, 2\}, \\[4pt]
c_1 + c_2 + 1 & \text{otherwise.}
\end{cases}
$$
In the diagonal case $c_1 = c_2 = c$, this gives $R(K_{1,1,c}^{(3)}, K_{1,1,c}^{(3)}; 3) = 2c + 1$ for odd $c \ge 1$ and $2c$ for even $c \ge 2$, proving Conjecture 1 of Mishra and Pal (*J. Graph Algorithms Appl.* 17(6), 2013), closing the $[2c - 1, 2c + 1]$ window of Mishra–Pal (2013) and Axenovich–Gyárfás–Liu–Mubayi (*Discrete Math.* 322, 2014, Proposition 11), and clarifying a reporting discrepancy in Section 7.1(g) of Radziszowski's Dynamic Survey *Small Ramsey Numbers* (rev. #18, 2026). The proof combines the codegree characterization of $K_{1,1,c}^{(3)}$-freeness with Dehon's (1983) complete existence theorem for simple $2$-$(v, 3, \lambda)$ designs and a one-vertex cone construction over a simple $2$-$(c_1 + c_2 - 2, 3, c_1 - 2)$ design and a $(c_1 - 1)$-regular circulant graph handling the sole obstructed residue class $c_1 \equiv c_2 \equiv 0 \pmod 6$.

For $k \ge 2$ colors and arbitrary $c_1, \dots, c_k \ge 1$ with $S := \sum_{i=1}^k (c_i - 1)$, we prove that $R(K_{1,1,c_1}^{(3)}, \dots, K_{1,1,c_k}^{(3)}; 3) \le S + 3$ with equality if and only if $K_{S+2}^{(3)}$ decomposes into $k$ pairwise edge-disjoint simple $2$-$(S+2, 3, c_i - 1)$ designs. Using the Lu–Teirlinck spectrum theorem for large sets of Steiner triple systems $\mathrm{LS}(2, 3, v)$, we determine exact values across two infinite multicolor families: $R = S + 3$ whenever $S + 2 \equiv 1, 3 \pmod 6$ ($S \neq 5$), and $R = S + 2$ whenever $S + 1 \equiv 1, 3 \pmod 6$ ($S \neq 6$) and at least one parameter fails BIBD divisibility at $v = S + 2$ (as well as all obstructed tuples with $S = 6$ via a 6-class linear decomposition of $K_7^{(3)}$). Finally, we exhaustively classify all six partitions of the exceptional Cayley locus $S = 5$ ($v = 7$), obtaining in particular the new exact multicolor exceptions $R(K_{1,1,3}^{(3)}, K_{1,1,3}^{(3)}, K_{1,1,2}^{(3)}; 3) = 7$ and $R(K_{1,1,3}^{(3)}, K_{1,1,2}^{(3)}, K_{1,1,2}^{(3)}, K_{1,1,2}^{(3)}; 3) = 7$ alongside $R_5(K_{1,1,2}^{(3)}; 3) = 6$. All algebraic checks, explicit witnesses, and exhaustive small-order verifications are certified by a zero-float integer Python script.

---

## 1. Introduction and Prior Work

For positive integers $c_1, \dots, c_k \ge 1$, the $3$-uniform complete tripartite hypergraph $K_{1,1,c}^{(3)}$ has $c + 2$ vertices $\{u, v, w_1, \dots, w_c\}$ and $c$ edges $\{u, v, w_1\}, \dots, \{u, v, w_c\}$. Equivalently, a $3$-uniform hypergraph $H$ contains no copy of $K_{1,1,c}^{(3)}$ if and only if every unordered pair of vertices $\{u, v\}$ lies in at most $c - 1$ edges of $H$, i.e., its maximum pair codegree satisfies $\Delta_2(H) \le c - 1$. The multicolor Ramsey number $R(K_{1,1,c_1}^{(3)}, \dots, K_{1,1,c_k}^{(3)}; 3)$ is the least positive integer $N$ such that every $k$-coloring of the edges of the complete $3$-uniform hypergraph $K_N^{(3)}$ yields a copy of $K_{1,1,c_i}^{(3)}$ in color $i$ for some $i \in \{1, \dots, k\}$. In the diagonal case $c_1 = \dots = c_k = c$, we write $R_k(K_{1,1,c}^{(3)}; 3)$.

This parameter has been investigated under several notations in the literature:

1. **Mishra and Pal (2013).** Denoting the two-color diagonal number by $R'(1, 1, b)$, Mishra and Pal [MP13a, MP13b] proved $R'(1, 1, 2) = 4$ ([MP13b, Theorem 7]) and the upper bound $R'(1, 1, b) \le 2b + 1$ ([MP13b, Theorem 8]), established the conditional lower bound that a simple $2$-$(2b - 1, 3, b - 1)$ design yields $R'(1, 1, b) \ge 2b$ ([MP13b, Lemma 2]), gave explicit small constructions showing $R'(1, 1, 3) \ge 6$ and $R'(1, 1, 4) \ge 7$, and formulated [MP13b, Conjecture 1]:
   $$
   R'(1, 1, b) \ge 2b \qquad \text{for all } b \ge 3.
   $$
   Section 7.1(g) of Radziszowski's Dynamic Survey *Small Ramsey Numbers* [Rad26] summarizes [MP13a, MP13b] as claiming $R(K_{1,1,c}, K_{1,1,c}; 3) = c + 2$ for $2 \le c \le 4$ and a conjecture of $c + 2$ for all $c \ge 5$, while noting that the conference and journal versions differ; as [MP13b] itself proves $R'(1, 1, 3) \ge 6 > 5$ and $R'(1, 1, 4) \ge 7 > 6$, the $c + 2$ values in [Rad26, §7.1(g)] contradict the journal version [MP13b] and do not reflect its Conjecture 1.

2. **Axenovich, Gyárfás, Liu, and Mubayi (2014).** Writing $F(c, 2)$ for $K_{1,1,c}^{(3)}$ and calling $F(2, 2)$ the *kite*, Axenovich, Gyárfás, Liu, and Mubayi [AGLM14, Proposition 11] proved for all $k \ge 2$ and $c \ge 2$ that
   $$
   k(c - 1) < R_k\bigl(K_{1,1,c}^{(3)}; 3\bigr) \le k(c - 1) + 3.
   $$
   For the kite ($c = 2$), they determined $R_k(K_{1,1,2}^{(3)}; 3)$ completely except for $k \equiv 4 \pmod 6$ ([AGLM14, Theorem 10, Proposition 22, Problem 29]), using large sets of Steiner triple systems [Lu83a, Lu83b, Lu83c, Lu84a, Lu84b, Lu84c, Tei91] and Cayley's (1850) non-existence of a large set on $7$ points [Cay50] to obtain $R_5(K_{1,1,2}^{(3)}; 3) = 6$ and $R_6(K_{1,1,2}^{(3)}; 3) = 8$. For $c \ge 3$, the three-value window $[k(c - 1) + 1,\, k(c - 1) + 3]$ remained open; a recent set-coloring generalization by Cao and Wang [CW26] likewise recovers $k(c - 1) + 1 \le R_k(K_{1,1,c}^{(3)}; 3) \le k(c - 1) + 3$ in the ordinary $k$-color specialization.

**Scope and contribution.** The upper bounds and design equivalences in Theorems 1 and 3 follow directly by combining the codegree pigeonhole argument of [MP13b, AGLM14] with Dehon's simple-design existence theorem [Deh83]; the new constructive ingredient in the two-color classification is the one-vertex circulant cone construction handling the obstructed residue class $c_1 \equiv c_2 \equiv 0 \pmod 6$. In Section 2 we establish the exact two-color off-diagonal formula for all $c_1, c_2 \ge 1$ (Theorem 1) and its diagonal corollary (Corollary 2), resolving [MP13b, Conjecture 1] and closing the $k = 2$ window of [MP13b, AGLM14] completely. In Section 3 we establish the exact multicolor top-threshold characterization (Theorem 3), determine exact multicolor values on the Lu–Teirlinck infinite families and $S = 6$ (Theorem 4), and completely classify the six-partition $v = 7$ Cayley exceptional locus $S = 5$ (Theorem 5). Section 4 describes the exact integer verification suite.

---

## 2. Exact Two-Color Off-Diagonal and Diagonal Determination

Recall that a **simple $2$-$(v, 3, \lambda)$ design** on a $v$-element vertex set $V$ is a collection $\mathcal{B} \subseteq \binom{V}{3}$ of distinct $3$-subsets (blocks, with no repeated blocks) such that every unordered pair $\{u, v\} \in \binom{V}{2}$ is contained in exactly $\lambda$ blocks of $\mathcal{B}$. We include the trivial empty design $\mathcal{B} = \emptyset$ ($\lambda = 0$) and complete design $\mathcal{B} = \binom{V}{3}$ ($\lambda = v - 2$).

**Theorem A (Dehon [Deh83]).** *For integers $v \ge 3$ and $0 \le \lambda \le v - 2$, a simple $2$-$(v, 3, \lambda)$ design exists if and only if*
$$
\lambda(v - 1) \equiv 0 \pmod 2 \qquad\text{and}\qquad \lambda v(v - 1) \equiv 0 \pmod 6.
$$
*(Note: for $\lambda = 0$ the empty design satisfies both congruences trivially; for $1 \le \lambda \le v - 2$ this is the main theorem of [Deh83, pp. 155–171].)*

We now state and prove our complete two-color theorem.

### Theorem 1 (Exact Two-Color Off-Diagonal Formula)

For all positive integers $c_1, c_2 \ge 1$,
$$
R\bigl(K_{1,1,c_1}^{(3)}, K_{1,1,c_2}^{(3)}; 3\bigr) =
\begin{cases}
c_1 + c_2 & \text{if } (2 \mid c_1 \text{ and } 2 \mid c_2) \text{ or } \{c_1 \bmod 3,\, c_2 \bmod 3\} = \{0, 2\}, \\[4pt]
c_1 + c_2 + 1 & \text{otherwise.}
\end{cases}
$$

#### Proof

First observe the fundamental equivalence: for any integer $N \ge 3$, a red/blue $2$-coloring $(H_R, H_B)$ of $K_N^{(3)}$ avoids red $K_{1,1,c_1}^{(3)}$ and blue $K_{1,1,c_2}^{(3)}$ if and only if for every unordered pair $\{u, v\} \in \binom{[N]}{2}$,
$$
d_R(u, v) \le c_1 - 1 \qquad\text{and}\qquad d_B(u, v) = (N - 2) - d_R(u, v) \le c_2 - 1, \tag{1}
$$
where $d_R(u, v)$ and $d_B(u, v)$ denote the red and blue pair codegrees of $\{u, v\}$.

**Step 1: Universal upper bound $R \le c_1 + c_2 + 1$ and boundary cases $c_1 = 1$ or $c_2 = 1$.**  
At $N = c_1 + c_2 + 1 \ge 3$, every unordered pair $\{u, v\}$ satisfies $d_R(u, v) + d_B(u, v) = N - 2 = c_1 + c_2 - 1 > (c_1 - 1) + (c_2 - 1)$, violating (1). Hence $R(K_{1,1,c_1}^{(3)}, K_{1,1,c_2}^{(3)}; 3) \le c_1 + c_2 + 1$ for all $c_1, c_2 \ge 1$.

If $c_1 = 1$, then $c_1$ is odd and $c_1 \equiv 1 \pmod 3$, so neither obstruction condition holds. Moreover, $K_{1,1,1}^{(3)}$ is a single $3$-edge; coloring all edges of $K_{c_2 + 1}^{(3)}$ blue avoids red $K_{1,1,1}^{(3)}$ and gives every pair blue codegree $(c_2 + 1) - 2 = c_2 - 1$ (vacuously for $c_2 = 1$, since $K_2^{(3)}$ has no edges). Thus $R(K_{1,1,1}^{(3)}, K_{1,1,c_2}^{(3)}; 3) = c_2 + 2 = c_1 + c_2 + 1$. By symmetry the same holds if $c_2 = 1$. Assume hereafter that $c_1, c_2 \ge 2$, so $v := c_1 + c_2 \ge 4$ and $v' := c_1 + c_2 - 1 \ge 3$.

**Step 2: Exact characterization at $N = v = c_1 + c_2$.**  
At $N = v = c_1 + c_2$, we have $N - 2 = (c_1 - 1) + (c_2 - 1)$, so (1) holds if and only if $d_R(u, v) = c_1 - 1$ for every pair $\{u, v\} \in \binom{[v]}{2}$—that is, if and only if $H_R$ is a simple $2$-$(v, 3, \lambda)$ design with $\lambda := c_1 - 1$. Since $1 \le \lambda = c_1 - 1 \le c_1 + c_2 - 3 < v - 2$, Theorem A implies that such a coloring exists if and only if both
$$
(c_1 - 1)(c_1 + c_2 - 1) \equiv 0 \pmod 2 \tag{2}
$$
and
$$
(c_1 - 1)(c_1 + c_2)(c_1 + c_2 - 1) \equiv 0 \pmod 3 \tag{3}
$$
hold (together (2) and (3) are equivalent to $\lambda v(v - 1) \equiv 0 \pmod 6$ alongside $\lambda(v - 1) \equiv 0 \pmod 2$).

- Congruence (2) fails if and only if $c_1 - 1$ and $c_1 + c_2 - 1$ are both odd, i.e., $c_1$ and $c_2$ are both even.
- Congruence (3) holds automatically when $c_1 \equiv 1 \pmod 3$. If $c_1 \equiv 0 \pmod 3$, then $(c_1 - 1)(c_1 + c_2)(c_1 + c_2 - 1) \equiv -c_2(c_2 - 1) \pmod 3$, which is nonzero mod $3$ if and only if $c_2 \equiv 2 \pmod 3$. Symmetrically, if $c_1 \equiv 2 \pmod 3$, it is nonzero mod $3$ if and only if $c_2 \equiv 0 \pmod 3$. Hence (3) fails if and only if $\{c_1 \bmod 3, c_2 \bmod 3\} = \{0, 2\}$.

Consequently:
- In every **unobstructed** case (both (2) and (3) hold), a simple $2$-$(c_1 + c_2, 3, c_1 - 1)$ design exists, proving $R(K_{1,1,c_1}^{(3)}, K_{1,1,c_2}^{(3)}; 3) \ge c_1 + c_2 + 1$, hence $= c_1 + c_2 + 1$.
- In every **obstructed** case (at least one of (2), (3) fails), no simple $2$-$(c_1 + c_2, 3, c_1 - 1)$ design exists, proving $R(K_{1,1,c_1}^{(3)}, K_{1,1,c_2}^{(3)}; 3) \le c_1 + c_2$.

**Step 3: Matching lower bound on $N = v' = c_1 + c_2 - 1$ in every obstructed case.**  
At $N = v' = c_1 + c_2 - 1 \ge 3$, condition (1) is equivalent to
$$
d_R(u, v) \in \{c_1 - 2,\, c_1 - 1\} \qquad \text{for every } \{u, v\} \in \binom{[v']}{2}. \tag{4}
$$
Notice that $0 \le c_1 - 2 < c_1 - 1 \le c_1 + c_2 - 3 = v' - 2$, so both $\lambda' = c_1 - 1$ and $\lambda' = c_1 - 2$ satisfy $0 \le \lambda' \le v' - 2$. We show that (4) is achievable in every obstructed case by analyzing two exhaustive subcases.

- **Subcase 3a: Not both $c_1 \equiv 0 \pmod 6$ and $c_2 \equiv 0 \pmod 6$.**  
  We claim that at least one of $\lambda' \in \{c_1 - 1, c_1 - 2\}$ satisfies Theorem A at $v' = c_1 + c_2 - 1$, yielding a constant-codegree simple $2$-$(v', 3, \lambda')$ design satisfying (4):
  1. *If $c_1$ and $c_2$ are both even:* then $v' = c_1 + c_2 - 1$ is odd, so $v' - 1$ is even, and $\lambda'(v' - 1) \equiv 0 \pmod 2$ holds for both $\lambda' \in \{c_1 - 1, c_1 - 2\}$. For divisibility by $3$, if $v' \equiv 0$ or $1 \pmod 3$, then $3 \mid v'(v' - 1)$ and both choices work. If $v' \equiv 2 \pmod 3$, then $3 \mid \lambda'$ holds for one of $\lambda' \in \{c_1 - 1, c_1 - 2\}$ unless $c_1 \equiv 0 \pmod 3$; in that excluded case $c_2 = v' + 1 - c_1 \equiv 0 \pmod 3$ as well, so both $c_1, c_2$ are even multiples of $3$, i.e., $c_1 \equiv c_2 \equiv 0 \pmod 6$, which belongs to Subcase 3b.
  2. *If $\{c_1 \bmod 3, c_2 \bmod 3\} = \{0, 2\}$ and $c_1, c_2$ are not both even:* then $v' = c_1 + c_2 - 1 \equiv 0 + 2 - 1 = 1 \pmod 3$, so $3 \mid v'(v' - 1)$ holds automatically for both $\lambda' \in \{c_1 - 1, c_1 - 2\}$. Since one of the two consecutive integers $c_1 - 1, c_1 - 2$ is even, choosing the even $\lambda'$ ensures $\lambda'(v' - 1) \equiv 0 \pmod 2$ regardless of the parity of $v'$.

- **Subcase 3b: $c_1 \equiv c_2 \equiv 0 \pmod 6$.**  
  Here $c_1 \ge 6$ and $c_2 \ge 6$, so $v' = c_1 + c_2 - 1 \equiv 5 \pmod 6$ (and neither $\lambda' = c_1 - 1$ nor $\lambda' = c_1 - 2$ satisfies Theorem A on $v'$). Partition the vertex set $V = U \cup \{x_0\}$ into a set $U$ of size $m := v' - 1 = c_1 + c_2 - 2$ and a single apex vertex $x_0$.
  1. Set $\lambda_U := c_1 - 2$. Then $m \equiv 4 \pmod 6$, $m \ge 10$, $\lambda_U$ is even, $3 \mid (m - 1)$, and $0 < \lambda_U = c_1 - 2 < c_1 + c_2 - 4 = m - 2$. Hence $\lambda_U(m - 1) \equiv 0 \pmod 2$ and $\lambda_U m(m - 1) \equiv 0 \pmod 6$, so by Theorem A there exists a simple $2$-$(m, 3, c_1 - 2)$ design $\mathcal{D}$ on $U$.
  2. Set $r := c_1 - 1$. Then $r$ is odd, $m$ is even, and $1 \le r \le c_1 + c_2 - 3 = m - 1$. Identifying $U$ with $\mathbb{Z}_m$, the circulant graph $G$ with symmetric step set
     $$
     S_r := \bigl\{\pm 1, \pm 2, \dots, \pm (r - 1)/2,\, m/2\bigr\} \subseteq \mathbb{Z}_m \setminus \{0\}
     $$
     is a simple $r$-regular graph on $U$ (note $|S_r| = 2 \cdot (r - 1)/2 + 1 = r$ because $(r - 1)/2 \le (m - 2)/2 < m/2$).
  3. Define the red $3$-graph on $V = U \cup \{x_0\}$ by
     $$
     H_R := \mathcal{D} \;\cup\; \bigl\{\{x_0, u, v\} : uv \in E(G)\bigr\}.
     $$
     Every triple in $H_R$ is distinct. We check the red codegree of every pair in $V$:
     - For any $\{x_0, u\}$ with $u \in U$: $d_R(x_0, u) = \deg_G(u) = c_1 - 1 \in \{c_1 - 2, c_1 - 1\}$.
     - For any $\{u, v\} \subseteq U$: $d_R(u, v) = (c_1 - 2) + \mathbf{1}_{uv \in E(G)} \in \{c_1 - 2, c_1 - 1\}$.
     Thus (4) holds for all pairs in $V$, proving $R(K_{1,1,c_1}^{(3)}, K_{1,1,c_2}^{(3)}; 3) \ge v' + 1 = c_1 + c_2$.

Combining Steps 1–3 completes the proof. $\square$

### Corollary 2 (Diagonal Formula and Resolution of Mishra–Pal Conjecture 1)

For every positive integer $c \ge 1$,
$$
R\bigl(K_{1,1,c}^{(3)}, K_{1,1,c}^{(3)}; 3\bigr) =
\begin{cases}
2c + 1 & \text{if } c \text{ is odd,} \\
2c & \text{if } c \text{ is even.}
\end{cases}
$$
In particular, Conjecture 1 of Mishra and Pal ([MP13b]: $R'(1, 1, b) \ge 2b$ for all $b \ge 3$) holds for every $b \ge 2$, and the sequence of values for $c = 1, 2, 3, 4, 5, 6$ is $3, 4, 7, 8, 11, 12$.

*Proof.* Set $c_1 = c_2 = c$ in Theorem 1. The set $\{c \bmod 3, c \bmod 3\}$ is a singleton and can never equal $\{0, 2\}$, so the obstruction holds if and only if $c$ is even. $\square$

---

## 3. Multicolor Characterization, Lu–Teirlinck Families, and the $v = 7$ Cayley Locus

Let $k \ge 2$ and $c_1, \dots, c_k \ge 1$ be positive integers, and define
$$
S := \sum_{i=1}^k (c_i - 1).
$$

### Theorem 3 (Multicolor Top-Threshold Characterization)

For all $k \ge 2$ and $c_1, \dots, c_k \ge 1$,
$$
R\bigl(K_{1,1,c_1}^{(3)}, \dots, K_{1,1,c_k}^{(3)}; 3\bigr) \le S + 3.
$$
When $S \ge 1$ (so $v := S + 2 \ge 3$), equality holds if and only if the edge set $\binom{[v]}{3}$ of $K_v^{(3)}$ partitions into $k$ pairwise edge-disjoint simple $2$-$(v, 3, c_i - 1)$ designs ($i = 1, \dots, k$). In particular, in the diagonal case $c_1 = \dots = c_k = c \ge 2$, equality $R_k(K_{1,1,c}^{(3)}; 3) = k(c - 1) + 3$ holds if and only if there exists a large set $\mathrm{LS}_{c-1}(2, 3, k(c - 1) + 2)$ of $k$ pairwise disjoint simple $2$-$(k(c - 1) + 2, 3, c - 1)$ designs.

*Proof.* For any $N \ge 3$ and any $k$-coloring $(H_1, \dots, H_k)$ of $K_N^{(3)}$ avoiding $K_{1,1,c_i}^{(3)}$ in color $i$, every pair $\{u, v\} \in \binom{[N]}{2}$ satisfies $d_i(u, v) \le c_i - 1$ for all $i = 1, \dots, k$. Summing over $i$ yields
$$
N - 2 = \sum_{i=1}^k d_i(u, v) \le \sum_{i=1}^k (c_i - 1) = S,
$$
so $N \le S + 2$, proving $R \le S + 3$ (the same argument as [AGLM14, Proposition 11] for the diagonal case). At $N = S + 2 \ge 3$, equality holds in the sum for every pair $\{u, v\}$, which forces $d_i(u, v) = c_i - 1$ for every pair $\{u, v\}$ and every color $i$—precisely the definition of a partition of $\binom{[S+2]}{3}$ into $k$ pairwise disjoint simple $2$-$(S + 2, 3, c_i - 1)$ designs. (Note: when $S = 0$, every $c_i = 1$ and $R = 3 = S + 3$ trivially.) $\square$

We recall the complete existence theorem for large sets of Steiner triple systems ($\lambda = 1$):

**Theorem B (Cayley [Cay50], Lu [Lu83a–c, Lu84a–c], Teirlinck [Tei91]).** *For an integer $v \ge 3$, the complete $3$-uniform hypergraph $K_v^{(3)}$ partitions into $v - 2$ pairwise disjoint Steiner triple systems $\mathrm{STS}(v)$ (a large set $\mathrm{LS}(2, 3, v)$) if and only if $v \equiv 1$ or $3 \pmod 6$ and $v \neq 7$.*

Grouping the $v - 2$ disjoint Steiner triple systems of $\mathrm{LS}(2, 3, v)$ into color classes immediately yields two infinite exact multicolor families generalizing [AGLM14, Theorem 10] to arbitrary $(c_1, \dots, c_k)$.

### Theorem 4 (Exact Multicolor Families via Large Sets of Steiner Triple Systems)

Let $k \ge 2$ and $c_1, \dots, c_k \ge 1$ with $S := \sum_{i=1}^k (c_i - 1) \ge 1$.

1. **Top-threshold family:** If $S + 2 \equiv 1$ or $3 \pmod 6$ and $S \neq 5$, then
   $$
   R\bigl(K_{1,1,c_1}^{(3)}, \dots, K_{1,1,c_k}^{(3)}; 3\bigr) = S + 3.
   $$
2. **Sub-threshold family:** Suppose $S + 1 \equiv 1$ or $3 \pmod 6$, and suppose at least one color $i \in \{1, \dots, k\}$ fails the BIBD divisibility conditions at $v = S + 2$, i.e., either $2 \nmid (c_i - 1)(S + 1)$ or $6 \nmid (c_i - 1)(S + 2)(S + 1)$. Then
   $$
   R\bigl(K_{1,1,c_1}^{(3)}, \dots, K_{1,1,c_k}^{(3)}; 3\bigr) = S + 2.
   $$
   *(This includes both $S \neq 6$, proved via $\mathrm{LS}(2, 3, S + 1)$, and $S = 6$, proved via a $6$-class linear partition of $K_7^{(3)}$.)*

*Proof.*
1. Set $v := S + 2$. Since $v \equiv 1$ or $3 \pmod 6$ and $v \neq 7$, Theorem B provides a partition of $\binom{[v]}{3}$ into $v - 2 = S$ pairwise disjoint Steiner triple systems $\mathcal{T}_1, \dots, \mathcal{T}_S$. Partition $\{1, \dots, S\}$ into $k$ disjoint subsets $I_1, \dots, I_k$ of sizes $|I_i| = c_i - 1$, and set $H_i := \bigcup_{j \in I_i} \mathcal{T}_j$. Each $H_i$ is a simple $2$-$(v, 3, c_i - 1)$ design, so Theorem 3 gives $R = S + 3$.
2. Because some color $i$ fails the necessary divisibility condition for a $2$-$(S + 2, 3, c_i - 1)$ design, Theorem 3 gives $R \le S + 2$. For the lower bound $R \ge S + 2$, we exhibit a $k$-coloring of $K_{S + 1}^{(3)}$ with $\Delta_2(H_i) \le c_i - 1$ for all $i$:
   - *Case $S \neq 6$:* Set $v' := S + 1 \equiv 1$ or $3 \pmod 6$, $v' \neq 7$. By Theorem B, $K_{v'}^{(3)}$ partitions into $v' - 2 = S - 1$ pairwise disjoint $\mathrm{STS}(v')$. Since $S \ge 1$, some index (say $k$) satisfies $c_k \ge 2$. Group the $S - 1$ systems into $k$ disjoint color classes of sizes $c_1 - 1, \dots, c_{k - 1} - 1, c_k - 2$. Every pair has codegree $c_i - 1$ in colors $i < k$ and $c_k - 2 \le c_k - 1$ in color $k$.
   - *Case $S = 6$:* Here $v' = 7$. The complete $3$-graph $K_7^{(3)}$ (35 triples) admits an explicit partition into six linear $3$-uniform hypergraphs $L_1, \dots, L_6$ of maximum codegree $1$ (an explicit partition of sizes $7, 7, 5, 6, 5, 5$ is verified in Section 4; [AGLM14, Proposition 22] gives another with sizes $7, 7, 6, 6, 5, 4$). Grouping $L_1, \dots, L_6$ into $k$ disjoint unions of sizes $c_1 - 1, \dots, c_k - 1$ yields $k$ color classes on $K_7^{(3)}$ with $\Delta_2(H_i) \le c_i - 1$. In particular, for $k = 3$ and $c_1 = c_2 = c_3 = 3$ ($S = 6, v = 8$), $6 \nmid 2 \cdot 8 \cdot 7 = 112$, giving the exact diagonal value $R_3(K_{1,1,3}^{(3)}; 3) = 8$. $\square$

### Theorem 5 (Complete Classification of the $v = 7$ Cayley Exceptional Locus $S = 5$)

Let $k \ge 2$ and $c_1 \ge c_2 \ge \dots \ge c_k \ge 2$ satisfy $S = \sum_{i = 1}^k (c_i - 1) = 5$ (so $v = S + 2 = 7$). The exact values of $R(K_{1,1,c_1}^{(3)}, \dots, K_{1,1,c_k}^{(3)}; 3)$ across all six integer partitions of $5$ into $k \ge 2$ positive parts $\lambda_i = c_i - 1$ are:

| Partition $(\lambda_1, \dots, \lambda_k)$ | Parameters $(c_1, \dots, c_k)$ | $K_7^{(3)}$ partition exists? | Exact $R(K_{1,1,c_1}^{(3)}, \dots, K_{1,1,c_k}^{(3)}; 3)$ |
| :--- | :--- | :---: | :---: |
| $(4, 1)$ | $(5, 2)$ | Yes (1 Fano + comp.) | $8$ |
| $(3, 2)$ | $(4, 3)$ | Yes (2 disjoint Fanos + comp.) | $8$ |
| $(3, 1, 1)$ | $(4, 2, 2)$ | Yes (2 disjoint Fanos + comp.) | $8$ |
| $(2, 2, 1)$ | $(3, 3, 2)$ | **No** (exhaustive / [Cay50]) | **$7$** |
| $(2, 1, 1, 1)$ | $(3, 2, 2, 2)$ | **No** (Cayley [Cay50]) | **$7$** |
| $(1, 1, 1, 1, 1)$ | $(2, 2, 2, 2, 2)$ | **No** (Cayley [Cay50]) | **$6$** ([AGLM14, Prop. 22]) |

*Proof.* On $7$ vertices, there are exactly $30$ Steiner triple systems $\mathrm{STS}(7)$ (Fano planes), forming a single $S_7$-orbit of size $7!/168 = 30$. Any fixed Fano plane $F_0$ is disjoint from exactly $8$ other Fano planes, and no two of those $8$ are mutually disjoint (Cayley [Cay50]; verified directly in Section 4).

1. **Cases $(4, 1)$, $(3, 2)$, $(3, 1, 1)$:** Let $F_0, F_1$ be two disjoint Fano planes on $[7]$, and let $C := \binom{[7]}{3} \setminus (F_0 \cup F_1)$ (21 triples, exact pair codegree $3$). Then $(\binom{[7]}{3} \setminus F_0,\, F_0)$, $(C,\, F_0 \cup F_1)$, and $(C,\, F_0,\, F_1)$ partition $K_7^{(3)}$ into simple $2$-$(7, 3, \lambda_i)$ designs, so Theorem 3 gives $R = 8$ in all three cases.
2. **Case $(2, 2, 1)$, i.e., $(c_1, c_2, c_3) = (3, 3, 2)$:** Suppose $K_7^{(3)}$ partitioned into $(D_1, D_2, F)$ where $F$ is an $\mathrm{STS}(7)$ and $D_1, D_2$ are simple $2$-$(7, 3, 2)$ designs. By $S_7$-transitivity on the $30$ copies of $\mathrm{STS}(7)$, we may assume $F = F_0$. An exhaustive backtracking search over all $14$-subsets of $\binom{[7]}{3} \setminus F_0$ (28 triples) establishes that no simple $2$-$(7, 3, 2)$ design is disjoint from $F_0$ (equivalently, every simple $2$-$(7, 3, 2)$ design meets every Fano plane on $[7]$; indeed, every simple $2$-$(7, 3, 2)$ design decomposes as a union of two disjoint Fano planes, so a $(2, 2, 1)$ partition would yield three mutually disjoint Fano planes, directly contradicting Cayley [Cay50]). Thus Theorem 3 yields $R(K_{1,1,3}^{(3)}, K_{1,1,3}^{(3)}, K_{1,1,2}^{(3)}; 3) \le 7$. For the lower bound on $K_6^{(3)}$, partition $\binom{[6]}{3}$ into a simple $2$-$(6, 3, 2)$ design $D_1$ (10 triples), its complement $D_2 = \binom{[6]}{3} \setminus D_1$ (10 triples, also a simple $2$-$(6, 3, 2)$ design), and the empty class $H_3 = \emptyset$ (codegree $0 \le 1$). Hence $R(K_{1,1,3}^{(3)}, K_{1,1,3}^{(3)}, K_{1,1,2}^{(3)}; 3) = 7$.
3. **Case $(2, 1, 1, 1)$, i.e., $(c_1, c_2, c_3, c_4) = (3, 2, 2, 2)$:** A $(2, 1, 1, 1)$ partition of $K_7^{(3)}$ would contain three mutually disjoint $\mathrm{STS}(7)$, contradicting Cayley [Cay50]; hence $R \le 7$. On $K_6^{(3)}$, taking the same simple $2$-$(6, 3, 2)$ design $D_1$ (10 triples) for color $1$ and partitioning its $10$-triple complement $D_2$ into three linear $3$-graphs of sizes $4, 3, 3$—explicitly,
   $$
   \begin{aligned}
   L_1 &= \{014, 023, 135, 245\}, \\
   L_2 &= \{015, 034, 123\}, \\
   L_3 &= \{025, 124, 345\}
   \end{aligned}
   $$
   (with $D_1 = \{012, 013, 024, 035, 045, 125, 134, 145, 234, 235\}$)—yields a $4$-coloring of $K_6^{(3)}$ with codegrees at most $(2, 1, 1, 1)$. Hence $R(K_{1,1,3}^{(3)}, K_{1,1,2}^{(3)}, K_{1,1,2}^{(3)}, K_{1,1,2}^{(3)}; 3) = 7$.
4. **Case $(1, 1, 1, 1, 1)$, i.e., $k = 5, c = 2$ (kite):** On $K_6^{(3)}$, a linear $3$-graph has at most $4$ triples (a Pasch configuration, of which there are $30$ forming a single $S_6$-orbit). Since $5 \cdot 4 = 20 = \binom{6}{3}$, any kite-free $5$-coloring of $K_6^{(3)}$ must partition $K_6^{(3)}$ into $5$ pairwise disjoint Pasch configurations. Exhaustive search fixing one Pasch configuration shows no such $5$-partition exists, so $R_5(K_{1,1,2}^{(3)}; 3) \le 6$. On $K_5^{(3)}$, the $5$ cyclic shifts of $\{\{0, 1, 2\}, \{1, 3, 4\}\}$ modulo $5$ partition all $10$ triples into $5$ linear $3$-graphs (the two base triples share only vertex $1$ and lie in the two distinct $\mathbb{Z}_5$-orbits of triples), recovering $R_5(K_{1,1,2}^{(3)}; 3) = 6$ ([AGLM14, Proposition 22]). $\square$

---

## 4. Exact Computational Verification

The companion script `src/verify_k11c_ramsey.py` (pure Python standard library, exact integer arithmetic only—zero floating-point operations, zero `assert` statements, zero true-division operators) independently certifies every finite algebraic, constructive, and exhaustive check in this paper (taking Dehon's theorem [Deh83] and the Lu–Teirlinck spectrum theorem [Lu83a–c, Lu84a–c, Tei91] as cited external results):

1. **Check 1 (Algebraic equivalence & mod-6 coverage):** Verifies the equivalence of Dehon's conditions with the obstruction criterion of Theorem 1 across all $10{,}000$ pairs $1 \le c_1, c_2 \le 100$ and all $36$ residue classes modulo $6$ ($21$ unobstructed direct classes, $14$ obstructed direct-$v'$ classes, and $1$ obstructed cone class $(0, 0) \bmod 6$).
2. **Check 2 (Circulants & explicit $(6, 6)$ cone witness on $K_{11}^{(3)}$):** Verifies the explicit odd-regular circulant graph construction across all $m \equiv 4 \pmod 6$ ($10 \le m \le 70$) and all odd $1 \le r \le m - 1$ ($220$ graphs), and constructs the explicit $1$-vertex cone witness on $K_{11}^{(3)}$ for $(c_1, c_2) = (6, 6)$ from the $6$ cyclic base blocks $\{012, 013, 015, 025, 026, 036\} \pmod{10}$ (forming a simple $2$-$(10, 3, 4)$ design of $60$ triples) plus the $5$-regular circulant graph on $\mathbb{Z}_{10}$ ($25$ cone triples), checking that every one of the $55$ pairs has red and blue codegrees in $\{4, 5\}$.
3. **Check 3 (Small $2$-color table $1 \le c_1 \le c_2 \le 5$):** Constructively generates and verifies valid lower-bound colorings on $R - 1$ vertices and upper-bound obstructions on $R$ vertices for all $15$ pairs $1 \le c_1 \le c_2 \le 5$, confirming the diagonal sequence $3, 4, 7, 8, 11$.
4. **Check 4 (Exhaustive $v = 7$ Cayley locus):** Directly enumerates all $30$ copies of $\mathrm{STS}(7)$, verifies $S_7$-transitivity, confirms max disjoint clique size $2$ (Cayley), proves exhaustively that no $(2, 2, 1)$ partition of $K_7^{(3)}$ exists, enumerates all $30$ Pasch configurations on $K_6^{(3)}$ (verifying no $5$-edge linear $3$-graph and $S_6$-transitivity) and proves no $5$-Pasch partition exists, and verifies all six lower-bound witnesses of Theorem 5.
5. **Check 5 ($S = 6$ and $\mathrm{LS}(2, 3, 9)$ multicolor witnesses):** Verifies the explicit $6$-class linear partition of $K_7^{(3)}$ (proving $R_3(K_{1,1,3}^{(3)}; 3) = 8$ and $R(K_{1,1,4}^{(3)}, K_{1,1,3}^{(3)}, K_{1,1,2}^{(3)}; 3) = 8$), constructs and verifies an explicit $\mathbb{Z}_7$-cyclic large set $\mathrm{LS}(2, 3, 9)$ of $7$ disjoint $\mathrm{STS}(9)$ partitioning all $84$ triples of $K_9^{(3)}$ (demonstrating $R(K_{1,1,4}^{(3)}, K_{1,1,3}^{(3)}, K_{1,1,3}^{(3)}; 3) = 10$ and $R(K_{1,1,4}^{(3)}, K_{1,1,4}^{(3)}, K_{1,1,3}^{(3)}; 3) = 10$), and counts/checks the diagonal Lu–Teirlinck multicolor families across $2 \le k, c \le 12$ ($11$ exact $S + 3$ hits and $41$ exact $S + 2$ hits).

---

## References

- **[AGLM14]** M. Axenovich, A. Gyárfás, H. Liu, and D. Mubayi, *Multicolor Ramsey numbers for triple systems*, Discrete Mathematics **322** (2014), 69–77. DOI: `10.1016/j.disc.2014.01.004`.
- **[Cay50]** A. Cayley, *On the triadic arrangements of seven and fifteen things*, The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science (3) **37** (1850), 50–53. DOI: `10.1080/14786445008646550`.
- **[CW26]** X. Cao and C. Wang, *Ramsey numbers of fixed-length cycles, paths and stars in set-colored triple systems*, arXiv:2611.31290 (November 2026).
- **[Deh83]** M. Dehon, *On the existence of $2$-designs $S_\lambda(2, 3, v)$ without repeated blocks*, Discrete Mathematics **43** (1983), 155–171. DOI: `10.1016/0012-365X(83)90153-X`.
- **[Lu83a]** J. X. Lu, *On large sets of disjoint Steiner triple systems I*, Journal of Combinatorial Theory, Series A **34** (1983), 140–146. DOI: `10.1016/0097-3165(83)90052-3`.
- **[Lu83b]** J. X. Lu, *On large sets of disjoint Steiner triple systems II*, Journal of Combinatorial Theory, Series A **34** (1983), 147–155. DOI: `10.1016/0097-3165(83)90053-5`.
- **[Lu83c]** J. X. Lu, *On large sets of disjoint Steiner triple systems III*, Journal of Combinatorial Theory, Series A **34** (1983), 156–182. DOI: `10.1016/0097-3165(83)90054-7`.
- **[Lu84a]** J. X. Lu, *On large sets of disjoint Steiner triple systems, IV*, Journal of Combinatorial Theory, Series A **37** (1984), 136–163. DOI: `10.1016/0097-3165(84)90066-9`.
- **[Lu84b]** J. X. Lu, *On large sets of disjoint Steiner triple systems, V*, Journal of Combinatorial Theory, Series A **37** (1984), 164–188. DOI: `10.1016/0097-3165(84)90067-0`.
- **[Lu84c]** J. X. Lu, *On large sets of disjoint Steiner triple systems, VI*, Journal of Combinatorial Theory, Series A **37** (1984), 189–192. DOI: `10.1016/0097-3165(84)90068-2`.
- **[MP13a]** T. K. Mishra and S. P. Pal, *Lower bounds for Ramsey numbers for complete bipartite and $3$-uniform tripartite subgraphs*, WALCOM 2013, Lecture Notes in Computer Science **7748** (2013), 257–264. DOI: `10.1007/978-3-642-36065-7_24`.
- **[MP13b]** T. K. Mishra and S. P. Pal, *Lower bounds for Ramsey numbers for complete bipartite and $3$-uniform tripartite subgraphs*, Journal of Graph Algorithms and Applications **17**(6) (2013), 671–688. DOI: `10.7155/jgaa.00311`.
- **[Rad26]** S. P. Radziszowski, *Small Ramsey Numbers*, The Electronic Journal of Combinatorics, Dynamic Survey DS1, revision #18 (April 24, 2026). DOI: `10.37236/21`.
- **[Tei91]** L. Teirlinck, *A completion of Lu's determination of the spectrum for large sets of disjoint Steiner triple systems*, Journal of Combinatorial Theory, Series A **57** (1991), 302–305. DOI: `10.1016/0097-3165(91)90053-J`.
