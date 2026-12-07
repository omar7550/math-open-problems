# Cycle–Odd-Wheel Ramsey Numbers Beyond $n \ge 3k + 1$: $R(C_{3k}, W_{2k+1}) = 6k - 1$ for All $k \ge 6$ and $R(C_{3k-1}, W_{2k+1}) = 6k - 3$ for All Odd $k \ge 7$

## Abstract

For graphs $G_1$ and $G_2$, the Ramsey number $R(G_1, G_2)$ is the smallest positive integer $N$ such that every graph $G$ of order $N$ contains $G_1$ or its complement $\overline{G}$ contains $G_2$. Let $C_n$ denote the cycle of order $n$ and $W_s = K_1 + C_{s-1}$ the wheel of order $s$. Surahmat conjectured (as recorded in Radziszowski's *Small Ramsey Numbers* survey, §4.3(j)) that $R(C_n, W_{2k+1}) = 2n - 1$ for every $k \ge 2$ and every $n > 2k + 1$. For general $k$, the best published bounds in the literature are $n \ge 3k + 1$ by Chen, Cheng, Miao, and Ng (2009) (and independently Shi, 2010), $n \ge 2k + 502$ by Zhang, Broersma, and Chen (2015), and even $n \ge 2k + 500$ by Raeisi and Zaghian (2016), leaving $n \in \{3k - 1, 3k\}$ open across almost all $k \le 501$ (aside from $k = 2$, $k = 3$, and $k = 5$, together with $k = 500$ at $n = 1500$ and $k = 501$ at $n = 1502$).

We establish two infinite families of exact cycle–odd-wheel Ramsey numbers with purely combinatorial, self-contained proofs:
1. **Theorem 1:** $R(C_{3k}, W_{2k+1}) = 6k - 1$ for every integer $k \ge 6$.
2. **Theorem 2:** $R(C_{3k-1}, W_{2k+1}) = 6k - 3$ for every odd integer $k \ge 7$.

Combined with Chen, Cheng, Miao, and Ng (2009), Theorem 1 improves the general threshold $n \ge 3k + 1$ to $n \ge 3k$ for all $k \ge 6$, providing the first published proofs for all $495$ open cases $k \in \{6, \dots, 499\} \cup \{501\}$. Theorem 2 improves the threshold by two steps to $n \ge 3k - 1$ for all odd $k \ge 7$, providing the first published proofs for all $247$ open cases of odd $k \in \{7, \dots, 499\}$ (and, together with Shao and Jiang (2026) for $k \in \{3, 5\}$, settling the entire odd-$k$ half of the unproved $2n \ge 3s - 5$ bound recorded in the 2009 revision of Radziszowski's survey). Both proofs rely on a general-$k$ blue-wheel cut dichotomy, two short universal matching bounds between a local cycle and the red neighborhood of a minimum-degree vertex (one via Moon–Moser at forbidden distance $1$, and one via disjoint shifts and a gap-parity obstruction at forbidden distance $2$), a $3$-vertex long-path lemma, and a unified hub-join cut-closing argument. An accompanying standalone Python verification script (`verify.sh`) independently verifies the blue-cycle embeddings of Lemma 2.1(2), the small-order path checks of Lemmas 2.2–2.3, small-$k$ exhaustive instances of Lemmas 2.4–2.5, and the cut-parameter arithmetic of Lemma 2.6 and Sections 3–4 across $k \le 100$.

---

## 1. Introduction

Let $C_n$ denote the cycle on $n$ vertices and $W_s = K_1 + C_{s-1}$ denote the wheel on $s$ vertices (a universal hub joined to a rim cycle $C_{s-1}$). Throughout this paper we follow the vertex-order convention $W_s = K_1 + C_{s-1}$ used in Radziszowski's dynamic survey [Rad26]; in the rim-order convention used by some authors, $W_{2k+1}$ is written $W_{2k}$.

For any integer $k \ge 2$ and any $n \ge 3$, the disjoint union $2K_{n-1}$ of two red cliques on $2n - 2$ vertices contains no red $C_n$, while its complement $K_{n-1, n-1}$ is bipartite (hence triangle-free) and contains no blue $W_{2k+1}$. Therefore
$$R(C_n, W_{2k+1}) \ge 2n - 1 \qquad \text{for all } k \ge 2,\ n \ge 3.$$
Surahmat [Sur06] conjectured (recorded in [Rad26, §4.3(j)]) that equality holds for every odd wheel whenever the cycle is strictly larger than the wheel:

> **Conjecture (Surahmat [Sur06]; [Rad26, §4.3(j)]).** For every integer $k \ge 2$ and every integer $n \ge 2k + 2$,
> $$R(C_n, W_{2k+1}) = 2n - 1.$$

(Surahmat, Baskoro, and Tomescu [SBT08] also formulated the broader range $n \ge 2k$ for $k \ge 2$ with $(n, k) \neq (4, 2)$.)

### Prior Work and Statement History

For general $k \ge 2$, Surahmat, Baskoro, and Tomescu [SBT06] proved $R(C_n, W_{2k+1}) = 2n - 1$ for $n \ge 5k - 1$. Chen, Cheng, Miao, and Ng [CCMN09] (and independently Shi [Shi10]) improved this to
$$n \ge 3k + 1 \qquad (\text{equivalently, } 2n \ge 3s - 1 \text{ where } s = 2k + 1).$$
For large $k$, Zhang, Broersma, and Chen [ZBC15, Theorem 4] established $R(C_n, W_{2k+1}) = 2n - 1$ for all $n \ge 2k + 502$, and Raeisi and Zaghian [RZ16] established it for all even $n \ge 2k + 500$. As summarized in Wang and Zhang [WZ25], combining these results gives the best general published range $n \ge 2k + \min\{k + 1, 502\}$ (plus even $n \ge 2k + 500$). For small wheels, $k = 2$ ($W_5$, all $n \ge 5$) was proved in [SBB04], and Shao and Jiang [SJ26] recently proved $R(C_8, W_7) = 15$, $R(C_9, W_7) = 17$, $R(C_{14}, W_{11}) = 27$, and $R(C_{15}, W_{11}) = 29$ (settling $n \in \{3k - 1, 3k\}$ for $k \in \{3, 5\}$). Recent bounds for large wheels and cycles appear in [DW26] and [ZC26], but neither yields exact values for $n \in \{3k - 1, 3k\}$ below $k = 500$.

A historical caveat noted in [SJ26, §1] bears explicit mention: Revision #12 (2009) of Radziszowski's survey briefly recorded $2n \ge 3s - 5$ (i.e., $n \ge 3k - 1$) attributing it to a then-forthcoming manuscript of Chen et al., whereas the published paper [CCMN09] and Revisions #13–#18 [Rad26] record only the published range $2n \ge 3s - 1$ ($n \ge 3k + 1$). Accordingly, the numerical values $6k - 1$ and $6k - 3$ were already implicit in the 2009 survey announcement; our contribution is to provide the first published proofs across the entire unresolved range ($495$ open cases for Theorem 1 and $247$ open cases for Theorem 2, $742$ newly proved cases in total) via a short, uniform elementary method valid for all $k \ge 6$ and all odd $k \ge 7$ without asymptotic constants.

### Main Results

> **Main Theorem.**
> 1. **Theorem 1.** For every integer $k \ge 6$, $R(C_{3k}, W_{2k+1}) = 6k - 1$.
> 2. **Theorem 2.** For every odd integer $k \ge 7$, $R(C_{3k-1}, W_{2k+1}) = 6k - 3$.

Combined with [CCMN09], Theorem 1 yields $R(C_n, W_{2k+1}) = 2n - 1$ for all $k \ge 6$ and all $n \ge 3k$ (settling all $495$ previously unproved cases $k \in \{6, \dots, 499\} \cup \{501\}$; note $k = 500$ is even $n = 1500 \ge 2k + 500$ in [RZ16] and $k \ge 502$ is in [ZBC15], whereas $k = 501$ has odd $n = 1503 < 2k + 502 = 1504$ and was covered by neither). Combined with Theorem 1, [CCMN09], and [SJ26] ($k \in \{3, 5\}$), Theorem 2 yields $R(C_n, W_{2k+1}) = 2n - 1$ for every odd integer $k \ge 3$ and every $n \ge 3k - 1$ (settling all $247$ previously unproved cases of odd $k \in \{7, \dots, 499\}$).

### Notation and Conventions

All graphs are finite and simple. Given a graph $G = (V, E)$, we call edges of $G$ **red** and edges of $\overline{G}$ **blue**. We say $G$ is **$(C_n, W_{2k+1})$-free** if $G$ contains no red $C_n$ and $\overline{G}$ contains no blue $W_{2k+1}$ (equivalently, for every $v \in V(G)$, the blue neighborhood $N_{\overline{G}}(v)$ induces no blue $C_{2k}$). We write $P_\ell$ for a path on $\ell$ vertices (length $\ell - 1$), $d_G(v)$ and $N_G(v)$ for the red degree and red neighborhood of $v$, $\delta(G)$ for the minimum red degree, $\alpha(G)$ for the independence number of $G$, $\kappa(G)$ for the vertex connectivity of $G$, $c(G)$ for the circumference of $G$, and $\nu(F)$ for the matching number of a graph $F$. A graph of order $m$ is **panconnected** if for every pair of distinct vertices $u, v$ and every integer $\ell$ with $d_G(u, v) + 1 \le \ell \le m$, there exists a $(u, v)$-path of order $\ell$.

---

## 2. Preliminaries and Structural Lemmas

We use the following classical theorems from extremal and Hamiltonian graph theory.

- **Theorem A (Dirac [Dir52]).** Let $G$ be a graph of order $m \ge 3$. If $\delta(G) \ge m/2$, then $G$ is Hamiltonian. If $G$ is $2$-connected, then $c(G) \ge \min\{m, 2\delta(G)\}$.
- **Theorem B (Ore [Ore63]).** Every graph $G$ of order $m \ge 3$ with $\delta(G) \ge (m+1)/2$ is Hamilton-connected (contains a Hamilton path $P_m$ between every pair of distinct vertices).
- **Theorem C (Bondy [Bon71]).** Every graph $G$ of order $m \ge 3$ with $\delta(G) > m/2$ is pancyclic (contains $C_\ell$ for every $3 \le \ell \le m$).
- **Theorem D (Williamson [Wil77]).** Every graph $G$ of order $m \ge 4$ with $\delta(G) \ge (m+2)/2$ is panconnected. In particular, every nonadjacent pair shares at least four common neighbors ($\operatorname{diam}(G) \le 2$), so between every pair of distinct vertices there exists a path of every vertex order $\ell \in \{3, 4, \dots, m\}$.
- **Theorem E (Brandt–Faudree–Goddard [BFG98]).** Every nonbipartite graph $G$ of order $N$ with $\delta(G) \ge (N+2)/3$ is weakly pancyclic with girth at most $4$; that is, $G$ contains $C_\ell$ for every $4 \le \ell \le c(G)$.
- **Theorem F (Rosta [Ros73]; Faudree–Schelp [FS74]).** For cycle–cycle Ramsey numbers with $r \ge 2k \ge 4$ and $(r, k) \neq (4, 2)$:
  $$R(C_r, C_{2k}) = \begin{cases} r + k - 1 & \text{if } r \text{ is even}, \\ \max\{r + k - 1,\ 4k - 1\} & \text{if } r \text{ is odd}. \end{cases}$$
- **Theorem G (Erdős–Gallai [EG59]).** If $H$ is a $2$-connected graph with $\delta(H) \ge d$, then between every pair of distinct vertices $x, y \in V(H)$ there exists an $(x, y)$-path of length at least $d$ (vertex order at least $d + 1$).
- **Theorem H (Moon–Moser [MM63]).** Let $F = (W, Y)$ be a balanced bipartite graph with $|W| = |Y| = k \ge 2$. If $d_F(w) + d_F(y) > k$ for every nonadjacent pair $(w, y) \in W \times Y$, then $F$ contains a Hamilton cycle $C_{2k}$.

We now prove six self-contained structural lemmas that drive both Theorem 1 and Theorem 2.

### Lemma 2.1 (General-$k$ Blue-Wheel Cut Dichotomy)
Let $k \ge 3$, let $G$ be a graph whose complement $\overline{G}$ contains no blue $W_{2k+1}$, and let $A, B \subseteq V(G)$ be disjoint vertex sets with no red edges between $A$ and $B$.
1. If $|B| \ge k$, then $\delta(G[A]) \ge |A| - k$.
2. If $|B| \ge k + 1$ and $\delta(G[A]) \le |A| - k$, then $\overline{G}[B]$ has at most one blue edge; equivalently, $G[B] \in \{K_{|B|}, K_{|B|} - e\}$.

*Proof.*
(1) If some $v \in A$ had at least $k$ blue neighbors $a_1, \dots, a_k \in A$, then $\{a_1, \dots, a_k\}$ and any $k$ vertices of $B$ would induce a blue $K_{k, k} \supset C_{2k}$ inside $N_{\overline{G}}(v)$, yielding a blue $W_{2k+1}$ with hub $v$, contradiction. Thus every $v \in A$ has at most $k - 1$ non-neighbors in $A \setminus \{v\}$, so $d_{G[A]}(v) \ge (|A| - 1) - (k - 1) = |A| - k$.

(2) Since $\delta(G[A]) \le |A| - k$, choose $v \in A$ with at least $k - 1$ blue neighbors $a_1, \dots, a_{k-1} \in A$. Suppose for contradiction that $\overline{G}[B]$ contains at least two blue edges. Then $\overline{G}[B]$ contains either a blue $P_3 = b_1 b_2 b_3$ or a blue $2K_2 = \{b_1 b_2, b_3 b_4\}$.
- If $\overline{G}[B]$ contains a blue $P_3 = b_1 b_2 b_3$, choose $k - 2$ additional distinct vertices $b_4, \dots, b_{k+1} \in B \setminus \{b_1, b_2, b_3\}$ (possible since $|B| \ge k + 1$). Inside $N_{\overline{G}}(v)$, the vertices $a_1, \dots, a_{k-1}$ are blue-complete to $B$, yielding the blue $C_{2k}$:
  $$a_1 - b_4 - a_2 - b_5 - \dots - a_{k-2} - b_{k+1} - a_{k-1} - b_1 - b_2 - b_3 - a_1$$
  (having $(k - 1) + (k - 2) + 3 = 2k$ distinct vertices), a blue $W_{2k+1}$ with hub $v$, contradiction.
- If $\overline{G}[B]$ contains a blue $2K_2 = \{b_1 b_2, b_3 b_4\}$, choose $k - 3$ additional distinct vertices $b_5, \dots, b_{k+1} \in B \setminus \{b_1, b_2, b_3, b_4\}$ (possible since $|B| \ge k + 1$ and $k \ge 3$). Inside $N_{\overline{G}}(v)$, we obtain the blue $C_{2k}$:
  $$a_1 - b_1 - b_2 - a_2 - b_3 - b_4 - a_3 - b_5 - \dots - a_{k-1} - b_{k+1} - a_1$$
  (for $k = 3$, this reads $a_1 b_1 b_2 a_2 b_3 b_4 a_1$; in general it has $(k - 1) + 4 + (k - 3) = 2k$ distinct vertices), yielding a blue $W_{2k+1}$ with hub $v$, contradiction. $\square$

### Lemma 2.2 (Paths in Near-Complete Graphs and Hub Joins)
1. For every integer $m \ge 5$, $K_m$ and $K_m - e$ are panconnected; in particular, between any two distinct vertices $u, v$ there exists a $(u, v)$-path of every vertex order $\ell \in \{3, 4, \dots, m\}$.
2. Let $B = \{v\} \cup Q$ be a graph in which $v$ is adjacent to every vertex of $Q$ ($|Q| = q \ge 2$) and $\delta(G[Q]) \ge d_Q \ge 0$. Then for every pair of distinct vertices $b_1, b_2 \in Q$ and every integer $\ell$ with
   $$3 \le \ell \le \max\!\big\{3,\ \min\{q + 1,\ d_Q + 2\}\big\},$$
   $G[B]$ contains a $(b_1, b_2)$-path of vertex order $\ell$.

*Proof.*
(1) Let $H = K_m - e$ ($m \ge 5$), let $u, v \in V(H)$ be distinct, and let $3 \le \ell \le m$.
- If $e = uv$: any $\ell - 2 \ge 1$ distinct vertices $w_1, \dots, w_{\ell-2} \in V(H) \setminus \{u, v\}$ yield the $(u, v)$-path $u w_1 \dots w_{\ell-2} v$ of order $\ell$.
- If $e = u z$ ($z \neq v$): choose $w_1 \in V(H) \setminus \{u, v, z\}$ (possible since $m \ge 5$). For $\ell = 3$, $u w_1 v$ avoids $uz$; for $\ell \ge 4$, choose any $\ell - 3$ distinct vertices $w_2, \dots, w_{\ell-2} \in V(H) \setminus \{u, v, w_1\}$ (possibly including $z$) to obtain $u w_1 w_2 \dots w_{\ell-2} v$, avoiding $uz$. Symmetrically if $e = vz$.
- If $e = xy$ with $\{x, y\} \cap \{u, v\} = \emptyset$: for $\ell \le m - 1$, pick $\ell - 2$ distinct vertices from $V(H) \setminus \{u, v, y\}$ to form $u w_1 \dots w_{\ell-2} v$ avoiding $y$. For $\ell = m$, pick $w \in V(H) \setminus \{u, v, x, y\}$ (possible since $m \ge 5$) and place $w$ between $x$ and $y$, ordering the remaining vertices arbitrarily to form a spanning $(u, v)$-path $u x w y \dots v$ avoiding $xy$.

(2) For $\ell = 3$, the path $b_1 v b_2$ has order $3$. Now suppose $4 \le \ell \le \min\{q + 1, d_Q + 2\}$, and set $r = \ell - 2$, so $2 \le r \le \min\{q - 1, d_Q\}$. Construct a path $u_1 u_2 \dots u_r$ in $G[Q \setminus \{b_2\}]$ greedily starting from $u_1 = b_1$: after selecting $u_1, \dots, u_i$ ($1 \le i \le r - 1$), the vertex $u_i$ has at least $d_Q$ neighbors in $Q$, of which at most $i$ lie in $\{u_1, \dots, u_{i-1}, b_2\}$. Since $i \le r - 1 \le d_Q - 1 < d_Q$, there exists a neighbor $u_{i+1} \in Q \setminus \{u_1, \dots, u_i, b_2\}$. Appending $v$ and $b_2$ yields the simple $(b_1, b_2)$-path $b_1 = u_1 u_2 \dots u_r v b_2$ in $G[B]$ of vertex order $r + 2 = \ell$. $\square$

### Lemma 2.3 (3-Vertex Long Path Lemma)
Let $H$ be a graph of order $m$ with minimum degree $\delta(H) \ge d \ge 4$ and $m \le 2d + 3$, and let $a_1, a_2, a_3 \in V(H)$ be three distinct vertices. Then there exist two distinct vertices $a_i, a_j \in \{a_1, a_2, a_3\}$ joined by a path in $H$ of vertex order $\ell$ satisfying $d \le \ell \le m$.

*Proof.*
- **Case 1: $H$ is $2$-connected.** By Theorem G (Erdős–Gallai), there is an $(a_1, a_2)$-path in $H$ of vertex order at least $d + 1 > d$.
- **Case 2: $H$ is disconnected.** Every connected component of $H$ has order at least $d + 1$. Since $m \le 2d + 3 < 3(d + 1)$, $H$ has exactly two components $D_1, D_2$, each of order $c_r \in \{d + 1, d + 2\}$. By the pigeonhole principle, two of $\{a_1, a_2, a_3\}$ lie in the same component $D_r$. Since $\delta(H[D_r]) \ge d \ge (d + 3)/2 \ge (c_r + 1)/2$ (as $d \ge 4$), Theorem B implies $H[D_r]$ is Hamilton-connected, yielding a path between them of order $c_r \ge d + 1 > d$.
- **Case 3: $H$ is connected and has a cut-vertex $w \in V(H)$.** Every vertex in a component $D$ of $H - w$ has at least $d - 1$ neighbors inside $D$, so $|D| \ge d$. Since $|V(H - w)| = m - 1 \le 2d + 2 < 3d$ (as $d \ge 4$), $H - w$ has exactly two components $D_1, D_2$, each with $|D_r| \in \{d, d + 1, d + 2\}$ and $\delta(H[D_r]) \ge d - 1$. Observe first that for each $r \in \{1, 2\}$, **every pair of distinct vertices in $D_r$ is joined inside $H[D_r]$ by a path of order at least $d$**:
  - if $|D_r| = d$, then $H[D_r] = K_d$, which has a Hamilton path $P_d$;
  - if $|D_r| = d + 1$, then $\delta(H[D_r]) \ge d - 1 \ge (d + 2)/2$ (as $d \ge 4$), so $H[D_r]$ is Hamilton-connected (Theorem B) and has $P_{d+1}$;
  - if $|D_r| = d + 2$ and $d \ge 5$, then $\delta(H[D_r]) \ge d - 1 \ge (d + 3)/2$, so $H[D_r]$ is Hamilton-connected (Theorem B) and has $P_{d+2}$;
  - if $|D_r| = d + 2$ and $d = 4$ ($|D_r| = 6$, $\delta(H[D_r]) \ge 3 = 6/2$), then $H[D_r]$ has a Hamilton cycle $C_6$ (Theorem A), whose longer arc between any two vertices has order at least $4 = d$.

  Now consider the placement of $\{a_1, a_2, a_3\}$:
  - If two of $\{a_1, a_2, a_3\}$ lie in the same $D_r$, the observation above immediately joins them by a path in $H[D_r]$ of order at least $d$.
  - Otherwise, WLOG $a_1 \in D_1$, $a_2 \in D_2$, and $a_3 = w$. Because $d_H(w) \ge d \ge 4$, $w$ has at least $2$ neighbors in at least one of $D_1, D_2$, say $D_r$. Pick $y \in (N_H(w) \cap D_r) \setminus \{a_r\}$; joining $y$ to $a_r$ by a path of order at least $d$ in $H[D_r]$ and prepending $w$ yields a $(w, a_r)$-path in $H[D_r \cup \{w\}]$ of order at least $d + 1 > d$. $\square$

### Lemma 2.4 (Universal Distance-$1$ Matching Bound via Moon–Moser)
Let $k \ge 3$, let $n$ be an integer with $n \le 3k + 5$, and let $G$ be a $(C_n, W_{2k+1})$-free graph. Fix a vertex $v \in V(G)$ with $d_G(v) \ge k$, and set $X = N_G(v)$ and $H = G[N_{\overline{G}}(v)]$. If $H$ contains a red cycle $C_{n-3}$, then
$$\nu(G[V(C_{n-3}), X]) \le k.$$

*Proof.*
Suppose for contradiction that $G[V(C_{n-3}), X]$ contains a red matching $\{e x_e : e \in E\}$ of size $k + 1$, where $E \subseteq V(C_{n-3})$ and $\{x_e : e \in E\} \subseteq X$. Label $C_{n-3} = c_0 c_1 \dots c_{n-4} c_0$ with indices modulo $L := n - 3$.

1. **$E$ is an independent set on $C_L$:** If $c_i, c_{i+1} \in E$, then the Hamilton path $c_i c_{i-1} \dots c_{i+1}$ of $C_L$ (order $n - 3$) closes through $x_{c_i} - v - x_{c_{i+1}}$ to form a red $C_n$, contradiction.
2. **Properties of $U := N_{C_L}(E) = (E + 1) \cup (E - 1) \subseteq V(C_L) \setminus E$:** Since $e \mapsto e + 1 \pmod L$ is injective, $|U| \ge |E + 1| = |E| = k + 1$. Moreover, every $w \in U$ is adjacent on $C_L$ to some $e \in E$, so $w$ has no red neighbor in $X \setminus \{x_e\}$ (else the Hamilton path of $C_L$ between $w$ and $e$ closes through that neighbor, $v$, and $x_e$ to a red $C_n$). Thus every $w \in U$ has at most one red neighbor in $X \cup \{v\}$ (and is always blue-adjacent to $v$).
3. **Existence of a doubly adjacent vertex $u \in U_2 := (E + 1) \cap (E - 1)$:** Every vertex of $E$ sends $2$ edges of $C_L$ into $U$, so $|U| + |U_2| = 2|E| = 2k + 2$. Since $U \subseteq V(C_L) \setminus E$, we have $|U| \le L - (k + 1) = n - k - 4$, whence
   $$|U_2| = 2k + 2 - |U| \ge 3k + 6 - n \ge 1$$
   (using $n \le 3k + 5$). Fix a vertex $u = c_i \in U_2$, so $c_{i-1}, c_{i+1} \in E$.
4. **Blue neighborhood of $u$:** Because $c_{i-1}, c_{i+1} \in E$, $u$ has no red neighbor in $X$ (any $x \in X$ differs from at least one of $x_{c_{i-1}}, x_{c_{i+1}}$, yielding a red $C_n$), so $X \cup \{v\} \subseteq N_{\overline{G}}(u)$. We claim that $U \setminus \{u\} \subseteq N_{\overline{G}}(u)$ as well. Take any $w = c_j \in U \setminus \{u\}$; since $U \cap E = \emptyset$ and $c_{i-1}, c_{i+1} \in E$, we have $j \notin \{i - 1, i, i + 1\}$.
   - If $c_j \in E + 1$ (so $c_{j-1} \in E$), then $c_{j-1} \neq c_{i-1}$ (as $j \neq i$). If $c_i c_j$ were red, then
     $$c_{i-1} c_{i-2} \dots c_{j+1} c_j c_i c_{i+1} \dots c_{j-1}$$
     would be a red Hamilton path of $C_L$ (order $n - 3$) joining $c_{i-1}, c_{j-1} \in E$, closing through $x_{c_{i-1}} - v - x_{c_{j-1}}$ to a red $C_n$, contradiction.
   - Symmetrically, if $c_j \in E - 1$ (so $c_{j+1} \in E$, $c_{j+1} \neq c_{i+1}$), then a red edge $c_i c_j$ would yield the red Hamilton path $c_{i+1} c_{i+2} \dots c_{j-1} c_j c_i c_{i-1} \dots c_{j+1}$ joining $c_{i+1}, c_{j+1} \in E$, contradiction.
5. **Blue $W_{2k+1}$ with hub $u$:** Choose any $k$-subset $W \subseteq U \setminus \{u\}$ (possible since $|U \setminus \{u\}| \ge k$). Inside $X \cup \{v\}$ (size $d_G(v) + 1 \ge k + 1$), choose a vertex $y^*$ maximizing the number of red edges between $y^*$ and $W$, and pick any $k$-subset $Y \subseteq (X \cup \{v\}) \setminus \{y^*\}$. Consider the blue bipartite subgraph $F := \overline{G}[W, Y] \subseteq \overline{G}[N_{\overline{G}}(u)]$:
   - Every $w \in W$ has at most one red neighbor in $X \cup \{v\}$, so $d_F(w) \ge k - 1$, and the total number of red edges between $W$ and $X \cup \{v\}$ is at most $k$.
   - If $y^*$ has $k$ red neighbors in $W$, then there are no red edges between $W$ and $Y$, so $F = K_{k, k} \supset C_{2k}$.
   - Otherwise, because $y^*$ maximizes red degree into $W$ and $\sum_{y \in X \cup \{v\}} |N_G(y) \cap W| \le k$, every $y \in Y$ has at most $\lfloor k/2 \rfloor$ red neighbors in $W$, so $d_F(y) \ge k - \lfloor k/2 \rfloor = \lceil k/2 \rceil$.
   - Consequently, for every nonadjacent pair $(w, y) \in W \times Y$,
     $$d_F(w) + d_F(y) \ge (k - 1) + \lceil k/2 \rceil > k \qquad (\text{as } k \ge 3).$$
   By Theorem H (Moon–Moser), $F$ contains a blue $C_{2k}$, giving a blue $W_{2k+1}$ with hub $u$, contradiction. $\square$

### Lemma 2.5 (Universal Distance-$2$ Matching Bounds via Disjoint Shifts)
Let $k \ge 4$, let $n \in \{3k, 3k - 1\}$ be even, and let $G$ be a $(C_n, W_{2k+1})$-free graph of order $2n - 1$ with $\delta(G) = d := n - k$. Fix $v \in V(G)$ with $d_G(v) = d$, set $X = N_G(v)$ and $H = G[N_{\overline{G}}(v)]$ (so $|V(H)| = 2n - 2 - d = n + k - 2$), and suppose $H$ contains a red cycle $C_{n-2}$ (leaving $T := V(H) \setminus V(C_{n-2})$ of order $|T| = k$).
1. If $n = 3k$ ($k \ge 4$ even, $d = 2k$, $L := n - 2 = 3k - 2$), then $\nu(G[V(C_{3k-2}), X]) \le k$.
2. If $n = 3k - 1$ ($k \ge 5$ odd, $d = 2k - 1$, $L := n - 2 = 3k - 3$), then $\nu(G[V(C_{3k-3}), X]) \le k - 1$.

*Proof.*
Let $M$ be the target contradiction matching size: $M = k + 1$ in (1), and $M = k$ in (2). Suppose for contradiction that $G[V(C_L), X]$ has a red matching $\{e x_e : e \in E\}$ of size $M$, with $E \subseteq V(C_L)$ ($L = n - 2$). Label $C_L = c_0 c_1 \dots c_{L-1} c_0$ with indices modulo $L$. Any red path of order $n - 3 = L - 1$ in $H$ between two distinct vertices of $E$ closes through their matched partners in $X$ and $v$ to form a red $C_n$.

1. **No distance-$2$ pairs in $E$:** If $c_i, c_{i+2} \in E$, then the arc $c_i c_{i-1} \dots c_{i+2}$ of $C_L$ has order $L - 1 = n - 3$ (omitting only $c_{i+1}$), giving a red $C_n$, contradiction. Hence $E$ is an independent set in the $2$-regular distance-$2$ graph $G_2$ on $C_L$.
2. **Disjointness of shifts $E + 1$ and $E - 1$:** If $c_r \in (E + 1) \cap (E - 1)$, then $c_{r-1}, c_{r+1} \in E$ lie at circular distance $2$ on $C_L$, impossible. Therefore
   $$|(E + 1) \cup (E - 1)| = |E + 1| + |E - 1| = 2M.$$
3. **Existence of $u \in U_2 := (E + 2) \cap (E - 2)$:** In $G_2$, the $M$ vertices of $E$ send $2M$ edges into $V(C_L) \setminus E$ (size $L - M$). In both (1) ($3(k + 1) = 3k + 3 > 3k - 2$) and (2) ($3k > 3k - 3$), we have $2M > L - M$, so by the pigeonhole principle there exists $u \in V(C_L) \setminus E$ with both $u - 2 \in E$ and $u + 2 \in E$. Relabel $C_L$ so $u = c_2$ (with $c_0, c_4 \in E$).
4. **Degree upper bound on $u = c_2$:**
   - First, $c_2$ has **no red neighbors in $X$**: any $x \in N_G(c_2) \cap X$ differs from at least one of $x_{c_0}, x_{c_4}$, and the long arc of $C_L$ from $c_2$ to that endpoint has order $L - 1 = n - 3$, forming a red $C_n$.
   - Second, for every $j \notin \{1, 2, 3\}$:
     - if $c_j \in E + 1$ (so $c_{j-1} \in E$, distinct from $c_0$ as $j \neq 1$), then a red chord $c_2 c_j$ yields the red $P_{L-1}$ $c_0 c_{L-1} \dots c_j c_2 c_3 \dots c_{j-1}$ (for $j = 0$, $c_0 c_2 c_3 \dots c_{L-1}$), omitting only $c_1$, contradiction;
     - symmetrically (under $r \mapsto 4 - r \pmod L$), if $c_j \in E - 1$ (so $c_{j+1} \in E$, distinct from $c_4$ as $j \neq 3$), then a red chord $c_2 c_j$ yields the red $P_{L-1}$ $c_4 c_5 \dots c_j c_2 c_1 c_0 c_{L-1} \dots c_{j+1}$ (for $j = 4$, $c_4 c_2 c_1 c_0 c_{L-1} \dots c_5$), omitting only $c_3$, contradiction.
   - Hence $c_2$ is blue-adjacent to every vertex of $F_0 := ((E + 1) \cup (E - 1)) \setminus \{c_1, c_2, c_3\}$. Note $c_1 \in E + 1$ (as $c_0 \in E$) and $c_3 \in E - 1$ (as $c_4 \in E$).

   Now split into (1) and (2):
   - **Proof of (1) ($n = 3k$, $M = k + 1$):** Since $|(E + 1) \cup (E - 1)| = 2k + 2$ and $F_0 \cup \{c_2\}$ omits only $\{c_1, c_3\}$ from $(E + 1) \cup (E - 1) \cup \{c_2\}$, we have $|F_0 \cup \{c_2\}| \ge 2k$. Thus $c_2$ has at most $L - 2k = k - 2$ red neighbors on $C_L$ and at most $|T| = k$ red neighbors in $T$, giving $d_G(c_2) \le (k - 2) + k = 2k - 2 < 2k = \delta(G)$, contradiction.
   - **Proof of (2) ($n = 3k - 1$, $M = k$, $L = 3k - 3$):** Here $|(E + 1) \cup (E - 1)| = 2k$.
     - If $c_2 \notin (E + 1) \cup (E - 1)$ (i.e., $c_1 \notin E$ and $c_3 \notin E$), then $|F_0 \cup \{c_2\}| = 2k + 1 - 2 = 2k - 1$, giving $d_G(c_2) \le (L - (2k - 1)) + |T| = (k - 2) + k = 2k - 2 < 2k - 1 = \delta(G)$, contradiction.
     - Otherwise, exactly one of $c_1, c_3$ lies in $E$ (they cannot both lie in $E$, being at distance $2$); by reflection $r \mapsto 4 - r \pmod L$, WLOG $c_1 \in E$. Then for every $j \notin \{1, 2, 3, 4\}$ with $c_j \in E + 2$ (so $c_{j-2} \in E$, distinct from $c_1$ as $j \neq 3$), a red chord $c_2 c_j$ yields the red $P_{L-1}$:
       $$c_1 c_0 c_{L-1} \dots c_{j+1} c_j c_2 c_3 \dots c_{j-2}$$
       (omitting only $c_{j-1}$; valid for all $j \in \{5, \dots, L - 1, 0\}$ since $j \notin \{1, 2, 3, 4\}$), contradiction! Thus $c_2$ is also blue-adjacent to every vertex of $(E + 2) \setminus \{c_1, c_2, c_3, c_4\}$.
     - We claim there exists a vertex $c_{e^* + 2} \in (E + 2) \setminus ((E + 1) \cup (E - 1) \cup \{c_1, c_2, c_3, c_4\})$. Consider the $k$ clockwise cyclic gaps $g_1, \dots, g_k \ge 1$ between consecutive elements of $E$ around $C_{3k-3}$; they satisfy $\sum_{i=1}^k g_i = 3k - 3$ and $g_i \neq 2$ for every $i$ (no distance-$2$ pairs in $E$). Could every gap satisfy $g_i \in \{1, 3\}$? Letting $a$ be the number of gaps equal to $1$, we would have $a \cdot 1 + (k - a) \cdot 3 = 3k - 2a = 3k - 3$, forcing $2a = 3$, impossible! Therefore at least one gap has length $g \ge 4$, starting at some $c_{e^*} \in E$ with $c_{e^*+1}, c_{e^*+2}, c_{e^*+3} \notin E$. Then $c_{e^*+2} \in E + 2$ lies outside $(E + 1) \cup (E - 1)$ (as $c_{e^*+1}, c_{e^*+3} \notin E$). Moreover, $c_{e^*+2} \notin \{c_1, c_2, c_3, c_4\}$:
       - $e^* + 2 \equiv 1 \implies e^* + 1 \equiv 0$, impossible since $c_0 \in E$;
       - $e^* + 2 \equiv 2 \implies e^* + 1 \equiv 1$, impossible since $c_1 \in E$;
       - $e^* + 2 \equiv 3 \implies e^* + 3 \equiv 4$, impossible since $c_4 \in E$;
       - $e^* + 2 \equiv 4 \implies e^* \equiv 2$, impossible since $c_2 \notin E$.
     - Hence $|F_0 \cup \{c_2, c_{e^*+2}\}| \ge (2k - 2) + 1 = 2k - 1$, giving $d_G(c_2) \le (L - (2k - 1)) + |T| = 2k - 2 < 2k - 1 = \delta(G)$, contradiction. $\square$

### Lemma 2.6 (Unified Hub-Join Cut-Closing Lemma)
Let $k \ge 6$ and $n \in \{3k - 1, 3k\}$, with $k$ odd when $n = 3k - 1$ (so $k \ge 7$ when $n = 3k - 1$). Let $G$ be a $(C_n, W_{2k+1})$-free graph of order $2n - 1$. Then $G$ contains no vertex cut $S$ separating $V(G) \setminus S$ into disjoint nonempty sets $A$ and $B = \{v\} \cup Q$ (no red edges between $A$ and $B$, with $v$ red-adjacent to every vertex of $Q$) satisfying all four conditions:
1. $|A| \ge 2k - 3$, with $|A| \ge 2k - 2$ when $k = 6$ or $n = 3k - 1$;
2. $|B| \ge k + 1$;
3. $|A| + |B| \ge n + k - 2$, and $|A| + |B| \ge n + k - 1$ whenever $n = 3k - 1$;
4. $2 \min\{|A|, |B|, \kappa(G)\} - |S| \ge 3$.

*Proof.*
Suppose for contradiction such a cut $(A, S, B)$ exists. By the set-version of Menger's theorem, there exist $m := \min\{|A|, |B|, \kappa(G)\}$ pairwise vertex-disjoint paths $P_1, \dots, P_m$ from $A$ to $B$ whose internal vertices all lie in $S$. Let $a_i \in A$, $b_i \in B$ be the endpoints of $P_i$, and $\ell_i \ge 1$ the number of internal $S$-vertices on $P_i$. Since $\sum_{i=1}^m (\ell_i - 1) \le |S| - m$, the number of paths with $\ell_i = 1$ (exact $2$-edge paths $a_i - s_i - b_i$) is at least
$$m - (|S| - m) = 2m - |S| \ge 3.$$
Relabel so $P_1, P_2, P_3$ have $\ell_i = 1$, and at least two of them (say $P_1, P_2$, after relabeling among $\{P_1, P_2, P_3\}$ if needed) satisfy $b_1, b_2 \in Q = B \setminus \{v\}$. By Lemma 2.1(1) (since $|A| \ge 2k - 3 \ge k$ and $|B| \ge k + 1 > k$),
$$\delta(G[A]) \ge |A| - k, \qquad \delta(G[B]) \ge |B| - k, \qquad \delta(G[Q]) \ge |B| - 1 - k = |Q| - k.$$
Notice that any $(a_i, a_j)$-path of order $\ell_A$ in $G[A]$ and $(b_i, b_j)$-path of order $\ell_B$ in $G[B]$ with $\ell_A + \ell_B = n - 2$ ($i \neq j$ among $\{1, 2, 3\}$) close through $s_i, s_j$ to form a red $C_n$. By Lemma 2.2(2), between $b_1, b_2 \in Q$, $G[B]$ contains a path of every order
$$3 \le \ell_B \le \max\{3,\ |B| - k + 1\}$$
(note $|Q| + 1 = |B| \ge |B| - k + 1$ since $k \ge 1$). We check all values of $|A|$:

- **Case 1: $|A| \ge 2k + 2$.** Then $\delta(G[A]) \ge |A| - k \ge (|A| + 2)/2$, so $G[A]$ is panconnected (Theorem D), containing an $(a_1, a_2)$-path of every order in $\{3, \dots, |A|\}$. Set $\ell_B := \max\{3, n - 2 - |A|\}$ and $\ell_A := n - 2 - \ell_B$.
  - Check $\ell_B \le \max\{3, |B| - k + 1\}$: if $\ell_B = 3$ this is immediate; otherwise $\ell_B = n - 2 - |A| \le |B| - k$ because $|A| + |B| \ge n + k - 2$, so $\ell_B < |B| - k + 1$.
  - Check $3 \le \ell_A \le |A|$: $\ell_A \le |A|$ holds since $\ell_B \ge n - 2 - |A|$; and if $\ell_B = 3$ then $\ell_A = n - 5 \ge 3$ (as $n \ge 18$), while if $\ell_B = n - 2 - |A|$ then $\ell_A = |A| \ge 3$.
  Hence $G[A]$ has $P_{\ell_A}$ and $G[B]$ has $P_{\ell_B}$, yielding $C_n$.

- **Case 2: $|A| = 2k + 1$.** Then $\delta(G[A]) \ge k + 1 = (|A| + 1)/2$, so $G[A]$ is Hamilton-connected (Theorem B), giving an $(a_1, a_2)$-path of order $\ell_A = 2k + 1$. Set $\ell_B = n - 2 - (2k + 1) = n - 2k - 3$. Since $n \ge 3k$ for $k \ge 6$ and $n \ge 3k - 1$ for $k \ge 7$, we have $\ell_B \ge 3$. Also $\ell_B = n - 2 - |A| \le |B| - k < |B| - k + 1$ (since $|A| + |B| \ge n + k - 2$). Lemma 2.2(2) gives a $(b_1, b_2)$-path of order $\ell_B$ in $G[B]$, yielding $C_n$.

- **Case 3: $|A| = 2k$.** By Lemma 2.1(2) (as $|B| \ge k + 1$), either $\delta(G[A]) \ge k + 1 = (|A| + 2)/2$ or $G[B] \in \{K_{|B|}, K_{|B|} - e\}$.
  - If $\delta(G[A]) \ge k + 1$: $G[A]$ is panconnected (Theorem D), giving an $(a_1, a_2)$-path of order $\ell_A = 2k$. Set $\ell_B = n - 2k - 2 \ge 4$; as above $\ell_B = n - 2 - |A| < |B| - k + 1$, so Lemma 2.2(2) yields $P_{\ell_B}$ in $G[B]$ and hence $C_n$.
  - If $G[B] \in \{K_{|B|}, K_{|B|} - e\}$: since $|B| \ge k + 1 \ge 7$, $G[B]$ has a $(b_1, b_2)$-path of every order in $\{3, \dots, |B|\}$ (Lemma 2.2(1)). Meanwhile $\delta(G[A]) \ge k = |A|/2$, so $G[A]$ has a Hamilton cycle $C_{2k}$ (Theorem A), whose longer arc between $a_1$ and $a_2$ has order $\ell_A \in [k + 1, 2k]$. Then $\ell_B := n - 2 - \ell_A$ satisfies $\ell_B \ge n - 2k - 2 \ge 4 \ge 3$ and $\ell_B \le n - k - 3 < n + k - 2 - 2k \le |B|$ (since $|A| + |B| \ge n + k - 2$), yielding $C_n$.

- **Case 4: $|A| = 2k - 1$.** By Lemma 2.1(2), either $\delta(G[A]) \ge k = (|A| + 1)/2$ or $G[B] \in \{K_{|B|}, K_{|B|} - e\}$.
  - If $\delta(G[A]) \ge k$: $G[A]$ is Hamilton-connected (Theorem B), giving an $(a_1, a_2)$-path of order $\ell_A = 2k - 1$. Then $\ell_B = n - 2k - 1 \ge 5 \ge 3$ and $\ell_B = n - 2 - |A| < |B| - k + 1$, so Lemma 2.2(2) gives $P_{\ell_B}$ in $G[B]$, yielding $C_n$.
  - If $G[B] \in \{K_{|B|}, K_{|B|} - e\}$: $G[B]$ has a path of every order in $\{3, \dots, |B|\}$ between every pair of $B$ (Lemma 2.2(1)). Apply Lemma 2.3 to $G[A]$ (order $2k - 1$, $d = k - 1 \ge 5$, $2k - 1 \le 2d + 3$) on $\{a_1, a_2, a_3\}$ to obtain an $(a_i, a_j)$-path of order $\ell_A \in [k - 1, 2k - 1]$. Then $\ell_B := n - 2 - \ell_A$ satisfies $\ell_B \ge n - 2k - 1 \ge 5 \ge 3$ and $\ell_B \le n - k - 1 = (n + k - 2) - (2k - 1) \le |B|$, yielding $C_n$.

- **Case 5: $|A| \in \{2k - 3, 2k - 2\}$** (with $|A| = 2k - 2$ when $k = 6$ or $n = 3k - 1$).
  - If $G[A] \in \{K_{|A|}, K_{|A|} - e\}$: since $|A| \ge 2k - 3 \ge 9$, Lemma 2.2(1) gives an $(a_1, a_2)$-path of order $\ell_A = |A|$. Then $\ell_B := n - 2 - |A|$ satisfies $\ell_B \ge n - 2k \ge 6 \ge 3$ and $\ell_B \le |B| - k < |B| - k + 1$, so Lemma 2.2(2) gives $P_{\ell_B}$ in $G[B]$, yielding $C_n$.
  - Otherwise, $\overline{G}[A]$ has at least two blue edges. Because $|A| \ge 2k - 3 \ge k + 1$, Lemma 2.1(2) (with the roles of $A$ and $B$ swapped) forces $\delta(G[B]) \ge |B| - k + 1$. By Condition (3):
    - when $n = 3k$, $|B| \ge (4k - 2) - (2k - 2) = 2k$;
    - when $n = 3k - 1$, $|B| \ge (4k - 2) - (2k - 2) = 2k$.
    Thus $|B| \ge 2k$ in all cases, so $\delta(G[B]) \ge |B| - k + 1 \ge (|B| + 2)/2$, and $G[B]$ is panconnected (Theorem D), containing a path of every order in $\{3, \dots, |B|\}$ between every pair of $B$. Meanwhile, $d := |A| - k$ satisfies $d \ge 4$ (when $|A| = 2k - 2$, $d = k - 2 \ge 4$ for $k \ge 6$; when $|A| = 2k - 3$, $k \ge 7$ so $d = k - 3 \ge 4$) and $|A| \le 2d + 3$ (as $2k - 3 = 2(k - 3) + 3$ and $2k - 2 = 2(k - 2) + 2$). Applying Lemma 2.3 to $G[A]$ on $\{a_1, a_2, a_3\}$ yields an $(a_i, a_j)$-path of order $\ell_A \in [|A| - k, |A|]$. Then $\ell_B := n - 2 - \ell_A$ satisfies $\ell_B \ge n - 2 - |A| \ge 6 \ge 3$ and $\ell_B \le n + k - 2 - |A| \le |B|$, closing with $P_{\ell_B}$ in $G[B]$ to a red $C_n$.

Every case yields a contradiction. $\square$

---

## 3. Proof of Theorem 1: $R(C_{3k}, W_{2k+1}) = 6k - 1$ for All $k \ge 6$

Let $k \ge 6$. The lower bound $R(C_{3k}, W_{2k+1}) \ge 6k - 1$ is witnessed by $2K_{3k-1}$. Suppose for contradiction that $G$ is a $(C_{3k}, W_{2k+1})$-free graph of order $N = 6k - 1$.

### Step 1: $\delta(G) = 2k$
For every vertex $v \in V(G)$, the blue neighborhood $H = G[N_{\overline{G}}(v)]$ is $(C_{3k}, C_{2k})$-free. By Theorem F,
$$R(C_{3k}, C_{2k}) = \max\{3k + k - 1,\ 4k - 1\} = 4k - 1$$
(for both even and odd $k$). Hence $|N_{\overline{G}}(v)| \le 4k - 2$, giving $d_G(v) = (6k - 2) - |N_{\overline{G}}(v)| \ge 2k$. Thus $\delta(G) \ge 2k$.

Suppose for contradiction that $\delta(G) \ge 2k + 1$. Note that $G$ is nonbipartite (else $\alpha(G) \ge \lceil (6k - 1)/2 \rceil = 3k \ge 2k + 1$, giving a blue $K_{2k+1} \supset W_{2k+1}$). Since $\delta(G) \ge 2k + 1 > (6k + 1)/3 = (N + 2)/3$, Theorem E implies $G$ is weakly pancyclic with girth at most $4$; as $G$ has no $C_{3k}$, we must have $c(G) < 3k$.
- If $G$ is $2$-connected, Theorem A gives $c(G) \ge \min\{6k - 1, 2\delta(G)\} \ge 4k + 2 > 3k$, contradiction.
- Otherwise $G$ has a vertex cut $S$ of size $s \le 1$. Every component of $G - S$ has order at least $\delta(G) + 1 - s \ge 2k + 1$. Since $3(2k + 1) > 6k - 1$, $G - S$ has exactly two components $A, B$ with $|A| \ge |B| \ge 2k + 1 > k$ and $|A| + |B| = 6k - 1 - s \ge 6k - 2$.
  - If $|A| \ge 3k$: Lemma 2.1(1) gives $\delta(G[A]) \ge |A| - k > |A|/2$ (as $|A| \ge 3k > 2k$), so $G[A]$ is pancyclic (Theorem C) and contains $C_{3k}$, contradiction.
  - If $|A| = 3k - 1$: then $s = 1$ ($S = \{x\}$) and $|B| = 3k - 1$. Lemma 2.1(1) gives $\delta(G[A]) \ge 2k - 1 \ge 3k/2 = (|A| + 1)/2$, so $G[A]$ and symmetrically $G[B]$ are Hamilton-connected (Theorem B). Since $d_G(x) \ge 2k + 1$, $x$ has at least $k + 1 \ge 2$ neighbors in $A$ or in $B$, closing a Hamilton path $P_{3k-1}$ to a red $C_{3k}$, contradiction.

Therefore $\delta(G) = 2k$.

### Step 2: $\kappa(G) \ge k + 2$ (and No $(k + 2)$-Cut Separating $|A'| \ge 3k - 4$ and $|B'| \ge 2k$)
Suppose for contradiction that $G$ has a minimum vertex cut $S$ of size $s = \kappa(G) \le k + 1$. Every component of $G - S$ has order at least $\delta(G) + 1 - s \ge 2k + 1 - (k + 1) = k$.
- **$G - S$ cannot have $r \ge 3$ components:** Pick any vertex $v$ in one component $C_1$; two other components $C_2, C_3$ each have size at least $k$ and have no red edges between them, so $C_2 \cup C_3 \subseteq N_{\overline{G}}(v)$ contains a blue $K_{k, k} \supset C_{2k}$, giving a blue $W_{2k+1}$ with hub $v$, contradiction.
- **Thus $G - S$ has exactly two components $A, B$** with $|A| \ge |B| \ge k$ and $|A| + |B| = 6k - 1 - s \ge 5k - 2$.
  - If $|A| \ge 3k$: Lemma 2.1(1) gives $\delta(G[A]) \ge |A| - k > |A|/2$, so $G[A]$ is pancyclic (Theorem C) and contains $C_{3k}$, contradiction.
  - Thus $|A| \le 3k - 1$, which forces $|B| \ge (5k - 2) - (3k - 1) = 2k - 1$ and $|A| \ge \lceil (5k - 2)/2 \rceil \ge 2k + 2$ (as $k \ge 6$). Hence $\delta(G[A]) \ge |A| - k \ge (|A| + 2)/2$, so $G[A]$ is panconnected (Theorem D).
  - For $s = 0$: impossible ($|A| \ge 3k$). For $s = 1$: $|A| = |B| = 3k - 1$, ruled out identically to Step 1 (since $d_G(x) \ge 2k$ gives at least $k \ge 2$ neighbors in $A$ or $B$).
  - For $2 \le s \le k + 1$: since $|A|, |B| \ge 2k - 1 \ge s$ and $S$ is a minimum $s$-cut, every nonempty $Y \subseteq S$ satisfies $|N_G(Y) \cap A| \ge |Y|$ (if $N_G(Y) \cap A = A$, then $|A| \ge s \ge |Y|$; otherwise $(S \setminus Y) \cup (N_G(Y) \cap A)$ separates $A \setminus N_G(Y)$ from $B$ and has size at least $s$), and symmetrically on $B$. Hall's theorem therefore yields $s \ge 2$ disjoint $2$-edge paths $a_i - s_i - b_i$ ($1 \le i \le s$) through $S$.
    - If $|B| \ge 2k + 2$: then $\delta(G[B]) \ge |B| - k \ge (|B| + 2)/2$, so $G[B]$ is also panconnected (Theorem D). Taking a $P_{2k}$ between $a_1, a_2$ in $G[A]$ and a $P_{k-2}$ between $b_1, b_2$ in $G[B]$ (note $3 \le k - 2 < 2k + 2$ as $k \ge 6$) gives a red $C_{3k}$ ($2k + (k - 2) + 2 = 3k$), contradiction.
    - If $2k - 1 \le |B| \le 2k + 1$: then $|A| = 6k - 1 - s - |B| \ge (5k - 2) - (2k + 1) = 3k - 3$. Since $G[A]$ is panconnected, it has both $P_{3k-4}$ and $P_{3k-5}$ between $a_1, a_2$ (as $3k - 5 \ge 3$). Meanwhile $\delta(G[B]) \ge |B| - k \ge (|B| - 1)/2$ (as $|B| \ge 2k - 1$), so $\operatorname{diam}(G[B]) \le 2$, giving a $P_2$ or $P_3$ between $b_1, b_2$ and hence a red $C_{3k}$ ($(3k - 4) + 2 + 2 = (3k - 5) + 3 + 2 = 3k$), contradiction.

This proves $\kappa(G) \ge k + 2$. We also record one immediate consequence for $(k + 2)$-cuts:

- **Claim:** $G$ has no $(k + 2)$-cut $S'$ separating $V(G) \setminus S'$ into disjoint sets $A', B'$ (no red edges between them) with $|A'| \ge 3k - 4$ and $|B'| \ge 2k$.
  *Proof.* Since $\kappa(G) \ge k + 2$, $S'$ is a minimum $(k + 2)$-cut with $|A'|, |B'| \ge 2k > k + 2$, so Hall's theorem (as above, requiring no connectivity of $G[A']$ or $G[B']$) gives $k + 2 \ge 2$ disjoint $2$-edge paths $a_i - s_i - b_i$ through $S'$. By Lemma 2.1(1), $\delta(G[A']) \ge |A'| - k \ge (|A'| + 2)/2$ (since $|A'| \ge 3k - 4 \ge 2k + 2$ for $k \ge 6$), so $G[A']$ is panconnected (Theorem D), giving both $P_{3k-4}$ and $P_{3k-5}$ between $a_1, a_2$. Meanwhile $|B'| \ge 2k$ and $\delta(G[B']) \ge |B'| - k \ge |B'|/2 > (|B'| - 1)/2$, so $\operatorname{diam}(G[B']) \le 2$, giving a $P_2$ or $P_3$ between $b_1, b_2$ and closing to a red $C_{3k}$. $\square$

