# Disjoint-Branch Clique Trees, Sharp Connectivity Thresholds, and the Structure of Claw-Free Strongly Chordal Graphs

## Abstract

Adam LaClair, Matthew Mastroeni, Jason McCullough, and Irena Peeva (*Forum of Mathematics, Sigma* **14** (2026), e3, `doi:10.1017/fms.2025.10153`, `arXiv:2601.15243`, `[LMMP26]`) proved that the binomial edge ideal $J_G$ of a finite simple graph $G$ is Koszul if and only if $G$ is claw-free and strongly chordal. Building on Ene, Herzog, and Hibi `[EHH14]`, they characterized connected claw-free strongly chordal graphs with clique number $\omega(G) \le 3$ as precisely those claw-free graphs whose blocks ($2$-connected components) are closed (`[LMMP26, Corollary 5.1]`), showed via the thick net graph $TN$ (`[LMMP26, Example 5.2]`) that this block characterization fails at higher clique numbers, and posed two open questions in `[LMMP26, Section 5]`: (i) describe the structure of claw-free strongly chordal graphs with $\omega(G) \ge 4$, and (ii) determine whether, for $\omega(G) \le k$ ($k \ge 2$), being strongly chordal and claw-free is equivalent to being chordal with every maximal $(k - 1)$-connected subgraph closed.

We resolve both questions completely through four theorems, building on the clique-tree structure of claw-free chordal graphs established by Berit Grußien (`[Gru19, Lemmas 3.1–3.2, Corollary 3.6, Lemma 3.7]`):

1. **Disjoint-Branch Clique-Tree Characterization (Theorem 1).** Every connected claw-free chordal graph has a unique clique tree (`[Gru19, Corollary 3.6]`) with incomparable adjacent separators (a consequence of `[Gru19, Lemmas 3.1–3.2]`; short direct proofs are given in Lemmas 1–2). Extending Grußien's star/fork branching-clique dichotomy (`[Gru19, Lemma 3.7]`) from claw-free chordal graphs to an explicit if-and-only-if characterization inside all chordal graphs (without pre-assuming claw-freeness or clique-tree uniqueness), we prove that a connected graph $G$ is claw-free and strongly chordal (equivalently, $J_G$ is Koszul) if and only if $G$ is chordal and admits a clique tree $T$ (necessarily unique) such that (i) at every branching clique $C \in V(T)$ ($\deg_T(C) \ge 3$), the incident minimal separators $\{C \cap C' : C' \in N_T(C)\}$ are pairwise disjoint, and (ii) every maximal branch-free path $P$ in $T$ induces a closed (proper interval) subgraph $G[P]$.
2. **Sharp Twin Connectivity-Clique Thresholds (Theorem 2).** For any $r \ge 1$ and $k \ge 2$, let $G$ be an $r$-connected, claw-free, chordal graph with $\omega(G) \le k$. Separator-incidence counting from `[Gru19, Lemma 3.1, Lemma 3.7]` and Theorem 1(i) yields two exact upper bounds: if $r > 2k/3$, then $G$ is closed (hence automatically strongly chordal); if $G$ is strongly chordal and $r > k/3$, then $G$ is closed. We prove that both thresholds are sharp for every $k \ge 3$, witnessed by the balanced $3$-sun blow-ups $S_3(\lfloor k/3 \rfloor, \lfloor (k+1)/3 \rfloor, \lfloor (k+2)/3 \rfloor)$ (connectivity $\lfloor 2k/3 \rfloor$) and the padded generalized thick nets $TN_{\lfloor k/3 \rfloor, k}$ (connectivity $\lfloor k/3 \rfloor$). In particular, the thick net $TN$ of `[LMMP26, Example 5.2]` has clique number $\omega(TN) = 6$ and is isomorphic to $TN_{2,6}$.
3. **Complete $(k, r)$ Classification, Optimal $\omega \le 5$ Block Extension, and $r = k - 1$ Verdict (Theorem 3).** We completely classify all pairs $(k, r) \in \mathbb{Z}_{\ge 2} \times \mathbb{Z}_{\ge 1}$ for which being claw-free and strongly chordal on connected graphs with $\omega(G) \le k$ is equivalent to being chordal (with or without claw-freeness) with every maximal $r$-connected subgraph closed. With claw-freeness on the right-hand side, the equivalence holds **if and only if** ($k = 2$ and $r \ge 1$) or ($k \in \{3, 4, 5\}$ and $r = 2$) — extending `[LMMP26, Corollary 5.1]` optimally from $\omega(G) \le 3$ to $\omega(G) \le 5$ (sharp at $\omega = 6$ via $TN_{2,6}$) and proving a universal no-go theorem for all $k \ge 6$ and all $r \ge 1$. Without claw-freeness, the equivalence holds **if and only if** $(k, r) = (2, 1)$. For the specific $r = k - 1$ question in `[LMMP26, Section 5]`, the equivalence holds at $k = 2$, fails verbatim at $k = 3$ without claw-freeness ($K_{1,3}$) while holding with claw-freeness, and for every $k \ge 4$ has a true forward implication (even for claw-free chordal graphs) and a false converse even under claw-freeness, $\omega(G) = k$, and $\lfloor 2k/3 \rfloor$-connectivity.
4. **Rigid Path-Power Classification (Theorem 4).** For every $k \ge 2$, a graph $H$ with $\omega(H) \le k$ and $|V(H)| \ge k$ is $(k - 1)$-connected, claw-free, and strongly chordal (equivalently, $(k - 1)$-connected and closed) if and only if $H \cong K_k$ or $H \cong P_n^{k-1}$ for some $n \ge k + 1$ (equivalently, $H \cong P_n^{k-1}$ for $n \ge k$). For every $k \in \{2\} \cup \{4, 5, \dots\}$, strong chordality is redundant and mere chordality suffices; at $k = 3$, the $3$-sun (tent) $S_3$ witnesses sharpness.

All theorems, extremal families, exhaustive small-graph regimes ($n \le 6$), and the thick net minimality analysis are independently checked by an exact integer, zero-floating-point Python verifier (`src/verify_cfsc_structure.py`).

---

## 1. Introduction

Let $G = (V(G), E(G))$ be a finite simple graph and let $J_G$ denote its binomial edge ideal in the polynomial ring $S = K[x_1, \dots, x_n, y_1, \dots, y_n]$ over a field $K$. Building on Ene, Herzog, and Hibi `[EHH14]`, who proved necessity and obtained a block-tree characterization for $\omega(G) \le 3$, Adam LaClair, Matthew Mastroeni, Jason McCullough, and Irena Peeva `[LMMP26, Theorem 1.2, Corollary 2.4]` proved the complete algebraic-combinatorial characterization:

> $J_G$ is Koszul if and only if $G$ is chordal, claw-free, and tent-free — equivalently, if and only if $G$ is claw-free and strongly chordal.

Here a graph is *chordal* if it contains no induced cycle $C_\ell$ of length $\ell \ge 4$ `[Dir61]`, *claw-free* if it contains no induced $K_{1,3}$, *tent-free* if it contains no induced $3$-sun (also called the *tent* or $3$-trampoline), and *strongly chordal* if it is chordal and contains no induced $r$-sun ($r$-trampoline) for any $r \ge 3$ `[Far83]`. Because every $r$-sun with $r \ge 4$ contains an induced claw, a claw-free chordal graph is strongly chordal if and only if it is tent-free (`[Far83]`, `[LMMP26, Corollary 2.4]`).

A central subclass is that of *closed* graphs (graphs admitting a vertex labeling $v_1, \dots, v_n$ such that $v_i v_k \in E(G)$ with $i < j < k$ implies $v_i v_j, v_j v_k \in E(G)$). By Crupi and Rinaldo `[CR14]`, closed graphs are precisely *proper interval* (equivalently, unit interval or indifference) graphs; by Fulkerson and Gross `[FG65]` and Roberts `[Rob69]`, a graph is proper interval if and only if it is a claw-free interval graph, equivalently chordal, claw-free, tent-free, and net-free, equivalently admitting a *clique path* (in each connected component) and being claw-free.

In `[LMMP26, Section 5]`, LaClair, Mastroeni, McCullough, and Peeva observed (`[LMMP26, Corollary 5.1]`, combining `[LMMP26, Theorem 1.2]` with `[EHH14, Theorem 2.6]`) that for a connected graph $G$ with $\omega(G) \le 3$, being strongly chordal and claw-free is equivalent to being claw-free with every block ($2$-connected component) closed. They then exhibited the $9$-vertex *thick net* graph $TN$ (`[LMMP26, Example 5.2]`), which is $2$-connected, claw-free, and strongly chordal yet not closed (it contains an induced net), and closed `[LMMP26, Section 5]` with two explicit open problems:

> "It is an open question to describe the structure of claw-free strongly chordal graphs with $\omega(G) \ge 4$. In particular, if $\omega(G) \le k$ for some $k \ge 2$, we don't know if being strongly chordal and claw-free is equivalent to being chordal and every maximal $(k - 1)$-connected subgraph of $G$ is closed; note that the thick net does not rule out this, since its maximal $3$-connected subgraphs are its maximal cliques."

### Prior Structural Work and Contributions

