# Uniformity-Independent Linear Bounds for Multicolor Ramsey Numbers of Expanded Hypergraph Trees and Forests

## Abstract

Let $T$ be a finite simple graph forest without isolated vertices, having $\ell = e(T) \ge 2$ edges, $c = c(T) \ge 1$ connected components, maximum degree $\Delta = \Delta(T) \ge 2$, and cross-cut number $\sigma(T) = t + 1 \ge 2$ (equivalently, $T$ is neither a matching nor a single star). For every uniformity $r \ge 3$, let $T^{(r)}$ denote the $r$-uniform linear expansion of $T$, obtained by enlarging each edge of $T$ with $r - 2$ new distinct vertices of degree $1$, and let $R_k(T^{(r)})$ denote its $k$-color Ramsey number. By the hypergraph Turán theorems of Füredi (`[Fur14]`, $r \ge 4$) and Kostochka, Mubayi, and Verstraëte (`[KMV17]`, $r = 3$), $\operatorname{ex}_r(n, T^{(r)}) = (t + o_{r,T}(1))\binom{n - 1}{r - 1}$, whose pigeonhole Ramsey bound $(1 + o_{r,T}(1))\, r t k$ grows linearly with the uniformity $r$. For every non-star branching tree or forest ($\Delta(T) \ge 3$, $\sigma(T) \ge 2$), no uniformity-independent linear bound $R_k(T^{(r)}) \le C(T) k$ across all $r \ge 3$ was previously known.

We prove three main results governing the multicolor Ramsey numbers of arbitrary expanded forests $T^{(r)}$:

1. **(Cross-cut vs. transversal Ramsey separation, Proposition 1.2).** While the universal vertex-cover coloring yields $R_k(T^{(r)}) \ge (\tau(T) - 1)(k - 1) + |V(T^{(r)})|$ for all $r \ge 3$, we construct an explicit $1$-cross-cut $k$-coloring showing that whenever $\Delta(T) \ge \sigma(T) - 1$ (across all $r \ge 3$), or whenever $r = 3$ and $T$ is connected (for any $\Delta(T) \ge 2$),
   $$R_k(T^{(r)}) \ge (\sigma(T) - 1)(k - 1) + 1.$$
   On symmetric double stars $D_{b,b}^{(r)}$ ($b \ge 2$), where $\tau(D_{b,b}) - 1 = 1$ yet $\sigma(D_{b,b}) - 1 = b$, this separates the true multicolor Ramsey scaling from the vertex-cover lower bound by an arbitrarily large factor $b$ across every uniformity $r \ge 3$.
2. **(Asymptotic $(\Delta(T) + \varepsilon)(\sigma(T) - 1) k$ upper bound for large uniformity, Theorem 1.3).** For every forest $T$ with $\Delta(T) \ge 2$ and $\sigma(T) = t + 1 \ge 2$ and every $\varepsilon > 0$, there exist $r_0(T, \varepsilon)$ and $k_0(r, T, \varepsilon)$ such that for all $r \ge r_0$ and all $k \ge k_0$,
   $$R_k(T^{(r)}) \le \lfloor (\Delta(T) + \varepsilon)(\sigma(T) - 1) k \rfloor.$$
   Moreover, we construct an explicit multi-hub $D_{b,b}^{(r)}$-free barrier (Proposition 4.2) whose hub links have raw density $(1 - 1/\Delta(D_{b,b}))^{r - 1} - O_{r,b}(1/n)$ and normalized minimum degree $(1 - 1/\Delta(D_{b,b}))^{r - 2} - O_{r,b}(1/n)$, proving that the exponential rate $1 - 1/\Delta(T)$ in multi-hub extraction is best possible.
3. **(First uniformity-independent linear upper bounds across all $r \ge 3$, Theorem 1.4).** For every such forest $T$, every uniformity $r \ge 3$, and all $k \ge k_0(r, T)$,
   $$R_k(T^{(r)}) \le A_{\mathrm{closed}}(\ell, \Delta)(\sigma(T) - 1) k,$$
   where $A_{\mathrm{closed}}(\ell, \Delta) = (\frac{7}{10} + o(1))\Delta(2\log_2 \ell + 3\log_2 \Delta)$ depends **only on $T$** (independent of $r$). Exact rational optimization of our Master Inequality ($\mathrm{M}_T$) yields concrete uniform bounds valid for every $r \ge 3$ and all $k \ge k_0(r, T)$, including $R_k(B_2^{(r)}) \le 46k$ for the height-$2$ complete binary tree, $R_k(D_{2,2}^{(r)}) \le 86k$ for the symmetric double star $D_{2,2}$, $R_k(S_{2,2,2}^{(r)}) \le 88k$ for the subdivided claw, $R_k(B_3^{(r)}) \le 188k$ for the height-$3$ complete binary tree, $R_k(D_{3,3}^{(r)}) \le 195k$, and $R_k((2P_3)^{(r)}) \le 69k$.

The large-uniformity proof is completely self-contained and avoids hypergraph Turán stability black boxes. It combines an exact sharp fullness threshold for arbitrary linear forests ($d_T + 1 = (\ell - 1)(r - 1) + c$), a unified multicolored $(r - 1)$-graph core-system embedding lemma valid for every $r \ge 3$ and every maximum degree $\Delta \ge 2$, and cross-cut-guided multi-hub extraction via vertex splitting. All finite rational inequalities, table minimality certificates, analytic bounds, fullness constructions, and small finite-hypergraph lower-bound and barrier checks are independently verified by a standalone zero-float Python script.

---

## 1. Introduction and Main Results

Let $r \ge 3$ be an integer, and let $T = (V(T), E(T))$ be a finite simple graph forest without isolated vertices, having $\ell := e(T) \ge 2$ edges, $c := c(T) \ge 1$ connected components (so $|V(T)| = \ell + c$), and maximum degree $\Delta := \Delta(T)$. The **$r$-uniform expansion** $T^{(r)}$ is the $r$-uniform linear hypergraph obtained by adding $r - 2$ new pairwise distinct vertices of degree $1$ (called *expansion vertices*) to each edge of $T$. Thus $T^{(r)}$ has $\ell$ edges and
$$|V(T^{(r)})| = |V(T)| + (r - 2)\ell = \ell(r - 1) + c$$
vertices. For any $r$-graph $F$ and integer $k \ge 2$, the **$k$-color Ramsey number** $R_k(F)$ is the smallest integer $N$ such that every $k$-coloring of the edges of the complete $r$-graph $K_N^{(r)}$ contains a monochromatic copy of $F$.

Two covering invariants of $T^{(r)}$ govern its extremal and Ramsey behavior:
- the **transversal (vertex-cover) number** $\tau(T^{(r)}) := \min\{|Y| : Y \subseteq V(T^{(r)}),\ \forall e \in T^{(r)},\ |e \cap Y| \ge 1\}$, which satisfies $\tau(T^{(r)}) = \tau(T) = \nu(T)$ (the matching number of the bipartite graph $T$); and
- the **cross-cut number** (also called $1$-cross-cut number, following Füredi `[Fur14]` and Kostochka–Mubayi–Verstraëte `[KMV17]`):
  $$\sigma(T^{(r)}) := \min\{|X| : X \subseteq V(T^{(r)}),\ \forall e \in T^{(r)},\ |e \cap X| = 1\}.$$

**Lemma 1.1 (Uniformity-invariance of $\sigma(T^{(r)})$ and non-star characterization).** *Let $T$ be a finite graph forest without isolated vertices and $\ell = e(T) \ge 1$ edges. For every $r \ge 3$,*
$$\sigma(T^{(r)}) = \sigma(T) := \min_{\substack{I \subseteq V(T) \\ I \text{ independent in } T}} \left(\ell - \sum_{v \in I} (d_T(v) - 1)\right), \tag{1.1}$$
*which is independent of $r$ and satisfies $\tau(T) \le \sigma(T) \le \ell$. Moreover, $\sigma(T) = 1$ if and only if $T$ is a single star $K_{1,\ell}$.*

*Proof.* Let $X \subseteq V(T^{(r)})$ be any cross-cut of $T^{(r)}$ and set $I := X \cap V(T)$. Since $|e \cap X| = 1$ for every $e \in T^{(r)}$, no two vertices of $I$ are adjacent in $T$, so $I$ is an independent set of $T$. Because $I$ is independent, it covers exactly $\sum_{v \in I} d_T(v)$ edges of $T$, and none of those edges may contribute an expansion vertex to $X$. Each of the remaining $\ell - \sum_{v \in I} d_T(v)$ edges of $T$ must contribute exactly one of its $r - 2 \ge 1$ expansion vertices to $X \setminus V(T)$. Since expansion sets of distinct edges are pairwise disjoint,
$$|X| = |I| + \left(\ell - \sum_{v \in I} d_T(v)\right) = \ell - \sum_{v \in I}(d_T(v) - 1).$$
Conversely, any independent set $I \subseteq V(T)$ together with one expansion vertex from each edge not incident to $I$ forms a cross-cut of $T^{(r)}$ of this exact size. Every cross-cut is a transversal, so $\tau(T) = \tau(T^{(r)}) \le \sigma(T)$, while $I = \emptyset$ gives $\sigma(T) \le \ell$. Finally, if $T = K_{1,\ell}$, its center forms a cross-cut of size $1$; conversely, if $|X| = 1$, its unique element $x$ belongs to every edge of $T^{(r)}$, forcing either $\ell = 1$ (which is $K_{1,1}$) or $x \in V(T)$ incident to all edges of $T$ (so $T = K_{1,\ell}$). $\square$

Throughout this paper, we consider forests $T$ with $\Delta(T) \ge 2$ and $\sigma(T) \ge 2$, and set
$$t := \sigma(T) - 1 \ge 1.$$
(When $\Delta(T) = 1$, $T = \ell K_2$ is a matching whose exact multicolor Ramsey number $R_k(M_\ell^r) = (\ell - 1)(k - 1) + \ell r$ was determined by Alon, Frankl, and Lovász `[AFL86]`; when $\sigma(T) = 1$, $T^{(r)}$ is a loose star whose Turán number is $O(n^{r - 2})$.) We also define the **residual maximum degree** of $T$ over optimal cross-cuts:
$$\Delta^*(T) := \min_{\substack{I \subseteq V(T) \text{ independent} \\ \ell - \sum_{v \in I}(d_T(v) - 1) = \sigma(T)}} \max\bigl(\{1\} \cup \{d_T(w) : w \in V(T) \setminus I\}\bigr) \le \Delta(T). \tag{1.2}$$

