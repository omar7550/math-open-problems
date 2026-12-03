# Cycle–Odd-Wheel Ramsey Numbers for the Nine-Vertex Wheel: $R(C_n, W_9) = 2n - 1$ for All $n > 9$

## Abstract

For graphs $G_1$ and $G_2$, the Ramsey number $R(G_1, G_2)$ is the smallest positive integer $N$ such that every graph $G$ of order $N$ contains $G_1$ or its complement $\overline{G}$ contains $G_2$. Let $C_n$ denote the cycle of order $n$ and $W_s = K_1 + C_{s-1}$ the wheel of order $s$. Surahmat conjectured (as recorded in Radziszowski's *Small Ramsey Numbers* survey, §4.3(j)) that for every odd $s = 2k + 1 \ge 5$ and every $n > s$, $R(C_n, W_s) = 2n - 1$. Chen, Cheng, Miao, and Ng (2009) proved this formula for all $n \ge 3k + 1$; for $W_9 = K_1 + C_8$ ($k = 4$), this left precisely three open cases in the surveyed range $n > 9$: $n \in \{10, 11, 12\}$.

We establish all three remaining exact values:
$$R(C_{12}, W_9) = 23, \qquad R(C_{11}, W_9) = 21, \qquad R(C_{10}, W_9) = 19.$$
Combined with Chen, Cheng, Miao, and Ng (2009), this proves $R(C_n, W_9) = 2n - 1$ for every $n \ge 10$, completely settling the surveyed conjecture ($n > 9$) for $W_9$ (under the broader $n \ge 2k$ formulation of Surahmat, Baskoro, and Tomescu (2008), $n = 8$ was proved by Shao and Jiang (2026) and $n = 9$ remains open). All proofs are purely combinatorial and self-contained, built around a strengthened blue-wheel cut dichotomy, a sharp bipartite $C_8$ lemma on $(4, 10)$ that forces 14-vertex $(C_{11}, C_8)$-free graphs to be bipartite, and local cycle–neighborhood König separations. An accompanying standalone script independently verifies the finite structural lemmas 2.3(1) (for $m = 5, \dots, 9$), 2.3(2), 2.3(4), 2.3(5), and 2.4, observation (O1) of Lemma 2.5, the lower-bound constructions, the forbidden-distance orbit classifications, and the $79$ explicit chord, bridge, and small-component witnesses in Lemmas 2.3(4)–(5) and Sections 3–5.

---

## 1. Introduction

Let $C_n$ denote the cycle on $n$ vertices and $W_s = K_1 + C_{s-1}$ denote the wheel on $s$ vertices (a universal hub joined to a rim cycle $C_{s-1}$). Throughout this paper, we follow the vertex-order convention $W_s = K_1 + C_{s-1}$ (so $W_9 = K_1 + C_8$ has $9$ vertices and rim $C_8$; in the rim-order convention used by some authors this graph is denoted $W_8$).

For odd wheels $W_{2k+1}$ ($k \ge 2$), the disjoint union $2K_{n-1}$ on $2n - 2$ vertices contains no $C_n$, while its complement $K_{n-1, n-1}$ is bipartite and hence triangle-free, so it contains no $W_{2k+1}$. Thus
$$R(C_n, W_{2k+1}) \ge 2n - 1 \qquad \text{for all } n \ge 3,\ k \ge 2.$$
Surahmat [Sur06] conjectured (as recorded in Radziszowski's *Small Ramsey Numbers* survey [Rad26, §4.3(j)]) that equality holds for all $n > 2k + 1$:

> **Conjecture (Surahmat [Sur06]; [Rad26, §4.3(j)]).** For every integer $k \ge 2$ and every integer $n \ge 2k + 2$,
> $$R(C_n, W_{2k+1}) = 2n - 1.$$

(Surahmat, Baskoro, and Tomescu [SBT08] also formulated the broader range $n \ge 2k$ for $k \ge 2$ except $(n, k) = (4, 2)$.)

For $k = 2$ ($W_5$), the formula was established for all $n \ge 5$ by Surahmat, Baskoro, and Broersma [SBB04]. For general $k \ge 2$, Surahmat, Baskoro, and Tomescu [SBT06] proved $R(C_n, W_{2k+1}) = 2n - 1$ for $n \ge 5k - 1$, and Chen, Cheng, Miao, and Ng [CCMN09] improved this to $n \ge 3k + 1$. (An earlier 2009 revision of Radziszowski's survey briefly quoted a wider range $n \ge 3k - 1$ from an unpublished manuscript of [CCMN09], which was also repeated in a summary table by Luo, Liang, and Li [LLL12], before subsequent revisions through [Rad26, §4.3(j)] recorded the published theorem $n \ge 3k + 1$.) For $k = 3$ ($W_7$), [CCMN09] settled $n \ge 10$, and the remaining cases $R(C_8, W_7) = 15$ and $R(C_9, W_7) = 17$ were recently proved by Shao and Jiang [SJ26] (who also established $R(C_8, W_9) = 15$, $R(C_{14}, W_{11}) = 27$, and $R(C_{15}, W_{11}) = 29$). For all $k \ge 2$, Zhang, Broersma, and Chen [ZBC15] obtained $R(C_n, W_{2k+1}) = 2n - 1$ for all $n \ge 2k + 502$ (improving [CCMN09] for $k \ge 502$), and Zhang and Chen [ZC26, Lemma 3.7] gave the general upper bounds $R(C_{10}, W_9) \le 22$ and $R(C_{12}, W_9) \le 27$.

For the nine-vertex wheel $W_9 = K_1 + C_8$ ($k = 4$), the published theorem of [CCMN09] establishes $R(C_n, W_9) = 2n - 1$ for all $n \ge 13$, leaving the three cases $n = 10, 11, 12$ open in the surveyed range $n > 9$. Our main result resolves all three with self-contained proofs.

> **Main Theorem.**
> 1. **Theorem 1.** $R(C_{12}, W_9) = 23$.
> 2. **Theorem 2.** $R(C_{11}, W_9) = 21$.
> 3. **Theorem 3.** $R(C_{10}, W_9) = 19$.
>
> Consequently, $R(C_n, W_9) = 2n - 1$ for every integer $n \ge 10$, completely resolving the surveyed conjecture ($n > 9$, [Rad26, §4.3(j)]) for $W_9$. Under the broader $n \ge 2k$ range of [SBT08], $n = 8$ was proved in [SJ26] and $R(C_9, W_9)$ remains open.

### Notation and Conventions

All graphs are finite and simple. Given a graph $G = (V, E)$, we refer to edges of $G$ as **red** edges and edges of the complement $\overline{G}$ as **blue** edges. We say $G$ is **$(C_n, W_9)$-free** if $G$ contains no red $C_n$ and $\overline{G}$ contains no blue $W_9$ (equivalently, for every $v \in V(G)$, the blue neighborhood $N_{\overline{G}}(v)$ induces no blue $C_8$). We write $P_\ell$ for a path on $\ell$ vertices (length $\ell - 1$), $d_G(v)$ and $N_G(v)$ for the red degree and red neighborhood of $v$, $\delta(G)$ for the minimum red degree, $\alpha(G)$ for the independence number of $G$, $\kappa(G)$ for the vertex connectivity of $G$, $c(G)$ for the circumference (length of a longest cycle) of $G$, and $\nu(H)$ for the matching number of a graph $H$. A graph of order $m$ is **panconnected** if for every pair of distinct vertices $u, v$ and every integer $\ell$ with $d_G(u, v) + 1 \le \ell \le m$, there is a $(u, v)$-path of order $\ell$.

---

## 2. Preliminaries and Structural Lemmas

We invoke the following standard results from extremal and Hamiltonian graph theory.

- **Theorem A (Dirac [Dir52]).** Let $G$ be a graph of order $m \ge 3$. If $\delta(G) \ge m/2$, then $G$ is Hamiltonian. If $G$ is $2$-connected, then $c(G) \ge \min\{m, 2\delta(G)\}$.
- **Theorem B (Ore [Ore63]).** Every graph $G$ of order $m \ge 3$ with $\delta(G) \ge (m+1)/2$ is Hamilton-connected (contains a Hamilton path $P_m$ between every pair of distinct vertices).
- **Theorem C (Bondy [Bon71]).** Every graph $G$ of order $m \ge 3$ with $\delta(G) \ge m/2$ is either pancyclic (contains $C_\ell$ for all $3 \le \ell \le m$) or isomorphic to $K_{m/2, m/2}$. In particular, if $\delta(G) > m/2$, then $G$ is pancyclic.
- **Theorem D (Williamson [Wil77]).** Every graph $G$ of order $m \ge 4$ with $\delta(G) \ge (m+2)/2$ is panconnected. Since $\delta(G) \ge (m+2)/2$ implies every nonadjacent pair has at least four common neighbors, $\operatorname{diam}(G) \le 2$; hence between every pair of distinct vertices there exists a path of every vertex order $\ell \in \{3, 4, \dots, m\}$.
- **Theorem E (Brandt–Faudree–Goddard [BFG98, Theorem 1.7]).** Every nonbipartite graph $G$ of order $N$ with $\delta(G) \ge (N+2)/3$ is weakly pancyclic with girth at most $4$; that is, $G$ contains $C_\ell$ for every $4 \le \ell \le c(G)$.
- **Theorem F (Rosta [Ros73]; Faudree–Schelp [FS74]).** For cycle–cycle Ramsey numbers:
  $$R(C_{12}, C_8) = 15, \quad R(C_{11}, C_8) = 15, \quad R(C_{10}, C_8) = 13, \quad R(C_8, C_8) = 11.$$

We now prove the self-contained structural lemmas that power all three theorems.

### Lemma 2.1 (Blue-Wheel Cut Dichotomy)
Let $G$ be a graph whose complement $\overline{G}$ contains no $W_9$, and let $A, B \subseteq V(G)$ be disjoint vertex sets with no red edges between $A$ and $B$.
1. If $|B| \ge 4$, then $\delta(G[A]) \ge |A| - 4$.
2. If $|B| \ge 5$ and $\delta(G[A]) \le |A| - 4$, then $\overline{G}[B]$ has at most one edge; equivalently, $G[B] \in \{K_{|B|}, K_{|B|} - e\}$.
3. If $G - S$ has $r \ge 3$ connected components $C_1, \dots, C_r$ ordered by $|C_1| \ge |C_2| \ge \dots \ge |C_r| \ge 3$ with $\sum_{i=1}^r |C_i| \ge 15$, then $r = 3$ and $|C_2| \le 3$.

*Proof.*
(1) If some $a \in A$ has four blue neighbors $a_1, a_2, a_3, a_4 \in A$, then inside $N_{\overline{G}}(a)$ the set $\{a_1, a_2, a_3, a_4\}$ and any four vertices of $B$ form a blue $K_{4, 4} \supset C_8$, yielding a blue $W_9$ with hub $a$. Hence every $a \in A$ has at most $3$ blue neighbors in $A$, so $\delta(G[A]) \ge (|A| - 1) - 3 = |A| - 4$.

(2) Suppose some $a_0 \in A$ has red degree at most $|A| - 4$ in $G[A]$, so $a_0$ has at least three blue neighbors $a_1, a_2, a_3 \in A$. Inside $N_{\overline{G}}(a_0)$, every edge between $\{a_1, a_2, a_3\}$ and $B$ is blue. Since $|B| \ge 5$:
- If $\overline{G}[B]$ contains a blue $P_3 = b_1 b_2 b_3$, pick two more vertices $b_4, b_5 \in B$; then $a_1 b_1 b_2 b_3 a_2 b_4 a_3 b_5 a_1$ is a blue $C_8$ in $N_{\overline{G}}(a_0)$, giving a blue $W_9$ with hub $a_0$.
- If $\overline{G}[B]$ contains a blue $2K_2 = \{b_1 b_2, b_3 b_4\}$, pick a fifth vertex $b_5 \in B$; then $a_1 b_1 b_2 a_2 b_3 b_4 a_3 b_5 a_1$ is a blue $C_8$ in $N_{\overline{G}}(a_0)$, giving a blue $W_9$ with hub $a_0$.

A graph with no $P_3$ and no $2K_2$ has at most one edge (any two edges either share a vertex or are disjoint). Hence $G[B] \in \{K_{|B|}, K_{|B|} - e\}$.

(3) If $|C_2| \ge 4$, then $|C_1| \ge |C_2| \ge 4$; for any $u \in C_3$, $N_{\overline{G}}(u)$ contains the blue complete bipartite graph between $C_1$ and $C_2$, which contains $K_{4, 4} \supset C_8$, giving a blue $W_9$ with hub $u$. If $r = 4$, then $\sum_{i=1}^4 |C_i| \ge 15$ forces $|C_1| \ge \lceil 15/4 \rceil = 4$ and $|C_2| + |C_3| \ge 6 \ge 4$, so any $u \in C_4$ sees a blue $K_{4, 6} \supset C_8$ between $C_1$ and $C_2 \cup C_3$. If $r \ge 5$, then $|C_1| + |C_2| \ge 6$ and $|C_3| + |C_4| \ge 6$, so any $u \in C_5$ sees a blue $K_{6, 6} \supset C_8$ between $C_1 \cup C_2$ and $C_3 \cup C_4$. $\square$

### Lemma 2.2 (Minimum Degree Upper Bound)
Let $n \in \{10, 11, 12\}$ and $N = 2n - 1$. If $G$ is a $(C_n, W_9)$-free graph of order $N$, then $\delta(G) \le n - 4$.

*Proof.*
Suppose for contradiction that $\delta(G) \ge n - 3$ (i.e., $\delta \ge 9, 8, 7$ for $N = 23, 21, 19$, respectively). Observe that in all three cases, $n - 3 \ge (N + 2)/3$:
$$9 \ge \frac{25}{3}, \qquad 8 \ge \frac{23}{3}, \qquad 7 \ge \frac{21}{3}.$$
First, $G$ cannot be bipartite: any bipartition of $N = 2n - 1$ vertices has a part of size at least $n \ge 10$, which induces a blue $K_{10} \supset W_9$.

- **Case 1: $G$ is disconnected.** Every component has order at least $\delta(G) + 1 \ge n - 2$. Since $3(n - 2) = 3n - 6 > 2n - 1$ for $n \ge 10$, $G$ has exactly two components $A, B$ with $|A| \ge |B| \ge n - 2$ and $|A| + |B| = 2n - 1$, so $n \le |A| \le n + 1$. Since $\delta(G[A]) \ge n - 3 > (n + 1)/2 \ge |A|/2$, Theorem C implies $G[A]$ is pancyclic and hence contains $C_n$.
- **Case 2: $G$ has a cut-vertex $x$.** Every component of $G - x$ has order at least $\delta(G) \ge n - 3$. Since $3(n - 3) + 1 = 3n - 8 > 2n - 1$ for $n \ge 10$, $G - x$ has two components $A, B$ with $|A| \ge |B| \ge n - 3$ and $|A| + |B| = 2n - 2$. Thus $n - 1 \le |A| \le n + 1$ and $\delta(G[A]) \ge n - 4$.
  - If $|A| \ge n$, then $\delta(G[A]) \ge n - 4 > (n + 1)/2 \ge |A|/2$ (for $n \ge 10$), so $G[A]$ is pancyclic by Theorem C and contains $C_n$.
  - If $|A| = |B| = n - 1$, then both $G[A]$ and $G[B]$ have minimum degree at least $n - 4 \ge n/2 = (|A| + 1)/2$ (for $n \in \{10, 11, 12\}$: $6 \ge 5, 7 \ge 5.5, 8 \ge 6$), so both are Hamilton-connected by Theorem B. Since $d_G(x) \ge n - 3 \ge 7$, $x$ has at least $4$ neighbors in one component, say $a_1, a_2 \in A$; a Hamilton $(a_1, a_2)$-path in $G[A]$ together with $x$ forms a red $C_n$.
- **Case 3: $G$ is $2$-connected.** By Theorem A, $c(G) \ge \min\{N, 2(n - 3)\} = 2n - 6 \ge n$ (for $n \ge 10$). Since $G$ is nonbipartite and $\delta(G) \ge (N + 2)/3$, Theorem E implies $G$ contains $C_\ell$ for all $4 \le \ell \le c(G)$, and in particular $C_n$.

Every case yields a contradiction, so $\delta(G) \le n - 4$. $\square$

### Lemma 2.3 (Small-Graph Path Lemmas)
1. For every $m \ge 5$, the graph $K_m - e$ is panconnected: between every pair of distinct vertices $u, v$, there is a $(u, v)$-path of every order $\ell \in \{3, 4, \dots, m\}$.
2. Every $7$-vertex graph $H$ with $\delta(H) \ge 4$ contains a $P_5$ between every pair of distinct vertices $u, v$.
3. Every $9$-vertex graph $H$ with $\delta(H) \ge 5$ contains either a $P_4$ or a $P_5$ between every pair of distinct vertices $u, v$.
4. Let $H$ be an $8$-vertex graph containing a Hamilton cycle $C_8 = c_0 c_1 \dots c_7 c_0$ such that $\delta(H - c_0) \ge 3$. Then for every $y \in V(H) \setminus \{c_0\}$, $H$ contains a $(c_0, y)$-path of order $4$, $5$, or $6$.
5. Let $Q$ be a $6$-vertex graph with $\delta(Q) \ge 3$, and let $B = \{v\} \vee Q$. Then between every pair of distinct vertices $q_1, q_2 \in V(Q)$, $B$ contains a $P_5$.

*Proof.*
(1) For $m \ge 6$, $\delta(K_m - e) = m - 2 \ge (m + 2)/2$, so Theorem D applies directly. For $m = 5$, let $e = pq$ be the missing edge and let $u \neq v$. For $\ell = 3$, since $|V \setminus \{u, v\}| = 3$, pick $w \in V \setminus \{u, v, p, q\}$ to get $u w v$. For $\ell \in \{4, 5\}$: if $\{p, q\} = \{u, v\}$, any ordering of $\ell - 2$ internal vertices works; if $p = u$ and $q \neq v$, place $q$ immediately before $v$ (nonadjacent to $u$ on the path since $\ell \ge 4$); if $\{p, q\} \cap \{u, v\} = \emptyset$, let $r$ be the fifth vertex—then $u p r v$ is a $P_4$ and $u p r q v$ is a $P_5$.

(2) Let $R = V(H) \setminus \{u, v\}$ ($|R| = 5$). Since $\Delta(\overline{H}) \le 2$, the sets $A_u = N_H(u) \cap R$ and $A_v = N_H(v) \cap R$ each have size at least $3$, and $\Delta(\overline{H}[R]) \le 2$. Every $5$-vertex graph with maximum degree at most $2$ is a subgraph of $C_5$, $K_3 \cup K_2$, or $C_4 \cup K_1$, so $H[R]$ contains $C_5$, $K_{2, 3}$, or $K_{1, 4}$ (the star centered at the isolated vertex of $C_4 \cup K_1$).
- If $H[R] \supseteq C_5$, the distance-$2$ graph on $C_5$ is isomorphic to $C_5$ itself; any $3$-subset $A_u$ of $C_5$ has at least $4$ neighbors in this distance-$2$ graph, which must intersect $A_v$ ($4 + 3 > 5$). Thus there exist $x \in A_u$ and $z \in A_v$ at distance $2$ on $C_5$ with common neighbor $y \in R$, giving $u x y z v = P_5$.
- If $H[R] \supseteq K_{2, 3}$ with parts $P_2$ ($|P_2| = 2$) and $P_3$ ($|P_3| = 3$), then $|A_u|, |A_v| \ge 3$ ensures both meet $P_3$. If there exist distinct $x \in A_u \cap P_3$ and $z \in A_v \cap P_3$, any $y \in P_2$ gives $u x y z v = P_5$. Otherwise $A_u \cap P_3 = A_v \cap P_3$ is a single vertex, forcing $P_2 \subseteq A_u \cap A_v$; taking $P_2 = \{x, z\}$ and any $y \in P_3$ gives $u x y z v = P_5$.
- If $H[R] \supseteq K_{1, 4}$ with center $c$, then $|A_u \setminus \{c\}| \ge 2$ and $|A_v \setminus \{c\}| \ge 2$, so we may pick distinct $x \in A_u \setminus \{c\}$ and $z \in A_v \setminus \{c\}$, giving $u x c z v = P_5$.

(3) Pick $x \in N_H(u) \setminus \{v\}$ (at least $4$ choices). If $(N_H(x) \cap N_H(v)) \setminus \{u\} \neq \emptyset$, picking $y$ in it gives $u x y v = P_4$. Otherwise $X_0 = N_H(x) \setminus \{u, v\}$ and $Y_0 = N_H(v) \setminus \{u, x\}$ are disjoint subsets of the $6$-vertex set $V(H) \setminus \{u, v, x\}$, each of size at least $3$; hence $|X_0| = |Y_0| = 3$ and $X_0 \sqcup Y_0 = V(H) \setminus \{u, v, x\}$ (with $uv, xv \in E(H)$). Since $d_H(u) \ge 5$, $u$ has at least $3$ neighbors in $X_0 \cup Y_0$.
- If $u$ has a neighbor $y' \in Y_0$: if $y'$ has a neighbor $y'' \in Y_0$, then $u y' y'' v = P_4$. Otherwise, since $y' \notin N_H(x)$ and $d_H(y') \ge 5$, $y'$ must be adjacent to all five vertices of $\{u, v\} \cup X_0$; picking any $x_1 \in X_0$ gives $u x x_1 y' v = P_5$.
- If $u$ has no neighbor in $Y_0$, then $X_0 \subseteq N_H(u)$. Any $x_1 \in X_0$ has $d_H(x_1) \ge 5$ and $x_1 v \notin E(H)$, so $x_1$ has at most $4$ neighbors outside $Y_0$ and hence has a neighbor $y_1 \in Y_0$, giving $u x_1 y_1 v = P_4$.

(4) For $y \in \{c_3, c_4, c_5\}$, the arcs of $C_8$ already give paths of order $4, 5, 6$. By symmetry of $C_8$, it remains to check $y \in \{c_1, c_2\}$.
- For $y = c_1$: since $d_{H - c_0}(c_1) \ge 3$, $c_1$ has at least two neighbors in $\{c_3, c_4, c_5, c_6, c_7\}$. Edges $c_1 c_6$, $c_1 c_5$, or $c_1 c_4$ give $c_0 c_7 c_6 c_1$ ($P_4$), $c_0 c_7 c_6 c_5 c_1$ ($P_5$), or $c_0 c_7 c_6 c_5 c_4 c_1$ ($P_6$). Otherwise $N_{H - c_0}(c_1) = \{c_2, c_3, c_7\}$. Now $d_{H - c_0}(c_7) \ge 3$ forces $c_7$ to have a neighbor in $\{c_2, c_3, c_4, c_5\}$, yielding $c_0 c_7 c_2 c_1$ ($P_4$), $c_0 c_7 c_3 c_2 c_1$ ($P_5$), $c_0 c_7 c_4 c_3 c_2 c_1$ ($P_6$), or $c_0 c_7 c_5 c_4 c_3 c_1$ ($P_6$).
- For $y = c_2$: since $d_{H - c_0}(c_2) \ge 3$, $c_2$ has a neighbor in $\{c_4, c_5, c_6, c_7\}$. Edges $c_2 c_6$, $c_2 c_5$, or $c_2 c_4$ give $c_0 c_7 c_6 c_2$ ($P_4$), $c_0 c_7 c_6 c_5 c_2$ ($P_5$), or $c_0 c_7 c_6 c_5 c_4 c_2$ ($P_6$). Otherwise $N_{H - c_0}(c_2) = \{c_1, c_3, c_7\}$. Then $d_{H - c_0}(c_7) \ge 3$: an edge from $c_7$ to $c_3, c_4,$ or $c_5$ yields $c_0 c_7 c_3 c_2$ ($P_4$), $c_0 c_7 c_4 c_3 c_2$ ($P_5$), or $c_0 c_7 c_5 c_4 c_3 c_2$ ($P_6$). Otherwise $N_{H - c_0}(c_7) = \{c_1, c_2, c_6\}$; then $d_{H - c_0}(c_1) \ge 3$ forces $c_1$ to have a neighbor in $\{c_3, c_4, c_5, c_6\}$, yielding $c_0 c_7 c_1 c_3 c_2$ ($P_5$), $c_0 c_7 c_1 c_4 c_3 c_2$ ($P_6$), $c_0 c_7 c_6 c_5 c_1 c_2$ ($P_6$), or $c_0 c_7 c_6 c_1 c_2$ ($P_5$).

(5) By Theorem A, $Q$ has a Hamilton cycle $q_0 q_1 q_2 q_3 q_4 q_5 q_0$. Up to symmetry, two distinct vertices of $Q$ are $(q_0, q_1)$, $(q_0, q_2)$, or $(q_0, q_3)$; the paths $q_0 q_5 q_4 v q_1$, $q_0 q_5 q_4 v q_2$, and $q_0 q_1 q_2 v q_3$ are all $P_5$'s in $B$. $\square$

### Lemma 2.4 (Bipartite $C_8$ Lemma on $(4, 10)$)
Let $F$ be a bipartite graph with parts $R = \{r_1, r_2, r_3, r_4\}$ and $V$ ($|V| = 10$) such that $B_i := N_F(r_i)$ satisfies $|B_i| \ge 5$ for each $i \in \{1, 2, 3, 4\}$. If $F$ contains no $C_8$, then at least one of the following holds:
- **(A)** There is a nontrivial bipartition $R = R_1 \sqcup R_2$ ($|R_1|, |R_2| \ge 1$) such that $|N_F(R_1) \cap N_F(R_2)| \le 1$.
- **(B)** There is a $5$-subset $X \subset V$ such that, after relabeling $R$, $B_1 = B_2 = X$ and $B_3 = V \setminus X$.

*Proof.*
Suppose neither (A) nor (B) holds; we construct a $C_8$ in $F$. Note that if $B_i \cap B_j = \emptyset$, then $|B_i| = |B_j| = 5$ and $B_j = V \setminus B_i$; since (B) fails, no vertex of $R$ can be disjoint from two others, so the disjointness pairs on $R$ form a matching of size at most $2$.

Let $k = \max_{i < j} |B_i \cap B_j|$. Double counting pairs in $R$ sharing a vertex in $V$ gives
$$\sum_{1 \le i < j \le 4} |B_i \cap B_j| = \sum_{v \in V} \binom{d_F(v)}{2} \ge 10 \binom{2}{2} = 10,$$
since $\sum_{v \in V} d_F(v) \ge 20$ and $x \mapsto \binom{x}{2}$ is convex. Thus $k \ge \lceil 10/6 \rceil = 2$.

- **Case 1: $k = 2$.** Let $n_d = |\{v \in V : d_F(v) = d\}|$. Since $\sum_{v \in V} d_F(v) \ge 20$ and $\sum_{v \in V} \binom{d_F(v)}{2} = \sum_{i<j} |B_i \cap B_j| \le 6 \cdot 2 = 12$, we have
  $$n_0 + n_3 + 3n_4 = \sum_{v \in V} \frac{(d_F(v) - 1)(d_F(v) - 2)}{2} = \sum_{v \in V} \binom{d_F(v)}{2} - \sum_{v \in V} d_F(v) + 10 \le 12 - 20 + 10 = 2.$$
  Hence $n_4 = 0$ and $n_3 \in \{0, 1, 2\}$.
  - If $n_3 = 0$: then $n_1 + 2n_2 \ge 20$ with $n_0 + n_1 + n_2 = 10$ forces $n_2 = 10$, so every $v \in V$ has $d_F(v) = 2$ and the six intersections $B_i \cap B_j$ are pairwise disjoint. At most one can be empty (else the sum is at most $4 \cdot 2 = 8 < 10$), so the non-empty pairs on $R$ contain a $4$-cycle $(i, j, p, q)$, giving a $C_8$.
  - If $n_3 = 1$ (say $v_1 \in B_1 \cap B_2 \cap B_3$): then $n_1 + 2n_2 + 3 \ge 20$ and $n_0 + n_1 + n_2 = 9$ yield $n_2 \ge 8$. The six pairwise-disjoint sets $S_{ij} := (B_i \cap B_j) \setminus \{v_1\}$ satisfy $|S_{12}|, |S_{13}|, |S_{23}| \le 1$ and $|S_{14}|, |S_{24}|, |S_{34}| \le 2$ (total capacity $9$). Since $\sum |S_{ij}| = n_2 \ge 8$, all three of $S_{14}, S_{24}, S_{34}$ are nonempty and at least two of $S_{12}, S_{13}, S_{23}$ are nonempty (WLOG $S_{23} \neq \emptyset$). Picking $x_{23} \in S_{23}, x_{34} \in S_{34}, x_{14} \in S_{14}$ yields the $C_8$: $r_1 v_1 r_2 x_{23} r_3 x_{34} r_4 x_{14} r_1$.
  - If $n_3 = 2$: equality in $n_0 + n_3 \le 2$ forces $n_0 = 0$, $\sum_{v \in V} d_F(v) = 20$, and $|B_i \cap B_j| = 2$ for all six pairs. Let $v_1, v_2$ be the two degree-$3$ vertices and $S_{ij} := (B_i \cap B_j) \setminus \{v_1, v_2\}$ (pairwise disjoint). If $v_1, v_2$ have the same neighborhood in $R$, WLOG $\{r_1, r_2, r_3\}$, then $|S_{14}| = |S_{34}| = 2$, giving $r_1 v_1 r_2 v_2 r_3 x_{34} r_4 x_{14} r_1 = C_8$. If they have distinct triples, WLOG $\{r_1, r_2, r_3\}$ and $\{r_1, r_2, r_4\}$, then $|S_{13}| = 1$ and $|S_{34}| = 2$, giving $r_1 v_1 r_2 v_2 r_4 x_{34} r_3 x_{13} r_1 = C_8$.

- **Case 2: $k \ge 3$.** Relabel so that $|B_1 \cap B_2| = k \ge 3$. Let $R_1 = \{r_1, r_2\}$, $R_2 = \{r_3, r_4\}$, $A = B_1 \cup B_2$, and $U = A \cap (B_3 \cup B_4)$. Since (A) fails, $|U| \ge 2$.
  - **Subcase 2.1: $|B_3 \cap B_4| = 0$.** (Note: this argument uses only $B_3 \cap B_4 = \emptyset$ and not $|B_1 \cap B_2| \ge 3$.) Then $B_3 \sqcup B_4 = V$ ($|B_3| = |B_4| = 5$). In cyclic order $(1, 3, 2, 4)$, because $B_3$ and $B_4$ are disjoint, a $C_8$ exists unless either $(B_1 \cap B_3, B_2 \cap B_3)$ or $(B_1 \cap B_4, B_2 \cap B_4)$ fails to have a system of distinct representatives. Failure on $B_3$ means either some $B_i \cap B_3 = \emptyset$ (giving (B), since $B_3$ is already disjoint from $B_4$), or $B_1 \cap B_3 = B_2 \cap B_3 = \{w\}$ (giving (A) for $\{r_3\} \sqcup \{r_1, r_2, r_4\}$, since $N_F(r_3) \cap N_F(\{r_1, r_2, r_4\}) = \{w\}$). The same holds on $B_4$.
  - **Subcase 2.2: $|B_3 \cap B_4| = 1$, say $B_3 \cap B_4 = \{z\}$.** We may assume no pair is disjoint (else relabeling enters Subcase 2.1). Notice $|B_3 \cup B_4| \ge 9$.
    - If $|A \cap B_3| \le 1$: since $B_1 \cap B_3, B_2 \cap B_3 \neq \emptyset$, we have $B_1 \cap B_3 = B_2 \cap B_3 = \{w\}$. If $w = z$, then (A) holds for $\{r_3\} \sqcup \{r_1, r_2, r_4\}$. If $w \neq z$, then $z \notin A$, and $|B_2 \setminus B_3| \ge 4$ inside $|V \setminus B_3| \le 5$ forces $|B_2 \cap (B_4 \setminus \{z\})| \ge 3$, so pick $v \in (B_2 \cap B_4) \setminus \{z, w\}$ and $x \in (B_1 \cap B_2) \setminus \{w, v\}$ ($|B_1 \cap B_2| \ge 3$ and $z \notin A$); then $r_1 x r_2 v r_4 z r_3 w r_1$ is a $C_8$. Symmetrically $|A \cap B_4| \ge 2$.
    - Now $B_1 \cap B_3, B_2 \cap B_3, B_1 \cap B_4, B_2 \cap B_4$ are all nonempty, with $|A \cap B_3|, |A \cap B_4| \ge 2$. In cyclic order $(1, 3, 2, 4)$, distinct $x_1 \in B_1 \cap B_3, x_2 \in B_2 \cap B_3$ and distinct $x_3 \in B_2 \cap B_4, x_4 \in B_1 \cap B_4$ exist; they form a $C_8$ unless both sides are forced to use $z$. A side (say $B_3$) is forced to use $z$ only if $B_1 \cap B_3 = \{z\}$, or $B_2 \cap B_3 = \{z\}$, or $A \cap (B_3 \setminus \{z\}) = \{w_3\}$ has size $1$.
      - If $B_1 \cap B_3 = \{z\}$ and $B_1 \cap B_4 = \{z\}$, then $|B_1| \le 1 + |V \setminus (B_3 \cup B_4)| \le 2 < 5$, impossible.
      - If $B_1 \cap B_3 = \{z\}$ and $B_2 \cap B_4 = \{z\}$, then $B_2 \setminus B_4$ has $\ge 4$ elements in $V \setminus B_4$ ($\le 5$), so pick $u \in B_2 \cap (B_3 \setminus \{z\})$ and symmetrically $v \in B_1 \cap (B_4 \setminus \{z\})$. Since $B_1 \cap B_3 = \{z\}$ and $B_2 \cap B_4 = \{z\}$, neither $u$ nor $v$ lies in $B_1 \cap B_2$. Pick $x \in (B_1 \cap B_2) \setminus \{z\}$ ($|B_1 \cap B_2| \ge 3$); then $r_1 x r_2 u r_3 z r_4 v r_1$ is a $C_8$.
      - If $A \cap (B_3 \setminus \{z\}) = \{w_3\}$ and $B_i \cap B_4 = \{z\}$ for some $i \in \{1, 2\}$, then $|B_i| \le |\{z, w_3\}| + |V \setminus (B_3 \cup B_4)| \le 2 + 1 = 3 < 5$, impossible. If $A \cap (B_3 \setminus \{z\}) = \{w_3\}$ and $A \cap (B_4 \setminus \{z\}) = \{w_4\}$, then $|B_1| \le |\{z, w_3, w_4\}| + |V \setminus (B_3 \cup B_4)| \le 3 + 1 = 4 < 5$, impossible.
  - **Subcase 2.3: $|B_3 \cap B_4| \ge 2$.** First, we claim there exist two distinct elements $u, v \in U$ forming a matching between $R_1$ and $R_2$ (either $u \in C_{13}, v \in C_{24}$ or $u \in C_{14}, v \in C_{23}$, where $C_{ij} := B_i \cap B_j$). Suppose not; a pair of sets $(X, Y)$ fails to admit distinct elements iff $X = \emptyset$, $Y = \emptyset$, or $X = Y = \{w\}$.
    - If none of $C_{13}, C_{24}, C_{14}, C_{23}$ is empty, then $C_{13} = C_{24} = \{w_1\}$ and $C_{14} = C_{23} = \{w_2\}$. Then $w_1 \in C_{13} \cap C_{24} = B_1 \cap B_2 \cap B_3 \cap B_4 \subseteq C_{14}$, forcing $w_1 = w_2$ and $U = \{w_1\}$, contradicting $|U| \ge 2$.
    - Otherwise some $C_{ij}$ is empty, WLOG $C_{13} = B_1 \cap B_3 = \emptyset$. Then $B_1$ and $B_3$ are disjoint, so $C_{14} \subseteq B_1$ and $C_{23} \subseteq B_3$ are disjoint and cannot both equal the same singleton $\{w\}$. Hence either $C_{14} = \emptyset$ (so $B_1$ is disjoint from both $B_3$ and $B_4$, giving (B)) or $C_{23} = \emptyset$ (so $B_3$ is disjoint from both $B_1$ and $B_2$, giving (B)), contradiction.

    Relabel so $u \in B_1 \cap B_3$ and $v \in B_2 \cap B_4$ with $u \neq v$. If there exist $x \in (B_1 \cap B_2) \setminus \{u, v\}$ and $y \in (B_3 \cap B_4) \setminus \{u, v, x\}$, then $r_1 x r_2 v r_4 y r_3 u r_1$ is a $C_8$.

    Otherwise, $B_3 \cap B_4 \subseteq \{u, v, x\}$ for every $x \in (B_1 \cap B_2) \setminus \{u, v\}$. Since $|B_1 \cap B_2| \ge 3$, $(B_1 \cap B_2) \setminus \{u, v\}$ is nonempty, so in all cases $B_3 \cap B_4 \subseteq A$. Then $B_3 \setminus A$ and $B_4 \setminus A$ are disjoint subsets of $V \setminus A$, so
    $$|B_3 \cap A| + |B_4 \cap A| \ge 10 - (10 - |A|) = |A|,$$
    and therefore $|U| = |B_3 \cap A| + |B_4 \cap A| - |B_3 \cap B_4| \ge |A| - |B_3 \cap B_4|$.
    - **If $B_3 \cap B_4 = \{u, v\}$** (which automatically holds whenever $|(B_1 \cap B_2) \setminus \{u, v\}| \ge 2$, since $\bigcap_x \{u, v, x\} = \{u, v\}$):
      - If $u, v \in B_1 \cap B_2$: then $|A| \ge 5$, so $|U| \ge 5 - 2 = 3$. If $|U| = 3$, then $|A| = 5$ ($B_1 = B_2 = A$ has size $5$); pick $w \in U \setminus \{u, v\}$ (WLOG $w \in B_1 \cap B_3$) and $x' \in (B_1 \cap B_2) \setminus \{u, v, w\}$ to get $r_1 x' r_2 v r_4 u r_3 w r_1$ ($C_8$). If $|U| \ge 4$, fix any $x \in (B_1 \cap B_2) \setminus \{u, v\}$ and pick $w \in U \setminus \{u, v, x\}$ (WLOG $w \in B_1 \cap B_3$ since $u, v \in B_1 \cap B_2 \cap B_3 \cap B_4$ makes $r_1, r_2$ and $r_3, r_4$ symmetric on $\{u, v\}$); then $r_1 x r_2 v r_4 u r_3 w r_1$ is a $C_8$.
      - If at least one of $u, v$ is not in $B_1 \cap B_2$ (WLOG $u \notin B_1 \cap B_2$): then $|A| \ge 6$ (since $u \in B_1 \setminus B_2$ and $|B_2| \ge 5$), so $|U| \ge 6 - 2 = 4$. Pick $w \in U \setminus \{u, v\}$; since $B_3 \cap B_4 = \{u, v\}$, both $u, v$ lie in $B_3 \cap B_4$. Swapping $r_3 \leftrightarrow r_4$ if needed, $w \in B_3 \cap (B_1 \cup B_2)$. If $w \in B_1 \cap B_3$, pick $x' \in (B_1 \cap B_2) \setminus \{v, w\}$ (since $u \notin B_1 \cap B_2$ and $|B_1 \cap B_2| \ge 3$) to get $r_1 x' r_2 v r_4 u r_3 w r_1$. If $w \in B_2 \cap B_3$, note $u \in B_1 \cap B_4$, pick $x' \in (B_1 \cap B_2) \setminus \{v, w\}$ to get $r_1 x' r_2 w r_3 v r_4 u r_1$.
    - **Otherwise $(B_1 \cap B_2) \setminus \{u, v\} = \{x\}$ is a singleton**, which forces $B_1 \cap B_2 = \{u, v, x\}$ (since $|B_1 \cap B_2| \ge 3$), $|A| = |B_1| + |B_2| - 3 \ge 7$, and $|U| \ge 7 - |B_3 \cap B_4| \ge 4$. Pick $w \in U \setminus \{u, v, x\}$.
      - If $B_3 \cap B_4 = \{u, v, x\}$: all four $B_i$ contain $\{u, v, x\}$; relabeling within $R_1$ and $R_2$ so $w \in B_1 \cap B_3$ yields $r_1 x r_2 v r_4 u r_3 w r_1$.
      - If $B_3 \cap B_4 = \{u, x\}$ (the case $\{v, x\}$ is identical under $(r_1, r_3, u) \leftrightarrow (r_2, r_4, v)$): we have $u, x \in B_1 \cap B_2 \cap B_3 \cap B_4$ and $v \in B_1 \cap B_2 \cap B_4$. The four possibilities for $w \in U \setminus \{u, v, x\}$ all yield a $C_8$:
        - $w \in B_1 \cap B_3$: $r_1 w r_3 u r_2 v r_4 x r_1$;
        - $w \in B_2 \cap B_3$: $r_1 x r_4 v r_2 w r_3 u r_1$;
        - $w \in B_1 \cap B_4$: $r_1 w r_4 v r_2 u r_3 x r_1$;
        - $w \in B_2 \cap B_4$: $r_1 v r_4 w r_2 x r_3 u r_1$. $\square$

### Lemma 2.5 (14-Vertex $(C_{11}, C_8)$-Free Bipartiteness & Blue-Clique Elimination)
1. Every $14$-vertex graph $H$ with no red $C_{11}$ and no blue $C_8$ is bipartite with bipartition $(A, B)$ of sizes $(7, 7)$ (equivalently, $V(H) = A \sqcup B$ where both $A$ and $B$ induce blue $K_7$'s).
2. If $G$ is a $(C_{11}, W_9)$-free graph of order $21$, then $\delta(G) = 7$.

*Proof.*
(1) Since $|V(H)| = 14 \ge 13 = R(C_{10}, C_8)$ (Theorem F) and $\overline{H}$ has no blue $C_8$, $H$ contains a red $C_{10} = c_0 c_1 \dots c_9 c_0$. Let $R = V(H) \setminus V(C_{10}) = \{r_1, r_2, r_3, r_4\}$, $E = \{c_0, c_2, c_4, c_6, c_8\}$, and $O = \{c_1, c_3, c_5, c_7, c_9\}$.

No vertex $r \in R$ can be red-adjacent to two consecutive vertices of $C_{10}$ (else inserting $r$ yields a red $C_{11}$). Hence $I_i := N_H(r_i) \cap V(C_{10})$ is an independent set of $C_{10}$ ($|I_i| \le 5$), and $B_i := V(C_{10}) \setminus I_i = N_{\overline{H}}(r_i) \cap V(C_{10})$ satisfies $|B_i| \ge 5$. Notice that the only independent sets of size $5$ in $C_{10}$ are $E$ and $O$.

We record three elementary cycle-closure observations for any $r, r' \in R$:
- **(O1)** If $I(r) \supseteq O \setminus \{c_9\} = \{c_1, c_3, c_5, c_7\}$, then **every chord $(c_{2a}, c_{2b})$ inside $E$ except $(c_0, c_8)$ creates a red $C_{11}$**: indeed, for $0 \le a < b \le 3$, both $c_{2a+1}, c_{2b+1} \in I(r)$ give the red $C_{11}$
  $$r - c_{2a+1} - c_{2a+2} - \dots - c_{2b} - c_{2a} - c_{2a-1} - \dots - c_{2b+1} - r,$$
  and for $1 \le a < b \le 4$, both $c_{2a-1}, c_{2b-1} \in I(r)$ give the reversed red $C_{11}$. In particular, if $I(r) = O$, then $E$ induces a **blue $K_5$**; if $I(r) = E$, then $O$ induces a **blue $K_5$**.
- **(O2)** If $r, r' \in R$ satisfy $|I(r) \cap O| \ge 4$ and $|I(r') \cap O| \ge 4$, then $r r'$ is **blue**: indeed, $|I(r) \cap I(r') \cap O| \ge 3$ forces two vertices of $O$ at distance $2$ on $C_{10}$, say $c_{2j+1} \in I(r)$ and $c_{2j+3} \in I(r')$, giving the red $C_{11}$: $r - r' - c_{2j+3} - c_{2j+4} - \dots - c_{2j+1} - r$. Symmetrically for $E$.
- **(O3)** Any $4$ vertices of $O$ dominate all $5$ vertices of $E$ on $C_{10}$; hence if $|I(r) \cap O| \ge 4$, then $I(r) \subseteq O$ (so $r$ is blue-complete to $E$). Symmetrically for $E$.

Since the blue bipartite graph $F := \overline{H}[R, V(C_{10})]$ contains no $C_8$, Lemma 2.4 gives either **(B)** or **(A)**:

- **Case (B):** Up to relabeling and swapping $E \leftrightarrow O$, $B_1 = B_2 = O$ (so $I_1 = I_2 = E$) and $B_3 = E$ (so $I_3 = O$). By (O1) and (O2), $B := O \cup \{r_1, r_2\}$ is a **blue $K_7$**, and $E$ is a blue $K_5$. Since $\overline{H}$ has no blue $C_8$, $r_4$ can have at most $1$ blue neighbor in $B$ (two blue neighbors in a blue $K_7$ immediately give a blue $C_8$). Thus $|I_4 \cap O| \ge 4$. By (O3), $I_4 \subseteq O$ (so $r_4$ is blue-complete to $E$), and by (O2), $r_3 r_4$ is blue. Hence $A := E \cup \{r_3, r_4\}$ is also a **blue $K_7$**, and $V(H) = A \sqcup B$.

- **Case (A):** There is a bipartition $R = R_1 \sqcup R_2$ ($|R_1|, |R_2| \ge 1$) such that the bipartite neighborhoods $U_1 := N_F(R_1) = \bigcup_{r \in R_1} B(r) \subseteq V(C_{10})$ and $U_2 := N_F(R_2) = \bigcup_{r \in R_2} B(r) \subseteq V(C_{10})$ satisfy $|U_1 \cap U_2| \le 1$. Since $|U_1| \ge 5$, $|U_2| \ge 5$, and $U_1 \cup U_2 \subseteq V(C_{10})$ ($|V(C_{10})| = 10$), we have $|U_1| + |U_2| \le 11$, so WLOG $|U_1| = 5$ and $|U_2| \in \{5, 6\}$. Hence every $r \in R_1$ has the same $5$-set $B(r) = U_1$ (WLOG $U_1 = O$, so $I(r) = E$), and $|O \cap U_2| = |U_1 \cap U_2| \le 1$. Thus for every $r \in R_2$, $|I(r) \cap O| \ge 4$, so $I(r) \subseteq O$ by (O3) and hence $E \subseteq B(r) \subseteq E \cup (O \cap U_2)$. By (O1) and (O2), $O \cup R_1$ is a blue $K_{5 + |R_1|}$, and $R_2$ is a blue clique blue-complete to $E$.
  - If $|R_1| = 3$: $O \cup R_1$ is a blue $K_8 \supset C_8$, contradiction.
  - If $O \cap U_2 = \emptyset$: then $I(r) = O$ for every $r \in R_2$, so by (O1) $E$ is a blue $K_5$ and $E \cup R_2$ is a blue $K_{5 + |R_2|}$. If $|R_2| = 3$, this is a blue $K_8 \supset C_8$, contradiction; if $|R_1| = |R_2| = 2$, then $A := E \cup R_2$ and $B := O \cup R_1$ are both blue $K_7$'s with $V(H) = A \sqcup B$.
  - Otherwise $O \cap U_2 = \{w\}$ for a unique vertex $w \in O$, and every $r \in R_2$ has $I(r) \supseteq O \setminus \{w\}$.
    - If $|R_1| = 1, |R_2| = 3$: by (O1), at most one chord of $E$ (the chord $c_{w-1} c_{w+1}$ skipping $w$) is red, so $\overline{H}[E] \supseteq K_5 - e$ contains a blue $P_5 = e_1 e_2 e_3 e_4 e_5$. With $R_2 = \{r_2, r_3, r_4\}$ blue-complete to $E$, $e_1 e_2 e_3 r_2 e_4 r_3 e_5 r_4 e_1$ is a blue $C_8$, contradiction.
    - If $|R_1| = 2, |R_2| = 2$: write $R_1 = \{r_1, r_2\}$ and $R_2 = \{r_3, r_4\}$. Then $B := O \cup \{r_1, r_2\}$ is a blue $K_7$. If $w$ were blue-adjacent to both $r_3$ and $r_4$, then since $\overline{H}[E] \supseteq K_5 - e$ has a blue $P_5$ and $r_3, r_4$ are blue-complete to $E$, $E \cup \{r_3, r_4\}$ has a blue Hamilton path from $r_3$ to $r_4$, which closes through $w$ to a blue $C_8$, contradiction. Hence at least one of $r_3, r_4$ (say $r_3$) is red-adjacent to $w$, so $I(r_3) = O$. By (O1), $E$ is a blue $K_5$, and by (O2), $r_3 r_4$ is blue; thus $A := E \cup \{r_3, r_4\}$ is a **blue $K_7$**, and $V(H) = A \sqcup B$.

This proves (1).

(2) Let $G$ be a $(C_{11}, W_9)$-free graph of order $21$. By Lemma 2.2, $\delta(G) \le 7$. If some vertex $v$ had $d_G(v) \le 5$, then $|N_{\overline{G}}(v)| \ge 15 = R(C_{11}, C_8)$ (Theorem F), yielding a red $C_{11}$ or a blue $C_8$ in $N_{\overline{G}}(v)$ (hence a blue $W_9$ with hub $v$). Thus $\delta(G) \in \{6, 7\}$.

Suppose for contradiction that some vertex $v$ has $d_G(v) = 6$, and set $X = N_G(v)$ ($|X| = 6$) and $H = G[N_{\overline{G}}(v)]$ ($|V(H)| = 14$). By (1), $V(H) = A \sqcup B$ where $A$ and $B$ are both blue $K_7$'s.
- Between $A$ and $B$, there is no blue $2K_2$: if $a_1 b_1, a_2 b_2$ were disjoint blue edges, then $a_1 b_1 b_3 b_4 b_2 a_2 a_3 a_4 a_1$ would be a blue $C_8$ in $H$ (giving a blue $W_9$ with hub $v$). Thus the blue edges between $A$ and $B$ form at most a star, so deleting at most one vertex (say $a_1 \in A$) leaves a complete red $K_{6, 7}$ between $A' := A \setminus \{a_1\}$ and $B$.
- Pick any $x \in X$. We claim $x$ has at most $2$ blue neighbors in $A$: if $x$ had three blue neighbors $a_1, a_2, a_3 \in A$, then inside $N_{\overline{G}}(a_1)$ (which contains $v, x$, and $A \setminus \{a_1\}$), $x a_2 a_4 a_5 a_6 a_7 v a_3 x$ would be a blue $C_8$, giving a blue $W_9$ with hub $a_1$. Symmetrically, $x$ has at most $2$ blue neighbors in $B$.
- Hence $x$ has at least $7 - 2 = 5$ red neighbors in $A$ (so at least $4$ in $A'$) and at least $5$ red neighbors in $B$. Pick $a \in N_G(x) \cap A'$ and $b \in N_G(x) \cap B$. Inside the complete red $K_{6, 7}$ between $A'$ and $B$, take a $10$-vertex red path $a - b_2 - a_2 - b_3 - a_3 - b_4 - a_4 - b_5 - a_5 - b$ (using $5$ vertices of $A'$ and $5$ of $B$); closing with $x$ produces a red $C_{11}$, contradiction.

Therefore $\delta(G) = 7$. $\square$

---

## 3. Proof of Theorem 1: $R(C_{12}, W_9) = 23$

The lower bound $R(C_{12}, W_9) \ge 23$ is given by $2K_{11}$. Suppose for contradiction that $G$ is a $(C_{12}, W_9)$-free graph of order $N = 23$.

### Step 1: $\delta(G) = 8$
By Lemma 2.2, $\delta(G) \le 8$. If some $v \in V(G)$ had $d_G(v) \le 7$, then $|N_{\overline{G}}(v)| \ge 15 = R(C_{12}, C_8)$ (Theorem F), yielding a red $C_{12}$ or a blue $W_9$ with hub $v$. Hence $\delta(G) = 8$.

### Step 2: $\kappa(G) \ge 7$
Suppose for contradiction that $G$ has a minimum vertex cut $S$ of size $s = \kappa(G) \le 6$. Every component of $G - S$ has order at least $\delta(G) + 1 - s = 9 - s$.

- **At least $3$ components:** By Lemma 2.1(3), $G - S$ has $r = 3$ components with $|C_2| \le 3$. Since $9 - s \le |C_2| \le 3$, we must have $s = 6$ and $(|C_1|, |C_2|, |C_3|) = (11, 3, 3)$. Since $\delta(G) = 8$ and $|S| = 6$, both $C_2$ and $C_3$ are red $K_3$'s red-complete to $S$, yielding a red $K_{6, 6} \supset C_{12}$ between $S$ and $C_2 \cup C_3$, contradiction.

- **Exactly $2$ components $A, B$ with $|A| \ge |B| \ge 9 - s$ and $|A| + |B| = 23 - s$:**
  - If $|A| \ge 12$ and $|B| \ge 4$, then Lemma 2.1(1) gives $\delta(G[A]) \ge |A| - 4 > |A|/2$, so $G[A]$ is pancyclic by Theorem C and contains $C_{12}$.
  - For $s = 0$: $|B| \ge 9$ forces $|A| \ge 12$, covered above.
  - For $s = 1$: $|A| + |B| = 22$ with $|A| < 12$ forces $(11, 11)$. By Lemma 2.1(1), $\delta(G[A]) \ge 7 \ge (11+2)/2$ and $\delta(G[B]) \ge 7$, so both are Hamilton-connected (Theorem B); the cut-vertex $s_1$ has degree $\ge 8$, hence $\ge 4$ neighbors in one component, giving $C_{12}$.
  - For $2 \le s \le 6$ with $|A| \le 11$ and $|B| \ge 4$: by minimality of $S$ and $|A|, |B| \ge s$ (verified for every split below since $s \le 6$ and $|B| \ge 6$ whenever $s = 6$ and $|B| \ge 4$), every nonempty $X \subseteq S$ satisfies $|N_G(X) \cap A| \ge |X|$ (if $N_G(X) \cap A = A$, then $|A| \ge s \ge |X|$; otherwise $(S \setminus X) \cup (N_G(X) \cap A)$ separates $A \setminus N_G(X)$ from $B$ and hence has size at least $s$), and symmetrically on $B$. Hall's theorem therefore yields $s$ vertex-disjoint $2$-edge paths $a_i - s_i - b_i$ ($1 \le i \le s$) connecting $A$ and $B$ through $S$. Notice that in every split with $|A| \le 11$ and $|B| \ge 4$, we actually have $|B| \ge 6$, so $|A|, |B| \ge 5$ and Lemma 2.1(2) applies:
    - **$(|A|, |B|) \in \{(11, 10), (11, 9), (11, 8), (11, 7), (11, 6), (10, 10), (10, 9), (10, 8), (10, 7)\}$:** Here $|A| \in \{10, 11\}$, so Lemma 2.1(1) gives $\delta(G[A]) \ge |A| - 4 \ge (|A| + 2)/2$; hence $G[A]$ is **panconnected** (Theorem D) and has both $P_7$ and $P_8$ between every pair of vertices.
      - If $s \in \{2, 3, 4\}$: $|B| \ge 8$, so $\delta(G[B]) \ge |B| - 4 \ge |B|/2$, hence $\operatorname{diam}(G[B]) \le 2$; thus $b_1, b_2$ are joined by a $P_2$ or $P_3$ in $G[B]$, which combines with a $P_8$ or $P_7$ between $a_1, a_2$ in $G[A]$ and $s_1, s_2$ to form $C_{12}$ ($8+2+2 = 7+3+2 = 12$).
      - If $s \in \{5, 6\}$: $|B| \in \{6, 7, 8\}$ and $\delta(G[B]) \ge |B| - 4$, so $\alpha(G[B]) \le 4 < s$. Hence $\{b_1, \dots, b_s\}$ contains a red edge $b_i b_j$, which combines with a $P_8$ between $a_i, a_j$ in $G[A]$ and $s_i, s_j$ to form $C_{12}$.
    - **$(|A|, |B|) \in \{(9, 9)\}$ ($s = 5$) or $\{(9, 8)\}$ ($s = 6$):** By Lemma 2.1(2), either $\delta(G[A]) \ge 9 - 3 = 6 \ge (9 + 2)/2$ (so $G[A]$ is panconnected by Theorem D) or $G[B] \in \{K_{|B|}, K_{|B|} - e\}$ (panconnected by Lemma 2.3(1)). Thus one side has a $P_8$ between every pair, while on the other side $\alpha \le 4 < s$ gives a red edge among its $s$ matched vertices, forming $C_{12}$ ($8 + 2 + 2 = 12$).
  - **Remaining case: $s = 6$ and $(|A|, |B|) = (14, 3)$.**
    Since $\delta(G) = 8$, $|S| = 6$, and $|B| = 3$, $G[B] = K_3$ is red-complete to $S$. Hence between any two distinct $s_i, s_j \in S$, there exist red paths through $B$ using $1, 2,$ or $3$ vertices of $B$, forbidding any red path in $G[A]$ of order $7, 8,$ or $9$ between $N_G(s_i) \cap A$ and $N_G(s_j) \cap A$.
    Since $b_1 \in B$ is blue-complete to $A$ and $|A| = 14 \ge 13 = R(C_{10}, C_8)$ (Theorem F), $G[A]$ contains a red $C_{10} = c_0 c_1 \dots c_9 c_0$; let $T = A \setminus V(C_{10})$ ($|T| = 4$). Since $S$ is a minimum $6$-cut and $|A| = 14 \ge 6$, Hall's theorem gives a size-$6$ matching $M$ from $S$ to $A = V(C_{10}) \cup T$. Because $|T| = 4$, at least two vertices of $S$, say $s_1$ and $s_2$, match distinct vertices $c_p, c_q \in V(C_{10})$. On $C_{10}$, circular distances $2, 3, 4$ yield arcs of order $9, 8, 7$, all forbidden; hence the distance between any neighbor of $s_i$ and any neighbor of $s_j$ ($i \neq j$) on $C_{10}$ lies in $\{0, 1, 5\}$.
    - **Subcase 1: Some two distinct vertices of $S$ are adjacent to adjacent vertices of $C_{10}$, WLOG $s_1 c_0, s_2 c_1 \in E(G)$.** Then any vertex $s_j$ ($j \ge 3$) can only be red-adjacent to vertices at distance $\in \{0, 1, 5\}$ from both $c_0$ and $c_1$, namely $\{c_0, c_1\}$. Thus $B \cup \{s_3, s_4, s_5, s_6\}$ ($7$ vertices) is blue-complete to $\{c_2, c_3, c_5, c_7, c_8\}$. Furthermore, because no red $P_7, P_8,$ or $P_9$ joins $c_0$ to $c_1$ in $G[C_{10}]$, the four chords $c_5 c_2$ ($c_0 c_9 c_8 c_7 c_6 c_5 c_2 c_1 = P_8$), $c_5 c_3$ ($c_0 c_9 c_8 c_7 c_6 c_5 c_3 c_2 c_1 = P_9$), $c_5 c_7$ ($c_0 c_9 c_8 c_7 c_5 c_4 c_3 c_2 c_1 = P_9$), and $c_5 c_8$ ($c_0 c_9 c_8 c_5 c_4 c_3 c_2 c_1 = P_8$) are all blue. Inside $N_{\overline{G}}(c_5)$, $\{c_2, c_3, c_7, c_8\}$ and $B \cup \{s_3, s_4, s_5, s_6\}$ form a blue $K_{4, 7} \supset C_8$, giving a blue $W_9$ with hub $c_5$, contradiction.
    - **Subcase 2: No two distinct vertices of $S$ hit adjacent vertices of $C_{10}$.** Then WLOG $s_1 c_0, s_2 c_5 \in E(G)$, and every red edge from $S$ to $C_{10}$ lands in $\{c_0, c_5\}$ (any other neighbor of $s_1$ would be at distance $1, 2, 3,$ or $4$ from $c_5$, forbidden or returning to Subcase 1). Thus $S \cup B$ ($9$ vertices) is blue-complete to $C_{10} \setminus \{c_0, c_5\}$. Since no red $P_7, P_8,$ or $P_9$ joins $c_0$ to $c_5$ in $G[C_{10}]$, the four chords $c_2 c_6$ ($c_0 c_9 c_8 c_7 c_6 c_2 c_3 c_4 c_5 = P_9$), $c_2 c_7$ ($c_0 c_9 c_8 c_7 c_2 c_3 c_4 c_5 = P_8$), $c_2 c_8$ ($c_0 c_9 c_8 c_2 c_3 c_4 c_5 = P_7$), and $c_2 c_9$ ($c_0 c_1 c_2 c_9 c_8 c_7 c_6 c_5 = P_8$) are all blue. Inside $N_{\overline{G}}(c_2)$, $\{c_6, c_7, c_8, c_9\}$ and $S \cup B$ form a blue $K_{4, 9} \supset C_8$, giving a blue $W_9$ with hub $c_2$, contradiction.

Thus $\kappa(G) \ge 7$.

### Step 3: Local Cycle, König Matching Bound, and Final Separation
Fix a vertex $v$ with $d_G(v) = 8$, and let $X = N_G(v)$ ($|X| = 8$) and $H = G[N_{\overline{G}}(v)]$ ($|V(H)| = 14$). Since $14 \ge 13 = R(C_{10}, C_8)$ and $H$ has no blue $C_8$, $H$ contains a red $C_{10} = c_0 c_1 \dots c_9 c_0$; let $T = V(H) \setminus V(C_{10})$ ($|T| = 4$).

We claim $\nu(G[V(C_{10}), X]) \le 4$. Suppose $M$ is a matching of size $5$ between $V(C_{10})$ and $X$, with endpoints $E \subseteq V(C_{10})$ ($|E| = 5$). Two vertices of $E$ at circular distance $2$ on $C_{10}$ are joined by a $P_9$ along $C_{10}$, which closes through their distinct matched partners in $X$ and $v$ to form a red $C_{12}$ ($9 + 3 = 12$). However, the distance-$2$ graph on $C_{10}$ is $C_5 \cup C_5$, whose independence number is $2 + 2 = 4 < 5$, contradiction.

By König's theorem, there is a vertex cover $Z = Z_C \cup Z_X$ ($Z_C \subseteq V(C_{10})$, $Z_X \subseteq X$, $|Z| \le 4$) covering all red edges between $V(C_{10})$ and $X$. Set $S := T \cup Z$, $A := V(C_{10}) \setminus Z_C$ ($6 \le |A| \le 10$), and $B := \{v\} \cup (X \setminus Z_X)$ ($5 \le |B| \le 9$). There are no red edges between $A$ and $B$, so $S$ is a vertex cut of $G$; since $\kappa(G) \ge 7$ and $|T| = 4$, we must have $|Z| \in \{3, 4\}$, $|S| \in \{7, 8\}$, and $|A| + |B| = 23 - |S| \in \{15, 16\}$.

- **Case $(|A|, |B|) = (10, 5)$** (forcing $|S| = 8$, $Z_C = \emptyset$, $|Z_X| = 4$): Write $B = \{v\} \cup Q$ ($|Q| = 4$). Pick $q_1 \in Q$; since $q_1$ has no neighbors in $A$, $S_1 := N_G(q_1) \cap S$ satisfies $|S_1| \ge 8 - 4 = 4$. Apply König's theorem to the bipartite graph $G[S_1, A]$: if $\nu(G[S_1, A]) \le 1$, there is a vertex cover $W \subseteq S_1 \cup A$ of size at most $1$ covering all $S_1$–$A$ edges, and then $(S \setminus S_1) \cup W$ is a cut of size at most $8 - 4 + 1 = 5 < 7 \le \kappa(G)$ separating $A \setminus W$ (size $\ge 9$) from $B \cup (S_1 \setminus W)$ (containing $q_1$), contradiction. Hence $\nu(G[S_1, A]) \ge 2$, giving two vertices $s_1, s_2 \in S_1$ matched to distinct $a_1, a_2 \in A$. Since $\delta(G[A]) \ge 10 - 4 = 6 = (10+2)/2$, $G[A]$ is panconnected (Theorem D), giving a $P_9$ between $a_1$ and $a_2$; closing with $a_2 s_2 q_1 s_1 a_1$ produces a red $C_{12}$.

- **All remaining pairs $(|A|, |B|)$** (which all satisfy $|A| \ge 6$ and $|B| \ge 6$): By the set-version of Menger's theorem ($\kappa(G) \ge 7$; add a super-source joined to $A$ and super-sink joined to $B$, and truncate each resulting path to its last vertex in $A$ and first vertex in $B$), there are $m := \min\{|A|, |B|, 7\} \in \{6, 7\}$ pairwise vertex-disjoint paths $P_1, \dots, P_m$ from $A$ to $B$ with all internal vertices in $S$; let $a_i \in A$ and $b_i \in B$ be the endpoints of $P_i$, and let $\ell_i \ge 1$ be the number of internal $S$-vertices on $P_i$. Since the paths are disjoint, $\sum_{i=1}^m (\ell_i - 1) \le |S| - m \le 2$, so at least $m - (|S| - m) = 2m - |S|$ paths have $\ell_i = 1$ (exact $2$-edge paths $a_i - s_i - b_i$). Note that $v \in B$ is adjacent in $S$ only to $Z_X$; in particular, when $|A| = 6$ we have $|Z_C| = 4$ and $Z_X = \emptyset$, so $v$ is not among $\{b_1, \dots, b_m\}$. In all cases, discarding the at most one path with $b_i = v$ from the paths with $\ell_i = 1$ leaves at least $2m - |S| - 1$ paths with $\ell_i = 1$ and $b_i \in Q := B \setminus \{v\}$ (every pair of which has $b_i v b_j = P_3$ in $B$).
  - **$|A| = 10$ ($|B| = 6$, $|S| = 7$, $m = 6$):** Here $2m - |S| = 5$, so at least $4$ paths have $\ell_i = 1$ and $b_i \in Q$. Since $G[A]$ is panconnected ($\delta \ge 6$), a $P_7$ between $a_1, a_2$ plus $b_1 v b_2$ ($P_3$) and $s_1, s_2$ yields $C_{12}$.
  - **$|A| = 9$ ($|B| \in \{6, 7\}$, $|S| \in \{7, 8\}$):** Here $2m - |S| \ge 4$, so at least $3$ paths have $\ell_i = 1$ and $b_i \in Q$. By Lemma 2.1(2), either $\delta(G[A]) \ge 6 \ge (9+2)/2$ ($G[A]$ panconnected $\implies P_7 + P_3 + 2 = 12$ on two paths with $\ell_i = 1, b_i \in Q$) or $G[B] \in \{K_{|B|}, K_{|B|} - e\}$ (which has both $P_6$ and $P_5$ between every pair by Lemma 2.3(1), while $G[A]$ has $\delta \ge 5$ and hence a $P_4$ or $P_5$ between $a_1, a_2$ by Lemma 2.3(3), giving $4 + 6 + 2 = 12$ or $5 + 5 + 2 = 12$ on two paths with $\ell_i = 1$).
  - **$|A| = 8$ ($|B| \in \{7, 8\}$, $m = 7$, $|S| \in \{7, 8\}$):** Here $2m - |S| \ge 6$, so at least $6$ paths have $\ell_i = 1$ (and at least $5$ also have $b_i \in Q$). By Lemma 2.1(2), either $\delta(G[A]) \ge 5 = (8+2)/2$ ($G[A]$ panconnected $\implies P_7 + P_3 + 2 = 12$ on two paths with $\ell_i = 1, b_i \in Q$) or $G[B] \in \{K_{|B|}, K_{|B|} - e\}$ (which has $P_7$ between every pair of $B$, including $v$, by Lemma 2.3(1)), while on the $6$ endpoints $a_1, \dots, a_6$ of the paths with $\ell_i = 1$, $\sum_{i=1}^6 d_{G[A]}(a_i) \ge 24 > 8$ gives a common neighbor ($P_3$), yielding $3 + 7 + 2 = 12$.
  - **$|A| = 7$ ($|B| \in \{8, 9\}$, $m = 7$, $|S| \in \{7, 8\}$):** Here $2m - |S| \ge 6$, so at least $6$ paths have $\ell_i = 1$ (and at least $5$ also have $b_i \in Q$). By Lemma 2.1(2), either $\delta(G[B]) \ge |B| - 3 \ge (|B| + 2)/2$ ($G[B]$ panconnected by Theorem D for both $|B| = 8$ and $|B| = 9$, giving $P_8$ between every pair of $B$, including $v$, while on the $6$ endpoints $a_1, \dots, a_6$ with $\ell_i = 1$, $\alpha(G[A]) \le 4 < 6$ gives a red edge $\implies 2 + 8 + 2 = 12$) or $G[A] \in \{K_7, K_7 - e\}$ (has $P_7$ between every pair $\implies 7 + 3 + 2 = 12$ via two paths with $\ell_i = 1, b_i \in Q$).
  - **$|A| = 6$ ($|B| = 9$, $|S| = 8$, $m = 6$, $Z_X = \emptyset$):** All $6$ paths have $b_i \in Q$, $\sum_{i=1}^6 (\ell_i - 1) \le 2$ (so at least $4$ paths have $\ell_i = 1$, every path has $\ell_i \le 3$, and every pair satisfies $\ell_i + \ell_j \in \{2, 3, 4\}$). By Lemma 2.1(2):
    - If $\delta(G[B]) \ge 6 \ge (9+2)/2$: $G[B]$ is panconnected (Theorem D, containing paths of every order in $\{3, \dots, 9\}$). Since $\delta(G[A]) \ge 2$ on $6$ vertices, $G[A]$ has a red edge $a_i a_j$ among $\{a_1, \dots, a_6\} = V(A)$. Taking a $(b_i, b_j)$-path of order $10 - (\ell_i + \ell_j) \in \{6, 7, 8\}$ in $G[B]$ closes with $P_i, P_j$ and $a_i a_j$ to a red $C_{12}$.
    - If $G[A] \in \{K_6, K_6 - e\}$: then $\delta(G[B]) \ge 9 - 4 = 5$ implies $\delta(G[Q]) \ge 4$ on $8$ vertices, so $\alpha(G[Q]) \le 4 < 6$; thus $\{b_1, \dots, b_6\}$ contains a red edge $b_i b_j$. Since at least $4$ paths have $\ell = 1$, pick an index $k \notin \{i, j\}$ with $\ell_k = 1$; then $b_i b_j v b_k$ is a $P_4$ in $B$, $\ell_i + \ell_k \in \{2, 3, 4\}$, and Lemma 2.3(1) yields an $(a_i, a_k)$-path of order $8 - (\ell_i + \ell_k) \in \{4, 5, 6\}$ in $G[A]$, closing with $P_i$ and $P_k$ to a red $C_{12}$.

Every case yields a contradiction. This proves Theorem 1. $\square$

---

## 4. Proof of Theorem 2: $R(C_{11}, W_9) = 21$

The lower bound $R(C_{11}, W_9) \ge 21$ is given by $2K_{10}$. Suppose for contradiction that $G$ is a $(C_{11}, W_9)$-free graph of order $N = 21$.

### Step 1: $\delta(G) = 7$
Immediate from Lemma 2.5(2).

### Step 2: $\kappa(G) \ge 6$
Suppose for contradiction that $G$ has a minimum vertex cut $S$ of size $s = \kappa(G) \le 5$. Every component of $G - S$ has order at least $\delta(G) + 1 - s = 8 - s$.

- **At least $3$ components:** By Lemma 2.1(3), $r = 3$ and $|C_2| \le 3$. Since $8 - s \le |C_2| \le 3$, we must have $s = 5$ and $(|C_1|, |C_2|, |C_3|) = (10, 3, 3)$. Since $\delta(G) = 7$ and $|S| = 5$, both $C_2 = \{b_1, b_2, b_3\}$ and $C_3 = \{c_1, c_2, c_3\}$ are red $K_3$'s red-complete to $S = \{s_1, \dots, s_5\}$. Then $s_1 b_1 b_2 s_2 c_1 s_3 b_3 s_4 c_2 s_5 c_3 s_1$ is a red $C_{11}$, contradiction.

- **Exactly $2$ components $A, B$ with $|A| \ge |B| \ge 8 - s$ and $|A| + |B| = 21 - s$:**
  - If $|A| \ge 11$ and $|B| \ge 4$, then $\delta(G[A]) \ge |A| - 4 > |A|/2$, so $G[A]$ is pancyclic (Theorem C) and contains $C_{11}$.
  - For $s = 0$: $|B| \ge 8$ forces $|A| \ge 11$, covered above.
  - For $s = 1$: $|A| < 11$ forces $(10, 10)$. Both components have $\delta \ge 6 = (10+2)/2$ (Hamilton-connected by Theorem B), and $d_G(s_1) \ge 7$ gives $\ge 4$ neighbors in one component, yielding $C_{11}$.
  - For $2 \le s \le 5$ with $|A| \le 10$ and $|B| \ge 4$: every such split has $|B| \ge 6 \ge s$, so Hall's theorem (as in Section 3) gives $s$ disjoint $2$-edge paths $a_i - s_i - b_i$ ($1 \le i \le s$), and Lemma 2.1(2) applies:
    - **$|A| = 10$ ($|B| \in \{9, 8, 7, 6\}$):** $\delta(G[A]) \ge 6 = (10+2)/2$, so $G[A]$ is panconnected (Theorem D, giving both $P_6$ and $P_7$ between every pair). If $s \in \{2, 3, 4\}$, $|B| \ge 7$ has $\delta(G[B]) \ge |B| - 4 \ge (|B| - 1)/2$, so $\operatorname{diam}(G[B]) \le 2$ (giving a $P_2$ or $P_3$ between $b_1, b_2$ $\implies 7+2+2$ or $6+3+2 = 11$). If $s = 5$ ($|B| = 6$), $\alpha(G[B]) \le 4 < 5$ gives a red edge among $\{b_1, \dots, b_5\}$ $\implies 7 + 2 + 2 = 11$.
    - **$(|A|, |B|) \in \{(9, 9), (9, 8), (9, 7), (8, 8)\}$:** By Lemma 2.1(2), one of $G[A], G[B]$ is panconnected (either $\delta \ge (m+2)/2$ by Theorem D, or $K_m / K_m - e$ by Lemma 2.3(1)), having both $P_6$ and $P_7$ between every pair. On the other side (order $m \ge 7$, $\delta \ge m - 4 \ge (m - 1)/2$), $\operatorname{diam} \le 2$ gives a $P_2$ or $P_3$ between the first two matched vertices, yielding $C_{11}$ ($7+2+2$ or $6+3+2 = 11$).
  - **Remaining case: $s = 5$ and $(|A|, |B|) = (13, 3)$.**
    Since $\delta(G) = 7$, $|S| = 5$, and $|B| = 3$, $G[B] = K_3$ is red-complete to $S$, forbidding red paths of order $6, 7,$ or $8$ in $G[A]$ between $N_G(s_i) \cap A$ and $N_G(s_j) \cap A$ ($i \neq j$). Since $|A| = 13 = R(C_{10}, C_8)$ (Theorem F) and $b_1 \in B$ is blue-complete to $A$, $G[A]$ contains a red $C_{10} = c_0 c_1 \dots c_9 c_0$; let $T = A \setminus V(C_{10})$ ($|T| = 3$). A size-$5$ matching $M$ from $S$ to $A = V(C_{10}) \cup T$ has at least $5 - 3 = 2$ edges landing on $V(C_{10})$, say $s_1 c_p$ and $s_2 c_q$. On $C_{10}$, circular distances $3, 4, 5$ give arcs of order $8, 7, 6$, all forbidden; hence any neighbor of $s_i$ and any neighbor of $s_j$ ($i \neq j$) on $C_{10}$ lie at distance $\in \{0, 1, 2\}$.
    - **Subcase 1: Some two distinct $s_1, s_2 \in S$ hit vertices at distance $2$ on $C_{10}$, WLOG $s_1 c_0, s_2 c_2 \in E(G)$.** Look at $c_6$: its distance to $c_0$ is $4$ and to $c_2$ is $4$, so no $s \in S$ is red-adjacent to $c_6$ (any $s \in S$ differs from at least one of $s_1, s_2$). Also $c_6$ has no red neighbors in $B$. Finally, on $C_{10}$ all seven chords from $c_6$ to $\{c_0, c_1, c_2, c_3, c_4, c_8, c_9\}$ create a red $P_6, P_7,$ or $P_8$ between $c_0$ and $c_2$:
      - $c_6 c_0$: $c_0 c_6 c_5 c_4 c_3 c_2$ ($P_6$); $\quad c_6 c_1$: $c_0 c_9 c_8 c_7 c_6 c_1 c_2$ ($P_7$); $\quad c_6 c_2$: $c_0 c_9 c_8 c_7 c_6 c_2$ ($P_6$);
      - $c_6 c_3$: $c_0 c_9 c_8 c_7 c_6 c_3 c_2$ ($P_7$); $\quad c_6 c_4$: $c_0 c_9 c_8 c_7 c_6 c_4 c_3 c_2$ ($P_8$); $\quad c_6 c_8$: $c_0 c_9 c_8 c_6 c_5 c_4 c_3 c_2$ ($P_8$);
      - $c_6 c_9$: $c_0 c_9 c_6 c_5 c_4 c_3 c_2$ ($P_7$).
      Thus $N_G(c_6) \subseteq \{c_5, c_7\} \cup T$, giving $d_G(c_6) \le 2 + 3 = 5 < 7 = \delta(G)$, contradiction.
    - **Subcase 2: No two distinct vertices of $S$ hit vertices at distance $2$ on $C_{10}$.** Pick two edges of the matching $M$ landing on $V(C_{10})$; since their endpoints on $C_{10}$ are distinct and cannot lie at distance $\ge 2$, they must be adjacent on $C_{10}$, WLOG $s_1 c_0, s_2 c_1 \in M$. No third edge of $M$ can land on $C_{10}$ (any vertex of $C_{10} \setminus \{c_0, c_1\}$ lies at distance $\ge 2$ from $c_0$ or $c_1$), so the remaining three edges of $M$ pair $s_3, s_4, s_5$ with $T = \{t_1, t_2, t_3\}$. Look at $c_5$: its distances to $c_0$ and $c_1$ are $5$ and $4$, so no $s \in S$ is red-adjacent to $c_5$, and no $t_i \in T$ is red-adjacent to $c_5$ (else $c_0 c_9 c_8 c_7 c_6 c_5 t_i$ is a $P_7$ joining $c_0 \in N_G(s_1)$ and $t_i \in N_G(s_{i+2})$). On $C_{10}$, all five chords from $c_5$ to $\{c_0, c_1, c_2, c_8, c_9\}$ create a red $P_6, P_7,$ or $P_8$ between $c_0$ and $c_1$:
      - $c_5 c_0$: $c_0 c_5 c_4 c_3 c_2 c_1$ ($P_6$); $\quad c_5 c_1$: $c_0 c_9 c_8 c_7 c_6 c_5 c_1$ ($P_7$); $\quad c_5 c_2$: $c_0 c_9 c_8 c_7 c_6 c_5 c_2 c_1$ ($P_8$);
      - $c_5 c_8$: $c_0 c_9 c_8 c_5 c_4 c_3 c_2 c_1$ ($P_8$); $\quad c_5 c_9$: $c_0 c_9 c_5 c_4 c_3 c_2 c_1$ ($P_7$).
      Hence $c_5$ can only be red-adjacent to $\{c_3, c_4, c_6, c_7\}$, giving $d_G(c_5) \le 4 < 7 = \delta(G)$, contradiction.

Thus $\kappa(G) \ge 6$.

### Step 3: Local Cycle, König Matching Bound, and Final Separation
Fix $v$ with $d_G(v) = 7$, and let $X = N_G(v)$ ($|X| = 7$) and $H = G[N_{\overline{G}}(v)]$ ($|V(H)| = 13$). Since $13 = R(C_{10}, C_8)$ (Theorem F) and $H$ has no blue $C_8$, $H$ contains a red $C_{10} = c_0 c_1 \dots c_9 c_0$; let $T = V(H) \setminus V(C_{10})$ ($|T| = 3$).

We claim $\nu(G[V(C_{10}), X]) \le 3$. Suppose for contradiction there is a matching of size $4$ between $E \subseteq V(C_{10})$ ($|E| = 4$) and $\{x_e : e \in E\} \subseteq X$. Any red $P_8$ in $H$ between two distinct vertices of $E$ closes through their matched partners in $X$ and $v$ to form a red $C_{11}$ ($8 + 3 = 11$). In particular, $E$ contains no pair at circular distance $3$ on $C_{10}$ (which yields a $P_8$ along $C_{10}$). In the distance-$3$ graph—a $10$-cycle $(0, 3, 6, 9, 2, 5, 8, 1, 4, 7)$ whose automorphism group on $C_{10}$ corresponds to $D_{10}$—a size-$4$ independent set has four cyclic gaps of size at least $2$ summing to $10$; up to cyclic rotation and reversal, the only gap tuples are $(3, 3, 2, 2)$, $(3, 2, 3, 2)$, and $(4, 2, 2, 2)$. Multiplying positions by $3 \pmod{10}$ yields the three $D_{10}$-orbits in exact correspondence:
1. **$E = \{c_0, c_1, c_2, c_6\}$:** Vertex $c_3$ lies at distance $3$ from both $c_0$ and $c_6$, so $c_3$ has no red neighbors in $X$ (if $c_3 x \in E(G)$, then $x$ differs from at least one of $x_0, x_6$, closing a red $C_{11}$). All seven chords of $c_3$ on $C_{10}$ yield a red $P_8$ between two vertices of $E$:
   - $c_3 c_0$: $c_1 c_2 c_3 c_0 c_9 c_8 c_7 c_6$; $\quad c_3 c_1$: $c_2 c_3 c_1 c_0 c_9 c_8 c_7 c_6$; $\quad c_3 c_5$: $c_0 c_9 c_8 c_7 c_6 c_5 c_3 c_2$; $\quad c_3 c_6$: $c_0 c_9 c_8 c_7 c_6 c_3 c_2 c_1$;
   - $c_3 c_7$: $c_0 c_9 c_8 c_7 c_3 c_4 c_5 c_6$; $\quad c_3 c_8$: $c_1 c_0 c_9 c_8 c_3 c_4 c_5 c_6$; $\quad c_3 c_9$: $c_0 c_1 c_2 c_3 c_9 c_8 c_7 c_6$.
   Hence $N_G(c_3) \subseteq \{c_2, c_4\} \cup T$, so $d_G(c_3) \le 2 + 3 = 5 < 7 = \delta(G)$, contradiction.
2. **$E = \{c_0, c_1, c_5, c_6\}$:** Vertex $c_3$ is at distance $3$ from $c_0$ and $c_6$, so $c_3$ has no red neighbors in $X$, and its five chords to $\{c_0, c_6, c_7, c_8, c_9\}$ are forbidden ($c_3 c_0$: $c_1 c_2 c_3 c_0 c_9 c_8 c_7 c_6$; $c_3 c_6$: $c_0 c_9 c_8 c_7 c_6 c_3 c_4 c_5$; $c_3 c_7$: $c_0 c_9 c_8 c_7 c_3 c_4 c_5 c_6$; $c_3 c_8$: $c_0 c_1 c_2 c_3 c_8 c_7 c_6 c_5$; $c_3 c_9$: $c_0 c_1 c_2 c_3 c_9 c_8 c_7 c_6$). Thus $N_G(c_3) \subseteq \{c_1, c_2, c_4, c_5\} \cup T$ ($7$ vertices), forcing $c_3$ to be red-complete to $T$ (since $\delta(G) = 7$). By the reflection $i \mapsto 1 - i \pmod{10}$ fixing $E$, $c_8$ is also red-complete to $T$. Picking any $t \in T$, $c_0 c_9 c_8 t c_3 c_4 c_5 c_6$ is a red $P_8$ between $c_0, c_6 \in E$, yielding a red $C_{11}$, contradiction.
3. **$E = \{c_0, c_2, c_4, c_6\}$:** Vertex $c_3$ is at distance $3$ from $c_0$ and $c_6$, so $c_3$ is blue-complete to $X \cup \{v\}$. Its four chords to $\{c_1, c_5, c_7, c_9\}$ are all blue ($c_3 c_1$: $c_2 c_3 c_1 c_0 c_9 c_8 c_7 c_6$; $c_3 c_5$: $c_0 c_9 c_8 c_7 c_6 c_5 c_3 c_4$; $c_3 c_7$: $c_0 c_1 c_2 c_3 c_7 c_6 c_5 c_4$; $c_3 c_9$: $c_0 c_1 c_2 c_3 c_9 c_8 c_7 c_6$). Furthermore, $c_1$ is at distance $3$ from $c_4$ (so blue-complete to $X \setminus \{x_4\}$), $c_5$ is at distance $3$ from $c_2$ (blue-complete to $X \setminus \{x_2\}$), and $c_7, c_9$ are each at distance $3$ from two vertices of $E$ (blue-complete to $X$). Hence inside $N_{\overline{G}}(c_3)$, $\{c_1, c_5, c_7, c_9\}$ and $X' := (X \setminus \{x_2, x_4\}) \cup \{v\}$ ($6$ vertices) form a blue $K_{4, 6} \supset C_8$, giving a blue $W_9$ with hub $c_3$, contradiction.

Thus $\nu(G[V(C_{10}), X]) \le 3$. By König's theorem, pick a vertex cover $Z = Z_C \cup Z_X$ ($|Z| \le 3$), and set $S := T \cup Z$, $A := V(C_{10}) \setminus Z_C$ ($7 \le |A| \le 10$), and $B := \{v\} \cup (X \setminus Z_X)$ ($5 \le |B| \le 8$). Since $S$ separates $A$ and $B$ while $\kappa(G) \ge 6$ and $|T| = 3$, we must have $|Z| = 3$, $|S| = 6$, and $|A| + |B| = 15$.

- **Case $(|A|, |B|) = (10, 5)$** ($Z_C = \emptyset$, $|Z_X| = 3$): Pick $q_1 \in Q := B \setminus \{v\}$ ($|Q| = 4$). Then $S_1 := N_G(q_1) \cap S$ has $|S_1| \ge 7 - 4 = 3$. By König's theorem on $G[S_1, A]$, if $\nu(G[S_1, A]) \le 1$, then a cover $W \subseteq S_1 \cup A$ of size at most $1$ gives a cut $(S \setminus S_1) \cup W$ of size at most $6 - 3 + 1 = 4 < 6 \le \kappa(G)$ separating $A \setminus W$ (size $\ge 9$) from $B \cup (S_1 \setminus W)$ (containing $q_1$), contradiction. Thus $\nu(G[S_1, A]) \ge 2$, matching two distinct $s_1, s_2 \in S_1$ to distinct $a_1, a_2 \in A$; since $G[A]$ is panconnected ($\delta \ge 6$), a $P_8$ between $a_1, a_2$ closes with $a_2 s_2 q_1 s_1 a_1$ to a red $C_{11}$.

- **All remaining pairs $(|A|, |B|) \in \{(9, 6), (8, 7), (7, 8)\}$:** Since $|S| = 6 = \kappa(G)$ and $|A|, |B| \ge 6$, the set-version of Menger's theorem (as in Section 3) gives $6$ pairwise vertex-disjoint paths connecting $A$ and $B$ through $S$, and because $|S| = 6$, every path uses exactly one vertex of $S$ ($a_i - s_i - b_i$, $1 \le i \le 6$). Discarding the at most one path with $b_i = v$ leaves $r \ge 5$ matched pairs with $b_i \in Q = B \setminus \{v\}$ (each pair having $b_i v b_j = P_3$ in $B$).
  - **$|A| = 9, |B| = 6$:** By Lemma 2.1(2), either $\delta(G[A]) \ge 6$ ($G[A]$ panconnected $\implies P_6 + P_3 + 2 = 11$) or $G[B] \in \{K_6, K_6 - e\}$ (has $P_6$ by Lemma 2.3(1)), while $\sum_{i=1}^5 d_{G[A]}(a_i) \ge 25 > 9$ gives a $P_3$ among $\{a_1, \dots, a_5\}$ $\implies 3 + 6 + 2 = 11$.
  - **$|A| = 8, |B| = 7$:** By Lemma 2.1(2), either $\delta(G[A]) \ge 5$ ($G[A]$ panconnected $\implies P_6 + P_3 + 2 = 11$) or $G[B] \in \{K_7, K_7 - e\}$ (has $P_7$ by Lemma 2.3(1)), while $\alpha(G[A]) \le 4 < 5$ gives a red edge in $\{a_1, \dots, a_5\}$ $\implies 2 + 7 + 2 = 11$.
  - **$|A| = 7, |B| = 8$:** By Lemma 2.1(2), either $\delta(G[B]) \ge 5 = (8+2)/2$ ($G[B]$ panconnected $\implies P_7$, while $\alpha(G[A]) \le 4 < 5$ gives a red edge in $\{a_1, \dots, a_5\}$ $\implies 2 + 7 + 2 = 11$) or $G[A] \in \{K_7, K_7 - e\}$ (has $P_6$ by Lemma 2.3(1), plus $b_1 v b_2 = P_3 \implies 6 + 3 + 2 = 11$).

Every case yields a contradiction. This proves Theorem 2. $\square$

---

## 5. Proof of Theorem 3: $R(C_{10}, W_9) = 19$

The lower bound $R(C_{10}, W_9) \ge 19$ is given by $2K_9$. Suppose for contradiction that $G$ is a $(C_{10}, W_9)$-free graph of order $N = 19$.

### Step 1: $\delta(G) = 6$
By Lemma 2.2, $\delta(G) \le 6$. If some $v \in V(G)$ had $d_G(v) \le 5$, then $|N_{\overline{G}}(v)| \ge 13 = R(C_{10}, C_8)$ (Theorem F), yielding a red $C_{10}$ or a blue $W_9$ with hub $v$. Hence $\delta(G) = 6$.

### Step 2: $\kappa(G) \ge 5$
Suppose for contradiction that $G$ has a minimum vertex cut $S$ of size $s = \kappa(G) \le 4$. Every component of $G - S$ has order at least $\delta(G) + 1 - s = 7 - s$.

- **At least $3$ components:** By Lemma 2.1(3), $r = 3$ and $|C_2| \le 3$. Since $7 - s \le |C_2| \le 3$, we must have $s = 4$ and $(|C_1|, |C_2|, |C_3|) = (9, 3, 3)$. Both $C_2 = \{b_1, b_2, b_3\}$ and $C_3 = \{c_1, c_2, c_3\}$ are red $K_3$'s red-complete to $S = \{s_1, s_2, s_3, s_4\}$, yielding the red $C_{10}$: $s_1 b_1 b_2 s_2 c_1 c_2 s_3 b_3 s_4 c_3 s_1$, contradiction.

- **Exactly $2$ components $A, B$ with $|A| \ge |B| \ge 7 - s$ and $|A| + |B| = 19 - s$:**
  - If $|A| \ge 10$ and $|B| \ge 4$, then $\delta(G[A]) \ge |A| - 4 > |A|/2$, so $G[A]$ is pancyclic (Theorem C) and contains $C_{10}$.
  - For $s = 0$: $|B| \ge 7$ forces $|A| \ge 10$, covered above.
  - For $s = 1$: $|A| < 10$ forces $(9, 9)$. Both components have $\delta \ge 5 = (9+1)/2$, hence are Hamilton-connected (Theorem B); $d_G(s_1) \ge 6$ gives $\ge 3$ neighbors in one component, yielding $C_{10}$.
  - For $2 \le s \le 4$ with $|A| \le 9$ and $|B| \ge 4$: the splits are $(9, 8)$ ($s = 2$), $(9, 7)$ and $(8, 8)$ ($s = 3$), and $(9, 6)$ and $(8, 7)$ ($s = 4$). In every case $|B| \ge 6 \ge s$, so Hall's theorem (as in Section 3) gives $s$ disjoint $2$-edge paths $a_i - s_i - b_i$, and Lemma 2.1(2) applies: one of $G[A], G[B]$ is panconnected (having both $P_5$ and $P_6$ between every pair by Theorem D or Lemma 2.3(1)).
    - For $(9, 8), (9, 7), (8, 8)$: the other side has order $m \ge 7$ and $\delta \ge m - 4 \ge (m - 1)/2$, so $\operatorname{diam} \le 2$, giving a $P_2$ or $P_3$ between the first two matched vertices $\implies 6+2+2$ or $5+3+2 = 10$.
    - For $(9, 6)$ and $(8, 7)$ ($s = 4$): on whichever side is not guaranteed panconnected (say order $m \in \{6, 7, 8, 9\}$ with $\delta \ge m - 4$), the sum of degrees of its $4$ matched vertices satisfies $4(m - 4) > m$ (namely $8 > 6$, $12 > 7$, $16 > 8$, $20 > 9$), so by pigeonhole two matched vertices share a common neighbor ($P_3$). Combined with a $P_5$ on the panconnected side and two cut vertices, this yields $C_{10}$ ($5 + 3 + 2 = 10$).
  - **Remaining case: $s = 4$ and $(|A|, |B|) = (12, 3)$.**
    Since $\delta(G) = 6$, $|S| = 4$, and $|B| = 3$, $G[B] = K_3$ is red-complete to $S$, forbidding red paths of order $5, 6,$ or $7$ in $G[A]$ between $N_G(s_i) \cap A$ and $N_G(s_j) \cap A$ ($i \neq j$). Since $|A| = 12 \ge 11 = R(C_8, C_8)$ (Theorem F) and $b_1 \in B$ is blue-complete to $A$, $G[A]$ contains a red $C_8 = c_0 c_1 \dots c_7 c_0$; let $T = A \setminus V(C_8)$ ($|T| = 4$). On $C_8$, circular distances $2, 3, 4$ yield arcs of order $7, 6, 5$, all forbidden; hence for $i \neq j$, any neighbor of $s_i$ and any neighbor of $s_j$ on $C_8$ lie at distance $\in \{0, 1\}$. Let $S_C := \{s \in S : N_G(s) \cap V(C_8) \neq \emptyset\}$ and $E := N_G(S) \cap V(C_8)$. Also let $M$ be a size-$4$ matching from $S$ to $A = V(C_8) \cup T$ (existing by minimality of $S$).
    - **Subcase 1: $S_C = \emptyset$ ($E = \emptyset$).** Then $T$ is a $4$-cut separating $V(C_8)$ ($8$ vertices) from $S \cup B$ ($7$ vertices), returning to the already-ruled-out $(8, 7)$ split.
    - **Subcase 2: $|S_C| \ge 2$ and $|E| \ge 2$.** Then there exist distinct $s_1, s_2 \in S_C$ adjacent to distinct vertices of $C_8$ (if some $s_1 \in S_C$ has at least two neighbors in $E$, pick any $s_2 \in S_C \setminus \{s_1\}$ with a neighbor $c' \in E$ and choose $c \in (N_G(s_1) \cap E) \setminus \{c'\}$; otherwise every vertex in $S_C$ has a unique neighbor in $E$, and $|E| \ge 2$ yields two vertices of $S_C$ with distinct neighbors). Because circular distances $2, 3, 4$ are forbidden, these two distinct vertices must be adjacent on $C_8$, WLOG $s_1 c_0, s_2 c_1 \in E(G)$. Because no red $P_5, P_6,$ or $P_7$ joins $c_0$ to $c_1$ in $G[C_8]$, all seven chords
      - $c_4 c_0$ ($c_0 c_4 c_3 c_2 c_1 = P_5$), $\quad c_4 c_1$ ($c_0 c_7 c_6 c_5 c_4 c_1 = P_6$), $\quad c_4 c_2$ ($c_0 c_7 c_6 c_5 c_4 c_2 c_1 = P_7$),
      - $c_4 c_6$ ($c_0 c_7 c_6 c_4 c_3 c_2 c_1 = P_7$), $\quad c_4 c_7$ ($c_0 c_7 c_4 c_3 c_2 c_1 = P_6$),
      - $c_0 c_6$ ($c_0 c_6 c_5 c_4 c_3 c_2 c_1 = P_7$), $\quad c_6 c_2$ ($c_0 c_7 c_6 c_2 c_1 = P_5$)
      are blue. Since $B = \{b_1, b_2, b_3\}$ is blue-complete to $C_8$, inside $N_{\overline{G}}(c_4)$ the cycle
      $$b_1 - c_0 - c_6 - c_2 - b_2 - c_1 - b_3 - c_7 - b_1$$
      is a blue $C_8$, giving a blue $W_9$ with hub $c_4$, contradiction.
    - **Subcase 3: $|S_C| \ge 2$ and $|E| = 1$, say $E = \{c_0\}$.** At most one edge of $M$ uses $c_0$; relabeling $S$ so $s_1 \in S_C$ (taking $s_1$ to be the partner of $c_0$ in $M$ if $c_0$ is matched), the other three vertices $s_2, s_3, s_4$ are matched by $M$ to three distinct vertices $t_2, t_3, t_4 \in T$. Since $C_8 \setminus \{c_0\}$ ($7$ vertices) is blue-complete to $S \cup B$ ($7$ vertices), Lemma 2.1(1) gives $\delta(G[C_8 \setminus \{c_0\}]) \ge 7 - 4 = 3$. By Lemma 2.3(4), $G[C_8]$ contains a $(c_0, y)$-path of order $4, 5,$ or $6$ for every $y \in C_8 \setminus \{c_0\}$. Hence no $t_i \in \{t_2, t_3, t_4\}$ can be red-adjacent to any $y \in C_8 \setminus \{c_0\}$ (else $s_1 - c_0 - P_{4/5/6} - y - t_i - s_i$ closes through $B$ to a red $C_{10}$). Letting $\{t_1\} = T \setminus \{t_2, t_3, t_4\}$, $\{c_0, t_1\}$ is a $2$-cut separating $C_8 \setminus \{c_0\}$ ($7$ vertices) from $B \cup S \cup \{t_2, t_3, t_4\}$ ($10$ vertices), contradicting $\kappa(G) = 4$.
    - **Subcase 4: $|S_C| = 1$, say $S_C = \{s_1\}$, with $s_1 c_0 \in E(G)$.** Then $s_2, s_3, s_4$ have no edges to $C_8$, so $M$ matches $s_2, s_3, s_4$ to three distinct vertices $t_2, t_3, t_4 \in T$, and $C_8$ ($8$ vertices) is blue-complete to $B \cup \{s_2, s_3, s_4\}$ ($6$ vertices). By Lemma 2.1(1), $\delta(G[C_8]) \ge 8 - 4 = 4$, so $\delta(G[C_8 \setminus \{c_0\}]) \ge 3$. By Lemma 2.3(4), no $t_i \in \{t_2, t_3, t_4\}$ can be red-adjacent to any $y \in C_8 \setminus \{c_0\}$ (else $s_1 - c_0 - P_{4/5/6} - y - t_i - s_i$ closes through $B$ to a red $C_{10}$). Letting $\{t_1\} = T \setminus \{t_2, t_3, t_4\}$, $\{c_0, s_1, t_1\}$ is a $3$-cut separating $C_8 \setminus \{c_0\}$ ($7$ vertices) from $B \cup \{s_2, s_3, s_4, t_2, t_3, t_4\}$ ($9$ vertices), contradicting $\kappa(G) = 4$.

Thus $\kappa(G) \ge 5$.

### Step 3: Local Cycle, König Matching Bound, and Final Separation
Fix $v$ with $d_G(v) = 6$, and let $X = N_G(v)$ ($|X| = 6$) and $H = G[N_{\overline{G}}(v)]$ ($|V(H)| = 12$). Since $12 \ge 11 = R(C_8, C_8)$ (Theorem F) and $H$ has no blue $C_8$, $H$ contains a red $C_8 = c_0 c_1 \dots c_7 c_0$; let $T = V(H) \setminus V(C_8)$ ($|T| = 4$).

We claim $\nu(G[V(C_8), X]) \le 2$. Suppose for contradiction there is a matching of size $3$ between $E \subseteq V(C_8)$ ($|E| = 3$) and $\{x_e : e \in E\} \subseteq X$. Any red $P_7$ in $H$ between two distinct vertices of $E$ closes through their matched partners in $X$ and $v$ to form a red $C_{10}$ ($7 + 3 = 10$). Thus $E$ contains no pair at circular distance $2$ on $C_8$ (which yields a $P_7$ along $C_8$). Since the distance-$2$ graph on $C_8$ is $C_4 \cup C_4$ (on even and odd indices separately), two vertices of $E$ share the same parity and must be antipodal on $C_8$ (WLOG $\{c_0, c_4\}$); the stabilizer of $\{c_0, c_4\}$ in $D_8$ acts transitively on $\{c_1, c_3, c_5, c_7\}$, giving the unique $D_8$-orbit $E = \{c_0, c_1, c_4\}$.

Now look at $c_2$: it lies at distance $2$ from both $c_0$ and $c_4$, so $c_2$ has no red neighbors in $X$. Moreover, all five chords of $c_2$ on $C_8$ create a red $P_7$ between two distinct vertices of $E$:
- $c_2 c_0$: $c_1 c_2 c_0 c_7 c_6 c_5 c_4$; $\quad c_2 c_4$: $c_0 c_7 c_6 c_5 c_4 c_2 c_1$; $\quad c_2 c_5$: $c_0 c_7 c_6 c_5 c_2 c_3 c_4$;
- $c_2 c_6$: $c_1 c_0 c_7 c_6 c_2 c_3 c_4$; $\quad c_2 c_7$: $c_0 c_1 c_2 c_7 c_6 c_5 c_4$.
Hence $N_G(c_2) \subseteq \{c_1, c_3\} \cup T$ ($6$ vertices); since $\delta(G) = 6$, $c_2$ is red-complete to $T$. Similarly, $c_6$ lies at distance $2$ from both $c_0$ and $c_4$ (no red neighbors in $X$), and all five chords of $c_6$ on $C_8$ are forbidden ($c_6 c_0$: $c_0 c_6 c_5 c_4 c_3 c_2 c_1$; $c_6 c_1$: $c_0 c_7 c_6 c_1 c_2 c_3 c_4$; $c_6 c_2$: $c_1 c_0 c_7 c_6 c_2 c_3 c_4$; $c_6 c_3$: $c_0 c_1 c_2 c_3 c_6 c_5 c_4$; $c_6 c_4$: $c_0 c_7 c_6 c_4 c_3 c_2 c_1$), forcing $c_6$ to be red-complete to $T$. Picking any $t \in T$, $c_0 c_7 c_6 t c_2 c_3 c_4$ is a red $P_7$ between $c_0, c_4 \in E$, closing to a red $C_{10}$, contradiction.

Thus $\nu(G[V(C_8), X]) \le 2$. By König's theorem, pick a vertex cover $Z = Z_C \cup Z_X$ ($|Z| \le 2$), and set $S := T \cup Z$, $A := V(C_8) \setminus Z_C$ ($6 \le |A| \le 8$), and $B := \{v\} \cup (X \setminus Z_X)$ ($5 \le |B| \le 7$). Since $S$ separates $A$ and $B$ while $\kappa(G) \ge 5$ and $|T| = 4$, we must have $|Z| \in \{1, 2\}$, $|S| \in \{5, 6\}$, and $|A| + |B| = 19 - |S| \in \{13, 14\}$.

Since $\kappa(G) \ge 5$ and $|A|, |B| \ge 5$, the set-version of Menger's theorem (as in Section 3) yields $5$ pairwise vertex-disjoint paths $P_1, \dots, P_5$ connecting $A$ and $B$ with all internal vertices in $S$; let $a_i \in A, b_i \in B$ be the endpoints of $P_i$ and $\ell_i \ge 1$ the number of internal $S$-vertices on $P_i$. Since $\sum_{i=1}^5 (\ell_i - 1) \le |S| - 5 \le 1$, at least $4$ of these paths have $\ell_i = 1$ (exact $2$-edge paths $a_i - s_i - b_i$). Reindex so $P_1, P_2, P_3, P_4$ all have $\ell_i = 1$. Note that when $|A| = 6$, $|Z_C| = 2$ forces $Z_X = \emptyset$, so $v$ has no neighbors in $S$ and all four of $b_1, b_2, b_3, b_4$ lie in $Q := B \setminus \{v\}$; in all other cases, discarding the at most one index with $b_i = v$ leaves at least $3 \ge 2$ paths with $\ell_i = 1$ and $b_i \in Q$ (every pair of which has $b_i v b_j = P_3$ in $B$).

- **$|A| = 8$ ($|B| \in \{5, 6\}$):** By Lemma 2.1(2), either $\delta(G[A]) \ge 5 = (8+2)/2$ ($G[A]$ panconnected $\implies P_5 + P_3 + 2 = 10$ on two paths with $\ell_i = 1, b_i \in Q$) or $G[B] \in \{K_{|B|}, K_{|B|} - e\}$ (which has $P_5$ between every pair of $B$, including $v$, by Lemma 2.3(1)), while on the $4$ paths $P_1, \dots, P_4$ with $\ell_i = 1$, $\sum_{i=1}^4 d_{G[A]}(a_i) \ge 16 > 8$ gives a $P_3$ among $\{a_1, a_2, a_3, a_4\}$ $\implies 3 + 5 + 2 = 10$.
- **$|A| = 7$ ($|B| \in \{6, 7\}$):** By Lemma 2.1(2), either $\delta(G[A]) \ge 4$ (so $G[A]$ has a $P_5$ between every pair by Lemma 2.3(2) $\implies P_5 + P_3 + 2 = 10$ on two paths with $\ell_i = 1, b_i \in Q$) or $G[B] \in \{K_{|B|}, K_{|B|} - e\}$ (has $P_5$ between every pair of $B$ by Lemma 2.3(1)), while on $P_1, \dots, P_4$ ($\ell_i = 1$), $\sum_{i=1}^4 d_{G[A]}(a_i) \ge 12 > 7$ gives a $P_3$ among $\{a_1, a_2, a_3, a_4\}$ $\implies 3 + 5 + 2 = 10$.
- **$|A| = 6$ ($|B| = 7$, $Z_X = \emptyset$):** All four of $b_1, b_2, b_3, b_4$ (on $P_1, \dots, P_4$ with $\ell_i = 1$) lie in $Q$. By Lemma 2.1(2), either $\delta(G[B]) \ge 4$ (so $\delta(G[Q]) \ge 3$ on $6$ vertices, giving a $P_5$ in $B = \{v\} \vee Q$ between every pair of $Q$ by Lemma 2.3(5), while $\sum_{i=1}^4 d_{G[A]}(a_i) \ge 8 > 6$ gives a $P_3$ among $\{a_1, a_2, a_3, a_4\}$ $\implies 3 + 5 + 2 = 10$) or $G[A] \in \{K_6, K_6 - e\}$ (has $P_5$ by Lemma 2.3(1), plus $b_1 v b_2 = P_3 \implies 5 + 3 + 2 = 10$).

Every case yields a contradiction. This proves Theorem 3 and completes the proof of the Main Theorem. $\square$

---

## 6. Independent Computational Verification

Although every proof in Sections 2–5 is purely combinatorial and human-verifiable without computer assistance, we provide a self-contained verification script (`verify.sh`) that independently confirms the following finite structural lemmas, constructions, and explicit witnesses in under $5$ seconds:
1. **Bipartite $C_8$ Lemma (Lemma 2.4):** Exhaustive C++ verification (`src/verify_bipartite_c8.cpp`) covering:
   - the **full domain** of Lemma 2.4 across all $414{,}929$ $S_{10}$-equivalence classes (incidence multiplicity profiles on $2^4 = 16$ bitmasks summing to $10$ with every $|B_i| \ge 5$): $386$ $C_8$-free classes, $0$ counterexamples;
   - all $2{,}699{,}004$ unordered triples of $5$-subsets of $[10]$ (with $B_0$ fixed by $S_{10}$ symmetry): $1{,}753$ $C_8$-free, $0$ counterexamples;
   - all $10{,}009{,}125$ unordered $4$-tuples of complements of independent sets of $C_{10}$: $285$ $C_8$-free, $0$ counterexamples.
2. **Lower-bound constructions:** Exact cycle and $W_9$ checks on $2K_9, 2K_{10}, 2K_{11}$.
3. **Finite small-graph path lemmas (Lemma 2.3):** Exhaustive verification of $K_m - e$ panconnectedness for $m \in \{5, 6, 7, 8, 9\}$ (Lemma 2.3(1)), all $15{,}796$ labeled $7$-vertex graphs with $\delta \ge 4$ (Lemma 2.3(2)), all $17{,}361$ graphs on $C_8$ with no chords incident to $c_0$ and $\delta(H - c_0) \ge 3$ (sufficient for Lemma 2.3(4) by monotonicity), and all $1{,}858$ labeled $6$-vertex graphs $Q$ with $\delta(Q) \ge 3$ joined to $v$ (Lemma 2.3(5)), together with the tightness witness showing $P_4$ alone can fail for $9$-vertex $\delta = 5$ graphs while $P_5$ succeeds (Lemma 2.3(3), which is proved analytically in Section 2).
4. **Explicit witnesses, chord tables, and matching orbits:** Independent verification of observation (O1) in Lemma 2.5, all $D_{10}$- and $D_8$-orbits of forbidden-distance sets, and verbatim validation (vertex order, distinctness, endpoints, and guaranteed edge membership) of the $79$ explicit chord, bridge, and small-component witnesses printed in Lemmas 2.3(4)–(5) and Sections 3–5 (all $17$ fallback paths in Lemma 2.3(4), all $3$ paths in Lemma 2.3(5), all $53$ single-chord witnesses, all $3$ $T$-bridge paths, the two $3$-component cycles, and the blue $C_8$ in Theorem 3). The short connecting paths $a_2 s_2 q_1 s_1 a_1$, $b_i v b_j$, and $b_i b_j v b_k$ follow directly from their definitions and are not machine-checked. (Lemmas 2.1, 2.2, 2.3(3), and 2.5(1)–(2) are proved analytically.)

---

## References

- **[BFG98]** S. Brandt, R. Faudree, and W. Goddard, *Weakly pancyclic graphs*, J. Graph Theory **27** (1998), 141–176.
- **[Bon71]** J. A. Bondy, *Pancyclic graphs I*, J. Combin. Theory Ser. B **11** (1971), 80–84.
- **[CCMN09]** Y. Chen, T. C. E. Cheng, Z. Miao, and C. T. Ng, *The Ramsey numbers for cycles versus wheels of odd order*, Appl. Math. Lett. **22** (2009), 1875–1876.
- **[Dir52]** G. A. Dirac, *Some theorems on abstract graphs*, Proc. London Math. Soc. (3) **2** (1952), 69–81.
- **[FS74]** R. J. Faudree and R. H. Schelp, *All Ramsey numbers for cycles in graphs*, Discrete Math. **8** (1974), 313–329.
- **[LLL12]** L. Luo, M. Liang, and Z. Li, *Computation of Ramsey numbers $R(C_m, W_n)$*, J. Combin. Math. Combin. Comput. **81** (2012), 145–149.
- **[Ore63]** O. Ore, *Hamilton connected graphs*, J. Math. Pures Appl. **42** (1963), 21–27.
- **[Rad26]** S. P. Radziszowski, *Small Ramsey Numbers*, Electron. J. Combin. Dynamic Survey DS1, Revision #18 (April 24, 2026).
- **[Ros73]** V. Rosta, *On a Ramsey-type problem of J. A. Bondy and P. Erdős, I & II*, J. Combin. Theory Ser. B **15** (1973), 94–120.
- **[SBB04]** Surahmat, E. T. Baskoro, and H. J. Broersma, *The Ramsey numbers of large cycles versus small wheels*, Integers **4** (2004), #A10.
- **[SBT06]** Surahmat, E. T. Baskoro, and I. Tomescu, *The Ramsey numbers of large cycles versus wheels*, Discrete Math. **306** (2006), 3334–3337.
- **[SBT08]** Surahmat, E. T. Baskoro, and I. Tomescu, *The Ramsey numbers of large cycles versus odd wheels*, Graphs Combin. **24** (2008), 53–58.
- **[SJ26]** Z. Shao and H. Jiang, *Hamilton-connected cores and five cycle–wheel Ramsey numbers*, arXiv:2609.39508 (September 2026).
- **[Sur06]** Surahmat, *Cycle–wheel Ramsey numbers: some results, open problems and conjectures*, Math Track **2** (2006), 56–64.
- **[Wil77]** J. E. Williamson, *Panconnected graphs. II*, Period. Math. Hungar. **8** (1977), 105–116.
- **[ZBC15]** Y. Zhang, H. Broersma, and Y. Chen, *Three results on cycle–wheel Ramsey numbers*, Graphs Combin. **31** (2015), 2467–2479.
- **[ZC26]** Y. Zhang and Y. Chen, *New bounds for Ramsey numbers involving graphs with a center*, arXiv:2604.13850 (April 2026).
