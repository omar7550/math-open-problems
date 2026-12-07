# On Sidorenko's Triangle–Graph Ramsey Conjecture: Join Closure, Complete Multipartite Graphs, Andrásfai Hosts, and Dense Regimes

**Author:** Omar  
**Date:** December 2026

## Abstract

In 1991, Sidorenko conjectured that the triangle–graph Ramsey number satisfies
$$R(K_3, G) \le n(G) + e(G)$$
for every finite simple graph $G$, where $n(G) = |V(G)|$ and $e(G) = |E(G)|$. While Sidorenko (1993) and Goddard–Kleitman (1994) established the size-only bound $R(K_3, G) \le 2e(G) + 1$ for graphs without isolated vertices—settling all graphs with $e(G) \le n(G) - 1$—the conjecture $R(K_3, G) \le n(G) + e(G)$ has remained open in general for 35 years, with prior progress confined mainly to sparse $K_3$-good graphs ($e(G) \le (17n(G)+1)/15$), complete graphs, large hypercubes, and bounded-degree low-bandwidth graphs.

We prove four structural and extremal theorems advancing the conjecture:

1. **Independent-set join closure and complete multipartite graphs (Theorem 1).** If $G'$ satisfies $R(K_3, G') \le n(G') + e(G')$ with $m = n(G') \ge 1$ and $e' = e(G')$, then the cone $K_1 + G'$ always satisfies Sidorenko's conjecture, and for every $2 \le t \le m$ the join $\overline{K_t} + G'$ satisfies Sidorenko's conjecture whenever $e' \le m(m - t)/2$. By induction on the number of parts, every complete multipartite graph $K_{a_1, \dots, a_r}$ ($r \ge 1$, $a_1, \dots, a_r \ge 1$) satisfies $R(K_3, K_{a_1, \dots, a_r}) \le n + e$, as do all threshold graphs, complete split graphs, generalized books, wheels, fans, and iterated cones over any graph satisfying the conjecture.
2. **Universal embedding in Andrásfai-homomorphic hosts and high maximum degree (Theorem 2).** For every graph $G$ on $n \ge 3$ vertices with $e \ge n$ edges and every integer $d \ge 1$, if $H$ is a graph on $N = n + e$ vertices homomorphic to the $(3d-1)$-vertex Andrásfai graph $F_d$, then $G \subseteq \overline{H}$. Combined with Jin (1995) and Chen–Jin–Koh (1997), no triangle-free host $H$ with $\delta(H) > \frac{10}{29}(n + e)$ (and no $3$-chromatic triangle-free host with $\delta(H) > \frac{1}{3}(n + e)$) can avoid $G$ in $\overline{H}$. Consequently, every graph with $e \ge n$ and $\Delta(G) > (39e - 19n + 29)/58$ satisfies Sidorenko's conjecture unconditionally, and any minimum counterexample $G$ satisfies $\Delta(G) \le \lfloor \frac{10}{29}(n + e) \rfloor - 1$.
3. **Structural obstructions and a short self-contained proof for $n \le 6$ (Lemma 2.2 and Theorem 3).** Every critical triangle-free host $H$ on $n + e$ vertices for any graph $G \neq K_n$ ($n \ge 4$, $e \ge n$) satisfies $\alpha(H) \le n - 2$ and $\alpha(H) \le 2\Delta(H) - 2$. Together with Kéry's uniqueness of $C_{13}(1, 5)$ for $R(3, 5) = 14$, this yields a short, self-contained proof of Sidorenko's conjecture for all graphs of order $n \le 6$ reducing to five explicit embeddings into $\overline{C_{13}(1, 5)}$.
4. **Dense general graphs and dense bipartite graphs (Theorem 4).** Every graph $G$ on $n \ge 4$ vertices with $e(G) > \frac{(n-2)(n-3)^2}{(n-2)\ln(n-2) - (n-3)} - n$ (asymptotically $(1 + o(1)) n^2 / \ln n$) satisfies $R(K_3, G) \le n + e$, and every bipartite graph $G = (A, B, E)$ with $2 \le a \le b$ satisfies $R(K_3, G) \le a + b + e$ whenever $(a + b + e)\binom{e}{a} > (b - 1)\binom{a + b + e}{a}$, in particular whenever $e \ge 3ab / \ln a$.

All analytic inequalities, structural identities, constructive embeddings into Andrásfai complements, and the exhaustive enumeration of $(6, 7)$-graphs are independently checked by a zero-floating-point Python verification script.

---

## 1. Introduction

For finite simple graphs $F$ and $G$, the two-color Ramsey number $R(F, G)$ is the smallest positive integer $N$ such that every red–blue coloring of the edges of $K_N$ contains either a red copy of $F$ or a blue copy of $G$. Equivalently, $R(K_3, G) \le N$ if and only if every triangle-free graph $H$ on $N$ vertices contains $G$ as a subgraph of its complement $\overline{H}$. Throughout this paper we write $n = n(G) = |V(G)|$ and $e = e(G) = |E(G)|$, and we call a graph $G$ *Sidorenko-valid* if $R(K_3, G) \le n(G) + e(G)$.

Sidorenko [Sid91] conjectured that every graph $G$ is Sidorenko-valid:

> **Conjecture 1.1 (Sidorenko [Sid91]; Radziszowski [Rad26, §3.2(k)]).** For every finite simple graph $G$,
> $$R(K_3, G) \le n(G) + e(G).$$

For every $n$-vertex tree $T$, Chvátal's theorem [Chv77] gives $R(K_3, T) = 2n - 1 = n(T) + e(T)$, and for $G = K_3$, $R(K_3, K_3) = 6 = 3 + 3$; hence the conjectured bound is sharp across infinitely many trees as well as $K_3$. Sidorenko [Sid93] and Goddard–Kleitman [GK94] proved the companion size-only upper bound
$$R(K_3, G) \le 2e(G) + 1$$
for every graph $G$ without isolated vertices. Whenever $e(G) \le n(G) - 1$, this bound implies $R(K_3, G) \le \max(n(G), 2e(G) + 1) \le n(G) + e(G)$ (adding any isolated vertices afterwards), settling all graphs with fewer edges than vertices.

Other known classes satisfying Conjecture 1.1 include:
- connected graphs on $n \ge 4$ vertices with $e(G) \le (17n + 1)/15$ edges, which satisfy $R(K_3, G) = 2n - 1 \le n + e$ by Burr, Erdős, Faudree, Rousseau, and Schelp [BEFRS80];
- complete graphs $K_n$, since $R(K_3, K_n) \le \binom{n+1}{2} = n + \binom{n}{2}$ by Erdős–Szekeres [ES35];
- hypercubes $Q_k$ for sufficiently large $k$, where $R(K_3, Q_k) = 2^{k+1} - 1$ by Griffiths, Morris, Fiz Pontiveros, Saxton, and Skokan [GMFSS16];
- sufficiently large graphs of bounded maximum degree and sublinear bandwidth, which are $K_3$-good by Allen, Brightwell, and Skokan [ABS13];
- exact values of $R(K_3, G)$ have been computed for all connected graphs up to $9$ vertices [Bri98, BBH98] and for all graphs of order $10$ except $10$ cases (three of which were subsequently solved) [BGS12, Rad26, §3.2(l)–(m)], as well as for specific families such as books, wheels, and fans [Rad26, §3.2(d)].

To our knowledge, however, Conjecture 1.1 has not previously been established uniformly for all complete multipartite graphs $K_{a_1, \dots, a_r}$, for general independent-set joins $\overline{K_t} + G'$, for graphs of high maximum degree, for dense graphs above the Shearer threshold, or for dense bipartite graphs, nor has a structural theorem ruled out all Andrásfai-homomorphic hosts.

### Notation

For a graph $H$, $V(H)$ and $E(H)$ denote its vertex and edge sets, $N_H(v)$ the open neighborhood of $v$, $N_H[v] = N_H(v) \cup \{v\}$ the closed neighborhood, $d_H(v) = |N_H(v)|$, $\delta(H) = \min_v d_H(v)$, $\Delta(H) = \max_v d_H(v)$, $\alpha(H)$ the independence number, and $\overline{H}$ the complement. For a set $S \subseteq V(H)$, $N_H(S) = \bigcup_{v \in S} N_H(v)$. For disjoint graphs $G_1, G_2$, $G_1 \sqcup G_2$ denotes their disjoint union and $G_1 + G_2$ their join (all edges between $V(G_1)$ and $V(G_2)$ added). Throughout, $\ln$ denotes the natural logarithm.

---

## 2. Structural Reductions and Host Obstructions

We first record the basic reductions for minimum counterexamples and two host-graph obstructions valid for all graphs $G$ with $e(G) \ge n(G)$.

### Lemma 2.1 (Component, Leaf, and Minimum-Degree Reductions)

1. *(Disjoint union closure.)* If $G = G_1 \sqcup G_2$ and both $G_1, G_2$ are Sidorenko-valid, then $G$ is Sidorenko-valid.
2. *(Sparse graphs.)* Every graph $G$ with $e(G) \le n(G) - 1$ is Sidorenko-valid.
3. *(Minimum counterexample structure.)* If Conjecture 1.1 fails, let $G$ be a counterexample minimizing $n(G) + e(G)$. Then $G$ is connected, $e(G) \ge n(G)$, and $\delta(G) \ge 2$.
4. *(Host minimum degree via vertex deletion.)* Let $G$ be any graph on $n$ vertices with $e$ edges, let $x \in V(G)$, and let $H$ be a triangle-free graph on $N = n + e$ vertices with $G \not\subseteq \overline{H}$.
   - *(Conditional on $G - x$.)* If $G - x$ is Sidorenko-valid, then $\delta(H) \ge d_G(x) + 1$.
   - *(Unconditional.)* Without assuming $G - x$ is Sidorenko-valid,
     $$\delta(H) \ge \min\!\bigl(e,\; n - e + 2d_G(x) - 1\bigr).$$

**Proof.**

1. Let $H$ be triangle-free on $N = n_1 + n_2 + e_1 + e_2$ vertices, where $n_i = n(G_i)$ and $e_i = e(G_i)$. Since $N \ge n_2 + e_2 \ge R(K_3, G_2)$, $\overline{H}$ contains a copy of $G_2$ on some $n_2$-vertex set $U_2$. Deleting $U_2$ leaves $N - n_2 = n_1 + e_1 + e_2 \ge n_1 + e_1 \ge R(K_3, G_1)$ vertices, whose induced subgraph in $\overline{H}$ contains a copy of $G_1$ disjoint from $U_2$. Hence $G_1 \sqcup G_2 \subseteq \overline{H}$.
2. Let $G_0$ be obtained from $G$ by deleting its $k = n - n_0$ isolated vertices. If $e = 0$, then $R(K_3, \overline{K_n}) = n = n + e$. If $1 \le e \le n - 1$, then $G_0$ has no isolated vertices, so $R(K_3, G_0) \le 2e + 1$ by [Sid93, GK94]. Since $2e + 1 \le n + e$, any triangle-free $H$ on $n + e$ vertices has $G_0 \subseteq \overline{H}$ on some $n_0$ vertices, and the remaining $n + e - n_0 \ge k$ vertices embed the $k$ isolated vertices of $G$.
3. By (1) and (2), a counterexample $G$ minimizing $n + e$ must be connected and satisfy $e \ge n$ (hence $n \ge 3$). Suppose for contradiction that $G$ has a vertex $x$ of degree $1$ with unique neighbor $y$, and let $H$ be triangle-free on $N = n + e$ vertices with $G \not\subseteq \overline{H}$. Every neighborhood $N_H(v)$ is an independent set in $H$ (a clique in $\overline{H}$), so $\Delta(H) \le \alpha(H) \le n - 1$. By minimality of $G$, $G - x$ is Sidorenko-valid and $n(G - x) + e(G - x) = n + e - 2 < N$, so there is an embedding $\phi : V(G - x) \to V(H)$ of $G - x$ into $\overline{H}$. The number of unused vertices in $V(H)$ that are non-adjacent in $H$ to $\phi(y)$ is at least
   $$N - (n - 1) - d_H(\phi(y)) \ge (n + e) - (n - 1) - (n - 1) = e - n + 2 \ge 2,$$
   so $x$ can be mapped to any such vertex, extending $\phi$ to $G \subseteq \overline{H}$, a contradiction. Thus $\delta(G) \ge 2$.
4. Suppose $H$ has a vertex $v$ with $d_H(v) \le D$. Deleting $N_H[v]$ leaves $N - 1 - d_H(v) \ge n + e - 1 - D$ vertices in $H' := H - N_H[v]$, every one of which is adjacent in $\overline{H}$ to $v$. If $G - x$ embeds in $\overline{H'}$, then mapping $x \mapsto v$ embeds $G$ in $\overline{H}$.
   - If $G - x$ is Sidorenko-valid, $R(K_3, G - x) \le (n - 1) + (e - d_G(x))$. Choosing $D = d_G(x)$ gives $N - 1 - D = (n - 1) + (e - d_G(x))$, so $G - x \subseteq \overline{H'}$ and hence $G \subseteq \overline{H}$, contradiction. Thus $\delta(H) \ge d_G(x) + 1$.
   - Unconditionally, removing isolated vertices from $G - x$ and applying [Sid93, GK94] (as in (2)) yields $R(K_3, G - x) \le \max\!\bigl(n - 1,\; 2(e - d_G(x)) + 1\bigr)$. Choosing $D = \min(e,\; n - e + 2d_G(x) - 1) - 1$ gives
     $$N - 1 - D = (n + e) - \min(e,\; n - e + 2d_G(x) - 1) = \max\!\bigl(n,\; 2(e - d_G(x)) + 1\bigr) \ge R(K_3, G - x),$$
     contradicting $G \not\subseteq \overline{H}$. Hence $\delta(H) \ge \min(e,\; n - e + 2d_G(x) - 1)$. $\square$

---

### Lemma 2.2 (Universal $\alpha(H) \le n - 2$ Obstruction)

Let $G \neq K_n$ be a graph on $n \ge 4$ vertices with $e \ge n$ edges, and let $H$ be a triangle-free graph on $N = n + e$ vertices. If $\alpha(H) \ge n - 1$, then $G \subseteq \overline{H}$.

**Proof.** If $\alpha(H) \ge n$, then $G \subseteq K_n \subseteq \overline{H}$. Assume therefore that $\alpha(H) = n - 1$, and let $I \subseteq V(H)$ be an independent set of size $n - 1$. Set $B := V(H) \setminus I$, so $|B| = e + 1$. Let $x \in V(G)$ be a vertex of minimum degree $\delta := \delta(G)$; since $G \neq K_n$, we have $\delta \le n - 2$.

If some vertex $u \in B$ satisfies $|N_H(u) \cap I| \le n - 1 - \delta$, then $|I \setminus N_H(u)| \ge \delta$, so we may map $x \mapsto u$, map $N_G(x)$ injectively into $I \setminus N_H(u)$, and map $V(G) \setminus N_G[x]$ injectively into the remaining $n - 1 - \delta$ vertices of $I$. Because $I$ is a clique in $\overline{H}$ and $u$ is adjacent in $\overline{H}$ to $I \setminus N_H(u)$, this embeds $G$ into $\overline{H}$.

Suppose instead that $|N_H(u) \cap I| \ge n - \delta$ for every $u \in B$. We consider two cases.

- **Case 1: $\delta \le n/2$.** For any two distinct vertices $u_1, u_2 \in B$,
  $$|N_H(u_1) \cap I| + |N_H(u_2) \cap I| \ge 2(n - \delta) \ge n > n - 1 = |I|,$$
  so $u_1$ and $u_2$ have a common neighbor in $I$. Because $H$ is triangle-free, $u_1 u_2 \notin E(H)$. Thus $B$ is an independent set of size $e + 1 \ge n + 1 > n - 1 = \alpha(H)$, a contradiction.

- **Case 2: $(n + 1)/2 \le \delta \le n - 2$.** Note that this range is non-empty only for $n \ge 5$. Since every vertex of $G$ has degree at least $\delta$, we have $e \ge n\delta/2$. Every neighborhood in $H$ is an independent set, so $\Delta(H) \le \alpha(H) = n - 1$. Counting edges of $H$ between $I$ and $B$ gives
  $$\left(\frac{n\delta}{2} + 1\right)(n - \delta) \le (e + 1)(n - \delta) \le e_H(I, B) \le (n - 1)\Delta(H) \le (n - 1)^2.$$
  Consider $Q(\delta) := \left(\frac{n\delta}{2} + 1\right)(n - \delta) - (n - 1)^2$. Since $Q$ is a concave quadratic in $\delta$ (leading coefficient $-n/2 < 0$), its minimum on the interval $[(n + 1)/2,\, n - 2]$ is attained at an endpoint:
  - At $\delta = n - 2$:
    $$Q(n - 2) = \bigl(n(n - 2) + 2\bigr) - (n - 1)^2 = (n^2 - 2n + 2) - (n^2 - 2n + 1) = 1 > 0.$$
  - At $\delta = (n + 1)/2$:
    $$Q\!\left(\frac{n + 1}{2}\right) = \left(\frac{n(n + 1)}{4} + 1\right)\frac{n - 1}{2} - (n - 1)^2 = \frac{n - 1}{8}\bigl(n^2 - 7n + 12\bigr) = \frac{(n - 1)(n - 3)(n - 4)}{8} > 0$$
    for all $n \ge 5$.

  Hence $Q(\delta) > 0$ throughout $[(n + 1)/2,\, n - 2]$, contradicting $e_H(I, B) \le (n - 1)^2$. $\square$

---

### Lemma 2.3 (Decreasing-Degree Greedy Bound and $\alpha(H) \le 2\Delta(H) - 2$)

Let $G$ be a graph on $n$ vertices with $e$ edges, and let $H$ be a triangle-free graph on $N = n + e$ vertices with $G \not\subseteq \overline{H}$. Then:

1. $\alpha(H) \le 2\Delta(H) - 2$.
2. If $G$ is a minimum counterexample to Conjecture 1.1 (minimizing $n + e$), then for every independent set $C \subseteq V(H)$ of size $t \in \{1, \dots, n - 1\}$,
   $$|N_H(C)| \ge \max_{\substack{X \subseteq V(G) \\ |X| = t}} e_{\mathrm{inc}}(X) + 1 \ge \left\lceil e\!\left(1 - \frac{(n - t)(n - t - 1)}{n(n - 1)}\right)\right\rceil + 1,$$
   where $e_{\mathrm{inc}}(X)$ denotes the number of edges of $G$ incident to at least one vertex of $X$.

**Proof.**

1. Order $V(G)$ as $v_1, \dots, v_n$ with degrees $d_1 \ge d_2 \ge \dots \ge d_n$. Let $I \subseteq V(H)$ be an independent set of size $\alpha := \alpha(H) \le n - 1$, and embed $v_1, \dots, v_\alpha$ arbitrarily into $I$. Now extend this embedding greedily for $r = \alpha, \alpha + 1, \dots, n - 1$: at step $r$, we must map $v_{r+1}$ to an unused vertex of $V(H)$ that is non-adjacent in $H$ to every already-embedded neighbor of $v_{r+1}$. Since $v_{r+1}$ has at most $d_{r+1}$ neighbors in $\{v_1, \dots, v_r\}$ and each blocks at most $\Delta(H)$ vertices in $H$, greedy placement can fail only if at some $r \in \{\alpha, \dots, n - 1\}$,
   $$N - r \le d_{r+1} \Delta(H).$$
   Because $d_1 \ge \dots \ge d_{r+1}$, we have $(r + 1) d_{r+1} \le \sum_{i=1}^{r+1} d_i \le 2e$, so $d_{r+1} \le 2e/(r + 1)$. If $\alpha \ge 2\Delta(H) - 1$, then $r + 1 \ge \alpha + 1 \ge 2\Delta(H)$, giving
   $$d_{r+1} \Delta(H) \le \frac{2e}{r + 1} \Delta(H) \le e < n + e - r = N - r,$$
   a contradiction. Therefore $\alpha(H) \le 2\Delta(H) - 2$.
2. Let $C \subseteq V(H)$ be an independent set of size $t \in \{1, \dots, n - 1\}$, and let $X \subseteq V(G)$ have $|X| = t$. Deleting $C \cup N_H(C)$ leaves $H' := H - (C \cup N_H(C))$ on $N - t - |N_H(C)|$ vertices, every one of which is adjacent in $\overline{H}$ to all of $C$ (and $C$ is a clique in $\overline{H}$). By minimality of $G$, $G - X$ is Sidorenko-valid with $n(G - X) + e(G - X) = (n - t) + (e - e_{\mathrm{inc}}(X))$. If $|N_H(C)| \le e_{\mathrm{inc}}(X)$, then $|V(H')| \ge (n - t) + (e - e_{\mathrm{inc}}(X)) \ge R(K_3, G - X)$, so $G - X$ embeds into $\overline{H'}$ and $X$ embeds into $C$, giving $G \subseteq \overline{H}$, a contradiction. Thus $|N_H(C)| \ge e_{\mathrm{inc}}(X) + 1$ for every $t$-set $X \subseteq V(G)$. Averaging $e_{\mathrm{inc}}(X)$ over all $\binom{n}{t}$ subsets $X$ of size $t$: each edge of $G$ misses $X$ in $\binom{n-2}{t}$ choices of $X$, so the average of $e_{\mathrm{inc}}(X)$ is
   $$e\!\left(1 - \frac{\binom{n-2}{t}}{\binom{n}{t}}\right) = e\!\left(1 - \frac{(n - t)(n - t - 1)}{n(n - 1)}\right).$$
   Taking the ceiling yields the second inequality. $\square$

---

## 3. Independent-Set Join Closure and Complete Multipartite Graphs

### Theorem 1 (Independent-Set Join Closure)

Let $G'$ be a Sidorenko-valid graph on $m = n(G') \ge 1$ vertices with $e' = e(G')$ edges, and let $t \ge 1$ be an integer. Then $G := \overline{K_t} + G'$ is Sidorenko-valid in each of the following cases:

1. $t = 1$ (for every $m \ge 1$ and every $e' \ge 0$);
2. $2 \le t \le m$ and $e' \le \dfrac{m(m - t)}{2}$.

**Proof.** Note that $n := n(G) = t + m$ and $e := e(G) = tm + e'$. Set $N := n + e = t + m + tm + e'$ and $M := m + e' = n(G') + e(G') \ge R(K_3, G')$. Let $H$ be any triangle-free graph on $N$ vertices. If $\Delta(H) \ge n$, then any vertex $v$ of degree $\Delta(H)$ has an independent neighborhood $N_H(v)$ of size at least $n$, giving $G \subseteq K_n \subseteq \overline{H}$. Assume therefore that $\Delta(H) \le n - 1$, so every vertex $u \in V(H)$ has blue degree
$$d_{\overline{H}}(u) = N - 1 - d_H(u) \ge (n + e) - 1 - (n - 1) = e.$$

**Case 1 ($t = 1$).** Pick any vertex $v \in V(H)$. Its blue neighborhood $N_{\overline{H}}(v)$ has size at least $e = m + e' = M \ge R(K_3, G')$, so $\overline{H}[N_{\overline{H}}(v)]$ contains a copy of $G'$. Together with $v$, this gives $K_1 + G' \subseteq \overline{H}$.

