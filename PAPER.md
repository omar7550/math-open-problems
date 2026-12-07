# Homomorphic Turán–Ramsey Lower Bounds and Refutation of the Conlon–Fox–Wigderson Conjecture on Multicolor Book Size Ramsey Numbers

**Author:** Omar  
**Date:** December 4, 2026

## Abstract

For a graph $H$ and an integer $q \ge 2$, the $q$-color *size Ramsey number* $\hat{r}(H; q)$ is the minimum number of edges in a host graph $G$ such that every $q$-coloring of $E(G)$ contains a monochromatic copy of $H$. Let $B_n^{(k)} = K_k + \overline{K_n}$ denote the $k$-book graph consisting of $n$ copies of $K_{k+1}$ sharing a common $K_k$ spine. In their resolution of two of the founding size-Ramsey problems of Erdős, Faudree, Rousseau, and Schelp [EFRS78], Conlon, Fox, and Wigderson [CFW23] proved that $\hat{r}(B_n^{(k)}; 2) = \Theta(k 2^k n^2)$ for every fixed $k \ge 2$ and sufficiently large $n$, and proposed Conjecture 5.3 predicting that for every fixed $q \ge 3$, every $k \ge 2$, and all sufficiently large $n$,
$$\hat{r}\bigl(B_n^{(k)}; q\bigr) = \Theta_q\!\left(q^k \cdot n^2 \cdot r(K_k; q - 1)\right).$$

