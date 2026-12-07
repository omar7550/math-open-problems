# Off-Diagonal Ramsey Numbers of Loose Cycles in Uniform Hypergraphs Across All Uniformities

**Author:** Omar  
**Date:** December 2026

## Abstract

A $k$-uniform *loose cycle* $C_n^k$ of length $n \ge 3$ is the $k$-uniform hypergraph on $(k - 1)n$ vertices consisting of $n$ edges arranged cyclically so that consecutive edges intersect in a single vertex and non-consecutive edges are disjoint. Building on the asymptotic theorems of Haxell et al. (2006) and Gyárfás, Sárközy, and Szemerédi (2008) and exact evaluations for $k = 3$, Omidi and Shahsiah conjectured that for every uniformity $k \ge 3$ and all integers $n \ge m \ge 3$,
$$R(C_n^k, C_m^k) = (k - 1)n + \left\lfloor \frac{m - 1}{2} \right\rfloor.$$
Prior work settled all $(n, m)$ for $k = 3$ (Maherani–Omidi–Raeisi–Shahsiah 2013; Omidi–Shahsiah 2014), off-diagonal and odd diagonal cases for $k = 4$ (Omidi–Shahsiah 2017), the range $n \ge \lfloor 3m/2 \rfloor$ for $k = 5$ (Shahsiah 2022, Theorem 3.4), the diagonal $n = m$ for $k \ge 8$ (Omidi–Shahsiah 2017, with extension to $k = 7$ noted there), and $m = 3$ for all $k \ge 3$ (Omidi–Shahsiah 2017). For every uniformity $k \ge 6$, all off-diagonal values with $n > m \ge 4$ have remained open.

We prove the conjecture in the off-diagonal regime across **all uniformities $k \ge 4$** without using the Hypergraph Regularity Lemma:

1. **Loose quadrangles ($m = 4$, all $k \ge 4$):** For every $k \ge 4$ and every $n \ge 4(k - 1)\bigl(\binom{k}{2} + 1\bigr) + 5$,
   $$R(C_n^k, C_4^k) = (k - 1)n + 1.$$
2. **Even cycles ($4 \mid m$ or $m \ge 2k$, all $k \ge 4$):** For every $k \ge 4$, every even $m = 2t \ge 4$ such that either $4 \mid m$ or $m \ge 2k$, and every $n \ge n_0(k, m)$,
   $$R(C_n^k, C_m^k) = (k - 1)n + \frac{m}{2} - 1.$$
3. **Odd cycles ($m \ge 2\lceil (k - 1)/2 \rceil + 3$, all $k \ge 5$):** For every $k \ge 5$, every odd $m = 2t + 1 \ge 2\lceil (k - 1)/2 \rceil + 3$, and every $n \ge n_0(k, m)$,
   $$R(C_n^k, C_m^k) = (k - 1)n + \frac{m - 1}{2}.$$

In particular, for every uniformity $k \ge 5$ and **every integer $m \ge 2k$** (both even and odd), as well as every $m \equiv 0 \pmod 4$ ($k \ge 4$), the conjecture holds with an explicit threshold $n_0(k, m)$, and by Omidi–Shahsiah's path–cycle reduction the corresponding loose path Ramsey numbers satisfy $R(P_n^k, P_m^k) = R(P_n^k, C_m^k) = (k - 1)n + \lfloor (m + 1)/2 \rfloor$ for all $k \ge 5$, $m \ge 2k$, and $n \ge \max(n_0(k, m), n_0(k, m + 1))$.

Our proof introduces three self-contained ingredients: (i) an elementary linear loose-cycle Ramsey upper bound $R(C_t^k, C_m^k) \le 4(k - 1)(t + m - 3) + k - 2$ for all $k \ge 4$ and $t \ge m \ge 4$; (ii) a universal $k$-uniform $\varpi_S$-configuration lemma on $(k - 2)$-edge blocks of a maximal monochromatic loose cycle based on the identity $(k - 2)^2 = (k - 3)(k - 1) + 1$; and (iii) cycle and endpoint-constrained path lemmas in the auxiliary pair-endpoint graphs $G(U, V)$ (including the sharp hypothesis $t \ge q + 1$ for the endpoint-constrained path lemma). All constructive decompositions, auxiliary graph constructions, and threshold inequalities are checked by a standalone zero-floating-point Python verification script.

---

## 1. Introduction

For $k$-uniform hypergraphs $G$ and $H$, the two-color Ramsey number $R(G, H)$ is the least positive integer $N$ such that every red–blue coloring of the edges of the complete $k$-uniform hypergraph $K_N^k$ contains either a red copy of $G$ or a blue copy of $H$. A $k$-uniform *loose path* $P_n^k$ of length $n \ge 1$ has vertex set $\{v_1, v_2, \dots, v_{(k - 1)n + 1}\}$ and edge set
$$e_i = \{v_{(i - 1)(k - 1) + 1},\, v_{(i - 1)(k - 1) + 2},\, \dots,\, v_{i(k - 1) + 1}\}, \qquad 1 \le i \le n.$$
A $k$-uniform *loose cycle* $C_n^k$ of length $n \ge 3$ has vertex set $\{v_1, v_2, \dots, v_{(k - 1)n}\}$ and the same edge formula with vertex indices taken modulo $(k - 1)n$. For each edge $e_i$, its *first vertex* $v_{(i - 1)(k - 1) + 1}$ and *last vertex* $v_{i(k - 1) + 1}$ (the *junction vertices* shared with adjacent edges) are denoted $f(e_i)$ and $l(e_i)$; the remaining $k - 2$ vertices of $e_i$ are its *internal vertices* (each of degree $1$ in $C_n^k$ or $P_n^k$).

Haxell et al. [HŁP+06] determined the asymptotic diagonal Ramsey number $R(C_n^3, C_n^3) \sim \frac{5}{2} n$, and Gyárfás, Sárközy, and Szemerédi [GSS08] generalized this to $R(C_n^k, C_n^k) \sim \frac{2k - 1}{2} n$ for all $k \ge 3$, both using the Hypergraph Regularity Lemma. Gyárfás and Raeisi [GR12] obtained exact formulas for loose triangles and quadrangles: $R(C_3^k, C_3^k) = 3k - 2$ and $R(C_4^k, C_4^k) = 4k - 3$ for all $k \ge 3$. Following the complete resolution of the $3$-uniform case [MORS13, OS14], Omidi and Shahsiah posed the following general conjecture.

> **Conjecture 1.1 (Omidi–Shahsiah [OS17a]; Radziszowski [Rad26, §7.2.1(e)]).** For every uniformity $k \ge 3$ and all integers $n \ge m \ge 3$,
> $$R(C_n^k, C_m^k) = (k - 1)n + \left\lfloor \frac{m - 1}{2} \right\rfloor.$$

In [OS17a], Omidi and Shahsiah also proved that Conjecture 1.1 implies the companion path formulas:

> **Theorem 1.2 (Omidi–Shahsiah [OS17a, Theorem 2.1]; quoted as Theorem 1.2 in [OS17c]).** Let $k \ge 3$ and $n \ge m \ge 2$ be integers such that $R(C_n^k, C_m^k) = (k - 1)n + \lfloor (m - 1)/2 \rfloor$. Then
> $$R(P_n^k, C_m^k) = (k - 1)n + \left\lfloor \frac{m + 1}{2} \right\rfloor \qquad\text{and}\qquad R(P_n^k, P_{m - 1}^k) = (k - 1)n + \left\lfloor \frac{m}{2} \right\rfloor.$$

Previously known cases of Conjecture 1.1 are:
- $k = 3$: all $n \ge m \ge 3$ [MORS13, OS14];
- $k = 4$: all $n > m \ge 3$ and odd $n = m$ (with even $n = m$ pinned to within $1$) [OS17c];
- $k = 5$: all $n \ge \lfloor 3m/2 \rfloor$ [Sha22, Theorem 3.4];
- $m = 3$: all $k \ge 3$ and $n \ge 3$ [OS17a];
- $n = m$: all $k \ge 8$ and $n \ge 2$ [OS17b] (with extension to $k = 7$ noted in [OS17b, OS17c, Sha22]);
- $n = m \in \{3, 4\}$: all $k \ge 3$ [GR12].

