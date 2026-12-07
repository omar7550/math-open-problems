# Quadratic Multicolor Ramsey Lower Bounds for the Pasch Configuration and Even-Parity Octahedra

## Abstract

The *Pasch configuration* $P$ is the $3$-uniform hypergraph on $6$ vertices with $4$ edges $\{abc, bde, cef, adf\}$ (equivalently, the hypergraph dual of $K_4$, or the $3$-uniform even-parity octahedron $O_3$). Axenovich, Gyárfás, Liu, and Mubayi (*Discrete Mathematics* **322** (2014), 69–77, Proposition 32) proved that the $k$-color Ramsey number $r_k(P)$ satisfies $c(k / \log k)^2 < r_k(P) < c' k^4$ and posed improving these estimates as an open problem. Their lower bound relies on randomly covering $K_N^{(3)}$ with permutations of a single Pasch-free $3$-graph of density $\Omega(N^{-1/2})$, which incurs a $(\log k)^2$ loss from their union-bound estimate.

We eliminate the logarithmic factor completely via an explicit, deterministic $2$-block recursive coloring combined with a symmetric finite-field $C_4$-free $q$-coloring of $K_{q^2 + 1}$. More generally, for every uniformity $r \ge 3$, let $O_r$ be the $r$-uniform *even-parity octahedron* on $2r$ vertices $V(O_r) = \bigsqcup_{i=1}^r \{u_{i,0}, u_{i,1}\}$ whose $2^{r-1}$ edges are all transversals $\{u_{1,\epsilon_1}, \dots, u_{r,\epsilon_r}\}$ with $\sum_{i=1}^r \epsilon_i \equiv 0 \pmod 2$ (so $O_3 = P$). We prove both an explicit non-asymptotic quadratic lower bound for all $r \ge 3$ and $k \ge 73(r - 1) + 2$,

$$r_k(O_r) \ge \left\lfloor \left(\frac{k - 1 - 73(r - 1)}{3(r - 1)}\right)^2 \right\rfloor + 1,$$

and the asymptotic lower bound

$$r_k(O_r) \ge \left(\frac{3 - 2\sqrt{2}}{(r - 1)^2} - o(1)\right) k^2 \qquad (k \to \infty).$$

At $r = 3$, this yields

$$r_k(P) \ge \left(\frac{3 - 2\sqrt{2}}{4} - o(1)\right) k^2 \approx 0.0428932 \, k^2,$$

together with the explicit bound $r_k(P) \ge \lfloor ((k - 147)/6)^2 \rfloor + 1$ for all $k \ge 148$. A standalone zero-float Python verifier independently checks the finite-field $C_4$-free colorings of $K_{q^2 + 1}$ for $q \in \{2, 3, 4, 5, 7, 9, 11\}$, exhaustive Pasch-freeness for $6 \le N \le 18$ and $O_4$-freeness for $8 \le N \le 12$, the exact prime-power threshold $q(m) \le \frac{6}{5}\sqrt{m}$ on $368 \le m \le 650$, the algebraic constant brackets, and the exact recurrence through $N = 100{,}000$.

---

## 1. Introduction and Definitions

For an $r$-uniform hypergraph $H$ and a positive integer $k$, the *$k$-color Ramsey number* $r_k(H)$ is the smallest integer $N$ such that every $k$-coloring of the $r$-subsets $\binom{[N]}{r}$ contains a monochromatic copy of $H$.

The *Pasch configuration* (or *quadrilateral*) $P$ is the $3$-uniform hypergraph on $6$ vertices $\{a, b, c, d, e, f\}$ with $4$ edges $\{abc, bde, cef, adf\}$. Equivalently, writing its three independent pairs as $\{u_{1,0}, u_{1,1}\} = \{a, e\}$, $\{u_{2,0}, u_{2,1}\} = \{b, f\}$, and $\{u_{3,0}, u_{3,1}\} = \{c, d\}$, the edges of $P$ are precisely the $4$ transversals $\{u_{1,\epsilon_1}, u_{2,\epsilon_2}, u_{3,\epsilon_3}\}$ satisfying $\epsilon_1 + \epsilon_2 + \epsilon_3 \equiv 0 \pmod 2$.

This description generalizes naturally to every uniformity $r \ge 3$: define the *$r$-uniform even-parity octahedron* $O_r$ to have vertex set
$$V(O_r) := \bigsqcup_{i=1}^r \{u_{i,0}, u_{i,1}\}$$
of size $2r$, and edge set
$$E(O_r) := \left\{\{u_{1,\epsilon_1}, \dots, u_{r,\epsilon_r}\} : (\epsilon_1, \dots, \epsilon_r) \in \{0, 1\}^r,\; \sum_{i=1}^r \epsilon_i \equiv 0 \pmod 2\right\}$$
of size $2^{r-1}$. In particular, $O_3 \cong P$, and $O_r$ is an $r$-partite spanning subhypergraph of the complete $r$-partite $r$-graph $K^{(r)}_{2, \dots, 2}$ containing exactly half of its edges.