### Prior art

For paths and cycles ($\Delta(T) = 2$), hypergraph Turán numbers were determined in `[FJS14, FJ14, KMV15]`, and multicolor Ramsey numbers of loose triangles and loose paths were studied by Gyárfás and Raeisi `[GR12]` ($R_2(C_3^3) = 7$, and $R_k(C_3^3) \le 3k$ for $k \ge 3$), Łuczak, Polcyn, and Ruciński `[LPR18]` ($R_k(P_3^r) \le 250k$ uniformly for $r \ge 3$ and sufficiently large $k$), Dudek and Ruciński `[DR19]` ($R_k(P_\ell^r) \le (r - 1)\ell k$), and Bohman and Zhu `[BZ23]` (strengthening the $r = 3$ bound for $P_3^3$; see Radziszowski `[Rad26, §7.2.2(c)]`, and Bal, DeBiasio, and Lo `[BDL24]` for size-Ramsey lower bounds). Methodologically, our low-degree shadow-lifting and hub-removal framework in Sections 3–5 generalizes the proof architecture introduced by Łuczak, Polcyn, and Ruciński `[LPR18, Theorem 1, Lemma 4, and Proposition 8]` for $P_3^r$ (choosing one witness per shadow edge, sampling a $1/r$ random bipartition, greedily balancing witness classes, extracting dense cores, lifting the embedded shadow copy, and removing hubs per color before counting the remaining clique).

For arbitrary fixed forests $T$—in particular, every branching tree or forest with $\Delta(T) \ge 3$—Füredi `[Fur14]` (for $r \ge 4$, using the $\Delta$-system method; see also `[Fur14, §4, eq. (10)]` for the equivalent cross-cut formula and an earlier unbounded separation between $\sigma$ and $\tau$) and Kostochka, Mubayi, and Verstraëte `[KMV17, Theorem 1.1]` (for $r = 3$, using the shadow method, fullness deletion, and canonical Ramsey theory) determined the asymptotic Turán number:
$$\operatorname{ex}_r(n, T^{(r)}) = \bigl(\sigma(T) - 1 + o_{r,T}(1)\bigr)\binom{n - 1}{r - 1} = \bigl(t + o_{r,T}(1)\bigr)\binom{n - 1}{r - 1} \qquad (\forall r \ge 3). \tag{1.3}$$
In the extremal junta direction, Keevash, Lifshitz, Long, and Minzer `[KLLM25, Theorem 1.8 and Lemma 2.9]` extracted at most $\sigma(T) - 1$ hubs and embedded through exclusive links with error relative to the extremal size; for a fixed uniformity-independent Ramsey coefficient, however, the residual density after hub removal must be exponentially small in $r$. By the pigeonhole principle, (1.3) yields only the uniformity-growing upper bound
$$R_k(T^{(r)}) \le \bigl(1 + o_{r,T}(1)\bigr)\, r t k \qquad (k \to \infty).$$
No uniformity-independent linear bound $R_k(T^{(r)}) \le C(T) k$ across all $r \ge 3$ was previously known for any non-star branching tree or forest ($\Delta(T) \ge 3$, $\sigma(T) \ge 2$; single stars $K_{1,\ell}$ have $\sigma = 1$ and $O(n^{r-2})$ Turán number), nor for general non-star forests with $\Delta(T) \ge 2$ beyond the three-edge path $P_3^r$ `[LPR18]`.

### Main results

We first establish two lower bounds showing that for broad classes of branching trees and forests, the multicolor Ramsey number tracks $\sigma(T) - 1$ rather than the transversal parameter $\tau(T) - 1$ (which can be arbitrarily smaller—e.g., on symmetric double stars $D_{b,b}$ where $\tau - 1 = 1$ yet $\sigma - 1 = b$, though some branching trees such as $B_2$ have $\tau = \sigma = 2$).

**Proposition 1.2 (Universal transversal and $1$-cross-cut Ramsey lower bounds).** *Let $T$ be a finite forest without isolated vertices with $\sigma(T) = t + 1 \ge 2$, and let $k \ge 2$.*
1. *For every $r \ge 3$,*
   $$R_k(T^{(r)}) \ge (\tau(T) - 1)(k - 1) + |V(T^{(r)})|.$$
2. *Whenever $\Delta(T) \ge \sigma(T) - 1$ (for every $r \ge 3$), or whenever $r = 3$ and $T$ is a connected tree (for every $\Delta(T) \ge 2$),*
   $$R_k(T^{(r)}) \ge (\sigma(T) - 1)(k - 1) + 1 = t(k - 1) + 1.$$
   *In particular, for the symmetric double star $D_{b,b}$ ($b \ge 2$, with central edge $uv$ and $b$ pendant leaves attached to each of $u$ and $v$), $\tau(D_{b,b}) - 1 = 1$ whereas $\sigma(D_{b,b}) - 1 = b$, giving $R_k(D_{b,b}^{(r)}) \ge b(k - 1) + 1$ for all $r \ge 3$ and $k \ge 2$.*

*Proof.* For Part (1), set $N := (\tau(T) - 1)(k - 1) + |V(T^{(r)})| - 1$ and partition $[N]$ into $k - 1$ pairwise disjoint sets $S_1, \dots, S_{k - 1}$ of size $\tau(T) - 1$ each and a residual set $U$ of size $|V(T^{(r)})| - 1$. Color each $e \in \binom{[N]}{r}$ by the smallest $c \in [k - 1]$ with $e \cap S_c \ne \emptyset$, and by color $k$ if $e \subseteq U$. Each color class $c \in [k - 1]$ has $S_c$ as a vertex cover of size $\tau(T) - 1 < \tau(T^{(r)})$, while color class $k$ is supported on $|U| = |V(T^{(r)})| - 1$ vertices; hence no color contains $T^{(r)}$.

For Part (2), set $N := t(k - 1)$ and partition $[N] = S_1 \sqcup \dots \sqcup S_{k - 1}$ into $k - 1$ pairwise disjoint parts of size $t = \sigma(T) - 1$ each. Color each $e \in \binom{[N]}{r}$ by the smallest $c \in [k - 1]$ such that $|e \cap S_c| = 1$; if $|e \cap S_c| \ne 1$ for every $c \in [k - 1]$, color $e$ by $k$.
- For every $c \in [k - 1]$, every edge $e$ of color $c$ satisfies $|e \cap S_c| = 1$. Thus if color $c$ contained a copy $H$ of $T^{(r)}$, then $S_c \cap V(H)$ would be a $1$-cross-cut of $H \cong T^{(r)}$ of size at most $|S_c| = \sigma(T) - 1 < \sigma(T)$, a contradiction.
- Suppose color $k$ contains a copy $H$ of $T^{(r)}$.
  - If $\Delta(T) \ge \sigma(T) - 1$ (for any $r \ge 3$), choose a vertex $u \in V(H)$ of degree $\Delta(T)$ in $H$, and let $c \in [k - 1]$ be the unique index with $u \in S_c$. Let $e_1, \dots, e_{\Delta(T)}$ be the edges of $H$ incident to $u$. Because $H$ is linear, $e_i \cap e_j = \{u\}$ for all $i \ne j$, so the sets $A_i := (e_i \cap S_c) \setminus \{u\}$ are pairwise disjoint subsets of $S_c \setminus \{u\}$. Because each $e_i$ has color $k$ and contains $u \in S_c$, we cannot have $|e_i \cap S_c| = 1$; hence $|e_i \cap S_c| \ge 2$ and $|A_i| \ge 1$ for all $i$. Therefore $\Delta(T) \le \sum_{i = 1}^{\Delta(T)} |A_i| \le |S_c \setminus \{u\}| = \sigma(T) - 2$, contradicting $\Delta(T) \ge \sigma(T) - 1$.
  - If $r = 3$ and $T$ is connected, every triple $e$ of color $k$ satisfies $|e \cap S_c| \in \{0, 2, 3\}$ for all $c \in [k - 1]$, which forces $e \subseteq S_c$ for a single part $S_c$. Hence every connected component of color $k$ has at most $|S_c| = \sigma(T) - 1 \le \ell - 1 < 2\ell + 1 = |V(T^{(3)})|$ vertices, contradicting connectedness of $H \cong T^{(3)}$.

Thus no color class contains $T^{(r)}$, so $R_k(T^{(r)}) \ge N + 1 = t(k - 1) + 1$. For $D_{b,b}$ ($b \ge 2$), $\{u, v\}$ is a minimum vertex cover ($\tau = 2$), while $u$ and $v$ are adjacent so an optimal independent set is $I = \{u\}$, yielding $\sigma(D_{b,b}) = (2b + 1) - b = b + 1 = \Delta(D_{b,b})$. $\square$

We now state our two main upper-bound theorems. For any forest $T$ with $\ell \ge 2$ edges, $c$ components, $\Delta = \Delta(T) \ge 2$, and $\sigma(T) = t + 1 \ge 2$, define for every $r \ge 3$ the integer fullness parameter
$$d_T(r) := |V(T^{(r)})| - r = (\ell - 1)(r - 1) + c - 1.$$

**Theorem 1.3 (Asymptotic $(\Delta(T) + \varepsilon)(\sigma(T) - 1) k$ bound for large uniformity).** *Let $T$ be a finite forest without isolated vertices having $\ell \ge 2$ edges, $c \ge 1$ components, $\Delta = \Delta(T) \ge 2$, and $\sigma(T) = t + 1 \ge 2$. For every real $\varepsilon > 0$, there exist $r_0 = r_0(T, \varepsilon)$ and $k_0 = k_0(r, T, \varepsilon)$ such that for all $r \ge r_0$ and all $k \ge k_0$,*
$$R_k(T^{(r)}) \le \lfloor (\Delta(T) + \varepsilon)(\sigma(T) - 1) k \rfloor.$$
*More explicitly, for any real $A > \Delta$ and integer $r \ge 3$, if the Master Inequality*
$$6 \ell r^2 (r - 1) d_T(r) \left(\frac{\Delta - 1}{\Delta}\right)^{r - 2} < (A - 1) t \left(1 - \frac{1}{A}\right)^{r - 1} \tag{$\mathrm{M}_T$}$$
*holds, then $R_k(T^{(r)}) \le \lfloor A t k \rfloor$ for all $k \ge k_0(r, T, A)$. Moreover, once $(\mathrm{M}_T)$ holds at some $r_0 \ge r_{\mathrm{mono}}(A, \Delta) := \left\lfloor \frac{2(2A\Delta - A - \Delta)}{A - \Delta} \right\rfloor + 1$, it holds for every $r \ge r_0$. In particular, for the nine flagship forests in Table 1, $R_k(T^{(r)}) \le A t k$ holds for all $r \ge r_0(T, A)$ and $k \ge k_0(r, T, A)$.*