In particular, for every uniformity $k \ge 6$, no off-diagonal value $R(C_n^k, C_m^k)$ with $n > m \ge 4$ had previously been determined. In this paper we prove Conjecture 1.1 in the off-diagonal regime for all uniformities $k \ge 4$ across every $m \equiv 0 \pmod 4$ (with an explicit $O(k^3)$ threshold for $m = 4$), every even $m \ge 2k$, and (for $k \ge 5$) every odd $m \ge 2\lceil (k - 1)/2 \rceil + 3$.

---

## 2. Structural Lemmas

### Lemma 2.1 (Lower Bound [GR12])

For all integers $k \ge 3$ and $n \ge m \ge 3$,
$$R(C_n^k, C_m^k) \ge (k - 1)n + \left\lfloor \frac{m - 1}{2} \right\rfloor.$$

**Proof.** Partition a set $V$ of $(k - 1)n + \lfloor (m - 1)/2 \rfloor - 1$ vertices into $V = A \sqcup B$ with $|A| = (k - 1)n - 1$ and $|B| = \lfloor (m - 1)/2 \rfloor$. Color a $k$-subset $e \subseteq V$ red if $e \subseteq A$ and blue if $e \cap B \neq \emptyset$. Since $|V(C_n^k)| = (k - 1)n > |A|$, there is no red copy of $C_n^k$. In any blue copy $C$ of $C_m^k$, every edge of $C$ meets $B$ in at least one vertex while every vertex of $C$ has degree at most $2$ in $C$, giving
$$m \le \sum_{v \in B} d_C(v) \le 2|B| = 2\left\lfloor \frac{m - 1}{2} \right\rfloor \le m - 1,$$
a contradiction. Thus no blue copy of $C_m^k$ exists. $\square$

---

### Lemma 2.2 (Elementary Linear Loose-Path and Loose-Cycle Ramsey Bounds)

1. *(Loose paths.)* For all integers $k \ge 3$ and $a, b \ge 1$,
   $$R(P_a^k, P_b^k) \le (k - 1)(a + b) + k - 2.$$
2. *(Cycle closing from a long monochromatic loose path.)* Let $k \ge 4$ and $u, v \ge 4$ be integers, and let $H = K_N^k$ be $2$-colored red and blue. Suppose $H$ contains a red loose path $P = e_1 e_2 \dots e_L$ of length $L \ge 2v + 2u - 6$ and $N \ge (k - 1)L + 1 + v(k - 3)$. If $H$ contains no red $C_u^k$, then $H$ contains a blue $C_v^k$.
3. *(Loose cycles.)* For all integers $k \ge 4$ and $t \ge m \ge 4$,
   $$R(C_t^k, C_m^k) \le 4(k - 1)(t + m - 3) + k - 2.$$

**Proof.**