Lefmann, Phelps, and Rödl [LPR93] observed that $\mathrm{ex}(N, P) = \Omega(N^{5/2})$ (taking the product of a $C_4$-free bipartite graph with a third vertex class), while Erdős's bound [Er64] $\mathrm{ex}(N, K^{(3)}_{2,2,2}) = O(N^{11/4})$ yields $\mathrm{ex}(N, P) = O(N^{11/4})$. Axenovich, Gyárfás, Liu, and Mubayi [AGLM14, Proposition 32] combined these extremal estimates with a general random-permutation covering lemma to prove
$$c\left(\frac{k}{\log k}\right)^2 < r_k(P) < c' k^4,$$
highlighting the improvement of these bounds as an open problem.

Whereas the complete $r$-partite hypergraph $K^{(r)}_{2, \dots, 2}$ is easily avoided with $O(\sqrt{N})$ colors by assigning each ordered $r$-tuple the color of its two smallest vertices under a $C_4$-free coloring of $K_N$, that one-shot rule fails for the sparser half-octahedron $O_3 = P$: under the linear order $a_1 < b_1 < c_1 < a_2 < b_2 < c_2$, the four edges $\{a_1 b_1 c_1, a_1 b_2 c_2, a_2 b_1 c_2, a_2 b_2 c_1\}$ project via their two smallest elements to the four pairs $\{a_1 b_1, a_1 b_2, b_1 a_2, c_1 a_2\}$, which form a $4$-edge path rather than a $4$-cycle $C_4$.

Our main result overcomes this obstruction with a balanced $2$-block recursion that forces every monochromatic cross-copy of $O_r$ to align its $r$ pairs cleanly across the cut, restoring a complete $K^{(t)}_{2, \dots, 2}$ projection onto one side and reducing the problem back to a $C_4$-free graph coloring.

**Theorem 1 (Main Theorem).** *For every integer $r \ge 3$, let $O_r$ be the $r$-uniform even-parity octahedron (so $O_3 = P$ is the Pasch configuration).*
1. *(Asymptotic bound)* *As $k \to \infty$,*
   $$r_k(O_r) \ge \left(\frac{3 - 2\sqrt{2}}{(r - 1)^2} - o(1)\right) k^2.$$
   *In particular, for the Pasch configuration $P = O_3$,*
   $$r_k(P) \ge \left(\frac{3 - 2\sqrt{2}}{4} - o(1)\right) k^2 \approx 0.0428932 \, k^2.$$
2. *(Explicit non-asymptotic bound)* *For every integer $r \ge 3$ and every integer $k \ge 73(r - 1) + 2$,*
   $$r_k(O_r) \ge \left\lfloor \left(\frac{k - 1 - 73(r - 1)}{3(r - 1)}\right)^2 \right\rfloor + 1.$$
   *In particular, $r_k(P) \ge \lfloor ((k - 147)/6)^2 \rfloor + 1$ for all $k \ge 148$.*

*Remark (Comparison with probabilistic deletion across $r \ge 3$).* Applying the standard probabilistic deletion bound (as recorded in Conlon–Lee–Sidorenko [CLS24, §1]) to $O_r$ ($2r$ vertices, $2^{r-1}$ edges) yields $O_r$-free $r$-graphs of edge density $\Omega_r(N^{-r / (2^{r-1} - 1)})$; combined with the random-permutation covering lemma [AGLM14, Lemma 15(ii)], this implies the non-constructive lower bound $r_k(O_r) = \Omega_r\bigl((k / \log k)^{(2^{r-1} - 1)/r}\bigr)$.
- At **$r = 3$** ($O_3 = P$), deletion gives only $(k / \log k)^1$ and [AGLM14, Proposition 32] gives $(k / \log k)^2$; Theorem 1 strictly improves both to an explicit $\Omega(k^2)$ bound.
- At **$r = 4$** ($O_4$), deletion gives only $(k / \log k)^{7/4}$; Theorem 1 strictly improves this to an explicit $\Omega(k^2)$ bound.
- At **$r \ge 5$**, the non-constructive deletion exponent $(2^{r-1} - 1)/r \ge 3$ exceeds $2$; in this regime Theorem 1's contribution is a completely explicit, deterministic, polynomial-time-computable coloring with exact non-asymptotic threshold $k \ge 73(r - 1) + 2$ rather than an asymptotic improvement over random deletion.

---

## 2. Explicit $C_4$-Free Edge-Colorings of $K_{q^2 + 1}$

