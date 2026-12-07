# Exact Asymptotics for Multicolor Girth-5 and Linear Berge-$C_4$ 3-Uniform Hypergraph Ramsey Numbers

## Abstract

DeStefano, Mahon, Simutis, and Tait (*Electron. J. Combin.* **29**(4), 2022, #P4.26; cited in Radziszowski's Dynamic Survey DS1 rev. #18, §7.3(f)) determined the order of magnitude of multicolor Ramsey numbers for short Berge cycles and explicitly asked whether the multicolor Ramsey number of $3$-uniform hypergraphs of girth at least $5$ satisfies $R_3(\{\mathcal{B}(C_2), \mathcal{B}(C_3), \mathcal{B}(C_4)\}; k) \sim k^{2/3}$, matching the extremal density $\operatorname{ex}_3(n, \{\mathcal{B}(C_2), \mathcal{B}(C_3), \mathcal{B}(C_4)\}) \sim \frac{1}{6} n^{3/2}$ of Lazebnik and Verstraëte (*Electron. J. Combin.* **10**, 2003, #R25). We resolve this problem in the affirmative and prove the exact asymptotic formula
$$R_3\bigl(\{\mathcal{B}(C_2), \mathcal{B}(C_3), \mathcal{B}(C_4)\}; k\bigr) = (1 + o(1)) \, k^{2/3},$$
with explicit non-asymptotic bounds $k^{2/3} - O(k^{0.509}) \le R_3(\{\mathcal{B}(C_2), \mathcal{B}(C_3), \mathcal{B}(C_4)\}; k) \le \lfloor k^{2/3} + k^{1/3} \rfloor + 2$. Our lower-bound construction takes a projective $3$-space $L \cong \mathbb{P}^3(\mathbb{F}_q)$ inside $\mathbb{P}(\operatorname{Sym}_3(\mathbb{F}_q))$ orthogonal to a non-degenerate trace-form pencil from $\mathbb{F}_{q^3}/\mathbb{F}_q$. We prove that $L$ contains a unique rank-$1$ matrix $[r_0 r_0^T]$ and exactly $q^2$ rank-$2$ matrices in bijection with the points of the affine plane $AG(2, q) = PG(2, q) \setminus r_0^\perp$. The $q^3 + q$ non-singular forms in $L$ yield girth-$5$ self-polar-triangle hypergraphs covering all but a residual $3$-graph $\mathcal{R}$ of maximum codegree $\Delta_2(\mathcal{R}) \le 6q - 1$, which is then colored with at most $\lceil 45 q^{7/3} \rceil$ additional girth-$5$ color classes via the asymmetric Lovász Local Lemma.

As immediate consequences: (i) combining our construction with the linear Turán theorem of Ergemlidze, Győri, and Methuku (*J. Combin. Theory Ser. A* **163**, 2019, 163–181), we also obtain the exact asymptotic multicolor Ramsey number for linear Berge-$C_4$-free $3$-graphs, $R_3(\{\mathcal{B}(C_2), \mathcal{B}(C_4)\}; k) = (1 + o(1)) \, k^{2/3}$; and (ii) for unrestricted Berge-$C_4$ $3$-graphs, we improve the multicolor Ramsey lower bound of DeStefano–Mahon–Simutis–Tait from $(0.63756 - o(1)) k^{2/3}$ to $(1 - o(1)) k^{2/3}$.

---

## 1. Introduction and Main Results

For a graph $G$, an $r$-uniform hypergraph $\mathcal{H} = (V(\mathcal{H}), E(\mathcal{H}))$ is a *Berge copy* of $G$ (written $\mathcal{B}(G)$ for the family of all $r$-uniform Berge copies of $G$) if $V(G) \subseteq V(\mathcal{H})$ and there is a bijection $\varphi : E(G) \to E(\mathcal{H})$ such that $e \subseteq \varphi(e)$ for every $e \in E(G)$. A $3$-uniform hypergraph is *linear* if every two hyperedges intersect in at most one vertex (equivalently, it contains no Berge $2$-cycle $\mathcal{B}(C_2)$), and it has *girth at least $5$* if it contains no member of $\mathcal{G}_4 := \{\mathcal{B}(C_2), \mathcal{B}(C_3), \mathcal{B}(C_4)\}$.

Given a family $\mathcal{F}$ of $3$-uniform hypergraphs and a positive integer $k$, the *$k$-color Ramsey number* $R_3(\mathcal{F}; k)$ is the least integer $N$ such that every $k$-coloring of the hyperedges of the complete $3$-uniform hypergraph $K_N^{(3)}$ contains a monochromatic copy of some member of $\mathcal{F}$. Equivalently, $R_3(\mathcal{F}; k) > N$ if and only if $E(K_N^{(3)})$ can be covered (or partitioned) by $k$ $\mathcal{F}$-free $3$-uniform hypergraphs on $N$ vertices.

Lazebnik and Verstraëte **[LV03]** proved that the Turán number of $3$-uniform hypergraphs of girth at least $5$ satisfies
$$\operatorname{ex}_3(N, \mathcal{G}_4) = \left(\frac{1}{6} + o(1)\right) N^{3/2},$$
with an algebraic lower bound realized on $PG(2, q)$ ($q$ an odd prime power) by taking the edges to be self-polar triangles (orthogonal bases of $\mathbb{F}_q^3$ with respect to a non-degenerate symmetric bilinear form). Ergemlidze, Győri, and Methuku **[EGM19, Theorem 2]** strengthened the upper bound by showing that even forbidding only $\mathcal{B}(C_2)$ and $\mathcal{B}(C_4)$ gives the same asymptotic constant:
$$\operatorname{ex}_3^{\mathrm{lin}}(N, \mathcal{B}(C_4)) = \operatorname{ex}_3\bigl(N, \{\mathcal{B}(C_2), \mathcal{B}(C_4)\}\bigr) = \frac{1}{6} N^{3/2} + O(N).$$

DeStefano, Mahon, Simutis, and Tait **[DeMST22]** (recorded in Radziszowski's Dynamic Survey **[DS1.18, §7.3(f)]**) determined the order of magnitude $R_3(\mathcal{B}(C_4); k) = \Theta(k^{2/3})$ and derived the explicit lower bound
$$R_3(\mathcal{B}(C_4); k) \ge \left(\frac{(3\sqrt{2} - 4)(3\sqrt{3} - 1)}{2} - o(1)\right)^{2/3} k^{2/3} \approx 0.63756 \, k^{2/3}.$$
In Section 5 of **[DeMST22]**, they posed the following open problem:

> *In the specific case of $3$-uniform graphs of girth $5$, it is known [LV03] that $\operatorname{ex}_3(n, \{\mathcal{B}(C_2), \mathcal{B}(C_3), \mathcal{B}(C_4)\}) \sim \frac{1}{6} n^{3/2}$. One construction showing the lower bound is to take the vertex set to be the $1$-dimensional subspaces of $\mathbb{F}_q^3$ where $3$ subspaces form an edge if and only if they are an orthogonal basis. It would be interesting to try to use automorphisms of this graph to show (if it is true) that $R_3(\{\mathcal{B}(C_2), \mathcal{B}(C_3), \mathcal{B}(C_4)\}; k) \sim k^{2/3}$.*

In this note we resolve this problem completely, and establish two immediate corollaries for linear and unrestricted Berge-$C_4$ multicolor Ramsey numbers.

**Theorem 1 (Exact Asymptotics for Girth-5 $3$-Graphs).** *Let $\mathcal{G}_4 = \{\mathcal{B}(C_2), \mathcal{B}(C_3), \mathcal{B}(C_4)\}$.*
1. *(Universal explicit upper bound.)* *For every integer $k \ge 1$,*
   $$R_3(\mathcal{G}_4; k) \le \bigl\lfloor k^{2/3} + k^{1/3} \bigr\rfloor + 2.$$
2. *(Explicit prime-power lower bound.)* *For every odd prime power $q \ge 5$,*
   $$R_3\bigl(\mathcal{G}_4;\, q^3 + q + \lceil 45 q^{7/3} \rceil\bigr) \ge q^2 + 1.$$
3. *(Exact asymptotics for all $k$.)* *As $k \to \infty$,*
   $$R_3(\mathcal{G}_4; k) = (1 + o(1)) \, k^{2/3},$$
   *and more sharply $k^{2/3} - O(k^{0.509}) \le R_3(\mathcal{G}_4; k) \le k^{2/3} + k^{1/3} + 2$.*

**Theorem 2 (Exact Asymptotics for Linear Berge-$C_4$ $3$-Graphs).** *As $k \to \infty$,*
$$R_3\bigl(\{\mathcal{B}(C_2), \mathcal{B}(C_4)\}; k\bigr) = (1 + o(1)) \, k^{2/3}.$$

**Theorem 3 (Improved Lower Bound for Multicolor Berge-$C_4$).** *As $k \to \infty$,*
$$R_3\bigl(\mathcal{B}(C_4); k\bigr) \ge (1 - o(1)) \, k^{2/3},$$
*and more sharply $R_3(\mathcal{B}(C_4); k) \ge k^{2/3} - O(k^{0.509})$. This improves the constant $0.63756$ of [DeMST22, §5] by more than $56\%$.*

For context on Theorem 3, the Turán number $\operatorname{ex}_3(N, \mathcal{B}(C_4))$ remains open between $(\frac{1}{3\sqrt{3}} - o(1)) N^{3/2}$ and $(\frac{1}{\sqrt{10}} + o(1)) N^{3/2}$ (Ergemlidze–Győri–Methuku–Salia–Tompkins **[EGMST23, Theorem 1]**), with a recent preprint upper bound $\frac{1}{2+\sqrt{2}} N^{3/2} + O(N)$ by Salia and Tompkins **[ST26]**. By pigeonhole, these yield the asymptotic upper bounds $R_3(\mathcal{B}(C_4); k) \le (6/\sqrt{10} + o(1))^{2/3} k^{2/3} \approx 1.533 \, k^{2/3}$ (published) and $(6/(2+\sqrt{2}) + o(1))^{2/3} k^{2/3} \approx 1.456 \, k^{2/3}$ (preprint). Thus Theorem 3 narrows the asymptotic constant window for $R_3(\mathcal{B}(C_4); k)$ from $[0.63756, 1.533]$ (resp. $[0.63756, 1.456]$) to $[1, 1.533]$ (resp. $[1, 1.456]$).

### Proof Strategy

Every non-collinear triple $\{[u], [v], [w]\}$ in $PG(2, q)$ is a basis of $\mathbb{F}_q^3$, so the symmetric $3 \times 3$ matrices $M$ making $\{u, v, w\}$ mutually $M$-orthogonal satisfy three independent linear equations $u^T M v = v^T M w = w^T M u = 0$. In the projective $5$-space $\mathbb{P}(\operatorname{Sym}_3(\mathbb{F}_q)) \cong \mathbb{P}^5(\mathbb{F}_q)$, they form a plane $\Pi_{u, v, w} \cong \mathbb{P}^2$. Any projective $3$-space $L \cong \mathbb{P}^3 \subset \mathbb{P}^5$ has $|L| = q^3 + q^2 + q + 1 \sim q^3$ points and meets every plane $\Pi_{u, v, w}$ non-trivially by dimension counting ($2 + 3 \ge 5$). The sole obstruction is that $\Pi_{u, v, w} \cap L$ can lie inside the determinantal cubic surface $\mathcal{D} = \{\det(M) = 0\}$.

If $L$ were chosen carelessly, rank-$1$ matrices in $L \cap \mathcal{D}$ or points of $PG(2, q)$ annihilated by a line of matrices in $L \cap \mathcal{D}$ would force codegree $\Omega(q^2)$ in the uncovered triples. By taking $L$ to be the orthogonal complement of a $2$-dimensional pencil of non-degenerate trace forms from the cubic extension $\mathbb{F}_{q^3}/\mathbb{F}_q$, we force *every* point of $PG(2, q)$ to lie in the kernel of a unique projective matrix in $L$, and we isolate a unique rank-$1$ matrix $[r_0 r_0^T] \in L$. Deleting the single line $r_0^\perp$ leaves the affine plane $AG(2, q)$ of $q^2$ vertices on which every uncovered triple (both non-collinear and collinear) has codegree at most $6q - 1$. A single application of Spencer's asymmetric Lovász Local Lemma colors the entire residual hypergraph with $\lceil 45 q^{7/3} \rceil = o(q^3)$ girth-$5$ color classes.

---

## 2. Explicit Upper Bound (Proof of Theorem 1(1))

We include a short, completely self-contained proof of Theorem 1(1) via Reiman's inequality **[Rei58]**.

**Lemma 2.1 (Shadow $C_4$-Freeness).** *Let $\mathcal{H}$ be a $3$-uniform hypergraph on $N$ vertices with girth at least $5$ (containing no $\mathcal{B}(C_2)$, $\mathcal{B}(C_3)$, or $\mathcal{B}(C_4)$). Then its shadow graph $\partial \mathcal{H} = (V(\mathcal{H}), \{ \{u, v\} : \exists e \in E(\mathcal{H}), \{u, v\} \subset e \})$ has $3 |E(\mathcal{H})|$ edges and is $C_4$-free.*

*Proof.* Since $\mathcal{H}$ has no $\mathcal{B}(C_2)$, distinct hyperedges share at most one vertex, so each hyperedge contributes $3$ distinct pairs to $\partial \mathcal{H}$, giving $e(\partial \mathcal{H}) = 3 |E(\mathcal{H})|$. Suppose $\partial \mathcal{H}$ contains a $4$-cycle $v_1 v_2 v_3 v_4 v_1$, and for each $i \in \{1, 2, 3, 4\}$ (indices mod $4$) let $e_i \in E(\mathcal{H})$ be the unique hyperedge containing $\{v_i, v_{i+1}\}$. If $e_1, e_2, e_3, e_4$ are pairwise distinct, they form a $\mathcal{B}(C_4)$ on $v_1, v_2, v_3, v_4$. Otherwise two hyperedges coincide. Since each hyperedge has size $3$, opposite pairs $\{v_1, v_2\}$ and $\{v_3, v_4\}$ cannot lie in the same hyperedge; hence two consecutive hyperedges coincide, say $e_1 = e_2 = \{v_1, v_2, v_3\}$. Then $e_3$ and $e_4$ are distinct from $e_1$ (as $v_4 \notin e_1$) and distinct from each other (as $e_3 = e_4$ would force $\{v_1, v_3, v_4\} = e_3$ to share $\{v_1, v_3\}$ with $e_1$, giving a $\mathcal{B}(C_2)$). Thus $e_1, e_3, e_4$ form a $\mathcal{B}(C_3)$ on $\{v_1, v_3, v_4\}$, contradiction. $\square$

*Proof of Theorem 1(1).* For $k = 1$, $K_4^{(3)}$ has $\binom{4}{3} = 4$ edges and hence contains a $\mathcal{B}(C_2)$, while $K_3^{(3)}$ has one edge; thus $R_3(\mathcal{G}_4; 1) = 4 = \lfloor 1^{2/3} + 1^{1/3} \rfloor + 2$.

Now let $k \ge 2$ and suppose $K_N^{(3)}$ admits a $k$-coloring with no monochromatic member of $\mathcal{G}_4$ ($N \ge 3$). By Lemma 2.1, each color class $\mathcal{H}_i$ has a $C_4$-free shadow graph $\partial \mathcal{H}_i$ with $3 |E(\mathcal{H}_i)|$ edges. By Reiman's theorem **[Rei58]** (counting cherries in $\partial \mathcal{H}_i$: $\sum_v \binom{d(v)}{2} \le \binom{N}{2}$),
$$3 |E(\mathcal{H}_i)| = e(\partial \mathcal{H}_i) \le \frac{N}{4}\bigl(1 + \sqrt{4N - 3}\bigr),$$
and therefore $|E(\mathcal{H}_i)| \le \frac{N}{12}(1 + \sqrt{4N - 3})$. Summing over all $k$ colors yields
$$\frac{N(N - 1)(N - 2)}{6} = \binom{N}{3} \le \frac{k N}{12}\bigl(1 + \sqrt{4N - 3}\bigr),$$
so
$$(N - 1)(N - 2) \le \frac{k}{2}\bigl(1 + \sqrt{4N - 3}\bigr).$$
Set $u := \sqrt{N - \frac{3}{4}} > 0$, so $N = u^2 + \frac{3}{4}$ and $\frac{1}{2}(1 + \sqrt{4N - 3}) = u + \frac{1}{2}$. Notice the exact factorization
$$(N - 1)(N - 2) = \left(u^2 - \frac{1}{4}\right)\left(u^2 - \frac{5}{4}\right) = \left(u + \frac{1}{2}\right)\left(u - \frac{1}{2}\right)\left(u^2 - \frac{5}{4}\right).$$
Dividing by $u + \frac{1}{2} > 0$ gives
$$f(u) := \left(u - \frac{1}{2}\right)\left(u^2 - \frac{5}{4}\right) \le k.$$
The function $f(u)$ is strictly increasing on $[\frac{3}{2}, \infty)$ since $f'(u) = 3u^2 - u - \frac{5}{4} > 0$ for $u \ge \frac{3}{2}$. Let $x := k^{1/3} > 1$ (since $k \ge 2$). Evaluating at $u_0 := x + \frac{1}{2} > \frac{3}{2}$ gives
$$f(u_0) = x\left(\left(x + \frac{1}{2}\right)^2 - \frac{5}{4}\right) = x(x^2 + x - 1) = x^3 + x(x - 1) > x^3 = k.$$
Hence $u < u_0 = k^{1/3} + \frac{1}{2}$, which implies
$$N = u^2 + \frac{3}{4} < \left(k^{1/3} + \frac{1}{2}\right)^2 + \frac{3}{4} = k^{2/3} + k^{1/3} + 1.$$
Since $N$ is an integer and $k^{2/3} + k^{1/3} < \lfloor k^{2/3} + k^{1/3} \rfloor + 1$, we have $N < \lfloor k^{2/3} + k^{1/3} \rfloor + 2$, so $N \le \lfloor k^{2/3} + k^{1/3} \rfloor + 1$ and therefore $R_3(\mathcal{G}_4; k) \le N + 1 \le \lfloor k^{2/3} + k^{1/3} \rfloor + 2$. $\square$

---

## 3. Trace-Form Projective $3$-Space and Affine Covering

Let $q$ be an odd prime power, and let $\operatorname{Sym}_3(\mathbb{F}_q)$ denote the $6$-dimensional $\mathbb{F}_q$-vector space of symmetric $3 \times 3$ matrices over $\mathbb{F}_q$. Because $\operatorname{char}(\mathbb{F}_q) \ne 2$, the trace pairing
$$\langle X, Y \rangle := \operatorname{Tr}(X Y)$$
is a non-degenerate symmetric bilinear form on $\operatorname{Sym}_3(\mathbb{F}_q)$: if $X = (x_{ij})$ and $Y = (y_{ij})$ are symmetric, then $\operatorname{Tr}(X Y) = \sum_{i=1}^3 x_{ii} y_{ii} + 2 \sum_{1 \le i < j \le 3} x_{ij} y_{ij}$.

Identify $\mathbb{F}_q^3$ with the cubic field extension $\mathbb{F}_{q^3}$ via any fixed $\mathbb{F}_q$-basis, and choose any element $\alpha \in \mathbb{F}_{q^3} \setminus \mathbb{F}_q$. Since $\mathbb{F}_{q^3}/\mathbb{F}_q$ is a separable extension of finite fields, the field trace $\operatorname{Tr}_{\mathbb{F}_{q^3}/\mathbb{F}_q} : \mathbb{F}_{q^3} \to \mathbb{F}_q$ is a nonzero $\mathbb{F}_q$-linear functional. For each $\gamma \in \mathbb{F}_{q^3}^\times$, the symmetric bilinear form $(x, y) \mapsto \operatorname{Tr}_{\mathbb{F}_{q^3}/\mathbb{F}_q}(\gamma x y)$ is non-degenerate (if $\operatorname{Tr}(\gamma x y) = 0$ for all $y$ and $x \ne 0$, then $\gamma x y$ ranges over all of $\mathbb{F}_{q^3}$, forcing $\operatorname{Tr} \equiv 0$, impossible). Let $Q_1, Q_2 \in \operatorname{Sym}_3(\mathbb{F}_q)$ be the matrices representing $(x, y) \mapsto \operatorname{Tr}_{\mathbb{F}_{q^3}/\mathbb{F}_q}(x y)$ and $(x, y) \mapsto \operatorname{Tr}_{\mathbb{F}_{q^3}/\mathbb{F}_q}(\alpha x y)$, respectively, and define
$$L^\perp := \operatorname{span}_{\mathbb{F}_q}(Q_1, Q_2) \subset \operatorname{Sym}_3(\mathbb{F}_q), \qquad \widetilde{L} := \{M \in \operatorname{Sym}_3(\mathbb{F}_q) : \operatorname{Tr}(M Q_1) = \operatorname{Tr}(M Q_2) = 0\}.$$
Since $1, \alpha$ are $\mathbb{F}_q$-linearly independent, $\dim_{\mathbb{F}_q} L^\perp = 2$ and $\dim_{\mathbb{F}_q} \widetilde{L} = 4$. Let $L := \mathbb{P}(\widetilde{L}) \cong \mathbb{P}^3(\mathbb{F}_q) \subset \mathbb{P}(\operatorname{Sym}_3(\mathbb{F}_q)) \cong \mathbb{P}^5(\mathbb{F}_q)$, and let $\mathcal{D} := \{[M] \in \mathbb{P}(\operatorname{Sym}_3(\mathbb{F}_q)) : \det(M) = 0\}$ denote the singular locus.

**Lemma 3.1 (Structure of the Trace-Form $3$-Space $L$).** *Let $q$ be an odd prime power and let $L$ be defined as above.*
1. *Every nonzero matrix in $L^\perp$ is non-singular.*
2. *$L$ contains a unique rank-$1$ projective matrix $[r_0 r_0^T] \in L$, where $[r_0] \in PG(2, q)$.*
3. *For every point $[u] \in PG(2, q)$, the subspace $K_u := \{M \in \operatorname{Sym}_3(\mathbb{F}_q) : M u = 0\}$ satisfies $\dim_{\mathbb{F}_q}(K_u \cap \widetilde{L}) = 1$; thus there is a unique projective matrix $[M_u] \in L$ with $M_u u = 0$.*
4. *Define the affine plane $AG(2, q) := PG(2, q) \setminus r_0^\perp$ of $q^2$ points (where $r_0^\perp = \{[u] \in PG(2, q) : r_0^T u = 0\}$). Every $[u] \in r_0^\perp$ has $[M_u] = [r_0 r_0^T]$, whereas the map $[u] \mapsto [M_u]$ is a bijection from $AG(2, q)$ onto the set of rank-$2$ matrices in $L \cap \mathcal{D}$. In particular,*
   $$|L \cap \mathcal{D}| = q^2 + 1 \qquad \text{and} \qquad |L \setminus \mathcal{D}| = q^3 + q.$$

*Proof.*
(1) For $(\lambda, \mu) \in \mathbb{F}_q^2 \setminus \{(0, 0)\}$, we have $\gamma := \lambda + \mu \alpha \in \mathbb{F}_{q^3}^\times$, and $\lambda Q_1 + \mu Q_2$ represents the non-degenerate bilinear form $(x, y) \mapsto \operatorname{Tr}_{\mathbb{F}_{q^3}/\mathbb{F}_q}(\gamma x y)$, so $\det(\lambda Q_1 + \mu Q_2) \ne 0$.

(2) A rank-$1$ symmetric matrix has the form $\lambda r r^T$ with $r \in \mathbb{F}_{q^3}^\times$ and $\lambda \in \mathbb{F}_q^\times$. Since $\operatorname{Tr}((r r^T) Q) = r^T Q r$, we have $[r r^T] \in L$ if and only if
$$\operatorname{Tr}_{\mathbb{F}_{q^3}/\mathbb{F}_q}(r^2) = 0 \qquad \text{and} \qquad \operatorname{Tr}_{\mathbb{F}_{q^3}/\mathbb{F}_q}(\alpha r^2) = 0.$$
The two linear functionals $w \mapsto \operatorname{Tr}(w)$ and $w \mapsto \operatorname{Tr}(\alpha w)$ on $\mathbb{F}_{q^3}$ are linearly independent (as $1, \alpha$ are linearly independent and the trace pairing is non-degenerate), so their common kernel $W = \{w \in \mathbb{F}_{q^3} : \operatorname{Tr}(w) = \operatorname{Tr}(\alpha w) = 0\}$ is a $1$-dimensional $\mathbb{F}_q$-subspace $\mathbb{F}_q \cdot w_0$ with $w_0 \ne 0$. Because $q$ is odd and $[\mathbb{F}_{q^3} : \mathbb{F}_q] = 3$ is odd, any non-square $c \in \mathbb{F}_q^\times$ remains a non-square in $\mathbb{F}_{q^3}^\times$ (indeed, $c^{(q^3 - 1)/2} = (c^{(q - 1)/2})^{q^2 + q + 1} = (-1)^{q^2 + q + 1} = -1$). Hence either $w_0$ or $c w_0$ is a square in $\mathbb{F}_{q^3}^\times$, giving at least one $r_0 \in \mathbb{F}_{q^3}^\times$ with $r_0^2 \in W \setminus \{0\}$. For uniqueness up to $\mathbb{F}_q^\times$-scaling, suppose $r_1, r_2 \in \mathbb{F}_{q^3}^\times$ both satisfy $r_i^2 \in W \setminus \{0\}$. Then $(r_1 / r_2)^2 \in \mathbb{F}_q^\times$, so $[\mathbb{F}_q(r_1 / r_2) : \mathbb{F}_q]$ divides both $2$ and $[\mathbb{F}_{q^3} : \mathbb{F}_q] = 3$, forcing $r_1 / r_2 \in \mathbb{F}_q^\times$ and hence $[r_1] = [r_2]$.

(3) Fix $[u] \in PG(2, q)$ and choose a basis of $\mathbb{F}_q^3$ with first basis vector $u$. In this basis, $M \in K_u$ if and only if the first row and column of $M$ are zero; thus $\dim_{\mathbb{F}_q} K_u = 3$. Its orthogonal complement $K_u^\perp = \{Q \in \operatorname{Sym}_3(\mathbb{F}_q) : \operatorname{Tr}(M Q) = 0 \text{ for all } M \in K_u\}$ consists precisely of symmetric matrices whose lower-right $2 \times 2$ block is zero (because $\operatorname{char}(\mathbb{F}_q) \ne 2$). Every matrix of the form $\begin{pmatrix} a & b & c \\ b & 0 & 0 \\ c & 0 & 0 \end{pmatrix}$ has determinant $0$. By part (1), $K_u^\perp \cap L^\perp = \{0\}$. Since $\langle \cdot, \cdot \rangle$ is non-degenerate, $\widetilde{L} + K_u = (L^\perp \cap K_u^\perp)^\perp = \operatorname{Sym}_3(\mathbb{F}_q)$, so
$$\dim_{\mathbb{F}_q}(K_u \cap \widetilde{L}) = \dim_{\mathbb{F}_q} K_u + \dim_{\mathbb{F}_q} \widetilde{L} - 6 = 3 + 4 - 6 = 1.$$

(4) For $[u] \in r_0^\perp$, we have $(r_0 r_0^T) u = (r_0^T u) r_0 = 0$, so $[M_u] = [r_0 r_0^T]$ by part (3). For $[u] \in AG(2, q)$, $(r_0 r_0^T) u \ne 0$, so $[M_u] \ne [r_0 r_0^T]$. Since $M_u \ne 0$ is singular and $[r_0 r_0^T]$ is the unique rank-$1$ matrix in $L$ by part (2), $M_u$ must have rank $2$; hence $\ker(M_u) = \mathbb{F}_q \cdot u$ is $1$-dimensional and uniquely determines $[u]$. Conversely, every rank-$2$ matrix $[M] \in L \cap \mathcal{D}$ has a unique kernel point $[u] \in PG(2, q)$, which cannot lie in $r_0^\perp$ (else $[M] = [M_u] = [r_0 r_0^T]$, rank $1$). Thus $[u] \mapsto [M_u]$ is a bijection from $AG(2, q)$ onto the rank-$2$ matrices in $L \cap \mathcal{D}$. Therefore $|L \cap \mathcal{D}| = 1 + |AG(2, q)| = q^2 + 1$, and $|L \setminus \mathcal{D}| = (q^3 + q^2 + q + 1) - (q^2 + 1) = q^3 + q$. $\square$

---

**Lemma 3.2 (Self-Polar Triangle Hypergraphs Have Girth at Least $5$).** *For every non-singular $[M] \in \mathbb{P}(\operatorname{Sym}_3(\mathbb{F}_q)) \setminus \mathcal{D}$, define the $3$-uniform hypergraph $\mathcal{H}(M)$ on $PG(2, q)$ by*
$$E(\mathcal{H}(M)) := \bigl\{ \{[u], [v], [w]\} \in \tbinom{PG(2, q)}{3} : u^T M v = v^T M w = w^T M u = 0 \bigr\}.$$
*Then $\mathcal{H}(M)$ (and therefore its induced restriction $\mathcal{H}_{AG}(M)$ to $AG(2, q)$) contains no $\mathcal{B}(C_2)$, $\mathcal{B}(C_3)$, or $\mathcal{B}(C_4)$.*

*Proof.* Note first that if $\{[u], [v], [w]\} \in E(\mathcal{H}(M))$, then $[u], [v], [w]$ are non-collinear: if $w = \lambda u + \mu v$ with $(\lambda, \mu) \ne (0, 0)$, then $u^T M v = 0$ and $u^T M w = v^T M w = 0$ force $\lambda (u^T M u) = 0$ and $\mu (v^T M v) = 0$. Since $[u], [v], [w]$ are three distinct points, both $\lambda \ne 0$ and $\mu \ne 0$, so $u^T M u = v^T M v = 0$; then $M u$ and $M v$ are orthogonal to the entire $2$-plane $\operatorname{span}(u, v)$, forcing $\dim(\operatorname{span}(u, v)^\perp) \ge 2$ and contradicting $\det(M) \ne 0$.

Now denote by $S^{\perp_M} := \{x \in \mathbb{F}_q^3 : x^T M s = 0 \text{ for all } s \in S\}$ the $M$-orthogonal complement of any subspace $S \subseteq \mathbb{F}_q^3$. Since $M$ is non-degenerate, $\dim(S^{\perp_M}) = 3 - \dim S$.

- *No $\mathcal{B}(C_2)$:* If $\{[u], [v], [w]\}, \{[u], [v], [w']\} \in E(\mathcal{H}(M))$, then both $w$ and $w'$ lie in the $1$-dimensional subspace $\operatorname{span}(u, v)^{\perp_M}$, so $[w] = [w']$.
- *No $\mathcal{B}(C_3)$:* Suppose distinct edges $e_1, e_2, e_3 \in E(\mathcal{H}(M))$ form a $\mathcal{B}(C_3)$ on distinct points $[a], [b], [c]$, with $\{[a], [b]\} \subset e_1$, $\{[b], [c]\} \subset e_2$, $\{[c], [a]\} \subset e_3$. Then $a^T M b = b^T M c = c^T M a = 0$, so $c \in \operatorname{span}(a, b)^{\perp_M}$. Since $e_1$ also contains $[a], [b]$ and its third vertex lies in $\operatorname{span}(a, b)^{\perp_M}$, we obtain $e_1 = \{[a], [b], [c]\}$. Symmetrically $e_2 = e_3 = \{[a], [b], [c]\}$, contradicting that $e_1, e_2, e_3$ are distinct.
- *No $\mathcal{B}(C_4)$:* Suppose distinct edges $e_1, e_2, e_3, e_4 \in E(\mathcal{H}(M))$ form a $\mathcal{B}(C_4)$ on distinct points $[a], [b], [c], [d]$, with $\{[a], [b]\} \subset e_1$, $\{[b], [c]\} \subset e_2$, $\{[c], [d]\} \subset e_3$, $\{[d], [a]\} \subset e_4$. Then $a, c \in \operatorname{span}(b, d)^{\perp_M}$. Because $[b] \ne [d]$, $\dim(\operatorname{span}(b, d)^{\perp_M}) = 1$, forcing $[a] = [c]$, contradiction. $\square$

---

**Lemma 3.3 (Residual Codegree Bound).** *For an odd prime power $q$, let $\mathcal{R}$ be the residual $3$-uniform hypergraph on $V = AG(2, q)$ consisting of all triples in $\binom{AG(2, q)}{3}$ not belonging to $\bigcup_{[M] \in L \setminus \mathcal{D}} E(\mathcal{H}_{AG}(M))$. Then every pair $\{[x], [y]\} \in \binom{AG(2, q)}{2}$ is contained in at most*
$$\Delta_2(\mathcal{R}) \le 6q - 1$$
*hyperedges of $\mathcal{R}$.*

*Proof.* Fix two distinct points $[x], [y] \in AG(2, q)$. The edges $\{[x], [y], [z]\} \in E(\mathcal{R})$ split into collinear and non-collinear triples.

1. *Collinear triples:* The unique affine line in $AG(2, q)$ through $[x]$ and $[y]$ contains $q$ points, giving exactly $q - 2$ choices for $[z] \in AG(2, q) \setminus \{[x], [y]\}$.

2. *Uncovered non-collinear triples:* Suppose $\{[x], [y], [z]\} \in E(\mathcal{R})$ is non-collinear, so $\{x, y, z\}$ is a basis of $\mathbb{F}_q^3$. In the space $\operatorname{Sym}_3(\mathbb{F}_q)$, the three equations $x^T M y = 0$, $y^T M z = 0$, $z^T M x = 0$ define the $3$-dimensional subspace $\widetilde{\Pi}_{x, y, z}$ of matrices diagonal in the basis $\{x, y, z\}$. Since $\dim \widetilde{\Pi}_{x, y, z} = 3$ and $\dim \widetilde{L} = 4$ inside the $6$-dimensional space $\operatorname{Sym}_3(\mathbb{F}_q)$,
$$\dim\bigl(\widetilde{\Pi}_{x, y, z} \cap \widetilde{L}\bigr) \ge 3 + 4 - 6 = 1.$$
Pick any nonzero $M \in \widetilde{\Pi}_{x, y, z} \cap \widetilde{L}$. Because $\{[x], [y], [z]\} \notin E(\mathcal{H}_{AG}(M))$, we must have $[M] \in L \cap \mathcal{D}$. Moreover, since $[x], [y] \in AG(2, q) = PG(2, q) \setminus r_0^\perp$, we have $x^T (r_0 r_0^T) y = (r_0^T x)(r_0^T y) \ne 0$, so $[M] \ne [r_0 r_0^T]$. By Lemma 3.1(4), $M$ has rank $2$, and $[M] = [M_u]$ for a unique $[u] \in AG(2, q)$ with $M u = 0$. Since $M$ is diagonal in the basis $\{x, y, z\}$ and has rank $2$, exactly one diagonal entry vanishes, so $[u] \in \{[x], [y], [z]\}$. We bound the three cases separately:

- *Case 1 ($[u] = [x]$):* Here $[M] = [M_x]$ is uniquely determined, and $y^T M_x z = 0$. Because $[y] \ne [x]$ and $\ker(M_x) = \mathbb{F}_q \cdot x$, the vector $M_x y$ is nonzero, so $[z]$ lies on the projective line $\ell := (M_x y)^\perp \subset PG(2, q)$ of $q + 1$ points. Now $[x] \in \ell$ (since $y^T M_x x = 0$) and $[x] \notin r_0^\perp$, while the two distinct lines $\ell$ and $r_0^\perp$ intersect in a point of $r_0^\perp$ distinct from $[x]$. Hence $\ell \cap (AG(2, q) \setminus \{[x], [y]\})$ has size at most $(q + 1) - 2 = q - 1$.
- *Case 2 ($[u] = [y]$):* Symmetrically, $[z]$ has at most $q - 1$ choices.
- *Case 3 ($[u] = [z]$):* Here $[M_z] \in H_{x, y} \cap \mathcal{D}$, where $H_{x, y} := \{[M] \in L : x^T M y = 0\}$. Note that $M \mapsto x^T M y$ is not identically zero on $\widetilde{L}$ because $[r_0 r_0^T] \in L$ satisfies $x^T (r_0 r_0^T) y \ne 0$; therefore $H_{x, y} \cong \mathbb{P}^2(\mathbb{F}_q)$ is a projective plane in $L$ containing $q^2 + q + 1$ points. Since $|L \cap \mathcal{D}| = q^2 + 1 < q^2 + q + 1$ by Lemma 3.1(4), there exists a point $P \in H_{x, y} \setminus \mathcal{D}$. The $q + 1$ lines of $H_{x, y}$ through $P$ partition $H_{x, y} \setminus \{P\}$. On each such line $\ell$, the restriction of $\det(M)$ is a homogeneous polynomial of degree $3$ that is nonzero at $P$, hence vanishes at most $3$ times on $\ell$. Therefore
$$|H_{x, y} \cap \mathcal{D}| \le 3(q + 1).$$
By Lemma 3.1(4), $[M_z]$ uniquely determines $[z] \in AG(2, q)$, so Case 3 yields at most $3(q + 1)$ choices for $[z]$.

Summing all contributions gives
$$\Delta_2(\mathcal{R}) \le (q - 2) + (q - 1) + (q - 1) + 3(q + 1) = 6q - 1. \qquad \square$$

---

## 4. Residual Coloring via the Asymmetric Lovász Local Lemma

**Lemma 4.1 (Girth-5 Coloring of $\mathcal{R}$).** *Let $q \ge 5$ be an odd prime power, and let $K_2 := \lceil 45 q^{7/3} \rceil$ (equivalently, the smallest positive integer with $K_2^3 \ge 45^3 q^7 = 91{,}125 \, q^7$). Then the residual hypergraph $\mathcal{R}$ on $AG(2, q)$ admits a $K_2$-coloring with no monochromatic $\mathcal{B}(C_2)$, $\mathcal{B}(C_3)$, or $\mathcal{B}(C_4)$.*

*Proof.* Set $N := q^2$ and $\Delta := 6q - 1 \ge \Delta_2(\mathcal{R})$. Fix any hyperedge $e \in E(\mathcal{R})$ and bound the number $d_j$ of copies of $\mathcal{B}(C_j)$ ($j \in \{2, 3, 4\}$) in $\mathcal{R}$ containing $e$ (viewed as edge-sets of size $j$):

- *$j = 2$:* A $\mathcal{B}(C_2)$ containing $e$ is a pair $\{e, e'\}$ sharing one of the $3$ pairs in $e$. Each pair lies in at most $\Delta - 1$ other edges of $\mathcal{R}$, so
  $$d_2 \le 3(\Delta - 1) < 18q.$$
- *$j = 3$:* Every $\mathcal{B}(C_3)$ containing $e$ has $3$ distinct vertices $v_1, v_2, v_3$ and distinct edges $e_1 = e \supset \{v_1, v_2\}$, $e_2 \supset \{v_2, v_3\}$, $e_3 \supset \{v_3, v_1\}$. There are $3$ choices for the unordered pair $\{v_1, v_2\} \subset e$, at most $N - 2$ choices for $v_3 \in V \setminus \{v_1, v_2\}$ (which also accounts for the case $v_3 \in e$), and at most $\Delta$ choices each for $e_2$ and $e_3$, giving
  $$d_3 \le 3(N - 2) \Delta^2 < 108 q^4.$$
- *$j = 4$:* Every $\mathcal{B}(C_4)$ containing $e$ has $4$ distinct vertices $v_1, v_2, v_3, v_4$ and distinct edges $e_1 = e \supset \{v_1, v_2\}$, $e_2 \supset \{v_2, v_3\}$, $e_3 \supset \{v_3, v_4\}$, $e_4 \supset \{v_4, v_1\}$. Choosing the unordered pair $\{v_1, v_2\} \subset e$ ($3$ choices, breaking reversal symmetry by ordering $v_1 < v_2$), then $v_3 \in V \setminus \{v_1, v_2\}$ ($N - 2$ choices), $v_4 \in V \setminus \{v_1, v_2, v_3\}$ ($N - 3$ choices), and $e_2, e_3, e_4$ ($\le \Delta$ choices each), we obtain
  $$d_4 \le 3(N - 2)(N - 3) \Delta^3 < 648 q^7.$$

Color each hyperedge of $\mathcal{R}$ independently and uniformly at random from $\{1, \dots, K_2\}$. For each copy $A$ of $\mathcal{B}(C_j)$ ($j \in \{2, 3, 4\}$) in $\mathcal{R}$, let $E_A$ be the event that $A$ is monochromatic, so $\mathbb{P}(E_A) = p_j := K_2^{-(j - 1)}$. Since $E_A$ depends only on the colors of the hyperedges in $A$, $E_A$ is mutually independent of the family $\{E_B : B \cap A = \emptyset\}$. Thus we may take the dependency graph $\Gamma$ to have an edge $A \sim B$ whenever $A \ne B$ and $A \cap B \ne \emptyset$. Because every $A$ has $|A| \le 4$ hyperedges, $E_A$ has at most $4 d_j$ neighbors of type $j$ ($j \in \{2, 3, 4\}$) in $\Gamma$.

We apply Spencer's asymmetric Lovász Local Lemma **[Spe77]**: if there exist weights $z_A \in (0, 1)$ such that $\mathbb{P}(E_A) \le z_A \prod_{B \sim A} (1 - z_B)$ for every event $E_A$, then with positive probability none of the events $E_A$ occurs. Choose $z_j := 2 p_j = 2 K_2^{-(j - 1)}$ for events of type $j$. Since $q \ge 5$, we have $K_2^3 \ge 91{,}125 \cdot 5^7 = 7{,}119{,}140{,}625 > 1923^3$, so $K_2 \ge 1924$ and hence $z_4 < z_3 < z_2 = 2/K_2 < 1/960$. Using the elementary inequality $1 - z \ge \exp\bigl(-\frac{z}{1 - z}\bigr)$ valid for all $z \in (0, 1)$, it suffices to show
$$S(q) := \sum_{j = 2}^4 4 d_j \frac{z_j}{1 - z_j} = \frac{8 d_2}{K_2 - 2} + \frac{8 d_3}{K_2^2 - 2} + \frac{8 d_4}{K_2^3 - 2} \le \ln 2,$$
because then $\prod_{B \sim A} (1 - z_B) \ge e^{-S(q)} \ge \frac{1}{2}$, whence $z_A \prod_{B \sim A} (1 - z_B) \ge 2 p_A \cdot \frac{1}{2} = p_A = \mathbb{P}(E_A)$ for every event $A$.

Since $K_2 \ge 1924$, we have $K_2^{j - 1} - 2 \ge \frac{99}{100} K_2^{j - 1}$ for $j \in \{2, 3, 4\}$. Moreover, $K_2 \ge 45 q^{7/3}$, and for $q \ge 5$ we have $q^{4/3} \ge 5^{4/3} > 8$ (as $8^3 = 512 < 625 = 5^4$) and $q^{2/3} \ge 5^{2/3} > \frac{29}{10}$ (as $29^3 = 24{,}389 < 25{,}000 = 5^2 \cdot 10^3$). Therefore, for every $q \ge 5$,
$$S(q) < \frac{100}{99}\left(\frac{8 \cdot 18 q}{45 q^{7/3}} + \frac{8 \cdot 108 q^4}{45^2 q^{14/3}} + \frac{8 \cdot 648 q^7}{45^3 q^7}\right) < \frac{100}{99}\left(\frac{144}{45 \cdot 8} + \frac{864}{2025 \cdot \frac{29}{10}} + \frac{5184}{91125}\right).$$
Evaluating the exact rational sum:
$$\frac{100}{99}\left(\frac{2}{5} + \frac{64}{435} + \frac{64}{1125}\right) = \frac{100}{99}\cdot \frac{13050 + 4800 + 1856}{32625} = \frac{100}{99}\cdot \frac{19706}{32625} = \frac{78824}{129195} < \frac{693}{1000} < \ln 2.$$
By Spencer's asymmetric Lovász Local Lemma **[Spe77]**, with positive probability no event $E_A$ occurs, yielding the desired girth-$5$ $K_2$-coloring of $\mathcal{R}$. $\square$

---

## 5. Proofs of Theorems 1, 2, and 3

*Proof of Theorem 1(2) and 1(3).* Let $q \ge 5$ be any odd prime power. On the vertex set $V = AG(2, q)$ of size $N = q^2$, assign to each of the $q^3 + q$ non-singular projective matrices $[M] \in L \setminus \mathcal{D}$ (Lemma 3.1(4)) a distinct color, giving that color to every triple in $E(\mathcal{H}_{AG}(M))$ (breaking ties arbitrarily if a triple lies in multiple $\mathcal{H}_{AG}(M)$). By Lemma 3.2, every resulting color class is a subhypergraph of $\mathcal{H}_{AG}(M)$ and therefore has girth at least $5$. By Lemma 3.3 and Lemma 4.1, the remaining uncovered triples form $\mathcal{R}$ and admit a girth-$5$ coloring using $K_2 = \lceil 45 q^{7/3} \rceil$ fresh colors. Together, this partitions $E(K_{q^2}^{(3)})$ into
$$k(q) := q^3 + q + \lceil 45 q^{7/3} \rceil$$
color classes of girth at least $5$, proving $R_3(\mathcal{G}_4; k(q)) \ge q^2 + 1$. This establishes Theorem 1(2).

For arbitrary $k \to \infty$, let $q$ be the largest odd prime satisfying $k(q) \le k$. Note that $x_k := k^{1/3} - 16 k^{1/9}$ satisfies
$$x_k^3 + x_k + 45 x_k^{7/3} + 1 = k - 48 k^{7/9} + 45 k^{7/9} + O(k^{5/9}) = k - 3 k^{7/9} + O(k^{5/9}) \le k$$
for all sufficiently large $k$. By the prime-gap theorem of Baker, Harman, and Pintz **[BHP01]**, for all sufficiently large $x$ there is a prime in $[x - x^{0.525}, x]$. Taking $x = x_k$ yields an odd prime $q \ge x_k - x_k^{0.525} = k^{1/3} - O(k^{0.175})$ (since $0.525 / 3 = 0.175 > 1/9$) with $k(q) \le k$. By monotonicity in $k$,
$$R_3(\mathcal{G}_4; k) \ge R_3(\mathcal{G}_4; k(q)) \ge q^2 + 1 \ge \bigl(k^{1/3} - O(k^{0.175})\bigr)^2 = k^{2/3} - O(k^{0.5084}) = k^{2/3} - O(k^{0.509}).$$
(Note that even using only the elementary Prime Number Theorem gives $q = (1 - o(1)) k^{1/3}$ and $R_3(\mathcal{G}_4; k) \ge (1 - o(1)) k^{2/3}$.) Combined with Theorem 1(1), this proves $R_3(\mathcal{G}_4; k) = (1 + o(1)) k^{2/3}$. $\square$

*Proof of Theorem 2.* Since $\{\mathcal{B}(C_2), \mathcal{B}(C_4)\} \subset \mathcal{G}_4$, every girth-$5$ coloring is also $\{\mathcal{B}(C_2), \mathcal{B}(C_4)\}$-free, so Theorem 1(3) gives
$$R_3\bigl(\{\mathcal{B}(C_2), \mathcal{B}(C_4)\}; k\bigr) \ge R_3(\mathcal{G}_4; k) \ge (1 - o(1)) \, k^{2/3}.$$
Conversely, by Ergemlidze, Győri, and Methuku **[EGM19, Theorem 2]**, every $N$-vertex $3$-uniform hypergraph avoiding $\mathcal{B}(C_2)$ and $\mathcal{B}(C_4)$ has at most $\frac{1}{6} N^{3/2} + O(N)$ hyperedges. If $K_N^{(3)}$ admits a $\{\mathcal{B}(C_2), \mathcal{B}(C_4)\}$-free $k$-coloring, pigeonhole yields
$$\frac{N^3}{6} - O(N^2) = \binom{N}{3} \le k \left(\frac{1}{6} N^{3/2} + O(N)\right),$$
whence $N^{3/2} \le (1 + o(1)) k$ and $N \le (1 + o(1)) k^{2/3}$. Thus $R_3(\{\mathcal{B}(C_2), \mathcal{B}(C_4)\}; k) = (1 + o(1)) k^{2/3}$. $\square$

*Proof of Theorem 3.* Since $\mathcal{B}(C_4) \in \mathcal{G}_4$, we have $R_3(\mathcal{B}(C_4); k) \ge R_3(\mathcal{G}_4; k) \ge k^{2/3} - O(k^{0.509}) = (1 - o(1)) k^{2/3}$ by Theorem 1(3). $\square$

---

## 6. Explicit Finite-Field Verification Summary

The standalone zero-float verification script `src/verify_girth5_berge_ramsey.py` (invoked via `./verify.sh`) independently certifies all algebraic and numerical claims:

| Field $\mathbb{F}_q$ | $|PG(2,q)|$ | $|AG(2,q)|$ | $|L|$ | $|L \cap \mathcal{D}|$ | $|L \setminus \mathcal{D}|$ | Rank-$1$ in $L$ | Kernel bijection on $AG$ | Max $|H_{x,y}\cap\mathcal{D}|$ ($\le 3q+3$) | Exact $\Delta_2(\mathcal{R})$ ($\le 6q-1$) | Girth-$5$ check on all $\mathcal{H}_{AG}(M)$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $\mathbb{F}_3$ | $13$ | $9$ | $40$ | $10$ | $30$ | $1$ | $9/9$ | $6 \le 12$ | $6 \le 17$ | $30/30$ pass |
| $\mathbb{F}_5$ | $31$ | $25$ | $156$ | $26$ | $130$ | $1$ | $25/25$ | $10 \le 18$ | $15 \le 29$ | $130/130$ pass |
| $\mathbb{F}_7$ | $57$ | $49$ | $400$ | $50$ | $350$ | $1$ | $49/49$ | $12 \le 24$ | $23 \le 41$ | $350/350$ pass |
| $\mathbb{F}_9$ (char $3$) | $91$ | $81$ | $820$ | $82$ | $738$ | $1$ | $81/81$ | $16 \le 30$ | — | — |

In addition, the verifier certifies in exact rational arithmetic (`fractions.Fraction`) that the Local Lemma condition $S(q) < \frac{693}{1000}$ holds for every odd prime power $q \in [5, 1000]$, confirms the universal rational tail bound $\frac{78824}{129195} < \frac{693}{1000}$ for all $q \ge 5$, and verifies the explicit Reiman upper bound of Theorem 1(1) for all $1 \le k \le 5{,}000$.

---

## References

- **[BHP01]** R. C. Baker, G. Harman, and J. Pintz, *The Difference Between Consecutive Primes, II*, Proceedings of the London Mathematical Society **83**(3) (2001), 532–562. DOI: `10.1112/plms/83.3.532`.
- **[DeMST22]** Z. DeStefano, H. Mahon, F. Simutis, and M. Tait, *Multicolor Ramsey Numbers for Berge cycles*, The Electronic Journal of Combinatorics **29**(4) (2022), #P4.26. DOI: `10.37236/10761` (`arXiv:2109.13969`).
- **[DS1.18]** S. P. Radziszowski, *Small Ramsey Numbers*, The Electronic Journal of Combinatorics, Dynamic Survey DS1, revision #18 (April 24, 2026), §7.3(f).
- **[EGM19]** B. Ergemlidze, E. Győri, and A. Methuku, *Asymptotics for Turán numbers of cycles in 3-uniform linear hypergraphs*, Journal of Combinatorial Theory, Series A **163** (2019), 163–181. DOI: `10.1016/j.jcta.2018.12.004` (`arXiv:1705.03561`).
- **[EGMST23]** B. Ergemlidze, E. Győri, A. Methuku, N. Salia, and C. Tompkins, *On $3$-uniform hypergraphs avoiding a cycle of length four*, The Electronic Journal of Combinatorics **30**(4) (2023), #P4.5. DOI: `10.37236/11443` (`arXiv:2008.11372`).
- **[LV03]** F. Lazebnik and J. Verstraëte, *On Hypergraphs of Girth Five*, The Electronic Journal of Combinatorics **10**(1) (2003), #R25. DOI: `10.37236/1718`.
- **[Rei58]** I. Reiman, *Über ein Problem von K. Zarankiewicz*, Acta Mathematica Academiae Scientiarum Hungaricae **9**(3–4) (1958), 269–273. DOI: `10.1007/BF02020254`.
- **[Spe77]** J. Spencer, *Asymptotic lower bounds for Ramsey functions*, Discrete Mathematics **20** (1977), 69–76. DOI: `10.1016/0012-365x(77)90044-9`.
- **[ST26]** N. Salia and C. Tompkins, *A note on the extremal number of Berge-$C_4$*, preprint, `arXiv:2606.07126` (June 2026).