1. Let $H = K_N^k$ with $N = (k - 1)(a + b) + k - 2$ be $2$-colored red and blue. Since $k \ge 3$ and $a, b \ge 1$, we have $N \ge 3k - 4 \ge k$. We maintain a pair $(P, Q)$ consisting of a red loose path $P$ of length $p = |E(P)| \ge 0$ with distinguished endpoints $x$ and $z$ (meaning $P = \{z\}$ with $x = z$ if $p = 0$; $P = (e_1)$ with distinct $x, z \in e_1$ if $p = 1$; and $P = e_1 \dots e_p$ with $x \in e_1 \setminus e_2$ and $z \in e_p \setminus e_{p - 1}$ if $p \ge 2$) and a blue loose path $Q$ of length $q = |E(Q)| \ge 0$ with distinguished endpoints $z$ and $y$ (analogously: $Q = \{z\}$ with $y = z$ if $q = 0$; $Q = (f_1)$ with distinct $z, y \in f_1$ if $q = 1$; and $Q = f_1 \dots f_q$ with $z \in f_1 \setminus f_2$ and $y \in f_q \setminus f_{q - 1}$ if $q \ge 2$), satisfying $V(P) \cap V(Q) = \{z\}$ and $p + q \ge 1$. Note that $p + q \ge 1$ guarantees $x \neq y$, and the set of unused vertices $U := V(H) \setminus (V(P) \cup V(Q))$ satisfies $|U| = N - (k - 1)(p + q) - 1$.

   Initialize by selecting an arbitrary $k$-edge $e \in E(H)$ and two distinct vertices $z, w_0 \in e$: if $e$ is red, set $P := (e)$ with $(x, z) = (w_0, z)$ and $Q := \{z\}$ ($y = z$, $(p, q) = (1, 0)$); if $e$ is blue, set $Q := (e)$ with $(z, y) = (z, w_0)$ and $P := \{z\}$ ($x = z$, $(p, q) = (0, 1)$).

   As long as $p < a$, $q < b$, and $|U| \ge 3k - 5$, pick a vertex $w \in U$ together with three pairwise disjoint $(k - 2)$-subsets $S_1, S_2, S_3 \subseteq U \setminus \{w\}$ (using $1 + 3(k - 2) = 3k - 5$ vertices of $U$), and form the three $k$-edges
   $$h_1 := \{x, w\} \cup S_1, \qquad h_2 := \{y, w\} \cup S_2, \qquad g := \{x, y\} \cup S_3.$$
   Since $x, y, w$ are pairwise distinct and disjoint from $S_1 \sqcup S_2 \sqcup S_3$, each of $h_1, h_2, g$ has size $k$, with $h_1 \cap (V(P) \cup V(Q)) = \{x\}$, $h_2 \cap (V(P) \cup V(Q)) = \{y\}$, $g \cap (V(P) \cup V(Q)) = \{x, y\}$, $h_1 \cap h_2 = \{w\}$, $h_1 \cap g = \{x\}$, and $h_2 \cap g = \{y\}$. Update $(P, Q)$ as follows:
   - *Case (a): $h_1$ is red.* Prepend $h_1$ to $P$ at $x$ (setting $P' := (h_1)$ with $x' = w, z' = z$ if $p = 0$, or $P' := (h_1, e_1, \dots, e_p)$ with $x' = w, z' = z$ if $p \ge 1$) and keep $Q' := Q$. Then $(p', q') = (p + 1, q)$ and $V(P') \cap V(Q') = \{z\}$.
   - *Case (b): $h_1$ is blue and $h_2$ is blue.* Symmetrically append $h_2$ to $Q$ at $y$ (with new endpoint $y' = w$) and keep $P' := P$. Then $(p', q') = (p, q + 1)$ and $V(P') \cap V(Q') = \{z\}$.
   - *Case (c): $h_1$ is blue, $h_2$ is red, and $q = 0$.* Here $y = z$ and $p \ge 1$, so the red edge $h_2$ meets $V(P)$ solely at $z$. Append $h_2$ to $P$ at $z$ to form $P' := (e_1, \dots, e_p, h_2)$ with endpoints $(x', z') = (x, w)$, and set $Q' := \{w\}$ ($y' = w$). Then $(p', q') = (p + 1, 0)$ and $V(P') \cap V(Q') = \{w\}$.
   - *Case (d): $h_1$ is blue, $h_2$ is red, and $p = 0$.* Symmetrically $x = z$ and $q \ge 1$; prepend the blue edge $h_1$ to $Q$ at $z$ to form $Q' := (h_1, f_1, \dots, f_q)$ with endpoints $(z', y') = (w, y)$, and set $P' := \{w\}$ ($x' = w$). Then $(p', q') = (0, q + 1)$ and $V(P') \cap V(Q') = \{w\}$.
   - *Case (e): $h_1$ is blue, $h_2$ is red, $p \ge 1$, $q \ge 1$, and $g$ is red.* Set $P' := (h_2, g, e_1, \dots, e_p)$ with endpoints $(x', z') = (w, z)$, and drop the last edge $f_q$ of $Q$: if $q = 1$, set $Q' := \{z\}$ ($y' = z$); if $q \ge 2$, set $Q' := (f_1, \dots, f_{q - 1})$ with $y'$ equal to the unique junction vertex of $f_{q - 1} \cap f_q$ (noting $y' \neq z$ if $q = 2$, and $y' \in f_{q - 1} \setminus f_{q - 2}$ if $q \ge 3$). Because $y \notin V(Q')$ and $y \notin V(P)$, $P'$ is a valid red loose path of length $p + 2$, $Q'$ is a valid blue loose path of length $q - 1$, $V(P') \cap V(Q') = \{z\}$, and $(p', q') = (p + 2, q - 1)$ (returning the $k - 2$ internal vertices of $f_q$ to $U$).
   - *Case (f): $h_1$ is blue, $h_2$ is red, $p \ge 1$, $q \ge 1$, and $g$ is blue.* Symmetrically set $Q' := (f_1, \dots, f_q, g, h_1)$ with endpoints $(z', y') = (z, w)$, and drop the first edge $e_1$ of $P$ (setting $P' := \{z\}$ if $p = 1$, or $P' := (e_2, \dots, e_p)$ with $x' \in e_1 \cap e_2$ if $p \ge 2$). Then $(p', q') = (p - 1, q + 2)$ and $V(P') \cap V(Q') = \{z\}$.

   Every iteration preserves all invariants and increases $p + q$ by exactly $1$, so the procedure terminates. If it stopped with $p \ge a$ or $q \ge b$, then taking the first $a$ edges of $P$ (or the first $b$ edges of $Q$) yields a red $P_a^k$ (or a blue $P_b^k$). Otherwise it must stop with $p \le a - 1$, $q \le b - 1$, and $|U| \le 3k - 6$, which gives
   $$N = (k - 1)(p + q) + 1 + |U| \le (k - 1)(a + b - 2) + 1 + (3k - 6) = (k - 1)(a + b) + k - 3,$$
   contradicting $N = (k - 1)(a + b) + k - 2$.

2. Set $q := \lceil v / (u - 2) \rceil \ge 1$ (well-defined since $u \ge 4 \implies u - 2 \ge 2$). By definition of ceiling, $(q - 1)(u - 2) \le v - 1$, so
   $$q(2u - 4) = 2(q - 1)(u - 2) + (2u - 4) \le 2(v - 1) + 2u - 4 = 2v + 2u - 6 \le L.$$
   Partition the first $q(2u - 4)$ edges of $P$ into $q$ consecutive disjoint blocks of $2u - 4$ edges. In block $b \in \{0, \dots, q - 1\}$ with consecutive edges $f_1, f_2, \dots, f_{2u - 4}$ (where $f_i = e_{b(2u - 4) + i}$), pair $f_r$ with $f_{r + u - 2}$ for each $r = 1, 2, \dots, u - 2$. Since $1 \le r \le u - 2$ and $u - 1 \le r + u - 2 \le 2u - 4$, all $2(u - 2)$ paired edges in block $b$ are distinct, and different blocks use disjoint edge indices. Across the $q$ blocks we obtain $q(u - 2) \ge v$ disjoint edge-pairs; select the first $v$ pairs $(g_1, g'_1), \dots, (g_v, g'_v)$. For each $j \in \{1, \dots, v\}$, $g_j$ and $g'_j$ are the first and last edges of a $(u - 1)$-edge red subpath $P^{(j)} \subseteq P$ ($u - 1 \ge 3$). Choose an internal vertex $a_j$ of $g_j$ (neither $f(g_j)$ nor $l(g_j)$) and an internal vertex $b_j$ of $g'_j$ (neither $f(g'_j)$ nor $l(g'_j)$); since $k - 2 \ge 2$, every edge of $P$ has internal vertices, and because all $2v$ edges $g_1, g'_1, \dots, g_v, g'_v$ are distinct, all $2v$ vertices $a_1, b_1, \dots, a_v, b_v$ are pairwise distinct.

   Now $|V(H) \setminus V(P)| = N - ((k - 1)L + 1) \ge v(k - 3)$. Choose $v$ distinct vertices $w_1, \dots, w_v \in V(H) \setminus V(P)$ together with $v$ pairwise disjoint $(k - 4)$-subsets $U_1, \dots, U_v \subseteq (V(H) \setminus V(P)) \setminus \{w_1, \dots, w_v\}$ (using $v + v(k - 4) = v(k - 3)$ vertices in total). For each $j = 1, \dots, v$ (with $w_{v + 1} := w_1$), define the $k$-edge
   $$h_j := \{a_j, b_j, w_j, w_{j + 1}\} \cup U_j.$$
   Then $h_j$ intersects $V(P)$ only at $\{a_j, b_j\}$, so $h_j$ meets the $(u - 1)$-edge red subpath $P^{(j)}$ only at the internal vertex $a_j$ of its first edge $g_j$ and the internal vertex $b_j$ of its last edge $g'_j$ (and misses all intermediate edges of $P^{(j)}$). If $h_j$ were red, $P^{(j)} \cup \{h_j\}$ would be a red $C_u^k$, contradicting our assumption. Hence every $h_j$ is blue, and because $v \ge 4 \ge 3$, the edges $h_1, h_2, \dots, h_v$ form a blue copy of $C_v^k$.

3. Set $L := 2t + 2m - 6$ and $N := 2(k - 1)L + k - 2 = 4(k - 1)(t + m - 3) + k - 2$. By part (1) with $a = b = L$, any $2$-coloring of $K_N^k$ contains either a red $P_L^k$ or a blue $P_L^k$. Since $t \ge m \ge 4$ and $k \ge 4$,
   $$N - \bigl((k - 1)L + 1\bigr) = (k - 1)(2t + 2m - 6) + k - 3 \ge (k - 1)(2t + 2) + k - 3 > t(k - 3) \ge m(k - 3).$$
   If $K_N^k$ contains a red $P_L^k$, part (2) with $(u, v) = (t, m)$ yields a red $C_t^k$ or a blue $C_m^k$. If $K_N^k$ contains a blue $P_L^k$, part (2) with colors swapped and $(u, v) = (m, t)$ yields a blue $C_m^k$ or a red $C_t^k$. $\square$

---

### Lemma 2.3 (Universal $k$-Uniform $\varpi_S$-Configuration Lemma)

Let $k \ge 4$ be an integer, let $H = K_N^k$ be $2$-colored red and blue, let $C$ be a red loose cycle (or red loose path) in $H$, and let $W \subseteq V(H) \setminus V(C)$ satisfy $|W| \ge k$. Suppose $C$ is *block-maximal* with respect to $W$: no block $B_0 = e_1 e_2 \dots e_{k - 2}$ of $k - 2$ consecutive edges of $C$ can be replaced by a $(k - 1)$-edge red loose path with the same first vertex $u := f(e_1)$ and last vertex $v := l(e_{k - 2})$ whose vertex set is $V(B_0) \cup X$ for some $(k - 1)$-subset $X \subseteq W$.

Then for every block $B_0 = e_1 e_2 \dots e_{k - 2}$ of $k - 2$ consecutive edges of $C$, there exist two $(k - 1)$-subsets $A^*, B^* \subseteq V(B_0)$ and two subsets $W_1, W_2 \subseteq W$ such that:
1. $|A^* \cap B^*| = 1$;
2. $|(A^* \cup B^*) \cap (e_{k - 2} \setminus e_{k - 3})| \le 2 < k - 1$ (so at least $k - 3 \ge 1$ vertices of $e_{k - 2} \setminus e_{k - 3}$ lie outside $A^* \cup B^*$);
3. $|W_1| = |W| - (k - 2)$ and $|W_2| = |W| - (k - 1)$;
4. for every pair of distinct vertices $x \in W_1$ and $y \in W_2$, the two edges $A^* \cup \{x\}$ and $B^* \cup \{y\}$ are both blue and form a blue loose path $P_2^k$ joining $x$ and $y$ inside $V(B_0) \cup \{x, y\}$.

*(Remark: This generalizes Lemma 2.3 of [OS17c] ($k = 4$) and Lemma 2.2 of [Sha22] ($k = 5$) to every uniformity $k \ge 4$ via a single uniform construction.)*

**Proof.** Write $V(B_0) = \{v_0, v_1, \dots, v_{(k - 2)(k - 1)}\}$ in path order, so that $e_r = \{v_{r(k - 1)}, \dots, v_{(r + 1)(k - 1)}\}$ for $0 \le r \le k - 3$, $u = v_0$, and $v = v_{(k - 2)(k - 1)}$. Let
$$L := e_{k - 2} \setminus e_{k - 3} = \{v_{(k - 3)(k - 1) + 1},\, \dots,\, v_{(k - 2)(k - 1)}\}$$
(well-defined since $k \ge 4 \implies k - 2 \ge 2$). Note that $|V(B_0)| = (k - 2)(k - 1) + 1 = k^2 - 3k + 3$, $|L| = k - 1$ with $v \in L$, and $|V(B_0) \setminus L| = (k - 3)(k - 1) + 1 = (k - 2)^2$.

**Step 1 (First decomposition $A_0, \dots, A_{k - 2}$ and $W_1$).** Write $L = \{\lambda_0, \lambda_1, \dots, \lambda_{k - 2}\}$ with $\lambda_{k - 2} = v$. Since $|V(B_0) \setminus L| = (k - 2)^2 = (k - 1)(k - 3) + 1$, partition $V(B_0) \setminus L$ in path order into a $(k - 1)$-edge $(k - 2)$-uniform loose path $D_0, D_1, \dots, D_{k - 2}$ starting at $u = v_0$:
$$D_r := \{v_{r(k - 3)},\, v_{r(k - 3) + 1},\, \dots,\, v_{(r + 1)(k - 3)}\}, \qquad 0 \le r \le k - 2.$$
Then $|D_r| = k - 2$, $|D_r \cap D_{r + 1}| = 1$, and non-consecutive $D_r$ are disjoint. Define
$$A_r := D_r \cup \{\lambda_r\}, \qquad 0 \le r \le k - 2.$$
Then $A_0, \dots, A_{k - 2}$ is a $(k - 1)$-edge $(k - 1)$-uniform loose path on $V(B_0)$ from $u \in A_0$ to $v \in A_{k - 2}$ with $|A_r \cap L| = 1$ for every $r$.

Since $|W| \ge k > k - 1$, choose an ordered $(k - 1)$-tuple $X = (x_0, \dots, x_{k - 2})$ of distinct vertices of $W$ minimizing the number of blue edges in $\mathcal{E}_X := \{A_0 \cup \{x_0\}, \dots, A_{k - 2} \cup \{x_{k - 2}\}\}$. Because $\mathcal{E}_X$ is a $(k - 1)$-edge $k$-uniform loose path on $V(B_0) \cup \{x_0, \dots, x_{k - 2}\}$ from $u$ to $v$, block-maximality of $C$ with respect to $W$ implies that at least one edge $A_j \cup \{x_j\} \in \mathcal{E}_X$ is blue. Set $A^* := A_j$ and
$$W_1 := (W \setminus \{x_0, \dots, x_{k - 2}\}) \cup \{x_j\}.$$
Clearly $|W_1| = |W| - (k - 2)$. For every $x \in W_1$, replacing $x_j$ by $x$ in $X$ leaves all other edges of $\mathcal{E}_X$ unchanged; by minimality of the number of blue edges in $\mathcal{E}_X$, the edge $A^* \cup \{x\}$ must be blue.

**Step 2 (Second decomposition $B_0', \dots, B_{k - 2}'$ and $W_2$).** Set $U := V(B_0) \setminus A^*$. Because $|A^*| = k - 1$ and $|A^* \cap L| = 1$, we have the exact identity
$$|U| = \bigl((k - 2)(k - 1) + 1\bigr) - (k - 1) = (k - 3)(k - 1) + 1 = (k - 2)^2,$$
with $|U \cap L| = k - 2$ and $|U \setminus L| = (k - 2)^2 - (k - 2) = (k - 2)(k - 3)$. Order the $k - 1$ elements of $A^*$ as $a_0, a_1, \dots, a_{k - 2}$ so that $a_0 = u$ if $u \in A^*$ and $a_{k - 2} = v$ if $v \in A^*$ (note $u \neq v$ since $k \ge 4$).

We now construct a $(k - 1)$-edge $(k - 2)$-uniform loose path $C_0, C_1, \dots, C_{k - 2}$ covering $U$ such that: (a) $u \in C_0$ if $u \in U$; (b) $v \in C_{k - 2}$ if $v \in U$; and (c) $|C_r \cap (U \cap L)| \le 1$ for every $0 \le r \le k - 2$.
- *Case $k = 4$:* Here $|U \cap L| = 2$ and $|U \setminus L| = 2$. Let $U \cap L = \{\ell_1, \ell_2\}$ with $\ell_2 = v$ if $v \in U \cap L$, and let $U \setminus L = \{p_0, p_1\}$ with $p_0 = u$ if $u \in U \setminus L$ (note $u \notin L$). Set $C_0 := \{p_0, \ell_1\}$, $C_1 := \{\ell_1, p_1\}$, $C_2 := \{p_1, \ell_2\}$. Then $C_0, C_1, C_2$ is a $3$-edge $2$-uniform loose path covering $U$ satisfying (a)–(c).
- *Case $k \ge 5$:* Here $|U \setminus L| = (k - 2)(k - 3) \ge 2(k - 2)$, so $(U \setminus L) \setminus \{u\}$ has at least $(k - 2)(k - 3) - 1 \ge k - 2$ vertices. Choose $k - 2$ distinct junction vertices $w_0, w_1, \dots, w_{k - 3} \in (U \setminus L) \setminus \{u\}$. Order $U \cap L = \{\ell_1, \dots, \ell_{k - 2}\}$ with $\ell_{k - 2} = v$ if $v \in U \cap L$. Assign $\ell_r$ as a non-junction vertex of $C_r$ for each $1 \le r \le k - 2$ (and assign none of $U \cap L$ to $C_0$). Each $C_r$ requires $(k - 2)$ vertices in total: $C_0$ needs $k - 3 \ge 2$ non-junction vertices (place $u$ in $C_0$ if $u \in U \setminus L$), each middle edge $C_r$ ($1 \le r \le k - 3$) has $2$ junctions ($w_{r - 1}, w_r$) plus $\ell_r$ and needs $k - 5 \ge 0$ remaining vertices of $U \setminus L$, and $C_{k - 2}$ has $1$ junction ($w_{k - 3}$) plus $\ell_{k - 2}$ and needs $k - 4 \ge 1$ remaining vertices of $U \setminus L$. Filling these remaining non-junction slots bijectively with the remaining $(k - 2)(k - 3) - (k - 2) = (k - 2)(k - 4)$ vertices of $U \setminus L$ (exact count: $(k - 3) + (k - 3)(k - 5) + (k - 4) = (k - 2)(k - 4)$) yields a $(k - 1)$-edge $(k - 2)$-uniform loose path $C_0, \dots, C_{k - 2}$ covering $U$ satisfying (a)–(c).

Now define
$$B_r' := C_r \cup \{a_r\}, \qquad 0 \le r \le k - 2.$$
Then $B_0', \dots, B_{k - 2}'$ is a $(k - 1)$-edge $(k - 1)$-uniform loose path on $V(B_0)$ from $u \in B_0'$ to $v \in B_{k - 2}'$ such that $|B_r' \cap A^*| = |\{a_r\}| = 1$ and $|(A^* \cup B_r') \cap L| \le 1 + 1 = 2 < k - 1$ for every $r$.

Since $|W \setminus \{x_j\}| = |W| - 1 \ge k - 1$, choose an ordered $(k - 1)$-tuple $Y = (y_0, \dots, y_{k - 2})$ of distinct vertices of $W \setminus \{x_j\}$ minimizing the number of blue edges in $\mathcal{F}_Y := \{B_0' \cup \{y_0\}, \dots, B_{k - 2}' \cup \{y_{k - 2}\}\}$. By block-maximality of $C$, at least one edge $B_\ell' \cup \{y_\ell\} \in \mathcal{F}_Y$ is blue. Set $B^* := B_\ell'$ and
$$W_2 := \bigl((W \setminus \{x_j\}) \setminus \{y_0, \dots, y_{k - 2}\}\bigr) \cup \{y_\ell\}.$$
Then $|W_2| = (|W| - 1) - (k - 1) + 1 = |W| - (k - 1)$, and by minimality of $\mathcal{F}_Y$, $B^* \cup \{y\}$ is blue for every $y \in W_2$. For every distinct $x \in W_1$ and $y \in W_2$, the two blue edges $A^* \cup \{x\}$ and $B^* \cup \{y\}$ intersect solely in $A^* \cap B^* = \{a_\ell\}$, forming a blue $P_2^k$ joining $x$ and $y$ inside $V(B_0) \cup \{x, y\}$. $\square$

---

### Lemma 2.4 (Cycles and Endpoint-Constrained Paths in Pair-Endpoint Graphs $G(U, V)$)

For subsets $U, V$ of a finite set $W^*$, let $G(U, V)$ denote the simple graph on vertex set $W^*$ whose edge set consists of all unordered pairs $\{x, y\}$ ($x \neq y$) such that either ($x \in U$ and $y \in V$) or ($y \in U$ and $x \in V$).

1. *(Cycles in $G(U, V)$.)* Suppose $|U| = t$ and $|V| = t - 1$ for an integer $t \ge 2$.
   - If $t = 2$, then $G(U, V)$ contains at least one edge.
   - If $t = 2r \ge 4$ is even, then $G(U, V)$ contains $K_{r, r}$, hence a cycle $C_t$.
   - If $t = 2r + 1 \ge 3$ is odd and $U \cap V \neq \emptyset$, then $G(U, V)$ contains a cycle $C_t$.
2. *(Paths of length $t$ with both endpoints in $Z$.)* Let $q \ge 1$ and $t \ge q + 1$ be integers, and let $U, V, Z \subseteq W^*$ satisfy $|U| = t + 1$, $|V| = t$, and $|(U \cup V) \setminus Z| \le q$. Then $G(U, V)$ contains a $t$-edge path $v_0 v_1 \dots v_t$ (on $t + 1$ distinct vertices) with $v_0, v_t \in Z$.

*(Remark: The hypothesis $t \ge q + 1$ in part (2) is sharp for every $q \ge 2$: for even $q = t$, take $U = V \cup \{z\}$ with $V \cap Z = \emptyset$ and $z \in Z$, leaving only one vertex in $(U \cup V) \cap Z$; for odd $q = t$, take $U \cap V = \emptyset$ and $V \cap Z = \emptyset$, forcing every $t$-edge path in $K_{t + 1, t}$ to have one endpoint in $V \subseteq W^* \setminus Z$.)*

**Proof.**

**Proof of (1).**
- If $t = 2$, then $|V| = 1$ and $|U| = 2$, so $|U \setminus V| \ge 1$; picking $y \in V$ and $x \in U \setminus V$ gives an edge $xy$ in $G(U, V)$.
- If $t = 2r \ge 4$, choose any $r$-subset $V_0 \subseteq V$ (possible since $|V| = 2r - 1 \ge r$). Then $|U \setminus V_0| \ge 2r - r = r$, so choose any $r$-subset $U_0 \subseteq U \setminus V_0$. Since $U_0 \cap V_0 = \emptyset$, every pair $(u, v) \in U_0 \times V_0$ is an edge of $G(U, V)$, giving $K_{r, r} \supseteq C_{2r}$.
- If $t = 2r + 1 \ge 3$ and $z \in U \cap V$, set $U_1 := U \setminus \{z\}$ ($|U_1| = 2r$) and $V_1 := V \setminus \{z\}$ ($|V_1| = 2r - 1$). As above, pick disjoint $r$-subsets $V_0 = \{y_1, \dots, y_r\} \subseteq V_1$ and $U_0 = \{x_1, \dots, x_r\} \subseteq U_1 \setminus V_0$. Since $z \in U \cap V$ is adjacent in $G(U, V)$ to every vertex of $U_0 \cup V_0$, the closed walk $z x_1 y_1 x_2 y_2 \dots x_r y_r z$ is a cycle $C_{2r + 1}$ in $G(U, V)$.

**Proof of (2).** Set $S := U \cap V$ ($s := |S| \le t$), $U' := U \setminus S$ ($|U'| = t + 1 - s$), and $V' := V \setminus S$ ($|V'| = t - s$). In $G(U, V)$, every vertex of $S$ is adjacent to every other vertex of $U \cup V$, and $U', V'$ form a complete bipartite subgraph $K_{t + 1 - s,\, t - s}$. Since $|(U \cup V) \setminus Z| \le q \le t - 1$, we have
$$|U \cap Z| \ge t + 1 - q \ge 2, \qquad |V \cap Z| \ge t - q \ge 1, \qquad |(U \cup V) \cap Z| \ge 2t + 1 - s - q \ge t + 2 - s \ge 2.$$
We consider four cases.