| Forest $T$ | $\ell$ | $c$ | $\Delta$ | $\tau$ | $\sigma$ | $t$ | $\Delta^*$ | $r_0(T, \Delta + 1)$ | $r_0(T, \Delta + 2)$ | $r_0(T, 2\Delta)$ |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $D_{2,2}$ (double star) | $5$ | $1$ | $3$ | $2$ | $3$ | $2$ | $3$ | $212$ | $124$ | $96$ |
| $B_2$ (binary tree, $h=2$) | $6$ | $1$ | $3$ | $2$ | $2$ | $1$ | $2$ | $223$ | $131$ | $102$ |
| $S_{2,2,2}$ ($3$-spider) | $6$ | $1$ | $3$ | $3$ | $3$ | $2$ | $3$ | $216$ | $127$ | $98$ |
| $D_{3,2}$ (double star) | $6$ | $1$ | $4$ | $2$ | $3$ | $2$ | $3$ | $430$ | $239$ | $150$ |
| $D_{3,3}$ (double star) | $7$ | $1$ | $4$ | $2$ | $4$ | $3$ | $4$ | $429$ | $239$ | $149$ |
| $S_{2,2,2,2}$ ($4$-spider) | $8$ | $1$ | $4$ | $4$ | $4$ | $3$ | $4$ | $434$ | $242$ | $151$ |
| $B_3$ (binary tree, $h=3$) | $14$ | $1$ | $3$ | $5$ | $5$ | $4$ | $3$ | $227$ | $134$ | $104$ |
| $D_{4,4}$ (double star) | $9$ | $1$ | $5$ | $2$ | $5$ | $4$ | $5$ | $728$ | $393$ | $205$ |
| $2 P_3$ (disjoint paths) | $6$ | $2$ | $2$ | $4$ | $4$ | $3$ | $2$ | $76$ | $49$ | $49$ |

*Table 1: Exact minimal uniformities $r_0(T, A)$ ($r \ge 3$) at which Master Inequality ($\mathrm{M}_T$) holds (and hence holds for all $r \ge r_0$, since $r_0 \ge r_{\mathrm{mono}}(A, \Delta)$ in every entry), giving $R_k(T^{(r)}) \le A t k$ for all $r \ge r_0$ and $k \ge k_0(r, T, A)$. For $2P_3$, $\Delta = 2$ so $\Delta + 2 = 2\Delta = 4$.*

**Theorem 1.4 (Uniformity-independent linear bound across all $r \ge 3$).** *Let $T$ be any finite forest without isolated vertices with $\ell \ge 2$ edges, $\Delta = \Delta(T) \ge 2$, and $\sigma(T) = t + 1 \ge 2$. Set $L := \lceil \log_2 \ell \rceil$, $D_2 := \lceil \log_2 \Delta \rceil$, $K_0 := 2L + 3D_2$, $M := \lceil \log_2(K_0 + 32) \rceil$, $K := K_0 + 3M + 7$, $B := \lceil 7K / 10 \rceil$, and*
$$A_{\mathrm{closed}}(\ell, \Delta) := \Delta B = \left(\frac{7}{10} + o(1)\right)\Delta\bigl(2\log_2 \ell + 3\log_2 \Delta\bigr).$$
*Then for **every** uniformity $r \ge 3$ and all $k \ge k_0(r, T)$,*
$$R_k(T^{(r)}) \le A_{\mathrm{closed}}(\ell, \Delta)(\sigma(T) - 1) k.$$
*Moreover, for each flagship forest in Table 2, the exact minimal integer $A_{\mathrm{unif}}(T) \ge 5\Delta - 2$ satisfying ($\mathrm{M}_T$) at $r = A_{\mathrm{unif}}(T)$ yields the sharper uniform bound $R_k(T^{(r)}) \le A_{\mathrm{unif}}(T)\, t\, k$ valid for **all** $r \ge 3$ and all $k \ge k_0(r, T)$.*

| Forest $T$ | $\Delta$ | $t = \sigma(T) - 1$ | $A_{\mathrm{unif}}(T)$ | Uniform bound on $R_k(T^{(r)})$ (all $r \ge 3$) | Prop. 1.2(2) lower bound |
|:---|---:|---:|---:|---:|---:|
| $B_2$ (binary tree, $h=2$) | $3$ | $1$ | $46$ | $46k$ | $k$ |
| $D_{2,2}$ (double star) | $3$ | $2$ | $43$ | $86k$ | $2k - 1$ |
| $S_{2,2,2}$ ($3$-spider) | $3$ | $2$ | $44$ | $88k$ | $2k - 1$ |
| $D_{3,2}$ (double star) | $4$ | $2$ | $65$ | $130k$ | $2k - 1$ |
| $B_3$ (binary tree, $h=3$) | $3$ | $4$ | $47$ | $188k$ | $4k - 3$ ($r=3$) |
| $D_{3,3}$ (double star) | $4$ | $3$ | $65$ | $195k$ | $3k - 2$ |
| $S_{2,2,2,2}$ ($4$-spider) | $4$ | $3$ | $66$ | $198k$ | $3k - 2$ |
| $D_{4,4}$ (double star) | $5$ | $4$ | $88$ | $352k$ | $4k - 3$ |
| $2 P_3$ (disjoint paths) | $2$ | $3$ | $23$ | $69k$ | $3k + 11$ ($r=3$, Prop. 1.2(1)) |

*Table 2: Uniformity-independent linear upper bounds valid for every $r \ge 3$ and $k \ge k_0(r, T)$, combining Proposition 5.1 and Lemma 5.2 for $r \ge A_{\mathrm{unif}}(T)$ with the asymptotic Turán density (1.3) for $3 \le r \le A_{\mathrm{unif}}(T) - 1$. Lower bounds hold for all $r \ge 3$ unless noted.*

---

## 2. Sharp Fullness Threshold, Core Extraction, and Core-System Embedding

For an $r$-graph $\mathcal{H}$ on vertex set $V$, its **shadow** is $\partial \mathcal{H} := \{S \in \binom{V}{r - 1} : \exists e \in \mathcal{H},\, S \subset e\}$, and for $S \in \partial \mathcal{H}$ we write $d_{\mathcal{H}}(S) := |\{v \in V \setminus S : S \cup \{v\} \in \mathcal{H}\}|$. An $r$-graph $\mathcal{G}$ is **$d$-full** if $d_{\mathcal{G}}(S) \ge d$ for every $S \in \partial \mathcal{G}$ (compare the fullness-deletion method of Kostochka–Mubayi–Verstraëte `[KMV17]`).

**Lemma 2.1 (Sharp fullness threshold for linear forests).** *Let $r \ge 3$ and let $T$ be a finite forest without isolated vertices with $\ell \ge 2$ edges and $c \ge 1$ components. Set $d_T := |V(T^{(r)})| - r = (\ell - 1)(r - 1) + c - 1$.*
1. *Every non-empty $(d_T + 1)$-full $r$-graph $\mathcal{G}$ contains a copy of $T^{(r)}$.*
2. *This threshold is sharp to the single integer: $K_{|V(T^{(r)})| - 1}^{(r)}$ is $d_T$-full and $T^{(r)}$-free.*

*Proof.* Part (2) is immediate because $|V(K_{|V(T^{(r)})| - 1}^{(r)})| = |V(T^{(r)})| - 1 < |V(T^{(r)})|$ and every $(r - 1)$-subset of $K_{|V(T^{(r)})| - 1}^{(r)}$ has degree $(|V(T^{(r)})| - 1) - (r - 1) = d_T$.

For Part (1), order the edges of $T$ as $e_1, \dots, e_\ell$ so that for each $2 \le j \le \ell$, the edge $e_j$ intersects $\bigcup_{i = 1}^{j - 1} e_i$ in either $0$ vertices (starting a new connected component of $T$) or $1$ vertex $u_j$ (attaching to a previously placed component). We inductively construct edges $f_1, \dots, f_\ell \in \mathcal{G}$ realizing $T^{(r)}$, letting $U_j := \bigcup_{i = 1}^j f_i$.

- *Base step ($j = 1$):* Since $\mathcal{G}$ is non-empty, pick any $f_1 \in \mathcal{G}$ and set $U_1 := f_1$.
- *Inductive step ($j \ge 2$):* Suppose $f_1, \dots, f_{j - 1} \in \mathcal{G}$ realize the subforest $\{e_1, \dots, e_{j - 1}\}^{(r)}$.
  - *Subcase A ($e_j$ attaches at a vertex $u_j$ already mapped to $a_j \in f_i$ for some $i < j$):* Adding $e_j$ increases the vertex count of the expansion by $r - 1$, so $|U_{j - 1}| \le |V(T^{(r)})| - (r - 1) = d_T + 1$. Write $f_i = \{a_j, x_1, \dots, x_{r - 1}\}$ and set $h^{(0)} := f_i$. For $m = 1, \dots, r - 1$, let $S^{(m)} := h^{(m - 1)} \setminus \{x_m\} \in \partial \mathcal{G}$. Because $a_j \in S^{(m)} \cap U_{j - 1}$, the set of forbidden vertices outside $S^{(m)}$ satisfies
    $$|(U_{j - 1} \cup S^{(m)}) \setminus S^{(m)}| = |U_{j - 1} \setminus S^{(m)}| \le |U_{j - 1}| - 1 \le d_T < d_T + 1.$$
    By $(d_T + 1)$-fullness, there exists $y_m \notin U_{j - 1} \cup S^{(m)}$ such that $h^{(m)} := S^{(m)} \cup \{y_m\} \in \mathcal{G}$. After $r - 1$ swaps, $f_j := h^{(r - 1)} = \{a_j, y_1, \dots, y_{r - 1}\} \in \mathcal{G}$ satisfies $f_j \cap U_{j - 1} = \{a_j\}$.
  - *Subcase B ($e_j$ starts a new connected component of $T$):* Adding $e_j$ increases the vertex count by $r$, so $|U_{j - 1}| \le |V(T^{(r)})| - r = d_T$. Write $f_1 = \{x_1, \dots, x_r\}$ and set $h^{(0)} := f_1$. For $m = 1, \dots, r$, let $S^{(m)} := h^{(m - 1)} \setminus \{x_m\} \in \partial \mathcal{G}$. Then $|U_{j - 1} \setminus S^{(m)}| \le |U_{j - 1}| \le d_T < d_T + 1$, so by $(d_T + 1)$-fullness there exists $y_m \notin U_{j - 1} \cup S^{(m)}$ with $h^{(m)} := S^{(m)} \cup \{y_m\} \in \mathcal{G}$. After $r$ swaps, $f_j := h^{(r)} = \{y_1, \dots, y_r\} \in \mathcal{G}$ satisfies $f_j \cap U_{j - 1} = \emptyset$.

