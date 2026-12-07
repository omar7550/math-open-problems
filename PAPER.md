# Superlinear Lower Bounds for the Chromatic Number of Congruent-Ball Contact Graphs

**Author:** Omar  
**Date:** December 4, 2026

## Abstract

A finite collection of closed Euclidean balls in $\mathbb{R}^d$ with pairwise disjoint interiors defines a *contact graph* (or *ball-packing graph*) whose edges join mutually tangent pairs. Let $\chi_{\mathrm{ball}}(d)$ and $\chi_{\mathrm{cong}}(d)$ denote the maximum chromatic numbers of contact graphs of arbitrary and congruent finite ball packings in $\mathbb{R}^d$, respectively. Bagchi and Datta [BD13] posed the determination of $\chi_{\mathrm{ball}}(d)$ as a higher-dimensional analogue of the Four Color Theorem, noting the baseline bounds $d + 1 \le \chi_{\mathrm{cong}}(d) \le \chi_{\mathrm{ball}}(d) \le \kappa(d) + 1$, where $\kappa(d)$ is the kissing number. Subsequent improvements via strongly regular graphs and Taylor extensions remained linear in the dimension: Chen [Che17] achieved $\chi_{\mathrm{cong}}(d) \ge d + d^{2/3}$ for $d = q^3 - q^2 + q$ and conjectured $\chi_{\mathrm{ball}}(d) \ge c^{\sqrt{d}}$, while Ismailescu, Lee, and Lee [ILL26] recently proved $\chi_{\mathrm{cong}}(d) \ge 2d$ for $d = q^2 - q + 1$ ($q$ an odd prime power).

We break the linear barrier and establish the first superlinear lower bound on $\chi_{\mathrm{cong}}(d)$ and $\chi_{\mathrm{ball}}(d)$ across all dimensions:
$$\chi_{\mathrm{ball}}(d) \ge \chi_{\mathrm{cong}}(d) > \frac{1}{11} d^{3/2} \qquad \text{for every integer } d \ge 1,$$
with asymptotic constants
$$\liminf_{d \to \infty} \frac{\chi_{\mathrm{cong}}(d)}{d^{3/2}} \ge \frac{8}{17\sqrt{17}} \approx 0.11413, \qquad \limsup_{d \to \infty} \frac{\chi_{\mathrm{cong}}(d)}{d^{3/2}} \ge \frac{2\sqrt{6}}{9} \approx 0.54433.$$
The proof combines a short antipodal equiangular-line principle—showing that any $N$ equiangular lines in $\mathbb{R}^d$ with common angle $\arccos(\alpha)$ yield a congruent-ball packing of $2N$ balls whose contact graph has independence number at most $\lfloor 1 + 1/\alpha \rfloor$—with a completely self-contained construction of $2^{2i-1}+1$ real mutually unbiased bases in $\mathbb{R}^{4^i}$ via finite-field Kerdock sets and the block-matrix line families of de Caen [deC00] and Greaves–Koolen–Munemasa–Szöllősi [GKMS16].

In addition, we establish finite-dimensional lower bounds by applying Delsarte's spherical-code linear programming bound [DGS77] with explicit low-degree Gegenbauer polynomials to the kissing shells of the $E_8$ lattice, the Leech lattice $\Lambda_{24}$, its laminated cross-sections $\Lambda_{17}, \dots, \Lambda_{23}$, and the $48$-dimensional extremal even unimodular lattice $P_{48p}$. In particular, this recovers the $E_8$ bound $\chi_{\mathrm{cong}}(8) \ge 16$ of Dutour Sikirić–Madore–Moustrou–Vallentin [DMMV21] on a $241$-ball shell packing and establishes new lower bounds in dimensions $18\text{--}24$ and $48$:
$$\chi_{\mathrm{cong}}(8) \ge 16, \quad \chi_{\mathrm{cong}}(21) \ge 49, \quad \chi_{\mathrm{cong}}(22) \ge 77, \quad \chi_{\mathrm{cong}}(23) \ge 126, \quad \chi_{\mathrm{cong}}(24) \ge 233, \quad \chi_{\mathrm{cong}}(48) \ge 332,$$
reaching $9.71 d$ in dimension $24$ and surpassing the $2d$ bound at $d = 21, 43, 73$. As a consequence for the higher-dimensional minimum-distance independence problem, the asymptotic independence ratio $\iota(d)$ of congruent-ball contact graphs in $\mathbb{R}^d$ satisfies $\iota(d) = O(d^{-3/2})$ for all $d \ge 1$. An accompanying zero-float Python verification script independently certifies the finite-field Kerdock sets ($i = 1, 2, 3$), the full MUB and GKMS Gram matrices at $i = 1, 2$ together with the first four trace MUBs at $i = 3$, the exact Rankin sharpness witness at $d = 23$, the finite universal-bound checks ($1 \le d \le 5000$, $i = 3$ base inequalities, monotonicity samples, and constant brackets), all eleven rational Gegenbauer expansions, the $E_8$ root system, the Golay/Leech laminated shell counts $\Lambda_{16}, \dots, \Lambda_{24}$, and the modular-form kissing number of $P_{48p}$.

---

## 1. Introduction and Main Results

A *ball packing* in $\mathbb{R}^d$ is a finite family $\mathcal{P} = \{B(x_1, r_1), \dots, B(x_n, r_n)\}$ of closed Euclidean balls of positive radii with pairwise disjoint interiors, i.e., $\|x_u - x_v\| \ge r_u + r_v$ for all $u \neq v$. Its *contact graph* $G(\mathcal{P})$ has vertex set $\{1, \dots, n\}$ and an edge $uv$ if and only if $\|x_u - x_v\| = r_u + r_v$. The packing is *congruent* if $r_1 = \dots = r_n$; after rescaling, a congruent-ball contact graph is equivalently the *minimum-distance graph* of a finite point set $X \subset \mathbb{R}^d$ with $\min_{u \neq v} \|u - v\| = 1$, where $u \sim v$ iff $\|u - v\| = 1$. Define
$$\chi_{\mathrm{ball}}(d) := \sup_{\mathcal{P} \text{ in } \mathbb{R}^d} \chi\bigl(G(\mathcal{P})\bigr), \qquad \chi_{\mathrm{cong}}(d) := \sup_{\mathcal{P} \text{ congruent in } \mathbb{R}^d} \chi\bigl(G(\mathcal{P})\bigr).$$

By the Koebe–Andreev–Thurston circle-packing theorem and the Four Color Theorem, $\chi_{\mathrm{ball}}(2) = 4$ (while at $d = 1$ every ball-contact graph is a disjoint union of paths, so $\chi_{\mathrm{cong}}(1) = \chi_{\mathrm{ball}}(1) = 2$). Maehara [Mae07] studied contact graphs of solid balls in $\mathbb{R}^3$, and Bagchi and Datta [BD13] proposed determining $\chi_{\mathrm{ball}}(d)$ as a higher-dimensional analogue of map coloring. Ordering the balls by non-increasing radius gives a degeneracy upper bound $\chi_{\mathrm{ball}}(d) \le \kappa(d) + 1$, where $\kappa(d)$ is the $d$-dimensional kissing number (at most $2^{0.4014 d + o(d)}$), while a regular simplex of $d + 1$ congruent balls yields $d + 1 \le \chi_{\mathrm{cong}}(d)$ for all $d \ge 1$ and—for every $d \ge 2$—placing a smaller central tangent ball in its interior pocket yields $d + 2 \le \chi_{\mathrm{ball}}(d)$ [BD13].

Motivated by Bondarenko's two-distance counterexamples to Borsuk's conjecture (originally disproved in [KK93]), Chen [Che17] realized the complement of the point graph of the generalized quadrangle $GQ(q, q^2)$ as a congruent-ball contact graph, obtaining $\chi_{\mathrm{cong}}(q^3 - q^2 + q) \ge q^3 + 1$ for every prime power $q$ (so $\chi_{\mathrm{cong}}(d) \ge d + d^{2/3}$ infinitely often) and proposing the following conjecture for arbitrary ball packings (whose congruent analogue $\chi_{\mathrm{cong}}(d) \ge c^{\sqrt{d}}$ would be a strengthening).

> **Conjecture (Chen [Che17]).** There exists a constant $c > 1$ such that $\chi_{\mathrm{ball}}(d) \ge c^{\sqrt{d}}$ for all sufficiently large $d$.

In addition, Dutour Sikirić, Madore, Moustrou, and Vallentin [DMMV21] proved that the Voronoi-facet graph of the root lattice $E_8$—whose edges connect pairs differing by a shortest vector—has chromatic number $16$, implying via a finite subgraph that $\chi_{\mathrm{cong}}(8) \ge 16$ (whereas their Voronoi coloring of $\Lambda_{24}$ uses pairs at both squared norms $4$ and $6$ and does not correspond to a congruent-ball contact graph). Recently, Ismailescu, Lee, and Lee [ILL26] realized Taylor double covers $T_q$ of the strongly regular graphs $H_q = \overline{C_{20}(q)}$ as congruent-ball packings of $2(q^3 + 1)$ balls in $\mathbb{R}^{q^2 - q + 1}$ for every odd prime power $q$, establishing $\chi_{\mathrm{cong}}(q^2 - q + 1) \ge 2(q^2 - q + 1) = 2d$ (yielding $14, 42, 86, 146$ in dimensions $7, 21, 43, 73$, respectively). Despite these advances, all previously known lower bounds for $\chi_{\mathrm{cong}}(d)$ and $\chi_{\mathrm{ball}}(d)$ grew at most linearly in $d$.

The same parameter is closely related to the higher-dimensional analogue of Erdős's minimum-distance independence problem (studied in the plane by Csizmadia [Csi98]): letting $g_d(n)$ be the largest integer such that every $n$-vertex congruent-ball contact graph in $\mathbb{R}^d$ has an independent set of size at least $g_d(n)$, the asymptotic independence ratio $\iota(d) := \lim_{n \to \infty} g_d(n)/n$ satisfies $1 / \chi_{\mathrm{cong}}(d) \le \iota(d) \le \alpha(G)/|V(G)|$ for every finite congruent-ball contact graph $G$ in $\mathbb{R}^d$.

### Statement of Main Results

Our first theorem isolates a general mechanism turning any system of real equiangular lines into a congruent-ball packing whose contact graph has small independence number.

