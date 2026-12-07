# Diagonal Multicolor Ramsey Numbers of Generalized Theta Graphs and Rational Exponents via Symmetric Polynomial Fiber-Colorings

**Author:** Omar  
**Date:** December 4, 2026

## Abstract

We introduce a **symmetric polynomial fiber-coloring** method for diagonal multicolor Ramsey numbers $R_k(H; r)$ of uniform hypergraphs ($r \ge 2$). Given a prime power $q$ and positive integers $a, b$, a uniformly random totally symmetric polynomial map $P = (f_1, \dots, f_a) : (\mathbb{F}_q^b)^r \to \mathbb{F}_q^a$ of bounded block-degree partitions the complete $r$-uniform hypergraph $K_{q^b}^{(r)}$ into $k = q^a$ color classes $E_c = \{e \in \binom{\mathbb{F}_q^b}{r} : P(e) = c\}$. We prove an exact $M$-wise symmetric interpolation lemma over $\mathbb{F}_q$ (valid for all $q \ge 2$ when $r = 2$, and for all $q \ge \binom{2r}{2}$ for general $r \ge 2$), combine it with an explicit Bell-number moment bound and the bounded-complexity Lang–Weil dichotomy of Bukh and Conlon (2018), and apply a simultaneous union bound across all root placements and all $q^a$ fibers.

Our main transfer theorem (**Theorem 1**) proves that for every $r \ge 2$ and every balanced rooted $r$-uniform hypergraph $(F, R)$ of rooted density $\rho(F) = b/a > 0$, there exists $t_0 = t_0(F, R, a, b)$ such that for all sufficiently large $k$,
$$R_k(\mathcal{F}_{t_0};\, r) > 2^{-b} k^{b/a},$$
where $\mathcal{F}_{t_0}$ is the finite family of all unions of $t_0$ distinct labelled copies of $F$ sharing the root set $R$ (and in particular $R_k(F^{(t)}; r) > 2^{-b} k^{b/a}$ for every $t \ge t_0$). Pairing Theorem 1 with elementary Turán-to-Ramsey upper bounds yields four consequences:

1. **Generalized theta graphs (Corollary 2):** For every integer $\ell \ge 2$, there exists $t_0(\ell) \ge 2$ such that $R_k(\theta_{t, \ell}) = \Theta_{t, \ell}(k^{\ell/(\ell - 1)})$ for all $t \ge t_0(\ell)$, recovering the orders already implied by Li–Lih [LL09] ($\ell \in \{2, 3, 5\}$, $t \ge 2$) and Liu–Wang [LW25] ($\ell = 4$, $t \ge 3$) and establishing the first matching diagonal lower bound for every $\ell \ge 6$ (and large $t$).
2. **Finite-family rational Ramsey exponents (Corollary 3):** For every rational number $\gamma > 1$, there exists a finite family $\mathcal{H}_\gamma$ of bipartite graphs such that $R_k(\mathcal{H}_\gamma) = \Theta_\gamma(k^\gamma)$, removing the logarithmic loss of the classical random-relabeling cover [CG75].
3. **Single-graph rational Ramsey exponents (Corollary 4):** Unconditionally from peer-reviewed Turán theorems, $R_k(H_\gamma) = \Theta_\gamma(k^\gamma)$ holds for a single bipartite graph $H_\gamma$ across all rationals $\gamma = b/a > 1$ satisfying either $b \ge (a - 1)^2$ or $b \equiv \pm 1 \pmod a$ (Conlon–Janzer 2022; Kang–Kim–Liu 2021) and all $\gamma = q/(q - p)$ with $q > p^2$ (Jiang–Qiu 2023); combining Theorem 1 with the October 2026 preprint of Conlon, Janzer, Jiang, Kim, Lee, Liu, Longbrake, and Yepremyan (`arXiv:2610.18713`) extends this single-graph realization to every rational $\gamma > 1$ without logarithmic loss.
4. **Complete $r$-partite hypergraphs (Corollary 5):** For every $r \ge 2$ and integers $s_1, \dots, s_{r-1} \ge 1$ with $S = \prod_{i=1}^{r-1} s_i \ge 2$, there exists $t_0$ such that $R_k(K_{s_1, \dots, s_{r-1}, t}^{(r)}; r) = \Theta(k^S)$ for all $t \ge t_0$, extending the Turán theorem of Ma, Yuan, and Zhang (2018) to diagonal multicolor Ramsey numbers across all $S \ge 2$ and complementing the symmetric-form construction of Chen, Liu, Yang, and Ye (September 2026, `arXiv:2510.07997v3`), which establishes the same order with an explicit threshold when $S$ is sufficiently large in terms of $r$.

A companion standard-library-only, zero-float Python verification script independently certifies exact $\mathbb{F}_p$-rank and Lagrange separators for Lemma 1, exhaustive balancedness and overlap-partition inequalities for 36 rooted (hyper)graphs and 170 union patterns for Lemma 2, three explicit finite-field symmetric fiber-colorings on $K_{25}$, $K_{27}$, and $K_9^{(3)}$, and exact integer Bertrand and complexity-bound arithmetic; the asymptotic bounded-versus-at-least-$q/2$ point-count dichotomy of Lemma 4 itself relies on the cited theorem of Bukh and Conlon (2018, Lemma 2.7).

---

## 1. Introduction and Prior Art

For a finite family $\mathcal{H}$ of $r$-uniform hypergraphs ($r \ge 2$) and an integer $k \ge 1$, the **diagonal $k$-color Ramsey number** $R_k(\mathcal{H}; r)$ is the least integer $N$ such that every $k$-coloring of the edges of the complete $r$-uniform hypergraph $K_N^{(r)}$ contains a monochromatic copy of some member $H \in \mathcal{H}$. When $\mathcal{H} = \{H\}$ is a single $r$-graph we write $R_k(H; r)$, and for ordinary graphs ($r = 2$) we write $R_k(\mathcal{H})$ or $R_k(H)$.

When $H$ is bipartite ($r = 2$), or more generally $r$-partite ($r \ge 3$), its extremal (Turán) number $\operatorname{ex}(N, H)$ is $o(N^r)$ by Erdős [Erd64]. Whenever $\operatorname{ex}(N, \mathcal{H}) = O(N^{r - 1/\gamma})$ for some $\gamma > 0$, a one-line pigeonhole argument yields
$$R_k(\mathcal{H};\, r) = O_{\mathcal{H}, r}\!\left(k^\gamma\right) \qquad \text{as } k \to \infty.$$
Matching lower bounds for diagonal multicolor Ramsey numbers $R_k(H; r)$ have historically been far more scarce than Turán lower bounds $\operatorname{ex}(N, H) = \Omega(N^{r - 1/\gamma})$, because a $k$-coloring of $K_N^{(r)}$ must partition **all** $\binom{N}{r}$ edges into $k$ simultaneously $\mathcal{H}$-free hypergraphs: while the classical random-relabeling cover (see the concluding remarks of Chung and Graham [CG75]) automatically converts a matching Turán lower bound into a diagonal Ramsey lower bound of order $(k / \log k)^\gamma$, removing that logarithmic loss requires algebraic or structured colorings.