At $j = \ell$, $\{f_1, \dots, f_\ell\}$ is an exact copy of $T^{(r)}$ in $\mathcal{G}$. $\square$

**Corollary 2.2 (Shadow lower bound).** *Let $r \ge 3$ and $T$ be as in Lemma 2.1. Every $T^{(r)}$-free $r$-graph $\mathcal{H}$ satisfies*
$$|\partial \mathcal{H}| \ge \frac{|\mathcal{H}|}{d_T}.$$

*Proof.* Iteratively delete any $S \in \partial \mathcal{H}$ with $d_{\mathcal{H}}(S) \le d_T$ together with all incident edges of $\mathcal{H}$. By Lemma 2.1, the procedure terminates at the empty hypergraph (otherwise the remainder would be non-empty and $(d_T + 1)$-full, containing $T^{(r)}$). Each step removes at least one distinct element of $\partial \mathcal{H}$ and at most $d_T$ edges of $\mathcal{H}$, so $|\mathcal{H}| \le d_T |\partial \mathcal{H}|$. $\square$

We next record the standard minimum-degree core extraction lemma (compare `[LPR18, Fact 5]`).

**Lemma 2.3 (Core extraction).** *Let $s \ge 2$ and $N_0 \ge s$ be integers, let $\mathcal{F}$ be an $s$-graph on at most $N_0$ vertices, and let $\gamma \in (0, 1]$. If $|\mathcal{F}| > N_0 \gamma \binom{N_0 - 1}{s - 1}$, then iteratively deleting vertices of degree $< \gamma \binom{N_0 - 1}{s - 1}$ terminates at a non-empty subhypergraph $\mathcal{F}' \subseteq \mathcal{F}$ whose non-isolated vertex set $V(\mathcal{F}')$ satisfies:*
1. $\deg_{\mathcal{F}'}(v) \ge \gamma \binom{N_0 - 1}{s - 1}$ *for every $v \in V(\mathcal{F}')$, and*
2. $|V(\mathcal{F}')| \ge \gamma^{\frac{1}{s - 1}} (N_0 - 1) + 1$.

*Proof.* At most $N_0$ vertices are deleted, removing strictly fewer than $N_0 \gamma \binom{N_0 - 1}{s - 1} < |\mathcal{F}|$ edges in total, so $\mathcal{F}'$ is non-empty and satisfies (1). Pick $v \in V(\mathcal{F}')$ and set $m := |V(\mathcal{F}')| - 1 \le N_0 - 1$. Since $(m - j)(N_0 - 1) \le m(N_0 - 1 - j)$ for $0 \le j \le m \le N_0 - 1$,
$$\gamma \binom{N_0 - 1}{s - 1} \le \deg_{\mathcal{F}'}(v) \le \binom{m}{s - 1} = \binom{N_0 - 1}{s - 1} \prod_{j = 0}^{s - 2} \frac{m - j}{N_0 - 1 - j} \le \binom{N_0 - 1}{s - 1} \left(\frac{m}{N_0 - 1}\right)^{s - 1}.$$
Taking $(s - 1)$-th roots yields (2). $\square$

The following unified lemma embeds the $(r - 1)$-expansion of any forest $F$ into a prescribed system of $(r - 1)$-graph cores for **every** $r \ge 3$ (including $r = 3$, where $F^{(2)} = F$).

**Lemma 2.4 (Multicolored core-system embedding of linear forests).** *Let $r \ge 3$ and let $F$ be a finite simple graph forest without isolated vertices having $\ell_F = e(F) \ge 1$ edges and maximum degree $D := \Delta(F) \ge 1$. Suppose each edge $e \in E(F)$ is assigned an $(r - 1)$-graph $G_e$ (repetitions allowed) on a common ground set $U$ with $|U| \le n - 1$, where $V(G_e) \subseteq U$ denotes the non-isolated vertex support of $G_e$, such that for every $e \in E(F)$:*
1. $\delta(G_e) \ge \gamma \binom{n - 2}{r - 2}$, and
2. $|V(G_e)| \ge \theta(n - 2) + 1$, where $\theta := \gamma^{\frac{1}{r - 2}} \in (0, 1]$ satisfies
   $$\theta > \frac{D - 1}{D} \qquad \text{(equivalently, } \gamma > \left(\frac{D - 1}{D}\right)^{r - 2} \text{, with } 0^{r - 2} = 0 \text{ when } D = 1\text{)}.$$

*Then there exists $n_{\mathrm{emb}} = n_{\mathrm{emb}}(r, \ell_F, D, \gamma)$ such that for all $n \ge n_{\mathrm{emb}}$, $U$ contains a copy of $F^{(r - 1)}$ in which every edge $e \in E(F)$ is realized by an edge $f_e \in G_e$.*

*Proof.* Root each connected component of $F$ at a **leaf** (a vertex of degree $1$). Order the edges of $F$ as $e_1, \dots, e_{\ell_F}$ in parent-before-child order within each component, writing each $e_j = \{p_j, c_j\}$ where $p_j$ is the parent endpoint and $c_j$ is the child endpoint. We inductively embed $e_1, \dots, e_{\ell_F}$ as edges $f_1, \dots, f_{\ell_F}$ ($f_j \in G_{e_j}$) while maintaining a used vertex set $B_j := \bigcup_{i < j} f_i$ (so $|B_j| < \ell_F r$) and the invariant that every already-placed vertex $u$ that still serves as parent of a future edge $e_a$ ($a \ge j$) lies in $V(G_{e_a})$.

At step $j \in \{1, \dots, \ell_F\}$:
- If $e_j$ starts a new connected component of $F$, then $p_j$ is a leaf incident only to $e_j$. Since $|V(G_{e_j})| \ge \theta(n - 2) + 1 > |B_j|$ for $n \ge n_{\mathrm{emb}}$, choose any $w_j \in V(G_{e_j}) \setminus B_j$ as the image of $p_j$, and set $B'_j := B_j \cup \{w_j\}$.
- Otherwise, $p_j$ has already been embedded at a vertex $w_j \in B_j$, and by the inductive invariant $w_j \in V(G_{e_j})$; set $B'_j := B_j$.

Let $q_j := d_F(c_j) - 1 \le D - 1$ be the number of child edges $e_{a_1}, \dots, e_{a_{q_j}}$ of $c_j$ in $F$.
- *Case $q_j = 0$ ($c_j$ is a leaf):* The number of edges of $G_{e_j}$ through $w_j$ intersecting $B'_j \setminus \{w_j\}$ is at most $|B'_j| \binom{n - 3}{r - 3}$ (interpreting $\binom{n - 3}{0} = 1$ when $r = 3$), which is $O_{r, \ell_F}(n^{r - 3}) < \gamma \binom{n - 2}{r - 2} \le \deg_{G_{e_j}}(w_j)$ for $n \ge n_{\mathrm{emb}}$. Pick any $f_j \in G_{e_j}$ with $f_j \cap B'_j = \{w_j\}$, map $c_j$ to any vertex of $f_j \setminus \{w_j\}$, and set $B_{j + 1} := B'_j \cup f_j$.
- *Case $q_j \ge 1$ (hence $D \ge 2$):* Define the target intersection $T_j := \bigcap_{b = 1}^{q_j} V(G_{e_{a_b}}) \subseteq U$. Because $|U| \le n - 1$ and each $|V(G_{e_{a_b}})| \ge \theta(n - 2) + 1$,
  $$|U \setminus T_j| \le \sum_{b = 1}^{q_j} |U \setminus V(G_{e_{a_b}})| \le q_j\bigl((n - 1) - \theta(n - 2) - 1\bigr) \le (D - 1)(1 - \theta)(n - 2).$$
  We require an edge $f_j \in G_{e_j}$ containing $w_j$ such that (i) $f_j \cap B'_j = \{w_j\}$ and (ii) $f_j \cap (T_j \setminus B'_j) \ne \emptyset$. At most $|B'_j| \binom{n - 3}{r - 3}$ edges of $G_{e_j}$ through $w_j$ violate (i). Every $(r - 1)$-subset $f \subseteq U$ containing $w_j$ that satisfies (i) and violates (ii) satisfies $f \setminus \{w_j\} \subseteq U \setminus T_j$. Since $\theta > (D - 1)/D$ implies $(D - 1)(1 - \theta) < \theta \le 1$, we have $b := |U \setminus T_j| \le n - 2$, and therefore (using $\binom{b}{s} \le (b/N)^s \binom{N}{s}$ for $0 \le b \le N$) the number of $(r - 1)$-subsets through $w_j$ satisfying (i) and violating (ii) is at most
  $$\binom{|U \setminus T_j|}{r - 2} \le \bigl((D - 1)(1 - \theta)\bigr)^{r - 2} \binom{n - 2}{r - 2}.$$
  Because $(D - 1)(1 - \theta) < \theta$, the gap $\bigl(\theta^{r - 2} - ((D - 1)(1 - \theta))^{r - 2}\bigr)\binom{n - 2}{r - 2} = \Omega_{r, D, \theta}(n^{r - 2})$ strictly exceeds $|B'_j| \binom{n - 3}{r - 3} = O_{r, \ell_F}(n^{r - 3})$ for all $n \ge n_{\mathrm{emb}}$. Hence a valid $f_j \in G_{e_j}$ exists. Map $c_j$ to any vertex in $f_j \cap (T_j \setminus B'_j)$ (preserving the invariant for all child edges $e_{a_1}, \dots, e_{a_{q_j}}$) and set $B_{j + 1} := B'_j \cup f_j$.

