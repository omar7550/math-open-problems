# Exact Multicolor Girth Ramsey Numbers $R_\ell(C_{\le \ell+1}) = 2\ell + 3$ for All Even $\ell \ge 14$

## 1. Introduction and Main Result

For integers $\ell \ge 2$ and $g \ge 3$, let $C_{\le g-1}$ denote the family of all cycles of length at most $g - 1$. The multicolor Ramsey number $R_\ell(C_{\le \ell+1})$ is the least positive integer $N$ such that every $\ell$-edge-coloring of the complete graph $K_N$ contains a monochromatic cycle of length at most $\ell + 1$; equivalently, $R_\ell(C_{\le \ell+1}) - 1$ is the maximum order $n$ of a complete graph $K_n$ admitting an edge decomposition into $\ell$ spanning subgraphs each of girth at least $\ell + 2$.

Zhu, Sun, Wu, and Zhang [ZhuSWZ20] determined $R_\ell(C_{\le \ell+1})$ for all odd $\ell \ge 3$ and for all even $\ell \le 12$:
- for every odd $\ell \ge 3$, $R_\ell(C_{\le \ell+1}) = 2\ell + 3$;
- for even $\ell \le 12$, $R_4(C_{\le 5}) = 12$, $R_6(C_{\le 7}) = 16$, and $R_\ell(C_{\le \ell+1}) = 2\ell + 3$ for $\ell \in \{8, 10, 12\}$.

They left the case of even $\ell \ge 14$ open. (We note in passing a typographical error in Radziszowski's survey [Rad26, §6.3.2(r)], which records $R_6(C_{\le 7}) = 12$ in place of the value $16$ proved in [ZhuSWZ20].)

The purpose of this paper is to settle all remaining cases.

**Theorem 1.1.** *For every even integer $\ell \ge 14$,*
$$R_\ell(C_{\le \ell+1}) = 2\ell + 3.$$

Combined with the results of [ZhuSWZ20], Theorem 1.1 completes the exact evaluation of $R_\ell(C_{\le \ell+1})$ for all $\ell \ge 3$:
$$R_\ell(C_{\le \ell+1}) = \begin{cases} 12 & \text{if } \ell = 4, \\ 16 & \text{if } \ell = 6, \\ 2\ell + 3 & \text{if } \ell \in \{3, 5\} \text{ or } \ell \ge 7. \end{cases}$$

Our proof is completely self-contained and separates cleanly into two parts:
1. **Upper bound (Section 2).** Using Euler's formula and Kuratowski's theorem, we prove that every simple graph $G$ with excess $e(G) - v(G) = 3$ (and hence, by deleting edges down to excess $3$, every simple graph with excess $e(G) - v(G) \ge 3$) and girth at least $g$ satisfies $e(G) \ge \frac{9}{4} g$, with strict improvement $e(G) \ge \frac{5}{2} g$ unless $G$ contains a subdivision of $K_{3,3}$. This yields $\operatorname{ex}(2\ell + 3, C_{\le \ell+1}) \le 2\ell + 5$ and hence $R_\ell(C_{\le \ell+1}) \le 2\ell + 3$ for all $\ell \ge 7$ (both even and odd), and simultaneously locates $\ell = 6$ as the largest value where the Turán bound fails to force $R_\ell(C_{\le \ell+1}) \le 2\ell + 3$.
2. **Lower bound (Sections 3–5).** For every even $\ell = 2k \ge 14$, we construct an explicit $\mathbb{Z}_\ell$-cyclic decomposition of $K_{2\ell + 2}$ on $(\mathbb{Z}_{2k} \times \{0, 1\}) \sqcup \{u, v\}$ into $\ell$ spanning subgraphs of exact girth $\ell + 2$: one Hamiltonian cycle with two crossing chords (color $0$) and $\ell - 1$ Hamiltonian cycles each with one antipodal chord (colors $1, \dots, \ell - 1$). The entire construction reduces to an explicit starter tuple $(A_0, A_1, t_1, t_2)$, which we give in closed form across the four residue classes $k \bmod 4$.

---

## 2. Self-Contained Upper Bound for All $\ell \ge 7$

For a finite multigraph $H$ (allowing loops and parallel edges), let $v(H) = |V(H)|$, $e(H) = |E(H)|$, and define the *excess* of $H$ to be $t(H) = e(H) - v(H)$.

**Lemma 2.1 (Girth-Excess Inequality).** *Let $G$ be a simple graph of girth $g(G) \ge g \ge 3$ with $e(G) - v(G) = t \in \{0, 1, 2, 3\}$. Then*
$$e(G) \ge \begin{cases} g & \text{if } t = 0, \\ \tfrac{3}{2} g & \text{if } t = 1, \\ 2 g & \text{if } t = 2, \\ \tfrac{9}{4} g & \text{if } t = 3. \end{cases}$$
*Moreover, when $t = 3$, one has $e(G) \ge \frac{5}{2} g$ unless $G$ contains a subdivision of $K_{3,3}$.*

*Proof.* Denote the claimed lower bound for excess $t$ by $B(t)$, so $B(0) = g$, $B(1) = \frac{3}{2} g$, $B(2) = 2g$, and $B(3) = \frac{9}{4} g$. Notice that $B$ is super-subadditive in the sense that for all integers $t_1, t_2 \ge 0$ with $t_1 + t_2 = t - 1 \le 2$,
$$B(t_1) + B(t_2) \ge \begin{cases} 2g > \tfrac{3}{2} g & (t = 1), \\ \tfrac{5}{2} g > 2g & (t = 2), \\ 3g > \tfrac{5}{2} g & (t = 3), \end{cases}$$
and for every partition of $t \in \{1, 2, 3\}$ into $c \ge 2$ positive integers $t_1 + \cdots + t_c = t$, we have $\sum_{i=1}^c B(t_i) \ge \frac{7}{2} g > \frac{5}{2} g$ when $t = 3$ and $\ge 3g > 2g$ when $t = 2$.

We proceed by induction on $t \in \{0, 1, 2, 3\}$.

*Base case $t = 0$.* Since $e(G) = v(G)$, $G$ is not a forest, so $G$ contains a cycle and therefore $e(G) \ge g = B(0)$.

*Inductive step $t \in \{1, 2, 3\}$.* Perform the following reductions on $G$:
1. Iteratively delete any vertex of degree $0$ or $1$. Deleting an isolated vertex increases $e - v$ by $1$ without changing $e$; deleting a degree-$1$ vertex together with its incident edge preserves $e - v$ and decreases $e$ by $1$.
2. Delete any acyclic component (which has $e_i - v_i = -1$, so deleting it increases $e - v$ and decreases $e$) and any unicyclic component (which has $e_i - v_i = 0$, preserving $e - v$ and decreasing $e$).
3. If the resulting graph $G_1$ has excess $t' > t$, delete any edge lying on a cycle of $G_1$ (reducing $e - v$ by $1$ without decreasing girth) and repeat steps 1–2 until the remaining graph $G'$ satisfies $\delta(G') \ge 2$, every component $G'_i$ has $t(G'_i) \ge 1$, $e(G') \le e(G)$, $g(G') \ge g$, and $\sum_i t(G'_i) = t$.

If $G'$ has $c \ge 2$ components, then by the induction hypothesis applied to each component (each has $1 \le t(G'_i) < t$),
$$e(G) \ge e(G') = \sum_{i=1}^c e(G'_i) \ge \sum_{i=1}^c B(t(G'_i)) > \tfrac{5}{2} g \ge B(t)$$
(and for $t = 2$, $2 \cdot \frac{3}{2} g = 3g > 2g$).

Thus we may assume $G'$ is connected, $\delta(G') \ge 2$, and $e(G') - v(G') = t$. Suppress every degree-$2$ vertex of $G'$ by replacing each maximal path whose internal vertices all have degree $2$ by a single weighted edge $e$ of length $\ell(e) \ge 1$. This produces a connected multigraph $H$ with $\delta(H) \ge 3$, $e(H) - v(H) = t$, $\sum_{e \in E(H)} \ell(e) = e(G')$, and the property that every simple cycle $C$ of $H$ (including a loop of length $1$ or a digon of two parallel edges) satisfies $\sum_{e \in C} \ell(e) \ge g$. Note also that
$$3 v(H) \le \sum_{x \in V(H)} \deg_H(x) = 2 e(H) = 2 v(H) + 2t \implies v(H) \le 2t \quad \text{and} \quad e(H) \le 3t.$$

