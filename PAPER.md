# Refuting the Grid-Graph Cut-Complex Shellability Conjecture and Determining the Homotopy Type at $k = mn - 3$

**Author:** Omar  
**Date:** December 2026

## Abstract

Bayer, Denker, Jelić Milutinović, Sundaram, and Xue (*SIAM J. Discrete Math.* **39**(2), 2025, Conjecture 5.9) conjectured that for every rectangular grid graph $G(m, n) = P_m \times P_n$, the $k$-cut complex $\Delta_k(G(m, n))$ is shellable for all $3 \le k \le mn - 3$. Chandrakar, Hazra, Rout, and Singh (*SIAM J. Discrete Math.* **40**(2), 2026, Theorem 5.6) verified this conjecture for $m = 2$.

We strongly refute Conjecture 5.9 for every rectangular grid $G(m, n)$ with $3 \le m \le n$ and $(m, n) \notin \{(3, 3), (3, 4)\}$:

1. **Broad Non-Cohen–Macaulayness (Theorem 1).** Combining the induced-subgraph link identity $\mathrm{link}_{\Delta_k(G)}(F) = \Delta_k(G - F)$ of Bayer et al. (`[BDJRSX24, Lemma 4.5]`) with `[BDJMSX25, Proposition 5.3]` already yields disconnected $1$-dimensional links whenever $k = pq - 2$ for a proper rectangular subgrid $G(p, q) \subsetneq G(m, n)$ ($3 \le p \le q$, $(p, q) \ne (3, 3)$), in particular via $G(3, 4) \subsetneq G(3, 5)$ at $k = 10$. Extending this obstruction via explicit $2$-connected subgrid decompositions, we prove that for every $3 \le m \le n$ with $(m, n) \notin \{(3, 3), (3, 4)\}$ and every $k \in \{10\} \cup \{12, 13, \dots, mn - 3\}$, the complex $\Delta_k(G(m, n))$ admits a face whose link is a nonempty disconnected $1$-dimensional complex. By Reisner's criterion, $\Delta_k(G(m, n))$ is not Cohen–Macaulay over any field, and hence neither shellable nor constructible nor vertex-decomposable.
2. **Exact Classification at $k = mn - 3$ (Theorem 2).** For $2 \le m \le n$ with $mn \ge 6$, $\Delta_{mn - 3}(G(m, n))$ is shellable (equivalently, Cohen–Macaulay over some/every field) if and only if $m = 2$ or $(m, n) \in \{(3, 3), (3, 4)\}$. We exhibit explicit pure shellings for the two sporadic cases $\Delta_6(G(3, 3))$ ($36$ facets, $h = (1, 6, 21, 8)$) and $\Delta_9(G(3, 4))$ ($60$ facets, $h = (1, 9, 32, 18)$).
3. **Exact $f$-Vector and Homotopy Type at $k = mn - 3$ for $m, n \ge 4$ (Theorem 3).** Classifying all $3$-vertex cuts of $G(m, n)$ ($m, n \ge 4$) into four pairwise disjoint families yields the exact $f$-vector of $\Delta_{mn - 3}(G(m, n))$. For every $m, n \ge 4$ with $(m, n) \ne (4, 4)$, an explicit five-stage sequence of elementary simplicial collapses reduces $\Delta_{mn - 3}(G(m, n))$ to a $24$-triangle core $\mathcal{T}_8$ union a connected $1$-skeleton, establishing the exact homotopy equivalence
   $$\Delta_{mn - 3}(G(m, n)) \;\simeq\; \left(\bigvee_{6} \mathbb{S}^2\right) \;\vee\; \left(\bigvee_{\beta_1(m, n)} \mathbb{S}^1\right),$$
   where $\beta_1(m, n) = 3mn - 2(m + n) - 25 + 4\cdot\mathbf{1}_{m \ge 5,\, n \ge 5} + 2\sigma(m) + 2\sigma(n) \ge 25$, with $\sigma(4) = 0$, $\sigma(5) = 4$, and $\sigma(L) = 3L - 12$ for $L \ge 6$. Thus $\Delta_{mn - 3}(G(m, n))$ has mixed reduced homology in dimensions $1$ and $2$ and is not even homotopy equivalent to a wedge of equidimensional spheres. For the exceptional grid $G(4, 4)$, elementary collapses leave a $40$-triangle core and exact integer Smith Normal Form gives torsion-free reduced homology $\tilde{H}_*(\Delta_{13}(G(4, 4)); \mathbb{Z}) \cong (0, \mathbb{Z}^8, \mathbb{Z}^7)$.

---

## 1. Introduction and Background

Let $G = (V, E)$ be a finite simple graph on $N = |V|$ vertices and let $1 \le k \le N$. Introduced by Bayer, Denker, Jelić Milutinović, Rowlands, Sundaram, and Xue `[BDJRSX24]`, the **$k$-cut complex** $\Delta_k(G)$ is the simplicial complex on vertex set $V$ whose facets are the complements $V \setminus S$ of all $k$-element subsets $S \subseteq V$ such that the induced subgraph $G[S]$ is disconnected. Equivalently, a subset $\sigma \subseteq V$ is a face of $\Delta_k(G)$ if and only if $V \setminus \sigma$ contains a $k$-element subset $S$ inducing a disconnected subgraph of $G$. Whenever nonempty, $\Delta_k(G)$ is pure of dimension $N - k - 1$.

For positive integers $m, n$, let $G(m, n) = P_m \times P_n$ denote the $m \times n$ rectangular grid graph with vertex set
$$V(G(m, n)) = \{(r, c) : 0 \le r \le m - 1,\; 0 \le c \le n - 1\}$$
and edges between vertices at $\ell_1$-distance $1$. Since $G(m, n) \cong G(n, m)$, we often assume $m \le n$.

In their sequel *Topology of Cut Complexes II* `[BDJMSX25]`, Bayer, Denker, Jelić Milutinović, Sundaram, and Xue investigated $\Delta_k(G(m, n))$ in depth. They showed that the $1$-dimensional complex $\Delta_{mn - 2}(G(m, n))$ is disconnected for all $3 \le m \le n$ except $(m, n) = (3, 3)$ (`[BDJMSX25, Proposition 5.3]`), proved that $\Delta_3(G(m, n))$ is shellable (`[BDJMSX25, Proposition 5.6]`) and computed its Betti numbers (`[BDJMSX25, Proposition 5.8]`), proved that $\Delta_4(G(m, n))$ is homotopy equivalent to a wedge of spheres (`[BDJMSX25, Theorem 5.14]`), and computed small cases including $\tilde{\beta}_2(\Delta_6(G(3, 3))) = 8$ (`[BDJMSX25, Table 2]`). Based on these results and computations, they proposed:

> **Conjecture 5.9 (`[BDJMSX25]`).** *$\Delta_k(G(m, n))$ is shellable for all $3 \le k \le mn - 3$.*

Subsequently, Chandrakar, Hazra, Rout, and Singh `[CHRS26, Theorem 5.6]` proved Conjecture 5.9 in the two-row case $m = 2$, showing that $\Delta_k(G(2, n))$ is shellable for all $3 \le k \le 2n - 3$.

The purpose of this paper is to show that Conjecture 5.9 fails massively as soon as $m \ge 3$ and $(m, n) \notin \{(3, 3), (3, 4)\}$—not only does shellability fail, but Cohen–Macaulayness over every field fails across almost the entire conjectural range, and at $k = mn - 3$ the complex fails even to have homology concentrated in a single dimension.

### 1.1 Main Theorems

**Theorem 1 (Disproof of Conjecture 5.9).** *Let $3 \le m \le n$ with $(m, n) \notin \{(3, 3), (3, 4)\}$ (i.e., $m = 3, n \ge 5$ or $m \ge 4, n \ge 4$). For every*
$$k \in \{10\} \cup \{12, 13, \dots, mn - 3\},$$
*there exists a face $F \in \Delta_k(G(m, n))$ of cardinality $mn - k - 2 \ge 1$ such that $\mathrm{link}_{\Delta_k(G(m, n))}(F)$ is a nonempty disconnected $1$-dimensional simplicial complex. Consequently, $\Delta_k(G(m, n))$ is not Cohen–Macaulay over any field, and in particular is neither shellable nor constructible nor vertex-decomposable.*

At $k = 10$ (and more generally whenever $k = pq - 2$ for a proper rectangular subgrid $G(p, q) \subsetneq G(m, n)$ with $3 \le p \le q$ and $(p, q) \ne (3, 3)$), the non-Cohen–Macaulayness of $\Delta_k(G(m, n))$ already follows directly by combining Bayer et al.'s induced-subgraph link identity (`[BDJRSX24, Lemma 4.5]`) with their $1$-dimensional grid-graph characterization (`[BDJMSX25, Proposition 5.3]`). Extending this observation beyond rectangular subgrids to all intermediate orders $s = k + 2 \in \{12\} \cup \{14, \dots, mn - 1\}$ via explicit two-half matching and isolated corner-edge Ferrers constructions yields the uniform range of Theorem 1, while Theorems 2 and 3 establish the complete top-parameter shellability classification and exact homotopy type at $k = mn - 3$.

