# Refutation of the Omidi–Raeisi Multicolor Path Ramsey Conjectures and Off-Diagonal Threshold Bounds

## Abstract

In 2011, Omidi and Raeisi conjectured that for all $t \ge 2$ and all integers $n_1 \ge n_2 \ge \dots \ge n_t \ge 2$, the multicolor path Ramsey number satisfies $R(P_{2n_1}, \dots, P_{2n_t}) = 2n_1 + \sum_{i=2}^t (n_i - 1)$ (Conjecture 1), and more generally $R(P_{n_1}, \dots, P_{n_t}) = n_1 + \sum_{i=2}^t (\lfloor n_i/2 \rfloor - 1)$ whenever $n_1 \ge \dots \ge n_t \ge 4$ and at most one of $n_2, \dots, n_t$ is odd (Conjecture 2), alongside a weaker $t = 4$ estimate placing $R(P_{n_1}, P_{n_2}, P_{n_3}, P_{n_4})$ within $\{r, r+1, r+2\}$ of the same formula $r$. Both conjectures remain listed as open in Radziszowski's Dynamic Survey DS1 (revision #18, April 2026, §6.4.2(e)).

We establish three results that resolve the $t \ge 4$ conjectures completely and clarify the off-diagonal threshold behavior of the formula:

1. **Complete refutation for every $t \ge 4$ and every $n \ge 2$ (Theorem 1).** Modifying the affine-plane blow-up construction of Bierbrauer and Gyárfás (1987) with a $4$-cap weighting of $AG(2,3)$ extended by standard star layers, we prove that for every $t \ge 4$ and every $n \ge 2$,
   $$R_t(P_{2n}) \ge (t + 2)n - t + 2 \cdot \mathbf{1}_{n \equiv 2 \pmod 3},$$
   contradicting both Conjecture 1 and Conjecture 2 for every diagonal pair $(t, n)$ with $t \ge 4$ and $n \ge 2$ by a margin of at least $2$ (and refuting the $t = 4$ remark at $n = 2$ and for every $n \ge 4$). Combining the general $AG(2, q)$ blow-up of Bierbrauer–Gyárfás ($q \le t - 1$ a prime power) with star-layer extension gives $R_t(P_{2n}) \ge (t + q - 1)n - (q^2 - q + t - 2)$, separating the true growth from the conjectured $(t + 1)n - (t - 1)$ by an asymptotic factor approaching $2$ when $t - 1$ is a large prime power.
2. **Quadratic barrier in the number of colors for the off-diagonal threshold (Theorem 2).** Faudree–Schelp (1975), Bielak (2009), and Omidi–Raeisi (2011) proved that the conjectured formula $R(P_{2n_1}, \dots, P_{2n_t}, P_k) = k + \Sigma$, where $\Sigma = \sum_{i=1}^t (n_i - 1)$, does hold once $k$ exceeds a quadratic threshold in $\Sigma$ (specifically $k \ge \Sigma^2 + \Sigma + 2$ in Bielak). We give an explicit, closed-form cyclic bijection constructing a $P_4$-free $t$-edge-coloring of $K_{a, t+1}$ with $a = t\lfloor(t-2)/2\rfloor$ for every $t \ge 5$. Blowing up this coloring proves that for every $t \ge 6$, every $n \ge 2$, and every integer $k$ in the range
   $$t(n - 1) + 2 \le k \le t(n - 1)\left\lfloor \frac{t - 2}{2} \right\rfloor + 1,$$
   we have $R(P_{2n}, \dots, P_{2n}, P_k) \ge k + t(n - 1) + 1 > k + \Sigma$. This rules out any linear threshold $k = O(\Sigma)$ uniform in the number of colors $t$. In particular, for $n = 2$ ($\Sigma = t$), the exact threshold $k_0(t)$ above which $R(P_4, \dots, P_4, P_k) = k + t$ holds satisfies
   $$t\left\lfloor \frac{t - 2}{2} \right\rfloor + 2 \le k_0(t) \le t^2 + t + 2,$$
   pinning $k_0(t) = \Theta(t^2)$ within an asymptotic factor of $2$.
3. **Explicit linear threshold for three colors across all parities (Theorem 3).** For two short paths ($t = 2$, three colors total) of arbitrary parities $n_1, n_2 \ge 2$ with $\Sigma = \lfloor n_1/2 \rfloor + \lfloor n_2/2 \rfloor - 2$, combining the color-merging reduction (Faudree–Schelp 1975; Khoeini–Dzido 2019) with Pokrovskiy–Sudakov's Ramsey-goodness theorem (2017) already yields a linear threshold $8(\Sigma + 1)$ whenever the symmetric bipartite host $K_{\Sigma + 1, \Sigma + 1}$ forces $(P_{n_1}, P_{n_2})$ (all even-even pairs and odd-even pairs with $s < m - 1$). Replacing the symmetric host by the **asymmetric** complete bipartite host $K_{m_1, m_2}$ from Faudree–Schelp (1975) together with Pokrovskiy–Sudakov (2017, Theorem 1.2) extends the explicit linear threshold to the remaining odd-even ($s \ge m - 1$) and both-odd regimes, proving
   $$R(P_k, P_{n_1}, P_{n_2}) = R(C_{\ge k}, P_{n_1}, P_{n_2}) = k + \left\lfloor \frac{n_1}{2} \right\rfloor + \left\lfloor \frac{n_2}{2} \right\rfloor - 2$$
   for every $n_1, n_2 \ge 2$ and every $k \ge K(n_1, n_2)$, where $K(n_1, n_2) \in \{8\Sigma + 8,\; 8\Sigma + 11,\; 8\Sigma + 14\}$ depending on parity (optimal in order $\Theta(\Sigma)$ up to a constant factor). This replaces the quadratic thresholds of Faudree–Schelp (1975), Bielak (2009), and Omidi–Raeisi (2011) by an explicit linear threshold uniformly across all parities.

An independent exact-integer verification suite (`src/verify_omidi_raeisi.py`) validates the finite constructions, bijections, exhaustive small bipartite Ramsey instances, and threshold comparisons.

---

## 1. Introduction and Context

Throughout this paper, $P_m$ denotes the path on $m$ vertices ($m - 1$ edges), $C_m$ denotes the cycle on $m$ vertices, and $C_{\ge k}$ denotes the family of cycles on at least $k$ vertices. For graphs (or graph families) $G_1, \dots, G_t$, the multicolor Ramsey number $R(G_1, \dots, G_t)$ is the smallest positive integer $N$ such that every $t$-edge-coloring of $K_N$ contains a copy of $G_i$ in color $i$ for some $1 \le i \le t$. When $G_1 = \dots = G_t = G$, we write $R_t(G)$.

For two colors, Gerencsér and Gyárfás [GG67] proved $R(P_n, P_m) = n + \lfloor m/2 \rfloor - 1$ for all $n \ge m \ge 2$. For three or more colors, Faudree and Schelp [FS75a] proved that when one path is much longer than the others, the analogous formula holds:
- $R(P_k, P_{n_1}, P_{n_2}) = k + \lfloor n_1/2 \rfloor + \lfloor n_2/2 \rfloor - 2$ for all $n_1, n_2 \ge 2$ and $k \ge 6(n_1 + n_2)^2$;
- $R(P_k, P_{2n_1 + \delta}, P_{2n_2}, \dots, P_{2n_t}) = k + \sum_{i=1}^t (n_i - 1)$ for $\delta \in \{0, 1\}$ and $k \ge 6(\sum_{i=1}^t n_i)^2$.