Prior algebraic and random-algebraic constructions settled several families and related regimes:
- **Complete bipartite graphs:** Chung and Graham [CG75] proved $R_k(K_{2, t+1}) \le t k^2 + k + 2$ with a matching lower bound $t k^2 + 1$ when $t$ and $k$ are powers of the same prime, generalized to graphs and singleton-part hypergraphs by Lazebnik and Mubayi [LM02, Theorem 2], and Alon, Rónyai, and Szabó [ARS99] proved via norm graphs that $R_k(K_{s, t}) = \Theta(k^s)$ for $t \ge (s - 1)! + 1$ (see also Radziszowski [Rad26, §6.6(b),(l),(n)]).
- **Even cycles:** Li and Lih [LL09] proved $R_k(C_{2\ell}) = \Theta(k^{\ell/(\ell - 1)})$ for $\ell \in \{2, 3, 5\}$ (see [Rad26, §6.3.2(g)]).
- **Generalized theta graphs:** Let $\theta_{t, \ell}$ denote the graph consisting of $t$ internally vertex-disjoint paths of length $\ell$ joining two endpoints $u, v$. Faudree and Simonovits [FS83] proved $\operatorname{ex}(N, \theta_{t, \ell}) = O_{t, \ell}(N^{1 + 1/\ell})$ (sharpened in $t$ by Bukh and Tait [BT20]), yielding $R_k(\theta_{t, \ell}) = O_{t, \ell}(k^{\ell/(\ell - 1)})$. Conlon [Con19] established the matching Turán lower bound $\operatorname{ex}(N, \theta_{t, \ell}) = \Omega_\ell(N^{1 + 1/\ell})$ for $t \ge t_0(\ell)$ using Bukh's random algebraic method [Buk15]. For diagonal multicolor Ramsey numbers, since $C_{2\ell} \subseteq \theta_{t, \ell}$ ($t \ge 2$) and $\theta_{3, 4} \subseteq \theta_{t, 4}$ ($t \ge 3$), Li and Lih [LL09] already yield $R_k(\theta_{t, \ell}) = \Theta(k^{\ell/(\ell - 1)})$ for $\ell \in \{2, 3, 5\}$ and all $t \ge 2$, and Liu and Wang [LW25] (recorded in [Rad26, §6.6(m)]) used polynomial resultants to prove $R_k(\theta_{3, 4}) = \Theta(k^{4/3})$, thereby covering $\ell = 4$ for all $t \ge 3$. For every $\ell \ge 6$, however, no matching diagonal lower bound for $R_k(\theta_{t, \ell})$ was known.
- **Rational exponents:** Bukh and Conlon [BC18] proved that every rational $2 - 1/\gamma \in (1, 2)$ is realized by $\operatorname{ex}(N, \mathcal{H}) = \Theta(N^{2 - 1/\gamma})$ for a finite family $\mathcal{H}$. Subsequent peer-reviewed works realized wide single-graph ranges via powers of balanced rooted trees—including Kang, Kim, and Liu [KKL21] ($2 - a/b$ for $b \equiv \pm 1 \pmod a$), Conlon and Janzer [CJ22] ($2 - a/b$ for $b \ge \max\{a, (a - 1)^2\}$), and Jiang and Qiu [JQ23] ($1 + p/q$ for $q > p^2$)—and an October 2026 preprint by Conlon, Janzer, Jiang, Kim, Lee, Liu, Longbrake, and Yepremyan [CJJKL26] resolved the full single-graph rational exponents conjecture in Turán theory. Very recently, Yang [Yan26] proved single-graph rational exponents in **mixed** multicolor Ramsey theory ($r_k(H_\gamma; K_N) = \Theta((N/\log N)^\gamma)$ for fixed $k \ge 3$ and growing $N$). Removing the logarithmic loss of [CG75] to obtain $R_k(\mathcal{H}_\gamma) = \Theta_\gamma(k^\gamma)$ and $R_k(H_\gamma) = \Theta_\gamma(k^\gamma)$ across the diagonal rational spectrum as $k \to \infty$ remained open.
- **Complete $r$-partite hypergraphs:** Erdős [Erd64] proved $\operatorname{ex}(N, K_{s_1, \dots, s_{r-1}, t}^{(r)}) = O(N^{r - 1/S})$ where $S = \prod_{i=1}^{r-1} s_i$, and Ma, Yuan, and Zhang [MYZ18] proved the matching Turán lower bound for sufficiently large $t$. In the diagonal multicolor Ramsey setting, Lazebnik and Mubayi [LM02, Theorem 3] (see also [Rad26, §7.5(k)]) handled the case where $r - 2$ parts have size $1$, and in September 2026 Chen, Liu, Yang, and Ye [CLYY26, Theorem 1.11 and Corollary 1.12] used symmetric forms to prove $R_k(K_{s_1, \dots, s_{r-1}, t}^{(r)}; r) = \Theta(k^S)$ with an explicit threshold on $t$ whenever $S$ is sufficiently large in terms of $r$.

Methodologically, our transfer theorem builds on Bukh–Conlon's overlap-moment, Markov, and Lang–Weil point-count framework [BC18, §2.3], as well as the graph-case affine symmetric interpolation and common-root density arguments appearing in Yang [Yan26, Lemmas 3.1 and 4.1] (which credits [BC18, Lemma 2.2]) and the symmetric-form hypergraph colorings of [CLYY26]. Theorem 1 combines these ingredients into a single transfer theorem covering arbitrary uniformity $r \ge 2$, arbitrary balanced rooted $r$-graphs $(F, R)$, and simultaneous control over all $q^a$ color fibers of a uniformly random totally symmetric polynomial map $P : (\mathbb{F}_q^b)^r \to \mathbb{F}_q^a$.

---

## 2. Definitions and Notation

Let $r \ge 2$ be a fixed uniformity.

**Definition 2.1 (Balanced rooted $r$-graph).** A *rooted $r$-uniform hypergraph* is a pair $(F, R)$ consisting of a finite $r$-uniform hypergraph $F$ and a proper nonempty subset $\emptyset \neq R \subsetneq V(F)$ of vertices called *roots*. Write $I := V(F) \setminus R$ for the *internal vertices*, $r_0 := |R| \ge 1$, and $v := |I| \ge 1$. Let
$$E_I(F) := \{e \in E(F) : e \cap I \neq \emptyset\}, \qquad F' := (V(F), E_I(F)),$$
be the set of edges meeting $I$ and the corresponding spanning sub-hypergraph obtained by deleting any edges contained inside $R$, and assume $e_0 := |E_I(F)| \ge 1$. For any nonempty subset $S \subseteq I$, let $e_F(S) := |\{e \in E(F) : e \cap S \neq \emptyset\}|$ and define the *rooted density*
$$\rho_F(S) := \frac{e_F(S)}{|S|}, \qquad \rho(F) := \rho_F(I) = \frac{e_0}{v}.$$
We say that $(F, R)$ is **balanced** if $\rho_F(S) \ge \rho(F)$ for every nonempty subset $S \subseteq I$. Note that edges contained entirely inside $R$ do not affect $e_F(S)$, $\rho(F)$, or balancedness.

**Definition 2.2 (Rooted powers and power families).** Given a rooted $r$-graph $(F, R)$ and an integer $t \ge 1$:
- The **$t$-th rooted power** $F^{(t)}$ is the $r$-graph obtained by taking $t$ copies of $F$ that share the same vertex set $R$ (identifying corresponding roots) and are pairwise vertex-disjoint outside $R$.
- The **$t$-th power family** $\mathcal{F}_t$ (following [BC18, Definition 1.2]) is the finite family of all $r$-graphs expressible as the union of $t$ **distinct labelled copies** of $F$ that all agree on the root set $R$ (while allowing arbitrary identifications among internal vertices of different copies). Clearly $F^{(t)} \in \mathcal{F}_t$, so every $\mathcal{F}_t$-free $r$-graph is $F^{(t)}$-free.

**Definition 2.3 (Totally symmetric polynomials of bounded block-degree).** Let $q$ be a prime power, $r \ge 2$, $b \ge 1$, and $d \ge 0$. Let $X^{(1)}, \dots, X^{(r)}$ be $r$ disjoint $b$-tuples of indeterminates, where $X^{(\tau)} = (X^{(\tau)}_1, \dots, X^{(\tau)}_b)$. Define $\mathcal{P}_{\mathrm{sym}}^{(r, b, d)}(\mathbb{F}_q)$ to be the $\mathbb{F}_q$-vector space of polynomials
$$f\big(X^{(1)}, \dots, X^{(r)}\big) \in \mathbb{F}_q\big[X^{(1)}_1, \dots, X^{(r)}_b\big]$$
such that:
1. $f$ is *totally symmetric* under all $r!$ permutations $\sigma \in S_r$ of the $r$ vector blocks:
   $$f\big(X^{(\sigma(1))}, \dots, X^{(\sigma(r))}\big) = f\big(X^{(1)}, \dots, X^{(r)}\big) \qquad \text{identically in } \mathbb{F}_q\big[X^{(1)}_1, \dots, X^{(r)}_b\big];$$
