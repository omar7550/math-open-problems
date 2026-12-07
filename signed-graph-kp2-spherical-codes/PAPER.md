# Complete Determination of $k_p(2)$ and Extremal Signed Graphs for Spherical Two-Distance Sets

**Author:** Omar  
**Date:** December 2026

---

## Abstract

Let $-1 \le \beta < 0 \le \alpha < 1$, and set $\lambda = (1 - \alpha)/(\alpha - \beta)$ and $p = \lfloor -\alpha/\beta \rfloor + 1$. Jiang, Tidor, Yao, Zhang, and Zhao (*Combinatorica* 43, 2023) conjectured that the maximum cardinality $N_{\alpha,\beta}(d)$ of a spherical $\{\alpha, \beta\}$-code in $\mathbb{R}^d$ satisfies $\lim_{d \to \infty} N_{\alpha,\beta}(d)/d = k_p(\lambda)/(k_p(\lambda) - 1)$ whenever $k_p(\lambda) < \infty$, where $k_p(\lambda)$ is the infimum of $|G^\pm|/\operatorname{mult}(\lambda, G^\pm)$ over signed graphs $G^\pm$ with valid $p$-coloring ($\chi(G^\pm) \le p$) and largest eigenvalue $\lambda$. They also noted the upper bounds $k_3(2) \le 9/4$ and $k_4(2) \le 16/9$ from the all-negative Paley graph of order $9$ ($-L(K_{3,3})$) and the all-negative Shrikhande graph, and left the determination of $k_p(2)$ for $p \ge 3$ open. Jiang and Polyanskii (*Forum of Mathematics, Sigma* 13, 2025) established the asymptotic conjecture for all $\lambda < \lambda^* \approx 2.01980$, proved $k_p(2) \le p^2/(p-1)^2$ for all $p \ge 3$ via the all-positive line graph $L(K_{p,p})$, deduced $k_p(2) = p^2/(p-1)^2$ (and connected extremal uniqueness of $L(K_{p,p})$) for all $p \ge 30$ via the unrestricted $E_8$ ratio bound $k^* = 15/14$, and posed the remaining range $p \in \{3, 4, \dots, 29\}$ as Problem 5.4.

We completely resolve Problem 5.4 for all $p \in \{3, 4, \dots, 29\}$, proving the matching lower bounds
$$k_p(2) = \frac{p^2}{(p - 1)^2} \qquad \text{for every integer } p \ge 3.$$
Moreover, we obtain the complete classification of extremal connected signed graphs achieving $k_p(2)$ across the previously open range $3 \le p \le 29$ (and hence all $p \ge 3$, in the smallest-eigenvalue convention $\lambda_{\min}(G^\pm) = -2$, $\chi(-G^\pm) \le p$): for every $p \ge 3$ with $p \ne 4$, the all-positive line graph $L(K_{p,p})$ is the unique extremal connected signed graph; for $p = 4$, there are precisely two non-isomorphic extremal connected signed graphs, namely all-positive $L(K_{4,4})$ and the all-positive Shrikhande graph (represented in $E_7 \setminus D_\infty$). As an immediate corollary, the exact asymptotic growth is now determined along the entire $\lambda = 2$ line ($0 \le \alpha < 1/3$, $\beta = (3\alpha - 1)/2$): $N_{\alpha,\beta}(d) = \frac{3}{2} d + O_{\alpha,\beta}(1)$ for $p \in \{1, 2\}$ ($0 \le \alpha < 1/4$, previously established by Jiang et al. via $k(2) = 3$) and $N_{\alpha,\beta}(d) = \frac{p^2}{2p-1} d + O_{\alpha,\beta}(1)$ for all $p \ge 3$ ($1/4 \le \alpha < 1/3$, previously known for $p \ge 30$ and now established for all $3 \le p \le 29$).

Our proof combines four self-contained ingredients: (i) an elementary linear-independence lemma showing that every color class of a connected $E_8$-represented candidate with ratio $|V|/\operatorname{mult}(-2, G^\pm) < 3$ is linearly independent and forms a forest of finite ADE Dynkin trees (which also yields a sharp Bessel bound showing every vertex has at most $4$ positive neighbors in any single other color class, and a 10-line tight-frame proof that every switching of the 120-vertex maximal $E_8$ signed graph $M_8^\pm$ has $\chi(-M_8^\pm) = \infty$, explaining why the $k^* = 15/14$ barrier of Jiang–Polyanskii is vacuous); (ii) an irreducible root-subsystem reduction isolating $E_6, E_7, E_8$; (iii) a reflection-certified $W(E_r)$-orbit compatible-cone bound eliminating $E_6$ for $p \ge 6$, $E_7$ for $p \ge 9$, and $E_8$ for $p \ge 13$; and (iv) exact integer branch-and-bound and isomorphism classification on the finite residual window $p \le 12$, verified deterministically in pure integer arithmetic.

---

## 1. Introduction

A *spherical $\{\alpha, \beta\}$-code* in $\mathbb{R}^d$ is a set of unit vectors whose pairwise inner products lie in $\{\alpha, \beta\}$, and $N_{\alpha,\beta}(d)$ denotes its maximum cardinality. Following the resolution of the fixed-angle equiangular lines problem ($\alpha + \beta = 0$) by Jiang, Tidor, Yao, Zhang, and Zhao `[JTYZZ21]` (building on `[JP20]`), the general acute-and-obtuse case $-1 \le \beta < 0 \le \alpha < 1$ was studied in `[JTYZZ23]`.

For a signed graph $G^\pm$ with signed adjacency matrix $A_{G^\pm} \in \{0, \pm 1\}^{V \times V}$, a *valid $p$-coloring* of $G^\pm$ (`[JTYZZ23, Definition 1.9]`, `[JP25, Definition 4.1]`) is a map $c : V(G^\pm) \to \{1, \dots, p\}$ such that endpoints of every negative edge receive distinct colors and endpoints of every positive edge receive the same color. The *chromatic number* $\chi(G^\pm)$ is the minimum $p$ admitting a valid $p$-coloring (or $\infty$ if none exists). For $\lambda > 0$ and $p \in \mathbb{N}_+$, Jiang et al. `[JTYZZ23, Definition 1.10]` defined
$$k_p(\lambda) := \inf\!\left\{\frac{|G^\pm|}{\operatorname{mult}(\lambda, G^\pm)} : \chi(G^\pm) \le p \text{ and } \lambda_1(G^\pm) = \lambda \right\},$$
where $\lambda_1(G^\pm)$ is the largest eigenvalue of $A_{G^\pm}$, and proposed `[JTYZZ23, Conjecture 1.11]` (restated as `[JP25, Conjecture 1.8]`) that with $\lambda = (1 - \alpha)/(\alpha - \beta)$ and $p = \lfloor -\alpha/\beta \rfloor + 1$,
$$\lim_{d \to \infty} \frac{N_{\alpha,\beta}(d)}{d} = \begin{cases} \dfrac{k_p(\lambda)}{k_p(\lambda) - 1} & \text{if } k_p(\lambda) < \infty, \\ 1 & \text{otherwise}. \end{cases}$$
In `[JTYZZ23]`, this conjecture was proved for $p \le 2$ (where $k_1(\lambda) = k_2(\lambda) = k(\lambda)$ is the unsigned spectral radius order; `[JTYZZ23, Theorem 1.12(a)]`) and for $\lambda \in \{1, \sqrt{2}, \sqrt{3}\}$. In the remark following `[JTYZZ23, Corollary 4.2]`, the authors also noted the upper bounds $k_3(2) \le 9/4$ (from the all-negative Paley graph of order $9$, which is $-L(K_{3,3})$) and $k_4(2) \le 16/9$ (from the all-negative Shrikhande graph), alongside the general lower bounds $k_3(2) \ge 9/5$ and $k_4(2) \ge 3/2$, and left the determination of $k_p(2)$ for $p \ge 3$ as an open problem.