After step $\ell_F$, $\{f_1, \dots, f_{\ell_F}\}$ is an exact copy of $F^{(r - 1)}$ in $U$ with $f_j \in G_{e_j}$ for every $j$. $\square$

---

## 3. High Density and Bounded Maximum Degree Force $T^{(r)}$

**Proposition 3.1.** *Let $r \ge 3$, and let $T$ be a finite forest without isolated vertices with $\ell \ge 2$ edges, $c \ge 1$ components, and $\Delta = \Delta(T) \ge 2$. Set $d_T := (\ell - 1)(r - 1) + c - 1$. Suppose positive reals $D_\alpha, D_\beta$ satisfy:*
- **(E2):** $6 \ell r d_T D_\beta < D_\alpha$,
- **(E3):** $\gamma := \frac{D_\alpha}{6 \ell r (r - 1) d_T} > \left(\frac{\Delta - 1}{\Delta}\right)^{r - 2}$, and $\gamma \le 1$.

*Then there exists $n_0 = n_0(r, T, D_\alpha, D_\beta)$ such that every $r$-graph $\mathcal{H}$ on $n \ge n_0$ vertices with $|\mathcal{H}| \ge D_\alpha \binom{n - 1}{r - 1}$ and $\Delta(\mathcal{H}) < D_\beta \binom{n - 1}{r - 1}$ contains a copy of $T^{(r)}$.*

*Proof.* Suppose for contradiction that $\mathcal{H}$ is $T^{(r)}$-free. By Corollary 2.2, $|\partial \mathcal{H}| \ge \frac{D_\alpha}{d_T} \binom{n - 1}{r - 1}$. For each $f \in \partial \mathcal{H}$, fix one witness vertex $v_f \in V(\mathcal{H}) \setminus f$ such that $f \cup \{v_f\} \in \mathcal{H}$.

**Step 1 (Random bipartition).** Form a random partition $V(\mathcal{H}) = U_1 \sqcup U_2$ by placing each vertex independently into $U_1$ with probability $1/r$ and into $U_2$ with probability $1 - 1/r$. Call $f \in \partial \mathcal{H}$ *proper* if $f \subseteq U_2$ and $v_f \in U_1$. For every $r \ge 2$,
$$\mathbb{P}(f \text{ is proper}) = \frac{1}{r}\left(1 - \frac{1}{r}\right)^{r - 1} = \frac{1}{r}\left(1 + \frac{1}{r - 1}\right)^{-(r - 1)} > \frac{1}{e r} > \frac{1}{3r}.$$
Hence there exists a bipartition $V(\mathcal{H}) = U_1 \sqcup U_2$ whose $(r - 1)$-graph $\mathcal{C} \subseteq \binom{U_2}{r - 1}$ of proper sets satisfies
$$|\mathcal{C}| \ge S \binom{n - 1}{r - 1}, \qquad S := \frac{D_\alpha}{3 r d_T}.$$
In particular, $U_1 \ne \emptyset$ (as $|\mathcal{C}| > 0$), so $|U_2| \le n - 1$.

**Step 2 (Deterministic balanced $\ell$-partition of $U_1$).** Partition $U_1 = W_1 \sqcup \dots \sqcup W_\ell$ greedily: initialize $W_1 = \dots = W_\ell = \emptyset$ and process each $v \in U_1$ one by one, assigning $v$ to a part $W_i$ minimizing the current size of $\mathcal{C}(W_i) := \{f \in \mathcal{C} : v_f \in W_i\}$. Each $v \in U_1$ contributes at most $\deg_{\mathcal{H}}(v) \le \Delta(\mathcal{H}) < D_\beta \binom{n - 1}{r - 1}$ edges to $\mathcal{C}$, so by induction at termination
$$\max_{1 \le i \le \ell} |\mathcal{C}(W_i)| - \min_{1 \le i \le \ell} |\mathcal{C}(W_i)| < D_\beta \binom{n - 1}{r - 1}.$$
Because $\sum_{i = 1}^\ell |\mathcal{C}(W_i)| = |\mathcal{C}| \ge S \binom{n - 1}{r - 1}$ and **(E2)** gives $D_\beta < \frac{D_\alpha}{6 \ell r d_T} = \frac{S}{2\ell}$, every part $\mathcal{C}_i := \mathcal{C}(W_i)$ ($1 \le i \le \ell$) satisfies
$$|\mathcal{C}_i| > \left(\frac{S}{\ell} - \frac{\ell - 1}{\ell} D_\beta\right)\binom{n - 1}{r - 1} > \left(\frac{S}{\ell} - D_\beta\right)\binom{n - 1}{r - 1} > \frac{S}{2\ell}\binom{n - 1}{r - 1}.$$

**Step 3 (Core extraction).** By definition $\gamma = \frac{S}{2\ell(r - 1)} \in (0, 1]$. For every $i \in \{1, \dots, \ell\}$,
$$|\mathcal{C}_i| > \frac{S}{2\ell}\binom{n - 1}{r - 1} = \frac{S}{2\ell} \cdot \frac{n - 1}{r - 1}\binom{n - 2}{r - 2} = (n - 1)\gamma \binom{n - 2}{r - 2}.$$
Since $|U_2| \le n - 1$, applying Lemma 2.3 ($s = r - 1 \ge 2$, $N_0 = n - 1$) to each $\mathcal{C}_i$ yields a non-empty $(r - 1)$-graph core $G_i \subseteq \mathcal{C}_i$ on $U_2$ with $\delta(G_i) \ge \gamma \binom{n - 2}{r - 2}$ and $|V(G_i)| \ge \gamma^{\frac{1}{r - 2}}(n - 2) + 1$.

**Step 4 (Shadow embedding and lifting).** Label the edges of $T$ as $e_1, \dots, e_\ell$ and assign $G_{e_i} := G_i$ to edge $e_i$. By **(E3)**, $\gamma^{\frac{1}{r - 2}} > (\Delta - 1)/\Delta$. Applying Lemma 2.4 with $F = T$ and $U = U_2$ yields (for $n \ge n_0$) a copy $\{f_1, \dots, f_\ell\}$ of $T^{(r - 1)}$ in $U_2$ with $f_i \in G_i \subseteq \mathcal{C}_i$. Lifting each $f_i$ by its witness $v_{f_i} \in W_i \subset U_1$ produces edges $f_i \cup \{v_{f_i}\} \in \mathcal{H}$ ($1 \le i \le \ell$). Because $W_1, \dots, W_\ell$ are pairwise disjoint and disjoint from $U_2$, the lifted edges form an exact copy of $T^{(r)}$ in $\mathcal{H}$, a contradiction. $\square$

---

## 4. Turán-Free Multi-Hub Extraction and Tightness Barrier

**Proposition 4.1 (Multi-hub extraction).** *Let $r \ge 3$, and let $T$ be a finite forest without isolated vertices having $\ell \ge 2$ edges, $c \ge 1$ components, $\Delta = \Delta(T) \ge 2$, $\sigma(T) = t + 1 \ge 2$, and residual maximum degree $\Delta^* = \Delta^*(T) \le \Delta$. Suppose $D_\alpha, D_\beta > 0$ satisfy **(E2)**, **(E3)**, $\gamma = \frac{D_\alpha}{6\ell r(r - 1)d_T} \le 1$, and*
- **(E4):** $\left(\frac{\Delta^* - 1}{\Delta^*}\right)^{r - 2} < \frac{D_\beta}{r - 1} < 1$ *(with $0^{r - 2} = 0$ if $\Delta^* = 1$).*

*Then there exists $n_1 = n_1(r, T, D_\alpha, D_\beta)$ such that every $T^{(r)}$-free $r$-graph $\mathcal{H}$ on $n \ge n_1$ vertices contains a hub set $S \subseteq V(\mathcal{H})$ of size $|S| \le t$ such that*
$$|\mathcal{H} - S| < D_\alpha \binom{n - 1}{r - 1}.$$

*Proof.* Initialize $S_0 := \emptyset$. Inductively for $j = 0, 1, \dots$, while $|\mathcal{H} - S_j| \ge D_\alpha \binom{n - 1}{r - 1}$, the induced subhypergraph $\mathcal{H}' := \mathcal{H} - S_j$ on $n' := n - j$ vertices satisfies $|\mathcal{H}'| \ge D_\alpha \binom{n' - 1}{r - 1}$. Assuming $n - t \ge n_0(r, T, D_\alpha, D_\beta)$ from Proposition 3.1, $\mathcal{H}'$ cannot satisfy $\Delta(\mathcal{H}') < D_\beta \binom{n' - 1}{r - 1}$ (else $\mathcal{H}'$ contains $T^{(r)}$). Hence there exists $v_{j + 1} \in V(\mathcal{H}) \setminus S_j$ with $\deg_{\mathcal{H} - S_j}(v_{j + 1}) \ge D_\beta \binom{n - j - 1}{r - 1}$. Set $S_{j + 1} := S_j \cup \{v_{j + 1}\}$.