2. for every $\tau \in \{1, \dots, r\}$, the partial total degree of $f$ in the block $X^{(\tau)}$ satisfies $\deg_{X^{(\tau)}}(f) \le d$ (in particular, the overall total degree of $f$ is at most $r d$).

Because every $f \in \mathcal{P}_{\mathrm{sym}}^{(r, b, d)}(\mathbb{F}_q)$ is totally symmetric, its evaluation $f(e) := f(x_1, \dots, x_r) \in \mathbb{F}_q$ on an unordered $r$-subset $e = \{x_1, \dots, x_r\} \in \binom{\mathbb{F}_q^b}{r}$ is well-defined independent of the ordering of $x_1, \dots, x_r$.

---

## 3. Core Technical Lemmas

### Lemma 1 (Totally Symmetric $M$-wise Polynomial Interpolation)

*Let $r \ge 2$, $b \ge 1$, $M \ge 1$, and $d \ge M - 1$ be integers, and let $q$ be a prime power satisfying:*
- *$q \ge 2$ if $r = 2$, or*
- *$q \ge \binom{2r}{2}$ for general $r \ge 2$.*

*Let $A_1, \dots, A_M \in \binom{\mathbb{F}_q^b}{r}$ be $M$ pairwise distinct $r$-element subsets of $\mathbb{F}_q^b$. If $f$ is chosen uniformly at random from $\mathcal{P}_{\mathrm{sym}}^{(r, b, d)}(\mathbb{F}_q)$, then for every $(\alpha_1, \dots, \alpha_M) \in \mathbb{F}_q^M$,*
$$\Pr\big[f(A_1) = \alpha_1,\ \dots,\ f(A_M) = \alpha_M\big] = q^{-M}.$$

**Proof.** Consider the $\mathbb{F}_q$-linear evaluation map
$$\operatorname{ev} : \mathcal{P}_{\mathrm{sym}}^{(r, b, d)}(\mathbb{F}_q) \longrightarrow \mathbb{F}_q^M, \qquad f \longmapsto \big(f(A_1), \dots, f(A_M)\big).$$
If $\operatorname{ev}$ is surjective, then every fiber $\operatorname{ev}^{-1}(\alpha_1, \dots, \alpha_M)$ is a coset of $\ker(\operatorname{ev})$ of cardinality $|\mathcal{P}_{\mathrm{sym}}^{(r, b, d)}(\mathbb{F}_q)| / q^M$, which yields the desired probability $q^{-M}$. To prove surjectivity, fix $i \in \{1, \dots, M\}$; it suffices to construct a polynomial $g_i \in \mathcal{P}_{\mathrm{sym}}^{(r, b, d)}(\mathbb{F}_q)$ such that $g_i(A_i) \neq 0$ and $g_i(A_j) = 0$ for all $j \neq i$. For $M = 1$, $g_1 \equiv 1$ works. For $M \ge 2$, it suffices to construct, for each $j \neq i$, a totally symmetric polynomial $h_j \in \mathcal{P}_{\mathrm{sym}}^{(r, b, 1)}(\mathbb{F}_q)$ satisfying $h_j(A_j) = 0$ and $h_j(A_i) \neq 0$; their product $g_i := \prod_{j \neq i} h_j$ is then totally symmetric with $\deg_{X^{(\tau)}}(g_i) \le M - 1 \le d$ for every $\tau \in \{1, \dots, r\}$, hence belongs to $\mathcal{P}_{\mathrm{sym}}^{(r, b, d)}(\mathbb{F}_q)$, and satisfies $g_i(A_i) = \prod_{j \neq i} h_j(A_i) \neq 0$ and $g_i(A_j) = 0$ for all $j \neq i$.

**Case A (General $r \ge 2$, $q \ge \binom{2r}{2}$).** Fix $j \neq i$. Since $A_i, A_j$ are distinct $r$-subsets of $\mathbb{F}_q^b$, we have $r + 1 \le |A_i \cup A_j| \le 2r$, so the number $K := \binom{|A_i \cup A_j|}{2}$ of distinct unordered pairs $\{u, w\} \subseteq A_i \cup A_j$ satisfies $3 \le K \le \binom{2r}{2} \le q$. For each such pair $\{u, w\}$, the annihilator hyperplane $H_{u, w} := \{\lambda \in (\mathbb{F}_q^b)^* : \lambda(u - w) = 0\}$ has cardinality $q^{b - 1}$ and contains $0$. Therefore,
$$\left|\bigcup_{\{u, w\} \subseteq A_i \cup A_j} H_{u, w}\right| \le 1 + K(q^{b - 1} - 1) \le q \cdot q^{b - 1} - (K - 1) = q^b - (K - 1) < q^b.$$
Thus there exists a linear functional $\lambda \in (\mathbb{F}_q^b)^*$ that is injective on $A_i \cup A_j$. Because $A_i \neq A_j$ and $\lambda$ is injective on $A_i \cup A_j$, the images $\lambda(A_i)$ and $\lambda(A_j)$ are distinct $r$-element subsets of $\mathbb{F}_q$. Consequently, the two monic polynomials
$$Q_i(T) := \prod_{x \in A_i} (T - \lambda(x)) = T^r + \sum_{s = 1}^{r} (-1)^s e_s(\lambda(A_i))\, T^{r - s}$$
and $Q_j(T) := \prod_{x \in A_j} (T - \lambda(x))$ in $\mathbb{F}_q[T]$ have distinct root sets of size $r$, so $Q_i(T) \neq Q_j(T)$. Hence there exists $s \in \{1, \dots, r\}$ such that the $s$-th elementary symmetric polynomial satisfies $e_s(\lambda(A_i)) \neq e_s(\lambda(A_j))$. Define
$$h_j\big(X^{(1)}, \dots, X^{(r)}\big) := e_s\big(\lambda(X^{(1)}), \dots, \lambda(X^{(r)})\big) - e_s(\lambda(A_j)).$$
Each monomial of $e_s(\lambda(X^{(1)}), \dots, \lambda(X^{(r)}))$ is a product of $s$ linear forms in $s$ distinct blocks $X^{(\tau_1)}, \dots, X^{(\tau_s)}$, so $h_j$ is totally symmetric with $\deg_{X^{(\tau)}}(h_j) \le 1$ for every $\tau$. Moreover, $h_j(A_j) = 0$ and $h_j(A_i) = e_s(\lambda(A_i)) - e_s(\lambda(A_j)) \neq 0$.

**Case B ($r = 2$, any $q \ge 2$).** Write $A_i = \{u_i, v_i\}$ and $A_j = \{u_j, v_j\}$ with $u_i \neq v_i$, $u_j \neq v_j$, and $A_i \neq A_j$.
- *Subcase B1 ($u_i + v_i \neq u_j + v_j$):* Choose a coordinate $\nu \in \{1, \dots, b\}$ with $(u_i + v_i)_\nu \neq (u_j + v_j)_\nu$, and set $h_j(X, Y) := X_\nu + Y_\nu - (u_{j, \nu} + v_{j, \nu}) \in \mathcal{P}_{\mathrm{sym}}^{(2, b, 1)}(\mathbb{F}_q)$. Then $h_j(A_j) = 0$ and $h_j(A_i) \neq 0$.
- *Subcase B2 ($u_i + v_i = u_j + v_j =: s$):* Then $u_i \neq u_j$ (else $v_i = s - u_i = s - u_j = v_j$) and $u_i \neq v_j$ (else $v_i = u_j$). The two hyperplanes $H_1 = \{\lambda \in (\mathbb{F}_q^b)^* : \lambda(u_i - u_j) = 0\}$ and $H_2 = \{\lambda \in (\mathbb{F}_q^b)^* : \lambda(u_i - v_j) = 0\}$ both contain $0$, so $|H_1 \cup H_2| \le 2 q^{b - 1} - 1 < q^b$ for every $q \ge 2$. Choose $\lambda \in (\mathbb{F}_q^b)^* \setminus (H_1 \cup H_2)$. Then $\lambda(u_i) \notin \{\lambda(u_j), \lambda(v_j)\}$, so the quadratic polynomial $Q(T) := (T - \lambda(u_j))(T - \lambda(v_j)) = T^2 - \lambda(s)T + \lambda(u_j)\lambda(v_j)$ satisfies
  $$0 \neq Q(\lambda(u_i)) = \lambda(u_i)\big(\lambda(u_i) - \lambda(s)\big) + \lambda(u_j)\lambda(v_j) = -\lambda(u_i)\lambda(v_i) + \lambda(u_j)\lambda(v_j),$$
  since $\lambda(u_i) + \lambda(v_i) = \lambda(s)$ holds in every characteristic. Thus $\lambda(u_i)\lambda(v_i) \neq \lambda(u_j)\lambda(v_j)$, and $h_j(X, Y) := \lambda(X)\lambda(Y) - \lambda(u_j)\lambda(v_j) \in \mathcal{P}_{\mathrm{sym}}^{(2, b, 1)}(\mathbb{F}_q)$ satisfies $h_j(A_j) = 0$ and $h_j(A_i) \neq 0$. $\blacksquare$