Using a finite forbidden induced subgraph characterization for signed graphs with smallest eigenvalue bounded from below, Jiang and Polyanskii `[JP25, Corollary 4.6]` proved Conjecture 1.11 for every $\lambda < \lambda^* := \rho^{1/2} + \rho^{-1/2} \approx 2.01980$ (where $\rho$ is the unique real root of $x^3 = x + 1$), upgrading the error term to $O_{\alpha,\beta}(1)$ whenever $k_p(\lambda) < \infty$, and proved that $k_p(\lambda)$ is achievable for all $\lambda < \lambda^*$ (`[JP25, Theorem 4.2]`). Notice that $\lambda = 2$ lies strictly below $\lambda^*$.

Reversing all edge signs ($G^\pm \mapsto -G^\pm$) and passing to connected components (`[JP25, Section 4]`), we work throughout in the smallest-eigenvalue convention:
$$k_p(2) = \min\!\left\{\frac{|G^\pm|}{\operatorname{mult}(-2, G^\pm)} : G^\pm \text{ connected},\; \chi(-G^\pm) \le p,\; \lambda_{\min}(G^\pm) = -2 \right\}. \tag{1}$$
By the root-system classification theorem of Witt `[Wit41]`, Cameron–Goethals–Seidel–Shult `[CGSS76]`, and Chawathe–Vijayakumar `[CV90]` (stated as `[JP25, Theorem 4.7]`), every connected signed graph $G^\pm$ with $\lambda_{\min}(G^\pm) \ge -2$ is *represented* by a subset $V$ of either $D_n$ (for some $n$) or $E_8$, meaning that $A_{G^\pm} + 2I = G(V)$ is the Gram matrix of $V$ (vectors of squared norm $2$ with pairwise inner products in $\{0, \pm 1\}$; in particular $V$ contains no antipodal pair $\{u, -u\}$). For the $D_\infty^\pm$ family, Jiang and Polyanskii proved the sharp bound `[JP25, Lemma 4.12]`:

> **Lemma (`[JP25, Lemma 4.12]`).** *For every $p \ge 3$ and every connected signed graph $G^\pm \in D_\infty^\pm$ with $\chi(-G^\pm) \le p$ and $\lambda_{\min}(G^\pm) = -2$,*
> $$\frac{|G^\pm|}{\operatorname{mult}(-2, G^\pm)} \ge \frac{p^2}{(p - 1)^2},$$
> *with equality if and only if $G^\pm$ is the all-positive line graph $L(K_{p,p})$ of the complete bipartite graph $K_{p,p}$.*

Hence, for every $p \ge 3$,
$$k_p(2) = \min\!\left(\frac{p^2}{(p - 1)^2},\; k_p^*\right), \qquad k_p^* := \min\!\left\{\frac{|G^\pm|}{\operatorname{mult}(-2, G^\pm)} : G^\pm \text{ connected, represented in } E_8,\; \chi(-G^\pm) \le p,\; \lambda_{\min}(G^\pm) = -2 \right\}. \tag{2}$$
In `[JP25, Section 5]`, Jiang and Polyanskii bounded $k_p^*$ from below by dropping the coloring constraint altogether: using Stanić's result `[Sta20]` that up to switching equivalence the unique maximal signed graph $M_8^\pm$ represented in $E_8$ has $120$ vertices and spectrum $28^8, (-2)^{112}$, they obtained the unrestricted lower bound $k_p^* \ge k^* = 120/112 = 15/14$. For every $p \ge 1/(1 - 1/\sqrt{15/14}) \approx 29.49$ (i.e., $p \ge 30$), one has $p^2/(p - 1)^2 < 15/14 \le k_p^*$, so `[JP25, Lemma 4.12 and Section 5]` already yield both $k_p(2) = p^2/(p - 1)^2$ and the uniqueness of all-positive $L(K_{p,p})$ among connected extremizers for all $p \ge 30$. They posed the remaining 27 values as an explicit open problem (alongside Problems 5.1 and 5.3, subsequently resolved in `[AJ26]` and `[JW25]` respectively):

> **Problem 5.4 (`[JP25, Section 5]`).** *For every $p \in \{3, 4, \dots, 29\}$, determine the value of $k_p(2)$.*

### Main Results

We resolve Problem 5.4 completely by proving the matching lower bounds and classifying all connected extremizers across $3 \le p \le 29$ (which, together with the known $p \ge 30$ range of `[JP25]`, settles all $p \ge 3$).

**Theorem 1 (Complete Determination of $k_p(2)$ and Extremal Classification).**
*For every integer $p \ge 3$,*
$$k_p(2) = \frac{p^2}{(p - 1)^2}.$$
*Moreover, among all connected signed graphs $G^\pm$ with $\chi(-G^\pm) \le p$ and $\lambda_{\min}(G^\pm) = -2$, equality $|G^\pm|/\operatorname{mult}(-2, G^\pm) = p^2/(p - 1)^2$ holds:*
1. *for every $p \ge 3$ with $p \ne 4$, if and only if $G^\pm$ is isomorphic to the all-positive line graph $L(K_{p,p})$;*
2. *for $p = 4$, if and only if $G^\pm$ is isomorphic to either the all-positive line graph $L(K_{4,4})$ or the all-positive Shrikhande graph (the unique strongly regular graph $\operatorname{srg}(16, 6, 2, 2)$ not isomorphic to $L(K_{4,4})$, represented in $E_7 \setminus D_\infty$).*

*(In the original largest-eigenvalue convention of `[JTYZZ23, Definition 1.10]`, the extremal connected signed graphs with $\chi(H^\pm) \le p$ and $\lambda_1(H^\pm) = 2$ are $-L(K_{p,p})$ for all $p \ne 4$, and $\{-L(K_{4,4}),\; -\mathrm{Shrikhande}\}$ for $p = 4$.)*

Note the exact parallel with Shrikhande's classical uniqueness theorem `[Shr59]` for the $L_2(p)$ association scheme: $L(K_{p,p}) = K_p \square K_p$ is uniquely characterized for every $p \ne 4$, with the Shrikhande graph arising as the sole exceptional twin at $p = 4$.

Combining Theorem 1 with `[JP25, Corollary 4.6]` and `[JTYZZ23, Theorem 1.12(a)]` settles the asymptotics of spherical two-distance sets along the entire $\lambda = 2$ line.