Classical $C_4$-free colorings of complete graphs appear in Chung–Graham [CG75, Theorem 3] (giving $(q + 1)$-colorings of $K_{q^2 + q + 1}$ for prime powers $q$) and Lazebnik–Mubayi [LM02, Proof of Theorem 1] (giving $q$-colorings of $K_{q^2 + 1}$ via $(x_1, x_2), (y_1, y_2) \mapsto x_1 y_1 - x_2 - y_2$). For complete self-containment, we record the Lazebnik–Mubayi construction below in the equivalent sign convention $x_2 \mapsto -x_2$, where the finite-vertex coloring is separately affine in each vertex.

**Lemma 1 (Separately Affine $C_4$-Free $q$-Coloring of $K_{q^2 + 1}$, Lazebnik–Mubayi [LM02]).** *For every prime power $q$, there is an explicit symmetric $q$-coloring $\chi_q : \binom{V_q}{2} \to \mathbb{F}_q$ on the vertex set $V_q := \mathbb{F}_q^2 \cup \{\infty\}$ of size $q^2 + 1$ containing no monochromatic $4$-cycle $C_4$.*

*Proof.* Define $\chi_q$ on unordered pairs of distinct vertices of $V_q$ by
$$\chi_q\big((x_1, x_2), (y_1, y_2)\big) := x_1 y_1 + x_2 + y_2 \in \mathbb{F}_q, \qquad \chi_q\big(\infty, (x_1, x_2)\big) := x_1 \in \mathbb{F}_q.$$
Clearly $\chi_q$ is symmetric. Suppose for contradiction that four distinct vertices $u, v, w, z \in V_q$ form a monochromatic $4$-cycle $u - v - w - z - u$ of color $c \in \mathbb{F}_q$.

- **Case 1: $\infty \notin \{u, v, w, z\}$.** Write $u = (u_1, u_2)$, $v = (v_1, v_2)$, $w = (w_1, w_2)$, $z = (z_1, z_2) \in \mathbb{F}_q^2$. From $\chi_q(u, v) = \chi_q(w, v) = c$ and $\chi_q(u, z) = \chi_q(w, z) = c$, subtracting pairs gives
  $$(u_1 - w_1) v_1 + (u_2 - w_2) = 0, \qquad (u_1 - w_1) z_1 + (u_2 - w_2) = 0.$$
  Subtracting these two equations yields $(u_1 - w_1)(v_1 - z_1) = 0$ in the field $\mathbb{F}_q$. If $u_1 = w_1$, then the first equation forces $u_2 = w_2$, so $u = w$, a contradiction. If $v_1 = z_1$, then subtracting $\chi_q(u, v) = c$ from $\chi_q(u, z) = c$ forces $v_2 = z_2$, so $v = z$, a contradiction.

- **Case 2: $\infty \in \{u, v, w, z\}$.** Without loss of generality $u = \infty$, so $v, w, z \in \mathbb{F}_q^2$. From $\chi_q(\infty, v) = \chi_q(\infty, z) = c$ we obtain $v_1 = z_1 = c$. From $\chi_q(v, w) = \chi_q(z, w) = c$ we then obtain
  $$c w_1 + v_2 + w_2 = c = c w_1 + z_2 + w_2 \implies v_2 = z_2,$$
  so $v = z$, a contradiction. $\square$

For any integer $m \ge 2$, let $q(m)$ denote the smallest prime power $q$ such that $q^2 + 1 \ge m$. Restricting $\chi_{q(m)}$ to any $m$-element subset of $V_{q(m)}$ yields a $C_4$-free $q(m)$-coloring of $E(K_m)$.

---

## 3. Structural Properties of $O_r$ and the Recursive $2$-Block Coloring

We record three elementary structural lemmas for $O_r$ ($r \ge 3$).

**Lemma 2 (Connectivity of $O_r$).** *For every integer $r \ge 3$, the hypergraph $O_r$ is connected (in fact, every two vertices lie at distance at most $2$).*

*Proof.* Let $x = u_{i, \alpha}$ and $y = u_{j, \beta}$ be two distinct vertices of $O_r$. If $i \ne j$, pick a third index $s \in \{1, \dots, r\} \setminus \{i, j\}$ (which exists since $r \ge 3$), set $\epsilon_\ell = 0$ for all $\ell \notin \{i, j, s\}$, and choose $\epsilon_s \in \{0, 1\}$ so that $\alpha + \beta + \epsilon_s \equiv 0 \pmod 2$; the resulting edge of $O_r$ contains both $x$ and $y$. If $i = j$ (so $\alpha \ne \beta$), pick any $k \ne i$; by the first case both $u_{i,0}$ and $u_{i,1}$ share an edge with $u_{k,0}$, so $x$ and $y$ have distance $2$. $\square$

