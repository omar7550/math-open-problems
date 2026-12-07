# Exact and Asymptotic Multicolor Berge-Clique Ramsey Numbers in the Linear Regime $c < r < 2c$

## Abstract

We determine exact values and sharp asymptotics for the $c$-color $r$-uniform Berge-clique Ramsey number $R(\mathcal{B}^r K_{n_1}, \dots, \mathcal{B}^r K_{n_c})$ across the linear regime $c < r < 2c$, resolving gaps left open by Gerbner, Methuku, Omidi, and Vizer (*SIAM J. Discrete Math.* **34**(1), 2020, 351–369) and Gerbner (*Electron. J. Combin.* **27**(2), 2020, #P2.39; see Radziszowski's Dynamic Survey DS1 rev. #18, §7.3(e)).

1. **Exact formula at $r = 2c - 1$ (all $c \ge 3$, diagonal and off-diagonal).** We prove that whenever $c \ge 3$ and $\lfloor \frac{1}{c - 1}\sum_{i=1}^c (n_i - 2) \rfloor \ge \max_i n_i + (2c - 4) + (c - 1)(\binom{2c-1}{2} - 1)$ (in particular, on the diagonal for all $n \ge (c - 1)((2c - 2) + (c - 1)(\binom{2c-1}{2} - 1)) + 2$),
   $$R\bigl(\mathcal{B}^{2c - 1} K_{n_1}, \dots, \mathcal{B}^{2c - 1} K_{n_c}\bigr) = \left\lfloor \frac{\sum_{i=1}^c (n_i - 2)}{c - 1} \right\rfloor + 1.$$
   This completely eliminates the additive error $+c(2c - 1)(c - 2)\binom{2c - 1}{2}$ in Gerbner (*Electron. J. Combin.* 2020, Theorem 1) and tightens the lower bound of Gerbner–Methuku–Omidi–Vizer (Theorem 3(i)) by up to $c - 2$ vertices. (The case $c = 2, r = 3$ is the known theorem $R(\mathcal{B}^3 K_s, \mathcal{B}^3 K_t) = s + t - 3$ for $s \ge 4, t \ge 5$ of Salia–Tompkins–Wang–Zamora, *Electron. J. Combin.* 2019, Theorem 2.)
2. **Exact asymptotics at $r = 2c - 2$ (all $c \ge 3$).** We prove
   $$\frac{2c - 3}{2c - 5} n - O(\log n) \le R_c\bigl(\mathcal{B}^{2c - 2} K_n\bigr) \le \frac{2c - 3}{2c - 5} n + O_c(1),$$
   with an explicit finite additive constant for every $c \ge 4$ (and $3n - O(\log n) \le R_3(\mathcal{B}^4 K_n) \le 3n$ at $c = 3$).
3. **Exact asymptotics at the linear boundary $r = c + 1$ (all $c \ge 3$, diagonal and off-diagonal).** Whenever $\min_i n_i > (c - 1) 2^{c - 2} \lceil (\max_j n_j)^{(c - 2)/(c - 1)} \rceil$ (in particular, for all sufficiently large diagonal $n_1 = \dots = n_c = n$), we prove
   $$R\bigl(\mathcal{B}^{c + 1} K_{n_1}, \dots, \mathcal{B}^{c + 1} K_{n_c}\bigr) = \sum_{i = 1}^c n_i - O_c\Bigl(\bigl(\max_j n_j\bigr)^{\frac{c - 2}{c - 1}}\Bigr)$$
   (and $n_1 + n_2 + n_3 - O(\log \max_j n_j)$ for $c = 3, r = 4$ whenever $\min_i n_i > 4\lceil \log_2(\max_j n_j + 1)\rceil$), matching the upper bound $\sum_{i=1}^c n_i$ of Gerbner–Methuku–Omidi–Vizer (Theorem 3(ii)) and closing the factor-$(c - 1)$ gap from their $\frac{c}{c - 1} n$ lower bound.
4. **Universal improvements and unbounded growth in the intermediate regime $c + 2 \le r \le 2c - 3$.** For all $c \ge 3$ and $c + 2 \le r \le 2c - 1$, a short private-hyperedge light-pair argument improves the general upper bound $\frac{c}{r - c - 1} n$ of Gerbner–Methuku–Omidi–Vizer (Theorem 3(iii)) to $\lfloor \frac{1}{r - c} \sum_{i=1}^c (n_i - 2) \rfloor + 1$ (halving it at $r = c + 2$). In the opposite direction, we establish a general lower-bound framework combining iterated-$K_2$ Gallai edge-colorings with $s$-wise intersecting hypergraphs ($s = r - c$), strictly beating $\frac{c}{c - 1} n$ for every $(c, r)$ in $c + 2 \le r \le 2c - 3$. Instantiating this framework with the hyperplanes of projective spaces $PG(s, q)$ yields $R_c(\mathcal{B}^{c + s} K_n) \ge \frac{q^{s + 1} - 1}{q^s - 1} n - o(n)$ whenever $c \ge \frac{q^{s + 1} - 1}{q - 1}$, proving that for every fixed $s = r - c \ge 2$ the linear coefficient $R_c(\mathcal{B}^{c + s} K_n) / n$ grows unboundedly as $\Omega(c^{1/s})$.

---

## 1. Introduction and Main Results

For a graph $G = (V(G), E(G))$ and an integer $r \ge 2$, an $r$-uniform hypergraph $\mathcal{H} = (V(\mathcal{H}), E(\mathcal{H}))$ is a *Berge copy* of $G$ (denoted $\mathcal{B}^r G$) if $V(G) \subseteq V(\mathcal{H})$ and there exists an injection $\varphi : E(G) \to E(\mathcal{H})$ such that $e \subseteq \varphi(e)$ for every $e \in E(G)$. Given integers $r \ge 3$, $c \ge 2$, and $n_1, \dots, n_c \ge 2$, the *multicolor Berge-clique Ramsey number* $R(\mathcal{B}^r K_{n_1}, \dots, \mathcal{B}^r K_{n_c})$ is the least positive integer $N$ such that every $c$-coloring of the edges of the complete $r$-uniform hypergraph $K_N^{(r)}$ contains, for some color $i \in [c] := \{1, \dots, c\}$, a monochromatic copy of $\mathcal{B}^r K_{n_i}$. When $n_1 = \dots = n_c = n$, we write $R_c(\mathcal{B}^r K_n)$ for the diagonal Ramsey number.

The systematic study of multicolor Berge-clique Ramsey numbers was initiated by Axenovich and Gyárfás **[AxGy19]**, Salia, Tompkins, Wang, and Zamora **[SaTWZ19]**, Gerbner, Methuku, Omidi, and Vizer **[GerMOV20]**, Gerbner **[Ger20]**, and Pálvölgyi **[Pal21]** (summarized in Radziszowski's Dynamic Survey **[DS1.18, §7.3(e)]**). For related two-color *shadow* generalizations (where hyperedges need not be distinct), see Erdős and O'Neil **[ErdON73, Theorem 1]** and Tran **[Tra22]**.

As a function of $n$ for fixed $r$ and $c$, $R_c(\mathcal{B}^r K_n)$ undergoes sharp regime transitions (theorem numbers below follow the arXiv v3 text of **[GerMOV20]**):
- For $r > 2c$, $R_c(\mathcal{B}^r K_n) = n$ (**[GerMOV20, Proposition 1]**); for $r = 2c$, $R_c(\mathcal{B}^{2c} K_n) = n + 1$ for all sufficiently large $n$ (**[GerMOV20, Theorem 2]**).
- For $r \le c$, $R_c(\mathcal{B}^r K_n)$ is superlinear in $n$ (**[Ger20, Theorems 3–4]**) and exponential once $c > \binom{r}{2}$ (**[Pal21]**).
- For $c < r < 2c$ (the *linear regime*), $R_c(\mathcal{B}^r K_n) = \Theta_{c, r}(n)$.

In the linear regime $c < r < 2c$, the previously best known general bounds were:
- **Lower bound ([GerMOV20, Theorem 3(i)]):** for all $2 < r < 2c$,
  $$R_c(\mathcal{B}^r K_n) \ge 1 + c \left\lfloor \frac{n - 2}{c - 1} \right\rfloor = \frac{c}{c - 1} n - O_c(1).$$
- **Upper bounds ([GerMOV20, Theorem 3(ii)–(iii)]):** for $c < r$,
  $$R(\mathcal{B}^r K_{n_1}, \dots, \mathcal{B}^r K_{n_c}) \le \sum_{i = 1}^c n_i,$$
  and for $c + 1 < r < 2c$ and sufficiently large $n$,
  $$R_c(\mathcal{B}^r K_n) \le \frac{c}{r - c - 1} n.$$
- **Boundary $r = 2c - 1$ ([SaTWZ19, Theorem 2]; [Ger20, Theorem 1]):** for $c = 2, r = 3$, Salia, Tompkins, Wang, and Zamora proved the exact off-diagonal formula $R(\mathcal{B}^3 K_s, \mathcal{B}^3 K_t) = s + t - 3$ for all $s \ge 4, t \ge 5$; for general $c \ge 3$ and sufficiently large $n$, Gerbner proved
  $$R_c(\mathcal{B}^{2c - 1} K_n) \le \frac{c}{c - 1} n + c(2c - 1)(c - 2)\binom{2c - 1}{2},$$
  leaving an additive gap of size $\Theta(c^5)$ and leaving all asymptotics for $c + 1 \le r \le 2c - 2$ ($c \ge 3$) open between $\frac{c}{c - 1} n$ and $\min(c n, \frac{c}{r - c - 1} n)$.

In this paper we determine the exact value at $r = 2c - 1$, exact asymptotics at $r = 2c - 2$ and $r = c + 1$, and substantially sharper upper and lower bounds throughout the entire linear regime $c + 2 \le r \le 2c - 3$.

Throughout the paper, for integers $c \ge 3$ and $c + 2 \le r \le 2c - 1$, set
$$B_r := \binom{r}{2} - 1, \qquad T(c, r) := (r - 2) + (c - 1) B_r.$$

**Theorem 1 (Exact Formula at $r = 2c - 1$ for All $c \ge 3$).** *Let $c \ge 3$ and $r = 2c - 1$. Let $n_1, \dots, n_c \ge 2$ be integers satisfying*
$$M := \left\lfloor \frac{\sum_{i = 1}^c (n_i - 2)}{c - 1} \right\rfloor \ge \max_{1 \le i \le c} n_i + T(c, 2c - 1) - 1.$$
*Then*
$$R\bigl(\mathcal{B}^{2c - 1} K_{n_1}, \dots, \mathcal{B}^{2c - 1} K_{n_c}\bigr) = M + 1 = \left\lfloor \frac{\sum_{i = 1}^c (n_i - 2)}{c - 1} \right\rfloor + 1.$$
*In particular, on the diagonal $n_1 = \dots = n_c = n$, for every integer $n \ge (c - 1)\bigl(T(c, 2c - 1) + 1\bigr) + 2$,*
$$R_c\bigl(\mathcal{B}^{2c - 1} K_n\bigr) = \left\lfloor \frac{c(n - 2)}{c - 1} \right\rfloor + 1 = n - 1 + \left\lfloor \frac{n - 2}{c - 1} \right\rfloor.$$
*(For $c = 3, r = 5$, this holds for all $n \ge 46$: $R_3(\mathcal{B}^5 K_n) = n - 1 + \lfloor (n - 2)/2 \rfloor$.)*

**Theorem 2 (Exact Asymptotics at $r = 2c - 2$ for All $c \ge 3$).** *Let $c \ge 3$ and $r = 2c - 2$.*
1. *For $c = 3, r = 4$ and all $n \ge 4$,*
   $$3n - O(\log n) \le R_3\bigl(\mathcal{B}^4 K_n\bigr) \le 3n.$$
2. *For every $c \ge 4$, set $M_0 := 4 B_{2c - 2} + c$. Then for every integer $n \ge \lceil \frac{2c - 5}{2} T(c, 2c - 2) \rceil$,*
   $$R_c\bigl(\mathcal{B}^{2c - 2} K_n\bigr) \le \left\lfloor \frac{(2c - 3)(n - 2) + 3(c - 3)(c + 2) M_0}{2c - 5} \right\rfloor + 1.$$
3. *For every $c \ge 3$ and all $n \ge 4$,*
   $$R_c\bigl(\mathcal{B}^{2c - 2} K_n\bigr) \ge (2c - 3)\left\lfloor \frac{n - 1 - 4\lceil \log_2(n + 1) \rceil}{2c - 5} \right\rfloor + 1 = \frac{2c - 3}{2c - 5} n - O(\log n).$$
*Consequently, for every $c \ge 3$,*
$$R_c\bigl(\mathcal{B}^{2c - 2} K_n\bigr) = \left(\frac{2c - 3}{2c - 5} + o(1)\right) n.$$

**Theorem 3 (Exact Asymptotics at the Linear Boundary $r = c + 1$ for All $c \ge 3$).** *Let $c \ge 3$ and $r = c + 1$. For all integers $n_1, \dots, n_c \ge 2$ with $n_{\max} := \max_{1 \le i \le c} n_i$ and $\min_{1 \le i \le c} n_i \ge (c - 1) 2^{c - 2} \lceil n_{\max}^{\frac{c - 2}{c - 1}} \rceil + 1$,*
$$\sum_{i = 1}^c n_i - c(c - 1) 2^{c - 2} \bigl\lceil n_{\max}^{\frac{c - 2}{c - 1}} \bigr\rceil - c + 1 \le R\bigl(\mathcal{B}^{c + 1} K_{n_1}, \dots, \mathcal{B}^{c + 1} K_{n_c}\bigr) \le \sum_{i = 1}^c n_i.$$
*For $c = 3, r = 4$ and all $n_1, n_2, n_3 \ge 2$ with $\min_{1 \le i \le 3} n_i \ge 4 \lceil \log_2(n_{\max} + 1) \rceil + 1$, the error term sharpens to logarithmic:*
$$n_1 + n_2 + n_3 - 12 \lceil \log_2(n_{\max} + 1) \rceil - 2 \le R\bigl(\mathcal{B}^4 K_{n_1}, \mathcal{B}^4 K_{n_2}, \mathcal{B}^4 K_{n_3}\bigr) \le n_1 + n_2 + n_3.$$
*In particular, on the diagonal $n_1 = \dots = n_c = n$, $R_c(\mathcal{B}^{c + 1} K_n) = (c - o(1)) n$ for every $c \ge 3$.*

**Theorem 4 (General Linear Regime $c + 2 \le r \le 2c - 3$).** *Let $c \ge 3$, $c + 2 \le r \le 2c - 1$, and $s := r - c \in \{2, \dots, c - 1\}$.*
1. *(Universal sharpened upper bound.) Whenever $n_1, \dots, n_c \ge 2$ satisfy $\lfloor \frac{1}{s}\sum_{i=1}^c (n_i - 2) \rfloor + 1 \ge \max_i n_i + T(c, r)$,*
   $$R\bigl(\mathcal{B}^r K_{n_1}, \dots, \mathcal{B}^r K_{n_c}\bigr) \le \left\lfloor \frac{\sum_{i = 1}^c (n_i - 2)}{r - c} \right\rfloor + 1.$$
   *On the diagonal, $R_c(\mathcal{B}^r K_n) \le \lfloor \frac{c(n - 2)}{r - c} \rfloor + 1$ for all $n \ge \lceil \frac{s T(c, r) + 2c}{2c - r} \rceil$, strictly improving [GerMOV20, Theorem 3(iii)]'s $\frac{c}{r - c - 1} n$ for every $c + 2 \le r \le 2c - 1$.*
2. *(Master $s$-wise intersecting Gallai lower bound.) Let $\mathcal{A} = \{A_1, \dots, A_t\}$ be a non-empty family of proper non-empty subsets of $[c]$ such that every $p \le s$ sets in $\mathcal{A}$ have a non-empty common intersection. For any positive integer weights $w_1, \dots, w_t$ with $W = \sum_{j=1}^t w_j$ and $\mu := \max_{i \in [c]} \frac{1}{W} \sum_{j : i \in A_j} w_j < 1$,*
   $$R_c\bigl(\mathcal{B}^{c + s} K_n\bigr) \ge \frac{1}{\mu} n - O_{c, \mathcal{A}, w}\Bigl(n^{\frac{b_{\max} - 1}{b_{\max}}}\Bigr), \qquad b_{\max} := \max_{1 \le j \le t} (c - |A_j|) \le c - 1.$$
3. *(Explicit universal and projective-space corollaries.) For all $c \ge 5$ and $2 \le s \le c - 3$,*
   $$\liminf_{n \to \infty} \frac{R_c(\mathcal{B}^{c + s} K_n)}{n} \ge \max\left(\frac{s + 1}{s},\, \frac{c}{c - \lfloor (c - 1)/s \rfloor}\right) > \frac{c}{c - 1}.$$
   *Moreover, whenever $q$ is a prime power with $c \ge \frac{q^{s + 1} - 1}{q - 1}$, the hyperplanes of the projective space $PG(s, q)$ give*
   $$\liminf_{n \to \infty} \frac{R_c(\mathcal{B}^{c + s} K_n)}{n} \ge \frac{q^{s + 1} - 1}{q^s - 1} > q.$$
   *In particular, taking $q$ to be the largest power of $2$ with $\frac{q^{s + 1} - 1}{q - 1} \le c$, for every $s \ge 2$ and every $c \ge 2^{s + 1} - 1$,*
   $$\liminf_{n \to \infty} \frac{R_c(\mathcal{B}^{c + s} K_n)}{n} > 2^{-1 - 1/s} c^{1/s}.$$
   *In addition, for $c = 6, r = 8$ ($s = 2$), the $10$ triangles of the hemi-icosahedron on $[6]$ give $\liminf_{n \to \infty} R_6(\mathcal{B}^8 K_n) / n \ge 2$.*

---

## 2. Light-Pair Graphs, Hall Lifting, and the Private-Hyperedge Lemma

Fix integers $c \ge 2$, $r \ge 3$, $n_1, \dots, n_c \ge 2$, and $N \ge \max_i n_i$. Let $\chi : \binom{V}{r} \to [c]$ be a $c$-coloring of $K_N^{(r)}$ on vertex set $V$ ($|V| = N$) containing no monochromatic $\mathcal{B}^r K_{n_i}$ of color $i$ for any $i \in [c]$.

For each color $i \in [c]$, define the *light graph* $G_i = (V, E_i)$ by
$$E_i := \left\{ \{u, v\} \in \binom{V}{2} : \bigl|\{F \in \tbinom{V}{r} : \{u, v\} \subset F,\; \chi(F) = i\}\bigr| < \binom{r}{2} \right\},$$
let $V_i := \{v \in V : \deg_{G_i}(v) \ge 1\}$ be the set of non-isolated vertices of $G_i$, and for each vertex $v \in V$ define its *light-support multiplicity*
$$m(v) := \bigl|\{i \in [c] : v \in V_i\}\bigr|.$$

**Lemma 2.1 (Hall Lifting and Support Lower Bound).** *If $U \subseteq V$ is an independent set in $G_i$, then $U$ spans a monochromatic color-$i$ $\mathcal{B}^r K_{|U|}$. Consequently, for every $i \in [c]$, $V_i \ne \emptyset$ and*
$$|V_i| \ge N - n_i + 2.$$

*Proof.* Let $U \subseteq V$ be an independent set in $G_i$, and form the bipartite graph between $\binom{U}{2}$ and the set $\mathcal{H}_i$ of color-$i$ hyperedges by placing an edge between $e \in \binom{U}{2}$ and $F \in \mathcal{H}_i$ whenever $e \subset F$. Since $U$ contains no edge of $G_i$, every $e \in \binom{U}{2}$ has degree at least $\binom{r}{2}$. Conversely, every hyperedge $F \in \mathcal{H}_i$ has size $r$ and thus contains at most $\binom{r}{2}$ pairs from $\binom{U}{2}$. Therefore, for every subset $A \subseteq \binom{U}{2}$,
$$\binom{r}{2} |A| \le \sum_{e \in A} \deg(e) \le \sum_{F \in N(A)} \deg(F) \le \binom{r}{2} |N(A)|,$$
whence $|N(A)| \ge |A|$. By Hall's Marriage Theorem, there is an injection $\varphi : \binom{U}{2} \to \mathcal{H}_i$ with $e \subset \varphi(e)$ for all $e \in \binom{U}{2}$, forming a monochromatic color-$i$ $\mathcal{B}^r K_{|U|}$.

Now fix $i \in [c]$. If $V_i = \emptyset$, then $V$ itself is an independent set in $G_i$, yielding a color-$i$ $\mathcal{B}^r K_N$ with $N \ge n_i$, a contradiction. Thus $V_i \ne \emptyset$. Pick any vertex $v \in V_i$ and set $U := (V \setminus V_i) \cup \{v\}$. Because every edge of $G_i$ has both endpoints in $V_i$, no edge of $G_i$ lies inside $U$. Hence $U$ is independent in $G_i$, so $|U| \le n_i - 1$, i.e., $(N - |V_i|) + 1 \le n_i - 1$, which gives $|V_i| \ge N - n_i + 2$. $\square$

**Lemma 2.2 (Private-Hyperedge Multiplicity Bound).** *Suppose $c \ge 3$, $c + 2 \le r \le 2c - 1$, and $N \ge \max_{1 \le i \le c} n_i + T(c, r)$, where $T(c, r) = (r - 2) + (c - 1)(\binom{r}{2} - 1)$. Then*
$$m(v) \le 2c - r \qquad \text{for every } v \in V.$$

*Proof.* Set $p := 2c - r \in \{1, \dots, c - 2\}$. Suppose for contradiction that some vertex $v \in V$ satisfies $m(v) \ge p + 1$. Note that $p + 2 = 2c - r + 2 \le c$ since $r \ge c + 2$. Without loss of generality, $v \in V_2 \cap V_3 \cap \dots \cap V_{p + 2}$ (leaving color $1$ outside this list).

For each $i \in \{2, \dots, p + 2\}$, since $v \in V_i$, choose an edge $e_i = \{v, w_i\} \in E_i$ incident to $v$. For each remaining color $j \in \{p + 3, \dots, c\}$ (there are $c - p - 2 = r - c - 2 \ge 0$ such colors), since $V_j \ne \emptyset$ by Lemma 2.1, choose any edge $e_j \in E_j$. Let $S_0 := \bigcup_{i = 2}^c e_i$. The $p + 1$ edges $e_2, \dots, e_{p + 2}$ all share $v$, so their union has size at most $p + 2$, while each of the $c - p - 2$ edges $e_{p + 3}, \dots, e_c$ contributes at most $2$ vertices. Hence
$$|S_0| \le (p + 2) + 2(c - p - 2) = 2c - p - 2 = r - 2.$$
Pad $S_0$ arbitrarily to a subset $S \subset V$ of size $|S| = r - 2$ (possible since $N > r - 2$).

For every unordered pair $\{x, y\} \in \binom{V \setminus S}{2}$, define the $r$-subset $F(x, y) := S \cup \{x, y\} \in \binom{V}{r}$. Notice that:
1. The map $\{x, y\} \mapsto F(x, y)$ is injective because $F(x, y) \setminus S = \{x, y\}$.
2. Every $F(x, y)$ contains $e_i$ for every $i \in \{2, \dots, c\}$.

For each $i \in \{2, \dots, c\}$, since $e_i \in E_i$ belongs to at most $B_r = \binom{r}{2} - 1$ hyperedges of color $i$, at most $B_r$ pairs $\{x, y\} \in \binom{V \setminus S}{2}$ have $\chi(F(x, y)) = i$. Define the auxiliary graph $H_{\mathrm{bad}}$ on $V \setminus S$ whose edges are all pairs $\{x, y\}$ with $\chi(F(x, y)) \ne 1$. Then
$$|E(H_{\mathrm{bad}})| \le (c - 1) B_r.$$
Deleting one endpoint from each edge of $H_{\mathrm{bad}}$ produces an independent set $U \subseteq V \setminus S$ of $H_{\mathrm{bad}}$ of size
$$|U| \ge |V \setminus S| - |E(H_{\mathrm{bad}})| \ge N - (r - 2) - (c - 1) B_r = N - T(c, r) \ge n_1.$$
For every pair $\{x, y\} \in \binom{U}{2}$, the hyperedge $F(x, y)$ has color $1$, and these hyperedges are pairwise distinct by injectivity. Thus $U$ together with $\{F(x, y) : \{x, y\} \in \binom{U}{2}\}$ forms a monochromatic color-$1$ $\mathcal{B}^r K_{|U|}$ with $|U| \ge n_1$, a contradiction. $\square$

**Proof of Theorem 4(1) (Universal Sharpened Upper Bound).** Let $c \ge 3$, $c + 2 \le r \le 2c - 1$, $s = r - c$, and $N := \lfloor \frac{1}{s}\sum_{i=1}^c (n_i - 2) \rfloor + 1 \ge \max_i n_i + T(c, r)$. Suppose for contradiction that $K_N^{(r)}$ admits a $c$-coloring with no monochromatic $\mathcal{B}^r K_{n_i}$ of color $i$. By Lemmas 2.1 and 2.2,
$$\sum_{i = 1}^c (N - n_i + 2) \le \sum_{i = 1}^c |V_i| = \sum_{v \in V} m(v) \le (2c - r) N.$$
Rearranging yields
$$(r - c) N \le \sum_{i = 1}^c (n_i - 2) \implies N \le \left\lfloor \frac{\sum_{i = 1}^c (n_i - 2)}{r - c} \right\rfloor = N - 1,$$
a contradiction. On the diagonal $n_1 = \dots = n_c = n$, $N = \lfloor \frac{c(n - 2)}{s} \rfloor + 1 > \frac{c(n - 2)}{s}$, so $N - n \ge T(c, r)$ holds whenever $\frac{(2c - r) n - 2c}{s} \ge T(c, r)$, i.e., $n \ge \lceil \frac{s T(c, r) + 2c}{2c - r} \rceil$. $\square$

---

## 3. Exact Formula at $r = 2c - 1$ (Proof of Theorem 1)

*Proof of Theorem 1.* Let $c \ge 3$, $r = 2c - 1$ (so $s = r - c = c - 1$ and $2c - r = 1$), and $M := \lfloor \frac{1}{c - 1}\sum_{i=1}^c (n_i - 2) \rfloor \ge \max_i n_i + T(c, 2c - 1) - 1$.

*Upper bound:* We have $M + 1 \ge \max_i n_i + T(c, 2c - 1)$, so Theorem 4(1) directly yields $R(\mathcal{B}^{2c - 1} K_{n_1}, \dots, \mathcal{B}^{2c - 1} K_{n_c}) \le M + 1$. (Intuitively, Lemma 2.2 forces $m(v) \le 1$, so the light-support sets $V_1, \dots, V_c$ are pairwise disjoint.)

*Lower bound:* On a vertex set $V$ of size $|V| = M$, define $a_i := M - n_i + 2$ for each $i \in [c]$. Since $M \ge \max_i n_i + T(c, 2c - 1) - 1 \ge \max_i n_i - 2$ (as $T(c, 2c - 1) \ge 21$), every $a_i \ge 0$. Moreover, by definition of the floor $M$, $(c - 1) M \le \sum_{i = 1}^c (n_i - 2)$, so
$$\sum_{i = 1}^c a_i = c M - \sum_{i = 1}^c (n_i - 2) \le c M - (c - 1) M = M.$$
Hence we may choose pairwise disjoint subsets $A_1, \dots, A_c \subseteq V$ with $|A_i| = a_i$ for every $i \in [c]$.

Color each $(2c - 1)$-edge $F \in \binom{V}{2c - 1}$ as follows: because $A_1, \dots, A_c$ are pairwise disjoint, $\sum_{i = 1}^c |F \cap A_i| \le |F| = 2c - 1 < 2c$, so there exists at least one index $i \in [c]$ with $|F \cap A_i| \le 1$. Assign $F$ any such color $i$.

We claim that for every $i \in [c]$, this coloring contains no monochromatic color-$i$ $\mathcal{B}^{2c - 1} K_{n_i}$. Indeed, let $U \subseteq V$ be any set of $|U| = n_i$ vertices. Then
$$|U \cap A_i| = |U| + |A_i| - |U \cup A_i| \ge n_i + (M - n_i + 2) - M = 2.$$
Pick two distinct vertices $x, y \in U \cap A_i$. Every hyperedge $F$ of color $i$ satisfies $|F \cap A_i| \le 1$, so no hyperedge of color $i$ contains the pair $\{x, y\}$. Thus $U$ cannot support a color-$i$ $\mathcal{B}^{2c - 1} K_{n_i}$. Hence $R(\mathcal{B}^{2c - 1} K_{n_1}, \dots, \mathcal{B}^{2c - 1} K_{n_c}) \ge M + 1$.

On the diagonal $n_1 = \dots = n_c = n$, $M = \lfloor \frac{c(n - 2)}{c - 1} \rfloor = n - 2 + \lfloor \frac{n - 2}{c - 1} \rfloor$, so the hypothesis $M \ge n + T(c, 2c - 1) - 1$ is equivalent to $\lfloor \frac{n - 2}{c - 1} \rfloor \ge T(c, 2c - 1) + 1$, i.e., $n \ge (c - 1)(T(c, 2c - 1) + 1) + 2$. At $c = 3, r = 5$, $B_5 = 9$, $T(3, 5) = 3 + 2 \cdot 9 = 21$, giving $n \ge 2 \cdot 22 + 2 = 46$. $\square$

---

## 4. Exact Asymptotics at $r = 2c - 2$ (Proof of Theorem 2)

We begin by recording a standard consequence of Erdős's probabilistic Ramsey bound **[Erd47]** in explicit non-asymptotic form.

**Lemma 4.1 (Explicit 2-Color Ramsey Bound).** *For every integer $M \ge 1$, there exists a $2$-coloring of $E(K_M)$ with no monochromatic clique of size $t(M) := 2\lceil \log_2(M + 1) \rceil + 1$ (so every monochromatic clique has size at most $2\lceil \log_2(M + 1) \rceil$).*

*Proof.* Set $t := t(M) \ge 3$. Since $(t - 1)/2 = \lceil \log_2(M + 1) \rceil$, we have $M < M + 1 \le 2^{(t - 1)/2}$. If $M < t$, any $2$-coloring trivially has no monochromatic $K_t$. If $M \ge t$, a uniformly random $2$-coloring of $E(K_M)$ has expected number of monochromatic copies of $K_t$ equal to
$$\binom{M}{t} 2^{1 - \binom{t}{2}} < \frac{M^t}{t!} 2^{1 - t(t - 1)/2} < \frac{\bigl(2^{(t - 1)/2}\bigr)^t}{t!} 2^{1 - t(t - 1)/2} = \frac{2}{t!} \le \frac{2}{6} < 1,$$
so some $2$-coloring avoids monochromatic $K_t$. $\square$

### 4.1. Proof of the Upper Bound (Theorem 2(1)–(2))

For $c = 3, r = 4$, **[GerMOV20, Theorem 3(ii)]** directly gives $R_3(\mathcal{B}^4 K_n) \le 3n$, proving the upper bound in Theorem 2(1).

Now let $c \ge 4$, $r = 2c - 2$, $B_r = \binom{r}{2} - 1$, $M_0 := 4 B_r + c$, and $n \ge \lceil \frac{2c - 5}{2} T(c, r) \rceil$. Set
$$N := \left\lfloor \frac{(2c - 3)(n - 2) + 3(c - 3)(c + 2) M_0}{2c - 5} \right\rfloor + 1.$$
First verify the two threshold inequalities needed on $N$:
1. We have
   $$N - n > \frac{(2c - 3)(n - 2) + 3(c - 3)(c + 2) M_0}{2c - 5} - n = \frac{2n + 3(c - 3)(c + 2) M_0 - (4c - 6)}{2c - 5}.$$
   Since $c \ge 4$, $M_0 = 4 B_{2c - 2} + c \ge 4 \cdot 14 + 4 = 60$, so $3(c - 3)(c + 2) M_0 \ge 18 \cdot 60 > 4c - 6$ (indeed $3(c - 3)(c + 2) \cdot 60 - (4c - 6) = 180 c^2 - 184 c - 1074 > 0$ for all $c \ge 4$). Hence
   $$N - n > \frac{2n}{2c - 5} \ge T(c, r),$$
   so $N \ge n + T(c, r)$.
2. Also, since $c \ge 4$, $T(c, r) = (2c - 4) + (c - 1) B_r \ge 3 B_r + 4$, so $n \ge \frac{2c - 5}{2} T(c, r) \ge \frac{3}{2}(3 B_r + 4) > B_r + 2$. Therefore
   $$N \ge n + T(c, r) > (B_r + 2) + (r - 2) + (c - 1) B_r = r + c B_r > (r - 1) + c B_r.$$

Now suppose for contradiction that $K_N^{(r)}$ admits a $c$-coloring with no monochromatic $\mathcal{B}^r K_n$. By Lemma 2.1, $|V_i| \ge N - n + 2$ for every $i \in [c]$; by Lemma 2.2 (valid since $r = 2c - 2 \ge c + 2$ for $c \ge 4$ and $N \ge n + T(c, r)$), we have $m(v) \le 2c - r = 2$ for every $v \in V$.

Define an auxiliary simple graph $H$ on vertex set $[c]$ by placing an edge $ij \in E(H)$ if and only if
$$|V_i \cap V_j| > 3 M_0.$$

**Claim 4.2.** *The auxiliary graph $H$ has matching number $\nu(H) \le 1$ (no two vertex-disjoint edges).*

*Proof of Claim 4.2.* Suppose for contradiction that $H$ contains two vertex-disjoint edges, without loss of generality $12, 34 \in E(H)$. Thus $|V_1 \cap V_2| \ge 3 M_0 + 1$ and $|V_3 \cap V_4| \ge 3 M_0 + 1$.

For each $v \in V_1 \cap V_2$, choose $e_1(v) = \{v, w_1\} \in E_1$ and $e_2(v) = \{v, w_2\} \in E_2$, and set $T(v) := e_1(v) \cup e_2(v)$ (so $|T(v)| \in \{2, 3\}$). Similarly, for each $u \in V_3 \cap V_4$, choose $e_3(u) \in E_3$ and $e_4(u) \in E_4$ incident to $u$, and set $T'(u) := e_3(u) \cup e_4(u)$ (so $|T'(u)| \in \{2, 3\}$). For each remaining color $j \in \{5, \dots, c\}$, fix one edge $e_j \in E_j$, and set $W := \bigcup_{j = 5}^c e_j$ (so $|W| \le 2(c - 4)$).

For any $v \in V_1 \cap V_2$ and $u \in V_3 \cap V_4$, set $S(v, u) := T(v) \cup T'(u) \cup W$. Note that
$$|S(v, u)| \le |T(v)| + |T'(u)| + |W| \le 3 + 3 + 2(c - 4) = 2c - 2 = r.$$
If $|S(v, u)| \le r - 1$, then $S(v, u)$ is contained in at least $N - (r - 1)$ hyperedges of $K_N^{(r)}$; however, every such hyperedge contains $e_1(v), e_2(v), e_3(u), e_4(u), e_5, \dots, e_c$ and therefore can belong to at most $c B_r$ hyperedges across all $c$ colors, contradicting $N > (r - 1) + c B_r$.

Consequently, $|S(v, u)| = r$ for EVERY $(v, u) \in (V_1 \cap V_2) \times (V_3 \cap V_4)$, which forces:
- $|T(v)| = 3$, $|T'(u)| = 3$, and $|W| = 2(c - 4)$; and
- $T(v)$, $T'(u)$, and $W$ are pairwise disjoint for all $v \in V_1 \cap V_2$ and $u \in V_3 \cap V_4$.

Let $\mathcal{T}_{12} := \{T(v) : v \in V_1 \cap V_2\}$ and $\mathcal{T}_{34} := \{T'(u) : u \in V_3 \cap V_4\}$, and put $K := |\mathcal{T}_{12}|$, $L := |\mathcal{T}_{34}|$. Because each $3$-set $T \in \mathcal{T}_{12}$ contains at most $3$ vertices of $V_1 \cap V_2$, we have $K \ge \lceil |V_1 \cap V_2| / 3 \rceil \ge M_0 + 1$, and symmetrically $L \ge M_0 + 1$. For each $T \in \mathcal{T}_{12}$ fix a representative $v_T$ with $T(v_T) = T$ and associated light edges $e_1(T) \in E_1, e_2(T) \in E_2$ inside $T$; similarly associate $e_3(T') \in E_3, e_4(T') \in E_4$ inside each $T' \in \mathcal{T}_{34}$.

Because $A := \bigcup_{T \in \mathcal{T}_{12}} T$, $B := \bigcup_{T' \in \mathcal{T}_{34}} T'$, and $W$ are pairwise disjoint, every pair $(T, T') \in \mathcal{T}_{12} \times \mathcal{T}_{34}$ defines a distinct $r$-edge $F(T, T') := T \cup T' \cup W$ (since $T = F \cap A$ and $T' = F \cap B$). Each of these $K L$ distinct hyperedges receives some color in $[c]$:
- Color $1$ (resp. $2$): each $e_1(T)$ (resp. $e_2(T)$) lies in at most $B_r$ hyperedges of that color, giving at most $K B_r$ hyperedges each.
- Color $3$ (resp. $4$): symmetrically at most $L B_r$ hyperedges each.
- Colors $5, \dots, c$: each fixed $e_j$ lies in at most $B_r$ hyperedges of color $j$, giving at most $(c - 4) B_r$ hyperedges in total.

Summing over all $c$ colors gives
$$K L \le (2K + 2L + c - 4) B_r \iff (K - 2 B_r)(L - 2 B_r) \le 4 B_r^2 + (c - 4) B_r.$$
However, $K, L \ge M_0 + 1 > 4 B_r + c$, so $K - 2 B_r > 2 B_r + c$ and $L - 2 B_r > 2 B_r + c$, whence
$$(K - 2 B_r)(L - 2 B_r) > (2 B_r + c)^2 = 4 B_r^2 + 4 c B_r + c^2 > 4 B_r^2 + (c - 4) B_r,$$
a contradiction. This proves Claim 4.2. $\square$

Every simple graph $H$ on $[c]$ with $\nu(H) \le 1$ is either a triangle $K_3$ plus isolated vertices, or a star $K_{1, d}$ ($0 \le d \le c - 1$) plus isolated vertices. (Indeed, if $H$ has an edge $12$ and is not a star centered at $1$ or $2$, then there exist an edge $e$ missing $1$ and an edge $f$ missing $2$; since $\nu(H) = 1$, $e$ meets $2$, $f$ meets $1$, and $e \cap f \ne \emptyset$, forming a triangle $\{1, 2, x\}$; any additional edge would yield a matching of size $2$ with the opposite edge of the triangle.)

We treat the two structural cases separately, applying the first-order Bonferroni inequality $|\bigcup_{a=1}^m A_a| \ge \sum_{a=1}^m |A_a| - \sum_{1 \le a < b \le m} |A_a \cap A_b|$:

- **Case A ($H$ is a triangle, without loss of generality on $\{1, 2, 3\}$).** Let $U := V_1 \cup V_2 \cup V_3$. Because $m(v) \le 2$ for every $v \in V$, each vertex of $U$ belongs to at most $2$ of $V_1, V_2, V_3$; hence
  $$|U| \ge \frac{|V_1| + |V_2| + |V_3|}{2} \ge \frac{3}{2}(N - n + 2).$$
  For every $j \in \{4, \dots, c\}$, none of $1j, 2j, 3j$ is in $E(H)$, so $|U \cap V_j| \le |V_1 \cap V_j| + |V_2 \cap V_j| + |V_3 \cap V_j| \le 9 M_0$. For all $4 \le i < j \le c$, $|V_i \cap V_j| \le 3 M_0$. Applying Bonferroni to $U, V_4, \dots, V_c$ gives
  $$N \ge \left|U \cup \bigcup_{j = 4}^c V_j\right| \ge \left(c - \frac{3}{2}\right)(N - n + 2) - \left(9(c - 3) + 3\binom{c - 3}{2}\right) M_0.$$
  Multiplying by $2$ and noting $2\bigl(9(c - 3) + 3\binom{c - 3}{2}\bigr) = 3(c - 3)(c + 2)$ yields
  $$(2c - 5) N \le (2c - 3)(n - 2) + 3(c - 3)(c + 2) M_0,$$
  contradicting our choice of $N$.

- **Case B ($H$ is a star, without loss of generality centered at $1$).** Then $|V_i \cap V_j| \le 3 M_0$ for all $2 \le i < j \le c$. Applying Bonferroni to $V_2, \dots, V_c$ gives
  $$N \ge \left|\bigcup_{i = 2}^c V_i\right| \ge (c - 1)(N - n + 2) - 3\binom{c - 1}{2} M_0,$$
  so
  $$N \le \frac{c - 1}{c - 2}(n - 2) + \frac{3(c - 1)}{2} M_0.$$
  For every $c \ge 4$, we have $\frac{c - 1}{c - 2} < \frac{2c - 3}{2c - 5}$ (since $(c - 1)(2c - 5) = 2c^2 - 7c + 5 < 2c^2 - 7c + 6 = (c - 2)(2c - 3)$) and $\frac{3(c - 1)}{2} < \frac{3(c - 3)(c + 2)}{2c - 5}$ (since their difference is $\frac{3(5c - 17)}{2(2c - 5)} > 0$). Thus Case B yields an even smaller upper bound on $N$ than Case A, again contradicting our choice of $N$.

This completes the proof of Theorem 2(2). $\square$

### 4.2. Proof of the Lower Bound (Theorem 2(3))

Let $c \ge 3$, $r = 2c - 2$, and $n \ge 4$. Set
$$M := \left\lfloor \frac{n - 1 - 4\lceil \log_2(n + 1) \rceil}{2c - 5} \right\rfloor.$$
If $M \le 0$ the lower bound $1$ is trivial; assume $M \ge 1$ (note $M \le n$). Partition a vertex set $V$ of size $N := (2c - 3) M$ into $c$ pairwise disjoint parts:
- three parts $X_{12}, X_{13}, X_{23}$, each of size $M$; and
- $c - 3$ parts $X_4, \dots, X_c$, each of size $2M$ (empty list when $c = 3$).

Construct $c$ "forbidden" graphs $G_1, \dots, G_c$ on $V$ as follows:
- For each $j \in \{4, \dots, c\}$, let $G_j$ be the complete graph $K_{2M}$ on $X_j$ (and isolated elsewhere).
- For each pair $\{a, b\} \in \{\{1, 2\}, \{1, 3\}, \{2, 3\}\}$, partition $E(K_M)$ on $X_{ab}$ into two edge-disjoint graphs $G_a[X_{ab}]$ and $G_b[X_{ab}]$ via Lemma 4.1 so that neither contains a clique of size $2\lceil \log_2(M + 1) \rceil + 1$ (equivalently, $\alpha(G_a[X_{ab}]) \le 2\lceil \log_2(M + 1) \rceil$ and $\alpha(G_b[X_{ab}]) \le 2\lceil \log_2(M + 1) \rceil$).

We claim that every $(2c - 2)$-edge $F \in \binom{V}{2c - 2}$ avoids all edges of at least one graph $G_i$ ($i \in [c]$). Suppose not. Then for every $j \in \{4, \dots, c\}$, $F$ contains an edge of $G_j$, so $|F \cap X_j| \ge 2$. Therefore $F' := F \cap (X_{12} \cup X_{13} \cup X_{23})$ satisfies
$$|F'| \le (2c - 2) - 2(c - 3) = 4.$$
Let $a_{12} := |F' \cap X_{12}|$, $a_{13} := |F' \cap X_{13}|$, $a_{23} := |F' \cap X_{23}|$, so $a_{12} + a_{13} + a_{23} \le 4$. Because $F'$ has at most $4$ vertices, at most two of $a_{12}, a_{13}, a_{23}$ can be at least $2$:
- If at most one of $a_{12}, a_{13}, a_{23}$ is $\ge 2$, say $a_{13}, a_{23} \le 1$, then $F'$ contains no intra-part pair in $X_{13}$ or $X_{23}$ and hence contains no edge of $G_3$.
- If two of them are $\ge 2$, say $a_{12} = a_{13} = 2$ and $a_{23} = 0$, then $F'$ spans only two intra-part pairs in total (one in $X_{12}$ and one in $X_{13}$). Since each intra-part pair belongs to exactly one of $G_1, G_2, G_3$, two pairs can hit at most two of $\{G_1, G_2, G_3\}$, leaving at least one $G_i$ ($i \in \{1, 2, 3\}$) untouched.

Thus every $F \in \binom{V}{2c - 2}$ can be assigned a color $i \in [c]$ such that $F$ contains no edge of $G_i$. In this coloring, every monochromatic color-$i$ $\mathcal{B}^{2c - 2} K_s$ must be an independent set in $G_i$:
- For $j \in \{4, \dots, c\}$: $\alpha(G_j) = (N - 2M) + 1 = (2c - 5) M + 1 \le n - 1$.
- For $i \in \{1, 2, 3\}$: $G_i$ has edges only inside the two parts $X_{ib}$ ($b \in \{1, 2, 3\} \setminus \{i\}$), so
  $$\alpha(G_i) \le (N - 2M) + 2 \cdot 2\lceil \log_2(M + 1) \rceil \le (2c - 5) M + 4\lceil \log_2(n + 1) \rceil \le n - 1.$$
Hence no color contains a monochromatic $\mathcal{B}^{2c - 2} K_n$, proving $R_c(\mathcal{B}^{2c - 2} K_n) \ge (2c - 3) M + 1$. $\square$

---

## 5. Iterated-$K_2$ Gallai Colorings, Master Framework, and Proofs of Theorems 3 and 4

**Lemma 5.1 (Iterated-$K_2$ Gallai $b$-Coloring).** *Let $b \ge 1$ and $m \ge 1$ be integers. There exists a $b$-edge-coloring $\phi : \binom{[m]}{2} \to [b]$ such that:*
1. *(Zero rainbow triangles / spanning-color bound.) Every non-empty subset $S \subseteq [m]$ spans at most $|S| - 1$ distinct colors under $\phi$.*
2. *(Color-avoiding clique bound.) For every color $j \in [b]$, every subset $I \subseteq [m]$ avoiding color $j$ satisfies*
   $$|I| \le 2^{b - 1} m^{\frac{b - 1}{b}}$$
   *(and when $m = 2^{bk}$, sharply $|I| \le 2^{(b - 1)k} = m^{(b - 1)/b}$).*

*Proof.* If $m = 1$, there are no pairs, so both claims hold vacuously ($|S| = 1$ spans $0 = |S| - 1$ colors and $|I| \le 1 \le 2^{b - 1}$). For $b = 1$ and $m \ge 2$, color every pair with color $1$: every non-empty subset $S$ spans $0 = |S| - 1$ colors if $|S| = 1$ and $1 \le |S| - 1$ colors if $|S| \ge 2$, and every color-$1$-avoiding set has size at most $1 = 2^0 m^0$.

Now let $b \ge 2$ and $m \ge 2$, and choose the smallest integer $k \ge 1$ with $2^{bk} \ge m$ (so $2^{b(k - 1)} < m$, whence $2^{bk} < 2^b m$). Identify $\{0, 1, \dots, 2^{bk} - 1\}$ with $\{0, 1\}^{bk}$, and define $\phi$ on $\binom{\{0, \dots, 2^{bk} - 1\}}{2}$ by
$$\phi(u, v) := \bigl(\operatorname{msb}(u \oplus v) \bmod b\bigr) + 1 \in [b],$$
where $\operatorname{msb}(w) := \lfloor \log_2 w \rfloor \in \{0, \dots, bk - 1\}$ is the index of the highest nonzero bit of the bitwise XOR $u \oplus v$. Restrict $\phi$ to $\{0, \dots, m - 1\}$.

1. *Proof of (1) by induction on $|S|$:* If $|S| = 1$, $S$ spans $0 = |S| - 1$ colors. If $|S| \ge 2$, let $d := \max_{u \ne v \in S} \operatorname{msb}(u \oplus v)$, and partition $S = S_0 \sqcup S_1$ according to bit $d$ of each vertex (both $S_0, S_1$ are non-empty by choice of $d$). Every pair $\{u, v\}$ with $u \in S_0, v \in S_1$ satisfies $\operatorname{msb}(u \oplus v) = d$ and receives the single color $(d \bmod b) + 1$. By induction, $S_0$ spans at most $|S_0| - 1$ colors and $S_1$ spans at most $|S_1| - 1$ colors, so $S$ spans at most $(|S_0| - 1) + (|S_1| - 1) + 1 = |S| - 1$ colors.
2. *Proof of (2):* Fix $j \in [b]$ and let $P_j := \{d \in \{0, \dots, bk - 1\} : (d \bmod b) + 1 = j\}$, so $|P_j| = k$. Let $\pi_j : \{0, 1\}^{bk} \to \{0, 1\}^{(b - 1)k}$ delete the $k$ coordinates in $P_j$. If two distinct vertices $u, v \in I$ satisfied $\pi_j(u) = \pi_j(v)$, then every coordinate where $u$ and $v$ differ would lie in $P_j$; in particular $\operatorname{msb}(u \oplus v) \in P_j$, forcing $\phi(u, v) = j$, contradicting that $I$ avoids color $j$. Hence $\pi_j|_I$ is injective, so
   $$|I| \le 2^{(b - 1)k} = \bigl(2^{bk}\bigr)^{\frac{b - 1}{b}} < \bigl(2^b m\bigr)^{\frac{b - 1}{b}} = 2^{b - 1} m^{\frac{b - 1}{b}}$$
   (with exact equality $|I| \le 2^{(b - 1)k} = m^{(b - 1)/b}$ when $m = 2^{bk}$). $\square$

### 5.1. Proof of Theorem 3 ($r = c + 1$)

The upper bound $R(\mathcal{B}^{c + 1} K_{n_1}, \dots, \mathcal{B}^{c + 1} K_{n_c}) \le \sum_{i = 1}^c n_i$ is **[GerMOV20, Theorem 3(ii)]**.

For the lower bound, let $c \ge 3$ and set $E_c := (c - 1) 2^{c - 2} \lceil n_{\max}^{(c - 2)/(c - 1)} \rceil$. By hypothesis, $M_i := n_i - 1 - E_c \ge 0$ for every $i \in [c]$. (A lower bound on $\min_i n_i$ is necessary in the off-diagonal regime: for example, when $c = 3, r = 4$ and $n_3 = 2$, any $3$-coloring with no color-$3$ edge is simply a $2$-coloring of $K_N^{(4)}$, so $R(\mathcal{B}^4 K_n, \mathcal{B}^4 K_n, \mathcal{B}^4 K_2) = R_2(\mathcal{B}^4 K_n) = n + 1$ for large $n$ by **[GerMOV20, Theorem 2]** and **[SaTWZ19, Theorem 3]**, rather than $2n$.)

Partition a vertex set $V$ of size $N := \sum_{i = 1}^c M_i$ into $c$ pairwise disjoint parts $X_1, \dots, X_c$ with $|X_i| = M_i$. On each non-empty $X_j$, place the iterated-$K_2$ Gallai $(c - 1)$-coloring $\phi_j$ from Lemma 5.1 using palette $[c] \setminus \{j\}$.

Given any $(c + 1)$-edge $F \in \binom{V}{c + 1}$, let $p \ge 1$ be the number of parts $X_j$ meeting $F$:
- If $p = 1$, say $F \subseteq X_j$, then no pair in $F$ has color $j$; assign $F$ color $j$.
- If $p \ge 2$, then by Lemma 5.1(1) the total number of distinct colors appearing on intra-part pairs of $F$ is at most
  $$\sum_{j : F \cap X_j \ne \emptyset} \bigl(|F \cap X_j| - 1\bigr) = (c + 1) - p \le c - 1 < c,$$
  so at least one color $i \in [c]$ does not appear on any intra-part pair of $F$; assign $F$ such a color $i$.

In this coloring, no hyperedge of color $i$ contains a color-$i$ pair of any $\phi_j$ ($j \ne i$). Thus any vertex set $U$ supporting a monochromatic color-$i$ $\mathcal{B}^{c + 1} K_{|U|}$ must avoid color $i$ inside every $X_j$ ($j \ne i$). By Lemma 5.1(2) (since $M_j \le n_{\max}$),
$$|U| = |U \cap X_i| + \sum_{j \ne i} |U \cap X_j| \le M_i + \sum_{j \ne i} 2^{c - 2} M_j^{\frac{c - 2}{c - 1}} \le M_i + E_c = n_i - 1.$$
Hence $R(\mathcal{B}^{c + 1} K_{n_1}, \dots, \mathcal{B}^{c + 1} K_{n_c}) \ge N + 1 = \sum_{i = 1}^c n_i - c E_c - c + 1$.

For $c = 3, r = 4$, each palette $[3] \setminus \{j\}$ has size $2$, so any $2$-coloring on $X_j$ automatically satisfies Lemma 5.1(1) (every set of size $1$ spans $0$ colors, size $2$ spans $1$ color, and size $\ge 3$ spans at most $2 \le |S| - 1$ colors). Replacing Lemma 5.1 with Lemma 4.1 on each $X_j$ replaces $E_3$ by $E_3^{\log} := 4\lceil \log_2(n_{\max} + 1) \rceil$, giving $R(\mathcal{B}^4 K_{n_1}, \mathcal{B}^4 K_{n_2}, \mathcal{B}^4 K_{n_3}) \ge n_1 + n_2 + n_3 - 12\lceil \log_2(n_{\max} + 1) \rceil - 2$ whenever $\min_i n_i \ge 4\lceil \log_2(n_{\max} + 1) \rceil + 1$. $\square$

### 5.2. Proof of Theorem 4(2)–(3) (Master $s$-Wise Intersecting Framework and $PG(s, q)$ Growth)

*Proof of Theorem 4(2).* Let $c \ge 3$, $s = r - c \in \{1, \dots, c - 1\}$, and let $\mathcal{A} = \{A_1, \dots, A_t\}$ be an $s$-wise intersecting family of proper non-empty subsets of $[c]$ with positive integer weights $w_1, \dots, w_t$, $W = \sum_{j = 1}^t w_j$, and $\mu = \max_{i \in [c]} \frac{1}{W} \sum_{j : i \in A_j} w_j < 1$. For each $j \in [t]$, set $S_j := [c] \setminus A_j$, $b_j := |S_j| \ge 1$, and $b_{\max} := \max_j b_j \le c - 1$.

Given any integer $M \ge 1$, partition $V$ of size $N := W M$ into $t$ pairwise disjoint parts $X_1, \dots, X_t$ with $|X_j| = w_j M$. On each $X_j$, place the iterated-$K_2$ Gallai $b_j$-coloring $\phi_j$ from Lemma 5.1 using palette $S_j$.

For every $r$-edge $F \in \binom{V}{r}$ ($r = c + s$), let $P(F) := \{j \in [t] : F \cap X_j \ne \emptyset\}$ and $p := |P(F)| \ge 1$:
- If $p \ge s + 1$, then by Lemma 5.1(1) the total number of colors appearing on intra-part pairs of $F$ is at most $\sum_{j \in P(F)} (|F \cap X_j| - 1) = (c + s) - p \le c - 1 < c$, so at least one color $i \in [c]$ is absent from all intra-part pairs of $F$. Assign $F$ such a color $i$.
- If $p \le s$, then because $\mathcal{A}$ is $s$-wise intersecting, there exists a color $i \in \bigcap_{j \in P(F)} A_j$. For every $j \in P(F)$, $i \notin S_j$, so no intra-part pair of $F$ has color $i$. Assign $F$ color $i$.

Now fix any color $i \in [c]$. Any set $U \subseteq V$ supporting a monochromatic color-$i$ $\mathcal{B}^r K_{|U|}$ must avoid color $i$ in $\phi_j$ for every $j$ with $i \in S_j$ (i.e., $i \notin A_j$). By Lemma 5.1(2) and monotonicity of $b \mapsto (b - 1)/b$,
$$|U| \le \sum_{j : i \in A_j} w_j M + \sum_{j : i \notin A_j} 2^{b_j - 1} (w_j M)^{\frac{b_j - 1}{b_j}} \le \mu N + t \cdot 2^{b_{\max} - 1} N^{\frac{b_{\max} - 1}{b_{\max}}}.$$
Set $\theta := \frac{b_{\max} - 1}{b_{\max}} \in [0, 1)$, $C_0 := t \cdot 2^{b_{\max} - 1}$, and for large $n$ choose
$$M := \left\lfloor \frac{1}{W}\left(\frac{n - 1}{\mu} - \frac{C_0}{\mu}\left(\frac{n}{\mu}\right)^{\theta}\right) \right\rfloor.$$
Then $N = W M \le \frac{n - 1}{\mu} - \frac{C_0}{\mu}(n / \mu)^\theta < n / \mu$, so $\mu N + C_0 N^\theta \le n - 1$. Thus no monochromatic $\mathcal{B}^r K_n$ exists, proving $R_c(\mathcal{B}^{c + s} K_n) \ge N + 1 = \frac{1}{\mu} n - O_{c, \mathcal{A}, w}(n^{\theta})$. $\square$

*Proof of Theorem 4(3).* We instantiate Theorem 4(2) with four explicit $s$-wise intersecting families (all with unit weights $w_j = 1$):

1. *Disjoint-$(s + 1)$ complement family ($2 \le s \le c - 2$):* Partition $[c] = D_1 \sqcup \dots \sqcup D_{s + 1}$ into $s + 1$ non-empty blocks and take $\mathcal{A} := \{[c] \setminus D_1, \dots, [c] \setminus D_{s + 1}\}$. Any $p \le s$ sets in $\mathcal{A}$ omit at most $s$ of the $s + 1$ blocks, so their intersection contains at least one non-empty block $D_j$. Each $i \in [c]$ lies in $s$ of the $s + 1$ sets, so $\mu = \frac{s}{s + 1}$ and $\frac{1}{\mu} = \frac{s + 1}{s} > \frac{c}{c - 1}$.
2. *Complete uniform family ($2 \le s \le c - 2$):* Set $m := \lfloor (c - 1)/s \rfloor \ge 1$ and $\mathcal{A} := \binom{[c]}{c - m}$. Any $p \le s$ sets in $\mathcal{A}$ omit at most $p m \le s m \le c - 1$ elements of $[c]$, so their intersection is non-empty. By symmetry, $\mu = \frac{c - m}{c}$, giving $\frac{1}{\mu} = \frac{c}{c - \lfloor (c - 1)/s \rfloor}$.
3. *Hemi-icosahedron at $c = 6, r = 8$ ($s = 2$):* Take the $10$ triples
   $$\mathcal{A} = \{123, 124, 135, 146, 156, 236, 245, 256, 345, 346\} \subset \binom{[6]}{3}.$$
   No two triples in $\mathcal{A}$ are complementary, so every two intersect ($\mathcal{A}$ is $2$-wise intersecting), and every element of $[6]$ lies in exactly $5$ of the $10$ triples, giving $\mu = 1/2$ and $\frac{1}{\mu} = 2$.
4. *Projective-space hyperplanes $PG(s, q)$ ($s \ge 2$, $c \ge c_0 := \frac{q^{s + 1} - 1}{q - 1}$):* Identify $[c_0]$ with the point set of $PG(s, q)$, and let $\mathcal{A}$ be the family of all $c_0$ hyperplanes $H \subset [c_0] \subseteq [c]$. Any $p \le s$ hyperplanes in $PG(s, q)$ are defined by $p \le s$ homogeneous linear equations in $s + 1$ variables over $\mathbb{F}_q$, whose solution space has dimension at least $(s + 1) - p \ge 1$ and therefore contains a point of $PG(s, q)$; thus $\mathcal{A}$ is $s$-wise intersecting. Each point $i \in [c_0]$ lies in $\frac{q^s - 1}{q - 1}$ of the $c_0$ hyperplanes, while each extra color $i \in [c] \setminus [c_0]$ lies in $0$ hyperplanes. Hence
   $$\mu = \frac{q^s - 1}{q^{s + 1} - 1}, \qquad \frac{1}{\mu} = \frac{q^{s + 1} - 1}{q^s - 1} > q.$$
   Finally, for any $c \ge 2^{s + 1} - 1$, let $q = 2^k \ge 2$ be the largest power of $2$ satisfying $\frac{q^{s + 1} - 1}{q - 1} \le c$. By maximality of $q$ and $2q - 1 > q$,
   $$c < \frac{(2q)^{s + 1} - 1}{2q - 1} < \frac{2^{s + 1} q^{s + 1}}{q} = 2^{s + 1} q^s,$$
   whence $\frac{1}{\mu} > q > 2^{-1 - 1/s} c^{1/s}$. $\square$

---

## 6. Exact Verification Summary

The standalone zero-float verification suite `src/verify_berge_clique_linear_ramsey.py` (executed via `./verify.sh`) verifies finite-model instantiations and the key algebraic, combinatorial, and threshold inequalities underlying Theorems 1–4 in exact integer and rational arithmetic (`fractions.Fraction`):

1. **Theorem 1 ($r = 2c - 1$):** Certifies the exact partition lower-bound coloring exhaustively across small parameter tuples $(c, n_1, \dots, n_c)$ (confirming every $(2c - 1)$-edge is validly colored and no color $i$ contains a clique of size $n_i$ in its shadow graph), verifies the explicit diagonal threshold $n_0(c) = (c - 1)(T(c, 2c - 1) + 1) + 2$ for all $3 \le c \le 30$ (checking $n_0(3) = 46$), and confirms the improvement over **[GerMOV20, Theorem 3(i)]** and **[Ger20, Theorem 1]**.
2. **Theorem 2 ($r = 2c - 2$):** Exhaustively verifies the partition-of-$\le 4$ missing-color lemma for all $(a_{12}, a_{13}, a_{23})$ with $a_{12} + a_{13} + a_{23} \le 4$ and all color assignments to intra-part pairs, plus explicit finite hypergraph coloring checks of the Section 4.2 construction at $c = 4, r = 6$ ($N = 10$, $\binom{10}{6} = 210$ edges); verifies the Claim 4.2 quadratic inequality $(K - 2B_r)(L - 2B_r) > 4B_r^2 + (c - 4)B_r$ and Case B $<$ Case A domination for all $4 \le c \le 50$; certifies both threshold inequalities $N \ge n + T(c, 2c - 2)$ and $N > (r - 1) + c B_r$ at $n_0(c) = \lceil \frac{2c - 5}{2} T(c, 2c - 2) \rceil$ for all $4 \le c \le 50$; and verifies Erdős's exact integer bound $\binom{M}{t} \cdot 2 < 2^{\binom{t}{2}}$ (Lemma 4.1) for all $1 \le M \le 500$.
3. **Lemma 5.1 & Theorem 3 ($r = c + 1$):** Exhaustively checks the iterated-$K_2$ Gallai $b$-coloring on $m = 2^{bk}$ vertices for $(b, k) \in \{(2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (4, 1)\}$ (confirming zero rainbow triangles, exact $|S| - 1$ spanning-color bound on subsets, and exact maximum color-avoiding clique size $2^{(b - 1)k}$), plus exhaustive $(c + 1)$-edge missing-color, single-part palette-avoidance, and shadow-clique-bound verification on explicit $c$-part models for $c \in \{3, 4, 5\}$.
4. **Theorem 4 ($c + 2 \le r \le 2c - 3$):** Verifies the hemi-icosahedron $2$-wise intersecting family on $[6]$ ($10$ triples, $\mu = 1/2$), constructs the explicit projective spaces $PG(2, 2)$ ($c = 7$, $\frac{1}{\mu} = \frac{7}{3}$), $PG(2, 3)$ ($c = 13$, $\frac{1}{\mu} = \frac{13}{4}$), $PG(2, 4)$ ($c = 21$, $\frac{1}{\mu} = \frac{21}{5}$), and $PG(3, 2)$ ($c = 15$, $\frac{1}{\mu} = \frac{15}{7}$), exhaustively certifying $s$-wise intersection over all $\binom{c_0}{s}$ hyperplane tuples and exact regularity of point incidences; exhaustively verifies the Theorem 4(2) hyperedge coloring and shadow-clique bounds on finite models built from the disjoint-$(s+1)$ family ($c = 5, r = 7$), the hemi-icosahedron ($c = 6, r = 8$), and $PG(2, 2)$ ($c = 7, r = 9$); and compares our sharpened bounds against **[GerMOV20, Theorem 3]** across all $5 \le c \le 25$ and $c + 2 \le r \le 2c - 3$.

---

## References

- **[AxGy19]** M. Axenovich and A. Gyárfás, *A note on Ramsey numbers for Berge-$G$ hypergraphs*, Discrete Mathematics **342**(5) (2019), 1245–1252. DOI: `10.1016/j.disc.2019.01.011` (`arXiv:1807.10062`).
- **[DS1.18]** S. P. Radziszowski, *Small Ramsey Numbers*, The Electronic Journal of Combinatorics, Dynamic Survey DS1, revision #18 (April 24, 2026), §7.3(e).
- **[Erd47]** P. Erdős, *Some remarks on the theory of graphs*, Bulletin of the American Mathematical Society **53**(4) (1947), 292–294. DOI: `10.1090/S0002-9904-1947-08785-1`.
- **[ErdON73]** P. Erdős and P. E. O'Neil, *On a generalization of Ramsey numbers*, Discrete Mathematics **4**(1) (1973), 29–35. DOI: `10.1016/0012-365X(73)90112-X`.
- **[Ger20]** D. Gerbner, *On Berge-Ramsey Problems*, The Electronic Journal of Combinatorics **27**(2) (2020), #P2.39. DOI: `10.37236/8775` (`arXiv:1906.02465`).
- **[GerMOV20]** D. Gerbner, A. Methuku, G. Omidi, and M. Vizer, *Ramsey Problems for Berge Hypergraphs*, SIAM Journal on Discrete Mathematics **34**(1) (2020), 351–369. DOI: `10.1137/18M1225227` (`arXiv:1808.10434`).
- **[Pal21]** D. Pálvölgyi, *Exponential Lower Bound for Berge-Ramsey Problems*, Graphs and Combinatorics **37**(4) (2021), 1433–1435. DOI: `10.1007/s00373-021-02328-3` (`arXiv:1906.04288`).
- **[SaTWZ19]** N. Salia, C. Tompkins, Z. Wang, and O. Zamora, *Ramsey Numbers of Berge-Hypergraphs and Related Structures*, The Electronic Journal of Combinatorics **26**(4) (2019), #P4.40. DOI: `10.37236/8892` (`arXiv:1808.09863`).
- **[Tra22]** T. Tran, *Two problems in graph Ramsey theory*, European Journal of Combinatorics **104** (2022), 103552. DOI: `10.1016/j.ejc.2022.103552` (`arXiv:2008.07367`).