We prove that this peeling stops at some $j \le t$. Suppose for contradiction that it reaches $j = t + 1$, yielding $t + 1$ distinct hubs $H := \{v_1, \dots, v_{t + 1}\}$. Set $U := V(\mathcal{H}) \setminus H$ (so $|U| = n - t - 1 \le n - 1$). For each $i \in \{1, \dots, t + 1\}$, define the restricted link $(r - 1)$-graph
$$L_i := \left\{f \in \binom{U}{r - 1} : f \cup \{v_i\} \in \mathcal{H}\right\}.$$
At most $(t + 1 - i)\binom{n - 2}{r - 2}$ edges of $\mathcal{H} - S_{i - 1}$ containing $v_i$ intersect $\{v_{i + 1}, \dots, v_{t + 1}\}$, so
$$|L_i| \ge D_\beta \binom{n - t - 1}{r - 1} - t \binom{n - 2}{r - 2} = \bigl(D_\beta - o_{r,T}(1)\bigr)\frac{n - 1}{r - 1}\binom{n - 2}{r - 2}.$$
By **(E4)**, setting $\eta_F := \frac{1}{2}\left(\frac{D_\beta}{r - 1} + \left(\frac{\Delta^* - 1}{\Delta^*}\right)^{r - 2}\right)$ gives $\left(\frac{\Delta^* - 1}{\Delta^*}\right)^{r - 2} < \eta_F < \frac{D_\beta}{r - 1} < 1$. For $n \ge n_1$, every $L_i$ satisfies $|L_i| > (n - 1)\eta_F \binom{n - 2}{r - 2}$. Applying Lemma 2.3 ($s = r - 1 \ge 2$, $N_0 = n - 1$) to each $L_i$ produces non-empty $(r - 1)$-graph cores $F_1, \dots, F_{t + 1}$ on $U$ with $\delta(F_i) \ge \eta_F \binom{n - 2}{r - 2}$ and $|V(F_i)| \ge \eta_F^{\frac{1}{r - 2}}(n - 2) + 1$.

Now choose an independent set $I \subseteq V(T)$ achieving both $\sigma(T) = \ell - \sum_{x \in I}(d_T(x) - 1) = t + 1$ and $\Delta^*(T) = \max(\{1\} \cup \{d_T(w) : w \in V(T) \setminus I\})$. Let $X = \{x_1, \dots, x_{t + 1}\} \subseteq V(T^{(r)})$ be the corresponding optimal cross-cut of $T^{(r)}$, consisting of $I$ together with one expansion vertex from each edge of $T$ not incident to $I$. Every **expanded** edge $\tilde{e}_0 \in E(T^{(r)})$ corresponding to $e \in E(T)$ meets $X$ in a unique vertex $x_{h(e)}$ ($h(e) \in \{1, \dots, t + 1\}$; note that $e$ itself misses $X$ when $x_{h(e)}$ is an expansion vertex of $\tilde{e}_0$). Construct the **split graph forest** $F$ from $T$ by splitting each vertex $x \in I$ into $d_T(x)$ distinct pendant leaves (one for each edge of $T$ incident to $x$). Observe:
1. $F$ is a finite simple graph forest without isolated vertices having $e(F) = \ell$ edges;
2. every vertex $w \in V(T) \setminus I$ preserves its degree $d_F(w) = d_T(w)$, while every split leaf has degree $1$, so $\Delta(F) = \Delta^*(T)$;
3. assigning each edge $e \in E(F)$ the core $G_e := F_{h(e)}$, Lemma 2.4 embeds $F^{(r - 1)}$ into $U$ as $\{f_e : e \in E(F)\}$ with $f_e \in F_{h(e)}$ (for $n \ge n_1$), because $\eta_F > ((\Delta^* - 1)/\Delta^*)^{r - 2}$.

Lift each $f_e$ via the hub $v_{h(e)} \in H$ to obtain $\tilde{e} := f_e \cup \{v_{h(e)}\} \in \mathcal{H}$. For any two distinct edges $e_1, e_2 \in E(T)$:
- If $h(e_1) = h(e_2) = i$, then $x_i \in I$ and $e_1, e_2$ meet at $x_i$ in $T$ (and nowhere else, as $T$ is a forest). Because $x_i$ was split in $F$, $e_1$ and $e_2$ are vertex-disjoint in $F$, so $f_{e_1} \cap f_{e_2} = \emptyset$ and $\tilde{e}_1 \cap \tilde{e}_2 = \{v_i\}$.
- If $h(e_1) \ne h(e_2)$, then $v_{h(e_1)} \ne v_{h(e_2)}$ both lie outside $U$, so $\tilde{e}_1 \cap \tilde{e}_2 = f_{e_1} \cap f_{e_2}$, which is a singleton precisely when $e_1, e_2$ share a vertex in $V(T) \setminus I$, and empty otherwise.

Thus $\{\tilde{e} : e \in E(T)\}$ is an exact copy of $T^{(r)}$ in $\mathcal{H}$, a contradiction. Hence the peeling halts with $|S| \le t$ and $|\mathcal{H} - S| < D_\alpha \binom{n - 1}{r - 1}$. $\square$

Writing $q := 1 - 1/\Delta^*(T)$, Proposition 4.1 requires normalized core minimum degree exceeding $q^{r - 2}$ (via the hub-degree bound $D_\beta / (r - 1) > q^{r - 2}$ in **(E4)**, which includes the factor $r - 1$ from passing from link edges to minimum degree). The next construction shows that this exponential rate $q = 1 - 1/\Delta^*$ cannot be improved in general:

**Proposition 4.2 (Tightness of the multi-hub core exponential rate).** *For every integer $b \ge 2$, every uniformity $r \ge 3$, and every $n \ge (b + 1)(r + 1)$, there exists a $D_{b,b}^{(r)}$-free $r$-graph $\mathcal{H}$ on $n$ vertices containing $\sigma(D_{b,b}) = b + 1$ hubs $v_1, \dots, v_{b + 1}$ whose raw hub-link densities each satisfy*
$$\deg_{\mathcal{H}}(v_i) \ge \binom{\lfloor \frac{b}{b + 1}(n - b - 1) \rfloor}{r - 1} = \left(\left(1 - \frac{1}{\Delta(D_{b,b})}\right)^{r - 1} - O_{r,b}\left(\frac{1}{n}\right)\right)\binom{n - 1}{r - 1},$$
*and whose complete link $(r - 1)$-graphs $L_i$ simultaneously attain normalized minimum degree*
$$\delta(L_i) \ge \binom{\lfloor \frac{b}{b + 1}(n - b - 1) \rfloor - 1}{r - 2} = \left(\left(1 - \frac{1}{\Delta(D_{b,b})}\right)^{r - 2} - O_{r,b}\left(\frac{1}{n}\right)\right)\binom{n - 2}{r - 2}.$$

*Proof.* Let $H := \{v_1, \dots, v_{b + 1}\}$, set $m := n - b - 1$, and partition $[n] \setminus H = Z_1 \sqcup \dots \sqcup Z_{b + 1}$ as equitably as possible, so $|Z_i| \in \{\lfloor m/(b + 1) \rfloor, \lceil m/(b + 1) \rceil\}$. Define
$$\mathcal{H} := \bigcup_{i = 1}^{b + 1} \left\{\{v_i\} \cup f : f \in \binom{([n] \setminus H) \setminus Z_i}{r - 1}\right\}.$$
Because $m - |Z_i| \ge m - \lceil m/(b + 1) \rceil = \lfloor \frac{b}{b + 1} m \rfloor$ and $\Delta(D_{b,b}) = b + 1$, every hub satisfies the stated degree lower bound (with equality for all hubs whenever $(b + 1) \mid m$). Suppose for contradiction that $\mathcal{H}$ contains a copy $K$ of $D_{b,b}^{(r)}$, with central edge $e_0$ joining centers $u, v$, $b$ leaf edges $e_1, \dots, e_b$ at $u$, and $b$ leaf edges $e'_1, \dots, e'_b$ at $v$. Since every edge of $\mathcal{H}$ meets $H$ in exactly one vertex, $X := H \cap V(K)$ is a $1$-cross-cut of $K \cong D_{b,b}^{(r)}$ of size $|X| \le |H| = b + 1 = \sigma(D_{b,b})$, forcing $X = H$. Since $u, v \in e_0$, at most one of $u, v$ lies in $X$:
- If $u \notin X$ and $v \notin X$, then every vertex of $X$ has degree $1$ in $K$, forcing $|X| \ge e(D_{b,b}) = 2b + 1 > b + 1$, a contradiction.
- Otherwise, without loss of generality $u \in X$ and $v \notin X$. Then $u$ covers $e_0, e_1, \dots, e_b$, while the $b$ leaf edges $e'_1, \dots, e'_b$ at $v$ are pairwise disjoint outside $\{v\}$ and therefore contain the $b$ distinct vertices of $X \setminus \{u\}$. Consequently, the $b + 1$ edges $e_0, e'_1, \dots, e'_b$ incident to $v$ meet $H$ in all $b + 1$ hubs $v_1, \dots, v_{b + 1}$. Hence $v \in \bigcap_{i = 1}^{b + 1} (([n] \setminus H) \setminus Z_i) = \emptyset$, a contradiction. $\square$

---

## 5. Proofs of Theorems 1.3 and 1.4

### 5.1 Reduction to Master Inequality ($\mathrm{M}_T$)

**Proposition 5.1 (Master criterion).** *Let $r \ge 3$, let $T$ be a finite forest without isolated vertices having $\ell \ge 2$ edges, $c \ge 1$ components, $\Delta = \Delta(T) \ge 2$, and $\sigma(T) = t + 1 \ge 2$, and let $A > \Delta$ be a real number. If Master Inequality ($\mathrm{M}_T$) holds, namely*
$$6 \ell r^2 (r - 1) d_T(r) \left(\frac{\Delta - 1}{\Delta}\right)^{r - 2} < (A - 1) t \left(1 - \frac{1}{A}\right)^{r - 1}, \tag{$\mathrm{M}_T$}$$
*then there exist rationals $D_\alpha, D_\beta > 0$ satisfying **(E2)**, **(E3)**, **(E4)**, $\gamma = \frac{D_\alpha}{6\ell r(r - 1)d_T(r)} < 1$, $\frac{D_\beta}{r - 1} < 1$, and*
- **(E1):** $D_\alpha < \frac{(A - 1) t}{r}\left(1 - \frac{1}{A}\right)^{r - 1}$.

*Consequently, for all sufficiently large $k \ge k_0(r, T, A)$,*
$$R_k(T^{(r)}) \le \lfloor A t k \rfloor.$$