Two lines of earlier structural graph theory bear directly on this problem:
- Confessore, Dell'Olmo, and Giordani `[CDG99]` partitioned the vertex set of a claw-free strongly chordal graph into cliques whose adjacency graph is a tree and established an associated vertex ordering and edge orientation in which every directed path lies in at most two maximal cliques, without developing a clique-tree branching characterization or connectivity-versus-clique-number thresholds.
- In descriptive complexity, Berit Grußien `[Gru19, Section 3]` investigated clique trees of *claw-free chordal* graphs (without treating strongly chordal graphs, nets, clique numbers, or binomial edge ideals). She proved that every connected claw-free chordal graph has a unique clique tree (`[Gru19, Corollary 3.6]`, via `[Gru19, Lemmas 3.1–3.2]`, which also imply incomparability of adjacent separators) and classified every branching clique ($\deg_T(B) \ge 3$) as either a *star clique* (pairwise disjoint incident separators) or a *fork clique* (`[Gru19, Lemma 3.7]`, which yields a fork triangle whose three private neighbors induce a tent).

Connecting `[Gru19]` to `[LMMP26]` yields the structural key to `[LMMP26, Section 5]`:
1. Within claw-free chordal graphs, forbidding tents eliminates fork cliques from `[Gru19, Lemma 3.7]` and leaves only star cliques (pairwise disjoint incident separators at every branching clique). In Theorem 1 we upgrade this to a complete if-and-only-if characterization directly inside the class of *all* chordal graphs — proving the converse without pre-assuming claw-freeness or clique-tree uniqueness via a spanning-subtree pigeonhole argument.
2. Counting separator incidences at a branching clique immediately yields the upper bounds $r > 2k/3$ (claw-free chordal) and $r > k/3$ (claw-free strongly chordal) for closedness (Theorem 2). We construct explicit extremal families — balanced $3$-sun blow-ups $S_3(\lfloor k/3 \rfloor, \lfloor (k+1)/3 \rfloor, \lfloor (k+2)/3 \rfloor)$ and padded generalized thick nets $TN_{\lfloor k/3 \rfloor, k}$ — proving both thresholds are sharp for every $k \ge 3$. In particular, the central clique $\{2, 3, 4, 5, 6, 7\}$ of the thick net $TN$ in `[LMMP26, Example 5.2]` has size $6$, so $\omega(TN) = 6$ and $TN \cong TN_{2,6}$ is the smallest possible $2$-connected obstruction!
3. Combining Theorem 2 with the asymmetric $3$-sun blow-ups $S_3(1, 1, k - 2)$ yields the complete classification of all $(k, r) \in \mathbb{Z}_{\ge 2} \times \mathbb{Z}_{\ge 1}$ (Theorem 3): the block characterization of `[LMMP26, Corollary 5.1]` extends optimally to $\omega(G) \le 5$ (sharp at $\omega = 6$ via $TN_{2,6}$), no maximal $r$-connected closed-subgraph characterization exists for any $k \ge 6$ and any $r \ge 1$, and the $r = k - 1$ question of `[LMMP26, Section 5]` is settled completely for every $k \ge 2$.
4. At the extremal connectivity $r = k - 1$ with $\omega(H) \le k$, we establish complete structural rigidity (Theorem 4): the resulting graphs are precisely the path powers $P_n^{k-1}$ ($n \ge k$), with mere chordality sufficing for every $k \in \{2\} \cup \{4, 5, \dots\}$ and $S_3$ witnessing sharpness at $k = 3$.

---

## 2. Preliminaries and Conventions

All graphs in this paper are finite, simple, and undirected. For a graph $G$, we write $V(G)$ for its vertex set, $E(G)$ for its edge set, $N_G(v)$ and $N_G[v] = N_G(v) \cup \{v\}$ for the open and closed neighborhoods of $v \in V(G)$, $G[S]$ for the induced subgraph on $S \subseteq V(G)$, and $\omega(G)$ for the clique number (maximum size of a clique). Because every property studied here (chordality, strong chordality, claw-freeness, closedness, and Koszulness of $J_G$) decomposes across connected components, we focus on connected graphs when using clique trees and note disconnected reductions explicitly where relevant.

### 2.1. Clique Trees and the Helly Property

Let $G$ be a connected chordal graph and let $\mathcal{K}(G)$ be the set of all maximal cliques of $G$. A *clique tree* of $G$ is a tree $T$ with vertex set $V(T) = \mathcal{K}(G)$ such that for every vertex $v \in V(G)$, the induced subgraph
$$T_v := T[\{C \in \mathcal{K}(G) : v \in C\}]$$
is a (connected, nonempty) subtree of $T$. By Blair and Peyton `[BP93]`, every connected chordal graph admits at least one clique tree; moreover, if $\{C, C'\} \in E(T)$, then $C \cap C'$ is a minimal vertex separator of $G$ separating $C \setminus C'$ from $C' \setminus C$ (in particular, $C \cap C' \neq \emptyset$ since $G$ is connected). Conversely, a spanning tree $T$ of the clique intersection graph is a clique tree of $G$ if and only if $\sum_{\{C,C'\} \in E(T)} |C \cap C'| = \sum_{v \in V(G)} (|\{C \in \mathcal{K}(G) : v \in C\}| - 1)$ (`[BP93]`).

We use two standard consequences of the clique-tree property:
- **Path containment:** If $A, B \in V(T)$ and $C, C'$ are adjacent on the unique $A$–$B$ path in $T$, then $A \cap B \subseteq C \cap C'$ (every $u \in A \cap B$ belongs to the subtree $T_u$, which contains the unique $A$–$B$ path).
- **Helly property for subtrees of a tree:** Any finite family of pairwise intersecting subtrees of a tree has nonempty total intersection.

A vertex $C \in V(T)$ is called a *branching clique* if $\deg_T(C) \ge 3$. When $|V(T)| = 1$, we take $P = T$ to be the unique *maximal branch-free path* of $T$. When $|V(T)| \ge 2$, a *maximal branch-free path* of $T$ is a path $P = (C_0, C_1, \dots, C_\ell)$ ($\ell \ge 1$) in $T$ whose internal vertices $C_1, \dots, C_{\ell-1}$ all satisfy $\deg_T(C_i) = 2$ and whose endpoints satisfy $\deg_T(C_0) \neq 2$ and $\deg_T(C_\ell) \neq 2$ (each endpoint is either a leaf or a branching clique of $T$). Note that the edge sets of the maximal branch-free paths partition $E(T)$, and any two distinct maximal branch-free paths intersect in at most one vertex (which must be a branching clique). For any subgraph $Q \subseteq T$, we write
$$G[Q] := G\!\left[\bigcup_{C \in V(Q)} C\right].$$

### 2.2. Forbidden Induced Subgraphs and Closed Graphs

We recall three standard $4$-vertex and $6$-vertex graphs:
- The *claw* $K_{1,3}$ has center $u$ adjacent to three pairwise non-adjacent vertices $v_1, v_2, v_3$; we denote it $\{u; v_1, v_2, v_3\}$.
- The *tent* (or $3$-sun) $S_3$ has a central triangle $\{a_1, a_2, a_3\}$ and an outer independent set $\{b_1, b_2, b_3\}$ such that $N(b_i) \cap \{a_1, a_2, a_3\} = \{a_1, a_2, a_3\} \setminus \{a_i\}$ for $i = 1, 2, 3$.
- The *net* has a central triangle $\{a_1, a_2, a_3\}$ and an outer independent set $\{b_1, b_2, b_3\}$ such that $N(b_i) \cap \{a_1, a_2, a_3\} = \{a_i\}$ for $i = 1, 2, 3$.

For any graph $G$:
- $G$ is chordal $\iff$ $G$ has no induced cycle $C_\ell$ ($\ell \ge 4$) `[Dir61]`.
- $G$ is strongly chordal $\iff$ $G$ is chordal and $r$-sun-free for all $r \ge 3$ `[Far83]`.
- $G$ is claw-free and strongly chordal $\iff$ $G$ is chordal, claw-free, and tent-free (`[Far83]`, `[LMMP26, Corollary 2.4]`) $\iff$ $J_G$ is Koszul (`[LMMP26, Theorem 1.2]`).
- $G$ is closed $\iff$ $G$ is a proper interval graph `[CR14]` $\iff$ $G$ is a claw-free interval graph `[Rob69]` $\iff$ every connected component of $G$ admits a clique path and is claw-free `[FG65]`.

### 2.3. Connectivity Conventions