**Theorem 1 (Antipodal Equiangular-Line Principle).** *Let $L = \{v_1, \dots, v_N\} \subset S^{d-1}$ be unit vectors spanning $N \ge 2$ equiangular lines in $\mathbb{R}^d$ with common inner-product magnitude $\alpha \in (0, 1)$, i.e., $|\langle v_u, v_w \rangle| = \alpha$ for all $u \neq w$. Then the $2N$-point antipodal set $X = \pm L = \{\pm v_1, \dots, \pm v_N\} \subset S^{d-1}$, rescaled by $1/\sqrt{2(1 - \alpha)}$, is the center set of a congruent-ball packing in $\mathbb{R}^d$ whose contact graph $G(\pm L)$ satisfies:*
1. *Every independent set $I \subset X$ of size $|I| \ge 3$ contains no antipodal pair $\{v, -v\}$ and has $\langle x, y \rangle = -\alpha$ for all distinct $x, y \in I$.*
2. *The independence number satisfies*
   $$\alpha\bigl(G(\pm L)\bigr) \le \left\lfloor 1 + \frac{1}{\alpha} \right\rfloor \le 1 + \frac{1}{\alpha},$$
   *with $\alpha(G(\pm L)) = 1 + 1/\alpha$ if and only if $1/\alpha$ is an integer and $X$ contains $1 + 1/\alpha$ vectors forming the vertices of a regular simplex centered at the origin.*
3. *Consequently,*
   $$\chi_{\mathrm{cong}}(d) \ge \chi\bigl(G(\pm L)\bigr) \ge \left\lceil \frac{2N}{\lfloor 1 + 1/\alpha \rfloor} \right\rceil.$$
4. *(Angle-free Welch bound.) Whenever $N > d$,*
   $$\chi_{\mathrm{cong}}(d) \ge \left\lceil \frac{2N}{\left\lfloor 1 + \sqrt{\frac{d(N - 1)}{N - d}} \right\rfloor} \right\rceil.$$

Remarkably, the entire construction of [ILL26] is the special case of Theorem 1 applied to the classical Taylor family of $N = q^3 + 1$ equiangular lines in $\mathbb{R}^{q^2 - q + 1}$ with $\alpha = 1/q$, which yields $\chi_{\mathrm{cong}}(q^2 - q + 1) \ge 2(q^3 + 1)/(q + 1) = 2(q^2 - q + 1)$. Replacing those $O(d^{3/2})$ lines by the $\Theta(d^2)$ equiangular line families of de Caen [deC00] and Greaves–Koolen–Munemasa–Szöllősi [GKMS16] multiplies the lower bound by $\Theta(\sqrt{d})$ and breaks the linear barrier across every dimension.

**Theorem 2 (Superlinear Lower Bound for All Dimensions).** *For every integer $i \ge 1$, set $m = 4^i$. Then:*
1. *For every integer $j$ with $1 \le j \le m/2$,*
   $$\chi_{\mathrm{cong}}(m + j - 1) \ge \left\lceil \frac{2mj}{2^i + 2} \right\rceil,$$
   *and in addition,*
   $$\chi_{\mathrm{cong}}\!\left(\tfrac{3}{2} m\right) \ge \left\lceil \frac{m(m + 2) - 2}{2^i + 2} \right\rceil, \qquad \chi_{\mathrm{cong}}\!\left(\tfrac{3}{2} m + 1\right) \ge \left\lceil \frac{m(m + 2)}{2^i + 2} \right\rceil.$$
2. *In particular, for every integer $d \ge 1$,*
   $$\chi_{\mathrm{ball}}(d) \ge \chi_{\mathrm{cong}}(d) > \frac{1}{11} d^{3/2}.$$
3. *Asymptotically,*
   $$\liminf_{d \to \infty} \frac{\chi_{\mathrm{cong}}(d)}{d^{3/2}} \ge \frac{8}{17\sqrt{17}} \approx 0.11413, \qquad \limsup_{d \to \infty} \frac{\chi_{\mathrm{cong}}(d)}{d^{3/2}} \ge \frac{2\sqrt{6}}{9} \approx 0.54433.$$

Using the sub-Kerdock interpolation $1 \le j \le m/2$ in Theorem 2(1) improves the asymptotic $\liminf$ constant by more than $67\%$ over direct monotonicity from de Caen's peak dimensions $d = \frac{3}{2} \cdot 4^i - 1$ alone (which would yield $\frac{\sqrt{6}}{36} \approx 0.06804$). To keep the proof of Theorem 2 completely self-contained, Section 3 gives a direct 10-line finite-field construction of $2^{2i-1}+1$ real mutually unbiased bases in $\mathbb{R}^{4^i}$ via trace quadratic forms on $\mathbb{F}_{2^{2i-1}} \times \mathbb{F}_2$.

In concrete low and moderate dimensions, kissing shells of extremal integral lattices—combined with Delsarte's spherical-code linear programming bound [DGS77] and an elementary cone-vertex increment—vastly outperform both $2d$ and the asymptotic $d^{3/2}$ curve.

**Theorem 3 (Delsarte LP Bounds for Lattice Kissing Shells).** *Let $\Lambda \subset \mathbb{R}^d$ be an integral lattice with minimal squared norm $m_1$ and minimal shell $S_1(\Lambda) = \{v \in \Lambda : \|v\|^2 = m_1\}$ of size $N = |S_1(\Lambda)|$. Rescaling $S_1(\Lambda) \cup \{0\}$ by $1/\sqrt{m_1}$ produces a congruent-ball packing of $N + 1$ balls in $\mathbb{R}^d$ whose contact graph is the cone $G(S_1(\Lambda)) + K_1$, giving $\chi_{\mathrm{cong}}(d) \ge \chi(G(S_1(\Lambda))) + 1$. Applying Delsarte's linear programming bound with explicit degree-$3$, degree-$5$, and degree-$7$ polynomials yields:*
1. *(Root lattice $E_8$, $d = 8$, $N = 240$.)* $\alpha(G(S_1(E_8))) = 16$ (exact), hence $\chi_{\mathrm{cong}}(8) \ge 16 = 2d$.
2. *(Leech lattice $\Lambda_{24}$ and laminated cross-sections $\Lambda_{17}, \dots, \Lambda_{23}$.)*
   $$\begin{aligned}
   \chi_{\mathrm{cong}}(17) &\ge 18, & \chi_{\mathrm{cong}}(18) &\ge 21, & \chi_{\mathrm{cong}}(19) &\ge 26, & \chi_{\mathrm{cong}}(20) &\ge 36, \\
   \chi_{\mathrm{cong}}(21) &\ge 49, & \chi_{\mathrm{cong}}(22) &\ge 77, & \chi_{\mathrm{cong}}(23) &\ge 126, & \chi_{\mathrm{cong}}(24) &\ge 233.
   \end{aligned}$$
3. *(Extremal even unimodular lattice $P_{48p}$, $d = 48$, $N = 52{,}416{,}000$.)* $\alpha(G(S_1(P_{48p}))) \le 158{,}836$, hence $\chi_{\mathrm{cong}}(48) \ge 332$.

By monotonicity of $\chi_{\mathrm{cong}}(d)$ in $d$, Theorem 3 gives $\chi_{\mathrm{cong}}(d) \ge 233$ for all $d \ge 24$ and $\chi_{\mathrm{cong}}(d) \ge 332$ for all $d \ge 48$, surpassing the $2d$ values of [ILL26] at $d = 21$ ($49$ vs.\ $42$), $d = 43$ ($233$ vs.\ $86$), and $d = 73$ ($332$ vs.\ $146$). At $d = 95$, Theorem 2(1) overtakes Theorem 3 with $\chi_{\mathrm{cong}}(95) \ge 410$ (and $\chi_{\mathrm{cong}}(96) \ge 423$), taking over for all larger dimensions.

**Corollary 4 (Higher-Dimensional Minimum-Distance Independence Ratio).** *For every integer $d \ge 1$, the asymptotic independence ratio $\iota(d) := \lim_{n \to \infty} g_d(n)/n$ of congruent-ball contact graphs in $\mathbb{R}^d$ satisfies*
$$\frac{1}{\chi_{\mathrm{cong}}(d)} \le \iota(d) < \frac{11}{d^{3/2}}, \qquad \limsup_{d \to \infty} d^{3/2} \iota(d) \le \frac{17\sqrt{17}}{8} \approx 8.762,$$
*and $\liminf_{d \to \infty} d^{3/2} \iota(d) \le \frac{3\sqrt{6}}{4} \approx 1.837$. Moreover, $\iota(24) \le \frac{850}{196561} < 0.004325$ and $\iota(48) \le \frac{158836}{52416001} < 0.003031$.*

---

## 2. Proof of Theorem 1: Antipodal Equiangular-Line Packings

*Proof of Theorem 1.* Since $L = \{v_1, \dots, v_N\} \subset S^{d-1}$ satisfies $|\langle v_u, v_w \rangle| = \alpha \in (0, 1)$ for all $u \neq w$, the $2N$ vectors in $X = \pm L \subset S^{d-1}$ are pairwise distinct and have pairwise inner products
$$\langle x, y \rangle \in \{-1, -\alpha, +\alpha\} \qquad \text{for all } x \neq y \in X.$$
For every distinct $x, y \in X$,
$$\|x - y\|^2 = 2 - 2\langle x, y \rangle \ge 2(1 - \alpha) > 0,$$
with equality if and only if $\langle x, y \rangle = +\alpha$. Rescaling $X$ by $1/\sqrt{2(1 - \alpha)}$ produces $2N$ points in $\mathbb{R}^d$ with minimum pairwise distance $1$, so placing closed balls of radius $1/2$ around them yields a congruent-ball packing whose contact graph $G(\pm L)$ has an edge between $x$ and $y$ if and only if $\langle x, y \rangle = +\alpha$.

Now let $I \subset X$ be any independent set in $G(\pm L)$. For all distinct $x, y \in I$, we have $\langle x, y \rangle \in \{-1, -\alpha\}$.

*(1)* Suppose $I$ contains an antipodal pair $\{v, -v\}$ and a third vector $w \in I \setminus \{v, -v\}$. Then $\langle w, v \rangle \in \{-\alpha, +\alpha\}$, so exactly one of $\langle w, v \rangle$ and $\langle w, -v \rangle = -\langle w, v \rangle$ equals $+\alpha$. Thus $w$ is adjacent to either $v$ or $-v$ in $G(\pm L)$, contradicting that $I$ is independent. Therefore any independent set $I$ with $|I| \ge 3$ contains no antipodal pair, whence $\langle x, y \rangle = -\alpha$ for all distinct $x, y \in I$.