**Lemma 3 (Cut Alignment of $O_r$).** *Let $r \ge 3$, let $V(O_r) = A \sqcup B$ be a bipartition of the vertex set of $O_r$, and suppose there is an integer $t \in \{1, \dots, r - 1\}$ such that $|e \cap A| = t$ for every edge $e \in E(O_r)$. Then every part $U_i := \{u_{i,0}, u_{i,1}\}$ ($1 \le i \le r$) satisfies either $U_i \subseteq A$ or $U_i \subseteq B$. Consequently, $A$ is the union of exactly $t$ full parts $U_i$, and $B$ is the union of the remaining $r - t$ full parts.*

*Proof.* Set $x_i := |U_i \cap A| \in \{0, 1, 2\}$ for each $i \in \{1, \dots, r\}$, and suppose for contradiction that the set $S := \{i : x_i = 1\}$ is nonempty. For each $i \in S$, let $\sigma_i \in \{0, 1\}$ be the unique index with $u_{i, \sigma_i} \in A$ and set $\bar{\sigma}_i := 1 - \sigma_i$, so that $u_{i, \bar{\sigma}_i} \in B$.

- **Case 1: $|S| = 1$.** Say $S = \{1\}$. Choose $(\epsilon_2, \dots, \epsilon_r) \in \{0, 1\}^{r-1}$ freely in two ways so that $\sigma_1 + \sum_{j=2}^r \epsilon_j \equiv 0 \pmod 2$ and $\bar{\sigma}_1 + \sum_{j=2}^r \epsilon'_j \equiv 0 \pmod 2$ (possible since $r \ge 2$). Because $x_j \in \{0, 2\}$ for all $j \ge 2$, every transversal contributes the same count $c := |\{j \ge 2 : x_j = 2\}|$ from parts $2, \dots, r$. The two resulting edges $e_1, e_2 \in E(O_r)$ satisfy $|e_1 \cap A| = c + 1$ and $|e_2 \cap A| = c$, contradicting $|e \cap A| = t$ for all $e \in E(O_r)$.

- **Case 2: $|S| \ge 2$.** Say $1, 2 \in S$. Because $r \ge 3$, we can choose $(\epsilon_3, \dots, \epsilon_r) \in \{0, 1\}^{r-2}$ such that $\sigma_1 + \sigma_2 + \sum_{j=3}^r \epsilon_j \equiv 0 \pmod 2$. Since $\bar{\sigma}_1 + \bar{\sigma}_2 = (1 - \sigma_1) + (1 - \sigma_2) \equiv \sigma_1 + \sigma_2 \pmod 2$, **both**
  $$e_1 := \{u_{1,\sigma_1}, u_{2,\sigma_2}, u_{3,\epsilon_3}, \dots, u_{r,\epsilon_r}\} \quad \text{and} \quad e_2 := \{u_{1,\bar{\sigma}_1}, u_{2,\bar{\sigma}_2}, u_{3,\epsilon_3}, \dots, u_{r,\epsilon_r}\}$$
  belong to $E(O_r)$. However, $|e_1 \cap A| - |e_2 \cap A| = 2 - 0 = 2 \ne 0$, a contradiction.

Thus $S = \emptyset$, so $x_i \in \{0, 2\}$ for all $i$. Every edge $e \in E(O_r)$ intersects $A$ in $|\{i : x_i = 2\}|$ vertices, forcing $|\{i : x_i = 2\}| = t$. $\square$

**Lemma 4 (Two-Smallest-Elements Projection of $K^{(t)}_{2, \dots, 2}$).** *Let $t \ge 2$, let $(W, <)$ be a linearly ordered finite set of size $m \ge 2$, and let $\chi : \binom{W}{2} \to [q]$ be a $C_4$-free edge-coloring. Define a $q$-coloring $\tilde{\chi} : \binom{W}{t} \to [q]$ by setting*
$$\tilde{\chi}(\{w_1 < w_2 < \dots < w_t\}) := \chi(w_1, w_2).$$
*Then $\tilde{\chi}$ contains no monochromatic copy of $K^{(t)}_{2, \dots, 2}$.*

*Proof.* Suppose for contradiction that $t$ pairwise disjoint $2$-element subsets $U_1, \dots, U_t \subseteq W$ span a monochromatic copy of $K^{(t)}_{2, \dots, 2}$ of color $c$ under $\tilde{\chi}$. Write each part as $U_i = \{a_i, b_i\}$ with $a_i < b_i$, and relabel the $t$ parts so that $b_1 < b_2 < b_3 < \dots < b_t$.