- **Case 1: $s = 0$.** Here $G(U, V) = K_{t + 1, t}$ with parts $U, V$.
  - If $t$ is even, pick distinct $v_0, v_t \in U \cap Z$ (size $\ge 2$) and alternate $v_0 \in U \to V \to U \to \dots \to V \to v_t \in U$ using $t/2 + 1 \le t + 1$ vertices of $U$ and $t/2 \le t$ vertices of $V$.
  - If $t$ is odd, pick $v_0 \in U \cap Z$ and $v_t \in V \cap Z$ (disjoint since $s = 0$) and alternate $v_0 \in U \to V \to \dots \to U \to v_t \in V$ using $(t + 1)/2$ vertices from each of $U$ and $V$.

- **Case 2: $|S \cap Z| \ge 2$.** Pick distinct $v_0, v_t \in S \cap Z$ and delete them from $U, V$, leaving $U_1 := U \setminus \{v_0, v_t\}$ ($|U_1| = t - 1$) and $V_1 := V \setminus \{v_0, v_t\}$ ($|V_1| = t - 2$). Set $S_1 := U_1 \cap V_1$ ($s_1 := |S_1| \le t - 2$), $U_1' := U_1 \setminus S_1$ ($t - 1 - s_1$), $V_1' := V_1 \setminus S_1$ ($t - 2 - s_1$). Alternating $U_1'$ and $V_1'$ starting in $U_1'$ gives a path on $2(t - 2 - s_1) + 1$ vertices, and appending all $s_1$ vertices of $S_1$ yields a path in $G(U_1, V_1)$ on $2t - 3 - s_1 \ge t - 1$ vertices. Taking its first $t - 1$ vertices $v_1 \dots v_{t - 1}$ (a single vertex if $t = 2$) and attaching $v_0$ to $v_1$ and $v_t$ to $v_{t - 1}$ (valid since $v_0, v_t \in S$) produces a $t$-edge path $v_0 v_1 \dots v_t$.

