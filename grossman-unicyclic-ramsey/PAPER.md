# Exact Diagonal Ramsey Numbers for Hairy Odd Cycles, Odd Sun Graphs, and Odd-Girth Tadpoles

## Abstract

In 1979, Grossman conjectured that every connected unicyclic graph $G$ of odd girth on $n \ge 4$ vertices satisfies the diagonal Ramsey equality $R(G, G) = 2n - 1$. Over the past four decades, the conjecture has remained open for almost all unicyclic graphs of odd girth $g = 2k + 1 \ge 5$, including general hairy odd cycles $C_{2k+1}(a_1, \dots, a_{2k+1})$, odd sun graphs $S_{2k+1}$ (where Xu, Wei, Lai, and Mao, *Discrete Appl. Math.* **362** (2025), 131–145, established $4g - 1 \le R(S_g, S_g) \le 15g - 13$), and odd tadpoles $T_{2k+1, m}$ in the explicit small-tail regime left open by the non-explicit threshold $N(k)$ of Burr and Grossman (1982).

We establish four exact results toward Grossman's conjecture via purely combinatorial proofs:

1. **General hairy odd cycles (Theorem 1):** For every odd $g = 2k + 1 \ge 5$ and every hairy odd cycle $G = C_g(a_1, \dots, a_g)$ with $m = \sum_{i=1}^g a_i$ pendant leaves, $R(G, G) = 2(g + m) - 1$ holds whenever $m \ge 1$ ($k = 2$), $m \ge 6$ ($k = 3$), or $m \ge 2k(k - 2)$ ($k \ge 4$). In particular, every generalized odd sun $S_{2k+1}(r)$ with $r \ge \max(1, k - 2)$ pendant leaves at each cycle vertex satisfies $R(S_{2k+1}(r), S_{2k+1}(r)) = 2(r + 1)(2k + 1) - 1$.
2. **Complete resolution for hairy $5$-cycles (Theorem 2):** Every hairy $5$-cycle $G = C_5(a_1, a_2, a_3, a_4, a_5)$ with $m = \sum_{i=1}^5 a_i \ge 1$ satisfies $R(G, G) = 2m + 9$.
3. **First four open odd sun graphs (Theorem 3):** $R(S_5, S_5) = 19$, $R(S_7, S_7) = 27$, $R(S_9, S_9) = 35$, and $R(S_{11}, S_{11}) = 43$.
4. **Odd tadpoles and bicyclic theta graphs via multiplicative order (Theorem 4):** Whenever $g = 2k + 1 \ge 5$ is odd, $m \ge 1$, and $n = g + m$ satisfies $(g - 1)^r \equiv \pm 1 \pmod n$ for some odd integer $r \ge 1$, every spanning connected subgraph $H$ of the chorded cycle $\Theta(1, g - 1, m + 1)$ containing $C_g$—in particular the odd tadpole $T_{g, m}$ and the bicyclic theta graph $\Theta(1, g - 1, m + 1)$ itself—satisfies $R(H, H) = 2n - 1$ (resolving explicit small-tail cases including $T_{5,8}$ and $T_{11,2}$ at $n = 13$). As a direct corollary (Corollary 4.1), $R(T_{g, p^e - g}, T_{g, p^e - g}) = 2p^e - 1$ for every prime power $p^e$ with $p \equiv 3 \pmod 4$ and every odd $g \in \{5, 7, \dots, p^e - 2\}$ with $p \nmid (g - 1)$, resolving infinitely many further small-tail cases including $T_{5,2}$, $T_{5,4}$, $T_{5,6}$, $T_{7,4}$, and $T_{9,2}$.

All proofs are self-contained and require no computer assistance; an accompanying exact-integer script independently checks all finite parameter reductions, arithmetic bounds, and explicit embeddings.

---

## 1. Introduction and Background

For a simple graph $G$, the diagonal Ramsey number $R(G, G)$ is the least positive integer $N$ such that every red/blue edge-coloring of the complete graph $K_N$ contains a monochromatic copy of $G$. Whenever $G$ is a connected non-bipartite graph on $n$ vertices, coloring the edges of the complete bipartite graph $K_{n-1, n-1}$ red and the two cliques of $2K_{n-1}$ blue yields a $2$-coloring of $K_{2n-2}$ containing neither a red odd cycle nor a blue connected component of order $n$. Hence
$$R(G, G) \ge 2n - 1$$
for every connected non-bipartite graph $G$ on $n$ vertices.

In 1979, Grossman [Gro79] conjectured that this lower bound is tight for every connected unicyclic graph of odd girth:

> **Conjecture (Grossman, 1979; Radziszowski [Rad26], §5.11).** *If $G$ is a connected unicyclic graph of odd girth with $n = |V(G)| \ge 4$, then $R(G, G) = 2n - 1$.*

Despite nearly half a century of work, published proofs for odd girth $g = 2k + 1 \ge 5$ cover only a handful of special families:

- **Single-vertex stars on $C_{2k+1}$:** Köhler [Köh87] proved $R(G, G) = 2n - 1$ when all pendant edges are incident to a single vertex of $C_{2k+1}$ (the single-leaf case $T_{2k+1, 1}$ was also reproved by Low and Kapbasov [LK23, Theorem 3]).
- **Two adjacent leaves on $C_{2k+1}$:** Krasikov and Roditty [KR01] proved the conjecture when a single pendant edge is attached to each of two adjacent vertices of $C_{2k+1}$.
- **Asymptotic tadpoles:** Burr and Grossman [BG82, Corollary] proved that for every fixed odd $g = 2k + 1$, there exists a non-explicit threshold $N(k)$ such that the tadpole $T_{g, m}$ (obtained by attaching a pendant path of $m$ edges, i.e., $m$ new vertices, to a vertex of $C_g$) satisfies $R(T_{g, m}, T_{g, m}) = 2(g + m) - 1$ for all $m > N(k)$. They noted that the thresholds derivable from their argument are "rather large," leaving small-tail cases $m \ge 2$ without an explicit general proof (even for $T_{5, 2}$).
- **Triangle-based families ($g = 3$):** Grossman [Gro79] proved the conjecture for $C_3(a_1, a_2, a_3)$ (a triangle with arbitrary pendant stars at all three vertices) and for a triangle with pendant stars together with a single attached path. Low and Kapbasov [LK23] proved further triangle-based families ($C_3 *_1 K_{1, n}$ and $C_3 *_1 (nP_2 \cup K_{1, m})$), and in [LK26] studied even-girth unicyclic graphs while reaffirming that Grossman's odd-girth conjecture remains wide open. *(Historical remark: Radziszowski's survey [Rad26, §5.11(d)] briefly attributes the results of [LK23] to odd $k$, whereas [LK23] itself—and the authors' own summary in [LK26]—establishes those theorems for $C_3$ only; the single-vertex star case for odd $g \ge 5$ is Köhler's theorem [Köh87].)*
- **Odd sun graphs $S_g$:** For the sun graph $S_g = C_g(1, 1, \dots, 1)$ on $n = 2g$ vertices (one pendant edge at every vertex of $C_g$), Xu, Wei, Lai, and Mao [XWLM25] proved $R(S_3, S_3) = 11$ (already covered by [Gro79]) and, for every odd $g \ge 5$,
$$4g - 1 \le R(S_g, S_g) \le 15g - 13.$$

### Notation and Main Results

For an odd integer $g = 2k + 1 \ge 5$ and integers $a_1, \dots, a_g \ge 0$ with $m = \sum_{i=1}^g a_i \ge 1$, let $C_g(a_1, \dots, a_g)$ denote the **hairy odd cycle** on $n = g + m$ vertices obtained from $C_g = (v_1, \dots, v_g)$ by attaching $a_i$ pairwise disjoint pendant leaves to each $v_i$. The **generalized odd sun** $S_g(r)$ is $C_g(r, r, \dots, r)$ of order $(r + 1)g$, and the **odd sun graph** is $S_g = S_g(1)$ of order $2g$. For $m \ge 1$, the **odd tadpole** $T_{g, m}$ is obtained from $C_g$ by attaching a pendant path of $m$ edges (order $n = g + m$), and the **chorded cycle (theta graph)** $\Theta(1, g - 1, m + 1)$ is obtained from $C_n = (v_0, \dots, v_{n-1})$ by adding the single chord $v_0 v_{g-1}$ (which splits $C_n$ into $C_g$ and $C_{m+2}$ sharing that chord).