### Step 3: Local Cycle, König Matching Bound, and Final Separation
Fix a vertex $v \in V(G)$ with $d_G(v) = 2k$, and set $X = N_G(v)$ ($|X| = 2k$) and $H = G[N_{\overline{G}}(v)]$ ($|V(H)| = 4k - 2$).

- **Case A: $k \ge 6$ is even.** Set $L = 3k - 2$ (even, $L \ge 2k$). By Theorem F, $R(C_{3k-2}, C_{2k}) = (3k - 2) + k - 1 = 4k - 3 < 4k - 2 = |V(H)|$, so $H$ contains a red $C_{3k-2}$; let $T = V(H) \setminus V(C_{3k-2})$ ($|T| = k$). By Lemma 2.5(1), $\nu(G[V(C_{3k-2}), X]) \le k$.
- **Case B: $k \ge 7$ is odd.** Set $L = 3k - 3$ (even, $L \ge 2k$). By Theorem F, $R(C_{3k-3}, C_{2k}) = (3k - 3) + k - 1 = 4k - 4 < 4k - 2 = |V(H)|$, so $H$ contains a red $C_{3k-3}$; let $T = V(H) \setminus V(C_{3k-3})$ ($|T| = k + 1$). By Lemma 2.4 (since $3k \le 3k + 5$ and $d_G(v) = 2k \ge k$), $\nu(G[V(C_{3k-3}), X]) \le k$.