- **Case 3: $|S \cap Z| = 1$.** Let $S \cap Z = \{v_0\}$ and $S_1 := S \setminus \{v_0\}$ ($|S_1| = s - 1$). Since $|(U \cup V) \cap Z| \ge 2$, choose $v_t \in (U' \cup V') \cap Z$. Starting from $v_t$, alternate between $U'$ and $V'$ as far as possible and then append all $s - 1$ vertices of $S_1$:
  - If $v_t \in U'$, alternating uses all $t - s$ vertices of $V'$ and $t - s + 1$ vertices of $U'$, giving a path starting at $v_t$ of order $2(t - s) + 1 + (s - 1) = 2t - s \ge t$.
  - If $v_t \in V'$ (forcing $s \le t - 1$), alternating uses all $t - s$ vertices of $V'$ and $t - s$ vertices of $U'$, giving a path starting at $v_t$ of order $2(t - s) + (s - 1) = 2t - s - 1 \ge t$.
  In either case, reversing the first $t$ vertices gives a path $v_1 \dots v_t$ ending at $v_t$ inside $(U \cup V) \setminus \{v_0\}$, and prepending $v_0 \in S$ yields a $t$-edge path $v_0 v_1 \dots v_t$.

- **Case 4: $s \ge 1$ and $|S \cap Z| = 0$.** Then $S \subseteq (U \cup V) \setminus Z$, so $s \le q \le t - 1$, $|U' \cap Z| = |U \cap Z| \ge 2$, and $|V' \cap Z| = |V \cap Z| \ge 1$.
  - If $t$ is even, pick distinct $v_0, v_t \in U' \cap Z$. If $|V'| = t - s \ge t/2$, alternate inside $U' \cup V'$ from $v_0$ to $v_t$ as in Case 1. Otherwise $t - s < t/2$; alternate starting at $v_0$ through all $m' := t - s$ vertices of $V'$ and $m'$ vertices of $U' \setminus \{v_t\}$ (possible since $|U' \setminus \{v_t\}| = t - s = m'$) to form a path of $2m'$ vertices ending in $V'$, then append $t - 2m' = 2s - t$ vertices of $S$ (valid since $1 \le 2s - t < s$), and finish at $v_t$. This yields $2m' + (2s - t) + 1 = t + 1$ distinct vertices forming a $t$-edge path.
  - If $t$ is odd, pick $v_0 \in U' \cap Z$ and $v_t \in V' \cap Z$. If $|V'| = t - s \ge (t + 1)/2$, alternate inside $U' \cup V'$ from $v_0$ to $v_t$ as in Case 1. Otherwise $t - s \le (t - 1)/2$; alternate starting at $v_0$ through all $m' := t - s - 1$ vertices of $V' \setminus \{v_t\}$ and $m' + 1 = t - s$ vertices of $U'$ (possible since $|U'| = t - s + 1 > t - s$) to form a path of $2m' + 1 = 2(t - s) - 1$ vertices ending in $U'$, then append $t - (2m' + 1) = 2s - t + 1$ vertices of $S$ (valid since $2(t - s) \le t - 1 \implies 2s - t + 1 \ge 2$ and $s \le t - 1 \implies 2s - t + 1 \le s$), and finish at $v_t$. This yields $(2m' + 1) + (2s - t + 1) + 1 = t + 1$ distinct vertices forming a $t$-edge path. $\square$