*(2)* If $|I| \le 2$, then $|I| \le 2 \le \lfloor 1 + 1/\alpha \rfloor$ since $\alpha \in (0, 1)$. If $|I| \ge 3$, then by (1) every distinct pair $x, y \in I$ satisfies $\langle x, y \rangle = -\alpha$. Following Rankin's simplex bound [Ran55],
$$0 \le \left\| \sum_{x \in I} x \right\|^2 = \sum_{x \in I} \|x\|^2 + \sum_{\substack{x, y \in I \\ x \neq y}} \langle x, y \rangle = |I| - |I|(|I| - 1)\alpha = |I|\bigl(1 - (|I| - 1)\alpha\bigr).$$
Dividing by $|I|\alpha > 0$ gives $|I| \le 1 + 1/\alpha$. Since $|I|$ is an integer, $|I| \le \lfloor 1 + 1/\alpha \rfloor$. Equality $|I| = 1 + 1/\alpha$ requires $1/\alpha \in \mathbb{Z}_{\ge 2}$ (so $|I| \ge 3$ and no antipodal pair lies in $I$) together with $\|\sum_{x \in I} x\|^2 = 0$, i.e., $\sum_{x \in I} x = 0$ and $\langle x, y \rangle = -1/(|I| - 1)$ for all $x \neq y \in I$, which is precisely the condition that $I$ forms the vertex set of a regular $(|I| - 1)$-simplex centered at the origin.

*(3)* Every proper coloring of $G(\pm L)$ partitions $X$ into independent sets of size at most $\alpha(G(\pm L)) \le \lfloor 1 + 1/\alpha \rfloor$, so $\chi(G(\pm L)) \ge \lceil 2N / \lfloor 1 + 1/\alpha \rfloor \rceil$.