In both cases, by König's theorem, choose a vertex cover $Z = Z_C \cup Z_X$ ($Z_C \subseteq V(C_L)$, $Z_X \subseteq X$, $|Z| \le k$) covering all red edges between $V(C_L)$ and $X$. Set
$$S := T \cup Z, \qquad A := V(C_L) \setminus Z_C, \qquad B := \{v\} \cup (X \setminus Z_X).$$
Then $S$ separates $A$ and $B = \{v\} \cup Q$ ($Q := X \setminus Z_X$), with $|S| = |T| + |Z| \le 2k$ in Case A and $|S| \le 2k + 1$ in Case B; $|A| = L - |Z_C| \ge 2k - 2$ in Case A and $|A| \ge 2k - 3$ in Case B; $|B| = 2k + 1 - |Z_X| \ge k + 1$; and $|A| + |B| = 6k - 1 - |S| \ge 4k - 2 = n + k - 2$.

- **Subcase 1: $|B| = k + 1$** (so $|Z_X| = k$, $|Z_C| = 0$, $A = V(C_L)$, $|A| = L \ge 3k - 3$). Pick any $q \in Q$ ($|Q| = k$). Because $N_G(q) \subseteq (B \setminus \{q\}) \cup S$ and $d_G(q) \ge 2k$, the set $S_q := N_G(q) \cap S$ satisfies $|S_q| \ge 2k - k = k$.
  - If $\nu(G[S_q, A]) \ge 2$, choose two matched edges $s_1 a_1, s_2 a_2$ ($s_1, s_2 \in S_q$, $a_1, a_2 \in A$). Since $|A| \ge 3k - 3 \ge 2k + 2$ (as $k \ge 6$), Lemma 2.1(1) gives $\delta(G[A]) \ge |A| - k \ge (|A| + 2)/2$, so $G[A]$ is panconnected (Theorem D), giving an $(a_1, a_2)$-path of order $3k - 3$; closing with $a_2 s_2 q s_1 a_1$ yields a red $C_{3k}$, contradiction.
  - If $\nu(G[S_q, A]) \le 1$, König's theorem gives a vertex cover $W \subseteq S_q \cup A$ of size at most $1$ covering all red edges between $S_q$ and $A$. Then $S' := (S \setminus S_q) \cup W$ separates $A' := A \setminus W$ (size $\ge L - 1 \ge 3k - 4$) from $B' := B \cup (S_q \setminus W)$ (size $\ge (k + 1) + (k - 1) = 2k$), and has size
    $$|S'| \le |S| - k + 1 \le (2k + 1) - k + 1 = k + 2.$$
    Since $\kappa(G) \ge k + 2$, we must have $|S'| = k + 2$, contradicting the Claim in Step 2.