Now consider the four $t$-element transversals obtained by choosing one vertex from $\{a_1, b_1\}$, one vertex from $\{a_2, b_2\}$, and fixing $b_3, \dots, b_t$ in the remaining $t - 2$ parts (vacuously empty if $t = 2$):
$$e_{00} = \{a_1, a_2, b_3, \dots, b_t\}, \quad e_{01} = \{a_1, b_2, b_3, \dots, b_t\}, \quad e_{10} = \{b_1, a_2, b_3, \dots, b_t\}, \quad e_{11} = \{b_1, b_2, b_3, \dots, b_t\}.$$
Because $a_1 < b_1 < b_2 < b_3 < \dots < b_t$ and $a_2 < b_2 < b_3 < \dots < b_t$, every element of $\{a_1, b_1, a_2, b_2\}$ is strictly smaller than every element of $\{b_3, \dots, b_t\}$. Therefore, the two smallest elements of $e_{00}, e_{01}, e_{10}, e_{11}$ are precisely $\{a_1, a_2\}$, $\{a_1, b_2\}$, $\{b_1, a_2\}$, and $\{b_1, b_2\}$, respectively. Since all four $t$-sets have color $c$ under $\tilde{\chi}$, the four pairs form a monochromatic $4$-cycle $a_1 - a_2 - b_1 - b_2 - a_1$ in $\chi$, contradicting $C_4$-freeness of $\chi$. $\square$

We now construct our recursive $O_r$-free coloring of $K_N^{(r)}$.

**Proposition 1 (Recursive $O_r$-Free Coloring).** *Fix $r \ge 3$ and define integers $f_r(N)$ recursively for $N \ge 1$ by*
$$f_r(N) := 1 \quad (1 \le N \le 2r - 1), \qquad f_r(N) := f_r(\lceil N/2 \rceil) + (r - 2) \, q(\lfloor N/2 \rfloor) + q(\lceil N/2 \rceil) \quad (N \ge 2r).$$
*Then for every $N \ge 1$, there exists an $f_r(N)$-coloring of $\binom{[N]}{r}$ containing no monochromatic copy of $O_r$. In particular, $r_{f_r(N)}(O_r) \ge N + 1$.*

*Proof.* We proceed by strong induction on $N$. For $N \le 2r - 1$, $K_N^{(r)}$ has fewer than $2r = |V(O_r)|$ vertices, so a single color avoids $O_r$.

Now let $N \ge 2r$, and partition $[N] = A \sqcup B$ with $|A| = \lfloor N/2 \rfloor \ge r \ge 3$ and $|B| = \lceil N/2 \rceil \ge r \ge 3$, equipped with their inherited linear orders. By induction, there exist $O_r$-free colorings of $\binom{A}{r}$ and $\binom{B}{r}$ using the **same** internal palette $\mathcal{P}_{\mathrm{in}}$ of size $f_r(\lceil N/2 \rceil)$ (since $f_r(\lfloor N/2 \rfloor) \le f_r(\lceil N/2 \rceil)$ by an immediate induction, as both $\lceil \cdot / 2 \rceil$ and $q(\cdot)$ are non-decreasing).

By Lemma 1, fix $C_4$-free colorings $\chi_A : \binom{A}{2} \to [q(|A|)]$ and $\chi_B : \binom{B}{2} \to [q(|B|)]$. Allocate $r - 1$ pairwise disjoint cross-palettes $\mathcal{P}_1, \mathcal{P}_2, \dots, \mathcal{P}_{r-1}$, also disjoint from $\mathcal{P}_{\mathrm{in}}$, where $|\mathcal{P}_1| = q(|B|)$ and $|\mathcal{P}_t| = q(|A|)$ for each $t \in \{2, \dots, r - 1\}$. The total number of colors used is $f_r(\lceil N/2 \rceil) + (r - 2) q(\lfloor N/2 \rfloor) + q(\lceil N/2 \rceil) = f_r(N)$. Color each $r$-subset $e \in \binom{[N]}{r}$ according to $t := |e \cap A|$:
- If $t = 0$ or $t = r$, use the recursive coloring inside $B$ or $A$ (palette $\mathcal{P}_{\mathrm{in}}$).
- If $t = 1$, then $|e \cap B| = r - 1 \ge 2$; assign $e$ the color $\tilde{\chi}_B(e \cap B) \in \mathcal{P}_1$ (Lemma 4 applied to $B$).
- If $t \in \{2, \dots, r - 1\}$, assign $e$ the color $\tilde{\chi}_A(e \cap A) \in \mathcal{P}_t$ (Lemma 4 applied to $A$).

