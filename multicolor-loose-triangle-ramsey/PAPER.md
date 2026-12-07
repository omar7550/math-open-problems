# Uniformity-Independent Linear Upper Bounds for Multicolor Loose Triangle Ramsey Numbers

## Abstract

For integers $r \ge 3$ and $k \ge 1$, let $C_3^r$ denote the $r$-uniform loose triangle (three $r$-edges on $3r - 3$ vertices meeting pairwise in three distinct vertices), and let $R_k(C_3^r)$ be its $k$-color hypergraph Ramsey number. In 2012, Gyárfás and Raeisi proved $k + 5 \le R_k(C_3^3) \le 3k$ for $k \ge 3$ (Radziszowski's Dynamic Survey DS1, revision #18, §7.2.2(a)), while for general uniformity $r \ge 4$ the classical Turán number $\mathrm{ex}(n, C_3^r) = \binom{n - 1}{r - 1}$ of Frankl and Füredi yields only the uniformity-dependent upper bound $R_k(C_3^r) \le rk$ (for $k \ge k_T(r)$). For loose $3$-paths $P_3^r$, Łuczak, Polcyn, and Ruciński (2018; preprint 2017) proved the uniformity-independent bound $R_k(P_3^r) \le 250k$, leaving open whether $R_k(C_3^r)/k$ is bounded independently of $r$.

We prove the first uniformity-independent linear upper bounds for multicolor loose triangle Ramsey numbers, approaching $2k$ for large uniformities:

1. **Uniform bound across all uniformities (Theorem 1).** For every integer $r \ge 3$, there exists $k_0(r)$ such that for every integer $k \ge k_0(r)$,
   $$R_k(C_3^r) \le 30k.$$
2. **Asymptotic $(2 + \varepsilon)k$ bound and explicit low-constant thresholds (Theorem 2).** For every $\varepsilon > 0$, there exists $r_0(\varepsilon)$ such that for every integer $r \ge r_0(\varepsilon)$ and every integer $k \ge k_0(r, \varepsilon)$,
   $$R_k(C_3^r) \le (2 + \varepsilon)k.$$
   In particular, for sufficiently large $k \ge k_0(r)$, we obtain $R_k(C_3^r) \le 10k$ for all $r \ge 36$, $R_k(C_3^r) \le 5k$ for all $r \ge 50$, $R_k(C_3^r) \le 4k$ for all $r \ge 62$, and $R_k(C_3^r) \le 3k$ for all $r \ge 95$.

Our proof introduces two key refinements relative to the loose-path framework of [LPR18]: (i) a self-contained $10$-line sharp $(2r - 2)$-fullness lemma showing that every $C_3^r$-free $r$-graph satisfies $|\partial \mathcal{H}| \ge |\mathcal{H}|/(2r - 3)$ (eliminating the auxiliary bipartite double-counting step entirely), and (ii) a two-set core intersection plus link-core construction for rainbow loose triangles $C_3^{r - 1}$ that lowers the density threshold $\alpha$ all the way to $1/2 + \delta$, driving the Ramsey constant down from $250$ to $30$ uniformly and to $2 + \varepsilon$ asymptotically (within a factor of $2$ of the star-plus-clique lower bound $R_k(C_3^r) \ge k + 3r - 4$).

An exact rational and integer verification script (`src/verify_loose_triangles.py`) checks all rational parameter certificates, inductive monotonicity steps, finite sharpness witnesses, and algebraic inequalities without floating-point arithmetic.

---

## 1. Introduction and Background

An $r$-uniform hypergraph (or $r$-graph) $\mathcal{H} = (V, E)$ consists of a finite vertex set $V$ and a family $E \subseteq \binom{V}{r}$ of $r$-element subsets (edges). We frequently identify $\mathcal{H}$ with its edge set $E$, writing $|\mathcal{H}| = |E|$. The *shadow* of $\mathcal{H}$ is the $(r - 1)$-graph $\partial \mathcal{H} = \{S \in \binom{V}{r - 1} : S \subset e \text{ for some } e \in \mathcal{H}\}$. The *codegree* of $S \in \binom{V}{r - 1}$ is $d_{\mathcal{H}}(S) = |\{e \in \mathcal{H} : S \subset e\}|$. The *degree* of a vertex $v \in V$ is $\deg_{\mathcal{H}}(v) = |\{e \in \mathcal{H} : v \in e\}|$, its *link* is the $(r - 1)$-graph $\mathcal{H}(v) = \{e \setminus \{v\} : v \in e \in \mathcal{H}\}$ on $V \setminus \{v\}$, and $\Delta(\mathcal{H})$ and $\delta(\mathcal{H})$ denote the maximum and minimum vertex degrees of $\mathcal{H}$, respectively. For $v \in V$, we write $\mathcal{H} - v = \{e \in \mathcal{H} : v \notin e\}$.

For $r \ge 3$, the **$r$-uniform loose triangle** $C_3^r$ is the $r$-graph on $3r - 3$ vertices with three edges $e_1, e_2, e_3$ satisfying $|e_1 \cap e_2| = |e_2 \cap e_3| = |e_3 \cap e_1| = 1$ and $e_1 \cap e_2 \cap e_3 = \emptyset$. The **$k$-color Ramsey number** $R_k(C_3^r)$ is the smallest integer $N$ such that every $k$-coloring of the edges of the complete $r$-graph $K_N^{(r)}$ contains a monochromatic copy of $C_3^r$.

Whereas the multicolor Ramsey number of the graph triangle $R_k(C_3)$ grows at least exponentially in $k$, hypergraph loose triangles exhibit linear growth in $k$ for every fixed uniformity $r \ge 3$. In 2012, Gyárfás and Raeisi [GR12] proved the exact $2$-color value $R_2(C_3^r) = 3r - 2$ for all $r \ge 3$ and $R_3(C_3^3) = 8$, proved $k + 5 \le R_k(C_3^3) \le 3k + 1$ in [GR12, Proposition 13], and noted in the remark immediately following it (using uniqueness of the extremal star in [CK99]) that for $r = 3$ and all $k \ge 3$,
$$k + 5 \le R_k(C_3^3) \le 3k$$
(listed in Radziszowski's Dynamic Survey DS1 [Rad26, §7.2.2(a)]). For $r = 3$, a recent unreviewed repository [Qua26] reports $R_4(C_3^3) = 9$, $R_5(C_3^3) = 11$, and the logarithmic lower-bound improvement $R_k(C_3^3) \ge k + 6 + \lfloor \log_2(k/9) \rfloor$ for $k \ge 9$, while leaving the upper bound $R_k(C_3^3) \le 3k$ and all uniformities $r \ge 4$ untouched.

For general uniformity $r \ge 3$, coloring $K_{k + 3r - 5}^{(r)}$ with $k - 1$ stars centered at $k - 1$ vertices and assigning color $k$ to the remaining $K_{3r - 4}^{(r)}$ (which has too few vertices to contain $C_3^r$) gives the lower bound
$$R_k(C_3^r) \ge k + 3r - 4 \qquad (r \ge 3,\; k \ge 2).$$
On the upper-bound side, Frankl and Füredi [FF87] (for $r \ge 4$ and sufficiently large $n \ge n_T(r)$) and Csákány and Kahn [CK99] (for $r = 3$ and all $n \ge 6$, with uniqueness for $n \ge 8$) established the exact Turán number of the loose triangle:
$$\mathrm{ex}(n, C_3^r) = \binom{n - 1}{r - 1},$$
with the full star as the unique extremal $r$-graph. By averaging over $k$ colors on $N = rk$ vertices (using $k\binom{rk - 1}{r - 1} = \binom{rk}{r}$ and the fact that $k \ge 2$ full stars cannot be pairwise edge-disjoint), this immediately gives the uniformity-dependent upper bound
$$R_k(C_3^r) \le rk \qquad \bigl(r \ge 3,\; k \ge \max(2, \lceil n_T(r)/r \rceil)\bigr). \tag{1}$$
(Even without extremal uniqueness, $k\binom{rk}{r - 1} = \frac{rk}{rk + 1}\binom{rk + 1}{r} < \binom{rk + 1}{r}$ gives $R_k(C_3^r) \le rk + 1$.)

For the $r$-uniform loose $3$-path $P_3^r$, Łuczak, Polcyn, and Ruciński [LPR18] overcame the analogous $rk$ Turán barrier and proved $R_k(P_3^r) \le 250k$ for every $r \ge 3$ and sufficiently large $k \ge k_0(r)$ (see [LP17, BZ23] for sharper bounds in the $3$-uniform case $r = 3$). However, no uniformity-independent bound was previously known for loose triangles $C_3^r$ for any $r \ge 4$.

In this paper, we prove two main theorems establishing uniformity-independent upper bounds for $R_k(C_3^r)$ that improve both on the $rk$ Turán bound by a factor of $\Theta(r)$ and on the $250k$ constant for loose $3$-paths by nearly an order of magnitude:

- **Theorem 1.** *For every integer $r \ge 3$, there exists $k_0(r)$ such that for every integer $k \ge k_0(r)$,*
  $$R_k(C_3^r) \le 30k.$$
- **Theorem 2.** *For every $\varepsilon > 0$, there exists $r_0(\varepsilon)$ such that for every integer $r \ge r_0(\varepsilon)$ and every integer $k \ge k_0(r, \varepsilon)$,*
  $$R_k(C_3^r) \le (2 + \varepsilon)k.$$
  *Explicitly, for all $k \ge k_0(r)$: $R_k(C_3^r) \le 10k$ for all $r \ge 36$; $R_k(C_3^r) \le 5k$ for all $r \ge 50$; $R_k(C_3^r) \le 4k$ for all $r \ge 62$; and $R_k(C_3^r) \le 3k$ for all $r \ge 95$.*

---

## 2. Preliminary Structural Lemmas

We collect three elementary lemmas used throughout the proof. The first is a self-contained shadow bound for $C_3^r$-free hypergraphs obtained by adapting Kostochka, Mubayi, and Verstraëte [KMV15, Lemmas 3.1–3.2] and sharpening the fullness parameter from $3r$ to the exact threshold $2r - 2$ for $3$-cycles.

### Lemma 2.1 (Shadow Bound via Sharp $(2r - 2)$-Fullness)
Let $r \ge 3$, and let $\mathcal{H}$ be any $C_3^r$-free $r$-graph. Then
$$|\partial \mathcal{H}| \ge \frac{|\mathcal{H}|}{2r - 3}.$$

*Proof.* Call an $r$-graph $\mathcal{G}$ *$d$-full* if every $S \in \partial \mathcal{G}$ satisfies $d_{\mathcal{G}}(S) \ge d$. Starting from $\mathcal{G} = \mathcal{H}$, repeatedly choose any $S \in \partial \mathcal{G}$ with $1 \le d_{\mathcal{G}}(S) \le 2r - 3$ and delete from $\mathcal{G}$ all edges containing $S$. Each step eliminates a distinct member $S \in \partial \mathcal{H}$ permanently from $\partial \mathcal{G}$ and removes at most $2r - 3$ edges. When the process terminates, the remaining subgraph $\mathcal{G} \subseteq \mathcal{H}$ is $(2r - 2)$-full and satisfies
$$|\mathcal{G}| \ge |\mathcal{H}| - (2r - 3)|\partial \mathcal{H}|.$$

We claim that $\mathcal{G} = \emptyset$. Suppose for contradiction that $\mathcal{G}$ contains an edge $e_0$. Since $r \ge 3$, choose three distinct vertices $u_1, u_2, u_3 \in e_0$, and set $p_1 = \{u_1, u_2\}$, $p_2 = \{u_2, u_3\}$, and $p_3 = \{u_3, u_1\}$. Consider the family of all ordered triples $(e_1, e_2, e_3) \in \mathcal{G}^3$ (edges not necessarily distinct) such that $p_i \subseteq e_i$ for $i = 1, 2, 3$. This family is non-empty because $(e_0, e_0, e_0)$ belongs to it. Choose a triple $(e_1, e_2, e_3)$ maximizing the cardinality of $Y := e_1 \cup e_2 \cup e_3$.

Write $g_i = e_i \setminus p_i$ for $i \in \{1, 2, 3\}$, so $|g_i| = r - 2$ and
$$Y = \{u_1, u_2, u_3\} \cup g_1 \cup g_2 \cup g_3.$$
Hence $|Y| \le 3 + 3(r - 2) = 3r - 3$, with equality if and only if the four sets $\{u_1, u_2, u_3\}, g_1, g_2, g_3$ are pairwise disjoint. In the equality case, $e_1 \cap e_2 = \{u_2\}$, $e_2 \cap e_3 = \{u_3\}$, $e_3 \cap e_1 = \{u_1\}$, and $e_1 \cap e_2 \cap e_3 = \emptyset$, so $\{e_1, e_2, e_3\}$ is a copy of $C_3^r$ in $\mathcal{G} \subseteq \mathcal{H}$, a contradiction.

Thus $|Y| \le 3r - 4$, so the four sets $\{u_1, u_2, u_3\}, g_1, g_2, g_3$ are not pairwise disjoint. Consequently, there exist $i \in \{1, 2, 3\}$ and a vertex $v \in g_i$ such that $v \in \{u_1, u_2, u_3\} \cup \bigcup_{j \ne i} g_j$. Because every vertex of $\{u_1, u_2, u_3\}$ belongs to $\bigcup_{j \ne i} p_j \subseteq \bigcup_{j \ne i} e_j$, we have $v \in \bigcup_{j \ne i} e_j$. Set $S := e_i \setminus \{v\} \in \partial \mathcal{G}$. Since $v \in g_i = e_i \setminus p_i$, we have $p_i \subseteq S \subseteq Y$. Moreover,
$$|Y \setminus S| = |Y| - (r - 1) \le (3r - 4) - (r - 1) = 2r - 3.$$
Since $\mathcal{G}$ is $(2r - 2)$-full, there exist at least $2r - 2$ vertices $z \in V(\mathcal{G}) \setminus S$ with $S \cup \{z\} \in \mathcal{G}$, so at least one such vertex $z$ satisfies $z \notin Y$. Setting $e_i' := S \cup \{z\} \in \mathcal{G}$ preserves $p_i \subseteq e_i'$, and because $v \in \bigcup_{j \ne i} e_j$, replacing $e_i$ by $e_i'$ yields union $Y \cup \{z\}$ of cardinality $|Y| + 1$, contradicting the maximality of $|Y|$.

Therefore $\mathcal{G} = \emptyset$, which gives $|\mathcal{H}| - (2r - 3)|\partial \mathcal{H}| \le 0$ and completes the proof. $\square$

### Remark 2.1 (Sharpness of $(2r - 2)$-Fullness)
The $(2r - 2)$-fullness threshold in Lemma 2.1 is sharp for every $r \ge 3$: the complete $r$-graph $K_{3r - 4}^{(r)}$ is $(2r - 3)$-full (every $(r - 1)$-subset has codegree $(3r - 4) - (r - 1) = 2r - 3$) and $C_3^r$-free (since it has only $3r - 4 < 3r - 3$ vertices).

### Lemma 2.2 (Minimum-Degree Sub-Hypergraph; cf. [LPR18, Fact 5])
Let $s \ge 2$, and let $\mathcal{G}$ be a non-empty $s$-graph on $m$ vertices. Then $\mathcal{G}$ contains a non-empty sub-hypergraph $\mathcal{G}' \subseteq \mathcal{G}$ with minimum degree
$$\delta(\mathcal{G}') > \frac{|\mathcal{G}|}{m}.$$

*Proof.* For any sub-hypergraph $\mathcal{G}'$ of $\mathcal{G}$, write $V(\mathcal{G}')$ for its set of non-isolated vertices (vertices of degree at least $1$ in $\mathcal{G}'$). Among all non-empty sub-hypergraphs of $\mathcal{G}$, choose $\mathcal{G}'$ maximizing $|\mathcal{G}'|/|V(\mathcal{G}')|$ and, subject to this, minimizing $|V(\mathcal{G}')|$. Since $\mathcal{G}'$ is non-empty and $s \ge 2$, we have $|V(\mathcal{G}')| \ge s \ge 2$. If some vertex $v \in V(\mathcal{G}')$ satisfied $\deg_{\mathcal{G}'}(v) \le |\mathcal{G}|/m \le |\mathcal{G}'|/|V(\mathcal{G}')|$, then $\deg_{\mathcal{G}'}(v) \le |\mathcal{G}'|/2 < |\mathcal{G}'|$, so deleting $v$ leaves a non-empty sub-hypergraph $\mathcal{G}' - v$ with $1 \le |V(\mathcal{G}' - v)| \le |V(\mathcal{G}')| - 1$ and
$$\frac{|\mathcal{G}' - v|}{|V(\mathcal{G}' - v)|} \ge \frac{|\mathcal{G}'| - \deg_{\mathcal{G}'}(v)}{|V(\mathcal{G}')| - 1} \ge \frac{|\mathcal{G}'| - |\mathcal{G}'|/|V(\mathcal{G}')|}{|V(\mathcal{G}')| - 1} = \frac{|\mathcal{G}'|}{|V(\mathcal{G}')|},$$
contradicting the minimality of $|V(\mathcal{G}')|$. $\square$

### Lemma 2.3 (Vertex-Set Lower Bound from Minimum Degree; cf. [LPR18, Claim 8])
Let $s \ge 2$, $a \ge 1$, and $n > a + s - 1$ be integers, and let $c \in (0, 1]$. If $\mathcal{G}'$ is a non-empty $s$-graph with minimum degree $\delta(\mathcal{G}') \ge c \binom{n - a}{s - 1}$, then
$$|V(\mathcal{G}')| \ge c^{\frac{1}{s - 1}}(n - a) + 1.$$

*Proof.* Set $x = |V(\mathcal{G}')| - 1$ and $y = n - a$. Since $\mathcal{G}'$ is non-empty, $x \ge s - 1$. If $x \ge y$, then $|V(\mathcal{G}')| = x + 1 \ge y + 1 \ge c^{1/(s - 1)}y + 1$ since $c \le 1$. Assume now that $s - 1 \le x < y$. For any $v \in V(\mathcal{G}')$, we have $\binom{x}{s - 1} \ge \deg_{\mathcal{G}'}(v) \ge \delta(\mathcal{G}') \ge c\binom{y}{s - 1}$. Because $x < y$, every $j \in \{0, 1, \dots, s - 2\}$ satisfies $\frac{x - j}{y - j} \le \frac{x}{y}$, so
$$c \le \frac{\binom{x}{s - 1}}{\binom{y}{s - 1}} = \prod_{j = 0}^{s - 2} \frac{x - j}{y - j} \le \left(\frac{x}{y}\right)^{s - 1}.$$
Taking $(s - 1)$-th roots yields $x \ge c^{1/(s - 1)}y$, i.e., $|V(\mathcal{G}')| \ge c^{1/(s - 1)}(n - a) + 1$. $\square$

---

## 3. Star Dominance for $C_3^r$-Free Hypergraphs

We now prove the $C_3^r$ analogue of [LPR18, Proposition 7]: once a $C_3^r$-free $r$-graph has a vertex of large degree, almost all edges must contain that vertex. Unlike the $P_3^r$ case—where edges avoiding $v$ must be completely disjoint from the link core $V(F)$—here an edge avoiding $v$ may intersect $V(F)$ in at most one vertex, which we control via the Turán number of $C_3^{r - 1}$.

### Proposition 3.1 (Giant Star Dominance)
Let $r \ge 4$ and $b \in (0, 1)$. Set $\theta_F = \left(\frac{b}{r - 1}\right)^{\frac{1}{r - 2}}$. There exist constants $C_0(r), C_1(r) \ge 0$ and $n_1(r, b)$ such that for every $n \ge n_1(r, b)$, every $C_3^r$-free $r$-graph $\mathcal{H}$ on $n$ vertices, and every vertex $v \in V(\mathcal{H})$ satisfying $\deg_{\mathcal{H}}(v) \ge b\binom{n - 1}{r - 1}$, we have
$$|\mathcal{H} - v| \le (r + 2)(1 - \theta_F)^{r - 2}\binom{n - 1}{r - 1} + C_0(r) + (n - 1)C_1(r).$$

*Proof.* Let $\mathcal{L} = \mathcal{H}(v)$ be the link $(r - 1)$-graph of $v$ on $V(\mathcal{H}) \setminus \{v\}$ ($n - 1$ vertices). Then $|\mathcal{L}| = \deg_{\mathcal{H}}(v) \ge b\binom{n - 1}{r - 1}$. Since $r - 1 \ge 3 \ge 2$, Lemma 2.2 gives a non-empty sub-$(r - 1)$-graph $F \subseteq \mathcal{L}$ with
$$\delta(F) > \frac{|\mathcal{L}|}{n - 1} \ge \frac{b}{n - 1}\binom{n - 1}{r - 1} = \frac{b}{r - 1}\binom{n - 2}{r - 2}.$$
By Lemma 2.3 (with $s = r - 1$, $a = 2$, $c = b/(r - 1)$),
$$|V(F)| \ge \theta_F (n - 2) + 1.$$

**Claim 3.2.** *For $n > 2 + \frac{(2r - 3)(r - 1)(r - 2)}{b}$, every edge $e \in \mathcal{H} - v$ satisfies $|e \cap V(F)| \le 1$.*

*Proof of Claim 3.2.* Suppose for contradiction that some $e \in \mathcal{H} - v$ contains two distinct vertices $w_1, w_2 \in e \cap V(F)$. The number of $(r - 1)$-subsets of $V(\mathcal{H}) \setminus \{v\}$ containing $w_1$ and at least one other vertex of $e$ is at most $(r - 1)\binom{n - 3}{r - 3}$. Since
$$\frac{(2r - 3)\binom{n - 3}{r - 3}}{\frac{b}{r - 1}\binom{n - 2}{r - 2}} = \frac{(2r - 3)(r - 1)(r - 2)}{b(n - 2)} < 1,$$
we have $\deg_F(w_1) > (r - 1)\binom{n - 3}{r - 3}$, so there exists $f_1 \in F$ with $f_1 \cap e = \{w_1\}$. Next, $|(e \cup f_1) \setminus \{w_2\}| = 2r - 3$, so the number of $(r - 1)$-subsets of $V(\mathcal{H}) \setminus \{v\}$ containing $w_2$ and intersecting $(e \cup f_1) \setminus \{w_2\}$ is at most $(2r - 3)\binom{n - 3}{r - 3} < \deg_F(w_2)$. Hence there exists $f_2 \in F$ with $f_2 \cap (e \cup f_1) = \{w_2\}$.

Set $e_1 = f_1 \cup \{v\} \in \mathcal{H}$ and $e_2 = f_2 \cup \{v\} \in \mathcal{H}$. Since $v \notin e$ and $w_2 \in e \setminus \{w_1\}$ implies $w_2 \notin f_1$ (hence $f_1 \cap f_2 = \emptyset$), we obtain $e \cap e_1 = \{w_1\}$, $e \cap e_2 = \{w_2\}$, $e_1 \cap e_2 = \{v\}$, and $e \cap e_1 \cap e_2 = \emptyset$. Thus $\{e, e_1, e_2\}$ is a copy of $C_3^r$ in $\mathcal{H}$, a contradiction. $\blacksquare$

Now set $U = V(\mathcal{H}) \setminus (V(F) \cup \{v\})$ and $u = |U| = n - 1 - |V(F)|$. Using $|V(F)| \ge \theta_F(n - 2) + 1$, we have
$$u \le (n - 2)(1 - \theta_F) < n - 1.$$
By Claim 3.2, we partition $\mathcal{H} - v = \mathcal{H}_0 \sqcup \mathcal{H}_1$, where $\mathcal{H}_0 = \{e \in \mathcal{H} - v : e \subseteq U\}$ and $\mathcal{H}_1 = \{e \in \mathcal{H} - v : |e \cap V(F)| = 1\}$.

1. Since $\mathcal{H}_0$ is a $C_3^r$-free $r$-graph on $u$ vertices, the Frankl–Füredi Turán theorem [FF87] (valid for $u \ge n_T(r)$) together with the trivial bound $\binom{u}{r} \le \binom{n_T(r)}{r}$ for $u < n_T(r)$ gives
   $$|\mathcal{H}_0| \le \binom{u - 1}{r - 1} + C_0(r), \qquad C_0(r) := \binom{n_T(r)}{r},$$
   with the standard convention $\binom{x}{k} = 0$ whenever $x < k$.
2. Every edge of $\mathcal{H}_1$ has the form $S \cup \{x\}$ with $S \in \binom{U}{r - 1}$ and $x \in V(F)$. Define the $(r - 1)$-graph on $U$:
   $$\mathcal{M} = \left\{S \in \binom{U}{r - 1} : |\{x \in V(F) : S \cup \{x\} \in \mathcal{H}_1\}| \ge 3\right\}.$$
   We observe that $\mathcal{M}$ is $C_3^{r - 1}$-free: if $S_1, S_2, S_3 \in \mathcal{M}$ formed a $C_3^{r - 1}$ in $U$, then because $V(F) \cap U = \emptyset$ and each $S_i$ has at least $3$ extensions in $V(F)$, we could greedily choose three pairwise distinct vertices $x_1, x_2, x_3 \in V(F)$ with $S_i \cup \{x_i\} \in \mathcal{H}_1$, yielding a copy of $C_3^r$ in $\mathcal{H}$. Since $r - 1 \ge 3$, the Turán theorem for $C_3^{r - 1}$ ([FF87] for $r \ge 5$, [CK99] for $r = 4$) gives
   $$|\mathcal{M}| \le \binom{u - 1}{r - 2} + C_1(r), \qquad C_1(r) := \binom{n_T(r - 1)}{r - 1}.$$
   Summing extensions over $S \in \binom{U}{r - 1} \setminus \mathcal{M}$ (at most $2$ each) and $S \in \mathcal{M}$ (at most $|V(F)| \le n - 1$ each) yields
   $$|\mathcal{H}_1| \le 2\binom{u}{r - 1} + (n - 1)\binom{u - 1}{r - 2} + (n - 1)C_1(r).$$

Finally, using $u \le (1 - \theta_F)(n - 2) < n - 1$, we bound the binomial terms:
$$\binom{u - 1}{r - 1} + 2\binom{u}{r - 1} \le 3\binom{u}{r - 1} \le 3\left(\frac{u}{n - 1}\right)^{r - 1}\binom{n - 1}{r - 1} \le 3(1 - \theta_F)^{r - 1}\binom{n - 1}{r - 1},$$
and, using $(n - 1)\binom{n - 2}{r - 2} = (r - 1)\binom{n - 1}{r - 1}$ together with $u - 1 < u \le (1 - \theta_F)(n - 2)$,
$$(n - 1)\binom{u - 1}{r - 2} = (r - 1)\binom{n - 1}{r - 1}\frac{\binom{u - 1}{r - 2}}{\binom{n - 2}{r - 2}} \le (r - 1)\left(\frac{u - 1}{n - 2}\right)^{r - 2}\binom{n - 1}{r - 1} \le (r - 1)(1 - \theta_F)^{r - 2}\binom{n - 1}{r - 1}.$$
Adding $|\mathcal{H}_0|$ and $|\mathcal{H}_1|$ and using $3(1 - \theta_F)^{r - 1} + (r - 1)(1 - \theta_F)^{r - 2} \le (r + 2)(1 - \theta_F)^{r - 2}$ completes the proof. $\square$

---

## 4. High Density Implies Large Maximum Degree and Stability

We formulate the exact rational parameter inequalities that govern our stability lemma and Ramsey deduction. Given $A > 2$, an integer $r \ge 4$, and real parameters $0 < \rho < \beta < \alpha < 1 - \frac{1}{A}$, consider the five conditions:
$$\begin{aligned}
(\text{E1}) &\quad (A - 1)\left(1 - \frac{1}{A}\right)^{r - 1} > r \alpha^r, \\
(\text{E2}) &\quad 36\, r (2r - 3)\, \beta^r < \alpha^r, \\
(\text{E3}) &\quad 12\, r^2 (r - 1)(2r - 3) < 2^{r - 3} \alpha^r, \\
(\text{E4a}) &\quad (r - 1)\, \rho^{r - 2} \le \beta^r, \\
(\text{E4b}) &\quad (r + 2)(1 - \rho)^{r - 2} < \alpha^r.
\end{aligned}$$

### Proposition 4.1 (High Density Forces High Maximum Degree)
Let $r \ge 4$ and $0 < \beta < \alpha < 1$ satisfy (E2) and (E3). Then there exists $n_2(r, \alpha, \beta)$ such that for every $n \ge n_2(r, \alpha, \beta)$, every $C_3^r$-free $r$-graph $\mathcal{H}$ on $n$ vertices with $|\mathcal{H}| \ge \alpha^r \binom{n - 1}{r - 1}$ satisfies
$$\Delta(\mathcal{H}) \ge \beta^r \binom{n - 1}{r - 1}.$$

The proof follows the scheme of [LPR18, Proposition 10] (one chosen vertex $v_f$ per shadow set, a random bipartition with probability $1/r$, a greedy three-way split, and a rainbow structure lifted through the $v_{f_i}$). The new ingredients are the two-set intersection $V(G_1) \cap V(G_3)$ and the link core $M_3$, which replace the three-set intersection of [LPR18] and allow density thresholds just above $1/2$.

*Proof.* Suppose for contradiction that $|\mathcal{H}| \ge \alpha^r \binom{n - 1}{r - 1}$ and $\Delta(\mathcal{H}) < \beta^r \binom{n - 1}{r - 1}$. Let $\mathcal{F} = \partial \mathcal{H}$. By Lemma 2.1,
$$|\mathcal{F}| \ge \frac{|\mathcal{H}|}{2r - 3} \ge \frac{\alpha^r}{2r - 3}\binom{n - 1}{r - 1}.$$
For each $f \in \mathcal{F}$, fix a single vertex $v_f \in V(\mathcal{H}) \setminus f$ such that $\{v_f\} \cup f \in \mathcal{H}$. For every $v \in V(\mathcal{H})$, the number of $f \in \mathcal{F}$ with $v_f = v$ is at most $\deg_{\mathcal{H}}(v) \le \Delta(\mathcal{H}) < \beta^r \binom{n - 1}{r - 1}$.

Form a random bipartition $V(\mathcal{H}) = U_1 \sqcup U_2$ by placing each vertex independently into $U_1$ with probability $1/r$ and into $U_2$ with probability $1 - 1/r$. Call $f \in \mathcal{F}$ *proper* if $v_f \in U_1$ and $f \subseteq U_2$. Because $\left(1 + \frac{1}{r - 1}\right)^{r - 1} = \sum_{j = 0}^{r - 1} \binom{r - 1}{j} (r - 1)^{-j} \le 1 + 1 + \sum_{j = 2}^{r - 1} \frac{1}{j!} < 2 + \sum_{j = 2}^{\infty} 2^{-(j - 1)} = 3$, every $f \in \mathcal{F}$ satisfies
$$\mathbb{P}(f \text{ is proper}) = \frac{1}{r}\left(1 - \frac{1}{r}\right)^{r - 1} = \frac{1}{r\left(1 + \frac{1}{r - 1}\right)^{r - 1}} > \frac{1}{3r}.$$
Hence there exists a bipartition $V(\mathcal{H}) = U_1 \sqcup U_2$ having at least
$$S \binom{n - 1}{r - 1}, \qquad S := \frac{\alpha^r}{3r(2r - 3)},$$
proper $(r - 1)$-sets. For each $v \in U_1$, set $\mathcal{F}_v = \{f \in \mathcal{F} : v_f = v \text{ and } f \subseteq U_2\}$ and $\varphi_v = |\mathcal{F}_v|/\binom{n - 1}{r - 1}$. Then $\sum_{v \in U_1} \varphi_v \ge S$ and $\varphi_v < \beta^r$ for every $v \in U_1$.

Partition $U_1$ greedily into three subsets $W_1, W_2, W_3$ by ordering $U_1$ arbitrarily and placing each vertex into a part $W_i$ with currently minimum sum $S_i = \sum_{v \in W_i} \varphi_v$. After all vertices are placed, assume without loss of generality that $S_1 \le S_2 \le S_3$. Because $S_3 \ge S/3 > 0$, the part $W_3$ is non-empty; consider the last vertex $v^*$ placed into $W_3$. Immediately before placing $v^*$, the sum in $W_3$ was $S_3 - \varphi_{v^*} \le S_1$, so $S_3 - S_1 \le \varphi_{v^*} < \beta^r$. Consequently $S \le S_1 + S_2 + S_3 < 3S_1 + 2\beta^r$. Condition (E2) states precisely that $\beta^r < \frac{S}{12}$, which yields
$$S_1 > \frac{S}{3} - \frac{2}{3}\beta^r > \frac{S}{3} - \frac{S}{18} > \frac{S}{4}.$$

For each $i \in \{1, 2, 3\}$, define the $(r - 1)$-graph $\mathcal{C}_i = \bigcup_{v \in W_i} \mathcal{F}_v$ on $U_2$. Because the sets $\mathcal{F}_v$ are pairwise disjoint, $|\mathcal{C}_i| = S_i \binom{n - 1}{r - 1} \ge \frac{S}{4}\binom{n - 1}{r - 1}$. Viewing each $\mathcal{C}_i$ on its vertex set (of size at most $n$) and applying Lemma 2.2 (valid since $r - 1 \ge 3 \ge 2$), we obtain a non-empty sub-$(r - 1)$-graph $G_i \subseteq \mathcal{C}_i$ with
$$\delta(G_i) > \frac{|\mathcal{C}_i|}{n} \ge \frac{S}{4n}\binom{n - 1}{r - 1} = \frac{S}{4(r - 1)} \cdot \frac{n - 1}{n}\binom{n - 2}{r - 2} \ge \gamma \binom{n - 2}{r - 2},$$
where we used $\frac{n - 1}{n(r - 1)} \ge \frac{1}{r}$ (valid for all $n \ge r$) and set
$$\gamma := \frac{S}{4r} = \frac{\alpha^r}{12 r^2 (2r - 3)} < 1.$$

By Lemma 2.3 (with $s = r - 1$, $a = 2$, $c = \gamma$), each $G_i$ ($i = 1, 2, 3$) satisfies
$$|V(G_i)| \ge \theta_G (n - 2) + 1, \qquad \theta_G := \gamma^{\frac{1}{r - 2}}.$$
Define $\theta_Z := \left(\frac{\gamma}{r - 1}\right)^{\frac{1}{r - 3}}$. Condition (E3) is algebraically identical to $\frac{\gamma}{r - 1} > \left(\frac{1}{2}\right)^{r - 3}$, which gives
$$\theta_Z > \frac{1}{2}.$$
Moreover, because $\gamma < 1 \le (r - 1)^{r - 2}$, raising both sides to the appropriate powers shows $\left(\frac{\gamma}{r - 1}\right)^{r - 2} < \gamma^{r - 3}$, hence $\theta_Z < \theta_G$. Thus $\theta_G > \theta_Z > \frac{1}{2}$, which immediately yields three strict inequalities:
1. $2\theta_G - 1 > 0$;
2. $1 - \theta_G < \theta_G \implies (1 - \theta_G)^{r - 2} < \theta_G^{r - 2} = \gamma$;
3. $1 - \theta_Z < \theta_Z \implies (1 - \theta_Z)^{r - 2} < \theta_Z^{r - 2} = \theta_Z \cdot \frac{\gamma}{r - 1} < \gamma$.

We now build a rainbow loose triangle $\{f_1, f_2, f_3\}$ with $f_i \in G_i$ ($i = 1, 2, 3$):
- **Choice of $w_1$ and link core $M_3$.** Since $|V(G_1)| + |V(G_3)| - n \ge 2\theta_G(n - 2) + 2 - n = (2\theta_G - 1)(n - 2) > 0$, the intersection $V(G_1) \cap V(G_3)$ is non-empty. Pick $w_1 \in V(G_1) \cap V(G_3)$. The link $(r - 2)$-graph $L_3(w_1) = \{f \setminus \{w_1\} : w_1 \in f \in G_3\}$ has vertex set inside $V(G_3) \setminus \{w_1\}$ (size at most $n - 1$) and $|L_3(w_1)| = \deg_{G_3}(w_1) \ge \gamma\binom{n - 2}{r - 2}$. Applying Lemma 2.2 (valid since $r - 2 \ge 2$) yields a non-empty sub-$(r - 2)$-graph $M_3 \subseteq L_3(w_1)$ with
  $$\delta(M_3) > \frac{|L_3(w_1)|}{n - 1} \ge \frac{\gamma}{n - 1}\binom{n - 2}{r - 2} = \frac{\gamma}{r - 2}\cdot \frac{n - 2}{n - 1}\binom{n - 3}{r - 3} \ge \frac{\gamma}{r - 1}\binom{n - 3}{r - 3},$$
  where $\frac{n - 2}{(n - 1)(r - 2)} \ge \frac{1}{r - 1}$ holds for all $n \ge r$. Setting $Z_3 := V(M_3) \subseteq V(G_3) \setminus \{w_1\}$, Lemma 2.3 (with $s = r - 2$, $a = 3$, $c = \gamma/(r - 1)$) gives
  $$|Z_3| \ge \theta_Z(n - 3) + 1.$$
- **Choice of $f_1 \in G_1$ and $w_2$.** The number of $(r - 1)$-subsets of $V(\mathcal{H})$ containing $w_1$ and disjoint from $V(G_2) \setminus \{w_1\}$ is at most $\binom{n - |V(G_2)|}{r - 2}$. Since $n - |V(G_2)| \le (1 - \theta_G)(n - 2) + 1$, as $n \to \infty$ the ratio $\binom{n - |V(G_2)|}{r - 2} / \binom{n - 2}{r - 2}$ is bounded above by $(1 - \theta_G)^{r - 2} + o(1) < \gamma$ by inequality (2). Hence for sufficiently large $n$ there exists $f_1 \in G_1$ containing $w_1$ and at least one vertex $w_2 \in V(G_2) \setminus \{w_1\}$.
- **Choice of $f_2 \in G_2$ and $w_3$.** Among $(r - 1)$-subsets of $V(\mathcal{H})$ containing $w_2$, at most $(r - 2)\binom{n - 2}{r - 3} = O_r(n^{r - 3})$ intersect $f_1 \setminus \{w_2\}$, and at most $\binom{n - |Z_3|}{r - 2}$ are disjoint from $Z_3 \setminus \{w_2\}$. Since $n - |Z_3| \le (1 - \theta_Z)(n - 3) + 2$, the sum of these two counts divided by $\binom{n - 2}{r - 2}$ is at most $(1 - \theta_Z)^{r - 2} + o(1) < \gamma$ by inequality (3). Hence for sufficiently large $n$ there exists $f_2 \in G_2$ such that $f_2 \cap f_1 = \{w_2\}$ and $f_2$ contains at least one vertex $w_3 \in Z_3 \setminus \{w_2\}$. Because $f_2 \cap f_1 = \{w_2\}$, we automatically have $w_3 \notin f_1$, so $w_1, w_2, w_3$ are three pairwise distinct vertices.
- **Choice of $f_3 \in G_3$.** Since $w_3 \in Z_3 = V(M_3)$, there are at least $\delta(M_3) \ge \frac{\gamma}{r - 1}\binom{n - 3}{r - 3}$ edges $h \in M_3$ containing $w_3$. The set $T := (f_1 \cup f_2) \setminus \{w_1, w_3\}$ has size $2r - 5$, so at most $(2r - 5)\binom{n - 4}{r - 4} = O_r(n^{r - 4})$ edges $h \in M_3$ containing $w_3$ intersect $T$. For sufficiently large $n$, there exists $h \in M_3$ containing $w_3$ and disjoint from $T$. Set $f_3 := h \cup \{w_1\} \in G_3$. Since $h \in L_3(w_1)$, we have $w_1 \notin h$, so $h \cap (f_1 \cup f_2) = \{w_3\}$. Because $w_3 \notin f_1$ and $w_1 \notin f_2$, we obtain $f_1 \cap f_2 = \{w_2\}$, $f_2 \cap f_3 = \{w_3\}$, and $f_1 \cap f_3 = \{w_1\}$.

Finally, set $e_i := f_i \cup \{v_{f_i}\} \in \mathcal{H}$ for $i = 1, 2, 3$. Since $f_i \in G_i \subseteq \mathcal{C}_i$, we have $f_i \subseteq U_2$ and $v_{f_i} \in W_i \subseteq U_1$. Because $U_1 \cap U_2 = \emptyset$ and $W_1, W_2, W_3$ are pairwise disjoint, the three vertices $v_{f_1}, v_{f_2}, v_{f_3}$ are pairwise distinct and disjoint from $f_1 \cup f_2 \cup f_3$. Therefore $e_1 \cap e_2 = \{w_2\}$, $e_2 \cap e_3 = \{w_3\}$, $e_1 \cap e_3 = \{w_1\}$, and $e_1 \cap e_2 \cap e_3 = \emptyset$: $\{e_1, e_2, e_3\}$ is a copy of $C_3^r$ in $\mathcal{H}$, a contradiction. $\square$

### Lemma 4.2 (Unified Stability and Ramsey Deduction)
Let $A > 2$, let $r \ge 4$ be an integer, and suppose there exist real numbers $0 < \rho < \beta < \alpha < 1 - \frac{1}{A}$ satisfying (E1), (E2), (E3), (E4a), and (E4b). Then:
1. **(Stability.)** There exists $n_0 = n_0(r, \alpha, \beta, \rho)$ such that every $C_3^r$-free $r$-graph $\mathcal{H}$ on $n \ge n_0$ vertices contains a vertex $v$ with
   $$\deg_{\mathcal{H}}(v) > |\mathcal{H}| - \alpha^r \binom{n - 1}{r - 1}.$$
2. **(Ramsey upper bound.)** There exists $k_0 = k_0(r, A, \alpha, \beta, \rho)$ such that for every integer $k \ge k_0$,
   $$R_k(C_3^r) \le \lfloor A k \rfloor \le A k.$$

*Proof.*
**(1)** If $|\mathcal{H}| < \alpha^r \binom{n - 1}{r - 1}$, any vertex $v \in V(\mathcal{H})$ satisfies $\deg_{\mathcal{H}}(v) \ge 0 > |\mathcal{H}| - \alpha^r \binom{n - 1}{r - 1}$. Assume $|\mathcal{H}| \ge \alpha^r \binom{n - 1}{r - 1}$. By (E2), (E3), and Proposition 4.1 (for $n \ge n_2$), there exists $v \in V(\mathcal{H})$ with $\deg_{\mathcal{H}}(v) \ge \beta^r \binom{n - 1}{r - 1}$. Applying Proposition 3.1 with $b = \beta^r$ yields $\theta_F = \left(\frac{\beta^r}{r - 1}\right)^{1/(r - 2)} \ge \rho$ by (E4a), whence $(r + 2)(1 - \theta_F)^{r - 2} \le (r + 2)(1 - \rho)^{r - 2} < \alpha^r$ by (E4b). Since $C_0(r) + (n - 1)C_1(r) = O_r(n) = o\left(\binom{n - 1}{r - 1}\right)$ for $r \ge 4$, for all sufficiently large $n \ge n_0(r)$ we conclude $|\mathcal{H} - v| < \alpha^r \binom{n - 1}{r - 1}$, i.e., $\deg_{\mathcal{H}}(v) > |\mathcal{H}| - \alpha^r \binom{n - 1}{r - 1}$.

**(2)** Let $k \ge k_0(r)$ with $N := \lfloor A k \rfloor \ge n_0(r)$, and suppose for contradiction that $E(K_N^{(r)})$ is $k$-colored into $C_3^r$-free color classes $\mathcal{H}_1, \dots, \mathcal{H}_k$. For each $c \in \{1, \dots, k\}$, pick a vertex $v_c$ satisfying part (1) for $\mathcal{H}_c$, and let $R = \{v_1, \dots, v_k\}$ (so $|R| \le k$). Set $W = V(K_N^{(r)}) \setminus R$; then $|W| \ge N - k = \lfloor (A - 1)k \rfloor$. Every edge of $K_N^{(r)}$ contained in $W$ belongs to $\mathcal{H}_c - v_c$ for its color $c$, so
$$\binom{|W|}{r} \le \sum_{c = 1}^k |\mathcal{H}_c - v_c| < k \cdot \alpha^r \binom{N - 1}{r - 1}.$$
On the other hand, as $k \to \infty$ (with $r$ and $A$ fixed),
$$\frac{\binom{\lfloor (A - 1)k \rfloor}{r}}{k \cdot \alpha^r \binom{\lfloor A k \rfloor - 1}{r - 1}} \longrightarrow \frac{(A - 1)^r / r!}{\alpha^r A^{r - 1} / (r - 1)!} = \frac{(A - 1)\left(1 - \frac{1}{A}\right)^{r - 1}}{r \alpha^r} > 1$$
by (E1). Hence for all sufficiently large $k \ge k_0(r)$, $\binom{|W|}{r} > k \cdot \alpha^r \binom{N - 1}{r - 1}$, a contradiction. $\square$

---

## 5. Proofs of Theorems 1 and 2

To verify (E1)–(E4b) for **every** integer $r \ge r_0$ simultaneously from a finite check at $r = r_0$, we record the following elementary ratio-monotonicity criterion.

### Lemma 5.1 (Inductive Certificate Criterion for All $r \ge r_0$)
Fix $A > 2$, an integer $r_0 \ge 4$, and real parameters $0 < \rho < \beta < \alpha < 1 - \frac{1}{A}$ such that
$$\lambda_1 := \frac{1 - 1/A}{\alpha} > 1, \quad \lambda_2 := \frac{\alpha}{\beta} > 1, \quad \lambda_3 := 2\alpha > 1, \quad \lambda_{4a} := \frac{\beta}{\rho} > 1, \quad \lambda_{4b} := \frac{\alpha}{1 - \rho} > 1.$$
Suppose that:
1. All five inequalities (E1), (E2), (E3), (E4a), and (E4b) hold at $r = r_0$; and
2. The five polynomial one-step ratios at $r = r_0$ satisfy
   $$\frac{r_0 + 1}{r_0} \le \lambda_1, \quad \frac{(r_0 + 1)(2r_0 - 1)}{r_0(2r_0 - 3)} \le \lambda_2, \quad \frac{(r_0 + 1)^2 r_0 (2r_0 - 1)}{r_0^2(r_0 - 1)(2r_0 - 3)} \le \lambda_3, \quad \frac{r_0}{r_0 - 1} \le \lambda_{4a}, \quad \frac{r_0 + 3}{r_0 + 2} \le \lambda_{4b}.$$

Then (E1), (E2), (E3), (E4a), and (E4b) hold for **every** integer $r \ge r_0$.

*Proof.* Rewrite each inequality in the form $P(r) < C \lambda^r$ (or $\le$ for (E4a)):
- (E1): $r < \frac{A - 1}{1 - 1/A} \lambda_1^r$, with $P_1(r) = r$;
- (E2): $36 r(2r - 3) < \lambda_2^r$, with $P_2(r) = r(2r - 3)$;
- (E3): $96 r^2(r - 1)(2r - 3) < \lambda_3^r$, with $P_3(r) = r^2(r - 1)(2r - 3)$;
- (E4a): $r - 1 \le \rho^2 \lambda_{4a}^r$, with $P_{4a}(r) = r - 1$;
- (E4b): $r + 2 < (1 - \rho)^2 \lambda_{4b}^r$, with $P_{4b}(r) = r + 2$.

Each one-step ratio $P(r + 1)/P(r)$ is a product of factors of the form $1 + \frac{1}{r}$, $1 + \frac{1}{r - 1}$, $1 + \frac{1}{r + 2}$, and $1 + \frac{2}{2r - 3}$, each positive and strictly decreasing in $r$ for $r \ge 4$. Hence $P(r + 1)/P(r) \le P(r_0 + 1)/P(r_0) \le \lambda$ for every $r \ge r_0$. By induction on $r \ge r_0$, $P(r) < C\lambda^r$ implies $P(r + 1) \le \lambda P(r) < C\lambda^{r + 1}$ (and similarly with $\le$ for (E4a)). $\square$

### Proof of Theorem 1 ($R_k(C_3^r) \le 30k$ for all $r \ge 3$)
- For $3 \le r \le 30$: by the Frankl–Füredi [FF87] / Csákány–Kahn [CK99] Turán theorem and equation (1), $R_k(C_3^r) \le rk \le 30k$ for all $k \ge \max(2, \lceil n_T(r)/r \rceil)$.
- For $r \ge 31$: choose the exact rational certificate
  $$A = 30, \qquad r_0 = 31, \qquad \alpha = \frac{93}{100}, \qquad \beta = \frac{23}{100}, \qquad \rho = \frac{9}{50}.$$
  The five growth ratios are $\lambda_1 = \frac{29/30}{93/100} = \frac{290}{279} > \frac{32}{31}$, $\lambda_2 = \frac{93}{23} > 4$, $\lambda_3 = \frac{93}{50} > \frac{18}{10}$, $\lambda_{4a} = \frac{23}{18} > \frac{31}{30}$, and $\lambda_{4b} = \frac{93}{82} > \frac{34}{33}$, and direct rational arithmetic verifies conditions (1) and (2) of Lemma 5.1 at $r_0 = 31$ (checked exactly in `src/verify_loose_triangles.py`, Pass 1). Therefore Lemma 5.1 and Lemma 4.2(2) yield $R_k(C_3^r) \le 30k$ for all $r \ge 31$ and $k \ge k_0(r)$. $\square$

*(Remark: Even without invoking extremal uniqueness in (1), $R_k(C_3^r) \le rk + 1 \le 31k$ for $3 \le r \le 30$ combined with $R_k(C_3^r) \le 30k < 31k$ for $r \ge 31$ gives $R_k(C_3^r) \le 31k$ unconditionally for all $r \ge 3$.)*

### Proof of Theorem 2 ($R_k(C_3^r) \le (2 + \varepsilon)k$ and Explicit Low-Constant Milestones)
**Part 1 (Asymptotic $(2 + \varepsilon)k$ bound).** Given any $\varepsilon > 0$, set $A = 2 + \varepsilon$. Then
$$1 - \frac{1}{A} = \frac{1 + \varepsilon}{2 + \varepsilon} = \frac{1}{2} + 4\delta, \qquad \text{where } \delta := \frac{\varepsilon}{8(2 + \varepsilon)} > 0.$$
Choose
$$\alpha = \frac{1}{2} + 3\delta, \qquad \beta = \frac{1}{2} + 2\delta, \qquad \rho = \frac{1}{2} + \delta.$$
Since $0 < \delta < \frac{1}{8}$, we have $0 < \rho < \beta < \alpha < 1 - \frac{1}{A}$ and $1 - \rho = \frac{1}{2} - \delta < \frac{1}{2} + 3\delta = \alpha$. Thus all five exponential bases satisfy
$$\lambda_1 = \frac{1/2 + 4\delta}{1/2 + 3\delta} > 1, \quad \lambda_2 = \frac{1/2 + 3\delta}{1/2 + 2\delta} > 1, \quad \lambda_3 = 1 + 6\delta > 1, \quad \lambda_{4a} = \frac{1/2 + 2\delta}{1/2 + \delta} > 1, \quad \lambda_{4b} = \frac{1/2 + 3\delta}{1/2 - \delta} > 1.$$
Because every exponential $\lambda^r$ ($\lambda > 1$) eventually dominates any fixed polynomial $P(r)$, there exists $r_0(\varepsilon)$ such that (E1)–(E4b) hold for all $r \ge r_0(\varepsilon)$. By Lemma 4.2(2), $R_k(C_3^r) \le \lfloor (2 + \varepsilon)k \rfloor \le (2 + \varepsilon)k$ for every $r \ge r_0(\varepsilon)$ and every $k \ge k_0(r, \varepsilon)$.

**Part 2 (Explicit low-constant milestones).** Applying Lemma 5.1 and Lemma 4.2(2) to the following four exact rational certificates (each verified by exact integer/rational arithmetic in `src/verify_loose_triangles.py`, Pass 1):
- $A = 10$, $r_0 = 36$: $(\alpha, \beta, \rho) = \left(\frac{43}{50},\; \frac{29}{100},\; \frac{6}{25}\right)$;
- $A = 5$, $r_0 = 50$: $(\alpha, \beta, \rho) = \left(\frac{19}{25},\; \frac{9}{25},\; \frac{31}{100}\right)$;
- $A = 4$, $r_0 = 62$: $(\alpha, \beta, \rho) = \left(\frac{71}{100},\; \frac{39}{100},\; \frac{7}{20}\right)$;
- $A = 3$, $r_0 = 95$: $(\alpha, \beta, \rho) = \left(\frac{16}{25},\; \frac{43}{100},\; \frac{2}{5}\right)$;

gives $R_k(C_3^r) \le Ak$ for every $r \ge r_0$ and $k \ge k_0(r)$ in each regime. $\square$

---

## 6. Computational Verification Scope

The self-contained Python script `src/verify_loose_triangles.py` (invoked by `./verify.sh`, using exact `int` and `fractions.Fraction` arithmetic only, with zero floating-point operations, zero true division `/`, and zero `assert` statements) performs three finite verification passes supporting the proofs above:

1. **Pass 1 (Exact rational certificates and Lemma 5.1 verification):** Verifies $(1 + 1/(r - 1))^{r - 1} < 3$ directly for $2 \le r \le 200$; verifies all five base inequalities (E1)–(E4b) and all five one-step ratio inequalities of Lemma 5.1 at $r = r_0$ in exact rational arithmetic for all five headline certificates ($A = 30, 10, 5, 4, 3$)—with the decreasing monotonicity of the polynomial ratios proved analytically in Lemma 5.1—plus direct spot-checks over $r \in [r_0, r_0 + 25] \cup \{100, 150, 200, 300\}$; and verifies the asymptotic $(2 + \varepsilon)k$ parameter construction for $\varepsilon \in \{1, 1/2, 1/4, 1/10\}$.
2. **Pass 2 (Sharpness and finite testing of Lemma 2.1):** Verifies directly that $K_{3r - 4}^{(r)}$ is $(2r - 3)$-full and $C_3^r$-free while $K_{3r - 3}^{(r)}$ is $(2r - 2)$-full and contains $C_3^r$ for $r \in \{3, 4\}$, and simulates the peeling process of Lemma 2.1 on $200$ pseudo-random $C_3^r$-free hypergraphs ($r = 3, 4$), confirming $|\partial \mathcal{H}| \ge |\mathcal{H}|/(2r - 3)$ and empty $(2r - 2)$-full core in every run.
3. **Pass 3 (Lower-bound witnesses and exact algebraic inequalities):** Explicitly constructs the star-plus-clique $k$-colorings of $K_{k + 3r - 5}^{(r)}$ for $3 \le r \le 6$ and $2 \le k \le 5$, checking color completeness and $C_3^r$-freeness (via exact $C_3^r$ search on small instances and exact star/order checks on all instances); and checks the exact binomial and rational inequalities used in Lemma 2.3 and Propositions 3.1 and 4.1 across finite parameter grids.

All asymptotic and infinite statements in Theorems 1 and 2 are proved analytically in Sections 2–5; the script verifies the exact rational certificates and finite witnesses rather than substituting for the asymptotic proofs.

---

## References

- **[BZ23]** T. Bohman and E. Zhu, *On multicolor Ramsey numbers of triple system paths of length $3$*, SIAM Journal on Discrete Mathematics **37**(3) (2023), 1419–1435.
- **[CK99]** R. Csákány and J. Kahn, *A homological approach to two problems on finite sets*, Journal of Algebraic Combinatorics **9** (1999), no. 2, 141–149.
- **[FF87]** P. Frankl and Z. Füredi, *Exact solution of some Turán-type problems*, Journal of Combinatorial Theory, Series A **45** (1987), 226–262.
- **[GR12]** A. Gyárfás and G. Raeisi, *The Ramsey number of loose triangles and quadrangles in hypergraphs*, Electronic Journal of Combinatorics **19**(2) (2012), #P30.
- **[KMV15]** A. Kostochka, D. Mubayi, and J. Verstraëte, *Turán problems and shadows I: Paths and cycles*, Journal of Combinatorial Theory, Series A **129** (2015), 57–79 (`arXiv:1308.4120`).
- **[LP17]** T. Łuczak and J. Polcyn, *On the multicolor Ramsey number for $3$-paths of length three*, Electronic Journal of Combinatorics **24**(1) (2017), #P1.27 (`arXiv:1611.08247`).
- **[LPR18]** T. Łuczak, J. Polcyn, and A. Ruciński, *On multicolor Ramsey numbers for loose $k$-paths of length three*, European Journal of Combinatorics **71** (2018), 43–50 (`arXiv:1703.09687`).
- **[Qua26]** A. Canli, *Multicolour Ramsey numbers of the 3-uniform loose triangle: $R_4(C_3;3) = 9$ and $R_5(C_3;3) = 11$* (Quantavane; unreviewed repository, November 2026), `https://github.com/arhancanli/quantavane-loose-triangle-ramsey`.
- **[Rad26]** S. P. Radziszowski, *Small Ramsey numbers*, Electronic Journal of Combinatorics, Dynamic Survey DS1, revision #18 (April 24, 2026).