- **Subcase 2: $|B| \ge k + 2$.** Then $\min\{|A|, |B|, \kappa(G)\} \ge k + 2$ (as $|A| \ge 2k - 3 \ge k + 3$ for $k \ge 6$), so
  $$2\min\{|A|, |B|, \kappa(G)\} - |S| \ge 2(k + 2) - (2k + 1) = 3.$$
  All four hypotheses of Lemma 2.6 are satisfied (with $n = 3k$, and $|A| \ge 2k - 2$ when $k = 6$), yielding a contradiction.

This completes the proof of Theorem 1. $\square$

---

## 4. Proof of Theorem 2: $R(C_{3k-1}, W_{2k+1}) = 6k - 3$ for All Odd $k \ge 7$

Let $k \ge 7$ be odd (so $n := 3k - 1$ is even). The lower bound $R(C_{3k-1}, W_{2k+1}) \ge 6k - 3$ is witnessed by $2K_{3k-2}$. Suppose for contradiction that $G$ is a $(C_{3k-1}, W_{2k+1})$-free graph of order $N = 6k - 3$.

### Step 1: $\delta(G) = 2k - 1$
For every vertex $v \in V(G)$, the blue neighborhood $H = G[N_{\overline{G}}(v)]$ is $(C_{3k-1}, C_{2k})$-free. Since $3k - 1$ is even, Theorem F gives
$$R(C_{3k-1}, C_{2k}) = (3k - 1) + k - 1 = 4k - 2.$$
Hence $|N_{\overline{G}}(v)| \le 4k - 3$, so $d_G(v) = (6k - 4) - |N_{\overline{G}}(v)| \ge 2k - 1$. Thus $\delta(G) \ge 2k - 1$.