**Corollary 1 (Complete Asymptotics of $N_{\alpha,\beta}(d)$ at $\lambda = 2$).**
*Fix $-1 \le \beta < 0 \le \alpha < 1$ with $\lambda = (1 - \alpha)/(\alpha - \beta) = 2$ (equivalently $0 \le \alpha < 1/3$ and $\beta = (3\alpha - 1)/2$), and set $p = \lfloor -\alpha/\beta \rfloor + 1 = \lfloor 2\alpha/(1 - 3\alpha) \rfloor + 1$. Then:*
$$N_{\alpha,\beta}(d) = \begin{cases} \dfrac{3}{2} d + O_{\alpha,\beta}(1) & \text{if } p \in \{1, 2\} \;\; (0 \le \alpha < 1/4), \\[8pt] \dfrac{p^2}{2p - 1} d + O_{\alpha,\beta}(1) & \text{if } p \ge 3 \;\; (1/4 \le \alpha < 1/3). \end{cases}$$
*In particular, for every $p \ge 3$ and $\alpha \in [\frac{p-1}{3p-1}, \frac{p}{3p+2})$ with $\beta = \frac{3\alpha-1}{2}$, the lower bound $N_{\alpha,\beta}(d) \ge \frac{p^2}{2p-1} d - O_{\alpha,\beta}(1)$ is realized via `[JTYZZ23, Proposition 2.2]` using disjoint copies of $-L(K_{p,p})$ (the sign-reversed all-positive line graph $L(K_{p,p})$), and for $p = 4$ ($\alpha \in [3/11, 2/7)$) it is equally realized using disjoint copies of the sign-reversed Shrikhande graph $-\mathrm{Shrikhande}$ (or any mixture of $-L(K_{4,4})$ and $-\mathrm{Shrikhande}$ copies).*

*Proof of Corollary 1 from Theorem 1.* Since $\lambda = 2 < \lambda^* \approx 2.01980$, `[JP25, Corollary 4.6]` gives $N_{\alpha,\beta}(d) = \frac{k_p(2)}{k_p(2) - 1} d + O_{\alpha,\beta}(1)$ for every $p \ge 1$. When $p \in \{1, 2\}$ (i.e., $\alpha + 2\beta < 0$, equivalently $0 \le \alpha < 1/4$), `[JTYZZ23, Definition 1.10]` gives $k_1(2) = k_2(2) = k(2)$, where by the Perron–Frobenius theorem the largest eigenvalue of every connected unsigned graph is simple ($\operatorname{mult}(\lambda_1(G), G) = 1$). Every unsigned graph on at most $2$ vertices has spectral radius at most $1$, while $\lambda_1(K_3) = 2$, so $k(2) = 3$ and $k(2)/(k(2) - 1) = 3/2$. When $p \ge 3$ (equivalently $1/4 \le \alpha < 1/3$), Theorem 1 gives $k_p(2) = p^2/(p - 1)^2$, whence
$$\frac{k_p(2)}{k_p(2) - 1} = \frac{p^2 / (p - 1)^2}{p^2/(p - 1)^2 - 1} = \frac{p^2}{2p - 1}.$$
The interval $p = m \iff m - 1 \le \frac{2\alpha}{1-3\alpha} < m$ rearranges to $\frac{m-1}{3m-1} \le \alpha < \frac{m}{3m+2}$. $\square$

---

## 2. Structural Theory of Colorable Subsets of $E_8$

Throughout, let $V \subset E_8 \subset \mathbb{R}^8$ represent a connected signed graph $G^\pm = G^\pm(V)$, so $\|u\|^2 = 2$ for all $u \in V$, $\langle u, v \rangle \in \{0, \pm 1\}$ for all distinct $u, v \in V$, and $A_{G^\pm}(u, v) = \langle u, v \rangle$ for $u \ne v$. Thus $G(V) = 2I + A_{G^\pm}$ is the Gram matrix of $V$, and
$$\operatorname{mult}(-2, G^\pm) = \operatorname{nullity}(2I + A_{G^\pm}) = |V| - \operatorname{rank}(V). \tag{3}$$

By `[JP25, Definition 4.1]`, a partition $V = V_1 \sqcup \dots \sqcup V_p$ is a *valid $p$-coloring of $-G^\pm$* if and only if:
- **(Intra-class condition)** $\langle u, v \rangle \in \{0, -1\}$ for all distinct $u, v \in V_i$ ($1 \le i \le p$);
- **(Cross-class condition)** $\langle u, v \rangle \in \{0, +1\}$ for all $u \in V_i$, $v \in V_j$ with $i \ne j$.

Let $G^-(U)$ denote the unsigned graph on $U \subseteq V$ whose edges are the pairs $\{u, v\}$ with $\langle u, v \rangle = -1$.

### 2.1 Linear Independence of Color Classes and the Bessel Degree Bound

**Lemma 2.1 (Linear Independence and ADE Tree Structure of Color Classes).**
*Let $G^\pm$ be a connected signed graph represented by $V \subset E_8$ with a valid $p$-coloring $V = V_1 \sqcup \dots \sqcup V_p$ of $-G^\pm$. If $|V|/\operatorname{mult}(-2, G^\pm) < 3$, then every color class $V_i$ is linearly independent. Consequently:*
1. *$|V_i| \le \operatorname{rank}(V) \le 8$ for every $i \in \{1, \dots, p\}$;*
2. *for every $i$, the negative-edge graph $G^-(V_i)$ is a forest, and for every connected component $C$ of $G^-(V_i)$, the vector $r_C := \sum_{u \in C} u$ satisfies $\|r_C\|^2 = 2$ and hence lies in $E_8$.*

*Proof.* Suppose for contradiction that some color class $V_i$ is linearly dependent, and let $C \subseteq V_i$ be a minimal linearly dependent subset: $\sum_{u \in C} a_u u = 0$ with $a_u \ne 0$ for all $u \in C$. Partition $C = C^+ \sqcup C^-$ according to the sign of $a_u$, and set $x := \sum_{u \in C^+} a_u u = \sum_{v \in C^-} (-a_v) v$. Because $C^+, C^- \subseteq V_i$ are disjoint, the intra-class condition gives $\langle u, v \rangle \le 0$ for all $u \in C^+, v \in C^-$, whence
$$0 \le \|x\|^2 = \sum_{u \in C^+} \sum_{v \in C^-} a_u (-a_v) \langle u, v \rangle \le 0.$$
Thus $x = 0$. By minimality of $C$, one of $C^+, C^-$ is empty; replacing $a_u$ by $-a_u$ if necessary, we have $a_u > 0$ for all $u \in C$.

Now let $w \in V \setminus C$ be arbitrary.
- If $w \in V \setminus V_i$, then $\langle w, u \rangle \in \{0, +1\} \ge 0$ for all $u \in C$ by the cross-class condition.
- If $w \in V_i \setminus C$, then $\langle w, u \rangle \in \{0, -1\} \le 0$ for all $u \in C$ by the intra-class condition.

In either case, all terms $a_u \langle w, u \rangle$ have the same sign and satisfy $\sum_{u \in C} a_u \langle w, u \rangle = \langle w, 0 \rangle = 0$, so $\langle w, u \rangle = 0$ for every $u \in C$. Hence $C$ has no edges in $G^\pm$ to $V \setminus C$. Because $G^\pm$ is connected, $V = C$. By minimality of $C$, $\operatorname{rank}(C) = |C| - 1$, so $\operatorname{mult}(-2, G^\pm) = 1$. Since $V$ contains no antipodal pair, $|C| \ge 3$, yielding $|V|/\operatorname{mult}(-2, G^\pm) = |C| \ge 3$, a contradiction.

