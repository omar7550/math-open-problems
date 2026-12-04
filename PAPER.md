# Improved Upper and Lower Bounds for Multicolor Ramsey Numbers of $K_{2, t+1}$ and Complete $r$-Partite Hypergraphs $H^{(r)}(2, t+1)$

**Author:** Omar  
**Date:** December 2026

---

## Abstract

For integers $r \ge 2$, $k \ge 2$, and $t \ge 1$, let $H^{(r)}(2, t + 1)$ denote the complete $r$-partite $r$-uniform hypergraph with $r - 2$ parts of size $1$, one part of size $2$, and one part of size $t + 1$ (so $H^{(2)}(2, t + 1) = K_{2, t + 1}$). Chung and Graham (*J. Combin. Theory Ser. B* 18, 1975) and Lazebnik and Mubayi (*Adv. Appl. Math.* 28, 2002, Theorems 1–2) established the bounds
$$
t k^2 + 1 \le R_k(K_{2, t + 1}) \le t k^2 + k + 2
\qquad\text{and}\qquad
t k^2 - k + 1 \le R_k\bigl(H^{(r)}(2, t + 1); r\bigr) \le t k^2 + k + r \quad (r \ge 3),
$$
where the lower bounds hold whenever $t$ and $k$ are both powers of the same prime $p$. These remain the bounds recorded in Sections 6.6(b) and 7.5(k) of Radziszowski's Dynamic Survey *Small Ramsey Numbers* (rev. #18, April 2026).

We tighten these bounds from both sides:

1. **Universal graph upper bound (Theorem 1):** For all $k \ge 2$ and $t \ge 1$, $R_k(K_{2, t + 1}) \le t k^2 + k + 1$, improving $t k^2 + k + 2$ ([CG75, LM02]) by $1$ for all $t \ge 2$ and giving a self-contained proof at $t = 1$ (where [CG75, Corollary 1] was stated without proof; see also [Irv74]). At $N = t k^2 + k + 1$, exact Jensen–Reiman counting forces every color class to be a $(t k + 1)$-regular graph in which every pair of vertices has exactly $t$ common neighbors, giving $A^2 = (t(k - 1) + 1) I + t J$; the zero-trace divisibility condition on $s = \sqrt{t(k - 1) + 1}$ then forces $s \mid 1$, a contradiction.
2. **Universal hypergraph upper bound (Theorem 2):** By a direct $(r - 2)$-set link reduction $R_k(H^{(r)}(2, t + 1); r) \le R_k(K_{2, t + 1}) + r - 2$, we obtain $R_k(H^{(r)}(2, t + 1); r) \le t k^2 + k + r - 1$ for all $r \ge 2, k \ge 2, t \ge 1$, together with sharper corollaries for $k = 2$ ($4t + r$) and $t = 1$ with even $k \ge 6$ ($k^2 + k + r - 3$) from known graph upper bounds.
3. **Hypergraph algebraic lower bound (Theorem 3):** For all $r \ge 2$ and all $t, k$ powers of the same prime $p$, $R_k(H^{(r)}(2, t + 1); r) \ge t k^2 + 1$, improving Lazebnik and Mubayi's lower bound $t k^2 - k + 1$ by $+k$ vertices for every $r \ge 3$. The construction replaces the product $\prod_{i=1}^r a_i$ in Lazebnik–Mubayi's coloring on $(\mathbb{F}_q^* \times \mathbb{F}_q)/\!\sim$ with the second elementary symmetric polynomial $e_2(a_1, \dots, a_r) = \sum_{1 \le i < j \le r} a_i a_j$ on all of $(\mathbb{F}_q \times \mathbb{F}_q)/\!\sim$, eliminating the zero-coordinate obstruction. Together, Theorems 2 and 3 narrow the $r \ge 3$ bracket from width $2k + r - 1$ to width $k + r - 2$.
4. **Off-diagonal spectral criterion (Theorem 4):** We characterize equality in the off-diagonal Reiman bound for $R(K_{2, t_1+1}, \dots, K_{2, t_k+1})$, prove impossibility of equality for $k = 2$ and arbitrary $t_1, t_2 \ge 1$, and verify computationally that no spectrally admissible partition exists for $4 \le N \le 5{,}000$.