Suppose for contradiction that $\delta(G) \ge 2k$. Note $G$ is nonbipartite (else $\alpha(G) \ge \lceil (6k - 3)/2 \rceil = 3k - 1 \ge 2k + 1$, giving a blue $K_{2k+1} \supset W_{2k+1}$). Since $\delta(G) \ge 2k > (6k - 1)/3 = (N + 2)/3$, Theorem E implies $G$ is weakly pancyclic with girth at most $4$; hence $c(G) < 3k - 1$.
- If $G$ is $2$-connected, Theorem A gives $c(G) \ge \min\{6k - 3, 2\delta(G)\} \ge 4k > 3k - 1$, contradiction.
- Otherwise $G$ has a vertex cut $S$ of size $s \le 1$. Every component of $G - S$ has order at least $\delta(G) + 1 - s \ge 2k$. Since $3(2k) > 6k - 3$, $G - S$ has exactly two components $A, B$ with $|A| \ge |B| \ge 2k > k$ and $|A| + |B| = 6k - 3 - s \ge 6k - 4$.
  - If $|A| \ge 3k - 1$: Lemma 2.1(1) gives $\delta(G[A]) \ge |A| - k > |A|/2$ (as $|A| \ge 3k - 1 > 2k$), so $G[A]$ is pancyclic (Theorem C) and contains $C_{3k-1}$, contradiction.
  - If $|A| = 3k - 2$: then $s = 1$ ($S = \{x\}$) and $|B| = 3k - 2$. Lemma 2.1(1) gives $\delta(G[A]) \ge 2k - 2 \ge (3k - 1)/2 = (|A| + 1)/2$ (as $k \ge 3$), so $G[A]$ and symmetrically $G[B]$ are Hamilton-connected (Theorem B). Since $d_G(x) \ge 2k$, $x$ has at least $k \ge 2$ neighbors in $A$ or in $B$, closing a Hamilton path $P_{3k-2}$ to a red $C_{3k-1}$, contradiction.