At the top conjectural parameter $k = mn - 3$, Theorem 1 combines with `[CHRS26, Theorem 5.6]` and two explicit shellings to give a complete characterization:

**Theorem 2 (Exact Classification at $k = mn - 3$).** *Let $2 \le m \le n$ with $mn \ge 6$. The following conditions are equivalent:*
1. *$\Delta_{mn - 3}(G(m, n))$ is shellable;*
2. *$\Delta_{mn - 3}(G(m, n))$ is Cohen–Macaulay over some (equivalently, every) field;*
3. *$m = 2$, or $(m, n) \in \{(3, 3), (3, 4)\}$.*

*In the two sporadic $m = 3$ cases, $\Delta_6(G(3, 3))$ ($36$ facets, $h = (1, 6, 21, 8)$) and $\Delta_9(G(3, 4))$ ($60$ facets, $h = (1, 9, 32, 18)$) admit explicit pure shellings and are homotopy equivalent to $\bigvee_8 \mathbb{S}^2$ and $\bigvee_{18} \mathbb{S}^2$, respectively.*

Finally, for all $m, n \ge 4$, we determine the exact combinatorial and topological structure of $\Delta_{mn - 3}(G(m, n))$. Define $\sigma : \{4, 5, 6, \dots\} \to \mathbb{Z}_{\ge 0}$ by
$$\sigma(4) = 0, \qquad \sigma(5) = 4, \qquad \sigma(L) = 3L - 12 \quad (L \ge 6).$$

**Theorem 3 (Exact $f$-Vector and Homotopy Type of $\Delta_{mn - 3}(G(m, n))$ for $m, n \ge 4$).** *Let $m, n \ge 4$.*
1. *The $f$-vector $(f_0, f_1, f_2)$ of the pure $2$-dimensional complex $\Delta_{mn - 3}(G(m, n))$ is*
   $$f_0 = mn, \qquad f_1 = 8mn - 40 + 4\cdot\mathbf{1}_{m \ge 5,\, n \ge 5} + 2\sigma(m) + 2\sigma(n), \qquad f_2 = 4mn + 2(m + n) - 8.$$
2. *Whenever $(m, n) \ne (4, 4)$, $\Delta_{mn - 3}(G(m, n))$ admits an explicit five-stage elementary simplicial collapse to a $24$-triangle subcomplex $\mathcal{T}_8$ union a connected $1$-skeleton, yielding the exact homotopy equivalence*
   $$\Delta_{mn - 3}(G(m, n)) \;\simeq\; \left(\bigvee_{6} \mathbb{S}^2\right) \;\vee\; \left(\bigvee_{\beta_1(m, n)} \mathbb{S}^1\right),$$
   *where*
   $$\beta_1(m, n) \;=\; 3mn - 2(m + n) - 25 + 4\cdot\mathbf{1}_{m \ge 5,\, n \ge 5} + 2\sigma(m) + 2\sigma(n) \;\ge\; 25.$$
   *In particular, for $m, n \ge 6$, $\beta_1(m, n) = 3mn + 4(m + n) - 69$. For every $(m, n) \ne (4, 4)$ with $m, n \ge 4$, $\Delta_{mn - 3}(G(m, n))$ has torsion-free mixed reduced homology in dimensions $1$ and $2$ and is not homotopy equivalent to a wedge of equidimensional spheres.*
3. *For $(m, n) = (4, 4)$, $f(\Delta_{13}(G(4, 4))) = (16, 88, 72)$, elementary collapses reduce $\Delta_{13}(G(4, 4))$ to a $40$-triangle core, and exact integer Smith Normal Form yields torsion-free mixed reduced homology*
   $$\tilde{H}_*(\Delta_{13}(G(4, 4)); \mathbb{Z}) \;\cong\; \bigl(0,\, \mathbb{Z}^8,\, \mathbb{Z}^7\bigr).$$

---

## 2. The Induced-Subgraph Link Obstruction

We recall the induced-subgraph link identity established by Bayer et al. (`[BDJRSX24, Lemma 4.5]`), including its brief verification for completeness.