---

## 3. Main Theorem: Off-Diagonal Loose Cycle Ramsey Numbers for All Uniformities

### Theorem 1 (Off-Diagonal Omidi–Shahsiah Conjecture Across All Uniformities)

For integers $k \ge 4$ and $m \ge 4$, define the explicit threshold $n_0(k, m)$ in each of the following three regimes:

1. *(Loose quadrangles, $m = 4$, all $k \ge 4$.)* Let $B := \binom{k}{2} + 1$, $L := (k - 1)B$, and
   $$n_0(k, 4) := 4(L + 1) + 1 = 4(k - 1)\!\left(\binom{k}{2} + 1\right) + 5.$$
   Then for every $n \ge n_0(k, 4)$,
   $$R(C_n^k, C_4^k) = (k - 1)n + 1.$$

2. *(Even cycles with $4 \mid m$ or $m \ge 2k$, all $k \ge 4$.)* Let $m = 2t \ge 4$ satisfy either $4 \mid m$ or $m \ge 2k$. Set $w^* := k + t - 2$, $B := (t - 1)\binom{w^*}{t}\binom{w^*}{t - 1} + 1$, $L := (k - 1)B$, and
   $$n_0(k, m) := 4(L + m - 3) + 1.$$
   Then for every $n \ge n_0(k, m)$,
   $$R(C_n^k, C_m^k) = (k - 1)n + \frac{m}{2} - 1.$$

3. *(Odd cycles with $m \ge 2\lceil (k - 1)/2 \rceil + 3$, all $k \ge 5$.)* Let $k \ge 5$ and let $m = 2t + 1$ be odd with $t \ge \lceil (k - 1)/2 \rceil + 1$. Set $w^* := k + t - 1$, $B := (t - 1)\binom{w^*}{t + 1}\binom{w^*}{t} + 1$, $L := (k - 1)B + 2$, and
   $$n_0(k, m) := 4(L + m - 3) + 1.$$
   Then for every $n \ge n_0(k, m)$,
   $$R(C_n^k, C_m^k) = (k - 1)n + \frac{m - 1}{2}.$$

**Proof.** The lower bound $R(C_n^k, C_m^k) \ge (k - 1)n + \lfloor (m - 1)/2 \rfloor$ holds in all three regimes by Lemma 2.1. For the upper bound, set $N := (k - 1)n + \lfloor (m - 1)/2 \rfloor$ and suppose for contradiction that $H = K_N^k$ is $2$-colored red and blue with neither a red $C_n^k$ nor a blue $C_m^k$.

**Common setup.** In each of Parts (1)–(3), we have $L \ge m \ge 4$:
- in Part (1), $L = (k - 1)\bigl(\binom{k}{2} + 1\bigr) \ge 3 \cdot 7 = 21 > 4$;
- in Part (2), $B \ge t$, so $L = (k - 1)B \ge 3t > 2t = m$;
- in Part (3), $B \ge t$, so $L = (k - 1)B + 2 \ge 4t + 2 > 2t + 1 = m$.

Moreover, since $n \ge n_0(k, m) = 4(L + m - 3) + 1$ (which also gives $L < n - 1$) and $\lfloor (m - 1)/2 \rfloor \ge 1$ for $m \ge 4$,
$$N = (k - 1)n + \left\lfloor \frac{m - 1}{2} \right\rfloor \ge (k - 1)\bigl(4(L + m - 3) + 1\bigr) + 1 = 4(k - 1)(L + m - 3) + k > 4(k - 1)(L + m - 3) + k - 2 \ge R(C_L^k, C_m^k)$$
by Lemma 2.2(3). Because $H$ contains no blue $C_m^k$, it contains a red copy of $C_L^k$ (of length $L \le n - 1$). Let $C = e_1 e_2 \dots e_\ell$ be a **maximum-length red loose cycle of length at most $n - 1$** in $H$. Then
$$L \le \ell \le n - 1.$$
Let $W := V(H) \setminus V(C)$. Then
$$|W| = N - (k - 1)\ell = (k - 1)(n - \ell) + \left\lfloor \frac{m - 1}{2} \right\rfloor \ge (k - 1) + \left\lfloor \frac{m - 1}{2} \right\rfloor =: w^* \ge k.$$
Fix an arbitrary subset $W^* \subseteq W$ of exact size $w^*$. Because $C$ has maximum length among all red loose cycles of length at most $n - 1$ in $H$ and $H$ contains no red $C_n^k$, $C$ is block-maximal with respect to $W^*$ (replacing any block of $k - 2$ consecutive edges of $C$ by a $(k - 1)$-edge red loose path with the same endpoints using $k - 1$ vertices of $W^*$ would produce a red loose cycle of length $\ell + 1 \le n$, which is either a forbidden red $C_n^k$ or contradicts maximality of $\ell$).

Along $C = e_1 e_2 \dots e_\ell$, select $B$ blocks of $k - 2$ consecutive edges separated by single spacer edges:
$$\mathcal{B}_b := e_{(b - 1)(k - 1) + 1}\, e_{(b - 1)(k - 1) + 2}\, \dots\, e_{(b - 1)(k - 1) + k - 2}, \qquad 1 \le b \le B,$$
with spacer edge $e_{b(k - 1)}$ immediately following $\mathcal{B}_b$. Because $\ell \ge (k - 1)B$, the final spacer $e_{B(k - 1)}$ separates $\mathcal{B}_B$ from $\mathcal{B}_1$ around $C$, so the vertex sets $V(\mathcal{B}_1), \dots, V(\mathcal{B}_B)$ are **pairwise disjoint** (and all disjoint from $W^*$).

Applying Lemma 2.3 to each block $\mathcal{B}_b$ with vertex pool $W^*$ yields, for every $b \in \{1, \dots, B\}$, subsets $W_{b, 1}, W_{b, 2} \subseteq W^*$ of sizes
$$|W_{b, 1}| = w^* - (k - 2), \qquad |W_{b, 2}| = w^* - (k - 1),$$
such that for every distinct $x \in W_{b, 1}$ and $y \in W_{b, 2}$ there is a blue loose path $P_2^k$ joining $x$ and $y$ whose remaining $2k - 3$ vertices lie entirely inside $V(\mathcal{B}_b)$.

We now complete each of the three parts.