We refute Conjecture 5.3 by an exponential factor in $k$ for every fixed $q \ge 11$ (and by a completely self-contained elementary proof for every fixed $q \ge 19$). More generally, combining the peeling and local max-cut partition of [CFW23, Proposition 4.1] with the $(q - 1)$-color *chromatic* (or *homomorphic*) *Ramsey number* $r_{\mathrm{hom}}(H; q - 1)$ of Burr, Erdős, and Lovász [BEL76], we establish a universal multicolor Turán–Ramsey lower bound: for every connected graph $H$ with $|V(H)| \ge 2$ and maximum degree $\Delta(H)$, and every $q \ge 2$,
$$\hat{r}(H; q) \ge \binom{r_{\mathrm{hom}}(H; q - 1) - 1}{2}\, \Delta(H)\,\bigl(|V(H)| - 1\bigr),$$
where $r(K_{\omega(H)}; q - 1) \le r_{\mathrm{hom}}(H; q - 1) \le r(K_{\chi(H)}; q - 1)$ (and $r_{\mathrm{hom}}$ can be exponentially smaller than $r(K_\chi; q - 1)$ when $\omega(H) < \chi(H)$, e.g., $r_{\mathrm{hom}}(C_{2t+1}; c) = 2^c + 1$ for $t \ge 2^{c-1}$ via [BEL76, DJ17] versus Schur's $(3^c + 3)/2$ [Sch16]). For books $B_n^{(k)}$, where $\omega = \chi = k + 1$, this yields
$$\hat{r}\bigl(B_n^{(k)}; q\bigr) \ge \binom{r(K_{k+1}; q - 1) - 1}{2}(n + k - 1)^2 \qquad (q \ge 2,\; k \ge 2,\; n \ge 1),$$
exceeding the conjectured order $q^k n^2 r(K_k; q - 1)$ by at least $\frac{5}{18} r(K_{k+1}; q - 1) / q^k$, which diverges as $2^{\Omega_q(k)}$ for every $q \ge 11$ via Wigderson's multicolor Ramsey bound [Wig21] (and elementarily via Erdős [Erd47] and color-blowup supermultiplicativity [Lef87] for every $q \ge 19$). Furthermore, for ordinary triangle-books ($k = 2$), the bound gives $\hat{r}(B_n^{(2)}; q) = \Omega((3.199)^{2q} n^2)$ (and elementarily $\Omega(9^q n^2)$) versus $2 q^2 n^2$. Finally, we diagnose the missing quadratic term on generalized book host graphs $B_N^{(K)} = K_K + \overline{K_N}$—proving that any $q$-Ramsey book host for $B_n^{(k)}$ requires $K > (r(K_k; q - 1) - 1)(n + k - 1)$ regardless of $N$, automatically contributing $\Omega(r(K_k; q - 1)^2 n^2)$ spine edges—and record an explicit multinomial upper bound $\hat{r}(B_n^{(k)}; q) \le \binom{\binom{qk}{k,\dots,k} n}{2}$. An accompanying zero-float Python verification script independently checks the homomorphic separation on $K_5$ and Schur colorings, adversarial peeling/max-cut instances of Theorem 1, the exact integer Erdős and refutation threshold certificates, a concrete book-host barrier coloring, and the multinomial recurrence.

---

## 1. Introduction and Main Results

Introduced by Erdős, Faudree, Rousseau, and Schelp [EFRS78], the *size Ramsey number* $\hat{r}(H; q)$ of a graph $H$ with $q \ge 2$ colors is the minimum number of edges $e(G)$ in a finite simple graph $G$ such that every $q$-coloring of $E(G)$ contains a monochromatic copy of $H$; we write $\hat{r}(H) := \hat{r}(H; 2)$. Let $r(H; q)$ denote the ordinary $q$-color Ramsey number, so trivially $\hat{r}(H; q) \le \binom{r(H; q)}{2}$.

For integers $k \ge 1$ and $n \ge 1$, the *$k$-book graph* $B_n^{(k)} := K_k + \overline{K_n}$ consists of a $k$-clique (the *spine*) completely joined to an independent set of $n$ vertices (the *pages*), so $|V(B_n^{(k)})| = n + k$, $\Delta(B_n^{(k)}) = n + k - 1$, and $\omega(B_n^{(k)}) = \chi(B_n^{(k)}) = k + 1$. Book graphs play a central role in Ramsey theory [Con19, CFW22]. Addressing one of the three classical problems posed at the end of [EFRS78] (see also [ER93]), Conlon, Fox, and Wigderson [CFW23, Theorem 1.3] determined the two-color size Ramsey number of books up to an absolute constant factor: for every $k \ge 2$ and all sufficiently large $n$,
$$\hat{r}\bigl(B_n^{(k)}; 2\bigr) = \Theta(k 2^k n^2).$$
In their concluding remarks [CFW23, Section 5], they examined multicolor generalizations ($q \ge 3$ fixed, with implicit constants in $\Theta(\cdot)$ allowed to depend on $q$, but not on $k$ or $n$) and posed the following conjecture.

> **Conjecture 5.3 ([CFW23]).** *Fix $q \ge 3$. For every $k \ge 2$ and all sufficiently large $n$,*
> $$\hat{r}\bigl(B_n^{(k)}; q\bigr) = \Theta_q\!\left(q^k \cdot n^2 \cdot r(K_k; q - 1)\right).$$

They motivated this prediction by analogy with $q = 2$, where both lower and upper bounds come from a "Turán part" of order $\Theta(kn)$ and a "random part" of order $\Theta(2^k n)$ whose cross-edges number $\Theta(k 2^k n^2)$, while noting candidly that they could prove neither the upper nor the lower bound even for $q = 3$.

The purpose of this paper is to show that Conjecture 5.3 misses a quadratic Ramsey-Turán term $\Omega\bigl(r(K_{k+1}; q - 1)^2 n^2\bigr)$ arising from the internal edges of the Turán–Ramsey part. (In [CFW23, Section 5], immediately before proposing Conjecture 5.3, the authors remarked that adapting their two-color Turán bound [CFW23, Proposition 4.1] via a blowup of a $K_k$-free $(q - 1)$-coloring yields $\hat{r}(S_n^{(k)}; q) = \Omega(k n^2 r(K_k; q - 1)^2)$ for starbursts, yet did not apply the analogous $K_{k+1}$-free blowup bound to $B_n^{(k)}$.) In two colors ($q = 2$), $r(K_{k+1}; 1) = k + 1 \ll 2^k$, so the quadratic term $k^2 n^2$ is strictly dominated by the cross term $k 2^k n^2$. Once $q$ is large enough that $r(K_{k+1}; q - 1)$ outgrows $q^k$ exponentially in $k$, however, the quadratic term dominates exponentially in $k$ and refutes Conjecture 5.3.

### Statement of Main Results

To obtain a sharp multicolor size-Ramsey generalization of the two-color Turán lower bound [CFW23, Proposition 4.1], we apply the classical chromatic (homomorphic) Ramsey invariant introduced by Burr, Erdős, and Lovász [BEL76] (written $r_c(G, H)$ in the two-color case, with its multicolor extension noted there) governing blowups of $(q - 1)$-colorings.

**Definition 1.1 (Chromatic / Homomorphic Ramsey Number [BEL76]).** *For a graph $H$ and an integer $c \ge 1$, let $r_{\mathrm{hom}}(H; c)$ denote the smallest integer $N \ge 1$ such that in every $c$-coloring of $E(K_N)$, at least one color class $F$ admits a graph homomorphism $H \to F$ (a map $\varphi : V(H) \to V(F)$ sending edges of $H$ to edges of $F$).*

**Theorem 1 (Multicolor Homomorphic Turán–Ramsey Lower Bound).** *Let $H$ be a connected graph with $|V(H)| \ge 2$ and maximum degree $\Delta(H)$, and let $q \ge 2$.*
1. *The $q$-color size Ramsey number of $H$ satisfies*
   $$\hat{r}(H; q) \ge \binom{r_{\mathrm{hom}}(H; q - 1) - 1}{2}\, \Delta(H)\,\bigl(|V(H)| - 1\bigr).$$
2. *([BEL76].) For every graph $H$ with at least one edge and every integer $c \ge 1$,*
   $$r_{\mathrm{hom}}(H; 1) = \chi(H) \qquad \text{and} \qquad r(K_{\omega(H)}; c) \le r_{\mathrm{hom}}(H; c) \le r(K_{\chi(H)}; c).$$
   *In particular, whenever $\omega(H) = \chi(H)$, one has $r_{\mathrm{hom}}(H; c) = r(K_{\omega(H)}; c)$ for all $c \ge 1$.*
3. *(Exponential separation when $\omega(H) < \chi(H)$; cf. [BEL76, DJ17, Sch16].) For $H = C_5$ and $c = 2$, $r_{\mathrm{hom}}(C_5; 2) = 5 < 6 = r(K_3; 2)$. More generally, for every $c \ge 1$ and every odd cycle $C_{2t+1}$ with $t \ge 2^{c-1}$,*
   $$r_{\mathrm{hom}}(C_{2t+1}; c) = 2^c + 1,$$
   *whereas $r(K_{\chi(C_{2t+1})}; c) = r(K_3; c) \ge (3^c + 3)/2$.*

Note that Theorem 1(1) at $q = 2$ recovers [CFW23, Proposition 4.1] exactly (since $r_{\mathrm{hom}}(H; 1) = \chi(H)$), while Theorem 1(3) explains why for $q \ge 3$ our quotient-coloring proof cannot substitute $r(K_{\chi(H)}; q - 1)$ in place of $r_{\mathrm{hom}}(H; q - 1)$ for general graphs $H$: a $(q - 1)$-coloring of $K_N$ avoiding monochromatic $K_{\chi(H)}$ can still contain monochromatic homomorphic images of $H$ when $\omega(H) < \chi(H)$. For book graphs $B_n^{(k)}$, however, $\omega(B_n^{(k)}) = \chi(B_n^{(k)}) = k + 1$, yielding our main refutation.

**Theorem 2 (Exponential Refutation of Conlon–Fox–Wigderson Conjecture 5.3).** *For all integers $q \ge 2$, $k \ge 2$, and $n \ge 1$,*
$$\hat{r}\bigl(B_n^{(k)}; q\bigr) \ge \binom{r(K_{k+1}; q - 1) - 1}{2}(n + k - 1)^2.$$
*In particular, for every $q \ge 3$, $k \ge 2$, and $n \ge 1$,*
$$\frac{\hat{r}\bigl(B_n^{(k)}; q\bigr)}{q^k \cdot n^2 \cdot r(K_k; q - 1)} \ge \frac{5}{18} \cdot \frac{r(K_{k+1}; q - 1)}{q^k}.$$
*Consequently:*
1. *(Self-contained elementary refutation for all $q \ge 19$.) For every fixed integer $q \ge 19$, setting $a := \lfloor (q - 1)/2 \rfloor \ge 9$, one has $2^{a/2} > q$, and for every $k \ge 2$ and $n \ge 1$,*
   $$\frac{\hat{r}\bigl(B_n^{(k)}; q\bigr)}{q^k \cdot n^2 \cdot r(K_k; q - 1)} > \frac{5}{18} \cdot 2^{a/2} \cdot \left(\frac{2^{a/2}}{q}\right)^k \xrightarrow[k \to \infty]{} +\infty.$$
2. *(Refutation for all $q \ge 11$.) Using Wigderson's multicolor Ramsey lower bound [Wig21] (see also [CF21, Saw22]), for every fixed integer $q \ge 11$, one has $\frac{3q - 5}{8} > \log_2 q$, and as $k \to \infty$ (uniformly in $n \ge 1$),*
   $$\frac{\hat{r}\bigl(B_n^{(k)}; q\bigr)}{q^k \cdot n^2 \cdot r(K_k; q - 1)} \ge 2^{\bigl(\frac{3q - 5}{8} - \log_2 q\bigr) k - o_q(k)} \xrightarrow[k \to \infty]{} +\infty.$$
3. *(Conditional threshold for $3 \le q \le 10$.) For any fixed $q \ge 3$, if $\liminf_{k \to \infty} r(K_k; q - 1)^{1/k} > q$, then Conjecture 5.3 fails by an exponential factor in $k$.*
4. *(Ordinary triangle-books, $k = 2$, growing $q$.) For all $q \ge 3$ and $n \ge 1$,*
   $$\hat{r}\bigl(B_n^{(2)}; q\bigr) \ge \binom{r(K_3; q - 1) - 1}{2}(n + 1)^2 \ge \binom{\frac{3^{q-1} + 1}{2}}{2}(n + 1)^2 = \Omega(9^q n^2),$$
   *and $\Omega((3.199)^{2q} n^2)$ using the symmetric sum-free Schur constructions of [AH72, FS00], compared to $q^2 r(K_2; q - 1) n^2 = 2 q^2 n^2$.*

Finally, we explain structurally why the generalized book host $B_N^{(K)} = K_K + \overline{K_N}$ used in [CFW23, Theorem 3.8] forces a quadratic Ramsey spine cost, and record a self-contained explicit multicolor upper bound.

**Theorem 3 (Book-Host Spine Barrier and Explicit Multicolor Upper Bound).**
1. *(Book-host spine barrier.) Let $q \ge 2$, $k \ge 2$, and $n \ge 1$. If a generalized book host graph $B_N^{(K)} = K_K + \overline{K_N}$ is $q$-Ramsey for $B_n^{(k)}$ (for any $N \ge 1$, arbitrarily large), then its spine size must satisfy*
   $$K \ge \bigl(r(K_k; q - 1) - 1\bigr)(n + k - 1) + 1.$$
   *In particular, $e(B_N^{(K)}) \ge \binom{K}{2} = \Omega\bigl(r(K_k; q - 1)^2 n^2\bigr)$ regardless of $N$.*
2. *(Explicit multinomial upper bound.) For all integers $q \ge 2$, $k_1, \dots, k_q \ge 0$, and $n \ge 1$,*
   $$r\bigl(B_n^{(k_1)}, \dots, B_n^{(k_q)}\bigr) \le \left(n - 1 + \frac{1}{q - 1}\right)\binom{k_1 + \dots + k_q}{k_1, \dots, k_q} + 1 - \frac{1}{q - 1} \le n \binom{k_1 + \dots + k_q}{k_1, \dots, k_q}.$$
   *In particular, for every $q \ge 2$, $k \ge 1$, and $n \ge 1$,*
   $$\hat{r}\bigl(B_n^{(k)}; q\bigr) \le \binom{r(B_n^{(k)}; q)}{2} \le \binom{\binom{qk}{k, \dots, k}\, n}{2} < \frac{1}{2}\, q^{2qk}\, n^2.$$

---

## 2. Proof of Theorem 1: Homomorphic Turán–Ramsey Lower Bound

*Proof of Theorem 1.*

**Part (1).** Write $m := |V(H)| - 1 \ge 1$, $\Delta := \Delta(H) \ge 1$, and $R := r_{\mathrm{hom}}(H; q - 1) - 1$. If $R \le 1$, then $\binom{R}{2} = 0$ and the inequality is trivial. Assume $R \ge 2$, and let $G$ be any $N$-vertex graph with $e(G) < \binom{R}{2} \Delta m$. We construct a $q$-coloring of $E(G)$ containing no monochromatic copy of $H$.

Order $V(G) = \{v_1, \dots, v_N\}$ inductively by letting $v_i$ be a vertex of maximum degree in the remaining induced subgraph $G_i := G[\{v_i, \dots, v_N\}]$. Define $D(i) := \deg_{G_i}(v_i)$ for $1 \le i \le N$ and $D(i) := 0$ for $i > N$. By construction, $D(1) \ge D(2) \ge \dots \ge 0$, and every edge of $G$ is counted once at its earlier endpoint, so $e(G) = \sum_{i=1}^N D(i)$.

Suppose for contradiction that $D(jm) \ge (R - j)\Delta$ for every $1 \le j \le R - 1$. Then $N \ge (R - 1)m$ (since $D((R - 1)m) \ge \Delta \ge 1$), and monotonicity of $D$ yields
$$e(G) = \sum_{i=1}^N D(i) \ge \sum_{j=1}^{R - 1} \sum_{i = (j - 1)m + 1}^{jm} D(i) \ge \sum_{j=1}^{R - 1} m\, D(jm) \ge \Delta m \sum_{j=1}^{R - 1} (R - j) = \binom{R}{2} \Delta m,$$
contradicting $e(G) < \binom{R}{2} \Delta m$. Let $j^* \in \{1, \dots, R - 1\}$ be the smallest positive integer such that $D(j^* m) < (R - j^*)\Delta$.

For each $1 \le j \le j^*$, define
$$V_j := \{v_i : (j - 1)m + 1 \le i \le \min(jm, N)\},$$
so that $|V_j| \le m < |V(H)|$. Let $U := V(G) \setminus (V_1 \cup \dots \cup V_{j^*}) = \{v_i : j^* m + 1 \le i \le N\}$ and $G' := G[U]$. If $U = \emptyset$, set $V_{j^* + 1} = \dots = V_R := \emptyset$. Otherwise, $G' = G_{j^* m + 1}$, so every vertex $u \in U$ has
$$\deg_{G'}(u) \le D(j^* m + 1) \le D(j^* m) < (R - j^*)\Delta.$$
Choose a partition $U = V_{j^* + 1} \sqcup \dots \sqcup V_R$ into $R - j^* \ge 1$ parts that maximizes the number of edges of $G'$ joining vertices in distinct parts. For any $s \in \{j^* + 1, \dots, R\}$ and any $u \in V_s$, moving $u$ to any other part $V_t$ ($t \in \{j^* + 1, \dots, R\} \setminus \{s\}$) cannot increase the number of crossing edges, which implies $\deg_{G'[V_s]}(u) \le e_{G'}(u, V_t)$. Summing over all $t \in \{j^* + 1, \dots, R\}$ (including $t = s$) gives
$$(R - j^*)\,\deg_{G'[V_s]}(u) \le \sum_{t = j^* + 1}^{R} e_{G'}(u, V_t) = \deg_{G'}(u) < (R - j^*)\Delta,$$
and therefore $\deg_{G'[V_s]}(u) < \Delta$ for every $s > j^*$ and every $u \in V_s$.

By definition of $R = r_{\mathrm{hom}}(H; q - 1) - 1$, there exists a $(q - 1)$-coloring $\chi_0 : E(K_R) \to \{1, \dots, q - 1\}$ on vertex set $\{1, \dots, R\}$ such that no color class $F_c$ ($1 \le c \le q - 1$) admits a graph homomorphism $H \to F_c$. Now color $E(G)$ with $q$ colors as follows:
- Color every edge of $G$ whose endpoints lie in the same part $V_s$ ($1 \le s \le R$) with color $q$.
- Color every edge of $G$ joining $V_s$ and $V_t$ ($s \neq t$) with color $\chi_0(st) \in \{1, \dots, q - 1\}$.

We verify that no color contains a copy of $H$:
- *Color $q$:* The color-$q$ subgraph of $G$ is the vertex-disjoint union $\bigsqcup_{s=1}^R G[V_s]$. Since $H$ is connected, any color-$q$ copy of $H$ must lie entirely within a single $G[V_s]$. This is impossible for $1 \le s \le j^*$ because $|V_s| \le m < |V(H)|$, and impossible for $j^* < s \le R$ because either $V_s = \emptyset$ or $\Delta(G[V_s]) < \Delta = \Delta(H)$.
- *Colors $c \in \{1, \dots, q - 1\}$:* Define $\pi : V(G) \to \{1, \dots, R\}$ by setting $\pi(v) := s$ for $v \in V_s$. Every edge $uv$ of color $c$ joins distinct parts $V_s$ and $V_t$ with $st \in E(F_c)$, so $\pi$ is a graph homomorphism from the color-$c$ subgraph of $G$ into $F_c$. If the color-$c$ subgraph contained a copy of $H$, restricting $\pi$ to that copy would give a homomorphism $H \to F_c$, contradicting the choice of $\chi_0$.

Hence $G$ is not $q$-Ramsey for $H$, proving $\hat{r}(H; q) \ge \binom{R}{2} \Delta m$.

**Part (2).** When $c = 1$, the unique $1$-coloring of $E(K_N)$ has color class $K_N$, and a graph homomorphism $H \to K_N$ is precisely a proper $N$-coloring of $H$; thus $r_{\mathrm{hom}}(H; 1) = \chi(H)$. For any $c \ge 1$:
- Let $N = r(K_{\omega(H)}; c) - 1$, and fix a $c$-coloring of $E(K_N)$ containing no monochromatic $K_{\omega(H)}$. Any homomorphism $\varphi : H \to F$ maps a clique $K_{\omega(H)} \subseteq H$ injectively to a clique $K_{\omega(H)} \subseteq F$, so no color class $F$ admits a homomorphism from $H$. Thus $r_{\mathrm{hom}}(H; c) \ge r(K_{\omega(H)}; c)$.
- Conversely, let $N = r(K_{\chi(H)}; c)$. Every $c$-coloring of $E(K_N)$ contains a monochromatic $K_{\chi(H)}$ in some color class $F$, and a proper $\chi(H)$-coloring of $H$ defines a homomorphism $H \to K_{\chi(H)} \subseteq F$. Thus $r_{\mathrm{hom}}(H; c) \le r(K_{\chi(H)}; c)$.

When $\omega(H) = \chi(H)$, both bounds coincide and $r_{\mathrm{hom}}(H; c) = r(K_{\omega(H)}; c)$.

**Part (3).** For $c = 2$ and $H = C_5$: partitioning $E(K_4)$ into two copies of $P_4$ yields two bipartite color classes, neither admitting a homomorphism from the odd cycle $C_5$, so $r_{\mathrm{hom}}(C_5; 2) \ge 5$. Conversely, in any $2$-coloring of $E(K_5)$, not both color classes can be bipartite (since $\chi(G_1 \cup G_2) \le \chi(G_1)\chi(G_2) = 4 < 5$), so some color class $F$ contains an odd cycle on at most $5$ vertices, namely $K_3$ or $C_5$. Both $K_3$ and $C_5$ admit a homomorphism from $C_5$ (for $K_3 = \{a, b, c\}$, mapping the five vertices of $C_5$ cyclically to $a, b, c, a, b$ defines a valid graph homomorphism $C_5 \to K_3$ because $a, b, c$ are pairwise adjacent). Thus $r_{\mathrm{hom}}(C_5; 2) = 5 < 6 = r(K_3; 2)$.

For general $c \ge 1$ and $t \ge 2^{c-1}$ (so $2t + 1 \ge 2^c + 1$):
- *Lower bound:* Identify $V(K_{2^c})$ with $\{0, 1\}^c$ and color each edge $xy$ by the first coordinate $j \in \{1, \dots, c\}$ where $x_j \neq y_j$. Each color class $j$ is bipartite (partitioned by $x_j \in \{0, 1\}$), hence contains no odd cycle and admits no homomorphism from $C_{2t+1}$. Thus $r_{\mathrm{hom}}(C_{2t+1}; c) \ge 2^c + 1$.
- *Upper bound:* In any $c$-coloring $E(K_{2^c + 1}) = E(G_1) \sqcup \dots \sqcup E(G_c)$, the product inequality $2^c + 1 = \chi(K_{2^c + 1}) \le \prod_{j=1}^c \chi(G_j)$ forces $\chi(G_j) \ge 3$ for some $j$. Thus $G_j$ contains an odd cycle $C_{2s+1}$ with $3 \le 2s + 1 \le 2^c + 1 \le 2t + 1$. Mapping the first $2s + 1$ vertices of $C_{2t+1}$ around $C_{2s+1}$ and oscillating along the last edge for the remaining $2(t - s)$ even steps defines a homomorphism $C_{2t+1} \to C_{2s+1} \subseteq G_j$. Hence $r_{\mathrm{hom}}(C_{2t+1}; c) = 2^c + 1$.

Finally, we recall Schur's elementary lower bound $r(K_3; c) \ge (3^c + 3)/2$ [Sch16]: construct sum-free $c$-colorings of $\{1, \dots, s(c)\}$ inductively with $s(1) = 1$ (single color on $\{1\}$) and $s(c + 1) = 3 s(c) + 1 = (3^{c+1} - 1)/2$ by copying the $c$-coloring onto $\{1, \dots, s(c)\}$ and $\{2s(c) + 2, \dots, 3s(c) + 1\}$ (shifted by $2s(c) + 1$) and assigning color $c + 1$ to the sum-free interval $\{s(c) + 1, \dots, 2s(c) + 1\}$. Coloring each edge $xy$ of $K_{s(c)+1}$ on $\{0, 1, \dots, s(c)\}$ by the color of $|x - y|$ produces a $c$-coloring with no monochromatic triangle, so the extremal Schur number $S(c)$ satisfies $S(c) \ge s(c)$ (strictly for $c \ge 4$, e.g., $S(4) = 44 > 40 = s(4)$) and $r(K_3; c) \ge s(c) + 2 = (3^c + 3)/2$. $\blacksquare$

---

## 3. Proof of Theorem 2: Exponential Refutation of Conjecture 5.3

To keep Part (1) completely self-contained, we first record an exact non-asymptotic version of Erdős's 1947 probabilistic lower bound [Erd47] and Lefmann's color-blowup supermultiplicativity lemma [Lef87].

**Lemma 3.1 (Exact Non-Asymptotic Erdős Lower Bound).** *For every integer $t \ge 3$,*
$$r(K_t; 2) - 1 \ge \lceil 2^{t/2} \rceil \ge 2^{t/2}.$$

*Proof.* Set $N := \lceil 2^{t/2} \rceil$. It suffices to show that $2 \binom{N}{t} 2^{-\binom{t}{2}} < 1$, for then a uniformly random $2$-coloring of $E(K_N)$ has expected number of monochromatic $K_t$'s strictly less than $1$, so $r(K_t; 2) \ge N + 1$.
- For $t = 3$: $N = 3$ and $2 \binom{3}{3} 2^{-3} = 1/4 < 1$ (indeed $r(K_3; 2) = 6$).
- For $t = 4$: $N = 4$ and $2 \binom{4}{4} 2^{-6} = 1/32 < 1$ (indeed $r(K_4; 2) = 18$).
- For $t \ge 5$: we first note $N \le \frac{7}{6} 2^{t/2}$: at $t = 5$, $N = 6$ satisfies $(6 \cdot 6)^2 = 1296 \le 1568 = 49 \cdot 32$; for $t \ge 6$, $2^{t/2} \ge 8 > 6$, so $N < 2^{t/2} + 1 < \frac{7}{6} 2^{t/2}$. Consequently,
  $$2 \binom{N}{t} 2^{-\binom{t}{2}} < \frac{2 N^t}{t!}\, 2^{-t(t - 1)/2} \le \frac{2 (7/6)^t 2^{t^2/2}}{t!}\, 2^{-t^2/2 + t/2} = \frac{(7/6)^t 2^{1 + t/2}}{t!} =: u_t.$$
  At $t = 5$, $u_5^2 = \frac{7^{10} \cdot 2^7}{6^{10} \cdot 120^2} = \frac{36{,}156{,}831{,}872}{870{,}712{,}934{,}400} < 1$, so $u_5 < 1$. For every $t \ge 5$, $u_{t+1}/u_t = \frac{7\sqrt{2}}{6(t + 1)} \le \frac{7\sqrt{2}}{36} < 1$ (since $98 < 1296$), so $u_t < 1$ for all $t \ge 5$. $\blacksquare$

**Lemma 3.2 (Color-Blowup Supermultiplicativity [Lef87]).** *For all integers $t \ge 2$ and $c_1, c_2 \ge 1$,*
$$r(K_t; c_1 + c_2) - 1 \ge \bigl(r(K_t; c_1) - 1\bigr)\bigl(r(K_t; c_2) - 1\bigr).$$

*Proof.* Set $N_1 := r(K_t; c_1) - 1$ and $N_2 := r(K_t; c_2) - 1$. Fix a $c_1$-coloring $\chi_1$ of $E(K_{N_1})$ using colors $\{1, \dots, c_1\}$ with no monochromatic $K_t$, and a $c_2$-coloring $\chi_2$ of $E(K_{N_2})$ using colors $\{c_1 + 1, \dots, c_1 + c_2\}$ with no monochromatic $K_t$. Color the edges of $K_{N_1 N_2}$ on vertex set $[N_1] \times [N_2]$ by giving edge $(i_1, j_1)(i_2, j_2)$ color $\chi_1(i_1 i_2)$ if $i_1 \neq i_2$, and color $\chi_2(j_1 j_2)$ if $i_1 = i_2$. Any monochromatic $K_t$ in colors $\{1, \dots, c_1\}$ uses distinct first coordinates (projecting to a monochromatic $K_t$ in $\chi_1$, impossible), while any monochromatic $K_t$ in colors $\{c_1 + 1, \dots, c_1 + c_2\}$ lies inside a single fiber $\{i\} \times [N_2]$ (contradicting $\chi_2$). Hence $r(K_t; c_1 + c_2) \ge N_1 N_2 + 1$. $\blacksquare$

*Proof of Theorem 2.* The $k$-book $B_n^{(k)}$ ($k \ge 2, n \ge 1$) is connected with $|V(B_n^{(k)})| - 1 = \Delta(B_n^{(k)}) = n + k - 1$ and $\omega(B_n^{(k)}) = \chi(B_n^{(k)}) = k + 1$. By Theorem 1(1)–(2),
$$\hat{r}\bigl(B_n^{(k)}; q\bigr) \ge \binom{r(K_{k+1}; q - 1) - 1}{2}(n + k - 1)^2 \qquad (q \ge 2,\; k \ge 2,\; n \ge 1).$$
For $q \ge 3$ and $k \ge 2$, write $r := r(K_{k+1}; q - 1) \ge r(K_3; 2) = 6$. Since $\frac{(r - 1)(r - 2)}{2 r^2}$ is strictly increasing for $r \ge 3$, we have $\binom{r - 1}{2} \ge \frac{5}{18} r^2$. Using $(n + k - 1)^2 > n^2$ and $r(K_{k+1}; q - 1) \ge r(K_k; q - 1)$, we obtain
$$\frac{\hat{r}\bigl(B_n^{(k)}; q\bigr)}{q^k \cdot n^2 \cdot r(K_k; q - 1)} \ge \frac{5}{18} \cdot \frac{r(K_{k+1}; q - 1)^2}{q^k \cdot r(K_k; q - 1)} \ge \frac{5}{18} \cdot \frac{r(K_{k+1}; q - 1)}{q^k}.$$

**Part (1).** Let $q \ge 19$ and $a := \lfloor (q - 1)/2 \rfloor \ge 9$, so $q - 1 \ge 2a$. By monotonicity in the number of colors, iterated application of Lemma 3.2, and Lemma 3.1 (with $t = k + 1 \ge 3$),
$$r(K_{k+1}; q - 1) \ge r(K_{k+1}; 2a) \ge \bigl(r(K_{k+1}; 2) - 1\bigr)^a + 1 > 2^{\frac{a}{2}(k + 1)}.$$
Substituting into the ratio inequality gives
$$\frac{\hat{r}\bigl(B_n^{(k)}; q\bigr)}{q^k \cdot n^2 \cdot r(K_k; q - 1)} > \frac{5}{18} \cdot 2^{a/2} \cdot \left(\frac{2^{a/2}}{q}\right)^k.$$
It remains to verify $2^{a/2} > q$, equivalently $2^{\lfloor (q - 1)/2 \rfloor} > q^2$, for all $q \ge 19$. At $q = 19$ and $q = 20$, $2^9 = 512 > 400 = 20^2 > 361 = 19^2$. Increasing $q$ to $q + 2$ doubles the left-hand side while multiplying the right-hand side by $(1 + 2/q)^2 \le (21/19)^2 = 441/361 < 2$, so by induction $2^{\lfloor (q - 1)/2 \rfloor} > q^2$ for every $q \ge 19$. Thus the ratio diverges exponentially in $k$, refuting Conjecture 5.3 for all $q \ge 19$.

**Part (2).** By Wigderson's multicolor Ramsey theorem [Wig21, Theorem 1] (building on Conlon–Ferber [CF21]; further tightened in [Saw22]), for every fixed $\ell \ge 2$,
$$r(K_t; \ell) \ge 2^{\left(\frac{3\ell}{8} - \frac{1}{4}\right) t - o_\ell(t)} \qquad (t \to \infty).$$
Setting $\ell = q - 1$ (for fixed $q \ge 11$) and $t = k + 1$, the exponent coefficient is $\frac{3(q - 1)}{8} - \frac{1}{4} = \frac{3q - 5}{8}$. We verify $2^{(3q - 5)/8} > q$, equivalently $2^{3q - 5} > q^8$, for all $q \ge 11$: at $q = 11$, $2^{28} = 268{,}435{,}456 > 214{,}358{,}881 = 11^8$; stepping from $q$ to $q + 1$ multiplies the left-hand side by $8$ and the right-hand side by $(1 + 1/q)^8 \le (12/11)^8 < 8$ (since $12^8 = 429{,}981{,}696 < 1{,}714{,}871{,}048 = 8 \cdot 11^8$). Therefore $\frac{3q - 5}{8} - \log_2 q > 0$ for every $q \ge 11$, and
$$\frac{\hat{r}\bigl(B_n^{(k)}; q\bigr)}{q^k \cdot n^2 \cdot r(K_k; q - 1)} \ge \frac{5}{18} \cdot \frac{2^{\frac{3q - 5}{8}(k + 1) - o_q(k)}}{q^k} = 2^{\left(\frac{3q - 5}{8} - \log_2 q\right) k - o_q(k)} \xrightarrow[k \to \infty]{} +\infty.$$

**Part (3).** Immediate from $\frac{5}{18} r(K_{k+1}; q - 1) / q^k \ge \frac{5}{18} r(K_k; q - 1) / q^k$: by the Erdős–Szekeres bound [ES35] we have $\beta := \liminf_{k \to \infty} r(K_k; q - 1)^{1/k} \le (q - 1)^{q - 1} < \infty$, so whenever $\beta > q$, this ratio is $\Omega((\beta/q - \varepsilon)^k)$ for any $0 < \varepsilon < \beta/q - 1$.

**Part (4).** Specializing Theorem 2 to $k = 2$ and substituting Schur's elementary bound $r(K_3; q - 1) \ge (3^{q - 1} + 3)/2$ from the proof of Theorem 1(3) yields
$$\hat{r}\bigl(B_n^{(2)}; q\bigr) \ge \binom{r(K_3; q - 1) - 1}{2}(n + 1)^2 \ge \binom{\frac{3^{q - 1} + 1}{2}}{2}(n + 1)^2 = \Omega(9^q n^2),$$
while substituting the sharper asymptotic triangle Ramsey lower bound $r(K_3; c) \ge S(c) + 2 = \Omega((1073^{1/6})^c) = \Omega((3.199)^c)$ (obtained from Fredricksen and Sweet's symmetric sum-free bound $S(6) \ge 536$ [FS00] together with Abbott and Hanson's Schur-number supermultiplicativity $2 S(c + d) + 1 \ge (2 S(c) + 1)(2 S(d) + 1)$ [AH72], since $1073 > 3.199^6$) yields $\Omega((3.199)^{2q} n^2)$. $\blacksquare$

---

## 4. Proof of Theorem 3: Book-Host Spine Barrier and Multicolor Upper Bound

*Proof of Theorem 3.*

**Part (1).** Let $q \ge 2$, $k \ge 2$, $n \ge 1$, and $R' := r(K_k; q - 1) - 1 \ge 1$. Suppose $K \le R'(n + k - 1)$, and let $N \ge 1$ be arbitrary. We construct a $q$-coloring of $E(B_N^{(K)})$ with no monochromatic $B_n^{(k)}$.

Partition the spine $K_K$ into $R'$ parts $V_1, \dots, V_{R'}$, each of size at most $n + k - 1 < |V(B_n^{(k)})|$. Fix a $(q - 1)$-coloring $\chi_0 : E(K_{R'}) \to \{1, \dots, q - 1\}$ with no monochromatic $K_k$. Color the edges of $B_N^{(K)} = K_K + \overline{K_N}$ as follows:
- Color all edges inside each $V_s$ ($1 \le s \le R'$) with color $q$.
- Color all edges between $V_s$ and $V_t$ ($s \neq t$) with color $\chi_0(st) \in \{1, \dots, q - 1\}$.
- Color all $KN$ edges between the spine $K_K$ and the independent page set $\overline{K_N}$ with color $1$.

Check each color class:
- *Color $q$:* consists of $R'$ vertex-disjoint cliques of order at most $n + k - 1 < n + k = |V(B_n^{(k)})|$ (plus $N$ isolated vertices in $\overline{K_N}$), so it contains no $B_n^{(k)}$.
- *Colors $c \in \{2, \dots, q - 1\}$:* supported entirely inside $K_K$ as a blowup of a $K_k$-free graph, so its clique number is at most $k - 1 < k + 1 = \omega(B_n^{(k)})$.
- *Color $1$:* inside $K_K$, color $1$ is a blowup of a $K_k$-free graph, hence has clique number at most $k - 1$. Since $\overline{K_N}$ is an independent set, any color-$1$ clique in $B_N^{(K)}$ contains at most one vertex of $\overline{K_N}$, so the clique number of color $1$ in $B_N^{(K)}$ is at most $(k - 1) + 1 = k < k + 1 = \omega(B_n^{(k)})$. Thus color $1$ contains no $K_{k+1}$ and hence no $B_n^{(k)}$.

Therefore $B_N^{(K)}$ is not $q$-Ramsey for $B_n^{(k)}$ whenever $K \le R'(n + k - 1)$, proving $K \ge R'(n + k - 1) + 1$.

**Part (2).** For $k_1, \dots, k_q \ge 0$ and $n \ge 1$, let $B_n^{(0)} := \overline{K_n}$ (an edgeless graph on $n$ vertices, which appears monochromatically in any $n$-vertex colored complete graph). We prove by induction on $S = k_1 + \dots + k_q$ that
$$r\bigl(B_n^{(k_1)}, \dots, B_n^{(k_q)}\bigr) \le f(k_1, \dots, k_q),$$
where $f(k_1, \dots, k_q)$ is defined recursively by $f(k_1, \dots, k_q) := n$ whenever $\min_c k_c = 0$, and for $k_1, \dots, k_q \ge 1$,
$$f(k_1, \dots, k_q) := 2 + \sum_{c=1}^{q} \Bigl(f(k_1, \dots, k_c - 1, \dots, k_q) - 1\Bigr).$$
When $\min_c k_c = 0$, the bound $r(B_n^{(k_1)}, \dots, B_n^{(k_q)}) = n = f(k_1, \dots, k_q)$ holds trivially. For $k_1, \dots, k_q \ge 1$, let $M = f(k_1, \dots, k_q)$ and consider any $q$-coloring of $E(K_M)$. Pick an arbitrary vertex $v \in V(K_M)$. Since $\sum_{c=1}^q |N_c(v)| = M - 1 = 1 + \sum_{c=1}^q (f(\dots, k_c - 1, \dots) - 1)$, by the pigeonhole principle there is some color $c \in \{1, \dots, q\}$ with $|N_c(v)| \ge f(k_1, \dots, k_c - 1, \dots, k_q)$. By the induction hypothesis, the $q$-colored clique on $N_c(v)$ contains either a color-$c'$ copy of $B_n^{(k_{c'})}$ for some $c' \neq c$ (done), or a color-$c$ copy of $B_n^{(k_c - 1)}$, which together with $v$ (joined in color $c$ to all of $N_c(v)$) forms a color-$c$ copy of $B_n^{(k_c)}$. This proves $r(B_n^{(k_1)}, \dots, B_n^{(k_q)}) \le f(k_1, \dots, k_q)$ (extending the classical Erdős–Szekeres recursion [ES35]).

To solve the recurrence, set $h(k_1, \dots, k_q) := f(k_1, \dots, k_q) - 1 + \frac{1}{q - 1}$. Then for $k_1, \dots, k_q \ge 1$,
$$h(k_1, \dots, k_q) = 1 + \frac{1}{q - 1} + \sum_{c=1}^{q} \left(h(\dots, k_c - 1, \dots) - \frac{1}{q - 1}\right) = \sum_{c=1}^{q} h(\dots, k_c - 1, \dots),$$
while whenever $\min_c k_c = 0$, $h(k_1, \dots, k_q) = n - 1 + \frac{1}{q - 1} =: C$. Since the multinomial coefficient $M(k_1, \dots, k_q) := \binom{k_1 + \dots + k_q}{k_1, \dots, k_q}$ satisfies the same homogeneous recurrence $M(k_1, \dots, k_q) = \sum_{c=1}^q M(\dots, k_c - 1, \dots)$ for $k_1, \dots, k_q \ge 1$ and satisfies $M(k_1, \dots, k_q) \ge 1$ on every boundary face $\min_c k_c = 0$, induction on $k_1 + \dots + k_q$ gives $h(k_1, \dots, k_q) \le C \cdot M(k_1, \dots, k_q)$, i.e.,
$$f(k_1, \dots, k_q) \le \left(n - 1 + \frac{1}{q - 1}\right)\binom{k_1 + \dots + k_q}{k_1, \dots, k_q} + 1 - \frac{1}{q - 1}.$$
Because $q \ge 2$ implies $1 - \frac{1}{q - 1} \ge 0$ and $\binom{k_1 + \dots + k_q}{k_1, \dots, k_q} \ge 1$, we have
$$\left(n - 1 + \frac{1}{q - 1}\right) M + 1 - \frac{1}{q - 1} = n M - \left(1 - \frac{1}{q - 1}\right)(M - 1) \le n M.$$
Setting $k_1 = \dots = k_q = k$ and using $\binom{qk}{k, \dots, k} < q^{qk}$ together with $\hat{r}(B_n^{(k)}; q) \le \binom{r(B_n^{(k)}; q)}{2}$ completes the proof. $\blacksquare$

---

## 5. Computational Verification

The standalone verification script `src/verify_book_size_ramsey.py` (invoked via `./verify.sh`) uses only the Python standard library (`fractions` and `math`) with exact integer and rational arithmetic throughout (no floating-point operations, no `/` division operator, and no `assert` statements). It independently verifies:

1. **Homomorphic Ramsey separation and Schur colorings:** Verifies that the standard $C_5 \sqcup C_5$ decomposition of $K_5$ is triangle-free (proving $r(K_3; 2) \ge 6$); exhaustively checks all $2^{10} = 1024$ two-colorings of $E(K_5)$ to confirm every coloring has a non-bipartite color class (proving $r_{\mathrm{hom}}(C_5; 2) \le 5$), while checking $K_4 = P_4 \sqcup P_4$ is bipartite in both colors (proving $r_{\mathrm{hom}}(C_5; 2) = 5 < 6 \le r(K_3; 2)$); constructs Schur's inductive colorings of length $s(c) = (3^c - 1)/2$ for $c = 1, \dots, 5$ and verifies sum-freeness exhaustively for $1 \le c \le 4$; and checks $3^c + 3 > 2(2^c + 1)$ for $3 \le c < 50$.
2. **Constructive Theorem 1 algorithm:** Executes the exact peeling and local max-cut partitioning algorithm of Theorem 1 on four adversarial test graphs—for $q = 3$, $H = B_2^{(2)}$ ($m = 3$, $\Delta = 3$, $R = 5$, edge threshold $\binom{5}{2} \cdot 9 = 90$), two tight $89$-edge graphs ($K_{13}$ plus $11$ star edges, and $K_{9, 9}$ plus $8$ internal edges) and the empty-tail graph $K_2$ ($N = 2 < 3 = j^* m$, $j^* = 1$, $U = \emptyset$), plus for a $14$-vertex connected graph with $\omega = \chi = 3$, $\Delta = 3$, $m = 13$, $R = 5$ (threshold $390$) the graph $K_{25}$ ($300 < 390$ edges, genuinely triggering $j^* = 2$ with $N = 25 < 26 = j^* m$ and $U = \emptyset$)—confirming every part satisfies $|V_s| \le m$ or $\Delta(G[V_s]) < \Delta$ and verifying by exact clique search that colors $1$ and $2$ are triangle-free.
3. **Exact Erdős (1947) certificate:** Verifies the exact integer inequalities behind Lemma 3.1 ($5^2 > 8$, $17^2 > 16$, $36^2 \le 49 \cdot 32$, $7^{10} \cdot 2^7 = 36{,}156{,}831{,}872 < 870{,}712{,}934{,}400 = 6^{10} \cdot 120^2$, $98 < 36^2$) and directly verifies $2 \binom{\lceil 2^{t/2} \rceil}{t} < 2^{t(t-1)/2}$ for every $3 \le t \le 40$.
4. **Exact refutation threshold certificates:** Verifies $2^9 > 20^2 > 19^2$, $21^2 < 2 \cdot 19^2$, and $2^{\lfloor (q-1)/2 \rfloor} > q^2$ for all $19 \le q < 200$ (with strict failure for $3 \le q \le 18$); verifies $2^{28} > 11^8$, $12^8 < 8 \cdot 11^8$, and $2^{3q - 5} > q^8$ for all $11 \le q < 200$ (with strict failure for $3 \le q \le 10$); verifies $1073 \cdot 1000^6 > 3199^6$; and verifies $\binom{r - 1}{2} / r^2 \ge 5/18$ for $6 \le r < 500$.
5. **Book-host spine barrier instance:** Constructs the explicit $3$-coloring of $B_{15}^{(20)}$ ($q = 3, k = 3, n = 2, R' = 5$) from Theorem 3(1) and verifies by exact clique backtracking that colors $1$ and $2$ contain no $K_4$ while color $3$ has maximum component size $4 < 5 = |V(B_2^{(3)})|$.
6. **Multinomial book recurrence:** Computes the exact recurrence $f(k_1, \dots, k_q)$ of Theorem 3(2) for $q \in \{2, 3, 4\}$ and $n \in \{1, 2, 5, 10\}$ and confirms both the shifted-homogeneous rational bound and the integer bound $f \le n \binom{k_1 + \dots + k_q}{k_1, \dots, k_q}$ across all tested tuples.

---

## 6. Concluding Remarks

Theorem 2 shows that the asymptotic formula proposed in Conlon–Fox–Wigderson Conjecture 5.3 fails exponentially in $k$ whenever $r(K_k; q - 1)$ outgrows $q^k$ exponentially in $k$ (i.e., $\liminf_{k \to \infty} r(K_k; q - 1)^{1/k} > q$, which holds unconditionally for every $q \ge 11$). Together with Theorem 3(1), this identifies the missing structural contribution: any generalized book host $B_N^{(K)}$ must carry at least $\binom{K}{2} = \Omega\bigl(r(K_k; q - 1)^2 n^2\bigr)$ internal spine edges in addition to the spine–page cross edges, and Theorem 1 shows that *every* $q$-Ramsey host graph (not merely book hosts) must carry at least $\Omega\bigl(r(K_{k+1}; q - 1)^2 n^2\bigr)$ edges.

For fixed $q \ge 3$ and $k \ge 2$ as $n \to \infty$, Theorems 2 and 3(2) already determine the quadratic $n$-dependence $\hat{r}(B_n^{(k)}; q) = \Theta_{q, k}(n^2)$; what remains wide open is the true asymptotic dependence on $(q, k)$ (and, for fixed small parameters such as $q = 3, k = 2$, the exact leading coefficient of $n^2$). In particular, closing the gap between the lower bound $\Omega\bigl(r(K_{k+1}; q - 1)^2 n^2\bigr)$ of Theorem 2 and the ordinary-Ramsey upper bound $\binom{r(B_n^{(k)}; q)}{2}$ (and testing whether $\hat{r}(B_n^{(k)}; q) = \Theta_q\bigl(\max(q^k r(K_{k+1}; q - 1),\, r(K_{k+1}; q - 1)^2) n^2\bigr)$ or involves $r(K_{k+1}; q)^2$) is a natural next target.

---

## References

- **[AH72]** H. L. Abbott and D. Hanson, *A problem of Schur and its generalizations*, Acta Arith. 20 (1972), no. 2, 175–187. DOI: `10.4064/aa-20-2-175-187`.
- **[BEL76]** S. A. Burr, P. Erdős, and L. Lovász, *On graphs of Ramsey type*, Ars Combin. 1 (1976), 167–190.
- **[Con19]** D. Conlon, *The Ramsey number of books*, Adv. Comb. (2019), Paper No. 3, 12 pp. DOI: `10.19086/aic.10808`.
- **[CF21]** D. Conlon and A. Ferber, *Lower bounds for multicolor Ramsey numbers*, Adv. Math. 378 (2021), 107528. DOI: `10.1016/j.aim.2020.107528`.
- **[CFW22]** D. Conlon, J. Fox, and Y. Wigderson, *Ramsey numbers of books and quasirandomness*, Combinatorica 42 (2022), 309–363. DOI: `10.1007/s00493-021-4409-9`.
- **[CFW23]** D. Conlon, J. Fox, and Y. Wigderson, *Three early problems on size Ramsey numbers*, Combinatorica 43 (2023), no. 4, 743–768. DOI: `10.1007/s00493-023-00034-7`.
- **[DJ17]** A. N. Day and J. R. Johnson, *Multicolour Ramsey numbers of odd cycles*, J. Combin. Theory Ser. B 124 (2017), 56–63. DOI: `10.1016/j.jctb.2016.12.005`.
- **[Erd47]** P. Erdős, *Some remarks on the theory of graphs*, Bull. Amer. Math. Soc. 53 (1947), 292–294. DOI: `10.1090/S0002-9904-1947-08785-1`.
- **[EFRS78]** P. Erdős, R. J. Faudree, C. C. Rousseau, and R. H. Schelp, *The size Ramsey number*, Period. Math. Hungar. 9 (1978), no. 1–2, 145–161. DOI: `10.1007/BF02018930`.
- **[ER93]** P. Erdős and C. C. Rousseau, *The size Ramsey number of a complete bipartite graph*, Discrete Math. 113 (1993), 259–262. DOI: `10.1016/0012-365X(93)90521-T`.
- **[ES35]** P. Erdős and G. Szekeres, *A combinatorial problem in geometry*, Compositio Math. 2 (1935), 463–470.
- **[FS00]** H. Fredricksen and M. M. Sweet, *Symmetric sum-free partitions and lower bounds for Schur numbers*, Electron. J. Combin. 7 (2000), #R32, 9 pp. DOI: `10.37236/1510`.
- **[Lef87]** H. Lefmann, *A note on Ramsey numbers*, Studia Sci. Math. Hungar. 22 (1987), 445–446.
- **[Saw22]** W. Sawin, *An improved lower bound for multicolor Ramsey numbers and a problem of Erdős*, J. Combin. Theory Ser. A 188 (2022), 105579. DOI: `10.1016/j.jcta.2021.105579`.
- **[Sch16]** I. Schur, *Über die Kongruenz $x^m + y^m \equiv z^m \pmod p$*, Jahresber. Deutsch. Math.-Verein. 25 (1916), 114–117.
- **[Wig21]** Y. Wigderson, *An improved lower bound on multicolor Ramsey numbers*, Proc. Amer. Math. Soc. 149 (2021), no. 6, 2371–2374. DOI: `10.1090/proc/15447`.
