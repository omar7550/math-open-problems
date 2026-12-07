# Complete Characterization of Edge-Colored Complete Graph Embeddings into the Power, Enhanced Power, and Commuting Graph Hierarchy

## Abstract

We establish an exact necessary and sufficient combinatorial characterization of all finite edge-colored complete graphs embeddable into the power, enhanced power, and commuting graph hierarchy $\operatorname{Pow}(G) \subseteq \operatorname{EPow}(G) \subseteq \operatorname{Com}(G)$ of a finite group $G$, completely resolving **Question 11.3** of Biswas, Cameron, Das, and Dey [BCDD24] (*J. Combin. Theory Ser. A* **208** (2024), 105932) and simultaneously generalizing Cameron's three-color universality theorem [Cam22, Theorem 5.9]. Specifically:

1. **Complete 4-Color Hierarchy and Question 11.3 Characterization (Theorem 1 and Corollaries 1.1–1.2).** A finite complete graph $\Gamma = (V, C_1, C_2, C_3, C_4)$ whose edges are partitioned into four colors admits an injection $\phi : V \hookrightarrow G$ into a finite group $G$ realizing $C_1$ as $\operatorname{Pow}(G)$, $C_2$ as the edge difference $\operatorname{EPow}(G) - \operatorname{Pow}(G)$ (whose non-isolated subgraph is the difference graph $D(G)$), $C_3$ as $\operatorname{Com}(G) - \operatorname{EPow}(G)$, and $C_4$ as non-edges of $\operatorname{Com}(G)$ if and only if there exists a partial order $(V, \le)$ whose comparability graph is $(V, C_1)$ such that both $C_3 \cup C_4$ and $C_4$ are upward-closed in $(V, \le)$ (equivalently, $x < y \implies N_{C_3 \cup C_4}(x) \subseteq N_{C_3 \cup C_4}(y)$ and $N_{C_4}(x) \subseteq N_{C_4}(y)$). Whenever this holds, $\Gamma$ embeds into an explicit finite **nilpotent group of class at most $2$** (a direct product of prime-order cyclic groups $C_p$, elementary abelian groups $C_r^2$, and odd-prime Heisenberg groups $\operatorname{Heis}(s)$ of pairwise coprime orders). Setting $C_4 = \emptyset$ yields the exact characterization for [BCDD24, Question 11.3]—identifying RGB embeddability with the poset-with-inconsistent-pairs structure of Ardila, Owen, and Sullivant [AOS12, Definition 2.2] and showing that embeddability in a finite group is equivalent to embeddability in a **finite abelian group** (extending the difference-graph universality theorem [BCDD24, Theorem 4.7])—while setting $C_1 = \emptyset$ immediately recovers [Cam22, Theorem 5.9].
2. **Refutation of the Proposed Conditions and Complete Minimal Obstructions (Corollary 1.3 and Theorem 2).** We note that the second proposed condition in [BCDD24, Question 11.3] (existence of a vertex $z$ joined to both endpoints of every green edge) is not even necessary (already failing for $K_2$ with one green edge embedded as $\{2, 3\} \subset \mathbb{Z}/6\mathbb{Z}$, as already implicit in $D(C_6) = P_3$ noted in [Man26]), while the comparability condition on red edges is not sufficient even when no green edges are present: every $3$-vertex red/green/blue complete graph ($27/27$) embeds in a finite abelian group, whereas on $4$ vertices there are exactly $9$ isomorphism types ($105/729$ labeled graphs, $8$ local incomparable-neighborhood obstructions and $1$ pure Gallai-forcing obstruction, including two green-free obstructions $R = C_4, B = 2K_2$ and $R = P_4, B = \overline{P_4}$) of minimal non-embeddable graphs. Moreover, for every integer $k \ge 2$, the $(2k + 1)$-vertex graph $\Omega_{2k+1}$ with red graph $P_{2k} \sqcup K_1$ and two blue edges is minimally non-embeddable, proving that no finite forbidden-induced-subgraph characterization exists even when the red graph is a forest.
3. **Reduction to Partial Transitive Orientation Extension and Deterministic $O(n^3)$ Recognition (Lemma 4.1 and Theorem 3).** Theorem 1 reduces both 3-color (Question 11.3) and 4-color group embeddability to extending the uniquely forced partial orientation $D_0$ on $R = (V, C_1)$. Applying prior partial transitive orientation extension algorithms—namely the Gallai-forcing and transitivity closure of Klavík, Kratochvíl, Krawczyk, and Walczak [KKKW12, Section 2 and Proposition 1] and the linear-time modular-decomposition algorithm of Münch, Rutter, and Stumpf [MRS24, Section 3 and Theorem 3]—to $D_0$ yields deterministic $O(n^3)$ recognition and $O(n^3)$ coordinate construction of (2); we also include a self-contained modular-decomposition extension proof (Lemma 4.1, building on [Gal67], [Gol77]) and an elementary $O(n^5)$ iterated greedy closure implementation in the verifier.

All exhaustive small-$n$ enumerations (all $27$ labeled $3$-vertex, $729$ labeled $4$-vertex, and $59{,}049$ labeled $5$-vertex 3-color graphs; all $64$ labeled $3$-vertex and $4{,}096$ labeled $4$-vertex 4-color graphs), concrete finite abelian and Heisenberg-product group embeddings, exact $9$-type $4$-vertex obstruction classification, and non-embeddability plus concrete single-vertex-deletion embeddings of $\Omega_{2k+1}$ for $k \in \{2, 3, 4, 5, 6\}$ are independently verified by a self-contained exact integer Python script.

---

## 1. Introduction and Background

Our main theorem gives a complete necessary and sufficient characterization—together with a deterministic $O(n^3)$ recognition algorithm and explicit finite nilpotent class-$\le 2$ (and in the 3-color case, finite abelian) group realizations—of all finite edge-colored complete graphs that embed into the power, enhanced power, and commuting graph hierarchy of a finite group, completely answering [BCDD24, Question 11.3] and unifying it with [Cam22, Theorem 5.9].

Let $G$ be a finite group. Following Aalipour, Akbari, Cameron, Nikandish, and Shaveisi [AACNS17], Cameron [Cam22], and Biswas, Cameron, Das, and Dey [BCDD24, Definitions 1.1–1.3]:

- The *power graph* $\operatorname{Pow}(G)$ has vertex set $G$, with distinct $x, y \in G$ adjacent if $x \in \langle y \rangle$ or $y \in \langle x \rangle$.
- The *enhanced power graph* $\operatorname{EPow}(G)$ has vertex set $G$, with distinct $x, y \in G$ adjacent if $\langle x, y \rangle$ is cyclic.
- The *difference graph* $\operatorname{EPow}(G) - \operatorname{Pow}(G)$ has edges between distinct $x, y \in G$ that generate a cyclic subgroup with neither a power of the other (deleting isolated vertices yields $D(G)$, [BCDD24, Definition 1.3]).
- The *commuting graph* $\operatorname{Com}(G)$ is the loopless simple graph on vertex set $G$ (following the spanning-hierarchy convention of [Cam22, Section 2.1 and Theorem 5.9]), with distinct $x, y \in G$ adjacent if $xy = yx$.

These form the chain of spanning subgraphs $\operatorname{Pow}(G) \subseteq \operatorname{EPow}(G) \subseteq \operatorname{Com}(G) \subseteq K_{|G|}$. For the difference graph alone, Biswas, Cameron, Das, and Dey proved universality in [BCDD24, Theorem 4.7]: every finite graph is an induced subgraph of $D(G)$ for some finite abelian group $G$. For the upper pair $(\operatorname{EPow}(G), \operatorname{Com}(G))$, Cameron proved in [Cam22, Theorem 5.9] that **every** finite complete graph whose edges are arbitrarily colored red, green, and blue embeds into some finite group $G$ with red edges in $\operatorname{EPow}(G)$, green edges in $\operatorname{Com}(G) - \operatorname{EPow}(G)$, and blue edges non-adjacent in $\operatorname{Com}(G)$.

At the next level down, Biswas, Cameron, Das, and Dey posed:

> **Question 11.3 ([BCDD24, Section 11]).** *Find necessary and sufficient conditions on a complete graph with edges coloured red, green and blue for it to be embeddable in a finite group $G$ such that:*
> *(a) red edges are adjacent in the power graph of $G$;*
> *(b) green edges are adjacent in the difference graph (that is, in the enhanced power graph but not in the power graph); and*
> *(c) blue edges are non-adjacent in the enhanced power graph.*
> *Necessary conditions are that the red edges form the comparability graph of a partial order, and if $x$ and $y$ are joined by a green edge then there is a point $z$ joined to both by green edges. Are these conditions sufficient? (A similar result for the enhanced power graph and commuting graph was proved in [Cam22].)*

We treat the full 4-color hierarchy $\operatorname{Pow}(G) \subseteq \operatorname{EPow}(G) \subseteq \operatorname{Com}(G) \subseteq K_{|G|}$ at once and recover Question 11.3 as the 3-color specialization (identifying blue in Question 11.3 with $C_3$, setting $C_4 = \emptyset$).

### Notation

A *4-colored complete graph* is a tuple $\Gamma = (V, C_1, C_2, C_3, C_4)$ where $V$ is a finite set and $C_1 \sqcup C_2 \sqcup C_3 \sqcup C_4 = \binom{V}{2}$ is a partition of all unordered pairs of distinct vertices. We write $xy$ for $\{x, y\} \in \binom{V}{2}$. For any subset $S \subseteq \binom{V}{2}$ and $x \in V$, we denote the open $S$-neighborhood of $x$ by $N_S(x) := \{w \in V \setminus \{x\} : xw \in S\}$. In particular, we abbreviate
$$N_{34}(x) := N_{C_3 \cup C_4}(x), \qquad N_4(x) := N_{C_4}(x).$$
An *embedding* of $\Gamma$ into a finite group $G$ is an injective map $\phi : V \hookrightarrow G$ such that for all distinct $x, y \in V$:
1. $xy \in C_1 \iff \phi(x) \in \langle \phi(y) \rangle \text{ or } \phi(y) \in \langle \phi(x) \rangle$ (i.e., $\phi(x)\phi(y) \in E(\operatorname{Pow}(G))$);
2. $xy \in C_2 \iff \langle \phi(x), \phi(y) \rangle$ is cyclic, $\phi(x) \notin \langle \phi(y) \rangle$, and $\phi(y) \notin \langle \phi(x) \rangle$ (i.e., $\phi(x)\phi(y) \in E(\operatorname{EPow}(G)) \setminus E(\operatorname{Pow}(G))$);
3. $xy \in C_3 \iff \phi(x)\phi(y) = \phi(y)\phi(x)$ and $\langle \phi(x), \phi(y) \rangle$ is not cyclic (i.e., $\phi(x)\phi(y) \in E(\operatorname{Com}(G)) \setminus E(\operatorname{EPow}(G))$);
4. $xy \in C_4 \iff \phi(x)\phi(y) \ne \phi(y)\phi(x)$ (i.e., $\phi(x)\phi(y) \notin E(\operatorname{Com}(G))$).

For Question 11.3, an *RGB complete graph* $(V, R, G, B)$ is a 3-coloring $R \sqcup G \sqcup B = \binom{V}{2}$, and an embedding $\phi : V \hookrightarrow G_0$ requires $R$ to map into $\operatorname{Pow}(G_0)$, $G$ into $\operatorname{EPow}(G_0) - \operatorname{Pow}(G_0)$, and $B$ into non-edges of $\operatorname{EPow}(G_0)$ (corresponding to $C_1 = R$, $C_2 = G$, and $C_3 \cup C_4 = B$).

---

## 2. Complete Characterization of 3-Color and 4-Color Embeddings

We begin with two elementary lemmas on direct products of groups with pairwise coprime orders and odd-prime Heisenberg groups.

**Lemma 2.1 (Pairwise-Coprime Direct Product Criterion).** *Let $G = G_1 \times \dots \times G_M$ be a direct product of finite groups whose orders $|G_1|, \dots, |G_M|$ are pairwise coprime. For any $g = (g_1, \dots, g_M)$ and $h = (h_1, \dots, h_M)$ in $G$:*
1. $g \in \langle h \rangle \iff g_i \in \langle h_i \rangle$ *for every $1 \le i \le M$.*
2. $\langle g, h \rangle$ *is cyclic $\iff \langle g_i, h_i \rangle$ is cyclic for every $1 \le i \le M$.*
3. $gh = hg \iff g_i h_i = h_i g_i$ *for every $1 \le i \le M$.*

*Proof.* The forward implications in (1) and (2) follow immediately from coordinate projection $G \to G_i$, and (3) holds because multiplication is coordinatewise.

For the converse of (1), assume $g_i = h_i^{m_i}$ ($m_i \in \mathbb{Z}$) for every $i$. Since $\operatorname{ord}(h_i) \mid |G_i|$, the integers $\operatorname{ord}(h_1), \dots, \operatorname{ord}(h_M)$ are pairwise coprime. By the Chinese Remainder Theorem, there exists $m \in \mathbb{Z}$ with $m \equiv m_i \pmod{\operatorname{ord}(h_i)}$ for all $i$; then $h^m = (h_1^m, \dots, h_M^m) = (h_1^{m_1}, \dots, h_M^{m_M}) = g \in \langle h \rangle$.

For the converse of (2), assume $\langle g_i, h_i \rangle = \langle c_i \rangle$ is cyclic for each $i$, and set $c := (c_1, \dots, c_M) \in G$. Then $g_i, h_i \in \langle c_i \rangle$ for all $i$, so by (1) both $g \in \langle c \rangle$ and $h \in \langle c \rangle$. Hence $\langle g, h \rangle \le \langle c \rangle$ is a subgroup of a cyclic group, therefore cyclic. $\square$

For any odd prime $s$, let $\operatorname{Heis}(s) := \mathbb{F}_s^3$ denote the finite Heisenberg group of order $s^3$ with multiplication
$$(a_1, b_1, c_1) \cdot (a_2, b_2, c_2) := (a_1 + a_2,\; b_1 + b_2,\; c_1 + c_2 + a_1 b_2) \pmod s.$$
By induction, $(a, b, c)^m = \big(ma, mb, mc + \binom{m}{2} ab\big) \pmod s$; because $s$ is odd, $s \mid \binom{s}{2}$, so every non-identity element of $\operatorname{Heis}(s)$ has exact order $s$. Its generators $\alpha = (1, 0, 0)$ and $\beta = (0, 1, 0)$ satisfy $[\alpha, \beta] = (0, 0, 1) \in Z(\operatorname{Heis}(s)) \setminus \{1\}$, so $\alpha$ and $\beta$ do not commute, and $\operatorname{Heis}(s)$ is nilpotent of class $2$.

**Theorem 1 (Complete Characterization for the 4-Color Cameron Hierarchy).** *Let $\Gamma = (V, C_1, C_2, C_3, C_4)$ be a finite 4-colored complete graph. The following statements are equivalent:*

1. *$\Gamma$ embeds into some finite group $G$.*
2. *$\Gamma$ embeds into some finite nilpotent group $G$ of nilpotency class at most $2$ (and into a finite abelian group whenever $C_4 = \emptyset$).*
3. *There exists a partial order $(V, \le)$ such that:*
   - *(H1) $(V, C_1)$ is the comparability graph of $(V, \le)$, i.e., for all distinct $x, y \in V$, $xy \in C_1 \iff (x < y \text{ or } y < x)$;*
   - *(H2) $C_3 \cup C_4$ is upward-closed in $(V, \le)$: whenever $x < y$ and $xw \in C_3 \cup C_4$, we have $yw \in C_3 \cup C_4$;*
   - *(H3) $C_4$ is upward-closed in $(V, \le)$: whenever $x < y$ and $xw \in C_4$, we have $yw \in C_4$.*

*Moreover, given (H1), conditions (H2) and (H3) are equivalent to the neighborhood-inclusion condition*
$$x < y \implies N_{34}(x) \subseteq N_{34}(y) \text{ and } N_4(x) \subseteq N_4(y) \qquad (\forall x, y \in V). \tag{1}$$