Therefore $\delta(G) = 2k - 1$.

### Step 2: $\kappa(G) \ge k + 1$
Suppose for contradiction that $G$ has a minimum vertex cut $S$ of size $s = \kappa(G) \le k$. Every component of $G - S$ has order at least $\delta(G) + 1 - s \ge 2k - k = k$.
- **$G - S$ cannot have $r \ge 3$ components:** Exactly as in Section 3, two components $C_2, C_3$ of size at least $k$ form a blue $K_{k, k} \supset C_{2k}$ inside $N_{\overline{G}}(v)$ for any $v \in C_1$, yielding a blue $W_{2k+1}$, contradiction.
- **Thus $G - S$ has exactly two components $A, B$** with $|A| \ge |B| \ge k$ and $|A| + |B| = 6k - 3 - s \ge 5k - 3$.
  - If $|A| \ge 3k - 1$: Lemma 2.1(1) gives $\delta(G[A]) \ge |A| - k > |A|/2$, so $G[A]$ is pancyclic (Theorem C) and contains $C_{3k-1}$, contradiction.
  - Thus $|A| \le 3k - 2$, which forces $|B| \ge (5k - 3) - (3k - 2) = 2k - 1$ and $|A| \ge \lceil (5k - 3)/2 \rceil \ge 2k + 2$ (as $k \ge 7$: $\lceil 32/2 \rceil = 16 = 2(7) + 2$). Hence $\delta(G[A]) \ge |A| - k \ge (|A| + 2)/2$, so $G[A]$ is panconnected (Theorem D).
  - For $s = 0$: impossible ($|A| \ge 3k - 1$). For $s = 1$: $|A| = |B| = 3k - 2$, ruled out identically to Step 1 (since $d_G(x) \ge 2k - 1$ gives at least $k \ge 2$ neighbors in $A$ or $B$).
  - For $2 \le s \le k$: since $|A|, |B| \ge 2k - 1 \ge s$ and $S$ is a minimum $s$-cut, Hall's theorem gives $s \ge 2$ disjoint $2$-edge paths $a_i - s_i - b_i$ ($1 \le i \le s$) through $S$.
    - If $|B| \ge 2k + 2$: then $G[B]$ is also panconnected (Lemma 2.1(1) + Theorem D). Taking a $P_{2k}$ between $a_1, a_2$ in $G[A]$ and a $P_{k-3}$ between $b_1, b_2$ in $G[B]$ (note $3 \le k - 3 < 2k + 2$ as $k \ge 7$) gives a red $C_{3k-1}$ ($2k + (k - 3) + 2 = 3k - 1$), contradiction.
    - If $2k - 1 \le |B| \le 2k + 1$: then $|A| = 6k - 3 - s - |B| \ge (5k - 3) - (2k + 1) = 3k - 4$. Since $G[A]$ is panconnected, it has both $P_{3k-5}$ and $P_{3k-6}$ between $a_1, a_2$ (as $3k - 6 \ge 3$). Meanwhile $\delta(G[B]) \ge |B| - k \ge (|B| - 1)/2$, so $\operatorname{diam}(G[B]) \le 2$, giving a $P_2$ or $P_3$ between $b_1, b_2$ and hence a red $C_{3k-1}$ ($(3k - 5) + 2 + 2 = (3k - 6) + 3 + 2 = 3k - 1$), contradiction.