Bielak [Bie09, Theorem 11] tightened the quadratic threshold to $k \ge \Sigma^2 + \Sigma + 2$ ($\delta = 0$) and $k \ge 2\Sigma^2 + 3\Sigma + 3$ ($\delta = 1$), where $\Sigma = \sum_{i=1}^t (n_i - 1)$. Omidi and Raeisi [OmRa11, Theorem 2.3 and Theorem 4.3] proved the cycle-upgraded version $R(P_{2n_1+\delta}, P_{2n_2}, \dots, P_{2n_t}, C_k) = k + \Sigma$ for $k \ge \Sigma^2 + 2\Sigma + 3$ ($\delta = 0$) and $k \ge 2\Sigma^2 + 5\Sigma + 5$ ($\delta = 1$), and concluded their paper [OmRa11, Section 4, p. 15] with two general conjectures and a $t = 4$ remark:

- **Conjecture 1 ([OmRa11, p. 15]).** *For positive integers $n_1 \ge n_2 \ge \dots \ge n_t \ge 2$,*
  $$R(P_{2n_1}, P_{2n_2}, \dots, P_{2n_t}) = n_1 + \sum_{i=1}^t (n_i - 1) + 1 = 2n_1 + \sum_{i=2}^t (n_i - 1).$$
- **Conjecture 2 ([OmRa11, p. 15]).** *For integers $n_1 \ge n_2 \ge \dots \ge n_t \ge 4$ such that at most one of $n_2, \dots, n_t$ is odd,*
  $$R(P_{n_1}, P_{n_2}, \dots, P_{n_t}) = n_1 + \sum_{i=2}^t \left(\left\lfloor \frac{n_i}{2} \right\rfloor - 1\right).$$
- **Four-color remark ([OmRa11, p. 15]).** *For $t = 4$ and $n_1 \ge n_2 \ge n_3 \ge n_4 \ge 3$, setting $r = n_1 + \lfloor n_2/2 \rfloor + \lfloor n_3/2 \rfloor + \lfloor n_4/2 \rfloor - 3$, it seems that $R(P_{n_1}, P_{n_2}, P_{n_3}, P_{n_4}) \in \{r, r+1, r+2\}$.*

Both conjectures remain listed without refutation in Radziszowski's Dynamic Survey DS1 [Rad26, §6.4.2(e)]. Notably, prior results already contradicted isolated and asymptotic cases of Conjectures 1 and 2: Irving [Ir74] determined $R_4(P_4) = 10$ (listed in [Rad26, §6.4.2(b)], versus $7$ from Conjecture 1 at $t = 4, n_i = 2$), Bierbrauer and Gyárfás [BG87] introduced the affine-plane blow-up construction yielding $R_{q + 1}(P_m) \ge q^2 \lfloor (m - 1)/q \rfloor + 1$ for prime powers $q$ (see also Yongqi, Yuansheng, Feng, and Bingxi [YYFB06] and Knierim and Su [KS19, §6], giving $R_t(P_m) \ge (t - 1 + o(1))m$, which for $m = 2n$ exceeds $(t + 1)n$ asymptotically for $t \ge 4$)—yet no published disproof or systematic analysis of the conjectures and their off-diagonal threshold appears in the literature. Meanwhile, for $t = 3$, Conjecture 1 remains open in general, with diagonal confirmation for large $n$ by Gyárfás, Ruszinkó, Sárközy, and Szemerédi [GRSS07] (and asymptotically for all ratios by Figaj and Łuczak [FL07]).

In this paper, we settle three complementary questions:
1. Modifying the $AG(2,3)$ blow-up of Bierbrauer–Gyárfás [BG87] via a $4$-cap weighting and star-layer extension, we give an exception-free refutation of Conjectures 1 and 2 for **every** $t \ge 4$ and **every** $n \ge 2$ (including $n \equiv 0 \pmod 3$, where the uniform $AG(2,3)$ blow-up fails to refute $n = 3$) and of the $t = 4$ remark for $n = 2$ and every $n \ge 4$, and record the corresponding prime-power bound via [BG87] plus Lemma 2.1 (Section 2).
2. We prove that no linear threshold $k = O(\Sigma)$ for $R(P_{2n_1}, \dots, P_{2n_t}, P_k) = k + \Sigma$ can hold uniformly in the number of short paths $t$: we construct explicit $P_{2n}$-free $t$-colorings of $K_{a, \Sigma + 1}$ with $a = \Sigma \lfloor (t - 2)/2 \rfloor$, proving that $R(P_{2n}, \dots, P_{2n}, P_k) = k + \Sigma$ fails all the way up to $k = \Sigma \lfloor (t - 2)/2 \rfloor + 1$ for every $t \ge 6$ and $n \ge 2$. Thus any uniform threshold must grow at least as $\Omega(t\Sigma)$, which is $\Omega(\Sigma^2)$ when $n$ is bounded and $t$ grows—and for $P_4$'s ($n = 2$), pins the exact threshold $k_0(t)$ to $\Theta(t^2)$ within a factor of $2$ (Section 3).
3. For $t = 2$ short paths (three colors total), combining [KD19, arXiv v1, Theorem 1] with [PS17, Corollary 1.3] already gives a linear threshold $8(\Sigma + 1)$ in the symmetric bipartite regimes (FS1)–(FS2); applying the color-merging reduction of Faudree–Schelp [FS75a] and Khoeini–Dzido [KD19] to the **asymmetric** complete bipartite host $K_{m_1, m_2}$ of [FS75b] with Pokrovskiy–Sudakov [PS17, Theorem 1.2] extends this to the asymmetric regimes (FS3)–(FS5) (odd-even with $s \ge m - 1$ and both paths odd), establishing $R(P_k, P_{n_1}, P_{n_2}) = R(C_{\ge k}, P_{n_1}, P_{n_2}) = k + \lfloor n_1/2 \rfloor + \lfloor n_2/2 \rfloor - 2$ above an explicit **linear** threshold $k \ge K(n_1, n_2) \le 8\Sigma + 14$ for **all** integers $n_1, n_2 \ge 2$ regardless of parity (Section 4).

---

## 2. Complete Refutation of Omidi–Raeisi Conjectures 1 and 2 for All $t \ge 4$

We begin with the elementary star-extension lemma used to add colors to a path-free coloring (the same mechanism underlies [Bie09, Proposition 10] and [OmRa11, Lemma 4.2]).

### Lemma 2.1 (Star-Layer Extension)
Suppose $K_N$ admits a $t_0$-edge-coloring containing no monochromatic $P_{2n}$ in colors $1, \dots, t_0$. Then for every integer $t \ge t_0$, $K_{N + (t - t_0)(n - 1)}$ admits a $t$-edge-coloring containing no monochromatic $P_{2n}$ in colors $1, \dots, t$. Consequently,
$$R_t(P_{2n}) \ge R_{t_0}(P_{2n}) + (t - t_0)(n - 1).$$