---

### Lemma 2 (Balancedness Under Rooted Unions)

*Let $(F, R)$ be a balanced rooted $r$-graph with $I = V(F) \setminus R$, $v = |I| \ge 1$, $e_0 = |E_I(F)| \ge 1$, and $\rho(F) = b/a$ for positive integers $a, b \ge 1$. Suppose $\phi_1, \dots, \phi_m : V(F) \hookrightarrow U$ are $m \ge 1$ injective maps into a ground set $U$ that all agree on $R$ (say $\phi_j|_R = \bar{r}$ for all $j$). Let $I_H := \bigcup_{j = 1}^m \phi_j(I) \subseteq U \setminus \bar{r}(R)$ and $E_H := \bigcup_{j = 1}^m \phi_j(E_I(F)) \subseteq \binom{U}{r}$. Then*
$$b |I_H| \le a |E_H|.$$

**Proof.** We induct on $m$. For $m = 1$, injectivity of $\phi_1$ gives $|I_H| = v$ and $|E_H| = e_0$, so $b |I_H| = b v = a e_0 = a |E_H|$. For the inductive step from $m - 1$ to $m$, let $I' := \bigcup_{j = 1}^{m - 1} \phi_j(I)$, $E' := \bigcup_{j = 1}^{m - 1} \phi_j(E_I(F))$, $V' := \bar{r}(R) \cup I'$, and define
$$S := \{u \in I : \phi_m(u) \notin V'\}.$$
Because $\phi_m$ is injective on $V(F)$ and $\phi_m(R) = \bar{r}(R) \subseteq V'$, we have $|I_H| = |I'| + |S|$. Every edge $e \in E_I(F)$ meeting $S$ maps under $\phi_m$ to an $r$-subset $\phi_m(e)$ containing at least one vertex in $\phi_m(S) \subseteq U \setminus V'$; since every edge of $E'$ is contained in $V'$, no such $\phi_m(e)$ belongs to $E'$. By injectivity of $\phi_m$ on $V(F)$, distinct edges of $E_I(F)$ map to distinct $r$-subsets. Hence $|E_H| \ge |E'| + e_F(S)$. If $S = \emptyset$, then $|I_H| = |I'|$ and $|E_H| \ge |E'|$, so $b |I_H| \le a |E_H|$ by the induction hypothesis. If $S \neq \emptyset$, balancedness of $(F, R)$ gives $a e_F(S) \ge b |S|$, and hence
$$a |E_H| \ge a |E'| + a e_F(S) \ge b |I'| + b |S| = b |I_H|. \qquad \blacksquare$$

---

### Lemma 3 (Explicit Bell-Number Moment Bound)

*Let $(F, R)$ be a balanced rooted $r$-graph with $r_0 = |R|$, $v = |I| \ge 1$, $e_0 = |E_I(F)| \ge 1$, and $\rho(F) = b/a$ ($a, b \in \mathbb{Z}_{\ge 1}$). Set*
$$m := b r_0 + a + 1, \qquad d := m e_0 - 1.$$
*Let $q$ be a prime power with $q \ge 2$ (if $r = 2$) or $q \ge \binom{2r}{2}$ (if $r \ge 3$). Let $P = (f_1, \dots, f_a)$ be chosen uniformly at random from $\big(\mathcal{P}_{\mathrm{sym}}^{(r, b, d)}(\mathbb{F}_q)\big)^a$, and define the $q^a$-coloring $\chi : \binom{\mathbb{F}_q^b}{r} \to \mathbb{F}_q^a$ by $\chi(e) := P(e)$. For any fixed injective root placement $\bar{r} : R \hookrightarrow \mathbb{F}_q^b$ and any fixed color $c \in \mathbb{F}_q^a$, let $W_{\bar{r}, c}$ denote the set of all injective maps $\phi : I \hookrightarrow \mathbb{F}_q^b \setminus \bar{r}(R)$ such that $\chi(\phi(e)) = c$ for every $e \in E_I(F)$ (where $\phi$ is extended to $R$ by $\phi|_R = \bar{r}$). Then*
$$\mathbb{E}\big[|W_{\bar{r}, c}|^m\big] \le B_{m v},$$
*where $B_{m v}$ is the $(mv)$-th Bell number (the number of set partitions of $[m] \times I$).*

**Proof.** Expanding $|W_{\bar{r}, c}|^m$ as a sum over all $m$-tuples $(\phi_1, \dots, \phi_m)$ of injective maps $I \hookrightarrow \mathbb{F}_q^b \setminus \bar{r}(R)$, each tuple induces an equivalence relation $\pi$ on $[m] \times I$ via $(j_1, u_1) \sim_\pi (j_2, u_2) \iff \phi_{j_1}(u_1) = \phi_{j_2}(u_2)$. Call $\pi$ *admissible* if $(j, u_1) \not\sim_\pi (j, u_2)$ for all $j \in [m]$ and $u_1 \neq u_2$ in $I$. Every admissible $\pi$ has $v_\pi \le m v$ equivalence classes, and the total number of admissible equivalence relations is at most $B_{m v}$.

Fix an admissible $\pi$. Every $m$-tuple $(\phi_1, \dots, \phi_m)$ inducing $\pi$ is uniquely determined by an injective assignment of its $v_\pi$ equivalence classes into $\mathbb{F}_q^b \setminus \bar{r}(R)$; hence there are at most $(q^b - r_0)_{v_\pi} \le q^{b v_\pi}$ such tuples. For every such tuple, the union hypergraph $H = \bigcup_{j = 1}^m \phi_j(F')$ has the same number $e_\pi \le m e_0$ of distinct $r$-edges (since two image edges coincide if and only if they comprise the same $r$-subset of roots and $\pi$-classes). Because $e_\pi \le m e_0 = d + 1$, Lemma 1 applied independently to each of the $a$ coordinates $f_1, \dots, f_a$ of $P$ yields
$$\Pr\big[\chi(e) = c \ \forall e \in E(H)\big] = \big(q^{-e_\pi}\big)^a = q^{-a e_\pi}.$$
By Lemma 2, $b v_\pi \le a e_\pi$, so $q^{b v_\pi - a e_\pi} \le 1$. Summing over all admissible partitions $\pi$ gives
$$\mathbb{E}\big[|W_{\bar{r}, c}|^m\big] = \sum_{\pi} (q^b - r_0)_{v_\pi}\, q^{-a e_\pi} \le \sum_{\pi} q^{b v_\pi - a e_\pi} \le B_{m v}. \qquad \blacksquare$$

---

### Lemma 4 (Variety Complexity and Lang–Weil Dichotomy)

*Under the hypotheses of Lemma 3, define*
$$M_1 := \max\{b v,\ a e_0,\ r d\}, \qquad K := v r_0 + \binom{v}{2}, \qquad M_2 := \max\{b v,\ b^K,\ K\}, \qquad M := \max\{M_1, M_2\}.$$
*Then there exist constants $C_M \in \mathbb{Z}_{\ge 1}$ and $q_1(M) \in \mathbb{Z}_{\ge 2}$, depending only on $M$ (and completely independent of $q$, $P$, $\bar{r}$, and $c$), such that for every prime power $q \ge q_1(M)$, every $P \in (\mathcal{P}_{\mathrm{sym}}^{(r, b, d)}(\mathbb{F}_q))^a$, every injective $\bar{r} : R \hookrightarrow \mathbb{F}_q^b$, and every $c \in \mathbb{F}_q^a$, either*
$$|W_{\bar{r}, c}| \le C_M \qquad \text{or} \qquad |W_{\bar{r}, c}| \ge \frac{q}{2}.$$

**Proof.** Identify a map $\phi : I \to \overline{\mathbb{F}_q}^b$ with a point $x = (x_u)_{u \in I} \in \overline{\mathbb{F}_q}^{b v}$. Let $Z_{\bar{r}, c} \subseteq \overline{\mathbb{F}_q}^{b v}$ be the affine variety cut out by the $a e_0$ polynomial equations over $\mathbb{F}_q$
$$f_j\big(x_{u_1}, \dots, x_{u_r}\big) - c_j = 0 \qquad \big(e = \{u_1, \dots, u_r\} \in E_I(F),\ j \in \{1, \dots, a\}\big),$$
where $x_u := \bar{r}(u) \in \mathbb{F}_q^b$ is a constant vector for $u \in R$ and a $b$-tuple of variables for $u \in I$. Since each $f_j$ has total degree at most $r d$ and substituting constants for $u \in R$ does not increase degree, $Z_{\bar{r}, c}$ is defined over $\mathbb{F}_q$ in ambient dimension $b v$ by $a e_0$ equations of degree at most $r d$, so its complexity in the sense of [BC18, §2.3] is at most $M_1$.

Let $\Pi := \binom{R \cup I}{2} \setminus \binom{R}{2}$, so $|\Pi| = K = v r_0 + \binom{v}{2} \ge 1$. For each pair $\alpha = \{u, w\} \in \Pi$, the diagonal subspace $D_\alpha := \{x \in \overline{\mathbb{F}_q}^{b v} : x_u = x_w\}$ is the common zero locus of the $b$ degree-$1$ polynomials $h_{\alpha, \nu}(x) := x_{u, \nu} - x_{w, \nu} \in \mathbb{F}_q[x]$ ($\nu = 1, \dots, b$). Consequently, the union of diagonal subspaces
$$D_{\bar{r}} := \bigcup_{\alpha \in \Pi} D_\alpha = \left\{x \in \overline{\mathbb{F}_q}^{b v} : \prod_{\alpha \in \Pi} h_{\alpha, \nu_\alpha}(x) = 0 \ \ \forall (\nu_\alpha)_{\alpha \in \Pi} \in \{1, \dots, b\}^\Pi\right\}$$
is an affine variety defined over $\mathbb{F}_q$ in ambient dimension $b v$ cut out by $b^K$ polynomials of degree $K$, hence of complexity at most $M_2$.

By construction, $W_{\bar{r}, c} = Z_{\bar{r}, c}(\mathbb{F}_q) \setminus D_{\bar{r}}(\mathbb{F}_q)$, and both $Z_{\bar{r}, c}$ and $D_{\bar{r}}$ are defined over $\mathbb{F}_q$ with complexity at most $M$. Applying the Lang–Weil dichotomy of Bukh and Conlon [BC18, Lemma 2.7] (derived from [LW54]) and rounding up the threshold yields integers $C_M \in \mathbb{Z}_{\ge 1}$ and $q_1(M) \in \mathbb{Z}_{\ge 2}$ depending only on $M$ such that for all prime powers $q \ge q_1(M)$, either $|W_{\bar{r}, c}| \le C_M$ or $|W_{\bar{r}, c}| \ge q/2$. $\blacksquare$

---

### Lemma 5 (Elementary Pigeonhole Upper Bound)

*Let $r \ge 2$ and let $\mathcal{H}$ be a finite family of $r$-uniform hypergraphs. Suppose there exist positive integers $a, b$, an integer $N_0 \ge 1$, and a real constant $C_0 > 0$ such that $\operatorname{ex}(N, \mathcal{H}) \le C_0 N^{r - a/b}$ for all integers $N \ge N_0$. Then for every integer $k \ge 1$,*
$$R_k(\mathcal{H};\, r) \le \max\!\left\{N_0,\ 2r,\ \left\lfloor \big(2^r r!\, C_0 k\big)^{b/a} \right\rfloor + 1\right\} = O_{\mathcal{H}, r}\!\left(k^{b/a}\right).$$

**Proof.** Let $N \ge \max\{N_0, 2r\}$ and consider any $k$-coloring of $K_N^{(r)}$ with no monochromatic member of $\mathcal{H}$. Since $N - i \ge N/2$ for all $0 \le i \le r - 1$, we have $\binom{N}{r} \ge (N/2)^r / r! = N^r / (2^r r!)$. On the other hand, each of the $k$ color classes has at most $\operatorname{ex}(N, \mathcal{H}) \le C_0 N^{r - a/b}$ edges, so
$$\frac{N^r}{2^r r!} \le \binom{N}{r} \le k\, C_0 N^{r - a/b} \implies N^{a/b} \le 2^r r!\, C_0 k \implies N \le \big(2^r r!\, C_0 k\big)^{b/a}.$$
Hence every $k$-coloring on $N = \max\{N_0, 2r, \lfloor (2^r r! C_0 k)^{b/a} \rfloor + 1\}$ vertices contains a monochromatic member of $\mathcal{H}$. $\blacksquare$

---

## 4. Main Transfer Theorem

### Theorem 1 (Symmetric Polynomial Fiber-Coloring Transfer Theorem)

*Let $r \ge 2$, and let $(F, R)$ be a balanced rooted $r$-uniform hypergraph with $r_0 = |R| \ge 1$, $v = |V(F) \setminus R| \ge 1$, $e_0 = |E_I(F)| \ge 1$, and rooted density $\rho(F) = b/a$ for positive integers $a, b \ge 1$. Then there exist positive integers $t_0 = t_0(F, R, a, b)$ and $k_0 = k_0(F, R, a, b)$ such that for every integer $k \ge k_0$, there is a $k$-coloring of $K_N^{(r)}$ on $N > 2^{-b} k^{b/a}$ vertices in which every color class contains at most $t_0 - 1$ distinct labelled copies of $F$ sharing any given root placement $\bar{r} : R \hookrightarrow V(K_N^{(r)})$. Consequently, for every $k \ge k_0$,*
$$R_k(\mathcal{F}_{t_0};\, r) > 2^{-b} k^{b/a},$$
*and for every fixed $t \ge t_0$,*
$$R_k(F^{(t)};\, r) > 2^{-b} k^{b/a}.$$
*In particular, if $\operatorname{ex}(N, \mathcal{F}_{t_0}) = O(N^{r - a/b})$, then $R_k(\mathcal{F}_{t_0}; r) = \Theta(k^{b/a})$; and if $\operatorname{ex}(N, F^{(t)}) = O(N^{r - a/b})$ for some $t \ge t_0$, then $R_k(F^{(t)}; r) = \Theta(k^{b/a})$.*

**Proof.** Let $m = b r_0 + a + 1$, $d = m e_0 - 1$, and let $M$, $C_M$, and $q_1(M)$ be the constants from Lemma 4. Set
$$t_0 := C_M + 1, \qquad q_0 := \max\!\left\{q_1(M),\ \binom{2r}{2},\ 2 t_0,\ 2^m B_{m v} + 1\right\}, \qquad k_0 := (2 q_0)^a.$$
First suppose $q \ge q_0$ is a prime power. Sample $P \in (\mathcal{P}_{\mathrm{sym}}^{(r, b, d)}(\mathbb{F}_q))^a$ uniformly at random and let $\chi : \binom{\mathbb{F}_q^b}{r} \to \mathbb{F}_q^a$ be the induced $q^a$-coloring on $N = q^b$ vertices. For any fixed injective root placement $\bar{r} : R \hookrightarrow \mathbb{F}_q^b$ and any fixed color $c \in \mathbb{F}_q^a$, Lemma 4 and $q / 2 \ge t_0 > C_M$ imply that the event $|W_{\bar{r}, c}| \ge t_0$ coincides with the event $|W_{\bar{r}, c}| \ge q/2$. Applying Markov's inequality to $|W_{\bar{r}, c}|^m$ and invoking Lemma 3 gives
$$\Pr\big[|W_{\bar{r}, c}| \ge t_0\big] = \Pr\big[|W_{\bar{r}, c}| \ge q/2\big] \le \frac{\mathbb{E}\big[|W_{\bar{r}, c}|^m\big]}{(q/2)^m} \le \frac{2^m B_{m v}}{q^m}.$$
There are $(q^b)_{r_0} \le q^{b r_0}$ injective root placements $\bar{r}$ and $q^a$ colors $c \in \mathbb{F}_q^a$, for at most $q^{b r_0 + a}$ pairs $(\bar{r}, c)$ in total. By the union bound and $m = b r_0 + a + 1$,
$$\Pr\Big[\exists (\bar{r}, c) : |W_{\bar{r}, c}| \ge t_0\Big] \le q^{b r_0 + a} \cdot \frac{2^m B_{m v}}{q^{b r_0 + a + 1}} = \frac{2^m B_{m v}}{q} < 1,$$
because $q \ge q_0 > 2^m B_{m v}$. Therefore there exists a deterministic symmetric polynomial map $P$ whose induced $q^a$-coloring $\chi$ of $K_{q^b}^{(r)}$ satisfies $|W_{\bar{r}, c}| \le C_M < t_0$ for every injective $\bar{r}$ and every color $c \in \mathbb{F}_q^a$.

No color class of $\chi$ can contain any member $H \in \mathcal{F}_{t_0}$: an embedding of $H$ in color $c$ maps the root set $R$ to some injective placement $\bar{r}$ and yields $t_0$ distinct injective maps $\phi_1, \dots, \phi_{t_0} : I \hookrightarrow \mathbb{F}_q^b \setminus \bar{r}(R)$ with all image edges in $E_I(F)$ colored $c$, i.e., $t_0$ distinct elements of $W_{\bar{r}, c}$, contradicting $|W_{\bar{r}, c}| < t_0$. Since $F^{(t)} \supseteq F^{(t_0)} \in \mathcal{F}_{t_0}$ for every $t \ge t_0$, every color class is also $F^{(t)}$-free.

Finally, let $k \ge k_0 = (2 q_0)^a$ be an arbitrary integer, and set $n := \lfloor k^{1/a} \rfloor \ge 2 q_0$. Then $\lfloor n/2 \rfloor \ge q_0 \ge 1$. By Bertrand's postulate, there exists a prime $q$ satisfying $\lfloor n/2 \rfloor < q \le 2 \lfloor n/2 \rfloor \le n \le k^{1/a}$. Hence $q \ge \lfloor n/2 \rfloor + 1 > q_0$ and $q^a \le k$. Moreover, checking both parities of $n$ gives
$$q \ge \lfloor n/2 \rfloor + 1 \ge \frac{n + 1}{2} > \frac{k^{1/a}}{2},$$
because $k^{1/a} < n + 1$. Thus $N := q^b > 2^{-b} k^{b/a}$. Using $q^a \le k$ colors (leaving any remaining $k - q^a$ colors empty) yields a $k$-coloring of $K_N^{(r)}$ avoiding $\mathcal{F}_{t_0}$ (and $F^{(t)}$ for all $t \ge t_0$), whence $R_k(F^{(t)}; r) \ge R_k(\mathcal{F}_{t_0}; r) \ge N + 1 > 2^{-b} k^{b/a}$. The final asymptotic equivalences follow immediately from Lemma 5. $\blacksquare$

---

## 5. Applications and Corollaries

### Corollary 2 (Diagonal Multicolor Ramsey Numbers of All Generalized Theta Graphs)

*For every integer $\ell \ge 2$, there exists an integer $t_0(\ell) \ge 2$ such that for every $t \ge t_0(\ell)$,*
$$R_k(\theta_{t, \ell}) = \Theta_{t, \ell}\!\left(k^{\ell / (\ell - 1)}\right) \qquad \text{as } k \to \infty.$$

**Proof.** Take $r = 2$ and let $(F, R) = (P_\ell, \{u, v\})$ be the path of length $\ell$ rooted at its two endpoints $u, v$. Then $r_0 = 2$, $v = |I| = \ell - 1$, $e_0 = \ell$, and $\rho(F) = \ell / (\ell - 1)$ ($a = \ell - 1$, $b = \ell$). For any nonempty subset $S \subseteq I$, the induced subgraph $P_\ell[S]$ decomposes into $c \ge 1$ connected path components, each contributing $|S_i| + 1$ incident edges in $P_\ell$; summing over components gives $e_F(S) = |S| + c \ge |S| + 1$. Since $|S| \le \ell - 1$,
$$(\ell - 1)\, e_F(S) \ge (\ell - 1)(|S| + 1) = \ell |S| + (\ell - 1 - |S|) \ge \ell |S|,$$
so $(P_\ell, \{u, v\})$ is balanced. Its $t$-th rooted power is precisely $F^{(t)} = \theta_{t, \ell}$. Faudree and Simonovits [FS83] proved $\operatorname{ex}(N, \theta_{t, \ell}) = O_{t, \ell}(N^{1 + 1/\ell}) = O_{t, \ell}(N^{2 - (\ell - 1)/\ell})$ for all $t, \ell \ge 2$. Applying Theorem 1 gives $R_k(\theta_{t, \ell}) = \Theta_{t, \ell}(k^{\ell/(\ell - 1)})$ for all $t \ge t_0(\ell)$. $\blacksquare$

*Remark.* For $\ell \in \{2, 3, 5\}$ ($t \ge 2$) and $\ell = 4$ ($t \ge 3$), the order $\Theta(k^{\ell/(\ell - 1)})$ already follows from Li and Lih [LL09] (since $C_{2\ell} \subseteq \theta_{t, \ell}$) and Liu and Wang [LW25] (since $\theta_{3, 4} \subseteq \theta_{t, 4}$, [Rad26, §6.6(m)]); Corollary 2 unifies all $\ell \ge 2$ and establishes the first matching diagonal lower bound for every $\ell \ge 6$ (with $t \ge t_0(\ell)$).

---

### Corollary 3 (Finite-Family Rational Exponents in Diagonal Multicolor Ramsey Theory)

*For every rational number $\gamma > 1$, there exists a finite family $\mathcal{H}_\gamma$ of finite bipartite graphs such that*
$$R_k(\mathcal{H}_\gamma) = \Theta_\gamma\left(k^\gamma\right) \qquad \text{as } k \to \infty.$$

**Proof.** Write $\gamma = b/a$ with integers $b > a \ge 1$. Bukh and Conlon [BC18, Definition 1.5, Lemma 1.1, and Lemma 1.3] explicitly construct a balanced rooted tree $(T_{a, b}, R)$ with $|I| = a$, $|E(T_{a, b})| = b$, $\rho(T_{a, b}) = b/a$, and prove that for every positive integer $p$, its $p$-th power family $\mathcal{T}_{a, b}^p$ satisfies $\operatorname{ex}(N, \mathcal{T}_{a, b}^p) = O_{T_{a, b}, p}(N^{2 - a/b})$. Let $t_0$ be given by Theorem 1 (with $r = 2$) for $(T_{a, b}, R)$, and define the bipartite subfamily
$$\mathcal{H}_\gamma := \big\{H \in \mathcal{T}_{a, b}^{t_0} : H \text{ is bipartite}\big\}.$$
Note that $\mathcal{H}_\gamma$ is nonempty because the internally disjoint rooted power $T_{a, b}^{(t_0)}$ is bipartite and belongs to $\mathcal{H}_\gamma$. Since $\mathcal{H}_\gamma \subseteq \mathcal{T}_{a, b}^{t_0}$, Theorem 1 immediately yields the lower bound $R_k(\mathcal{H}_\gamma) \ge R_k(\mathcal{T}_{a, b}^{t_0}) > 2^{-b} k^{b/a}$ for all $k \ge k_0$. For the upper bound, any $\mathcal{H}_\gamma$-free $N$-vertex graph $G$ contains a spanning bipartite subgraph $G'$ with $e(G') \ge e(G)/2$; being bipartite and $\mathcal{H}_\gamma$-free, $G'$ cannot contain any member of $\mathcal{T}_{a, b}^{t_0}$, so $e(G) \le 2 e(G') \le 2\operatorname{ex}(N, \mathcal{T}_{a, b}^{t_0}) = O_{T_{a, b}, t_0}(N^{2 - a/b})$. Applying Lemma 5 gives $R_k(\mathcal{H}_\gamma) = O_\gamma(k^{b/a})$, and hence $R_k(\mathcal{H}_\gamma) = \Theta_\gamma(k^\gamma)$. $\blacksquare$