Thus every $V_i$ is linearly independent, proving (1). In particular, the Gram matrix $G(V_i) = 2I - A(G^-(V_i))$ is positive definite, so every connected component of $G^-(V_i)$ has largest eigenvalue strictly less than $2$ and is therefore a finite ADE Dynkin tree. One can also see acyclicity directly without invoking the ADE classification: if $G^-(V_i)$ contained a cycle $u_1, \dots, u_m$ ($m \ge 3$), then since the $m$ cycle edges have inner product $-1$ and all other distinct pairs in $\{u_1, \dots, u_m\} \subseteq V_i$ have inner product $\le 0$,
$$0 \le \left\|\sum_{a=1}^m u_a\right\|^2 = 2m + 2 \sum_{1 \le a < b \le m} \langle u_a, u_b \rangle \le 2m - 2m = 0,$$
so $\sum_{a=1}^m u_a = 0$, contradicting linear independence of $V_i$. Thus $G^-(V_i)$ is a forest. Any connected component $C$ of $G^-(V_i)$ is a tree with $|C| - 1$ edges of inner product $-1$ and all non-edges orthogonal, so $\|r_C\|^2 = 2|C| - 2(|C| - 1) = 2$. Because $r_C$ lies in the root lattice $E_8$ and has squared norm $2$, $r_C \in E_8$. $\square$

As a direct structural byproduct of Lemma 2.1, every vertex has at most $4$ positive neighbors in any single other color class:

**Proposition 2.2 (Bessel Cross-Class Degree Bound).**
*Under the hypotheses of Lemma 2.1, let $v \in V_i$ and $j \ne i$, and set $T := \{u \in V_j : \langle v, u \rangle = 1\}$. Let $C_1, \dots, C_c$ be the connected components of $G^-(T)$. Then*
$$\sum_{a=1}^c |C_a|^2 \le 4.$$
*In particular, $|T| \le 4$, with equality if and only if $T = \{u_1, u_2, u_3, u_4\}$ consists of four pairwise orthogonal roots satisfying $u_1 + u_2 + u_3 + u_4 = 2v$.*

*Proof.* By Lemma 2.1(2), the vectors $r_a := \sum_{u \in C_a} u$ ($1 \le a \le c$) are pairwise orthogonal roots of squared norm $2$, and $\langle v, r_a \rangle = \sum_{u \in C_a} \langle v, u \rangle = |C_a|$. Bessel's inequality yields
$$\sum_{a=1}^c \frac{|C_a|^2}{2} = \sum_{a=1}^c \frac{\langle v, r_a \rangle^2}{\|r_a\|^2} \le \|v\|^2 = 2,$$
so $\sum_{a=1}^c |C_a|^2 \le 4$. Since $|C_a| \ge 1$ are integers, $|T| = \sum_{a=1}^c |C_a| \le \sum_{a=1}^c |C_a|^2 \le 4$, with $|T| = 4$ forcing $c = 4$ and $|C_1| = \dots = |C_4| = 1$ (so $T$ consists of four pairwise orthogonal roots $u_1, \dots, u_4$) together with equality in Bessel's inequality, which means $v = \sum_{a=1}^4 \frac{\langle v, u_a \rangle}{\|u_a\|^2} u_a = \frac{1}{2}(u_1 + u_2 + u_3 + u_4)$. $\square$

### 2.2 Irreducible Root-Subsystem Reduction

**Lemma 2.3 (Irreducible Root-Subsystem Dichotomy).**
*Let $G^\pm$ be a connected signed graph represented by $V \subset E_8$, and let $r := \operatorname{rank}(V)$. Then either $G^\pm \in D_\infty^\pm$, or $r \in \{6, 7, 8\}$ and $V$ is isometric to a rank-$r$ subset of the irreducible root system $E_r$.*

*Proof.* Set $W := \operatorname{span}_{\mathbb{R}}(V)$ (so $\dim W = r$) and $\Phi := E_8 \cap W$. We check that $\Phi$ is a simply-laced root system of rank $r$:
1. $\Phi$ is finite, $0 \notin \Phi$, and $\operatorname{span}_{\mathbb{R}}(\Phi) = W$ since $V \subseteq \Phi \subseteq W$.
2. Every $\alpha \in \Phi$ has $\|\alpha\|^2 = 2$, so the only scalar multiples of $\alpha$ in $\Phi$ are $\pm \alpha$ (both lie in $E_8 \cap W$).
3. For all $\alpha, \beta \in \Phi$, the reflection $s_\alpha(\beta) = \beta - \langle \beta, \alpha \rangle \alpha$ belongs to $E_8$ (since $E_8$ is a root system) and to $W$ (since $\alpha, \beta \in W$), hence to $\Phi$; and $2\langle \beta, \alpha \rangle / \langle \alpha, \alpha \rangle = \langle \beta, \alpha \rangle \in \mathbb{Z}$.

Decompose $\Phi = \Phi_1 \perp \dots \perp \Phi_m$ into irreducible components (connected components of the non-orthogonality graph on $\Phi$). Because non-adjacent components are mutually orthogonal and $G^\pm$ is connected, $V$ must be contained in a single irreducible component $\Phi_a$. Since $\operatorname{span}_{\mathbb{R}}(V) = W$, we have $\operatorname{rank}(\Phi_a) = r$. By the classification of irreducible simply-laced root systems `[Wit41]`, $\Phi_a$ is isometric to one of $A_r$, $D_r$ (for $r \ge 4$), or $E_r$ (for $r \in \{6, 7, 8\}$). Both $A_r$ (via $\{e_i - e_j : 1 \le i \ne j \le r + 1\} \subset D_{r+1}$) and $D_r$ embed isometrically into $D_\infty$, in which case $G^\pm \in D_\infty^\pm$. Otherwise $r \in \{6, 7, 8\}$ and $\Phi_a \cong E_r$. $\square$

### 2.3 Uncolorability of $M_8^\pm$

Before proving our main theorems, we explain conceptually why the unrestricted bound $k^* = 15/14$ from $M_8^\pm$ used in `[JP25, Section 5]` leaves a wide gap ($3 \le p \le 29$): $M_8^\pm$ itself admits no finite valid coloring under *any* switching!

**Proposition 2.4 (Uncolorability of Every Switching of $M_8^\pm$).**
*Let $V \subset E_8$ be any $120$-element subset containing one root from each antipodal pair of $E_8$ (so $G^\pm(V)$ is a switching of the maximal signed graph $M_8^\pm$ of `[Sta20]`). Then $\chi(-G^\pm(V)) = \infty$.*