*Proof.* Take a $t_0$-edge-colored complete graph on a vertex set $V_0$ of order $N$ avoiding monochromatic $P_{2n}$. Adjoin $t - t_0$ pairwise disjoint vertex sets $V_{t_0 + 1}, \dots, V_t$ (disjoint from $V_0$), each of size $n - 1$. For each $c \in \{t_0 + 1, \dots, t\}$, assign color $c$ to every edge with both endpoints in $V_c$ and to every edge with one endpoint in $V_c$ and the other in $V_0 \cup V_{t_0 + 1} \cup \dots \cup V_{c - 1}$.

Every edge inside $V_0$ retains its original color in $\{1, \dots, t_0\}$, so colors $1, \dots, t_0$ have no edges outside $V_0$ and hence no $P_{2n}$. For each $c \in \{t_0 + 1, \dots, t\}$, every edge of color $c$ has at least one endpoint in $V_c$. Therefore, in any path $v_1 v_2 \dots v_L$ of color $c$, no two consecutive vertices can lie outside $V_c$. In particular, at least $\lfloor L/2 \rfloor$ vertices of the path belong to $V_c$, so $\lfloor L/2 \rfloor \le |V_c| = n - 1$, which implies $L \le 2n - 1 < 2n$. $\square$

### Theorem 1 (All-$t$, All-$n$ Refutation of Conjectures 1 and 2 and Prime-Power Blow-Ups)
Let $t \ge 4$ and $n \ge 2$ be integers.

1. **(Exception-free refutation for every $t \ge 4$ and $n \ge 2$.)** Let
   $$N_4(n) = \begin{cases} 6n - 3 & \text{if } n \equiv 2 \pmod 3, \\ 6n - 5 & \text{if } n \equiv 0, 1 \pmod 3. \end{cases}$$
   Then
   $$R_t(P_{2n}) \ge N_4(n) + (t - 4)(n - 1) + 1 = \begin{cases} (t + 2)n - t + 2 & \text{if } n \equiv 2 \pmod 3, \\ (t + 2)n - t & \text{if } n \equiv 0, 1 \pmod 3. \end{cases}$$
   In particular, $R_t(P_{2n})$ strictly exceeds the Conjecture 1 and Conjecture 2 prediction $(t + 1)n - (t - 1)$ for **every** $t \ge 4$ and **every** $n \ge 2$, by at least $n + 1 \ge 3$ when $n \equiv 2 \pmod 3$ and by at least $n - 1 \ge 2$ when $n \equiv 0, 1 \pmod 3$. Moreover, at $t = 4$, the four-color remark $R_4(P_{2n}) \le 5n - 1$ fails at $n = 2$ ($10 > 9$) and for every $n \ge 4$ ($6n - 4 > 5n - 1$).
2. **(Prime-power affine-plane blow-up via [BG87] and factor-of-2 asymptotic gap.)** For every prime power $q \ge 3$ with $q \le t - 1$ and every $n \ge 2$,
   $$R_t(P_{2n}) \ge q^2 \left\lfloor \frac{2n - 1}{q} \right\rfloor + (t - q - 1)(n - 1) + 1 \ge (t + q - 1)n - (q^2 - q + t - 2).$$
   In particular, whenever $t - 1$ is a prime power, $R_t(P_{2n}) \ge 2(t - 1)n - (t^2 - 2t)$, whose ratio to the conjectured $(t + 1)n - (t - 1)$ approaches $\frac{2(t - 1)}{t + 1} \to 2$ as $n, t \to \infty$.

*Proof.*

**Part (1).** We modify the $AG(2, 3)$ blow-up of Bierbrauer and Gyárfás [BG87] with non-uniform bag weights. Consider the affine plane $AG(2, 3)$ on the $9$ points $\mathbb{F}_3^2$. Its $12$ lines partition into $4$ parallel classes $\mathcal{L}_1, \mathcal{L}_2, \mathcal{L}_3, \mathcal{L}_4$, each consisting of $3$ pairwise disjoint lines of size $3$, and every pair of distinct points lies on a unique line.

Let $C = \{(0, 0), (0, 1), (1, 0), (1, 1)\} \subset \mathbb{F}_3^2$. We claim that every line $\ell$ of $AG(2, 3)$ intersects $C$ in at most $2$ points (that is, $C$ is a $4$-cap). Indeed, any line has equation $ax + by = c$ over $\mathbb{F}_3$ with $(a, b) \ne (0, 0)$. If $a = 0$, then $y = b^{-1}c$ is fixed and $x \in \{0, 1\}$ gives at most $2$ points in $C$. If $b = 0$, then $x = a^{-1}c$ is fixed and $y \in \{0, 1\}$ gives at most $2$ points in $C$. If $a \ne 0$ and $b \ne 0$, then each choice of $x \in \{0, 1\}$ determines a unique $y = b^{-1}(c - ax) \in \mathbb{F}_3$, again yielding at most $2$ points in $C$.

Write $2n - 1 = 3q + r$ with $q = \lfloor (2n - 1)/3 \rfloor \ge 1$ and $r \in \{0, 1, 2\}$. Assign positive integer bag sizes $w(p)$ to the $9$ points $p \in \mathbb{F}_3^2$ as follows:
- If $r = 0$ (equivalently $n \equiv 2 \pmod 3$): set $w(p) = q$ for all $p \in \mathbb{F}_3^2$. Then $\sum_p w(p) = 9q = 3(2n - 1) = 6n - 3$, and every line $\ell$ has weight $\sum_{p \in \ell} w(p) = 3q = 2n - 1$.
- If $r = 1$ (equivalently $n \equiv 1 \pmod 3$): set $w(0, 0) = q + 1$ and $w(p) = q$ for $p \ne (0, 0)$. Then $\sum_p w(p) = 9q + 1 = 3(2n - 2) + 1 = 6n - 5$, and every line $\ell$ has weight at most $3q + 1 = 2n - 1$.
- If $r = 2$ (equivalently $n \equiv 0 \pmod 3$): set $w(p) = q + 1$ for $p \in C$ and $w(p) = q$ for $p \notin C$. Then $\sum_p w(p) = 9q + 4 = 3(2n - 3) + 4 = 6n - 5$. Since $|\ell \cap C| \le 2$ for every line $\ell$, every line has weight at most $3q + 2 = 2n - 1$.

