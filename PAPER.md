# Fixed-$k$ Asymptotics, Universal Bipartite Girth Bounds, and Infinite Polynomial Parity Oscillations for Erdős's Induced Maximum-Degree Problem

**Author:** Omar  
**Date:** December 2026

---

## Abstract

Let $f(n, k)$ denote the minimum number of edges in an $n$-vertex simple graph $G$ such that every induced subgraph of $G$ on $k + 2$ vertices has maximum degree at least $k$ (Erdős, Reid, Schelp, and Staton, 1996; Erdős Problem #614). Passing to the graph complement yields the Turán identity
$$f(n, k) = \binom{n}{2} - \operatorname{ex}(n, \mathcal{F}_{k+2}),$$
where $\mathcal{F}_m$ is the family of all $m$-vertex graphs of minimum degree at least $2$ (established in the January 2026 note of Tang and Ma [TM26], building on the high-girth observation of [ERSS96]). Combining this reduction with existing extremal bounds—Allen, Keevash, Sudakov, and Verstraëte [AKSV14] for $\{K_{2,3}, C_5\}$, Bondy–Simonovits [BS74] for even cycles, and Liu–Yang [LY23] for generalized theta graphs (with the threshold $r(m)$, universal exponent, and fixed-$k$ orders for $k \in \{3, 4, 5, 7, 8, 13\}$ also stated in the July 2026 online working note [EPAD26])—already determines the asymptotic order for several small values of $k$ and the general upper-bound exponent.

In this paper we present a unified, self-contained development of the fixed-$k$ theory and prove three main new advances alongside explicit finite-$n$ elementary bounds:

1. **Infinite Polynomial Parity Oscillations / Local Minima (Theorem 4).** Substituting the exact bipartite girth threshold
   $$r(m) := \begin{cases} m/2 & \text{if } m \text{ is even,} \\ \lfloor (m + 1)/3 \rfloor & \text{if } m \text{ is odd} \end{cases}$$
   into the high-girth bipartite graphs $CD(\kappa, q)$ of Lazebnik, Ustimenko, and Woldar [LUW95], we prove that for every integer $\ell \ge 3$ with $\ell \not\equiv 2 \pmod 3$, the odd parameter $k = 2\ell - 1$ is a strict polynomial local minimum of $k \mapsto f(n, k)$:
   $$\min\!\bigl(f(n, 2\ell - 2),\; f(n, 2\ell)\bigr) - f(n, 2\ell - 1) = \Omega_\ell\!\left(n^{1 + \frac{1}{\ell - 1}}\right) \longrightarrow +\infty \qquad (n \to \infty).$$
   Conditionally under Erdős's Girth Conjecture [Erd64, GP26], $\binom{n}{2} - f(n, k) = \Theta_k\!\bigl(n^{1 + 1/r(k+2)}\bigr)$ holds for every fixed $k \ge 2$ and the strict local minimum extends to all $\ell \ge 3$.
2. **Sharpened $k = 5$ Asymptotics via $K_{2,3}$-Component Elimination and a Cartesian-Product Obstruction (Lemma 3.1, Theorem 3(2), Proposition 3.2).** For $k = 5$ ($m = 7$), we prove that every connected component of the subgraph formed by all $K_{2,3}$-edges in an $\mathcal{F}_7$-free graph has at most $6$ vertices (Lemma 3.1). Deleting those components removes at most $\frac{5}{2} n$ edges and leaves a $\{K_{2,3}, C_7\}$-free graph, yielding both the explicit finite-$n$ bound $\operatorname{ex}(n, \mathcal{F}_7) \le \frac{1}{\sqrt{2}} n^{3/2} + \frac{11}{4} n$ (via [KST54]) and, via [AKSV14, Theorem 1.5], the sharpened asymptotic upper bound
   $$\left(\frac{1}{2\sqrt{2}} - o(1)\right) n^{3/2} \le \binom{n}{2} - f(n, 5) \le \left(\frac{1}{2} + o(1)\right) n^{3/2},$$
   narrowing the asymptotic constant ratio to $\sqrt{2}$. Complementing this, we construct $G^* \square K_2$ (specifically $I(\mathrm{PG}(2, q)) \square K_2$, with $\bigl(\frac{1}{4} - o(1)\bigr) n^{3/2}$ edges, every edge in a $C_4$, yet $\mathcal{F}_7$-free), proving that deleting whole components of the $C_4$-edge subgraph fails for $\mathcal{F}_7$ even though $K_{2,3}$-component deletion succeeds.
3. **Self-Contained Explicit-Constant Proofs for General $m \ge 4$ and $k = 3$ (Theorems 1–2 and Theorem 3(1), (3)).** We include a complete proof of the bipartite girth threshold $r(m)$ (Theorem 1), a self-contained elementary BFS layer-density proof with explicit constant
   $$\operatorname{ex}(n, \mathcal{F}_m) \le \max\!\bigl(12 D_m n,\; 2 (2 D_m)^{1 - 1/r(m)} n^{1 + 1/r(m)}\bigr) \le 12 (8 m)^{r(m) - 1} n^{1 + 1/r(m)}$$
   ($D_m = (8 m)^{r(m) - 1}$, all $m \ge 4, n \ge 1$) using no external extremal theorems (Theorem 2), an elementary sparse-regularity-free proof of the finite-$n$ bound $\operatorname{ex}(n, \mathcal{F}_5) \le \frac{1}{2} n^{3/2} + n$ for all $n \ge 1$ matching Füredi's bipartite construction $\frac{1}{2} n^{3/2} - O(n^{1.2625})$ (Theorem 3(1)), and the generalized-polygon lower bounds at $k \in \{4, 7, 8, 13\}$ (Theorem 3(3)).

A standalone, zero-float, exact-integer Python verification script independently checks the complement equivalence on all graphs with $3 \le n \le 6$, the bipartite girth witnesses for $4 \le m \le 40$ (and exhaustively for $4 \le m \le 7$), selected integer inequalities from the LCA-recursion and layer-growth algebra for $4 \le m \le 60$, the Füredi $K_{2,3}$-free graphs for $p \in \{3, 5, 7, 11, 13, 17\}$ and cubic upper bound for $1 \le n \le 500$, all $K_{2,3}$-overlap configurations in Lemma 3.1, the $\mathcal{F}_7$-freeness of $I(\mathrm{PG}(2, 2)) \square K_2$, and the LUW95 exponent-denominator identities for $3 \le \ell \le 300$.

---

## 1. Introduction and Prior Art

In 1996, Erdős, Reid, Schelp, and Staton [ERSS96] introduced the extremal function $f(n, k)$, defined for integers $n \ge k + 2 \ge 3$ as the minimum number of edges in an $n$-vertex simple graph $G$ such that every induced subgraph of $G$ on $k + 2$ vertices has maximum degree at least $k$. Determining or estimating $f(n, k)$ is listed as Erdős Problem #614.

Prior literature initially focused on the near-diagonal regime where $n - k$ is small relative to $n$: Erdős, Reid, Schelp, and Staton [ERSS96] established initial bounds when $n - k$ is fixed or grows slowly, observed in the $j = 2$ case that high-girth complements are admissible, and posed a conjecture regarding the extremal structure in that regime; Pikhurko and Thomason [PT02] subsequently studied disjoint subgraphs of large maximum degree and disproved the [ERSS96] conjecture for near-diagonal parameters.

For the fixed-$k$, large-$n$ regime, several key pieces have since appeared or follow from known extremal results:
- **Complement reduction and $k = 3$ minimal family:** In a January 2026 note, Tang and Ma [TM26] (Lemmas 4.2–4.3 and Theorem 4.5) proved the exact complement reduction $f(n, k) = \binom{n}{2} - \operatorname{ex}(n, \mathcal{F}_{k+2})$ and identified the minimal forbidden family $\{C_5, K_{2,3}, K_1 \vee 2K_2\}$ for $k = 3$.
- **Asymptotic at $k = 3$:** Because every $\mathcal{F}_5$-free graph avoids $\{K_{2,3}, C_5\}$ and every bipartite $K_{2,3}$-free graph avoids $\mathcal{F}_5$, Theorem 1.5 of Allen, Keevash, Sudakov, and Verstraëte [AKSV14]—which establishes $\operatorname{ex}(n, \{K_{2,3}, C_\ell\}) \sim \operatorname{z}(n, K_{2,3}) \sim \frac{1}{2} n^{3/2}$ for every odd $\ell \ge 5$—already implies $\binom{n}{2} - f(n, 3) \sim \frac{1}{2} n^{3/2}$.
- **Universal upper-bound exponent and small-$k$ orders:** For even $m = 2\ell$, $C_{2\ell} \in \mathcal{F}_{2\ell}$ gives $\operatorname{ex}(n, \mathcal{F}_{2\ell}) = O_\ell(n^{1 + 1/\ell})$ by Bondy–Simonovits [BS74] and Bukh–Jiang [BJ17, BJ17e]. For odd $m \ge 5$, applying Theorem 1.3 of Liu and Yang [LY23] to the three odd-order bipartite theta graphs of girth $2 r(m)$ yields $\operatorname{ex}(n, \mathcal{F}_m) = O_m(n^{1 + 1/r(m)})$. Independently, an online working note on *Erdős Problem a Day* [EPAD26] (July 27, 2026) stated the threshold $r(m)$, the universal exponent $1 + 1/r(m)$, and the resulting orders of magnitude at $k \in \{3, 4, 5, 7, 8, 13\}$.

Building on this framework, our distinct contributions are:
1. **Infinite polynomial local minima (Theorem 4):** We establish the residue-class parity-oscillation theorem proving unconditionally that for every $\ell \ge 3$ with $\ell \not\equiv 2 \pmod 3$, $k = 2\ell - 1$ is a strict polynomial local minimum of $k \mapsto f(n, k)$ with gap $\Omega_\ell(n^{1 + 1/(\ell - 1)})$ below both $f(n, 2\ell - 2)$ and $f(n, 2\ell)$, by substituting $r(2\ell + 1)$ into the two density denominators of [LUW95, Corollary 3.3] together with Bertrand padding and the even-cycle upper bound.
2. **$K_{2,3}$-component elimination, sharpened $k = 5$ upper bound, and $C_4$-component obstruction (Lemma 3.1, Theorem 3(2), Proposition 3.2):** We prove that every connected component of the $K_{2,3}$-edge subgraph in an $\mathcal{F}_7$-free graph has at most $6$ vertices (Lemma 3.1). Deleting these components removes at most $\frac{5}{2} n$ edges and leaves a $\{K_{2,3}, C_7\}$-free graph, yielding both the explicit finite-$n$ bound $\operatorname{ex}(n, \mathcal{F}_7) \le \frac{1}{\sqrt{2}} n^{3/2} + \frac{11}{4} n$ and—via [AKSV14, Theorem 1.5]—the sharpened asymptotic upper bound $\operatorname{ex}(n, \mathcal{F}_7) \le (\frac{1}{2} + o(1)) n^{3/2}$, reducing the $k = 5$ asymptotic constant gap to $\bigl[\frac{1}{2\sqrt{2}}, \frac{1}{2}\bigr]$ (ratio $\sqrt{2}$). We also exhibit the bipartite $\mathcal{F}_7$-free Cartesian product $G^* \square K_2$, demonstrating that deleting whole components of the $C_4$-edge subgraph fails for $\mathcal{F}_7$.
3. **Self-contained elementary finite-$n$ proofs (Theorems 1–2 and Theorem 3(1)):** We give a complete proof of the bipartite girth threshold (Theorem 1), a self-contained explicit-constant BFS proof of $\operatorname{ex}(n, \mathcal{F}_m) \le 12(8m)^{r(m)-1} n^{1 + 1/r(m)}$ for all $m \ge 4$ and $n \ge 1$ requiring no external extremal theorems (Theorem 2), and an elementary sparse-regularity-free proof of the finite-$n$ bound $\operatorname{ex}(n, \mathcal{F}_5) \le \frac{1}{2} n^{3/2} + n$ for all $n \ge 1$ (Theorem 3(1)).

For completeness, we begin with the complement reduction (Proposition 1, following [TM26]): $f(n, k) = \binom{n}{2} - \operatorname{ex}(n, \mathcal{F}_{k+2})$, where
$$\mathcal{F}_m := \bigl\{ F : |V(F)| = m \text{ and } \delta(F) \ge 2 \bigr\}$$
is the family of all simple graphs on $m$ vertices with minimum degree at least $2$. For $k = 1$ ($m = 3$), $\mathcal{F}_3 = \{K_3\}$, so Mantel's theorem gives $f(n, 1) = \binom{n}{2} - \lfloor n^2/4 \rfloor$. For $k = 2$ ($m = 4$), every $4$-vertex graph with minimum degree at least $2$ contains $C_4$, so $\operatorname{ex}(n, \mathcal{F}_4) = \operatorname{ex}(n, C_4) = \bigl(\frac{1}{2} + o(1)\bigr) n^{3/2}$ [KST54, Bro66].

For $k \ge 3$ ($m \ge 5$), $\mathcal{F}_m$ is a genuinely composite degenerate family containing both non-bipartite and bipartite members, and a sharp parity dichotomy emerges:
- When $m = 2\ell$ is **even**, $C_{2\ell} \in \mathcal{F}_{2\ell}$ has girth $2\ell$, so $\operatorname{ex}(n, \mathcal{F}_{2\ell}) \le \operatorname{ex}(n, C_{2\ell}) = O_\ell(n^{1 + 1/\ell})$ [BS74, BJ17, BJ17e].
- When $m = 2\ell + 1$ is **odd**, $C_{2\ell + 1}$ is non-bipartite, so bipartite graphs cannot contain it; the tightest bipartite obstructions in $\mathcal{F}_{2\ell + 1}$ are bipartite theta graphs of girth $2 r(2\ell + 1) = 2 \lfloor (2\ell + 2)/3 \rfloor$, which is roughly $\frac{2}{3}$ of $2\ell$.

This $\frac{2}{3}$-factor drop in the bipartite girth threshold drives the universal exponent $1 + 1/r(m)$ (Theorem 2), the sharp $k = 3, 5$ and generalized-polygon bounds (Theorem 3), and the surprising non-monotonicity of $k \mapsto f(n, k)$, which oscillates downward by a polynomial power of $n$ at two-thirds of all even-to-odd transitions (Theorem 4).

### Notation

All graphs are finite and simple. For a graph $G$, $V(G)$ and $E(G)$ denote its vertex and edge sets, $e(G) = |E(G)|$, $N_G(v)$ and $\deg_G(v)$ (or $d(v)$) denote the neighborhood and degree of $v$, and $\delta(G)$ and $\Delta(G)$ denote the minimum and maximum degrees. For disjoint sets $X, Y \subseteq V(G)$, $G[X, Y]$ denotes the induced bipartite subgraph between $X$ and $Y$, and $e_G(X, Y) = e(G[X, Y])$. For a family $\mathcal{F}$ of graphs, $\operatorname{ex}(n, \mathcal{F})$ denotes the maximum number of edges in an $n$-vertex graph containing no member of $\mathcal{F}$ as a subgraph. For positive integers $a, b, c$ (at most one of which may equal $1$), the theta graph $\theta(a, b, c)$ consists of two pole vertices joined by three internally vertex-disjoint paths of lengths $a, b, c$; it has $a + b + c - 1$ vertices, minimum degree $2$, and cycles of lengths $a + b$, $a + c$, and $b + c$.

---

## 2. Exact Complement Reduction and Baseline Cases

**Proposition 1 (Complement Reduction; cf. [TM26, Theorem 4.5]).** *For all integers $n \ge k + 2 \ge 3$, setting $m := k + 2$,*
$$f(n, k) = \binom{n}{2} - \operatorname{ex}(n, \mathcal{F}_m).$$

*Proof.* Let $G$ be an $n$-vertex graph and $H = \overline{G}$ its complement, so $e(G) = \binom{n}{2} - e(H)$. For any subset $S \subseteq V(G)$ with $|S| = m = k + 2$ and any $v \in S$, we have $\deg_{G[S]}(v) + \deg_{H[S]}(v) = m - 1 = k + 1$. Consequently,
$$\Delta(G[S]) \ge k \iff \exists\, v \in S \text{ with } \deg_{G[S]}(v) \ge k \iff \exists\, v \in S \text{ with } \deg_{H[S]}(v) \le 1 \iff \delta(H[S]) \le 1.$$
Thus every $m$-vertex induced subgraph of $G$ has maximum degree at least $k$ if and only if $H$ contains no $m$-vertex *induced* subgraph of minimum degree at least $2$.

We observe that this induced-subgraph condition is identical to being $\mathcal{F}_m$-free in the ordinary subgraph sense: if $H$ contains any subgraph $F \in \mathcal{F}_m$, then the induced subgraph $H[V(F)]$ satisfies $|V(F)| = m$ and $\delta(H[V(F)]) \ge \delta(F) \ge 2$; conversely, every induced subgraph is a subgraph. Taking the minimum of $e(G) = \binom{n}{2} - e(H)$ over all valid $G$ yields $f(n, k) = \binom{n}{2} - \operatorname{ex}(n, \mathcal{F}_m)$. $\square$

**Corollary 2 (Baseline Cases $k = 1, 2$).**
1. For $k = 1$ ($m = 3$), $\mathcal{F}_3 = \{K_3\}$, so $f(n, 1) = \binom{n}{2} - \lfloor n^2/4 \rfloor$ for all $n \ge 3$.
2. For $k = 2$ ($m = 4$), every $F \in \mathcal{F}_4$ contains $C_4$ (if $F$ has a vertex $v$ of degree $2$, the fourth vertex is non-adjacent to $v$ and has degree at least $2$, so it must be adjacent to both neighbors of $v$, forming $C_4$; otherwise $F = K_4 \supseteq C_4$). Hence $\operatorname{ex}(n, \mathcal{F}_4) = \operatorname{ex}(n, C_4)$ and $f(n, 2) = \binom{n}{2} - \bigl(\frac{1}{2} + o(1)\bigr) n^{3/2}$ [KST54, Bro66].

---

## 3. Exact Bipartite Girth Threshold (Theorem 1)

For every integer $m \ge 4$, define
$$r(m) := \begin{cases} m / 2 & \text{if } m \text{ is even,} \\ \lfloor (m + 1) / 3 \rfloor & \text{if } m \text{ is odd.} \end{cases}$$

**Theorem 1 (Exact Bipartite Girth Threshold).** *Let $m \ge 4$ be an integer.*
1. *Every bipartite graph $F \in \mathcal{F}_m$ has girth at most $2 r(m)$.*
2. *There exists a bipartite graph $F \in \mathcal{F}_m$ of girth exactly $2 r(m)$.*
3. *In particular, every bipartite graph of girth at least $2 r(m) + 2$ is $\mathcal{F}_m$-free.*

*Proof.* Note first that every graph with minimum degree at least $2$ contains a cycle, and every cycle in a bipartite graph has even length at least $4$.

**Part 1 (Upper bound).** Let $F \in \mathcal{F}_m$ be bipartite with girth $g$ (an even integer $\ge 4$). If $m$ is even, any shortest cycle $C$ of $F$ has length $g \le |V(F)| = m = 2 r(m)$.

Now assume $m$ is odd ($m \ge 5$). Because $|V(F)| = m$ is odd, at least one connected component $F_0$ of $F$ has odd order $m_0 := |V(F_0)| \le m$; clearly $F_0$ is bipartite with $\delta(F_0) \ge 2$ and girth $g_0 \ge g$. Let $C$ be a shortest cycle in $F_0$, so $|V(C)| = g_0$ is even. Since $m_0$ is odd, $V(F_0) \setminus V(C) \neq \emptyset$. We distinguish two cases.

*Case 1:* There exists a path $P$ in $F_0$ of length $p \ge 1$ whose endpoints $u, v$ are distinct vertices of $C$, whose internal vertices lie outside $V(C)$, and whose edges are disjoint from $E(C)$. Let $a$ and $b$ be the lengths of the two $u$–$v$ paths along $C$, so $a + b = g_0$. The union $C \cup P$ is a theta graph $\theta(a, b, p)$ containing three cycles of lengths $a + b$, $a + p$, and $b + p$. By the minimality of $g_0$, each of these cycle lengths is at least $g_0$. Summing the three inequalities gives
$$3 g_0 \le (a + b) + (a + p) + (b + p) = 2(a + b + p).$$
On the other hand, $|V(C \cup P)| = a + b + (p - 1) \le m_0 \le m$, so $a + b + p \le m + 1$. Therefore $3 g \le 3 g_0 \le 2(m + 1)$, which gives $g/2 \le (m + 1)/3$. Since $g/2$ is an integer, $g/2 \le \lfloor (m + 1)/3 \rfloor = r(m)$, i.e., $g \le 2 r(m)$.

*Case 2:* No such path $P$ exists. Then $C$ is a block of $F_0$: any path in $F_0$ joining two vertices of $C$ without using edges of $C$ would yield such a path $P$. Because $F_0$ is connected and $V(F_0) \setminus V(C) \neq \emptyset$, the block-cut tree of $F_0$ has at least two blocks, so there exists a leaf-block $B \neq C$ of $F_0$, sharing a single cut-vertex $w$ with the rest of $F_0$. Every vertex of $B \setminus \{w\}$ has degree in $B$ equal to its degree in $F_0$, hence at least $2$. Therefore $B \neq K_2$, so $B$ is $2$-connected and contains a cycle $C'$ of length at least $g_0$. Since $B$ and $C$ are distinct blocks, $|V(C) \cap V(C')| \le 1$, so
$$m \ge m_0 \ge |V(C) \cup V(C')| \ge 2 g_0 - 1 \ge 2 g - 1.$$
Hence $g \le (m + 1)/2 < 2(m + 1)/3$, which again implies $g/2 \le \lfloor (m + 1)/3 \rfloor = r(m)$.

**Part 2 (Tightness).** If $m$ is even, $C_m \in \mathcal{F}_m$ is bipartite of girth $m = 2 r(m)$. If $m \ge 5$ is odd, we verify the three odd residue classes modulo $6$ (for integer $q \ge 1$):
- $m = 6q - 1$: $r(m) = 2q$; the graph $\theta(2q, 2q, 2q)$ has $6q - 1 = m$ vertices, all three path lengths even (hence bipartite), minimum degree $2$, and girth $2q + 2q = 4q = 2 r(m)$.
- $m = 6q + 1$: $r(m) = 2q$; the graph $\theta(2q, 2q, 2q + 2)$ has $6q + 1 = m$ vertices, is bipartite with minimum degree $2$, and has girth $2q + 2q = 4q = 2 r(m)$.
- $m = 6q + 3$: $r(m) = 2q + 1$; the graph $\theta(2q, 2q + 2, 2q + 2)$ has $6q + 3 = m$ vertices, is bipartite with minimum degree $2$, and has girth $2q + (2q + 2) = 4q + 2 = 2 r(m)$.

**Part 3.** Immediate from Part 1, since any $\mathcal{F}_m$-subgraph of a bipartite graph $H$ is bipartite and therefore contains a cycle of length at most $2 r(m)$. $\square$

---

## 4. Self-Contained Universal Upper Bound (Theorem 2)

For even $m = 2\ell$, $C_{2\ell} \in \mathcal{F}_{2\ell}$ already gives $\operatorname{ex}(n, \mathcal{F}_{2\ell}) \le \operatorname{ex}(n, C_{2\ell}) = O(\sqrt{\ell}\log \ell \cdot n^{1 + 1/\ell})$ via Bondy–Simonovits [BS74] and Bukh–Jiang [BJ17, BJ17e]. For odd $m \ge 5$, applying Liu–Yang [LY23, Theorem 1.3] to the three odd-order bipartite theta witnesses of Theorem 1 already yields $\operatorname{ex}(n, \mathcal{F}_m) = O_m(n^{1 + 1/r(m)})$ (and the threshold and orders were also recorded in [EPAD26]). Rather than appealing to external extremal results (such as [BS74, FS83, LY23]), we give a unified, completely self-contained proof with an explicit constant valid for every $m \ge 4$ and $n \ge 1$ using an inductive BFS layer-density bound on lowest common ancestors.

**Theorem 2 (Universal Upper Bound).** *For every integer $m \ge 4$, set $r := r(m)$ and $D_m := (8 m)^{r - 1}$. Then for every integer $n \ge 1$,*
$$\operatorname{ex}(n, \mathcal{F}_m) \le \max\!\bigl(12 D_m n,\; 2 (2 D_m)^{1 - 1/r} n^{1 + 1/r}\bigr) \le 12 (8 m)^{r - 1} n^{1 + 1/r}.$$
*Consequently, for every fixed $k \ge 2$ and all $n \ge k + 2$,*
$$f(n, k) \ge \binom{n}{2} - 12 (8k + 16)^{r(k+2) - 1} n^{1 + 1/r(k+2)}.$$

*Proof.* Let $H$ be an $n$-vertex $\mathcal{F}_m$-free graph. If $e(H) = 0$, the bound is trivial. Assume $e(H) \ge 1$. Pass to a bipartite subgraph $H_1 \subseteq H$ with $e(H_1) \ge e(H)/2$, and define $\delta := \lceil e(H)/(2n) \rceil \ge 1$. Iteratively delete vertices of degree at most $\delta - 1$ from $H_1$. Since at most $n(\delta - 1) < e(H)/2 \le e(H_1)$ edges are removed, this terminates in a nonempty bipartite subgraph $H_0 \subseteq H_1$ with $\delta(H_0) \ge \delta$ (and $H_0$ is $\mathcal{F}_m$-free).

If $\delta < 6 D_m$, then $e(H) \le 2 n \delta \le 12 D_m n$, and the bound holds. Assume henceforth that $\delta \ge 6 D_m$.

Fix an arbitrary vertex $u \in V(H_0)$ and let $T$ be a breadth-first search (BFS) tree rooted at $u$ spanning the connected component of $u$ in $H_0$. Let $L_i := \{v \in V(T) : \operatorname{dist}_{H_0}(u, v) = i\}$ be the $i$-th BFS layer ($i \ge 0$). Because $H_0$ is bipartite, each $L_i$ is an independent set, so every edge of $H_0$ incident to $L_i$ has its other endpoint in $L_{i - 1} \cup L_{i + 1}$.

Define $D_0 := 1$, and recursively for $h \ge 1$,
$$K_h := 2 D_{h - 1}, \qquad D_h := 4 m K_h = 8 m D_{h - 1} = (8 m)^h.$$
Note that $D_{r - 1} = D_m$.

**Lemma 2.1 (LCA-Recursion Layer-Density Lemma).** *For every $0 \le i \le r - 1$, every nonempty subset $X \subseteq L_i$ whose deepest common ancestor $v^* = \mathrm{LCA}_T(X)$ in $T$ lies at height $h^* := i - \operatorname{dist}_T(u, v^*) \in \{0, 1, \dots, i\}$ above $L_i$, and every subset $Y \subseteq L_{i + 1}$, the bipartite graph $B := H_0[X, Y]$ satisfies*
$$e(B) \le D_{h^*}(|X| + |Y|).$$

*Proof of Lemma 2.1.* We proceed by induction on $h^* \in \{0, 1, \dots, r - 1\}$.

*Base case ($h^* = 0$):* Since $v^*$ is an ancestor of every vertex in $X \subseteq L_i$ and lies in $L_i$, we have $X = \{v^*\}$, so $e(B) \le |Y| < 1 \cdot (|X| + |Y|) = D_0(|X| + |Y|)$.

*Inductive step ($1 \le h^* \le r - 1$):* Assume for contradiction that $e(B) > D_{h^*}(|X| + |Y|)$. Because $v^*$ is the deepest common ancestor of $X$ in $T$, the vertices of $X$ are distributed across the subtrees rooted at $s \ge 2$ distinct children $c_1, \dots, c_s$ of $v^*$ in $T$. Partition $X = C_1 \sqcup \dots \sqcup C_s$ accordingly, and call $\mathrm{col}(x) := \alpha$ the *color* of $x \in C_\alpha$. For each $\alpha$, $\mathrm{LCA}_T(C_\alpha)$ lies in the subtree rooted at $c_\alpha$, hence at height at most $h^* - 1$ above $L_i$.

For each $y \in Y$ and $\alpha \in \{1, \dots, s\}$, let $d_\alpha(y) := |N_B(y) \cap C_\alpha|$. Partition $E(B) = E_{\text{heavy}} \sqcup E_{\text{light}}$, placing an edge $xy$ ($x \in C_\alpha, y \in Y$) into $E_{\text{heavy}}$ if $d_\alpha(y) \ge K_{h^*}$, and into $E_{\text{light}}$ if $1 \le d_\alpha(y) < K_{h^*}$.

*Case A ($|E_{\text{heavy}}| \ge \frac{1}{2} e(B)$):* For each $\alpha$, let $Y_\alpha := \{y \in Y : d_\alpha(y) \ge K_{h^*}\}$ and $B_\alpha := H_0[C_\alpha, Y_\alpha]$. Then $\sum_{\alpha = 1}^s e(B_\alpha) = |E_{\text{heavy}}| \ge \frac{1}{2} e(B) > \frac{D_{h^*}}{2}(|X| + |Y|)$. Consequently $\sum_{\alpha = 1}^s |C_\alpha| = |X| < \frac{2}{D_{h^*}} |E_{\text{heavy}}|$. Moreover, every $y \in Y_\alpha$ contributes at least $K_{h^*}$ edges to $B_\alpha$, so $K_{h^*} |Y_\alpha| \le e(B_\alpha)$ and thus $\sum_{\alpha = 1}^s |Y_\alpha| \le \frac{1}{K_{h^*}} |E_{\text{heavy}}|$. Adding these estimates and using $m \ge 4$ yields
$$\sum_{\alpha = 1}^s (|C_\alpha| + |Y_\alpha|) < \left(\frac{2}{D_{h^*}} + \frac{1}{K_{h^*}}\right) |E_{\text{heavy}}| = \left(\frac{1}{2 m K_{h^*}} + \frac{1}{K_{h^*}}\right) |E_{\text{heavy}}| < \frac{2}{K_{h^*}} |E_{\text{heavy}}| = \frac{1}{D_{h^* - 1}} \sum_{\alpha = 1}^s e(B_\alpha).$$
By averaging, there exists $\alpha \in \{1, \dots, s\}$ with $e(B_\alpha) > D_{h^* - 1}(|C_\alpha| + |Y_\alpha|)$ (so $C_\alpha$ is nonempty), contradicting the induction hypothesis at height at most $h^* - 1$.

*Case B ($|E_{\text{light}}| \ge \frac{1}{2} e(B)$):* Construct a subgraph $B' \subseteq B$ by keeping, for each pair $(y, \alpha)$ with $1 \le d_\alpha(y) < K_{h^*}$, exactly one edge from $y$ to $C_\alpha$. Then every $y \in Y$ has all its $B'$-neighbors in pairwise distinct color classes, and
$$e(B') \ge \frac{|E_{\text{light}}|}{K_{h^*} - 1} > \frac{|E_{\text{light}}|}{K_{h^*}} \ge \frac{e(B)}{2 K_{h^*}} > \frac{D_{h^*}}{2 K_{h^*}}(|X| + |Y|) = 2 m (|X| + |Y|).$$
Iteratively delete vertices of degree at most $2m$ from $B'$. At most $2m(|X| + |Y|) < e(B')$ edges are deleted, leaving a nonempty bipartite subgraph $B'' \subseteq B'$ with parts $X'' \subseteq X$ and $Y'' \subseteq Y$ such that $\delta(B'') \ge 2m + 1$, and every $y \in Y''$ still has all its $B''$-neighbors in pairwise distinct color classes.

For each $w \in X''$, let $P_T(w)$ denote the unique path in $T$ from $v^*$ down to $w$. Then $P_T(w)$ has length $h^*$, satisfies $V(P_T(w)) \subseteq L_{i - h^*} \cup \dots \cup L_i$, meets $L_i$ exclusively at $\{w\}$, and is completely vertex-disjoint from $Y'' \subseteq L_{i + 1}$. Furthermore, if $\mathrm{col}(w_1) \neq \mathrm{col}(w_2)$, then $P_T(w_1)$ and $P_T(w_2)$ intersect solely at $v^*$. We now build a subgraph $F \in \mathcal{F}_m$ inside $H_0$:

- *Subcase B1 ($m = 2\ell$ even):* Here $r = \ell$ and $1 \le h^* \le \ell - 1$, so $t := \ell - h^* \ge 1$. Pick $w_0 \in X''$ and greedily construct a simple path $Q = (w_0, y_1, x_1, y_2, \dots, y_t, w_1)$ of length $2t$ in $B''$: at each intermediate step we avoid at most $t < 2m + 1$ previously visited vertices, and at the final step from $y_t \in Y''$ we choose $w_1 \in N_{B''}(y_t)$ avoiding both the $t$ visited vertices of $X''$ and the color $\mathrm{col}(w_0)$. Because all $B''$-neighbors of $y_t$ have pairwise distinct colors, at most one neighbor has color $\mathrm{col}(w_0)$, leaving at most $t + 1 \le \ell < 2m + 1$ forbidden neighbors; hence $w_1$ exists. Since $P_T(w_0)$ and $P_T(w_1)$ meet only at $v^*$ and meet $Q$ only at $\{w_0, w_1\}$, the union $P_T(w_0) \cup P_T(w_1) \cup Q$ is a simple cycle of length $2 h^* + 2 t = 2\ell = m$, contradicting $\mathcal{F}_m$-freeness.

- *Subcase B2 ($m \ge 5$ odd, $h^*$ odd):* Since $h^* \le r - 1 \le (m + 1)/3 - 1 = (m - 2)/3$, we have $3 h^* + 2 \le m$, and since $m$ and $h^*$ are both odd, $m - (3 h^* + 2)$ is even. Set $2 t := m - (3 h^* + 2) \ge 0$ (so $t \le (m - 5)/2$). Choose any $b_0 \in Y''$ and two distinct neighbors $w_0, w_1 \in N_{B''}(b_0)$; automatically $\mathrm{col}(w_0) \neq \mathrm{col}(w_1)$. Greedily extend from $b_0$ a simple path $Q = (b_0, x_1, y_1, \dots, x_t, y_t, w_2)$ of length $2t + 1$ in $B''$ (if $t = 0$, $y_0 = b_0$ and $Q = (b_0, w_2)$) avoiding $\{w_0, w_1\}$ and all previously visited vertices, and at the final step choosing $w_2 \in N_{B''}(y_t)$ with $\mathrm{col}(w_2) \notin \{\mathrm{col}(w_0), \mathrm{col}(w_1)\}$. Since all $B''$-neighbors of $y_t$ have pairwise distinct colors, at most $2$ neighbors are forbidden by color and at most $t + 2$ by prior visits, totaling at most $t + 4 \le (m + 3)/2 < 2m + 1$; hence $Q$ exists. The union
  $$F := P_T(w_0) \cup P_T(w_1) \cup P_T(w_2) \cup \{b_0 w_0, b_0 w_1\} \cup Q$$
  is a theta graph $\theta(h^* + 1, h^* + 1, h^* + 1 + 2t)$ with poles $v^*$ and $b_0$, minimum degree $2$, and $3 h^* + 2 + 2t = m$ vertices, contradicting $\mathcal{F}_m$-freeness.

- *Subcase B3 ($m \ge 5$ odd, $h^*$ even):* We check $3 h^* + 3 \le m$ across all three odd residues modulo $6$: if $m = 6q - 1$ or $6q + 1$, then $r = 2q$ and even $h^* \le 2q - 2$ gives $3 h^* + 3 \le 6q - 3 < m$; if $m = 6q + 3$, then $r = 2q + 1$ and even $h^* \le 2q$ gives $3 h^* + 3 \le 6q + 3 = m$. Since $m$ is odd and $h^*$ is even, $2t := m - (3 h^* + 3) \ge 0$ with $t \le (m - 9)/2$. Choose $w_0 \in X''$, two distinct neighbors $b_1, b_2 \in N_{B''}(w_0) \subseteq Y''$, and $w_1 \in N_{B''}(b_1) \setminus \{w_0\}$ (so $\mathrm{col}(w_1) \neq \mathrm{col}(w_0)$). Greedily extend from $b_2$ a simple path $Q = (b_2, x_1, y_1, \dots, x_t, y_t, w_2)$ of length $2t + 1$ in $B''$ avoiding $\{w_0, w_1, b_1\}$ and all prior vertices, with $\mathrm{col}(w_2) \notin \{\mathrm{col}(w_0), \mathrm{col}(w_1)\}$ (at most $t + 4 < 2m + 1$ forbidden choices at the final step). The union
  $$F := P_T(w_0) \cup P_T(w_1) \cup P_T(w_2) \cup \{w_0 b_1, b_1 w_1, w_0 b_2\} \cup Q$$
  is a theta graph $\theta(h^*, h^* + 2, h^* + 2 + 2t)$ with poles $v^*$ and $w_0$, minimum degree $2$, and $3 h^* + 3 + 2t = m$ vertices, again contradicting $\mathcal{F}_m$-freeness.

This completes the proof of Lemma 2.1. $\square$

*Completion of the proof of Theorem 2.* For every $1 \le i \le r - 1$, we have $e_{H_0}(L_i, L_{i + 1}) \le D_m(|L_i| + |L_{i + 1}|)$: this holds trivially if $L_i = \emptyset$, and otherwise follows from Lemma 2.1 applied to $X = L_i$ and $Y = L_{i + 1}$ (noting $h^* \le i \le r - 1$, so $D_{h^*} \le D_{r - 1} = D_m$). The same inequality also holds for $e_{H_0}(L_{i - 1}, L_i)$ (for $i = 1$, $e_{H_0}(L_0, L_1) = |L_1| \le D_m(|L_0| + |L_1|)$).

We prove by induction on $i \in \{1, \dots, r\}$ that $|L_i| \ge \bigl(\frac{\delta}{2 D_m}\bigr)^{i - 1} \delta$ (and hence $|L_i| \ge |L_{i - 1}|$, since $\delta \ge 6 D_m$). For $i = 1$, $|L_1| = \deg_{H_0}(u) \ge \delta \ge 6 D_m > 1 = |L_0|$. For $1 \le i \le r - 1$, summing degrees over $L_i$ gives
$$\delta |L_i| \le e_{H_0}(L_{i - 1}, L_i) + e_{H_0}(L_i, L_{i + 1}) \le D_m(|L_{i - 1}| + 2 |L_i| + |L_{i + 1}|) \le 3 D_m |L_i| + D_m |L_{i + 1}|.$$
Since $\delta \ge 6 D_m$, we have $\delta - 3 D_m \ge \delta/2$, so $|L_{i + 1}| \ge \frac{\delta}{2 D_m} |L_i| \ge 3 |L_i|$, completing the induction.

At $i = r$, we obtain $n \ge |L_r| \ge \delta^r / (2 D_m)^{r - 1}$, so $\delta \le (2 D_m)^{1 - 1/r} n^{1/r}$ and
$$e(H) \le 2 n \delta \le 2 (2 D_m)^{1 - 1/r} n^{1 + 1/r}.$$
Combining both regimes ($\delta < 6 D_m$ and $\delta \ge 6 D_m$) and noting $2 (2 D_m)^{1 - 1/r} < 4 D_m < 12 D_m$ proves Theorem 2. $\square$

---

## 5. Exact Asymptotics at $k = 3$, Sharp Bounds at $k = 5$, and Exact Orders at $k \in \{4, 7, 8, 13\}$

**Theorem 3.**
1. **($k = 3$, $m = 5$ — Elementary Finite-$n$ Bound and Exact Asymptotic.)** *For all $n \ge 1$, $\operatorname{ex}(n, \mathcal{F}_5) \le \frac{1}{2} n^{3/2} + n$ by an elementary sparse-regularity-free proof, matching the asymptotic*
   $$\operatorname{ex}(n, \mathcal{F}_5) = \left(\frac{1}{2} + o(1)\right) n^{3/2}, \qquad f(n, 3) = \binom{n}{2} - \left(\frac{1}{2} + o(1)\right) n^{3/2}$$
   *(which asymptotically also follows from [TM26] and [AKSV14, Theorem 1.5]). Using Füredi's bipartite construction [Fur96] and Baker–Harman–Pintz prime gaps [BHP01], $\operatorname{ex}(n, \mathcal{F}_5) \ge \frac{1}{2} n^{3/2} - O(n^{1.2625})$.*
2. **($k = 5$, $m = 7$ — Elementary Finite-$n$ Bound and Sharpened Asymptotic Upper Bound.)** *For all $n \ge 1$, $\operatorname{ex}(n, \mathcal{F}_7) \le \frac{1}{\sqrt{2}} n^{3/2} + \frac{11}{4} n$ via Lemma 3.1 and [KST54]. Combining Lemma 3.1 with [AKSV14, Theorem 1.5] sharpens the asymptotic upper coefficient from $1/\sqrt{2}$ to $1/2$:*
   $$\left(\frac{1}{2\sqrt{2}} - o(1)\right) n^{3/2} \le \binom{n}{2} - f(n, 5) \le \left(\frac{1}{2} + o(1)\right) n^{3/2}.$$
3. **($k \in \{4, 7, 8, 13\}$ — Exact Orders of Magnitude; cf. [EPAD26].)** *As $n \to \infty$,*
   $$\binom{n}{2} - f(n, k) = \Theta(n^{4/3}) \quad (k \in \{4, 7\}), \qquad \binom{n}{2} - f(n, k) = \Theta(n^{6/5}) \quad (k \in \{8, 13\}).$$

### 5.1 Proof of Theorem 3, Part 1 ($k = 3$, $m = 5$)

**Upper bound ($\operatorname{ex}(n, \mathcal{F}_5) \le \frac{1}{2} n^{3/2} + n$ for all $n \ge 1$).** Let $H$ be an $n$-vertex $\mathcal{F}_5$-free graph.

*Step 1 (Triangle-component elimination).* Let $H_\triangle \subseteq H$ be the subgraph formed by all edges belonging to at least one triangle $K_3$ in $H$. We claim that every connected component $C$ of $H_\triangle$ has $|V(C)| \le 4$. Suppose for contradiction that $|V(C)| \ge 5$, and fix a triangle $T_1 \subseteq C$. Since $C$ is connected and every edge lies in a triangle, some triangle $T_2 \subseteq C$ shares $1$ or $2$ vertices with $T_1$. If $|V(T_1) \cap V(T_2)| = 1$, then $T_1 \cup T_2$ is a $5$-vertex bowtie with minimum degree $2$, hence in $\mathcal{F}_5$, contradiction. Thus $|V(T_1) \cap V(T_2)| = 2$, so $U := T_1 \cup T_2$ has $4$ vertices and $\delta(U) \ge 2$. Since $|V(C)| \ge 5$, there is a triangle $T_3 \subseteq C$ sharing $1$ or $2$ vertices with $V(U)$. If $|V(T_3) \cap V(U)| = 2$, then $U \cup T_3$ has $5$ vertices and $\delta \ge 2$, contradiction. If $|V(T_3) \cap V(U)| = 1$, its unique intersection vertex $w$ lies in either $T_1$ or $T_2$, say $T_1$, and $T_1 \cup T_3$ is a $5$-vertex bowtie, contradiction.

Hence every nontrivial component $C$ of $H_\triangle$ has $|V(C)| \in \{3, 4\}$ (so $C$ is $K_3$, $K_4 - e$, or $K_4$). Deleting $1$ edge from each $K_3$ or $K_4 - e$ (the shared edge of $K_4 - e$), and deleting a matching of $2$ edges from each $K_4$ (leaving $C_4$), destroys all triangles while removing at most $\frac{1}{2}|V(C)|$ edges per component, hence at most $\frac{n}{2}$ edges in total. The resulting subgraph $H' \subseteq H$ satisfies $e(H') \ge e(H) - \frac{n}{2}$ and is $\{C_3, C_5, K_{2,3}\}$-free (since $C_5, K_{2,3} \in \mathcal{F}_5$).