*Proof.* Suppose for contradiction that $-G^\pm(V)$ admits a valid $p$-coloring $V = V_1 \sqcup \dots \sqcup V_p$ for some $p < \infty$. Every root in $E_8$ has $112$ roots with inner product $\pm 1$ (forming $56$ antipodal pairs), so $G^\pm(V)$ is $56$-regular; moreover, since the non-orthogonality graph on $E_8$ is connected (as $E_8$ is irreducible) and two roots are orthogonal if and only if their negations are orthogonal, the underlying graph of $G^\pm(V)$ is the antipodal quotient of the connected $E_8$ non-orthogonality graph and is therefore connected (with $|V|/\operatorname{mult}(-2, G^\pm(V)) = 120/112 = 15/14 < 3$). By Lemma 2.1, every color class $V_i$ is linearly independent; in particular, no three roots $u, v, w \in V$ can satisfy $u + v + w = 0$ (since that forces $\langle u, v \rangle = \langle v, w \rangle = \langle w, u \rangle = -1$, placing $\{u, v, w\}$ in a single color class $V_i$).

- **Case 1:** Some connected component of $G^-(V)$ has at least $3$ vertices. Choose a $2$-edge path $u - v - w$ in $G^-(V)$ (so $\langle u, v \rangle = \langle v, w \rangle = -1$). Because $u, v, w$ lie in a single color class $V_i$ and $u + v + w \ne 0$, we must have $\langle u, w \rangle = 0$. The vector $z := u + v \in E_8$ has $\|z\|^2 = 2$, so either $z \in V$ or $-z \in V$. If $-z \in V$, then $u + v + (-z) = 0$ gives three roots in $V$ summing to $0$, impossible. If $z \in V$, then $\langle z, w \rangle = \langle u, w \rangle + \langle v, w \rangle = -1$, forcing $z \in V_i$; yet $\langle z, u \rangle = 2 - 1 = +1$, contradicting the intra-class condition on $V_i$.
- **Case 2:** Every connected component of $G^-(V)$ has at most $2$ vertices, so every $u \in V$ has negative degree $d^-(u) \le 1$ and positive degree $d^+(u) = 56 - d^-(u) \ge 55$. Setting $S := \sum_{u \in V} u$, we obtain
  $$\|S\|^2 = \sum_{u \in V} \|u\|^2 + \sum_{u \in V} (d^+(u) - d^-(u)) \ge 120 \cdot 2 + 120 \cdot 54 = 6720.$$
  On the other hand, because $V$ selects one root from every antipodal pair of $E_8$, the frame operator $M := \sum_{u \in V} u u^T = \frac{1}{2} \sum_{r \in E_8} r r^T$ is $W(E_8)$-invariant. Since the action of $W(E_8)$ on $\mathbb{R}^8$ is irreducible and $\operatorname{tr}(M) = 120 \cdot 2 = 240$, Schur's lemma gives $M = 30 I_8$ (also directly verified entrywise in `src/verify_kp2_e8.py`). By Cauchy–Schwarz,
  $$\|S\|^4 = \left(\sum_{u \in V} \langle u, S \rangle\right)^2 \le 120 \sum_{u \in V} \langle u, S \rangle^2 = 120 \cdot S^T M S = 3600 \|S\|^2,$$
  so $\|S\|^2 \le 3600 < 6720$, a contradiction. $\square$

---

## 3. Compatible-Cone Bounds and Analytic Elimination of $p \ge 13$

Let $r \in \{6, 7, 8\}$ and let $V = V_1 \sqcup \dots \sqcup V_p \subseteq E_r$ be a valid $p$-coloring of $-G^\pm(V)$ for a connected rank-$r$ signed graph $G^\pm(V)$ with $p \ge 3$. By (3), the condition $|V|/\operatorname{mult}(-2, G^\pm(V)) \le p^2/(p - 1)^2$ is equivalent to
$$\frac{|V|}{|V| - r} \le \frac{p^2}{(p - 1)^2} \iff (2p - 1)|V| \ge r p^2 \iff |V| \ge \frac{r p^2}{2p - 1} = \frac{r}{2} p + \frac{r}{4} + \frac{r}{4(2p - 1)}. \tag{4}$$
Since $p^2/(p - 1)^2 \le 9/4 < 3$ for all $p \ge 3$, Lemma 2.1 guarantees that every color class $V_i$ is linearly independent (hence $|V_i| \le r$). Permuting the color classes so that $|V_1| \ge |V_2| \ge \dots \ge |V_p|$, and noting that $\frac{r p}{2p - 1} = \frac{r}{2} + \frac{r}{2(2p - 1)} > \frac{r}{2}$, inequality (4) gives by the pigeonhole principle:
$$|V_1| \ge \left\lceil \frac{|V|}{p} \right\rceil \ge \left\lceil \frac{r p}{2p - 1} \right\rceil \ge \left\lfloor \frac{r}{2} \right\rfloor + 1 = \begin{cases} 4 & \text{if } r \in \{6, 7\}, \\ 5 & \text{if } r = 8. \end{cases} \tag{5}$$

For any linearly independent obtuse subset $U \subseteq E_r$ (meaning $\langle u, v \rangle \in \{0, -1\}$ for all distinct $u, v \in U$), define its *compatible cone*
$$C(U) := \{w \in E_r \setminus U : \langle w, u \rangle \in \{0, +1\} \text{ for all } u \in U\} = C^+(U) \sqcup C_0(U),$$
where $C_0(U) := \{w \in E_r : \langle w, u \rangle = 0 \text{ for all } u \in U\}$ and $C^+(U) := C(U) \setminus C_0(U)$. Notice two elementary facts:
- Every root in $V \setminus V_1$ must belong to $C(V_1)$ by the cross-class condition.
- While $C^+(V_1)$ contains no antipodal pairs (if $\langle w, u \rangle = 1$, then $\langle -w, u \rangle = -1$), the orthogonal complement $C_0(V_1)$ is symmetric under $w \mapsto -w$, so at most $|C_0(V_1)|/2$ roots of $C_0(V_1)$ can lie in $V$.

Therefore every valid coloring with largest color class $V_1$ obeys the universal *compatible-cone upper bound*
$$|V| \le \operatorname{UB}(V_1) := |V_1| + |C^+(V_1)| + \frac{1}{2}|C_0(V_1)|. \tag{6}$$
Because $\operatorname{UB}(V_1)$ is invariant under the Weyl group $W(E_r)$, its maximum over all linearly independent obtuse $k$-subsets of $E_r$ can be computed exactly by enumerating the $W(E_r)$-orbits of such subsets.

### Self-Certifying Weyl-Orbit Enumeration

We construct explicit coordinate models $2E_8 \subset \mathbb{Z}^8$ (scaling all standard roots in $E_8 \subset \frac{1}{2}\mathbb{Z}^8$ by $2$, so that $\|2r\|^2 = 8$ and $\langle u, v \rangle = (u \cdot v)/4 \in \mathbb{Z}$):
- $2E_8$ consists of the $112$ permutations of $(\pm 2, \pm 2, 0^6)$ together with the $128$ vectors in $\{\pm 1\}^8$ having an even number of $-1$ entries ($|E_8| = 240$).
- $2E_7 := \{r \in 2E_8 : \langle r, r_1 \rangle = 0\}$ for $r_1 = (2, 2, 0, 0, 0, 0, 0, 0)$ ($|E_7| = 126$).
- $2E_6 := \{r \in 2E_8 : \langle r, r_1 \rangle = \langle r, r_2 \rangle = 0\}$ for $r_2 = (-2, 0, 2, 0, 0, 0, 0, 0)$ ($|E_6| = 72$).