**Case 2 ($2 \le t \le m$ and $e' \le m(m - t)/2$).** By double-counting pairs $(u, S)$ where $S \subseteq V(H)$ has size $t$ and $u \in \bigcap_{w \in S} N_{\overline{H}}(w)$,
$$\sum_{\substack{S \subseteq V(H) \\ |S| = t}} \left|\bigcap_{w \in S} N_{\overline{H}}(w)\right| = \sum_{u \in V(H)} \binom{d_{\overline{H}}(u)}{t} \ge N \binom{e}{t}.$$
If we show the strict Kővári–Sós–Turán inequality
$$N \binom{e}{t} > (M - 1) \binom{N}{t}, \tag{1}$$
then by averaging there exists a $t$-set $S \subseteq V(H)$ whose common blue neighborhood $T := \bigcap_{w \in S} N_{\overline{H}}(w)$ has size $|T| \ge M \ge R(K_3, G')$. Because no vertex is adjacent to itself in $\overline{H}$, $S$ and $T$ are disjoint, and $\overline{H}[T]$ contains a copy of $G'$ joined completely in $\overline{H}$ to $S$. Hence $\overline{K_t} + G' \subseteq \overline{H}$.

It remains to prove (1) for all integers $2 \le t \le m$ and $0 \le e' \le m(m - t)/2$. Notice that $e = tm + e' \ge 2m \ge t$ and $M = m + e' \ge m \ge 2$.

*Subcase 2a ($t = 2$).* Here $e = 2m + e' = M + m$ and $N = 2 + m + e = M + 2m + 2$. Multiplying both sides of (1) by $2/N$,
$$e(e - 1) - (M - 1)(N - 1) = (M + m)(M + m - 1) - (M - 1)(M + 2m + 1) = m^2 + m + 1 - M.$$
Since $M = m + e' \le m + m(m - 2)/2 = m^2/2$, we obtain
$$m^2 + m + 1 - M \ge \frac{m^2}{2} + m + 1 > 0,$$
proving (1) for $t = 2$.

*Subcase 2b ($t \ge 3$).* Treat $e'$ as a real variable $x \in [0, x_{\max}]$, where $x_{\max} := m(m - t)/2$, and write $e(x) = tm + x$, $N(x) = e(x) + m + t$, $M(x) = m + x$. Define
$$R(x) := \frac{N(x)}{M(x) - 1} \prod_{i=0}^{t-1} \frac{e(x) - i}{N(x) - i} > 0,$$
so that (1) is equivalent to $R(e') > 1$.

**Step A: $R(x)$ is strictly decreasing on $[0, x_{\max}]$.** Differentiating $\ln R(x)$ with respect to $x$, since $e'(x) = N'(x) = M'(x) = 1$, $N - M + 1 = t(m + 1) + 1$, and $N - e = m + t$, we obtain
$$\frac{d}{dx} \ln R(x) = \frac{1}{N} - \frac{1}{M - 1} + \sum_{i=0}^{t-1} \left(\frac{1}{e - i} - \frac{1}{N - i}\right) = -\frac{t(m + 1) + 1}{N(M - 1)} + \sum_{i=0}^{t-1} \frac{m + t}{(e - i)(N - i)}.$$
Each summand is maximized at $i = t - 1$, so
$$\frac{d}{dx} \ln R(x) \le -\frac{t(m + 1)}{N M} + \frac{t(m + t)}{(e - t + 1)(N - t + 1)} = -\frac{t\, P(x)}{N M (e - t + 1)(N - t + 1)},$$
where
$$P(x) := (m + 1)(e(x) - t + 1)(N(x) - t + 1) - (m + t) N(x) M(x).$$
As a polynomial in $x$, $P(x)$ is a strictly concave quadratic with leading coefficient $(m + 1) - (m + t) = -(t - 1) < 0$. Hence $P(x) > 0$ on $[0, x_{\max}]$ follows once we check both endpoints:
- At $x = 0$ ($e = tm$, $N = (t + 1)m + t$, $M = m$): using $(m + 1)(tm - t + 1) = (m + t)m + (t - 1)(m^2 - m - 1)$,
  $$P(0) = (t - 1)\bigl[(m^2 - m - 1)((t + 1)m + 1) - m(m + t)\bigr].$$
  For $m \ge t \ge 3$, we have
  $$(m^2 - m - 1)((t + 1)m + 1) - m(m + t) = (t + 1)m^3 - (t + 1)m^2 - (2t + 2)m - 1 = (t + 1)m(m - 2)(m + 1) - 1 > 0,$$
  since $(t + 1)m(m - 2)(m + 1) \ge 4 \cdot 3 \cdot 1 \cdot 4 = 48 > 1$. Thus $P(0) > 0$.
- At $x = x_{\max} = m(m - t)/2$: here $e = \frac{m(m + t)}{2}$, $N = \frac{(m + 2)(m + t)}{2}$, and $M = \frac{m(m - t + 2)}{2}$. Notice the exact identities $(m + 1)e - (m + t)M = (t - 1)e$ and $N + e = (m + 1)(m + t)$. Expanding $(e - t + 1)(N - t + 1) = eN - (t - 1)(N + e) + (t - 1)^2$ gives
  $$P(x_{\max}) = (t - 1)\bigl[eN - (m + 1)(N + e) + (m + 1)(t - 1)\bigr] > (t - 1)\bigl[eN - (m + 1)(N + e)\bigr].$$
  Since $m + t \ge 6$ for $m \ge t \ge 3$,
  $$eN - (m + 1)(N + e) = \frac{m + t}{4}\bigl[m(m + 2)(m + t) - 4(m + 1)^2\bigr] \ge \frac{m + t}{4}(2m^2 + 4m - 4) > 0.$$
  Thus $P(x_{\max}) > 0$.

Therefore $P(x) > 0$ on $[0, x_{\max}]$, so $\frac{d}{dx}\ln R(x) < 0$ and $R(e') \ge R(x_{\max})$.

**Step B: $R(x_{\max}) > 1$ for all $m \ge t \ge 3$.** At $x = x_{\max}$, we have $e = \frac{m(m + t)}{2}$, $N = \frac{(m + 2)(m + t)}{2}$, $M = \frac{m(m - t + 2)}{2}$, and $\frac{N}{e} = \frac{m + 2}{m}$. For $i \in [0, t - 1]$, the function $g(i) := \ln\frac{N - i}{e - i}$ satisfies $g''(i) = \frac{1}{(e - i)^2} - \frac{1}{(N - i)^2} > 0$, so $g$ is strictly convex. By the discrete trapezoidal inequality for convex functions,
$$\sum_{i=0}^{t-1} \ln\frac{N - i}{e - i} \le \frac{t}{2}\!\left(\ln\frac{N}{e} + \ln\frac{N - t + 1}{e - t + 1}\right) = t\ln\frac{m + 2}{m} + \frac{t}{2}\ln\!\left(1 + \frac{2(t - 1)}{(m + 2)(e - t + 1)}\right),$$
using $\frac{N - t + 1}{e - t + 1} / \frac{N}{e} = 1 + \frac{(N - e)(t - 1)}{N(e - t + 1)} = 1 + \frac{2(t - 1)}{(m + 2)(e - t + 1)}$. Since $\ln(1 + u) < u$ for $u > 0$ and $e - t + 1 > \frac{m(m + t - 2)}{2}$ (as $m(m + t) - 2(t - 1) - m(m + t - 2) = 2(m - t + 1) > 0$),
$$\sum_{i=0}^{t-1} \ln\frac{N - i}{e - i} < t\ln\frac{m + 2}{m} + \frac{2t(t - 1)}{m(m + 2)(m + t - 2)}. \tag{2}$$

On the other hand, using $\ln\frac{M}{M - 1} > \frac{1}{M} = \frac{2}{m(m - t + 2)}$,
$$\ln\frac{N}{M - 1} - t\ln\frac{m + 2}{m} > \ln\frac{m + t}{m - t + 2} - (t - 1)\ln\frac{m + 2}{m} + \frac{2}{m(m - t + 2)}.$$
Setting $y := m + 1 \ge t + 1$, we have $\frac{m + t}{m - t + 2} = \frac{y + (t - 1)}{y - (t - 1)}$ and $\frac{m + 2}{m} = \frac{y + 1}{y - 1}$. Expanding $\ln\frac{1 + z}{1 - z} = 2\sum_{j=0}^{\infty} \frac{z^{2j+1}}{2j + 1}$ (convergent for $|z| < 1$), the $j = 0$ terms cancel and every term $j \ge 1$ is strictly positive since $t - 1 \ge 2$:
$$\ln\frac{y + (t - 1)}{y - (t - 1)} - (t - 1)\ln\frac{y + 1}{y - 1} = 2\sum_{j=1}^{\infty} \frac{(t - 1)^{2j+1} - (t - 1)}{(2j + 1) y^{2j+1}} > \frac{2t(t - 1)(t - 2)}{3(m + 1)^3}. \tag{3}$$
Combining (2) and (3), $\ln R(x_{\max}) > 0$ follows once we show
$$\frac{2}{m(m - t + 2)} + \frac{2t(t - 1)(t - 2)}{3(m + 1)^3} > \frac{2t(t - 1)}{m(m + 2)(m + t - 2)}. \tag{4}$$
We verify (4) directly for all $m \ge t \ge 3$:
- For $t = 3$: already the first term on the left beats the right-hand side, since
  $$\frac{2}{m(m - 1)} - \frac{12}{m(m + 2)(m + 1)} = \frac{2(m^2 - 3m + 8)}{m(m - 1)(m + 1)(m + 2)} > 0.$$
- For $t = 4$: similarly,
  $$\frac{2}{m(m - 2)} - \frac{24}{m(m + 2)^2} = \frac{2\bigl((m - 4)^2 + 12\bigr)}{m(m - 2)(m + 2)^2} > 0.$$
- For $t = 5$: similarly,
  $$\frac{2}{m(m - 3)} - \frac{40}{m(m + 2)(m + 3)} = \frac{2\bigl(m^2 - 15m + 66\bigr)}{m(m - 3)(m + 2)(m + 3)} = \frac{2\bigl((m - \tfrac{15}{2})^2 + \tfrac{39}{4}\bigr)}{m(m - 3)(m + 2)(m + 3)} > 0.$$
- For $t \ge 6$: already the second term on the left beats the right-hand side! Indeed, dividing both by $2t(t - 1)$ and noting $t - 2 \ge 4$ and $m + t - 2 \ge m + 4$,
  $$\frac{t - 2}{3(m + 1)^3} - \frac{1}{m(m + 2)(m + t - 2)} \ge \frac{4}{3(m + 1)^3} - \frac{1}{m(m + 2)(m + 4)} = \frac{m^3 + 15m^2 + 23m - 3}{3(m + 1)^3 m(m + 2)(m + 4)} > 0$$
  for all $m \ge 6$.

Hence $\ln R(x_{\max}) > 0$, so $R(e') \ge R(x_{\max}) > 1$, proving (1) and Theorem 1. $\square$

---

### Corollary 1.1 (All Complete Multipartite Graphs)

For every $r \ge 1$ and all positive integers $a_1, \dots, a_r \ge 1$, the complete multipartite graph $K_{a_1, \dots, a_r}$ satisfies Sidorenko's conjecture:
$$R(K_3, K_{a_1, \dots, a_r}) \le \sum_{i=1}^r a_i + \sum_{1 \le i < j \le r} a_i a_j.$$

**Proof.** We induct on $r$. For $r = 1$, $K_{a_1} = \overline{K_{a_1}}$ has $e = 0$ and $R(K_3, \overline{K_{a_1}}) = a_1 = n + e$. Let $r \ge 2$ and reorder the parts so that $1 \le a_1 \le a_2 \le \dots \le a_r$. Set $t := a_1$ and $G' := K_{a_2, \dots, a_r}$, so that $K_{a_1, \dots, a_r} = \overline{K_t} + G'$ and $G'$ is Sidorenko-valid by the induction hypothesis. Let $m := \sum_{j=2}^r a_j$ and $e' := e(G')$. If $t = 1$, Theorem 1(1) applies immediately. If $t \ge 2$, then $m = \sum_{j=2}^r a_j \ge a_2 \ge a_1 = t$, and because $a_j \ge t$ for every $j \in \{2, \dots, r\}$,
$$2e' = m^2 - \sum_{j=2}^r a_j^2 \le m^2 - \sum_{j=2}^r t a_j = m^2 - t m = m(m - t).$$
Thus $e' \le m(m - t)/2$ and $2 \le t \le m$, so Theorem 1(2) yields $R(K_3, K_{a_1, \dots, a_r}) \le n + e$. $\square$

---

### Corollary 1.2 (Threshold Graphs, Complete Split Graphs, and Iterated Cones)

Every graph in the following families is Sidorenko-valid:
1. All threshold graphs (graphs built from $K_1$ by repeatedly adding an isolated vertex or a dominating vertex).
2. All complete split graphs $K_a + \overline{K_b}$ ($a, b \ge 1$) and all iterated cones $K_k + G'$ ($k \ge 1$) over any Sidorenko-valid graph $G'$ (which in particular unifies and recovers the Sidorenko bound for generalized books $K_k + \overline{K_b}$, wheels $K_1 + C_m$, generalized wheels $K_k + C_m$, and fans $K_1 + mK_2$, for which exact $R(K_3, \cdot)$ values were studied individually in [Rad26, §3.2(d)]).

**Proof.** Adding an isolated vertex preserves Sidorenko-validity by Lemma 2.1(1), and adding a dominating vertex ($G' \mapsto K_1 + G'$) preserves Sidorenko-validity by Theorem 1(1). Thus (1) follows by induction on order. In (2), $K_a + \overline{K_b}$ is a complete multipartite graph (or an $a$-fold iterated cone over $\overline{K_b}$), $C_m$ is Sidorenko-valid by [ChaS71] ($R(K_3, C_3) = 6 = 3 + 3$ and $R(K_3, C_m) = 2m - 1 < 2m$ for $m \ge 4$), and $mK_2$ is Sidorenko-valid by Lemma 2.1(2); repeated application of Theorem 1(1) proves every case. $\square$

---

## 4. Universal Embedding in Andrásfai-Homomorphic Hosts and High Maximum Degree

For each integer $d \ge 1$, the *Andrásfai graph* $F_d$ is the $d$-regular triangle-free circulant graph on vertex set $\mathbb{Z}_{3d - 1}$ in which $\{i, j\} \in E(F_d)$ if and only if
$$d \le (j - i) \bmod (3d - 1) \le 2d - 1.$$
In particular, $F_1 \cong K_2$, $F_2 \cong C_5$, and $F_3$ is the $8$-vertex $3$-regular Wagner graph (also denoted $\Gamma_3$).

### Theorem 2 (Universal Andrásfai-Host Theorem and High-$\Delta$ Class)

1. *(All Andrásfai-homomorphic hosts.)* Let $G$ be any graph on $n \ge 3$ vertices with $e \ge n$ edges, and let $d \ge 1$ be any integer. If $H$ is a graph on $N = n + e$ vertices that admits a homomorphism $\psi : H \to F_d$, then $G \subseteq \overline{H}$.
2. *(High-degree host exclusion.)* Let $G$ be any graph on $n \ge 3$ vertices with $e \ge n$ edges, and let $H$ be a triangle-free graph on $N = n + e$ vertices. If either
   - $\delta(H) > \dfrac{10}{29}(n + e)$, or
   - $\chi(H) \le 3$ and $\delta(H) > \dfrac{1}{3}(n + e)$,
   then $G \subseteq \overline{H}$.
3. *(High maximum degree and minimum-counterexample bound.)*
   - Unconditionally, every graph $G$ on $n \ge 3$ vertices with $e \ge n$ edges and
     $$\Delta(G) > \frac{39e - 19n + 29}{58}$$
     is Sidorenko-valid.
   - If $G$ ($n \ge 3$, $e \ge n$) has a vertex $x$ with $d_G(x) \ge \frac{10}{29}(n + e)$ such that $G - x$ is Sidorenko-valid (for instance, $e(G - x) \le n - 2$), then $G$ is Sidorenko-valid.
   - Every minimum counterexample $G$ to Conjecture 1.1 satisfies $\Delta(G) \le \left\lfloor \frac{10}{29}(n + e) \right\rfloor - 1$.

**Proof.**

**Proof of (1).** For each $q \in \mathbb{Z}_{3d - 1}$, set $V_q := \psi^{-1}(q)$ and $t_q := |V_q|$, so $\sum_{q=0}^{3d-2} t_q = N = n + e$. For each $r \in \mathbb{Z}_{3d - 1}$, define the cyclic interval of $d$ consecutive classes
$$I_r := \bigcup_{q=0}^{d-1} V_{(r + q) \bmod (3d - 1)}.$$
Because any two distinct indices in $\{r, r + 1, \dots, r + d - 1\} \pmod{3d - 1}$ differ by an element of $\{1, \dots, d - 1\} \cup \{2d, \dots, 3d - 2\}$, no edge of $F_d$ lies inside $\{r, \dots, r + d - 1\}$, so $I_r$ is an independent set in $H$ (a clique in $\overline{H}$). By cyclic symmetry of $F_d$, relabel $\mathbb{Z}_{3d - 1}$ so that $I_0 = \bigcup_{q=0}^{d-1} V_q$ attains the maximum size $\alpha := |I_0| = \max_r |I_r|$.

Since every vertex of $H$ belongs to exactly $d$ intervals $I_r$, we have
$$\alpha \ge \frac{d}{3d - 1} N = \frac{d}{3d - 1}(n + e).$$
If $\alpha \ge n$, then $G \subseteq K_n \subseteq \overline{H}[I_0]$ and we are done. (In particular, for $d = 1$, $\alpha \ge \frac{1}{2}(n + e) \ge n$ always holds.)

Assume now that $\alpha \le n - 1$ (so $d \ge 2$) and put $s := n - \alpha \ge 1$. Because $e \ge n$ and $d \ge 2$,
$$2\alpha \ge \frac{2d}{3d - 1}(n + e) \ge \frac{4d}{3d - 1} n > \frac{4}{3} n > n.$$
Consider the $(d - 1)$-class arc $R := \bigcup_{q=0}^{d-2} V_{d + q}$. Any two indices in $\{d, \dots, 2d - 2\}$ differ by at most $d - 2 < d$, so $R$ is an independent set in $H$ (a clique in $\overline{H}$). Moreover, $\mathbb{Z}_{3d - 1}$ is the disjoint union of $\{0, \dots, d - 1\}$, $\{d, \dots, 2d - 2\}$, and $\{2d - 1, \dots, 3d - 2\}$ (of sizes $d$, $d - 1$, and $d$), whence
$$|R| = N - |I_0| - |I_{2d - 1}| \ge N - 2\alpha = (n + e) - 2(n - s) = (e - n) + 2s \ge 2s > s.$$
Let $k \in \{0, \dots, d - 2\}$ be the smallest index with $\sum_{q=0}^{k} t_{d + q} \ge s$. Define the prefix sums $P_j := \sum_{q=0}^{j-1} t_{d + q}$ for $0 \le j \le k$ (with $P_0 = 0$), and set $s_j := t_{d + j}$ for $0 \le j \le k - 1$ and $s_k := s - P_k \in [1, t_{d + k}]$. Then $\sum_{j=0}^{k} s_j = s$, and for every $j \in \{0, \dots, k\}$ the suffix sum is $\sum_{q=j}^{k} s_q = s - P_j$.

For each $j \in \{0, \dots, k\}$, define
$$A_j := \bigcup_{q = j + 1}^{d - 1} V_q \subseteq I_0.$$
Note that $A_k \subseteq A_{k-1} \subseteq \dots \subseteq A_0 \subseteq I_0$. For any $q \in \{j + 1, \dots, d - 1\}$, we have $1 \le (d + j) - q \le d - 1$, so $\{d + j, q\} \notin E(F_d)$; hence every vertex in $V_{d + j}$ is adjacent in $\overline{H}$ to every vertex in $A_j$. Furthermore, for each $j \in \{0, \dots, k\}$ (noting $0 \le j \le d - 2$), $\mathbb{Z}_{3d - 1}$ is partitioned into four pairwise disjoint sets:
1. $A_j$'s index set $\{j + 1, \dots, d - 1\}$ (size $d - 1 - j$);
2. $\{d, \dots, d + j - 1\}$ (size $j$, total vertex weight $P_j$);
3. $I_{d + j}$'s index set $\{d + j, \dots, 2d + j - 1\}$ (size $d$, weight $\le \alpha$);
4. $I_{2d + j}$'s index set $\{2d + j, \dots, 3d - 2\} \cup \{0, \dots, j\}$ (size $(d - 1 - j) + (j + 1) = d$, weight $\le \alpha$).

Therefore, for every $j \in \{0, \dots, k\}$,
$$|A_j| = N - P_j - |I_{d + j}| - |I_{2d + j}| \ge N - 2\alpha - P_j. \tag{5}$$

Now order $V(G)$ by non-decreasing degree as $x_1, \dots, x_n$ with $d_G(x_1) \le \dots \le d_G(x_n)$. Let $X := \{x_1, \dots, x_s\}$, and partition $X$ in reverse layer order into $X_k, X_{k-1}, \dots, X_0$ of sizes $s_k, s_{k-1}, \dots, s_0$, so that for each $j \in \{0, \dots, k\}$ the union $Y_j := X_k \cup X_{k-1} \cup \dots \cup X_j = \{x_1, \dots, x_{s - P_j}\}$ consists of the $s - P_j$ vertices of smallest degree in $G$. Consequently, the average degree of $Y_j$ in $G$ is at most the average degree $2e/n$ of $G$, giving
$$|N_G(Y_j) \setminus X| \le \sum_{x \in Y_j} d_G(x) \le \frac{2e}{n} (s - P_j). \tag{6}$$
Comparing (5) and (6), for every $j \in \{0, \dots, k\}$,
$$n|A_j| - 2e(s - P_j) \ge n(n + e - 2\alpha - P_j) - 2e(n - \alpha - P_j) = (e - n)(2\alpha - n) + (2e - n) P_j \ge 0, \tag{7}$$
since $e \ge n$, $2\alpha > n$, $2e - n \ge n > 0$, and $P_j \ge 0$. Hence $|A_j| \ge |N_G(Y_j) \setminus X|$ for every $j \in \{0, \dots, k\}$.

We now construct an explicit embedding $\phi : V(G) \to V(H)$ of $G$ into $\overline{H}$:
- For each $j \in \{0, \dots, k\}$, map $X_j$ injectively into $V_{d + j}$ (possible since $|X_j| = s_j \le t_{d + j}$).
- Partition $N_G(X) \setminus X$ into pairwise disjoint layers $U_k, U_{k-1}, \dots, U_0$ by setting $U_k := N_G(X_k) \setminus X$ and $U_j := (N_G(X_j) \setminus X) \setminus (U_k \cup \dots \cup U_{j+1})$ for $j = k - 1, \dots, 0$, so that $U_k \cup \dots \cup U_j = N_G(Y_j) \setminus X$ for all $j$.
- For $j = k, k - 1, \dots, 0$ in turn, map $U_j$ injectively into $A_j \setminus \phi(U_k \cup \dots \cup U_{j+1})$. This is possible at every step because $A_k \subseteq \dots \subseteq A_j$ implies $\phi(U_k \cup \dots \cup U_{j+1}) \subseteq A_j$, and $|U_k| + \dots + |U_j| = |N_G(Y_j) \setminus X| \le |A_j|$ by (7).
- Finally, map the remaining vertices $U_{\mathrm{rest}} := (V(G) \setminus X) \setminus (U_k \cup \dots \cup U_0)$ bijectively onto $I_0 \setminus \phi(U_k \cup \dots \cup U_0)$ (both sets have size $\alpha - |N_G(X) \setminus X|$ since $|V(G) \setminus X| = n - s = \alpha = |I_0|$).

To verify that $\phi$ embeds $G$ into $\overline{H}$, let $uv \in E(G)$:
- If $u, v \in X$, then $\phi(u), \phi(v) \in R$, a clique in $\overline{H}$.
- If $u, v \in V(G) \setminus X$, then $\phi(u), \phi(v) \in I_0$, a clique in $\overline{H}$.
- If $u \in X_j$ and $v \in V(G) \setminus X$, then $v \in N_G(X_j) \setminus X \subseteq U_k \cup \dots \cup U_j$, so $\phi(v) \in A_k \cup \dots \cup A_j = A_j$ while $\phi(u) \in V_{d + j}$; hence $\phi(u)\phi(v) \in E(\overline{H})$.

This completes the proof of (1).

**Proof of (2).** By Chen, Jin, and Koh [CJK97], every $3$-chromatic triangle-free graph $H$ on $N$ vertices with $\delta(H) > N/3$ is homomorphic to some Andrásfai graph $F_d$; hence (1) gives $G \subseteq \overline{H}$. By Jin [Jin95], every triangle-free graph $H$ on $N$ vertices with $\delta(H) > \frac{10}{29} N$ satisfies $\chi(H) \le 3$ (and indeed is homomorphic to $F_9$), so the first clause follows immediately from the second (and (1)).

**Proof of (3).** Let $H$ be any triangle-free graph on $N = n + e$ vertices with $G \not\subseteq \overline{H}$.
- Applying Lemma 2.1(4) (unconditional) to a vertex $x$ of degree $\Delta(G)$, we get $\delta(H) \ge \min(e,\, n - e + 2\Delta(G) - 1)$. Since $e \ge n$, we have $e \ge \frac{1}{2}(n + e) > \frac{10}{29}(n + e)$. When $\Delta(G) > (39e - 19n + 29)/58$, we also have
  $$n - e + 2\Delta(G) - 1 > n - e + \frac{39e - 19n + 29}{29} - 1 = \frac{10}{29}(n + e),$$
  so $\delta(H) > \frac{10}{29}(n + e)$, contradicting (2).
- If $x \in V(G)$ satisfies $d_G(x) \ge \frac{10}{29}(n + e)$ and $G - x$ is Sidorenko-valid, then Lemma 2.1(4) (conditional) gives $\delta(H) \ge d_G(x) + 1 > \frac{10}{29}(n + e)$, contradicting (2).
- For any minimum counterexample $G$, Lemma 2.1(3) gives $e \ge n \ge 3$ and Lemma 2.1(4) applied to a maximum-degree vertex gives $\delta(H) \ge \Delta(G) + 1$; by (2), $\Delta(G) + 1 \le \delta(H) \le \lfloor \frac{10}{29}(n + e) \rfloor$. $\square$

---

## 5. Small Orders $n \le 6$ and Dense Regimes

### Theorem 3 (Short Self-Contained Proof for $n \le 6$)

Every graph $G$ on $n \le 6$ vertices satisfies $R(K_3, G) \le n(G) + e(G)$.

*(Remark: Exact values of $R(K_3, G)$ for all connected graphs up to $9$ vertices were previously computed in [Bri98, BBH98]. Theorem 3 gives a direct, self-contained proof of Sidorenko's conjecture for $n \le 6$ using Lemma 2.2 and five explicit embeddings into $\overline{C_{13}(1, 5)}$.)*

**Proof.** Suppose for contradiction that Conjecture 1.1 fails for some graph of order at most $6$, and choose a counterexample $G$ minimizing $n + e$ among all graphs with $n \le 6$. The proof of Lemma 2.1(3) invokes only proper connected components and single-vertex deletions $G - x$ (all of which also have order at most $6$), so $G$ is connected, $e \ge n \ge 3$, and $\delta(G) \ge 2$. Since $G = K_n$ is Sidorenko-valid by [ES35] (for $n = 3$, $R(K_3, K_3) = 6 = 3 + 3$), we have $G \neq K_n$, which forces $n \ge 4$.

Let $H$ be a triangle-free graph on $N = n + e$ vertices with $G \not\subseteq \overline{H}$. By Lemma 2.2, $\alpha(H) \le n - 2$, so $N < R(3, n - 1)$. Using the classical values $R(3, 3) = 6$, $R(3, 4) = 9$, and $R(3, 5) = 14$ [GG55]:
- $n = 4$: $N = 4 + e \ge 8 > 6 = R(3, 3)$, impossible.
- $n = 5$: $N = 5 + e \ge 10 > 9 = R(3, 4)$, impossible.
- $n = 6$: $6 + e < 14 = R(3, 5)$ forces $e \in \{6, 7\}$.
  - If $e = 6$, then $G$ is a connected $6$-vertex graph with $\delta(G) \ge 2$ and $\sum d_G(v) = 12$, so $G \cong C_6$. By [ChaS71], $R(K_3, C_6) = 11 < 12 = 6 + 6$, contradiction.
  - If $e = 7$, then $N = 13$ and $\alpha(H) \le 4$. By Kéry [Kér64] (see also [Rad26, §2.1(d)]), up to isomorphism the unique triangle-free graph on $13$ vertices with independence number $4$ is the cubic-residue circulant graph $C_{13}(1, 5)$ on $\mathbb{Z}_{13}$ (edges $\{i, j\}$ with $(i - j) \bmod 13 \in \{1, 5, 8, 12\}$).

It remains to classify all connected $(6, 7)$-graphs with $\delta(G) \ge 2$ and embed each into $\overline{C_{13}(1, 5)}$. Since $\sum_{v \in V(G)} (d_G(v) - 2) = 14 - 12 = 2$, the degree sequence of $G$ is either $(4, 2, 2, 2, 2, 2)$ or $(3, 3, 2, 2, 2, 2)$:
- Degree sequence $(4, 2, 2, 2, 2, 2)$: deleting the unique degree-$4$ vertex leaves a graph on $5$ vertices with $3$ edges and maximum degree at most $2$ whose leaves are precisely the four neighbors of the deleted vertex, i.e., two vertex-disjoint paths whose orders sum to $5$ ($P_2$ and $P_3$, forming $C_3$ and $C_4$ sharing a vertex); this gives the unique graph $G_1$.
- Degree sequence $(3, 3, 2, 2, 2, 2)$: let $u, w$ be the two degree-$3$ vertices. Either $u$ and $w$ are joined by three internally disjoint paths of lengths $(a, b, c)$ with $a + b + c = 7$, $1 \le a \le b \le c$, and $a + b \ge 3$—giving $(1, 2, 4)$ ($G_2$), $(1, 3, 3)$ ($G_4$), and $(2, 2, 3)$ ($G_5$)—or $u$ and $w$ lie in two vertex-disjoint cycles joined by a bridge, which forces two triangles joined by an edge ($G_3$).

Each of the five graphs $G_1, \dots, G_5$ (on vertex set $\{0, 1, 2, 3, 4, 5\}$) embeds into $\overline{C_{13}(1, 5)}$ via the explicit injective map $\phi : \{0, \dots, 5\} \to \mathbb{Z}_{13}$ below, where every edge $ab \in E(G_i)$ has $(\phi(a) - \phi(b)) \bmod 13 \notin \{1, 5, 8, 12\}$:

| Graph | Structure | Edge set $E(G_i)$ | Embedding $(\phi(0),\dots,\phi(5))$ in $\overline{C_{13}(1,5)}$ |
|---|---|---|---|
| $G_1$ | $C_3$ and $C_4$ sharing a vertex | $\{01,02,03,04,12,35,45\}$ | $(0, 2, 4, 3, 6, 9)$ |
| $G_2$ | $C_3$ and $C_5$ sharing an edge | $\{01,02,03,12,14,35,45\}$ | $(0, 2, 4, 3, 5, 1)$ |
| $G_3$ | Two $K_3$'s joined by a bridge | $\{01,02,03,12,34,35,45\}$ | $(0, 2, 4, 3, 1, 5)$ |
| $G_4$ | Two $C_4$'s sharing an edge | $\{01,02,03,14,15,24,35\}$ | $(0, 2, 3, 4, 5, 6)$ |
| $G_5$ | Theta graph $\Theta(2,2,3)$ | $\{01,02,03,14,24,35,45\}$ | $(0, 2, 3, 4, 5, 1)$ |

Hence $G \subseteq \overline{H}$ in every case, a contradiction. $\square$

---

### Theorem 4 (Dense General Graphs and Dense Bipartite Graphs)

1. *(Dense general graphs.)* Every graph $G$ on $n \ge 4$ vertices with
   $$e(G) > \frac{(n - 2)(n - 3)^2}{(n - 2)\ln(n - 2) - (n - 3)} - n$$
   satisfies $R(K_3, G) \le n(G) + e(G)$. (Asymptotically, this threshold is $(1 + o(1)) n^2 / \ln n$.)
2. *(Dense bipartite graphs.)* Let $G = (A, B, E)$ be a bipartite graph with bipartition sizes $2 \le a \le b$ and $e = |E|$ edges, and set $N := a + b + e$. If
   $$N \binom{e}{a} > (b - 1) \binom{N}{a}, \tag{8}$$
   then $R(K_3, G) \le a + b + e$. In particular, every bipartite graph $G = (A, B, E)$ with $2 \le a \le b$ and
   $$e \ge \frac{3ab}{\ln a}$$
   satisfies $R(K_3, G) \le a + b + e$.

**Proof.**

**Proof of (1).** If $e \le n - 1$, then $G$ is Sidorenko-valid by Lemma 2.1(2). If $G = K_n$, then $G$ is Sidorenko-valid by [ES35]. Assume therefore that $e \ge n$ and $G \neq K_n$, and suppose for contradiction that $H$ is a triangle-free graph on $N = n + e$ vertices with $G \not\subseteq \overline{H}$. By Lemma 2.2, $\alpha(H) \le n - 2$. Since every neighborhood in $H$ is an independent set, the average degree $d$ of $H$ satisfies $0 \le d \le \Delta(H) \le \alpha(H) \le n - 2$.

By Shearer's theorem [She83], every triangle-free graph on $N$ vertices with average degree $d$ has $\alpha(H) \ge N f(d)$, where
$$f(d) := \int_0^1 \frac{1 - t}{1 + (d - 1)t}\, dt = \begin{cases} 1, & d = 0, \\ \tfrac{1}{2}, & d = 1, \\ \dfrac{d \ln d - d + 1}{(d - 1)^2}, & d > 0,\; d \neq 1. \end{cases}$$
Because $1 - t \ge 0$ on $[0, 1]$ and $1 + (d - 1)t$ increases strictly with $d$ for $t \in (0, 1]$, the function $f$ is strictly decreasing on $[0, \infty)$. Since $d \le n - 2$ and $n \ge 4$ (so $n - 2 \ge 2$),
$$\alpha(H) \ge N f(n - 2) = (n + e)\frac{(n - 2)\ln(n - 2) - (n - 3)}{(n - 3)^2} > n - 2,$$
contradicting $\alpha(H) \le n - 2$.

**Proof of (2).** Let $H$ be a triangle-free graph on $N = a + b + e$ vertices. If $\Delta(H) \ge a + b$, then $H$ has an independent neighborhood of size at least $a + b$, giving $G \subseteq K_{a+b} \subseteq \overline{H}$. Assume $\Delta(H) \le a + b - 1$; then every vertex $u \in V(H)$ has blue degree $d_{\overline{H}}(u) \ge (a + b + e) - 1 - (a + b - 1) = e$. Under the standard convention $\binom{e}{a} = 0$ for $e < a$, (8) implies $e \ge a$ and
$$\sum_{\substack{S \subseteq V(H) \\ |S| = a}} \left|\bigcap_{w \in S} N_{\overline{H}}(w)\right| = \sum_{u \in V(H)} \binom{d_{\overline{H}}(u)}{a} \ge N \binom{e}{a} > (b - 1) \binom{N}{a}.$$
Hence some $a$-set $S \subseteq V(H)$ has a disjoint common blue neighborhood $T$ of size at least $b$, yielding $G \subseteq K_{a, b} \subseteq \overline{H}$.

Now suppose $2 \le a \le b$ and $e \ge 3ab / \ln a$. Since $G$ is simple, $e \le ab$, so $\ln a \ge 3$; because $e^3 = 20.0855\dots > 20$, this condition is vacuous for $a \le 20$ and forces $a \ge 21$ (hence $e \ge 3a^2 / \ln a > a$). For $x \ge 21$, the function $x \mapsto (\ln x)/(3x)$ is decreasing (its derivative $(1 - \ln x)/(3x^2)$ is negative for $x > e$), and $\ln 21 < 63/20 = 3.15$ (since $e^{3.15} > \sum_{k=0}^{5} \frac{3.15^k}{k!} = \frac{2688942881}{128000000} > 21$). Therefore
$$\frac{a - 1}{e} < \frac{a}{3ab / \ln a} = \frac{\ln a}{3b} \le \frac{\ln a}{3a} \le \frac{\ln 21}{63} < \frac{1}{20},$$
whence $e - a + 1 > \frac{19}{20} e$. For each $0 \le i \le a - 1$, $\frac{e - i}{N - i} \ge \frac{e - a + 1}{N - a + 1} = 1 - u$, where $u := \frac{a + b}{N - a + 1} \in (0, 1)$ satisfies $\frac{u}{1 - u} = \frac{a + b}{e - a + 1}$. Using $\ln(1 - u) = -\ln\bigl(1 + \frac{u}{1 - u}\bigr) > -\frac{u}{1 - u}$ and $a + b \le 2b$,
$$\ln\prod_{i=0}^{a-1} \frac{e - i}{N - i} > -\frac{a(a + b)}{e - a + 1} > -\frac{2ab}{\frac{19}{20} \cdot \frac{3ab}{\ln a}} = -\frac{40}{57}\ln a.$$
Meanwhile $\frac{N}{b - 1} > \frac{e}{b} \ge \frac{3a}{\ln a}$. Writing $y := \ln a > 0$, we obtain
$$\ln\frac{N}{b - 1} + \ln\prod_{i=0}^{a-1}\frac{e - i}{N - i} > \frac{17}{57} y + \ln 3 - \ln y.$$
The convex function $h(y) := \frac{17}{57} y + \ln 3 - \ln y$ on $(0, \infty)$ achieves its unique global minimum at $y = 57/17$, where
$$h\!\left(\frac{57}{17}\right) = 1 + \ln\frac{51}{57} = 1 - \ln\frac{19}{17} > 0$$
since $19/17 < 2 < e$. Exponentiating yields $N \binom{e}{a} > (b - 1)\binom{N}{a}$, completing the proof. $\square$

---

## 6. Independent Verification Summary

The accompanying Python script `src/verify_sidorenko.py` uses only the Python standard library with exact integer and `fractions.Fraction` arithmetic (no floating-point literals, no true-division `/` operators, and no `assert` statements) and checks the following finite verifications and test suites in four passes:

- **Pass 1 (Theorem 1 and Corollary 1.1):** Checks the exact integer inequality $N\binom{e}{t} > (M - 1)\binom{N}{t}$ for all integers $2 \le t \le m \le 40$ and all $0 \le e' \le \lfloor m(m - t)/2 \rfloor$; checks the exact algebraic and rational identities in Subcases 2a–2b (including the expanded and factored identities for $P(0)$, both identities for $P(x_{\max})$, inequality (4), and the exact rational identities for $t = 3, 4, 5$ and $t \ge 6$) across $3 \le t \le m \le 60$; and iterates over all $1{,}278$ non-decreasing part tuples with $2 \le r \le 5$ and $1 \le a_i \le 8$, verifying the edge-cap hypothesis $2e(K_{a_2, \dots, a_r}) \le m(m - a_1)$ on all $784$ tuples with $a_1 \ge 2$ (the remaining $494$ have $a_1 = 1$ and fall under Theorem 1(1)).
- **Pass 2 (Theorem 2):** Verifies for every $d \in \{1, \dots, 12\}$ that $F_d$ on $\mathbb{Z}_{3d - 1}$ is $d$-regular and triangle-free, that every $I_r$ and $R$ is an independent set, and that the four-set partition of $\mathbb{Z}_{3d - 1}$ used in (5) is an exact bijection for every $0 \le j \le d - 2$; executes the constructive nested embedding algorithm on $600$ deterministic test instances $(G, H)$ across $d \in \{1, \dots, 12\}$ (spanning edge-tight $e = n$, sparse, medium, dense, disconnected, and heavily unbalanced $F_d$-blow-ups) and verifies injectivity and zero edge collisions in $H$; and checks the sufficiency implication $58\Delta > 39e - 19n + 29 \implies 29\min(e,\, n - e + 2\Delta - 1) > 10(n + e)$ for all $3 \le n \le 60$, $n \le e \le \min(3n, \binom{n}{2})$, and $2 \le \Delta \le n - 1$.
- **Pass 3 (Lemma 2.2 and Theorem 3):** Verifies the integer quadratic bound of Lemma 2.2 for all $4 \le n \le 200$ and $\lceil (n + 1)/2 \rceil \le \delta \le n - 2$; verifies that $C_{13}(1, 5)$ is $4$-regular, triangle-free, and has $\alpha = 4$ by checking all $\binom{13}{5} = 1{,}287$ $5$-subsets; exhaustively enumerates all $\binom{15}{7} = 6{,}435$ labeled graphs on $6$ vertices with $7$ edges, confirms that exactly $990$ have $\delta \ge 2$ (all connected) and partition into exactly $5$ isomorphism classes ($G_1, \dots, G_5$), and verifies that each of the five explicit embeddings in Section 5 is injective and maps every edge of $G_i$ to a non-edge of $C_{13}(1, 5)$.
- **Pass 4 (Theorem 4):** Verifies the exact rational Taylor bounds $e^3 > 20$, $e^{63/20} > 21$, and $e > 19/17$ used in Theorem 4(2); verifies the exact integer KST inequality $N\binom{e}{a} > (b - 1)\binom{N}{a}$ for $21 \le a \le b \le 50$ at the integer threshold $e = \lceil 3ab / \ln a \rceil$ (computed via exact rational brackets on $\ln a$); and checks that the Shearer threshold of Theorem 4(1) lies strictly below $\binom{n}{2}$ for all $4 \le n \le 100$ using exact rational brackets on $\ln(n - 2)$.

The verification script does not re-prove the external theorems cited from the literature ([Sid93, GK94, Jin95, CJK97, Kér64, She83, ChaS71, ES35, GG55]); all infinite families and general statements are proved analytically in Sections 2–5.

---

## References

- **[ABS13]** P. Allen, G. Brightwell, and J. Skokan, *Ramsey-goodness — and otherwise*, Combinatorica **33** (2013), 125–160.
- **[BEFRS80]** S. A. Burr, P. Erdős, R. J. Faudree, C. C. Rousseau, and R. H. Schelp, *An extremal problem in generalized Ramsey theory*, Ars Combinatoria **10** (1980), 193–203.
- **[BGS12]** G. Brinkmann, J. Goedgebeur, and J. C. Schlage-Puchta, *Ramsey numbers $R(K_3, G)$ for graphs of order 10*, Electronic Journal of Combinatorics **19**(4) (2012), #P36, 23 pages.
- **[BBH98]** S. Brandt, G. Brinkmann, and T. Harmuth, *All Ramsey numbers $r(K_3, G)$ for connected graphs of order 9*, Electronic Journal of Combinatorics **5** (1998), #R7, 20 pages.
- **[Bri98]** G. Brinkmann, *All Ramsey numbers $r(K_3, G)$ for connected graphs of order 7 and 8*, Combinatorics, Probability and Computing **7** (1998), 129–140.
- **[ChaS71]** G. Chartrand and S. Schuster, *On the existence of specified cycles in complementary graphs*, Bulletin of the American Mathematical Society **77** (1971), 995–998.
- **[Chv77]** V. Chvátal, *Tree-complete graph Ramsey numbers*, Journal of Graph Theory **1** (1977), 93.
- **[CJK97]** C. C. Chen, G. P. Jin, and K. M. Koh, *Triangle-free graphs with large degree*, Combinatorics, Probability and Computing **6**(4) (1997), 381–396.
- **[ES35]** P. Erdős and G. Szekeres, *A combinatorial problem in geometry*, Compositio Mathematica **2** (1935), 463–470.
- **[GG55]** R. E. Greenwood and A. M. Gleason, *Combinatorial relations and chromatic graphs*, Canadian Journal of Mathematics **7** (1955), 1–7.
- **[GK94]** W. Goddard and D. J. Kleitman, *An upper bound for the Ramsey numbers $r(K_3, G)$*, Discrete Mathematics **125** (1994), 177–182.
- **[GMFSS16]** S. Griffiths, R. Morris, G. Fiz Pontiveros, D. Saxton, and J. Skokan, *On the Ramsey number of the triangle and the cube*, Combinatorica **36** (2016), 71–89.
- **[Jin95]** G. P. Jin, *Triangle-free four-chromatic graphs*, Discrete Mathematics **145** (1995), 151–170.
- **[Kér64]** G. Kéry, *On a theorem of Ramsey* (in Hungarian), Matematikai Lapok **15** (1964), 204–224.
- **[Rad26]** S. P. Radziszowski, *Small Ramsey numbers*, Electronic Journal of Combinatorics, Dynamic Survey **DS1**, Revision #18 (April 24, 2026).
- **[She83]** J. B. Shearer, *A note on the independence number of triangle-free graphs*, Discrete Mathematics **46** (1983), 83–87.
- **[Sid91]** A. F. Sidorenko, *An upper bound on the Ramsey number $R(K_3, G)$ depending only on the size of the graph $G$*, Journal of Graph Theory **15** (1991), 15–17.
- **[Sid93]** A. F. Sidorenko, *The Ramsey number of an $N$-edge graph versus triangle is at most $2N + 1$*, Journal of Combinatorial Theory, Series B **58** (1993), 185–196.