Suppose for contradiction that this coloring contains a monochromatic copy $H \cong O_r$. All edges of $H$ must receive colors from a single palette:
- If the color lies in $\mathcal{P}_{\mathrm{in}}$, every edge of $H$ lies wholly in $A$ or wholly in $B$. Since $O_r$ is connected (Lemma 2), either $V(H) \subseteq A$ or $V(H) \subseteq B$, contradicting the induction hypothesis.
- If the color lies in $\mathcal{P}_t$ for some $t \in \{2, \dots, r - 1\}$, then every edge $e \in E(H)$ satisfies $|e \cap A| = t$. By Lemma 3, $V(H) \cap A$ is the union of $t$ full parts $U_{i_1}, \dots, U_{i_t}$ of $H$, and $V(H) \cap B$ is the union of $r - t \ge 1$ full parts, say containing $U_{j_0}$. For every choice of $(\epsilon_{i_1}, \dots, \epsilon_{i_t}) \in \{0, 1\}^t$, fixing arbitrary choices in the remaining $r - t - 1$ parts of $B$ and choosing $\epsilon_{j_0} \in \{0, 1\}$ to make the total parity sum even produces an edge $e \in E(H)$ with $e \cap A = \{u_{i_1, \epsilon_{i_1}}, \dots, u_{i_t, \epsilon_{i_t}}\}$. Hence the sets $\{e \cap A : e \in E(H)\}$ form a monochromatic copy of $K^{(t)}_{2, \dots, 2}$ in $\tilde{\chi}_A$ on $A$, contradicting Lemma 4.
- If the color lies in $\mathcal{P}_1$, then every edge $e \in E(H)$ satisfies $|e \cap B| = r - 1 \ge 2$, and the identical argument (exchanging $A$ and $B$, using the $1$ full part in $A$ to balance parity) produces a monochromatic copy of $K^{(r-1)}_{2, \dots, 2}$ in $\tilde{\chi}_B$ on $B$, again contradicting Lemma 4.

Therefore the coloring is $O_r$-free. $\square$

---

## 4. Asymptotic and Non-Asymptotic Analysis (Proof of Theorem 1)

**Proof of Theorem 1.** Fix $r \ge 3$ and $N \ge 2r$. Define the sequence $N_0 := N$ and $N_{j+1} := \lceil N_j / 2 \rceil$ for $j \ge 0$, and let $L \ge 1$ be the least index such that $N_L \le 2r - 1$.

First, we claim that for every $j \ge 0$,
$$N_j \le \frac{N - 1}{2^j} + 1.$$
Indeed, equality holds at $j = 0$; inductively, since $N_j$ is an integer, $N_{j+1} - 1 = \lceil N_j / 2 \rceil - 1 = \lfloor (N_j - 1) / 2 \rfloor \le (N_j - 1) / 2 \le (N - 1) / 2^{j+1}$. Since $q(\lfloor N_{j-1} / 2 \rfloor) \le q(\lceil N_{j-1} / 2 \rceil) = q(N_j)$, unwinding Proposition 1 gives
$$f_r(N) \le 1 + (r - 1) \sum_{j=1}^L q(N_j).$$

**Part 1 (Asymptotic bound).** By the Prime Number Theorem, for every $\varepsilon > 0$ there exists $M(\varepsilon) \ge 2$ such that every integer $m \ge M(\varepsilon)$ admits a prime $p$ with $\sqrt{m} \le p \le (1 + \varepsilon)\sqrt{m}$, whence $p^2 + 1 > m$ and $q(m) \le (1 + \varepsilon)\sqrt{m}$. For each $1 \le j \le L$:
- If $N_j \ge M(\varepsilon)$, then $q(N_j) \le (1 + \varepsilon)\sqrt{N_j} \le (1 + \varepsilon)\left(\frac{\sqrt{N}}{2^{j/2}} + 1\right)$.
- If $N_j < M(\varepsilon)$, then $q(N_j) \le q(M(\varepsilon))$.

Because $N_{L-1} \ge 2r \ge 6$, we have $2^{L-1} \le N - 1$, so $L = O(\log N)$. Summing over $j = 1, \dots, L$ and using $\sum_{j=1}^\infty 2^{-j/2} = \frac{1/\sqrt{2}}{1 - 1/\sqrt{2}} = \sqrt{2} + 1$ gives
$$f_r(N) \le (1 + \varepsilon)(r - 1)(\sqrt{2} + 1)\sqrt{N} + O_{\varepsilon, r}(\log N).$$
Since $\varepsilon > 0$ is arbitrary, $f_r(N) \le \big((r - 1)(\sqrt{2} + 1) + o(1)\big)\sqrt{N}$ as $N \to \infty$. Given any large $k$, the largest integer $N$ with $f_r(N) \le k$ therefore satisfies $N \ge \left(\frac{1}{(r - 1)^2(\sqrt{2} + 1)^2} - o(1)\right) k^2$. Since $(\sqrt{2} + 1)^{-2} = (\sqrt{2} - 1)^2 = 3 - 2\sqrt{2}$, Proposition 1 yields
$$r_k(O_r) \ge N + 1 \ge \left(\frac{3 - 2\sqrt{2}}{(r - 1)^2} - o(1)\right) k^2.$$
At $r = 3$, $\frac{3 - 2\sqrt{2}}{4} \in (0.0428932, 0.0428933)$.

