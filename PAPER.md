# Sharp Non-Commutative Matrix-Trace Sum-of-Squares Bounds and Complete Classification of Rainbow Four-Cycles in Balanced Colorings of Complete Graphs

**Author:** Omar  
**Date:** December 2026

---

## Abstract

Let $n = m d + 1$ with $m \ge 1$, $d \ge 1$, and $n d$ even. An edge-coloring of the complete graph $K_n$ with $m$ colors is *completely balanced* if every color class is $d$-regular. Erdős and Tuza [ET93] (Erdős Problem #811 [Blo25]) asked which graphs $G$ with $m$ edges must appear as a rainbow subgraph in every completely balanced $m$-coloring of $K_n$ for all sufficiently large $n \equiv 1 \pmod m$. In their original paper [ET93, Theorem 3], Erdős and Tuza already proved $d(n, C_4) \le (\frac{1}{4} - c) n$ for some $c > 0$ and sufficiently large $n$ (settling eventual rainbow $C_4$ existence in the $4$-color case), whereas Axenovich and Clemen [AC24] and Clemen and Wagner [CW23] resolved the question negatively for $K_4$ and most larger cliques, and a July 2026 working report [EPAD26] proved explicit positive thresholds for forests and graphs with $2$-core $K_3$.

We establish a sharp universal non-commutative matrix-trace sum-of-squares identity valid for all $m \ge 4$ (lifting the classical scalar sample-kurtosis bound of Dalén [Dal87, SB15] to non-commuting symmetric matrices with an explicit commutator term and full equality characterization), and use it to obtain the **complete zero-exception admissible-order classification** of rainbow $C_4$ across all $m \ge 4$, explicit $\Omega_m(n^4)$ counting bounds, explicit finite degree thresholds for all $C_4$-core graphs across all $m \ge 4$ (and all $m \le 4$ graphs), and an explicit regular-coloring density region:

1. **Sharp Universal Non-Commutative Matrix-Trace SOS Identity (Theorem 1).** For every integer $m \ge 4$ and every $m$-tuple of real symmetric $n \times n$ matrices $E_0, \dots, E_{m-1}$ with $\sum_{i=0}^{m-1} E_i = 0$, setting $S := \sum_{i=0}^{m-1} E_i^2$, $X_{ij} := E_i E_j + E_j E_i$, $[E_i, E_j] := E_i E_j - E_j E_i$, and
   $$S_4^{(m)}(E) := \sum_{0 \le a < b < c < d \le m-1} \Bigl(\operatorname{Tr}(E_a E_b E_c E_d) + \operatorname{Tr}(E_a E_b E_d E_c) + \operatorname{Tr}(E_a E_c E_b E_d)\Bigr),$$
   we prove the exact identity
   $$(m - 1)(m - 2)\Bigl(16(m^2 - 3m + 3)\, S_4^{(m)}(E) + 6(m - 2)(m - 3)\sum_{i=0}^{m-1} \operatorname{Tr}(E_i^4)\Bigr)$$
   $$= 3 \sum_{0 \le i < j \le m-1} \left\| (m - 1)(m - 2) X_{ij} + 2(m - 1)(E_i^2 + E_j^2) - 2 S \right\|_F^2 \;+\; m(m - 1)(m - 2)(m - 3) \sum_{0 \le i < j \le m-1} \|[E_i, E_j]\|_F^2 \;\ge\; 0.$$
   Hence $S_4^{(m)}(E) \ge -\frac{3(m - 2)(m - 3)}{8(m^2 - 3m + 3)} \sum_{i=0}^{m-1} \operatorname{Tr}(E_i^4)$, which is sharp for every $m \ge 4$ with equality if and only if $E_0, \dots, E_{m-1}$ mutually commute and on every joint eigenspace their eigenvalue vector is a scalar multiple of a permutation of $(m - 1, -1, \dots, -1)$.
2. **Complete Zero-Exception Classification and Explicit Counts of Rainbow $C_4$ (Theorem 2).** Applying Theorem 1 to the centered adjacency matrices $E_c := A_c - \frac{1}{m}(J - I)$ proves that for every $m \ge 4$ and every admissible order $n = m d + 1$ ($d \ge 1$, $n d$ even), every completely balanced $m$-coloring of $K_n$ contains a rainbow copy of $C_4$ **if and only if $(m, n) \neq (4, 9)$**. At $(m, n) = (4, 9)$, the four parallel classes of the affine plane $\mathrm{AG}(2, 3)$ on $\mathbb{F}_3^2$ give a completely balanced $4$-coloring of $K_9$ with zero rainbow $C_4$'s that attains exact equality in Theorem 1. For every $(m, n) \neq (4, 9)$, we obtain explicit positive lower bounds, with asymptotic density
   $$N_{\mathrm{rb}}(C_4) \ge \frac{(m - 1)(m - 2)(m - 3)^2}{8 m^2 (m^2 - 3m + 3)}\, n^4 - O_m(n^3)$$
   (for $m = 4$: $N_{\mathrm{rb}}(C_4) \ge \frac{3}{448} n^4 - O(n^3)$, already $\ge \frac{7701}{56} > 137$ at the exact sharp threshold $n = 17$).
3. **Explicit Thresholds for All $C_4$-Core Graphs Across All $m \ge 4$ and All $m \le 4$ Graphs (Theorem 3 & Corollary 3.1).** Every finite simple graph $G$ with $m \ge 4$ edges, $v$ vertices, and $2$-core isomorphic to $C_4$ (every disjoint union of a $C_4$-unicyclic component and an arbitrary forest) appears as a rainbow subgraph in every completely balanced $m$-coloring of $K_{m d + 1}$ whenever $d \ge \max(v - 1, 4)$ (and for all $d \ge v - 1$ when $m \ge 5$). Combined with known forest and $K_3$-core thresholds [ET93, EPAD26], this gives explicit finite degree thresholds across all graphs with $m \le 4$ edges.
4. **Explicit Open Density Region for Non-Uniform Regular Colorings (Theorem 4).** Theorem 1 applies unchanged to arbitrary $d_c$-regular $m$-colorings of $K_n$ ($m \ge 4$, $p_c := d_c / (n - 1)$), yielding an explicit lower bound with $O_m(n^3)$ error that forces $\Omega(n^4)$ rainbow $C_4$'s for all sufficiently large $n$ whenever $3 e_4(\mathbf{p}) > \frac{3(m - 2)(m - 3)}{8(m^2 - 3m + 3)} \sum_{c=0}^{m-1} p_c^3 (1 - p_c)$ (for $m = 4$: $28\, p_0 p_1 p_2 p_3 > \sum_{c=0}^3 p_c^3 (1 - p_c)$, complementing the existential near-uniform minimum-degree bound of [ET93, Theorem 3]).

A standalone, standard-library-only, zero-float, exact-integer Python verification script independently checks the universal SOS identity on non-commuting integer matrices ($4 \le m \le 8$) and sharpness vectors ($4 \le m \le 30$), six explicit balanced colorings (including $\mathrm{AG}(2, 3)$ on $K_9$ attaining $N_{\mathrm{rb}}(C_4) = 0$ and zero SOS slack), the exact integer positivity polynomial $R(m, d)$ and shifted expansion $R(7 + u, 1)$, the exhaustive classification of all $19$ graphs without isolated vertices with $1 \le m \le 4$ edges, and an explicit non-uniform regular $4$-coloring of $K_{13}$ with degrees $(4, 4, 2, 2)$.

---

## 1. Introduction and Prior Art

An edge-coloring of the complete graph $K_n$ with $m$ colors is called *completely balanced* (or simply *balanced*) if every vertex is incident to the exact same number $d$ of edges of each color, which requires $n = m d + 1$ with $d \ge 1$ and $n d$ even (by the handshaking lemma on each $d$-regular color class; in particular, when $m$ is even, $n$ is odd so $d$ must be even, i.e., $n \equiv 1 \pmod{2m}$). A subgraph $H \subseteq K_n$ is *rainbow* if all edges of $H$ receive pairwise distinct colors.

In contrast to anti-Ramsey and locally anti-Ramsey settings where the total number of colors exceeds $|E(G)|$ (see, e.g., [RT92, AJMP03]), Erdős and Tuza [ET93] initiated the study of rainbow subgraphs when the number of colors equals the number of edges of the target graph $G$. Specifically, they asked (Problem 1 of [ET93], restated by Erdős [Erd96] and tracked as Erdős Problem #811 [Blo25]):

> **Problem (Erdős–Tuza [ET93], Erdős Problem #811).** *For which finite simple graphs $G$ with $m$ edges does every completely balanced $m$-coloring of $K_n$, for all sufficiently large $n \equiv 1 \pmod m$ (with $n(n - 1)/m$ even), contain a rainbow copy of $G$?*

Erdős and Tuza originally asked whether this holds for *every* graph $G$ [ET93, Erd96]. Prior work established both negative clique constructions and several positive cases:
- **Negative results for cliques:** Axenovich and Clemen [AC24] constructed explicit completely balanced colorings avoiding rainbow $K_q$ for almost all cliques (specifically all $q$ with $\binom{q}{2}$ odd and $q \ge 10$, as well as a density-$(1 - o(1))$ subset of all $q \ge 4$ via difference sets). Clemen and Wagner [CW23] resolved the flagship case $K_4$ ($6$ colors) in the negative via explicit balanced $6$-colorings of $K_{13^k}$ avoiding rainbow $K_4$.
- **Positive results:** Erdős and Tuza [ET93] determined the exact minimum-degree threshold $d(n, K_3)$ for rainbow triangles and proved in [ET93, Theorem 3] that $d(n, C_4) \le (\frac{1}{4} - c) n$ for some constant $c > 0$ and all sufficiently large $n$ (which settles eventual rainbow $C_4$ existence in the $4$-color balanced case and also yields an existential near-uniform $4$-color minimum-degree region without regularity). A July 2026 working report on *Erdős Problem a Day* [EPAD26] gave an exact rainbow-triangle identity in balanced $m$-colorings and proved explicit thresholds ($d \ge |V(G)| - 1$) for all forests and all graphs whose $2$-core is a single triangle $K_3$. Combining [ET93, Theorem 3] with [EPAD26] already yields eventual positivity for all graphs with $1 \le m \le 4$ edges (and, by merging colors into $4$ equal palettes when $4 \mid m$, eventual positivity for $C_4$-core graphs with $4 \mid m$).

Our contributions sharpen and extend this picture in four directions via a unified spectral-algebraic method based on the centered adjacency matrices $E_c := A_c - \frac{1}{m}(J - I)$:
1. We prove an exact universal non-commutative matrix-trace sum-of-squares identity (Theorem 1) valid for every $m \ge 4$, lifting the classical scalar sample-kurtosis inequality of Dalén [Dal87] (see also [SB15, eq. (5)])—which implies the commuting case via simultaneous diagonalization—to non-commuting real symmetric matrices with an explicit positive commutator term and complete equality characterization.
2. We determine the **exact zero-exception admissible-order classification** of rainbow $C_4$ across **all $m \ge 4$ and all admissible $n = m d + 1$** (Theorem 2): every completely balanced $m$-coloring of $K_n$ contains a rainbow $C_4$ if and only if $(m, n) \neq (4, 9)$, with $\mathrm{AG}(2, 3)$ on $K_9$ attaining $N_{\mathrm{rb}}(C_4) = 0$ and exact equality in Theorem 1, and explicit $\Omega_m(n^4)$ counting lower bounds for every $(m, n) \neq (4, 9)$.
3. We establish explicit finite degree thresholds $d \ge \max(v - 1, 4)$ ($d \ge v - 1$ for $m \ge 5$) for **every** $C_4$-core graph across **all $m \ge 4$** (not only $4 \mid m$), together with explicit finite thresholds for all $m \le 4$ graphs (Theorem 3 and Corollary 3.1).
4. We obtain an explicit open density region $\Delta_m(\mathbf{p}) > 0$ with explicit $O_m(n^3)$ error terms forcing $\Omega(n^4)$ rainbow $C_4$'s in non-uniform $d_c$-regular $m$-colorings for every $m \ge 4$ and all sufficiently large $n$ (Theorem 4).

### Notation

All graphs are finite and simple. For an $m$-edge-coloring of $K_n$ with colors $\{0, 1, \dots, m - 1\}$, let $A_c \in \{0, 1\}^{n \times n}$ denote the symmetric adjacency matrix of color class $c$, so $A_c$ has zero diagonal and $\sum_{c=0}^{m-1} A_c = J - I$, where $I$ is the $n \times n$ identity matrix and $J$ is the $n \times n$ all-ones matrix. Let $\mathbf{1} \in \mathbb{R}^n$ be the all-ones vector and $P := I - \frac{1}{n} J$ be the orthogonal projection onto $\mathbf{1}^\perp$. For real $n \times n$ matrices $M, N$, $\langle M, N \rangle_F := \operatorname{Tr}(M^T N)$ is the Frobenius inner product, $\|M\|_F := \sqrt{\operatorname{Tr}(M^T M)}$ is the Frobenius norm, and $\|M\|_{\mathrm{op}} := \sup_{\|x\|_2 = 1} \|M x\|_2$ is the spectral (operator) norm. For a graph $G$, its *$2$-core* is the unique maximal subgraph of $G$ of minimum degree at least $2$ (obtained by repeatedly deleting vertices of degree at most $1$, or $\emptyset$ if $G$ is a forest).

---

## 2. Sharp Universal Non-Commutative Matrix-Trace SOS Identity (Theorem 1)

For any $m \ge 4$ real symmetric $n \times n$ matrices $E_0, \dots, E_{m-1}$, define the fourth-order rainbow trace sum
$$S_4^{(m)}(E) := \sum_{0 \le a < b < c < d \le m-1} \Bigl(\operatorname{Tr}(E_a E_b E_c E_d) + \operatorname{Tr}(E_a E_b E_d E_c) + \operatorname{Tr}(E_a E_c E_b E_d)\Bigr).$$
Because $E_0, \dots, E_{m-1}$ are symmetric and trace is invariant under cyclic shifts and transposition, $\operatorname{Tr}(E_a E_b E_c E_d) = \operatorname{Tr}(E_d E_c E_b E_a) = \operatorname{Tr}(E_a E_d E_c E_b)$. Thus the $24$ permutations of a fixed $4$-subset $\{a, b, c, d\}$ partition into $3$ dihedral orbits of size $8$ (represented by $(a, b, c, d)$, $(a, b, d, c)$, and $(a, c, b, d)$), so
$$8\, S_4^{(m)}(E) = \sum_{\substack{0 \le a, b, c, d \le m-1 \\ a, b, c, d \text{ pairwise distinct}}} \operatorname{Tr}(E_a E_b E_c E_d). \tag{1}$$

**Lemma 2.1 (Universal Zero-Sum Reduction).** *Let $m \ge 4$, and let $E_0, \dots, E_{m-1} \in \mathbb{R}^{n \times n}$ be symmetric matrices satisfying $\sum_{i=0}^{m-1} E_i = 0$. Set*
$$P_4 := \sum_{i=0}^{m-1} \operatorname{Tr}(E_i^4), \qquad Q_{22} := \sum_{0 \le i < j \le m-1} \operatorname{Tr}(E_i^2 E_j^2), \qquad \mathcal{A} := \sum_{0 \le i < j \le m-1} \operatorname{Tr}(E_i E_j E_i E_j), \qquad S := \sum_{i=0}^{m-1} E_i^2.$$
*Then $\|S\|_F^2 = P_4 + 2 Q_{22}$, and*
$$8\, S_4^{(m)}(E) = 4 Q_{22} + 2 \mathcal{A} - 3 P_4 = 2 \|S\|_F^2 + 2 \mathcal{A} - 5 P_4. \tag{2}$$

*Proof.* The identity $\|S\|_F^2 = \operatorname{Tr}\bigl((\sum_i E_i^2)^2\bigr) = \sum_i \operatorname{Tr}(E_i^4) + 2 \sum_{i < j} \operatorname{Tr}(E_i^2 E_j^2) = P_4 + 2 Q_{22}$ is immediate from symmetry. For (2), start from
$$0 = \operatorname{Tr}\!\left(\left(\sum_{i=0}^{m-1} E_i\right)^4\right) = \sum_{a, b, c, d} \operatorname{Tr}(E_a E_b E_c E_d),$$
and partition all $m^4$ ordered quadruples $(a, b, c, d) \in \{0, \dots, m - 1\}^4$ by the partition of indices (using cyclic invariance and $\operatorname{Tr}(E_i E_j E_k E_l) = \operatorname{Tr}(E_l E_k E_j E_i)$):
1. *All four equal ($a = b = c = d$):* contributes $P_4$.
2. *Type $(3, 1)$ ($4$ cyclic positions for the singleton):* contributes $4 \sum_{i \neq j} \operatorname{Tr}(E_i^3 E_j)$. Since $\sum_{j \neq i} E_j = -E_i$, this equals $-4 P_4$.
3. *Type $(2, 2)$:* For each fixed unordered pair $\{i, j\}$ with $i < j$, there are $\binom{4}{2} = 6$ strings with two $i$'s and two $j$'s:
   - $4$ strings with the two $i$'s adjacent cyclically ($iijj, ijji, jjii, jiij$), each giving $\operatorname{Tr}(E_i^2 E_j^2)$, totaling $4 Q_{22}$;
   - $2$ alternating strings ($ijij, jiji$), each giving $\operatorname{Tr}(E_i E_j E_i E_j)$, totaling $2 \mathcal{A}$.
   Summing over all $\binom{m}{2}$ unordered pairs $\{i, j\}$ gives $4 Q_{22} + 2 \mathcal{A}$.
4. *Type $(2, 1, 1)$ ($6$ choices for the two equal positions):*
   - *Adjacent repeated pair ($4$ cyclic positions: $iijk, kiij, jkii, ijki$):* contributes $4 \sum_{i} \sum_{\substack{j, k \text{ distinct} \\ j, k \neq i}} \operatorname{Tr}(E_i^2 E_j E_k)$. For fixed $i$, since $\sum_{j \neq i} E_j = -E_i$,
     $$\sum_{\substack{j, k \text{ distinct} \\ j, k \neq i}} \operatorname{Tr}(E_i^2 E_j E_k) = \operatorname{Tr}\!\left(E_i^2 (-E_i)^2\right) - \sum_{j \neq i} \operatorname{Tr}(E_i^2 E_j^2) = \operatorname{Tr}(E_i^4) - \sum_{j \neq i} \operatorname{Tr}(E_i^2 E_j^2).$$
     Summing over $i$ and multiplying by $4$ gives $4 P_4 - 8 Q_{22}$.
   - *Opposite repeated pair ($2$ positions: $ijik, jiki$):* contributes $2 \sum_i \sum_{\substack{j, k \text{ distinct} \\ j, k \neq i}} \operatorname{Tr}(E_i E_j E_i E_k)$. For fixed $i$,
     $$\sum_{\substack{j, k \text{ distinct} \\ j, k \neq i}} \operatorname{Tr}(E_i E_j E_i E_k) = \operatorname{Tr}\!\left(E_i (-E_i) E_i (-E_i)\right) - \sum_{j \neq i} \operatorname{Tr}(E_i E_j E_i E_j) = \operatorname{Tr}(E_i^4) - \sum_{j \neq i} \operatorname{Tr}(E_i E_j E_i E_j).$$
     Summing over $i$ and multiplying by $2$ gives $2 P_4 - 4 \mathcal{A}$.
5. *Type $(1, 1, 1, 1)$ (all four distinct):* contributes $8 S_4^{(m)}(E)$ by (1).

Summing items 1–5 gives
$$0 = P_4 - 4 P_4 + (4 Q_{22} + 2 \mathcal{A}) + (4 P_4 - 8 Q_{22}) + (2 P_4 - 4 \mathcal{A}) + 8 S_4^{(m)}(E) = 3 P_4 - 4 Q_{22} - 2 \mathcal{A} + 8 S_4^{(m)}(E).$$
Rearranging yields $8 S_4^{(m)}(E) = 4 Q_{22} + 2 \mathcal{A} - 3 P_4 = 2 \|S\|_F^2 + 2 \mathcal{A} - 5 P_4$. $\square$

*(Remark: Writing $4 Q_{22} + 2 \mathcal{A} = 2 \sum_{i < j} \|E_i E_j\|_F^2 + \sum_{i < j} \|E_i E_j + E_j E_i\|_F^2 \ge 0$ already gives $S_4^{(m)}(E) \ge -\frac{3}{8} P_4$ for all $m \ge 4$. Theorem 1 sharpens $\frac{3}{8}$ to the exact optimal constant $\frac{3(m - 2)(m - 3)}{8(m^2 - 3m + 3)}$ for every $m \ge 4$, which is decisive at $m = 4$ and $m = 5$.)*

*(Remark: In the scalar / mutually commuting case, writing $p_j := \sum_{i=0}^{m-1} x_i^j$ with $p_1 = 0$, Newton's identities give $S_4^{(m)}(x) = \frac{3}{8} p_2^2 - \frac{3}{4} p_4$, so (4) is equivalent to the classical sample-kurtosis bound $m p_4 / p_2^2 \le (m^2 - 3m + 3)/(m - 1)$ of Dalén [Dal87] (see also [SB15, eq. (5)]). Theorem 1 lifts this scalar bound to non-commuting symmetric matrices via the explicit positive commutator term and matrix sum-of-squares identity (3).)*

**Theorem 1 (Sharp Universal Non-Commutative Matrix-Trace SOS Identity).** *Let $m \ge 4$, and let $E_0, \dots, E_{m-1} \in \mathbb{R}^{n \times n}$ be symmetric matrices with $\sum_{i=0}^{m-1} E_i = 0$. Set $S := \sum_{i=0}^{m-1} E_i^2$, $X_{ij} := E_i E_j + E_j E_i$, and $[E_i, E_j] := E_i E_j - E_j E_i$. Then*
$$(m - 1)(m - 2)\Bigl(16(m^2 - 3m + 3)\, S_4^{(m)}(E) + 6(m - 2)(m - 3)\sum_{i=0}^{m-1} \operatorname{Tr}(E_i^4)\Bigr)$$
$$= 3 \sum_{0 \le i < j \le m-1} \left\| (m - 1)(m - 2) X_{ij} + 2(m - 1)(E_i^2 + E_j^2) - 2 S \right\|_F^2 \;+\; m(m - 1)(m - 2)(m - 3) \sum_{0 \le i < j \le m-1} \|[E_i, E_j]\|_F^2. \tag{3}$$
*Consequently,*
$$S_4^{(m)}(E) \ge -\frac{3(m - 2)(m - 3)}{8(m^2 - 3m + 3)} \sum_{i=0}^{m-1} \operatorname{Tr}(E_i^4), \tag{4}$$
*with equality if and only if $E_0, \dots, E_{m-1}$ mutually commute and on every common eigenspace their eigenvalue vector $(x_0, \dots, x_{m-1})$ is a scalar multiple of a permutation of $(m - 1, -1, -1, \dots, -1)$.*

*Proof.* For any real numbers $a, b$, expand the symmetric sum of squared Frobenius norms
$$\Phi(a, b) := \sum_{0 \le i < j \le m-1} \bigl\| X_{ij} + a (E_i^2 + E_j^2) + b S \bigr\|_F^2.$$
Because $X_{ij}$, $E_i^2 + E_j^2$, and $S$ are all symmetric, we compute each of the six summed inner products using $\sum_{j \neq i} X_{ij} = \{E_i, \sum_{j \neq i} E_j\} = \{E_i, -E_i\} = -2 E_i^2$ and $\sum_{i < j} X_{ij} = \frac{1}{2}\sum_{i} (-2 E_i^2) = -S$:
1. $\sum_{i < j} \|X_{ij}\|_F^2 = \sum_{i < j} \operatorname{Tr}\bigl((E_i E_j + E_j E_i)^2\bigr) = 2 Q_{22} + 2 \mathcal{A} = \|S\|_F^2 - P_4 + 2 \mathcal{A}$.
2. $\sum_{i < j} \langle X_{ij}, E_i^2 + E_j^2 \rangle_F = \sum_{i=0}^{m-1} \bigl\langle \sum_{j \neq i} X_{ij}, E_i^2 \bigr\rangle_F = \sum_{i=0}^{m-1} \langle -2 E_i^2, E_i^2 \rangle_F = -2 P_4$.
3. $\sum_{i < j} \langle X_{ij}, S \rangle_F = \bigl\langle \sum_{i < j} X_{ij}, S \bigr\rangle_F = \langle -S, S \rangle_F = -\|S\|_F^2$.
4. $\sum_{i < j} \|E_i^2 + E_j^2\|_F^2 = (m - 1) P_4 + 2 Q_{22} = (m - 2) P_4 + \|S\|_F^2$.
5. $\sum_{i < j} \langle E_i^2 + E_j^2, S \rangle_F = (m - 1) \langle S, S \rangle_F = (m - 1) \|S\|_F^2$.
6. $\sum_{i < j} \|S\|_F^2 = \frac{m(m - 1)}{2} \|S\|_F^2$.

Combining items 1–6 gives
$$\Phi(a, b) = 2 \mathcal{A} + \left(1 - 2 b + a^2 + 2(m - 1) a b + \frac{m(m - 1)}{2} b^2\right) \|S\|_F^2 + \bigl(-1 - 4 a + (m - 2) a^2\bigr) P_4.$$
Now specialize to
$$a := \frac{2}{m - 2}, \qquad b := -\frac{2}{(m - 1)(m - 2)}.$$
Direct substitution yields:
- Coefficient of $P_4$:
  $$-1 - \frac{8}{m - 2} + \frac{4}{m - 2} = -1 - \frac{4}{m - 2} = -\frac{m + 2}{m - 2}.$$
- Coefficient of $\|S\|_F^2$: summing the terms over the common denominator $(m - 1)(m - 2)^2$,
  $$1 - 2 b + a^2 + 2(m - 1) a b + \frac{m(m - 1)}{2} b^2 = 1 + \frac{4}{(m - 1)(m - 2)} + \frac{4}{(m - 2)^2} - \frac{8}{(m - 2)^2} + \frac{2 m}{(m - 1)(m - 2)^2}$$
  $$= \frac{(m - 1)(m - 2)^2 + 4(m - 2) - 4(m - 1) + 2 m}{(m - 1)(m - 2)^2} = \frac{(m - 2)(m^2 - 3 m + 4)}{(m - 1)(m - 2)^2} = \frac{m^2 - 3 m + 4}{(m - 1)(m - 2)}.$$
Hence
$$\Phi\!\left(\frac{2}{m - 2}, -\frac{2}{(m - 1)(m - 2)}\right) = 2 \mathcal{A} + \frac{m^2 - 3m + 4}{(m - 1)(m - 2)} \|S\|_F^2 - \frac{m + 2}{m - 2} P_4.$$

Next, since $[E_i, E_j]^T = -[E_i, E_j]$, we have $\|[E_i, E_j]\|_F^2 = -\operatorname{Tr}\bigl((E_i E_j - E_j E_i)^2\bigr) = 2\operatorname{Tr}(E_i^2 E_j^2) - 2\operatorname{Tr}(E_i E_j E_i E_j)$, so
$$\Psi := \sum_{0 \le i < j \le m-1} \|[E_i, E_j]\|_F^2 = 2 Q_{22} - 2 \mathcal{A} = \|S\|_F^2 - P_4 - 2 \mathcal{A}.$$
Take the positive linear combination $3(m - 1)(m - 2)\,\Phi\!\left(\frac{2}{m - 2}, -\frac{2}{(m - 1)(m - 2)}\right) + m(m - 3)\,\Psi$:
- Coefficient of $\mathcal{A}$: $6(m - 1)(m - 2) - 2 m(m - 3) = 4(m^2 - 3m + 3)$.
- Coefficient of $\|S\|_F^2$: $3(m^2 - 3m + 4) + m(m - 3) = 4(m^2 - 3m + 3)$.
- Coefficient of $P_4$: $-3(m - 1)(m + 2) - m(m - 3) = -4 m^2 + 6 = -10(m^2 - 3m + 3) + 6(m - 2)(m - 3)$.
  *(Check: $-10(m^2 - 3m + 3) + 6(m^2 - 5m + 6) = -4 m^2 + 6$, and $-3(m^2 + m - 2) - (m^2 - 3m) = -4 m^2 + 6$.)*

Comparing with Lemma 2.1 ($2\|S\|_F^2 + 2\mathcal{A} - 5 P_4 = 8 S_4^{(m)}(E)$) gives
$$3(m - 1)(m - 2)\,\Phi\!\left(\frac{2}{m - 2}, -\frac{2}{(m - 1)(m - 2)}\right) + m(m - 3)\,\Psi = 16(m^2 - 3m + 3)\, S_4^{(m)}(E) + 6(m - 2)(m - 3)\, P_4.$$
Multiplying both sides by $(m - 1)(m - 2)$ clears the denominator inside $\Phi$ and produces (3). Since $m \ge 4$, both coefficients on the right-hand side of (3) are strictly positive, yielding (4).

**Equality characterization.** Equality holds in (4) if and only if both sums on the right-hand side of (3) vanish:
1. $[E_i, E_j] = 0$ for all $i < j$, which is equivalent to $E_0, \dots, E_{m-1}$ being simultaneously orthogonally diagonalizable.
2. On every joint eigenvector with real eigenvalues $x = (x_0, \dots, x_{m-1})$ satisfying $\sum_{k=0}^{m-1} x_k = 0$ and $s := \sum_{k=0}^{m-1} x_k^2$, we have for every $0 \le i < j \le m - 1$:
   $$(m - 1)(m - 2) x_i x_j + (m - 1)(x_i^2 + x_j^2) = s. \tag{5}$$

If $s = 0$, then $x = 0$, which is a scalar multiple ($0$) of $(m - 1, -1, \dots, -1)$. Assume $s > 0$. Subtracting (5) for $(i, k)$ from (5) for $(i, j)$ (for any pairwise distinct $i, j, k$) yields
$$(m - 1)(x_j - x_k)\bigl(x_j + x_k + (m - 2) x_i\bigr) = 0.$$
Hence for every distinct triple $(i, j, k)$, either $x_j = x_k$ or $x_j + x_k + (m - 2) x_i = 0$. Let $r$ be the number of distinct values among $x_0, \dots, x_{m-1}$. Since $s > 0$ and $\sum x_k = 0$, we have $r \ge 2$. If $r \ge 3$, pick indices $i, j, k$ with pairwise distinct values $x_i, x_j, x_k$; then both $x_j + x_k + (m - 2) x_i = 0$ and (swapping $i \leftrightarrow j$) $x_i + x_k + (m - 2) x_j = 0$, whose difference gives $(m - 3)(x_i - x_j) = 0$, contradicting $m \ge 4$ and $x_i \neq x_j$. Thus $r = 2$: $t$ entries equal $u$ and $m - t$ entries equal $v$ ($u \neq v$, $1 \le t \le m - 1$). Since $m \ge 4$, at least one multiplicity is $\ge 2$; without loss of generality $m - t \ge 2$. Picking distinct indices $i, j, \ell$ with $x_i = v$, $x_j = u$, $x_\ell = v$ (so $x_j \neq x_\ell$) forces $u + v + (m - 2) v = 0$, i.e., $u = -(m - 1) v$. Finally, $0 = t u + (m - t) v = m(1 - t) v$ forces $t = 1$, so $x$ is a permutation of $(-v)(m - 1, -1, \dots, -1)$. Conversely, every such vector satisfies (5) directly (since $(m - 1)(m - 2)(-(m - 1)) + (m - 1)((m - 1)^2 + 1) = m(m - 1) = s$ and $(m - 1)(m - 2)(1) + (m - 1)(2) = m(m - 1) = s$). $\square$

---

## 3. Complete Zero-Exception Classification of Rainbow $C_4$ (Theorem 2)

Let an $m$-edge-coloring of $K_n$ ($m \ge 4$) have color-class adjacency matrices $A_0, \dots, A_{m-1}$. Define
$$Z^{(m)} := \sum_{0 \le a < b < c < d \le m-1} \Bigl(\operatorname{Tr}(A_a A_b A_c A_d) + \operatorname{Tr}(A_a A_b A_d A_c) + \operatorname{Tr}(A_a A_c A_b A_d)\Bigr).$$

**Lemma 3.1 (Exact Rainbow $C_4$ Count).** *For any edge-coloring of $K_n$ with $m \ge 4$ colors, $Z^{(m)}$ equals the exact number $N_{\mathrm{rb}}(C_4)$ of unordered rainbow $4$-cycles in $K_n$.*

*Proof.* For any four distinct colors $a, b, c, d$,
$$\operatorname{Tr}(A_a A_b A_c A_d) = \sum_{v_0, v_1, v_2, v_3 \in [n]} (A_a)_{v_0 v_1} (A_b)_{v_1 v_2} (A_c)_{v_2 v_3} (A_d)_{v_3 v_0}.$$
In any nonzero term, $v_0 \neq v_1, v_1 \neq v_2, v_2 \neq v_3, v_3 \neq v_0$ because each $A_c$ has zero diagonal. Moreover, $v_0 \neq v_2$ (otherwise the single edge $\{v_0, v_1\} = \{v_2, v_1\}$ would carry both colors $a$ and $b$, contradicting $a \neq b$), and symmetrically $v_1 \neq v_3$ (since $b \neq c$). Thus every nonzero term is a simple $4$-cycle $(v_0, v_1, v_2, v_3)$ whose edges have colors $(a, b, c, d)$ in cyclic order.

Conversely, fix any unordered rainbow $4$-cycle $C$ whose four edges have color set $\{a, b, c, d\}$ with $a < b < c < d$. The edge of color $a$ in $C$ has a unique opposite edge in $C$, whose color is one of $c$, $d$, or $b$, corresponding uniquely to the cyclic order $(a, b, c, d)$, $(a, b, d, c)$, or $(a, c, b, d)$ up to reversal. In that unique representative, say $(a, b, c, d)$, the vertices $v_0, v_1, v_2, v_3$ are uniquely determined as the vertices of $C$ incident to color pairs $\{d, a\}$, $\{a, b\}$, $\{b, c\}$, and $\{c, d\}$, respectively. Hence every unordered rainbow $C_4$ contributes exactly $1$ to $Z^{(m)}$. $\square$

**Lemma 3.2 (Centered Matrix Expansion for Balanced Colorings).** *Suppose $K_n$ ($n = m d + 1$, $m \ge 4$, $d \ge 1$) is given a completely balanced $m$-coloring with adjacency matrices $A_0, \dots, A_{m-1}$. Define*
$$E_c := A_c - \frac{1}{m}(J - I) \qquad (0 \le c \le m - 1).$$
*Then:*
1. *$E_c = P\bigl(A_c + \frac{1}{m} I\bigr) P$, $E_c^T = E_c$, $E_c \mathbf{1} = 0$, $E_c P = P E_c = E_c$, $\operatorname{Tr}(E_c) = 0$, and $\sum_{c=0}^{m-1} E_c = 0$.*
2. *$\operatorname{Tr}(E_c^2) = \frac{m - 1}{m^2} n(n - 1)$ and $\|E_c\|_{\mathrm{op}} \le d + \frac{1}{m} = \frac{n}{m}$ for every $c$, whence*
   $$\sum_{c=0}^{m-1} \operatorname{Tr}(E_c^2) = \frac{m - 1}{m} n(n - 1), \quad \sum_{c=0}^{m-1} \operatorname{Tr}(E_c^3) \le \frac{m - 1}{m^2} n^2(n - 1), \quad \sum_{c=0}^{m-1} \operatorname{Tr}(E_c^4) \le \frac{m - 1}{m^3} n^3(n - 1).$$
3. *The exact identity holds:*
   $$N_{\mathrm{rb}}(C_4) = Z^{(m)} = 3\binom{m}{4} d^4 + S_4^{(m)}(E) - \frac{m - 3}{m} \sum_{i=0}^{m-1} \operatorname{Tr}(E_i^3) - \frac{3(m - 2)(m - 3)}{4 m^2} \sum_{i=0}^{m-1} \operatorname{Tr}(E_i^2) + \frac{3\binom{m}{4}}{m^4}(n - 1). \tag{6}$$

*Proof.*
1. Since $A_c J = J A_c = d J$ and $J^2 = n J$, expanding $P(A_c + \frac{1}{m} I)P = (I - \frac{1}{n} J)(A_c + \frac{1}{m} I)(I - \frac{1}{n} J)$ gives $A_c + \frac{1}{m} I - \frac{d + 1/m}{n} J$. Because $d + \frac{1}{m} = \frac{n - 1}{m} + \frac{1}{m} = \frac{n}{m}$, this equals $A_c - \frac{1}{m}(J - I) = E_c$. From this, $E_c^T = E_c$, $E_c P = P E_c = E_c$, $E_c \mathbf{1} = 0$, $\operatorname{Tr}(E_c) = \operatorname{Tr}(A_c) - 0 = 0$, and $\sum_{c=0}^{m-1} E_c = \sum_{c=0}^{m-1} A_c - (J - I) = 0$.
2. Entrywise, $E_c$ has zero diagonal, $n d = \frac{n(n - 1)}{m}$ off-diagonal entries equal to $1 - \frac{1}{m}$, and $n(n - 1 - d) = \frac{m - 1}{m} n(n - 1)$ off-diagonal entries equal to $-\frac{1}{m}$. Hence
   $$\operatorname{Tr}(E_c^2) = \sum_{u \neq v} (E_c)_{uv}^2 = \frac{n(n - 1)}{m}\left(\frac{m - 1}{m}\right)^2 + \frac{m - 1}{m} n(n - 1)\left(\frac{1}{m}\right)^2 = \frac{m - 1}{m^2} n(n - 1).$$
   For the operator norm, $E_c \mathbf{1} = 0$, while for any unit vector $x \perp \mathbf{1}$ we have $E_c x = (A_c + \frac{1}{m} I) x$. Since $A_c$ is symmetric $d$-regular, $\|A_c\|_{\mathrm{op}} = d$, so $\|E_c x\|_2 \le d + \frac{1}{m} = \frac{n}{m}$. Thus $\|E_c\|_{\mathrm{op}} \le \frac{n}{m}$. Since $E_c$ is real symmetric, its eigenvalues $\lambda_r$ satisfy $|\lambda_r| \le \frac{n}{m}$, so $\operatorname{Tr}(E_c^3) = \sum_r \lambda_r^3 \le \frac{n}{m} \sum_r \lambda_r^2 = \frac{n}{m} \operatorname{Tr}(E_c^2)$ and $\operatorname{Tr}(E_c^4) = \sum_r \lambda_r^4 \le \frac{n^2}{m^2} \operatorname{Tr}(E_c^2)$. Summing over $0 \le c \le m - 1$ gives all three inequalities.
3. Write $A_c = d \frac{J}{n} + B_c$ with $B_c := E_c - \frac{1}{m} P$. Because $\frac{J}{n} P = P \frac{J}{n} = 0$ and $\frac{J}{n} E_c = E_c \frac{J}{n} = 0$, the rank-$1$ projection $\frac{J}{n}$ is orthogonal to every $B_c$. Hence for any four colors $a, b, c, d$,
   $$\operatorname{Tr}(A_a A_b A_c A_d) = d^4 \operatorname{Tr}\!\left(\frac{J}{n}\right) + \operatorname{Tr}(B_a B_b B_c B_d) = d^4 + \operatorname{Tr}\!\left(\bigl(E_a - \tfrac{1}{m} P\bigr)\bigl(E_b - \tfrac{1}{m} P\bigr)\bigl(E_c - \tfrac{1}{m} P\bigr)\bigl(E_d - \tfrac{1}{m} P\bigr)\right).$$
   Summing over all $3\binom{m}{4}$ terms in $Z^{(m)}$ and using $P E_i = E_i P = E_i$, $P^2 = P$, $\operatorname{Tr}(P) = n - 1$, and $\operatorname{Tr}(E_i) = 0$:
   - *Constant term:* $3\binom{m}{4} d^4$.
   - *Four-$E$ term:* $S_4^{(m)}(E)$.
   - *Three-$E$ term:* For each fixed unordered triple $\{a, b, c\}$, there are $m - 3$ choices for the fourth color, and in each of the $3$ cyclic orderings of the quadruple, replacing the fourth factor by $-\frac{1}{m} P$ produces $-\frac{1}{m}\operatorname{Tr}(E_a E_b E_c)$ (since $\operatorname{Tr}(E_a E_b E_c) = \operatorname{Tr}(E_a E_c E_b)$ by symmetry). Thus the total $3$-$E$ contribution is
     $$-\frac{3(m - 3)}{m} \sum_{0 \le a < b < c \le m-1} \operatorname{Tr}(E_a E_b E_c) = -\frac{m - 3}{2 m} \sum_{\substack{a, b, c \\ \text{distinct}}} \operatorname{Tr}(E_a E_b E_c).$$
     Expanding $0 = \operatorname{Tr}\bigl((\sum_i E_i)^3\bigr) = \sum_i \operatorname{Tr}(E_i^3) + 3 \sum_{i \neq j} \operatorname{Tr}(E_i^2 E_j) + \sum_{a, b, c \text{ distinct}} \operatorname{Tr}(E_a E_b E_c)$ and using $\sum_{j \neq i} E_j = -E_i$ yields $\sum_{a, b, c \text{ distinct}} \operatorname{Tr}(E_a E_b E_c) = 2 \sum_{i=0}^{m-1} \operatorname{Tr}(E_i^3)$. Substituting gives $-\frac{m - 3}{m} \sum_{i=0}^{m-1} \operatorname{Tr}(E_i^3)$.
   - *Two-$E$ term:* Each unordered pair $\{i, j\}$ lies in $\binom{m - 2}{2}$ quadruples, and in each of the $3$ cyclic orderings of a quadruple there is $1$ choice of the two non-$\{i, j\}$ factors to replace by $-\frac{1}{m} P$, yielding $+\frac{1}{m^2} \operatorname{Tr}(E_i E_j)$. Summing gives
     $$+\frac{3}{m^2}\binom{m - 2}{2} \sum_{0 \le i < j \le m-1} \operatorname{Tr}(E_i E_j) = -\frac{3(m - 2)(m - 3)}{4 m^2} \sum_{i=0}^{m-1} \operatorname{Tr}(E_i^2),$$
     since $0 = \operatorname{Tr}\bigl((\sum_i E_i)^2\bigr) = \sum_i \operatorname{Tr}(E_i^2) + 2 \sum_{i < j} \operatorname{Tr}(E_i E_j)$.
   - *One-$E$ term:* $0$ (since $\operatorname{Tr}(E_i) = 0$).
   - *Zero-$E$ term:* $3\binom{m}{4} \frac{1}{m^4} \operatorname{Tr}(P^4) = \frac{3\binom{m}{4}}{m^4}(n - 1)$.

   Combining all six pieces yields (6). $\square$

**Theorem 2 (Complete Zero-Exception Classification of Rainbow $C_4$).** *Let $m \ge 4$ and let $n = m d + 1$ with $d \ge 1$ and $n d$ even.*
1. *Every completely balanced $m$-coloring of $K_n$ contains a rainbow copy of $C_4$ **if and only if $(m, n) \neq (4, 9)$**.*
2. *At $(m, n) = (4, 9)$, the four parallel classes of the affine plane $\mathrm{AG}(2, 3)$ on $\mathbb{F}_3^2$ form a completely balanced $4$-coloring of $K_9$ with $N_{\mathrm{rb}}(C_4) = 0$ whose centered matrices $E_0, E_1, E_2, E_3$ attain exact equality in Theorem 1.*
3. *For every $m \ge 4$ and every admissible $n = m d + 1$ with $(m, n) \notin \{(4, 9), (5, 6)\}$, setting $A := m^2 - 3m + 3$,*
   $$N_{\mathrm{rb}}(C_4) \ge \frac{d(m - 1)(m - 3)}{8 m^2 A}\, R(m, d) > 0, \tag{7}$$
   *where*
   $$R(m, d) := m^4 (m - 2)(m - 3) d^3 - m^2 (8 m^2 - 15 m + 6) d^2 - m\bigl(9(m - 2) + (6 m + 4) A\bigr) d - \bigl(3(m - 2) + (5 m - 2) A\bigr).$$
   *Asymptotically for fixed $m \ge 4$ and $n \to \infty$,*
   $$N_{\mathrm{rb}}(C_4) \ge \frac{(m - 1)(m - 2)(m - 3)^2}{8 m^2 (m^2 - 3m + 3)}\, n^4 - O_m(n^3).$$
   *In particular, for $m = 4$ and every $n \equiv 1 \pmod 8$ with $n \ge 17$, $N_{\mathrm{rb}}(C_4) \ge \frac{3}{448} n^4 - O(n^3)$ (and already $N_{\mathrm{rb}}(C_4) \ge \frac{7701}{56} > 137$ at $n = 17$).*

*Proof.*
**Step 1 (The counterexample at $(m, n) = (4, 9)$).** Identify $V(K_9)$ with $\mathbb{F}_3^2$, and color each edge $\{u, v\}$ by the direction (slope in $\mathbb{P}^1(\mathbb{F}_3) = \{0, 1, 2, \infty\}$) of the unique affine line through $u$ and $v$. Each of the $4$ color classes consists of $3$ vertex-disjoint triangles (lines of $\mathrm{AG}(2, 3)$), so the coloring is completely balanced with $d = 2$. In any rainbow $4$-cycle $(v_0, v_1, v_2, v_3)$, all four edges must have distinct slopes; however, four points in $\mathbb{F}_3^2$ spanned by a $4$-cycle satisfy $(v_1 - v_0) + (v_2 - v_1) + (v_3 - v_2) + (v_0 - v_3) = (0, 0)$. Since every nonzero vector in $\mathbb{F}_3^2$ has the form $\pm w_s$ for the four canonical slope vectors $w_0 = (1, 0)$, $w_1 = (1, 1)$, $w_2 = (1, 2)$, $w_\infty = (0, 1)$, a rainbow $4$-cycle requires signs $\varepsilon_0, \varepsilon_1, \varepsilon_2, \varepsilon_\infty \in \{\pm 1\}$ with
$$\varepsilon_0 (1, 0) + \varepsilon_1 (1, 1) + \varepsilon_2 (1, 2) + \varepsilon_\infty (0, 1) \equiv (0, 0) \pmod 3.$$
Looking at the first coordinate, $\varepsilon_0 + \varepsilon_1 + \varepsilon_2 \equiv 0 \pmod 3$ forces $\varepsilon_0 = \varepsilon_1 = \varepsilon_2 =: \varepsilon \in \{\pm 1\}$. Substituting into the second coordinate gives $\varepsilon(1 + 2) + \varepsilon_\infty \equiv \varepsilon_\infty \equiv 0 \pmod 3$, impossible since $\varepsilon_\infty \in \{\pm 1\}$. Thus $N_{\mathrm{rb}}(C_4) = 0$. Moreover, each $A_c$ is a Cayley adjacency matrix on the abelian group $\mathbb{F}_3^2$, so $E_0, E_1, E_2, E_3$ mutually commute. For any nontrivial character $\chi \in \widehat{\mathbb{F}_3^2} \setminus \{1\}$, the kernel $\ker(\chi)$ is a line through $0$ in one unique direction $c^*$; summing $\chi$ over the two **nonzero** points of that line gives $2$ (yielding eigenvalue $2 + \frac{1}{4} = \frac{9}{4}$ for $E_{c^*}$), while summing $\chi$ over the two **nonzero** points of each of the other three lines through $0$ gives $-1$ (since the sum over all three points of a line not in $\ker(\chi)$ is $0$ and $\chi(0) = 1$, yielding eigenvalue $-1 + \frac{1}{4} = -\frac{3}{4}$ for $E_c$, $c \neq c^*$). Since $\chi$ and its complex conjugate $\bar{\chi}$ share the same kernel and the same real eigenvalues for every $E_c$, taking $\operatorname{Re}\chi$ and $\operatorname{Im}\chi$ across the four conjugate pairs $\{\chi, \bar{\chi}\}$ yields an orthogonal real joint eigenbasis of $\mathbf{1}^\perp$ on which every joint eigenvalue vector is a permutation of $\frac{3}{4}(3, -1, -1, -1)$, attaining exact equality in Theorem 1.

**Step 2 (Direct proof for $(m, n) = (5, 6)$).** Any completely balanced $5$-coloring of $K_6$ has $d = 1$, i.e., it is a decomposition of $E(K_6)$ into $5$ perfect matchings (a $1$-factorization). Fix any two distinct colors $0, 1$. Their union is a $2$-regular spanning subgraph of $K_6$; since a triangle $K_3$ cannot be properly $2$-edge-colored into two matchings, this union must be a $6$-cycle $(v_0, v_1, v_2, v_3, v_4, v_5)$ alternating colors $0$ and $1$ (with $v_0 v_1$ of color $0$). Let the main diagonal $v_0 v_3$ have color $2$, and let the main diagonal $v_1 v_4$ have color $c \in \{2, 3, 4\}$.
- If $c \neq 2$, then $(v_0, v_1, v_4, v_3)$ is a $4$-cycle with edge colors $(0, c, 1, 2)$, which are pairwise distinct—a rainbow $C_4$.
- If $c = 2$, then color $2$ is a perfect matching containing $v_0 v_3$ and $v_1 v_4$, so its third edge must be $v_2 v_5$. The $6$ remaining edges of $K_6$ form the two disjoint triangles $\{v_0, v_2, v_4\}$ and $\{v_1, v_3, v_5\}$, which cannot be decomposed into two matchings (colors $3$ and $4$), a contradiction.

Hence every completely balanced $5$-coloring of $K_6$ contains a rainbow $C_4$.

**Step 3 (Universal lower bound (7) for all remaining $(m, n)$).** Substitute Theorem 1 ($S_4^{(m)}(E) \ge -\frac{3(m - 2)(m - 3)}{8 A} \sum_i \operatorname{Tr}(E_i^4)$ with $A := m^2 - 3m + 3$) and Lemma 3.2(2) into Lemma 3.2(3), using $n = m d + 1$ and $n - 1 = m d$:
$$N_{\mathrm{rb}}(C_4) \ge \frac{m(m - 1)(m - 2)(m - 3)}{8} d^4 - \frac{3(m - 2)(m - 3)}{8 A} \cdot \frac{m - 1}{m^3} (m d + 1)^3 (m d)$$
$$\quad - \frac{m - 3}{m} \cdot \frac{m - 1}{m^2} (m d + 1)^2 (m d) - \frac{3(m - 2)(m - 3)}{4 m^2} \cdot \frac{m - 1}{m} (m d + 1)(m d) + \frac{m(m - 1)(m - 2)(m - 3)}{8 m^4} (m d).$$
Factoring out $\frac{d(m - 1)(m - 3)}{8 m^2 A}$ produces
$$m^3 (m - 2) A d^3 - 3(m - 2)(m d + 1)^3 - 8 A (m d + 1)^2 - 6(m - 2) A (m d + 1) + (m - 2) A.$$
Expanding in powers of $d$ and using $A - 3 = m^2 - 3 m = m(m - 3)$:
- Coefficient of $d^3$: $m^3(m - 2)(A - 3) = m^4(m - 2)(m - 3) =: c_3(m)$.
- Coefficient of $-d^2$: $9 m^2(m - 2) + 8 m^2 A = m^2(8 m^2 - 15 m + 6) =: b_2(m)$.
- Coefficient of $-d$: $9 m(m - 2) + 16 m A + 6 m(m - 2) A = m\bigl(9(m - 2) + (6 m + 4) A\bigr) =: b_1(m)$.
- Constant term (negated): $3(m - 2) + 8 A + 6(m - 2) A - (m - 2) A = 3(m - 2) + (5 m - 2) A =: b_0(m)$.

This establishes the exact formula $R(m, d) = c_3(m) d^3 - b_2(m) d^2 - b_1(m) d - b_0(m)$ in (7). Since $A = m^2 - 3m + 3 > 0$ and $8 m^2 - 15 m + 6 = 8(m - 4)^2 + 49(m - 4) + 74 > 0$ for every $m \ge 4$, all four coefficients $c_3(m), b_2(m), b_1(m), b_0(m)$ are strictly positive for every $m \ge 4$. Consequently, for each fixed $m \ge 4$, the function
$$\frac{R(m, d)}{d^3} = c_3(m) - \frac{b_2(m)}{d} - \frac{b_1(m)}{d^2} - \frac{b_0(m)}{d^3}$$
is strictly increasing in $d \ge 1$: if $R(m, d_0) > 0$, then $R(m, d) > 0$ for every $d \ge d_0$.

We check the minimal admissible $d_0$ for each $m \ge 4$:
- **$m = 4$:** Since $m$ is even, $d$ must be even; the first admissible $d$ after $(4, 9)$ ($d = 2$) is $d_0 = 4$ ($n = 17$). Direct evaluation gives $R(4, 4) = 10{,}268 > 0$, so $N_{\mathrm{rb}}(C_4) \ge \frac{4 \cdot 3 \cdot 1}{8 \cdot 16 \cdot 7} \cdot 10{,}268 = \frac{7701}{56} > 137$ at $n = 17$, and $R(4, d) > 0$ for all $d \ge 4$.
- **$m = 5$:** For $d_0 = 2$ ($n = 11$), $R(5, 2) = 11{,}902 > 0$ (giving $N_{\mathrm{rb}}(C_4) \ge \frac{23804}{325} > 73$), so $R(5, d) > 0$ for all $d \ge 2$. Together with Step 2 ($d = 1, n = 6$), this covers all $d \ge 1$.
- **$m = 6$:** Since $m$ is even, $d$ must be even, so the smallest admissible value is $d_0 = 2$ ($n = 13$). Direct evaluation gives $R(6, 2) = 83{,}928 > 0$ (giving $N_{\mathrm{rb}}(C_4) \ge \frac{17485}{42} > 416$), so $R(6, d) > 0$ for all even $d \ge 2$.
- **$m \ge 7$:** Writing $m = 7 + u$ with $u \ge 0$ and expanding $R(7 + u, 1)$ directly gives
  $$R(7 + u, 1) = u^6 + 37 u^5 + 552 u^4 + 4210 u^3 + 17013 u^2 + 33295 u + 22328 > 0 \qquad (\forall\, u \ge 0).$$
  Thus $R(m, 1) > 0$, and hence $R(m, d) > 0$ for all $m \ge 7$ and all $d \ge 1$.

Finally, substituting $d = (n - 1)/m$ into the leading term $\frac{d(m - 1)(m - 3)}{8 m^2 A} \cdot m^4(m - 2)(m - 3) d^3$ gives $\frac{(m - 1)(m - 2)(m - 3)^2}{8 m^2 (m^2 - 3m + 3)} n^4 - O_m(n^3)$. $\square$

---

## 4. Complete Resolution of $C_4$-Core Graphs and All $m \le 4$-Edge Graphs (Theorem 3)

**Theorem 3 (Infinite Positive Class: All $C_4$-Core Graphs).** *Let $G$ be a finite simple graph with $m \ge 4$ edges and $v = |V(G)|$ vertices whose $2$-core is isomorphic to $C_4$ (i.e., $G$ is the vertex-disjoint union of a $C_4$-unicyclic connected component and an arbitrary forest, possibly including isolated vertices). Then for every admissible $n = m d + 1$ ($n d$ even) satisfying*
$$d \ge \begin{cases} \max(v - 1, 4) & \text{if } m = 4, \\ v - 1 & \text{if } m \ge 5, \end{cases} \tag{8}$$
*every completely balanced $m$-coloring of $K_n$ contains a rainbow copy of $G$.*

*Proof.* First check that $(m, n) \neq (4, 9)$: when $m = 4$, $d \ge 4$ gives $n \ge 17$; when $m \ge 5$, $G$ has $m \ge 5$ edges and $2$-core $C_4$, so $v \ge 5$ and $d \ge v - 1 \ge 4$. By Theorem 2, $K_n$ contains a rainbow copy $H$ of $C_4$, using some $4$-element set $C_0 \subseteq \{0, \dots, m - 1\}$ of colors.

Let $H_0 \subseteq G$ be the unique $2$-core of $G$ ($H_0 \cong C_4$). Because removing $E(H_0)$ leaves a forest $F := G - E(H_0)$ of $m - 4$ edges such that every nontrivial connected component of $F$ either meets $V(H_0)$ in a single vertex (a tree rooted on $H_0$) or is a tree disjoint from $V(H_0)$, we can order the $m - 4$ edges of $F$ as $e_1, \dots, e_{m - 4}$ and assign the $m - 4$ unused colors $\{0, \dots, m - 1\} \setminus C_0$ bijectively as $c_1, \dots, c_{m - 4}$ so that each $e_j = u_j w_j$ attaches a fresh vertex $w_j$ to a vertex $u_j$ that either already belongs to $V(H_0) \cup \{u_1, w_1, \dots, u_{j - 1}, w_{j - 1}\}$ or is the chosen root of a new tree component of $F$ disjoint from $V(H_0)$ (encountered for the first time at step $j$).

Start by embedding $H_0$ onto the rainbow $4$-cycle $H \subseteq K_n$. For $j = 1, \dots, m - 4$:
- If $u_j$ is the root of a new tree component of $F$, map $u_j$ to any vertex of $K_n$ not yet used (possible since at most $v - 2 < v \le n$ vertices have been used; indeed $n = m d + 1 \ge 4(v - 1) + 1 = 4 v - 3 \ge v$ for all $v \ge 1$).
- Now $u_j$ is mapped to a vertex $x \in V(K_n)$, and $w_j$ is not yet mapped, so at most $v - 1$ vertices of $K_n$ are currently used (hence at most $v - 2$ vertices other than $x$). Because the coloring is completely balanced, $x$ has $d$ neighbors in color $c_j$. Since $d \ge v - 1 > v - 2$, at least one color-$c_j$ neighbor $y$ of $x$ is unused; map $w_j$ to $y$.

Finally, map any isolated vertices of $G$ to distinct remaining unused vertices of $K_n$ (possible since $n \ge v$). The resulting embedding is a rainbow copy of $G$. $\square$

**Corollary 3.1 (Complete Resolution of Erdős Problem #811 for All $m \le 4$-Edge Graphs).** *Every finite simple graph $G$ with $m \in \{1, 2, 3, 4\}$ edges (and any number of isolated vertices) satisfies the Erdős–Tuza property: every completely balanced $m$-coloring of $K_{m d + 1}$ ($n d$ even) contains a rainbow copy of $G$ whenever $d \ge |V(G)| - 1$ (for $2$-core $\emptyset$ or $K_3$) or $d \ge \max(|V(G)| - 1, 4)$ (for $2$-core $C_4$).*

*Proof.* Let $H_0$ be the $2$-core of $G$. If $H_0 \neq \emptyset$, then $\delta(H_0) \ge 2$ and $|E(H_0)| \le m \le 4$, so $2 |V(H_0)| \le \sum_{x \in V(H_0)} \deg_{H_0}(x) = 2 |E(H_0)| \le 8$, giving $|V(H_0)| \in \{3, 4\}$.
- If $|V(H_0)| = 3$, then $\delta(H_0) \ge 2$ forces $H_0 \cong K_3$.
- If $|V(H_0)| = 4$, then $\sum_{x \in V(H_0)} \deg_{H_0}(x) \le 8$ with all degrees $\ge 2$ forces $H_0$ to be $2$-regular on $4$ vertices, so $H_0 \cong C_4$.

Hence every graph with $m \le 4$ edges has $2$-core in $\{\emptyset, K_3, C_4\}$. Up to isolated vertices, there are exactly $19$ such graphs ($1$ with $m = 1$, $2$ with $m = 2$, $5$ with $m = 3$, and $11$ with $m = 4$: $8$ forests, $K_3 \sqcup K_2$, the paw $K_3 + e$, and $C_4$). Graphs with $2$-core $\emptyset$ or $K_3$ are covered for all $d \ge |V(G)| - 1$ by [ET93, EPAD26] (taking a rainbow $K_3$ when the $2$-core is $K_3$, which exists for every balanced $m$-coloring with $m \ge 3$ and $d \ge 1$, and greedily attaching the remaining forest edges as in Theorem 3); graphs with $2$-core $C_4$ are covered by Theorem 3. $\square$

---

## 5. Extension to Non-Uniform Regular Colorings (Theorem 4)

The centered-matrix identity and Theorem 1 do not require equal color densities.

**Theorem 4 (Rainbow $C_4$ in Non-Uniform Regular $m$-Colorings).** *Let $m \ge 4$ and $n \ge 2$, and suppose $K_n$ is edge-colored with $m$ colors such that color class $c$ is $d_c$-regular ($d_c \ge 1$, $\sum_{c=0}^{m-1} d_c = n - 1$). Put $p_c := d_c / (n - 1) \in (0, 1)$, $\mathbf{p} = (p_0, \dots, p_{m-1})$, $e_4(\mathbf{p}) := \sum_{0 \le a < b < c < d \le m-1} p_a p_b p_c p_d$, and*
$$\Delta_m(\mathbf{p}) := 3 e_4(\mathbf{p}) - \frac{3(m - 2)(m - 3)}{8(m^2 - 3m + 3)} \sum_{c=0}^{m-1} p_c^3 (1 - p_c).$$
*Then*
$$N_{\mathrm{rb}}(C_4) \ge \Delta_m(\mathbf{p})\, n^4 - \left(\frac{3}{4}\binom{m}{4} + \frac{1}{2}\right) n^3 - \frac{9}{8}\binom{m}{4} n^2. \tag{9}$$
*In particular, whenever $\Delta_m(\mathbf{p}) > 0$ (for $m = 4$, equivalently $28\, p_0 p_1 p_2 p_3 > \sum_{c=0}^3 p_c^3 (1 - p_c)$), every regular $m$-coloring of $K_n$ with density vector $\mathbf{p}$ contains $\Omega(n^4)$ rainbow $4$-cycles for all sufficiently large $n$.*

*Proof.* Set $E_c := A_c - p_c(J - I)$ for $0 \le c \le m - 1$. Since $d_c + p_c = p_c(n - 1) + p_c = p_c n$, expanding $P(A_c + p_c I)P$ yields $A_c + p_c I - \frac{d_c + p_c}{n} J = E_c$. Thus $E_c^T = E_c$, $E_c \mathbf{1} = 0$, $E_c P = P E_c = E_c$, $\operatorname{Tr}(E_c) = 0$, and $\sum_{c=0}^{m-1} E_c = (J - I) - (\sum p_c)(J - I) = 0$. Entrywise,
$$\operatorname{Tr}(E_c^2) = n d_c (1 - p_c)^2 + n(n - 1 - d_c) p_c^2 = p_c(1 - p_c) n(n - 1),$$
and on $\mathbf{1}^\perp$ we have $\|E_c\|_{\mathrm{op}} \le d_c + p_c = p_c n$, giving $\operatorname{Tr}(E_c^4) \le p_c^3(1 - p_c) n^3(n - 1) < p_c^3(1 - p_c) n^4$.

Write $A_c = d_c \frac{J}{n} + E_c - p_c P$. By orthogonality of $\frac{J}{n}$ and $P$, each of the $3\binom{m}{4}$ summands of $Z^{(m)} = N_{\mathrm{rb}}(C_4)$ (Lemma 3.1) expands as
$$\operatorname{Tr}(A_a A_b A_c A_d) = d_a d_b d_c d_d + \operatorname{Tr}\!\left((E_a - p_a P)(E_b - p_b P)(E_c - p_c P)(E_d - p_d P)\right).$$
Bound each group of terms:
- *Main term:* Since $(n - 1)^4 = n^4 - 4 n^3 + 2 n^2 + (2 n - 1)^2 > n^4 - 4 n^3$ for all $n \ge 1$ and $24 e_4(\mathbf{p}) \le (\sum_{c=0}^{m-1} p_c)^4 = 1$,
  $$3 \sum_{a < b < c < d} d_a d_b d_c d_d = 3 e_4(\mathbf{p}) (n - 1)^4 > 3 e_4(\mathbf{p}) n^4 - 12 e_4(\mathbf{p}) n^3 \ge 3 e_4(\mathbf{p}) n^4 - \frac{1}{2} n^3.$$
- *Four-$E$ term:* By Theorem 1, $S_4^{(m)}(E) \ge -c_m \sum_{c=0}^{m-1} \operatorname{Tr}(E_c^4) > -c_m \sum_{c=0}^{m-1} p_c^3(1 - p_c) n^4$, where $c_m := \frac{3(m - 2)(m - 3)}{8(m^2 - 3m + 3)}$.
- *Three-$E$ terms:* Each trace has $4$ terms of the form $-p_a \operatorname{Tr}(E_b E_c E_d)$. By Frobenius Cauchy–Schwarz and submultiplicativity,
  $$p_a |\operatorname{Tr}(E_b E_c E_d)| \le p_a \|E_b\|_{\mathrm{op}} \|E_c\|_F \|E_d\|_F \le p_a p_b \sqrt{p_c(1 - p_c) p_d(1 - p_d)}\, n^3 < \frac{1}{16} n^3,$$
  since $p_a p_b \le \frac{1}{4}(p_a + p_b)^2 < \frac{1}{4}$ and $p_c(1 - p_c), p_d(1 - p_d) \le \frac{1}{4}$. Across $4$ terms and $3\binom{m}{4}$ traces, the total magnitude is at most $\frac{3}{4}\binom{m}{4} n^3$.
- *Two-$E$ terms:* Each trace has $6$ terms of the form $+p_a p_b \operatorname{Tr}(E_c E_d)$, each of magnitude at most $p_a p_b \|E_c\|_F \|E_d\|_F \le p_a p_b \sqrt{p_c(1 - p_c) p_d(1 - p_d)}\, n^2 < \frac{1}{16} n^2$, totaling at most $\frac{9}{8}\binom{m}{4} n^2$.
- *One-$E$ and zero-$E$ terms:* All $1$-$E$ terms vanish ($\operatorname{Tr}(E_i) = 0$), and every $0$-$E$ term is $+p_a p_b p_c p_d (n - 1) > 0$.

Summing all bounds proves (9). $\square$

*(For $m = 4$, the condition $28 p_0 p_1 p_2 p_3 > \sum_{c=0}^3 p_c^3 (1 - p_c)$ holds on a substantial open region around $(\frac{1}{4}, \frac{1}{4}, \frac{1}{4}, \frac{1}{4})$ in the simplex, including for instance $(\frac{1}{3}, \frac{1}{3}, \frac{1}{6}, \frac{1}{6})$ where $\frac{7}{81} > \frac{37}{648}$ and $(\frac{47}{100}, \frac{53}{300}, \frac{53}{300}, \frac{53}{300})$.)*

---

## 6. Exact Computational Verification Summary

The general proofs of Theorems 1–4 and Lemma 2.1, Lemma 3.1, Lemma 3.2, and Corollary 3.1 are established analytically above. The standalone script `src/verify_balanced_rainbow_c4.py` (Python standard library only, zero floating-point arithmetic, zero true-division `/` operators, zero `assert` statements) independently certifies the following finite computational checks:

1. **Universal Non-Commutative SOS Identity & Sharpness (Theorem 1):** Exact integer verification of identity (3) on deterministic non-commuting symmetric integer matrix ensembles ($n = 4$) for every $m \in \{4, 5, 6, 7, 8\}$ (confirming strictly positive commutator sums $\sum \|[E_i, E_j]\|_F^2 > 0$ and exact difference $0$), plus exact sharpness equality on the vector $(m - 1, -1, \dots, -1)$ for all $4 \le m \le 30$.
2. **Exact Balanced Colorings & $\mathrm{AG}(2, 3)$ Extremal Witness (Lemmas 3.1–3.2, Theorem 2):** Direct construction of six balanced colorings—$\mathrm{AG}(2, 3)$ on $K_9$ ($m = 4, d = 2$), cyclotomic $K_{17}$ ($m = 4, d = 4$), $1$-factorization of $K_6$ ($m = 5, d = 1$), cyclotomic $K_{11}$ ($m = 5, d = 2$), cyclotomic $K_{13}$ ($m = 6, d = 2$), and $1$-factorization of $K_8$ ($m = 7, d = 1$)—confirming regularity, $N_{\mathrm{rb}}(C_4) = Z^{(m)}$, the exact integer expansion of $m^4 Z^{(m)}$ via $F_c = m A_c - (J - I)$, and for $\mathrm{AG}(2, 3)$ on $K_9$ specifically: $N_{\mathrm{rb}}(C_4) = 0$, all $[F_i, F_j] = 0$, and exact zero SOS slack.
3. **Exact Polynomial Positivity Certificate (Theorem 2):** Exact integer verification of the shifted expansion $R(7 + u, 1) = u^6 + 37 u^5 + 552 u^4 + 4210 u^3 + 17013 u^2 + 33295 u + 22328$ (all $7$ coefficients positive, matching $R(m, 1)$ for $7 \le m \le 60$), exact positive base values $R(4, 4) = 10{,}268$, $R(5, 2) = 11{,}902$, $R(6, 2) = 83{,}928$, and strict positivity of $c_3(m), b_2(m), b_1(m), b_0(m)$ for all $4 \le m \le 60$.
4. **Exhaustive $m \le 4$ Graph Classification (Corollary 3.1):** Exhaustive canonical enumeration of all $19$ non-isomorphic simple graphs without isolated vertices with $1 \le m \le 4$ edges ($1, 2, 5, 11$ for $m = 1, 2, 3, 4$), confirming every $2$-core lies in $\{\emptyset, K_3, C_4\}$ ($15$ forests, $3$ with $2$-core $K_3$, $1$ with $2$-core $C_4$).
5. **Non-Uniform Regular $4$-Colorings (Theorem 4):** Exact integer verification of $28 p_0 p_1 p_2 p_3 > \sum_{c=0}^3 p_c^3 (1 - p_c)$ at four benchmark rational density tuples, plus explicit construction of a non-uniform regular $4$-coloring of $K_{13}$ with degrees $(4, 4, 2, 2)$ ($p = (\frac{1}{3}, \frac{1}{3}, \frac{1}{6}, \frac{1}{6})$) verifying $E_c = P(A_c + p_c I)P$, exact $\operatorname{Tr}(E_c^2)$, and $N_{\mathrm{rb}}(C_4) = Z^{(4)} = 234$.

---

## References

- **[AC24]** M. Axenovich and F. C. Clemen, *Rainbow subgraphs in edge-colored complete graphs: Answering two questions by Erdős and Tuza*, Journal of Graph Theory **106** (2024), no. 1, 57–66. DOI: `10.1002/jgt.23063`. arXiv: `2209.13867`.
- **[AJMP03]** N. Alon, T. Jiang, Z. Miller, and D. Pritikin, *Properly colored subgraphs and rainbow subgraphs in edge-colorings with local constraints*, Random Structures & Algorithms **23** (2003), no. 4, 409–433. DOI: `10.1002/rsa.10102`.
- **[Blo25]** T. F. Bloom, *Erdős Problems*, Problem #811, `https://www.erdosproblems.com/811`.
- **[CW23]** F. C. Clemen and A. Z. Wagner, *Balanced edge-colorings avoiding rainbow cliques of size four*, The Electronic Journal of Combinatorics **30** (2023), no. 3, #P3.17. DOI: `10.37236/11965`. arXiv: `2303.15476`.
- **[Dal87]** J. Dalén, *Algebraic bounds on standardized sample moments*, Statistics & Probability Letters **5** (1987), no. 5, 329–331. DOI: `10.1016/0167-7152(87)90005-8`.
- **[EPAD26]** *Erdős Problem a Day* (maintained by P. White), *Erdős Problem #811: Rainbow copies in colourings — working report*, online working report, July 27, 2026, `https://erdosproblemaday.com/report/811`.
- **[Erd96]** P. Erdős, *Some of my favourite problems on cycles and colourings*, Tatra Mountains Mathematical Publications **9** (1996), no. 3, 7–9.
- **[ET93]** P. Erdős and Zs. Tuza, *Rainbow subgraphs in edge-colorings of complete graphs*, in *Quo Vadis, Graph Theory?* (J. Gimbel, J. W. Kennedy, and L. V. Quintas, eds.), Annals of Discrete Mathematics **55**, North-Holland, Amsterdam, 1993, pp. 81–88. DOI: `10.1016/S0167-5060(08)70377-7`.
- **[RT92]** V. Rödl and Zs. Tuza, *Rainbow subgraphs in properly edge-colored graphs*, Random Structures & Algorithms **3** (1992), no. 2, 175–182. DOI: `10.1002/rsa.3240030207`.
- **[SB15]** R. Sharma and R. Bhandari, *Skewness, kurtosis and Newton's inequality*, Rocky Mountain Journal of Mathematics **45** (2015), no. 5, 1639–1643. DOI: `10.1216/RMJ-2015-45-5-1639`.