Now construct a complete graph on $N_4(n) = \sum_{p \in \mathbb{F}_3^2} w(p)$ vertices partitioned into disjoint bags $\{W_p : p \in \mathbb{F}_3^2\}$ with $|W_p| = w(p)$. Color every edge between distinct bags $W_p$ and $W_{p'}$ with the index $c \in \{1, 2, 3, 4\}$ of the unique parallel class $\mathcal{L}_c$ containing the line through $p$ and $p'$. Color every edge within a single bag $W_p$ with color $1$.

For each color $c \in \{1, 2, 3, 4\}$, every edge of color $c$ has both endpoints in $\bigcup_{p \in \ell} W_p$ for some line $\ell \in \mathcal{L}_c$. Because the lines in $\mathcal{L}_c$ are pairwise disjoint, every connected component of color $c$ is contained in $\bigcup_{p \in \ell} W_p$ for a single line $\ell \in \mathcal{L}_c$, and therefore has at most $\sum_{p \in \ell} w(p) \le 2n - 1$ vertices. Thus no color contains $P_{2n}$, proving $R_4(P_{2n}) \ge N_4(n) + 1$.

Applying Lemma 2.1 with $t_0 = 4$ gives $R_t(P_{2n}) \ge N_4(n) + (t - 4)(n - 1) + 1$ for all $t \ge 4$. Subtracting the Conjecture 1 and Conjecture 2 formula $2n + (t - 1)(n - 1) = (t + 1)n - (t - 1)$ yields:
- for $n \equiv 2 \pmod 3$: $[(t + 2)n - t + 2] - [(t + 1)n - (t - 1)] = n + 1 \ge 3$ (since $n \ge 2$);
- for $n \equiv 0, 1 \pmod 3$: $[(t + 2)n - t] - [(t + 1)n - (t - 1)] = n - 1 \ge 2$ (since $n \ge 3$ whenever $n \not\equiv 2 \pmod 3$).

At $t = 4$, the remark's upper bound is $r + 2 = (5n - 3) + 2 = 5n - 1$. At $n = 2$, $R_4(P_4) \ge 6(2) - 2 = 10 > 9$; for $n \ge 4$, $R_4(P_{2n}) \ge 6n - 4 > 5n - 1$ because $n - 3 \ge 1$.

**Part (2).** For any prime power $q \ge 3$ with $q \le t - 1$, we use the affine-plane blow-up of Bierbrauer and Gyárfás [BG87] (see also [KS19, §6]). Let $AG(2, q)$ be the affine plane over $\mathbb{F}_q$ on $q^2$ points, whose lines partition into $q + 1$ parallel classes of $q$ lines of size $q$. Replace each point by a bag of size $s = \lfloor (2n - 1)/q \rfloor$, color inter-bag edges by the unique parallel class $c \in \{1, \dots, q + 1\}$ of the line joining their points, and color intra-bag edges by color $1$. Each connected component of any color $c \in \{1, \dots, q + 1\}$ is contained in a single blown-up line of size $qs \le 2n - 1 < 2n$, so no monochromatic $P_{2n}$ occurs on $q^2 s$ vertices. (If $2n - 1 < q$, then $s = 0$ and the bound $R_{q+1}(P_{2n}) \ge 1$ holds trivially.) Applying Lemma 2.1 with $t_0 = q + 1$ yields
$$R_t(P_{2n}) \ge q^2 \left\lfloor \frac{2n - 1}{q} \right\rfloor + (t - q - 1)(n - 1) + 1.$$
Using $\lfloor (2n - 1)/q \rfloor \ge (2n - q)/q$, we obtain
$$q^2 \left\lfloor \frac{2n - 1}{q} \right\rfloor + (t - q - 1)(n - 1) + 1 \ge q(2n - q) + (t - q - 1)(n - 1) + 1 = (t + q - 1)n - (q^2 - q + t - 2).$$
Setting $q = t - 1$ gives $2(t - 1)n - (t^2 - 2t)$. $\square$

---

## 3. Quadratic Barrier in the Number of Colors for the Off-Diagonal Threshold

The diagonal refutation in Section 2 leaves open a fundamental question: for $t$ short even paths $P_{2n_1}, \dots, P_{2n_t}$ and one long path $P_k$, Bielak [Bie09] and Omidi–Raeisi [OmRa11] proved that $R(P_{2n_1}, \dots, P_{2n_t}, P_k) = k + \Sigma$ ($\Sigma = \sum_{i=1}^t (n_i - 1)$) holds once $k$ exceeds a **quadratic** threshold in $\Sigma$ ($k \ge \Sigma^2 + \Sigma + 2$). Could that threshold be reduced to a linear threshold $k = O(\Sigma)$ uniformly in the number of colors $t$?

We prove that the answer is **no** once $t \ge 6$: any uniform threshold must grow at least as $\Omega(t\Sigma)$, which is $\Omega(\Sigma^2)$ whenever $n$ is bounded and $t$ grows. In particular, for $P_4$'s ($n = 2$, $\Sigma = t$), we pin the exact threshold $k_0(t)$ to $\Theta(t^2)$ within an asymptotic factor of $2$. (For fixed $t$ with growing $n$, the lower bound of Theorem 2 is linear in $\Sigma$.)

### Lemma 3.1 (Explicit $P_4$-Free $t$-Edge-Coloring of $K_{a, t + 1}$)
For every integer $t \ge 5$, let $s = \lfloor (t - 2)/2 \rfloor$ and $a = t s = t\lfloor (t - 2)/2 \rfloor$. There exists an explicit $t$-edge-coloring of the complete bipartite graph $K_{a, t + 1}$ such that every color class is a vertex-disjoint union of stars (and therefore contains no $P_4$).

*Proof.* Identify the right part of $K_{a, t + 1}$ with $B = \mathbb{Z}_{t + 1} = \{0, 1, \dots, t\}$ and the color set with $C = \{0, 1, \dots, t - 1\} \subset \mathbb{Z}_{t + 1}$. For each color $c \in C$, define its $3$-element reserved block
$$B_c = \{c,\; c + 1,\; c + 2\} \pmod{t + 1}.$$

**Claim (Closed-form cyclic matching).** *For every $i \in C$ and every pair of distinct vertices $u, v \in B \setminus B_i$, there exists a bijection $f_{i, u, v} : C \setminus \{i\} \to B \setminus \{u, v\}$ such that $f_{i, u, v}(c) \in B_c$ for all $c \in C \setminus \{i\}$.*

*Proof of Claim.* For each $x \in \mathbb{Z}_{t + 1}$, define its cyclic offset from $i + 1$ by
$$\operatorname{pos}(x) = (x - (i + 1)) \bmod (t + 1) \in \{0, 1, \dots, t\}.$$
Then $\operatorname{pos}(B_i) = \{t, 0, 1\}$ and $\operatorname{pos}(i) = t$. Since $u, v \in B \setminus B_i$ are distinct, after relabeling if necessary we have
$$2 \le p_u < p_v \le t - 1, \qquad \text{where } p_u = \operatorname{pos}(u),\; p_v = \operatorname{pos}(v).$$
Moreover, since $i \in \{0, \dots, t - 1\}$, the unique missing source index $t \in \mathbb{Z}_{t + 1} \setminus C$ has offset
$$p_t := \operatorname{pos}(t) = t - 1 - i \in \{0, 1, \dots, t - 1\}.$$
Let $S_0 < S_1 < \dots < S_{t - 2}$ be the elements of $\{0, \dots, t - 1\} \setminus \{p_t\}$ in increasing order, and let $T_0 < T_1 < \dots < T_{t - 2}$ be the elements of $\{0, \dots, t\} \setminus \{p_u, p_v\}$ in increasing order. Directly from the definitions, for every $r \in \{0, 1, \dots, t - 2\}$,
$$S_r = r + \mathbf{1}_{r \ge p_t} \in \{r,\; r + 1\}, \qquad T_r = r + \mathbf{1}_{r \ge p_u} + \mathbf{1}_{r + 1 \ge p_v} \in \{r,\; r + 1,\; r + 2\}.$$
(Indeed, for $r < p_u$ we have $r + 1 \le p_u < p_v$ so $T_r = r$; for $p_u \le r < p_v - 1$ we have $T_r = r + 1$; and for $r \ge p_v - 1$ we have $r \ge p_u$ and $r + 1 \ge p_v$ so $T_r = r + 2$, with $T_{t - 2} = t$ since $p_v \le t - 1$.)

Write $c_r = (i + 1 + S_r) \bmod (t + 1)$ for $0 \le r \le t - 2$, so $\{c_0, \dots, c_{t - 2}\} = C \setminus \{i\}$, and write $b_r = (i + 1 + T_r) \bmod (t + 1)$, so $\{b_0, \dots, b_{t - 2}\} = B \setminus \{u, v\}$. We define $f_{i, u, v}$ in two cases:

- **Case 1 ($p_t \ge p_u$).** Set $f_{i, u, v}(c_r) = b_r$ for all $0 \le r \le t - 2$. Then
  $$f_{i, u, v}(c_r) - c_r \equiv T_r - S_r \pmod{t + 1}.$$
  Since $T_r \le r + 2$ and $S_r \ge r$, we have $T_r - S_r \le 2$. For the lower bound: if $r < p_t$, then $S_r = r \le T_r$; if $r \ge p_t$, then $r \ge p_t \ge p_u$, so $T_r \ge r + 1 = S_r$. Thus $T_r - S_r \in \{0, 1, 2\}$, so $f_{i, u, v}(c_r) \in B_{c_r}$.
- **Case 2 ($p_t < p_u$).** Set $f_{i, u, v}(c_r) = b_{(r + 1) \bmod (t - 1)}$ for all $0 \le r \le t - 2$.
  - For $0 \le r \le t - 3$: if $r < p_t$, then $S_r = r$ and $r + 1 \le p_t \le p_u - 1 < p_u$, which also implies $r + 2 \le p_u < p_v$; hence $T_{r + 1} = r + 1$ and $T_{r + 1} - S_r = 1 \in \{0, 1, 2\}$. If $r \ge p_t$, then $S_r = r + 1$ while $T_{r + 1} \in \{r + 1, r + 2, r + 3\}$, so $T_{r + 1} - S_r \in \{0, 1, 2\}$.
  - For $r = t - 2$: since $p_t < p_u \le t - 2$, we have $r = t - 2 > p_t$, so $S_{t - 2} = t - 1$. Since $p_u \ge 2$, we have $T_0 = 0$. Therefore
    $$f_{i, u, v}(c_{t - 2}) - c_{t - 2} \equiv T_0 - S_{t - 2} = -(t - 1) \equiv 2 \pmod{t + 1},$$
    so $f_{i, u, v}(c_{t - 2}) \in B_{c_{t - 2}}$.

In both cases, $f_{i, u, v}$ is a bijection $C \setminus \{i\} \to B \setminus \{u, v\}$ satisfying $f_{i, u, v}(c) \in B_c$ for all $c \ne i$, proving the Claim. $\blacksquare$

Now construct the left part $A = \bigsqcup_{i = 0}^{t - 1} A_i$ with $|A_i| = s = \lfloor (t - 2)/2 \rfloor$ (so $|A| = t s = a$). For each $i \in C$, the complement $B \setminus B_i$ has size $t - 2$, so we choose $s$ pairwise disjoint $2$-element subsets $\{u_{i, m}, v_{i, m}\} \subseteq B \setminus B_i$ ($1 \le m \le s$), namely
$$u_{i, m} = (i + 1 + 2m) \bmod (t + 1), \qquad v_{i, m} = (i + 2 + 2m) \bmod (t + 1) \qquad (1 \le m \le s).$$
Label the $s$ vertices of $A_i$ as $x_{i, 1}, \dots, x_{i, s}$. For each vertex $x = x_{i, m} \in A_i$, color its $t + 1$ incident edges to $B$ by:
- assigning color $i$ to the two edges $x u_{i, m}$ and $x v_{i, m}$;
- assigning color $c$ to the single edge $x\, f_{i, u_{i, m}, v_{i, m}}(c)$ for each $c \in C \setminus \{i\}$.

Because $f_{i, u_{i, m}, v_{i, m}}$ is a bijection onto $B \setminus \{u_{i, m}, v_{i, m}\}$, every edge of $K_{A, B}$ receives exactly one color in $C$.

Fix any color $c \in C$, and consider the spanning subgraph $G_c$ of $K_{A, B}$ formed by edges of color $c$:
1. Every edge of $G_c$ incident to $A_c$ joins $x_{c, m}$ to $\{u_{c, m}, v_{c, m}\} \subseteq B \setminus B_c$. Because the pairs $\{u_{c, m}, v_{c, m}\}$ ($1 \le m \le s$) are pairwise disjoint, the edges of $G_c$ incident to $A_c$ form $s$ vertex-disjoint copies of $K_{1, 2}$ inside $A_c \times (B \setminus B_c)$.
2. Every vertex $x \in A \setminus A_c$ has degree exactly $1$ in $G_c$, and its unique neighbor in $G_c$ lies in $B_c$. Hence the edges of $G_c$ incident to $A \setminus A_c$ form a vertex-disjoint union of stars centered in $B_c$ with leaves in $A \setminus A_c$.

Because $A_c \cap (A \setminus A_c) = \emptyset$ and $(B \setminus B_c) \cap B_c = \emptyset$, these two collections of stars are vertex-disjoint. Thus $G_c$ is a vertex-disjoint union of stars, so it contains no $P_4$. $\square$

### Theorem 2 (Quadratic Off-Diagonal Barrier for $P_{2n}$ and Exact Order of $k_0(t)$)
For every integer $t \ge 6$, every integer $n \ge 2$, and every integer $k$ satisfying
$$t(n - 1) + 2 \le k \le t(n - 1)\left\lfloor \frac{t - 2}{2} \right\rfloor + 1,$$
we have
$$R(\underbrace{P_{2n}, \dots, P_{2n}}_{t},\; P_k) \ge k + t(n - 1) + 1.$$

*Proof.* Set $\Sigma = t(n - 1)$. Take the $t$-edge-coloring of $K_{A, B}$ from Lemma 3.1, where $|A| = t\lfloor (t - 2)/2 \rfloor$ and $B = \mathbb{Z}_{t + 1}$. Perform an asymmetric blow-up of $K_{A, B}$ into a complete bipartite graph $K_{A^*, B^*}$ as follows:
- Replace each vertex $x \in A$ by a bag $X_x$ of size $n - 1$, giving $|A^*| = (n - 1)|A| = \Sigma \lfloor (t - 2)/2 \rfloor$.
- Replace the $t + 1$ vertices $0, 1, \dots, t$ of $B$ by disjoint bags $D_0, D_1, \dots, D_t$ of sizes
  $$|D_0| = \left\lfloor \frac{n}{2} \right\rfloor, \qquad |D_1| = \left\lceil \frac{n}{2} \right\rceil, \qquad |D_2| = \dots = |D_t| = n - 1.$$
  Since $n \ge 2$, every bag satisfies $1 \le |D_j| \le n - 1$, and the total size of $B^*$ is
  $$|B^*| = \left\lfloor \frac{n}{2} \right\rfloor + \left\lceil \frac{n}{2} \right\rceil + (t - 1)(n - 1) = n + (t - 1)(n - 1) = t(n - 1) + 1 = \Sigma + 1.$$
- Give every edge between $X_x$ and $D_j$ the color of $xj$ in the coloring of Lemma 3.1.

We verify that every color class $G_c^*$ ($c \in \{0, \dots, t - 1\}$) in $K_{A^*, B^*}$ contains no $P_{2n}$. By Lemma 3.1, every connected component of $G_c$ in $K_{A, B}$ is a star: either centered at some $x \in A_c$ (which blows up to a complete bipartite component whose $A^*$-side is $X_x$, of size $n - 1$), or centered at some $j \in B_c$ (which blows up to a complete bipartite component whose $B^*$-side is $D_j$, of size at most $n - 1$). In any bipartite graph with one part of size at most $n - 1$, every simple path alternates between the two parts and therefore contains at most $2(n - 1) + 1 = 2n - 1$ vertices. Thus no color $c \in \{0, \dots, t - 1\}$ contains $P_{2n}$.

Now let $k$ satisfy $\Sigma + 2 \le k \le \Sigma \lfloor (t - 2)/2 \rfloor + 1$ (this range is nonempty because $t \ge 6$ gives $\lfloor (t - 2)/2 \rfloor \ge 2$, hence $\Sigma \lfloor (t - 2)/2 \rfloor \ge 2\Sigma \ge \Sigma + 1$ since $\Sigma \ge 6$). Choose any subset $A' \subseteq A^*$ of size $k - 1 \le |A^*|$, and form the complete graph on $V = A' \sqcup B^*$, which has order
$$|V| = (k - 1) + (\Sigma + 1) = k + \Sigma = k + t(n - 1).$$
Color the edges between $A'$ and $B^*$ by restricting the $t$-coloring of $K_{A^*, B^*}$ (using colors $0, \dots, t - 1$), and color every edge inside $A'$ and every edge inside $B^*$ with color $t$. Since colors $0, \dots, t - 1$ are subgraphs of $G_0^*, \dots, G_{t-1}^*$, none contains $P_{2n}$. Color $t$ is the disjoint union $K_{k - 1} \sqcup K_{\Sigma + 1}$. Because $k \ge \Sigma + 2$, both components have order at most $k - 1$, so color $t$ contains no $P_k$. Hence $R(P_{2n}, \dots, P_{2n}, P_k) \ge k + t(n - 1) + 1$. $\square$

### Corollary 3.2 (Exact Quadratic Order of the $P_4$-Versus-$P_k$ Threshold)
For $t \ge 6$, let $k_0(t)$ denote the least integer $k_0 \ge 4$ such that $R(\underbrace{P_4, \dots, P_4}_t, P_k) = k + t$ for all $k \ge k_0$. Then
$$t\left\lfloor \frac{t - 2}{2} \right\rfloor + 2 \le k_0(t) \le t^2 + t + 2.$$

*Proof.* The lower bound follows immediately from Theorem 2 with $n = 2$ (where $\Sigma = t$). For the upper bound, Bielak [Bie09, Theorem 11(i)] proves $R(P_k, P_4, \dots, P_4) = k + t$ whenever $k > \max\{(t + 1)^2 - t,\; t + 2\} = t^2 + t + 1$, i.e., for all integers $k \ge t^2 + t + 2$. $\square$

---

## 4. Explicit Linear Threshold for Three Colors Across All Parities

While Theorem 2 rules out a uniform linear threshold $k = O(\Sigma)$ as the number of short paths $t$ grows, we now show that for $t = 2$ short paths (three colors total), an explicit **linear** threshold $k = O(\Sigma)$ holds across **all** parities and length ratios of $n_1, n_2 \ge 2$, even with $P_k$ strengthened to $C_{\ge k}$.

We invoke two published theorems:

1. **Bipartite Path Ramsey Theorem (Faudree–Schelp [FS75b]; see also Gyárfás–Lehel [GL73] and Khoeini–Dzido [KD19, arXiv v1, Theorem 10]).** Let $s, m \ge 1$ be integers. Every $2$-edge-coloring (red/blue) of the complete bipartite graph $K_{m_1, m_2}$ contains a red $P_{n_1}$ or a blue $P_{n_2}$ in each of the following cases (ordered with $m_1 \le m_2$):
   - **(FS1)** $n_1 = 2s,\; n_2 = 2m$: $(m_1, m_2) = (s + m - 1,\; s + m - 1)$;
   - **(FS2)** $n_1 = 2s + 1,\; n_2 = 2m$ with $s < m - 1$: $(m_1, m_2) = (s + m - 1,\; s + m - 1)$;
   - **(FS3)** $n_1 = 2s + 1,\; n_2 = 2m$ with $s \ge m - 1$: $(m_1, m_2) = (s + m - 1,\; s + m)$;
   - **(FS4)** $n_1 = 2s + 1,\; n_2 = 2m + 1$ with $s \ne m$: $(m_1, m_2) = (s + m - 1,\; s + m)$;
   - **(FS5)** $n_1 = 2s + 1,\; n_2 = 2s + 1$: $(m_1, m_2) = (2s - 1,\; 2s + 1)$.

   Observe that in **all five cases**, the smaller part has the identical size
   $$m_1 = s + m - 1 = \left\lfloor \frac{n_1}{2} \right\rfloor + \left\lfloor \frac{n_2}{2} \right\rfloor - 1 = \Sigma + 1,$$
   while the larger part satisfies $m_2 \in \{\Sigma + 1,\; \Sigma + 2,\; \Sigma + 3\}$.

2. **Ramsey Goodness of Long Cycles versus Complete Multipartite Graphs (Pokrovskiy–Sudakov [PS17, Theorem 1.2]).** For all positive integers $m_1 \le m_2$ and every integer $k \ge 3m_2 + 5m_1$,
   $$R(C_{\ge k}, K_{m_1, m_2}) = k + m_1 - 1.$$

### Theorem 3 (Explicit Linear Threshold for All Three-Color Path Ramsey Numbers)
Let $n_1, n_2 \ge 2$ be arbitrary integers, and set $s = \lfloor n_1/2 \rfloor \ge 1$, $m = \lfloor n_2/2 \rfloor \ge 1$, and $\Sigma = s + m - 2 \ge 0$. Define the explicit linear threshold
$$K(n_1, n_2) = \begin{cases}
8\Sigma + 8 & \text{if } n_1, n_2 \text{ are both even, or } (n_1 = 2s + 1,\; n_2 = 2m,\; s < m - 1), \\
            & \text{or } (n_1 = 2s,\; n_2 = 2m + 1,\; m < s - 1), \\[4pt]
8\Sigma + 11 & \text{if } (n_1 = 2s + 1,\; n_2 = 2m,\; s \ge m - 1), \text{ or } (n_1 = 2s,\; n_2 = 2m + 1,\; m \ge s - 1), \\
             & \text{or } n_1, n_2 \text{ are both odd with } n_1 \ne n_2, \\[4pt]
8\Sigma + 14 & \text{if } n_1 = n_2 \text{ is odd.}
\end{cases}$$
Then for every integer $k \ge K(n_1, n_2)$ (and in particular for every $k \ge 8\Sigma + 14$),
$$R(P_k, P_{n_1}, P_{n_2}) = R(C_{\ge k}, P_{n_1}, P_{n_2}) = k + \left\lfloor \frac{n_1}{2} \right\rfloor + \left\lfloor \frac{n_2}{2} \right\rfloor - 2 = k + \Sigma.$$

*Proof.*

**Lower bound.** Let $N = k + \Sigma - 1 = (k - 1) + (s - 1) + (m - 1)$. Partition $V(K_N) = U \sqcup W_1 \sqcup W_2$ with $|U| = k - 1$, $|W_1| = s - 1$, and $|W_2| = m - 1$. Color all edges inside $U$ and all edges inside $W_1 \cup W_2$ with color $1$; color all edges between $W_1$ and $U$ with color $2$; and color all edges between $W_2$ and $U$ with color $3$.

Since $k \ge K(n_1, n_2) \ge 8\Sigma + 8 > \Sigma$, the two connected components of color $1$ have orders $|U| = k - 1 < k$ and $|W_1 \cup W_2| = \Sigma < k$, so color $1$ contains no $P_k$ (and hence no $C_{\ge k}$). Color $2$ is the complete bipartite graph $K_{s - 1, k - 1}$ (plus isolated vertices): if $s = 1$, color $2$ is edgeless and contains no $P_{n_1}$ ($n_1 \ge 2$); if $s \ge 2$, every simple path in $K_{s - 1, k - 1}$ contains at most $2(s - 1) + 1 = 2s - 1 < n_1$ vertices, so color $2$ contains no $P_{n_1}$. Symmetrically, color $3$ contains no $P_{n_2}$. Therefore $R(C_{\ge k}, P_{n_1}, P_{n_2}) \ge R(P_k, P_{n_1}, P_{n_2}) \ge k + \Sigma$.

**Upper bound.** By symmetry in $(n_1, n_2)$ and the Faudree–Schelp bipartite path Ramsey theorem (FS1)–(FS5), there is a pair $(m_1, m_2)$ with $m_1 = \Sigma + 1 \le m_2$ such that every $2$-edge-coloring of $K_{m_1, m_2}$ contains a color-$2$ $P_{n_1}$ or a color-$3$ $P_{n_2}$, where:
- $m_2 = \Sigma + 1$ in the $8\Sigma + 8$ cases, giving $3m_2 + 5m_1 = 8\Sigma + 8$;
- $m_2 = \Sigma + 2$ in the $8\Sigma + 11$ cases, giving $3m_2 + 5m_1 = 8\Sigma + 11$;
- $m_2 = \Sigma + 3$ in the $8\Sigma + 14$ case, giving $3m_2 + 5m_1 = 8\Sigma + 14$.

Thus in every case $k \ge K(n_1, n_2) = 3m_2 + 5m_1$. By Pokrovskiy–Sudakov [PS17, Theorem 1.2],
$$R(C_{\ge k}, K_{m_1, m_2}) = k + m_1 - 1 = k + \Sigma.$$
Now consider any $3$-edge-coloring of $K_{k + \Sigma}$ in colors $\{1, 2, 3\}$. Merge colors $2$ and $3$ into a single auxiliary color (blue), keeping color $1$ as red. Since $k + \Sigma = R(C_{\ge k}, K_{m_1, m_2})$, the complete graph contains either a color-$1$ copy of $C_{\ge k}$ (and hence a color-$1$ $P_k$), or a copy of $K_{m_1, m_2}$ whose edges all belong to colors $2$ and $3$. Restoring the original colors $2$ and $3$ on this $K_{m_1, m_2}$ yields a color-$2$ copy of $P_{n_1}$ or a color-$3$ copy of $P_{n_2}$ by (FS1)–(FS5). Hence
$$R(P_k, P_{n_1}, P_{n_2}) \le R(C_{\ge k}, P_{n_1}, P_{n_2}) \le k + \Sigma,$$
completing the proof. $\square$

### Remark 4.1 (Comparison with Prior Three-Color Thresholds)
Comparing $K(n_1, n_2)$ with all prior explicit bounds for $R(P_k, P_{n_1}, P_{n_2}) = k + \Sigma$:
- **Two even short paths ($n_1 = 2s, n_2 = 2m$):** $K(2s, 2m) = 8\Sigma + 8$ strictly improves Bielak's quadratic threshold $\Sigma^2 + \Sigma + 2$ [Bie09, Theorem 11(i)] for all $\Sigma \ge 8$, Omidi–Raeisi's $\Sigma^2 + 2\Sigma + 3$ [OmRa11, Theorem 4.3] for all $\Sigma \ge 7$, and Faudree–Schelp's $6(n_1 + n_2)^2 = 24(\Sigma + 2)^2$ [FS75a] for all $s, m \ge 1$.
- **One odd, one even short path:** $K(n_1, n_2) \le 8\Sigma + 11$ strictly improves Bielak's $2\Sigma^2 + 3\Sigma + 3$ [Bie09, Theorem 11(ii)] for all $\Sigma \ge 4$ and Omidi–Raeisi's $2\Sigma^2 + 5\Sigma + 5$ [OmRa11, Theorem 4.3] for all $\Sigma \ge 3$.
- **Two odd short paths ($n_1 = 2s + 1, n_2 = 2m + 1$):** Neither Bielak [Bie09, Theorem 11], Omidi–Raeisi [OmRa11, Theorem 4.3], nor Khoeini–Dzido [KD19, arXiv v1, Theorem 8 / Corollary 9] covers this case; the only prior explicit threshold was Faudree–Schelp's $6(n_1 + n_2)^2 = 24(\Sigma + 3)^2$ [FS75a, Theorem 8], which $K(n_1, n_2) \le 8\Sigma + 14$ strictly improves for every $s, m \ge 1$.
- **Relation to Faudree–Schelp [FS75a] and Khoeini–Dzido [KD19]:** Merging two color classes onto a complete bipartite host and invoking [FS75b] already appears in the proof of Faudree–Schelp [FS75a, Theorem 8] (with a quadratic host requirement) and in the symmetric reduction $R(H, G_1, \dots, G_r) \le R(H, K_{b, b})$ of Khoeini–Dzido [KD19, arXiv v1, Theorem 1]. By (FS1) and (FS2), the symmetric host $K_{\Sigma + 1, \Sigma + 1}$ forces $(P_{n_1}, P_{n_2})$ for **all** even-even pairs and all odd-even pairs with $s < m - 1$ (a superset of the three cases treated in [KD19, arXiv v1, Theorem 8 / Corollary 9], which also added $m - 1 < 2s$ in the unequal even-even case). In all of these symmetric (FS1)–(FS2) regimes, combining [KD19, arXiv v1, Theorem 1] directly with [PS17, Corollary 1.3] already yields the linear threshold $8(\Sigma + 1)$. The specific contribution of Theorem 3 is replacing $K_{b, b}$ by the **asymmetric** complete bipartite host $K_{m_1, m_2}$ together with [PS17, Theorem 1.2], which extends the explicit linear threshold to the remaining regimes (FS3)–(FS5)—odd-even with $s \ge m - 1$ and both paths odd—covering every pair $n_1, n_2 \ge 2$ uniformly for both $R(P_k, P_{n_1}, P_{n_2})$ and $R(C_{\ge k}, P_{n_1}, P_{n_2})$.
- **Linear order optimality:** Up to a constant factor, linear growth $\Theta(\Sigma)$ is necessary for $R(P_k, P_{n_1}, P_{n_2}) = k + \Sigma$: assuming $n_1 \ge n_2 \ge 2$, monotonicity and [GG67] give $R(P_k, P_{n_1}, P_{n_2}) \ge R(P_{n_1}, P_{n_2}) = n_1 + \lfloor n_2/2 \rfloor - 1 > k + \lfloor n_1/2 \rfloor + \lfloor n_2/2 \rfloor - 2$ whenever $k \le \lceil n_1/2 \rceil$ (and $\lceil n_1/2 \rceil \ge \lceil (\Sigma + 2)/4 \rceil = \Omega(\Sigma)$).

---

## 5. Computational Verification Scope

The self-contained Python script `src/verify_omidi_raeisi.py` (invoked by `./verify.sh`, using exact integer arithmetic only, with no floating-point operations and no `assert` statements) performs three finite sanity and witness checks supporting the proofs above:

1. **Pass 1 (Theorem 1 constructions):** Verifies the $4$-cap property of $C \subset AG(2, 3)$ across all $12$ lines; explicitly constructs the $t$-colored $K_{N_t(n)}$ witnesses for all $4 \le t \le 10$ and $2 \le n \le 8$, checking color validity, component-order and vertex-cover path bounds (plus exact DFS longest-path verification on small instances with $N \le 18$), and confirming strict refutation of Conjectures 1 and 2 (and of the $t = 4$ remark at $n = 2$ and $4 \le n \le 8$); and constructs $AG(2, q)$ explicitly over $\mathbb{F}_q$ for all prime powers $q \in \{3, 4, 5, 7, 8, 9\}$, verifying parallel-class partition axioms and the closed-form lower bound.
2. **Pass 2 (Lemma 3.1 and Theorem 2 constructions):** Explicitly verifies the closed-form bijection $f_{i, u, v}$ across **all** $i \in \{0, \dots, t - 1\}$ and **all** distinct pairs $\{u, v\} \subseteq B \setminus B_i$ for $5 \le t \le 15$; builds the $t$-coloring of $K_{a, t + 1}$ for every $5 \le t \le 25$, verifying bijectivity, $f_{i, u, v}(c) \in B_c$, and the star-forest (strictly $P_4$-free) property on every color class; and builds the blown-up $(t + 1)$-colorings of $K_{k + t(n - 1)}$ for $6 \le t \le 12$, $2 \le n \le 4$, and endpoint values of $k$, checking color-$t$ component sizes and bipartite smaller-part sizes (plus exact DFS longest-path verification at $t = 6, n = 2, k \in \{8, 13\}$).
3. **Pass 3 (Theorem 3 finite witnesses and threshold comparisons):** Exhaustively checks all $2^{m_1 m_2}$ two-colorings of $K_{m_1, m_2}$ for representative small instances of all five Faudree–Schelp cases (FS1)–(FS5) together with tightness witnesses; explicitly builds the $3$-color lower-bound colorings of $K_{k + \Sigma - 1}$ for $2 \le n_1, n_2 \le 5$ at $k = K(n_1, n_2)$ (checking edge completeness, color-$1$ component orders, and color-$2$/$3$ bipartite smaller-part sizes, plus exact DFS on $(n_1, n_2) = (2, 2)$) and verifies the partition arithmetic for $2 \le n_1, n_2 \le 10$; and verifies all integer threshold comparisons of Remark 4.1 over $2 \le n_1, n_2 \le 50$.

All infinite statements in Theorems 1–3 and Corollary 3.2 are proved analytically in Sections 2–4; the verification script checks finite instances and exact integer identities rather than replacing the general proofs.

---

## References

- **[BG87]** J. Bierbrauer and A. Gyárfás, *On $(n, k)$-colorings of complete graphs*, Congressus Numerantium **58** (1987), 127–139.
- **[Bie09]** H. Bielak, *Multicolor Ramsey numbers for some paths and cycles*, Discussiones Mathematicae Graph Theory **29** (2009), 209–218.
- **[FS75a]** R. J. Faudree and R. H. Schelp, *Path Ramsey numbers in multicolorings*, Journal of Combinatorial Theory, Series B **19** (1975), 150–160.
- **[FS75b]** R. J. Faudree and R. H. Schelp, *Path-path Ramsey-type numbers for the complete bipartite graph*, Journal of Combinatorial Theory, Series B **19** (1975), no. 2, 161–173.
- **[FL07]** A. Figaj and T. Łuczak, *The Ramsey number for a triple of long even cycles*, Journal of Combinatorial Theory, Series B **97** (2007), 584–596.
- **[GG67]** L. Gerencsér and A. Gyárfás, *On Ramsey-type problems*, Annales Universitatis Scientiarum Budapestinensis de Rolando Eötvös Nominatae, Sectio Mathematica **10** (1967), 167–170.
- **[GL73]** A. Gyárfás and J. Lehel, *A Ramsey-type problem in directed and bipartite graphs*, Periodica Mathematica Hungarica **3** (1973), 299–304.
- **[GRSS07]** A. Gyárfás, M. Ruszinkó, G. N. Sárközy, and E. Szemerédi, *Three-color Ramsey numbers for paths*, Combinatorica **27** (2007), no. 1, 35–69.
- **[Ir74]** R. W. Irving, *Generalised Ramsey numbers for small graphs*, Discrete Mathematics **9** (1974), 251–264.
- **[KD19]** F. Khoeini and T. Dzido, *On some three color Ramsey numbers for paths, cycles, stripes and stars*, Graphs and Combinatorics **35** (2019), 559–567 (`arXiv:1707.06955v1`; theorem numbers cited from arXiv v1).
- **[KS19]** C. Knierim and P. Su, *Improved bounds on the multicolor Ramsey numbers of paths and even cycles*, Electronic Journal of Combinatorics **26**(1) (2019), #P1.26 (`arXiv:1801.04128`).
- **[OmRa11]** G. R. Omidi and G. Raeisi, *On multicolor Ramsey number of paths versus cycles*, Electronic Journal of Combinatorics **18**(1) (2011), #P24.
- **[PS17]** A. Pokrovskiy and B. Sudakov, *Ramsey goodness of paths*, Journal of Combinatorial Theory, Series B **122** (2017), 384–390 (`arXiv:1512.07874`).
- **[Rad26]** S. P. Radziszowski, *Small Ramsey numbers*, Electronic Journal of Combinatorics, Dynamic Survey DS1, revision #18 (April 24, 2026).
- **[YYFB06]** S. Yongqi, Y. Yuansheng, X. Feng, and L. Bingxi, *New lower bounds on the multicolor Ramsey numbers $R_r(C_{2m})$*, Graphs and Combinatorics **22** (2006), 283–288.