---

### Corollary 4 (Single-Graph Rational Exponents in Diagonal Multicolor Ramsey Theory)

1. *(Unconditional from peer-reviewed Turán theorems.)* For every rational number $\gamma > 1$ satisfying any of the following conditions, there exists a single finite bipartite graph $H_\gamma$ such that $R_k(H_\gamma) = \Theta_\gamma(k^\gamma)$ as $k \to \infty$:
   - $\gamma = b/a$ with positive integers $b > a \ge 1$ satisfying either $b \ge (a - 1)^2$ or $b \equiv \pm 1 \pmod a$ (including all integers $\gamma = s \ge 2$ via $K_{s, t}$, all $b \equiv \pm 1 \pmod a$, and all rationals with $b \ge (a - 1)^2$);
   - $\gamma = q / (q - p) = 1 + p/(q - p)$ for any positive integers $p, q$ with $q > p^2$ (accumulating at $1$ and locally finite above $1$, since $p/(q - p) \ge \varepsilon$ bounds both $p$ and $q$).
2. *(Full spectrum $(1, \infty) \cap \mathbb{Q}$, invoking the October 2026 preprint [CJJKL26].)* Combining Theorem 1 with the balanced rooted bipartite graph construction and extremal upper bound of Conlon, Janzer, Jiang, Kim, Lee, Liu, Longbrake, and Yepremyan [CJJKL26, Proposition 2.3 & (4)], for **every** rational number $\gamma > 1$ there exists a single finite bipartite graph $H_\gamma$ such that
   $$R_k(H_\gamma) = \Theta_\gamma\left(k^\gamma\right) \qquad \text{as } k \to \infty.$$