*(4)* Let $G = (\langle v_u, v_w \rangle)_{1 \le u, w \le N}$ be the $N \times N$ Gram matrix of $L$. Then $G$ is symmetric positive semidefinite of rank at most $d$, with $\operatorname{Tr}(G) = N$ and $\operatorname{Tr}(G^2) = N + N(N - 1)\alpha^2$. If $\lambda_1, \dots, \lambda_r > 0$ ($r \le d$) are the positive eigenvalues of $G$, Cauchy–Schwarz (Welch's bound [Wel74]) gives
$$N + N(N - 1)\alpha^2 = \sum_{s=1}^r \lambda_s^2 \ge \frac{1}{r} \left(\sum_{s=1}^r \lambda_s\right)^2 \ge \frac{N^2}{d}.$$
Rearranging for $N > d$ yields $\alpha^2 \ge \frac{N - d}{d(N - 1)}$, hence $1/\alpha \le \sqrt{\frac{d(N - 1)}{N - d}}$. Substituting this upper bound on $1/\alpha$ into (3) yields (4). $\blacksquare$

*Remark 2.1 (Sharpness and Examples).* For $d = 7$, the $N = 28$ equiangular lines with $\alpha = 1/3$ [LS73] yield $56$ balls (the Gosset graph $T_3$) with $\chi_{\mathrm{cong}}(7) \ge 56/4 = 14$, recovering the $q = 3$ case of [ILL26]; more generally, for every odd prime power $q$, the Taylor graph $T_q$ is the antipodal contact graph of $q^3 + 1$ equiangular lines in $\mathbb{R}^{q^2 - q + 1}$ with $\alpha = 1/q$, giving $\chi_{\mathrm{cong}}(q^2 - q + 1) \ge 2(q^3 + 1)/(q + 1) = 2(q^2 - q + 1)$. For $d = 23$, the $276$ equiangular lines with $\alpha = 1/5$ [LS73] immediately yield $\chi_{\mathrm{cong}}(23) \ge 552/6 = 92 = 4d$ (further improved to $126$ in Theorem 3 via $\Lambda_{23}$). Moreover, the Rankin bound $\lfloor 1 + 1/\alpha \rfloor$ is attained on de Caen's family: in Section 7 we exhibit an explicit $6$-vertex regular simplex independent set in the $256$-vertex antipodal contact graph $G(\pm L_2)$ at $i = 2$ ($d = 23$, $\alpha = 1/5$), confirming $\alpha(G(\pm L_2)) = 6$.

*Remark 2.2 (Ball-Packing Suspension).* For any spherical congruent-ball packing $X \subset S^{d-1}$ with minimum distance $2\rho = \sqrt{2(1 - \alpha)} < 2$, placing two additional balls of radius $R = (1 - \rho^2)/(2\rho) > 0$ at $(0, \pm R) \in \mathbb{R}^d \times \mathbb{R}$ gives a (generally non-congruent) ball packing in $\mathbb{R}^{d+1}$ whose contact graph is the join $G(X) + K_2$ (since $\|(0, R) - (0, -R)\| = 2R$ and $\|(x, 0) - (0, \pm R)\| = \sqrt{1 + R^2} = R + \rho$), yielding $\chi_{\mathrm{ball}}(d + 1) \ge \chi(G(X)) + 2$. Notably, at $\alpha = 1/3$ ($\rho = 1/\sqrt{3}$), one has $R = \rho$, so the suspension is itself congruent.

---

## 3. Self-Contained Construction of Real MUBs via Finite-Field Kerdock Sets

Two orthonormal bases of $\mathbb{R}^m$, represented by orthogonal matrices $B, B' \in O(m)$, are *mutually unbiased* if every entry of $B^T B'$ has absolute value $1/\sqrt{m}$. It is classical [CS73, CCKS97] that $m/2 + 1$ real mutually unbiased bases (MUBs) exist in $\mathbb{R}^m$ whenever $m = 4^i$ ($i \ge 1$). For completeness and zero-dependency verification, we give a short, explicit construction over $\mathbb{F}_{2^{2i-1}} \times \mathbb{F}_2$.

Let $i \ge 1$, set $n := 2i - 1$ (odd), let $F := \mathbb{F}_{2^n}$, and let $T := \operatorname{Tr}_{F/\mathbb{F}_2} : F \to \mathbb{F}_2$ denote the absolute trace $T(z) = \sum_{r=0}^{n-1} z^{2^r}$. Consider the $2i$-dimensional $\mathbb{F}_2$-vector space $V := F \times \mathbb{F}_2$ of size $m = |V| = 2^{2i} = 4^i$. For each $s \in F$, define the quadratic form $Q_s : V \to \mathbb{F}_2$ by
$$Q_s(x, a) := a\,T(sx) + \sum_{k=1}^{i-1} T\!\left((sx)^{2^k + 1}\right) \qquad (x \in F,\; a \in \mathbb{F}_2),$$
where the sum is empty (zero) when $i = 1$.

**Lemma 3.1 (Explicit Kerdock Set).** *For every $s \in F$, the polarization $B_s(u, v) := Q_s(u + v) + Q_s(u) + Q_s(v)$ is given explicitly by*
$$B_s\bigl((x, a), (y, b)\bigr) = T(s^2 x y) + T(sx)\,T(sy) + a\,T(sy) + b\,T(sx).$$
*Moreover, for every pair of distinct elements $s, t \in F$, the alternating bilinear form $B_s + B_t$ is nonsingular on $V$.*

*Proof.* For any $z, w \in F$ and $1 \le k \le i - 1$, expanding $(z + w)^{2^k + 1} + z^{2^k + 1} + w^{2^k + 1} = z^{2^k} w + z w^{2^k}$ and using $T(u^{2^{n - k}}) = T(u)$ gives
$$T(z w^{2^k}) = T\!\left((z w^{2^k})^{2^{n - k}}\right) = T(z^{2^{n - k}} w)$$
because $w^{2^n} = w$. As $k$ runs over $\{1, \dots, i - 1\}$, the exponents $k$ and $n - k = 2i - 1 - k$ partition $\{1, \dots, n - 1\}$ disjointly. Setting $z = sx$ and $w = sy$,
$$\sum_{k=1}^{i-1} T\!\left((sx)^{2^k}(sy) + (sx)(sy)^{2^k}\right) = \sum_{r=1}^{n-1} T\!\left((sx)^{2^r} (sy)\right) = T\!\left(\bigl(T(sx) + sx\bigr)\, sy\right) = T(sx)\,T(sy) + T(s^2 xy),$$
since $T(sx) \in \mathbb{F}_2$ pulls out of the trace. Adding the polarization $a\,T(sy) + b\,T(sx)$ of $a\,T(sx)$ proves the closed form for $B_s$.

Now fix $s \neq t$ in $F$ and suppose $(x, a) \in \operatorname{Rad}(B_s + B_t)$, i.e., $(B_s + B_t)((x, a), (y, b)) = 0$ for all $(y, b) \in V$. Taking $(y, b) = (0, 1)$ gives
$$0 = T(sx) + T(tx) = T\bigl((s + t) x\bigr),$$
so $T(sx) = T(tx) =: c \in \mathbb{F}_2$. Next, taking $(y, 0)$ for arbitrary $y \in F$ and noting $s^2 + t^2 = (s + t)^2$ in characteristic $2$,
$$0 = T\!\left((s + t)^2 x y\right) + (c + a)\,T\bigl((s + t) y\bigr) = T\!\left(\bigl((s + t)^2 x + (c + a)(s + t)\bigr) y\right).$$
Because $(u, y) \mapsto T(uy)$ is a nondegenerate bilinear form on $F$, we obtain $(s + t)^2 x + (c + a)(s + t) = 0$. Since $s + t \neq 0$, dividing by $s + t$ yields $(s + t) x = c + a \in \mathbb{F}_2$. Applying $T$ to both sides and using $T(1) = n \bmod 2 = 1$ (since $n = 2i - 1$ is odd), we find
$$0 = T\bigl((s + t) x\bigr) = (c + a)\,T(1) = c + a.$$
Hence $c + a = 0$, which forces $(s + t) x = 0$, so $x = 0$, $c = T(sx) = 0$, and $a = c = 0$. Thus $\operatorname{Rad}(B_s + B_t) = \{(0, 0)\}$. $\blacksquare$

**Lemma 3.2 (Gauss Sum of Nonsingular Quadratic Forms over $\mathbb{F}_2$).** *Let $Q : \mathbb{F}_2^{2i} \to \mathbb{F}_2$ be a quadratic form with $Q(0) = 0$ whose polarization $B(u, v) = Q(u + v) + Q(u) + Q(v)$ is nonsingular. Then*
$$\sum_{u \in \mathbb{F}_2^{2i}} (-1)^{Q(u)} \in \{-2^i, +2^i\}.$$

*Proof.* We induct on $i \ge 1$. Pick any nonzero $e_1 \in \mathbb{F}_2^{2i}$. Since $B$ is alternating and nonsingular, there exists $f_1 \in \mathbb{F}_2^{2i}$ with $B(e_1, f_1) = 1$, and $\mathbb{F}_2^{2i} = H \oplus W$ where $H = \operatorname{span}\{e_1, f_1\}$ and $W = H^\perp$ has dimension $2(i - 1)$ with $B|_W$ nonsingular. For every $h \in H$ and $w \in W$, $B(h, w) = 0$ gives $Q(h + w) = Q(h) + Q(w)$, so the sum factors as
$$\sum_{u \in \mathbb{F}_2^{2i}} (-1)^{Q(u)} = \left(\sum_{h \in H} (-1)^{Q(h)}\right)\left(\sum_{w \in W} (-1)^{Q(w)}\right).$$
On $H = \{0, e_1, f_1, e_1 + f_1\}$, we have $Q(0) = 0$ and $Q(e_1 + f_1) = Q(e_1) + Q(f_1) + 1$. Checking all four choices of $(Q(e_1), Q(f_1)) \in \mathbb{F}_2^2$, the four values $(Q(0), Q(e_1), Q(f_1), Q(e_1 + f_1))$ contain either three $0$'s and one $1$ (sum $+2$) or one $0$ and three $1$'s (sum $-2$). Thus $\sum_{h \in H} (-1)^{Q(h)} \in \{-2, +2\}$, and induction completes the proof. $\blacksquare$

**Proposition 3.3 (Explicit Real MUBs in $\mathbb{R}^{4^i}$).** *Fix $i \ge 1$, $m = 4^i$, and fix any nondegenerate symmetric bilinear pairing $\langle \cdot, \cdot \rangle_2 : V \times V \to \mathbb{F}_2$ on $V = \mathbb{F}_{2^{2i-1}} \times \mathbb{F}_2$. Enumerate $F = \{s_1, \dots, s_{m/2}\}$, and for each $k \in \{1, \dots, m/2\}$ define the $m \times m$ real matrix $H^{(k)}$ (rows and columns indexed by $x, u \in V$, with $x = 0$ as the first row) by*
$$H^{(k)}_{x, u} := \frac{1}{\sqrt{m}} (-1)^{Q_{s_k}(x) + \langle u, x \rangle_2}.$$
*Then $B_0 := I_m$ and $B_k := H^{(k)}$ ($1 \le k \le m/2$) are $m/2 + 1$ pairwise mutually unbiased orthogonal matrices in $O(m)$, and the first row of every $B_k$ ($1 \le k \le m/2$) is $\frac{1}{\sqrt{m}} \mathbf{e}_m$, where $\mathbf{e}_m = (1, \dots, 1)$.*

*Proof.* For $k \ge 1$ and $u, v \in V$,
$$\bigl((H^{(k)})^T H^{(k)}\bigr)_{u, v} = \frac{1}{m} \sum_{x \in V} (-1)^{\langle u + v, x \rangle_2} = \delta_{u, v},$$
so each $H^{(k)}$ is orthogonal. Every entry of $I_m^T H^{(k)} = H^{(k)}$ is $\pm 1/\sqrt{m}$, and at $x = 0$ we have $Q_{s_k}(0) + \langle u, 0 \rangle_2 = 0$, so the first row of $H^{(k)}$ is $\frac{1}{\sqrt{m}} \mathbf{e}_m$. Finally, for $1 \le k < \ell \le m/2$ and any $u, v \in V$,
$$\bigl((H^{(k)})^T H^{(\ell)}\bigr)_{u, v} = \frac{1}{m} \sum_{x \in V} (-1)^{Q(x)}, \qquad Q(x) := Q_{s_k}(x) + Q_{s_\ell}(x) + \langle u + v, x \rangle_2.$$
Since the linear term $\langle u + v, x \rangle_2$ does not affect polarization, $Q$ has $Q(0) = 0$ and polarization $B_{s_k} + B_{s_\ell}$, which is nonsingular by Lemma 3.1. Lemma 3.2 therefore yields $\bigl((H^{(k)})^T H^{(\ell)}\bigr)_{u, v} \in \{-1/\sqrt{m}, +1/\sqrt{m}\}$. $\blacksquare$

---

## 4. Proof of Theorem 2: Superlinear Lower Bound for All Dimensions

We first verify the block-matrix equiangular line construction of [GKMS16, Theorem 2.5] (which extends [deC00] and [JW15]) directly from Proposition 3.3, explicitly exhibiting the left-nullspace vectors that drop the ambient dimension.

**Proposition 4.1 ([deC00, GKMS16]).** *For every integer $i \ge 1$ and $m = 4^i$, there exist sets of real equiangular lines with common inner-product magnitude $\alpha = 1/(2^i + 1)$ of the following sizes:*
- *(a) $m(m/2 + 1)$ lines in $\mathbb{R}^{3m/2 + 1}$;*
- *(b) $m(m/2 + 1) - 1$ lines in $\mathbb{R}^{3m/2}$;*
- *(c) $mj$ lines in $\mathbb{R}^{m + j - 1}$, for every integer $j$ with $1 \le j \le m/2$.*

*Proof.* Let $B_0 = I_m, B_1, \dots, B_{m/2} \in O(m)$ be the real MUBs from Proposition 3.3, so row $0$ of each $B_k$ ($k \ge 1$) is $\frac{1}{\sqrt{m}} \mathbf{e}_m$. Set
$$a := \frac{1}{\sqrt{2^i + 1}}, \qquad b := \sqrt{\frac{2^i}{2^i + 1}},$$
so $a^2 + b^2 = 1$ and $b^2 / \sqrt{m} = b^2 / 2^i = a^2 = 1/(2^i + 1)$. For any $1 \le j \le m/2$, form the $(m + j + 1) \times (j + 1)m$ real matrix
$$M(j) := \begin{pmatrix} b I_m & b B_1 & \cdots & b B_j \\ a I_{j + 1} \otimes \mathbf{e}_m \end{pmatrix},$$
where row $\ell$ ($0 \le \ell \le j$) of the bottom $(j + 1) \times (j + 1)m$ block has entry $a$ across the $m$ columns of block $\ell$ and $0$ elsewhere.

Every column of $M(j)$ has squared norm $b^2 \cdot 1 + a^2 = 1$. Two distinct columns in the same block $\ell$ have inner product $b^2 \cdot 0 + a^2 = a^2 = 1/(2^i + 1)$, while two columns from distinct blocks $\ell \neq \ell'$ have inner product $b^2 \cdot (\pm 1/\sqrt{m}) + 0 = \pm b^2/2^i = \pm 1/(2^i + 1)$. Thus the $(j + 1)m$ columns of $M(j)$ represent equiangular lines in $\mathbb{R}^{m + j + 1}$ with $\alpha = 1/(2^i + 1)$.

Taking $j = m/2$ gives part (a): $m(m/2 + 1)$ lines in $\mathbb{R}^{3m/2 + 1}$.

For part (b), take $j = m/2$ and delete the very first column of $M(m/2)$ (column $0$ of block $0$). Consider the nonzero vector $w_1 \in \mathbb{R}^{m + m/2 + 1}$ defined by
$$w_1 := (-b, \underbrace{0, \dots, 0}_{m - 1} \;\mid\; 0, \underbrace{a, \dots, a}_{m/2}).$$
Every remaining column $u \ge 1$ of block $0$ has top entry $0$ at coordinate $0$ and bottom entry $a$ at coordinate $0$, so $\langle w_1, \text{col}(0, u) \rangle = (-b)\cdot 0 + 0 \cdot a = 0$. Every column of block $k$ ($1 \le k \le m/2$) has top entry $b/\sqrt{m}$ at coordinate $0$ (by the first-row normalization of $B_k$) and bottom entry $a$ at coordinate $k$, so
$$\langle w_1, \text{col}(k, u) \rangle = (-b)\frac{b}{\sqrt{m}} + a^2 = -\frac{b^2}{2^i} + a^2 = 0.$$
Hence all $m(m/2 + 1) - 1$ remaining columns lie in the hyperplane $w_1^\perp \cong \mathbb{R}^{3m/2}$.

For part (c), take any $1 \le j \le m/2$ and delete all $m$ columns of block $0$ from $M(j)$, leaving $mj$ columns in blocks $1, \dots, j$. The two vectors in $\mathbb{R}^{m + j + 1}$ given by
$$w_1^{(j)} := (-b, \underbrace{0, \dots, 0}_{m - 1} \;\mid\; 0, \underbrace{a, \dots, a}_{j}), \qquad w_2^{(j)} := (\underbrace{0, \dots, 0}_{m} \;\mid\; 1, \underbrace{0, \dots, 0}_{j})$$
are linearly independent (their supports are disjoint) and orthogonal to every column in blocks $1, \dots, j$ (the calculation for $w_1^{(j)}$ is identical to part (b), and row $0$ of the bottom block vanishes on blocks $1, \dots, j$). Thus all $mj$ columns lie in $\bigl\{w_1^{(j)}, w_2^{(j)}\bigr\}^\perp \cong \mathbb{R}^{m + j - 1}$. $\blacksquare$

*Proof of Theorem 2.* Part (1) follows immediately by substituting Proposition 4.1(a), (b), (c) into Theorem 1(3) with $1/\alpha = 2^i + 1$, so $\lfloor 1 + 1/\alpha \rfloor = 2^i + 2$.

We next prove parts (2) and (3). Note that $\chi_{\mathrm{cong}}(d)$ is non-decreasing in $d$ (any congruent-ball packing in $\mathbb{R}^d$ embeds isometrically in $\mathbb{R}^{d+1}$), and $\chi_{\mathrm{cong}}(d) \ge d + 1$ for every $d \ge 1$ (a regular $d$-simplex of $d + 1$ mutually tangent unit balls).

*Small dimensions $1 \le d \le 96$.* For $1 \le d \le 94$,
$$\frac{\chi_{\mathrm{cong}}(d)}{d^{3/2}} \ge \frac{d + 1}{d^{3/2}} \ge \frac{95}{94^{3/2}} > \frac{1}{11},$$
since $(d + 1)/d^{3/2}$ is strictly decreasing for $d \ge 1$ and $121 \cdot 95^2 = 1{,}092{,}025 > 830{,}584 = 94^3$. At $d = 95$, part (1) with $i = 3, m = 64, j = 32$ gives $\chi_{\mathrm{cong}}(95) \ge \lceil 4096/10 \rceil = 410 > \frac{1}{11} 95^{3/2}$. At $d = 96$, part (1) with $i = 3, m = 64$ (case (b)) gives $\chi_{\mathrm{cong}}(96) \ge \lceil 4222/10 \rceil = 423 > \frac{1}{11} 96^{3/2}$.

*All dimensions $d \ge 97$.* Every integer $d \ge 97$ lies in the dyadic-quartic interval $[\frac{3}{2} m + 1, 6m]$ for a unique $i \ge 3$ and $m = 4^i$ (note $\frac{3}{2} \cdot 4^3 + 1 = 97$, and $6 \cdot 4^i + 1 = \frac{3}{2} \cdot 4^{i+1} + 1$). We split $[\frac{3}{2} m + 1, 6m]$ into three subintervals:

- **Case A:** $\frac{3}{2} m + 1 \le d \le \frac{17}{4} m - 1$. By monotonicity from part (1) at $\frac{3}{2} m + 1$,
  $$\chi_{\mathrm{cong}}(d) \ge \frac{m(m + 2)}{2^i + 2} = 8^i \cdot \frac{1 + 2 \cdot 4^{-i}}{1 + 2 \cdot 2^{-i}},$$
  while $d^{3/2} < (\frac{17}{4} m)^{3/2} = \frac{17^{3/2}}{8} \cdot 8^i$. Setting $x = 2^i \ge 8$, the factor $f(x) := \frac{x^2 + 2}{x(x + 2)}$ satisfies
  $$f(2x) - f(x) = \frac{(2x + 1)(x - 2)}{2x(x + 1)(x + 2)} > 0 \qquad (x \ge 3),$$
  so $f(2^i)$ is strictly increasing for $i \ge 3$. At $i = 3$, $f(8) = 66/80 = 33/40$, hence
  $$\frac{\chi_{\mathrm{cong}}(d)}{d^{3/2}} > \frac{8 f(2^i)}{17^{3/2}} \ge \frac{8 \cdot (33/40)}{17^{3/2}} = \frac{33}{5 \cdot 17^{3/2}} > \frac{1}{11},$$
  since $(11 \cdot 33)^2 = 131{,}769 > 122{,}825 = 25 \cdot 17^3$. Moreover, as $i \to \infty$, $f(2^i) \to 1$, giving $\chi_{\mathrm{cong}}(d)/d^{3/2} \ge \frac{8}{17\sqrt{17}} (1 - o(1))$ throughout Case A.

- **Case B:** $\frac{17}{4} m \le d \le 6m - 1$. Write $m' := 4m = 4^{i+1}$ and $d = m' + j - 1$, where $j = d - 4m + 1$ satisfies $\frac{m}{4} + 1 \le j \le 2m = \frac{m'}{2}$. By part (1) at level $i + 1$,
  $$\chi_{\mathrm{cong}}(d) \ge \frac{2 m' j}{2^{i+1} + 2} = \frac{4 m j}{2^i + 1}.$$
  Write $x := j / (4m) \in [\frac{1}{16}, \frac{1}{2}]$. Since $d = 4m + j - 1 < 4m(1 + x)$, we obtain
  $$\frac{\chi_{\mathrm{cong}}(d)}{d^{3/2}} > \frac{16 m^2 x}{(2^i + 1) \cdot 8 m^{3/2} (1 + x)^{3/2}} = \frac{2}{1 + 2^{-i}} \cdot \frac{x}{(1 + x)^{3/2}}.$$
  The function $g(x) := x (1 + x)^{-3/2}$ has derivative $g'(x) = (1 - \frac{1}{2} x)(1 + x)^{-5/2} > 0$ on $(0, 2)$, so its minimum on $[\frac{1}{16}, \frac{1}{2}]$ is attained at $x = \frac{1}{16}$, where $g(\frac{1}{16}) = \frac{4}{17^{3/2}}$. Hence for all $i \ge 3$,
  $$\frac{\chi_{\mathrm{cong}}(d)}{d^{3/2}} > \frac{8}{(1 + 2^{-i}) 17^{3/2}} \ge \frac{8}{(9/8) 17^{3/2}} = \frac{64}{9 \cdot 17^{3/2}} > \frac{1}{11},$$
  since $(11 \cdot 64)^2 = 495{,}616 > 397{,}953 = 81 \cdot 17^3$. As $i \to \infty$, this again approaches $\frac{8}{17\sqrt{17}}$.

- **Case C:** $d = 6m = \frac{3}{2} m'$. Part (1) at level $i + 1$ gives
  $$\chi_{\mathrm{cong}}(6m) \ge \frac{m'(m' + 2) - 2}{2^{i+1} + 2} > \frac{16 m^2}{2^{i+1} + 2} = \frac{8 \cdot 8^i}{1 + 2^{-i}},$$
  and since $6^{3/2} = 6\sqrt{6}$,
  $$\frac{\chi_{\mathrm{cong}}(6m)}{(6m)^{3/2}} > \frac{8}{(1 + 2^{-i}) 6\sqrt{6}} = \frac{2\sqrt{6}}{9(1 + 2^{-i})} \ge \frac{16\sqrt{6}}{81} > \frac{1}{11} \qquad (i \ge 3).$$

Cases A, B, and C cover every $d \ge 97$, proving $\chi_{\mathrm{cong}}(d) > \frac{1}{11} d^{3/2}$ for all $d \ge 1$ and $\liminf_{d \to \infty} \chi_{\mathrm{cong}}(d)/d^{3/2} \ge \frac{8}{17\sqrt{17}}$. Finally, evaluating Case C along $d_i = 6 \cdot 4^i$ (or part (1) along $d_i' = \frac{3}{2} \cdot 4^i - 1$) yields
$$\limsup_{d \to \infty} \frac{\chi_{\mathrm{cong}}(d)}{d^{3/2}} \ge \lim_{i \to \infty} \frac{2\sqrt{6}}{9(1 + 2^{-i})} = \frac{2\sqrt{6}}{9}. \qquad \blacksquare$$

---

## 5. Proof of Theorem 3: Delsarte LP Bounds for Lattice Kissing Shells

We now turn to finite-dimensional congruent-ball packings arising from minimal shells of integral lattices. First we record two elementary structural facts.

**Lemma 5.1 (Integral-Lattice Inner-Product Spectrum and Cone Increment).** *Let $\Lambda \subset \mathbb{R}^d$ be an integral lattice (meaning $\langle u, v \rangle \in \mathbb{Z}$ for all $u, v \in \Lambda$) with minimal nonzero squared norm $m_1 := \min_{v \in \Lambda \setminus \{0\}} \|v\|^2$, and let $S_1(\Lambda) := \{v \in \Lambda : \|v\|^2 = m_1\}$ be its minimal shell.*
1. *For every pair of distinct $u, v \in S_1(\Lambda)$, the normalized inner product $t = \langle u, v \rangle / m_1$ satisfies*
   $$t \in \{-1\} \cup \left\{ \frac{k}{m_1} : k \in \mathbb{Z},\; -\left\lfloor \frac{m_1}{2} \right\rfloor \le k \le \left\lfloor \frac{m_1}{2} \right\rfloor \right\}.$$
2. *Rescaling $S_1(\Lambda) \cup \{0\}$ by $1/\sqrt{m_1}$ yields a congruent-ball packing of $|S_1(\Lambda)| + 1$ balls of radius $1/2$ in $\mathbb{R}^d$ whose contact graph is the cone $G(S_1(\Lambda)) + K_1$, where $u \sim v$ in $G(S_1(\Lambda))$ if and only if $\langle u, v \rangle / m_1 = 1/2$. In particular,*
   $$\chi_{\mathrm{cong}}(d) \ge \chi\bigl(G(S_1(\Lambda))\bigr) + 1 \ge \left\lceil \frac{|S_1(\Lambda)|}{\alpha\bigl(G(S_1(\Lambda))\bigr)} \right\rceil + 1.$$

*Proof.* *(1)* Since $u, v \in S_1(\Lambda)$ are distinct, $u - v \in \Lambda \setminus \{0\}$, so $m_1 \le \|u - v\|^2 = 2 m_1 - 2\langle u, v \rangle$, giving $\langle u, v \rangle \le m_1 / 2$. If $u \neq -v$, then $u + v \in \Lambda \setminus \{0\}$, so $m_1 \le \|u + v\|^2 = 2 m_1 + 2\langle u, v \rangle$, giving $\langle u, v \rangle \ge -m_1 / 2$. Because $\Lambda$ is integral, $\langle u, v \rangle \in \mathbb{Z}$, proving (1).

*(2)* Every pair of distinct points $x, y \in \frac{1}{\sqrt{m_1}}(S_1(\Lambda) \cup \{0\})$ satisfies $x - y \in \frac{1}{\sqrt{m_1}}(\Lambda \setminus \{0\})$, so $\|x - y\| \ge 1$. Moreover, $\|x - 0\| = 1$ for every $x \in \frac{1}{\sqrt{m_1}} S_1(\Lambda)$, so the ball at the origin touches every shell ball, while for distinct $u, v \in S_1(\Lambda)$, $\|u - v\|^2 = m_1 \iff \langle u, v \rangle = m_1/2$. Adding a universal vertex $0$ increases the chromatic number by exactly $1$. $\blacksquare$

To bound $\alpha(G(S_1(\Lambda)))$, recall the normalized Gegenbauer (ultraspherical) polynomials $P_k^{(d)}(t)$ for $S^{d-1}$ ($d \ge 3$), defined recursively by $P_0^{(d)}(t) = 1$, $P_1^{(d)}(t) = t$, and
$$(k + d - 2)\, P_{k+1}^{(d)}(t) = (2k + d - 2)\, t\, P_k^{(d)}(t) - k\, P_{k-1}^{(d)}(t) \qquad (k \ge 1),$$
so that $P_k^{(d)}(1) = 1$ for all $k \ge 0$. By the spherical-code linear programming theorem of Delsarte, Goethals, and Seidel [DGS77, Theorem 4.3]:

**Theorem A (Delsarte–Goethals–Seidel [DGS77]).** *Let $I \subset S^{d-1}$ be a finite spherical code whose pairwise inner products of distinct points lie in a subset $A \subset [-1, 1)$. Suppose a real polynomial $f(t) = \sum_{k=0}^r c_k P_k^{(d)}(t)$ satisfies $c_0 > 0$, $c_k \ge 0$ for all $1 \le k \le r$, and $f(t) \le 0$ for every $t \in A$. Then*
$$|I| \le \frac{f(1)}{c_0}.$$

In every case of Theorem 3, an independent set $I \subset \frac{1}{\sqrt{m_1}} S_1(\Lambda)$ avoids $t = 1/2$, so all pairwise inner products of distinct points in $I$ lie in $A_{m_1} := \{-1\} \cup \{k/m_1 : -m_1/2 \le k \le m_1/2 - 1\}$. Taking the monic nodal polynomial $f(t) = \prod_{r \in A_{m_1}} (t - r)$ forces $f(t) = 0 \le 0$ for every $t \in A_{m_1}$ automatically; we need only verify $c_0 > 0$ and $c_k \ge 0$ in the $P_k^{(d)}$-basis.

*Proof of Theorem 3.*

**Part (1): Root lattice $E_8$ ($d = 8$, $m_1 = 2$, $N = 240$).** The $240$ minimal vectors of $E_8$ have $m_1 = 2$, so by Lemma 5.1(1) an independent set $I$ has pairwise inner products in $A_2 = \{-1, -1/2, 0\}$. Taking
$$f_3(t) := (t + 1)\!\left(t + \tfrac{1}{2}\right) t = t^3 + \tfrac{3}{2} t^2 + \tfrac{1}{2} t$$
at $d = 8$, we expand in the Gegenbauer basis ($P_2^{(8)}(t) = \frac{1}{7}(8t^2 - 1)$, $P_3^{(8)}(t) = \frac{1}{7}(10 t^3 - 3t)$) to obtain
$$f_3(t) = \frac{3}{16} P_0^{(8)}(t) + \frac{4}{5} P_1^{(8)}(t) + \frac{21}{16} P_2^{(8)}(t) + \frac{7}{10} P_3^{(8)}(t).$$
All coefficients are strictly positive, and $f_3(1) = 3$, so Theorem A gives $|I| \le 3 / (3/16) = 16$ (also matching Rankin's $2d$ bound for nonpositive inner products [Ran55]). This bound is attained by the $16$ vectors $\{\pm e_{2r-1} \pm e_{2r} : 1 \le r \le 4\} \subset S_1(E_8)$ (pairwise inner products in $\{-2, 0\}$). Hence $\alpha(G(S_1(E_8))) = 16$, and Lemma 5.1(2) yields $\chi_{\mathrm{cong}}(8) \ge \lceil 240/16 \rceil + 1 = 16$.

**Part (2): Leech lattice $\Lambda_{24}$ and laminated cross-sections $\Lambda_{17}, \dots, \Lambda_{23}$ ($m_1 = 4$).** Recall the Golay construction of the Leech lattice $\Lambda_{24}$ [CS99, Ch. 4, §11]: let $\mathcal{G}_{24} \subset \mathbb{F}_2^{24}$ be the extended binary Golay code (a doubly-even self-dual $[24, 12, 8]$ code with weight distribution $A_0 = A_{24} = 1$, $A_8 = A_{16} = 759$, $A_{12} = 2576$). Define $\Lambda_{24} := \frac{1}{\sqrt{8}} L_{24}$, where $L_{24} \subset \mathbb{Z}^{24}$ consists of all integer vectors $x = (x_1, \dots, x_{24})$ such that: (i) all $x_j$ have the same parity $m \in \{0, 1\}$, (ii) the binary vector $((x_j - m)/2 \bmod 2)_{j=1}^{24}$ lies in $\mathcal{G}_{24}$, and (iii) $\sum_{j=1}^{24} x_j \equiv 4m \pmod 8$. Because $\mathcal{G}_{24}$ is doubly-even and self-dual, $L_{24}$ is an even lattice scaled by $\sqrt{8}$, so $\Lambda_{24}$ is even and unimodular (hence integral). Moreover, $L_{24}$ contains no vector of squared norm $8, 16,$ or $24$:
- If $m = 1$, all $x_j$ are odd; if all $|x_j| = 1$, then the $-1$ positions form a codeword $c \in \mathcal{G}_{24}$ (weight divisible by $4$), giving $\sum x_j = 24 - 2\operatorname{wt}(c) \equiv 0 \pmod 8$, contradicting (iii). Thus at least one $|x_j| \ge 3$, so $\|x\|^2 \ge 9 + 23 = 32$.
- If $m = 0$, all $x_j$ are even. If $\max_j |x_j| \ge 6$, then $\|x\|^2 \ge 36 > 32$. If $\max_j |x_j| = 4$, then either at least two coordinates satisfy $|x_k| = 4$ (giving $\|x\|^2 \ge 32$), or there is a unique coordinate $j$ with $|x_j| = 4$ and all remaining coordinates lie in $\{0, \pm 2\}$; in the latter case, $\sum x_k \equiv 0 \pmod 8$ forces at least two coordinates equal to $\pm 2$, whose support is a nonzero codeword of $\mathcal{G}_{24}$ disjoint from $j$ (weight $\ge 8$), giving $\|x\|^2 \ge 16 + 8 \cdot 4 = 48 > 32$. Finally, if all $|x_j| \in \{0, 2\}$ and $x \neq 0$, the support of $\pm 2$'s is a nonzero codeword of $\mathcal{G}_{24}$ of weight $\ge 8$, giving $\|x\|^2 \ge 8 \cdot 4 = 32$.

Hence $\Lambda_{24}$ has minimal squared norm $m_1 = 32/8 = 4$, and the minimal vectors of $L_{24}$ (squared norm $32$) partition into three shapes: $\binom{24}{2} \cdot 4 = 1104$ vectors of shape $((\pm 4)^2, 0^{22})$; $759 \cdot 2^7 = 97{,}152$ vectors of shape $((\pm 2)^8, 0^{16})$ supported on octads of $\mathcal{G}_{24}$ with an even number of minus signs; and $4096 \cdot 24 = 98{,}304$ vectors of shape $((\pm 3)^1, (\pm 1)^{23})$, totaling $|S_1(\Lambda_{24})| = 196{,}560$.

Inside a fixed octad $O = \{p_0, \dots, p_7\}$ of $\mathcal{G}_{24}$, the eight minimal vectors of $L_{24}$ supported on $O$ given by $a_1 = (2, -2, -2, -2, -2, -2, -2, 2)$, $a_2 = (4, 4, 0, \dots, 0)$, and $a_r = (0, \dots, -4, 4, \dots, 0)$ (entries $-4, 4$ at coordinates $r - 3, r - 2$ for $3 \le r \le 8$) form a rescaled Bourbaki $E_8$ simple root system (Gram matrix $16$ times the Cartan matrix of $E_8$). Taking the orthogonal complements in $\Lambda_{24}$ of the nested root subsystems $A_1 = \{a_4\}$, $A_2 = \{a_4, a_5\}$, $A_3 = \{a_3, a_4, a_5\}$, $D_4 = \{a_2, a_3, a_4, a_5\}$, $D_5 = \{a_2, \dots, a_6\}$, $E_6 = \{a_1, \dots, a_6\}$, $E_7 = \{a_1, \dots, a_7\}$, and $E_8 = \{a_1, \dots, a_8\}$ produces explicit integral sublattices $\Lambda_d \subset \Lambda_{24}$ of dimension $d = 23, 22, \dots, 16$ with minimal squared norm $m_1 = 4$ and minimal-shell sizes $|S_1(\Lambda_d)|$ equal to $93{,}150$, $49{,}896$, $27{,}720$, $17{,}400$, $10{,}668$, $7{,}398$, $5{,}346$, and $4{,}320$, respectively (matching [CS99, Table 1.2] and verified directly by exact enumeration in Section 7).

By Lemma 5.1(1), for every $d \in \{16, \dots, 24\}$, any independent set $I \subset \frac{1}{2} S_1(\Lambda_d)$ has pairwise inner products in $A_4 = \{-1, -1/2, -1/4, 0, 1/4\}$. Define the degree-$5$ nodal polynomial
$$f_5(t) := (t + 1)\!\left(t + \tfrac{1}{2}\right)\!\left(t + \tfrac{1}{4}\right) t \left(t - \tfrac{1}{4}\right) = t^5 + \tfrac{3}{2} t^4 + \tfrac{7}{16} t^3 - \tfrac{3}{32} t^2 - \tfrac{1}{32} t,$$
which satisfies $f_5(1) = \frac{45}{16}$ and $f_5(t) = 0$ for all $t \in A_4$. Expanding $f_5(t) = \sum_{k=0}^5 c_k(d) P_k^{(d)}(t)$, we compute the constant term $c_0(d)$ directly from the normalized spherical moments on $S^{d-1}$: for any $d \ge 3$, the $P_0^{(d)}$-projections of monomials are $\pi_0(t^0) = 1$, $\pi_0(t^2) = \frac{1}{d}$, $\pi_0(t^4) = \frac{3}{d(d + 2)}$, and $\pi_0(t^{2r+1}) = 0$. Therefore,
$$c_0(d) = \frac{3}{2} \cdot \frac{3}{d(d + 2)} - \frac{3}{32} \cdot \frac{1}{d} = \frac{3(48 - (d + 2))}{32\, d(d + 2)} = \frac{3(46 - d)}{32\, d(d + 2)} > 0 \qquad (3 \le d \le 45),$$
so
$$\frac{f_5(1)}{c_0(d)} = \frac{45/16}{3(46 - d)/(32\,d(d + 2))} = \frac{30\, d(d + 2)}{46 - d}.$$
Computing the remaining Gegenbauer coefficients $c_1(d), \dots, c_5(d)$ in exact rational arithmetic (verified in Section 7 for every $d \in \{16, \dots, 24\}$), we obtain $c_k(d) > 0$ for all $0 \le k \le 5$ and all $d \in \{16, \dots, 24\}$. In particular, at $d = 24$,
$$f_5(t) = \frac{11}{3328} P_0^{(24)}(t) + \frac{29}{728} P_1^{(24)}(t) + \frac{391}{1792} P_2^{(24)}(t) + \frac{851}{1248} P_3^{(24)}(t) + \frac{1725}{1456} P_4^{(24)}(t) + \frac{115}{168} P_5^{(24)}(t),$$
giving $\alpha(G(S_1(\Lambda_{24}))) \le \lfloor 30 \cdot 24 \cdot 26 / 22 \rfloor = \lfloor 9360 / 11 \rfloor = 850$ and $\chi_{\mathrm{cong}}(24) \ge \lceil 196560 / 850 \rceil + 1 = 232 + 1 = 233$. Applying $\lfloor 30\,d(d+2)/(46 - d) \rfloor$ to $d = 17, \dots, 23$ gives the upper bounds $\alpha \le 334, 385, 443, 507, 579, 660, 750$, and Lemma 5.1(2) yields $\chi_{\mathrm{cong}}(d) \ge 18, 21, 26, 36, 49, 77, 126$, respectively.

**Part (3): Extremal even unimodular lattice $P_{48p}$ ($d = 48$, $m_1 = 6$, $N = 52{,}416{,}000$).** By [CS99, Ch. 7, §8], there exist extremal even unimodular lattices in $\mathbb{R}^{48}$ (such as $P_{48p}$ and $P_{48q}$) having minimal squared norm $m_1 = 6$. The theta series $\Theta(q)$ of any even unimodular $48$-dimensional lattice is a modular form of weight $24$ for $\mathrm{SL}_2(\mathbb{Z})$, spanned by $E_4^6$, $E_4^3 \Delta$, and $\Delta^2$, where $E_4(q) = 1 + 240 q + 2160 q^2 + 6720 q^3 + O(q^4)$ and $\Delta(q) = q - 24 q^2 + 252 q^3 + O(q^4)$. Vanishing of the $q^1$ and $q^2$ coefficients uniquely determines
$$\Theta(q) = E_4(q)^6 - 1440\, E_4(q)^3 \Delta(q) + 125280\, \Delta(q)^2 = 1 + 52{,}416{,}000\, q^3 + O(q^4),$$
so $|S_1(P_{48p})| = 52{,}416{,}000$. By Lemma 5.1(1), any independent set $I \subset \frac{1}{\sqrt{6}} S_1(P_{48p})$ has pairwise inner products in $A_6 = \{-1, -1/2, -1/3, -1/6, 0, 1/6, 1/3\}$. Taking the degree-$7$ nodal polynomial
$$f_7(t) := (t + 1)\!\left(t + \tfrac{1}{2}\right)\!\left(t + \tfrac{1}{3}\right)\!\left(t + \tfrac{1}{6}\right) t \left(t - \tfrac{1}{6}\right)\!\left(t - \tfrac{1}{3}\right),$$
we have $f_7(1) = \frac{70}{27}$, $f_7(t) = 0$ on $A_6$, and at $d = 48$ its exact rational Gegenbauer expansion has $c_0 = \frac{11}{673{,}920}$ and $c_k > 0$ for all $0 \le k \le 7$, with $f_7(1)/c_0 = \frac{1{,}747{,}200}{11}$ (verified in exact `Fraction` arithmetic in Section 7). Theorem A gives $\alpha(G(S_1(P_{48p}))) \le \lfloor 1{,}747{,}200 / 11 \rfloor = 158{,}836$, and Lemma 5.1(2) yields
$$\chi_{\mathrm{cong}}(48) \ge \left\lceil \frac{52{,}416{,}000}{158{,}836} \right\rceil + 1 = 331 + 1 = 332. \qquad \blacksquare$$

---

## 6. Proof of Corollary 4 and Comparison with Prior Bounds

*Proof of Corollary 4.* Every $n$-vertex congruent-ball contact graph $G$ in $\mathbb{R}^d$ admits a proper coloring with at most $\chi_{\mathrm{cong}}(d)$ colors, so its largest color class has size at least $\lceil n / \chi_{\mathrm{cong}}(d) \rceil$, giving $g_d(n) \ge n / \chi_{\mathrm{cong}}(d)$ and hence $\iota(d) \ge 1 / \chi_{\mathrm{cong}}(d)$. Conversely, let $\mathcal{P}$ be any finite congruent-ball packing in $\mathbb{R}^d$ with $m$ balls and contact graph $G = G(\mathcal{P})$. Taking $r$ well-separated congruent copies of $\mathcal{P}$ (pairwise at distance $> 2$) yields a congruent-ball packing of $n = rm$ balls whose contact graph is the disjoint union $rG$, having independence number $r\,\alpha(G)$. Thus $g_d(rm) \le r\,\alpha(G)$ for all $r \ge 1$. Since $g_d(n)$ is subadditive ($g_d(n_1 + n_2) \le g_d(n_1) + g_d(n_2)$ by disjoint unions of packings), Fekete's lemma guarantees that the limit $\iota(d) = \lim_{n \to \infty} g_d(n)/n = \inf_{n \ge 1} g_d(n)/n$ exists and satisfies
$$\iota(d) \le \frac{\alpha(G)}{|V(G)|} \qquad \text{for every finite congruent-ball contact graph } G \text{ in } \mathbb{R}^d.$$
Every lower bound proved in Theorems 1, 2, and 3 establishes an upper bound on $\alpha(G)/|V(G)|$ directly on an explicit finite congruent-ball contact graph $G$ in $\mathbb{R}^d$:
- In Theorem 2, for every $d \ge 1$ there is an explicit congruent-ball packing $G_d$ (either the $(d+1)$-simplex with $\alpha(G_d) = 1$, or an antipodal equiangular-line packing $G(\pm L)$ from Proposition 4.1) satisfying $|V(G_d)|/\alpha(G_d) > \frac{1}{11} d^{3/2}$, so $\iota(d) \le \alpha(G_d)/|V(G_d)| < 11 d^{-3/2}$, with $\limsup_{d \to \infty} d^{3/2} \iota(d) \le \frac{17\sqrt{17}}{8}$ and $\liminf_{d \to \infty} d^{3/2} \iota(d) \le \frac{9}{2\sqrt{6}} = \frac{3\sqrt{6}}{4}$.
- In Theorem 3, the cone graph $G(S_1(\Lambda_{24})) + K_1$ has $196{,}561$ vertices and independence number $\alpha(G(S_1(\Lambda_{24})) + K_1) = \alpha(G(S_1(\Lambda_{24}))) \le 850$ (since the universal origin vertex belongs to no independent set of size $\ge 2$), giving $\iota(24) \le \frac{850}{196561} < 0.004325$. Similarly, $G(S_1(P_{48p})) + K_1$ has $52{,}416{,}001$ vertices and independence number at most $158{,}836$, giving $\iota(48) \le \frac{158836}{52416001} < 0.003031$. $\blacksquare$

### Summary Comparison Across Dimensions

| Dimension $d$ | Best Prior $\chi_{\mathrm{cong}}(d)$ Lower Bound | Source | New Lower Bound | Ratio $\chi / d$ | Construction |
|---:|---:|:---|---:|---:|:---|
| $7$ | $14$ | [ILL26] | $14$ | $2.00$ | $28$ equiangular lines, $\alpha = 1/3$ (Thm 1) |
| $8$ | $16$ | [DMMV21] | $16$ | $2.00$ | $S_1(E_8) \cup \{0\}$, $241$ balls (Thm 3; recovers [DMMV21]) |
| $17$ | $18$ (simplex $d+1$) | [BD13] | $18$ | $1.06$ | $S_1(\Lambda_{17}) \cup \{0\}$, $5{,}347$ balls (Thm 3; matches simplex) |
| $18$ | $19$ (simplex $d+1$) | [BD13] | **$21$** | $1.17$ | $S_1(\Lambda_{18}) \cup \{0\}$, $7{,}399$ balls (Thm 3) |
| $19$ | $20$ (simplex $d+1$) | [BD13] | **$26$** | $1.37$ | $S_1(\Lambda_{19}) \cup \{0\}$, $10{,}669$ balls (Thm 3) |
| $20$ | $27$ (Table 1, $v = 120$) | [Che17] | **$36$** | $1.80$ | $S_1(\Lambda_{20}) \cup \{0\}$, $17{,}401$ balls (Thm 3) |
| $21$ | $42$ | [ILL26] | **$49$** | $2.33$ | $S_1(\Lambda_{21}) \cup \{0\}$, $27{,}721$ balls (Thm 3) |
| $22$ | $55$ (Table 1, $\overline{\mathrm{McL}}$) | [Che17] | **$77$** | $3.50$ | $S_1(\Lambda_{22}) \cup \{0\}$, $49{,}897$ balls (Thm 3) |
| $23$ | $55$ (from $d=22$) | [Che17] | **$126$** | $5.48$ | $S_1(\Lambda_{23}) \cup \{0\}$, $93{,}151$ balls (Thm 3) |
| $24$ | $55$ (from $d=22$) | [Che17] | **$233$** | $9.71$ | $S_1(\Lambda_{24}) \cup \{0\}$, $196{,}561$ balls (Thm 3) |
| $43$ | $86$ | [ILL26] | **$233$** | $5.42$ | Monotonicity from $d = 24$ (Thm 3) |
| $48$ | $86$ (from $d=43$) | [ILL26] | **$332$** | $6.92$ | $S_1(P_{48p}) \cup \{0\}$, $52{,}416{,}001$ balls (Thm 3) |
| $73$ | $146$ | [ILL26] | **$332$** | $4.55$ | Monotonicity from $d = 48$ (Thm 3) |
| $95$ | $146$ (from $d=73$) | [ILL26] | **$410$** | $4.32$ | Prop 4.1(c), $i=3, j=32$, $4{,}096$ balls (Thm 2) |
| $96$ | $146$ (from $d=73$) | [ILL26] | **$423$** | $4.41$ | Prop 4.1(b), $i=3$, $4{,}222$ balls (Thm 2) |
| $383$ | $686$ ($q=19, d=343$) | [ILL26] | **$3{,}641$** | $9.51$ | Prop 4.1(c), $i=4, j=128$, $65{,}536$ balls (Thm 2) |
| $1{,}535$ | $2{,}666$ ($q=37, d=1{,}333$) | [ILL26] | **$30{,}841$** | $20.09$ | Prop 4.1(c), $i=5, j=512$, $1{,}048{,}576$ balls (Thm 2) |

---

## 7. Computational Verification

The standalone verification script `src/verify_ball_packing_chromatic.py` (invoked by `./verify.sh`) uses only the Python standard library with exact integer and `fractions.Fraction` arithmetic (no floating-point operations, no `/` division operator, and no `assert` statements). It independently verifies:

1. **Finite-field Kerdock sets, real MUBs, and GKMS block matrices:** Constructs $Q_s$ on $\mathbb{F}_{2^{2i-1}} \times \mathbb{F}_2$ for $i = 1, 2, 3$ ($q = 2, 8, 32$); verifies that all $\binom{q}{2}$ pairwise sums $B_s + B_t$ ($1, 28, 496$ pairs, respectively) have full $\mathbb{F}_2$-rank $2i$; verifies full integer orthogonality, mutual unbiasedness, and constant first row for all bases at $i = 1, 2$ and the first four bases at $i = 3$; and checks every entry of the exact rational Gram matrix of $M(m/2)$ at $i = 1, 2$ plus the left-nullspace orthogonality identity $-b^2/\sqrt{m} + a^2 = 0$.
2. **Exact Rankin sharpness witness:** On the $256$-vertex antipodal contact graph $G(\pm L_2)$ ($i = 2, d = 23, \alpha = 1/5$), exhibits an explicit $6$-vertex regular $5$-simplex independent set whose $\binom{6}{2} = 15$ pairwise inner products all equal $-1/5$ and whose vector sum has squared norm $0$, confirming $\alpha(G(\pm L_2)) = 6$.
3. **Finite universal-bound checks:** Verifies $121\,\mathrm{lb}(d)^2 > d^3$ in exact integer arithmetic for every $1 \le d \le 5000$ (tightest at $d = 269$, where $\mathrm{lb}(269) = 423$), checks the milestones at $d = 95, 96, 97, 383, 384, 1535, 1536$, verifies the exact rational $i = 3$ base inequalities for Cases A and B plus four sample values ($x \in \{4, 8, 16, 32\}$) of the monotonicity identity for $f(2x) - f(x)$ (proved for all $x \ge 3$ analytically in Section 4), and verifies the decimal brackets for $2\sqrt{6}/9$ and $8/(17\sqrt{17})$.
4. **Delsarte Gegenbauer certificates:** Computes the exact rational Gegenbauer expansions of $f_3$ ($d = 8$), $f_5$ ($d = 16, \dots, 24$), and $f_7$ ($d = 48$), verifying $f(r) = 0$ at every non-contact inner product $r$, $c_k > 0$ for all $k$, the exact printed $d = 24$ coefficients and $c_0(48) = 11/673{,}920$, exact ratios $9360/11$ ($\Lambda_{24}$) and $1{,}747{,}200/11$ ($P_{48p}$), and all resulting chromatic lower bounds.
5. **$E_8$ root system:** Constructs all $240$ roots of $E_8$, verifies all $28{,}680$ pairwise inner products lie in $\{-8, -4, 0, 4\}$ (scaled norm$^2 = 8$), and verifies the $16$-vector independent set witness.
6. **Golay code $\mathcal{G}_{24}$, Leech lattice $\Lambda_{24}$, and laminated shells $\Lambda_{16}, \dots, \Lambda_{23}$:** Constructs all $4096$ codewords of $\mathcal{G}_{24}$, verifies self-orthogonality and weight distribution $\{0:1, 8:759, 12:2576, 16:759, 24:1\}$, verifies the Bourbaki $E_8$ Gram matrix inside an octad, and enumerates all $196{,}560$ minimal vectors of $\Lambda_{24}$ to obtain the exact kissing counts of all eight orthogonal complements $\Lambda_{16}, \dots, \Lambda_{23}$.
7. **Modular-form kissing number of $P_{48p}$ and Corollary 4 ratios:** Verifies in exact integer arithmetic that the unique weight-$24$ extremal modular form $E_4^6 - 1440 E_4^3 \Delta + 125280 \Delta^2$ has $q^3$-coefficient $52{,}416{,}000$, and checks the Corollary 4 rational bounds at $d = 24$ and $d = 48$.

---

## 8. Concluding Remarks

Theorem 2 establishes that $\chi_{\mathrm{cong}}(d)$ and $\chi_{\mathrm{ball}}(d)$ grow strictly superlinearly, at least as $\Omega(d^{3/2})$ for every $d \ge 1$. At the same time, the antipodal equiangular-line lower bound $2N / \lfloor 1 + 1/\alpha \rfloor$ of Theorem 1(3) faces a sharp $O(d^{3/2})$ asymptotic ceiling: if $N \le 2d$, then trivially $2N / \lfloor 1 + 1/\alpha \rfloor \le 4d = O(d)$; if $N > 2d$, then by Neumann's theorem (see [LS73, Theorem 3.4] and [GKMS16, Theorem 2.2]) $a := 1/\alpha$ is an odd integer with $a \ge 3$. When $a \ge \sqrt{d}$, Gerzon's absolute bound $N \le d(d + 1)/2$ [LS73] gives $2N / (1 + a) \le d(d + 1)/\sqrt{d} = O(d^{3/2})$; when $3 \le a < \sqrt{d}$, the universal equiangular-line upper bound $N = O(d a^2)$ of Glazyrin and Yu [GY18, Theorem 3] gives $2N / (1 + a) = O(d a) = O(d^{3/2})$. (Likewise, in the angle-free bound Theorem 1(4), Gerzon's bound directly implies $2N / \lfloor 1 + \sqrt{d(N - 1)/(N - d)} \rfloor = O(d^{3/2})$.)

Surpassing $d^{3/2}$ via this spherical independence-ratio framework—and approaching Chen's conjecture $\chi_{\mathrm{ball}}(d) \ge c^{\sqrt{d}}$ [Che17]—therefore motivates seeking spherical packings with multiple distinct non-contact inner products whose Delsarte linear-programming independence bound grows much more slowly than the shell size. In dimensions $24$ and $48$, the kissing shells $S_1(\Lambda_{24})$ and $S_1(P_{48p})$ already achieve $1.98\,d^{3/2}$ and $0.998\,d^{3/2}$, respectively, via degree-$5$ and degree-$7$ Gegenbauer polynomials. Constructing an infinite family of integral lattices or multi-distance spherical codes whose Delsarte ratio $|X| / \alpha_{\mathrm{LP}}(X)$ grows faster than $d^{3/2}$ remains an enticing open problem.

---

## References

- **[BD13]** B. Bagchi and B. Datta, *Higher-dimensional analogues of the map coloring problem*, Amer. Math. Monthly 120 (2013), no. 8, 733–737. DOI: `10.4169/amer.math.monthly.120.08.733`.
- **[CCKS97]** A. R. Calderbank, P. J. Cameron, W. M. Kantor, and J. J. Seidel, *$\mathbb{Z}_4$-Kerdock codes, orthogonal spreads, and extremal Euclidean line-sets*, Proc. London Math. Soc. (3) 75 (1997), no. 2, 436–480. DOI: `10.1112/S0024611597000403`.
- **[CS73]** P. J. Cameron and J. J. Seidel, *Quadratic forms over $GF(2)$*, Indag. Math. (Proc.) 76 (1973), 1–8. DOI: `10.1016/1385-7258(73)90014-0`.
- **[Che17]** H. Chen, *Ball packings with high chromatic numbers from strongly regular graphs*, Discrete Math. 340 (2017), no. 7, 1645–1648. DOI: `10.1016/j.disc.2017.03.006`.
- **[CS99]** J. H. Conway and N. J. A. Sloane, *Sphere Packings, Lattices and Groups*, 3rd ed., Grundlehren der mathematischen Wissenschaften, vol. 290, Springer, New York, 1999. DOI: `10.1007/978-1-4757-6568-7`.
- **[Csi98]** G. Csizmadia, *On the independence number of minimum distance graphs*, Discrete Comput. Geom. 20 (1998), no. 2, 179–187. DOI: `10.1007/PL00009381`.
- **[deC00]** D. de Caen, *Large equiangular sets of lines in Euclidean space*, Electron. J. Combin. 7 (2000), #R55, 3 pp. DOI: `10.37236/1533`.
- **[DGS77]** P. Delsarte, J. M. Goethals, and J. J. Seidel, *Spherical codes and designs*, Geom. Dedicata 6 (1977), no. 3, 363–388. DOI: `10.1007/BF03187604`.
- **[DMMV21]** M. Dutour Sikirić, D. A. Madore, P. Moustrou, and F. Vallentin, *Coloring the Voronoi tessellation of lattices*, J. Lond. Math. Soc. (2) 104 (2021), no. 3, 1135–1171. DOI: `10.1112/jlms.12456` (arXiv:1907.09751).
- **[GKMS16]** G. Greaves, J. H. Koolen, A. Munemasa, and F. Szöllősi, *Equiangular lines in Euclidean spaces*, J. Combin. Theory Ser. A 138 (2016), 208–235. DOI: `10.1016/j.jcta.2015.09.008`.
- **[GY18]** A. Glazyrin and W.-H. Yu, *Upper bounds for $s$-distance sets and equiangular lines*, Adv. Math. 330 (2018), 810–833. DOI: `10.1016/j.aim.2018.03.024`.
- **[ILL26]** D. Ismailescu, S. Lee, and T. Lee, *A lower bound for the chromatic number of ball-packing graphs*, arXiv:2611.23767 [math.CO] (2026).
- **[JW15]** J. Jedwab and A. Wiebe, *Large sets of complex and real equiangular lines*, J. Combin. Theory Ser. A 134 (2015), 98–102. DOI: `10.1016/j.jcta.2015.03.007`.
- **[KK93]** J. Kahn and G. Kalai, *A counterexample to Borsuk's conjecture*, Bull. Amer. Math. Soc. (N.S.) 29 (1993), no. 1, 60–62. DOI: `10.1090/S0273-0979-1993-00398-7`.
- **[LS73]** P. W. H. Lemmens and J. J. Seidel, *Equiangular lines*, J. Algebra 24 (1973), no. 3, 494–512. DOI: `10.1016/0021-8693(73)90123-3`.
- **[Mae07]** H. Maehara, *On configurations of solid balls in 3-space: chromatic numbers and knotted cycles*, Graphs Combin. 23 (2007), suppl. 1, 307–320. DOI: `10.1007/s00373-007-0702-7`.
- **[Ran55]** R. A. Rankin, *The closest packing of spherical caps in $n$ dimensions*, Proc. Glasgow Math. Assoc. 2 (1955), no. 3, 139–144. DOI: `10.1017/S2040618500033219`.
- **[Wel74]** L. R. Welch, *Lower bounds on the maximum cross correlation of signals*, IEEE Trans. Inform. Theory 20 (1974), no. 3, 397–399. DOI: `10.1109/TIT.1974.1055219`.