This proves $\kappa(G) \ge k + 1$.

### Step 3: Local Cycle, Gap-Parity Matching Bound, and Final Separation
Fix a vertex $v \in V(G)$ with $d_G(v) = 2k - 1$, and set $X = N_G(v)$ ($|X| = 2k - 1$) and $H = G[N_{\overline{G}}(v)]$ ($|V(H)| = 4k - 3$). Since $L := 3k - 3$ is even ($k$ odd) and $L \ge 2k$, Theorem F gives
$$R(C_{3k-3}, C_{2k}) = (3k - 3) + k - 1 = 4k - 4 < 4k - 3 = |V(H)|,$$
so $H$ contains a red cycle $C_{3k-3}$; let $T := V(H) \setminus V(C_{3k-3})$ ($|T| = k$).

By Lemma 2.5(2), $\nu(G[V(C_{3k-3}), X]) \le k - 1$. By König's theorem, choose a vertex cover $Z = Z_C \cup Z_X$ ($Z_C \subseteq V(C_{3k-3})$, $Z_X \subseteq X$, $|Z| \le k - 1$) covering all red edges between $V(C_{3k-3})$ and $X$. Set
$$S := T \cup Z, \qquad A := V(C_{3k-3}) \setminus Z_C, \qquad B := \{v\} \cup (X \setminus Z_X).$$
Then $S$ separates $A$ and $B = \{v\} \cup Q$ ($Q := X \setminus Z_X$), and:
1. $|A| = (3k - 3) - |Z_C| \ge (3k - 3) - (k - 1) = 2k - 2$;
2. $|B| = 2k - |Z_X| \ge 2k - (k - 1) = k + 1$;
3. $|S| = |T| + |Z| \le 2k - 1$, so $|A| + |B| = 6k - 3 - |S| \ge 4k - 2 = (3k - 1) + k - 1 = n + k - 1$;
4. $\min\{|A|, |B|, \kappa(G)\} \ge k + 1$ (since $|A| \ge 2k - 2 > k + 1$ for $k \ge 7$), so
   $$2\min\{|A|, |B|, \kappa(G)\} - |S| \ge 2(k + 1) - (2k - 1) = 3.$$