We now consider four exhaustive cases for $H$:

- **Case 1: $H$ contains a self-loop $e_0$.** Then $\ell(e_0) \ge g$. If $v(H) = 1$, then $H$ consists of $t + 1$ loops, so $e(G') \ge (t + 1) g \ge \frac{5}{2} g$ for $t \ge 2$ and $2g > \frac{3}{2} g$ for $t = 1$. If $v(H) \ge 2$, let $G''$ be obtained from $G'$ by deleting the open subdivided path corresponding to $e_0$; then $G''$ has $e(G'') - v(G'') = t - 1 \ge 0$ and girth $\ge g$, so by induction $e(G') = \ell(e_0) + e(G'') \ge g + B(t - 1) > \frac{5}{2} g$ (for $t = 3$) and $> B(t)$ (for $t \in \{1, 2\}$).

- **Case 2: $H$ is loopless and has a bridge $b$.** Deleting $b$ splits $H$ into two connected components $H_1, H_2$. Because $\delta(H) \ge 3$, every vertex of $H_1$ and $H_2$ has degree at least $2$, so both components contain cycles and satisfy $t(H_1), t(H_2) \ge 0$ with $t(H_1) + t(H_2) = (e(H) - 1) - v(H) = t - 1$. Restoring the edge lengths gives two vertex-disjoint subgraphs of $G'$ of excesses $t(H_1), t(H_2)$, so by induction
  $$e(G') > B(t(H_1)) + B(t(H_2)) > B(t)$$
  (and $\ge 3g > \frac{5}{2} g$ when $t = 3$).

- **Case 3: $H$ is loopless, bridgeless, and has a cut-vertex $x$.** Splitting $H$ at $x$ partitions $E(H)$ into two non-empty edge-disjoint connected subgraphs $H_1, H_2$ with $V(H_1) \cap V(H_2) = \{x\}$. Because $H$ is bridgeless, $\deg_{H_1}(x) \ge 2$ and $\deg_{H_2}(x) \ge 2$, so $\delta(H_i) \ge 2$ and hence $t(H_i) \ge 0$ for $i = 1, 2$. Moreover,
  $$t(H_1) + t(H_2) = (e(H_1) + e(H_2)) - (v(H_1) + v(H_2)) = e(H) - (v(H) + 1) = t - 1.$$
  By induction on the corresponding edge-disjoint subgraphs of $G'$, $e(G') \ge B(t(H_1)) + B(t(H_2)) > B(t)$ (and $\ge 3g > \frac{5}{2} g$ when $t = 3$).

- **Case 4: $H$ is loopless and $2$-connected ($v(H) \ge 2$).**
  - *Subcase 4a: $H$ is planar.* Fix a planar embedding of $H$. By Euler's formula, the number of faces is $f = e(H) - v(H) + 2 = t + 2$. Because $H$ is loopless and $2$-connected with $v(H) \ge 2$, the boundary of every face is a simple cycle of $H$ (of at least $2$ edges), and every edge of $H$ lies on the boundary of exactly two distinct faces. Summing the cycle lengths over all $f = t + 2$ faces gives
    $$2 e(G') = \sum_{F \text{ face}} \sum_{e \in \partial F} \ell(e) \ge (t + 2) g \implies e(G') \ge \frac{t + 2}{2} g.$$
    For $t = 1, 2, 3$ this yields $\frac{3}{2} g, 2g, \frac{5}{2} g$ respectively.
  - *Subcase 4b: $H$ is non-planar.* By Kuratowski's theorem [Kur30], $H$ contains a subdivision of $K_5$ or $K_{3,3}$. Since $e(K_5) = 10$ and $e(H) \le 3t \le 9$, $H$ cannot contain a subdivision of $K_5$. Since $v(K_{3,3}) = 6$ and $e(K_{3,3}) = 9$, and $v(H) \le 2t$, $e(H) \le 3t$, a subdivision of $K_{3,3}$ can occur only when $t = 3$, forcing $v(H) = 6$, $e(H) = 9$, and $H \cong K_{3,3}$ (so $G'$ is a subdivision of $K_{3,3}$). Now $K_{3,3}$ contains $9$ four-cycles, and every edge of $K_{3,3}$ lies in exactly $4$ of them. Summing the lengths of these $9$ cycles in $G'$ yields
    $$4 e(G') = \sum_{C \in \mathcal{C}_4(K_{3,3})} \sum_{e \in C} \ell(e) \ge 9 g \implies e(G') \ge \frac{9}{4} g.$$

In every case $e(G) \ge e(G') \ge B(t)$, and when $t = 3$ we have $e(G) \ge \frac{5}{2} g$ unless $G' \subseteq G$ is a subdivision of $K_{3,3}$. $\square$

**Theorem 2.2.** *For every integer $\ell \ge 7$, $\operatorname{ex}(2\ell + 3, C_{\le \ell+1}) \le 2\ell + 5$, and consequently $R_\ell(C_{\le \ell+1}) \le 2\ell + 3$.*

*Proof.* Suppose for contradiction that a simple graph $G$ on $v(G) = 2\ell + 3$ vertices has girth $g(G) \ge \ell + 2$ and $e(G) \ge 2\ell + 6$. Deleting arbitrary edges until $e(G_0) = 2\ell + 6$ gives a spanning subgraph $G_0 \subseteq G$ with $e(G_0) - v(G_0) = 3$ and $g(G_0) \ge \ell + 2$. By Lemma 2.1 with $t = 3$ and $g = \ell + 2$,
$$4(2\ell + 6) = 4 e(G_0) \ge 9(\ell + 2) \implies 8\ell + 24 \ge 9\ell + 18 \implies \ell \le 6,$$
contradicting $\ell \ge 7$. Thus $\operatorname{ex}(2\ell + 3, C_{\le \ell+1}) \le 2\ell + 5$.

Now consider any $\ell$-edge-coloring of $K_{2\ell + 3}$. Since
$$e(K_{2\ell + 3}) = \binom{2\ell + 3}{2} = (2\ell + 3)(\ell + 1) = \ell(2\ell + 5) + 3,$$
by the pigeonhole principle at least one color class has at least $\lceil (\ell(2\ell + 5) + 3)/\ell \rceil = 2\ell + 6$ edges, and therefore contains a cycle of length at most $\ell + 1$. Hence $R_\ell(C_{\le \ell+1}) \le 2\ell + 3$. $\square$

**Remark 2.3 (The threshold $\ell = 6$).** At $\ell = 6$, the inequality $4(2\ell + 6) \ge 9(\ell + 2)$ holds with equality ($72 = 72$). Subdividing each of the $9$ edges of $K_{3,3}$ once produces a simple graph on $6 + 9 = 15 = 2\ell + 3$ vertices with $18 = 2\ell + 6$ edges and exact girth $8 = \ell + 2$, showing $\operatorname{ex}(15, C_{\le 7}) \ge 18$. Thus the Turán-based upper-bound argument of Theorem 2.2 ceases to hold precisely at $\ell = 6$ (where [ZhuSWZ20] proved $R_6(C_{\le 7}) = 16$).

---

## 3. Two-Ring $\mathbb{Z}_\ell$-Cyclic Decomposition Framework

Fix an integer $k \ge 7$ and set $\ell = 2k \ge 14$. To prove $R_\ell(C_{\le \ell+1}) \ge 2\ell + 3$, we partition $E(K_{4k + 2})$ into $2k$ spanning subgraphs $G_0, G_1, \dots, G_{2k - 1}$, each of exact girth $2k + 2 = \ell + 2$.

Let the vertex set of $K_{4k + 2}$ be
$$V = (\mathbb{Z}_{2k} \times \{0, 1\}) \sqcup \{u, v\},$$
consisting of two rings $R_0 = \mathbb{Z}_{2k} \times \{0\}$, $R_1 = \mathbb{Z}_{2k} \times \{1\}$, and two fixed hubs $u, v$. Define the $\mathbb{Z}_{2k}$-action $\sigma_s$ ($s \in \mathbb{Z}_{2k}$) by
$$\sigma_s(x, i) = (x + s \bmod 2k, i) \quad (x \in \mathbb{Z}_{2k},\ i \in \{0, 1\}), \qquad \sigma_s(u) = u, \qquad \sigma_s(v) = v.$$
Under this action, $E(K_{4k + 2})$ partitions into:
- **$4$ hub orbits** of size $2k$: $\{u, (x, 0)\}$, $\{u, (y, 1)\}$, $\{v, (x, 0)\}$, $\{v, (y, 1)\}$;
- **$k - 1$ internal orbits in $R_0$** of size $2k$: $\{(x, 0), (x + d, 0)\}$ for $1 \le d \le k - 1$;
- **$k - 1$ internal orbits in $R_1$** of size $2k$: $\{(y, 1), (y + d, 1)\}$ for $1 \le d \le k - 1$;
- **$2k$ cross-orbits between $R_0$ and $R_1$** of size $2k$: $\{(x, 0), (x + d, 1)\}$ for $d \in \mathbb{Z}_{2k}$ (the directed cross-difference of an edge between $(x, 0)$ and $(y, 1)$ is $y - x \bmod 2k$);
- **$2$ antipodal half-orbits** of size $k$:
  $$D_0 = \{\{(x, 0), (x + k, 0)\} : 0 \le x < k\}, \qquad D_1 = \{\{(y, 1), (y + k, 1)\} : 0 \le y < k\};$$
- **$1$ fixed edge** $\{u, v\}$.

In total, $2k(4 + 2(k - 1) + 2k) + 2k + 1 = 8k^2 + 6k + 1 = \binom{4k + 2}{2}$.

Partition each ring into its lower half $L_i = \{0, \dots, k - 1\} \times \{i\}$ and upper half $U_i = \{k, \dots, 2k - 1\} \times \{i\}$. We encode vertices of $U_0 \sqcup U_1$ via a bipartite grid $K_{k, k}$ with rows $\mathsf{r}(r) = (r + k, 0) \in U_0$ ($0 \le r < k$) and columns $\mathsf{c}(c) = (c + k, 1) \in U_1$ ($0 \le c < k$). Note that the directed cross-difference of an edge between $\mathsf{r}(r)$ and $\mathsf{c}(c)$ is simply $(c + k) - (r + k) = c - r \in \{-(k - 1), \dots, k - 1\}$.

**Definition 3.1 (Starter Tuple).** A *valid starter tuple* for $k \ge 7$ consists of $(A_0, A_1, t_1, t_2, d_0, d_1, j_1)$ satisfying:
1. $A_0 = (a_0, \dots, a_{k-1})$ and $A_1 = (b_0, \dots, b_{k-1})$ are permutations of $\{0, \dots, k - 1\}$ whose consecutive absolute differences $\{|a_i - a_{i-1}| : 1 \le i < k\}$ and $\{|b_i - b_{i-1}| : 1 \le i < k\}$ both equal $\{1, \dots, k - 1\}$.
2. $t_1$ and $t_2$ are vertex-disjoint alternating paths of $k$ vertices each in $K_{k, k}$ that together partition all $2k$ vertices $\{\mathsf{r}(0), \dots, \mathsf{r}(k - 1), \mathsf{c}(0), \dots, \mathsf{c}(k - 1)\}$, with $t_1$ starting at a column $\mathsf{c}(c_0)$ and $t_2$ starting at a row $\mathsf{r}(r_0)$.
3. The $2k - 2$ edges of $t_1 \cup t_2$ realize all integers in $\{-(k - 1), \dots, k - 1\} \setminus \{d_{\mathrm{miss}}\}$ as directed cross-differences $c - r$, for some $d_{\mathrm{miss}} \in \{-(k - 1), \dots, k - 1\} \setminus \{0\}$.
4. Setting $x_0 = a_{k-1}$ and $y_0 = b_{k-1}$, we have $x_0 = c_0 = r_0 = d_0$ and $y_0 \equiv r_0 + k + d_{\mathrm{miss}} \pmod{2k}$.
5. For the integer $j_1$ with $1 \le j_1 \le \lfloor (k - 1)/2 \rfloor$, we have $t_1[2j_1] = \mathsf{c}(d_1)$ (using $0$-based indexing on $t_1$ and $A_1$) and $A_1[k - 1 - 2j_1] = d_1$.

**Proposition 3.2.** *If a valid starter tuple exists for $k \ge 7$, then $K_{4k + 2}$ admits an edge decomposition into $2k$ spanning subgraphs $G_0, \dots, G_{2k - 1}$, each of exact girth $2k + 2$. In particular, $R_{2k}(C_{\le 2k + 1}) \ge 4k + 3$.*

*Proof.* Define two internally vertex-disjoint paths $P_1, P_2$ of length $2k + 1$ from $u$ to $v$:
$$P_1 = (u, p_1, \dots, p_{2k}, v), \qquad P_2 = (u, q_1, \dots, q_{2k}, v),$$
where $(p_1, \dots, p_k) = ((a_0, 0), \dots, (a_{k-1}, 0))$, $(p_{k+1}, \dots, p_{2k}) = t_1$, $(q_1, \dots, q_k) = ((b_0, 1), \dots, (b_{k-1}, 1))$, and $(q_{k+1}, \dots, q_{2k}) = t_2$. By Conditions 1–2, $H_0 = P_1 \cup P_2$ is a Hamiltonian cycle of $K_{4k + 2}$ of length $4k + 2$.

We verify that $H_0$ contains exactly one edge from every full $\mathbb{Z}_{2k}$-orbit:
- At $u$: $p_1 \in R_0$ and $q_1 \in R_1$, covering both $u$-hub orbits.
- At $v$: since $t_1$ has length $k$ starting at a column ($\in R_1$) and $t_2$ has length $k$ starting at a row ($\in R_0$), for odd $k$ we have $p_{2k} \in R_1, q_{2k} \in R_0$ while for even $k$ we have $p_{2k} \in R_0, q_{2k} \in R_1$; in either parity, both $v$-hub orbits are covered.
- Internal ring orbits: since $A_0, A_1$ lie in $\{0, \dots, k - 1\}$, the cyclic distance in $\mathbb{Z}_{2k}$ between consecutive vertices equals their absolute difference, so by Condition 1 every internal orbit in $R_0$ and $R_1$ is covered once.
- Cross-orbits: by Condition 3, the $2k - 2$ edges inside $t_1 \cup t_2$ cover all residues in $\mathbb{Z}_{2k} \setminus \{k, d_{\mathrm{miss}} \bmod 2k\}$. By Condition 4, the entry edge $\{p_k, p_{k+1}\} = \{(x_0, 0), (c_0 + k, 1)\}$ has cross-difference $(c_0 + k) - x_0 \equiv k \pmod{2k}$, and the entry edge $\{q_k, q_{k+1}\} = \{(y_0, 1), (r_0 + k, 0)\}$ has cross-difference $y_0 - (r_0 + k) \equiv d_{\mathrm{miss}} \pmod{2k}$. Thus all $2k$ cross-orbits are covered once.

Now define the two antipodal starter chords
$$e_0 = \{(d_0, 0), (d_0 + k, 0)\} \in D_0, \qquad e_1 = \{(d_1, 1), (d_1 + k, 1)\} \in D_1,$$
and set $H_s = \sigma_s(H_0)$ for $0 \le s < 2k$. Define the $2k$ color classes:
$$G_0 = H_0 \cup \{e_0, \{u, v\}\}, \qquad G_s = H_s \cup \{\sigma_s(e_0)\} \ \ (1 \le s \le k - 1), \qquad G_s = H_s \cup \{\sigma_{s-k}(e_1)\} \ \ (k \le s \le 2k - 1).$$
The $2k$ cycles $H_0, \dots, H_{2k-1}$ partition all full orbits; $\{\sigma_s(e_0) : 0 \le s < k\} = D_0$; $\{\sigma_{s-k}(e_1) : k \le s < 2k\} = D_1$; and $\{u, v\}$ lies only in $G_0$. Hence $G_0, \dots, G_{2k - 1}$ partition $E(K_{4k + 2})$.

It remains to compute the girth of every $G_s$:
- By Condition 4, $e_0 = \{p_k, q_{k+1}\}$ joins vertices at distance $k + (k + 1) = 2k + 1$ along $H_0$ in both directions. Thus for $1 \le s \le k - 1$, $G_s \cong H_0 \cup \{e_0\}$ has only three cycles, of lengths $2k + 2$, $2k + 2$, and $4k + 2$, so $g(G_s) = 2k + 2$.
- For $s = 0$, the two chords $\{u, v\}$ and $e_0 = \{p_k, q_{k+1}\}$ cross on $H_0$ and partition $H_0$ into four arcs in cyclic order:
  $$u \xrightarrow{\ k\ } p_k \xrightarrow{\ k+1\ } v \xrightarrow{\ k\ } q_{k+1} \xrightarrow{\ k+1\ } u.$$
  Any cycle in $G_0$ uses $0$ chords (length $4k + 2$), $1$ chord (length $2k + 2$), or both crossing chords together with two opposite arcs (length $k + k + 2 = 2k + 2$ or $(k + 1) + (k + 1) + 2 = 2k + 4$). Thus $g(G_0) = 2k + 2$.
- For $k \le s \le 2k - 1$, note that $e_1$ is antipodal in $R_1$, so $\sigma_k(e_1) = e_1$ and therefore $\sigma_{s - k}(e_1) = \sigma_s(e_1)$, giving $G_s = \sigma_s(H_0 \cup \{e_1\}) \cong H_0 \cup \{e_1\}$. By Condition 5, $e_1 = \{p_{k + 1 + 2j_1}, q_{k - 2j_1}\}$ joins vertices at distance $(k + 1 + 2j_1) + (k - 2j_1) = 2k + 1$ along $H_0$ via $u$, and hence also $4k + 2 - (2k + 1) = 2k + 1$ via $v$. Thus $g(G_s) = 2k + 2$. $\square$

---

## 4. Explicit All-Differences Ring Paths $A_0$ and $A_1$

For any integer $k \ge 2$, define the *standard Walecki path* $W_k = (w_0, w_1, \dots, w_{k-1})$ on $\{0, \dots, k - 1\}$ by
$$W_k = (0,\ k - 1,\ 1,\ k - 2,\ 2,\ k - 3,\ \dots),$$
so $w_{2i} = i$ ($0 \le i \le \lfloor (k - 1)/2 \rfloor$) and $w_{2i+1} = k - 1 - i$ ($0 \le i \le \lfloor k/2 \rfloor - 1$). Its consecutive differences are $k - 1, k - 2, \dots, 1$, its endpoint is $w_{k-1} = \lfloor k/2 \rfloor$, and its reversal $W_k^{\mathrm{rev}}$ ends at $0$ with
$$W_k^{\mathrm{rev}}[k - 1 - 2j] = j \qquad \text{for } 0 \le j \le \lfloor (k - 1)/2 \rfloor.$$
For the single case $k = 12$ we also use the *flipped Walecki path* $\overline{W}_k = (k - 1 - w_i)_{i=0}^{k-1}$, which ends at $\lfloor (k - 1)/2 \rfloor = 5$; its reversal $\overline{W}_{12}^{\mathrm{rev}}$ ends at $11$ and satisfies $\overline{W}_{12}^{\mathrm{rev}}[11 - 2j] = 11 - j$ (in particular $\overline{W}_{12}^{\mathrm{rev}}[3] = 7$ at $j = 4$).

For the residue classes $k = 4q + 1$ and $k = 4q$ ($q \ge 2$), we require an all-differences path on $\{0, \dots, k - 1\}$ ending at $1$ whose entry at index $k - 1 - 2(q - 1)$ equals $q$.

**Lemma 4.1 (All-Differences Paths Ending at $1$).** *Define $B_k$ recursively for $k \ge 2$ ($k \notin \{5\}$) by the base cases*
$$B_2 = (0, 1), \quad B_3 = (0, 2, 1), \quad B_4 = (3, 0, 2, 1), \quad B_6 = (4, 0, 5, 2, 3, 1),$$
$$B_7 = (2, 5, 3, 4, 0, 6, 1), \quad B_9 = (3, 5, 4, 7, 2, 6, 0, 8, 1),$$
*and for all $k \ge 8$ ($k \ne 9$) by the $4$-step recursion*
$$B_k = (B_{k-4} + 2) \mathbin{\Vert} (k - 1,\ 0,\ k - 2,\ 1),$$
*where $B_{k-4} + 2$ shifts every entry of $B_{k-4}$ by $+2$. For every $q \ge 2$ and $k \in \{4q, 4q + 1\}$, define*
$$A_1^{(k)} = \begin{cases} B_k & \text{if } q \text{ is odd}, \\ (B_{k-6} + 3) \mathbin{\Vert} (k - 2,\ 0,\ k - 1,\ 2,\ k - 3,\ 1) & \text{if } q \text{ is even}. \end{cases}$$
*Then $A_1^{(k)}$ is a permutation of $\{0, \dots, k - 1\}$ with consecutive absolute differences $\{1, \dots, k - 1\}$, last vertex $1$, and*
$$A_1^{(k)}[k - 1 - 2(q - 1)] = q.$$

*Proof.* By direct inspection, every base case $B_r$ ($r \in \{2, 3, 4, 6, 7, 9\}$) is a permutation of $\{0, \dots, r - 1\}$ ending at $1$ with consecutive absolute differences $\{1, \dots, r - 1\}$. In the $4$-step recursion, $B_{k-4} + 2$ visits $\{2, \dots, k - 3\}$, ends at $1 + 2 = 3$, and realizes differences $\{1, \dots, k - 5\}$; the appended $4$-tuple $(k - 1, 0, k - 2, 1)$ visits the remaining vertices $\{0, 1, k - 2, k - 1\}$, ends at $1$, and contributes the edges
$$|3 - (k - 1)| = k - 4, \quad |(k - 1) - 0| = k - 1, \quad |0 - (k - 2)| = k - 2, \quad |(k - 2) - 1| = k - 3,$$
completing $\{1, \dots, k - 1\}$. Similarly, in the $6$-step ending (where $k - 6 \in \{4q - 6, 4q - 5\} \ge 2$ and $k - 6 \ne 5$ because $q \ge 2$ is even), $B_{k-6} + 3$ visits $\{3, \dots, k - 4\}$, ends at $4$, and realizes $\{1, \dots, k - 7\}$; the appended $6$-tuple $(k - 2, 0, k - 1, 2, k - 3, 1)$ visits $\{0, 1, 2, k - 3, k - 2, k - 1\}$, ends at $1$, and contributes differences
$$|4 - (k - 2)| = k - 6, \quad k - 2, \quad k - 1, \quad k - 3, \quad k - 5, \quad k - 4,$$
completing $\{1, \dots, k - 1\}$.

Finally, we check the entry at $j = q - 1$. In the $4$-step recursion, every $4$-step suffix contributes $(B_k[k - 1], B_k[k - 3]) = (1, 0)$ and shifts all earlier entries by $+2$ while increasing their distance from the end by $4$ (i.e., $j \mapsto j + 2$). By induction on $t \ge 0$, for every $B_n$ built by $t$ applications of the $4$-step recursion on top of a base $B_{n - 4t}$ ending at $1$,
$$B_n[n - 1 - 2(2t)] = 2t + 1.$$
- When $q = 2t + 1 \ge 3$ is odd, we have $k \in \{8t + 4, 8t + 5\}$ and $j = q - 1 = 2t$. For $t \ge 1$, every intermediate index $k - 4i$ ($0 \le i < t$) satisfies $k - 4i \ge k - 4(t - 1) = 4t + 8 \ge 12$, so the definition of $B_k$ performs at least $t$ consecutive applications of the $4$-step recursion on top of $B_{k - 4t}$ (and $k - 4t \in \{4t + 4, 4t + 5\} \ge 8$, with $B_8$ built from $B_4$ and $B_9$ a base case; note that Section 5.4 uses $\overline{W}_{12}^{\mathrm{rev}}$ rather than $A_1^{(12)}$ for $k = 12$). Because $B_{k - 4t}$ ends at $1$, it follows that $B_k[k - 1 - 4t] = B_{k - 4t}[(k - 4t) - 1] + 2t = 1 + 2t = q$.
- When $q = 2s \ge 2$ is even, we have $j = q - 1 = 2s - 1$. For $q = 2$ ($j = 1$), the $6$-step tail gives $A_1^{(k)}[k - 3] = 2 = q$ directly (since $A_1^{(k)}$ ends with $(\dots, 2, k - 3, 1)$). For even $q = 2s \ge 4$, we have $j - 3 = 2(s - 2) \ge 0$ even; for $s = 2$ ($t = 0$), $B_{k-6}$ itself ends at $1$, while for $s \ge 3$ ($t = s - 2 \ge 1$), every intermediate index $(k - 6) - 4i$ ($0 \le i < t$) satisfies $(k - 6) - 4i \ge 4s + 6 \ge 18$, so $B_{k-6}$ performs $t = s - 2$ consecutive $4$-step recursions on top of $B_{k - 6 - 4t}$ (which ends at $1$). Thus $B_{k-6}[(k - 6) - 1 - 2(2s - 4)] = 2(s - 2) + 1 = 2s - 3$, and shifting by $+3$ gives $A_1^{(k)}[k - 1 - 2(2s - 1)] = (2s - 3) + 3 = 2s = q$. $\square$

---

## 5. Explicit Alternating Tails for All Four Residue Classes $k \bmod 4$

We now construct a valid starter tuple $(A_0, A_1, t_1, t_2, d_0, d_1, j_1)$ for every integer $k \ge 7$, split into the four residue classes $k \bmod 4$. Throughout, every path in $K_{k, k}$ is written as an alternating sequence of rows $\mathsf{r}(r)$ and columns $\mathsf{c}(c)$, and the cross-difference of an edge $\{\mathsf{r}(r), \mathsf{c}(c)\}$ is $c - r$.

### 5.1. Class 3: $k = 4q + 3$ ($q \ge 1$, zero finite base cases)

Set $m = 2q + 1$ (so $k = 2m + 1$). Take $A_0 = W_k$ (ending at $x_0 = m$), $A_1 = W_k^{\mathrm{rev}}$ (ending at $y_0 = 0$), $d_0 = m$, $d_1 = q$, $j_1 = q$, and $d_{\mathrm{miss}} = m + 1$. Note that $m + k + (m + 1) = 4m + 2 = 2k \equiv 0 = y_0 \pmod{2k}$.

- **Path $t_1$** (length $k$, starting at $\mathsf{c}(m)$, realizing all negative differences $\{-1, \dots, -2m\}$): alternate
  $$\mathrm{cols}_1 = (m, m - 1, \dots, q + 2,\ q, q - 1, \dots, 0,\ m + 1), \qquad \mathrm{rows}_1 = (m + 1, m + 2, \dots, 2m),$$
  i.e., $t_1[2i] = \mathsf{c}(\mathrm{cols}_1[i])$ ($0 \le i \le m$) and $t_1[2i + 1] = \mathsf{r}(m + 1 + i)$ ($0 \le i \le m - 1$).
  - For $0 \le i \le q - 2$: edges from $\mathsf{c}(m - i)$ to $\mathsf{r}(m + 1 + i)$ and then to $\mathsf{c}(m - 1 - i)$ have differences $-(2i + 1)$ and $-(2i + 2)$, covering $\{-1, \dots, -(2q - 2)\}$.
  - At $i = q - 1$: $\mathsf{c}(q + 2) \to \mathsf{r}(m + q) \to \mathsf{c}(q)$ gives differences $-(2q - 1)$ and $-(2q + 1)$ (skipping $-2q$).
  - For $q \le i \le m - 1$: $\mathsf{c}(m - 1 - i) \to \mathsf{r}(m + 1 + i)$ gives $-(2i + 2)$ (covering $\{-2q - 2, -2q - 4, \dots, -2m\}$), and for $q \le i \le m - 2$, $\mathsf{r}(m + 1 + i) \to \mathsf{c}(m - 2 - i)$ gives $-(2i + 3)$ (covering $\{-2q - 3, \dots, -(2m - 1)\}$).
  - Final edge: $\mathsf{r}(2m) \to \mathsf{c}(m + 1)$ has difference $(m + 1) - 2m = -(m - 1) = -2q$, supplying the exact skipped difference.
  - Chord $1$: $t_1[2q] = \mathsf{c}(\mathrm{cols}_1[q]) = \mathsf{c}(q)$, matching $A_1[k - 1 - 2q] = q$.

- **Path $t_2$** (length $k$, starting at $\mathsf{r}(m)$, realizing $\{0, 1, \dots, 2m\} \setminus \{m + 1\}$):
  1. *First zigzag ($0 \le i \le q - 1$):* $\mathsf{r}(m - i) \to \mathsf{c}(m + 2 + i) \to \mathsf{r}(m - 1 - i)$, using rows $\{q + 1, \dots, m\}$, columns $\{m + 2, \dots, m + q + 1\}$, and differences $2i + 2, 2i + 3$, i.e. $\{2, 3, \dots, 2q + 1 = m\}$, ending at $\mathsf{r}(q + 1)$.
  2. *Middle gadget:* $\mathsf{r}(q + 1) \to \mathsf{c}(q + 1) \to \mathsf{r}(q)$, giving differences $0$ and $+1$.
  3. *Second zigzag ($0 \le i \le q - 1$):* $\mathsf{r}(q - i) \to \mathsf{c}(m + q + 2 + i) \to \mathsf{r}(q - 1 - i)$, using rows $\{0, \dots, q - 1\}$, columns $\{m + q + 2, \dots, 2m\}$, and differences $m + 2 + 2i, m + 3 + 2i$, i.e. $\{m + 2, m + 3, \dots, 2m\}$.

Rows and columns of $t_1$ and $t_2$ visibly partition $\{0, \dots, 2m\}$, so Conditions 1–5 of Definition 3.1 hold for all $q \ge 1$.

### 5.2. Class 1: $k = 4q + 1$ ($q \ge 2$, one finite base $q = 3$)

Set $m = 2q$ (so $k = 2m + 1$). Take $A_0 = W_k$ (ending at $x_0 = m$), $A_1 = A_1^{(k)}$ from Lemma 4.1 (ending at $y_0 = 1$ with $A_1[k - 1 - 2(q - 1)] = q$), $d_0 = m$, $d_1 = q$, $j_1 = q - 1$, and $d_{\mathrm{miss}} = m + 2$. Note $m + k + (m + 2) = 4m + 3 = 2k + 1 \equiv 1 = y_0 \pmod{2k}$.

- **Path $t_1$** (all $q \ge 2$): alternate
  $$\mathrm{cols}_1 = (m, m - 1, \dots, q + 2,\ q, q - 1, \dots, 0,\ m + 2), \qquad \mathrm{rows}_1 = (m + 1, m + 2, \dots, 2m).$$
  By the exact same arithmetic as Class 3, skipping $q + 1$ at step $i = q - 2$ omits difference $-(2q - 2) = -(m - 2)$, and the final edge $\mathsf{r}(2m) \to \mathsf{c}(m + 2)$ has difference $(m + 2) - 2m = -(m - 2)$, so $t_1$ realizes all negative differences $\{-1, \dots, -2m\}$. Moreover $t_1[2(q - 1)] = \mathsf{c}(\mathrm{cols}_1[q - 1]) = \mathsf{c}(q) = \mathsf{c}(A_1[k - 1 - 2(q - 1)])$.

- **Path $t_2$** (rows $\{0, \dots, m\}$, columns $\{q + 1, m + 1\} \cup \{m + 3, \dots, 2m\}$, differences $\{0, \dots, 2m\} \setminus \{m + 2\}$):
  - For $q = 3$ ($k = 13, m = 6$), take the explicit path
    $$t_2 = (\mathsf{r}(6), \mathsf{c}(10), \mathsf{r}(5), \mathsf{c}(7), \mathsf{r}(4), \mathsf{c}(4), \mathsf{r}(3), \mathsf{c}(9), \mathsf{r}(2), \mathsf{c}(11), \mathsf{r}(1), \mathsf{c}(12), \mathsf{r}(0)),$$
    whose differences are $(4, 5, 2, 3, 0, 1, 6, 7, 9, 10, 11, 12) = \{0, \dots, 12\} \setminus \{8\}$.
  - For all $q \ge 2$ with $q \ne 3$, build $t_2$ in four segments:
    1. *Prefix:* $\mathsf{r}(m) \to \mathsf{c}(m + 1) \to \mathsf{r}(m - 2) \to \mathsf{c}(m + 3) \to \mathsf{r}(m - 1)$, using rows $\{m - 2, m - 1, m\}$, columns $\{m + 1, m + 3\}$, and differences $\{1, 3, 4, 5\}$. Set $(r_{\mathrm{cur}}, c_{\mathrm{cur}}, \mathrm{rem}) = (m - 1, m + 4, q - 2)$.
    2. *Optional $6$-step block (when $q \ge 5$ is odd, so $\mathrm{rem} \ge 3$ is odd):* append
       $$\mathsf{c}(c_{\mathrm{cur}} + 1) \to \mathsf{r}(r_{\mathrm{cur}} - 2) \to \mathsf{c}(c_{\mathrm{cur}}) \to \mathsf{r}(r_{\mathrm{cur}} - 4) \to \mathsf{c}(c_{\mathrm{cur}} + 2) \to \mathsf{r}(r_{\mathrm{cur}} - 3),$$
       using rows $\{m - 5, m - 4, m - 3\}$, columns $\{m + 4, m + 5, m + 6\}$, and differences $(6, 8, 7, 9, 11, 10) = \{6, \dots, 11\}$, and update $(r_{\mathrm{cur}}, c_{\mathrm{cur}}, \mathrm{rem}) \leftarrow (m - 4, m + 7, q - 5)$.
    3. *Repeating $4$-step block (while $\mathrm{rem} > 0$, always even):* maintain the invariants that the rows used so far are precisely $\{r_{\mathrm{cur}} - 1, r_{\mathrm{cur}}, \dots, m\}$, the columns used so far are $\{m + 1\} \cup \{m + 3, \dots, c_{\mathrm{cur}} - 1\}$, and $d := (c_{\mathrm{cur}} + 1) - r_{\mathrm{cur}}$ is the next needed difference (initially $6$ after Segment 1, where rows $\{m - 2, m - 1, m\}$ are used and $r_{\mathrm{cur}} = m - 1$; or $12$ after Segment 2, where rows $\{m - 5, \dots, m\}$ are used and $r_{\mathrm{cur}} = m - 4$). Append
       $$\mathsf{c}(c_{\mathrm{cur}} + 1) \to \mathsf{r}(r_{\mathrm{cur}} - 3) \to \mathsf{c}(c_{\mathrm{cur}}) \to \mathsf{r}(r_{\mathrm{cur}} - 2),$$
       using rows $\{r_{\mathrm{cur}} - 3, r_{\mathrm{cur}} - 2\}$, columns $\{c_{\mathrm{cur}}, c_{\mathrm{cur}} + 1\}$, and differences $(d, d + 3, d + 2, d + 1)$, and update $(r_{\mathrm{cur}}, c_{\mathrm{cur}}, \mathrm{rem}) \leftarrow (r_{\mathrm{cur}} - 2, c_{\mathrm{cur}} + 2, \mathrm{rem} - 2)$, which preserves both invariants and advances $d$ by $+4$. When $\mathrm{rem} = 0$, we have reached $(r_{\mathrm{cur}}, c_{\mathrm{cur}}) = (q + 1, m + q + 2)$, used rows $\{q, q + 1, \dots, m\}$ and columns $\{m + 1\} \cup \{m + 3, \dots, m + q + 1\}$, and realized all differences $\{1\} \cup \{3, 4, \dots, m + 1\}$.
    4. *Gadget and tail:* append $\mathsf{r}(q + 1) \to \mathsf{c}(q + 1) \to \mathsf{r}(q - 1)$ (differences $0$ and $+2$, visiting column $q + 1$ and row $q - 1$). Then for $0 \le i \le q - 2$, append $\mathsf{c}(m + q + 2 + i) \to \mathsf{r}(q - 2 - i)$, visiting rows $\{0, \dots, q - 2\}$ and columns $\{m + q + 2, \dots, 2m\}$ with differences $m + 3 + 2i, m + 4 + 2i$, covering $\{m + 3, \dots, 2m\}$.

Thus Conditions 1–5 hold for all $q \ge 2$.

### 5.3. Class 2: $k = 4q + 2$ ($q \ge 2$, two finite bases $q \in \{2, 4\}$)

Set $m = 2q + 1$ (so $k = 2m$). Take $A_0 = W_k$ (ending at $x_0 = m$), $A_1 = W_k^{\mathrm{rev}}$ (ending at $y_0 = 0$), $d_0 = m$, $d_1 = q$, $j_1 = q$, and $d_{\mathrm{miss}} = m$. Note $m + k + m = 4m = 2k \equiv 0 = y_0 \pmod{2k}$.

- **Finite case $q = 2$ ($k = 10, m = 5$):** Take $t_1$ alternating $\mathrm{cols}_1 = (5, 3, 2, 1, 0)$ and $\mathrm{rows}_1 = (6, 7, 8, 9, 2)$ (differences $(-1, -3, -4, -5, -6, -7, -8, -9, -2)$, with $t_1[4] = \mathsf{c}(2) = \mathsf{c}(A_1[5])$) and
  $$t_2 = (\mathsf{r}(5), \mathsf{c}(6), \mathsf{r}(4), \mathsf{c}(4), \mathsf{r}(1), \mathsf{c}(8), \mathsf{r}(0), \mathsf{c}(9), \mathsf{r}(3), \mathsf{c}(7)),$$
  with differences $(1, 2, 0, 3, 7, 8, 9, 6, 4) = \{0, \dots, 9\} \setminus \{5\}$.

- **All $q \ge 3$ — Path $t_1$:** Alternate
  $$\mathrm{cols}_1 = (m, m - 1, \dots, q + 2,\ q, q - 1, \dots, 0), \qquad \mathrm{rows}_1 = (m + 1, m + 2, \dots, 2m - 1,\ m - 1).$$
  Skipping $q + 1$ omits $-2q = -(m - 1)$, and the final edge $\mathsf{c}(0) \to \mathsf{r}(m - 1)$ supplies $0 - (m - 1) = -(m - 1)$, realizing $\{-1, \dots, -(2m - 1)\}$. Moreover $t_1[2q] = \mathsf{c}(q) = \mathsf{c}(A_1[k - 1 - 2q])$.

- **All $q \ge 3$ — Path $t_2$** (rows $\{0, \dots, m\} \setminus \{m - 1\}$, columns $\{q + 1, m + 1, \dots, 2m - 1\}$, differences $\{0, \dots, 2m - 1\} \setminus \{m\}$):
  - For $q = 4$ ($k = 18, m = 9$), take
    $$t_2 = (\mathsf{r}(9), \mathsf{c}(11), \mathsf{r}(7), \mathsf{c}(10), \mathsf{r}(5), \mathsf{c}(5), \mathsf{r}(4), \mathsf{c}(12), \mathsf{r}(6), \mathsf{c}(13), \mathsf{r}(3), \mathsf{c}(14), \mathsf{r}(2), \mathsf{c}(15), \mathsf{r}(1), \mathsf{c}(16), \mathsf{r}(0), \mathsf{c}(17)),$$
    with differences $(2, 4, 3, 5, 0, 1, 8, 6, 7, 10, 11, 12, 13, 14, 15, 16, 17) = \{0, \dots, 17\} \setminus \{9\}$.
  - For $q = 3$ and all $q \ge 5$, first construct a shifted subpath $S$ on rows $\{0\} \cup \{2, \dots, q - 1\} \cup \{q + 1\}$ and columns $\{q + 2, \dots, 2q\}$ from $\mathsf{r}(q + 1)$ to $\mathsf{r}(0)$ realizing $\{2, 3, \dots, 2q - 1\}$:
    1. *Prefix:* $\mathsf{r}(q + 1) \to \mathsf{c}(q + 3) \to \mathsf{r}(q - 1) \to \mathsf{c}(q + 2) \to \mathsf{r}(q - 3)$, using rows $\{q + 1, q - 1, q - 3\}$, columns $\{q + 2, q + 3\}$, and differences $(2, 4, 3, 5)$. Set $(r_{\mathrm{cur}}, c_{\mathrm{cur}}) = (q - 3, q + 4)$ (note row $r_{\mathrm{cur}} + 1 = q - 2$ is still unused when $q \ge 5$; for $q = 3$, $r_{\mathrm{cur}} = 0$ and the subpath $S$ is complete).
    2. *Optional $6$-step block (when $q \ge 6$ is even, so $r_{\mathrm{cur}} \ge 3$ is odd):* append
       $$\mathsf{c}(c_{\mathrm{cur}}) \to \mathsf{r}(r_{\mathrm{cur}} + 1) \to \mathsf{c}(c_{\mathrm{cur}} + 2) \to \mathsf{r}(r_{\mathrm{cur}} - 1) \to \mathsf{c}(c_{\mathrm{cur}} + 1) \to \mathsf{r}(r_{\mathrm{cur}} - 3),$$
       using rows $\{r_{\mathrm{cur}} + 1, r_{\mathrm{cur}} - 1, r_{\mathrm{cur}} - 3\}$, columns $\{c_{\mathrm{cur}}, c_{\mathrm{cur}} + 1, c_{\mathrm{cur}} + 2\}$, and differences $(7, 6, 8, 10, 9, 11)$, and update $(r_{\mathrm{cur}}, c_{\mathrm{cur}}) \leftarrow (r_{\mathrm{cur}} - 3, c_{\mathrm{cur}} + 3)$ (leaving $r_{\mathrm{cur}}' + 1 = r_{\mathrm{cur}} - 2$ unused).
    3. *Repeating $4$-step block (while $r_{\mathrm{cur}} > 0$, always even):* maintaining the invariant that $r_{\mathrm{cur}} + 1$ is unused and $d := c_{\mathrm{cur}} - (r_{\mathrm{cur}} + 1)$ is the next needed difference (initially $6$ for odd $q \ge 5$ or $12$ for even $q \ge 8$), append
       $$\mathsf{c}(c_{\mathrm{cur}} + 1) \to \mathsf{r}(r_{\mathrm{cur}} + 1) \to \mathsf{c}(c_{\mathrm{cur}}) \to \mathsf{r}(r_{\mathrm{cur}} - 2),$$
       using rows $\{r_{\mathrm{cur}} + 1, r_{\mathrm{cur}} - 2\}$, columns $\{c_{\mathrm{cur}}, c_{\mathrm{cur}} + 1\}$, and differences $(d + 2, d + 1, d, d + 3)$, and update $(r_{\mathrm{cur}}, c_{\mathrm{cur}}) \leftarrow (r_{\mathrm{cur}} - 2, c_{\mathrm{cur}} + 2)$ (advancing $d$ by $+4$ and leaving $r_{\mathrm{cur}}' + 1 = r_{\mathrm{cur}} - 1$ unused). When $r_{\mathrm{cur}} = 0$, every row of $\{0\} \cup \{2, \dots, q - 1\} \cup \{q + 1\}$ and every column of $\{q + 2, \dots, 2q\}$ has been visited once, and $\{2, \dots, 2q - 1\}$ is covered.
    4. *Gadget and unshifting:* append $\mathsf{c}(1) \to \mathsf{r}(1) \to \mathsf{c}(2q + 1)$ to $S$ (adding differences $1, 0, 2q$), and shift every row and column index by $+q$. This visits rows $\{q, \dots, m\} \setminus \{m - 1\}$ and columns $\{q + 1, m + 1, \dots, m + q\}$, ending at $\mathsf{c}(m + q)$ and realizing $\{0, \dots, 2q = m - 1\}$.
    5. *Standard tail ($0 \le i \le q - 1$):* from $\mathsf{c}(m + q)$, append $\mathsf{r}(q - 1 - i) \to \mathsf{c}(m + q + 1 + i)$, visiting rows $\{0, \dots, q - 1\}$ and columns $\{m + q + 1, \dots, 2m - 1\}$ with differences $m + 1 + 2i, m + 2 + 2i$, i.e. $\{m + 1, \dots, 2m - 1\}$.

### 5.4. Class 0: $k = 4q$ ($q \ge 2$, finite bases $q \in \{2, 3, 4, 5, 6, 7, 9\}$)

Set $m = 2q$ (so $k = 2m$).

- **Finite case $q = 3$ ($k = 12, m = 6$):** Take $A_0 = \overline{W}_{12}$ (ending at $x_0 = 5$), $A_1 = \overline{W}_{12}^{\mathrm{rev}}$ (ending at $y_0 = 11$), $d_0 = 5$, $d_1 = 7$, $j_1 = 4$, $d_{\mathrm{miss}} = -6$ (note $5 + 12 - 6 = 11 = y_0$),
  $$t_1 = (\mathsf{c}(5), \mathsf{r}(6), \mathsf{c}(4), \mathsf{r}(8), \mathsf{c}(0), \mathsf{r}(11), \mathsf{c}(1), \mathsf{r}(10), \mathsf{c}(7), \mathsf{r}(7), \mathsf{c}(2), \mathsf{r}(9)),$$
  $$t_2 = (\mathsf{r}(5), \mathsf{c}(6), \mathsf{r}(4), \mathsf{c}(8), \mathsf{r}(3), \mathsf{c}(9), \mathsf{r}(2), \mathsf{c}(10), \mathsf{r}(1), \mathsf{c}(11), \mathsf{r}(0), \mathsf{c}(3)).$$
  Here $t_1$ realizes $(-1, -2, -4, -8, -11, -10, -9, -3, 0, -5, -7) = \{0, -1, \dots, -11\} \setminus \{-6\}$, $t_2$ realizes $(1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 3) = \{1, \dots, 11\}$, and $t_1[8] = \mathsf{c}(7) = \mathsf{c}(A_1[3])$.

- **All $q \ge 2$ with $q \ne 3$:** Take $A_0 = W_k$ (ending at $x_0 = m$), $A_1 = A_1^{(k)}$ from Lemma 4.1 (ending at $y_0 = 1$ with $A_1[k - 1 - 2(q - 1)] = q$), $d_0 = m$, $d_1 = q$, $j_1 = q - 1$, and $d_{\mathrm{miss}} = m + 1$. Note $m + k + (m + 1) = 4m + 1 = 2k + 1 \equiv 1 = y_0 \pmod{2k}$.

  - **Path $t_1$:** Alternate
    $$\mathrm{cols}_1 = (m, m - 1, \dots, q + 2,\ q, q - 1, \dots, 0), \qquad \mathrm{rows}_1 = (m + 1, m + 2, \dots, 2m - 1,\ m - 2).$$
    Skipping $q + 1$ omits $-(2q - 2) = -(m - 2)$, supplied by the final edge $\mathsf{c}(0) \to \mathsf{r}(m - 2)$, realizing $\{-1, \dots, -(2m - 1)\}$, and $t_1[2(q - 1)] = \mathsf{c}(q) = \mathsf{c}(A_1[k - 1 - 2(q - 1)])$.

  - **Path $t_2$:** We need rows $\{0, \dots, m\} \setminus \{m - 2\}$, columns $\{q + 1, m + 1, \dots, 2m - 1\}$, starting at $\mathsf{r}(m)$ and realizing $\{0, \dots, 2m - 1\} \setminus \{m + 1\}$. First build a shifted first half $F_q$ on rows $\{0, \dots, q - 2, q, q + 1\}$ and columns $\{2, q + 2, \dots, 2q + 1\}$ from $\mathsf{r}(q + 1)$ to $\mathsf{c}(2q + 1)$ realizing $\{0, 1, \dots, 2q\}$:
    - For $q \in \{2, 4, 5, 6, 7, 9\}$, take the explicit sequences $F_q$:
      - $q = 2$: $(\mathsf{r}(3), \mathsf{c}(4), \mathsf{r}(0), \mathsf{c}(2), \mathsf{r}(2), \mathsf{c}(5))$.
      - $q = 4$: $(\mathsf{r}(5), \mathsf{c}(6), \mathsf{r}(2), \mathsf{c}(2), \mathsf{r}(0), \mathsf{c}(8), \mathsf{r}(1), \mathsf{c}(7), \mathsf{r}(4), \mathsf{c}(9))$.
      - $q = 5$: $(\mathsf{r}(6), \mathsf{c}(7), \mathsf{r}(3), \mathsf{c}(9), \mathsf{r}(2), \mathsf{c}(2), \mathsf{r}(0), \mathsf{c}(8), \mathsf{r}(5), \mathsf{c}(10), \mathsf{r}(1), \mathsf{c}(11))$.
      - $q = 6$: $(\mathsf{r}(7), \mathsf{c}(8), \mathsf{r}(4), \mathsf{c}(9), \mathsf{r}(6), \mathsf{c}(12), \mathsf{r}(3), \mathsf{c}(10), \mathsf{r}(2), \mathsf{c}(2), \mathsf{r}(0), \mathsf{c}(11), \mathsf{r}(1), \mathsf{c}(13))$.
      - $q = 7$: $(\mathsf{r}(8), \mathsf{c}(9), \mathsf{r}(5), \mathsf{c}(10), \mathsf{r}(7), \mathsf{c}(13), \mathsf{r}(3), \mathsf{c}(12), \mathsf{r}(4), \mathsf{c}(11), \mathsf{r}(0), \mathsf{c}(2), \mathsf{r}(2), \mathsf{c}(14), \mathsf{r}(1), \mathsf{c}(15))$.
      - $q = 9$: $(\mathsf{r}(10), \mathsf{c}(11), \mathsf{r}(5), \mathsf{c}(13), \mathsf{r}(9), \mathsf{c}(12), \mathsf{r}(7), \mathsf{c}(14), \mathsf{r}(2), \mathsf{c}(2), \mathsf{r}(0), \mathsf{c}(16), \mathsf{r}(6), \mathsf{c}(15), \mathsf{r}(4), \mathsf{c}(17), \mathsf{r}(3), \mathsf{c}(18), \mathsf{r}(1), \mathsf{c}(19))$.
    - For $q = 8$ and all $q \ge 10$, build $F_q$ in five segments:
      1. *Prefix:* $\mathsf{r}(q + 1) \to \mathsf{c}(q + 2) \to \mathsf{r}(q - 2) \to \mathsf{c}(q + 3) \to \mathsf{r}(q)$, using rows $\{q + 1, q, q - 2\}$, columns $\{q + 2, q + 3\}$, and differences $(1, 4, 5, 3)$.
      2. *Block 1:* $\mathsf{r}(q) \to \mathsf{c}(q + 6) \to \mathsf{r}(q - 3) \to \mathsf{c}(q + 4) \to \mathsf{r}(q - 4)$, using rows $\{q - 3, q - 4\}$, columns $\{q + 4, q + 6\}$, and differences $(6, 9, 7, 8)$. Set state $(r_{\mathrm{cur}}, c_{\mathrm{skip}}, c_{\mathrm{next}}) = (q - 4, q + 5, q + 7)$, satisfying the invariants $c_{\mathrm{next}} - c_{\mathrm{skip}} = 2$, $r_{\mathrm{cur}} + c_{\mathrm{skip}} = 2q + 1$, and next needed difference $d := c_{\mathrm{skip}} - r_{\mathrm{cur}} + 1 = 10$.
      3. *Repeating Block 2:* while $r_{\mathrm{cur}} > 4$ (when $q$ is even) or $r_{\mathrm{cur}} > 7$ (when $q$ is odd), append
         $$\mathsf{c}(c_{\mathrm{next}} + 1) \to \mathsf{r}(r_{\mathrm{cur}} - 1) \to \mathsf{c}(c_{\mathrm{skip}}) \to \mathsf{r}(r_{\mathrm{cur}} - 2),$$
         using rows $\{r_{\mathrm{cur}} - 1, r_{\mathrm{cur}} - 2\}$, columns $\{c_{\mathrm{skip}}, c_{\mathrm{next}} + 1\}$, and differences $(d + 2, d + 3, d, d + 1)$, and update $(r_{\mathrm{cur}}, c_{\mathrm{skip}}, c_{\mathrm{next}}) \leftarrow (r_{\mathrm{cur}} - 2, c_{\mathrm{next}}, c_{\mathrm{next}} + 2)$. This preserves $c_{\mathrm{next}} - c_{\mathrm{skip}} = 2$ and $r_{\mathrm{cur}} + c_{\mathrm{skip}} = 2q + 1$ and advances $d$ by $+4$.
      4. *Closing block to $\mathsf{r}(0)$:*
         - If $q \ge 8$ is even, we stop at $(r_{\mathrm{cur}}, c_{\mathrm{skip}}, c_{\mathrm{next}}) = (4, 2q - 3, 2q - 1)$ with $d = 2q - 6$; append $\mathsf{c}(2q - 1) \to \mathsf{r}(3) \to \mathsf{c}(2q - 3) \to \mathsf{r}(0)$, using rows $\{0, 3\}$ and columns $\{2q - 3, 2q - 1\}$ with differences $(2q - 5, 2q - 4, 2q - 6, 2q - 3) = \{d, \dots, 2q - 3\}$.
         - If $q \ge 11$ is odd, we stop at $(r_{\mathrm{cur}}, c_{\mathrm{skip}}, c_{\mathrm{next}}) = (7, 2q - 6, 2q - 4)$ with $d = 2q - 12$; append
           $$\mathsf{c}(2q - 4) \to \mathsf{r}(6) \to \mathsf{c}(2q - 6) \to \mathsf{r}(3) \to \mathsf{c}(2q - 1) \to \mathsf{r}(4) \to \mathsf{c}(2q - 2) \to \mathsf{r}(5) \to \mathsf{c}(2q - 3) \to \mathsf{r}(0),$$
           using rows $\{0, 3, 4, 5, 6\}$ and columns $\{2q - 6, 2q - 4, 2q - 3, 2q - 2, 2q - 1\}$ with differences $(2q - 11, 2q - 10, 2q - 12, 2q - 9, 2q - 4, 2q - 5, 2q - 6, 2q - 7, 2q - 8, 2q - 3) = \{2q - 12, \dots, 2q - 3\}$.
      5. *Suffix:* from $\mathsf{r}(0)$, append $\mathsf{c}(2) \to \mathsf{r}(2) \to \mathsf{c}(2q) \to \mathsf{r}(1) \to \mathsf{c}(2q + 1)$, using rows $\{1, 2\}$, columns $\{2, 2q, 2q + 1\}$, and differences $(2, 0, 2q - 2, 2q - 1, 2q)$, completing $\{0, \dots, 2q\}$.

    Finally, shift every row and column index of $F_q$ by $+(q - 1)$ (so it starts at $\mathsf{r}(m)$, ends at $\mathsf{c}(m + q)$, visits rows $\{q - 1, \dots, m\} \setminus \{m - 2\}$ and columns $\{q + 1, m + 1, \dots, m + q\}$, and realizes $\{0, \dots, m\}$), and append the *standard tail* ($0 \le i \le q - 2$):
    $$\mathsf{r}(q - 2 - i) \to \mathsf{c}(m + q + 1 + i),$$
    which visits rows $\{0, \dots, q - 2\}$ and columns $\{m + q + 1, \dots, 2m - 1\}$ with differences $m + 2 + 2i, m + 3 + 2i$, covering $\{m + 2, \dots, 2m - 1\}$.

Combining Sections 5.1–5.4 with Proposition 3.2 establishes $R_\ell(C_{\le \ell + 1}) \ge 2\ell + 3$ for every even $\ell \ge 14$. Together with Theorem 2.2, this completes the proof of Theorem 1.1. $\square$

---

## 6. Computational Verification

The standalone exact-arithmetic Python script `src/verify_girth_ramsey.py` (invoked by `./verify.sh` under both `python3 -I -B` and `python3 -I -B -O`, using only integers and `fractions.Fraction` with zero floating-point operations) independently verifies:
1. **Upper-bound multigraph cross-check:** exhaustive enumeration of all non-isomorphic connected multigraphs $H$ with $\delta(H) \ge 3$ and $e(H) - v(H) \in \{1, 2, 3\}$ ($3$, $15$, and $111$ graphs respectively), checking both primal edge-length and dual cycle-packing exact rational certificates confirming $\min e(G)/g = \frac{3}{2}, 2, \frac{9}{4}$ and verifying that $K_{3,3}$ is the unique graph at $e - v = 3$ with ratio strictly below $\frac{5}{2}$.
2. **Threshold witness at $\ell = 6$:** explicit construction and exact BFS girth check ($v = 15, e = 18, g = 8$) of the balanced subdivision of $K_{3,3}$.
3. **Lower-bound construction:**
   - full materialization of $K_{2\ell + 2}$, complete edge-partition verification, and exact BFS girth verification ($g(G_s) = \ell + 2$) across *all* $\ell$ color classes for every even $\ell \in \{14, 16, \dots, 36\}$ ($k = 7, \dots, 18$);
   - full materialization of $K_{2\ell + 2}$, complete edge-partition verification, and exact BFS girth verification across all three color isomorphism classes ($s \in \{0, 1, k\}$) for every even $\ell \in \{38, 40, \dots, 120\}$ ($k = 19, \dots, 60$), covering every finite base case (including $k = 36$) and multiple iterations of every repeating $4$-step block;
   - algebraic verification of Conditions 1–5 of Definition 3.1 for every even $\ell \in \{122, 124, \dots, 400\}$ ($k = 61, \dots, 200$).

---

## References

- **[Kur30]** Casimir Kuratowski, *Sur le problème des courbes gauches en Topologie*, Fundamenta Mathematicae **15** (1930), 271–283. DOI: `10.4064/fm-15-1-271-283`.
- **[Rad26]** Stanisław P. Radziszowski, *Small Ramsey Numbers*, Electronic Journal of Combinatorics, Dynamic Survey **DS1**, Revision #18 (April 24, 2026), §6.3.2(r).
- **[ZhuSWZ20]** Weiguo Zhu, Yongqi Sun, Yali Wu, and Hanshuo Zhang, *Exact Values of Multicolor Ramsey Numbers $R_l(C_{\le l+1})$*, Graphs and Combinatorics **36**(3) (2020), 839–852. DOI: `10.1007/s00373-020-02157-w`.