**Proof of (1) ($m = 4$, $k \ge 4$).** Here $w^* = k$, so $|W_{b, 1}| = 2$ and $|W_{b, 2}| = 1$ for every $b \in \{1, \dots, B\}$. By Lemma 2.4(1) ($t = 2$), each block $\mathcal{B}_b$ supplies at least one unordered pair $\{x_b, y_b\} \in \binom{W^*}{2}$ with $x_b \in W_{b, 1}$ and $y_b \in W_{b, 2}$. Since $B = \binom{k}{2} + 1 > \binom{w^*}{2}$, by the pigeonhole principle two distinct blocks $b_1 \neq b_2$ yield the same pair $\{x, y\} \subseteq W^*$. The two corresponding blue $P_2^k$'s join $x$ and $y$ and are vertex-disjoint outside $\{x, y\}$ (since $V(\mathcal{B}_{b_1}) \cap V(\mathcal{B}_{b_2}) = \emptyset$), so their union is a blue copy of $C_4^k$, a contradiction.

**Proof of (2) (even $m = 2t \ge 4$ with $4 \mid m$ or $m \ge 2k$, $k \ge 4$).** Here $w^* = k + t - 2$, $|W_{b, 1}| = t$, and $|W_{b, 2}| = t - 1$. There are $\binom{w^*}{t}\binom{w^*}{t - 1}$ possible ordered pairs $(W_{b, 1}, W_{b, 2})$. Since $B = (t - 1)\binom{w^*}{t}\binom{w^*}{t - 1} + 1$, by the pigeonhole principle some $t$ distinct blocks $b_1, \dots, b_t$ share the same pair $(U, V)$ with $|U| = t$ and $|V| = t - 1$.
- If $t = 2$ ($m = 4$), Lemma 2.4(1) gives an edge $\{x, y\}$ in $G(U, V)$, and blocks $b_1, b_2$ give a blue $C_4^k$ as in Part (1).
- If $t = 2r \ge 4$ ($4 \mid m$), Lemma 2.4(1) yields a $t$-cycle $u_1 u_2 \dots u_t u_1$ in $G(U, V)$. Replacing each edge $u_i u_{i + 1}$ (indices mod $t$) by the blue $P_2^k$ joining $u_i$ and $u_{i + 1}$ inside block $\mathcal{B}_{b_i}$ produces a blue loose cycle of length $2t = m$, a contradiction (because $V(\mathcal{B}_{b_1}), \dots, V(\mathcal{B}_{b_t})$ are pairwise disjoint and disjoint from $W^*$).
- If $t = 2r + 1 \ge 3$ and $m = 2t \ge 2k$, then $t \ge k$, so
  $$|U| + |V| = 2t - 1 \ge t + k - 1 > k + t - 2 = |W^*|,$$
  forcing $U \cap V \neq \emptyset$. By Lemma 2.4(1), $G(U, V)$ contains a $t$-cycle $u_1 \dots u_t u_1$, and assigning blocks $b_1, \dots, b_t$ to its $t$ edges yields a blue $C_{2t}^k = C_m^k$, a contradiction.

**Proof of (3) (odd $m = 2t + 1$ with $t \ge \lceil (k - 1)/2 \rceil + 1$, $k \ge 5$).** Here $w^* = k + t - 1$, $|W_{b, 1}| = t + 1$, and $|W_{b, 2}| = t$. Because $\ell \ge L = (k - 1)B + 2$, the edge $e_0 := e_{(k - 1)B + 1}$ of $C$ is separated from $\mathcal{B}_B$ by the spacer $e_{(k - 1)B}$ and from $\mathcal{B}_1$ by the spacer $e_{(k - 1)B + 2}$; hence $e_0$ is completely vertex-disjoint from $\bigcup_{b = 1}^B V(\mathcal{B}_b)$.

Set $p := \lfloor (k - 1)/2 \rfloor$ and $q := \lceil (k - 1)/2 \rceil$. Since $k \ge 5$, we have $2 \le p \le q$ and $p + q = k - 1$. Write $e_0 = \{f(e_0), l(e_0)\} \cup M_0$, where $|M_0| = k - 2 \ge 3$. Pick one vertex $c \in M_0$ and partition $M_0 \setminus \{c\}$ (size $k - 3 = (q - 1) + (p - 1)$) into two disjoint sets $M_1$ of size $q - 1$ and $M_2$ of size $p - 1$. Define
$$A_1 := \{f(e_0), c\} \cup M_1 \quad (|A_1| = q + 1 = k - p), \qquad A_2 := \{c, l(e_0)\} \cup M_2 \quad (|A_2| = p + 1 = k - q).$$
Then $A_1 \cap A_2 = \{c\}$ and $A_1 \cup A_2 = e_0$. Since $|W^*| = k + t - 1 > k - 1 = p + q$, choose disjoint subsets $X_1, X_2 \subseteq W^*$ with $|X_1| = p$ and $|X_2| = q$ minimizing the number of blue edges in $\{A_1 \cup X_1,\, A_2 \cup X_2\}$. If both were red, replacing $e_0$ in $C$ by the two red edges $(A_1 \cup X_1)(A_2 \cup X_2)$ (which intersect solely at $c$ and avoid $V(C) \setminus e_0$) would create a red loose cycle of length $\ell + 1 \le n$, which is either a forbidden red $C_n^k$ or contradicts maximality of $\ell$. Thus at least one of the two edges is blue:
- If $A_1 \cup X_1$ is blue, set $A^* := A_1$, $s^* := p$, and $Z := W^* \setminus X_2$.
- Otherwise $A_2 \cup X_2$ is blue; set $A^* := A_2$, $s^* := q$, and $Z := W^* \setminus X_1$.

In either case, $2 \le s^* \le q$, $|A^*| = k - s^*$, $|Z| = w^* - (k - 1 - s^*) = s^* + t$, and $|W^* \setminus Z| = k - 1 - s^* \le q \le t - 1$. Moreover, by minimality of $(X_1, X_2)$, for **every** $s^*$-subset $X \in \binom{Z}{s^*}$, the edge $A^* \cup X$ is blue (replacing the chosen $s^*$-set by $X$ leaves the other edge unchanged).

Now, since $B = (t - 1)\binom{w^*}{t + 1}\binom{w^*}{t} + 1$, by the pigeonhole principle some $t$ distinct blocks $b_1, \dots, b_t$ share the same pair $(U, V)$ with $|U| = t + 1$ and $|V| = t$. Since $|(U \cup V) \setminus Z| \le |W^* \setminus Z| \le q \le t - 1$, Lemma 2.4(2) supplies a $t$-edge path $v_0 v_1 \dots v_t$ in $G(U, V)$ with both endpoints $v_0, v_t \in Z$. Assigning block $\mathcal{B}_{b_i}$ to the edge $v_{i - 1} v_i$ for each $i = 1, \dots, t$ yields a blue loose path $Q$ of length $2t$ with endpoints $v_0, v_t \in Z$, internal $W^*$-vertices $\{v_1, \dots, v_{t - 1}\}$, and all remaining vertices inside $\bigcup_{i = 1}^t V(\mathcal{B}_{b_i})$ (disjoint from $e_0$).

Finally, consider the available closing vertices $Z' := Z \setminus \{v_0, v_1, \dots, v_t\}$. Because $v_0, v_t \in Z$ and $|Z| = s^* + t$, we have
$$|Z'| \ge |Z| - (t + 1) = (s^* + t) - (t + 1) = s^* - 1 > s^* - 2 \ge 0.$$
Choose any $(s^* - 2)$-subset $X_0 \subseteq Z'$ and set $X := \{v_0, v_t\} \cup X_0 \in \binom{Z}{s^*}$. Then $h := A^* \cup X$ is a blue edge of size $(k - s^*) + s^* = k$ whose intersection with $V(Q)$ is precisely $\{v_0, v_t\}$ (as $A^* \subseteq e_0$ is disjoint from all blocks $\mathcal{B}_{b_i}$, and $X_0 \cap \{v_0, \dots, v_t\} = \emptyset$). Consequently $Q \cup \{h\}$ is a blue copy of $C_{2t + 1}^k = C_m^k$, a contradiction. $\square$

---

### Corollary 1.1 (Full Off-Diagonal Path–Cycle Formulas for All $k \ge 5$ and $m \ge 2k$)