All four hypotheses of Lemma 2.6 hold (with $n = 3k - 1$), yielding a contradiction. This proves Theorem 2 and completes the proof of the Main Theorem. $\square$

---

## 5. Independent Computational Verification

Every proof in Sections 2–4 is purely combinatorial and valid for all $k \ge 6$ (Theorem 1) and all odd $k \ge 7$ (Theorem 2) without computer assistance. To provide an independent concrete sanity check of the constructions, finite boundary instances, and parameter arithmetic, the accompanying zero-float Python verification script (`verify.sh`, invoking `python3 -I src/verify_general_k.py` with zero `assert` statements) checks in under $1$ second:
1. **Lower-bound structure checks:** Order, component-size ($m < n$), and complement-bipartiteness checks on the $2K_{3k-1}$ ($k = 6, \dots, 20$) and $2K_{3k-2}$ (odd $k = 7, \dots, 19$) lower-bound constructions (which structurally forbid $C_n$ in the red graph and triangles—hence $W_{2k+1}$—in the blue complement).
2. **Lemma 2.1(2) explicit blue $C_{2k}$ cycles:** Exact vertex-distinctness, length, and blue-edge verification for both the blue-$P_3$ and blue-$2K_2$ constructions across all $k = 3, \dots, 50$.
3. **Lemma 2.2(1)–(2):** Exhaustive verification of panconnectedness of $K_m - e$ for $m = 5, \dots, 12$ (and confirmation of the $m = 4$ non-Hamiltonian-path obstruction), plus deterministic checks of the greedy hub-join walk on $d_Q$-regular circulant graphs $Q$ ($q = 4, \dots, 14$) for the pair $(0, \lfloor q/2 \rfloor)$ across all orders $3 \le \ell \le \max\{3, \min\{q + 1, d_Q + 2\}\}$.
4. **Lemma 2.3 tight boundary ($d = 4$, $|D_r| = 6$, $\delta \ge 3$):** Exhaustive verification across all $2^{15} = 32{,}768$ labeled $6$-vertex graphs ($1{,}858$ have $\delta \ge 3$, $0$ failures to contain a path of order at least $4$ between every pair of distinct vertices).
5. **Lemma 2.4 ($D = 1$) & Lemma 2.5 ($D = 2$):** Exhaustive verification (up to rotation fixing $c_0 \in E$) of the $|U|, |U_2|$ bounds and explicit Hamilton paths for a witness $u \in U_2$ in Lemma 2.4 across all $44$ independent sets of size $k + 1$ on $C_{3k-3}$ for $k \in \{5, 6, 7\}$, and of the explicit $P_{L-1}$ paths, gap-parity witness $c_{e^*+2}$ (in Lemma 2.5(2)), and forbidden-neighbor counts in Lemma 2.5(1)–(2) across all $28 + 495 + 15 + 210 = 748$ distance-$2$-free sets ($L = 16, 22$ for $k = 6, 8$ and $L = 12, 18$ for $k = 5, 7$, $0$ failures).
6. **Step 2 ($2 \le s$, $|B| \ge 2k - 1$) & Step 3 cut-parameter arithmetic:** Exact integer arithmetic verification of all $261{,}110$ Step 3 cut-parameter tuples $(k, |Z_C|, |Z_X|, |A|, |B|, |S|)$ and all $2$-component Step 2 splits with $s \ge 2$ and $|B| \ge 2k - 1$ (covering the main non-trivial range after $s \in \{0, 1\}$ and $|A| \ge n$) across every $k \in [6, 100]$ (Theorem 1) and every odd $k \in [7, 99]$ (Theorem 2), checking every hypothesis and path-order interval in Lemma 2.6 and Sections 3–4.

---

## References

- **[BFG98]** S. Brandt, R. Faudree, and W. Goddard, *Weakly pancyclic graphs*, J. Graph Theory **27** (1998), 141–176.
- **[Bon71]** J. A. Bondy, *Pancyclic graphs I*, J. Combin. Theory Ser. B **11** (1971), 80–84.
- **[CCMN09]** Y. Chen, T. C. E. Cheng, Z. Miao, and C. T. Ng, *The Ramsey numbers for cycles versus wheels of odd order*, Appl. Math. Lett. **22** (2009), 1875–1876.
- **[Dir52]** G. A. Dirac, *Some theorems on abstract graphs*, Proc. London Math. Soc. (3) **2** (1952), 69–81.
- **[DW26]** L. DeBiasio and T. Wimbish, *On the Ramsey numbers of wheels, cycles, and stars*, arXiv:2604.11937 (April 2026).
- **[EG59]** P. Erdős and T. Gallai, *On maximal paths and circuits of graphs*, Acta Math. Acad. Sci. Hungar. **10** (1959), 337–356.
- **[FS74]** R. J. Faudree and R. H. Schelp, *All Ramsey numbers for cycles in graphs*, Discrete Math. **8** (1974), 313–329.
- **[MM63]** J. W. Moon and L. Moser, *On Hamiltonian bipartite graphs*, Israel J. Math. **1** (1963), 163–165.
- **[Ore63]** O. Ore, *Hamilton connected graphs*, J. Math. Pures Appl. **42** (1963), 21–27.
- **[Rad26]** S. P. Radziszowski, *Small Ramsey Numbers*, Electron. J. Combin. Dynamic Survey DS1, Revision #18 (April 24, 2026).
- **[Ros73]** V. Rosta, *On a Ramsey-type problem of J. A. Bondy and P. Erdős, I & II*, J. Combin. Theory Ser. B **15** (1973), 94–120.
- **[RZ16]** G. Raeisi and A. Zaghian, *Ramsey number of wheels versus cycles and trees*, Canad. Math. Bull. **59** (1) (2016), 190–196.
- **[SBB04]** Surahmat, E. T. Baskoro, and H. J. Broersma, *The Ramsey numbers of large cycles versus small wheels*, Integers **4** (2004), #A10.
- **[SBT06]** Surahmat, E. T. Baskoro, and I. Tomescu, *The Ramsey numbers of large cycles versus wheels*, Discrete Math. **306** (2006), 3334–3337.
- **[SBT08]** Surahmat, E. T. Baskoro, and I. Tomescu, *The Ramsey numbers of large cycles versus odd wheels*, Graphs Combin. **24** (2008), 53–58.
- **[Shi10]** L. Shi, *Ramsey numbers of long cycles versus books or wheels*, European J. Combin. **31** (2010), 828–838.
- **[SJ26]** Z. Shao and H. Jiang, *Hamilton-connected cores and five cycle–wheel Ramsey numbers*, arXiv:2609.39508 (September 2026).
- **[Sur06]** Surahmat, *Cycle–wheel Ramsey numbers: some results, open problems and conjectures*, Math Track **2** (2006), 56–64.
- **[Wil77]** J. E. Williamson, *Panconnected graphs. II*, Period. Math. Hungar. **8** (1977), 105–116.
- **[WZ25]** Z. Wang and Y. Zhang, *Ramsey numbers of cycles versus multiple wheels*, Filomat **39** (33) (2025), 11961–11967.
- **[ZBC15]** Y. Zhang, H. Broersma, and Y. Chen, *Three results on cycle–wheel Ramsey numbers*, Graphs Combin. **31** (2015), 2467–2479.
- **[ZC26]** Y. Zhang and Y. Chen, *New bounds for Ramsey numbers involving graphs with a center*, arXiv:2604.13850 (April 2026).