*Proof.* First observe the equivalence of (H2)+(H3) with (1) under (H1): if $x < y$, then $xy \in C_1$, so $y \notin N_{34}(x)$ and $x \notin N_{34}(x)$ (and likewise for $N_4$). Hence for any $w \in V$, $xw \in C_3 \cup C_4$ automatically forces $w \notin \{x, y\}$, so $xw \in C_3 \cup C_4 \implies yw \in C_3 \cup C_4$ holds for all $w$ iff $N_{34}(x) \subseteq N_{34}(y)$; identically, (H3) is equivalent to $N_4(x) \subseteq N_4(y)$.

**(2) $\implies$ (1)** is immediate.

**(1) $\implies$ (3).** Let $\phi : V \hookrightarrow G$ be an embedding of $\Gamma$ into a finite group $G$. Define a binary relation $\preceq$ on $V$ by
$$x \preceq y \iff \phi(x) \in \langle \phi(y) \rangle.$$
Clearly $\preceq$ is reflexive and transitive (a preorder). Define the equivalence relation $x \sim y \iff (x \preceq y \text{ and } y \preceq x) \iff \langle \phi(x) \rangle = \langle \phi(y) \rangle$. Choose an arbitrary linear order $\le_E$ on each $\sim$-equivalence class $E \in V/{\sim}$, and define $x \le y$ if either ($x \preceq y$ and $y \not\preceq x$) or ($x \sim y$ and $x \le_E y$). Then $(V, \le)$ is a partial order (reflexive, antisymmetric, and transitive) satisfying $x \le y \implies x \preceq y$.

- *Verification of (H1):* For distinct $x, y \in V$, $xy \in C_1 \iff (\phi(x) \in \langle \phi(y) \rangle \text{ or } \phi(y) \in \langle \phi(x) \rangle) \iff (x \preceq y \text{ or } y \preceq x) \iff (x < y \text{ or } y < x)$.
- *Verification of (H2):* Suppose $x < y$ and $xw \in C_3 \cup C_4$ (so $x \ne w$ and $\langle \phi(x), \phi(w) \rangle$ is not cyclic). Since $x < y$, we have $\phi(x) \in \langle \phi(y) \rangle$. We cannot have $y = w$, for then $\langle \phi(x), \phi(w) \rangle = \langle \phi(y) \rangle$ would be cyclic. Thus $y \ne w$ and $\langle \phi(x), \phi(w) \rangle \le \langle \phi(y), \phi(w) \rangle$; since a subgroup of a cyclic group is cyclic, $\langle \phi(y), \phi(w) \rangle$ cannot be cyclic, whence $yw \in C_3 \cup C_4$.
- *Verification of (H3):* Suppose $x < y$ and $xw \in C_4$ (so $x \ne w$ and $\phi(x)\phi(w) \ne \phi(w)\phi(x)$). Since $\phi(x) \in \langle \phi(y) \rangle$, $\phi(x)$ commutes with $\phi(y)$, so $y \ne w$. If $\phi(y)$ commuted with $\phi(w)$, then every power of $\phi(y)$—in particular $\phi(x)$—would commute with $\phi(w)$, a contradiction. Thus $\phi(y)\phi(w) \ne \phi(w)\phi(y)$, so $yw \in C_4$.

**(3) $\implies$ (2).** Assume $(V, \le)$ is a partial order satisfying (H1)–(H3). Choose $|V| + |C_3| + |C_4|$ pairwise distinct odd primes:
$$\{p_z : z \in V\}, \qquad \{r_e : e \in C_3\}, \qquad \{s_f : f \in C_4\}.$$
Define the finite direct product
$$G := \Big(\prod_{z \in V} C_{p_z}\Big) \times \Big(\prod_{e \in C_3} (C_{r_e} \times C_{r_e})\Big) \times \Big(\prod_{f \in C_4} \operatorname{Heis}(s_f)\Big). \tag{2}$$
Because each factor $C_{p_z}$ and $C_{r_e} \times C_{r_e}$ is abelian and each $\operatorname{Heis}(s_f)$ is nilpotent of class $2$, $G$ is a finite nilpotent group of class at most $2$ (and abelian whenever $C_4 = \emptyset$). Moreover, the factor orders $p_z$, $r_e^2$, and $s_f^3$ are powers of distinct primes and hence pairwise coprime.

Write $C_{p_z} = \langle a_z \rangle$, $C_{r_e} \times C_{r_e} = \langle g_e \rangle \times \langle h_e \rangle$, and let $\alpha_f = (1, 0, 0), \beta_f = (0, 1, 0) \in \operatorname{Heis}(s_f)$. For every unordered pair $e = \{u, v\} \in C_3 \cup C_4$ (fixing an arbitrary ordering $(u, v)$ of its endpoints), define its two principal upsets
$$U_e := \{x \in V : u \le x\}, \qquad W_e := \{x \in V : v \le x\}.$$
We claim $U_e \cap W_e = \emptyset$: if $x \in U_e \cap W_e$, then $u \le x$ and $v \le x$; since $uv \in C_3 \cup C_4$ (so $u \ne v$ and $uv \notin C_1$), we cannot have $x = u$ or $x = v$, hence $u < x$ and $v < x$. By (H2), $u < x$ and $uv \in C_3 \cup C_4$ yield $xv \in C_3 \cup C_4$, contradicting $v < x$ which implies $xv \in C_1$ by (H1).

We now define $\phi : V \to G$ coordinatewise on each factor:
- For each $z \in V$: $\phi_z(x) := a_z$ if $z \le x$, and $1$ otherwise.
- For each $e = \{u, v\} \in C_3$: $\psi_e(x) := g_e$ if $x \in U_e$, $h_e$ if $x \in W_e$, and $1$ otherwise (well-defined since $U_e \cap W_e = \emptyset$).
- For each $f = \{u, v\} \in C_4$: $\theta_f(x) := \alpha_f$ if $x \in U_f$, $\beta_f$ if $x \in W_f$, and $1$ otherwise (well-defined since $U_f \cap W_f = \emptyset$).

*Injectivity:* For distinct $x, y \in V$, antisymmetry of $\le$ gives $x \not\le y$ or $y \not\le x$. If $x \not\le y$, then $\phi_x(x) = a_x \ne 1 = \phi_x(y)$, so $\phi(x) \ne \phi(y)$ (and symmetrically if $y \not\le x$).

We check all four color classes for distinct $x, y \in V$ using Lemma 2.1:

- *Case $xy \in C_1$:* By (H1), assume without loss of generality $x < y$. For every $z \in V$, $z \le x \implies z \le y$, so $\phi_z(x) \in \{1, \phi_z(y)\} \subseteq \langle \phi_z(y) \rangle$. For every $e \in C_3$, because $U_e$ and $W_e$ are upsets, $x \in U_e \implies y \in U_e$ and $x \in W_e \implies y \in W_e$, so $\psi_e(x) \in \{1, \psi_e(y)\} \subseteq \langle \psi_e(y) \rangle$. Identically, $\theta_f(x) \in \{1, \theta_f(y)\} \subseteq \langle \theta_f(y) \rangle$ for every $f \in C_4$. By Lemma 2.1(1), $\phi(x) \in \langle \phi(y) \rangle$, so $\phi(x)\phi(y) \in E(\operatorname{Pow}(G))$.
- *Case $xy \in C_2$:* By (H1), $x$ and $y$ are incomparable in $(V, \le)$. Hence $\phi_x(x) = a_x \ne 1 = \phi_x(y)$ and $\phi_y(x) = 1 \ne a_y = \phi_y(y)$, so by Lemma 2.1(1) neither $\phi(x)$ nor $\phi(y)$ is a power of the other. Every $C_{p_z}$ is cyclic. For every $e = \{u, v\} \in C_3$, the pair $\{x, y\}$ cannot meet both $U_e$ and $W_e$: if $u \le x$ and $v \le y$, then $uv \in C_3 \cup C_4$ yields $xv \in C_3 \cup C_4$ (trivially if $u = x$, and by (H2) if $u < x$) and then $xy \in C_3 \cup C_4$ (trivially if $v = y$, and by (H2) if $v < y$), contradicting $xy \in C_2$. Hence $\{\psi_e(x), \psi_e(y)\}$ is contained in $\{1, g_e\}$ or $\{1, h_e\}$, generating a cyclic subgroup of $C_{r_e} \times C_{r_e}$. By the identical argument (using (H2) on $f \in C_4 \subseteq C_3 \cup C_4$), $\{\theta_f(x), \theta_f(y)\}$ is contained in $\{1, \alpha_f\}$ or $\{1, \beta_f\}$, generating a cyclic subgroup of $\operatorname{Heis}(s_f)$, for every $f \in C_4$. By Lemma 2.1(2), $\langle \phi(x), \phi(y) \rangle$ is cyclic, so $\phi(x)\phi(y) \in E(\operatorname{EPow}(G)) \setminus E(\operatorname{Pow}(G))$.
- *Case $xy \in C_3$:* Every $C_{p_z}$ and $C_{r_e} \times C_{r_e}$ is abelian. For every $f = \{u, v\} \in C_4$, the pair $\{x, y\}$ cannot meet both $U_f$ and $W_f$ (if $u \le x$ and $v \le y$, then $uv \in C_4$ yields $xv \in C_4$ trivially if $u = x$ or by (H3) if $u < x$, and hence $xy \in C_4$ trivially if $v = y$ or by (H3) if $v < y$, contradicting $xy \in C_3$). Thus $\{\theta_f(x), \theta_f(y)\} \subseteq \{1, \alpha_f\}$ or $\{1, \beta_f\}$, so $\theta_f(x)$ and $\theta_f(y)$ commute for every $f \in C_4$. By Lemma 2.1(3), $\phi(x)\phi(y) = \phi(y)\phi(x)$. On the other hand, in the factor $C_{r_e} \times C_{r_e}$ indexed by $e = \{x, y\} \in C_3$, we have $\{\psi_e(x), \psi_e(y)\} = \{g_e, h_e\}$, which generates the non-cyclic group $C_{r_e} \times C_{r_e}$. By Lemma 2.1(2), $\langle \phi(x), \phi(y) \rangle$ is not cyclic, so $\phi(x)\phi(y) \in E(\operatorname{Com}(G)) \setminus E(\operatorname{EPow}(G))$.
- *Case $xy \in C_4$:* In the factor $\operatorname{Heis}(s_f)$ indexed by $f = \{x, y\} \in C_4$, we have $\{\theta_f(x), \theta_f(y)\} = \{\alpha_f, \beta_f\}$, which do not commute. By Lemma 2.1(3), $\phi(x)\phi(y) \ne \phi(y)\phi(x)$, so $\phi(x)\phi(y) \notin E(\operatorname{Com}(G))$.

This completes the proof. $\square$

**Remark 2.2 (Embedding into Some $G$ vs. Some $G \setminus \{1\}$).** In the proof of (3) $\implies$ (2), $\phi_x(x) = a_x \ne 1$ for every $x \in V$, so $\phi(V) \subseteq G \setminus \{1\}$. Conversely, an embedding into some finite group $G_1$ that uses the identity $1 \in G_1$ still satisfies (3) (the preimage of $1$ is simply a minimum element of $(V, \le)$). Thus, when the ambient finite group is allowed to vary, embeddability into some finite group $G_1$ is equivalent to embeddability into $G \setminus \{1\}$ for some (possibly larger) finite group $G$. (For a fixed ambient group $G_1$, the two notions can differ: for example, a red $K_2$ embeds into $C_2$ using both elements, whereas $|C_2 \setminus \{1\}| = 1$.)

**Corollary 1.1 (Complete Solution of [BCDD24, Question 11.3]).** *Let $\Gamma = (V, R, G, B)$ be a finite RGB-colored complete graph. The following are equivalent:*
1. *$\Gamma$ embeds into some finite group $G_0$ with red edges in $\operatorname{Pow}(G_0)$, green edges in $\operatorname{EPow}(G_0) - \operatorname{Pow}(G_0)$, and blue edges non-adjacent in $\operatorname{EPow}(G_0)$.*
2. *$\Gamma$ embeds into some finite **abelian** group $G_0$ with the same color classes.*
3. *There exists a partial order $(V, \le)$ whose comparability graph is $(V, R)$ such that $x < y \implies N_B(x) \subseteq N_B(y)$ for all $x, y \in V$—equivalently, $(V, \le, B)$ is a poset with inconsistent pairs in the sense of Ardila, Owen, and Sullivant [AOS12, Definition 2.2] whose comparability graph is $(V, R)$.*

*Proof.* If $\phi : V \hookrightarrow G_0$ is an embedding of $(V, R, G, B)$ into a finite group $G_0$, partition $B$ into $C_3 := \{xy \in B : \phi(x)\phi(y) = \phi(y)\phi(x)\}$ and $C_4 := B \setminus C_3$, and set $C_1 := R$, $C_2 := G$; then Theorem 1((1) $\implies$ (3)) yields a partial order $(V, \le)$ satisfying (H1) and (H2), i.e., condition (3). Conversely, given (3), set $C_1 := R$, $C_2 := G$, $C_3 := B$, and $C_4 := \emptyset$; then (H3) holds vacuously, and Theorem 1((3) $\implies$ (2)) embeds $\Gamma$ into the finite abelian group $\big(\prod_{z \in V} C_{p_z}\big) \times \big(\prod_{e \in B} C_{r_e}^2\big)$. Notice that taking $R = \emptyset$ and letting $G$ be any finite graph (with $B = \binom{V}{2} \setminus G$) immediately recovers the difference-graph universality theorem [BCDD24, Theorem 4.7] in a finite abelian group. $\square$