*Proof.* Dividing ($\mathrm{M}_T$) by $r$ yields $6 \ell r (r - 1) d_T(r) \left(\frac{\Delta - 1}{\Delta}\right)^{r - 2} < \frac{(A - 1) t}{r}\left(1 - \frac{1}{A}\right)^{r - 1}$. Because $r \ge 3$ and $\Delta \ge 2$, we have $0 < \left(\frac{\Delta - 1}{\Delta}\right)^{r - 2} < 1$. Choose a rational $\delta > 0$ small enough that
$$(1 + \delta)\, 6 \ell r (r - 1) d_T(r) \left(\frac{\Delta - 1}{\Delta}\right)^{r - 2} < \frac{(A - 1) t}{r}\left(1 - \frac{1}{A}\right)^{r - 1} \qquad \text{and} \qquad (1 + \delta)\left(\frac{\Delta - 1}{\Delta}\right)^{r - 2} < 1,$$
and set
$$D_\alpha := (1 + \delta)\, 6 \ell r (r - 1) d_T(r) \left(\frac{\Delta - 1}{\Delta}\right)^{r - 2}, \qquad D_\beta := \left(1 + \frac{\delta}{2}\right)(r - 1)\left(\frac{\Delta - 1}{\Delta}\right)^{r - 2}.$$
Then **(E1)** and **(E3)** with $\gamma = (1 + \delta)\left(\frac{\Delta - 1}{\Delta}\right)^{r - 2} < 1$ hold immediately; **(E2)** holds because $\frac{D_\alpha}{6 \ell r d_T(r) D_\beta} = \frac{1 + \delta}{1 + \delta/2} > 1$; and **(E4)** holds because $\Delta^* \le \Delta$ implies $\left(\frac{\Delta^* - 1}{\Delta^*}\right)^{r - 2} \le \left(\frac{\Delta - 1}{\Delta}\right)^{r - 2} < \frac{D_\beta}{r - 1} = \left(1 + \frac{\delta}{2}\right)\left(\frac{\Delta - 1}{\Delta}\right)^{r - 2} < 1$.

Now set $N := \lfloor A t k \rfloor$ and suppose for contradiction that $K_N^{(r)}$ admits a $k$-coloring into $T^{(r)}$-free color classes $\mathcal{H}_1, \dots, \mathcal{H}_k$. For $k$ large enough that $N \ge n_1(r, T, D_\alpha, D_\beta)$, Proposition 4.1 gives for each $c \in [k]$ a hub set $S_c$ of size $|S_c| \le t$ with $|\mathcal{H}_c - S_c| < D_\alpha \binom{N - 1}{r - 1}$. Let $R := \bigcup_{c = 1}^k S_c$ ($|R| \le t k$) and $W := [N] \setminus R$, so $|W| \ge N - t k \ge (A - 1) t k - 1$. Every edge in $\binom{W}{r}$ lies in $\mathcal{H}_c - S_c$ for its color $c$, so
$$\binom{|W|}{r} = \sum_{c = 1}^k |\mathcal{H}_c[W]| \le \sum_{c = 1}^k |\mathcal{H}_c - S_c| < k D_\alpha \binom{N - 1}{r - 1}.$$
On the other hand, as $k \to \infty$ (with $|W|/N \ge 1 - \frac{1}{A} - O(1/k)$),
$$\frac{\binom{|W|}{r}}{k \binom{N - 1}{r - 1}} = \frac{|W|}{r k} \prod_{j = 1}^{r - 1} \frac{|W| - j}{N - j} \ge \frac{(A - 1) t}{r}\left(1 - \frac{1}{A}\right)^{r - 1} - o_{r,T,A}(1),$$
contradicting **(E1)** for all sufficiently large $k \ge k_0(r, T, A)$. $\square$

### 5.2 Exact Monotonicity in $r$ and Proof of Theorem 1.3

**Lemma 5.2 (Monotonicity of ($\mathrm{M}_T$) in $r$).** *Rewrite Master Inequality ($\mathrm{M}_T$) as*
$$\frac{6 \ell}{(A - 1) t} < \Phi_{A, \Delta, \ell, c}(r) := \frac{\left(1 - \frac{1}{A}\right)^{r - 1}\left(\frac{\Delta}{\Delta - 1}\right)^{r - 2}}{r^2 (r - 1) d_T(r)}. \tag{5.1}$$
1. *For every real $A > \Delta \ge 2$ and every integer $r \ge r_{\mathrm{mono}}(A, \Delta) := \left\lfloor \frac{2(2A\Delta - A - \Delta)}{A - \Delta} \right\rfloor + 1$, we have $\Phi_{A, \Delta, \ell, c}(r + 1) > \Phi_{A, \Delta, \ell, c}(r)$.*
2. *For every integer $\Delta \ge 2$ and every integer $A \ge 5\Delta - 2$, we have $\Phi_{A, \Delta, \ell, c}(r + 1) > \Phi_{A, \Delta, \ell, c}(r)$ for every integer $r \ge A$.*

*Proof.* Set $\lambda_{A,\Delta} := \frac{1 - 1/A}{1 - 1/\Delta} = \frac{\Delta(A - 1)}{A(\Delta - 1)} > 1$. For every $r \ge 2$, because $\ell \ge 2$ and $c \ge 1$,
$$\frac{d_T(r + 1)}{d_T(r)} = \frac{(\ell - 1) r + c - 1}{(\ell - 1)(r - 1) + c - 1} = 1 + \frac{\ell - 1}{(\ell - 1)(r - 1) + c - 1} \le 1 + \frac{1}{r - 1} = \frac{r}{r - 1}.$$
Therefore
$$\frac{\Phi_{A,\Delta,\ell,c}(r + 1)}{\Phi_{A,\Delta,\ell,c}(r)} = \frac{\lambda_{A,\Delta}}{\frac{(r + 1)^2 r}{r^2(r - 1)} \cdot \frac{d_T(r + 1)}{d_T(r)}} \ge \frac{\lambda_{A,\Delta}}{\left(\frac{r + 1}{r - 1}\right)^2}.$$
Hence $\Phi(r + 1) > \Phi(r)$ holds whenever $A(\Delta - 1)(r + 1)^2 < \Delta(A - 1)(r - 1)^2$.

For Part (1), expand this inequality as $P r^2 - 2 Q r + P > 0$, where $P := \Delta(A - 1) - A(\Delta - 1) = A - \Delta > 0$ and $Q := \Delta(A - 1) + A(\Delta - 1) = 2A\Delta - A - \Delta > 0$. Whenever $r \ge r_{\mathrm{mono}}(A, \Delta) > 2Q/P$, we have $P r^2 - 2Qr + P = r(Pr - 2Q) + P > P > 0$.

For Part (2), because $\left(\frac{r + 1}{r - 1}\right)^2$ is strictly decreasing for $r \ge 2$, it suffices to check $r = A$:
$$\Delta(A - 1)^3 - A(\Delta - 1)(A + 1)^2 = A^2(A - 5\Delta + 2) + (2\Delta + 1)A - \Delta > 0$$
for every $\Delta \ge 2$ and every $A \ge 5\Delta - 2$ (as $A^2(A - 5\Delta + 2) \ge 0$ and $(2\Delta + 1)A - \Delta > 0$). $\square$

*Proof of Theorem 1.3.* For any $A = \Delta + \varepsilon > \Delta$, the exponential base $\lambda_{A,\Delta} = 1 + \frac{\varepsilon}{A(\Delta - 1)} > 1$, so $\Phi_{A,\Delta,\ell,c}(r) \to +\infty$ as $r \to \infty$. Thus ($\mathrm{M}_T$) holds for all sufficiently large $r \ge r_0(T, \varepsilon)$, and Proposition 5.1 gives $R_k(T^{(r)}) \le \lfloor A t k \rfloor$ for all $k \ge k_0(r, T, A)$. Monotonicity for $r \ge r_0 \ge r_{\mathrm{mono}}(A, \Delta)$ follows from Lemma 5.2(1). Exact integer verification of ($\mathrm{M}_T$) at each entry of Table 1 (together with failure at all $3 \le r < r_0$ and $r_0 \ge r_{\mathrm{mono}}(A, \Delta)$) completes the proof. $\square$

### 5.3 Proof of Theorem 1.4

Fix a forest $T$ ($\ell \ge 2$, $c \ge 1$, $\Delta \ge 2$, $\sigma(T) = t + 1 \ge 2$) and any integer $A \ge 5\Delta - 2$ such that Master Inequality ($\mathrm{M}_T$) holds at $r = A$.
- **Large uniformities ($r \ge A$):** By Lemma 5.2(2), ($\mathrm{M}_T$) holds for every $r \ge A$, so Proposition 5.1 yields $R_k(T^{(r)}) \le A t k$ for all $k \ge k_0(r, T)$.
- **Small uniformities ($3 \le r \le A - 1$):** Set $N := A t k$. By Füredi `[Fur14]` (for $4 \le r \le A - 1$) and Kostochka–Mubayi–Verstraëte `[KMV17, Theorem 1.1]` (for $r = 3$), the asymptotic Turán density (1.3) holds: $\operatorname{ex}_r(N, T^{(r)}) = (t + o_{r,T}(1))\binom{N - 1}{r - 1}$. Because $A \ge r + 1$, any $T^{(r)}$-free $k$-coloring of $K_N^{(r)}$ would satisfy
  $$\frac{r + 1}{r} t k \binom{N - 1}{r - 1} \le \frac{A}{r} t k \binom{N - 1}{r - 1} = \frac{N}{r}\binom{N - 1}{r - 1} = \binom{N}{r} \le k \cdot \operatorname{ex}_r(N, T^{(r)}) = \bigl(1 + o_{r,T}(1)\bigr) t k \binom{N - 1}{r - 1},$$
  a contradiction for all sufficiently large $k \ge k_0(r, T)$. Thus $R_k(T^{(r)}) \le A t k$ for all $3 \le r \le A - 1$ as well.