All algebraic checks, finite-field constructions across $12$ parameter tuples, product-coloring negative controls, and off-diagonal spectral audits are independently verified by a zero-float integer Python script.

---

## 1. Introduction and Literature Context

Let $R_k(G; r)$ denote the least positive integer $N$ such that every $k$-coloring of the edges of the complete $r$-uniform hypergraph $K_N^{(r)}$ yields a monochromatic copy of $G$ (writing $R_k(G) := R_k(G; 2)$ for graphs). For integers $r \ge 2$ and $s, t \ge 1$, let $H^{(r)}(s, t)$ denote the complete $r$-partite $r$-uniform hypergraph with $r - 2$ parts of size $1$, one part of size $s$, and one part of size $t$; thus $H^{(2)}(2, t + 1) = K_{2, t + 1}$ and $H^{(2)}(2, 2) = C_4$.

The history of multicolor Ramsey bounds for $K_{2, t + 1}$ and $H^{(r)}(2, t + 1)$ begins with Chung and Graham [CG75], who stated without proof in Theorem 2 that $R_k(K_{2, t + 1}) \le t k^2 + k + 2$ for all $k, t \ge 1$ and in Corollary 1 that $R_k(C_4) \le k^2 + k + 1$ for $k > 1$ (see also Irving [Irv74] for $C_4$). Axenovich, Füredi, and Mubayi [AFM00] proved $R_k(K_{2, t + 1}) \ge t k^2 - O_t(k^{3/2} \log k)$ for fixed $t$. Lazebnik and Mubayi [LM02, Theorems 1–2] proved:
$$
t k^2 + 1 \le R_k(K_{2, t + 1}) \le t k^2 + k + 2, \qquad
t k^2 - k + 1 \le R_k\bigl(H^{(r)}(2, t + 1); r\bigr) \le t k^2 + k + r \quad (r \ge 3),
$$
where the lower bounds hold whenever $t$ and $k$ are powers of the same prime $p$ (and $R_k(C_4) \ge k^2 + 2$ for any prime power $k$). For $t = 1$ ($C_4$), Firke, Kosek, Nash, and Williford [FKNW13] proved the Turán bound $\mathrm{ex}(q^2 + q, C_4) \le \frac{1}{2} q(q + 1)^2 - q$ for even $q$, which implies $R_k(C_4) \le k^2 + k$ for even $k$ (see also Boza [Boza24], credited for this even-$k$ bound in [Rad26, §6.3.2(b)]), and Li and Lin [LL25] sharpened this to $R_k(C_4) \le k^2 + k - 1$ for even $k \ge 6$. For $k = 2$, Exoo, Harborth, and Mengersen [EHM91] proved $R_2(K_{2, t + 1}) \le 4t + 2$ for all $t \ge 1$.

In Radziszowski's Dynamic Survey [Rad26, §§6.6(b), 7.5(k)], the general bounds $R_k(K_{2, t + 1}) \le t k^2 + k + 2$ and $t k^2 - k + 1 \le R_k(H^{(r)}(2, t + 1); r) \le t k^2 + k + r$ remain the best bounds listed. Neither the universal $t k^2 + k + 1$ upper bound for $t \ge 2$ nor the $+k$ hypergraph lower-bound improvement $R_k(H^{(r)}(2, t + 1); r) \ge t k^2 + 1$ ($r \ge 3$) was found stated in the literature surveyed. We note as the closest related algebraic construction a recent $k$-partite Turán hypergraph of Liu [Liu26], which uses the equation $\sum x_{i, 2} = \sum_{i < j} x_{i, 1} x_{j, 1}$ (the second elementary symmetric polynomial $e_2$) to study $\mathrm{ex}(n, K_{k+1}^k, \mathcal{S}^k C_4)$ without coset quotients, colorings, or complete-hypergraph Ramsey bounds.