**Corollary 1.2 (Recovery of Cameron's Theorem [Cam22, Theorem 5.9]).** *Every finite complete graph whose edges are arbitrarily colored with three colors $(C_2, C_3, C_4)$ embeds into a finite nilpotent group of class at most $2$ with $C_2$ in $\operatorname{EPow}(G) - \operatorname{Pow}(G)$ (in particular, $\operatorname{EPow}(G)$), $C_3$ in $\operatorname{Com}(G) - \operatorname{EPow}(G)$, and $C_4$ non-adjacent in $\operatorname{Com}(G)$.*

*Proof.* Set $C_1 := \emptyset$. The discrete partial order $(V, =)$ (with no strict comparabilities $x < y$) satisfies (H1)–(H3) vacuously, so Theorem 1 applies. $\square$

---

## 3. Refutation of Proposed Conditions and Minimal Forbidden Induced Subgraphs

We now examine the two conditions proposed in [BCDD24, Question 11.3], classify all minimal forbidden RGB complete graphs on up to $4$ vertices, and prove that no finite forbidden-induced-subgraph characterization exists.

**Corollary 1.3 (Refutation of Both Proposed Conditions in [BCDD24, Question 11.3] and Exact Small-$n$ Classification).**
1. *The second proposed condition in [BCDD24, Question 11.3]—that for every green edge $xy$ there exists a vertex $z$ joined to both $x$ and $y$ by green edges (or even by red edges)—is **not necessary** for embeddability.*
2. *The comparability condition on $R$ alone—even when $G = \emptyset$, so every condition quantified over green edges holds vacuously—is **not sufficient**.*
3. *Every $3$-vertex RGB complete graph ($27/27$ labeled graphs; indeed, every $3$-vertex $4$-colored complete graph, $64/64$) embeds into a finite abelian (respectively, nilpotent class-$\le 2$) group.*
4. *On $4$ vertices, exactly $105$ of the $729$ labeled RGB complete graphs are non-embeddable, forming **exactly $9$ isomorphism types** of minimal forbidden RGB complete graphs, every one of which has a comparability red graph $R$:*
   - *$8$ local incomparable-neighborhood types ($93$ labeled graphs), each containing a red edge $01 \in R$ with blue edges $03, 12 \in B$ and non-blue edges $02, 13 \in R \cup G$ (so $3 \in N_B(0) \setminus N_B(1)$ and $2 \in N_B(1) \setminus N_B(0)$), corresponding to all $8$ non-isomorphic colorings of $(02, 13, 23) \in \{R, G\}^2 \times \{R, G, B\}$;*
   - *$1$ pure Gallai-forcing type ($12$ labeled graphs): $R = P_4$ ($2 - 0 - 1 - 3$), $G = \{03, 12\}$, $B = \{23\}$ (only one blue edge, with $N_B$ comparable on every red edge).*

   *In particular, two of the $9$ minimal $4$-vertex obstructions have $G = \emptyset$: $(R = C_4,\, B = 2K_2)$ ($3$ labeled graphs) and $(R = P_4,\, B = \overline{P_4})$ ($12$ labeled graphs).*

*Proof.* For (1), consider $K_2$ with a single green edge $xy$. It embeds into the cyclic group $\mathbb{Z}/6\mathbb{Z}$ via $\phi(x) = 2$ (order $3$) and $\phi(y) = 3$ (order $2$): $\langle 2, 3 \rangle = \mathbb{Z}/6\mathbb{Z}$ is cyclic, while $2 \notin \langle 3 \rangle = \{0, 3\}$ and $3 \notin \langle 2 \rangle = \{0, 2, 4\}$. (This counterexample is already implicit in the observation $D(C_6) = P_3$ on $\{2, 3, 4\} \subset \mathbb{Z}/6\mathbb{Z}$, noted in [Man26].) Yet $K_2$ has no third vertex $z$ at all: the cyclic generator $z$ exists in the ambient group $\mathbb{Z}/6\mathbb{Z}$, not necessarily in the embedded subset $V$.

For (2) and (4), consider $(R = C_4, G = \emptyset, B = 2K_2)$ on $\{0, 1, 2, 3\}$ with $R = \{01, 02, 13, 23\}$ and $B = \{03, 12\}$. Its red graph $C_4 \cong K_{2, 2}$ is bipartite and hence a comparability graph, and $G = \emptyset$. However, on the red edge $01 \in R$, we have $N_B(0) = \{3\}$ and $N_B(1) = \{2\}$, which are incomparable; hence no partial order satisfies Corollary 1.1(3). Likewise, for the pure Gallai-forcing obstruction $R = \{20, 01, 13\}$, $G = \{03, 12\}$, $B = \{23\}$, every red edge has comparable blue neighborhoods ($N_B(0) = N_B(1) = \emptyset$, $N_B(2) = \{3\}$, $N_B(3) = \{2\}$), yet $N_B(0) \subsetneq N_B(2)$ forces $0 < 2$, $N_B(1) \subsetneq N_B(3)$ forces $1 < 3$, and transitivity on the red path $2 - 0 - 1 - 3$ forces $0 < 2 \implies 0 < 1 \implies 3 < 1$ (since $21, 03 \notin R$), contradicting $1 < 3$.

For (3) and the exhaustiveness of the $9$ types in (4), every $3$-vertex $4$-colored complete graph $(V, C_1, C_2, C_3, C_4)$ has $C_1$ equal to $\overline{K_3}$, $K_2 \sqcup K_1$, $P_3$, or $K_3$; checking all $64$ colorings directly (verified exhaustively in `src/verify_rgb_embed.py` along with all $729$ labeled $4$-vertex RGB graphs) confirms $27/27$ (and $64/64$) embeddable at $n = 3$ and exactly $105$ non-embeddable labeled graphs in $9$ canonical isomorphism classes at $n = 4$ (Table 1). Since all $3$-vertex RGB graphs are embeddable, every non-embeddable $4$-vertex RGB graph is minimally non-embeddable. $\square$

| Type | Canonical 6-tuple $(01, 02, 03, 12, 13, 23)$ | Red edges $R$ | Green edges $G$ | Blue edges $B$ | Labeled count | Mechanism |
|---:|:---|:---|:---|:---|---:|:---|
| 1 | `(0, 0, 2, 2, 0, 0)` | $C_4$: $01, 02, 13, 23$ | $\emptyset$ | $03, 12$ | 3 | Incomparable $N_B$ on $01$ ($G = \emptyset$) |
| 2 | `(0, 0, 2, 2, 0, 1)` | $P_4$: $20, 01, 13$ | $23$ | $03, 12$ | 12 | Incomparable $N_B$ on $01$ |
| 3 | `(0, 0, 2, 2, 0, 2)` | $P_4$: $20, 01, 13$ | $\emptyset$ | $03, 12, 23$ | 12 | Incomparable $N_B$ on $01$ ($G = \emptyset$) |
| 4 | `(0, 0, 2, 2, 1, 1)` | $P_3$: $20, 01$ | $13, 23$ | $03, 12$ | 12 | Incomparable $N_B$ on $01$ |
| 5 | `(0, 0, 2, 2, 1, 2)` | $P_3$: $20, 01$ | $13$ | $03, 12, 23$ | 24 | Incomparable $N_B$ on $01$ |
| 6 | `(0, 1, 2, 2, 1, 0)` | $2K_2$: $01, 23$ | $02, 13$ | $03, 12$ | 6 | Incomparable $N_B$ on $01$ |
| 7 | `(0, 1, 2, 2, 1, 1)` | $K_2$: $01$ | $02, 13, 23$ | $03, 12$ | 12 | Incomparable $N_B$ on $01$ |
| 8 | `(0, 1, 2, 2, 1, 2)` | $K_2$: $01$ | $02, 13$ | $03, 12, 23$ | 12 | Incomparable $N_B$ on $01$ |
| 9 | `(0, 0, 1, 1, 0, 2)` | $P_4$: $20, 01, 13$ | $03, 12$ | $23$ | 12 | Pure Gallai forcing on $P_4$ |

*Table 1: Complete classification of all $9$ isomorphism types ($105$ labeled graphs) of minimal non-embeddable $4$-vertex RGB complete graphs (`0` = $R$, `1` = $G$, `2` = $B$).*

**Theorem 2 (Infinite Family of Minimal Forbidden RGB Complete Graphs with Forest Red Graph).** *For every integer $k \ge 2$, let $\Omega_{2k+1}$ be the $(2k + 1)$-vertex RGB complete graph on vertex set $\{v_1, v_2, \dots, v_{2k}, w\}$ with:*
- *$R = \{v_1 v_2, v_2 v_3, \dots, v_{2k-1} v_{2k}\}$ (a path $P_{2k}$ plus the isolated vertex $w$, hence a forest and a comparability graph);*
- *$B = \{v_1 w, v_{2k} w\}$ (just two blue edges);*
- *$G = \binom{V}{2} \setminus (R \cup B)$.*

*Then $\Omega_{2k+1}$ is not embeddable in any finite group, whereas every proper induced subgraph $\Omega_{2k+1} - u$ ($u \in V$) is embeddable in a finite abelian group. Consequently, there is no finite forbidden-induced-subgraph characterization of [BCDD24, Question 11.3], even when $R$ is restricted to forests.*

*Proof.* Suppose for contradiction that $(V, \le)$ is a partial order satisfying Corollary 1.1(3) for $\Omega_{2k+1}$. We have $N_B(v_1) = \{w\}$, $N_B(v_{2k}) = \{w\}$, and $N_B(v_j) = \emptyset$ for all $2 \le j \le 2k - 1$. Since $v_1 v_2 \in R$ and $N_B(v_2) = \emptyset \subsetneq \{w\} = N_B(v_1)$, Corollary 1.1(3) forces $v_2 < v_1$. Similarly, $v_{2k-1} v_{2k} \in R$ and $N_B(v_{2k-1}) = \emptyset \subsetneq \{w\} = N_B(v_{2k})$ force $v_{2k-1} < v_{2k}$.

On the induced red path $v_1 - v_2 - \dots - v_{2k}$, consecutive edges must alternate direction in any transitive orientation (if $v_{i-1} < v_i < v_{i+1}$ or $v_{i-1} > v_i > v_{i+1}$, then transitivity would force $v_{i-1} v_{i+1} \in R$, a contradiction). Starting from $v_2 < v_1$, induction on $j = 1, \dots, k - 1$ gives $v_{2j} < v_{2j-1}$ and $v_{2j} < v_{2j+1}$, and hence $v_{2k} < v_{2k-1}$, contradicting $v_{2k-1} < v_{2k}$. Thus $\Omega_{2k+1}$ is not embeddable in any finite group.

Now let $u \in V$ be any vertex, and consider $\Omega_{2k+1} - u$:
- If $u = w$, then $B$ becomes empty; any alternating orientation of the red path $P_{2k}$ satisfies Corollary 1.1(3) vacuously.
- If $u = v_1$, then the sole remaining blue edge is $v_{2k} w$; the alternating orientation of $v_2 - \dots - v_{2k}$ with $v_{2k-1} < v_{2k}$ satisfies $N_B(v_j) = \emptyset \subseteq N_B(v_{j'})$ on all remaining red edges except $v_{2k-1} v_{2k}$, where $v_{2k-1} < v_{2k}$ matches $\emptyset \subsetneq \{w\}$. The case $u = v_{2k}$ is symmetric.
- If $u = v_j$ with $2 \le j \le 2k - 1$, then $R \setminus \{u\}$ splits into two vertex-disjoint red paths: $P' = v_1 - \dots - v_{j-1}$ (possibly a single vertex $v_1$) and $P'' = v_{j+1} - \dots - v_{2k}$ (possibly a single vertex $v_{2k}$). Orient $P'$ alternatingly so that $v_1$ is maximal (if $j \ge 3$, $v_2 < v_1$), and independently orient $P''$ alternatingly so that $v_{2k}$ is maximal (if $j \le 2k - 2$, $v_{2k-1} < v_{2k}$). Since there are no red edges between $P'$ and $P''$, the union is a valid partial order satisfying $x < y \implies N_B(x) \subseteq N_B(y)$ on every remaining red edge.

By Corollary 1.1, every proper induced subgraph $\Omega_{2k+1} - u$ embeds into a finite abelian group. $\square$

---

## 4. Reduction to Partial Transitive Orientation Extension and Polynomial-Time Recognition

By Theorem 1, deciding whether a finite 4-colored complete graph $\Gamma = (V, C_1, C_2, C_3, C_4)$ embeds in a finite group reduces to the *partial transitive orientation extension* problem on $R = (V, C_1)$ with the set $D_0$ of strictly forced arcs determined by the neighborhood inclusions (1). Partial transitive orientation extension on comparability graphs was solved algorithmically by Klavík, Kratochvíl, Krawczyk, and Walczak [KKKW12, Section 2 and Proposition 1] (who gave the Gallai-forcing and transitivity closure criterion in $O((n + m)\Delta)$ time) and sharpened to linear time $O(n + m)$ via modular decomposition by Münch, Rutter, and Stumpf [MRS24, Section 3 and Theorem 3]. Our contribution in this section is the reduction from 3-color and 4-color group embeddability to partial transitive orientation extension on $(R, D_0)$ (Theorem 3); for completeness, we also give a self-contained modular-decomposition proof of the underlying extension characterization (Lemma 4.1, building on [Gal67], [Gol77]).

Let $R = (V, E)$ be an undirected graph on $n = |V|$ vertices, and let $\vec{E} := \{(u, v) : uv \in E\}$ be its set of directed edges. For any $A \subseteq \vec{E}$, write $A^{-1} := \{(v, u) : (u, v) \in A\}$. Recall the *Gallai forcing relation* $\Gamma$ on $\vec{E}$ [Gal67], [Gol77]:
$$(u, v) \mathrel{\Gamma} (u', v') \iff \big(u = u' \text{ and } vv' \notin E\big) \text{ or } \big(v = v' \text{ and } uu' \notin E\big).$$
Let $\Gamma^*$ be the reflexive-transitive closure of $\Gamma$; its equivalence classes are the *Gallai implication classes* of $R$. By Gallai's theorem [Gal67] (see also [Gol77]), $R$ is a comparability graph if and only if $C \cap C^{-1} = \emptyset$ for every implication class $C$ of $R$.

We call a subset $D \subseteq \vec{E}$ *asymmetric* if $D \cap D^{-1} = \emptyset$, *$\Gamma$-closed* if $(u, v) \in D$ and $(u, v) \mathrel{\Gamma} (u', v')$ imply $(u', v') \in D$, and *transitive* if $(u, v), (v, w) \in D$ imply $uw \in E$ and $(u, w) \in D$.

**Lemma 4.1 (Extension of Closed Asymmetric Partial Orientations; cf. [KKKW12, Proposition 1], [MRS24, Section 3]).** *Let $R = (V, E)$ be a finite comparability graph and let $D \subseteq \vec{E}$ be an asymmetric, transitive, $\Gamma$-closed partial orientation of $R$. Then there exists a full transitive orientation $T \subseteq \vec{E}$ of $R$ such that $D \subseteq T$.*

*Proof.* We proceed by strong induction on $|V|$. The base case $|V| \le 1$ is vacuous ($E = \emptyset$). Assume $|V| \ge 2$ and the claim holds for every comparability graph on fewer than $|V|$ vertices. Notice first that for any induced subgraph $R[M]$ on a subset $M \subseteq V$, the restriction $D_M := D \cap (M \times M)$ remains asymmetric, transitive, and $\Gamma$-closed in $R[M]$: asymmetry is inherited directly, transitivity holds because $u, w \in M$ and $(u, w) \in D \implies (u, w) \in D_M$, and $\Gamma$-closure holds because $R[M]$ is an induced subgraph (so edges and non-edges among $u, v, w \in M$ agree with $R$).

Recall that a subset $M \subseteq V$ is a *module* of $R$ if every vertex $x \in V \setminus M$ is either adjacent to all of $M$ or adjacent to none of $M$. By Gallai's modular decomposition theorem [Gal67], one of three mutually exclusive cases holds:

1. *Parallel ($R$ is disconnected).* Let $M_1, \dots, M_k$ ($k \ge 2$) be the connected components of $R$. Each $R[M_i]$ is a comparability graph with $|M_i| < |V|$. By induction, $D_{M_i}$ extends to a transitive orientation $T_i$ of $R[M_i]$. Since no edges join distinct components, $T := \bigcup_{i=1}^k T_i$ is a transitive orientation of $R$ containing $D$.

2. *Series (the complement $\overline{R}$ is disconnected).* Let $M_1, \dots, M_k$ ($k \ge 2$) be the connected components of $\overline{R}$; then $R$ is the complete join of $R[M_1], \dots, R[M_k]$ (every vertex in $M_i$ is adjacent in $R$ to every vertex in $M_j$ for $i \ne j$). Fix distinct indices $i \ne j$. We claim that all directed edges in $M_i \times M_j$ belong to a single Gallai implication class of $R$. Indeed, if $|M_i| \ge 2$, then $\overline{R}[M_i]$ is connected; for any non-edge $uu' \notin E$ inside $M_i$ and any $v \in M_j$, we have $(u, v) \mathrel{\Gamma} (u', v)$, so walking along $\overline{R}[M_i]$ connects $(u, v)$ to $(u'', v)$ in $\Gamma^*$ for all $u, u'' \in M_i$. Symmetrically, walking along $\overline{R}[M_j]$ (when $|M_j| \ge 2$) connects $(u, v)$ to $(u, v')$ for all $v, v' \in M_j$. (If $|M_i| = |M_j| = 1$, $M_i \times M_j$ has size $1$.)

   Because $D$ is $\Gamma$-closed and asymmetric, for each $i \ne j$, $D$ contains either all of $M_i \times M_j$, all of $M_j \times M_i$, or neither. Thus $D$ induces a well-defined directed graph $\overline{D}$ on $\{1, \dots, k\}$ where $(i, j) \in \overline{D} \iff M_i \times M_j \subseteq D$. Moreover, $\overline{D}$ is acyclic: any directed cycle $i_1 \to i_2 \to \dots \to i_\ell \to i_1$ in $\overline{D}$ would lift (choosing any $x_t \in M_{i_t}$) to a directed cycle $x_1 \to x_2 \to \dots \to x_\ell \to x_1$ in $D$, contradicting transitivity and asymmetry of $D$. Hence $\overline{D}$ extends by topological sort to a total order $\pi(1) < \pi(2) < \dots < \pi(k)$ on $\{1, \dots, k\}$. By induction, each $D_{M_i}$ extends to a transitive orientation $T_i$ of $R[M_i]$. Setting
   $$T := \Big(\bigcup_{i=1}^k T_i\Big) \cup \bigcup_{1 \le a < b \le k} (M_{\pi(a)} \times M_{\pi(b)})$$
   gives a full orientation of $R$ containing $D$. It is transitive: any two consecutive arcs $(x, y), (y, z) \in T$ lie either inside a single $M_i$ (handled by $T_i$), between two modules $M_{\pi(a)}$ and $M_{\pi(b)}$ with $a < b$ (yielding $(x, z) \in M_{\pi(a)} \times M_{\pi(b)} \subseteq T$), or across three modules $M_{\pi(a)}, M_{\pi(b)}, M_{\pi(c)}$ with $a < b < c$ (yielding $(x, z) \in M_{\pi(a)} \times M_{\pi(c)} \subseteq T$).

3. *Prime (both $R$ and $\overline{R}$ are connected).* By Gallai's theorem [Gal67], $V$ admits a unique partition into maximal proper modules $M_1, \dots, M_k$ ($k \ge 4$) whose quotient graph $Q := R / \{M_1, \dots, M_k\}$ (where $M_i M_j \in E(Q)$ iff every vertex of $M_i$ is adjacent to every vertex of $M_j$) is a prime comparability graph on $k \ge 4$ vertices (meaning $Q$ has no nontrivial modules). Because $Q$ is prime and $k \ge 4$, Gallai's theorem [Gal67] (see also [Gol77]) implies that $Q$ is uniquely transitively orientable up to reversal, i.e., its directed edges form a single pair of opposite implication classes $\{C_Q, C_Q^{-1}\}$.

   Define the lifted set of inter-module directed edges $C_R := \bigcup_{(M_i, M_j) \in C_Q} (M_i \times M_j)$. We verify that $C_R$ is a single Gallai implication class of $R$. First, no $\Gamma$-step can connect an inter-module arc $(u, v) \in M_i \times M_j$ ($M_i M_j \in E(Q)$) to an intra-module arc $(u, u')$ or $(u', u)$ inside $M_i$ (nor inside $M_j$), because $M_i$ is a module and hence $v \in M_j$ is adjacent to every $u' \in M_i$ (so $vu' \notin E$ never occurs). Second, every forcing step $(M_a, M_b) \mathrel{\Gamma_Q} (M_c, M_b)$ (with $M_a M_c \notin E(Q)$) lifts directly to $(u, v) \mathrel{\Gamma} (w, v)$ for all $u \in M_a$, $v \in M_b$, $w \in M_c$, and simultaneously connects $(u, v) \mathrel{\Gamma} (w, v) \mathrel{\Gamma} (u', v)$ for all $u, u' \in M_a$. Similarly, every forcing step $(M_a, M_b) \mathrel{\Gamma_Q} (M_a, M_d)$ (with $M_b M_d \notin E(Q)$) connects $(u, v) \mathrel{\Gamma} (u, z) \mathrel{\Gamma} (u, v')$ for all $v, v' \in M_b$. Because $Q$ is prime on $k \ge 4$ vertices, no vertex $M_i$ is universal or isolated in $Q$, and $Q$ is not a star $K_{1, k-1}$ (which would have an independent-set module of size $k - 1 \ge 3$); hence for every edge $(M_i, M_j) \in C_Q$, the single implication class $C_Q$ contains an edge not incident to $M_i$ and an edge not incident to $M_j$. Following $\Gamma_Q$-forcing chains in $C_Q$ from $(M_i, M_j)$ to an edge leaving $M_i$ and to an edge leaving $M_j$ connects any $(u, v) \in M_i \times M_j$ to $(u', v)$ and $(u, v')$ inside $\Gamma^*$; therefore $C_R$ is a single $\Gamma^*$-class of $R$ (and $C_R \cap C_R^{-1} = \emptyset$).

   Since $D$ is $\Gamma$-closed and asymmetric, $D$ cannot intersect both $C_R$ and $C_R^{-1}$; if $D$ intersects $C_R^{-1}$, set $C^* := C_R^{-1}$ and $C_Q^* := C_Q^{-1}$, and otherwise set $C^* := C_R$ and $C_Q^* := C_Q$. Then $D \cap (C_R \cup C_R^{-1}) \subseteq C^*$. By induction, each $D_{M_i}$ extends to a transitive orientation $T_i$ of $R[M_i]$. Setting $T := C^* \cup \bigcup_{i=1}^k T_i$ yields a full orientation of $R$ containing $D$. To check transitivity, let $(x, y), (y, z) \in T$:
   - If $x, y, z$ lie in a single module $M_i$, then $xz \in E$ and $(x, z) \in T_i \subseteq T$ by transitivity of $T_i$.
   - If $x, y \in M_i$ and $z \in M_j$ ($j \ne i$), then $(y, z) \in C^*$ implies $(M_i, M_j) \in C_Q^*$, so because $M_i$ is a module we have $xz \in E$ and $(x, z) \in M_i \times M_j \subseteq C^* \subseteq T$; symmetrically if $x \in M_j$ and $y, z \in M_i$. The case $x, z \in M_i, y \in M_j$ cannot occur because $(x, y) \in C^*$ and $(y, z) \in C^*$ would put both $(M_i, M_j)$ and $(M_j, M_i)$ in $C_Q^*$, contradicting asymmetry of $C_Q^*$.
   - If $x \in M_a, y \in M_b, z \in M_c$ with $a, b, c$ pairwise distinct, then $(M_a, M_b), (M_b, M_c) \in C_Q^*$; since $C_Q^*$ is a transitive orientation of $Q$, we have $M_a M_c \in E(Q)$ and $(M_a, M_c) \in C_Q^*$, whence $xz \in E$ and $(x, z) \in M_a \times M_c \subseteq C^* \subseteq T$. $\square$

**Theorem 3 (Deterministic $O(n^3)$ Recognition and Polynomial-Time Constructive Embedding).** *Let $\Gamma = (V, C_1, C_2, C_3, C_4)$ be a finite 4-colored complete graph on $n = |V|$ vertices, and let $R = (V, C_1)$. Define the set of strictly forced directed edges*
$$D_0 := \big\{(x, y) \in \vec{C}_1 : N_{34}(x) \subseteq N_{34}(y),\; N_4(x) \subseteq N_4(y),\text{ and } \big(N_{34}(x) \ne N_{34}(y) \text{ or } N_4(x) \ne N_4(y)\big)\big\}.$$
*Then $\Gamma$ is embeddable in a finite group (equivalently, a finite nilpotent group of class at most $2$, or finite abelian if $C_4 = \emptyset$) if and only if:*
1. *$R$ is a comparability graph;*
2. *for every edge $xy \in C_1$, either ($N_{34}(x) \subseteq N_{34}(y)$ and $N_4(x) \subseteq N_4(y)$) or ($N_{34}(y) \subseteq N_{34}(x)$ and $N_4(y) \subseteq N_4(x)$); and*
3. *the closure $D^*$ of $D_0$ under Gallai forcing $\Gamma$ and transitivity is asymmetric ($D^* \cap (D^*)^{-1} = \emptyset$) and contains no transitive pair $(u, w)$ with $uw \notin C_1$.*

*Conditions (1)–(3) can be decided—and, when satisfied, a full valid partial order $(V, \le)$ and an explicit coordinate description of the finite-group embedding (2) constructed—in deterministic $O(n^3)$ time by feeding $(R, D_0)$ to the linear-time partial transitive orientation algorithm of [MRS24, Theorem 3] (or via the self-contained $O(n^3)$ closure recognition [KKKW12, Proposition 1] plus $O(n^5)$ iterated greedy closure extension implemented in the verifier).*

*Proof.* *Necessity:* If $\Gamma$ embeds in a finite group, Theorem 1 gives a transitive orientation $T$ of $R$ satisfying (1). Thus $R$ is a comparability graph (condition 1), every $xy \in C_1$ admits its orientation in $T$ (condition 2), and every arc of $D_0$ is uniquely forced to belong to $T$ (since its reverse violates (1)). Because $T$ is transitive and asymmetric, $T$ is also $\Gamma$-closed (if $(u, v) \in T$ and $vw \in C_1$ with $uw \notin C_1$, then $(v, w) \in T$ would force $uw \in C_1$ by transitivity, so $(w, v) \in T$; symmetrically for $(u, w)$). Hence $D^* \subseteq T$, which forces condition 3.

*Sufficiency:* Assume (1)–(3). Then $D^*$ is an asymmetric, transitive, $\Gamma$-closed partial orientation of the comparability graph $R$, so by Lemma 4.1 (or [KKKW12, Proposition 1]) there exists a full transitive orientation $T \supseteq D^*$ of $R$. Let $(V, \le)$ be the partial order defined by $x < y \iff (x, y) \in T$. Then (H1) holds by construction. For any $(x, y) \in T$: if $N_{34}(x) = N_{34}(y)$ and $N_4(x) = N_4(y)$, then (1) holds trivially; otherwise, by condition 2, exactly one of $(x, y)$ or $(y, x)$ satisfies (1), and that unique valid direction belongs to $D_0 \subseteq D^* \subseteq T$, so $(x, y)$ must be the valid direction. Thus $(V, \le)$ satisfies (1), hence (H1)–(H3), and Theorem 1 embeds $\Gamma$ into the finite group (2).

*Complexity and constructive extension:* Computing $N_{34}(x)$ and $N_4(x)$, checking condition (2), and building $D_0$ take $O(n^3)$ time. Applying the linear-time modular-decomposition algorithm of Münch, Rutter, and Stumpf [MRS24, Theorem 3] to $(R, D_0)$ decides whether $D_0$ extends to a full transitive orientation of $R$ (simultaneously checking conditions (1) and (3)) and outputs a valid full transitive orientation $T \supseteq D_0$ in $O(n + |C_1|) = O(n^2)$ time. Alternatively, without invoking modular decomposition, checking comparability of $R$ via Gallai implication classes (assigning a single integer class ID per directed edge in an $n \times n$ array) takes $O(n^3)$ time [Gol77], computing $D^*$ via a FIFO queue that pops each directed edge $(u, v)$ at most once and scans the $n - 2$ third vertices $w$ for both $\Gamma$-forcing and transitivity takes $O(n^3)$ time (matching [KKKW12, Section 2]), and extending $D := D^*$ to a full transitive orientation $T \supseteq D^*$ greedily—while an unoriented edge $uv \in C_1$ remains, replacing $D$ by the $O(n^3)$ closure of $D \cup \{(u, v)\}$ if consistent and otherwise by the closure of $D \cup \{(v, u)\}$, which is guaranteed to succeed at every step by Lemma 4.1—takes at most $|C_1| \le \binom{n}{2}$ steps, hence $O(n^5)$ time (as implemented in `src/verify_rgb_embed.py`). Finally, given $T$, generating the $M = |V| + |C_3| + |C_4| \le n + \binom{n}{2} = O(n^2)$ distinct odd primes via the Sieve of Eratosthenes up to $O(n^2 \log n)$ takes $O(n^2 \log n \log\log n) = o(n^3)$ time, and emitting the $n M = O(n^3)$ constant-size coordinate entries of $\phi$ in (2) from $T$ takes $O(n^3)$ time. $\square$

---

## 5. Computational Verification Summary

The self-contained exact integer verifier `src/verify_rgb_embed.py` (invoked by `./verify.sh` using only Python's standard `itertools` and `sys` modules, with zero floating-point operations, zero `assert` statements, verified identical output under `python3 -I -B` and `python3 -I -B -O`, and SHA-256 verification via `CHECKSUMS.sha256` covering the five other release files `LICENSE`, `PAPER.md`, `README.md`, `src/verify_rgb_embed.py`, and `verify.sh`) independently checks:

1. **Heisenberg axioms and Question 11.3 green counterexample:** Verifies identity, explicit inverses, exponent $s$, centrality of $(0, 0, 1)$, commutator inclusion $[x, y] \in \langle (0, 0, 1) \rangle$ over all pairs, $[\alpha, \beta] = (0, 0, 1)$, and associativity (exhaustively over all $27^3 = 19{,}683$ triples for $\operatorname{Heis}(3)$, and over all $27$ generator triples plus a deterministic $15$-element sample for $\operatorname{Heis}(5)$), and verifies directly in $\mathbb{Z}/6\mathbb{Z}$ that $\{2, 3\}$ realizes $K_2$ with a single green edge (refuting necessity of the second condition in [BCDD24, Question 11.3]).
2. **Exhaustive 3-color (Question 11.3) checks for $n = 3, 4, 5$:**
   - $n = 3$ (all $27$ labeled graphs): $27/27$ embeddable, $0$ mismatches between brute-force partial-order search and the $O(n^3)$ Gallai + transitivity closure algorithm, and $27/27$ concrete finite abelian group embeddings constructed and verified edge-by-edge via Lemma 2.1.
   - $n = 4$ (all $729$ labeled graphs): $624/729$ embeddable (all $624$ concrete finite abelian group embeddings constructed and verified edge-by-edge), $105$ non-embeddable, $0$ Gallai mismatches, and exact verification of all $9$ canonical isomorphism types and their labeled multiplicities in Table 1 (including the $2$ green-free obstructions and comparability of $R$ for all $9$).
   - $n = 5$ (all $59{,}049$ labeled graphs): $30{,}690$ embeddable, $28{,}359$ non-embeddable, and $0$ mismatches between brute-force partial-order search and the $O(n^3)$ Gallai + transitivity closure algorithm.
3. **Exhaustive 4-color Cameron hierarchy checks (Theorem 1) for $n = 3, 4$:**
   - $n = 3$ (all $64$ labeled graphs): $64/64$ embeddable, $0$ Gallai mismatches, and all $64$ concrete finite nilpotent class-$\le 2$ (Heisenberg-product) embeddings constructed and verified edge-by-edge via Lemma 2.1.
   - $n = 4$ (all $4{,}096$ labeled graphs): $3{,}166$ embeddable, $930$ non-embeddable, $0$ Gallai mismatches, and all $3{,}166$ concrete finite nilpotent class-$\le 2$ embeddings constructed and verified edge-by-edge.
4. **Infinite minimal-forbidden family $\Omega_{2k+1}$ (Theorem 2) for $k = 2, 3, 4, 5, 6$:** Verifies $\Omega_{2k+1}$ is non-embeddable (by $O(n^3)$ Gallai closure for $k \le 6$ and also by brute-force poset search for $k \le 4$), and verifies that all $n = 2k + 1$ single-vertex deletions $\Omega_{2k+1} - u$ are embeddable with concrete finite abelian group embeddings constructed and verified edge-by-edge for all $k \in \{2, 3, 4, 5, 6\}$ (which implies embeddability of every proper induced subgraph by heredity).

---

## References

- **[AACNS17]** G. Aalipour, S. Akbari, P. J. Cameron, R. Nikandish, and F. Shaveisi, *On the structure of the power graph and the enhanced power graph of a group*, Electron. J. Combin. **24**(3) (2017), P3.16. DOI: `10.37236/6497`.
- **[AOS12]** F. Ardila, M. Owen, and S. Sullivant, *Geodesics in $\operatorname{CAT}(0)$ cubical complexes*, Adv. in Appl. Math. **48**(1) (2012), 142–163. DOI: `10.1016/j.aam.2011.06.004` (arXiv:1101.2428).
- **[BCDD24]** S. Biswas, P. J. Cameron, A. Das, and H. K. Dey, *On the difference of the enhanced power graph and the power graph of a finite group*, J. Combin. Theory Ser. A **208** (2024), 105932. DOI: `10.1016/j.jcta.2024.105932` (arXiv:2206.12422).
- **[Cam22]** P. J. Cameron, *Graphs defined on groups*, Int. J. Group Theory **11**(2) (2022), 53–107. DOI: `10.22108/ijgt.2021.127679.1681` (arXiv:2102.11177).
- **[Gal67]** T. Gallai, *Transitiv orientierbare Graphen*, Acta Math. Acad. Sci. Hungar. **18**(1–2) (1967), 25–66. DOI: `10.1007/bf02020961`.
- **[Gol77]** M. C. Golumbic, *The complexity of comparability graph recognition and coloring*, Computing **18**(3) (1977), 199–208. DOI: `10.1007/bf02253207`.
- **[KKKW12]** P. Klavík, J. Kratochvíl, T. Krawczyk, and B. Walczak, *Extending partial representations of function graphs and permutation graphs*, in Algorithms — ESA 2012, Lecture Notes in Comput. Sci. **7501**, Springer, 2012, pp. 671–682. DOI: `10.1007/978-3-642-33090-2_58` (arXiv:1204.6391).
- **[Man26]** P. Manna, *Claw-free difference graphs of finite groups*, arXiv:2611.27414 (2026).
- **[MRS24]** M. Münch, I. Rutter, and P. Stumpf, *Partial and simultaneous transitive orientations via modular decompositions*, Algorithmica **86**(4) (2024), 1263–1292. DOI: `10.1007/s00453-023-01188-y` (arXiv:2209.13175).