**Theorem 1.** *Let $g = 2k + 1 \ge 5$ be odd and let $G = C_g(a_1, \dots, a_g)$ be any hairy odd cycle with $m = \sum_{i=1}^g a_i$ pendant leaves ($n = g + m$). Then*
$$R(G, G) = 2(g + m) - 1$$
*whenever*
- *$k = 2$ ($g = 5$) and $m \ge 1$,*
- *$k = 3$ ($g = 7$) and $m \ge 6$ (with $m \ge 8$ proved without invoking Brandt's theorem), or*
- *$k \ge 4$ ($g \ge 9$) and $m \ge 2k(k - 2)$.*

**Corollary 1.1.** *For every odd $g = 2k + 1 \ge 5$ and every integer $r \ge \max(1, k - 2)$, the generalized odd sun $S_g(r)$ satisfies $R(S_g(r), S_g(r)) = 2(r + 1)g - 1$.*

**Theorem 2.** *Every hairy $5$-cycle $G = C_5(a_1, a_2, a_3, a_4, a_5)$ with $m = \sum_{i=1}^5 a_i \ge 1$ satisfies $R(G, G) = 2m + 9$.*

**Theorem 3.** *For the first four open odd sun graphs,*
$$R(S_5, S_5) = 19, \qquad R(S_7, S_7) = 27, \qquad R(S_9, S_9) = 35, \qquad R(S_{11}, S_{11}) = 43.$$

**Theorem 4.** *Let $g = 2k + 1 \ge 5$ be odd and let $m \ge 1$ be an integer such that $n = g + m$ satisfies*
$$(g - 1)^r \equiv \pm 1 \pmod n \qquad \text{for some odd integer } r \ge 1.$$
*Then for every connected spanning subgraph $H$ of $\Theta(1, g - 1, m + 1)$ containing $C_g$—in particular, for the odd tadpole $T_{g, m}$, for every adjacent two-path unicyclic graph $C_g(P_{m_1}, P_{m_2})$ with $m_1 + m_2 = m$, and for the bicyclic theta graph $\Theta(1, g - 1, m + 1)$ itself—we have*
$$R(H, H) = 2n - 1.$$

**Corollary 4.1.** *Let $p \equiv 3 \pmod 4$ be prime, let $e \ge 1$, and let $g \in \{5, 7, \dots, p^e - 2\}$ be odd with $p \nmid (g - 1)$. Setting $m = p^e - g$, we have $R(T_{g, m}, T_{g, m}) = R(\Theta(1, g - 1, m + 1), \Theta(1, g - 1, m + 1)) = 2p^e - 1$. In particular, for every prime $p \equiv 3 \pmod 4$ and every odd $g \in \{5, 7, \dots, p - 2\}$, $R(T_{g, p-g}, T_{g, p-g}) = 2p - 1$.*

The heart of Theorems 1–3 is a simple degree-partition mechanism (Section 2): Hall's Marriage Theorem forces every monochromatic $C_g$ in a $G$-free coloring of $K_{2n-1}$ to intersect the high-opposite-degree set ($H_R$ or $H_B$), leaving both $B[H_R \cup H_0]$ and $R[H_B \cup H_0]$ $C_g$-free. Combining exact one-sided and four-term double-counting identities with Füredi and Gunderson's exact Turán number $\operatorname{ex}(N, C_{2k+1})$ [FG15] yields Theorem 1 in less than a page; coupling with Brandt's weak-pancyclicity theorem [Bra97] and a König matching-cover lemma yields Theorems 2 and 3. Theorem 4 is proved in five lines by iterating distance-$(g - 1)$ chords on a monochromatic $C_n$.

---

## 2. Preliminaries and Core Structural Lemmas

Throughout, we fix a red/blue edge-coloring of $K_N$ with red graph $R$ and blue graph $B = \overline{R}$. For $S, T \subseteq V(K_N)$ (disjoint), $e_R(S)$ and $e_B(S)$ denote the numbers of red and blue edges induced by $S$, $e_R(S, T)$ and $e_B(S, T)$ denote the numbers of red and blue edges between $S$ and $T$, and $\deg_R(v), \deg_B(v)$ denote red and blue degrees in $K_N$.

We use the following five classical theorems:

- **Cycle Ramsey numbers (Rosta [Ros73]; Faudree–Schelp [FS74]):** For every odd $g \ge 5$, $R(C_g, C_g) = 2g - 1$. Moreover, for every $n \ge 4$, $R(C_n, C_n) \le 2n - 1$ (equal to $2n - 1$ for odd $n \ge 5$, $\frac{3}{2}n - 1$ for even $n \ge 6$, and $6$ for $n = 4$). Also $R(K_3, K_3) = 6$.
- **Exact Turán number of odd cycles (Füredi–Gunderson [FG15, Theorem 1]):** For every $k \ge 2$ ($g = 2k + 1 \ge 5$) and every integer $N \ge 0$, every $C_{2k+1}$-free graph $H$ on $N$ vertices satisfies $e(H) \le f_g(N)$, where
$$f_g(N) := \begin{cases} \binom{N}{2} & \text{if } 0 \le N \le 2k, \\ \binom{2k}{2} + \binom{N - 2k + 1}{2} & \text{if } 2k + 1 \le N \le 4k - 3, \\ \lfloor N^2 / 4 \rfloor & \text{if } N \ge 4k - 2. \end{cases}$$
  *(Note: at $N \in \{4k - 2, 4k - 1\}$, $\binom{2k}{2} + \binom{N - 2k + 1}{2} = \lfloor N^2 / 4 \rfloor$, so the second and third formulas agree on $\{4k - 2, 4k - 1\}$.)*
- **Weak pancyclicity of dense non-bipartite graphs (Brandt [Bra97, Theorem 1]):** Every non-bipartite graph $H$ on $N$ vertices with $e(H) > (N - 1)^2 / 4 + 1$ contains cycles of every length $\ell$ with $3 \le \ell \le c(H)$, where $c(H)$ is the circumference (longest cycle length) of $H$.
- **Erdős–Gallai circumference bound [EG59]:** Every graph $H$ on $N \ge 1$ vertices with no cycle of length $\ge 2k + 1$ satisfies $e(H) \le k(N - 1)$.
- **Hall's Marriage Theorem [Hal35] and König's Theorem [Kön31]:** Standard bipartite matching and vertex-cover duality.

### Lemma 2.1 (Hall Degree Partition for Hairy Odd Cycles)

*Let $g = 2k + 1 \ge 5$ be odd and let $G = C_g(a_1, \dots, a_g)$ be a hairy odd cycle with $m = \sum_{i=1}^g a_i \ge 1$ and $n = g + m$. Suppose $K_{2n-1}$ is red/blue edge-colored with no monochromatic copy of $G$. Partition $V(K_{2n-1}) = H_R \sqcup H_B \sqcup H_0$ by*
$$H_R := \{v : \deg_B(v) \ge n\}, \qquad H_B := \{v : \deg_R(v) \ge n\}, \qquad H_0 := \{v : \deg_R(v) = \deg_B(v) = n - 1\},$$
*and put $a := |H_R|$, $b := |H_B|$, $c := |H_0|$ ($a + b + c = 2n - 1$). Then:*
1. *Every red $C_g$ intersects $H_R$, so $R[H_B \cup H_0]$ is $C_g$-free.*
2. *Every blue $C_g$ intersects $H_B$, so $B[H_R \cup H_0]$ is $C_g$-free.*
3. *$c = |H_0| \le 2g - 2 = 4k$.*

**Proof.** Since $\deg_R(v) + \deg_B(v) = 2n - 2$ for every vertex $v$, the sets $H_R, H_B, H_0$ partition $V(K_{2n-1})$, with $v \in H_R \iff \deg_R(v) \le n - 2$ and $v \in H_B \iff \deg_B(v) \le n - 2$.

Let $C = (v_1, \dots, v_g)$ be any red copy of $C_g$ in $K_{2n-1}$, and put $W := V(K_{2n-1}) \setminus V(C)$. Form the auxiliary bipartite graph $\mathcal{B}$ between the set $L$ of $m$ cloned vertices (consisting of $a_i$ distinct copies of $v_i$ for each $1 \le i \le g$) and $W$, joining each clone of $v_i$ to every $w \in W$ with $v_i w \in E(R)$. A matching in $\mathcal{B}$ saturating $L$ assigns $a_i$ pairwise disjoint red neighbors in $W$ to each $v_i$, yielding a red copy of $G = C_g(a_1, \dots, a_g)$, contrary to assumption. By Hall's Marriage Theorem, there is a non-empty subset $L' \subseteq L$ with $|N_{\mathcal{B}}(L')| \le |L'| - 1$. Let $A \subseteq V(C)$ be the set of cycle vertices having at least one clone in $L'$. Then $A \neq \emptyset$ and every $v \in A$ satisfies
$$|N_R(v) \cap W| \le |N_{\mathcal{B}}(L')| \le |L'| - 1 \le m - 1.$$
Since $v$ has at most $g - 1$ red neighbors inside $V(C) \setminus \{v\}$, we obtain
$$\deg_R(v) \le (g - 1) + (m - 1) = n - 2,$$
so $v \in H_R$. Thus every red $C_g$ intersects $H_R$, proving (1). Part (2) follows by swapping red and blue. Finally, by (1) and (2), $H_0$ contains neither a red $C_g$ nor a blue $C_g$, so $c = |H_0| \le R(C_g, C_g) - 1 = 2g - 2 = 4k$. $\square$

### Lemma 2.2 (Exact Double-Counting Identities)

*Under the hypotheses and notation of Lemma 2.1, write $U_R := H_R \cup H_0$ (of size $a + c = 2n - 1 - b$) and $U_B := H_B \cup H_0$ (of size $b + c = 2n - 1 - a$). Then:*
$$\begin{aligned}
\text{(I1)} \quad & 2 e_B(U_R) \;\ge\; n a + (n - 1) c - (n - 2) b + \bigl(b(b - 1) - 2 e_R(H_B)\bigr), \\
\text{(I1')} \quad & 2 e_R(U_B) \;\ge\; n b + (n - 1) c - (n - 2) a + \bigl(a(a - 1) - 2 e_B(H_R)\bigr), \\
\text{(I2)} \quad & e_B(H_R) + e_B(U_R) + e_R(H_B) + e_R(U_B) + \binom{c}{2} + ab + ac + bc \;\ge\; n(2n - 1) + (n - 2) c.
\end{aligned}$$

**Proof.** Summing $\deg_B(x)$ over $x \in U_R = H_R \cup H_0$ gives
$$2 e_B(U_R) + e_B(U_R, H_B) = \sum_{x \in U_R} \deg_B(x) \ge n a + (n - 1) c.$$
Meanwhile, every $u \in H_B$ satisfies $\deg_B(u) \le n - 2$, so
$$e_B(U_R, H_B) = \sum_{u \in H_B} \deg_B(u) - 2 e_B(H_B) \le (n - 2) b - 2 e_B(H_B).$$
Since $2 e_B(H_B) = b(b - 1) - 2 e_R(H_B)$, subtracting the second inequality from the first yields (I1). Swapping red and blue gives (I1').

For (I2), sum $\deg_B(x)$ over $x \in U_R$ and $\deg_R(y)$ over $y \in U_B$:
$$\begin{aligned}
n a + (n - 1) c &\le 2 e_B(U_R) + e_B(H_R, H_B) + e_B(H_0, H_B), \\
n b + (n - 1) c &\le 2 e_R(U_B) + e_R(H_R, H_B) + e_R(H_0, H_R).
\end{aligned}$$
Adding these two inequalities, using $e_B(H_R, H_B) + e_R(H_R, H_B) = ab$, and substituting $e_B(H_0, H_B) = bc - e_R(H_0, H_B)$ and $e_R(H_0, H_R) = ac - e_B(H_0, H_R)$ yields
$$n(a + b) + 2(n - 1)c \le \bigl(2 e_B(U_R) - e_B(H_0, H_R)\bigr) + \bigl(2 e_R(U_B) - e_R(H_0, H_B)\bigr) + ab + ac + bc.$$
Using the identities
$$2 e_B(U_R) - e_B(H_0, H_R) = e_B(U_R) + e_B(H_R) + e_B(H_0), \qquad 2 e_R(U_B) - e_R(H_0, H_B) = e_R(U_B) + e_R(H_B) + e_R(H_0),$$
together with $e_B(H_0) + e_R(H_0) = \binom{c}{2}$ and $n(a + b) + 2(n - 1)c = n(a + b + c) + (n - 2)c = n(2n - 1) + (n - 2)c$, yields (I2). $\square$

The following algebraic reformulation of (I1), (I1'), and (I2) is immediate and will be used repeatedly. Let
$$\Delta_g(N) := f_g(N) - \frac{N^2}{4}$$
be the excess of the Füredi–Gunderson bound over $N^2 / 4$.

**Corollary 2.2A (Excess Form of (I1), (I1'), and (I2)).**
1. *Using $e_B(U_R) \le \frac{(a+c)^2}{4} + \Delta_g(a + c)$ and $e_R(H_B) \le f_g(b)$, inequality (I1) implies*
$$2(n - c) \;\le\; (b - 1)^2 - 2\bigl(b(b - 1) - 2 f_g(b)\bigr) + 4 \Delta_g(a + c). \tag{E1}$$
2. *Using $e_R(U_B) \le \frac{(b+c)^2}{4} + \Delta_g(b + c)$ and $e_B(H_R) \le \frac{a^2}{4} + \Delta_g(a)$, inequality (I1') implies*
$$n - c - \frac{1}{2} \;\le\; 2 \Delta_g(b + c) + 2 \Delta_g(a). \tag{E1'}$$
   *(In particular, whenever $a \ge 4k - 2$ and $b + c \ge 4k - 2$, both $\Delta_g(a) \le 0$ and $\Delta_g(b + c) \le 0$, so (E1') forces $c \ge n - \frac{1}{2}$.)*
3. *Using $e_B(H_R) \le \frac{a^2}{4} + \Delta_g(a)$, $e_B(U_R) \le \frac{(a+c)^2}{4} + \Delta_g(a + c)$, $e_R(H_B) \le \frac{b^2}{4} + \Delta_g(b)$, and $e_R(U_B) \le \frac{(b+c)^2}{4} + \Delta_g(b + c)$, inequality (I2) implies*
$$n - c - \frac{1}{2} \;\le\; \Delta_g(a) + \Delta_g(a + c) + \Delta_g(b) + \Delta_g(b + c). \tag{E2}$$

**Proof.** For (E1), substitute $a + c = 2n - 1 - b$ into (I1):
$$\frac{(2n - 1 - b)^2}{2} + 2\Delta_g(a + c) \ge 2 e_B(U_R) \ge n(2n - 1 - b) - c - (n - 2)b + \bigl(b(b - 1) - 2 f_g(b)\bigr).$$
Multiplying by $2$ and simplifying $(2n - 1 - b)^2 - 2n(2n - 1 - b) + 2(n - 2)b = b^2 - 2b + 1 - 2n = (b - 1)^2 - 2n$ yields (E1).

For (E1'), substitute $b + c = 2n - 1 - a$ and $2 e_B(H_R) \le \frac{a^2}{2} + 2\Delta_g(a)$ into (I1'):
$$\frac{(2n - 1 - a)^2}{2} + 2\Delta_g(b + c) \ge n(2n - 1 - a) - c - (n - 2)a + a^2 - a - \frac{a^2}{2} - 2\Delta_g(a).$$
Note that $\frac{(2n - 1 - a)^2}{2} = 2n^2 - 2n - 2na + \frac{a^2}{2} + a + \frac{1}{2}$ while the right-hand side equals $2n^2 - n - 2na + \frac{a^2}{2} + a - c - 2\Delta_g(a)$; cancelling common terms gives (E1').

For (E2), observe the polynomial identity
$$\frac{a^2 + (a + c)^2 + b^2 + (b + c)^2}{4} + \frac{c(c - 1)}{2} + ab + ac + bc = \frac{(a + b + c)^2 + c(a + b + c) - c}{2}.$$
Setting $a + b + c = 2n - 1$, this equals $2n^2 - 2n + \frac{1}{2} + (n - 1)c$, whereas the right-hand side of (I2) equals $n(2n - 1) + (n - 2)c = 2n^2 - n + (n - 2)c$. Subtracting yields (E2). $\square$

### Lemma 2.3 (Non-Bipartite Edge Bound)

*Let $g = 2k + 1 \ge 5$ be odd and let $H$ be a non-bipartite $C_g$-free graph on $N \ge 1$ vertices. Then*
$$e(H) \;\le\; f_g^{\mathrm{nb}}(N) := \min\!\left(f_g(N),\;\; \max\!\left(\left\lfloor \frac{(N - 1)^2}{4} \right\rfloor + 1,\;\; k(N - 1)\right)\right).$$

**Proof.** Always $e(H) \le f_g(N)$ by [FG15, Theorem 1]. If $e(H) > \lfloor (N - 1)^2 / 4 \rfloor + 1$, then $e(H) > (N - 1)^2 / 4 + 1$, so by Brandt's theorem [Bra97, Theorem 1], $H$ contains cycles of every length from $3$ to its circumference $c(H)$. Since $H$ is $C_{2k+1}$-free, $c(H) \le 2k$. By the Erdős–Gallai circumference bound [EG59], $e(H) \le k(N - 1)$. $\square$

### Lemma 2.4 (Bipartite König Lemma for Odd Suns)

*Let $g = 2k + 1 \ge 5$ be odd, $G = S_g$ ($n = 2g$), and suppose a red/blue coloring of $K_{4g-1}$ has no monochromatic $S_g$. Let $H_R, H_B, H_0$ be as in Lemma 2.1, with $U_R = H_R \cup H_0$. Suppose $B[U_R]$ is bipartite with bipartition $U_R = X \sqcup Y$ ($|X| \ge |Y|$).*
1. *If $|Y| \ge g$ and $b \le g$, then we reach a contradiction.*
2. *If $g = 11$, $a = 31$, $b = 12$, $c = 0$, and $|X| = 16, |Y| = 15$, then $B$ contains the complete tripartite graph $K_{11, 9, 12}$, which contains a blue copy of $S_{11}$—a contradiction.*

**Proof.** Since $B[U_R]$ is bipartite with parts $X$ and $Y$, both $R[X] = K_{|X|}$ and $R[Y] = K_{|Y|}$ are complete red cliques. If $|X| \ge 2g$, then $R[X]$ contains a red $S_g$; thus $g \le |Y| \le |X| \le 2g - 1$.

Set $Z_X := V(K_{4g-1}) \setminus X = Y \cup H_B$ and $Z_Y := V(K_{4g-1}) \setminus Y = X \cup H_B$. We claim that the bipartite graph $R[X, Z_X]$ has no matching of size $r_X := 2g - |X| \in [1, g]$. Indeed, if $\{x_1 z_1, \dots, x_{r_X} z_{r_X}\}$ were such a red matching ($x_i \in X$, $z_i \in Z_X$), we could choose $g - r_X = |X| - g$ additional vertices $x_{r_X+1}, \dots, x_g \in X$, form a red $C_g = (x_1, \dots, x_g, x_1)$ inside $R[X] = K_{|X|}$, attach $z_1, \dots, z_{r_X}$ as pendant leaves to $x_1, \dots, x_{r_X}$, and attach the remaining $|X| - g = g - r_X$ vertices of $X \setminus \{x_1, \dots, x_g\}$ as pendant leaves to $x_{r_X+1}, \dots, x_g$, yielding a red $S_g$.

By König's Theorem, $R[X, Z_X]$ has a vertex cover $C_X \cup C_{Z_X}$ ($C_X \subseteq X$, $C_{Z_X} \subseteq Z_X$) with $|C_X| + |C_{Z_X}| \le 2g - |X| - 1$. Symmetrically, since $|Y| \ge g$, $R[Y, Z_Y]$ has a vertex cover $C_Y \cup C_{Z_Y}$ ($C_Y \subseteq Y$, $C_{Z_Y} \subseteq Z_Y$) with $|C_Y| + |C_{Z_Y}| \le 2g - |Y| - 1$. Summing these two bounds gives
$$|C_X| + |C_{Z_X}| + |C_Y| + |C_{Z_Y}| \;\le\; 4g - 2 - (|X| + |Y|) = 4g - 2 - (4g - 1 - b) = b - 1 < b = |H_B|. \tag{K}$$
Hence the set $H_B' := H_B \setminus (C_{Z_X} \cup C_{Z_Y})$ is non-empty:
$$|H_B'| \;\ge\; b - |C_{Z_X} \cap H_B| - |C_{Z_Y} \cap H_B| \;\ge\; 1 + |C_X| + |C_Y| \ge 1.$$
Pick any $u \in H_B'$. Since $u \notin C_{Z_X}$, $u$ has no red edge to $X' := X \setminus C_X$; since $u \notin C_{Z_Y}$, $u$ has no red edge to $Y' := Y \setminus C_Y$. Since $u \in H_B$, we have $\deg_R(u) \ge 2g$, whence
$$2g \;\le\; \deg_R(u) \;\le\; (4g - 2) - |X'| - |Y'| = (4g - 2) - (4g - 1 - b) + |C_X| + |C_Y| = b - 1 + |C_X| + |C_Y|,$$
so
$$|C_X| + |C_Y| \;\ge\; 2g + 1 - b. \tag{K'}$$

For (1), combining (K) and (K') gives $2g + 1 - b \le |C_X| + |C_Y| \le b - 1$, forcing $b \ge g + 1$, contradicting $b \le g$.

For (2), take $g = 11$, $b = 12$, $|X| = 16$, $|Y| = 15$. Then (K) gives $|C_X| + |C_{Z_X}| + |C_Y| + |C_{Z_Y}| \le 11$, while (K') gives $|C_X| + |C_Y| \ge 23 - 12 = 11$. Hence equality holds throughout: $|C_X| = 22 - 16 - 1 = 5$, $|C_Y| = 22 - 15 - 1 = 6$, and $C_{Z_X} = C_{Z_Y} = \emptyset$. Therefore, $R[X', Z_X]$ and $R[Y', Z_Y]$ have no red edges at all: every edge between the three disjoint sets $X'$ (size $16 - 5 = 11$), $Y'$ (size $15 - 6 = 9$), and $H_B$ (size $12$) is **blue**. Thus $B$ contains the complete tripartite graph $K_{11, 9, 12}$.

Finally, $S_{11}$ admits a proper $3$-coloring with color classes of sizes $(11, 10, 1)$: on the cycle $C_{11} = (v_1, \dots, v_{11})$, assign color $1$ to $\{v_1, v_3, v_5, v_7, v_9\}$, color $2$ to $\{v_2, v_4, v_6, v_8, v_{10}\}$, and color $3$ to $\{v_{11}\}$; assign color $2$ to the $5$ pendant leaves attached to color-$1$ cycle vertices, and assign color $1$ to the $6$ pendant leaves attached to color-$2$ and color-$3$ cycle vertices. Mapping the classes of sizes $11, 10, 1$ into the parts $H_B$ (size $12$), $X'$ (size $11$), and $Y'$ (size $9$) embeds $S_{11}$ into $K_{11, 9, 12} \subseteq B$, a contradiction. $\square$

---

## 3. Proof of Theorem 1 and Corollary 1.1 (General Hairy Odd Cycles)

**Proof of Theorem 1.** The lower bound $R(G, G) \ge 2n - 1$ holds because $G$ is connected and non-bipartite. For the upper bound, suppose $K_{2n-1}$ is $2$-colored with no monochromatic $G = C_g(a_1, \dots, a_g)$, where $g = 2k + 1 \ge 5$ and $n = g + m = 2k + 1 + m$. Partition $V(K_{2n-1}) = H_R \sqcup H_B \sqcup H_0$ as in Lemma 2.1, with $a + b + c = 2n - 1$ and $0 \le c \le 4k$. By color symmetry, assume $a \ge b$.

We first treat **$k \ge 4$ and $m \ge 2k(k - 2)$** completely analytically (without invoking Brandt's theorem). Here
$$n = 2k + 1 + m \ge 2k^2 - 2k + 1.$$
Check the size of $a$: since $a \ge b$, $c \le 4k$, and $k \ge 4$,
$$a \ge \frac{2n - 1 - c}{2} \ge \frac{2(2k^2 - 2k + 1) - 1 - 4k}{2} = 2k^2 - 4k + \frac{1}{2} > 4k - 2,$$
because $2k^2 - 8k + \frac{5}{2} = 2(k - 2)^2 - \frac{11}{2} \ge \frac{5}{2} > 0$ for all $k \ge 4$. Hence $a \ge 4k - 2$ and $a + c \ge 4k - 2$, so $\Delta_g(a) \le 0$ and $\Delta_g(a + c) \le 0$. We split into three exhaustive cases:

- **Case A: $b + c \ge 4k - 2$.** Then $\Delta_g(b + c) \le 0$ as well as $\Delta_g(a) \le 0$. By Corollary 2.2A (E1'), $n - c - \frac{1}{2} \le 0$, so $c \ge n - \frac{1}{2} \ge 2k^2 - 2k + \frac{1}{2}$. Since $c \le 4k$, we get $2k^2 - 6k + \frac{1}{2} \le 0$, impossible for $k \ge 4$ (as $2k^2 - 6k + \frac{1}{2} \ge 8.5 > 0$).

- **Case B: $b + c \le 4k - 3$ and $c = 0$.** Apply Corollary 2.2A (E1). Since $a + c = a \ge 4k - 2$, $\Delta_g(a + c) \le 0$, so (E1) gives
$$2n \;\le\; Q(b) := (b - 1)^2 - 2\bigl(b(b - 1) - 2 f_g(b)\bigr).$$
  - If $0 \le b \le 2k$, then $f_g(b) = \binom{b}{2}$, so $b(b - 1) - 2 f_g(b) = 0$ and $Q(b) = (b - 1)^2 \le (2k - 1)^2$.
  - If $2k + 1 \le b \le 4k - 3$, write $b = 2k + t$ with $1 \le t \le 2k - 3$. Then $f_g(b) = \binom{2k}{2} + \binom{t+1}{2}$, and direct expansion yields
  $$Q(2k + t) = (2k + t - 1)^2 - 2(2k + t)(2k + t - 1) + 4k(2k - 1) + 2t(t + 1) = (2k - 1 - t)^2 \le (2k - 2)^2.$$
  In both subcases $Q(b) \le (2k - 1)^2 = 4k^2 - 4k + 1$, contradicting $2n \ge 4k^2 - 4k + 2$.

- **Case C: $b + c \le 4k - 3$ and $c \ge 1$.** Apply Corollary 2.2A (E2). Since $\Delta_g(a) \le 0$ and $\Delta_g(a + c) \le 0$, (E2) gives
$$n - \frac{1}{2} \;\le\; \Delta_g(b) + \Delta_g(b + c) + c.$$
  Observe that for every integer $N \in [0, 4k - 2]$, letting $d(N) := |N - 2k| \in [0, 2k]$, we have the exact unified formula
  $$\Delta_g(N) = \psi(d(N)), \qquad \text{where } \psi(t) := \frac{(2k - t)(2k - t - 2)}{4} = k^2 - k - \left(k - \frac{1}{2}\right)t + \frac{t^2}{4}.$$
  *(Verification: for $0 \le N \le 2k$, $2k - d(N) = N$ and $\binom{N}{2} - \frac{N^2}{4} = \frac{N(N - 2)}{4}$; for $2k \le N \le 4k - 2$, $2k - d(N) = 4k - N$ and $\binom{2k}{2} + \binom{N - 2k + 1}{2} - \frac{N^2}{4} = \frac{(4k - N)(4k - N - 2)}{4}$.)*
  Note that $\psi(t)$ is strictly decreasing and convex on $[0, 2k - 1]$, with $\psi(0) = k^2 - k$, $\psi(2k - 1) = -\frac{1}{4}$, and $\psi(2k) = 0$.
  - **Subcase C1: $b = 0$.** Then $\Delta_g(0) = 0$ and $1 \le c \le 4k - 3$. If $1 \le c \le 2k$, then $\Delta_g(c) + c = \frac{c(c + 2)}{4} \le k^2 + k$; if $2k + 1 \le c \le 4k - 3$, then $\Delta_g(c) + c = \frac{(4k - c)(4k - c - 2)}{4} + c$ is convex in $c$, hence at most its endpoint values $\max\!\left(k^2 + \frac{7}{4},\; 4k - \frac{9}{4}\right) = k^2 + \frac{7}{4} < k^2 + k$. In either case $\Delta_g(0) + \Delta_g(c) + c \le k^2 + k < 2k^2 - 2k + \frac{1}{2} \le n - \frac{1}{2}$ for all $k \ge 4$.
  - **Subcase C2: $1 \le b \le 4k - 4$ and $1 \le c \le 2k - 1$.** Put $x := d(b) \in [0, 2k - 1]$ and $y := d(b + c) \in [0, 2k - 1]$. By the triangle inequality, $x + y = |2k - b| + |(b + c) - 2k| \ge c$. Since $\psi$ is decreasing on $[0, 2k - 1]$, decreasing $x$ or $y$ until $x' + y' = c$ with $x', y' \in [0, c]$ only increases $\psi(x) + \psi(y)$. By convexity of $\psi$, $\psi(x') + \psi(c - x') \le \psi(0) + \psi(c)$, so
  $$\Delta_g(b) + \Delta_g(b + c) + c \;\le\; \psi(0) + \psi(c) + c = 2k^2 - 2k + \left(\frac{c^2}{4} - \left(k - \frac{3}{2}\right)c\right).$$
    The quadratic $h(c) := \frac{c^2}{4} - (k - \frac{3}{2})c$ is convex on $[1, 2k - 1]$, so its maximum occurs at $c = 1$ ($h(1) = -k + \frac{7}{4} < 0$) or $c = 2k - 1$ ($h(2k - 1) = -\frac{(2k - 1)(2k - 5)}{4} < 0$). Thus $\Delta_g(b) + \Delta_g(b + c) + c < 2k^2 - 2k < 2k^2 - 2k + \frac{1}{2} \le n - \frac{1}{2}$.
  - **Subcase C3: $1 \le b \le 4k - 4$ and $2k \le c \le 4k - 4$.** Again $x, y \in [0, 2k - 1]$ and $x + y \ge c \ge 2k$. Decreasing $x, y$ to $x', y' \in [1, 2k - 1]$ with $x' + y' = 2k$ and applying convexity of $\psi$ gives $\psi(x) + \psi(y) \le \psi(1) + \psi(2k - 1) = (k^2 - 2k + \frac{3}{4}) - \frac{1}{4} = k^2 - 2k + \frac{1}{2}$. Adding $c \le 4k - 4$ gives
  $$\Delta_g(b) + \Delta_g(b + c) + c \;\le\; k^2 + 2k - \frac{7}{2} \;<\; 2k^2 - 2k + \frac{1}{2} \;\le\; n - \frac{1}{2}$$
    for all $k \ge 4$ (as $k^2 - 4k + 4 = (k - 2)^2 \ge 4 > 0$).

This completes the proof for all $k \ge 4$ and $m \ge 2k(k - 2)$.

Now consider **$k = 3$ ($g = 7$, $4k - 2 = 10$, $4k = 12$)**.
- For **$m \ge 10$** ($n = 7 + m \ge 17$), $a \ge \frac{2n - 1 - 12}{2} \ge \frac{21}{2}$, so $a \ge 11 > 10 = 4k - 2$, and the exact same three-case argument applies verbatim: in Case A, $c \le 12 < 16.5 \le n - \frac{1}{2}$; in Case B, $Q(b) \le 5^2 = 25 < 34 \le 2n$; in Case C, Subcase C1 gives $\le 12 < 16.5$, Subcase C2 gives $h(1) = -\frac{5}{4} < 0$ and $h(5) = -\frac{5}{4} < 0$ so $\le 12 < 16.5$, and Subcase C3 gives $\le 9 + 6 - \frac{7}{2} = 11.5 < 16.5$.
- For **$m \in \{8, 9\}$** ($n \in \{15, 16\}$), we check directly (without Brandt's theorem) that no integer triple $(a, b, c)$ with $a + b + c = 2n - 1$, $a \ge b \ge 0$, $0 \le c \le 12$ simultaneously satisfies the integer forms of (I1), (I1'), and (I2) with $f_7$. Indeed, for $n = 15$ ($N = 29$): if $b + c \ge 10$ and $a \ge 10$, then (E1') fails since $c \le 12 < 14.5$; if $a \le 9$ (forcing $a = 9, b \in \{8, 9\}, c \in \{11, 12\}$), then $b + c \ge 19 \ge 10$, so $\Delta_7(b + c) \le 0$ and $\Delta_7(9) = 21 - 20.25 = 0.75$, giving $2\Delta_7(9) = 1.5 < 2.5 \le 15 - c - \frac{1}{2}$ in (E1'), contradiction; if $b + c \le 9$ and $c = 0$, then $Q(b) \le 25 < 30 = 2n$, violating (E1); if $b + c \le 9$ and $c \ge 1$, then $a = 29 - b - c \ge 20 \ge 10$ and $\max_{b+c \le 9, c \ge 1}(\Delta_7(b) + \Delta_7(b+c) + c) \le 12 < 14.5$, violating (E2). The same inequalities hold with even larger margin at $n = 16$.
- For **$m \in \{6, 7\}$** ($n \in \{13, 14\}$), we incorporate the coupled bipartite/non-bipartite dichotomy on $U_R = H_R \cup H_0$ and $U_B = H_B \cup H_0$: for each of $B[U_R]$ and $R[U_B]$, either the graph is bipartite—in which case BOTH $U_R$ and its induced subgraph $H_R$ are bipartite, giving $e_B(U_R) \le \lfloor (a+c)^2/4 \rfloor$ and $e_B(H_R) \le \lfloor a^2/4 \rfloor$ (and symmetrically for $U_B, H_B$)—or it is non-bipartite, in which case Lemma 2.3 gives $e_B(U_R) \le f_7^{\mathrm{nb}}(a + c)$ (symmetrically $f_7^{\mathrm{nb}}(b + c)$). Moreover, if both $B[U_R]$ and $R[U_B]$ are bipartite, then both $B[H_0]$ and $R[H_0]$ are bipartite, so $H_0$ has no monochromatic $K_3$, forcing $c \le R(K_3, K_3) - 1 = 5$. Exhaustive integer evaluation over all $(a, b, c)$ with $a + b + c \in \{25, 27\}$, $a \ge b \ge 0$, $0 \le c \le 12$, and all four bipartite/non-bipartite mode pairs shows that no triple survives (I1), (I1'), and (I2) simultaneously (verified explicitly in Section 7; note also $m = 7$ covers $S_7$ in Theorem 3).

Finally, the case **$k = 2$ ($g = 5$, all $m \ge 1$)** is Theorem 2, proved in Section 4 below. $\square$

**Proof of Corollary 1.1.** For $S_g(r)$, $m = r(2k + 1)$. When $k = 2$, $m \ge 5 \ge 1$ (Theorem 2). When $k = 3$, $m = 7r \ge 7 \ge 6$ for every $r \ge 1$ (Theorem 1). When $k \ge 4$ and $r \ge k - 2$, we have $m = r(2k + 1) \ge (k - 2)(2k + 1) = 2k^2 - 3k - 2 > 2k^2 - 4k = 2k(k - 2)$, so Theorem 1 applies. $\square$

---

## 4. Proof of Theorem 2 (All Hairy $5$-Cycles)

**Proof of Theorem 2.** Let $G = C_5(a_1, \dots, a_5)$ with $m = \sum_{i=1}^5 a_i \ge 1$ and $n = m + 5$. We consider $m = 1$, $m \ge 5$, $m \in \{3, 4\}$, and $m = 2$ in turn.

- **Case $m = 1$ ($n = 6$, $G = T_{5, 1}$).** This is a special case of Köhler [Köh87]; we include a self-contained four-line proof. Since $R(C_5, C_5) = 9 < 11$, any $2$-coloring of $K_{11}$ contains a monochromatic $C_5$, say red on $U$, with $W := V(K_{11}) \setminus U$ of size $6$. If no red $T_{5, 1}$ exists, every edge between $U$ and $W$ is blue, so $B$ contains $K_{5, 6}$. If $U$ or $W$ contains any blue edge, $K_{5, 6}$ plus that edge contains a blue $T_{5, 1}$; otherwise $W$ is a red $K_6$, which contains a red $T_{5, 1}$.

- **Case $m \ge 5$ ($n \ge 10$).** Applying Lemma 2.1 with $k = 2$ ($4k - 2 = 6$, $4k = 8$) and $a \ge b$, we have $a \ge \frac{2n - 1 - 8}{2} \ge \frac{11}{2}$, so $a \ge 6 = 4k - 2$ and $\Delta_5(a), \Delta_5(a + c) \le 0$.
  - If $b + c \ge 6$, then (E1') gives $c \ge n - \frac{1}{2} \ge 9.5$, contradicting $c \le 8$.
  - If $b + c \le 5$ and $c = 0$, then (E1) gives $2n \le Q(b) \le (2k - 1)^2 = 9$, contradicting $2n \ge 20$.
  - If $b + c \le 5$ and $c \ge 1$, then $\Delta_5(N) \le \Delta_5(4) = 2$ for all $N$, so (E2) gives $n - \frac{1}{2} \le \Delta_5(b) + \Delta_5(b + c) + c \le 2 + 2 + 5 = 9$, contradicting $n - \frac{1}{2} \ge 9.5$.

- **Case $m \in \{3, 4\}$ ($n \in \{8, 9\}$, $N \in \{15, 17\}$).** Applying the coupled bipartite/non-bipartite dichotomy (Lemma 2.3 plus $c \le 5$ whenever both $B[U_R]$ and $R[U_B]$ are bipartite), we check every integer triple $(a, b, c)$ with $a + b + c = 2n - 1$, $a \ge b \ge 0$, $0 \le c \le 8$:
  - For $n = 8$ ($N = 15$): if $B[U_R]$ and $R[U_B]$ are both bipartite, then $c \le 5$ and (I2) has $\Delta \le 0$ on all four sets, giving $8 - c - \frac{1}{2} \le 0 \implies c \ge 8$, impossible. Otherwise at least one of $B[U_R], R[U_B]$ is non-bipartite; testing all triples in $0 \le c \le 8$, $0 \le b \le \lfloor (15 - c)/2 \rfloor$ against (I1), (I1'), and (I2) with $f_5^{\mathrm{nb}}$ leaves **zero** surviving triples (verified exhaustively in Section 7; note $f_5^{\mathrm{nb}}(N) = \min(f_5(N), \max(\lfloor(N-1)^2/4\rfloor + 1, 2(N-1)))$).
  - For $n = 9$ ($N = 17$): the exact same check leaves **zero** surviving triples.

- **Case $m = 2$ ($n = 7$, $N = 13$).** Exhaustive evaluation of all triples $(a, b, c)$ with $a + b + c = 13$, $a \ge b \ge 0$, $0 \le c \le 8$ and all four bipartite/non-bipartite modes under (I1), (I1'), (I2), Lemma 2.3, and $R(K_3, K_3) = 6$ leaves a **unique** surviving triple and mode:
$$(a, b, c) = (6, 0, 7) \qquad \text{with } B[U_R] \text{ bipartite.}$$
  Since $b = 0$, we have $U_R = H_R \cup H_0 = V(K_{13})$, so the entire blue graph $B$ is bipartite! Letting $V(K_{13}) = X \sqcup Y$ be a bipartition of $B$, we have $\max(|X|, |Y|) \ge 7$, so the larger part induces a red clique $K_7$, which contains every $7$-vertex graph—in particular, a red copy of $G$. $\square$

---

## 5. Proof of Theorem 3 (Odd Sun Graphs $S_5, S_7, S_9, S_{11}$)

**Proof of Theorem 3.** For $G = S_g$ ($n = 2g$, $N = 4g - 1$), $R(S_g, S_g) \ge 4g - 1$. Suppose $K_{4g-1}$ has a $2$-coloring with no monochromatic $S_g$, and let $H_R \sqcup H_B \sqcup H_0$ be the partition of Lemma 2.1 with $a \ge b$ and $0 \le c \le 2g - 2$. We apply the coupled bipartite/non-bipartite dichotomy on $B[U_R]$ and $R[U_B]$ (using $e_B(U_R) \le \lfloor(a+c)^2/4\rfloor$, $e_B(H_R) \le \lfloor a^2/4 \rfloor$ when $B[U_R]$ is bipartite; $e_B(U_R) \le f_g^{\mathrm{nb}}(a + c)$ by Lemma 2.3 and $e_B(H_R) \le f_g(a)$ when $B[U_R]$ is non-bipartite; symmetrically for $R[U_B]$ and $R[H_B]$; and $c \le 5$ when both are bipartite by $R(K_3, K_3) = 6$) against (I1), (I1'), and (I2):

1. **$S_5$ ($g = 5$, $n = 10$, $N = 19$):** Already covered by Theorem 2 (and independently yields **0** surviving triples).
2. **$S_7$ ($g = 7$, $n = 14$, $N = 27$):** Already covered by Theorem 1 ($k = 3, m = 7 \ge 6$), yielding **0** surviving triples.
3. **$S_9$ ($g = 9$, $n = 18$, $N = 35$):** Exhaustive exact-integer evaluation leaves **0** triples with $B[U_R]$ non-bipartite, and exactly **6** surviving triples, all with $B[U_R]$ bipartite and $R[U_B]$ non-bipartite:
$$(a, b, c) \in \{(28, 7, 0),\; (27, 8, 0),\; (26, 9, 0),\; (27, 7, 1),\; (26, 8, 1),\; (26, 7, 2)\}.$$
   In every one of these $6$ triples, $b \le 9 = g$ and $|U_R| = a + c \in \{26, 27, 28\}$. Letting $U_R = X \sqcup Y$ ($|X| \ge |Y|$) be the bipartition of $B[U_R]$, inequality (I1) gives $2|X||Y| \ge 2 e_B(U_R) \ge \operatorname{rhs}_1(a, b, c)$, so
   $$(|X| - |Y|)^2 = |U_R|^2 - 4|X||Y| \le |U_R|^2 - 2\operatorname{rhs}_1(a, b, c).$$
   Across all $6$ triples, the largest value of $|U_R|^2 - 2\operatorname{rhs}_1$ is $27^2 - 2(357) = 15$ (at $(26, 8, 1)$), so $|X| - |Y| \le 3$, giving $|Y| \ge \lceil (26 - 3)/2 \rceil = 12 > 9 = g$. By Lemma 2.4(1), every one of the $6$ triples yields a contradiction.
4. **$S_{11}$ ($g = 11$, $n = 22$, $N = 43$):** Exhaustive exact-integer evaluation leaves **0** triples with $B[U_R]$ non-bipartite, and exactly **20** surviving triples, all with $B[U_R]$ bipartite and $R[U_B]$ non-bipartite:
   - **19 triples with $b \le 11 = g$** (having $7 \le b \le 11$, $0 \le c \le 6$, and $|U_R| = a + c \in [32, 36]$): across all $19$ triples, $|U_R|^2 - 2\operatorname{rhs}_1(a, b, c) \le 41$ (attained at $(31, 10, 2)$ where $|U_R| = 33$, $\operatorname{rhs}_1 = 524$), so $|X| - |Y| \le 6$, forcing $|Y| \ge \lceil (32 - 6)/2 \rceil = 13 > 11 = g$ (and evaluating each triple individually gives $|Y| \ge 14 > 11$). Lemma 2.4(1) rules out all $19$ triples.
   - **1 unique triple with $b > 11$:** $(a, b, c) = (31, 12, 0)$. Here $|U_R| = 31$, $f_{11}(12) = \binom{10}{2} + \binom{3}{2} = 48$, so $b(b - 1) - 2 f_{11}(12) = 132 - 96 = 36$, and (I1) yields
   $$2|X||Y| \ge 2 e_B(U_R) \ge 22(31) - 20(12) + 36 = 478 \implies |X||Y| \ge 239.$$
     Since $|X| + |Y| = 31$ and $17 \times 14 = 238 < 239$, the bipartition sizes are uniquely forced to $|X| = 16$ and $|Y| = 15$. Lemma 2.4(2) then yields a blue copy of $S_{11}$ in $K_{11, 9, 12} \subseteq B$, a contradiction. $\square$

---

## 6. Proof of Theorem 4 and Corollary 4.1 (Odd Tadpoles and Theta Graphs)

**Proof of Theorem 4.** Since $H$ is connected on $n$ vertices and contains the odd cycle $C_g$, $R(H, H) \ge 2n - 1$. For the upper bound, it suffices to show that every red/blue edge-coloring of $K_{2n-1}$ contains a monochromatic copy of $\Theta := \Theta(1, g - 1, m + 1)$, since $H \subseteq \Theta$. Suppose for contradiction that no monochromatic copy of $\Theta$ exists.

Since $n = g + m \ge 6$, by Rosta [Ros73] and Faudree–Schelp [FS74], $R(C_n, C_n) \le 2n - 1$, so $K_{2n-1}$ contains a monochromatic $n$-cycle $C^{(0)} = (v_0, v_1, \dots, v_{n-1})$, without loss of generality red. Put $s := g - 1$. Since $s^r \equiv \pm 1 \pmod n$, we have $\gcd(s, n) = 1$.

Observe that for any monochromatic $n$-cycle $C = (u_0, u_1, \dots, u_{n-1})$ of color $c \in \{\text{red}, \text{blue}\}$:
- If some chord $u_i u_{i + s}$ (indices modulo $n$) also has color $c$, then $C$ together with that single chord is a monochromatic copy of $\Theta(1, g - 1, m + 1)$ of color $c$ (its two arcs between $u_i$ and $u_{i+s}$ have lengths $s = g - 1$ and $n - s = m + 1$, forming $C_g$ and $C_{m+2}$ sharing the chord $u_i u_{i+s}$), and therefore contains a monochromatic copy of $H$.
- Otherwise, every chord $u_i u_{i+s}$ ($i \in \mathbb{Z}_n$) has the opposite color $\bar{c}$. Since $\gcd(s, n) = 1$, the sequence $(u_0, u_s, u_{2s}, \dots, u_{(n-1)s})$ visits all $n$ vertices of $C$ and forms a monochromatic $n$-cycle $C'$ of color $\bar{c}$ on the same vertex set $V(C)$.

Iterating this observation starting from the red cycle $C^{(0)}$ shows that for every integer $j \ge 0$, all edges $\{v_i v_{i + s^j} : i \in \mathbb{Z}_n\}$ (indices modulo $n$) form a monochromatic $n$-cycle $C^{(j)}$ that is **red if $j$ is even** and **blue if $j$ is odd**.

Take $j = r$. By hypothesis, $r$ is odd and $s^r \equiv \pm 1 \pmod n$. Therefore, the edge set $\{v_i v_{i + s^r} : i \in \mathbb{Z}_n\}$ coincides with $\{v_i v_{i \pm 1} : i \in \mathbb{Z}_n\} = E(C^{(0)})$. Because $r$ is odd, every edge of $C^{(0)}$ must be blue, contradicting that $C^{(0)}$ is red. $\square$

**Proof of Corollary 4.1.** Let $n = p^e$ where $p \equiv 3 \pmod 4$ is prime and $e \ge 1$. Since $p$ is odd, the multiplicative group $(\mathbb{Z}/p^e\mathbb{Z})^\times$ is cyclic of order $\varphi(p^e) = p^{e-1}(p - 1)$. Because $p \equiv 3 \pmod 4$, the half-order $r := \varphi(p^e)/2 = p^{e-1}\frac{p-1}{2}$ is **odd**, and the unique element of order $2$ in $(\mathbb{Z}/p^e\mathbb{Z})^\times$ is $-1$. For any odd $g \in \{5, 7, \dots, p^e - 2\}$ with $p \nmid (g - 1)$, the residue $s = g - 1$ lies in $(\mathbb{Z}/p^e\mathbb{Z})^\times$, so $(s^r)^2 = s^{\varphi(p^e)} \equiv 1 \pmod{p^e}$, whence $s^r \equiv \pm 1 \pmod{p^e}$ with $r$ odd. Theorem 4 applies directly. When $e = 1$, $1 \le g - 1 \le p - 3 < p$ automatically satisfies $p \nmid (g - 1)$. $\square$

### Selected Explicit Small-Tail Odd Tadpoles Settled by Theorem 4

All cases below are not covered by any explicit prior result (since the threshold $N(k)$ of Burr–Grossman [BG82] is non-explicit), and each carries the stronger bicyclic result $R(\Theta(1, g-1, m+1), \Theta(1, g-1, m+1)) = 2n - 1$:

| Order $n$ | Odd tadpoles $T_{g, m}$ ($g \ge 5, m \ge 2$) | Exact $R(T_{g, m}, T_{g, m})$ | Minimal odd $r$ with $(g-1)^r \equiv \pm 1 \pmod n$ |
|---:|---|---:|---|
| $7$ | $T_{5, 2}$ | $13$ | $r = 3$ ($4^3 \equiv +1$) |
| $9$ | $T_{5, 4}$ | $17$ | $r = 3$ ($4^3 \equiv +1$) |
| $11$ | $T_{5, 6},\; T_{7, 4},\; T_{9, 2}$ | $21$ | $r = 5$ ($4^5, 6^5, 8^5 \equiv \pm 1$) |
| $13$ | $T_{5, 8},\; T_{11, 2}$ | $25$ | $r = 3$ ($4^3 \equiv -1$, $10^3 \equiv -1$) |
| $19$ | $T_{5, 14},\; T_{7, 12},\; T_{9, 10},\; T_{11, 8},\; T_{13, 6},\; T_{15, 4},\; T_{17, 2}$ | $37$ | $r \in \{3, 9\}$ (all $s^9 \equiv \pm 1$) |

All pairs with $n \le 200$ are checked directly by `src/verify_grossman.py`.

---

## 7. Independent Computational Verification

Although every proof in Sections 2–6 is a complete mathematical proof requiring no computer assistance, the companion script `src/verify_grossman.py` (invoked via `./verify.sh`, using only Python's standard library, zero floating-point arithmetic, and zero `assert` statements) independently checks:

1. **Lower-bound constructions (Pass 1):** Explicitly constructs the generic $2$-coloring $(K_{n-1, n-1}, 2K_{n-1})$ on $2n - 2$ vertices for nine representative orders $n \in \{6, 7, 8, 9, 10, 11, 14, 18, 22\}$, verifying that the red graph is bipartite by construction (with $(n - 1)^2$ edges) and that breadth-first search on the blue graph finds exactly two connected components of order $n - 1 < n$.
2. **Exact integer evaluation of Theorem 1 and Theorem 2 reductions (Pass 2):** Evaluates (I1), (I1'), (I2), $f_g(N)$, $\Delta_g(N)$, and $f_g^{\mathrm{nb}}(N)$ in exact integer arithmetic across all $(a, b, c)$ triples for $k = 2$ ($m = 2 \dots 20$), $k = 3$ ($m = 6 \dots 20$, plus Brandt-free check for $m = 8 \dots 20$), and $k \in \{4, \dots, 35\}$ at the sharp threshold $m = 2k(k - 2)$, confirming every count stated in Sections 3–4 (including zero survivors for $g = 5, m \ge 3$; unique survivor $(6, 0, 7)$ with $B[U_R]$ bipartite for $g = 5, m = 2$; zero survivors for $g = 7, m \ge 6$; and zero survivors for all $k \ge 4, m = 2k(k - 2)$).
3. **Exact integer evaluation and embedding check for Theorem 3 (Pass 3):** Verifies all $(a, b, c)$ triples and all four bipartite/non-bipartite mode pairs for $S_5, S_7, S_9, S_{11}$ (0 survivors for $S_5, S_7$; 0 non-bipartite and exactly 6 bipartite with $b \le 9, |Y| \ge 12$ for $S_9$; 0 non-bipartite and exactly 20 bipartite for $S_{11}$, 19 with $b \le 11$ and individual $|Y| \ge 14 > 11$ plus the unique $b = 12$ triple $(31, 12, 0)$ forcing $|X| = 16, |Y| = 15$), checks the clique-plus-matching $S_g$-embedding step of Lemma 2.4 for $g \in \{5, 7, 9, 11\}$ and every $|X| \in [g, 2g - 1]$, and explicitly constructs and checks the $(11, 10, 1)$ embedding of $S_{11}$ into $K_{11, 9, 12}$.
4. **Theorem 4 and Corollary 4.1 verification (Pass 4):** Enumerates all $(g, m)$ with $g \ge 5$ odd, $m \ge 2$, $n = g + m \le 200$ satisfying $(g - 1)^r \equiv \pm 1 \pmod n$ for odd $r$, verifies $\gcd(g - 1, n) = 1$, simulates the exact $r$-step chord-cycle parity contradiction on $\mathbb{Z}_n$, checks explicit spanning edge-containment of $T_{g, m}$ and every adjacent two-path graph $C_g(P_{m_1}, P_{m_2})$ inside $\Theta(1, g - 1, m + 1)$ for all $n \le 35$, and verifies Corollary 4.1 for every prime power $p^e \le 200$ with $p \equiv 3 \pmod 4$.

---

## References

- [BG82] S. A. Burr and J. W. Grossman, *Ramsey numbers of graphs with long tails*, Discrete Mathematics **41** (1982), 223–227.
- [Bra97] S. Brandt, *A sufficient condition for all short cycles*, Discrete Applied Mathematics **79** (1997), 63–66.
- [EG59] P. Erdős and T. Gallai, *On maximal paths and circuits of graphs*, Acta Mathematica Academiae Scientiarum Hungaricae **10** (1959), 337–356.
- [FG15] Z. Füredi and D. S. Gunderson, *Extremal numbers for odd cycles*, Combinatorics, Probability and Computing **24**(4) (2015), 641–645 (arXiv:1310.6766).
- [FS74] R. J. Faudree and R. H. Schelp, *All Ramsey numbers for cycles in graphs*, Discrete Mathematics **8** (1974), 313–329.
- [Gro79] J. W. Grossman, *Some Ramsey numbers of unicyclic graphs*, Ars Combinatoria **8** (1979), 59–63.
- [Hal35] P. Hall, *On representatives of subsets*, Journal of the London Mathematical Society **10** (1935), 26–30.
- [Köh87] W. Köhler, *On a conjecture by Grossman*, Ars Combinatoria **23** (1987), 103–106.
- [Kön31] D. König, *Gráfok és mátrixok*, Matematikai és Fizikai Lapok **38** (1931), 116–119.
- [KR01] I. Krasikov and Y. Roditty, *On some Ramsey numbers of unicyclic graphs*, Bulletin of the Institute of Combinatorics and its Applications **33** (2001), 29–34.
- [LK23] R. M. Low and A. Kapbasov, *New diagonal graph Ramsey numbers of unicyclic graphs*, Theory and Applications of Graphs **10**(1) (2023), Article 9, 12 pages.
- [LK26] R. M. Low and A. Kapbasov, *Diagonal graph Ramsey numbers of even cycles with pendant edges*, Australasian Journal of Combinatorics **94**(1) (2026), 221–234.
- [Rad26] S. P. Radziszowski, *Small Ramsey numbers*, Electronic Journal of Combinatorics, Dynamic Survey **DS1**, Revision #18 (April 24, 2026).
- [Ros73] V. Rosta, *On a Ramsey-type problem of J. A. Bondy and P. Erdős, I & II*, Journal of Combinatorial Theory, Series B **15** (1973), 94–120.
- [XWLM25] X. Xu, M. Wei, H.-J. Lai, and Y. Mao, *Ramsey and Gallai–Ramsey numbers for comb and sun graphs*, Discrete Applied Mathematics **362** (2025), 131–145.