**Proof.**
- For Part (1), first item: Conlon and Janzer [CJ22, Theorems 1.2 & 1.5] together with Kang, Kim, and Liu [KKL21, Theorem 1.4, Proposition 4.2, and Lemma 4.3] (and [KST54] for $a = 1$) establish that every rational $2 - a/b$ with $b > a \ge 1$ satisfying either $b \ge (a - 1)^2$ or $b \equiv \pm 1 \pmod a$ is *balancedly realisable*—that is, there exists a balanced rooted bipartite graph $(F, R)$ of density $\rho(F) = b/a$ such that $\operatorname{ex}(N, F^{(t)}) = O_{F, t}(N^{2 - a/b})$ for every fixed integer $t \ge 1$. Applying Theorem 1 to $(F, R)$ with $t = t_0(F, R, a, b)$ yields $R_k(F^{(t_0)}) = \Theta_\gamma(k^{b/a})$.
- For Part (1), second item: given positive integers $p, q$ with $q > p^2$, write $q = p \ell + c$ with integers $1 \le c \le p$; then $p \ell = q - c \ge p^2 + 1 - p$, so $\ell \ge p \ge c$. Let $S_{c, \ell}^{p+1}$ be the $(p + 1)$-legged spider with leg lengths $(c, \ell, \dots, \ell)$ rooted at its $p + 1$ leaves. It has $v = 1 + p(\ell - 1) + (c - 1) = q - p$ internal vertices and $e_0 = p \ell + c = q$ edges, so $\rho(S_{c, \ell}^{p+1}) = q/(q - p)$. By Jiang and Qiu [JQ23, Proposition 1.12 and Theorem 1.15] (with the blowup defined in Definition 1.8 and the general conjecture stated in Conjecture 1.10), $S_{c, \ell}^{p+1}$ is balanced and its $t$-th rooted power $H = (S_{c, \ell}^{p+1})^{(t)}$ satisfies $\operatorname{ex}(N, H) = O_{p, q, t}(N^{1 + p/q}) = O_{p, q, t}(N^{2 - (q - p)/q})$ for every $t \ge 2$. Applying Theorem 1 with $a = q - p$ and $b = q$ yields $R_k(H) = \Theta_{p, q}(k^{q/(q - p)})$ for $t = t_0$.
- For Part (2): given any rational $\gamma = b/a > 1$ ($b > a \ge 1$), [CJJKL26, Lemma 2.2, Proposition 2.3, and eq. (4)] construct a balanced connected rooted bipartite graph $(F, R)$ of density $\rho(F) = b/a$ satisfying $\operatorname{ex}(N, F^{(t)}) = O_{F, t}(N^{2 - a/b})$ for every fixed $t \ge 1$. Applying Theorem 1 yields $R_k(F^{(t_0)}) = \Theta_\gamma(k^{b/a})$. $\blacksquare$

