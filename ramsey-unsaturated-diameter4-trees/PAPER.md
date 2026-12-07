# Refuting the Balister–Lehel–Schelp Bipartite-Chord Conjecture at Diameter Four and Classifying Bipartite Chords of High-Degree Diameter-Four Trees

**Author:** Omar  
**Date:** December 4, 2026

---

## Abstract

A graph $G$ is *Ramsey unsaturated* if there exists an edge $e \in E(\overline{G})$ such that $R(G + e) = R(G)$, and *Ramsey saturated* otherwise. Balister, Lehel, and Schelp (2006) proved that stars $K_{1, n-1}$ are Ramsey saturated whereas paths $P_n$ ($n \ge 5$) and the once-subdivided star $S_n$ ($n \ge 5$) are Ramsey unsaturated, and posed two conjectures (recorded in Radziszowski's Dynamic Survey DS1, rev. #18, §§5.4(h), 5.18(d)): **Conjecture 4**, that every non-star tree of order $n \ge 5$ is Ramsey unsaturated; and **Conjecture 5**, that for every non-star tree $T$ of order $n \ge 5$ and *every* non-edge $e$ such that $T + e$ is bipartite, $R(T + e) = R(T)$. Subsequent work by Ho (2010) and Bahls–Spencer (2013) proved both conjectures for all trees of diameter $3$.

We refute **Conjecture 5** for an explicit infinite family of diameter-$4$ trees—the minimum diameter at which a counterexample can exist—while simultaneously proving **Conjecture 4** for the same family and **Conjecture 5** for a closely related diameter-$4$ spider family. Specifically, for $\Delta \ge 4$, let $T_\Delta := T(2, 1; \Delta - 2)$ be the diameter-$4$ tree of order $n = \Delta + 4$ obtained from a star $K_{1, \Delta}$ with center $c$ by attaching two leaves $x_1, x_1'$ to a neighbor $b_1$ of $c$ and one leaf $x_2$ to a second neighbor $b_2$ of $c$, leaving $\Delta - 2$ leaves $y_1, \dots, y_{\Delta - 2}$ on $c$. Up to automorphism, $T_\Delta$ has exactly four bipartite chords: $e_1 = x_1 y_1$, $e_2 = x_1 b_2$, $e_3 = x_2 y_1$, and $e_4 = x_2 b_1$. We establish the complete classification of all four orbits for sufficiently large $\Delta$:

1. **Refutation of Conjecture 5 (Theorem 1.1):** For every $\Delta \ge 4$ and both bipartite chords $e \in \{e_2, e_3\}$, the $2$-coloring $G_1(\Delta) = (K_\Delta \sqcup K_\Delta) + M$ of $K_{2\Delta}$ yields $R(T_\Delta + e) \ge 2\Delta + 1$. On the other hand, Sun (2021, Theorem 3.1) proved $R(T_\Delta) = R(K_{1, \Delta})$ for odd $\Delta \ge 19$ and even $\Delta \ge 26$; we include a short, self-contained proof for all $\Delta \ge 23$ that additionally covers the remaining even case $\Delta = 24$ ($n = 28$) and establishes the degree-bounding framework used below. Combining these bounds yields $R(T_\Delta + e_2) > R(T_\Delta)$ and $R(T_\Delta + e_3) > R(T_\Delta)$ for every $\Delta \in \{19, 21\}$ and every $\Delta \ge 23$ (every order $n \in \{23, 25\}$ and every $n \ge 27$, both parities), refuting Conjecture 5 at diameter $4$.
2. **Positive resolution of Conjecture 4 for $T_\Delta$ (Theorem 1.2):** For every $\Delta \ge 32$ ($n \ge 36$),
   $$R(T_\Delta + e_1) = R(T_\Delta) = R(K_{1, \Delta}).$$
   Hence $T_\Delta$ is Ramsey unsaturated (Conjecture 4 holds) yet fails Conjecture 5, separating the two conjectures on an infinite family of trees.
3. **Exact parity-sensitive Ramsey number for $e_4$ (Theorem 1.3):** For every even $\Delta \ge 6$, an explicit $2$-coloring $G_2(\Delta)$ of $K_{2\Delta - 1}$ shows $R(T_\Delta + e_4) \ge 2\Delta$, and for every $\Delta \ge 34$ (both parities),
   $$R(T_\Delta + e_4) = 2\Delta.$$
   Consequently, $R(T_\Delta + e_4) = R(T_\Delta) + 1$ for every even $\Delta \ge 34$ (giving a third Conjecture 5 failure for even $\Delta$), while $R(T_\Delta + e_4) = R(T_\Delta)$ for every odd $\Delta \ge 35$.
4. **Positive resolution of Conjecture 5 for diameter-$4$ unbalanced spiders (Corollary 1.4):** Let $U_\Delta := T(1, 1; \Delta - 2)$ be the diameter-$4$ tree of order $n = \Delta + 3$ obtained by attaching one leaf each to two neighbors of $c$. Up to automorphism, $U_\Delta$ has exactly two bipartite chords ($x_1 y_1$ and $x_1 b_2$), and both resulting supergraphs are proper subgraphs of $T_\Delta + e_1$. Hence for every $\Delta \ge 32$ and every bipartite chord $e$ of $U_\Delta$, $R(U_\Delta + e) = R(U_\Delta) = R(K_{1, \Delta})$.

We also generalize the $G_1(\Delta)$ lower-bound obstruction to arbitrary multi-branch diameter-$4$ trees $T(d_1, \dots, d_m; \Delta - m)$ (Proposition 1.5), identifying the exact branching threshold behind the failure of Conjecture 5. All proofs are completely elementary and self-contained; a companion exact integer verification script checks the chord-orbit classifications, subgraph embeddings, explicit $G_1(\Delta)$ and $G_2(\Delta)$ colorings on small $\Delta$, and the listed arithmetic threshold inequalities.

---

## 1. Introduction and Main Results

For a graph $G$, let $R(G) := R(G, G)$ denote the diagonal two-color Ramsey number: the smallest positive integer $N$ such that every red–blue edge coloring of the complete graph $K_N$ contains a monochromatic copy of $G$. Following Balister, Lehel, and Schelp **[BalLS06]**, a graph $G$ is called *Ramsey unsaturated* if there exists a non-edge $e \in E(\overline{G})$ such that $R(G + e) = R(G)$, and *Ramsey saturated* if $R(G + e) > R(G)$ for every $e \in E(\overline{G})$.

Because adding an edge $e$ to a star $K_{1, n-1}$ creates a triangle (making $K_{1, n-1} + e$ non-bipartite and hence forcing $R(K_{1, n-1} + e) \ge 2n - 1 > R(K_{1, n-1})$ for $n \ge 4$), every star $K_{1, n-1}$ is Ramsey saturated **[BalLS06]**. In contrast, Balister, Lehel, and Schelp proved that paths $P_n$ ($n \ge 5$, Theorem 4) and the once-subdivided star $S_n$ ($n \ge 5$, Lemma 4) are Ramsey unsaturated, and posed the following two conjectures **[BalLS06, Conjectures 4 and 5]** (see also Radziszowski **[Rad26, §§5.4(h), 5.18(d)]**):

- **Conjecture 4 (Balister–Lehel–Schelp, 2006).** *Every non-star tree of order $n \ge 5$ is Ramsey unsaturated.*
- **Conjecture 5 (Balister–Lehel–Schelp, 2006).** *If $T$ is a non-star tree of order $n \ge 5$, then $R(T + e) = R(T)$ for each edge $e \in E(\overline{T})$ such that $T + e$ is bipartite.*

Notice that if $T + e$ is non-bipartite, then the red–blue coloring of $K_{2n-2}$ whose red class is $K_{n-1, n-1}$ (or whose blue class is $K_{n-1} \sqcup K_{n-1}$) gives $R(T + e) \ge 2n - 1$ **[BuEr76]**, which exceeds $R(T)$ for trees with $R(T) \le 2n - 2$. Thus bipartite chords are the natural candidates for preserving $R(T)$.

Both conjectures were verified for all trees of diameter $3$ (double stars) by Ho **[Ho10, Theorem 2.4]** and Bahls–Spencer **[BahSp13]**. (For a diameter-$3$ tree, all bipartite chords lie in a single automorphism orbit—joining a leaf of one internal vertex to a leaf of the other—so Conjectures 4 and 5 coincide at diameter $3$.) For trees of diameter at least $4$, however, Conjectures 4 and 5 had remained open beyond paths.

In this paper we resolve Conjecture 5 in the negative already at **diameter $4$**—the minimum possible diameter for a counterexample—while proving Conjecture 4 for the very same counterexample family and proving Conjecture 5 for the neighboring diameter-$4$ spider family.

### 1.1 Notation and Bipartite Chord Orbits

For integers $m \ge 2$, $d_1 \ge d_2 \ge \dots \ge d_m \ge 1$, and $\ell \ge 0$, let $T(d_1, \dots, d_m; \ell)$ denote the diameter-$4$ tree with:
- a center vertex $c$ of degree $\Delta := m + \ell$;
- $m$ internal neighbors $b_1, \dots, b_m$ of $c$, where each $b_i$ is adjacent to $d_i$ level-$2$ leaves $B_i = \{x_{i, 1}, \dots, x_{i, d_i}\}$ (so $\deg(b_i) = d_i + 1$); and
- $\ell$ level-$1$ leaves $L_1 = \{y_1, \dots, y_\ell\}$ adjacent to $c$.

Its vertex set has size $n = 1 + \Delta + \sum_{i=1}^m d_i$, with bipartition
$$V_1 = \{c\} \cup \bigcup_{i=1}^m B_i, \qquad V_2 = \{b_1, \dots, b_m\} \cup L_1.$$
Our primary family is the diameter-$4$ tree
$$T_\Delta := T(2, 1; \Delta - 2) \qquad (\Delta \ge 4),$$
of order $n = \Delta + 4$, with $B_1 = \{x_1, x_1'\}$, $B_2 = \{x_2\}$, and $L_1 = \{y_1, \dots, y_{\Delta - 2}\}$, so $|V_1| = 4$ and $|V_2| = \Delta$. Since $\Delta \ge 4 > 3 = \deg(b_1) > 2 = \deg(b_2) > 1$, the automorphism group $\operatorname{Aut}(T_\Delta) \cong S_2 \times S_{\Delta - 2}$ fixes $c, b_1, b_2, x_2$ individually, acts transitively on $\{x_1, x_1'\}$, and acts transitively on $L_1 = \{y_1, \dots, y_{\Delta - 2}\}$. Since $c$ is already adjacent to all of $V_2$, every bipartite chord $e \in E(\overline{T_\Delta})$ joins a vertex in $\{x_1, x_1', x_2\}$ to a non-adjacent vertex in $V_2 = \{b_1, b_2\} \cup L_1$. Under $\operatorname{Aut}(T_\Delta)$, these $3\Delta - 3$ bipartite chords partition into **exactly four automorphism orbits**:
- **$e_1 = x_1 y_1$** (leaf of $b_1$ to level-$1$ leaf; orbit size $2(\Delta - 2)$),
- **$e_2 = x_1 b_2$** (leaf of $b_1$ to internal vertex $b_2$; orbit size $2$),
- **$e_3 = x_2 y_1$** (leaf of $b_2$ to level-$1$ leaf; orbit size $\Delta - 2$),
- **$e_4 = x_2 b_1$** (leaf of $b_2$ to internal vertex $b_1$; orbit size $1$).

Our companion diameter-$4$ unbalanced spider family (denoted $U_\Delta$ to distinguish it from the diameter-$3$ once-subdivided star $S_n$ of **[BalLS06]**) is
$$U_\Delta := T(1, 1; \Delta - 2) \qquad (\Delta \ge 4),$$
of order $n = \Delta + 3$, with $B_1 = \{x_1\}$, $B_2 = \{x_2\}$, and $L_1 = \{y_1, \dots, y_{\Delta - 2}\}$. Here $\operatorname{Aut}(U_\Delta) \cong S_2 \times S_{\Delta - 2}$ swaps the branches $(b_1, x_1) \leftrightarrow (b_2, x_2)$ and permutes $L_1$, so its $2\Delta - 2$ bipartite chords form **exactly two automorphism orbits**:
- **$e_1^U = x_1 y_1$** (orbit size $2(\Delta - 2)$),
- **$e_2^U = x_1 b_2$** (orbit size $2$).

Recall the classical star Ramsey number of Burr and Roberts **[BuRo73]** (see also Harary **[Har72]**):
$$R(K_{1, \Delta}) = \begin{cases} 2\Delta - 1 & \text{if } \Delta \text{ is even,} \\ 2\Delta & \text{if } \Delta \text{ is odd.} \end{cases}$$
Since $K_{1, \Delta} \subseteq T_\Delta$ and $K_{1, \Delta} \subseteq U_\Delta$, we always have $R(T_\Delta) \ge R(K_{1, \Delta})$ and $R(U_\Delta) \ge R(K_{1, \Delta})$. (Note also that for $\Delta \ge 8$, the Burr–Erdős bipartition lower bound $b(T_\Delta) = \max\{2\Delta - 1, \Delta + 7\}$ **[BuEr76, GrHK79]** equals $2\Delta - 1 \le R(K_{1, \Delta})$.)

Note that the tree $T_\Delta = T(2, 1; \Delta - 2)$ coincides with the tree $T''_n$ ($n = \Delta + 4$) studied by Sun **[Sun21]**, who proved $R(T''_n) = 2n - 9 = 2\Delta - 1$ for even $n > 29$ (even $\Delta \ge 26$) and $R(T''_n) = 2n - 8 = 2\Delta$ for odd $n > 22$ (odd $\Delta \ge 19$) **[Sun21, Theorem 3.1]** (cf. **[Rad26, §5.4(l)]**, which summarizes Sun's work under $\Delta \ge n - 3$).

### 1.2 Main Theorems

**Theorem 1.1 (Baseline $R(T_\Delta)$ and refutation of Conjecture 5).**
1. *(Self-contained proof recovering **[Sun21, Theorem 3.1]** for $\Delta \ge 23$ and adding $\Delta = 24$.)* *For every integer $\Delta \ge 23$ (every order $n = \Delta + 4 \ge 27$),*
   $$R(T_\Delta) = R(K_{1, \Delta}) = \begin{cases} 2\Delta - 1 & \text{if } \Delta \text{ is even,} \\ 2\Delta & \text{if } \Delta \text{ is odd.} \end{cases}$$
   *Combined with **[Sun21, Theorem 3.1]** (which covers odd $\Delta \ge 19$ and even $\Delta \ge 26$), this equality holds for every $\Delta \in \{19, 21\}$ and every $\Delta \ge 23$.*
2. *For every integer $\Delta \ge 4$ and both bipartite chords $e \in \{e_2, e_3\}$ ($e_2 = x_1 b_2$, $e_3 = x_2 y_1$),*
   $$R(T_\Delta + e) \ge 2\Delta + 1.$$
3. *Consequently, for every $\Delta \in \{19, 21\}$ and every $\Delta \ge 23$ (every order $n \in \{23, 25\}$ and every $n \ge 27$, both parities), both $e_2$ and $e_3$ satisfy $R(T_\Delta + e) > R(T_\Delta)$ (with gap at least $2$ for even $\Delta$ and at least $1$ for odd $\Delta$), refuting Conjecture 5 of Balister, Lehel, and Schelp **[BalLS06]** at diameter $4$.*

**Theorem 1.2 (Positive resolution of Conjecture 4 for $T_\Delta$).**
*For every integer $\Delta \ge 32$ ($n \ge 36$) and the bipartite chord $e_1 = x_1 y_1$,*
$$R(T_\Delta + e_1) = R(T_\Delta) = R(K_{1, \Delta}).$$
*In particular, $T_\Delta$ is Ramsey unsaturated for every $\Delta \ge 32$, separating Conjecture 4 from Conjecture 5 on an explicit infinite family of trees.*

**Theorem 1.3 (Exact parity-sensitive Ramsey number for $e_4 = x_2 b_1$).**
1. *For every even integer $\Delta \ge 6$, $R(T_\Delta + e_4) \ge 2\Delta$.*
2. *For every integer $\Delta \ge 34$ (even or odd),*
   $$R(T_\Delta + e_4) = 2\Delta.$$
*Thus for all $\Delta \ge 34$, $e_4$ strictly increases the Ramsey number by $1$ when $\Delta$ is even ($2\Delta > 2\Delta - 1 = R(T_\Delta)$), whereas $R(T_\Delta + e_4) = R(T_\Delta) = 2\Delta$ when $\Delta$ is odd.*

**Corollary 1.4 (Positive resolution of Conjecture 5 for diameter-$4$ unbalanced spiders $U_\Delta$).**
*For every integer $\Delta \ge 32$ ($n = \Delta + 3 \ge 35$) and every bipartite chord $e \in E(\overline{U_\Delta})$,*
$$R(U_\Delta + e) = R(U_\Delta) = R(K_{1, \Delta}).$$
*Hence $U_\Delta$ satisfies both Conjecture 4 and Conjecture 5 for every $\Delta \ge 32$.*

| Graph / Chord | Bipartite orbit | $R(\cdot)$ for large even $\Delta$ | $R(\cdot)$ for large odd $\Delta$ | Threshold | Conjecture 5 status |
|---|---|---|---|---|---|
| $T_\Delta = T(2,1;\Delta-2)$ | baseline | $2\Delta - 1$ | $2\Delta$ | $\Delta \in \{19,21\}$ or $\Delta \ge 23$ | — |
| $T_\Delta + e_1$ ($x_1 y_1$) | leaf of $b_1$ – leaf of $c$ | $2\Delta - 1$ | $2\Delta$ | $\Delta \ge 32$ | Preserves $R$ (proves Conj. 4) |
| $T_\Delta + e_4$ ($x_2 b_1$) | leaf of $b_2$ – $b_1$ | $2\Delta$ ($+1$) | $2\Delta$ ($+0$) | $\Delta \ge 34$ | Fails for even $\Delta$; holds for odd $\Delta$ |
| $T_\Delta + e_2$ ($x_1 b_2$) | leaf of $b_1$ – $b_2$ | $\ge 2\Delta + 1$ ($\ge +2$) | $\ge 2\Delta + 1$ ($\ge +1$) | $\Delta \in \{19,21\}$ or $\Delta \ge 23$ | **Refutes Conj. 5** |
| $T_\Delta + e_3$ ($x_2 y_1$) | leaf of $b_2$ – leaf of $c$ | $\ge 2\Delta + 1$ ($\ge +2$) | $\ge 2\Delta + 1$ ($\ge +1$) | $\Delta \in \{19,21\}$ or $\Delta \ge 23$ | **Refutes Conj. 5** |
| $U_\Delta + e$ ($e \in \{e_1^U, e_2^U\}$) | all bipartite chords of $U_\Delta$ | $2\Delta - 1$ | $2\Delta$ | $\Delta \ge 32$ | **Proves Conj. 5 for $U_\Delta$** |

Finally, the lower-bound mechanism in Theorem 1.1(2) extends directly to general multi-branch diameter-$4$ trees:

**Proposition 1.5 (General $G_1$ obstruction at diameter $4$).**
*Let $T = T(d_1, \dots, d_m; \Delta - m)$ with $m \ge 2$, $d_1 \ge \dots \ge d_m \ge 1$, and $\Delta \ge m$.*
1. *If $d_2 \ge 2$, then $R(T) \ge 2\Delta + 1 > R(K_{1, \Delta})$ already for $T$ itself.*
2. *If $d_1 \ge 2$ and $d_2 \ge 1$, then for the bipartite chord $e = x_{1,1} b_2$, $R(T + e) \ge 2\Delta + 1$.*
3. *If $d_1 \ge 2$, $m \ge 2$, and $\Delta \ge m + 1$, then for the bipartite chord $e' = x_{2,1} y_1$, $R(T + e') \ge 2\Delta + 1$.*

This explains the structural boundary at diameter $4$: inside the $\Delta$-regular red graph $G_1(\Delta) = (K_\Delta \sqcup K_\Delta) + M$, once the center $c$ is placed in one clique $A$, its neighborhood fills $(A \setminus \{c\}) \cup \{w\}$ ($w \in B$), forcing all level-$2$ vertices into $B \setminus \{w\}$. Because only one neighbor of $c$ (namely $w$) has more than one edge into $B \setminus \{w\}$ and $|B \setminus \{w\}| = \Delta - 1$, a tree $T(d_1, \dots, d_m; \Delta - m)$ embeds into $G_1(\Delta)$ if and only if $d_2 = 1$ and $|X| = d_1 + m - 1 \le \Delta - 1$ (equivalently, $d_2 = 1$ and $d_1 \le \Delta - m$). Adding $e_2 = x_1 b_2$ gives $b_2$ a second level-$2$ neighbor; adding $e_3 = x_2 y_1$ forces $x_2 \in B \setminus \{w\}$ to have two neighbors in $A \setminus \{c\}$. Either chord destroys the $G_1(\Delta)$-embedding and lifts the Ramsey number to at least $2\Delta + 1$.

---

## 2. Lower-Bound Constructions ($G_1$ and $G_2$)

We first prove all lower bounds in Theorem 1.1(2), Theorem 1.3(1), and Proposition 1.5.

### 2.1 The $\Delta$-Regular Two-Clique-Plus-Matching Coloring $G_1$

For any integer $\Delta \ge 2$, let $G_1(\Delta)$ be the red–blue edge coloring of $K_{2\Delta}$ on vertex set $V = A \sqcup B$ with $|A| = |B| = \Delta$ whose red graph is
$$G_1 := (K_\Delta \sqcup K_\Delta) + M,$$
where $A$ and $B$ induce red cliques $K_\Delta$ and $M$ is a red perfect matching between $A$ and $B$. Then:
- Every vertex of $G_1$ has red degree $\Delta$, and every vertex $u \in A$ has a unique red neighbor $m(u) \in B$ (and vice versa).
- The blue graph $\overline{G_1} = K_{\Delta, \Delta} - M$ is $(\Delta - 1)$-regular.

**Proof of Proposition 1.5 and Theorem 1.1(2).**
Let $H$ be any graph with a vertex $c$ of degree $\Delta$ (which holds for $T$, $T + x_{1,1} b_2$, and $T + x_{2,1} y_1$). Since $\overline{G_1}$ is $(\Delta - 1)$-regular, $\overline{G_1}$ contains no $K_{1, \Delta}$ and hence no copy of $H$.

Suppose for contradiction that $\phi : V(H) \to V(G_1)$ is an embedding of $H$ into the red graph $G_1$. By symmetry between $A$ and $B$, assume $\phi(c) \in A$, and let $w := m(\phi(c)) \in B$ be the unique matching partner of $\phi(c)$. Because $\deg_H(c) = \Delta = \deg_{G_1}(\phi(c))$, the bijection $\phi|_{N_H(c)}$ maps $N_H(c) = \{b_1, \dots, b_m\} \cup L_1$ onto
$$N_{G_1}(\phi(c)) = (A \setminus \{\phi(c)\}) \cup \{w\}.$$
Since $\phi$ is injective and the set of level-$2$ vertices $X := \bigcup_{i=1}^m B_i$ is disjoint from $\{c\} \cup N_H(c)$, we must have
$$\phi(X) \subseteq V(G_1) \setminus (\{\phi(c)\} \cup N_{G_1}(\phi(c))) = B \setminus \{w\}.$$
Observe two structural properties of $G_1$ between $N_{G_1}(\phi(c))$ and $B \setminus \{w\}$:
- **(P1)** Every vertex in $A \setminus \{\phi(c)\}$ has *exactly one* red neighbor in $B \setminus \{w\}$ (its matching partner); only the single vertex $w \in N_{G_1}(\phi(c))$ has $\ge 2$ red neighbors in $B \setminus \{w\}$.
- **(P2)** Every vertex in $B \setminus \{w\}$ has *exactly one* red neighbor in $A \setminus \{\phi(c)\}$ (its matching partner).

Now inspect the three cases of Proposition 1.5:
1. If $H = T$ with $d_2 \ge 2$, then both $b_1$ and $b_2$ have at least $2$ neighbors in $X$, so $\phi(b_1)$ and $\phi(b_2)$ are two distinct vertices in $N_{G_1}(\phi(c))$ each having at least $2$ red neighbors in $B \setminus \{w\}$, contradicting (P1).
2. If $H = T + x_{1,1} b_2$ with $d_1 \ge 2$ and $d_2 \ge 1$, then in $H$, $b_1$ is adjacent to $B_1$ ($d_1 \ge 2$ vertices in $X$) and $b_2$ is adjacent to $B_2 \cup \{x_{1,1}\}$ ($d_2 + 1 \ge 2$ distinct vertices in $X$, since $x_{1,1} \in B_1$ and $B_1 \cap B_2 = \emptyset$). Again both $\phi(b_1)$ and $\phi(b_2)$ require at least $2$ red neighbors in $B \setminus \{w\}$, contradicting (P1).
3. If $H = T + x_{2,1} y_1$ with $d_1 \ge 2$, $m \ge 2$, and $\Delta \ge m + 1$, then $b_1$ has $d_1 \ge 2$ neighbors in $X$, so (P1) forces $\phi(b_1) = w$. Hence both $\phi(b_2)$ and $\phi(y_1)$ must lie in $A \setminus \{\phi(c)\}$. Then $\phi(x_{2,1}) \in B \setminus \{w\}$ is red-adjacent to the two distinct vertices $\phi(b_2), \phi(y_1) \in A \setminus \{\phi(c)\}$, contradicting (P2).

In all three cases $G_1(\Delta)$ contains no monochromatic copy of $H$, so $R(H) \ge 2\Delta + 1$. Specializing (2) and (3) to $T_\Delta = T(2, 1; \Delta - 2)$ (where $m = 2$, $d_1 = 2$, $d_2 = 1$, and $\Delta \ge 4 > m + 1$) yields Theorem 1.1(2). $\square$

### 2.2 The Coloring $G_2$ on $K_{2\Delta - 1}$ for Even $\Delta \ge 6$

**Proof of Theorem 1.3(1).**
Let $\Delta \ge 6$ be even. Partition the vertex set of $K_{2\Delta - 1}$ into three disjoint sets
$$V = \{v\} \sqcup R \sqcup B, \qquad |R| = \Delta, \qquad |B| = \Delta - 2.$$
We define a red–blue edge coloring $G_2(\Delta)$ of $K_{2\Delta - 1}$ as follows:
1. All edges between $v$ and $R$ are red; all edges between $v$ and $B$ are blue.
2. All edges inside $B$ are red (so $B$ induces a red $K_{\Delta - 2}$).
3. Inside $R = \{r_0, r_1, \dots, r_{\Delta - 1}\}$, define a simple blue spanning subgraph $H_{\text{blue}}$ consisting of the $\Delta$-cycle $(r_0, r_1, \dots, r_{\Delta - 1}, r_0)$ together with the $\frac{\Delta}{2} - 2$ vertex-disjoint diametral chords
   $$r_i r_{i + \Delta/2} \qquad \left(i = 0, 1, \dots, \frac{\Delta}{2} - 3\right).$$
   Since $\Delta \ge 6$, we have $\Delta/2 \ge 3$, so no diametral chord coincides with a cycle edge; hence $H_{\text{blue}}$ is a simple graph in which the four vertices
   $$R_1 := \left\{r_{\Delta/2 - 2},\, r_{\Delta/2 - 1},\, r_{\Delta - 2},\, r_{\Delta - 1}\right\}$$
   have blue degree $2$ in $R$, while the remaining $\Delta - 4$ vertices $R_2 := R \setminus R_1$ have blue degree $3$ in $R$. Color every edge of $H_{\text{blue}}$ blue and every other edge inside $R$ red.
4. Between $B = \{u_0, u_1, \dots, u_{\Delta - 3}\}$ and $R$, define a simple red bipartite graph $J$ by:
   - joining $u_0$ to the first two vertices of $R_1$ and $u_1$ to the other two vertices of $R_1$; and
   - labeling $R_2 = \{q_0, q_1, \dots, q_{\Delta - 5}\}$ (noting $\Delta - 4 \ge 2$), joining $u_{2 + j}$ to $q_j$ and $q_{(j + 1) \bmod (\Delta - 4)}$ for each $j \in \{0, 1, \dots, \Delta - 5\}$.

   Because $\Delta - 4 \ge 2$, $q_j \neq q_{(j+1) \bmod (\Delta - 4)}$, so $J$ is simple. In $J$, every $u \in B$ has degree $2$, every $w \in R_1$ has degree $1$, and every $w \in R_2$ has degree $2$. Color all non-edges of $J$ between $B$ and $R$ blue.

We compute the exact red and blue degrees of every vertex in $G_2(\Delta)$:
- For $v$: $d_{\text{red}}(v) = |R| = \Delta$ and $d_{\text{blue}}(v) = |B| = \Delta - 2$.
- For $u \in B$: $d_{\text{red}}(u) = (|B| - 1) + d_J(u) = (\Delta - 3) + 2 = \Delta - 1$, and $d_{\text{blue}}(u) = 1 + (|R| - 2) = \Delta - 1$.
- For $w \in R_1$: $d_{\text{red}}(w) = 1 + ((\Delta - 1) - 2) + 1 = \Delta - 1$, and $d_{\text{blue}}(w) = 2 + (|B| - 1) = \Delta - 1$.
- For $w \in R_2$: $d_{\text{red}}(w) = 1 + ((\Delta - 1) - 3) + 2 = \Delta - 1$, and $d_{\text{blue}}(w) = 3 + (|B| - 2) = \Delta - 1$.

Thus:
- Every vertex has blue degree at most $\Delta - 1$, so the blue graph contains no $K_{1, \Delta}$ and hence no copy of $T_\Delta + e_4$.
- The *unique* vertex of red degree at least $\Delta$ is $v$, with $d_{\text{red}}(v) = \Delta$ and $N_{\text{red}}(v) = R$. Therefore any red embedding $\phi : V(T_\Delta + e_4) \to V(K_{2\Delta - 1})$ must satisfy $\phi(c) = v$, $\phi(N(c)) = R$, and $\phi(\{x_1, x_1', x_2\}) \subseteq B$.
- In $T_\Delta + e_4$ ($e_4 = x_2 b_1$), the vertex $b_1 \in N(c)$ is adjacent to all three vertices $x_1, x_1', x_2$, requiring $d_J(\phi(b_1)) \ge 3$. However, every vertex $w \in R$ satisfies $d_J(w) \le 2$, a contradiction.

Hence $G_2(\Delta)$ contains no monochromatic copy of $T_\Delta + e_4$, proving $R(T_\Delta + e_4) \ge 2\Delta$ for all even $\Delta \ge 6$. $\square$

---

## 3. Proof of Theorem 1.1(1): Exact Ramsey Number of $T_\Delta$

In Sections 3–5 we adopt the following standard setup. For a red–blue edge coloring of $K_N$, let $G_{\text{red}}$ and $G_{\text{blue}}$ denote the red and blue spanning subgraphs, and write $d_{\text{red}}(x), d_{\text{blue}}(x)$ and $N_{\text{red}}(x), N_{\text{blue}}(x)$ for monochromatic degrees and neighborhoods. For disjoint vertex sets $B, R \subseteq V(K_N)$, we denote by $J := G_{\text{red}}[B, R]$ the bipartite red subgraph induced between $B$ and $R$, and write $N_J(z)$ and $d_J(z)$ for neighborhoods and degrees in $J$.

The following elementary lemma encapsulates how a small-degree subset of $B$ produces a blue copy of $T_\Delta$, $T_\Delta + e_1$, or $T_\Delta + e_4$.

**Lemma 3.1 (Blue-Star-Plus-$K_{s, 3}$ Embedding Criterion).**
*Let $v \in V(K_N)$ have $R = N_{\text{red}}(v)$ and $B = N_{\text{blue}}(v)$ with $|R| \ge \Delta$. Suppose there exist four distinct vertices $u^*, u_1, u_2, u_3 \in B$ such that $d_J(u^*) \le 1$, and let $Y^* := N_{\text{blue}}(u^*) \cap (R \cup \{v\})$. Then $|Y^*| \ge \Delta$, and for $s \in \{2, 3\}$:*
$$\text{if } \sum_{i=1}^3 d_J(u_i) \le \Delta - s, \text{ then } G_{\text{blue}} \text{ contains } K_{1, \Delta} \text{ (center } u^*\text{, leaves } Y^*\text{) with } s \text{ leaves complete in blue to } \{u_1, u_2, u_3\}.$$
*In particular, this yields a blue copy of $T_\Delta$ and of $T_\Delta + e_4$ when $s = 2$, and a blue copy of $T_\Delta + e_1$ when $s = 3$.*

*Proof.* Since $v \in Y^*$ and $N_J(u^*) \subseteq R$, we have $|Y^*| = |R| + 1 - d_J(u^*) \ge |R| \ge \Delta$. Every vertex $u_i \in B$ is blue-adjacent to $v$ and to every vertex of $R \setminus N_J(u_i)$, so every vertex in $Z := Y^* \setminus \bigcup_{i=1}^3 N_J(u_i)$ is blue-adjacent to $u^*$ and to all three of $u_1, u_2, u_3$. Since
$$|Z| \ge |Y^*| - \sum_{i=1}^3 d_J(u_i) \ge \Delta - (\Delta - s) = s,$$
we may select $s$ distinct vertices from $Z$ as $\{b_1, b_2\}$ (for $s = 2$) or $\{b_1, y_1, b_2\}$ (for $s = 3$), assign $\{x_1, x_1', x_2\} = \{u_1, u_2, u_3\}$, and select $\Delta - s$ remaining vertices from $Y^* \setminus \{b_1, \dots\}$ (which has size $|Y^*| - s \ge \Delta - s$) as the remaining level-$1$ leaves of $u^*$. Because $\{u^*, u_1, u_2, u_3\} \subseteq B$ and $Y^* \subseteq R \cup \{v\}$ are disjoint, all $\Delta + 4$ vertices are distinct and all required edges are blue. $\square$

We also record a simple averaging inequality used repeatedly below:

**Lemma 3.2 (Smallest-$k$ Averaging).**
*If $a_1 \le a_2 \le \dots \le a_m$ are real numbers and $1 \le k \le m$, then $\frac{1}{k}\sum_{i=1}^k a_i \le \frac{1}{m}\sum_{i=1}^m a_i$.*

*Proof.* Since $a_i \le a_j$ for all $1 \le i \le k < j \le m$, we have $(m - k)\sum_{i=1}^k a_i \le k\sum_{j=k+1}^m a_j$; adding $k\sum_{i=1}^k a_i$ to both sides gives $m\sum_{i=1}^k a_i \le k\sum_{i=1}^m a_i$. $\square$

### Proof of Theorem 1.1(1)

Let $\Delta \ge 23$ and $N := R(K_{1, \Delta}) \in \{2\Delta - 1, 2\Delta\}$. Since $K_{1, \Delta} \subseteq T_\Delta$, we have $R(T_\Delta) \ge N$. Suppose for contradiction that $K_N$ admits a red–blue edge coloring with no monochromatic copy of $T_\Delta$.

**Step 1 (Maximum monochromatic degree $\le \Delta + 6$).**
Suppose some vertex $x \in V(K_N)$ has a monochromatic neighborhood $R_x$ (without loss of generality red) of size $M := |R_x| \ge \Delta + 7$.
- If $G_{\text{red}}[R_x]$ contains a copy of $K_{1, 2} \sqcup K_2$ (five vertices $b_1, x_1, x_1', b_2, x_2$ with red edges $b_1 x_1, b_1 x_1', b_2 x_2$), then since $M - 5 \ge \Delta + 2 \ge \Delta - 2$, choosing $\Delta - 2$ remaining vertices of $R_x$ as $y_1, \dots, y_{\Delta - 2}$ produces a red copy of $T_\Delta$ centered at $x$, a contradiction.
- Otherwise $G_{\text{red}}[R_x]$ is $(K_{1, 2} \sqcup K_2)$-free.
  - *Subcase 1a:* $G_{\text{red}}[R_x]$ contains a red $K_{1, 2}$ on a $3$-vertex set $W_0$. Then $R_x \setminus W_0$ contains no red edge, so it is a blue clique of size $M - 3 \ge \Delta + 4 = |V(T_\Delta)|$, yielding a blue $T_\Delta$, a contradiction.
  - *Subcase 1b:* $G_{\text{red}}[R_x]$ contains no red $K_{1, 2}$, so every vertex in $R_x$ has at most $1$ red neighbor in $R_x$. We greedily embed a blue $T_\Delta$ inside $R_x$:
    1. Pick $b_1 \in R_x$, then distinct $x_1, x_1' \in R_x \setminus (\{b_1\} \cup N_{\text{red}}(b_1))$ (at least $M - 2 \ge 2$ choices).
    2. Pick $b_2 \in R_x \setminus \{b_1, x_1, x_1'\}$, then $x_2 \in R_x \setminus (\{b_1, x_1, x_1', b_2\} \cup N_{\text{red}}(b_2))$ (at least $M - 5 \ge 1$ choices).
    3. Pick $c \in R_x \setminus (\{b_1, b_2, x_1, x_1', x_2\} \cup N_{\text{red}}(b_1) \cup N_{\text{red}}(b_2))$ (at least $M - 7 \ge 1$ choices).
    4. Pick $\Delta - 2$ vertices $y_1, \dots, y_{\Delta - 2} \in R_x \setminus (\{c, b_1, b_2, x_1, x_1', x_2\} \cup N_{\text{red}}(c))$ (at least $M - 7 \ge \Delta > \Delta - 2$ choices).

    Every required edge is blue, yielding a blue $T_\Delta$, a contradiction.

Thus $d_{\text{red}}(x) \le \Delta + 6$ and $d_{\text{blue}}(x) \le \Delta + 6$ for every $x \in V(K_N)$.

**Step 2 (Analysis of $J = G_{\text{red}}[B, R]$).**
Since $N = R(K_{1, \Delta})$, some vertex $v \in V(K_N)$ has a monochromatic neighborhood of size at least $\Delta$; without loss of generality $R := N_{\text{red}}(v)$ satisfies $\Delta \le |R| \le \Delta + 6$. Set $B := N_{\text{blue}}(v) = V(K_N) \setminus (\{v\} \cup R)$. Since $N \ge 2\Delta - 1$,
$$|B| = N - 1 - |R| \ge (2\Delta - 2) - (\Delta + 6) = \Delta - 8 \ge 15.$$
Consider $J = G_{\text{red}}[B, R]$. If $J$ contained a copy of $K_{1, 2} \sqcup K_2$ with centers $b_1, b_2 \in R$ and leaves $x_1, x_1', x_2 \in B$, then combining it with center $v$ and any $\Delta - 2$ remaining vertices of $R \setminus \{b_1, b_2\}$ would produce a red $T_\Delta$. Hence $J$ contains no such $K_{1, 2} \sqcup K_2$.

- **Case 2a:** Every vertex $w \in R$ satisfies $d_J(w) \le 1$.
  Then $e(J) \le |R| \le \Delta + 6$. Because $\Delta \ge 23$,
  $$2|B| \ge 2(\Delta - 8) = 2\Delta - 16 > \Delta + 6 \ge e(J).$$
  Order the vertices of $B$ as $z_1, z_2, \dots, z_{|B|}$ so that $d_J(z_1) \le d_J(z_2) \le \dots \le d_J(z_{|B|})$. Since $e(J) < 2|B|$, we have $d_J(z_1) \le e(J)/|B| < 2$, so $d_J(z_1) \le 1$. Furthermore, by Lemma 3.2 (with $k = 4 \le 15 \le |B|$),
  $$d_J(z_2) + d_J(z_3) + d_J(z_4) \le \sum_{i=1}^4 d_J(z_i) \le \frac{4 e(J)}{|B|} < 8.$$
  Since the left-hand side is an integer, $d_J(z_2) + d_J(z_3) + d_J(z_4) \le 7 \le \Delta - 2$ (as $\Delta \ge 23 \ge 9$). Applying Lemma 3.1 (with $s = 2$, $u^* = z_1$, and $(u_1, u_2, u_3) = (z_2, z_3, z_4)$) yields a blue $T_\Delta$, a contradiction.

- **Case 2b:** Some vertex $w_1 \in R$ has $d_J(w_1) \ge 2$.
  Choose two distinct neighbors $a_1, a_2 \in N_J(w_1) \subseteq B$. No edge of $J$ can join $B \setminus \{a_1, a_2\}$ to $R \setminus \{w_1\}$, because any such edge $a_3 w_2$ together with $(w_1; a_1, a_2)$ would form $K_{1, 2} \sqcup K_2$ in $J$ with centers $w_1, w_2 \in R$. Therefore every vertex $u \in B \setminus \{a_1, a_2\}$ satisfies $N_J(u) \subseteq \{w_1\}$ and hence $d_J(u) \le 1$. Since $|B \setminus \{a_1, a_2\}| = |B| - 2 \ge \Delta - 10 \ge 13 \ge 4$, picking any four distinct vertices $u^*, u_1, u_2, u_3 \in B \setminus \{a_1, a_2\}$ gives $d_J(u^*) \le 1$ and $d_J(u_1) + d_J(u_2) + d_J(u_3) \le 3 \le \Delta - 2$. Lemma 3.1 (with $s = 2$) again yields a blue $T_\Delta$, a contradiction.

This completes the proof of Theorem 1.1(1). $\square$

---

## 4. Proof of Theorem 1.2 and Corollary 1.4

Let $H_1 := T_\Delta + e_1$ ($e_1 = x_1 y_1$). Observe that $H_1 - \{c, y_2, \dots, y_{\Delta - 2}\}$ is the $6$-vertex bipartite graph $F_1 := P_4 \sqcup K_2$, consisting of the path $x_1' - b_1 - x_1 - y_1$ and the disjoint edge $b_2 - x_2$, with parts $\{b_1, y_1, b_2\}$ and $\{x_1, x_1', x_2\}$.

### Proof of Theorem 1.2

Let $\Delta \ge 32$ and $N := R(K_{1, \Delta}) \in \{2\Delta - 1, 2\Delta\}$. Since $K_{1, \Delta} \subseteq T_\Delta \subseteq H_1$, it suffices to show $R(H_1) \le N$. Suppose for contradiction that $K_N$ admits a red–blue edge coloring containing no monochromatic copy of $H_1$.

**Step 1 (Maximum monochromatic degree $\le \Delta + 7$).**
Suppose some vertex $x \in V(K_N)$ has a monochromatic neighborhood $R_x$ (without loss of generality red) of size $M := |R_x| \ge \Delta + 8$.
- If $G_{\text{red}}[R_x]$ contains a copy of $P_4 \sqcup K_2$ on six vertices (path $x_1' - b_1 - x_1 - y_1$ and disjoint edge $b_2 - x_2$), then since $M - 6 \ge \Delta + 2 \ge \Delta - 3$, choosing $\Delta - 3$ remaining vertices of $R_x$ as $y_2, \dots, y_{\Delta - 2}$ produces a red $H_1$ centered at $x$, a contradiction.
- Otherwise $G_{\text{red}}[R_x]$ contains no $P_4 \sqcup K_2$.
  - *Subcase 1a:* $G_{\text{red}}[R_x]$ contains a red $P_4$ on a $4$-vertex set $W_0$. Then $R_x \setminus W_0$ has no red edges, forming a blue clique of size $M - 4 \ge \Delta + 4 = |V(H_1)|$, which contains a blue $H_1$, a contradiction.
  - *Subcase 1b:* $G_{\text{red}}[R_x]$ contains no $P_4$ subgraph. Then every connected component of $G_{\text{red}}[R_x]$ has no path on $4$ vertices and no cycle of length $\ge 4$, and any triangle component cannot have a fourth vertex attached (else it contains $P_4$); hence every connected component of $G_{\text{red}}[R_x]$ is isomorphic to $K_1$, $K_2$, $K_3$, or a star $K_{1, d}$ ($d \ge 2$).

    Let $S \subseteq R_x$ be the set of centers of all star components $K_{1, d}$ with $d \ge 3$, and set $U := R_x \setminus S$. Because each vertex in $S$ has at least $3$ private leaves in $U$, we have $|U| \ge 3|S|$, hence $4|U| \ge 3(|U| + |S|) = 3M \ge 3(\Delta + 8) \ge 120$, so $|U| \ge 30$. Moreover, every vertex $u \in U$ has red degree at most $2$ in all of $R_x$ (star leaves have red degree $1$; vertices in $K_1, K_2, K_3, K_{1, 2}$ have red degree at most $2$).

    We greedily embed a blue $H_1$ in $R_x$ with $\{c, b_1, y_1, b_2, x_1, x_1', x_2\} \subseteq U$ and $\{y_2, \dots, y_{\Delta - 2}\} \subseteq R_x$:
    1. Pick $b_1 \in U$, then distinct $x_1, x_1' \in U \setminus (\{b_1\} \cup N_{\text{red}}(b_1))$ (at least $|U| - 3 \ge 27$ choices).
    2. Pick $y_1 \in U \setminus (\{b_1, x_1, x_1'\} \cup N_{\text{red}}(x_1))$ (at least $|U| - 5 \ge 25$ choices).
    3. Pick $b_2 \in U \setminus \{b_1, x_1, x_1', y_1\}$, then $x_2 \in U \setminus (\{b_1, x_1, x_1', y_1, b_2\} \cup N_{\text{red}}(b_2))$ (at least $|U| - 7 \ge 23$ choices).
    4. Pick $c \in U \setminus (\{b_1, y_1, b_2, x_1, x_1', x_2\} \cup N_{\text{red}}(b_1) \cup N_{\text{red}}(y_1) \cup N_{\text{red}}(b_2))$ (at least $|U| - 6 - 6 = |U| - 12 \ge 18 \ge 1$ choices).
    5. Pick $\Delta - 3$ remaining level-$1$ leaves $y_2, \dots, y_{\Delta - 2}$ from $R_x \setminus (\{c, b_1, y_1, b_2, x_1, x_1', x_2\} \cup N_{\text{red}}(c))$. Since $c \in U$ has at most $2$ red neighbors in $R_x$, at least $M - 7 - 2 = M - 9 \ge \Delta - 1 > \Delta - 3$ vertices are available.

    All required edges ($c b_1, c y_1, c b_2, c y_2, \dots, c y_{\Delta - 2}, b_1 x_1, b_1 x_1', y_1 x_1, b_2 x_2$) are blue, giving a blue $H_1$, a contradiction.

Thus $d_{\text{red}}(x), d_{\text{blue}}(x) \le \Delta + 7$ for every $x \in V(K_N)$.

**Step 2 (Analysis of $J = G_{\text{red}}[B, R]$).**
Since $N = R(K_{1, \Delta})$, choose $v \in V(K_N)$ with monochromatic neighborhood (without loss of generality red) $R := N_{\text{red}}(v)$ satisfying $\Delta \le |R| \le \Delta + 7$. Set $B := N_{\text{blue}}(v)$; since $N \ge 2\Delta - 1$,
$$|B| = N - 1 - |R| \ge (2\Delta - 2) - (\Delta + 7) = \Delta - 9 \ge 23.$$
In $J = G_{\text{red}}[B, R]$, any copy of $P_4 \sqcup K_2$ with a $P_4$ path $x_1' - b_1 - x_1 - y_1$ ($b_1, y_1 \in R$; $x_1, x_1' \in B$) and a vertex-disjoint edge $b_2 - x_2$ ($b_2 \in R$; $x_2 \in B$) would combine with $v$ and any $\Delta - 3$ remaining vertices of $R \setminus \{b_1, y_1, b_2\}$ to form a red $H_1$. Because $J$ is bipartite, *every* $P_4$ in $J$ alternates $B - R - B - R$ and thus has one endpoint in $B$ and one in $R$. Hence $J$ contains no $P_4 \sqcup K_2$.

- **Case I ($J$ contains no $P_4$).**
  Every connected component of the bipartite $P_4$-free graph $J$ is a star $K_{1, d}$ ($d \ge 0$). Partition $B = B_{\le 1} \sqcup B_{\text{ctr}}$, where $B_{\text{ctr}}$ is the set of vertices in $B$ that are centers of star components $K_{1, d}$ with $d \ge 2$, and $B_{\le 1} := B \setminus B_{\text{ctr}}$. Every $u \in B_{\le 1}$ is either isolated in $J$, an endpoint of an isolated edge, or a leaf of a star centered in $R$; in all cases $d_J(u) \le 1$.

  The stars centered in $B_{\text{ctr}}$ are vertex-disjoint, so their leaves in $R$ are pairwise disjoint and yield $2|B_{\text{ctr}}| \le |R| \le \Delta + 7$, hence $|B_{\text{ctr}}| \le \lfloor (\Delta + 7)/2 \rfloor$. Since $\Delta \ge 32$,
  $$|B_{\le 1}| = |B| - |B_{\text{ctr}}| \ge (\Delta - 9) - \left\lfloor \frac{\Delta + 7}{2} \right\rfloor = \left\lceil \frac{\Delta - 25}{2} \right\rceil \ge 4.$$
  Pick four distinct vertices $u^*, u_1, u_2, u_3 \in B_{\le 1}$. Then $d_J(u^*) \le 1$ and $\sum_{i=1}^3 d_J(u_i) \le 3 \le \Delta - 3$ (as $\Delta \ge 32 \ge 6$). Lemma 3.1 (with $s = 3$) produces a blue $H_1$, a contradiction.

- **Case II ($J$ contains a red $P_4 = (x_1' - b_1 - x_1 - y_1)$ with $b_1, y_1 \in R$ and $x_1, x_1' \in B$).**
  Set $W := \{b_1, y_1\}$, $R' := R \setminus W$, and $B' := B \setminus \{x_1, x_1'\}$. Then $|R'| = |R| - 2 \ge \Delta - 2$ and $|B'| = |B| - 2 \ge \Delta - 11 \ge 21$. Since $J$ contains no $P_4 \sqcup K_2$, there is no red edge between $B'$ and $R'$. Because $v$ is also blue-complete to $B$, **every edge between $B'$ and $R' \cup \{v\}$ is blue**. Notice $|R' \cup \{v\}| = |R| - 1 \ge \Delta - 1$.

  We consider three quick subcases in which a vertex $u^* \in B'$ has at least $\Delta$ blue neighbors:
  - *Subcase IIa:* $|R| \ge \Delta + 1$. Then $|R' \cup \{v\}| \ge \Delta$. Picking any four distinct vertices $u^*, u_1, u_2, u_3 \in B'$ (using $|B'| \ge 21 \ge 4$), selecting $b_1', y_1', b_2' \in R' \cup \{v\}$, and selecting $\Delta - 3$ other vertices of $R' \cup \{v\}$ as $y_2', \dots, y_{\Delta - 2}'$ yields a blue $H_1$ centered at $u^*$, a contradiction.
  - *Subcase IIb:* $|R| = \Delta$ and some $u^* \in B'$ has either (i) a blue neighbor $w^* \in W$ or (ii) a blue neighbor $z^* \in B \setminus \{u^*\}$. Let $t^*$ denote that extra blue neighbor ($w^*$ or $z^*$), so $t^* \notin R' \cup \{v\}$. Because $|B'| \ge 21 \ge 5$, pick three distinct vertices $u_1, u_2, u_3 \in B' \setminus \{u^*, t^*\}$. Select three distinct vertices $b_1', y_1', b_2' \in R' \cup \{v\}$ (size $\Delta - 1 \ge 3$), and assign $t^*$ together with the remaining $(\Delta - 1) - 3 = \Delta - 4$ vertices of $(R' \cup \{v\}) \setminus \{b_1', y_1', b_2'\}$ as the $\Delta - 3$ remaining level-$1$ leaves of $u^*$. Since $B'$ is blue-complete to $R' \cup \{v\}$, this produces a blue $H_1$ centered at $u^*$, a contradiction.
  - *Subcase IIc (remaining case):* $|R| = \Delta$, every $u \in B'$ is red-adjacent to both $b_1$ and $y_1$, and every $u \in B'$ has zero blue neighbors in $B$.

    Since $|R| = \Delta$ and $N \in \{2\Delta - 1, 2\Delta\}$, we have $|B| = N - 1 - \Delta \in \{\Delta - 2, \Delta - 1\}$, $|B'| = |B| - 2 \in \{\Delta - 4, \Delta - 3\}$, and $|R'| = \Delta - 2$.

    1. *No red edge connects $R'$ to $\{x_1, x_1'\}$.* Indeed, pick two distinct vertices $u_1, u_2 \in B'$ (using $|B'| \ge \Delta - 4 \ge 28 \ge 2$). Since $b_1$ and $y_1$ are red-complete to $B'$, the path $u_1 - b_1 - u_2 - y_1$ is a red $P_4$ in $J$ disjoint from $R' \cup \{x_1, x_1'\}$. Any red edge between $R'$ and $\{x_1, x_1'\}$ would complete a red $P_4 \sqcup K_2$ in $J$, contradiction. Thus every $z \in R'$ is **blue-complete to all of $B = B' \cup \{x_1, x_1'\}$**.
    2. *Every $z \in R'$ satisfies $d_{\text{blue}}(z) \le \Delta - 1$.* Suppose instead that some $z \in R'$ has $d_{\text{blue}}(z) \ge \Delta$. Since $B' \subseteq N_{\text{blue}}(z)$, let $A_z' \subseteq N_{\text{blue}}(z) \setminus B'$ be a subset of exact size $k := \Delta - |B'| \in \{3, 4\}$. Then $B' \cup A_z'$ has size $\Delta$ and lies in $N_{\text{blue}}(z)$. Moreover, at most $1 + k \le 5$ vertices of $R' \cup \{v\}$ belong to $\{z\} \cup A_z'$, leaving
       $$|(R' \cup \{v\}) \setminus (\{z\} \cup A_z')| \ge (\Delta - 1) - 5 = \Delta - 6 \ge 26 \ge 3.$$
       Choose three distinct vertices $x_1^*, {x_1'}^*, x_2^* \in (R' \cup \{v\}) \setminus (\{z\} \cup A_z')$, and choose three distinct vertices $b_1', y_1', b_2' \in B'$ (using $|B'| \ge 28 \ge 3$). Because $B'$ is blue-complete to $R' \cup \{v\}$, every edge between $\{b_1', y_1', b_2'\}$ and $\{x_1^*, {x_1'}^*, x_2^*\}$ is blue; taking $z$ as center with level-$1$ neighborhood $B' \cup A_z'$ yields a blue $H_1$, a contradiction.
    3. *Degree-sum contradiction on $W = \{b_1, y_1\}$.* Each $z \in R'$ is blue-complete to $B$ (size $|B| \ge \Delta - 2$) and has $d_{\text{blue}}(z) \le \Delta - 1$, so $z$ can have at most $(\Delta - 1) - (\Delta - 2) = 1$ blue neighbor in $W = \{b_1, y_1\}$. Hence **every $z \in R'$ has at least one red neighbor in $W$**. Counting red neighbors of $b_1$ and $y_1$ across the disjoint sets $B \cup \{v\}$ and $R'$:
       - $b_1$ is red-adjacent to $B' \cup \{x_1, x_1', v\} = B \cup \{v\}$ (size $|B| + 1 \ge \Delta - 1$);
       - $y_1$ is red-adjacent to $B' \cup \{x_1, v\}$ (size $|B| \ge \Delta - 2$); and
       - at least $|R'| = \Delta - 2$ red edges connect $W$ to $R'$.

       Summing gives
       $$d_{\text{red}}(b_1) + d_{\text{red}}(y_1) \ge (\Delta - 1) + (\Delta - 2) + (\Delta - 2) = 3\Delta - 5.$$
       Hence $\max\{d_{\text{red}}(b_1), d_{\text{red}}(y_1)\} \ge \lceil (3\Delta - 5)/2 \rceil$. For $\Delta \ge 32$ (in fact for all $\Delta \ge 20$), $3\Delta - 5 \ge 2(\Delta + 8) - 1 = 2\Delta + 15$, so $\max\{d_{\text{red}}(b_1), d_{\text{red}}(y_1)\} \ge \Delta + 8$, contradicting Step 1.

This completes the proof of Theorem 1.2. $\square$

### Proof of Corollary 1.4

Let $\Delta \ge 32$. As noted in Section 1.1, $U_\Delta = T(1, 1; \Delta - 2)$ has exactly two automorphism orbits of bipartite chords: $e_1^U = x_1 y_1$ and $e_2^U = x_1 b_2$. Both supergraphs are proper subgraphs of $H_1 = T_\Delta + x_1 y_1$:
- Deleting $x_1'$ from $H_1$ leaves center $c$ adjacent to $\{b_1, b_2, y_1, \dots, y_{\Delta - 2}\}$, plus edges $b_1 x_1$, $y_1 x_1$, and $b_2 x_2$, which is isomorphic to $U_\Delta + e_1^U$ (via the identity map on $V(H_1) \setminus \{x_1'\}$).
- Deleting $x_2$ from $H_1$ leaves center $c$ adjacent to $\{y_1, b_1, b_2, y_2, \dots, y_{\Delta - 2}\}$, plus the $3$-edge path $y_1 - x_1 - b_1 - x_1'$ on $\{y_1, b_1\} \subseteq N(c)$ and $\{x_1, x_1'\} \cap (\{c\} \cup N(c)) = \emptyset$. Relabeling $(y_1, b_1, b_2, x_1, x_1') \mapsto (b_1, b_2, y_1, x_1, x_2)$ gives an isomorphism $(H_1 - x_2) \cong U_\Delta + e_2^U$.

Therefore, for every bipartite chord $e$ of $U_\Delta$, monotonicity of Ramsey numbers and Theorem 1.2 give
$$R(K_{1, \Delta}) \le R(U_\Delta) \le R(U_\Delta + e) \le R(T_\Delta + e_1) = R(K_{1, \Delta}),$$
so $R(U_\Delta + e) = R(U_\Delta) = R(K_{1, \Delta})$. $\square$

---

## 5. Proof of Theorem 1.3(2): Exact Ramsey Number $R(T_\Delta + e_4) = 2\Delta$

Let $H_4 := T_\Delta + e_4$ ($e_4 = x_2 b_1$). Deleting $c$ and its level-$1$ leaves $y_1, \dots, y_{\Delta - 2}$ leaves the $5$-vertex tree $F_4$ consisting of a star $K_{1, 3}$ centered at $b_1$ with leaves $\{x_1, x_1', x_2\}$, together with a pendant edge $x_2 b_2$.

For odd $\Delta$, $R(H_4) \ge R(K_{1, \Delta}) = 2\Delta$; for even $\Delta \ge 6$, Theorem 1.3(1) gives $R(H_4) \ge 2\Delta$. Thus it remains to prove $R(H_4) \le 2\Delta$ for every integer $\Delta \ge 34$.

Suppose for contradiction that $K_{2\Delta}$ admits a red–blue edge coloring with no monochromatic copy of $H_4$.

**Step 1 (Maximum monochromatic degree $\le \Delta + 6$).**
Suppose some vertex $x \in V(K_{2\Delta})$ has a monochromatic neighborhood $R_x$ (without loss of generality red) of size $M := |R_x| \ge \Delta + 7$.
- If $G_{\text{red}}[R_x]$ contains a copy of $F_4$ on five vertices ($b_1$ adjacent to $x_1, x_1', x_2$, and $x_2$ adjacent to $b_2$), then since $M - 5 \ge \Delta + 2 > \Delta - 2$, choosing $\Delta - 2$ remaining vertices of $R_x$ as $y_1, \dots, y_{\Delta - 2}$ produces a red $H_4$ centered at $x$, a contradiction.
- Otherwise $G_{\text{red}}[R_x]$ is $F_4$-free. We classify its connected components:
  - If a vertex $u \in R_x$ has red degree $d \ge 4$ inside $R_x$, then no neighbor $w \in N_{\text{red}}(u) \cap R_x$ can have any other red neighbor in $R_x$: an edge $w z$ with $z \notin \{u\} \cup N_{\text{red}}(u)$ gives $F_4$ using $u$, $w$, two other neighbors of $u$, and $z$; an edge $w w'$ inside $N_{\text{red}}(u)$ gives $F_4$ using $u$, $w$, two neighbors in $N_{\text{red}}(u) \setminus \{w, w'\}$, and $w'$ (possible since $d \ge 4$). Hence the component of $u$ is a star $K_{1, d}$.
  - If a vertex $u$ has red degree $3$ in $R_x$ and no vertex in its component has red degree $\ge 4$, then no neighbor of $u$ can have a neighbor outside $\{u\} \cup N_{\text{red}}(u)$ (else $F_4$), so the component of $u$ has order $4$ and maximum degree $3$.
  - Any remaining component has maximum degree at most $2$.

  Let $S \subseteq R_x$ be the set of centers of all star components $K_{1, d}$ with $d \ge 4$, and set $U := R_x \setminus S$. Each vertex of $S$ has at least $4$ private leaves in $U$, so $5|U| \ge 4M \ge 4(\Delta + 7) \ge 164$, giving $|U| \ge 33$. Every vertex in $U$ has red degree at most $3$ in all of $R_x$.

  We greedily embed a blue $H_4$ in $R_x$ with $\{c, b_1, b_2, x_1, x_1', x_2\} \subseteq U$ and $\{y_1, \dots, y_{\Delta - 2}\} \subseteq R_x$:
  1. Pick $b_1 \in U$, then $x_2 \in U \setminus (\{b_1\} \cup N_{\text{red}}(b_1))$ (at least $|U| - 4 \ge 29$ choices).
  2. Pick $b_2 \in U \setminus (\{b_1, x_2\} \cup N_{\text{red}}(x_2))$ (at least $|U| - 5 \ge 28$ choices).
  3. Pick distinct $x_1, x_1' \in U \setminus (\{b_1, b_2, x_2\} \cup N_{\text{red}}(b_1))$ (at least $|U| - 6 \ge 27$ choices).
  4. Pick $c \in U \setminus (\{b_1, b_2, x_1, x_1', x_2\} \cup N_{\text{red}}(b_1) \cup N_{\text{red}}(b_2))$ (at least $|U| - 5 - 6 = |U| - 11 \ge 22 \ge 1$ choices).
  5. Pick $\Delta - 2$ level-$1$ leaves $y_1, \dots, y_{\Delta - 2}$ from $R_x \setminus (\{c, b_1, b_2, x_1, x_1', x_2\} \cup N_{\text{red}}(c))$. Because $c \in U$ has at most $3$ red neighbors in $R_x$, at least $M - 6 - 3 = M - 9 \ge \Delta - 2$ vertices are available.

  All required edges are blue, giving a blue $H_4$, a contradiction.

Thus $d_{\text{red}}(x), d_{\text{blue}}(x) \le \Delta + 6$ for every $x \in V(K_{2\Delta})$.

**Step 2 (Analysis of $J = G_{\text{red}}[B, R]$).**
Since every vertex of $K_{2\Delta}$ has degree $2\Delta - 1$, every vertex has monochromatic degree at least $\Delta$. Fix any vertex $v \in V(K_{2\Delta})$; without loss of generality $R := N_{\text{red}}(v)$ satisfies $\Delta \le |R| \le \Delta + 6$, and $B := N_{\text{blue}}(v)$ satisfies
$$|B| = 2\Delta - 1 - |R| \ge 2\Delta - 1 - (\Delta + 6) = \Delta - 7 \ge 27.$$
Since $v$ cannot be the center of a red $H_4$, the bipartite graph $J = G_{\text{red}}[B, R]$ contains no copy of $F_4$ with $\{b_1, b_2\} \subseteq R$ and $\{x_1, x_1', x_2\} \subseteq B$.

Define $R_{\ge 3} := \{w \in R : d_J(w) \ge 3\}$, $R_{\le 2} := R \setminus R_{\ge 3}$, and $B_{\text{star}} := \bigcup_{w \in R_{\ge 3}} N_J(w) \subseteq B$. If a vertex $w \in R_{\ge 3}$ had a neighbor $x_2 \in N_J(w)$ that was also adjacent in $J$ to some $b_2 \in R \setminus \{w\}$, then picking two other vertices $x_1, x_1' \in N_J(w) \setminus \{x_2\}$ would form $F_4$ in $J$ with $\{w, b_2\} \subseteq R$ and $\{x_1, x_1', x_2\} \subseteq B$, a contradiction. Consequently, every $u \in B_{\text{star}}$ has $d_J(u) = 1$, and there are no edges of $J$ between $R_{\ge 3}$ and $B \setminus B_{\text{star}}$.

- **Case A ($|B_{\text{star}}| \ge 4$).**
  Choose four distinct vertices $u^*, u_1, u_2, u_3 \in B_{\text{star}}$. Each satisfies $d_J = 1$, so $d_J(u^*) = 1$ and $\sum_{i=1}^3 d_J(u_i) = 3 \le \Delta - 2$. Lemma 3.1 (with $s = 2$) yields a blue $H_4$, a contradiction.

- **Case B ($|B_{\text{star}}| \le 3$).**
  Then the edges of $J$ incident to $R_{\ge 3}$ number at most $|B_{\text{star}}| \le 3$, while every $w \in R_{\le 2}$ has $d_J(w) \le 2$; hence
  $$e(J) \le 3 + 2|R_{\le 2}| \le 3 + 2|R| \le 2\Delta + 15.$$
  - *Subcase B0:* Some vertex $u^* \in B$ satisfies $d_J(u^*) \le 1$.
    Order $B \setminus \{u^*\}$ as $z_1, \dots, z_{|B|-1}$ with $d_J(z_1) \le \dots \le d_J(z_{|B|-1})$. By Lemma 3.2 (with $k = 3 \le 26 \le |B| - 1$),
    $$d_J(z_1) + d_J(z_2) + d_J(z_3) \le \frac{3 e(J)}{|B| - 1} \le \frac{3(2\Delta + 15)}{\Delta - 8} = \frac{6\Delta + 45}{\Delta - 8}.$$
    For $\Delta \ge 34$ (in fact for all $\Delta \ge 18$), $6\Delta + 45 \le (\Delta - 2)(\Delta - 8) = \Delta^2 - 10\Delta + 16$, since $\Delta^2 - 16\Delta - 29 = (\Delta - 8)^2 - 93 > 0$. Thus $d_J(z_1) + d_J(z_2) + d_J(z_3) \le \Delta - 2$, and Lemma 3.1 (with $s = 2$) yields a blue $H_4$, a contradiction.
  - *Subcase B1:* Every vertex $u \in B$ satisfies $d_J(u) \ge 2$.
    Then $B_{\text{star}} = \emptyset$ and $R_{\ge 3} = \emptyset$, so $d_J(w) \le 2$ for every $w \in R$ and $e(J) \le 2|R| \le 2\Delta + 12$. Let $B_2 := \{u \in B : d_J(u) = 2\}$ and $B_{\ge 3} := B \setminus B_2$.

    - *Subcase B1(i): $|R| \ge \Delta + 1$.* Because $\Delta \ge 34$,
      $$3|B| \ge 3(\Delta - 7) = 3\Delta - 21 > 2\Delta + 12 \ge e(J),$$
      so $B_2$ is non-empty. Pick $u^* \in B_2$; then $Y^* := N_{\text{blue}}(u^*) \cap (R \cup \{v\})$ has size $|R| + 1 - 2 = |R| - 1 \ge \Delta$. Taking the three smallest-degree vertices $z_1, z_2, z_3 \in B \setminus \{u^*\}$, Lemma 3.2 gives
      $$d_J(z_1) + d_J(z_2) + d_J(z_3) \le \frac{3 e(J)}{|B| - 1} \le \frac{6\Delta + 36}{\Delta - 8} \le \Delta - 2$$
      (since $\Delta^2 - 16\Delta - 20 > 0$ for $\Delta \ge 34$). Hence $|Y^* \setminus \bigcup_{i=1}^3 N_J(z_i)| \ge \Delta - (\Delta - 2) = 2$, yielding a blue $H_4$ centered at $u^*$ with level-$1$ neighborhood $Y^*$ and level-$2$ leaves $\{z_1, z_2, z_3\}$, a contradiction.

    - *Subcase B1(ii): $|R| = \Delta$.* Then $|B| = 2\Delta - 1 - \Delta = \Delta - 1$, and $e(J) \le 2|R| = 2\Delta$ while $2|B| = 2\Delta - 2$. Consequently,
      $$\sum_{u \in B_{\ge 3}} (d_J(u) - 2) = e(J) - 2|B| \le 2,$$
      which implies $|B_{\ge 3}| \le 2$, $|B_2| \ge |B| - 2 = \Delta - 3$, and $\sum_{u \in B_{\ge 3}} d_J(u) \le 2|B_{\ge 3}| + 2 \le 6$.

      First suppose some $u^* \in B_2$ has a blue neighbor $z^* \in B \setminus \{u^*\}$. Then $Y^* := N_{\text{blue}}(u^*) \cap (R \cup \{v\})$ has size $|R| + 1 - 2 = \Delta - 1$, so $Y^* \cup \{z^*\}$ is a set of $\Delta$ blue neighbors of $u^*$. Pick three distinct vertices $u_1, u_2, u_3 \in B_2 \setminus \{u^*, z^*\}$ (using $|B_2| \ge \Delta - 3 \ge 31 \ge 5$). Since $\sum_{i=1}^3 d_J(u_i) = 6$, we have
      $$\left|Y^* \setminus \bigcup_{i=1}^3 N_J(u_i)\right| \ge (\Delta - 1) - 6 = \Delta - 7 \ge 27 \ge 2.$$
      Pick distinct $b_1', b_2' \in Y^* \setminus \bigcup_{i=1}^3 N_J(u_i)$, assign $\{x_1, x_1', x_2\} = \{u_1, u_2, u_3\}$, and take $z^*$ together with the remaining $\Delta - 3$ vertices of $Y^* \setminus \{b_1', b_2'\}$ as the $\Delta - 2$ level-$1$ leaves of $u^*$. This gives a blue $H_4$, a contradiction.

      Hence **no vertex of $B_2$ has a blue neighbor in $B$**; in particular, $B_2$ induces a **red clique** of size at least $\Delta - 3$.

      Next, since $\sum_{w \in R} d_J(w) = e(J) \ge 2|B| = 2\Delta - 2$ and $d_J(w) \le 2$ for every $w \in R$, at least $\Delta - 2$ vertices of $R$ have $d_J(w) = 2$. At most $\sum_{u \in B_{\ge 3}} d_J(u) \le 6$ vertices of $R$ have a $J$-neighbor in $B_{\ge 3}$. Since $(\Delta - 2) - 6 = \Delta - 8 \ge 26 \ge 1$, there exists a vertex $w \in R$ with $d_J(w) = 2$ whose two $J$-neighbors $u_1, u_2$ both lie in $B_2$.

      - If $d_{\text{red}}(w) \ge \Delta$, then $w$ has $d_{\text{red}}(w) - 2 \ge \Delta - 2$ red neighbors in $R \cup \{v\}$. Since $B_2$ is a red clique of size $\ge \Delta - 3 \ge 31 \ge 5$, choose three distinct vertices $x_1, x_1', x_2 \in B_2 \setminus \{u_1, u_2\}$; both $u_1$ and $u_2$ are red-adjacent to all three. Taking $w$ as center, $b_1 = u_1$, $b_2 = u_2$, and $\Delta - 2$ red neighbors of $w$ in $R \cup \{v\}$ as $y_1, \dots, y_{\Delta - 2}$ yields a red $H_4$, a contradiction.
      - Otherwise $d_{\text{red}}(w) \le \Delta - 1$. Because $N = 2\Delta$, we obtain $d_{\text{blue}}(w) = (2\Delta - 1) - d_{\text{red}}(w) \ge \Delta$. Exactly $|B| - 2 = \Delta - 3$ of these blue neighbors lie in $B$ (namely $B \setminus \{u_1, u_2\}$), and $w v$ is red, so $w$ has at least $3$ blue neighbors in $R$. Pick three distinct vertices $a_1, a_2, a_3 \in N_{\text{blue}}(w) \cap R$; then $(B \setminus \{u_1, u_2\}) \cup \{a_1, a_2, a_3\}$ is a set of exact size $\Delta$ in $N_{\text{blue}}(w)$. Pick two distinct vertices $b_1', b_2' \in B_2 \setminus \{u_1, u_2\}$ (using $|B_2| - 2 \ge \Delta - 5 \ge 29 \ge 2$). Since $b_1', b_2' \in B_2$, each has only $2$ red neighbors in $R$, so
        $$\left|R \setminus (\{w, a_1, a_2, a_3\} \cup N_J(b_1') \cup N_J(b_2'))\right| \ge \Delta - 1 - 3 - 2 - 2 = \Delta - 8 \ge 26 \ge 3.$$
        Choosing three distinct vertices $x_1^*, {x_1'}^*, x_2^*$ from this set gives a blue $H_4$ centered at $w$ (with $b_1', b_2'$ blue-adjacent to all three, and the remaining $\Delta - 2$ vertices of $(B \setminus \{u_1, u_2\}) \cup \{a_1, a_2, a_3\}$ as level-$1$ leaves), a final contradiction.

This completes the proof of Theorem 1.3(2). $\square$

---

## 6. Computational Verification Summary

The companion script `src/verify_bls_trees.py` (pure Python 3 standard library, exact integer arithmetic, zero floating-point operations) independently verifies the finite combinatorial and algebraic components of this paper:
1. **Bipartite chord orbit classification:** Enumerates all bipartite chords of $T_\Delta$ and $U_\Delta$ for $4 \le \Delta \le 10$ and computes their exact orbits under the graph automorphism group (verifying pairwise non-isomorphism of the resulting chord-added graphs), confirming exactly $4$ orbits for $T_\Delta$ ($e_1, e_2, e_3, e_4$) and exactly $2$ orbits for $U_\Delta$ ($e_1^U, e_2^U$).
2. **Subgraph isomorphisms for Corollary 1.4:** Explicitly verifies bijections witnessing $U_\Delta + e_1^U \cong (T_\Delta + e_1) - x_1'$ and $U_\Delta + e_2^U \cong (T_\Delta + e_1) - x_2$ (exact graph isomorphisms) for $4 \le \Delta \le 12$.
3. **Exhaustive verification of $G_1(\Delta)$ ($4 \le \Delta \le 10$):** Constructs $G_1(\Delta)$ on $2\Delta$ vertices, confirms $\Delta$-regularity of red and $(\Delta - 1)$-regularity of blue, verifies via exact bitmask backtracking that neither $G_1(\Delta)$ nor $\overline{G_1(\Delta)}$ contains $T_\Delta + e_2$ or $T_\Delta + e_3$, and exhibits explicit embeddings of $T_\Delta$, $T_\Delta + e_1$, $T_\Delta + e_4$, $U_\Delta + e_1^U$, and $U_\Delta + e_2^U$ in $G_1(\Delta)$.
4. **Exhaustive verification of $G_2(\Delta)$ (even $6 \le \Delta \le 14$):** Constructs $G_2(\Delta)$ on $2\Delta - 1$ vertices, confirms the exact red degree sequence $(\Delta, \Delta - 1, \dots, \Delta - 1)$ and blue degree sequence $(\Delta - 2, \Delta - 1, \dots, \Delta - 1)$, verifies via exact bitmask backtracking that neither $G_2(\Delta)$ nor $\overline{G_2(\Delta)}$ contains $T_\Delta + e_4$, and exhibits explicit embeddings of $T_\Delta$ and $T_\Delta + e_1$ in $G_2(\Delta)$.
5. **Exact integer threshold checks:** Checks the listed arithmetic threshold inequalities appearing in the proofs of Theorems 1.1 ($\Delta \ge 23$), 1.2 ($\Delta \ge 32$), 1.3 ($\Delta \ge 34$), and Corollary 1.4 ($\Delta \ge 32$) over all $\Delta \in [\Delta_0, 200]$, together with the proof-threshold boundary at $\Delta_0 - 1$ where the controlling inequality of each proof stops holding (note this is a boundary of our proof method rather than of the theorem itself; for instance, **[Sun21, Theorem 3.1]** already yields $R(T_\Delta) = R(K_{1, \Delta})$ at $\Delta = 19, 21$).

Note that the script verifies finite instances and the listed algebraic inequalities; the general statements for all $\Delta \ge \Delta_0$ are established by the analytic proofs in Sections 2–5.

---

## 7. Open Questions

1. **Exact values of $R(T_\Delta + e_2)$ and $R(T_\Delta + e_3)$:** Theorem 1.1 proves $R(T_\Delta + e_2), R(T_\Delta + e_3) \ge 2\Delta + 1$. Is $R(T_\Delta + e_2) = R(T_\Delta + e_3) = 2\Delta + 1$ for all sufficiently large $\Delta$, or can adding a single bipartite chord to a tree increase the Ramsey number by an arbitrarily large additive constant (or even a linear amount)?
2. **Smallest order of a counterexample to Conjecture 5:** Combining Theorem 1.1 with **[Sun21, Theorem 3.1]** yields counterexamples at $n = 23, 25$ and every order $n \ge 27$ ($\Delta \in \{19, 21\}$ and all $\Delta \ge 23$). What is the smallest order $n \ge 5$ of a non-star tree $T$ with a bipartite chord $e$ satisfying $R(T + e) > R(T)$? In particular, does $T_\Delta = T(2, 1; \Delta - 2)$ already refute Conjecture 5 for small values $4 \le \Delta \le 18$ or $\Delta \in \{20, 22\}$?
3. **Conjecture 4 at diameter $4$ and beyond:** Theorem 1.2 confirms Conjecture 4 for $T_\Delta$, and Corollary 1.4 confirms Conjecture 5 for $U_\Delta$. Does every diameter-$4$ tree (including those with $d_2 \ge 2$, where $R(T) \ge 2\Delta + 1 > R(K_{1, \Delta})$ by Proposition 1.5(1)) satisfy Conjecture 4?
4. **Low-maximum-degree trees:** Montgomery, Pavez-Signé, and Yan **[MPY25]** proved that every $n$-vertex tree $T$ with $\Delta(T) \le c n$ satisfies $R(T) = \max\{2t_1, t_1 + 2t_2\} - 1$ (where $t_1 \ge t_2$ are the bipartition class sizes), improving the asymptotic theorem of Haxell, Łuczak, and Tingley **[HaŁT02]**. Because our counterexamples $T_\Delta$ have $\Delta(T_\Delta) = n - 4$, it remains completely open whether Conjecture 5 holds for bounded-degree or small-maximum-degree trees ($\Delta(T) \le c n$).

---

## References

- **[BahSp13]** P. Bahls and T. S. Spencer, *On the Ramsey numbers of trees with small diameter*, Graphs and Combinatorics **29**(1) (2013), 39–44. DOI: `10.1007/s00373-011-1098-y` (`arXiv:1604.06513`).
- **[BalLS06]** P. N. Balister, J. Lehel, and R. H. Schelp, *Ramsey unsaturated and saturated graphs*, Journal of Graph Theory **51**(1) (2006), 22–32. DOI: `10.1002/jgt.20118`.
- **[BuEr76]** S. A. Burr and P. Erdős, *Extremal Ramsey theory for graphs*, Utilitas Mathematica **9** (1976), 247–258.
- **[BuRo73]** S. A. Burr and J. A. Roberts, *On Ramsey numbers for stars*, Utilitas Mathematica **4** (1973), 217–220.
- **[GrHK79]** J. W. Grossman, F. Harary, and M. Klawe, *Generalized Ramsey theory for graphs, X: Double stars*, Discrete Mathematics **28**(3) (1979), 247–254. DOI: `10.1016/0012-365X(79)90132-8`.
- **[Har72]** F. Harary, *Recent results on generalized Ramsey theory for graphs*, in *Graph Theory and Applications* (Proc. Conf., Western Michigan Univ., Kalamazoo, Mich., 1972), Lecture Notes in Mathematics **303**, Springer, Berlin (1972), 125–138. DOI: `10.1007/BFb0067364`.
- **[HaŁT02]** P. E. Haxell, T. Łuczak, and P. W. Tingley, *Ramsey numbers for trees of small maximum degree*, Combinatorica **22**(2) (2002), 287–320.
- **[Ho10]** P. T. Ho, *On Ramsey unsaturated and saturated graphs*, Australasian Journal of Combinatorics **46** (2010), 13–18.
- **[MPY25]** R. Montgomery, M. Pavez-Signé, and J. Yan, *Ramsey numbers of trees*, preprint, `arXiv:2509.07934` (September 2025).
- **[Rad26]** S. P. Radziszowski, *Small Ramsey numbers*, The Electronic Journal of Combinatorics, Dynamic Survey **DS1**, Revision #18 (April 24, 2026).
- **[Sun21]** Z.-H. Sun, *Ramsey numbers for trees II*, Czechoslovak Mathematical Journal **71**(2) (2021), 351–372. DOI: `10.21136/cmj.2021.0328-19` (`arXiv:1410.7637`).