Both Theorems 1 and 3 are concise refinements of classical arguments—Theorem 1 extends the friendship-theorem spectral trace method to the equality case of Jensen–Reiman counting at $N = t k^2 + k + 1$, and Theorem 3 removes the $\mathbb{F}_q^*$ restriction from Lazebnik–Mubayi's Theorem 4 proof via $e_2$. Together with the direct link reduction of Theorem 2, they tighten both sides of [LM02, Theorems 1–2] uniformly across all $r \ge 2$.

---

## 2. Universal Spectral Upper Bound for $R_k(K_{2, t + 1})$

### Theorem 1

For all integers $k \ge 2$ and $t \ge 1$,
$$
R_k(K_{2, t + 1}) \le t k^2 + k + 1.
$$

#### Proof

Set $N := t k^2 + k + 1$ and $d := t k + 1$, so that $N - 1 = k d$ and $t k = d - 1$. Suppose for contradiction that $K_N$ admits an edge-coloring into $k$ spanning $K_{2, t + 1}$-free graphs $G_1, \dots, G_k$ on vertex set $V$. Write $d_i(v) := \deg_{G_i}(v)$ and let $c_i(u, w)$ be the number of common neighbors of distinct vertices $u, w \in V$ in $G_i$.

**Step 1: Exact Jensen–Reiman counting forces regularity and constant codegree.**  
For every vertex $v \in V$, we have $\sum_{i=1}^k d_i(v) = N - 1 = k d$. Using the exact integer identity
$$
d_i(v)\bigl(d_i(v) - 1\bigr) - d(d - 1) = (2d - 1)\bigl(d_i(v) - d\bigr) + \bigl(d_i(v) - d\bigr)^2
$$
and summing over $i = 1, \dots, k$ yields
$$
\sum_{i=1}^k d_i(v)\bigl(d_i(v) - 1\bigr) = k d(d - 1) + \sum_{i=1}^k \bigl(d_i(v) - d\bigr)^2 \ge k d(d - 1), \tag{1}
$$
with equality if and only if $d_i(v) = d$ for all $i \in \{1, \dots, k\}$. Summing (1) over all $v \in V$ gives
$$
\sum_{i=1}^k \sum_{v \in V} d_i(v)\bigl(d_i(v) - 1\bigr) \ge k N d(d - 1). \tag{2}
$$
On the other hand, since each $G_i$ is $K_{2, t + 1}$-free, every unordered pair $\{u, w\} \in \binom{V}{2}$ satisfies $c_i(u, w) \le t$. Counting cherries ($2$-paths) in $G_i$ by their central vertex versus their endpoints gives
$$
\sum_{v \in V} d_i(v)\bigl(d_i(v) - 1\bigr) = 2 \sum_{\{u, w\} \in \binom{V}{2}} c_i(u, w) \le t N(N - 1) = t N k d = N d(d - 1). \tag{3}
$$
Summing (3) over $i = 1, \dots, k$ yields $\sum_{i=1}^k \sum_{v \in V} d_i(v)(d_i(v) - 1) \le k N d(d - 1)$. Comparing with (2), equality must hold in both (1) and (3) everywhere: every color class $G_i$ is $d$-regular, and every pair of distinct vertices $\{u, w\} \in \binom{V}{2}$ has **exact** codegree $c_i(u, w) = t$ in $G_i$.