1. Whenever $(k, m, n)$ satisfies any of Parts (1)–(3) of Theorem 1,
   $$R(P_n^k, C_m^k) = (k - 1)n + \left\lfloor \frac{m + 1}{2} \right\rfloor \qquad\text{and}\qquad R(P_n^k, P_{m - 1}^k) = (k - 1)n + \left\lfloor \frac{m}{2} \right\rfloor.$$
2. In particular, for every uniformity $k \ge 5$, every integer $m \ge 2k$ (both even and odd), and every $n \ge \max\bigl(n_0(k, m),\, n_0(k, m + 1)\bigr)$,
   $$R(P_n^k, P_m^k) = R(P_n^k, C_m^k) = R(C_n^k, C_m^k) + 1 = (k - 1)n + \left\lfloor \frac{m + 1}{2} \right\rfloor.$$

**Proof.** Part (1) follows directly from Theorem 1 and [OS17a, Theorem 2.1] (quoted as Theorem 1.2 above). For Part (2), note that for every $k \ge 5$ we have $2\lceil (k - 1)/2 \rceil + 3 \le k + 3 < 2k + 1$, so every integer $\ge 2k$ satisfies either Part (2) (if even) or Part (3) (if odd) of Theorem 1. Applying Theorem 1 and Part (1) to $(k, m, n)$ gives $R(C_n^k, C_m^k)$ and $R(P_n^k, C_m^k)$, and applying Part (1) to $(k, m + 1, n)$ gives $R(P_n^k, P_m^k) = (k - 1)n + \lfloor (m + 1)/2 \rfloor$. $\square$

---

## 4. Independent Verification Summary

The accompanying Python script `src/verify_loose_cycles.py` uses only the Python standard library with exact integer arithmetic (no floating-point literals, no true-division `/` operators, and no `assert` statements) and checks the following finite instances and constructive algorithms in four passes:

- **Pass 1 (Lemmas 2.1 and 2.2):** Verifies Lemma 2.1's extremal coloring degree obstruction $2\lfloor (m - 1)/2 \rfloor \le m - 1$ for $3 \le k \le 20, 3 \le m \le n \le 40$; executes the shared-endpoint red/blue path algorithm of Lemma 2.2(1) step-by-step across $3 \le k \le 7$, $1 \le b \le a \le 8$, and six deterministic $2$-colorings per triple ($1{,}080$ runs, checking path validity, edge colors, intersection $V(P) \cap V(Q) = \{z\}$, unused-vertex accounting, and termination with a red $P_a^k$ or blue $P_b^k$ at $N = (k - 1)(a + b) + k - 2$); and executes the explicit block-pairing and closing-edge construction of Lemma 2.2(2)–(3) across $4 \le k \le 10$ and $4 \le u, v \le 16$, checking that every closing edge $h_j$ has size $k$, meets $P^{(j)}$ only at $\{a_j, b_j\}$, and that $h_1 \dots h_v$ forms a valid loose cycle $C_v^k$, together with the spare-vertex inequality of Lemma 2.2(3).
- **Pass 2 (Lemma 2.3):** Constructs and verifies the explicit loose-path decompositions $A_0, \dots, A_{k - 2}$ and $B_0', \dots, B_{k - 2}'$ for all $4 \le k \le 20$ and all $0 \le j \le k - 2$ (checking vertex coverage, edge sizes $k - 1$, loose-path intersections, endpoints $u$ and $v$, $|A_j \cap B_r'| = 1$, and goodness $|(A_j \cup B_r') \cap L| \le 2 < k - 1$); also simulates the minimizing-tuple selection on deterministic block-maximal $2$-colored instances for $k \in \{4, 5, 6, 7\}$ and confirms every distinct $(x, y) \in W_1 \times W_2$ yields a valid blue $P_2^k$.
- **Pass 3 (Lemma 2.4):** Exhaustively executes the constructive cycle builder of Lemma 2.4(1) across all $3 \le t \le 18$ and all valid overlaps $s = |U \cap V|$ ($160$ configurations), and the constructive path-with-$Z$-endpoints builder of Lemma 2.4(2) across all $1 \le q \le 8$, $q + 1 \le t \le q + 5$, and all valid $(s, |S \cap Z|, |U' \cap Z|, |V' \cap Z|)$ tuples ($16{,}320$ configurations), verifying exact path/cycle lengths, vertex distinctness, endpoint membership in $Z$, and adjacency in $G(U, V)$; also verifies the sharpness counterexamples at $t = q$ by exhaustive DFS search over $G(U, V)$ confirming zero $t$-edge paths with both endpoints in $Z$ for $2 \le q \le 6$ (plus exact structural obstruction checks for $2 \le q \le 8$).
- **Pass 4 (Theorem 1 and Corollary 1.1):** Verifies the odd-$m$ edge split $e_0 = A_1 \cup A_2$ ($|A_1| = k - p$, $|A_2| = k - q$, $|A_1 \cap A_2| = 1$) and the closing pool size $|Z'| \ge s^* - 1 > s^* - 2 \ge 0$ for $5 \le k \le 30$; verifies pairwise vertex-disjointness of the spacer-separated blocks $\mathcal{B}_1, \dots, \mathcal{B}_B$ (and of $e_0$ in Part 3) on $C_\ell^k$ for concrete instances across $4 \le k \le 10$; and verifies all threshold inequalities ($L \ge m$, $L < n_0 - 1$, $4(k - 1)(L + m - 3) + k - 2 \le (k - 1)n_0 + \lfloor (m - 1)/2 \rfloor$, $|U| + |V| > |W^*|$ for even $m \ge 2k$, and $2\lceil (k - 1)/2 \rceil + 3 < 2k + 1$ for $k \ge 5$) across $4 \le k \le 25$ and $4 \le m \le 60$.

All infinite parameter families and general theorems are proved analytically in Sections 2–3; the verification script checks only finite instances and constructive steps, and does not re-prove [OS17a, Theorem 2.1].

---

## References

- **[GR12]** A. Gyárfás and G. Raeisi, *The Ramsey number of loose triangles and quadrangles in hypergraphs*, Electronic Journal of Combinatorics **19**(2) (2012), #P30, 9 pages.
- **[GSS08]** A. Gyárfás, G. N. Sárközy, and E. Szemerédi, *The Ramsey number of diamond-matchings and loose cycles in hypergraphs*, Electronic Journal of Combinatorics **15** (2008), #R126, 14 pages.
- **[HŁP+06]** P. E. Haxell, T. Łuczak, Y. Peng, V. Rödl, A. Ruciński, M. Simonovits, and J. Skokan, *The Ramsey number for hypergraph cycles I*, Journal of Combinatorial Theory, Series A **113** (2006), 67–83.
- **[MORS13]** L. Maherani, G. R. Omidi, G. Raeisi, and M. Shahsiah, *The Ramsey number of loose paths in 3-uniform hypergraphs*, Electronic Journal of Combinatorics **20**(1) (2013), #P12, 8 pages (arXiv:1209.4159).
- **[OS14]** G. R. Omidi and M. Shahsiah, *Ramsey numbers of 3-uniform loose paths and loose cycles*, Journal of Combinatorial Theory, Series A **121** (2014), 64–73.
- **[OS17a]** G. R. Omidi and M. Shahsiah, *Ramsey numbers of uniform loose paths and cycles*, Discrete Mathematics **340** (2017), 1426–1434 (arXiv:1602.05386).
- **[OS17b]** G. R. Omidi and M. Shahsiah, *Diagonal Ramsey numbers of loose cycles in uniform hypergraphs*, SIAM Journal on Discrete Mathematics **31** (2017), 1634–1669.
- **[OS17c]** G. R. Omidi and M. Shahsiah, *Ramsey numbers of 4-uniform loose cycles*, Discrete Applied Mathematics **230** (2017), 112–120 (arXiv:1603.01697).
- **[Rad26]** S. P. Radziszowski, *Small Ramsey numbers*, Electronic Journal of Combinatorics, Dynamic Survey **DS1**, Revision #18 (April 24, 2026).
- **[Sha22]** M. Shahsiah, *Ramsey numbers of 5-uniform loose cycles*, Graphs and Combinatorics **38**:5 (2022), 23 pages (arXiv:1806.07720).