*Step 2 (Disjoint second neighborhoods).* For each $u \in V(H')$, set $N_2(u) := \{w \in V(H') \setminus (\{u\} \cup N(u)) : N(u) \cap N(w) \neq \emptyset\}$ and $b(u) := |N_2(u)|$. For any edge $uv \in E(H')$, we claim $N_2(u) \cap N_2(v) = \emptyset$: if $w \in N_2(u) \cap N_2(v)$, choose $a \in N(u) \cap N(w)$ and $b \in N(v) \cap N(w)$. Because $H'$ is $C_3$-free and $uv \in E(H')$, $N(u) \cap N(v) = \emptyset$, so $a \neq b$; also $w \notin N(u) \cup N(v)$ implies $a \neq v$ and $b \neq u$. Thus $(u, a, w, b, v, u)$ is a $C_5$ in $H'$, contradiction. Therefore $b(u) + b(v) \le n$ for every $uv \in E(H')$.

*Step 3 (Pointwise $K_{2,3}$-bound).* Define $T(u) := \sum_{a \in N(u)} (d(a) - 1)$, where $d(x) = \deg_{H'}(x)$. Because $H'$ is triangle-free, every neighbor of $a \in N(u)$ other than $u$ lies in $N_2(u)$, so $T(u) = \sum_{w \in N_2(u)} |N(u) \cap N(w)|$. Since $H'$ is $K_{2,3}$-free, $|N(u) \cap N(w)| \le 2$ for every $w \in N_2(u)$, whence $T(u) \le 2 b(u)$. Thus $T(u) + T(v) \le 2(b(u) + b(v)) \le 2 n$ for every edge $uv \in E(H')$.

*Step 4 (Self-contained three-walk Blakley–Roy inequality).* Set $e := e(H')$. If $e = 0$, the desired bound is trivial; assume $e \ge 1$. Summing $T(u) + T(v) \le 2 n$ over all edges $uv \in E(H')$ yields
$$2 e n \ge \sum_{uv \in E(H')} (T(u) + T(v)) = \sum_{u \in V(H')} d(u) \sum_{a \in N(u)} (d(a) - 1) = \sum_{uv \in E(H')} 2 d(u) d(v) - \sum_{u \in V(H')} d(u)^2.$$
Because $H'$ is $K_{2,3}$-free, $\sum_{u \in V(H')} \binom{d(u)}{2} \le 2 \binom{n}{2} = n(n - 1)$, giving
$$\sum_{u \in V(H')} d(u)^2 = 2 \sum_{u \in V(H')} \binom{d(u)}{2} + 2 e \le 2 n^2 + 2 e.$$
To lower-bound $\sum_{uv \in E(H')} 2 d(u) d(v)$, let $V_+ := \{u \in V(H') : d(u) \ge 1\}$. By AM–GM on each edge,
$$\sum_{uv \in E(H')} \frac{2}{\sqrt{d(u) d(v)}} \le \sum_{uv \in E(H')} \left(\frac{1}{d(u)} + \frac{1}{d(v)}\right) = |V_+| \le n.$$
Applying Hölder's inequality with exponents $(3, 3/2)$ to $(d(u) d(v))^{1/3}$ and $(d(u) d(v))^{-1/3}$ yields
$$e = \sum_{uv \in E(H')} 1 \le \left(\sum_{uv \in E(H')} d(u) d(v)\right)^{1/3} \left(\sum_{uv \in E(H')} \frac{1}{\sqrt{d(u) d(v)}}\right)^{2/3} \le \left(\sum_{uv \in E(H')} d(u) d(v)\right)^{1/3} \left(\frac{n}{2}\right)^{2/3}.$$
Cubing and multiplying by $2$ recovers the three-walk Blakley–Roy inequality [BR65]: $\sum_{uv \in E(H')} 2 d(u) d(v) \ge 8 e^3 / n^2$. Substituting both bounds into the edge-sum inequality gives
$$8 e^3 \le 2 (n^3 + n^2) e + 2 n^4.$$
Consider $P(t) := 8 t^3 - 2(n^3 + n^2) t - 2 n^4$ on $[x_0, \infty)$, where $x_0 := \frac{1}{2} n^{3/2} + \frac{1}{2} n$. For all $t \ge x_0$,
$$P'(t) = 24 t^2 - 2(n^3 + n^2) \ge 6(n^{3/2} + n)^2 - 2(n^3 + n^2) = 4 n^3 + 12 n^{5/2} + 4 n^2 > 0,$$
and directly at $x_0$,
$$P(x_0) = (n^{3/2} + n)^3 - (n^3 + n^2)(n^{3/2} + n) - 2 n^4 = 2 n^{7/2} > 0$$
for every $n \ge 1$. Hence $e(H') < \frac{1}{2} n^{3/2} + \frac{1}{2} n$, and restoring at most $\frac{n}{2}$ deleted edges yields $e(H) \le \frac{1}{2} n^{3/2} + n$ for every $n \ge 1$.

**Lower bound ($\operatorname{ex}(n, \mathcal{F}_5) \ge \bigl(\frac{1}{2} - o(1)\bigr) n^{3/2}$).** Observe first that $K_{2,3}$ is the *unique* bipartite graph in $\mathcal{F}_5$: any $5$-vertex bipartite graph with $\delta \ge 2$ must have part sizes $(2, 3)$, and each of the $3$ vertices in the larger part must be adjacent to both vertices in the $2$-part. Thus every bipartite $K_{2,3}$-free graph is $\mathcal{F}_5$-free.

Following the algebraic construction of Füredi [Fur96], let $p$ be an odd prime and set $Q_p := (\mathbb{F}_p \times \mathbb{F}_p^*) / \{\pm 1\}$, where $(x, y) \sim (-x, -y)$. Each equivalence class has a unique representative with $y \in \{1, \dots, (p - 1)/2\}$, so $|Q_p| = p(p - 1)/2$. Define the bipartite graph $G_p$ on parts $A = Q_p \times \{0\}$ and $B = Q_p \times \{1\}$ (total order $N_p = p(p - 1)$), joining $[(x, y)] \in A$ to $[(a, b)] \in B$ whenever
$$x a + y b \equiv \pm 1 \pmod p.$$
For fixed $[(x, y)] \in A$, the two equations $x a + y b = \pm 1$ have $2p$ solutions $(a, b) \in \mathbb{F}_p^2$ (since $y \neq 0$). If $x = 0$, none have $b = 0$, giving $p$ neighbors in $B$; if $x \neq 0$, exactly two solutions ($a = \pm x^{-1}, b = 0$) have $b = 0$, giving $p - 1$ neighbors in $B$. Since $(p - 1)/2$ vertices of $A$ have $x = 0$ and $(p - 1)^2/2$ have $x \neq 0$,
$$e(G_p) = \frac{p - 1}{2} \cdot p + \frac{(p - 1)^2}{2} \cdot (p - 1) = \frac{p - 1}{2}(p^2 - p + 1).$$
To check $K_{2,3}$-freeness, by symmetry of $x a + y b \equiv \pm 1 \pmod p$ consider two distinct vertices $[(x_1, y_1)], [(x_2, y_2)] \in A$. A common neighbor $[(a, b)] \in B$ satisfies $x_1 a + y_1 b = \varepsilon_1$ and $x_2 a + y_2 b = \varepsilon_2$ for some $(\varepsilon_1, \varepsilon_2) \in \{\pm 1\}^2$. If $\det = x_1 y_2 - x_2 y_1 \neq 0$, each of the $4$ sign pairs yields a unique $(a, b) \in \mathbb{F}_p^2$, and opposite sign pairs yield opposite vectors $\pm(a, b)$ representing the same class in $Q_p$, giving at most $2$ common neighbors in $B$. If $\det = 0$, then $(x_2, y_2) = \lambda (x_1, y_1)$ for some $\lambda \in \mathbb{F}_p^* \setminus \{\pm 1\}$ (since the two classes are distinct), so $x_2 a + y_2 b = \pm \lambda \notin \{\pm 1\}$, yielding $0$ common neighbors. Thus $G_p$ is bipartite and $K_{2,3}$-free, hence $\mathcal{F}_5$-free.

For any $n \ge 6$, let $p$ be the largest odd prime with $p(p - 1) \le n$ and pad $G_p$ with $n - p(p - 1)$ isolated vertices. By the Prime Number Theorem, $p = (1 - o(1))\sqrt{n}$, so $e(G_p) = \bigl(\frac{1}{2} - o(1)\bigr) n^{3/2}$; using Baker–Harman–Pintz [BHP01] ($p_{i+1} - p_i = O(p_i^{0.525})$) yields $\sqrt{n} - p = O(n^{0.2625})$ and $e(G_p) = \frac{1}{2} n^{3/2} - O(n^{1.2625})$. $\square$

*Remark (Comparison of $k = 2$ and $k = 3$).* Both $k = 2$ and $k = 3$ satisfy $\binom{n}{2} - f(n, k) = \bigl(\frac{1}{2} + o(1)\bigr) n^{3/2}$, even though neither forbidden family dominates the other ($C_4 \in \mathcal{F}_4$ has no copy of $\mathcal{F}_5$, while $C_5 \in \mathcal{F}_5$ is $C_4$-free).

### 5.2 Proof of Theorem 3, Part 2 ($k = 5$, $m = 7$) and the $G^* \square K_2$ Obstruction

**Lemma 3.1 ($K_{2,3}$-Component Lemma for $\mathcal{F}_7$).** *Let $H$ be an $\mathcal{F}_7$-free graph, and let $H_{2,3} \subseteq H$ be the subgraph of all edges lying in at least one copy of $K_{2,3}$ in $H$. Then every connected component $C$ of $H_{2,3}$ has $|V(C)| \le 6$.*

*Proof.* First, we show that no two copies $K_1, K_2 \cong K_{2,3}$ in $H$ can share $s := |V(K_1) \cap V(K_2)| \in \{1, 2, 3\}$ vertices. Write the bipartition of $K_i$ as $(A_i, B_i)$ with $|A_i| = 2$, $|B_i| = 3$, and note that deleting any vertex $b \in B_i$ from $K_i$ leaves $K_i - b \cong C_4$, which still has minimum degree $2$:
- If $s = 3$: $K_1 \cup K_2$ has $5 + 5 - 3 = 7$ vertices and $\delta \ge 2$, contradiction.
- If $s = 2$: since $|B_2| = 3 > 2$, choose $b_2 \in B_2 \setminus V(K_1)$; then $K_1 \cup (K_2 - b_2)$ has $8 - 1 = 7$ vertices and $\delta \ge 2$, contradiction.
- If $s = 1$: choose $b_1 \in B_1 \setminus V(K_2)$ and $b_2 \in B_2 \setminus V(K_1)$; then $(K_1 - b_1) \cup (K_2 - b_2)$ is a union of two $C_4$'s sharing one vertex, giving $4 + 4 - 1 = 7$ vertices and $\delta \ge 2$, contradiction.

Now suppose for contradiction that some connected component $C$ of $H_{2,3}$ has $|V(C)| \ge 7$. Fix a copy $K_1 \subseteq C$. Since $C$ is connected and $|V(C)| \ge 7 > 5$, some copy $K_2 \subseteq C$ intersects $V(K_1)$ in $1 \le s \le 4$ vertices; by the preceding claim, $s = 4$. Thus $U := K_1 \cup K_2$ has $6$ vertices and $\delta(U) \ge 2$. Since $|V(C)| \ge 7$ and $C$ is connected, some copy $K_3 \subseteq C$ intersects $V(U)$ in $t \in \{1, 2, 3, 4\}$ vertices (if $t = 5$, $V(K_3) \subseteq V(U)$). If $t = 4$, then $U \cup K_3$ has $6 + 5 - 4 = 7$ vertices and $\delta \ge 2$, contradiction. If $t \in \{1, 2, 3\}$, then because $V(U) = V(K_1) \cup V(K_2)$, the intersection $V(K_3) \cap V(U)$ is nonempty of size $t \le 3$, so at least one $i \in \{1, 2\}$ satisfies $1 \le |V(K_3) \cap V(K_i)| \le t \le 3$, contradicting our first claim applied to $(K_i, K_3)$. $\square$

*Proof of Theorem 3, Part 2.* Let $H$ be an $n$-vertex $\mathcal{F}_7$-free graph. By Lemma 3.1, every nontrivial connected component $C$ of $H_{2,3}$ has $|V(C)| \in \{5, 6\}$, hence at most $\binom{5}{2} = 10 = 2 \cdot 5$ or $\binom{6}{2} = 15 = \frac{5}{2} \cdot 6$ edges. Deleting all edges of $H_{2,3}$ removes at most $\frac{5}{2} n$ edges and leaves a subgraph $H' \subseteq H$ that is $K_{2,3}$-free and remains $C_7$-free (since $C_7 \in \mathcal{F}_7$).

For the explicit finite-$n$ upper bound, Kővári–Sós–Turán [KST54] with $\bar{d} = 2 e(H') / n$ gives
$$n \cdot \frac{\bar{d}(\bar{d} - 1)}{2} \le \sum_{v \in V(H')} \binom{d_{H'}(v)}{2} \le 2 \binom{n}{2} = n(n - 1),$$
so $(\bar{d} - \frac{1}{2})^2 \le 2 n - \frac{7}{4} < 2 n$, giving $\bar{d} < \sqrt{2 n} + \frac{1}{2}$ and $e(H') < \frac{1}{\sqrt{2}} n^{3/2} + \frac{1}{4} n$. Adding back at most $\frac{5}{2} n$ edges gives $\operatorname{ex}(n, \mathcal{F}_7) \le \frac{1}{\sqrt{2}} n^{3/2} + \frac{11}{4} n$ for all $n \ge 1$.

For the sharpened asymptotic upper bound, since $H'$ is $\{K_{2,3}, C_7\}$-free, applying Theorem 1.5 of Allen, Keevash, Sudakov, and Verstraëte [AKSV14] (with $s = 2, t = 3$, and odd cycle length $7 \ge 5$) directly yields
$$e(H') \le \operatorname{ex}(n, \{K_{2,3}, C_7\}) = \left(\sqrt{2}\left(\frac{1}{2}\right)^{3/2} + o(1)\right) n^{3/2} = \left(\frac{1}{2} + o(1)\right) n^{3/2}.$$
Restoring the at most $\frac{5}{2} n = o(n^{3/2})$ deleted edges gives $\operatorname{ex}(n, \mathcal{F}_7) \le \bigl(\frac{1}{2} + o(1)\bigr) n^{3/2}$.

For the lower bound, for any prime $q$, the point-line incidence graph $I(\mathrm{PG}(2, q))$ of the projective plane of order $q$ is bipartite on $N_q = 2(q^2 + q + 1)$ vertices, $(q + 1)$-regular with $(q + 1)(q^2 + q + 1)$ edges, and has girth $6 > 4 = 2 r(7)$, hence is $\mathcal{F}_7$-free by Theorem 1. Taking the largest prime $q$ with $N_q \le n$ and adding isolated vertices gives $\operatorname{ex}(n, \mathcal{F}_7) \ge \bigl(\frac{1}{2\sqrt{2}} - o(1)\bigr) n^{3/2}$. $\square$

**Proposition 3.2 (Cartesian-Product Obstruction to $C_4$-Component Elimination for $\mathcal{F}_7$).** *For any bipartite graph $G^*$ of girth at least $6$ with no isolated vertices ($\delta(G^*) \ge 1$), the Cartesian product $H := G^* \square K_2$ is bipartite and $\mathcal{F}_7$-free, yet every edge of $H$ lies in a $4$-cycle (so the $C_4$-edge subgraph equals all of $H$). Taking $G^* = I(\mathrm{PG}(2, q))$ yields $n$-vertex $\mathcal{F}_7$-free graphs with $\bigl(\frac{1}{4} - o(1)\bigr) n^{3/2}$ edges in which the $C_4$-edge subgraph is connected and spans the entire graph.*

*Proof.* Write $H = G^* \square K_2$ as two copies $G_1, G_2$ of $G^*$ joined by a matching $v \leftrightarrow v'$. Clearly $H$ is bipartite, and every edge $uv \in E(G_1)$ determines the $4$-cycle $(u, v, v', u', u)$, which covers $uv$, $u'v'$, $uu'$, and $vv'$; since $\delta(G^*) \ge 1$, every vertex $u \in V(G_1)$ is incident to some edge $uv \in E(G_1)$, so every matching edge $uu'$ is covered as well.

Suppose for contradiction that $S = S_1 \sqcup S_2$ ($S_i \subseteq V(G_i)$) has $|S| = 7$ and $\delta(H[S]) \ge 2$. Without loss of generality $|S_2| \le |S_1|$, so $|S_2| \in \{0, 1, 2, 3\}$. Note that every $v \in S_i$ has at most one neighbor in the opposite copy (its twin), so $\delta(G_i[S_i]) \ge 1$, and any vertex of $S_i$ without its twin in $S_{3-i}$ has degree at least $2$ in $G_i[S_i]$. Moreover, because $G^*$ is bipartite of girth at least $6$, every subgraph of $G^*$ on at most $5$ vertices is a forest.
- $|S_2| = 0$: impossible, since $G_1 \cong G^*$ is $\mathcal{F}_7$-free by Theorem 1.
- $|S_2| = 1$: the unique vertex of $S_2$ has degree $0$ in $S_2$ and at most $1$ neighbor in $S_1$, contradiction.
- $|S_2| = 2$: both vertices of $S_2$ must be adjacent to each other and to their twins in $S_1$; write $S_2 = \{u', v'\}$ with $u'v' \in E(G_2)$ and $u, v \in S_1$ (so $uv \in E(G_1[S_1])$). Now $G_1[S_1]$ is a $5$-vertex forest (hence at most $4$ edges and degree sum at most $8$) in which the $3$ vertices of $S_1 \setminus \{u, v\}$ each have degree at least $2$ and $u, v$ each have degree at least $1$. Thus the degree sum is exactly $8$, forcing $G_1[S_1]$ to be a $5$-vertex path $P_5$ whose leaves are $u$ and $v$. This is impossible since $uv \in E(G_1[S_1])$ and the leaves of $P_5$ are non-adjacent.
- $|S_2| = 3$: since $G_2[S_2]$ is a $3$-vertex forest with minimum degree at least $1$, it must be a path $P_3$. Meanwhile, $G_1[S_1]$ is a $4$-vertex forest with $\delta(G_1[S_1]) \ge 1$ containing at least one vertex without its twin in $S_2$ (hence of degree at least $2$ in $G_1[S_1]$), leaving only $K_{1,3}$ or $P_4$. If $G_1[S_1] \cong K_{1,3}$, its $3$ leaves must all have their twins in $S_2$, forcing those $3$ leaves to induce $P_3$ in $G_1$ and creating triangles, impossible. If $G_1[S_1] \cong P_4 = (p_1, p_2, p_3, p_4)$, girth $\ge 6$ ensures $P_4$ is induced in $G_1$, and both leaves $p_1, p_4$ must have their twins in $S_2$. Let $q'$ be the third vertex of $S_2$ (with twin $q \in V(G_1)$):
  - If $q \in S_1$ (so $q' \in \{p_2', p_3'\}$), then the twins $\{p_1, p_4, q\}$ of $S_2$ induce $K_2 + K_1$ in $G_1$, contradicting $G_2[S_2] \cong P_3$.
  - If $q \notin S_1$, then $q'$ has no twin in $S_1$, so $\deg_{G_2[S_2]}(q') \ge 2$. Since $G_2[S_2] \cong P_3$, $q'$ must be the center of $P_3$ and hence adjacent to both $p_1'$ and $p_4'$ in $G_2$. By $G_2 \cong G_1$, $q$ is adjacent to both $p_1$ and $p_4$ in $G_1$, forming the $5$-cycle $(p_1, p_2, p_3, p_4, q, p_1)$ in $G_1$, contradicting girth $\ge 6$ (and bipartiteness) of $G^*$.

Finally, for $G^* = I(\mathrm{PG}(2, q))$, $H$ has $N_q = 4(q^2 + q + 1)$ vertices and $(2q + 4)(q^2 + q + 1) = \bigl(\frac{1}{4} + o(1)\bigr) N_q^{3/2}$ edges. $\square$

Proposition 3.2 explains why the *whole-component deletion* strategy that succeeds for $K_{2,3}$ in Lemma 3.1 cannot be applied directly to the subgraph formed by all $C_4$-edges of an $\mathcal{F}_7$-free graph (even though deleting only the vertical matching of $G^* \square K_2$ removes every $C_4$ in $O(n)$ edge deletions); closing the remaining $\sqrt{2}$ constant gap between $\frac{1}{2\sqrt{2}}$ and $\frac{1}{2}$ in Theorem 3(2) therefore requires a finer $C_4$-hitting or structural argument.

### 5.3 Proof of Theorem 3, Part 3 ($k \in \{4, 7, 8, 13\}$)

By Theorem 2, since $r(6) = r(9) = 3$ and $r(10) = r(15) = 5$, we have $\operatorname{ex}(n, \mathcal{F}_m) = O(n^{4/3})$ for $m \in \{6, 9\}$ ($k \in \{4, 7\}$) and $\operatorname{ex}(n, \mathcal{F}_m) = O(n^{6/5})$ for $m \in \{10, 15\}$ ($k \in \{8, 13\}$).

For the matching lower bounds, we invoke Benson's classical algebraic incidence graphs [Ben66] for every prime $q$:
- The bipartite incidence graph of the generalized quadrangle $\mathrm{GQ}(q, q)$ has $2(q + 1)(q^2 + 1)$ vertices, is $(q + 1)$-regular (hence $(q + 1)^2(q^2 + 1)$ edges), and has girth $8 > 6 = 2 r(6) = 2 r(9)$. By Theorem 1, it is both $\mathcal{F}_6$-free and $\mathcal{F}_9$-free, yielding $\operatorname{ex}(n, \mathcal{F}_m) \ge \bigl(2^{-4/3} - o(1)\bigr) n^{4/3}$ for $m \in \{6, 9\}$.
- The bipartite incidence graph of the generalized hexagon $\mathrm{GH}(q, q)$ has $2(q + 1)(q^4 + q^2 + 1)$ vertices, is $(q + 1)$-regular (hence $(q + 1)^2(q^4 + q^2 + 1)$ edges), and has girth $12 > 10 = 2 r(10) = 2 r(15)$. By Theorem 1, it is both $\mathcal{F}_{10}$-free and $\mathcal{F}_{15}$-free, yielding $\operatorname{ex}(n, \mathcal{F}_m) \ge \bigl(2^{-6/5} - o(1)\bigr) n^{6/5}$ for $m \in \{10, 15\}$. $\square$

---

## 6. Infinite Polynomial Parity Oscillations (Theorem 4)

A natural intuition for $f(n, k)$ might expect $f(n, k)$ to behave monotonically in $k$ for fixed $k$ and large $n$. Theorem 4 shows that the opposite is true on an infinite density-$\frac{2}{3}$ set of even-to-odd transitions: $k \mapsto f(n, k)$ undergoes strict polynomial oscillations of order $\Omega_\ell(n^{1 + 1/(\ell - 1)})$.

**Theorem 4 (Infinite Polynomial Parity Oscillations).**
1. *(Unconditional.)* *For every integer $\ell \ge 3$ with $\ell \not\equiv 2 \pmod 3$, there exists a constant $c_\ell > 0$ such that for all sufficiently large $n$,*
   $$\operatorname{ex}(n, \mathcal{F}_{2\ell + 1}) \ge c_\ell\, n^{1 + \frac{1}{\ell - 1}},$$
   *and consequently $k = 2\ell - 1$ is a strict polynomial local minimum of $k \mapsto f(n, k)$:*
   $$\min\!\bigl(f(n, 2\ell - 2),\; f(n, 2\ell)\bigr) - f(n, 2\ell - 1) = \Omega_\ell\!\left(n^{1 + \frac{1}{\ell - 1}}\right) \longrightarrow +\infty \qquad (n \to \infty).$$
   *(In particular, this holds for $k = 5, 7, 11, 13, 17, 19, \dots$.)*
2. *(Conditional on Erdős's Girth Conjecture [Erd64, GP26].)* *If for every integer $s \ge 2$ there exist $n$-vertex bipartite graphs of girth at least $2s + 2$ with $\Omega_s(n^{1 + 1/s})$ edges, then for every fixed $k \ge 2$,*
   $$\binom{n}{2} - f(n, k) = \Theta_k\!\left(n^{1 + 1/r(k+2)}\right),$$
   *and the strict polynomial local minimum at $k = 2\ell - 1$ extends to every integer $\ell \ge 3$ with amplitude $\Theta_\ell\!\bigl(n^{1 + 1/\lfloor (2\ell + 2)/3 \rfloor}\bigr)$.*

*Proof.* **Part 1.** Fix $\ell \ge 3$ with $\ell \not\equiv 2 \pmod 3$, and set $s := r(2\ell + 1) = \lfloor (2\ell + 2)/3 \rfloor \ge 2$. By Theorem 1, every bipartite graph of girth at least $2s + 2$ is $\mathcal{F}_{2\ell + 1}$-free.

Set $\kappa := 2s - 3$, which is an odd positive integer, and $t := \lfloor (\kappa + 2)/4 \rfloor = \lfloor (2s - 1)/4 \rfloor$. By the theorem of Lazebnik, Ustimenko, and Woldar [LUW95, Proposition 2.1, Theorem 3.2, and Corollary 3.3], for every prime power $q$ there exists a bipartite, $q$-regular graph $CD(\kappa, q)$ (taking $D(1, q) := D(2, q)$, which has $2 q^2$ vertices and girth at least $6$, when $\kappa = 1$) of girth at least $\kappa + 5 = 2s + 2$ and order $v$ satisfying
$$1 \le v \le 2 q^{d(s)}, \qquad d(s) := \kappa - t + 1,$$
with $e(CD(\kappa, q)) = v q / 2$. Evaluating $d(s)$ by parity of $s$:
- If $s = 2a$ is even ($a \ge 1$): $\kappa = 4a - 3$, $t = a - 1$, so $d(s) = 3a - 1 = (3s - 2)/2$.
- If $s = 2a + 1$ is odd ($a \ge 1$): $\kappa = 4a - 1$, $t = a$, so $d(s) = 3a = (3s - 3)/2$.

Now substitute $s = \lfloor (2\ell + 2)/3 \rfloor$ for the two residue classes $\ell \not\equiv 2 \pmod 3$:
- If $\ell = 3q$ ($q \ge 1$): $s = 2q$ (even), so $d(s) = (6q - 2)/2 = 3q - 1 = \ell - 1$.
- If $\ell = 3q + 1$ ($q \ge 1$): $s = 2q + 1$ (odd), so $d(s) = (6q + 3 - 3)/2 = 3q = \ell - 1$.

In both cases, **$d(s) = \ell - 1$ identically!**

To pass from $CD(\kappa, q)$ to every integer $n \ge 2 \cdot 2^{\ell - 1}$, choose the largest prime $q$ such that $2 q^{\ell - 1} \le n$. By Bertrand's postulate, $2(2q)^{\ell - 1} > n$, so $q > \frac{1}{2}(n/2)^{1/(\ell - 1)}$. Since $v = |V(CD(\kappa, q))| \le 2 q^{\ell - 1} \le n$, set $j := \lfloor n / v \rfloor \ge 1$ and let $H$ be the disjoint union of $j$ copies of $CD(\kappa, q)$ together with $n - j v$ isolated vertices. Observe that $j v > n/2$ (if $j = 1$ then $v > n/2$; if $j \ge 2$ then $jv = \frac{j}{j+1}(j+1)v > \frac{2}{3}n > \frac{n}{2}$). Because $H$ is a disjoint union of copies of $CD(\kappa, q)$ and isolated vertices, $H$ is bipartite of girth at least $2s + 2$, hence $\mathcal{F}_{2\ell + 1}$-free, and has
$$e(H) = j \cdot \frac{v q}{2} > \frac{n q}{4} > \frac{1}{8 \cdot 2^{1/(\ell - 1)}}\, n^{1 + \frac{1}{\ell - 1}}$$
edges.

Meanwhile, by Theorem 2 (or Bondy–Simonovits [BS74]), the two neighboring even parameters $2\ell$ and $2\ell + 2$ satisfy
$$\operatorname{ex}(n, \mathcal{F}_{2\ell}) = O_\ell\!\left(n^{1 + \frac{1}{\ell}}\right), \qquad \operatorname{ex}(n, \mathcal{F}_{2\ell + 2}) = O_\ell\!\left(n^{1 + \frac{1}{\ell + 1}}\right).$$
By Proposition 1,
$$\min\!\bigl(f(n, 2\ell - 2),\; f(n, 2\ell)\bigr) - f(n, 2\ell - 1) = \operatorname{ex}(n, \mathcal{F}_{2\ell + 1}) - \max\!\bigl(\operatorname{ex}(n, \mathcal{F}_{2\ell}),\; \operatorname{ex}(n, \mathcal{F}_{2\ell + 2})\bigr) = \Omega_\ell\!\left(n^{1 + \frac{1}{\ell - 1}}\right).$$

*(Note: when $\ell = 3q + 2$, $s = 2q + 2$ is even and $d(s) = 3q + 2 = \ell$, so [LUW95] matches the even-case exponent $1 + 1/\ell$ rather than strictly beating it. Also, at $\ell = 7$, Benson's $\mathrm{GH}(q, q)$ gives the even stronger exponent $6/5 > 7/6 = 1 + 1/6$.)*

**Part 2.** Immediate from Proposition 1, Theorem 1(3), and Theorem 2, noting that for every $\ell \ge 3$, $r(2\ell + 1) = \lfloor (2\ell + 2)/3 \rfloor < \ell = r(2\ell) < \ell + 1 = r(2\ell + 2)$. $\square$

---

## 7. Exact Computational Verification Summary

The standalone verification script `src/verify_erdos614.py` uses Python standard library modules only, zero floating-point arithmetic, zero true-division operators, and zero `assert` statements. It independently verifies:

1. **Complement Equivalence (Proposition 1):** Exhaustive evaluation over all $2^{\binom{n}{2}}$ labeled graphs for $n \in \{3, 4, 5, 6\}$ and every $1 \le k \le n - 2$, confirming $f(n, k) + \operatorname{ex}(n, \mathcal{F}_{k+2}) = \binom{n}{2}$ and producing the exact small values:
   - $n = 3$: $(f, \operatorname{ex}) = (1, 2)$ for $k = 1$;
   - $n = 4$: $(f, \operatorname{ex}) = (2, 4)$ for $k = 1, 2$;
   - $n = 5$: $(4, 6)$ for $k = 1, 2$ and $(3, 7)$ for $k = 3$;
   - $n = 6$: $(6, 9)$ for $k = 1$, $(8, 7)$ for $k = 2$, $(7, 8)$ for $k = 3$, and $(4, 11)$ for $k = 4$.
2. **Bipartite Girth Threshold (Theorem 1):** Explicit construction and BFS girth verification of the tight witnesses ($C_m$ and $\theta$-graphs) for all $4 \le m \le 40$, plus exhaustive verification across all bipartite graphs of minimum degree at least $2$ on $m \in \{4, 5, 6, 7\}$ vertices (confirming maximum girths $4, 4, 6, 4$).
3. **LCA-Recursion and Layer-Growth Integer Algebra (Theorem 2):** Exact integer verification of the closed-form recurrence $D_h = (8m)^h = 4 m K_h$, the Case A inequality $(2 K_h + D_h) D_{h-1} < D_h K_h$, the Subcase B1–B3 parity-split and forbidden-count inequalities across all $706$ pairs $(m, h^*)$ with $4 \le m \le 60$ and $1 \le h^* \le r(m) - 1$, and the layer-growth threshold inequalities ($\delta_0 - 3 D_m \ge \delta_0/2$ at $\delta_0 = 6 D_m$ and $2(2 D_m)^{1 - 1/r} < 4 D_m < 12 D_m$) for all $4 \le m \le 60$.
4. **Füredi Construction and Cubic Bound (Theorem 3, Part 1):** Explicit construction of $G_p$ for $p \in \{3, 5, 7, 11, 13, 17\}$ confirming exact order $p(p - 1)$, exact edge count $\frac{p - 1}{2}(p^2 - p + 1)$, symmetric biadjacency matrix, and maximum codegree $2$ (hence $K_{2,3}$-free and $\mathcal{F}_5$-free), together with exact integer verification of the cubic threshold $e \le \frac{1}{2} n^{3/2} + \frac{1}{2} n$ for $1 \le n \le 500$.
5. **$K_{2,3}$-Component Lemma (Lemma 3.1):** Exhaustive verification of all $120$ pair-overlap configurations ($s \in \{1, 2, 3\}$) and all $15{,}928$ triple-overlap extensions across the $44$ six-vertex unions ($t \in \{1, 2, 3, 4\}$), finding an $\mathcal{F}_7$-subgraph in every single case ($0$ counterexamples).
6. **Cartesian-Product Obstruction (Proposition 3.2):** Explicit construction of $I(\mathrm{PG}(2, 2)) \square K_2$ ($28$ vertices, $56$ edges), confirming bipartiteness, girth $4$, that every edge belongs to a $C_4$, and via exact backtracking that no $7$-vertex subset induces a subgraph of minimum degree at least $2$.
7. **LUW95 Exponent-Denominator Identity (Theorem 4):** Exact integer verification for all $3 \le \ell \le 300$ confirming that the [LUW95] exponent denominator satisfies $d(r(2\ell + 1)) = \ell - 1 < \ell$ for all $199$ values with $\ell \not\equiv 2 \pmod 3$ (strictly beating both adjacent even-case upper-bound denominators $\ell$ and $\ell + 1$) and $d(r(2\ell + 1)) = \ell$ for all $99$ values with $\ell \equiv 2 \pmod 3$ (matching the even-case upper-bound benchmark $\ell$, leaving the comparison for $f$ undecided).

---

## References

- **[AKSV14]** P. Allen, P. Keevash, B. Sudakov, and J. Verstraëte, *Turán numbers of bipartite graphs plus an odd cycle*, Journal of Combinatorial Theory, Series B **106** (2014), 134–162. DOI: `10.1016/j.jctb.2014.01.007`.
- **[Ben66]** C. T. Benson, *Minimal regular graphs of girths eight and twelve*, Canadian Journal of Mathematics **18** (1966), 1091–1094. DOI: `10.4153/CJM-1966-109-8`.
- **[BHP01]** R. C. Baker, G. Harman, and J. Pintz, *The difference between consecutive primes, II*, Proceedings of the London Mathematical Society **83** (2001), 532–562. DOI: `10.1112/plms/83.3.532`.
- **[BJ17]** B. Bukh and Z. Jiang, *A bound on the number of edges in graphs without an even cycle*, Combinatorics, Probability and Computing **26** (2017), 1–15. DOI: `10.1017/S0963548316000134`.
- **[BJ17e]** B. Bukh and Z. Jiang, *Erratum for ‘A bound on the number of edges in graphs without an even cycle’*, Combinatorics, Probability and Computing **26** (2017), no. 6, 952–953. DOI: `10.1017/S0963548317000396`.
- **[BR65]** G. R. Blakley and P. Roy, *A Hölder type inequality for symmetric matrices with nonnegative entries*, Proceedings of the American Mathematical Society **16** (1965), 1244–1245. DOI: `10.1090/S0002-9939-1965-0184950-9`.
- **[Bro66]** W. G. Brown, *On graphs that do not contain a Thomsen graph*, Canadian Mathematical Bulletin **9** (1966), 281–285. DOI: `10.4153/CMB-1966-036-2`.
- **[BS74]** J. A. Bondy and M. Simonovits, *Cycles of even length in graphs*, Journal of Combinatorial Theory, Series B **16** (1974), 97–105. DOI: `10.1016/0095-8956(74)90052-5`.
- **[EPAD26]** *Erdős Problem a Day* (maintained by P. White), *Erdős #614: Induced min-degree Turán near the diagonal (in progress)* (heading: *#614: Round 3 — the near-diagonal regime (ERSS 1996 + Pikhurko–Thomason 2002), and an unconditional floor under the fixed-k story*), online working note, July 27, 2026, `https://erdosproblemaday.com/day/614-induced-min-degree-turan`.
- **[Erd64]** P. Erdős, *Extremal problems in graph theory*, in Theory of Graphs and its Applications (Proc. Sympos. Smolenice, 1963), Publishing House of the Czechoslovak Academy of Sciences, Prague, 1964, pp. 29–36.
- **[ERSS96]** P. Erdős, T. J. Reid, R. H. Schelp, and W. Staton, *Sizes of graphs with induced subgraphs of large maximum degree*, Discrete Mathematics **158** (1996), 283–286. DOI: `10.1016/0012-365X(95)00008-K`.
- **[FS83]** R. J. Faudree and M. Simonovits, *On a class of degenerate extremal graph problems*, Combinatorica **3** (1983), 83–93. DOI: `10.1007/BF02579343`.
- **[Fur96]** Z. Füredi, *New asymptotics for bipartite Turán numbers*, Journal of Combinatorial Theory, Series A **75** (1996), 141–144. DOI: `10.1006/jcta.1996.0067`.
- **[GP26]** D. Gerbner and C. Palmer, *Survey of generalized Turán problems — counting subgraphs*, The Electronic Journal of Combinatorics (2026), Dynamic Survey #DS27. DOI: `10.37236/14563`.
- **[KST54]** T. Kővári, V. T. Sós, and P. Turán, *On a problem of K. Zarankiewicz*, Colloquium Mathematicum **3** (1954), 50–57. DOI: `10.4064/cm-3-1-50-57`.
- **[LUW95]** F. Lazebnik, V. A. Ustimenko, and A. J. Woldar, *A new series of dense graphs of high girth*, Bulletin of the American Mathematical Society **32** (1995), 73–79. DOI: `10.1090/S0273-0979-1995-00569-0`.
- **[LY23]** X.-C. Liu and X. Yang, *On the Turán number of generalized theta graphs*, SIAM Journal on Discrete Mathematics **37** (2023), no. 2, 1237–1251. DOI: `10.1137/21M1408439`.
- **[PT02]** O. Pikhurko and A. Thomason, *Disjoint subgraphs of large maximum degree*, Discrete Mathematics **248** (2002), 125–141. DOI: `10.1016/S0012-365X(01)00190-X`.
- **[TM26]** Q. Tang (with Ma), *Erdős Problem #614: a Turán-type reformulation*, note and repository, January 7, 2026, `https://github.com/QuanyuTang/erdos-614-turan-reduction`.