**Step 2: Spectral trace obstruction.**  
Let $A$ be the $N \times N$ adjacency matrix of $G_1$. Because $G_1$ is $d$-regular and every distinct pair has exactly $t$ common neighbors,
$$
A^2 = (d - t) I + t J = \bigl(t(k - 1) + 1\bigr) I + t J, \tag{4}
$$
where $I$ is the identity matrix and $J$ is the all-ones matrix. Since $A$ is real symmetric with $A \mathbf{1} = d \mathbf{1}$, $A$ preserves the $(N - 1)$-dimensional orthogonal complement $\mathbf{1}^\perp$. On $\mathbf{1}^\perp$ we have $J = 0$, so (4) gives $A^2|_{\mathbf{1}^\perp} = s^2 I$, where
$$
s := \sqrt{t(k - 1) + 1} > 0.
$$
Hence the eigenvalues of $A$ on $\mathbf{1}^\perp$ lie in $\{+s, -s\}$; let $a$ and $b$ be their respective nonnegative integer multiplicities (with $a + b = N - 1$). Taking the trace of $A$ yields
$$
0 = \mathrm{tr}(A) = d + (a - b) s \implies (b - a) s = d.
$$
Since $d = t k + 1 > 0$ and $s > 0$, we have $b - a \in \mathbb{Z}_{\ge 1}$, so $s = d / (b - a) \in \mathbb{Q}_{> 0}$. Because $s^2 = t(k - 1) + 1 \in \mathbb{Z}$, any rational square root of an integer is an integer; therefore $s \in \mathbb{Z}_{\ge 1}$ and $s \mid d$.

Finally, $s$ divides both $d = t k + 1$ and $s^2 = t(k - 1) + 1$, hence
$$
s \mid (d - s^2) = t,
$$
and therefore
$$
s \mid \bigl(s^2 - t(k - 1)\bigr) = 1.
$$
Thus $s = 1$, whence $t(k - 1) = s^2 - 1 = 0$, contradicting $k \ge 2$ and $t \ge 1$. $\square$

---

## 3. Hypergraph Upper Bounds via Link Reduction

### Lemma 1 (Link Reduction)

For all integers $r \ge 2$, $k \ge 1$, and $t \ge 1$,
$$
R_k\bigl(H^{(r)}(2, t + 1); r\bigr) \le R_k(K_{2, t + 1}) + r - 2.
$$

*Proof.* Set $N := R_k(K_{2, t + 1}) + r - 2$ and consider any $k$-coloring $\chi$ of $K_N^{(r)}$ on vertex set $V$. Fix an arbitrary $(r - 2)$-subset $S \subseteq V$, and define a $k$-coloring $\chi_S$ of the complete graph on $V \setminus S$ by setting $\chi_S(\{u, v\}) := \chi(S \cup \{u, v\})$. Because $|V \setminus S| = R_k(K_{2, t + 1})$, $\chi_S$ contains a monochromatic copy of $K_{2, t + 1}$ with parts $\{u_1, u_2\}$ and $\{w_1, \dots, w_{t + 1}\}$. Adjoining the $r - 2$ singleton parts $\{x\}$ for $x \in S$ yields a monochromatic copy of $H^{(r)}(2, t + 1)$ in $\chi$. $\square$

### Theorem 2 (Hypergraph Upper Bounds)

For all integers $r \ge 2$, $k \ge 2$, and $t \ge 1$,
$$
R_k\bigl(H^{(r)}(2, t + 1); r\bigr) \le t k^2 + k + r - 1.
$$
Moreover, combining Lemma 1 with known graph upper bounds immediately yields the following sharpened special cases for all $r \ge 2$:
1. For $k = 2$ and all $t \ge 1$: $R_2(H^{(r)}(2, t + 1); r) \le 4t + r$ (from $R_2(K_{2, t + 1}) \le 4t + 2$ [EHM91]).
2. For $t = 1$ and all even $k \ge 6$: $R_k(H^{(r)}(2, 2); r) \le k^2 + k + r - 3$ (from $R_k(C_4) \le k^2 + k - 1$ [LL25]).
3. For $t = 1$ and $k \in \{3, 4\}$: $R_3(H^{(r)}(2, 2); r) \le 9 + r$ and $R_4(H^{(r)}(2, 2); r) \le 16 + r$ (from $R_3(C_4) = 11$ and $R_4(C_4) = 18$ [Rad26, §6.3]).

*Proof.* The universal bound follows immediately from Theorem 1 and Lemma 1; items (1)–(3) are immediate corollaries of Lemma 1 and the cited graph bounds. $\square$

---

## 4. Hypergraph Algebraic Lower Bound via Elementary Symmetric Polynomials