It remains to verify that $A := A_{\mathrm{closed}}(\ell, \Delta) = \Delta B$ (where $L = \lceil \log_2 \ell \rceil \ge 1$, $D_2 = \lceil \log_2 \Delta \rceil \ge 1$, $K_0 = 2L + 3D_2 \ge 5$, $M = \lceil \log_2(K_0 + 32) \rceil \ge 6$, $K = K_0 + 3M + 7$, and $B = \lceil 7K/10 \rceil$) satisfies $A \ge 5\Delta - 2$ and ($\mathrm{M}_T$) at $r = A$:
1. Since $K_0 \ge 5$ and $M \ge 6$, we have $K \ge 30$, so $B \ge \lceil 210/10 \rceil = 21 \ge 5$, hence $A = \Delta B \ge 5\Delta > 5\Delta - 2$.
2. Because $T$ has no isolated vertices and has a vertex of degree $\Delta \ge 2$, at least one component has at least $\Delta$ edges and every other component has at least $1$ edge, so $c \le \ell - \Delta + 1 \le \ell - 1$. Therefore $d_T(A) = (\ell - 1)(A - 1) + c - 1 \le (\ell - 1)A < \ell A$.
3. For every integer $\Delta \ge 2$, $\ln\left(\frac{\Delta}{\Delta - 1}\right) = \int_{\Delta - 1}^{\Delta} \frac{du}{u} > \frac{1}{\Delta}$, so $\left(\frac{\Delta}{\Delta - 1}\right)^\Delta > e$. Moreover, $e > \sum_{j = 0}^5 \frac{1}{j!} = \frac{163}{60} > \frac{19}{7}$ (as $163 \cdot 7 = 1141 > 1140 = 19 \cdot 60$) and $\left(\frac{19}{7}\right)^7 = \frac{893871739}{823543} > 1024 = 2^{10}$ (as $893871739 > 843308032 = 1024 \cdot 823543$), so $e^7 > 2^{10}$. Hence
   $$\left(\frac{\Delta}{\Delta - 1}\right)^A = \left(\frac{\Delta}{\Delta - 1}\right)^{\Delta B} > e^B \ge (e^7)^{K/10} > (2^{10})^{K/10} = 2^K.$$
   Also $\left(\frac{\Delta}{\Delta - 1}\right)^2 \le 4$ for $\Delta \ge 2$, and $\left(1 - \frac{1}{A}\right)^{A - 1} = \left(1 + \frac{1}{A - 1}\right)^{-(A - 1)} > e^{-1} > \frac{1}{3}$ for $A \ge 2$.
4. By definition of $M$, $K_0 \le 2^M - 32$ and $M \ge 6$. Thus $10 B \le 7K + 9 = 7(K_0 + 3M + 7) + 9 \le 7 \cdot 2^M + (21M - 166) < 10 \cdot 2^M$, where $21M - 166 < 3 \cdot 2^M$ follows by induction on $M \ge 6$ (base $M = 6$: $-40 < 192$; step: adding $21$ vs. at least $192$). Hence $B < 2^M$.
5. Combining steps (2)–(4) with $\ell \le 2^L$, $\Delta \le 2^{D_2}$, $t \ge 1$, and $72 < 2^7$, at $r = A = \Delta B$:
   $$6 \ell A^2 (A - 1) d_T(A) \left(\frac{\Delta - 1}{\Delta}\right)^{A - 2} < 6 \ell^2 A^3 (A - 1) \cdot 4 \cdot 2^{-K} = \frac{72\, \ell^2 \Delta^3 B^3}{3 \cdot 2^K}(A - 1) < \frac{2^7 \cdot 2^{2L + 3D_2 + 3M}}{3 \cdot 2^K}(A - 1) = \frac{A - 1}{3} < (A - 1) t \left(1 - \frac{1}{A}\right)^{A - 1}.$$

Thus ($\mathrm{M}_T$) holds at $r = A_{\mathrm{closed}}(\ell, \Delta)$ for every valid forest $T$. Finally, exact integer verification of ($\mathrm{M}_T$) at $r = A_{\mathrm{unif}}(T) \ge 5\Delta - 2$ (and failure at all $\Delta + 1 \le A < A_{\mathrm{unif}}(T)$) establishes Table 2. $\square$

---

## 6. Computational Verification

The standalone script `src/verify_linear_trees_ramsey.py` (invoked via `./verify.sh`, importing only `sys`, with zero floating-point arithmetic, zero `/` true-division operators, and zero `assert` statements) performs six exact checks:
1. Constructs all nine flagship forests in Tables 1 and 2 from explicit edge lists and exhaustively enumerates all $2^{|V(T)|}$ vertex subsets (plus direct $2^{|V(T^{(3)})|}$ $1$-cross-cut enumeration on $T^{(3)}$ for smaller trees) to verify $(\ell, c, \Delta, \tau, \sigma, t, \Delta^*)$.
2. Verifies the exact cubic monotonicity identity of Lemma 5.2(2) across $1{,}127$ pairs $(\Delta, A)$ ($2 \le \Delta \le 50$) and the exact quadratic monotonicity inequality of Lemma 5.2(1) across $700$ points.
3. Verifies full minimality over $r \ge 3$ and $r_0 \ge r_{\mathrm{mono}}(A, \Delta)$ for all $27$ entries of Table 1, $9$ fractional-$A$ samples ($A = \Delta + 1/2$), and all $9$ entries of Table 2 ($A_{\mathrm{unif}}(T) \ge 5\Delta - 2$), and constructs explicit exact rational witnesses $(D_\alpha, D_\beta) \in \mathbb{Q}_{>0}^2$ via two formulas (interval midpoints and Proposition 5.1's $(1 + \delta)$ construction—noting both produce the same $D_\alpha$ midpoint and coincide when $\Delta^* = \Delta$), checked against all six original inequalities **(E1)–(E4)**, $\gamma < 1$, and $D_\beta/(r - 1) < 1$ across $45$ parameter tuples.
4. Verifies every numerical step in the analytic proof of $A_{\mathrm{closed}}(\ell, \Delta)$ ($\frac{163}{60} > \frac{19}{7}$, $19^7 > 2^{10} \cdot 7^7$, $21M - 166 < 3 \cdot 2^M$ for $6 \le M \le 80$) and checks $72 \ell^2 \Delta^3 B^3 < 2^K$ across $199$ pairs $(\ell, \Delta)$ up to $\ell = 10^{12}$ (with $194$ also checked against the full exact Master Inequality ($\mathrm{M}_T$) at worst-case $c = \ell - \Delta + 1, t = 1$).
5. Executes Lemma 2.1's exact single-vertex-swap construction on $K_{|V(T^{(r)})|}^{(r)}$ across $7$ pairs $(T, r)$ ($r \in \{3, 4\}$, including disconnected $2P_3$), verifying exact isomorphism to $T^{(r)}$ and the sharpness degree $d_T$ of $K_{|V(T^{(r)})| - 1}^{(r)}$.
6. Runs exact exhaustive bitmask backtracking confirming zero monochromatic copies of $T^{(r)}$ across every color class of Proposition 1.2(2)'s $1$-cross-cut coloring on $4$ non-vacuous instances ($N \ge |V(T^{(r)})|$, including $r = 4$ at $N = 13$) plus the residual color of $D_{2,2}^{(4)}$ at $N = 16$, confirms that Proposition 4.2's $n = 15$ barrier hypergraph ($84$ triples, $3$ hubs of degree $28$) is $D_{2,2}^{(3)}$-free while dropping a single vertex from $Z_1$ immediately creates a copy of $D_{2,2}^{(3)}$, and verifies positive detection on a minimal $5$-edge exact copy of $D_{2,2}^{(3)}$.

These computations certify the finite rational inequalities, table entries, analytic reduction steps, and small finite-hypergraph models; the general asymptotic theorems for arbitrary $n, k, r, T$ are established by the proofs in Sections 1–5.

---

## References

- **[AFL86]** N. Alon, P. Frankl, and L. Lovász, *The chromatic number of Kneser hypergraphs*, Trans. Amer. Math. Soc. **298**(1) (1986), 359–370.
- **[BDL24]** D. Bal, L. DeBiasio, and A. Lo, *A lower bound on the multicolor size-Ramsey numbers of paths in hypergraphs*, European J. Combin. **120** (2024), 103969 (`arXiv:2308.13255`, DOI `10.1016/j.ejc.2024.103969`).
- **[BZ23]** T. Bohman and E. Zhu, *On multicolor Ramsey numbers of triple system paths of length $3$*, SIAM J. Discrete Math. **37**(3) (2023), 1419–1435 (DOI `10.1137/22M1518402`).
- **[DR19]** A. Dudek and A. Ruciński, *Monochromatic loose paths in multicolored $k$-uniform cliques*, Discrete Math. Theor. Comput. Sci. **21**(4) (2019), #7, 15 pp. (`arXiv:1803.05051`, DOI `10.23638/DMTCS-21-4-7`).
- **[Fur14]** Z. Füredi, *Linear trees in uniform hypergraphs*, European J. Combin. **35** (2014), 264–272 (`arXiv:1204.1936`, DOI `10.1016/j.ejc.2013.06.022`).
- **[FJ14]** Z. Füredi and T. Jiang, *Hypergraph Turán numbers of linear cycles*, J. Combin. Theory Ser. A **123**(1) (2014), 252–270 (`arXiv:1302.2387`).
- **[FJS14]** Z. Füredi, T. Jiang, and R. Seiver, *Exact solution of the hypergraph Turán problem for $k$-uniform linear paths*, Combinatorica **34**(3) (2014), 299–322 (DOI `10.1007/s00493-014-2838-4`).
- **[GR12]** A. Gyárfás and G. Raeisi, *The Ramsey number of loose triangles and quadrangles in hypergraphs*, Electron. J. Combin. **19**(2) (2012), #P30, 9 pp.
- **[KLLM25]** P. Keevash, N. Lifshitz, E. Long, and D. Minzer, *Turán problems for expanded hypergraphs*, Combinatorica **45**(3) (2025), 27 (DOI `10.1007/s00493-025-00152-4`).
- **[KMV15]** A. Kostochka, D. Mubayi, and J. Verstraëte, *Turán problems and shadows I: Paths and cycles*, J. Combin. Theory Ser. A **129** (2015), 57–79 (`arXiv:1308.4120`).
- **[KMV17]** A. Kostochka, D. Mubayi, and J. Verstraëte, *Turán problems and shadows II: Trees*, J. Combin. Theory Ser. B **122** (2017), 457–478 (`arXiv:1402.0544`, DOI `10.1016/j.jctb.2016.06.011`).
- **[LPR18]** T. Łuczak, J. Polcyn, and A. Ruciński, *On multicolor Ramsey numbers for loose $k$-paths of length three*, European J. Combin. **71** (2018), 43–50 (`arXiv:1703.09687`).
- **[Rad26]** S. P. Radziszowski, *Small Ramsey Numbers*, Electron. J. Combin., Dynamic Survey DS1, Revision #18 (April 24, 2026).