Because the irreducible simply-laced root systems of rank $r \in \{6, 7, 8\}$ have pairwise distinct cardinalities ($|A_6| = 42, |D_6| = 60, |E_6| = 72$; $|A_7| = 56, |D_7| = 84, |E_7| = 126$; $|A_8| = 72, |D_8| = 112, |E_8| = 240$), verifying the root-system axioms, reflection closure, rank $r$, and connectedness of the non-orthogonality graph certifies that these concrete sets are indeed $E_6, E_7, E_8$.

To guarantee **zero missed orbits** without relying on external root-subsystem tables, `src/verify_kp2_e8.py` builds the exact orbit sets $\mathcal{O}_k(E_r)$ inductively for $k = 1, \dots, r$:
- **Base case ($k = 1$):** For every root $u \in E_r$, the verifier constructs and replays an explicit sequence of root reflections $s_{\alpha_1} \cdots s_{\alpha_t} \in W(E_r)$ mapping $u$ to the fixed root $r_0$, proving $\mathcal{O}_1(E_r) = \{\{r_0\}\}$.
- **Inductive step ($k \to k + 1$):** Every linearly independent obtuse $(k+1)$-subset $S \subset E_r$ contains a $k$-subset $S'$, which by the induction hypothesis maps via some $g \in W(E_r)$ onto a stored representative $R_j \in \mathcal{O}_k(E_r)$, so $g(S) = R_j \cup \{x\}$ for some $x \in E_r$ with $\langle x, u \rangle \in \{0, -1\}$ for all $u \in R_j$. The verifier inspects every such extension $R_j \cup \{x\}$; whenever an extension is discarded as redundant, the verifier constructs and explicitly replays a sequence of root reflections $h = s_{\beta_1} \cdots s_{\beta_m} \in W(E_r)$ satisfying $h(R_j \cup \{x\}) = R' \in \mathcal{O}_{k+1}(E_r)$.

This inductive reflection replay alone certifies *exhaustiveness* (every $W(E_r)$-orbit is represented in $\mathcal{O}_k(E_r)$), which is all that is needed for our upper bounds and Theorem 1. Furthermore, by Steinberg's theorem on stabilizers in finite reflection groups `[Ste64]`, the pointwise stabilizer in $W(E_r)$ of any subset $\{b_0, \dots, b_{i-1}\} \subset E_r$ is generated by the reflections $s_\alpha$ with $\alpha \in E_r \cap \{b_0, \dots, b_{i-1}\}^\perp$; because `find_weyl_equiv` searches over all Gram-preserving bijections and explores the full orbit under orthogonal root reflections at each coordinate step, no two stored representatives in $\mathcal{O}_k(E_r)$ are $W(E_r)$-equivalent, so the reported orbit counts $(20, 46, 76)$ are exact.

**Theorem 2 (Certified Orbit Table, Compatible-Cone Bounds, and Analytic Elimination of $p \ge 13$).**
*The exact numbers of $W(E_r)$-orbits of linearly independent obtuse $k$-subsets of $E_r$ ($1 \le k \le r$) and the exact maxima $\max_{|V_1|=k} \operatorname{UB}(V_1)$ are:*

| Root system | $|R|$ | $W(E_r)$-orbit counts by $k = 1, \dots, r$ (total) | Verified reflection maps | $\max_{|V_1|=k} \operatorname{UB}(V_1)$ for $k = 1, \dots, r$ | Threshold $k_{\min} = \lfloor r/2 \rfloor + 1$ | $\max_{k \ge k_{\min}} \operatorname{UB}(V_1)$ | Eliminated range |
| :--- | :---: | :--- | :---: | :--- | :---: | :---: | :--- |
| $E_6$ | $72$ | $[1, 2, 3, 6, 5, 3]$ ($20$) | $304$ | $[36, 30, 24, 17, 13, 11]$ | $4$ | $17$ | $p \ge 6$ |
| $E_7$ | $126$ | $[1, 2, 4, 8, 11, 13, 7]$ ($46$) | $900$ | $[63, 55, 45, 33, 24, 18, 14]$ | $4$ | $33$ | $p \ge 9$ |
| $E_8$ | $240$ | $[1, 2, 3, 7, 10, 18, 20, 15]$ ($76$) | $2238$ | $[120, 108, 90, 72, 53, 39, 29, 22]$ | $5$ | $53$ | $p \ge 13$ |

*Consequently, no connected rank-$r$ signed graph $G^\pm$ represented in $E_r$ with $\chi(-G^\pm) \le p$ can satisfy $|G^\pm|/\operatorname{mult}(-2, G^\pm) \le p^2/(p - 1)^2$ when:*
- *$r = 6$ and $p \ge 6$,*
- *$r = 7$ and $p \ge 9$, or*
- *$r = 8$ and $p \ge 13$.*

*In particular, $k_p(2) = p^2/(p - 1)^2$ (with strict uniqueness of $L(K_{p,p})$) holds for all $p \ge 13$ from the one-class compatible-cone bound alone.*

*Proof.* By (4), (5), and (6), any connected rank-$r$ subset $V \subseteq E_r$ with $\chi(-G^\pm(V)) \le p$ and $|V|/(|V| - r) \le p^2/(p - 1)^2$ must satisfy $r p^2 \le (2p - 1) \max_{k \ge k_{\min}} \operatorname{UB}(V_1) =: (2p - 1) B_r$. Let $f_r(p) := r p^2 - B_r (2p - 1)$, whose derivative is $f_r'(p) = 2(r p - B_r)$.
- For $E_6$ ($r = 6, B_6 = 17$): $f_6(6) = 216 - 187 = 29 > 0$ and $f_6'(p) = 2(6p - 17) > 0$ for $p \ge 6$.
- For $E_7$ ($r = 7, B_7 = 33$): $f_7(9) = 567 - 561 = 6 > 0$ and $f_7'(p) = 2(7p - 33) > 0$ for $p \ge 9$.
- For $E_8$ ($r = 8, B_8 = 53$): $f_8(13) = 1352 - 1325 = 27 > 0$ and $f_8'(p) = 2(8p - 53) > 0$ for $p \ge 13$.

Hence $r p^2 > (2p - 1) B_r$ in all three ranges, ruling out both strict beats and ties. Combining with `[JP25, Theorem 4.7 and Lemma 4.12]` and Lemma 2.3 completes the proof for all $p \ge 13$. $\square$

---

## 4. Exact Resolution of $p \le 12$ and the Exceptional $p = 4$ Classification

It remains to resolve the finite residual cases:
- $E_6$ for $p \in \{3, 4, 5\}$,
- $E_7$ for $p \in \{3, 4, 5, 6, 7, 8\}$, and
- $E_8$ for $p \in \{3, 4, \dots, 12\}$.

### 4.1 Arithmetic Divisibility Criterion for Ties