---

### Corollary 5 (Diagonal Multicolor Ramsey Numbers of Complete $r$-Partite Hypergraphs)

*For every integer $r \ge 2$ and every tuple of positive integers $(s_1, \dots, s_{r - 1})$ with $S := \prod_{i = 1}^{r - 1} s_i \ge 2$, there exists an integer $t_0 = t_0(r, s_1, \dots, s_{r - 1}) \ge 2$ such that for every $t \ge t_0$,*
$$R_k\!\left(K_{s_1, \dots, s_{r - 1}, t}^{(r)};\, r\right) = \Theta_{r, s_1, \dots, s_{r - 1}, t}\!\left(k^{s_1 s_2 \cdots s_{r - 1}}\right) \qquad \text{as } k \to \infty.$$

**Proof.** Define the rooted $r$-graph $(F, R)$ with root set $R = A_1 \sqcup \dots \sqcup A_{r - 1}$ ($|A_i| = s_i$, so $r_0 = \sum_{i = 1}^{r - 1} s_i$), single internal vertex $I = \{x\}$ ($v = 1$), and edge set $E(F) = \{\{x, a_1, \dots, a_{r - 1}\} : a_i \in A_i\}$ ($e_0 = S$). Since $|I| = 1$, $(F, R)$ is trivially balanced with $\rho(F) = S/1$ ($a = 1$, $b = S$), and its $t$-th rooted power is $F^{(t)} = K_{s_1, \dots, s_{r - 1}, t}^{(r)}$. By Erdős [Erd64], $\operatorname{ex}(N, K_{s_1, \dots, s_{r - 1}, t}^{(r)}) = O_{r, s_1, \dots, s_{r - 1}, t}(N^{r - 1/S})$. Theorem 1 and Lemma 5 yield $R_k(K_{s_1, \dots, s_{r - 1}, t}^{(r)}; r) = \Theta(k^S)$ for all $t \ge t_0$. $\blacksquare$

*Remark.* Corollary 5 holds for every tuple $(s_1, \dots, s_{r-1})$ with $S \ge 2$, extending Lazebnik–Mubayi [LM02, Theorem 3] (singleton-part case) and complementing Chen–Liu–Yang–Ye [CLYY26, Theorem 1.11 and Corollary 1.12] (which gives an explicit threshold on $t$ whenever $S$ is sufficiently large in terms of $r$).

---

## 6. Exact Computational Verification

The companion script `src/verify_fiber_coloring.py` (standard library `sys` only, exact arbitrary-precision integer arithmetic, zero floating-point operations, zero `/` division, zero `assert`) independently verifies four concrete finite components of the proof:

1. **Lemma 1 (Interpolation & Symmetry):** Performs exact Gaussian elimination over $\mathbb{F}_p$ on the full basis of $\mathcal{P}_{\mathrm{sym}}^{(2, b, d)}(\mathbb{F}_p)$ for 5 adversarial test cases over $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5, \mathbb{F}_7$ (including four distinct pairs in $\mathbb{F}_2^3$ all sharing the same coordinate sum $(1, 1, 1)$), verifying full rank $M$, explicit block-degree-$(1, 1)$ separators $h_j$, and their indicator products $g_i = \prod_{j \neq i} h_j$ (of block-degree at most $M - 1$); and verifies constructive elementary-symmetric separators $h_j$ and indicator products $g_i$ together with invariance under all $r!$ permutations for $r = 3$ ($p = 17 \ge \binom{6}{2} = 15$) and $r = 4$ ($p = 29 \ge \binom{8}{2} = 28$).
2. **Lemma 2 (Balancedness & Rooted Unions):** Exhaustively verifies $a \cdot e_F(S) \ge b \cdot |S|$ across all $2^{|I|} - 1$ nonempty subsets $S \subseteq I$ for 36 rooted graphs and hypergraphs ($P_2, \dots, P_8$; $K_{1, 2}, \dots, K_{1, 5}$; 5 Jiang–Qiu spiders; 5 Conlon–Janzer trees $F_{r_1, s_1}$; 5 Kang–Kim–Liu trees $D_{t, s}$; 6 recursive balanced bipartite graphs hitting densities $3/2, 5/3, 7/4, 8/5, 11/7, 13/8$; and 4 complete $r$-partite hypergraph roots), and exhaustively enumerates all 170 admissible overlap partitions across $P_3$ ($m = 3$, 87 partitions), $P_4$ ($m = 2$, 34 partitions), $S_{1, 2}^3$ ($m = 2$, 34 partitions), and $K_{2, 2, 1}^{(3)}$ ($m = 4$, 15 partitions), confirming $b v_\pi \le a e_\pi$ for every partition.
3. **Concrete Finite-Field Symmetric Fiber-Colorings:** Evaluates explicit totally symmetric polynomial colorings on three complete (hyper)graphs, certifying full symmetry, exact edge partitioning, and exact worst-case fiber multiplicity across all root tuples and all colors simultaneously:
   - $K_{25}$ ($V = \mathbb{F}_5^2$, $k = 5$ fibers with 4 active colors, $300$ edges, $P(x, y) = (x_0 - y_0)^2 + 2(x_1 - y_1)^2 \bmod 5$): $\max_{\bar{r}, c} |W_{\bar{r}, c}| = 2$ (simultaneously $K_{2, 3}$-free across all colors);
   - $K_{27}$ ($V = \mathbb{F}_3^3$, $k = 9$ colors, $351$ edges, explicit symmetric quadratic-quartic map $P : (\mathbb{F}_3^3)^2 \to \mathbb{F}_3^2$): $\max_{\bar{r}, c} |W_{\bar{r}, c}| = 5$ (simultaneously $\theta_{6, 3}$-free across all 9 colors);
   - $K_9^{(3)}$ ($V = \mathbb{F}_3^2$, $k = 3$ colors, $84$ triples, explicit totally symmetric quartic map $P : (\mathbb{F}_3^2)^3 \to \mathbb{F}_3$ of total degree $4$ and partial block-degree $3$): $\max_{\bar{r}, c} |W_{\bar{r}, c}| = 1$ (simultaneously $K_{2, 2, 2}^{(3)}$-free across all 3 colors).
4. **Bertrand Reduction & Complexity Bounds:** Verifies the exact integer inequalities $q^a \le k$ and $(2q)^a > k$ across 395 pairs $(a, k)$ for $a \in \{1, \dots, 5\}$, and computes the exact moment orders $m = 3\ell$, block-degree bounds $d = 3\ell^2 - 1$, and variety complexity bounds $M_1, K, M$ for theta graphs $\ell \in \{2, \dots, 6\}$.

*(The asymptotic Lang–Weil dichotomy of Lemma 4 is invoked from [BC18, Lemma 2.7] and is not claimed to be computationally proved by the finite test script.)*

---

## References

- **[ARS99]** N. Alon, L. Rónyai, and T. Szabó, *Norm-graphs: variations and applications*, Journal of Combinatorial Theory, Series B **76** (1999), no. 2, 280–290. DOI: `10.1006/jctb.1999.1906`
- **[Buk15]** B. Bukh, *Random algebraic construction of extremal graphs*, Bulletin of the London Mathematical Society **47** (2015), no. 6, 939–945. DOI: `10.1112/blms/bdv062`
- **[BC18]** B. Bukh and D. Conlon, *Rational exponents in extremal graph theory*, Journal of the European Mathematical Society **20** (2018), no. 7, 1747–1757. DOI: `10.4171/jems/798`
- **[BT20]** B. Bukh and M. Tait, *Turán numbers of theta graphs*, Combinatorics, Probability and Computing **29** (2020), no. 4, 495–507. DOI: `10.1017/S0963548320000012`
- **[CG75]** F. R. K. Chung and R. L. Graham, *On multicolor Ramsey numbers for complete bipartite graphs*, Journal of Combinatorial Theory, Series B **18** (1975), no. 2, 164–169. DOI: `10.1016/0095-8956(75)90043-X`
- **[CLYY26]** Q. Chen, H. Liu, Y. Yang, and K. Ye, *Random algebraic constructions for extremal and Ramsey problems*, arXiv preprint `arXiv:2510.07997v3` (revised September 2026).
- **[Con19]** D. Conlon, *Graphs with few paths of prescribed length between any two vertices*, Bulletin of the London Mathematical Society **51** (2019), no. 6, 1015–1021. DOI: `10.1112/blms.12295`
- **[CJ22]** D. Conlon and O. Janzer, *Rational exponents near two*, Advances in Combinatorics **2022:9** (2022), 10 pp. DOI: `10.19086/aic.2022.9`
- **[CJJKL26]** D. Conlon, O. Janzer, T. Jiang, J. Kim, J. Lee, H. Liu, S. Longbrake, and L. Yepremyan, *A proof of the rational exponents conjecture*, arXiv preprint `arXiv:2610.18713` (October 2026).
- **[Erd64]** P. Erdős, *On extremal problems of graphs and generalized graphs*, Israel Journal of Mathematics **2** (1964), no. 3, 183–190. DOI: `10.1007/BF02759942`
- **[FS83]** R. J. Faudree and M. Simonovits, *On a class of degenerate extremal graph problems*, Combinatorica **3** (1983), no. 1, 83–93. DOI: `10.1007/bf02579343`
- **[JQ23]** T. Jiang and Y. Qiu, *Many Turán exponents via subdivisions*, Combinatorics, Probability and Computing **32** (2023), no. 1, 134–150. DOI: `10.1017/S0963548322000177`
- **[KKL21]** D. Y. Kang, J. Kim, and H. Liu, *On the rational Turán exponents conjecture*, Journal of Combinatorial Theory, Series B **148** (2021), 149–172. DOI: `10.1016/j.jctb.2020.12.003`
- **[KST54]** T. Kővári, V. T. Sós, and P. Turán, *On a problem of K. Zarankiewicz*, Colloquium Mathematicum **3** (1954), no. 1, 50–57. DOI: `10.4064/cm-3-1-50-57`
- **[LW54]** S. Lang and A. Weil, *Number of points of varieties in finite fields*, American Journal of Mathematics **76** (1954), no. 4, 819–827. DOI: `10.2307/2372655`
- **[LM02]** F. Lazebnik and D. Mubayi, *New lower bounds for Ramsey numbers of graphs and hypergraphs*, Advances in Applied Mathematics **28** (2002), no. 3–4, 544–559. DOI: `10.1006/aama.2001.0794`
- **[LL09]** Y. Li and K.-W. Lih, *Multi-color Ramsey numbers of even cycles*, European Journal of Combinatorics **30** (2009), no. 1, 114–118. DOI: `10.1016/j.ejc.2008.02.008`
- **[LW25]** M. Liu and Y. Wang, *Polynomial resultants and Ramsey numbers of a theta graph*, Advances in Applied Mathematics **167** (2025), 102881. DOI: `10.1016/j.aam.2025.102881`
- **[MYZ18]** J. Ma, X. Yuan, and M. Zhang, *Some extremal results on complete degenerate hypergraphs*, Journal of Combinatorial Theory, Series A **154** (2018), 598–609. DOI: `10.1016/j.jcta.2017.10.002`
- **[Rad26]** S. P. Radziszowski, *Small Ramsey Numbers*, The Electronic Journal of Combinatorics, Dynamic Survey **DS1**, Revision #18 (April 24, 2026). DOI: `10.37236/21`
- **[Yan26]** Y. Yang, *Single-graph rational exponents in mixed multicolour Ramsey theory*, arXiv preprint `arXiv:2610.26061` (October 2026).