In [LM02, Theorem 4], Lazebnik and Mubayi colored $r$-edges of $K_n^{(r)}$ on $V = (\mathbb{F}_q^* \times \mathbb{F}_q) / {\sim}$ ($n = t k^2 - k$ for $r \ge 3$) by $\prod_{i=1}^r a_i - \sum_{i=1}^r b_i \in H_j$. The exclusion of $a_i = 0$ (which costs $k$ vertices for every $r \ge 3$) was necessary solely because a zero coordinate collapses the product $\prod_{i=1}^{r-2} a_i$ to $0$. Replacing the product by the second elementary symmetric polynomial $e_2(a_1, \dots, a_r) = \sum_{1 \le i < \ell \le r} a_i a_\ell$ makes the core shift additive rather than multiplicative, restoring all $k$ deleted vertices for every $r \ge 3$.

### Theorem 3 (Hypergraph Lower Bound)

Let $r \ge 2$ be an integer, and let $k$ and $t$ be powers of the same prime $p$. Then
$$
R_k\bigl(H^{(r)}(2, t + 1); r\bigr) \ge t k^2 + 1.
$$

#### Proof

Set $q := t k$, which is a power of $p$, and let $\mathbb{F} = \mathbb{F}_q$ be the finite field of order $q$. Since the additive group $(\mathbb{F}, +)$ is an elementary abelian $p$-group of order $q = t k$, it contains an additive subgroup $H \le (\mathbb{F}, +)$ of order $t$ with $k$ cosets $H_1, \dots, H_k$ partitioning $\mathbb{F}$.

Define an equivalence relation $\sim$ on $\mathbb{F} \times \mathbb{F}$ by
$$
(a, b) \sim (a', b') \iff a = a' \;\text{ and }\; b - b' \in H,
$$
and let $V := (\mathbb{F} \times \mathbb{F}) / {\sim}$ be the set of equivalence classes $\langle a, b \rangle$. Each equivalence class has size $|H| = t$, so
$$
|V| = \frac{q^2}{t} = \frac{t^2 k^2}{t} = t k^2.
$$
Color each $r$-edge $e = \{\langle a_1, b_1 \rangle, \dots, \langle a_r, b_r \rangle\} \in \binom{V}{r}$ by the unique index $j \in \{1, \dots, k\}$ such that
$$
e_2(a_1, \dots, a_r) - \sum_{i=1}^r b_i \in H_j, \qquad\text{where } e_2(a_1, \dots, a_r) := \sum_{1 \le i < \ell \le r} a_i a_\ell. \tag{5}
$$

**Symmetry and well-definedness.** Both $e_2(a_1, \dots, a_r)$ and $\sum_{i=1}^r b_i$ are symmetric polynomials in the $r$ vertices. If $(a_i', b_i') \sim (a_i, b_i)$ for $1 \le i \le r$, then $a_i' = a_i$ and $b_i' = b_i + \alpha_i$ with $\alpha_i \in H$, so
$$
e_2(a_1', \dots, a_r') - \sum_{i=1}^r b_i' = \left(e_2(a_1, \dots, a_r) - \sum_{i=1}^r b_i\right) - \sum_{i=1}^r \alpha_i \in H_j,
$$
because $H$ is closed under addition and negation. Thus (5) defines a valid $k$-coloring of $K_{t k^2}^{(r)}$.

**Absence of monochromatic $H^{(r)}(2, t + 1)$.** Suppose for contradiction that color $j$ (corresponding to coset $H_j$) contains a copy of $H^{(r)}(2, t + 1)$ consisting of:
- $r - 2$ core vertices $\langle a_1, b_1 \rangle, \dots, \langle a_{r - 2}, b_{r - 2} \rangle \in V$ (empty when $r = 2$),
- two distinct vertices $\langle u_1, v_1 \rangle \ne \langle u_2, v_2 \rangle$ in the part of size $2$, and
- $t + 1$ pairwise distinct vertices $\langle x_1, y_1 \rangle, \dots, \langle x_{t + 1}, y_{t + 1} \rangle$ in the part of size $t + 1$.