By (4), equality $|V|/(|V| - r) = p^2/(p - 1)^2$ holds if and only if $(2p - 1)|V| = r p^2$. Because $2p - (2p - 1) = 1$, we have $\gcd(2p - 1, p^2) = 1$, so equality requires the odd integer $2p - 1$ to divide $r$. For $p \ge 3$ we have $2p - 1 \ge 5$ odd. Among $r \in \{6, 7, 8\}$, the **unique** odd divisor $\ge 5$ is $2p - 1 = 7$ dividing $r = 7$, which forces:
$$(r, p, |V|) = (7, 4, 16). \tag{7}$$
Thus, for every $(r, p) \ne (7, 4)$ with $r \in \{6, 7, 8\}$ and $p \ge 3$, even equality is arithmetically impossible, and ruling out $|V|/(|V| - r) \le p^2/(p - 1)^2$ is equivalent to ruling out
$$|V| \ge T(r, p) := \left\lfloor \frac{r p^2}{2p - 1} \right\rfloor + 1.$$

### 4.2 Exact Branch-and-Bound Inside Compatible Cones

For each $(E_r, p)$ in the residual window and target size $T$, suppose $V = V_1 \sqcup \dots \sqcup V_p \subseteq E_r$ is a valid $p$-coloring with $|V| \ge T$ and every $V_i$ linearly independent. Permuting color classes so $|V_1| \ge |V_2| \ge \dots \ge |V_p|$ and applying an element of $W(E_r)$, we may assume $V_1 \in \mathcal{O}_k(E_r)$ for some $k \in \{\lceil T/p \rceil, \dots, r\}$, and $V_2, \dots, V_p \subseteq C(V_1)$.

Our exact integer branch-and-bound solver `search_colorings` in `src/verify_kp2_e8.py` builds the remaining color classes $V_2, \dots, V_p$ sequentially in non-increasing order of cardinality ($k \ge |V_2| \ge \dots \ge |V_p| \ge 0$), maintaining at each stage the exact remaining compatible bitmask `pool` of roots having inner product in $\{0, +1\}$ with all previously placed vertices. Every pruning step is a mathematically exact necessary condition:
1. If `cur_total + rem_p * prev_sz < T`, then even filling all `rem_p` remaining classes to size `prev_sz` cannot reach $T$.
2. If `cur_total + eff_size(pool) < T`, where `eff_size(pool)` subtracts one for each antipodal pair $\{x, -x\} \subseteq \text{pool}$, then the available pool cannot supply $T - \text{cur\_total}$ antipodal-free roots.
3. By pigeonhole, the next class must satisfy $|V_{\text{next}}| \ge \lceil (T - \text{cur\_total})/\text{rem\_p} \rceil$, and within the current class vertices are added in strictly increasing index order from `cand_c` (intersected with `neg0[v]` at each addition) while tracking `next_pool` (intersected with `pos0[v]`); if `cur_total + prev_sz + next_pool.bit_count() < T`, the branch cannot reach $T$.

**Theorem 3 (Exact Nonexistence of Strict Beats and Classification at $(E_7, p = 4, |V| = 16)$).**
*Running the exact integer verification `src/verify_kp2_e8.py` certifies:*
1. *(No strict beats)* *For every $(E_r, p)$ in the residual window — $E_6$ ($p \in \{3, 4, 5\}$), $E_7$ ($p \in \{3, \dots, 8\}$), and $E_8$ ($p \in \{3, \dots, 12\}$) — there exists no valid $p$-coloring $V = V_1 \sqcup \dots \sqcup V_p \subseteq E_r$ with linearly independent color classes and $|V| \ge \lfloor r p^2/(2p - 1) \rfloor + 1$:*

| Root system | Residual $p$ tested | Strict-beat thresholds $T(r, p) = \lfloor r p^2/(2p - 1) \rfloor + 1$ | Solutions found |
| :--- | :--- | :--- | :---: |
| $E_6$ ($r = 6$) | $3, 4, 5$ | $11, 14, 17$ | $0$ |
| $E_7$ ($r = 7$) | $3, 4, 5, 6, 7, 8$ | $13, 17, 20, 23, 27, 30$ | $0$ |
| $E_8$ ($r = 8$) | $3, 4, 5, 6, 7, 8, 9, 10, 11, 12$ | $15, 19, 23, 27, 31, 35, 39, 43, 47, 51$ | $0$ |

2. *(Exact classification at the unique tie $(E_7, p = 4, |V| = 16)$)* *Exhaustive enumeration of all valid $4$-colorings $V = V_1 \sqcup V_2 \sqcup V_3 \sqcup V_4 \subseteq E_7$ with linearly independent color classes and $|V| = 16$ (modulo fixing $V_1 \in \bigcup_{k=4}^7 \mathcal{O}_k(E_7)$ and ordering $|V_1| \ge \dots \ge |V_4|$) yields exactly $336$ solutions. Every solution has $\operatorname{rank}(V) = 7$, zero negative edges (all pairwise inner products in $\{0, +1\}$), and by exact backtracking graph isomorphism (using verified $\mathbb{Z}_4 \times \mathbb{Z}_4$ translation vertex-transitivity of both target graphs):*
   - *exactly $96$ solutions are isomorphic to the all-positive line graph $L(K_{4,4})$,*
   - *exactly $240$ solutions are isomorphic to the all-positive Shrikhande graph $\operatorname{Cay}(\mathbb{Z}_4^2, \{\pm(1, 0), \pm(0, 1), \pm(1, 1)\})$, and*
   - *$0$ solutions are isomorphic to any other graph.*

### 4.3 Explicit $E_7$ Representation and Valid $4$-Coloring of the Shrikhande Graph

As noted in the remark after `[JTYZZ23, Corollary 4.2]`, the all-negative Shrikhande graph yields the upper bound $k_4(2) \le 16/9$. In our scaled coordinate model $2E_7 = (2, 2, 0, 0, 0, 0, 0, 0)^\perp \cap 2E_8 \subset \mathbb{Z}^8$, an explicit $16$-root representation of the all-positive Shrikhande graph together with a valid $4$-coloring (four pairwise orthogonal roots per color class) is given by:

- **Color 1:** $(2, -2, 0, 0, 0, 0, 0, 0),\; (0, 0, 2, 2, 0, 0, 0, 0),\; (0, 0, 0, 0, 2, 2, 0, 0),\; (0, 0, 0, 0, 0, 0, 2, -2)$,
- **Color 2:** $(0, 0, 2, 0, 2, 0, 0, 0),\; (0, 0, 0, 2, 0, 2, 0, 0),\; (1, -1, 1, -1, -1, 1, 1, -1),\; (1, -1, -1, 1, 1, -1, 1, -1)$,
- **Color 3:** $(0, 0, 2, 0, 0, 0, 2, 0),\; (0, 0, 0, 2, 0, 0, 0, -2),\; (1, -1, 1, -1, 1, 1, -1, -1),\; (1, -1, -1, 1, 1, 1, 1, 1)$,
- **Color 4:** $(0, 0, 0, 0, 2, 0, 2, 0),\; (0, 0, 0, 0, 0, 2, 0, -2),\; (1, -1, 1, 1, 1, -1, -1, -1),\; (1, -1, 1, 1, -1, 1, 1, 1)$.