**Part 2 (Explicit non-asymptotic bound).** By Nagura's theorem [Na52], for every real $x \ge 25$ there exists a prime $p$ with $x < p < \frac{6}{5} x$. Taking $x = \sqrt{m - 1}$ for any integer $m \ge 626$ gives a prime $p$ with $p^2 + 1 > m$ and $p < \frac{6}{5}\sqrt{m - 1} < \frac{6}{5}\sqrt{m}$, so $q(m) \le \frac{6}{5}\sqrt{m}$. For $368 \le m \le 650$, three prime powers suffice directly (and are also independently verified for every $368 \le m \le 650$ in Section 5, Check 3):
- $q = 23$ covers $368 \le m \le 530$, since $23^2 + 1 = 530$ and $25 \cdot 23^2 = 13{,}225 \le 13{,}248 = 36 \cdot 368$;
- $q = 25 = 5^2$ covers $531 \le m \le 626$, since $25^2 + 1 = 626$ and $25 \cdot 25^2 = 15{,}625 \le 19{,}116 = 36 \cdot 531$;
- $q = 27 = 3^3$ covers $627 \le m \le 650$, since $27^2 + 1 = 730$ and $25 \cdot 27^2 = 18{,}225 \le 22{,}572 = 36 \cdot 627$.
Hence $q(m) \le \frac{6}{5}\sqrt{m}$ holds for **all** $m \ge 368$.

Split the sum $\sum_{j=1}^L q(N_j)$ at the first index $s \in \{1, \dots, L\}$ with $N_s \le 367$, setting $s := L + 1$ if $N_j \ge 368$ for all $1 \le j \le L$ (in which case the tail sum is empty and equals $0 \le 73$):
- **Large terms ($1 \le j < s$, so $N_j \ge 368$):** Since $368 \le N_j \le \frac{N - 1}{2^j} + 1$, we have $\frac{N - 1}{2^j} \ge 367$ and hence $N_j \le \frac{368}{367} \cdot \frac{N - 1}{2^j} < \frac{368}{367} \cdot \frac{N}{2^j}$. Therefore,
  $$\sum_{j=1}^{s - 1} q(N_j) \le \frac{6}{5}\sqrt{\frac{368}{367}}\sum_{j=1}^{\infty} \frac{\sqrt{N}}{2^{j/2}} = \frac{6}{5}\sqrt{\frac{368}{367}}(\sqrt{2} + 1)\sqrt{N} < 3\sqrt{N},$$
  where the strict inequality $\frac{6}{5}\sqrt{\frac{368}{367}}(\sqrt{2} + 1) < 3$ reduces after squaring and clearing denominators to $2 \cdot 2944^2 = 17{,}334{,}272 < 22{,}648{,}081 = 4759^2$.
- **Tail terms ($s \le j \le L$, if $s \le L$, so $N_s \le 367$):** Because $m \mapsto \lceil m/2 \rceil$ and $q(\cdot)$ are both non-decreasing, we have $q(N_s) \le q(367) = 23$, and the subsequent iterates $N_{s+1}, \dots, N_L$ (all $\ge \lceil 2r / 2 \rceil \ge 3 > 2$) are bounded termwise by the iterates $N_1(367), \dots, N_8(367)$ starting from $N_0(367) = 367$ down to $N_8(367) = 2$ (namely $184, 92, 46, 23, 12, 6, 3, 2$, with $q$-values $16, 11, 7, 5, 4, 3, 2, 2$ summing to $50$). Thus $\sum_{j=s}^L q(N_j) \le \sum_{j=0}^8 q(N_j(367)) = 23 + 50 = 73$.

Combining both ranges yields, for every $r \ge 3$ and every $N \ge 1$ (trivially for $1 \le N < 2r$ since $f_r(N) = 1$),
$$f_r(N) \le 1 + (r - 1)\big(3\sqrt{N} + 73\big).$$
For any integer $k \ge 73(r - 1) + 2$, set $N := \left\lfloor \left(\frac{k - 1 - 73(r - 1)}{3(r - 1)}\right)^2 \right\rfloor \ge 0$. If $N = 0$ (which occurs for $73(r - 1) + 2 \le k \le 76(r - 1)$), then $r_k(O_r) \ge 2r > 1 = N + 1$ holds trivially because $O_r$ has $2r$ vertices. Otherwise $N \ge 1$, and $3(r - 1)\sqrt{N} \le k - 1 - 73(r - 1)$ implies $f_r(N) \le k$, so Proposition 1 yields $r_k(O_r) \ge N + 1$. $\square$