Define the core quantities
$$
A := \sum_{i=1}^{r - 2} a_i, \qquad E := \sum_{1 \le i < m \le r - 2} a_i a_m, \qquad B := \sum_{i=1}^{r - 2} b_i
$$
(interpreting empty sums as $0 \in \mathbb{F}$). For every $c \in \{1, 2\}$ and $\ell \in \{1, \dots, t + 1\}$, expanding $e_2$ gives
$$
e_2(a_1, \dots, a_{r - 2}, u_c, x_\ell) = E + A u_c + A x_\ell + u_c x_\ell = (A + u_c) x_\ell + (E + A u_c).
$$
Setting $p_c := A + u_c$ and $s_c := B + v_c - E - A u_c$ ($c = 1, 2$), the condition that the $2(t + 1)$ hyperedges all receive color $j$ becomes
$$
p_1 x_\ell - s_1 - y_\ell \in H_j \qquad\text{and}\qquad p_2 x_\ell - s_2 - y_\ell \in H_j \qquad (\ell = 1, \dots, t + 1). \tag{6}
$$
For each $\ell \in \{1, \dots, t + 1\}$, write $p_1 x_\ell - s_1 - y_\ell = \beta_\ell$ and $p_2 x_\ell - s_2 - y_\ell = \gamma_\ell$ with $\beta_\ell, \gamma_\ell \in H_j$. Since $\beta_\ell, \gamma_\ell$ lie in the same coset $H_j$ of $H$, their difference $\delta_\ell := \beta_\ell - \gamma_\ell$ lies in $H$. Subtracting the two equations eliminates $y_\ell$ and yields
$$
(u_1 - u_2) x_\ell = (p_1 - p_2) x_\ell = (s_1 - s_2) + \delta_\ell. \tag{7}
$$
- If $u_1 = u_2$, then $s_1 - s_2 = (B + v_1 - E - A u_1) - (B + v_2 - E - A u_2) = v_1 - v_2$, so (7) gives $v_1 - v_2 = -\delta_\ell \in H$, contradicting $\langle u_1, v_1 \rangle \ne \langle u_2, v_2 \rangle$.
- Hence $u_1 \ne u_2$ in the field $\mathbb{F}$. By (7), $x_\ell = (u_1 - u_2)^{-1}(s_1 - s_2 + \delta_\ell)$ is uniquely determined by $\delta_\ell \in H$. Once $x_\ell$ is determined, the first inclusion of (6) forces $y_\ell \in (p_1 x_\ell - s_1) - H_j$, a single coset of $H$, so the equivalence class $\langle x_\ell, y_\ell \rangle \in V$ is uniquely determined by $\delta_\ell \in H$.

Since $|H| = t$, there are at most $t$ distinct vertices $\langle x_\ell, y_\ell \rangle \in V$, contradicting the existence of $t + 1$ distinct vertices. Therefore the coloring on $|V| = t k^2$ vertices is $H^{(r)}(2, t + 1)$-free, proving $R_k(H^{(r)}(2, t + 1); r) \ge t k^2 + 1$. $\square$

### Corollary 1 (Narrowed Hypergraph Bracket)

For all $r \ge 3$ and all $t, k$ powers of the same prime $p$,
$$
t k^2 + 1 \le R_k\bigl(H^{(r)}(2, t + 1); r\bigr) \le t k^2 + k + r - 1,
$$
reducing the bracket width from $2k + r - 1$ ([LM02, Theorem 2]) to $k + r - 2$.

---

## 5. Off-Diagonal Spectral Criterion for $R(K_{2, t_1+1}, \dots, K_{2, t_k+1})$

For arbitrary positive integers $t_1, \dots, t_k \ge 1$, the Kővári–Sós–Turán [KST54] and Reiman [Rei58] double-counting edge bound on a $K_{2, t_i + 1}$-free graph $G_i$ on $N$ vertices gives $2 e(G_i) \le \frac{N}{2}(1 + \sqrt{1 + 4 t_i(N - 1)})$, with equality if and only if $G_i$ is $d_i$-regular with $d_i(d_i - 1) = t_i(N - 1)$ and every pair of vertices has exact codegree $t_i$—i.e., $G_i$ is a strongly regular $(N, d_i, t_i, t_i)$-graph (a $(v, k, \lambda)$-graph).