Two standard conventions for "$r$-connected" appear in the graph-theory and commutative-algebra literature (for an integer $r \ge 1$):
1. **Standard vertex connectivity ($\kappa(H) \ge r$):** A graph $H$ is $r$-connected if $|V(H)| > r$ and $H - S$ is connected for every $S \subseteq V(H)$ with $|S| < r$. Under this convention, $\kappa(K_m) = m - 1$, so a complete graph $K_m$ is $r$-connected if and only if $m \ge r + 1$.
2. **No-small-cutset convention (block convention extended to $r$):** A connected graph $H$ has no separating vertex set of size $< r$; equivalently, $H$ is either $r$-connected in the standard sense or a complete graph $K_m$ with $1 \le m \le r$. This is the convention adopted in `[LMMP26, Section 5]` for $2$-connected blocks (which include $K_2$ bridges and isolated $K_1$ components) and for the remark that the maximal $3$-connected subgraphs of $TN$ are all four of its maximal cliques (one $K_6$ and three $K_3$'s).

We work primarily under the standard vertex-connectivity convention ($\kappa(H) \ge r$, $|V(H)| > r$) while explicitly recording the exact compatibility with the no-small-cutset convention throughout. Because every complete graph $K_m$ is closed, claw-free, and strongly chordal, Theorems 2 and 3 hold under **both** conventions verbatim, and Theorem 4 differs only by adjoining the small cliques $\{K_m : 1 \le m \le k - 1\}$.

### 2.4. Path Powers

For integers $n \ge 1$ and $d \ge 1$, the $d$-th *path power* $P_n^d$ (also called a *straight linear $d$-tree* when $n \ge d + 1$) is the graph with vertex set $\{1, 2, \dots, n\}$ and edges $\{i, j\}$ for all $1 \le i < j \le n$ with $j - i \le d$. Note that $P_m^{k-1} \cong K_m$ for all $1 \le m \le k$, while for $n \ge k + 1$, $P_n^{k-1}$ has $\omega(P_n^{k-1}) = k$, $\kappa(P_n^{k-1}) = k - 1$, and maximal cliques $\{i, i+1, \dots, i+k-1\}$ ($1 \le i \le n - k + 1$) arranged in a clique path; in particular, $P_n^{k-1}$ is closed (the natural ordering $1, 2, \dots, n$ is a closed labeling).

---

## 3. Unique Clique Trees and the Complete Structural Characterization

Lemma 2 below is due to Berit Grußien (`[Gru19, Corollary 3.6]`), and Lemma 1 is a direct consequence of her path and clique-betweenness results (`[Gru19, Lemmas 3.1–3.2]`); we include short, direct self-contained proofs via separator incomparability and double path containment so that the paper is self-contained.

### Lemma 1 (Incomparable Adjacent Separators; cf. `[Gru19, Lemmas 3.1–3.2]`)

Let $G$ be a connected claw-free chordal graph and let $T$ be any clique tree of $G$. For every $C \in V(T)$ and any two distinct neighbors $C_1, C_2 \in N_T(C)$, the minimal separators $S_1 = C \cap C_1$ and $S_2 = C \cap C_2$ are incomparable under inclusion: $S_1 \not\subseteq S_2$ and $S_2 \not\subseteq S_1$.

**Proof.** Suppose for contradiction that $S_1 \subseteq S_2$. Since $G$ is connected and $\{C, C_1\} \in E(T)$, we have $S_1 \neq \emptyset$; choose $u \in S_1$ (hence $u \in S_2 \subseteq C$). Because $C_1, C_2, C$ are distinct maximal cliques, the sets $C_1 \setminus C$, $C_2 \setminus C$, and $C \setminus C_2 = C \setminus S_2$ are all nonempty; pick $v_1 \in C_1 \setminus C$, $v_2 \in C_2 \setminus C$, and $w \in C \setminus S_2$.

Since $v_i \notin C$, the clique subtree $T_{v_i}$ lies strictly inside the component of $T - C$ containing $C_i$ ($i = 1, 2$). Because $C_1 \neq C_2$ are distinct neighbors of $C$ in the tree $T$, these two components are disjoint, so $v_1 \neq v_2$ and $v_1 v_2 \notin E(G)$ (every edge lies in some maximal clique). Moreover, if $v_i w \in E(G)$ for some $i \in \{1, 2\}$, then some maximal clique $K \in V(T)$ contains $\{v_i, w\}$, so $K$ lies in the $C_i$-component of $T - C$ while $C \in V(T_w)$; path containment along the $C$–$K$ path in $T$ forces $w \in C \cap C_i = S_i \subseteq S_2$, contradicting $w \in C \setminus S_2$. Hence $v_1, v_2, w$ are distinct and pairwise non-adjacent. Meanwhile $u \in C \cap C_1 \cap C_2$ is adjacent to $v_1, v_2, w$ (and $u \notin \{v_1, v_2, w\}$ since $v_1, v_2 \notin C$ and $w \notin S_2$). Thus $G[\{u, v_1, v_2, w\}]$ is an induced claw, contradicting that $G$ is claw-free. $\square$

### Lemma 2 (Unique Clique Tree; `[Gru19, Corollary 3.6]`)

Every connected claw-free chordal graph $G$ admits a unique clique tree.

**Proof.** Suppose $T$ and $T'$ are two distinct clique trees of $G$ on vertex set $\mathcal{K}(G)$. Since $|E(T)| = |E(T')| = |\mathcal{K}(G)| - 1$, there exists an edge $e = \{X, Y\} \in E(T) \setminus E(T')$. Removing $e$ from $T$ partitions $\mathcal{K}(G)$ into two components $V_1 \ni X$ and $V_2 \ni Y$. Because $T'$ is connected, the unique $X$–$Y$ path in $T'$ contains an edge $e' = \{A, B\} \in E(T')$ with $A \in V_1$ and $B \in V_2$. Since $e \notin E(T')$ and $e' \in E(T')$, we have $\{A, B\} \neq \{X, Y\}$.

In the clique tree $T$, the unique $A$–$B$ path $P$ crosses the cut edge $e = \{X, Y\}$, so path containment yields $A \cap B \subseteq X \cap Y$. Symmetrically, in the clique tree $T'$, the edge $e' = \{A, B\}$ lies on the unique $X$–$Y$ path, so path containment yields $X \cap Y \subseteq A \cap B$. Therefore $A \cap B = X \cap Y$.

Because $\{A, B\} \neq \{X, Y\}$, either $A \neq X$ or $B \neq Y$; without loss of generality $A \neq X$. Let $Z \in V_1$ be the neighbor of $X$ on the $A$–$X$ subpath of $P$ in $T$. Then $Z \neq Y$ (as $Z \in V_1$ and $Y \in V_2$), and the edge $\{X, Z\}$ lies on $P$, so path containment in $T$ gives
$$X \cap Y = A \cap B \subseteq X \cap Z,$$
contradicting Lemma 1 for the distinct neighbors $Y, Z \in N_T(X)$. $\square$

### Theorem 1 (Disjoint-Branch Clique-Tree Characterization)

For any connected graph $G$, the following are equivalent:
- **(a)** $G$ is claw-free and strongly chordal (equivalently, its binomial edge ideal $J_G$ is Koszul by `[LMMP26, Theorem 1.2, Corollary 2.4]`).
- **(b)** $G$ is chordal and admits a clique tree $T$ (which is then necessarily unique) such that:
  - **(i)** for every branching clique $C \in V(T)$ ($\deg_T(C) \ge 3$), the incident minimal separators $\{C \cap C' : C' \in N_T(C)\}$ are pairwise disjoint; and
  - **(ii)** for every maximal branch-free path $P$ in $T$, the induced subgraph $G[P] = G[\bigcup_{C \in V(P)} C]$ is closed (proper interval).