**Lemma 1 (Induced-Subgraph Link Identity; `[BDJRSX24, Lemma 4.5]`).** *Let $G$ be a finite graph, $k \ge 2$, and $F \subsetneq V(G)$. Write $G' = G - F$ for the induced subgraph on $V(G) \setminus F$. Then $F \in \Delta_k(G)$ if and only if $\Delta_k(G') \ne \emptyset$, and in that case*
$$\mathrm{link}_{\Delta_k(G)}(F) \;=\; \Delta_k(G').$$

*Proof.* Recall that $\mathrm{link}_{\Delta_k(G)}(F) = \{\sigma \subseteq V(G) \setminus F : \sigma \cup F \in \Delta_k(G)\}$. For any $\sigma \subseteq V(G') = V(G) \setminus F$, we have $\sigma \cup F \in \Delta_k(G)$ if and only if there exists a $k$-element subset $S \subseteq V(G) \setminus (\sigma \cup F) = V(G') \setminus \sigma$ such that $G[S]$ is disconnected. Since $S \subseteq V(G')$, the induced subgraphs $G[S]$ and $G'[S]$ coincide. Taking $\sigma = \emptyset$ shows $F \in \Delta_k(G) \iff \Delta_k(G') \ne \emptyset$; for arbitrary $\sigma \subseteq V(G')$, it gives $\sigma \in \mathrm{link}_{\Delta_k(G)}(F) \iff \sigma \in \Delta_k(G')$. $\square$

**Corollary 1 (Disconnected $1$-Dimensional Link Obstruction).** *Suppose $G$ contains a proper induced subgraph $G' = G - F$ of order $s = |V(G')| = k + 2$ such that $\Delta_k(G')$ is nonempty and disconnected. Then $\Delta_k(G)$ is not Cohen–Macaulay over any field $\mathbb{k}$, and in particular is neither shellable nor constructible nor vertex-decomposable.*

*Proof.* By Lemma 1, $F \in \Delta_k(G)$ and $\mathrm{link}_{\Delta_k(G)}(F) = \Delta_k(G')$. Because $|V(G')| = k + 2$ and $\Delta_k(G') \ne \emptyset$, $\Delta_k(G')$ is a pure $1$-dimensional simplicial complex whose facets (edges) are the $2$-element subsets $\{a, b\} \subseteq V(G')$ such that $G' - \{a, b\}$ is disconnected. Since $\Delta_k(G')$ is disconnected, $\tilde{H}_0(\mathrm{link}_{\Delta_k(G)}(F); \mathbb{k}) \ne 0$ while $\dim \mathrm{link}_{\Delta_k(G)}(F) = 1 > 0$. By Reisner's criterion (`[Sta96, Corollary II.4.2]`), every link of a Cohen–Macaulay complex over $\mathbb{k}$ has vanishing reduced homology below its dimension. Because pure shellability (as well as vertex-decomposability and constructibility) implies Cohen–Macaulayness over every field (`[BW96]`), $\Delta_k(G)$ enjoys none of these properties. $\square$

To prove that $\Delta_k(G')$ is nonempty and disconnected for an induced subgraph $G'$ of order $k + 2$, we will use two elementary graph-theoretic criteria.

**Lemma 2 (Two-Half Matching Criterion).** *Let $H$ be a graph on $s = k + 2 \ge 6$ vertices whose vertex set partitions as $V(H) = L \sqcup R$ such that:*
1. *both induced subgraphs $H[L]$ and $H[R]$ are $2$-connected;*
2. *there exists a matching of $3$ pairwise vertex-disjoint edges between $L$ and $R$;*
3. *there exist $2$-vertex cuts $e_L \subseteq L$ and $e_R \subseteq R$ of $H$.*

*Then $\Delta_k(H)$ is nonempty and disconnected.*

*Proof.* Both $e_L$ and $e_R$ are edges of $\Delta_k(H)$, so $\Delta_k(H)$ has vertices in both $L$ and $R$. Let $x \in L$ and $y \in R$ be arbitrary. Because $H[L]$ and $H[R]$ are $2$-connected, both $H[L] - x$ and $H[R] - y$ are connected. Removing $\{x, y\}$ deletes at most two of the three pairwise vertex-disjoint matching edges between $L$ and $R$, so at least one edge joining $L \setminus \{x\}$ to $R \setminus \{y\}$ survives. Hence $H - \{x, y\}$ is connected, meaning $\{x, y\}$ is not an edge of $\Delta_k(H)$. Thus no edge of $\Delta_k(H)$ crosses between $L$ and $R$, so $\Delta_k(H)$ is disconnected. $\square$

**Lemma 3 (Isolated Corner-Edge Criterion).** *Let $H$ be a graph on $s = k + 2 \ge 6$ vertices containing a degree-$2$ vertex $v^*$ with neighborhood $e_R = N_H(v^*) = \{u_1, u_2\}$. Put $R_3 = \{v^*, u_1, u_2\}$ and $L_3 = V(H) \setminus R_3$. Suppose that:*
1. *the induced subgraph $H[L_3]$ is $2$-connected;*
2. *each of $u_1$ and $u_2$ has at least $2$ neighbors in $L_3$;*
3. *there exists a $2$-vertex cut $e_L \subseteq L_3$ of $H$.*

*Then $e_R$ is an isolated edge component of $\Delta_k(H)$ disjoint from $e_L$, so $\Delta_k(H)$ is nonempty and disconnected.*

*Proof.* Removing $e_R$ isolates $v^*$ from $L_3$ ($|L_3| = s - 3 \ge 3$), so $e_R$ is an edge of $\Delta_k(H)$, as is $e_L \subseteq L_3$ with $e_L \cap e_R = \emptyset$. Now let $x \in e_R$ and $y \in V(H) \setminus e_R$, and let $x'$ be the unique vertex of $e_R \setminus \{x\}$.
- If $y = v^*$, then $H - \{x, y\} = H[L_3 \cup \{x'\}]$ is connected because $H[L_3]$ is connected and $x'$ has at least $2$ neighbors in $L_3$.
- If $y \in L_3$, then $H[L_3] - y$ is connected because $H[L_3]$ is $2$-connected. Since $x'$ has at least $2$ neighbors in $L_3$, at least one neighbor of $x'$ survives in $L_3 \setminus \{y\}$, and $v^*$ remains adjacent to $x'$. Thus $H - \{x, y\}$ is connected.

Consequently, no edge of $\Delta_k(H)$ joins $e_R$ to $V(H) \setminus e_R$, so $e_R$ is an isolated edge component of $\Delta_k(H)$ and $\Delta_k(H)$ is disconnected. $\square$

Recall also the standard ear-addition principle: every rectangular grid $G(p, q)$ with $p, q \ge 2$ is $2$-connected, and adjoining a path $P$ (an *ear*) whose internal vertices are new and whose endpoints are two distinct vertices of an existing $2$-connected graph preserves $2$-connectivity.

---

## 3. Proof of Theorem 1

Fix $3 \le m \le n$ with $(m, n) \notin \{(3, 3), (3, 4)\}$, and fix $k \in \{10\} \cup \{12, 13, \dots, mn - 3\}$. Set $s = k + 2$, so
$$s \in \{12\} \cup \{14, 15, \dots, mn - 1\}.$$
By Corollary 1, it suffices to exhibit an induced subgraph $G' \subsetneq G(m, n)$ of order $s$ satisfying either Lemma 2 or Lemma 3.

### Case 1: $m = 3$ and $n \ge 5$

Write $s = 3c + r$ with $r \in \{0, 1, 2\}$.

- **Subcase 1a ($r = 0$).** Since $12 \le s \le 3n - 1$, we have $4 \le c \le n - 1$. Let $G'$ be the right-aligned $3 \times c$ subgrid on columns $\{n - c, \dots, n - 1\}$. Partition $V(G') = L \sqcup R$ by taking $L$ to be the leftmost two columns $\{n - c, n - c + 1\}$ and $R$ to be the remaining $c - 2 \ge 2$ columns $\{n - c + 2, \dots, n - 1\}$. Then $G'[L] \cong G(3, 2)$ and $G'[R] \cong G(3, c - 2)$ are $2$-connected; the three horizontal edges between columns $n - c + 1$ and $n - c + 2$ form a $3$-edge matching; $e_L = \{(0, n - c + 1), (1, n - c)\} \subseteq L$ isolates $(0, n - c)$; and $e_R = \{(0, n - 2), (1, n - 1)\} \subseteq R$ isolates $(0, n - 1)$. Lemma 2 applies.

- **Subcase 1b ($r = 2$).** Since $14 \le 3c + 2 \le 3n - 1$, we have $c \ge 4$ and $c + 1 \le n$. Take
  $$V(G') = \bigl(\{0, 1, 2\} \times \{n - c, \dots, n - 1\}\bigr) \cup \{(0, n - c - 1), (1, n - c - 1)\}.$$
  Partition $V(G') = L \sqcup R$ by letting $R = \{0, 1, 2\} \times \{n - 2, n - 1\} \cong G(3, 2)$ and $L = V(G') \setminus R$. Then $G'[L]$ is obtained from the $2$-connected grid $\{0, 1, 2\} \times \{n - c, \dots, n - 3\} \cong G(3, c - 2)$ ($c - 2 \ge 2$) by attaching the $2$-vertex ear $(0, n - c - 1)\text{--}(1, n - c - 1)$ at the distinct vertices $(0, n - c)$ and $(1, n - c)$, so $G'[L]$ is $2$-connected. The three horizontal edges between columns $n - 3$ and $n - 2$ form a $3$-edge matching; $e_L = \{(0, n - c), (1, n - c - 1)\} \subseteq L$ isolates $(0, n - c - 1)$; and $e_R = \{(0, n - 2), (1, n - 1)\} \subseteq R$ isolates $(0, n - 1)$. Lemma 2 applies.

- **Subcase 1c ($r = 1$).** Since $s \ne 13$ and $s \le 3n - 1$, we have $s \ge 16$, so $c \ge 5$ and $c + 1 \le n$. Take
  $$V(G') = \bigl(\{0, 1, 2\} \times \{n - c - 1, \dots, n - 1\}\bigr) \setminus \{(0, n - c - 1), (2, n - 1)\}.$$
  Partition $V(G') = L \sqcup R$ across the vertical cut between columns $n - 4$ and $n - 3$, letting $L = \{v \in V(G') : c(v) \le n - 4\}$ and $R = \{v \in V(G') : c(v) \ge n - 3\}$. Then:
  - $G'[L]$ is obtained from $\{0, 1, 2\} \times \{n - c, \dots, n - 4\} \cong G(3, c - 3)$ ($c - 3 \ge 2$) by attaching the ear $(1, n - c - 1)\text{--}(2, n - c - 1)$ at $(1, n - c)$ and $(2, n - c)$, hence $2$-connected;
  - $G'[R]$ is obtained from $\{0, 1, 2\} \times \{n - 3, n - 2\} \cong G(3, 2)$ by attaching the ear $(0, n - 1)\text{--}(1, n - 1)$ at $(0, n - 2)$ and $(1, n - 2)$, hence $2$-connected;
  - the three horizontal edges between columns $n - 4$ and $n - 3$ form a $3$-edge matching;
  - $e_L = \{(1, n - c), (2, n - c - 1)\} \subseteq L$ isolates $(1, n - c - 1)$ (since $(0, n - c - 1) \notin V(G')$), and $e_R = \{(0, n - 2), (1, n - 1)\} \subseteq R$ isolates $(0, n - 1)$.
  Lemma 2 applies.

### Case 2: $4 \le m \le n$

We define $G'$ as a **right-aligned Ferrers subgrid** specified by row lengths $(c_0, c_1, \dots, c_{m - 1})$ with
$$V(G') = \{(r, c) : 0 \le r \le m - 1,\; n - c_r \le c \le n - 1\},$$
satisfying $0 \le c_0 \le c_1 \le \dots \le c_{m - 1} \le n$, $\sum_{r=0}^{m-1} c_r = s$, every nonzero $c_r \ge 2$, and $c_{m - 3} = c_{m - 2} = c_{m - 1} = b \ge 4$:

1. If $s = 12$: set $(c_0, \dots, c_{m-1}) = (0^{m - 3}, 4, 4, 4)$.
2. If $14 \le s \le 4n$: set $b = \lceil s / 4 \rceil$ and $c_0' = s - 3b$, and take $(0^{m - 4}, c_0', b, b, b)$. Since $s \ge 14$ and $s \le 4n$, we have $4 \le b \le n$. By definition of ceiling, $4(b - 1) + 1 \le s \le 4b$, so $c_0' \le b$; for $b = 4$ we have $s \in \{14, 15, 16\} \implies c_0' \in \{2, 3, 4\}$, while for $b \ge 5$ we have $c_0' \ge b - 3 \ge 2$. Thus $2 \le c_0' \le b$.
3. If $4n < s \le mn - 1$: write $s = qn + r$ with $q \ge 4$ and $0 \le r \le n - 1$. Since $s \le mn - 1$, we have $q \le m - 1$.
   - If $r = 0$: take $(0^{m - q}, n^q)$ (here $m - q \ge 1$ and, since $s = qn > 4n$, $q \ge 5$).
   - If $r \ge 2$: take $(0^{m - q - 1}, r, n^q)$ (here $m - q - 1 \ge 0$ and $2 \le r \le n - 1$).
   - If $r = 1$: take $(0^{m - q - 1}, 2, n - 1, n^{q - 1})$ (here $m - q - 1 \ge 0$, $q - 1 \ge 3$, $2 \le n - 1 \le n$ since $n \ge 4$, and $2 + (n - 1) + (q - 1)n = qn + 1 = s$).

In every case, all Ferrers constraints hold, and $c_{m - 4} \in \{0, 2\}$ or $c_{m - 4} \ge 3$.

- **Subcase 2a ($c_{m - 4} \in \{0, 2\}$).** Note that $c_r = 0$ for all $r < m - 4$ in our construction whenever $c_{m - 4} \in \{0, 2\}$ (this occurs only for $s = 12$ and for $14 \le s \le 4n$ with $c_0' = 2$). Partition $V(G') = L \sqcup R$ by letting
  $$L = \{m - 3, m - 2, m - 1\} \times \{n - b, n - b + 1\} \cong G(3, 2), \qquad R = V(G') \setminus L.$$
  Then $G'[R]$ consists of $\{m - 3, m - 2, m - 1\} \times \{n - b + 2, \dots, n - 1\} \cong G(3, b - 2)$ ($b - 2 \ge 2$, $2$-connected) together with—when $c_{m - 4} = 2$—the $2$-vertex ear $(m - 4, n - 2)\text{--}(m - 4, n - 1)$ attached at $(m - 3, n - 2)$ and $(m - 3, n - 1)$, so $G'[R]$ is $2$-connected. The three horizontal edges between columns $n - b + 1$ and $n - b + 2$ in rows $m - 3, m - 2, m - 1$ form a $3$-edge matching; $e_L = \{(m - 3, n - b + 1), (m - 2, n - b)\} \subseteq L$ isolates $(m - 3, n - b)$ (since $c_{m - 4} \le 2 < b$, $(m - 4, n - b) \notin V(G')$); and $e_R = \{(m - 2, n - 1), (m - 1, n - 2)\} \subseteq R$ isolates $(m - 1, n - 1)$. Lemma 2 applies.

- **Subcase 2b ($c_{m - 4} \ge 3$).** Apply Lemma 3 to the bottom-right corner $v^* = (m - 1, n - 1)$ with $e_R = \{(m - 2, n - 1), (m - 1, n - 2)\}$, $R_3 = \{v^*\} \cup e_R$, and $L_3 = V(G') \setminus R_3$.
  1. *$G'[L_3]$ is $2$-connected:* Build $G'[L_3]$ by ear additions starting from the $2$-connected rectangle
     $$B_0 = \{m - 3, m - 2, m - 1\} \times \{n - b, \dots, n - 3\} \cong G(3, b - 2) \quad (b - 2 \ge 2).$$
     First attach the $2$-vertex ear $(m - 3, n - 2)\text{--}(m - 2, n - 2)$ at $(m - 3, n - 3)$ and $(m - 2, n - 3)$. Next, because $c_{m - 4} \ge 3$, the four vertices $(m - 4, n - 3), (m - 4, n - 2), (m - 4, n - 1), (m - 3, n - 1)$ all lie in $L_3$ and form a $4$-vertex ear attached at $(m - 3, n - 3)$ and $(m - 3, n - 2)$. Adjoin any remaining vertices of row $m - 4$ from right to left (each $(m - 4, j)$ with $j \le n - 4$ attaches as a $1$-vertex ear to $(m - 4, j + 1)$ and $(m - 3, j)$). Finally, adjoin each remaining nonempty row $r < m - 4$ from bottom to top: since $2 \le c_r \le c_{r + 1}$, the pair $(r, n - 2)\text{--}(r, n - 1)$ attaches as a $2$-vertex ear to $(r + 1, n - 2)$ and $(r + 1, n - 1)$, and any remaining vertices $(r, j)$ ($j \le n - 3$) attach right-to-left as $1$-vertex ears to $(r, j + 1)$ and $(r + 1, j)$. Hence $G'[L_3]$ is $2$-connected.
  2. *Neighbors of $e_R$ in $L_3$:* Since $b \ge 4$ and $c_{m - 4} \ge 3$, the vertex $(m - 2, n - 1)$ is adjacent to $(m - 3, n - 1)$ and $(m - 2, n - 2)$ in $L_3$, while $(m - 1, n - 2)$ is adjacent to $(m - 2, n - 2)$ and $(m - 1, n - 3)$ in $L_3$.
  3. *Disjoint $2$-cut $e_L \subseteq L_3$:* Let $r_0 \le m - 4$ be the smallest index with $c_{r_0} > 0$, and let $c_0^* = n - c_{r_0}$. Then $(r_0, c_0^*)$ has degree $2$ in $G'$ with neighborhood $e_L = \{(r_0, c_0^* + 1), (r_0 + 1, c_0^*)\}$ (since $c_{r_0} \ge 2$ and $c_{r_0 + 1} \ge c_{r_0}$). Because $r_0 + 1 \le m - 3 < m - 2$, $e_L$ is disjoint from $R_3$, so $e_L \subseteq L_3$, and removing $e_L$ isolates $(r_0, c_0^*)$.

  Lemma 3 applies, proving that $\Delta_k(G')$ is nonempty and disconnected.

This completes the proof of Theorem 1. $\square$

**Remark 1 (On $k = 11$ and the remaining family-level range).** The parameter $k = 11$ ($s = 13$) is genuinely excluded from the $1$-dimensional link obstruction on the smallest counterexample grids: exhaustive enumeration in `src/verify_grid_cut_complex.py` (Suite 6) confirms that none of the $\binom{15}{13} = 105$ induced $13$-vertex subgraphs of $G(3, 5)$ and none of the $\binom{16}{13} = 560$ induced $13$-vertex subgraphs of $G(4, 4)$ has a disconnected $1$-dimensional cut complex $\Delta_{11}(G')$. While individual small grids (such as $G(3, 3)$ and $G(3, 4)$) admit shellings at intermediate values of $k$, the family-level shellability of $\Delta_k(G(m, n))$ across general grids with $m \ge 3$ for $k \in \{4, 5, 6, 7, 8, 9, 11\}$ remains open.

---

## 4. Proof of Theorem 2

Let $2 \le m \le n$ with $mn \ge 6$.

- **If $m = 2$ (and $n \ge 3$):** By `[CHRS26, Theorem 5.6]`, $\Delta_k(G(2, n))$ is shellable for all $3 \le k \le 2n - 3$; in particular, $\Delta_{2n - 3}(G(2, n))$ is shellable, hence Cohen–Macaulay over every field.
- **If $m = 3, n \ge 5$ or $m \ge 4, n \ge 4$:** Then $mn - 3 \ge 12$, so $k = mn - 3$ lies in the range of Theorem 1. Hence $\Delta_{mn - 3}(G(m, n))$ is not Cohen–Macaulay over any field, and therefore not shellable.
- **If $(m, n) = (3, 3)$ ($k = 6$) or $(m, n) = (3, 4)$ ($k = 9$):** Both complexes are pure $2$-dimensional. For any pure $2$-dimensional simplicial complex, an ordering $F_1, F_2, \dots, F_t$ of its facets is a shelling if and only if for every $i \ge 2$, the intersection $F_i \cap \bigcup_{j < i} F_j$ is pure $1$-dimensional—that is, it contains at least one edge $F_i \cap F_\ell$ ($\ell < i$, $|F_i \cap F_\ell| = 2$) and every intersection $F_i \cap F_j$ ($j < i$) is contained in some such edge.
  - For $\Delta_6(G(3, 3))$, there are $36$ facets and $36$ edges on $9$ vertices. Deterministic greedy shelling starting from facet $\{(0, 0), (0, 1), (1, 2)\}$ produces an explicit ordering of all $36$ facets verified directly against the pure-shelling axiom in `src/verify_grid_cut_complex.py` (Suite 2), with $h$-vector $h = (1, 6, 21, 8)$ (agreeing with $\tilde{\beta}_2 = 8$ in `[BDJMSX25, Table 2]`).
  - For $\Delta_9(G(3, 4))$, there are $60$ facets and $53$ edges on $12$ vertices. Deterministic greedy shelling starting from facet $\{(0, 0), (0, 2), (1, 1)\}$ produces an explicit ordering of all $60$ facets verified directly against the pure-shelling axiom (Suite 2), with $h$-vector $h = (1, 9, 32, 18)$.

Since every pure shellable $d$-dimensional complex is Cohen–Macaulay over every field and homotopy equivalent to $\bigvee_{h_{d+1}} \mathbb{S}^d$ (`[BW96]`), both $(3, 3)$ and $(3, 4)$ satisfy (1) and (2) and have homotopy types $\bigvee_8 \mathbb{S}^2$ and $\bigvee_{18} \mathbb{S}^2$. This proves Theorem 2. $\square$

---

## 5. Exact $3$-Cut Classification, $f$-Vector, and Homotopy Type for $m, n \ge 4$

Throughout this section, let $m, n \ge 4$. Because $G(m, n) \cong G(n, m)$ and all formulas in Theorem 3 are symmetric in $(m, n)$, we assume without loss of generality that $4 \le m \le n$ whenever orientation matters. Let $V = V(G(m, n))$ ($|V| = mn$). For each of the four corners
$$v_{TL}^{\text{cor}} = (0, 0), \quad v_{TR}^{\text{cor}} = (0, n - 1), \quad v_{BL}^{\text{cor}} = (m - 1, 0), \quad v_{BR}^{\text{cor}} = (m - 1, n - 1),$$
denote its $2$-element neighborhood by $e_c = \{h_c, v_c\}$ (with $h_c$ on the same row as $v_c^{\text{cor}}$ and $v_c$ on the same column) and its unique diagonal interior neighbor by $d_c$:
- $TL$: $v_{TL}^{\text{cor}} = (0, 0)$, $h_{TL} = (0, 1)$, $v_{TL} = (1, 0)$, $d_{TL} = (1, 1)$;
- $TR$: $v_{TR}^{\text{cor}} = (0, n - 1)$, $h_{TR} = (0, n - 2)$, $v_{TR} = (1, n - 1)$, $d_{TR} = (1, n - 2)$;
- $BL$: $v_{BL}^{\text{cor}} = (m - 1, 0)$, $h_{BL} = (m - 1, 1)$, $v_{BL} = (m - 2, 0)$, $d_{BL} = (m - 2, 1)$;
- $BR$: $v_{BR}^{\text{cor}} = (m - 1, n - 1)$, $h_{BR} = (m - 1, n - 2)$, $v_{BR} = (m - 2, n - 1)$, $d_{BR} = (m - 2, n - 2)$.

Since $m, n \ge 4$, the four corner neighborhoods $e_{TL}, e_{TR}, e_{BL}, e_{BR}$ are pairwise disjoint, so their union $E = e_{TL} \sqcup e_{TR} \sqcup e_{BL} \sqcup e_{BR}$ has $|E| = 8$; likewise the four interior vertices $d_{TL}, d_{TR}, d_{BL}, d_{BR}$ are pairwise distinct and disjoint from $E$.

Notice that a $3$-element subset $S \subset V$ is a facet of $\Delta_{mn - 3}(G(m, n))$ if and only if $S$ is a $3$-vertex cut of $G(m, n)$ (i.e., $G(m, n) - S$ is disconnected).

### 5.1 Exact Classification of $3$-Vertex Cuts

**Lemma 4 (Classification of $3$-Vertex Cuts).** *For all $m, n \ge 4$, the facets of $\Delta_{mn - 3}(G(m, n))$ partition into four pairwise disjoint families:*
- **$T_1$ ($4(mn - 3)$ facets):** *$S = e_c \cup \{w\}$ for a corner $c$ and any $w \in V \setminus (e_c \cup \{v_c^{\text{cor}}\})$.*
- **$T_2$ ($2(m - 2) + 2(n - 2)$ facets):** *$S = N(z)$ for a non-corner boundary vertex $z$ (every such $z$ has degree $3$).*
- **$T_3$ ($8$ facets):** *$S = N(\{v_c^{\text{cor}}, u\}) \setminus \{v_c^{\text{cor}}, u\}$ for a corner $c$ and $u \in e_c$ (two per corner).*
- **$T_4$ ($4$ facets):** *$S = N(B_c) \setminus B_c$, where $B_c = \{v_c^{\text{cor}}\} \cup e_c$ is the corner $P_3$ (one per corner).*

*Proof.* *(Sufficiency.)* Removing $S$ isolates $v_c^{\text{cor}}$ (Type 1), $z$ (Type 2), $\{v_c^{\text{cor}}, u\}$ (Type 3), or $B_c$ (Type 4), while leaving at least $mn - 6 \ge 10$ remaining vertices, so $G(m, n) - S$ is disconnected.

*(Pairwise disjointness and sizes.)* Since the four sets $e_c$ are pairwise disjoint, no $3$-set can contain two distinct $e_c$, so $|T_1| = 4(mn - 3)$. Distinct degree-$3$ boundary vertices have distinct neighborhoods, giving $|T_2| = 2(m - 2) + 2(n - 2)$. Every set in $T_3 \cup T_4$ has a unique interior vertex $d_c$, and the four $d_c$ are pairwise distinct for $m, n \ge 4$; at each corner $c$, the two sets in $T_3$ each contain one vertex of $e_c$ and one vertex at $\ell_1$-distance $2$ from $v_c^{\text{cor}}$ on the perpendicular boundary, whereas the set in $T_4$ contains both boundary vertices at $\ell_1$-distance $2$ from $v_c^{\text{cor}}$. Thus $|T_3| = 8$, $|T_4| = 4$, and $T_3 \cap T_4 = \emptyset$. Every set in $T_2$ has two vertices on the same boundary side at distance $2$, whereas every set in $T_3 \cup T_4$ has its two boundary vertices on perpendicular sides, so $T_2 \cap (T_3 \cup T_4) = \emptyset$. Finally, no set in $T_2 \cup T_3 \cup T_4$ contains any $e_c$: for $T_2$, the two boundary vertices of $N(z)$ share a coordinate; for $T_3$ at $TL$, $\{(1, 0), (1, 1), (0, 2)\}$ misses $(0, 1)$, and for $m, n \ge 4$ it misses $e_{TR}$ (since $(1, n - 1)$ has column $\ge 3$), $e_{BL}$ (since $(m - 1, 1)$ has row $\ge 3$), and $e_{BR}$; similarly for $T_4$ at $TL$, $\{(0, 2), (1, 1), (2, 0)\}$ contains no $e_c$ because $(1, n - 1), (m - 1, 1), (m - 1, n - 2)$ all lie outside $\{(0, 2), (1, 1), (2, 0)\}$ for $m, n \ge 4$. Hence $T_1, T_2, T_3, T_4$ are pairwise disjoint.

*(Necessity.)* Suppose $S \subset V$ has $|S| = 3$ and $G(m, n) - S$ is disconnected. Because $m, n \ge 4$ and $|S| = 3$, at least $m - 3 \ge 1$ complete rows and at least $n - 3 \ge 1$ complete columns are disjoint from $S$. Since every intact row meets every intact column outside $S$, their union lies in a single connected component $H_{\text{big}}$ of $G(m, n) - S$.

Let $K$ be any connected component of $G(m, n) - S$ other than $H_{\text{big}}$, and write $N(K) = \{u \in V \setminus K : u \text{ is adjacent to some } v \in K\}$ for its external neighborhood. Then $N(K) \subseteq S$, and $K$ meets no intact row and no intact column. Let $r_{\min} \le r_{\max}$ and $c_{\min} \le c_{\max}$ be the extreme rows and columns of $K$. Because $K$ is connected, its row projection is the interval $[r_{\min}, r_{\max}]$ of length $r(K) = r_{\max} - r_{\min} + 1$. Every row $r \in [r_{\min}, r_{\max}]$ meets $S$, so $r(K) \le 3 < m$; hence $K$ meets at most one of row $0$ and row $m - 1$. Symmetrically, $c(K) = c_{\max} - c_{\min} + 1 \le 3 < n$, so $K$ meets at most one of column $0$ and column $n - 1$. By grid reflections, assume without loss of generality that $r_{\max} \le m - 2$ and $c_{\max} \le n - 2$.

- **Case A ($r_{\min} \ge 1$ and $c_{\min} \ge 1$).** Choosing extreme vertices of $K$ in row $r_{\min}$, row $r_{\max}$, column $c_{\min}$, and column $c_{\max}$ yields four vertices of $S$: one in row $r_{\min} - 1$, one in row $r_{\max} + 1$, one in $[r_{\min}, r_{\max}] \times \{c_{\min} - 1\}$, and one in $[r_{\min}, r_{\max}] \times \{c_{\max} + 1\}$. These are pairwise distinct, contradicting $|S| = 3$.
- **Case B (exactly one of $r_{\min}, c_{\min}$ is $0$).** By symmetry, assume $r_{\min} = 0$ and $c_{\min} \ge 1$. For every row $r \in [0, r_{\max}]$, the leftmost and rightmost vertices of $K$ in row $r$ yield two distinct vertices of $S$ in row $r$. Also row $r_{\max} + 1$ contains a down-neighbor of $K$ in $S$. Thus $|S| \ge 2 r(K) + 1$, forcing $r(K) = 1$, i.e., $K \subseteq \{0\} \times [c_{\min}, c_{\max}]$. Then every column $c \in [c_{\min}, c_{\max}]$ contributes $(1, c) \in S$, alongside $(0, c_{\min} - 1), (0, c_{\max} + 1) \in S$, so $|S| \ge c(K) + 2$, forcing $c(K) = 1$. Hence $K = \{(0, c_{\min})\}$ and $S = N(0, c_{\min}) \in T_2$.
- **Case C ($r_{\min} = 0$ and $c_{\min} = 0$).** For each row $r \in [0, r_{\max}]$, letting $c^*(r) = \max\{c : (r, c) \in K\} \le n - 2$ gives $(r, c^*(r) + 1) \in S$; these $r(K)$ vertices lie in rows $0, \dots, r_{\max}$. In addition, any vertex $(r_{\max}, c) \in K$ has down-neighbor $(r_{\max} + 1, c) \in S$ in row $r_{\max} + 1$. Thus $r(K) + 1 \le |S| = 3$, giving $r(K) \le 2$. Symmetrically, $c(K) \le 2$. Therefore $K \subseteq \{0, 1\} \times \{0, 1\}$. Checking all connected subsets $K \subseteq \{0, 1\} \times \{0, 1\}$ touching both row $0$ and column $0$:
  - $K = \{(0, 0)\}$: $N(K) = e_{TL}$, so $S = e_{TL} \cup \{w\} \in T_1$ (with $w \notin e_{TL} \cup \{(0, 0)\}$);
  - $K = \{(0, 0), (0, 1)\}$ or $\{(0, 0), (1, 0)\}$: $|N(K)| = 3$, giving $S = N(K) \in T_3$;
  - $K = \{(0, 0), (0, 1), (1, 0)\}$: $|N(K)| = 3$, giving $S = N(K) \in T_4$;
  - the four remaining subsets containing $(1, 1)$—namely $\{(0,0),(0,1),(1,1)\}$, $\{(0,0),(1,0),(1,1)\}$, $\{(0,1),(1,0),(1,1)\}$, and $\{0,1\}^2$—have $|N(K)| \in \{4, 4, 5, 4\}$, impossible since $|S| = 3$.

This proves Lemma 4. $\square$

### 5.2 Proof of Theorem 3(1): The Exact $f$-Vector

From Lemma 4,
$$f_2 = |T_1| + |T_2| + |T_3| + |T_4| = 4(mn - 3) + 2(m - 2) + 2(n - 2) + 8 + 4 = 4mn + 2(m + n) - 8.$$
Every vertex $w \in V$ belongs to $e_c \cup \{w\} \in T_1$ for at least three corners $c$, so $f_0 = mn$.

To count $f_1$, let $E_i$ denote the set of edges ($2$-subsets) contained in triangles of $T_i$ ($i = 1, 2, 3, 4$).
1. **Size of $E_1$:** Inside $E$, all $\binom{8}{2} = 28$ pairs appear in $T_1$. Between $E$ and $V \setminus E$, a pair $\{u, w\}$ ($u \in e_c$, $w \notin E$) appears in $e_c \cup \{w\} \in T_1$ unless $w = v_c^{\text{cor}}$, excluding exactly the $8$ grid edges $\{v_c^{\text{cor}}, u\}$ ($u \in e_c$). Thus
   $$|E_1| = 28 + 8(mn - 8) - 8 = 8mn - 44.$$
2. **Edges in $(E_2 \cup E_3 \cup E_4) \setminus E_1$:** None of the $8$ excluded grid edges $\{v_c^{\text{cor}}, u\}$ ($u \in e_c$) lies in $T_2 \cup T_3 \cup T_4$: a corner $v_c^{\text{cor}}$ appears only in the two $T_2$-triangles $N(h_c)$ and $N(v_c)$, neither of which contains $h_c$ or $v_c$. Hence an edge of $E_2 \cup E_3 \cup E_4$ lies outside $E_1$ if and only if both of its endpoints lie in $V \setminus E$.
   - *Contribution of $E_4$:* Each $T_4$-triangle has two edges involving $d_c$ (e.g., $\{(1, 1), (0, 2)\}$ and $\{(1, 1), (2, 0)\}$ at $TL$, which already lie in $E_2$ via $N(0, 1)$ and $N(1, 0)$) plus one diagonal boundary-to-boundary edge (e.g., $\{(0, 2), (2, 0)\}$). This diagonal edge avoids $E$ if and only if $(0, 2) \notin E$ (i.e., $n \ge 5$) and $(2, 0) \notin E$ (i.e., $m \ge 5$), and is clearly absent from $E_2 \cup E_3$. This contributes $4 \cdot \mathbf{1}_{m \ge 5,\, n \ge 5}$ edges.
   - *Contribution of $E_3$:* Every triangle of $T_3$ contains one vertex of $e_c \subset E$; its sole edge avoiding that vertex (e.g., $\{(1, 1), (0, 2)\}$ or $\{(1, 1), (2, 0)\}$ at $TL$) already lies in $E_2$. Thus $E_3 \setminus (E_1 \cup E_2) = \emptyset$.
   - *Contribution of $E_2 \setminus E_1$:* First, the $4$ corner-diagonal edges $\{v_c^{\text{cor}}, d_c\}$ each lie in two $T_2$-triangles and avoid $E$ for all $m, n \ge 4$. Next, for any single boundary side of length $L \in \{m, n\}$ (say the top side, row $0$, with triangles $N(0, c) = \{(0, c - 1), (0, c + 1), (1, c)\}$ for $1 \le c \le L - 2$), the only vertices of $E$ in rows $0$ and $1$ that can appear in these triangles are $(0, 1)$ and $(0, L - 2)$. Excluding the two corner-diagonal edges $\{(0, 0), (1, 1)\}$ and $\{(0, L - 1), (1, L - 2)\}$ already counted:
     - left-slanted edges $\{(0, c - 1), (1, c)\}$ avoiding $E$: $c \in \{3, \dots, L - 2\}$, giving $0$ for $L = 4$ and $L - 4$ for $L \ge 5$;
     - right-slanted edges $\{(0, c + 1), (1, c)\}$ avoiding $E$: $c \in \{1, \dots, L - 4\}$, giving $0$ for $L = 4$ and $L - 4$ for $L \ge 5$;
     - horizontal straddling edges $\{(0, c - 1), (0, c + 1)\}$ avoiding $E$: requires $\{c - 1, c + 1\} \cap \{1, L - 2\} = \emptyset$, i.e., $c \notin \{2, L - 3\}$ (and at $L = 4$, $c = 1$ hits $2 = L - 2$ and $c = 2$ hits $1$). This gives $0$ for $L = 4$; $2$ for $L = 5$ (since the two excluded indices $c = 2$ and $c = L - 3 = 2$ coincide, leaving $c \in \{1, 3\}$); and $(L - 2) - 2 = L - 4$ for $L \ge 6$.
     Summing yields exactly $\sigma(L)$ edges per side of length $L$. Because $m, n \ge 4$, opposite sides lie in disjoint pairs of rows/columns, and perpendicular sides share only the four already-separated corner-diagonal edges $\{v_c^{\text{cor}}, d_c\}$.

Combining all disjoint edge sets gives
$$f_1 = (8mn - 44) + 4 + 4\cdot\mathbf{1}_{m \ge 5,\, n \ge 5} + 2\sigma(m) + 2\sigma(n) = 8mn - 40 + 4\cdot\mathbf{1}_{m \ge 5,\, n \ge 5} + 2\sigma(m) + 2\sigma(n),$$
proving Theorem 3(1). $\square$

### 5.3 Proof of Theorem 3(2): Five-Stage Collapse and Exact Homotopy Type

Assume $4 \le m \le n$ with $(m, n) \ne (4, 4)$, so $n \ge 5$. Partition $T_1$ into three disjoint subsets:
- $T_{1a} = \{e_c \cup \{w\} : w \in E \setminus e_c\}$ ($24$ triangles; call this $2$-dimensional subcomplex $\mathcal{T}_8$);
- $T_{1b}^{\text{int}} = \{e_c \cup \{d_c\} : c \in \{TL, TR, BL, BR\}\}$ ($4$ triangles);
- $T_{1b}^{\circ} = T_1 \setminus (T_{1a} \cup T_{1b}^{\text{int}})$ ($4(mn - 10)$ triangles).

Recall that an elementary simplicial collapse removes a $(2, 1)$-pair $(t, e)$ where $e \subset t$ is a *free* $1$-face (contained in $t$ and in no other remaining $2$-simplex), preserving homotopy type (`[Koz08, Chapter 6]`). We collapse all triangles outside $\mathcal{T}_8$ in five explicit stages:

1. **Stage 1 (Collapse $T_{1b}^{\circ}$).** Take any $t = \{h_c, v_c, w\} \in T_{1b}^{\circ}$, so $w \notin E \cup \{v_c^{\text{cor}}, d_c\}$. Because $w \notin E$ and the four sets $e_{c'}$ are pairwise disjoint, $t$ is the unique triangle of $T_1$ containing $\{h_c, w\}$ and also the unique triangle of $T_1$ containing $\{v_c, w\}$. By symmetry of the four corners (for $c = TL$, $h_{TL} = (0, 1)$, $v_{TL} = (1, 0)$), we check which $w \notin E \cup \{(0, 0), (1, 1)\}$ share a triangle of $T_2 \cup T_3 \cup T_4$ with $h_{TL}$ or $v_{TL}$:
   - Because $n \ge 5$, $(0, 1) \ne (0, n - 3)$, so $h_{TL} = (0, 1)$ appears in no $T_3$- or $T_4$-triangle of $TR, BL, BR$. The only triangles of $T_2 \cup T_3 \cup T_4$ containing $(0, 1)$ are $N(0, 2) = \{(0, 1), (0, 3), (1, 2)\} \in T_2$ and $\{(0, 1), (1, 1), (2, 0)\} \in T_3$. Thus $\{h_{TL}, w\}$ is contained in another triangle only for $w \in B(h_{TL}) := \{(0, 3), (1, 2), (2, 0)\}$.
   - Similarly, the only triangles of $T_2 \cup T_3 \cup T_4$ containing $v_{TL} = (1, 0)$ are $N(2, 0) = \{(1, 0), (3, 0), (2, 1)\} \in T_2$, $\{(1, 0), (1, 1), (0, 2)\} \in T_3$, and (only when $m = 4$) the $BL$ triangles $\{(1, 0), (2, 1), (3, 1)\} \in T_3$ and $\{(1, 0), (2, 1), (3, 2)\} \in T_4$. Thus $\{v_{TL}, w\}$ is contained in another triangle only for $w \in \{(0, 2), (2, 1), (3, 0), (3, 2)\}$.
   Since $B(h_{TL}) \cap \{(0, 2), (2, 1), (3, 0), (3, 2)\} = \emptyset$, pairing $t$ with $\{v_c, w\}$ when $w \in B(h_c)$ (defined symmetrically at all four corners) and with $\{h_c, w\}$ otherwise collapses all of $T_{1b}^{\circ}$.

2. **Stage 2 (Collapse $T_4$).** Remaining triangles are $T_{1a} \cup T_{1b}^{\text{int}} \cup T_2 \cup T_3 \cup T_4$. At $TL$, pair $t = \{(0, 2), (1, 1), (2, 0)\}$ with its diagonal edge $e = \{(0, 2), (2, 0)\}$ (and symmetrically at the other three corners). Because $n \ge 5$, $(0, 2) \notin E \cup \{d_c\}$, so $e$ lies in no triangle of $T_{1a} \cup T_{1b}^{\text{int}}$; $e$ spans row $0$ to row $2$ and column $0$ to column $2$, so $e$ lies in no triangle of $T_2$; and by inspection no triangle of $T_3$ or other triangle of $T_4$ contains both $(0, 2)$ and $(2, 0)$ (since $m \ge 4, n \ge 5$). Thus all four triangles of $T_4$ collapse.

3. **Stage 3 (Collapse $T_2$).** Remaining triangles are $T_{1a} \cup T_{1b}^{\text{int}} \cup T_2 \cup T_3$.
   - *Corner-adjacent boundary vertices* (e.g., $z = (0, 1)$ or $z = (1, 0)$): pair $N(z)$ with its boundary-straddling edge (e.g., $\{(0, 0), (0, 2)\}$ or $\{(0, 0), (2, 0)\}$). Since $(0, 0)$ lies in no triangle of $T_{1a} \cup T_{1b}^{\text{int}} \cup T_3$, the only remaining triangles containing $(0, 0)$ are $N(0, 1)$ and $N(1, 0)$, which share only $\{(0, 0), (1, 1)\}$. Thus these $8$ edges are free.
   - *Interior-side boundary vertices* (e.g., $z = (0, c)$ with $2 \le c \le n - 3$, or $z = (r, 0)$ with $2 \le r \le m - 3$, and symmetrically on bottom and right): pair $N(z)$ with $\{(0, c - 1), (1, c)\}$ (resp. $\{(r - 1, 0), (r, 1)\}$). Because $2 \le c \le n - 3$ and $m \ge 4$ (resp. $2 \le r \le m - 3$ and $n \ge 5$), the interior vertex $(1, c)$ (resp. $(r, 1)$) lies outside $E \cup \{d_{TL}, d_{TR}, d_{BL}, d_{BR}\}$ and has $z$ as its unique boundary neighbor. Hence $N(z)$ is the unique remaining triangle containing that interior vertex, so the chosen edge is free.

4. **Stage 4 (Collapse $T_3$).** Remaining triangles are $T_{1a} \cup T_{1b}^{\text{int}} \cup T_3$. At $TL$, pair $\{(1, 0), (1, 1), (0, 2)\}$ with $\{(1, 1), (0, 2)\}$ and $\{(0, 1), (1, 1), (2, 0)\}$ with $\{(1, 1), (2, 0)\}$ (and symmetrically at the other corners). Since $d_{TL} = (1, 1) \notin E$ is distinct from the other $d_c$, the only remaining triangles containing $(1, 1)$ are the two $TL$ triangles of $T_3$ and $\{(0, 1), (1, 0), (1, 1)\} \in T_{1b}^{\text{int}}$, none of which shares $\{(1, 1), (0, 2)\}$ or $\{(1, 1), (2, 0)\}$. All $8$ triangles of $T_3$ collapse.

5. **Stage 5 (Collapse $T_{1b}^{\text{int}}$).** Remaining triangles are $T_{1a} \cup T_{1b}^{\text{int}}$. Each $t = \{h_c, v_c, d_c\} \in T_{1b}^{\text{int}}$ is the unique remaining triangle containing $d_c \notin E$, so pairing $t$ with $\{h_c, d_c\}$ collapses all $4$ triangles of $T_{1b}^{\text{int}}$.

Let $X_{\text{red}}$ be the resulting $2$-dimensional subcomplex. Its $2$-simplices are precisely the $24$ triangles of $\mathcal{T}_8 = T_{1a}$, its vertex set is still $V$ ($f_0 = mn$), and its number of edges is $f_1^{\text{rem}} = f_1 - (f_2 - 24)$. Since elementary collapses preserve homotopy type, $\Delta_{mn - 3}(G(m, n)) \simeq X_{\text{red}}$.

**Claim (Every $w \in V \setminus E$ retains at least one edge to $E$ in $X_{\text{red}}$).**
- For $w = d_c$, the edge $\{v_c, d_c\}$ is never removed in Stages 1–5.
- For a corner $w = v_c^{\text{cor}}$, Stage 1 retains one edge from $w$ to the opposite corner's $e_{c_{\text{opp}}}$, and Stages 2–5 never touch that edge.
- For any other boundary vertex $w \notin E$, Stage 1 retains $4$ edges from $w$ to the four disjoint pairs $e_1, e_2, e_3, e_4$; Stage 2 removes at most $2$ of them (and only when $m = 4$), while Stage 3 removes only edges from $w$ to corners or to interior vertices outside $E$, and Stages 4–5 remove only edges incident to $d_c$. At least $2$ edges from $w$ to $E$ survive.
- For any interior vertex $w \notin \{d_c\}$, Stage 1 retains $4$ edges from $w$ to $E$; Stages 2, 4, 5 do not touch $w$; and Stage 3 removes at most $2$ edges incident to $w$ (at most one from a horizontal side since $m \ge 4$ and at most one from a vertical side since $n \ge 5$). At least $2$ edges from $w$ to $E$ survive.

Now choose one surviving edge $e_w \in X_{\text{red}}$ connecting each $w \in V \setminus E$ to $E$, and form the subgraph
$$F_{\text{tree}} \;=\; \{e_{TL}, e_{TR}, e_{BL}, e_{BR}\} \;\cup\; \bigl\{\{h_{TL}, h_{TR}\},\, \{h_{TL}, h_{BL}\},\, \{h_{TL}, h_{BR}\}\bigr\} \;\cup\; \{e_w : w \in V \setminus E\}.$$
Since the four $e_c$ are disjoint, the three edges from $h_{TL}$ join them into an $8$-vertex tree on $E$ (contained in the $1$-skeleton $K_8$ of $\mathcal{T}_8$), and each $e_w$ attaches a leaf $w \notin E$ to $E$. Thus $F_{\text{tree}}$ is a spanning tree of $X_{\text{red}}$ ($mn - 1$ edges), and in particular a contractible subcomplex of the finite CW complex $X_{\text{red}}$.

By Hatcher `[Hat02, Proposition 0.17]`, the quotient map $X_{\text{red}} \to X_{\text{red}} / F_{\text{tree}}$ is a homotopy equivalence. We evaluate $X_{\text{red}} / F_{\text{tree}}$ in two steps:
1. First collapse the four pairwise disjoint edges $e_1, e_2, e_3, e_4$ separately to four distinct vertices $p_1, p_2, p_3, p_4$. Observe that the $24$ triangles of $\mathcal{T}_8$ partition into $6$ hollow tetrahedra $\partial \Delta^3(e_i \cup e_j) \cong \mathbb{S}^2$ ($1 \le i < j \le 4$), intersecting only along the $e_i$. Collapsing $e_i \to p_i$ and $e_j \to p_j$ separately transforms $\partial \Delta^3(e_i \cup e_j)$ into a $2$-sphere $S_{ij} \cong \mathbb{S}^2$ with poles $p_i$ and $p_j$, four meridian $1$-cells (the four crossing edges between $e_i$ and $e_j$), and four bigon $2$-cells. Distinct spheres $S_{ij}$ meet only at $\{p_1, p_2, p_3, p_4\}$.
2. Next collapse the $3$-star tree $T = \{\gamma_{12}, \gamma_{13}, \gamma_{14}\}$ (the images of $\{h_{TL}, h_{TR}\}, \{h_{TL}, h_{BL}\}, \{h_{TL}, h_{BR}\}$, which are single meridians inside $S_{12}, S_{13}, S_{14}$) together with the $mn - 8$ leaf edges $e_w$ to a single basepoint $p_*$.
   - For $j \in \{2, 3, 4\}$, collapsing the meridian $\gamma_{1j}$ inside $S_{1j}$ yields $S_{1j} / \gamma_{1j} \cong \mathbb{S}^2$ attached at $p_*$.
   - For $\{i, j\} \in \{\{2, 3\}, \{2, 4\}, \{3, 4\}\}$, no arc inside $S_{ij}$ is collapsed, while its two poles $p_i, p_j$ are identified at $p_*$; by `[Hat02, Example 0.8]`, $S_{ij} / \{p_i \sim p_j\} \simeq \mathbb{S}^2 \vee \mathbb{S}^1$ via a basepoint-preserving homotopy equivalence of well-pointed CW complexes (so replacing each summand inside the wedge at $p_*$ preserves homotopy type).
   - Every remaining edge of $X_{\text{red}}$ outside $\mathcal{T}_8 \cup F_{\text{tree}}$ has both endpoints collapsed to $p_*$, attaching a wedge summand $\mathbb{S}^1$ at $p_*$. Since $\mathcal{T}_8$ has $\binom{8}{2} = 28$ edges and $F_{\text{tree}}$ uses $mn - 8$ edges outside $\mathcal{T}_8$, the number of such remaining edges is $(f_1^{\text{rem}} - 28) - (mn - 8) = f_1^{\text{rem}} - mn - 20$.

Combining the six $\mathbb{S}^2$ summands and $3 + (f_1^{\text{rem}} - mn - 20)$ circle summands yields
$$\Delta_{mn - 3}(G(m, n)) \;\simeq\; X_{\text{red}} / F_{\text{tree}} \;\simeq\; \left(\bigvee_{6} \mathbb{S}^2\right) \;\vee\; \left(\bigvee_{\beta_1(m, n)} \mathbb{S}^1\right),$$
where
$$\beta_1(m, n) = f_1^{\text{rem}} - mn - 17 = 7 - f_0 + f_1 - f_2 = 3mn - 2(m + n) - 25 + 4\cdot\mathbf{1}_{m \ge 5,\, n \ge 5} + 2\sigma(m) + 2\sigma(n).$$
For $m = 4, n = 5$ we have $\beta_1(4, 5) = 60 - 18 - 25 + 8 = 25$, and $\beta_1(m, n)$ is strictly increasing in both $m$ and $n$ for $4 \le m \le n$, $(m, n) \ne (4, 4)$, so $\beta_1(m, n) \ge 25$. This proves Theorem 3(2). $\square$

### 5.4 The Exceptional Grid $G(4, 4)$ (Theorem 3(3))

At $(m, n) = (4, 4)$, both $(0, 2) = h_{TR}$ and $(2, 0) = v_{BL}$ belong to $E$, so all four $T_4$-diagonal edges lie inside $E$ and Stage 2 cannot collapse $T_4$. Instead, collapsing $T_{1b}^{\circ}$ and $T_2$ leaves a $40$-triangle core consisting of $\mathcal{T}_8$ ($24$ triangles) together with four $4$-triangle cones from the four interior vertices $d_c$ over $4$-cycles in $E$ (one triangle each from $T_{1b}^{\text{int}}$ and $T_4$ and two from $T_3$ at each corner). Under the quotient $e_i \to p_i$, these four cones map to four $2$-disks whose boundaries traverse four triangular $3$-cycles along meridians of the six spheres $S_{ij}$ (each homotopic rel $\{p_i, p_j\}$ to the corresponding edge of $K_4(p_1, p_2, p_3, p_4)$ inside $S_{ij}$), killing $H_1(\mathcal{T}_8) \cong \mathbb{Z}^3$ and generating one additional $2$-cycle together with hemispheres of the $S_{ij}$, raising $\tilde{\beta}_2$ from $6$ to $7$.

Exact integer Smith Normal Form of the boundary matrices $\partial_1$ and $\partial_2$ of $\Delta_{13}(G(4, 4))$ ($f = (16, 88, 72)$) in `src/verify_grid_cut_complex.py` (Suite 5) yields invariant factors all equal to $1$, with $\mathrm{rank}(\partial_1) = 15$ and $\mathrm{rank}(\partial_2) = 65$, proving torsion-free reduced integral homology
$$\tilde{H}_*(\Delta_{13}(G(4, 4)); \mathbb{Z}) \;\cong\; \bigl(0,\, \mathbb{Z}^8,\, \mathbb{Z}^7\bigr).$$

---

## 6. Computational Verification Summary

All computational claims and structural witnesses are verified deterministically in pure exact-integer Python (`src/verify_grid_cut_complex.py`, using only `itertools.combinations`, with zero floating-point arithmetic):

| Suite | Scope Verified | Result |
| :--- | :--- | :--- |
| Suite 1 | Theorem 1 structural decompositions across $407$ triples $(m, n, k)$ ($m = 3, 5 \le n \le 10$ and $4 \le m \le n \le 8$, all $k \in \{10\} \cup \{12, \dots, mn - 3\}$), plus direct full enumeration of $\Delta_k(G')$ across $57$ triples ($m, n \le 6, mn \le 30$) | PASS |
| Suite 2 | Theorem 2 explicit pure shellings verified against the exact shelling axiom for $\Delta_6(G(3, 3))$ ($36$ facets, $h = (1, 6, 21, 8)$) and $\Delta_9(G(3, 4))$ ($60$ facets, $h = (1, 9, 32, 18)$) | PASS |
| Suite 3 | Theorem 3(1) exhaustive $3$-cut classification ($T_1 \sqcup T_2 \sqcup T_3 \sqcup T_4$) and exact $f$-vector across all $15$ grids $4 \le m \le n \le 8$ | PASS |
| Suite 4 | Theorem 3(2) five-stage elementary collapse to $\mathcal{T}_8$ ($24$ triangles) and explicit spanning tree $F_{\text{tree}}$ across all $14$ grids $4 \le m \le n \le 8$, $(m, n) \ne (4, 4)$ | PASS |
| Suite 5 | Exact integer Smith Normal Form $\tilde{H}_*(\Delta_{mn - 3}(G(m, n)); \mathbb{Z})$ for $G(3, 3)$, $G(3, 4)$, $G(3, 5)$ ($\tilde{\beta} = (0, 6, 17)$), $G(3, 6)$ ($\tilde{\beta} = (0, 9, 19)$), $G(4, 4)$ ($\tilde{\beta} = (0, 8, 7)$, core $= 40$ triangles), and $G(4, 5)$ ($\tilde{\beta} = (0, 25, 6)$), all torsion-free | PASS |
| Suite 6 | Exhaustive $k = 11$ ($13$-vertex) $1$-link boundary check across all $665$ induced $13$-vertex subgraphs of $G(3, 5)$ ($105$) and $G(4, 4)$ ($560$) | PASS |

---

## References

- `[BDJRSX24]` M. Bayer, M. Denker, M. Jelić Milutinović, R. Rowlands, S. Sundaram, and L. Xue, *Topology of cut complexes of graphs*, SIAM J. Discrete Math. **38**(2) (2024), 1630–1675. `arXiv:2304.13675`
- `[BDJMSX25]` M. Bayer, M. Denker, M. Jelić Milutinović, S. Sundaram, and L. Xue, *Topology of Cut Complexes II*, SIAM J. Discrete Math. **39**(2) (2025), 1123–1157. `doi:10.1137/24M1676077`, `arXiv:2407.08158`
- `[BW96]` A. Björner and M. L. Wachs, *Shellable nonpure complexes and posets. I*, Trans. Amer. Math. Soc. **348**(4) (1996), 1299–1327.
- `[CHRS26]` H. Chandrakar, N. R. Hazra, D. Rout, and A. Singh, *Topology of total cut complexes and cut complexes of grid graphs*, SIAM J. Discrete Math. **40**(2) (2026), 760–788. `doi:10.1137/24M1687716`, `arXiv:2408.07646`
- `[Hat02]` A. Hatcher, *Algebraic Topology*, Cambridge University Press, Cambridge, 2002.
- `[Koz08]` D. Kozlov, *Combinatorial Algebraic Topology*, Algorithms and Computation in Mathematics **21**, Springer, Berlin, 2008.
- `[Sta96]` R. P. Stanley, *Combinatorics and Commutative Algebra*, 2nd ed., Progress in Mathematics **41**, Birkhäuser, Boston, 1996.