---

## 5. Exact Zero-Float Verification

The standalone script `src/verify_pasch_octahedron_ramsey.py` uses only `sys` from the Python standard library (zero floating-point literals or operations, zero true division `/`, zero `assert` statements) and executes four independent checks deterministically under both `python3 -I -B` and `python3 -I -B -O`:

1. **Check 1 (Lemma 1):** Verifies all finite-field axioms and zero monochromatic $C_4$ for the symmetric separately affine coloring $\chi_q$ on $K_{q^2 + 1}$ (including vertex $\infty$) for all $q \in \{2, 3, 4, 5, 7, 9, 11\}$ (covering both prime fields $\mathbb{F}_p$ and explicit extension fields $\mathbb{F}_4, \mathbb{F}_9$).
2. **Check 2 (Proposition 1):** Exhaustively constructs the recursive $2$-block coloring and verifies zero monochromatic Pasch configurations $P = O_3$ on $K_N^{(3)}$ for all $6 \le N \le 18$ (all $30 \binom{N}{6}$ copies; $f_3(18) = 11$) and zero monochromatic $O_4$ on $K_N^{(4)}$ for all $8 \le N \le 12$ (all $210 \binom{N}{8}$ copies; $f_4(12) = 10$).
3. **Check 3 (Theorem 1 constants):** Independently verifies $q(m) \le \frac{6}{5}\sqrt{m}$ for every integer $368 \le m \le 650$ (complementing the direct $\{23, 25, 27\}$ cover and joining Nagura's theorem at $m = 626$, $\sqrt{625} = 25$), verifies the exact finite tail sum $\sum_{j=0}^8 q(N_j(367)) = 23 + 50 = 73$ (from $N_0(367) = 367$ down to $N_8(367) = 2$), verifies the exact integer inequality $2 \cdot 2944^2 = 17{,}334{,}272 < 22{,}648{,}081 = 4759^2$ certifying $\frac{6}{5}\sqrt{\frac{368}{367}}(\sqrt{2} + 1) < 3$, and certifies $\frac{3 - 2\sqrt{2}}{4} \in (0.0428932, 0.0428933)$.
4. **Check 4 (Recurrence check):** Evaluates $f_r(N)$ exactly for $1 \le N \le 100{,}000$ and $r \in \{3, 4, 5\}$, confirming the non-asymptotic bound everywhere and reporting $f_3(100{,}000) = 1569$ ($f_3/\sqrt{N} \approx 4.9616$), $f_4(100{,}000) = 2347$ ($7.4218$), and $f_5(100{,}000) = 3129$ ($9.8947$).

The general proofs of Lemmas 1–4, Proposition 1, and Theorem 1 (including the Prime Number Theorem, Nagura's theorem [Na52], and the direct $\{23, 25, 27\}$ cover on $368 \le m \le 650$) are established analytically above, with Check 3 providing an independent computational verification of the finite prime-power range, tail sum, and algebraic inequalities.

---

## References

- **[AGLM14]** M. Axenovich, A. Gyárfás, H. Liu, and D. Mubayi, *Multicolor Ramsey numbers for triple systems*, Discrete Mathematics **322** (2014), 69–77. DOI: `10.1016/j.disc.2014.01.004`.
- **[CG75]** F. R. K. Chung and R. L. Graham, *On multicolor Ramsey numbers for complete bipartite graphs*, Journal of Combinatorial Theory, Series B **18** (1975), 164–169. DOI: `10.1016/0095-8956(75)90043-X`.
- **[CLS24]** D. Conlon, J. Lee, and A. Sidorenko, *Extremal numbers and Sidorenko's conjecture*, International Mathematics Research Notices **2024**(13) (2024), 10285–10297. DOI: `10.1093/imrn/rnae071`.
- **[Er64]** P. Erdős, *On extremal problems of graphs and generalized graphs*, Israel Journal of Mathematics **2** (1964), 183–190. DOI: `10.1007/BF02759942`.
- **[LM02]** F. Lazebnik and D. Mubayi, *New lower bounds for Ramsey numbers of graphs and hypergraphs*, Advances in Applied Mathematics **28** (2002), 544–559. DOI: `10.1006/aama.2001.0794`.
- **[LPR93]** H. Lefmann, K. T. Phelps, and V. Rödl, *Extremal problems for triple systems*, Journal of Combinatorial Designs **1** (1993), 379–394. DOI: `10.1002/jcd.3180010506`.
- **[Na52]** J. Nagura, *On the interval containing at least one prime number*, Proceedings of the Japan Academy **28** (1952), 177–181. DOI: `10.3792/pja/1195570997`.