*(Note: A general graph $G$ is claw-free and strongly chordal if and only if each of its connected components satisfies (b). Within claw-free chordal graphs, condition (i) is equivalent to every branching clique being a star clique in Grußien's sense `[Gru19, Lemma 3.7]`, since fork cliques yield induced tents; the converse `(b) => (a)` below holds across all chordal graphs without pre-assuming claw-freeness or uniqueness of $T$.)*

**Proof.**

**`(a) => (b)`.** Assume $G$ is connected, claw-free, and strongly chordal; then $G$ is chordal and tent-free `[Far83]`, and by Lemma 2 (`[Gru19, Corollary 3.6]`) it has a unique clique tree $T$.

*Verification of (ii).* Let $P$ be a maximal branch-free path in $T$ and set $H := G[P]$. Every $C \in V(P)$ is a maximal clique of $G$ contained in $V(H)$ and hence a maximal clique of $H$. Conversely, let $K$ be any clique of $H$. Since $K$ is a clique of $G$, $K$ lies in some maximal clique $C^* \in V(T)$, so the subtrees $\{T_v : v \in K\}$ pairwise intersect (all contain $C^*$). Since $K \subseteq V(H) = \bigcup_{C \in V(P)} C$, every $T_v$ ($v \in K$) also intersects the subtree $P$. By the Helly property for subtrees of a tree, $P \cap \bigcap_{v \in K} T_v \neq \emptyset$, so $K \subseteq C$ for some $C \in V(P)$. Thus the maximal cliques of $H$ are precisely $V(P)$, and for every $v \in V(H)$, the intersection $P_v = T_v \cap P$ is a nonempty connected subpath of $P$. Hence $P$ is a clique path of $H$. By `[FG65]`, $H$ is an interval graph; as an induced subgraph of $G$, $H$ is claw-free, so $H$ is proper interval `[Rob69]` and therefore closed `[CR14]`.

*Verification of (i).* (This also follows from `[Gru19, Lemma 3.7]` by observing that every fork clique induces a tent; we give the short direct proof.) Let $C_0 \in V(T)$ have $\deg_T(C_0) \ge 3$, and let $C_1, C_2, C_3$ be three distinct neighbors of $C_0$ in $T$, with minimal separators $S_i := C_0 \cap C_i$ ($i = 1, 2, 3$). For each $i \in \{1, 2, 3\}$, pick $v_i \in C_i \setminus C_0$. As in Lemma 1, $v_1, v_2, v_3$ lie in distinct components of $T - C_0$, so they are distinct and pairwise non-adjacent, and for every $x \in C_0$ and $i \in \{1, 2, 3\}$ we have
$$v_i x \in E(G) \iff x \in S_i.$$
(If $x \in S_i$, then $x, v_i \in C_i$; conversely, if $v_i x \in E(G)$, any maximal clique containing $\{v_i, x\}$ lies in the $C_i$-component of $T - C_0$, forcing $x \in C_0 \cap C_i = S_i$.)

Suppose for contradiction that $S_1 \cap S_2 \neq \emptyset$.
- **Case 1:** $S_1 \cap S_2 \cap S_3 \neq \emptyset$. Pick $u \in S_1 \cap S_2 \cap S_3$; then $u$ is adjacent to $v_1, v_2, v_3$, giving an induced claw $\{u; v_1, v_2, v_3\}$, a contradiction.
- **Case 2:** $S_1 \cap S_2 \cap S_3 = \emptyset$ and $C_0 \setminus (S_1 \cup S_2) \neq \emptyset$. Pick $u \in S_1 \cap S_2$ and $w \in C_0 \setminus (S_1 \cup S_2)$. Then $u$ is adjacent to $v_1, v_2, w$, while $v_1 v_2 \notin E(G)$ and $w \notin S_1 \cup S_2$ implies $v_1 w, v_2 w \notin E(G)$, giving an induced claw $\{u; v_1, v_2, w\}$, a contradiction.
- **Case 3:** $S_1 \cap S_2 \cap S_3 = \emptyset$ and $C_0 = S_1 \cup S_2$. By Lemma 1, $S_1 \setminus S_2 \neq \emptyset$ and $S_2 \setminus S_1 \neq \emptyset$. Since $G$ is connected, $S_3$ is a nonempty subset of $C_0 \setminus (S_1 \cap S_2) = (S_1 \setminus S_2) \sqcup (S_2 \setminus S_1)$.
  - *Subcase 3a:* $S_3$ meets both $S_1 \setminus S_2$ and $S_2 \setminus S_1$. Pick $a_1 \in S_3 \cap (S_1 \setminus S_2)$, $a_2 \in S_3 \cap (S_2 \setminus S_1)$, and $a_3 \in S_1 \cap S_2$. Then $\{a_1, a_2, a_3\} \subseteq C_0$ is a triangle, $\{v_1, v_2, v_3\}$ is an independent set, and by the adjacency equivalence above, $N(v_1) \cap \{a_1, a_2, a_3\} = \{a_1, a_3\}$, $N(v_2) \cap \{a_1, a_2, a_3\} = \{a_2, a_3\}$, and $N(v_3) \cap \{a_1, a_2, a_3\} = \{a_1, a_2\}$. Hence $G[\{a_1, a_2, a_3, v_1, v_2, v_3\}]$ is an induced tent, a contradiction.
  - *Subcase 3b:* $S_3$ is contained in one of $S_1 \setminus S_2$ or $S_2 \setminus S_1$; by symmetry assume $S_3 \subseteq S_1 \setminus S_2$. Pick $x \in S_3$ and $y \in S_2 \setminus S_1$. Then $x \in S_1 \cap S_3 \subseteq C_0$ is adjacent to $v_1, v_3, y$, while $v_1 v_3 \notin E(G)$ and $y \notin S_1 \cup S_3$ implies $v_1 y, v_3 y \notin E(G)$. Thus $\{x; v_1, v_3, y\}$ is an induced claw, a contradiction.

Therefore $S_1 \cap S_2 = \emptyset$, establishing (i).

**`(b) => (a)`.** Assume $G$ is connected and chordal and admits a clique tree $T$ satisfying (i) and (ii). (We do not assume claw-freeness or uniqueness of $T$; once (a) is proved, uniqueness follows from Lemma 2.) If $|V(T)| = 1$, then $G$ is a complete graph, which is claw-free and strongly chordal. Assume $|V(T)| \ge 2$. By `[Far83]` and `[LMMP26, Corollary 2.4]`, it suffices to prove that $G$ is claw-free and tent-free.

*Claw-freeness.* Fix any vertex $u \in V(G)$ and consider its clique subtree $T_u \subseteq T$. At any branching clique $C \in V(T_u)$ ($\deg_T(C) \ge 3$), condition (i) forbids $u$ from belonging to two distinct incident separators of $C$, so $\deg_{T_u}(C) \le 1$. Every leaf of $T$ also has degree $\le 1$ in $T_u$, and every degree-$2$ vertex of $T$ has degree $\le 2$ in $T_u$. Thus $T_u$ is a path in $T$ having no branching clique of $T$ as an internal vertex, so $T_u$ is contained in a single maximal branch-free path $P$ of $T$. If $\{u; x_1, x_2, x_3\}$ were an induced claw in $G$, then each edge $u x_i$ would lie in some maximal clique $K_i \in V(T_u) \subseteq V(P)$, placing $\{u, x_1, x_2, x_3\} \subseteq V(G[P])$ and yielding an induced claw in $G[P]$, contradicting that $G[P]$ is closed by (ii). Hence $G$ is claw-free.

*Tent-freeness.* Suppose for contradiction that $G$ contains an induced tent with central triangle $\{a_1, a_2, a_3\}$ and outer independent set $\{b_1, b_2, b_3\}$, where $b_i$ is adjacent to $\{a_1, a_2, a_3\} \setminus \{a_i\}$ and non-adjacent to $a_i$. Choose a maximal clique $C^* \in V(T)$ containing $\{a_1, a_2, a_3\}$, and for each $i \in \{1, 2, 3\}$ choose a maximal clique $K_i \in V(T)$ containing $\{b_i\} \cup (\{a_1, a_2, a_3\} \setminus \{a_i\})$. The four maximal cliques $C^*, K_1, K_2, K_3$ are pairwise distinct: $K_i \neq C^*$ because $a_i \in C^*$, $b_i \in K_i$, and $a_i b_i \notin E(G)$, while $K_i \neq K_j$ for $i \neq j$ because $b_i \in K_i$, $b_j \in K_j$, and $b_i b_j \notin E(G)$. Let $H_0 \subseteq T$ be the minimal subtree of $T$ spanning $\{C^*, K_1, K_2, K_3\}$ (so $|V(H_0)| \ge 4$ and $E(H_0) \neq \emptyset$).

Consider any edge $e = \{X, Y\} \in E(H_0)$. Deleting $e$ separates $\{C^*, K_1, K_2, K_3\}$ into two nonempty sets $L$ and $R$:
- If one side is a singleton $\{K_i\}$ and the other contains $C^*$, then $K_i \cap C^* \supseteq \{a_1, a_2, a_3\} \setminus \{a_i\}$, so $|(X \cap Y) \cap \{a_1, a_2, a_3\}| \ge 2$ by path containment.
- If one side is $\{C^*\}$ and the other is $\{K_1, K_2, K_3\}$, then every $a_j$ lies in $C^*$ and in two of $K_1, K_2, K_3$, so $\{a_1, a_2, a_3\} \subseteq X \cap Y$.
- If $|L| = |R| = 2$, say $L = \{C^*, K_i\}$ and $R = \{K_j, K_\ell\}$ with $\{i, j, \ell\} = \{1, 2, 3\}$, then $C^*$ contains $\{a_1, a_2, a_3\}$ and $K_j \cup K_\ell$ also contains $\{a_1, a_2, a_3\}$, so $\{a_1, a_2, a_3\} \subseteq X \cap Y$.

Thus, for *every* edge $\{X, Y\} \in E(H_0)$, the separator $X \cap Y$ contains at least $2$ vertices of the $3$-element set $\{a_1, a_2, a_3\}$. Consequently, if a branching clique $C \in V(H_0)$ ($\deg_T(C) \ge 3$) had two distinct incident edges $\{C, D_1\}, \{C, D_2\} \in E(H_0)$, then by the pigeonhole principle ($2 + 2 > 3$) we would have $(C \cap D_1) \cap (C \cap D_2) \neq \emptyset$, contradicting condition (i). Therefore $\deg_{H_0}(C) \le 1$ for every branching clique $C$ of $T$, so $H_0$ is a path in $T$ with no branching clique of $T$ as an internal vertex, hence $H_0 \subseteq P$ for a single maximal branch-free path $P$ of $T$. Because $C^*, K_1, K_2, K_3 \in V(H_0) \subseteq V(P)$, all six vertices $\{a_1, a_2, a_3, b_1, b_2, b_3\}$ lie in $V(G[P])$, contradicting condition (ii) that $G[P]$ is closed (hence tent-free).

Thus $G$ is claw-free and strongly chordal. $\square$

---

## 4. Sharp Twin Connectivity-Clique Thresholds ($k/3$ vs. $2k/3$)

Counting separator incidences at a branching clique $C_0$ (using `[Gru19, Lemma 3.1, Lemma 3.7]` and Theorem 1(i)) yields a sharp quantitative dichotomy between claw-free chordal graphs (where triple intersections $S_1 \cap S_2 \cap S_3$ vanish) and claw-free strongly chordal graphs (where pairwise intersections $S_i \cap S_j$ vanish). We construct two explicit families proving that both thresholds are sharp for every $k \ge 3$.

### Construction of the Two Sharp Extremal Families

1. **Padded Generalized Thick Nets $TN_{r, k}$ ($r \ge 1$, $k \ge 3r$).** Take a central clique $C_0$ of size $k$, choose three pairwise disjoint $r$-element subsets $A_1, A_2, A_3 \subseteq C_0$ (leaving $k - 3r$ padding vertices in $C_0 \setminus (A_1 \cup A_2 \cup A_3)$), and add three new vertices $p_1, p_2, p_3$ with neighborhoods $N(p_i) = A_i$ ($i = 1, 2, 3$). Then $|V(TN_{r,k})| = k + 3$, the four maximal cliques are $C_0$ (size $k$) and $C_i := A_i \cup \{p_i\}$ (size $r + 1$), and the unique clique tree is the star $K_{1,3}$ centered at $C_0$ with pairwise disjoint $r$-clique separators $A_1, A_2, A_3$. Hence $\omega(TN_{r,k}) = k$, $\kappa(TN_{r,k}) = r$, $TN_{r,k}$ is claw-free and strongly chordal by Theorem 1, and picking one vertex $a_i \in A_i$ for each $i$ gives an induced net $\{a_1, a_2, a_3, p_1, p_2, p_3\}$, so $TN_{r,k}$ is not closed. Note that $TN_{1,3}$ is the ordinary net and $TN_{2,6}$ is isomorphic to the thick net $TN$ of `[LMMP26, Example 5.2]` (with $C_0 = \{2, 3, 4, 5, 6, 7\}$, $A_1 = \{2, 3\}$, $A_2 = \{4, 5\}$, $A_3 = \{6, 7\}$, $p_1 = 1$, $p_2 = 9$, $p_3 = 8$).
2. **Clique Blow-Ups of the Tent $S_3(t_1, t_2, t_3)$ ($t_1, t_2, t_3 \ge 1$).** Set $k := t_1 + t_2 + t_3$. Partition a central $k$-clique $C_0 = A_1 \sqcup A_2 \sqcup A_3$ with $|A_i| = t_i$, and add three pairwise disjoint cliques $B_1, B_2, B_3$ with $|B_i| = t_i$ such that each $B_i$ is completely adjacent to $C_0 \setminus A_i$ and non-adjacent to $A_i$ and $B_j$ ($j \neq i$). Then $|V(S_3(t_1, t_2, t_3))| = 2k$, and the four maximal cliques are $C_0$ and $W_i := B_i \cup (C_0 \setminus A_i)$ ($i = 1, 2, 3$), each of size $k$, forming a star clique tree $K_{1,3}$ centered at $C_0$ with minimal separators $S_i = C_0 \setminus A_i$ of size $k - t_i$.
   - *Chordality:* $S_3(t_1, t_2, t_3)$ has the explicit clique tree $K_{1,3}$, hence is chordal (`[BP93]`).
   - *Claw-freeness:* Every $b \in B_i$ is simplicial ($N[b] = W_i$ is a clique), so no claw can be centered at $b$. Every $a \in A_i$ has closed neighborhood $N[a] = W_j \cup W_\ell$ (where $\{i, j, \ell\} = \{1, 2, 3\}$), a union of *two* cliques, so $\alpha(G[N(a)]) \le 2$ and no claw can be centered at $a$.
   - *Non-strong-chordality:* Picking one vertex $a_i \in A_i$ and one vertex $b_i \in B_i$ for each $i = 1, 2, 3$ yields an induced tent $\{a_1, a_2, a_3, b_1, b_2, b_3\}$.
   - *Exact clique number and connectivity:* $\omega(S_3(t_1, t_2, t_3)) = k$, and because the minimal vertex separators of a chordal graph are precisely the clique-tree edge intersections `[BP93]`,
     $$\kappa(S_3(t_1, t_2, t_3)) = \min_{i \in \{1, 2, 3\}} |C_0 \cap W_i| = k - \max(t_1, t_2, t_3).$$
   For the *balanced* choice $t_1 = \lfloor k/3 \rfloor$, $t_2 = \lfloor (k+1)/3 \rfloor$, $t_3 = \lfloor (k+2)/3 \rfloor$ ($k \ge 3$), we have $\max(t_1, t_2, t_3) = \lceil k/3 \rceil$, so $\kappa = k - \lceil k/3 \rceil = \lfloor 2k/3 \rfloor$.

### Theorem 2 (Sharp Twin Connectivity-Clique Thresholds)

Let $r \ge 1$ and $k \ge 2$, and let $G$ be an $r$-connected, claw-free, chordal graph with $\omega(G) \le k$ (under either the standard connectivity convention or the no-small-cutset convention).
1. **($2k/3$ threshold for claw-free chordal graphs).** If $r > 2k/3$ (equivalently, $r \ge \lfloor 2k/3 \rfloor + 1$), then $G$ is closed (and hence automatically strongly chordal). This threshold is sharp for every $k \ge 3$: the balanced tent blow-up $S_3(\lfloor k/3 \rfloor, \lfloor (k+1)/3 \rfloor, \lfloor (k+2)/3 \rfloor)$ is $\lfloor 2k/3 \rfloor$-connected, claw-free, and chordal with $\omega = k$, yet is not strongly chordal (and not closed).
2. **($k/3$ threshold for claw-free strongly chordal graphs).** If $G$ is strongly chordal and $r > k/3$ (equivalently, $r \ge \lfloor k/3 \rfloor + 1$), then $G$ is closed. This threshold is sharp for every $k \ge 3$: the padded generalized thick net $TN_{\lfloor k/3 \rfloor, k}$ is $\lfloor k/3 \rfloor$-connected, claw-free, and strongly chordal with $\omega = k$, yet is not closed.

**Proof.** If $G$ is a complete graph (covering all $K_m$ with $m \le r$ under the no-small-cutset convention), then $G$ is closed. Assume therefore that $G$ is not complete, so $|V(G)| > r$ and every minimal vertex separator of $G$ has size at least $r$. Let $T$ be the unique clique tree of $G$ (Lemma 2 / `[Gru19, Corollary 3.6]`). Since $G$ is claw-free, $G$ is closed if and only if $T$ is a path (`[FG65]`, `[Rob69]`, `[CR14]`), i.e., $T$ has no branching clique.

Suppose for contradiction that $T$ has a branching clique $C_0$ with three distinct neighbors $C_1, C_2, C_3 \in N_T(C_0)$, and let $S_i := C_0 \cap C_i$ ($i = 1, 2, 3$). Since each $S_i$ is a minimal vertex separator of $G$, we have $|S_i| \ge r$ for $i = 1, 2, 3$, while $|C_0| \le \omega(G) \le k$.

1. In any claw-free chordal graph, $S_1 \cap S_2 \cap S_3 = \emptyset$ (by `[Gru19, Lemma 3.1]`, or Case 1 of Theorem 1: any $u \in S_1 \cap S_2 \cap S_3$ together with $v_i \in C_i \setminus C_0$ forms an induced claw $\{u; v_1, v_2, v_3\}$). Hence every vertex of $C_0$ belongs to at most two of $S_1, S_2, S_3$, so
   $$3r \le |S_1| + |S_2| + |S_3| \le 2|C_0| \le 2k,$$
   contradicting $r > 2k/3$. Thus $T$ has no branching clique, so $T$ is a path and $G$ is closed.
2. If $G$ is strongly chordal, then by Theorem 1(i) (equivalently, `[Gru19, Lemma 3.7]` after forbidding fork-clique tents) the three separators $S_1, S_2, S_3$ are pairwise disjoint subsets of $C_0$, so
   $$3r \le |S_1| + |S_2| + |S_3| \le |C_0| \le k,$$
   contradicting $r > k/3$. Thus $T$ is a path and $G$ is closed.

Sharpness for every $k \ge 3$ follows directly from the constructions of $S_3(\lfloor k/3 \rfloor, \lfloor (k+1)/3 \rfloor, \lfloor (k+2)/3 \rfloor)$ and $TN_{\lfloor k/3 \rfloor, k}$ above. $\square$

---

## 5. Complete Classification of the Maximal $r$-Connected Closed-Subgraph Question

We now resolve the second open question of `[LMMP26, Section 5]` completely across **every** pair $(k, r) \in \mathbb{Z}_{\ge 2} \times \mathbb{Z}_{\ge 1}$, both with and without claw-freeness on the right-hand side. For fixed $k \ge 2$ and $r \ge 1$, consider the following three properties of a connected graph $G$ with $\omega(G) \le k$:
- **(A)** $G$ is strongly chordal and claw-free (equivalently, $J_G$ is Koszul).
- **(B$_{k,r}^{\mathrm{cf}}$)** $G$ is claw-free, chordal, and every maximal $r$-connected subgraph of $G$ is closed.
- **(B$_{k,r}$)** $G$ is chordal and every maximal $r$-connected subgraph of $G$ is closed.

### Theorem 3 (Complete $(k, r)$ Classification, Optimal $\omega \le 5$ Block Extension, and $r = k - 1$ Verdict)

The following hold under either the standard vertex-connectivity convention or the no-small-cutset convention:

1. **Optimal extension of `[LMMP26, Corollary 5.1]` to $\omega(G) \le 5$.** Let $G$ be a connected graph with $\omega(G) \le 5$. Then $G$ is claw-free and strongly chordal (equivalently, $J_G$ is Koszul) if and only if $G$ is claw-free and every block (maximal $2$-connected subgraph) of $G$ is closed (chordality is automatic since cycles are $2$-connected). This threshold is sharp at $\omega(G) = 6$, witnessed by the thick net $TN \cong TN_{2,6}$ of `[LMMP26, Example 5.2]`.
2. **Complete $(k, r)$ classification for all $k \ge 2$ and $r \ge 1$ (and universal no-go for $k \ge 6$).** On the class of connected graphs with $\omega(G) \le k$:
   - **(Forward direction):** **(A) $\implies$ (B$_{k,r}^{\mathrm{cf}}$)** (and hence **(A) $\implies$ (B$_{k,r}$)**) holds **if and only if** $r > k/3$ (equivalently, $k \le 3r - 1$); for every pair with $k \ge 3r$, it fails on $TN_{r, k}$ (which has $\omega = k$, $\kappa = r$, and is its own unique maximal $r$-connected subgraph, yet is not closed).
   - **(Converse with claw-freeness):** **(B$_{k,r}^{\mathrm{cf}}$) $\implies$ (A)** holds **if and only if** $k = 2$ or $r \le 2$; for every pair with $k \ge 3$ and $r \ge 3$, it fails on $S_3 = S_3(1, 1, 1)$ (when $k = 3$) and on $S_3(1, 1, k - 2)$ (when $k \ge 4$, whose maximal $r$-connected subgraphs are $P_{k+2}^{k-1}$ and $K_k$ for $3 \le r \le k - 1$, and either empty or its four maximal $k$-cliques for $r \ge k$).
   - **(Full equivalence with claw-freeness):** **(A) $\iff$ (B$_{k,r}^{\mathrm{cf}}$)** holds **if and only if**
     $$(k = 2 \text{ and } r \ge 1) \quad \text{or} \quad (k \in \{3, 4, 5\} \text{ and } r = 2).$$
     In particular, for every $k \ge 6$ and every $r \ge 1$, **(A)** and **(B$_{k,r}^{\mathrm{cf}}$)** are **never** equivalent (even restricted to $\omega(G) = k$).
   - **(Full equivalence without claw-freeness):** **(B$_{k,r}$) $\implies$ (A)** additionally fails for every $k \ge 2$ and $r \ge 2$ on the claw $K_{1,3}$ (whose maximal $r$-connected subgraphs are empty under the standard convention and its three $K_2$ edges under the no-small-cutset convention, all closed). Hence **(A) $\iff$ (B$_{k,r}$)** holds **if and only if** $(k, r) = (2, 1)$.
3. **Complete verdict on the $r = k - 1$ question of `[LMMP26, Section 5]` for every $k \ge 2$.** Specializing part (2) to $r = k - 1$ (on general graphs with $\omega(G) \le k$, reducing to connected components):
   - **$k = 2$:** **(A) $\iff$ (B$_{2,1}$)** holds (both sides characterize disjoint unions of paths; every nontrivial connected component is a maximal $1$-connected subgraph, and isolated vertices $K_1$ are trivially closed).
   - **$k = 3$:** **(A) $\implies$ (B$_{3,2}$)** holds, whereas **(B$_{3,2}$) $\implies$ (A)** fails verbatim without claw-freeness (witnessed by $K_{1,3}$); adjoining claw-freeness restores **(A) $\iff$ (B$_{3,2}^{\mathrm{cf}}$)** (`[LMMP26, Corollary 5.1]`, extended to $k \le 5$ in part (1)).
   - **$k \ge 4$:** **(A) $\implies$ (B$_{k,k-1}^{\mathrm{cf}}$)** holds (indeed, every $(k - 1)$-connected induced subgraph of a claw-free *chordal* graph with $\omega(G) \le k$ is closed, since $k - 1 > 2k/3$), whereas **(B$_{k,k-1}^{\mathrm{cf}}$) $\implies$ (A)** fails for every $k \ge 4$, even under claw-freeness, $\omega(G) = k$, and $\lfloor 2k/3 \rfloor$-connectivity (witnessed by the balanced blow-up $S_3(\lfloor k/3 \rfloor, \lfloor (k+1)/3 \rfloor, \lfloor (k+2)/3 \rfloor)$).

**Proof.**

*Proof of (1).* If $G$ is claw-free and every block of $G$ is closed, then $G$ is chordal and tent-free (since every cycle $C_\ell$ with $\ell \ge 4$ and every tent $S_3$ is $2$-connected and therefore lies inside a single block of $G$), so $G$ is claw-free and strongly chordal (this direction requires no bound on $\omega(G)$, as noted in `[LMMP26, Section 5]`). Conversely, suppose $G$ is claw-free and strongly chordal with $\omega(G) \le 5$, and let $B$ be any block of $G$. Since $B$ is an induced subgraph of $G$ (maximal $2$-connected subgraphs are always induced), $B$ is $2$-connected (or $K_1, K_2$), claw-free, and strongly chordal with $\omega(B) \le 5$. Since $2 > 5/3$, Theorem 2(2) implies that $B$ is closed. Sharpness at $\omega = 6$ is witnessed by $TN \cong TN_{2,6}$, which is $2$-connected (hence a single block), claw-free, and strongly chordal, yet not closed.

*Proof of (2).* Fix integers $k \ge 2$ and $r \ge 1$.
- *Forward direction:* If $r > k/3$ and $G$ satisfies (A) with $\omega(G) \le k$, then every maximal $r$-connected subgraph $H$ of $G$ is induced in $G$, hence $r$-connected, claw-free, and strongly chordal with $\omega(H) \le k$, so $H$ is closed by Theorem 2(2); thus (A) $\implies$ (B$_{k,r}^{\mathrm{cf}}$). Conversely, if $r \le k/3$ (i.e., $k \ge 3r$), then $TN_{r, k}$ satisfies (A) with $\omega(TN_{r,k}) = k$ and $\kappa(TN_{r,k}) = r$ (and $|V(TN_{r,k})| = k + 3 > r$), so $TN_{r,k}$ is its own unique maximal $r$-connected subgraph under both connectivity conventions, yet $TN_{r,k}$ is not closed; thus (A) $\implies$ (B$_{k,r}^{\mathrm{cf}}$) fails.
- *Converse with claw-freeness:*
  - If $k = 2$, any claw-free chordal graph $G$ with $\omega(G) \le 2$ is triangle-free and hence tent-free, so $G$ is already strongly chordal.
  - If $r = 1$, a connected graph $G$ with $|V(G)| \ge 2$ is its own unique maximal $1$-connected subgraph (and $K_1$ is closed), so (B$_{k,1}^{\mathrm{cf}}$) says $G$ is closed, which implies strongly chordal.
  - If $r = 2$, every tent $S_3$ is $2$-connected and hence lies inside a single block of $G$; if all blocks are closed, $G$ is tent-free and therefore strongly chordal.
  - Suppose $k = 3$ and $r \ge 3$. Consider $G = S_3 = S_3(1, 1, 1)$, which is connected, claw-free, chordal, not strongly chordal, and has $\omega(S_3) = 3$ and $\kappa(S_3) = 2 < 3 \le r$. Every non-complete induced subgraph of $S_3$ has a vertex cut of size $\le 2 < r$, and every clique has size $\le 3 \le r$. Thus $S_3$ has no $r$-connected subgraph under the standard convention, and its four $K_3$ maximal cliques are its maximal $r$-connected subgraphs under the no-small-cutset convention — all closed. Hence (B$_{3,r}^{\mathrm{cf}}$) $\implies$ (A) fails.
  - Suppose $k \ge 4$ and $r \ge 3$. Consider $G = S_3(1, 1, k - 2)$ ($t_1 = t_2 = 1$, $t_3 = k - 2$), which is connected, chordal, claw-free, not strongly chordal, and has $\omega(G) = k$ and maximal cliques $C_0 = A_1 \cup A_2 \cup A_3$, $W_1 = B_1 \cup A_2 \cup A_3$, $W_2 = B_2 \cup A_1 \cup A_3$, and $W_3 = B_3 \cup A_1 \cup A_2$.
    - For $3 \le r \le k - 1$: the separator $S_3 = C_0 \cap W_3 = A_1 \cup A_2$ has size $|S_3| = 2 < r$ and separates $B_3$ from $V(G) \setminus W_3$. Hence no $r$-connected subgraph of $G$ can contain vertices from both $B_3$ and $V(G) \setminus W_3$, so every $r$-connected subgraph of $G$ lies inside either $W_3 \cong K_k$ or $H_{12} := G[W_1 \cup C_0 \cup W_2]$. Ordering $V(H_{12})$ as $v_1 \in B_1$, $v_2 \in A_2$, $v_3, \dots, v_k \in A_3$, $v_{k+1} \in A_1$, $v_{k+2} \in B_2$, the maximal cliques of $H_{12}$ are $W_1 = \{v_1, \dots, v_k\}$, $C_0 = \{v_2, \dots, v_{k+1}\}$, and $W_2 = \{v_3, \dots, v_{k+2}\}$, so $H_{12} \cong P_{k+2}^{k-1}$. Since $\kappa(P_{k+2}^{k-1}) = k - 1 \ge r$ and $\kappa(K_k) = k - 1 \ge r$ (with $|V(K_k)| = k > r$), and neither $W_3$ nor $H_{12}$ contains the other, the maximal $r$-connected subgraphs of $G$ (under both connectivity conventions) are precisely $H_{12} \cong P_{k+2}^{k-1}$ and $W_3 \cong K_k$, both of which are closed.
    - For $r \ge k$: every minimal separator of $G$ has size $\le k - 1 < r$, and $\omega(G) = k$. Hence $G$ has no $r$-connected subgraph under the standard convention, while under the no-small-cutset convention its maximal $r$-connected subgraphs are its four maximal cliques $C_0, W_1, W_2, W_3 \cong K_k$, all closed.
    Thus (B$_{k,r}^{\mathrm{cf}}$) $\implies$ (A) fails for every $k \ge 4$ and $r \ge 3$.
- *Full equivalences:* Intersecting $r > k/3$ with ($k = 2$ or $r \le 2$) gives precisely ($k = 2, r \ge 1$) and ($k \in \{3, 4, 5\}, r = 2$); for every $k \ge 6$ and $r \ge 1$, either $r \in \{1, 2\}$ (so $k \ge 3r$, failing forward on $TN_{r,k}$) or $r \ge 3$ (failing backward on $S_3(1, 1, k - 2)$). Without claw-freeness, for any $k \ge 2$ and $r \ge 2$, the claw $K_{1,3}$ is chordal with $\omega(K_{1,3}) = 2 \le k$ and has maximal $r$-connected subgraphs empty (standard convention) or its three $K_2$ edges (no-small-cutset convention), all closed, yet is not claw-free. Thus (A) $\iff$ (B$_{k,r}$) holds if and only if $(k, r) = (2, 1)$.

*Proof of (3).* Everything except the high-connectivity witness for $k \ge 4$ follows immediately from part (2) applied to each connected component (at $k = 2$, isolated $K_1$ components are closed and claw-free, and every nontrivial component is $1$-connected). For $k \ge 4$, $k - 1 > 2k/3$, so Theorem 2(1) gives that every $(k - 1)$-connected induced subgraph of a claw-free chordal graph with $\omega(G) \le k$ is closed. Conversely, the balanced blow-up $G = S_3(t_1, t_2, t_3)$ with $t_i = \lfloor (k + i - 1)/3 \rfloor$ ($k \ge 4$) is $\lfloor 2k/3 \rfloor$-connected, claw-free, and chordal with $\omega(G) = k$, and not strongly chordal. For $k = 4$, $(t_1, t_2, t_3) = (1, 1, 2)$, whose maximal $3$-connected subgraphs are $P_6^3$ and $K_4$ as shown above. For $k = 5$, $(t_1, t_2, t_3) = (1, 2, 2)$, so $|S_1| = 4$ and $|S_2| = |S_3| = 3 < 4$; separating along $S_2$ and $S_3$ leaves maximal $4$-connected subgraphs $G[C_0 \cup W_1] \cong P_6^4$, $W_2 \cong K_5$, and $W_3 \cong K_5$, all closed. For $k \ge 6$, $t_i \ge 2$ for all $i \in \{1, 2, 3\}$, so every minimal separator of $G$ has size $k - t_i \le k - 2 < k - 1$; hence the maximal $(k - 1)$-connected subgraphs of $G$ are precisely its four maximal cliques $C_0, W_1, W_2, W_3 \cong K_k$, all closed (under both conventions, since $|K_k| = k > k - 1$). $\square$

---

## 6. Rigid Path-Power Classification of $(k - 1)$-Connected Claw-Free Chordal Graphs

Theorem 2 shows that for $k \ge 4$, every $(k - 1)$-connected claw-free chordal graph $H$ with $\omega(H) \le k$ is closed, and for every $k \ge 2$, every $(k - 1)$-connected claw-free strongly chordal graph $H$ with $\omega(H) \le k$ is closed. In fact, the simultaneous extremal constraints $\omega(H) \le k$ and $\kappa(H) \ge k - 1$ force complete rigidity: $H$ must be a path power $P_n^{k-1}$ (a straight linear $(k - 1)$-tree).

### Theorem 4 (Rigid Path-Power Classification)

1. For every integer $k \ge 2$, a graph $H$ with $\omega(H) \le k$ and $|V(H)| \ge k$ is $(k - 1)$-connected, claw-free, and strongly chordal (equivalently, $(k - 1)$-connected and closed) if and only if $H \cong K_k$ or $H \cong P_n^{k-1}$ for some $n \ge k + 1$ (equivalently, $H \cong P_n^{k-1}$ for some $n \ge k$).
2. For every $k \in \{2\} \cup \{4, 5, \dots\}$, strong chordality is automatic from chordality: a graph $H$ with $\omega(H) \le k$ and $|V(H)| \ge k$ is $(k - 1)$-connected, claw-free, and chordal if and only if $H \cong K_k$ or $H \cong P_n^{k-1}$ for some $n \ge k + 1$.
3. At $k = 3$, part (2) fails precisely because $k - 1 = 2 = \lfloor 2k/3 \rfloor$: the tent $S_3$ is $2$-connected, claw-free, and chordal with $\omega(S_3) = 3$, yet not closed (and not isomorphic to any $P_n^2$).

*(Under the no-small-cutset convention where complete graphs of order $< k$ also count as $(k - 1)$-connected, the classified family is $\{K_m : 1 \le m \le k\} \cup \{P_n^{k-1} : n \ge k + 1\} = \{P_n^{k-1} : n \ge 1\}$.)*

**Proof.** The backward direction is immediate: for $n \ge k$, $P_n^{k-1}$ has $\omega(P_n^{k-1}) = k$, $\kappa(P_n^{k-1}) = k - 1$ (since $P_k^{k-1} \cong K_k$, and for $n \ge k + 1$ the minimal vertex separators of its clique path $C_1 - \dots - C_{n-k+1}$ with $C_i = \{i, \dots, i + k - 1\}$ all have size $k - 1$), and $P_n^{k-1}$ is closed (hence claw-free and strongly chordal).

For the forward direction, we first verify that $H$ is closed in both part (1) and part (2):
- For $k = 2$, a connected claw-free chordal graph $H$ with $\omega(H) \le 2$ is a tree with maximum degree at most $2$, hence a path $P_n = P_n^1$ ($n \ge 2$), which is closed.
- For $k = 3$ (part (1)), $k - 1 = 2 > 3/3 = 1$, so by Theorem 2(2) every $2$-connected claw-free strongly chordal graph $H$ with $\omega(H) \le 3$ is closed.
- For $k \ge 4$, $k - 1 > 2k/3$ (since $3k - 3 > 2k$), so by Theorem 2(1) every $(k - 1)$-connected claw-free chordal graph $H$ with $\omega(H) \le k$ is closed.

Thus, in all cases of parts (1) and (2), $H$ is closed (and claw-free), so its unique clique tree is a clique path $C_1 - C_2 - \dots - C_m$.

If $m = 1$, then $H$ is complete with $k \le |V(H)| \le \omega(H) \le k$, so $H \cong K_k = P_k^{k-1}$. Assume $m \ge 2$. For each $1 \le i \le m - 1$, $S_i := C_i \cap C_{i+1}$ is a minimal vertex separator of $H$. Because $H$ is $(k - 1)$-connected, $|S_i| \ge k - 1$; because $C_i$ and $C_{i+1}$ are distinct maximal cliques of size $\le k$, $|S_i| \le \min(|C_i|, |C_{i+1}|) - 1 \le k - 1$. Therefore $|S_i| = k - 1$ for every $1 \le i \le m - 1$ and $|C_i| = k$ for every $1 \le i \le m$.

Consequently, for each $1 \le i \le m - 1$, there is a unique departing vertex $d_i$ with $C_i \setminus C_{i+1} = \{d_i\}$ and a unique arriving vertex $b_{i+1}$ with $C_{i+1} \setminus C_i = \{b_{i+1}\}$. For every $x \in V(H)$, its clique subtree is a contiguous interval $[L(x), R(x)] \subseteq \{1, \dots, m\}$. In particular:
- $|V(H)| = |C_1| + \sum_{i=2}^m |C_i \setminus C_{i-1}| = k + m - 1$;
- $L(x) = 1 \iff x \in C_1$, and for $2 \le i \le m$, $L(x) = i \iff x = b_i$;
- $R(x) = m \iff x \in C_m$, and for $1 \le i \le m - 1$, $R(x) = i \iff x = d_i$.

**Claim (No Strictly Nested Intervals).** There do not exist $u, x \in V(H)$ with $L(u) < L(x)$ and $R(x) < R(u)$.

*Proof of Claim.* Suppose $L(u) < L(x)$ and $R(x) < R(u)$, and set $p := L(x) - 1 \ge L(u) \ge 1$ and $q := R(x) + 1 \le R(u) \le m$. Then $u$ lies in $C_p$, $C_{L(x)}$, and $C_q$, so $u$ is adjacent to $d_p \in C_p$, $x \in C_{L(x)}$, and $b_q \in C_q$ (and $u \notin \{d_p, x, b_q\}$ because $R(d_p) = p < R(u)$, $R(x) < R(u)$, and $L(b_q) = q > L(u)$). On the other hand,
$$R(d_p) = p = L(x) - 1 < L(x) \le R(x) < R(x) + 1 = q = L(b_q),$$
so the three intervals $[L(d_p), R(d_p)]$, $[L(x), R(x)]$, and $[L(b_q), R(b_q)]$ are pairwise disjoint; hence $\{d_p, x, b_q\}$ is an independent set in $H$. Thus $\{u; d_p, x, b_q\}$ is an induced claw in $H$, a contradiction. $\square$

Now order $V(H)$ as $v_1, v_2, \dots, v_{m+k-1}$ by listing the $k$ vertices of $C_1$ as $v_1, \dots, v_k$ in non-decreasing order of $R(\cdot)$, and setting $v_{k + i - 1} := b_i$ for $2 \le i \le m$. We claim that for every $1 \le j \le m - 1$, the set $S_{\le j} := \{x \in V(H) : R(x) \le j\} = \{d_1, \dots, d_j\}$ (which has size $j$) equals $\{v_1, \dots, v_j\}$. Indeed, if not, then there exist indices $a \le j < b$ with $R(v_b) \le j < R(v_a)$:
- if $b \le k$, then $v_a, v_b \in C_1$, contradicting that $v_1, \dots, v_k$ are sorted in non-decreasing order of $R(\cdot)$;
- if $b > k$, then $L(v_b) = b - k + 1 \ge 2$, while $L(v_a) = 1$ (if $a \le k$) or $L(v_a) = a - k + 1$ (if $a > k$); in either case $L(v_a) < L(v_b)$ and $R(v_b) < R(v_a)$, contradicting the Claim.

Thus $S_{\le j} = \{v_1, \dots, v_j\}$ for every $1 \le j \le m - 1$, and taking differences $S_{\le j} \setminus S_{\le j-1}$ gives $d_j = v_j$ for all $1 \le j \le m - 1$. By induction on $i \in \{1, \dots, m\}$, we obtain $C_1 = \{v_1, \dots, v_k\}$ and
$$C_{i+1} = (C_i \setminus \{d_i\}) \cup \{b_{i+1}\} = (\{v_i, \dots, v_{i+k-1}\} \setminus \{v_i\}) \cup \{v_{i+k}\} = \{v_{i+1}, \dots, v_{i+k}\}.$$
Finally, two distinct vertices $v_s, v_t$ ($1 \le s < t \le m + k - 1$) are adjacent in $H$ if and only if they belong to some $C_i$, i.e., there exists $i \in \{1, \dots, m\}$ with $i \le s < t \le i + k - 1$, which holds if and only if $t - s \le k - 1$ (take $i = \min(s, m)$). Hence $H \cong P_{m+k-1}^{k-1}$.

Part (3) follows immediately from the tent $S_3 = S_3(1, 1, 1)$. $\square$

---

## 7. Independent Computational Verification

The standalone exact integer Python verifier `src/verify_cfsc_structure.py` is invoked through `./verify.sh`, which runs in three strict stages: (1) exact 6-file working-tree inventory, symlink rejection (including inside `.git`), strict `.git` metadata/cleanliness/`git fsck` validation when run in a git clone, manifest check, and `sha256sum -c --strict CHECKSUMS.sha256` verification *before* executing any Python verifier code; (2) a hardened AST gate permitting only `import itertools` (restricted to `combinations` and `combinations_with_replacement`) and banning `assert`, `/`, `**`, `@`, float/complex literals, dunder names/attributes (other than `__name__`), and reflection/floating-point builtins; and (3) dual execution under `python3 -I -B` and `python3 -I -B -O` requiring empty `stderr` and byte-identical `stdout`.

`src/verify_cfsc_structure.py` independently checks six exact integer suites:

1. **Exhaustive $1 \le n \le 6$ Verification (Check 1):** Enumerates all $27{,}476$ connected labeled graphs on $1 \le n \le 6$ vertices ($13{,}884$ connected chordal, $6{,}564$ connected claw-free chordal, $6{,}444$ connected claw-free strongly chordal; $11{,}270$ connected claw-free with $\omega \le 5$). Directly verifies Lemmas 1–2 on all $6{,}564$ connected claw-free chordal graphs (enumerating all clique trees), Theorem 1's exact equivalence across all $13{,}884$ connected chordal graphs (without assuming clique-tree uniqueness), and Theorem 3(1)'s $\omega \le 5$ block equivalence across all $11{,}270$ connected claw-free graphs with $\omega \le 5$ (without pre-assuming chordality).
2. **Thick Net $TN$ of `[LMMP26, Example 5.2]` and Minimality (Check 2):** Constructs $TN$ directly from its $21$ edges, verifies $\omega(TN) = 6$, $\kappa(TN) = 2$, maximal cliques $\{1,2,3\}, \{2,3,4,5,6,7\}, \{4,5,9\}, \{6,7,8\}$, induced net $\{1,2,4,7,8,9\}$, strong chordality, claw-freeness, isomorphism to $TN_{2,6}$, maximal $3$-connected subgraphs under both connectivity conventions, and that $e_1 = \{5, 9\}$ in $TN$ and $e_2 = \{4, 9\}$ in $TN \setminus \{e_1\}$ are successively claw-avoiding simplicial edges (per `[LMMP26, Definition 2.5]`) leaving a closed graph. Exhaustively tests all $2^{12} = 4{,}096$ subgraphs of $TN$ preserving its three pendant triangles (confirming only $TN$ itself survives) and all unordered triples of subsets of $\{0, \dots, k - 1\}$ of size $2 \le |S_i| \le k - 1$ for $k \in \{4, 5, 6\}$ (fixing the central $K_k$ labels and treating the three pendant leaves as interchangeable; confirming $0$ valid claw-free strongly chordal configurations for $k \in \{4, 5\}$ and $15 = \binom{6}{2}\binom{4}{2}/3!$ disjoint-pair partitions for $k = 6$, all isomorphic to $TN_{2,6}$).
3. **Theorem 2 Extremal Families (Check 3):** Verifies $TN_{\lfloor k/3 \rfloor, k}$ ($3 \le k \le 10$) and balanced $S_3(\lfloor k/3 \rfloor, \lfloor (k+1)/3 \rfloor, \lfloor (k+2)/3 \rfloor)$ ($3 \le k \le 9$) for exact $\omega$, exact $\kappa$ (via exact integer vertex-splitting max-flow, cross-checked against brute-force cutsets on small $k$), chordality, claw-freeness, strong chordality, induced net/tent presence, and Theorem 1(b) status.
4. **Theorem 3 Complete $(k, r)$ Classification and $r = k - 1$ Witnesses (Check 4):** Uses exact recursive min-cut decomposition under both connectivity conventions to verify: (a) $K_{1,3}$ at $r \in \{2, 3\}$ (requiring empty result under the standard convention and exactly the three $K_2$ edges under the no-small-cutset convention); (b) $S_3$ at $k = 3, r \in \{3, 4\}$ (requiring empty result under standard and its four $K_3$ maximal cliques under no-small-cutset); (c) $11$ forward-failure thick-net witnesses $TN_{r, k}$ ($r = 1$ for $3 \le k \le 8$, $r = 2$ for $6 \le k \le 8$, and $r = 3$ for $9 \le k \le 10$, confirming each is its own unique maximal $r$-connected subgraph and not closed); (d) $S_3(1, 1, k - 2)$ ($4 \le k \le 8$, confirming its maximal $r$-connected subgraphs for $3 \le r \le k - 1$ are precisely $P_{k+2}^{k-1}$ and $K_k$, and empty or four $K_k$'s at $r = k$); and (e) balanced $S_3(t_1, t_2, t_3)$ ($4 \le k \le 8$, confirming all maximal $(k - 1)$-connected subgraphs are closed).
5. **Theorem 3(1) Multi-Block Gluing Witnesses (Check 5):** Verifies five concrete multi-block and sharpness witnesses on $n = 8, 9, 10$ vertices with $\omega \in \{4, 5, 6\}$ (glued closed blocks at cut vertices vs. claw-inducing gluing, $S_3(1,1,2)$, and $TN_{2,6}$).
6. **Theorem 4 Path-Power Rigidity (Check 6):** Exhaustively verifies Theorem 4 across all labeled graphs on $2 \le n \le 6$ vertices for $k \in \{2, 3, 4, 5\}$ (confirming exact isomorphism to $P_n^{k-1}$ in every valid case and confirming the $120 = 6!/6$ labeled copies of $S_3$ are the sole non-closed exceptions at $k = 3$), and forward-verifies all $30$ path powers $P_n^{k-1}$ for $2 \le k \le 6$, $k \le n \le k + 5$.

---

## References

- `[BP93]` J. R. S. Blair and B. W. Peyton, *An introduction to chordal graphs and clique trees*, in *Graph Theory and Sparse Matrix Computation*, IMA Vol. Math. Appl. **56**, Springer, New York (1993), 1–29, `doi:10.1007/978-1-4613-8369-7_1`.
- `[CDG99]` G. Confessore, P. Dell'Olmo, and S. Giordani, *Partitioning cliques of claw-free strongly chordal graphs*, in *Operations Research Proceedings 1998* (P. Kall and H.-J. Lüthi, eds.), Springer, Berlin (1999), 142–151.
- `[CR14]` M. Crupi and G. Rinaldo, *Closed graphs are proper interval graphs*, Analele Ştiinţifice ale Universităţii "Ovidius" Constanţa, Seria Matematică **22**(3) (2014), 37–44, `doi:10.2478/auom-2014-0048`.
- `[Dir61]` G. A. Dirac, *On rigid circuit graphs*, Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg **25** (1961), 71–76, `doi:10.1007/BF02992776`.
- `[EHH14]` V. Ene, J. Herzog, and T. Hibi, *Koszul binomial edge ideals*, in *Bridging Algebra, Geometry, and Topology* (D. Ibadula and W. Veys, eds.), Springer Proceedings in Mathematics & Statistics **96**, Springer, Cham (2014), 125–136, `doi:10.1007/978-3-319-09186-0_8`.
- `[Far83]` M. Farber, *Characterizations of strongly chordal graphs*, Discrete Mathematics **43**(2–3) (1983), 173–189, `doi:10.1016/0012-365X(83)90154-1`.
- `[FG65]` D. R. Fulkerson and O. A. Gross, *Incidence matrices and interval graphs*, Pacific Journal of Mathematics **15**(3) (1965), 835–855, `doi:10.2140/pjm.1965.15.835`.
- `[Gru19]` B. Grußien, *Capturing logarithmic space and polynomial time on chordal claw-free graphs*, Logical Methods in Computer Science **15**(3) (2019), Paper No. 2, `doi:10.23638/LMCS-15(3:2)2019`, `arXiv:1802.10331`.
- `[LMMP26]` Adam LaClair, Matthew Mastroeni, Jason McCullough, and Irena Peeva, *Koszul binomial edge ideals*, Forum of Mathematics, Sigma **14** (2026), e3, `doi:10.1017/fms.2025.10153`, `arXiv:2601.15243`.
- `[Rob69]` F. S. Roberts, *Indifference graphs*, in *Proof Techniques in Graph Theory* (F. Harary, ed.), Academic Press, New York (1969), 139–146.