### Theorem 4 (Off-Diagonal Equality Obstruction)

Let $k \ge 2$ and $t_1, \dots, t_k \ge 1$. Any $k$-coloring of $K_N$ avoiding $K_{2, t_i + 1}$ in color $i$ satisfies
$$
2(N - 1) - k \le \sum_{i=1}^k \sqrt{1 + 4 t_i(N - 1)}. \tag{8}
$$
Equality holds in (8) if and only if $K_N$ partitions into $k$ spanning strongly regular $(N, d_i, t_i, t_i)$-graphs with $\sum_{i=1}^k d_i = N - 1$ and $d_i(d_i - 1) = t_i(N - 1)$, in which case $s_i := \sqrt{d_i - t_i}$ is a positive integer dividing both $d_i$ and $t_i$ for every $i \in \{1, \dots, k\}$. In particular:
1. For $k = 2$ and arbitrary $t_1, t_2 \ge 1$, equality in (8) never occurs.
2. For all $k \ge 2$ and $4 \le N \le 5{,}000$, no choice of $t_1, \dots, t_k \ge 1$ admits a spectrally feasible partition $\sum_{i=1}^k d_i = N - 1$ of $(N, d_i, t_i, t_i)$-parameters.

*Proof.* Summing $2 e(G_i) \le \frac{N}{2}(1 + \sqrt{1 + 4 t_i(N - 1)})$ over $i = 1, \dots, k$ against $\sum_{i=1}^k 2 e(G_i) = N(N - 1)$ yields (8), with equality iff every $G_i$ achieves Reiman equality, i.e., $A_i^2 = (d_i - t_i) I + t_i J$ with $2 \le d_i < N - 1$ (indeed, $d_i \le 1$ gives $d_i(d_i - 1) = 0 \ne t_i(N - 1) > 0$, while $d_i = N - 1$ forces $d_j = 0$ for all $j \ne i$, contradicting $k \ge 2$ and $t_j \ge 1$). Applying the zero-trace argument of Theorem 1 to each $A_i$ shows $s_i = \sqrt{d_i - t_i} \in \mathbb{Z}_{\ge 1}$ and $s_i \mid d_i$, hence $s_i \mid (d_i - s_i^2) = t_i$.

For $k = 2$, $G_2 = \overline{G_1}$ is the complement of the strongly regular $(N, d_1, t_1, t_1)$-graph $G_1$. The complement of any strongly regular $(N, d_1, \lambda_1, \mu_1)$-graph is strongly regular with parameters $\lambda_2 = N - 2 - 2 d_1 + \mu_1$ and $\mu_2 = N - 2 d_1 + \lambda_1$. When $\lambda_1 = \mu_1 = t_1$, this forces $\mu_2 - \lambda_2 = 2 \ne 0$, so $G_2$ can never satisfy $\lambda_2 = \mu_2 = t_2$. Item (2) is verified exhaustively in Check 5 of Section 6. $\square$

---

## 6. Exact Computational Verification

The companion verifier `src/verify_bipartite_hypergraph_ramsey.py` (pure Python standard library, exact integer arithmetic only—zero floats, zero `assert` statements, zero true-division operators) certifies five checks:

1. **Check 1 (Theorem 1 spectral trace obstruction):** Verifies exact Jensen–Reiman equality and $\gcd(d, s^2) = \gcd(t k + 1, t(k - 1) + 1) = 1$ across all $2{,}450$ pairs $2 \le k \le 50$, $1 \le t \le 50$.
2. **Check 2 (Theorem 3 $e_2$-coloring):** Builds exact finite fields $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_4, \mathbb{F}_5, \mathbb{F}_8, \mathbb{F}_9$ (checking multiplicative inverses), checks permutation symmetry and coset-shift invariance on sample $r$-edges, and exhaustively checks every $(r - 2)$-core, pair $\{u_1, u_2\}$, and color across $12$ concrete parameter tuples ($r \in \{2, 3, 4\}$, $N = t k^2$ up to $32$), confirming zero monochromatic $H^{(r)}(2, t + 1)$.
3. **Check 3 (Product-coloring negative control):** Runs the identical detector on Lazebnik–Mubayi's product coloring $\prod a_i - \sum b_i$ extended to all of $(\mathbb{F}_q \times \mathbb{F}_q)/\!\sim$ for four $r \ge 3$ cases, confirming monochromatic $H^{(r)}(2, t + 1)$ copies appear on every one.
4. **Check 4 (Theorem 2 & Corollary 1 bracket audit):** Verifies strict improvements and width reductions across $2 \le r \le 6$, $2 \le k \le 20$, $1 \le t \le 20$.
5. **Check 5 (Theorem 4 off-diagonal spectral audit):** Enumerates all spectrally admissible $(N, d, t, t)$ parameter triples for $4 \le N \le 5{,}000$, verifies $\mu_2 - \lambda_2 = 2$ on all complements, and runs exact subset-sum DP confirming $0$ partitions of $N - 1$.

---

## References

- **[AFM00]** M. Axenovich, Z. Füredi, and D. Mubayi, *On generalized Ramsey theory: the bipartite case*, Journal of Combinatorial Theory, Series B **79**(1) (2000), 66–86. DOI: `10.1006/jctb.1999.1948`.
- **[Boza24]** L. Boza, *Exact values and bounds for Ramsey numbers of $C_4$ versus a star graph*, arXiv:2409.12770 (September 2024; rev. June 2026).
- **[CG75]** F. R. K. Chung and R. L. Graham, *On multicolor Ramsey numbers for complete bipartite graphs*, Journal of Combinatorial Theory, Series B **18**(2) (1975), 164–169. DOI: `10.1016/0095-8956(75)90043-X`.
- **[EHM91]** G. Exoo, H. Harborth, and I. Mengersen, *On Ramsey numbers of $K_{2,n}$*, in *Graph Theory, Combinatorics, Algorithms, and Applications* (Y. Alavi, F. R. K. Chung, R. L. Graham, and D. F. Hsu, eds.), SIAM, Philadelphia (1991), 207–211.
- **[FKNW13]** F. A. Firke, P. M. Kosek, E. D. Nash, and J. Williford, *Extremal graphs without 4-cycles*, Journal of Combinatorial Theory, Series B **103** (2013), 327–336.
- **[Irv74]** R. W. Irving, *Generalised Ramsey numbers for small graphs*, Discrete Mathematics **9** (1974), 251–264. DOI: `10.1016/0012-365X(74)90008-9`.
- **[KST54]** T. Kővári, V. T. Sós, and P. Turán, *On a problem of K. Zarankiewicz*, Colloquium Mathematicum **3**(1) (1954), 50–57. DOI: `10.4064/cm-3-1-50-57`.
- **[LL25]** T.-Y. Li and Q.-Z. Lin, *Upper bounds on the multicolor Ramsey numbers $r_k(C_4)$*, Acta Mathematicae Applicatae Sinica, English Series **41**(1) (2025), 286–294. DOI: `10.1007/s10255-023-1074-3`.
- **[Liu26]** D. Liu, *Extremal problems for suspensions of even cycles*, arXiv:2608.22414 (August 2026; v2 October 2026).
- **[LM02]** F. Lazebnik and D. Mubayi, *New lower bounds for Ramsey numbers of graphs and hypergraphs*, Advances in Applied Mathematics **28**(3–4) (2002), 544–559. DOI: `10.1006/aama.2001.0794`.
- **[Rad26]** S. P. Radziszowski, *Small Ramsey Numbers*, The Electronic Journal of Combinatorics, Dynamic Survey DS1, revision #18 (April 24, 2026). DOI: `10.37236/21`.
- **[Rei58]** I. Reiman, *Über ein Problem von K. Zarankiewicz*, Acta Mathematica Academiae Scientiarum Hungaricae **9** (1958), 269–273. DOI: `10.1007/BF02020254`.