Each of the $16$ vectors lies in $E_7$, has squared norm $2$ (scaled norm squared $8$), satisfies $\langle u, v \rangle = 0$ within each color class and $\langle u, v \rangle \in \{0, +1\}$ between distinct color classes, spans a $7$-dimensional subspace ($\operatorname{mult}(-2) = 16 - 7 = 9$, giving $16/9 = 4^2/3^2$), and induces a $6$-regular strongly regular graph in which every vertex neighborhood is a $6$-cycle $C_6$ (isomorphic to the Shrikhande graph and non-isomorphic to $L(K_{4,4})$, whose vertex neighborhoods are $K_3 \sqcup K_3$). All properties are independently verified in `src/verify_kp2_e8.py`.

---

## 5. Proof of Theorem 1

*Proof of Theorem 1.* Fix any integer $p \ge 3$. First, the all-positive line graph $L(K_{p,p})$ is connected, represented in $D_{2p}$ by $\{e_i + e_{p+j} : 1 \le i, j \le p\}$, has $p^2$ vertices, rank $2p - 1$, $\operatorname{mult}(-2, L(K_{p,p})) = p^2 - (2p - 1) = (p - 1)^2$, and admits a valid $p$-coloring of $-L(K_{p,p})$ via the cyclic Latin square $c(e_i + e_{p+j}) = (i + j) \bmod p$. Thus $k_p(2) \le p^2/(p - 1)^2$.

Conversely, let $G^\pm$ be any connected signed graph with $\chi(-G^\pm) \le p$, $\lambda_{\min}(G^\pm) = -2$, and $|G^\pm|/\operatorname{mult}(-2, G^\pm) \le p^2/(p - 1)^2$. By `[JP25, Theorem 4.7]`, $G^\pm$ is represented by a subset $V$ of either $D_n$ or $E_8$.
- If $G^\pm \in D_\infty^\pm$, then `[JP25, Lemma 4.12]` directly yields $|G^\pm|/\operatorname{mult}(-2, G^\pm) \ge p^2/(p - 1)^2$, with equality if and only if $G^\pm \cong L(K_{p,p})$ (all-positive).
- Otherwise, $V \subset E_8$ and $G^\pm \notin D_\infty^\pm$. By Lemma 2.3, $r := \operatorname{rank}(V) \in \{6, 7, 8\}$ and $V$ is isometric to a rank-$r$ subset of $E_r$. Since $p^2/(p - 1)^2 \le 9/4 < 3$, Lemma 2.1 shows that every color class of a valid $p$-coloring of $-G^\pm$ is linearly independent. By Theorem 2, we must have $p \le 5$ if $r = 6$, $p \le 8$ if $r = 7$, and $p \le 12$ if $r = 8$. By Theorem 3(1), no strict inequality $|V|/(|V| - r) < p^2/(p - 1)^2$ occurs in any of these cases; hence $|G^\pm|/\operatorname{mult}(-2, G^\pm) \ge p^2/(p - 1)^2$, proving $k_p(2) = p^2/(p - 1)^2$ for all $p \ge 3$.
- Finally, if equality $|V|/(|V| - r) = p^2/(p - 1)^2$ holds for $G^\pm \notin D_\infty^\pm$, the divisibility criterion (7) forces $(r, p, |V|) = (7, 4, 16)$ in $E_7$. By Theorem 3(2), every such graph is isomorphic to either all-positive $L(K_{4,4})$ (which lies in $D_\infty^\pm$) or the all-positive Shrikhande graph (which is explicitly realized in $E_7$ in Section 4.3). This establishes the complete extremal classification for all $p \ge 3$. $\square$

---

## 6. Verification and Reproducibility

All finite root-system checks, reflection-certified $W(E_r)$-orbit enumerations, compatible-cone bounds, residual branch-and-bound searches, exact $16$-vertex graph isomorphism classifications, $L(K_{p,p})$ constructions ($3 \le p \le 30$), and $E_8$ tight-frame identities are implemented in pure exact integer Python (`src/verify_kp2_e8.py`, requiring Python 3.10 or later for `int.bit_count()` and using only `itertools` and `sys`) with no floating-point arithmetic, no true division, no exponentiation operator, and no `assert` statements. A single execution of `src/verify_kp2_e8.py` takes approximately 3.5 seconds; running `./verify.sh` (requiring Bash and a `sha256sum` implementation supporting `--strict`) enforces a strict AST gate, checks determinism between standard and `-O` runs with empty `stderr`, verifies the exact file inventory and `CHECKSUMS.sha256`, and completes in approximately 7 seconds.

---

## References

- `[AJ26]` H. Acharya and Z. Jiang, *Beyond the classification theorem of Cameron, Goethals, Seidel, and Shult*, Combinatorics, Probability and Computing **35** (2026), 207–229. DOI: `10.1017/S0963548325100278`.
- `[CGSS76]` P. J. Cameron, J.-M. Goethals, J. J. Seidel, and E. E. Shult, *Line graphs, root systems, and elliptic geometry*, Journal of Algebra **43** (1976), 305–327. DOI: `10.1016/0021-8693(76)90162-9`.
- `[CV90]` P. D. Chawathe and G. R. Vijayakumar, *A characterization of signed graphs represented by root system $D_\infty$*, European Journal of Combinatorics **11** (1990), 523–533. DOI: `10.1016/S0195-6698(13)80037-6`.
- `[JP20]` Z. Jiang and A. Polyanskii, *Forbidden subgraphs for graphs of bounded spectral radius, with applications to equiangular lines*, Israel Journal of Mathematics **236** (2020), 393–421. DOI: `10.1007/s11856-020-1983-2`.
- `[JP25]` Z. Jiang and A. Polyanskii, *Forbidden induced subgraphs for graphs and signed graphs with eigenvalues bounded from below*, Forum of Mathematics, Sigma **13** (2025), e163. DOI: `10.1017/fms.2025.10110` (arXiv:2111.10366v3).
- `[JTYZZ21]` Z. Jiang, J. Tidor, Y. Yao, S. Zhang, and Y. Zhao, *Equiangular lines with a fixed angle*, Annals of Mathematics **194** (2021), 729–743. DOI: `10.4007/annals.2021.194.3.3`.
- `[JTYZZ23]` Z. Jiang, J. Tidor, Y. Yao, S. Zhang, and Y. Zhao, *Spherical two-distance sets and eigenvalues of signed graphs*, Combinatorica **43** (2023), 203–232. DOI: `10.1007/s00493-023-00002-1` (arXiv:2006.06633v2).
- `[JW25]` Z. Jiang and Z. Wang, *On the smallest eigenvalues of $3$-colorable graphs*, preprint, arXiv:2505.03014v2 (2025).
- `[Shr59]` S. S. Shrikhande, *The uniqueness of the $L_2$ association scheme*, Annals of Mathematical Statistics **30** (1959), 781–798. DOI: `10.1214/aoms/1177706207`.
- `[Sta20]` Z. Stanić, *Notes on exceptional signed graphs*, Ars Mathematica Contemporanea **18** (2020), 105–115. DOI: `10.26493/1855-3974.1933.2df`.
- `[Ste64]` R. Steinberg, *Differential equations invariant under finite reflection groups*, Transactions of the American Mathematical Society **112** (1964), 392–400. DOI: `10.1090/S0002-9947-1964-0167535-3`.
- `[Wit41]` E. Witt, *Spiegelungsgruppen und Aufzählung halbeinfacher Liescher Ringe*, Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg **14** (1941), 289–322. DOI: `10.1007/BF02940749`.
