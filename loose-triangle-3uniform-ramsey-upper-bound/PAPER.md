# A Sub-$3k$ Upper Bound for the Multicolor Ramsey Number of the $3$-Uniform Loose Triangle

**Author:** Omar (2026)

## Abstract

Let $C_3^3$ denote the $3$-uniform loose triangle (linear $3$-cycle), consisting of three edges $\{v_1, v_2, w_3\}$, $\{v_2, v_3, w_1\}$, $\{v_3, v_1, w_2\}$ on six distinct vertices, and let $R_k(C_3^3)$ denote its $k$-color Ramsey number. Gyárfás and Raeisi (*Electron. J. Combin.* **19**(2) 2012, #P30) established $k + 5 \le R_k(C_3^3) \le 3k$ for all $k \ge 3$ ($R_3(C_3^3) = 8$), and improving the general upper bound below $3k$ was highlighted as open by Bohman and Zhu (*SIAM J. Discrete Math.* **37**(3) 2023, §5) and in Radziszowski's Dynamic Survey DS1 (rev. #18, §7.2.2(a)).

We prove the first general asymptotic upper bound strictly below $3k$:
$$R_k(C_3^3) \le (c^* + o(1)) k,$$
where $x_0^*$ is the unique real root in $(\frac{3}{4}, 1)$ of
$$c(x_0)^3 + x_0 \big(c(x_0) - 1\big)^3 = 3 c(x_0)^2, \qquad c(x_0) := 3(1 - x_0 + x_0^2),$$
satisfying $x_0^* \in (0.8111871, 0.8111872)$ and $c^* = c(x_0^*) \in (2.5405122, 2.5405123)$. In particular, $R_k(C_3^3) \le \lfloor 2.541 k \rfloor$ (and in fact $R_k(C_3^3) \le \lfloor 2.540513 k \rfloor$) for all sufficiently large $k$.

The proof introduces a **Master Directed-Shadow Theorem** (Theorem 1): partitioning a $C_3^3$-free $3$-graph $\mathcal{H}$ on $N$ vertices into light edges (bounded by $o(N^2)$ uniformly via the Ruzsa–Szemerédi triangle removal lemma) and heavy edges containing pairs of codegree at least $4$, we construct an exact simple digraph $D^*$ on $V(\mathcal{H})$ with $|E(D^*)| = 2 |\mathcal{H}_{\mathrm{heavy}}|$ (zero collisions) whose every directed $3$-cycle lies inside a single vertex link $L_{\mathcal{H}}(a)$. As consequences we obtain:

1. **Sharp Sub-Star Turán Threshold (Corollary 1b):** Every $C_3^3$-free $3$-graph $\mathcal{H}$ on $N$ vertices with $\Delta_1(\mathcal{H}) = o(N^2)$ satisfies $|\mathcal{H}| \le (\frac{1}{4} + o(1)) N^2$, asymptotically sharp via the transitive-tournament matching system $F_T$ of Frankl, Füredi, Goorevitch, Holzman, and Simonyi (*Electron. J. Combin.* **33**(2) 2026, #P2.34, Corollary 9).
2. **Closed-Form Degree-Turán Stability (Theorem 2, without digraph removal):** Writing $d := \max_{v \in V} |E(S_2^{(v)})| = |E(S_2^{(y)})|$ and $x := \sqrt{2d}/N \in [0, 1]$, we prove $|\mathcal{H}_{\mathrm{heavy}}| \le \Phi(x) N^2 + \frac{7}{2} N$ for all $x \in [0, 1]$, where $\Phi(x) := \frac{13}{32}$ on $[0, \frac{3}{4}]$ and $\Phi(x) := \frac{1 - x + x^2}{2}$ on $[\frac{3}{4}, 1]$, together with the star-deletion bound $|\mathcal{H}_{\mathrm{heavy}} \setminus \mathcal{H}_y| \le \frac{1 - x}{2} N^2 + \frac{1}{2} N$ for all $x \in [\frac{1}{4}, 1]$.
3. **Sub-$3k$ Ramsey Bound (Theorem 3):** Deleting one center per high-degree color and optimizing a single-weight linear combination of global and residual edge counts yields $R_k(C_3^3) \le (c^* + o(1)) k$ via exact concavity of the resulting piecewise cubic margin.

Finite-$N$ structural properties (Lemma 1, Observation 2.1, Theorem 1, Corollary 1a, and Theorem 2) across $68$ structured and deterministically seeded greedy $C_3^3$-free $3$-graphs, the sharpness witness $F_T$ for $6 \le N \le 18$, the polynomial and Euclidean-division identities of Theorem 2, and the rational root-bracketing and concavity certificates of Theorem 3 are independently verified in exact integer and rational arithmetic by `src/verify_loose_triangle_ramsey.py`.

---

## 1. Introduction and Prior Art

A $3$-uniform hypergraph ($3$-graph) $\mathcal{H} = (V, E)$ consists of a finite vertex set $V$ of size $N$ and a family $E \subseteq \binom{V}{3}$ of triples. The *$3$-uniform loose triangle* (or linear $3$-cycle) $C_3^3$ is the $3$-graph on six distinct vertices $\{v_1, v_2, v_3, w_1, w_2, w_3\}$ with the three edges
$$\{v_1, v_2, w_3\}, \qquad \{v_2, v_3, w_1\}, \qquad \{v_3, v_1, w_2\}.$$
Equivalently, three edges $e_1, e_2, e_3 \in \binom{V}{3}$ form a copy of $C_3^3$ if and only if $|e_1 \cap e_2| = |e_2 \cap e_3| = |e_3 \cap e_1| = 1$ and $e_1 \cap e_2 \cap e_3 = \emptyset$. For $k \ge 1$, the *$k$-color Ramsey number* $R_k(C_3^3)$ is the smallest positive integer $N$ such that every $k$-coloring of $\binom{[N]}{3}$ contains a monochromatic copy of $C_3^3$.

### Extremal Background
Frankl and Füredi [FF87, Theorem 3.3] proved that for all sufficiently large $N$, the Turán number of $C_3^3$ is $\operatorname{ex}(N, C_3^3) = \binom{N - 1}{2}$, uniquely attained by the full star $\mathcal{S}_y := \{e \in \binom{V}{3} : y \in e\}$. Csákány and Kahn [CK99] extended the exact extremal bound $\operatorname{ex}(N, C_3^3) = \binom{N - 1}{2}$ to all $N \ge 6$ [CK99, Theorem 1.5] and proved uniqueness of the full star for all $N \ge 8$ [CK99, Theorem 4.2] (at $N = 6$, for example, $K_5^{(3)}$ plus an isolated vertex also has $\binom{5}{2} = 10$ edges, and non-star extremal families also exist at $N = 7$).

More recently, Frankl, Füredi, Goorevitch, Holzman, and Simonyi [FFGHS26] systematically studied the extremal numbers for all forbidden subsets of the four $3$-uniform triangle configurations $A, B, C, D$, where configuration $A$ is precisely $C_3^3$. In particular, they constructed the *transitive-tournament matching system* $F_T$ [FFGHS26, §6.1] on $N$ vertices, which partitions $[N]$ into $m = \lfloor N/2 \rfloor$ disjoint pairs $A_1, \dots, A_m$ (plus one unmatched vertex $z$ when $N$ is odd) and takes all triples $A_i \cup \{v\}$ for $1 \le i < j \le m$ and $v \in A_j$ (plus $A_i \cup \{z\}$ when $N$ is odd). They proved $\operatorname{ex}(N, ACD) = \lfloor (N - 1)^2 / 4 \rfloor$, uniquely attained by $F_T$ [FFGHS26, Corollary 9], as well as exact non-star extremal theorems for $\operatorname{ex}(N, AD)$ [FFGHS26, Theorem 10] and $\operatorname{ex}(N, AC)$ [FFGHS26, Theorem 13]. Their method of tracking own pairs and ruling out cyclic triangles in an auxiliary tournament [FFGHS26, Theorem 8 & Corollary 9], together with the color-digraph approach of Bohman and Zhu [BZ23, §§2.2, 3.2], provides direct methodological precedent for the directed-shadow digraph $D^*$ constructed in Section 3.

### Multicolor Ramsey Background
Gyárfás and Raeisi [GR12, Proposition 13 and the remark immediately following it] established $R_3(C_3^3) = 8$ and the general bounds
$$k + 5 \le R_k(C_3^3) \le 3k \qquad (k \ge 3),$$
where Proposition 13 gives $R_k(C_3^3) \le 3k + 1$ from $\operatorname{ex}(N, C_3^3) = \binom{N - 1}{2}$ and the subsequent remark lowers this to $3k$ for all $k \ge 3$ using the uniqueness of the full star for $N = 3k \ge 9 \ge 8$ [CK99, Theorem 4.2]. This exact range $k + 5 \le R_k(C_3^3) \le 3k$ ($k \ge 4$) is recorded in Radziszowski's Dynamic Survey DS1 [Rad26, §7.2.2(a)] and restated as an open problem by Bohman and Zhu [BZ23, §5], who improved the multicolor Ramsey numbers of the $3$-edge loose path $P_3^3$ and messy path $M_3$ to $1.546 k$ and $1.6 k$ (respectively) for large $k$, while remarking that their one-directional digraph methods do not directly transfer to $C_3^3$.

For small $k$ and lower bounds, an unreviewed computational manuscript by Canli (Quantavane) [Can26] reports exact values $R_4(C_3^3) = 9$ and $R_5(C_3^3) = 11$ together with a lower bound $R_k(C_3^3) \ge k + 6 + \lfloor \log_2(k/9) \rfloor$ for $k \ge 9$, while explicitly leaving $12 \le R_6(C_3^3) \le 18$ and $3k$ as the best known general upper bound. We make no claim on lower bounds or exact small values; our contribution is the first general asymptotic upper bound strictly below $3k$, together with the underlying directed-shadow and degree-Turán stability theorems.

---

## 2. Preliminaries: Heavy Pairs and Uniform Light-Edge Removal

Let $\mathcal{H} \subseteq \binom{V}{3}$ be a $C_3^3$-free $3$-graph on $N = |V|$ vertices. For a vertex $v \in V$, its *star* is $\mathcal{H}_v := \{e \in \mathcal{H} : v \in e\}$, its *link graph* is $L_{\mathcal{H}}(v) := \{\{x, y\} \in \binom{V \setminus \{v\}}{2} : \{v, x, y\} \in \mathcal{H}\}$, and its *vertex degree* is $d_{\mathcal{H}}(v) := |\mathcal{H}_v| = |E(L_{\mathcal{H}}(v))|$, with $\Delta_1(\mathcal{H}) := \max_{v \in V} d_{\mathcal{H}}(v)$. For an unordered pair $xy \in \binom{V}{2}$, its *codegree* is $\operatorname{codeg}_{\mathcal{H}}(x, y) := |N_{\mathcal{H}}(x, y)|$, where $N_{\mathcal{H}}(x, y) := \{z \in V \setminus \{x, y\} : \{x, y, z\} \in \mathcal{H}\}$.

Define the *heavy-pair graph* $G_4 = G_4(\mathcal{H})$ on vertex set $V$ by
$$E(G_4) := \left\{ xy \in \binom{V}{2} : \operatorname{codeg}_{\mathcal{H}}(x, y) \ge 4 \right\}.$$
For each $v \in V$, write $H_v := N_{G_4}(v) = \{u \in V : vu \in E(G_4)\}$.

### Lemma 1 (High-Degree Link Lemma)
*Let $\mathcal{H}$ be a $C_3^3$-free $3$-graph on $V$. For every $v \in V$ and every edge $e \in \mathcal{H}$ with $v \notin e$, we have $|e \cap H_v| \le 1$.*

**Proof.** Suppose for contradiction that $e = \{a, b, c\} \in \mathcal{H}$ satisfies $v \notin e$ and $a, b \in H_v$. Then $va, vb \in E(G_4)$, so $|N_{\mathcal{H}}(v, a)| \ge 4$ and $|N_{\mathcal{H}}(v, b)| \ge 4$. Choose $x \in N_{\mathcal{H}}(v, a) \setminus \{b, c\}$ (possible since $4 - 2 \ge 1$), and then choose $y \in N_{\mathcal{H}}(v, b) \setminus \{a, c, x\}$ (possible since $4 - 3 \ge 1$). Since $v \notin \{a, b, c\}$, $x \notin \{v, a, b, c\}$, and $y \notin \{v, a, b, c, x\}$, the six vertices $v, a, b, c, x, y$ are pairwise distinct, and the three edges $\{v, a, x\}, \{v, b, y\}, \{a, b, c\} \in \mathcal{H}$ form a copy of $C_3^3$, contradiction. $\square$

### Immediate Consequences of Lemma 1
1. **($G_4$ is triangle-free.)** If $vab$ were a triangle in $G_4$, then $a, b \in H_v$ and $|N_{\mathcal{H}}(a, b)| \ge 4$, so there exists $c \in N_{\mathcal{H}}(a, b) \setminus \{v\}$. Then $e = \{a, b, c\} \in \mathcal{H}$ has $v \notin e$ and $\{a, b\} \subseteq e \cap H_v$, contradicting Lemma 1.
2. **($P_4$ Disjointness.)** If $a - b - c - d$ is a $4$-vertex path in $G_4$ (distinct vertices $a, b, c, d$ with $ab, bc, cd \in E(G_4)$), then
   $$\big(N_{\mathcal{H}}(a, b) \setminus \{c, d\}\big) \cap \big(N_{\mathcal{H}}(c, d) \setminus \{a, b\}\big) = \emptyset.$$
   Indeed, if $w$ lay in this intersection, then $w \notin \{a, b, c, d\}$; since $bc \in E(G_4)$, we may pick $x \in N_{\mathcal{H}}(b, c) \setminus \{a, d, w\}$ ($4 - 3 \ge 1$), and then $\{a, b, w\}, \{b, c, x\}, \{c, d, w\} \in \mathcal{H}$ form a copy of $C_3^3$ on the six distinct vertices $\{a, b, c, d, w, x\}$, contradiction.

### Edge Partition and Uniqueness of Base Pairs
Because $G_4$ is triangle-free, every edge $e \in \mathcal{H}$ contains $0$, $1$, or $2$ pairs from $E(G_4)$. Partition $\mathcal{H}$ accordingly:
$$\mathcal{H} = \mathcal{H}_{\mathrm{light}} \sqcup \mathcal{H}^{(1)} \sqcup \mathcal{H}^{(2)}, \qquad \mathcal{H}^{(j)} := \left\{ e \in \mathcal{H} : \left|\binom{e}{2} \cap E(G_4)\right| = j \right\},$$
and set $\mathcal{H}_{\mathrm{heavy}} := \mathcal{H}^{(1)} \sqcup \mathcal{H}^{(2)}$.

For each triple $e = \{a, b, c\} \in \mathcal{H}^{(2)}$ with heavy pairs $ab, ac \in E(G_4)$ and non-heavy pair $bc \notin E(G_4)$, call $a$ the *center* of $e$ and $bc$ its *base*.

**Observation 2.1 (Own-Pair Property of $\mathcal{H}^{(2)}$ Bases).** *If $e = \{a, b, c\} \in \mathcal{H}^{(2)}$ has center $a$ and base $bc$, then $\operatorname{codeg}_{\mathcal{H}}(b, c) = 1$.*

**Proof.** Since $ab, ac \in E(G_4)$, we have $b, c \in H_a$. Any other triple $e' = \{a', b, c\} \in \mathcal{H}$ ($a' \ne a$) satisfies $a \notin e'$ and $\{b, c\} \subseteq e' \cap H_a$, contradicting Lemma 1. $\square$

For each $a \in V$, define the *base graph*
$$S_2^{(a)} := \left\{ bc \in \binom{H_a}{2} : \{a, b, c\} \in \mathcal{H}^{(2)} \text{ with center } a \right\}, \qquad S_2 := \bigsqcup_{a \in V} S_2^{(a)}.$$
By Observation 2.1, the graphs $S_2^{(a)}$ ($a \in V$) are pairwise edge-disjoint, $S_2$ is a simple graph on $V$ with $|E(S_2)| = |\mathcal{H}^{(2)}|$, and every edge $bc \in E(S_2)$ satisfies $bc \notin E(G_4)$ and lies in no triple of $\mathcal{H}^{(1)} \cup \mathcal{H}_{\mathrm{light}}$.

### Lemma 2 (Uniform Light-Edge Lemma)
*For every $\eta > 0$, there exists $N_0(\eta) \in \mathbb{Z}_{\ge 1}$ (depending only on $\eta$) such that every $C_3^3$-free $3$-graph $\mathcal{H}$ on $N \ge N_0(\eta)$ vertices satisfies $|\mathcal{H}_{\mathrm{light}}| \le \eta N^2$.*

**Proof.** Let $G_{\mathrm{light}} := \partial \mathcal{H}_{\mathrm{light}}$ be the shadow graph of $\mathcal{H}_{\mathrm{light}}$ on $V$. Every pair in $G_{\mathrm{light}}$ lies outside $E(G_4)$, so $\operatorname{codeg}_{\mathcal{H}_{\mathrm{light}}}(x, y) \le 3$ for all $xy \in E(G_{\mathrm{light}})$. Summing codegrees gives $3 |\mathcal{H}_{\mathrm{light}}| \le 3 \binom{N}{2}$, whence $|\mathcal{H}_{\mathrm{light}}| \le \binom{N}{2} < \frac{1}{2} N^2$.

Every triple $e \in \mathcal{H}_{\mathrm{light}}$ induces a triangle in $G_{\mathrm{light}}$. Conversely, let $T = \{x, y, z\}$ be any triangle in $G_{\mathrm{light}}$ that is not itself a triple in $\mathcal{H}_{\mathrm{light}}$. Then there exist $e_1 = \{x, y, w_1\}, e_2 = \{y, z, w_2\}, e_3 = \{z, x, w_3\} \in \mathcal{H}_{\mathrm{light}}$ with $w_1 \ne z$, $w_2 \ne x$, $w_3 \ne y$. Because $\mathcal{H}$ is $C_3^3$-free, $w_1, w_2, w_3$ cannot be pairwise distinct; thus at least two coincide, say $w_1 = w_2 = w$, so $e_1 = \{x, y, w\}$ and $e_2 = \{y, z, w\}$ share the pair $\{y, w\}$. Choosing $e_1 \in \mathcal{H}_{\mathrm{light}}$, one of its $3$ pairs $\{y, w\} \subset e_1$, and a distinct triple $e_2 = \{y, w, z\} \in \mathcal{H}_{\mathrm{light}}$ (at most $\operatorname{codeg}_{\mathcal{H}_{\mathrm{light}}}(y, w) - 1 \le 2$ choices) shows that $G_{\mathrm{light}}$ has at most $3 \cdot 2 \cdot |\mathcal{H}_{\mathrm{light}}| = 6 |\mathcal{H}_{\mathrm{light}}|$ non-edge triangles, and hence at most $7 |\mathcal{H}_{\mathrm{light}}| < \frac{7}{2} N^2$ triangles in total.

By the graph triangle removal lemma of Ruzsa and Szemerédi [RS78], there exists $\delta(\eta) > 0$ (depending only on $\eta$) such that any $N$-vertex graph with at most $\delta(\eta) N^3$ triangles can be made triangle-free by deleting at most $\frac{\eta}{3} N^2$ edges. Set $N_0(\eta) := \lceil \frac{7}{2 \delta(\eta)} \rceil$. For all $N \ge N_0(\eta)$, $G_{\mathrm{light}}$ has fewer than $\frac{7}{2} N^2 \le \delta(\eta) N^3$ triangles, so some set $F \subseteq E(G_{\mathrm{light}})$ of size $|F| \le \frac{\eta}{3} N^2$ hits every triangle in $G_{\mathrm{light}}$, and in particular every triple of $\mathcal{H}_{\mathrm{light}}$. Since each pair in $F$ lies in at most $3$ triples of $\mathcal{H}_{\mathrm{light}}$, we obtain $|\mathcal{H}_{\mathrm{light}}| \le 3 |F| \le \eta N^2$. $\square$

---

## 3. Master Directed-Shadow Theorem and Sub-Star Turán Bound

We now encode every triple of $\mathcal{H}_{\mathrm{heavy}} = \mathcal{H}^{(1)} \sqcup \mathcal{H}^{(2)}$ into exactly two directed arcs of a simple digraph $D^*$ on $V$ (allowing opposite arcs $(x \to y)$ and $(y \to x)$, but no self-loops or parallel arcs).

For each triple $e = \{u, v, w\} \in \mathcal{H}^{(1)}$ with unique heavy pair $uv \in E(G_4)$ ($uw, vw \notin E(G_4)$), we associate the two *raw arcs* $(u \to w)$ and $(v \to w)$. For any ordered pair $(x, y) \in V^2$ ($x \ne y$), let $m(x \to y)$ denote the number of triples $e' = \{x, z, y\} \in \mathcal{H}^{(1)}$ with heavy pair $xz \in E(G_4)$ that generate the raw arc $(x \to y)$. Notice that $m(x \to y) \le \operatorname{codeg}_{\mathcal{H}}(x, y) \le 3$ whenever $m(x \to y) \ge 1$ (since $xy \notin E(G_4)$).

### Construction of the Directed-Shadow Digraph $D^*$
Partition $\mathcal{H}^{(1)} = \mathcal{H}^{(1A)} \sqcup \mathcal{H}^{(1B)}$ as follows. For each $e = \{u, v, w\} \in \mathcal{H}^{(1)}$ with heavy pair $uv \in E(G_4)$:
- **Type `S2`:** Each $e = \{a, b, c\} \in \mathcal{H}^{(2)}$ (center $a$, base $bc \in E(S_2^{(a)})$) contributes the two opposite arcs $(b \to c)$ and $(c \to b)$ to $D^*$. Denote the resulting symmetric subdigraph by $\vec{S}_2$ ($|E(\vec{S}_2)| = 2 |E(S_2)|$).
- **Type `H1A`:** If $m(u \to w) = m(v \to w) = 1$, put $e \in \mathcal{H}^{(1A)}$ and add the two raw arcs $(u \to w)$ and $(v \to w)$ to $D^*$.
- **Type `H1B`:** If $\max(m(u \to w), m(v \to w)) \ge 2$, put $e \in \mathcal{H}^{(1B)}$. Relabeling $u, v$ so that $m(u \to w) \ge 2$ (which forces $m(v \to w) = 1$, proved below), add the real arc $(v \to w)$ (`H1B_real`) and the **phantom arc** $(w \to v)$ (`H1B_ph`) to $D^*$.

### Theorem 1 (Master Directed-Shadow Theorem)
*Let $\mathcal{H}$ be a $C_3^3$-free $3$-graph on $V$. Then the directed-shadow digraph $D^*$ is well-defined and simple (zero collisions), satisfies*
$$|E(D^*)| = 2 |\mathcal{H}_{\mathrm{heavy}}| = 2 |\mathcal{H}^{(1)}| + 2 |E(S_2)|,$$
*places no arc on any heavy pair of $E(G_4)$, and has the property that every directed $3$-cycle $(x \to y \to z \to x)$ in $D^*$ arises from three triples $e(x \to y) = \{a, x, y\}$, $e(y \to z) = \{a, y, z\}$, $e(z \to x) = \{a, z, x\} \in \mathcal{H}_{\mathrm{heavy}}$ sharing a unique common vertex $a \in V \setminus \{x, y, z\}$ (forming a triangle in the link $L_{\mathcal{H}}(a)$), with arc-type pattern either `(S2, S2, S2)` (all three edges in $S_2^{(a)}$) or `(S2, H1B_real, H1B_ph)` (up to cyclic shift).*

**Proof.** We verify well-definedness, zero collisions, and the directed $3$-cycle classification in turn.

**Step 1 (Multiplicity Dichotomy).** Let $e = \{u, v, w\} \in \mathcal{H}^{(1)}$ with heavy pair $uv \in E(G_4)$. We claim $\min(m(u \to w), m(v \to w)) = 1$. Suppose both $m(u \to w) \ge 2$ and $m(v \to w) \ge 2$. Then there exist $u' \ne v$ with $uu' \in E(G_4)$ and $\{u, u', w\} \in \mathcal{H}^{(1)}$, and $v' \ne u$ with $vv' \in E(G_4)$ and $\{v, v', w\} \in \mathcal{H}^{(1)}$. Since $G_4$ is triangle-free, $u' \ne v'$, and clearly $u', v' \notin \{u, v, w\}$. Thus $u' - u - v - v'$ is a $4$-vertex path in $G_4$ with $w \in (N_{\mathcal{H}}(u', u) \setminus \{v, v'\}) \cap (N_{\mathcal{H}}(v, v') \setminus \{u', u\})$, contradicting $P_4$ Disjointness. Hence `H1A` and `H1B` partition $\mathcal{H}^{(1)}$ unambiguously.

**Step 2 (Zero Collisions and No Heavy-Pair Arcs).** Every arc $(p \to q)$ added to $D^*$ lies on a non-heavy pair $pq \notin E(G_4)$ of its generating triple. We check that no ordered pair $(p \to q)$ is generated twice:
- *`S2` vs. anything else:* By Observation 2.1, every $bc \in E(S_2)$ has $\operatorname{codeg}_{\mathcal{H}}(b, c) = 1$, so its generating triple $\{a, b, c\} \in \mathcal{H}^{(2)}$ is unique and no triple of $\mathcal{H}^{(1)}$ contains $\{b, c\}$.
- *Real arcs (`H1A` or `H1B_real`) vs. real arcs:* Every real arc $(p \to q)$ added to $D^*$ satisfies $m(p \to q) = 1$, so it arises from a unique triple in $\mathcal{H}^{(1)}$.
- *Phantom arc `H1B_ph` vs. phantom arc `H1B_ph`:* A phantom arc $(w \to v)$ arises from $e = \{u, v, w\} \in \mathcal{H}^{(1B)}$ with $uv \in E(G_4)$, $m(u \to w) \ge 2$, and $m(v \to w) = 1$. A second triple $e^* = \{u^*, v, w\} \in \mathcal{H}^{(1B)}$ ($u^* \ne u$) generating $(w \to v)$ would also generate the raw arc $(v \to w)$, contradicting $m(v \to w) = 1$.
- *Phantom arc `H1B_ph` vs. real arc (`H1A` or `H1B_real`):* Suppose $e = \{u, v, w\} \in \mathcal{H}^{(1B)}$ ($uv \in E(G_4)$, $m(u \to w) \ge 2$) generates the phantom arc $(w \to v)$, and simultaneously some $e' = \{w, z, v\} \in \mathcal{H}^{(1)}$ ($wz \in E(G_4)$) generates the raw arc $(w \to v)$. Since $m(u \to w) \ge 2$, pick $u' \ne v$ with $uu' \in E(G_4)$ and $e_2 = \{u, u', w\} \in \mathcal{H}^{(1)}$. Observe that:
  - $z \ne u$ (otherwise $uw = zw \in E(G_4)$, contradicting $e \in \mathcal{H}^{(1)}$);
  - $z \ne u'$ (otherwise $uu', wu' \in E(G_4)$, so $u, w \in H_{u'}$, and $e = \{u, v, w\} \in \mathcal{H}$ has $u' \notin e$ and $|e \cap H_{u'}| \ge 2$, contradicting Lemma 1);
  - clearly $z \notin \{v, w\}$ and $u' \notin \{u, v, w\}$.
  Since $uv \in E(G_4)$, choose $t \in N_{\mathcal{H}}(u, v) \setminus \{u', w, z\}$ ($4 - 3 \ge 1$). Then the six vertices $u, v, w, u', z, t$ are pairwise distinct, and the three triples $\{u, v, t\}, \{u, u', w\}, \{w, z, v\} \in \mathcal{H}$ form a copy of $C_3^3$, contradiction.

Thus every triple of $\mathcal{H}_{\mathrm{heavy}}$ contributes $2$ distinct arcs to $D^*$, giving $|E(D^*)| = 2 |\mathcal{H}_{\mathrm{heavy}}|$.

**Step 3 (Classification of Directed $3$-Cycles in $D^*$).** Let $(x \to y \to z \to x)$ be a directed $3$-cycle in $D^*$, with unique generating triples $e_1 = \{x, y, a_1\}$, $e_2 = \{y, z, a_2\}$, $e_3 = \{z, x, a_3\} \in \mathcal{H}_{\mathrm{heavy}}$.
- First, because $xy, yz, zx$ carry arcs of $D^*$, none of $xy, yz, zx$ lies in $E(G_4)$. Hence $\{x, y, z\} \notin \mathcal{H}_{\mathrm{heavy}}$, so $a_1, a_2, a_3 \notin \{x, y, z\}$.
- Second, because $\mathcal{H}$ is $C_3^3$-free and $a_1, a_2, a_3 \notin \{x, y, z\}$, the three vertices $a_1, a_2, a_3$ cannot be pairwise distinct.

We rule out the case where exactly two of $a_1, a_2, a_3$ coincide. By cyclic symmetry, suppose $a_1 = a_2 = a \ne a_3$, so $e_1 = \{a, x, y\}$, $e_2 = \{a, y, z\}$, $e_3 = \{a_3, z, x\} \in \mathcal{H}_{\mathrm{heavy}}$. Consider which pairs among $ax, ay, az$ belong to $E(G_4)$:
1. *If $ax, az \in E(G_4)$:* Then $x, z \in H_a$ while $e_3 = \{a_3, z, x\} \in \mathcal{H}$ has $a \notin e_3$ and $|e_3 \cap H_a| \ge 2$, contradicting Lemma 1.
2. *If $ay \notin E(G_4)$:* Since $xy, ay \notin E(G_4)$ and $e_1 \in \mathcal{H}_{\mathrm{heavy}}$, we must have $ax \in E(G_4)$; similarly $e_2 \in \mathcal{H}_{\mathrm{heavy}}$ forces $az \in E(G_4)$, reducing to Case 1.
3. *If $ay, ax \in E(G_4)$ and $az \notin E(G_4)$:* Choose $w \in N_{\mathcal{H}}(a, x) \setminus \{y, z, a_3\}$ ($4 - 3 \ge 1$). Then $\{a, x, w\}, \{a, y, z\}, \{a_3, z, x\} \in \mathcal{H}$ form a $C_3^3$ on six distinct vertices $\{a, x, y, z, a_3, w\}$, contradiction.
4. *If $ay, az \in E(G_4)$ and $ax \notin E(G_4)$:* Symmetrically, choose $w \in N_{\mathcal{H}}(a, z) \setminus \{x, y, a_3\}$; then $\{a, z, w\}, \{a, x, y\}, \{a_3, z, x\} \in \mathcal{H}$ form a $C_3^3$, contradiction.
5. *If $ay \in E(G_4)$ and $ax, az \notin E(G_4)$:* Then $e_1 = \{a, x, y\} \in \mathcal{H}^{(1)}$ has unique heavy pair $ay$, so its raw arcs are $(a \to x)$ and $(y \to x)$. Because $e_1$ produces $(x \to y)$ in $D^*$ (the reverse of $(y \to x)$), $(x \to y)$ must be a phantom arc (`H1B_ph`) of $e_1$, which implies $m(a \to x) \ge 2$. Pick $b \ne y$ with $ab \in E(G_4)$ and $e_1' = \{a, b, x\} \in \mathcal{H}^{(1)}$. Observe:
   - $b \ne z$ (otherwise $az = ab \in E(G_4)$, contradiction);
   - $b \notin \{a, x, y\}$ (by definition);
   - $b \ne a_3$: if $b = a_3$, then since $e_3 = \{a_3, z, x\} \in \mathcal{H}_{\mathrm{heavy}}$ with $zx \notin E(G_4)$, either $a_3 x \in E(G_4)$ (giving $e_1' = \{a, a_3, x\}$ two heavy pairs $a a_3, a_3 x$, contradicting $e_1' \in \mathcal{H}^{(1)}$) or $a_3 z \in E(G_4)$ (giving $a, z \in H_{a_3}$ while $e_2 = \{a, y, z\}$ has $a_3 \notin e_2$, contradicting Lemma 1).
   Thus $a, b, x, y, z, a_3$ are six distinct vertices, and $\{a, b, x\}, \{a, y, z\}, \{a_3, z, x\} \in \mathcal{H}$ form a $C_3^3$, contradiction.

Therefore $a_1 = a_2 = a_3 = a \in V \setminus \{x, y, z\}$, so $\{x, y, z\}$ is a triangle in $L_{\mathcal{H}}(a)$. Finally, among $ax, ay, az$, at least two pairs must lie in $E(G_4)$ (if at most one did, one of $e_1, e_2, e_3$ would contain no heavy pair, contradicting $\mathcal{H}_{\mathrm{heavy}}$).
- If all three of $ax, ay, az \in E(G_4)$, then $e_1, e_2, e_3 \in \mathcal{H}^{(2)}$, giving arc-type pattern `(S2, S2, S2)`.
- If exactly two lie in $E(G_4)$, say $ax, ay \in E(G_4)$ and $az \notin E(G_4)$, then $e_1 = \{a, x, y\} \in \mathcal{H}^{(2)}$ gives `S2` $(x \to y)$, while $e_2 = \{a, y, z\}, e_3 = \{a, x, z\} \in \mathcal{H}^{(1)}$ both generate the raw arc $(a \to z)$, forcing $m(a \to z) \ge 2$. Hence $e_2$ gives `H1B_real` $(y \to z)$ and $e_3$ gives `H1B_ph` $(z \to x)$, yielding pattern `(S2, H1B_real, H1B_ph)`. $\square$

### Corollary 1a (Non-Inductive Weighted-Degree Bound — Zero Removal Lemma)
*For every $C_3^3$-free $3$-graph $\mathcal{H}$ on $N \ge 1$ vertices,*
$$2 |\mathcal{H}^{(1)}| + |E(S_2)| \le \frac{N^2 + N}{2}.$$

**Proof.** Define a symmetric pair weight $w : \binom{V}{2} \to \{0, 1, 2\}$ by setting $w(u, v) = 1$ if $uv \in E(S_2)$, and otherwise setting $w(u, v) \in \{0, 1, 2\}$ equal to the number of arcs of $E_0 := E(D^*) \setminus E(\vec{S}_2)$ between $u$ and $v$. Since $|E_0| = 2 |\mathcal{H}^{(1)}|$, we have
$$W := \sum_{\{u, v\} \in \binom{V}{2}} w(u, v) = 2 |\mathcal{H}^{(1)}| + |E(S_2)|.$$
Set $d_w(v) := \sum_{u \ne v} w(u, v)$ (so $\sum_{v \in V} d_w(v) = 2 W$) and $E_2 := \{\{u, v\} \in \binom{V}{2} : w(u, v) = 2\}$.

**Claim:** *For every pair $\{u, v\} \in E_2$, we have (i) $|\{z \in V \setminus \{u, v\} : w(u, z) + w(v, z) \ge 3\}| \le 2$, and (ii) $d_w(u) + d_w(v) \le 2 N$.*

*Proof of Claim.* Fix $\{u, v\} \in E_2$, so $uv \notin E(S_2)$ and both $(u \to v), (v \to u) \in E_0$. Consider any $z \in V \setminus \{u, v\}$ with $w(u, z) + w(v, z) \ge 3$.
- We cannot have $w(u, z) = w(v, z) = 2$, because $(u \to v \to z \to u)$ would be a directed $3$-cycle in $D^*$ containing no `S2` arc, contradicting Theorem 1.
- Thus $w(u, z) + w(v, z) = 3$, with one pair of weight $2$ and one pair of weight $1$. If the weight-$1$ pair were not in $E(S_2)$, its single arc in $E_0$ would still close a directed $3$-cycle in $D^*$ with no `S2` arc, contradicting Theorem 1.
- Hence the weight-$1$ pair lies in $E(S_2)$, and $\{u, v, z\}$ supports a directed $3$-cycle of type `(S2, H1B_real, H1B_ph)` in $D^*$. In particular, $\{u, v\}$ must be a bidirected `H1B` pair (`H1B_real` + `H1B_ph`) generated by a single triple $e = \{a, u, v\} \in \mathcal{H}^{(1B)}$ — relabeling so that $av \in E(G_4)$, $au \notin E(G_4)$, and $m(a \to u) \ge 2$ — and $z$ must satisfy $\{a, z, u\} \in \mathcal{H}^{(1B)}$ and $zv \in E(S_2^{(a)})$.

Let $R_{u, v} := \{z \in V \setminus \{u, v\} : w(u, z) + w(v, z) = 3\}$ and $r := |R_{u, v}|$. Every $z \in R_{u, v}$ belongs to $N_{\mathcal{H}}(a, u) \setminus \{v\}$. Since $au \notin E(G_4)$, we have $|N_{\mathcal{H}}(a, u)| \le 3$, so $r \le 2$, proving (i).

For (ii), if $r = 0$, then $d_w(u) + d_w(v) = 4 + \sum_{z \notin \{u, v\}} (w(u, z) + w(v, z)) \le 4 + 2(N - 2) = 2 N$. If $r \ge 1$, inspect the vertex $a \in V \setminus (\{u, v\} \cup R_{u, v})$:
- Since $av \in E(G_4)$, no arc of $D^*$ lies on $av$, so $w(a, v) = 0$.
- Since $m(a \to u) \ge 2$, the raw arc $(a \to u)$ is never added to $D^*$, so $w(a, u) \le 1$.
- If $r = 2$, write $R_{u, v} = \{z_1, z_2\}$. Then $N_{\mathcal{H}}(a, u) = \{v, z_1, z_2\}$ already attains the maximum codegree $3$ for the non-heavy pair $au$, and all three vertices $v, z_1, z_2$ lie in $H_a$. Could $(u \to a) \in E(D^*)$? Not in $\vec{S}_2$ (since $\operatorname{codeg}_{\mathcal{H}}(a, u) = 3 > 1$); not `H1A` or `H1B_real` from a triple $\{u, b, a\} \in \mathcal{H}^{(1)}$ with $ub \in E(G_4)$ (since $b \in N_{\mathcal{H}}(a, u) \subseteq H_a$ gives $ab \in E(G_4)$ as well, contradicting $\{u, b, a\} \in \mathcal{H}^{(1)}$); and not `H1B_ph` from a triple $\{a, b, u\} \in \mathcal{H}^{(1)}$ with $ab \in E(G_4)$ (which would require $m(b \to u) \ge 2$ and $m(a \to u) = 1$, contradicting $m(a \to u) \ge 2$). Hence $(u \to a) \notin E(D^*)$ too, so $w(a, u) = 0$.

In both $r = 1$ and $r = 2$, we have $w(a, u) + w(a, v) \le 2 - r$, which cancels the $+r$ excess from $R_{u, v}$:
$$d_w(u) + d_w(v) = 4 + \big(w(a, u) + w(a, v)\big) + \sum_{z \in R_{u, v}} 3 + \sum_{z \notin \{u, v, a\} \cup R_{u, v}} \big(w(u, z) + w(v, z)\big) \le 4 + (2 - r) + 3 r + 2(N - 3 - r) = 2 N.$$
This proves the Claim.

Now let $M_2$ be a maximum matching in the graph $(V, E_2)$, with $m := |M_2| \le \lfloor N / 2 \rfloor$, and let $I := V \setminus V(M_2)$ ($|I| = N - 2m$).
- Summing part (ii) of the Claim over $M_2$ gives $\sum_{u \in V(M_2)} d_w(u) \le 2 m N$.
- By maximality of $M_2$, $I$ contains no edge of $E_2$, so $w(x, y) \le 1$ for every $\{x, y\} \subseteq I$. Moreover, by part (i) of the Claim, for each $\{u, v\} \in M_2$ at most $2$ vertices $x \in I$ satisfy $w(x, u) + w(x, v) = 3$, and all other $x \in I$ satisfy $w(x, u) + w(x, v) \le 2$. Hence
  $$\sum_{x \in I} d_w(x) \le |I|(|I| - 1) + m(2 |I| + 2) = (N - 2m)(N - 1) + 2m.$$
Adding the two sums yields
$$2 W = \sum_{u \in V(M_2)} d_w(u) + \sum_{x \in I} d_w(x) \le 2 m N + (N - 2m)(N - 1) + 2m = N^2 - N + 4 m \le N^2 + N,$$
since $4 m \le 2 N$. Dividing by $2$ completes the proof. $\square$

### Corollary 1b (Sharp Sub-Star Turán Threshold)
*Every $C_3^3$-free $3$-graph $\mathcal{H}$ on $N$ vertices with $\Delta_1(\mathcal{H}) = o(N^2)$ satisfies*
$$|\mathcal{H}| \le \left(\frac{1}{4} + o(1)\right) N^2.$$
*Moreover, the constant $\frac{1}{4}$ is asymptotically sharp, as witnessed by the transitive-tournament matching system $F_T$ of Frankl, Füredi, Goorevitch, Holzman, and Simonyi [FFGHS26, Corollary 9], which is $C_3^3$-free with $|E(F_T)| = \lfloor (N - 1)^2 / 4 \rfloor$ and $\Delta_1(F_T) = N - 2$.*

**Proof.** By Lemma 2, $|\mathcal{H}_{\mathrm{light}}| = o(N^2)$, so it suffices to prove $|E(D^*)| \le (\frac{1}{2} + o(1)) N^2$. By Theorem 1, every directed $3$-cycle $(x \to y \to z \to x)$ in $D^*$ forms an unordered triangle $\{x, y, z\}$ inside $L_{\mathcal{H}}(a)$ for a unique $a \in V$, and each unordered triangle in $L_{\mathcal{H}}(a)$ supports at most $2$ directed $3$-cycles in $D^*$. For any simple graph $F$ with $e = |E(F)|$ edges and adjacency matrix $A$ (eigenvalues $\lambda_1, \dots, \lambda_N$), we have $\sum_i \lambda_i^2 = \operatorname{tr}(A^2) = 2 e$, so $\max_i |\lambda_i| \le \sqrt{2 e}$, and therefore the number of triangles $T(F)$ satisfies
$$6 T(F) = \operatorname{tr}(A^3) = \sum_{i=1}^N \lambda_i^3 \le \sqrt{2 e} \sum_{i=1}^N \lambda_i^2 = (2 e)^{3/2} \implies 3 T(F) \le \sqrt{2 e} \cdot e.$$
Applying this to $F = L_{\mathcal{H}}(a)$ (with $e_a = d_{\mathcal{H}}(a) \le \Delta_1(\mathcal{H})$) and summing over $a \in V$, the total number of directed $3$-cycles in $D^*$ is at most
$$2 \sum_{a \in V} T(L_{\mathcal{H}}(a)) \le \frac{2}{3} \sqrt{2 \Delta_1(\mathcal{H})} \sum_{a \in V} d_{\mathcal{H}}(a) = 2 \sqrt{2 \Delta_1(\mathcal{H})} \, |\mathcal{H}| = o(N) \cdot O(N^2) = o(N^3),$$
using $|\mathcal{H}| \le \binom{N - 1}{2} < N^2 / 2$ for $N \ge 6$ [CK99].

By the directed triangle removal lemma of Alon and Shapira [AS04], deleting $o(N^2)$ arcs from $D^*$ produces a directed-$C_3$-free simple digraph $D'$ on $N$ vertices. We claim every directed-$C_3$-free simple digraph $D'$ on $N$ vertices has $|E(D')| \le \lfloor N^2 / 2 \rfloor$ (induction on $N$, base cases $N = 1, 2$ trivial). If $D'$ has no bidirected pair $u \leftrightarrow v$, then $|E(D')| \le \binom{N}{2} \le \lfloor N^2 / 2 \rfloor$. Otherwise, pick a bidirected pair $u \leftrightarrow v$ in $D'$. For every $z \in V \setminus \{u, v\}$, at most $2$ of the $4$ arcs between $\{u, v\}$ and $z$ can lie in $D'$ (otherwise pigeonhole yields either $u \to z \to v \to u$ or $v \to z \to u \to v$). Deleting $\{u, v\}$ removes at most $2 + 2(N - 2) = 2N - 2$ arcs and leaves a directed-$C_3$-free simple digraph on $N - 2$ vertices, so $|E(D')| \le 2N - 2 + \lfloor (N - 2)^2 / 2 \rfloor = \lfloor N^2 / 2 \rfloor$.

Hence $2 |\mathcal{H}_{\mathrm{heavy}}| = |E(D^*)| \le \lfloor N^2 / 2 \rfloor + o(N^2)$, so $|\mathcal{H}| \le (\frac{1}{4} + o(1)) N^2$. Sharpness is witnessed by $F_T$ [FFGHS26, Corollary 9]. $\square$

---

## 4. Closed-Form Degree-Turán Stability (Zero Digraph Removal)

For the Ramsey application in Section 5, we need a quantitative stability theorem valid uniformly across $k$ color classes **without** invoking directed triangle removal. Let $\mathcal{H}$ be a $C_3^3$-free $3$-graph on $N \ge 1$ vertices, let $y \in V$ maximize $d := |E(S_2^{(y)})| = \max_{v \in V} |E(S_2^{(v)})|$, and define the normalized star parameter
$$x := \frac{\sqrt{2 d}}{N} \in [0, 1] \qquad \left(\text{so } d = \frac{x^2}{2} N^2\right).$$
Note $x < 1$ because $d \le \binom{N - 1}{2} < N^2 / 2$.

### Theorem 2 (Closed-Form Degree-Turán Stability)
*Let $\mathcal{H}$ be a $C_3^3$-free $3$-graph on $N \ge 1$ vertices, with $y \in V$ and $x = \sqrt{2 d}/N \in [0, 1]$ as above. Define*
$$\Phi(x) := \begin{cases} \dfrac{13}{32}, & x \in \left[0, \dfrac{3}{4}\right], \\[8pt] \dfrac{1 - x + x^2}{2}, & x \in \left[\dfrac{3}{4}, 1\right]. \end{cases}$$
*Then:*
1. *(Small-$x$ bound, all $x \in [0, 1]$):* $|E(S_2)| \le \frac{1 + x}{4} N^2$ and $|\mathcal{H}_{\mathrm{heavy}}| \le \frac{3 + x}{8} N^2 + \frac{1}{4} N$.
2. *(Star-deletion bound, all $x \in [\frac{1}{4}, 1]$):*
   $$|\mathcal{H}_{\mathrm{heavy}} \setminus \mathcal{H}_y| \le \frac{1 - x}{2} N^2 + \frac{1}{2} N, \qquad |\mathcal{H}_{\mathrm{heavy}}| \le \frac{1 - x + x^2}{2} N^2 + \frac{7}{2} N.$$
3. *(Unified bound, all $x \in [0, 1]$):* $|\mathcal{H}_{\mathrm{heavy}}| \le \Phi(x) N^2 + \frac{7}{2} N$.

**Proof.**

**Part 1 (All $x \in [0, 1]$).** Write $e := |E(S_2)|$ and $e_a := |E(S_2^{(a)})| \le d = \frac{x^2}{2} N^2$ for each $a \in V$. By Theorem 1, every triangle $\{u, v, w\}$ in $S_2$ gives a directed $3$-cycle $(u \to v \to w \to u)$ in $\vec{S}_2 \subseteq D^*$, and hence lies completely inside $S_2^{(a)}$ for a unique $a \in V$. Thus $T(S_2) = \sum_{a \in V} T(S_2^{(a)})$.

On the lower side, every edge $uv \in E(S_2)$ lies in $|N_{S_2}(u) \cap N_{S_2}(v)| \ge \deg_{S_2}(u) + \deg_{S_2}(v) - N$ triangles, so by Cauchy–Schwarz,
$$3 T(S_2) \ge \sum_{uv \in E(S_2)} (\deg_{S_2}(u) + \deg_{S_2}(v) - N) = \sum_{v \in V} \deg_{S_2}(v)^2 - N e \ge \frac{4 e^2}{N} - N e.$$
On the upper side, using the two-line spectral inequality $3 T(F) \le \sqrt{2 |E(F)|} \cdot |E(F)|$ proved in Corollary 1b,
$$3 T(S_2) = \sum_{a \in V} 3 T(S_2^{(a)}) \le \sum_{a \in V} \sqrt{2 e_a} \cdot e_a \le \sqrt{2 d} \sum_{a \in V} e_a = x N e.$$
Comparing the two bounds gives $\frac{4 e^2}{N} - N e \le x N e$, whence $e \le \frac{1 + x}{4} N^2$ (trivially also if $e = 0$). Combining this with Corollary 1a gives
$$|\mathcal{H}_{\mathrm{heavy}}| = \frac{1}{2}\big(2 |\mathcal{H}^{(1)}| + |E(S_2)|\big) + \frac{1}{2} |E(S_2)| \le \frac{N^2 + N}{4} + \frac{1 + x}{8} N^2 = \frac{3 + x}{8} N^2 + \frac{1}{4} N.$$

**Part 2 (All $x \in [\frac{1}{4}, 1]$).** Let $H_y := N_{G_4}(y)$ with $m := |H_y| = h N$, and let $U_y := V \setminus H_y$ (note $y \in U_y$, $|U_y| = (1 - h) N$). Since $S_2^{(y)}$ is supported on $H_y$, we have $\frac{x^2}{2} N^2 = d \le \binom{m}{2} < \frac{m^2}{2}$, so $x < h \le 1$.

Consider the residual simple digraph $D_{\mathrm{rest}}' \subseteq D^*$ obtained by deleting all arcs generated by triples of $\mathcal{H}_y$ (so $|E(D_{\mathrm{rest}}')| = 2 |\mathcal{H}_{\mathrm{heavy}} \setminus \mathcal{H}_y|$). Let $M$ be a maximum matching of $S_2^{(y)}$, of size $\nu = \bar{\nu} N$, and let $Z := V(M) \subseteq H_y$ ($|Z| = 2 \nu$). We record two structural properties of $D_{\mathrm{rest}}'$:
- *(Independence of $H_y$):* No arc $(p \to q) \in E(D_{\mathrm{rest}}')$ has both $p, q \in H_y$. Indeed, its generating triple $e = \{a, p, q\} \in \mathcal{H}_{\mathrm{heavy}} \setminus \mathcal{H}_y$ satisfies $y \notin e$ (since $e \notin \mathcal{H}_y$) and $\{p, q\} \subseteq e \cap H_y$, contradicting Lemma 1.
- *(Matching-vertex constraint):* For every matching edge $z_1 z_2 \in M$ and every $u \in U_y$, at most $2$ arcs of $D_{\mathrm{rest}}'$ connect $\{z_1, z_2\}$ to $u$. Indeed, if $u = y$, then $y z_1, y z_2 \in E(G_4)$ carry $0$ arcs of $D^*$. If $u \in U_y \setminus \{y\}$ and at least $3$ of the $4$ arcs between $\{z_1, z_2\}$ and $u$ lay in $D_{\mathrm{rest}}'$, then pigeonhole combined with $z_1 \leftrightarrow z_2$ in $\vec{S}_2^{(y)}$ would produce a directed $3$-cycle $(z_1 \to u \to z_2 \to z_1)$ or $(z_2 \to u \to z_1 \to z_2)$ in $D^*$. By Theorem 1, all three triples of this directed $3$-cycle must share the unique center $y$ of $\{y, z_1, z_2\} \in \mathcal{H}^{(2)}$, contradicting that every arc of $D_{\mathrm{rest}}'$ comes from $\mathcal{H}_{\mathrm{heavy}} \setminus \mathcal{H}_y$.

Counting arcs of the simple digraph $D_{\mathrm{rest}}'$ across $U_y$, $H_y \setminus Z$, and $Z$:
- inside $U_y \times U_y$: at most $|U_y|(|U_y| - 1) < |U_y|^2$;
- between $H_y \setminus Z$ and $U_y$: at most $2 |H_y \setminus Z| \cdot |U_y|$;
- between $Z$ and $U_y$: at most $2 \nu |U_y|$;
- inside $H_y \times H_y$: $0$.

Adding these four contributions gives
$$2 |\mathcal{H}_{\mathrm{heavy}} \setminus \mathcal{H}_y| = |E(D_{\mathrm{rest}}')| \le |U_y|\big(|U_y| + 2(|H_y| - 2\nu) + 2\nu\big) = (1 - h)(1 + h - 2 \bar{\nu}) N^2.$$

Now apply the matching-number theorem of Erdős and Gallai [EG59] to $S_2^{(y)}$ (on $m = h N$ vertices with $d = \frac{x^2}{2} N^2$ edges and matching number $\nu$). If $m = 2 \nu$, then $2 \bar{\nu} = h > x$, placing us directly in Case 1 below; otherwise $m \ge 2 \nu + 1$, and Erdős–Gallai gives
$$d \le \max\!\left(\binom{2 \nu + 1}{2},\; \binom{\nu}{2} + \nu(m - \nu)\right).$$

*Case 1 ($d \le \binom{2 \nu + 1}{2}$):* Since $\binom{2 \nu + 1}{2} < \frac{(2 \nu + 1)^2}{2}$, we get $x N = \sqrt{2 d} < 2 \nu + 1$, so $2 \bar{\nu} > x - \frac{1}{N}$. Using $(1 - x) - (1 - h)(1 + h - x) = h(h - x) \ge 0$ (since $h \ge x$),
$$\frac{|\mathcal{H}_{\mathrm{heavy}} \setminus \mathcal{H}_y|}{N^2} \le \frac{(1 - h)(1 + h - x + 1/N)}{2} \le \frac{1 - x}{2} + \frac{1}{2 N}.$$

*Case 2 ($d \le \binom{\nu}{2} + \nu(m - \nu)$):* Since $\binom{\nu}{2} + \nu(m - \nu) = \nu m - \frac{\nu(\nu + 1)}{2} \le \nu m - \frac{\nu^2}{2}$, dividing by $N^2 / 2$ yields $x^2 \le 2 \bar{\nu} h - \bar{\nu}^2 = h^2 - (h - \bar{\nu})^2$, whence $\bar{\nu} \ge h - \sqrt{h^2 - x^2}$. Thus
$$\frac{|\mathcal{H}_{\mathrm{heavy}} \setminus \mathcal{H}_y|}{N^2} \le \frac{(1 - h)\big(1 - h + 2\sqrt{h^2 - x^2}\big)}{2}.$$

**Claim (Algebraic Inequality):** *For all $x \in [\frac{1}{4}, 1]$ and $h \in [x, 1]$, we have $(1 - h)(1 - h + 2\sqrt{h^2 - x^2}) \le 1 - x$.*

*Proof of Claim.* If $x = 1$ then $h = 1$ and both sides are $0$. Otherwise set $s := 1 - x \in (0, \frac{3}{4}]$ and $u := 1 - h = t s$ with $t \in [0, 1]$. The desired inequality rearranges to
$$2 u \sqrt{(1 - u)^2 - (1 - s)^2} \le s - u^2 = s(1 - s t^2).$$
Note $1 - s t^2 \ge \frac{1}{4} > 0$, so both sides are nonnegative. Squaring and dividing by $s^2 > 0$, the difference $\mathrm{RHS}^2 / s^2 - \mathrm{LHS}^2 / s^2$ equals the polynomial
$$f(s, t) := (1 - s t^2)^2 - 4 s t^2 (1 - t)\big(2 - s(1 + t)\big) = 1 - s t^2 (10 - 8 t) + s^2 t^2 (4 - 3 t^2).$$
For every $t \in [0, 1]$, since $4 - 3 t^2 > 0$, the partial derivative $\frac{\partial f}{\partial s}(s, t) = t^2\big[-(10 - 8 t) + 2 s(4 - 3 t^2)\big]$ is maximized over $s \in [0, \frac{3}{4}]$ at $s = \frac{3}{4}$, where
$$-(10 - 8 t) + \frac{3}{2}(4 - 3 t^2) = -4 + 8 t - \frac{9}{2} t^2 = -\frac{9}{2}\left(t - \frac{8}{9}\right)^2 - \frac{4}{9} < 0.$$
Hence $f(s, t) \ge f(\frac{3}{4}, t) = \frac{1}{16} Q(t)$ for all $(s, t) \in (0, \frac{3}{4}] \times [0, 1]$, where
$$Q(t) := 16 - 84 t^2 + 96 t^3 - 27 t^4.$$
We have $Q(0) = 16 > 0$, $Q(1) = 1 > 0$, and $Q'(t) = -12 t (9 t^2 - 24 t + 14)$. The unique critical point of $Q$ in $(0, 1)$ is $t_0 = \frac{4 - \sqrt{2}}{3}$ (the other root $\frac{4 + \sqrt{2}}{3}$ exceeds $1$). By exact Euclidean polynomial division,
$$9 Q(t) = (-27 t^2 + 24 t + 22)(9 t^2 - 24 t + 14) + (192 t - 164),$$
so
$$9 Q(t_0) = 192 \cdot \frac{4 - \sqrt{2}}{3} - 164 = 92 - 64\sqrt{2} > 0,$$
since $92^2 = 8464 > 8192 = 2 \cdot 64^2$. Thus $Q(t) > 0$ on $[0, 1]$, proving the Claim.

Combining Cases 1 and 2 gives $|\mathcal{H}_{\mathrm{heavy}} \setminus \mathcal{H}_y| \le \frac{1 - x}{2} N^2 + \frac{1}{2} N$ for all $x \in [\frac{1}{4}, 1]$. Define $\mathcal{H}_y^{(2)} := \{\{y, b, c\} \in \mathcal{H}^{(2)} : bc \in E(S_2^{(y)})\}$ to be the set of triples of $\mathcal{H}^{(2)}$ **centered** at $y$, so $|\mathcal{H}_y^{(2)}| = |E(S_2^{(y)})| = d = \frac{x^2}{2} N^2$. Every triple $e \in \mathcal{H}_y \setminus \mathcal{H}_y^{(2)}$ contains $y$ together with at least one vertex $u \in U_y \setminus \{y\}$ (for if both other vertices lay in $H_y$, then $e \in \mathcal{H}_y^{(2)}$ since $G_4$ is triangle-free). Since $u \notin H_y = N_{G_4}(y)$, we have $\operatorname{codeg}_{\mathcal{H}}(y, u) \le 3$, so
$$|\mathcal{H}_y \setminus \mathcal{H}_y^{(2)}| \le \sum_{u \in U_y \setminus \{y\}} \operatorname{codeg}_{\mathcal{H}}(y, u) \le 3 |U_y \setminus \{y\}| < 3 N.$$
Adding $|\mathcal{H}_y^{(2)}| = \frac{x^2}{2} N^2$ gives
$$|\mathcal{H}_{\mathrm{heavy}}| \le \frac{1 - x + x^2}{2} N^2 + \frac{7}{2} N.$$

**Part 3 (Unified bound).** For $x \in [0, \frac{1}{4}]$, Part 1 gives $|\mathcal{H}_{\mathrm{heavy}}| \le \frac{3 + 1/4}{8} N^2 + \frac{1}{4} N = \frac{13}{32} N^2 + \frac{1}{4} N = \Phi(x) N^2 + \frac{1}{4} N \le \Phi(x) N^2 + \frac{7}{2} N$. For $x \in [\frac{1}{4}, \frac{3}{4}]$, we have $\frac{1 - x + x^2}{2} - \frac{13}{32} = \frac{1}{2}(x - \frac{1}{4})(x - \frac{3}{4}) \le 0$, so Part 2 gives $|\mathcal{H}_{\mathrm{heavy}}| \le \frac{1 - x + x^2}{2} N^2 + \frac{7}{2} N \le \frac{13}{32} N^2 + \frac{7}{2} N = \Phi(x) N^2 + \frac{7}{2} N$. For $x \in [\frac{3}{4}, 1]$, Part 2 directly gives $|\mathcal{H}_{\mathrm{heavy}}| \le \frac{1 - x + x^2}{2} N^2 + \frac{7}{2} N = \Phi(x) N^2 + \frac{7}{2} N$. $\square$

---

## 5. Sub-$3k$ Asymptotic Upper Bound on $R_k(C_3^3)$

Before proving Theorem 3, observe two elementary facts about $\Phi(x)$ and base graphs under vertex deletion:
1. **Monotonicity of $\Phi$:** By definition, $\Phi(x) = \frac{13}{32}$ on $[0, \frac{3}{4}]$ and $\Phi(x) = \frac{1 - x + x^2}{2}$ (which is continuous at $\frac{3}{4}$ and strictly increasing, with derivative $x - \frac{1}{2} > 0$) on $[\frac{3}{4}, 1]$. Consequently, $\Phi$ is nondecreasing on $[0, 1]$, and for every $t \in [\frac{3}{4}, 1]$ and every $x \in [0, t]$, $\Phi(x) \le \Phi(t) = \frac{1 - t + t^2}{2}$.
2. **Monotonicity of $S_2^{(v)}$ under induced subhypergraphs:** For any $C_3^3$-free $3$-graph $\mathcal{H}$ on $V$, any subset $W \subseteq V$, and any $v \in W$, writing $\mathcal{H}' := \mathcal{H}[W]$, we have $S_2^{(v)}(\mathcal{H}') \subseteq S_2^{(v)}(\mathcal{H})$. Indeed, if $bc \in E(S_2^{(v)}(\mathcal{H}'))$, then $\{v, b, c\} \in \mathcal{H}' \subseteq \mathcal{H}$ and $\operatorname{codeg}_{\mathcal{H}}(v, b) \ge \operatorname{codeg}_{\mathcal{H}'}(v, b) \ge 4$, $\operatorname{codeg}_{\mathcal{H}}(v, c) \ge \operatorname{codeg}_{\mathcal{H}'}(v, c) \ge 4$, so $vb, vc \in E(G_4(\mathcal{H}))$; because $G_4(\mathcal{H})$ is triangle-free, $bc \notin E(G_4(\mathcal{H}))$, whence $bc \in E(S_2^{(v)}(\mathcal{H}))$.

### Theorem 3 (Sub-$3k$ Asymptotic Upper Bound on $R_k(C_3^3)$)
*Let $c(x_0) := 3(1 - x_0 + x_0^2)$ and $h(x_0) := c(x_0)^3 + x_0 (c(x_0) - 1)^3 - 3 c(x_0)^2$. Then $h$ is strictly increasing on $[\frac{3}{4}, 1]$ with a unique root $x_0^* \in (\frac{3}{4}, 1)$ satisfying $x_0^* \in (0.8111871, 0.8111872)$ and $c^* := c(x_0^*) \in (2.5405122, 2.5405123)$. For every real $c > c^*$, we have $R_k(C_3^3) \le \lfloor c k \rfloor$ for all sufficiently large $k$; hence*
$$R_k(C_3^3) \le (c^* + o(1)) k.$$
*In particular, $R_k(C_3^3) \le \lfloor 2.541 k \rfloor$ (and even $R_k(C_3^3) \le \lfloor 2.540513 k \rfloor$) for all sufficiently large $k$.*

**Proof.**

**Step 1 (Uniqueness of $(x_0^*, c^*)$).** On $[\frac{3}{4}, 1]$, $c'(x_0) = 3(2 x_0 - 1) > 0$, so $c(x_0)$ increases strictly from $c(\frac{3}{4}) = \frac{39}{16} = 2.4375$ to $c(1) = 3$. Since $\frac{d}{dc}[c^2(c - 3)] = 3 c(c - 2) > 0$ for $c > 2$ and $x_0(c - 1)^3$ is strictly increasing in both $x_0 > 0$ and $c > 1$, $h(x_0)$ is strictly increasing on $[\frac{3}{4}, 1]$. Direct rational evaluation gives $h(\frac{3}{4}) = -\frac{18255}{16384} < 0$ and $h(1) = 8 > 0$ (and more tightly $h(\frac{81118711}{10^8}) < 0 < h(\frac{81118712}{10^8})$), establishing the unique root $x_0^* \in (0.8111871, 0.8111872)$ and the interval $c^* \in (2.5405122, 2.5405123)$.

**Step 2 (Threshold Vertex Deletion and Single-Weight Inequality).** Fix any real $c \in (c^*, 3)$ and pick $x_0 \in [\frac{3}{4}, 1)$ such that $c > \max(c(x_0), c_{\mathrm{right}}(x_0))$, where $c_{\mathrm{right}}(x_0)$ is the unique real root $> 1$ of $c^3 + x_0 (c - 1)^3 = 3 c^2$. (For any $c \in (c^*, 3)$, choosing $x_0 = x_0^*$ suffices since $c(x_0^*) = c_{\mathrm{right}}(x_0^*) = c^* < c$; for explicit rational certificates we use $(x_0, c) = (\frac{811}{1000}, \frac{2541}{1000})$ and $(\frac{811187}{10^6}, \frac{2540513}{10^6})$.)

For $k \ge 1$, set $N := \lfloor c k \rfloor$, and suppose for contradiction that $\binom{V}{3} = \mathcal{H}_1 \sqcup \dots \sqcup \mathcal{H}_k$ is a $C_3^3$-free $k$-coloring on $N$ vertices. For each color $i \in [k]$, let $y_i \in V$ maximize $d_i := |E(S_{2, i}^{(y_i)})|$ and set $x_i := \sqrt{2 d_i} / N \in [0, 1]$. Define the set of *high colors*
$$S := \{i \in [k] : x_i \ge x_0\}, \qquad g := \frac{|S|}{k} \in [0, 1].$$
Choose a subset $Y_S \subseteq V$ of size exactly $|Y_S| = |S| = g k$ containing $\{y_i : i \in S\}$ (possible since $|\{y_i : i \in S\}| \le |S| \le k < N$ for large $k$), and set $W_S := V \setminus Y_S$, so $|W_S| = N - g k \ge N - k = (\lfloor c k \rfloor - k) \ge (c - 1) k - 1$.

Fix $\eta > 0$ (chosen explicitly below from the positive cubic margin) and take $k$ large enough that $(c - 1) k - 1 \ge N_0(\eta)$, where $N_0(\eta)$ is the **color-independent** threshold of Lemma 2. Then both $N \ge N_0(\eta)$ and $|W_S| \ge N_0(\eta)$, so Lemma 2 applies uniformly to $\mathcal{H}_i$ on $V$ for all $i \in [k]$ and to $\mathcal{H}_i[W_S]$ on $W_S$ for all $i \notin S$.

We bound the linear combination $|\mathcal{H}_i| + x_0 |\mathcal{H}_i[W_S]|$ separately for high and low colors:
- **High colors ($i \in S$, so $x_i \in [x_0, 1] \subseteq [\frac{3}{4}, 1]$):** Since $y_i \in Y_S = V \setminus W_S$, we have $\mathcal{H}_i[W_S] \subseteq \mathcal{H}_i \setminus \mathcal{H}_{i, y_i}$. Applying Theorem 2(2) and Lemma 2 on $V$,
  $$|\mathcal{H}_i| \le \frac{1 - x_i + x_i^2}{2} N^2 + \frac{7}{2} N + \eta N^2, \qquad |\mathcal{H}_i[W_S]| \le \frac{1 - x_i}{2} N^2 + \frac{1}{2} N + \eta N^2.$$
  Using the identity $(1 - x_i + x_i^2) + x_0(1 - x_i) = 1 - (1 - x_i)(x_i - x_0) \le 1$ (valid for all $x_i \in [x_0, 1]$), we obtain
  $$|\mathcal{H}_i| + x_0 |\mathcal{H}_i[W_S]| \le \frac{1}{2} N^2 + 4 N + 2 \eta N^2.$$
- **Low colors ($i \notin S$, so $x_i < x_0$):** On $V$, monotonicity of $\Phi$ on $[\frac{3}{4}, 1]$ together with Theorem 2(3) and Lemma 2 yields
  $$|\mathcal{H}_i| \le \frac{1 - x_0 + x_0^2}{2} N^2 + \frac{7}{2} N + \eta N^2.$$
  On $W_S$, let $d_i' := \max_{v \in W_S} |E(S_2^{(v)}(\mathcal{H}_i[W_S]))|$ and $x_i' := \sqrt{2 d_i'} / |W_S|$. By monotonicity of $S_2^{(v)}$ under induced subhypergraphs, $d_i' \le d_i < \frac{x_0^2}{2} N^2$, so
  $$x_i' \le t := \min\!\left(1,\; \frac{x_0 N}{|W_S|}\right) \in [x_0, 1] \subseteq \left[\frac{3}{4}, 1\right].$$
  Applying Theorem 2(3) and Lemma 2 to $\mathcal{H}_i[W_S]$ on $|W_S|$ vertices gives
  $$|\mathcal{H}_i[W_S]| \le \Phi(t) |W_S|^2 + \frac{7}{2} |W_S| + \eta |W_S|^2 = \frac{1 - t + t^2}{2} |W_S|^2 + \frac{7}{2} |W_S| + \eta |W_S|^2.$$
  Explicitly, writing $\hat{c} := N / k$ and $w := |W_S| / k = \hat{c} - g$, we have $(1 - t + t^2) |W_S|^2 = F(\hat{c}, g) k^2$, where
  $$F(\hat{c}, g) := \begin{cases} (\hat{c} - g)^2 - x_0 \hat{c}(\hat{c} - g) + x_0^2 \hat{c}^2, & \text{if } g \le (1 - x_0) \hat{c}, \\ (\hat{c} - g)^2, & \text{if } g \ge (1 - x_0) \hat{c}. \end{cases}$$

**Step 3 (Exact Concavity of the Piecewise Cubic Margin).** Summing over all $k$ colors and using $\sum_{i=1}^k (|\mathcal{H}_i| + x_0 |\mathcal{H}_i[W_S]|) = \binom{N}{3} + x_0 \binom{|W_S|}{3}$ gives
$$\frac{6}{k^3}\left(\binom{N}{3} + x_0 \binom{|W_S|}{3}\right) \le 3 g \hat{c}^2 + 3(1 - g)\big[(1 - x_0 + x_0^2) \hat{c}^2 + x_0 F(\hat{c}, g)\big] + 12 \eta \hat{c}^2 + \frac{42 \hat{c}}{k}.$$
Since $\frac{6}{k^3}\binom{m}{3} = (m/k)^3 - O(1/k)$ and $\hat{c} = c - O(1/k)$, this forces
$$6 M(c, x_0; g) \le 12 \eta c^2 + O(1/k),$$
where the continuous piecewise cubic margin $6 M(c, x_0; g)$ is defined on $g \in [0, 1]$ by
$$6 M(c, x_0; g) := c^3 + x_0 (c - g)^3 - 3 g c^2 - 3(1 - g)\big[(1 - x_0 + x_0^2) c^2 + x_0 F(c, g)\big].$$
Denote its two cubic branches on $[0, g_{\mathrm{split}}]$ and $[g_{\mathrm{split}}, 1]$ (where $g_{\mathrm{split}} := (1 - x_0) c < 1$ since $x_0 \ge \frac{3}{4}$ and $c < 3$) by $6 M_1(g)$ and $6 M_2(g)$, respectively. Direct expansion gives their exact second derivatives:
$$6 M_1''(g) = -6 x_0 \big(1 + (1 - x_0) c - 2 g\big), \qquad 6 M_2''(g) = -6 x_0 (c + 1 - 2 g).$$
- On $[0, g_{\mathrm{split}}]$, $6 M_1''(g) \le 6 M_1''(g_{\mathrm{split}}) = -6 x_0 (1 - (1 - x_0) c) < 0$ (since $(1 - x_0) c \le \frac{3}{4} < 1$).
- On $[g_{\mathrm{split}}, 1]$, $6 M_2''(g) \le 6 M_2''(1) = -6 x_0 (c - 1) < 0$ (since $c > 1$).

Therefore **$6 M_1$ is strictly concave on $[0, g_{\mathrm{split}}]$** and **$6 M_2$ is strictly concave on $[g_{\mathrm{split}}, 1]$**! Consequently,
$$\min_{g \in [0, 1]} 6 M(c, x_0; g) = \min\!\Big(6 M_1(0),\; 6 M_1(g_{\mathrm{split}}),\; 6 M_2(1)\Big).$$
Check the three values:
1. $6 M_1(0) = (1 + x_0) c^2 \big[c - 3(1 - x_0 + x_0^2)\big] = (1 + x_0) c^2 \big(c - c(x_0)\big) > 0$;
2. $6 M_2(1) = c^3 + x_0 (c - 1)^3 - 3 c^2 > 0$ (since $c > c_{\mathrm{right}}(x_0)$);
3. At the split point $g_{\mathrm{split}} = (1 - x_0) c$:
   - For $(x_0, c) = (\frac{811}{1000}, \frac{2541}{1000})$: exact rational evaluation gives $6 M_1(0) = \frac{9787082256567}{10^{15}} > 0.00978$, $6 M_1(g_{\mathrm{split}}) > 0.3067$, and $6 M_2(1) = \frac{4143375431}{10^{12}} > 0.00414$.
   - For $(x_0, c) = (\frac{811187}{10^6}, \frac{2540513}{10^6})$: exact rational evaluation gives $6 M_1(0) > 1.11 \times 10^{-5}$, $6 M_1(g_{\mathrm{split}}) > 0.2995$, and $6 M_2(1) > 6.91 \times 10^{-6}$.
   - In general, at $x_0 = x_0^*$ and $c \in (c^*, 3)$, writing $6 M_1(g_{\mathrm{split}}) = c^2 B(c; x_0^*)$ with $B(c; x_0) := c\big[1 + x_0^4 - 3(1 - x_0) + 3(1 - x_0)(1 - x_0 + x_0^2 + x_0^3)\big] - 3(1 - x_0 + x_0^2 + x_0^3)$, the coefficient of $c$ is positive ($> 1.64$ for $x_0 \in [0.811, 0.812]$) and $B(c^*; x_0^*) > 0.046 > 0$, so $6 M_1(g_{\mathrm{split}}) > 0.299$ for every $c \in (c^*, 3)$.

Let $\mu := \min_{g \in [0, 1]} 6 M(c, x_0; g) > 0$, choose $\eta := \frac{\mu}{24 c^2} > 0$, and take $k$ sufficiently large that both $(c - 1) k - 1 \ge N_0(\eta)$ and the $O(1/k)$ error term is strictly less than $\frac{\mu}{2}$. Then $6 M(c, x_0; g) \ge \mu > 12 \eta c^2 + O(1/k)$, contradiction! Thus $R_k(C_3^3) \le \lfloor c k \rfloor$ for all sufficiently large $k$. $\square$

---

## 6. Exact Computational Verification

The standalone, standard-library-only script `src/verify_loose_triangle_ramsey.py` (using exact integer and `fractions.Fraction` arithmetic with zero floating-point operations) independently verifies:
1. **Theorem 1 & Corollary 1a on adversarial $C_3^3$-free $3$-graphs:** 68 structured and deterministically seeded greedy maximal $C_3^3$-free $3$-graphs ($N \in \{6, 7, 8, 9, 10, 11, 12, 14\}$, including $F_T$ transitive-tournament matchings, augmented $F_T^+$, star-plus-`H1B` stress cases, two-star partitions, and greedy maximal $C_3^3$-free $3$-graphs with both `H1A` and `H1B` triples) verify $|E(D^*)| = 2 |\mathcal{H}_{\mathrm{heavy}}|$, zero collisions, zero heavy-pair arcs, every directed $3$-cycle monochromatic inside a single $L_{\mathcal{H}}(a)$ with exact directed cyclic order `(S2, S2, S2)` or `(S2, H1B_real, H1B_ph)`, Corollary 1a ($2 |\mathcal{H}^{(1)}| + |E(S_2)| \le (N^2 + N)/2$), and Theorem 2 bounds (both Part 1 and Part 2).
2. **Sharpness witness $F_T$ [FFGHS26, Corollary 9]:** Exact verification for all $N \in \{6, 7, \dots, 18\}$ that $F_T$ is $C_3^3$-free with $|E(F_T)| = \lfloor (N - 1)^2 / 4 \rfloor$ and $\Delta_1(F_T) = N - 2$.
3. **Theorem 2 exact polynomial & Euclidean-division proof:** Symbolic coefficient verification of $f(s, t) = 1 - s t^2 (10 - 8 t) + s^2 t^2 (4 - 3 t^2)$, $\frac{\partial f}{\partial s}(\frac{3}{4}, t) = -t^2 (\frac{9}{2}(t - \frac{8}{9})^2 + \frac{4}{9}) \le 0$, $9 Q(t) = (-27 t^2 + 24 t + 22)(9 t^2 - 24 t + 14) + (192 t - 164)$, and $92^2 = 8464 > 8192 = 2 \cdot 64^2$.
4. **Theorem 3 exact rational root bracketing & concavity certificates:** Exact `Fraction` verification of $h(\frac{3}{4}) = -\frac{18255}{16384} < 0 < 8 = h(1)$, $h(\frac{81118711}{10^8}) < 0 < h(\frac{81118712}{10^8})$, $c^* \in (\frac{25405122}{10^7}, \frac{25405123}{10^7})$, exact polynomial expansions of $6 M_1(g), 6 M_2(g)$ and their second derivatives, and strict positivity of all endpoint and concavity inequalities for $(x_0, c) = (\frac{811}{1000}, \frac{2541}{1000})$, $(\frac{811187}{10^6}, \frac{2540513}{10^6})$, and the dyadic certificate $(\frac{13}{16}, \frac{163}{64})$ ($c = 2.546875$).

---

## 7. References

- **[AS04]** N. Alon and A. Shapira, *Testing subgraphs in directed graphs*, Journal of Computer and System Sciences **69**(3) (2004), 354–382. DOI: `10.1016/j.jcss.2004.04.008`.
- **[BZ23]** T. Bohman and E. Zhu, *On Multicolor Ramsey Numbers of Triple System Paths of Length 3*, SIAM Journal on Discrete Mathematics **37**(3) (2023), 1419–1435 (`arXiv:1907.05236`, §5). DOI: `10.1137/22M1518402`.
- **[Can26]** A. Canli (Quantavane), *Multicolour Ramsey numbers of the 3-uniform loose triangle*, unreviewed computational manuscript (November 2026), `https://github.com/arhancanli/quantavane-loose-triangle-ramsey`.
- **[CK99]** R. Csákány and J. Kahn, *A Homological Approach to Two Problems on Finite Sets*, Journal of Algebraic Combinatorics **9** (1999), 141–149. DOI: `10.1023/A:1018630111976`.
- **[EG59]** P. Erdős and T. Gallai, *On maximal paths and circuits of graphs*, Acta Mathematica Academiae Scientiarum Hungaricae **10**(3–4) (1959), 337–356. DOI: `10.1007/BF02024498`.
- **[FF87]** P. Frankl and Z. Füredi, *Exact solution of some Turán-type problems*, Journal of Combinatorial Theory, Series A **45**(2) (1987), 226–262 (Theorem 3.3). DOI: `10.1016/0097-3165(87)90016-1`.
- **[FFGHS26]** P. Frankl, Z. Füredi, I. Goorevitch, R. Holzman, and G. Simonyi, *Triangle-Free Triple Systems*, The Electronic Journal of Combinatorics **33**(2) (2026), #P2.34 (`arXiv:2405.16452`). DOI: `10.37236/14115`.
- **[GR12]** A. Gyárfás and G. Raeisi, *The Ramsey Number of Loose Triangles and Quadrangles in Hypergraphs*, The Electronic Journal of Combinatorics **19**(2) (2012), #P30. DOI: `10.37236/2346`.
- **[Rad26]** S. P. Radziszowski, *Small Ramsey Numbers*, The Electronic Journal of Combinatorics, Dynamic Survey **DS1**, Revision #18 (April 24, 2026), §7.2.2(a). DOI: `10.37236/21`.
- **[RS78]** I. Z. Ruzsa and E. Szemerédi, *Triple systems with no six points carrying three triangles*, in *Combinatorics* (Proc. Fifth Hungarian Colloq., Keszthely, 1976), Vol. II, Colloq. Math. Soc. János Bolyai **18**, North-Holland, Amsterdam (1978), 939–945.
