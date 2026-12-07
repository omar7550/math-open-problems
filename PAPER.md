# Wupho Poset Realizability and Negative $h$-Vectors of C-Shellable Partition Posets

## Abstract

We completely resolve **Problem 9.2** in the negative, and for **Problem 5.22** we establish a complete characterization for every finite $N \in \mathbb{N}$ (even without total nonnegativity), disprove realizability for rooted and ranked wupho posets for every $N \in \{3, 4, \dots\} \cup \{\infty\}$ even under total nonnegativity, and prove a necessary ratio-boundedness obstruction showing that the finite $\mathrm{TN}$-free characterization fails at $N = \infty$, addressing both numbered open problems posed by Petter Brändén and Leonardo Saud Maia Leite in *Totally nonnegative matrices, chain enumeration and zeros of polynomials*, *Advances in Mathematics* **487** (2026), 110760 (`doi:10.1016/j.aim.2025.110760`, `arXiv:2412.06595`) (`[BML26]`):

1. **Wupho poset realizability (`[BML26, Problem 5.22]`).** For every finite $N \in \mathbb{N}$, we give a complete characterization without requiring total nonnegativity: an $(N+1) \times (N+1)$ lower unitriangular nonnegative integer matrix $\overline{R} = (\overline{r}_{n,k})_{n,k=0}^N$ equals $\overline{R}(P)$ for a finite weak upper homogeneous (wupho) poset $P$ if and only if $\overline{r}_{n,k} \ge \overline{r}_{n,k+1}$ for all $0 \le k < n \le N$ (Theorem 1). The sufficiency proof is an explicit coordinate-product poset construction. By contrast, when $P$ is required to have a least element $\hat{0}$ (rooted) or to be graded (ranked), total nonnegativity and row-monotonicity are equivalent to realizability at $N = 2$ but fail sharply for every $N \in \{3, 4, \dots\} \cup \{\infty\}$ (Theorem 2). Specifically, whenever $\overline{r}_{n,k} = \overline{r}_{n,k+1}$ ($1 \le k < n - 1$ with $n \le N$), any rooted or ranked wupho realization must obey the integrality-gap bound $\overline{r}_{n,0} \le \lfloor \overline{r}_{k+1,0}/\overline{r}_{k+1,k}\rfloor\,\overline{r}_{n,k}$, whereas total nonnegativity enforces only $\overline{r}_{n,0} \le (\overline{r}_{k+1,0}/\overline{r}_{k+1,k})\,\overline{r}_{n,k}$; an explicit five-parameter planar-network family (with minimal $4 \times 4$ instance having maximum entry $3$) provides infinitely many totally nonnegative counterexamples for every $N \ge 3$ and $N = \infty$. At $N = \infty$, every infinite wupho poset (with finitely many elements per quasi-rank) must satisfy $\sup_{n \ge k} (\overline{r}_{n,0}/\overline{r}_{n,k}) \le |P_k| < \infty$, so the TN-free characterization of Theorem 1 fails at $N = \infty$, while every totally nonnegative matrix with positive entries on and below the diagonal satisfies $\overline{r}_{n,0}/\overline{r}_{n,k} \le \overline{r}_{k,0}$ automatically (Theorem 3); only the unrestricted unrooted, non-ranked, non-stabilizing $N = \infty$ totally nonnegative regime remains open.

2. **Negative $h$-vectors of C-shellable partition posets (`[BML26, Problem 9.2]`).** We answer Problem 9.2 in the negative by proving a general gluing theorem (Theorem 4): for every simple graph $G = ([n+1], E)$ with $E \neq \emptyset$ and every integer $M \ge 1$, gluing $M + 1$ copies of the dual partition lattice $\Pi'_{n+1}$ along the pure rank-$(n-1)$ lower order ideal $H(G) = \bigcup_{e \in E} \langle \pi_e \rangle$ produces a pure, rank-$n$, C-shellable partition poset $Q(G; M)$ with $h_0(Q(G; M)) = 1$ and $h_k(Q(G; M)) = M \cdot c_k(G)$ ($1 \le k \le n$), where $\chi_G(t) = \sum_{k=0}^n c_k(G)\,t^{n-k}(t)_{k+1}$. Using the example $G = K_{7,7}$ of Royle and Gioan (cited in `[BML26, Section 9]`), the two-facet C-shellable partition poset $Q(K_{7,7}; 1)$ of rank $13$ has $h_2(Q(K_{7,7}; 1)) = -11249/725594112 < 0$, and $h_2(Q(K_{7,7}; M)) \to -\infty$ as $M \to \infty$. We derive a closed-form formula for $c_2(G)$ showing that $\Delta_{\{n-1,n,n+1\},\{0,1,2\}}(R(\widehat{Q(G;M)})) = M \cdot 2^{N-2} \cdot 3^{N-3} c_2(G)$ ($N = n + 1 \ge 3$), prove that negative $h_2$ occurs in every rank $n \ge 13$ via $K_{a,a}$ and $K_{a,a+1}$ ($a \ge 7$), prove analytically that $c_2(G) \ge 0$ for every simple graph on $3 \le N \le 13$ vertices and classify the exact three $14$-vertex graphs with $c_2(G) < 0$ ($K_{7,7}$, $K_{7,7} - e$, and $K_{7,7} - 2K_2$), and certify via exact Sturm sequences that $c_{Q(K_{7,7};1)}(t)$ still has all $14$ zeros simple, real, and in $[-1, 0)$ despite $\widehat{Q(K_{7,7};1)}$ failing total nonnegativity.

---

## 1. Introduction

In *Totally nonnegative matrices, chain enumeration and zeros of polynomials* (`[BML26]`, *Advances in Mathematics* **487** (2026), 110760, `doi:10.1016/j.aim.2025.110760`), Petter Brändén and Leonardo Saud Maia Leite develop a unified theory linking lower unitriangular totally nonnegative ($\mathrm{TN}$) matrices, planar networks, chain polynomials of posets, and generalized $h$-vectors, extending work of Brenti and Welker `[BW08]`, Björner and Wachs `[BW83]`, Stanley `[Sta24]`, and Fu, Peng, and Zhang `[FPZ24]`. Across the paper, they leave two numbered open problems: **Problem 5.22** on realizing lower unitriangular $\mathrm{TN}$ matrices by weak upper homogeneous (wupho) posets, and **Problem 9.2** on whether every C-shellable partition poset has a nonnegative $h$-vector. We resolve Problem 9.2 completely in the negative, establish a complete finite characterization for Problem 5.22 (even without total nonnegativity), and determine the sharp structural boundaries in the rooted, ranked, and infinite regimes of Problem 5.22.

### 1.1. Main results on wupho posets (`[BML26, Problem 5.22]`)

Let $P$ be a locally finite poset in which every principal lower order ideal $\langle x \rangle := \{z \in P : z \le x\}$ has finite height (equivalently, chain lengths ending at each $x \in P$ are bounded above). Its *quasi-rank function* $\rho \colon P \to \mathbb{N}$ is defined by
$$
\rho(x) = \max\bigl\{k \in \mathbb{N} : x_0 < x_1 < \cdots < x_k = x \text{ in } P\bigr\},
$$
and its *quasi-rank* is $\rho(P) = \sup\{\rho(x) : x \in P\} \in \mathbb{N} \cup \{\infty\}$. Following `[BML26, Section 5.3]`, $P$ is called *weak upper homogeneous* (*wupho*) if $P_k := \{x \in P : \rho(x) = k\}$ is finite (and nonempty for each $0 \le k \le \rho(P)$) and for all $x, y \in P$ with $\rho(x) = \rho(y)$ and all $n \ge \rho(x)$,
$$
|\{z \in P : x \le z \text{ and } \rho(z) = n\}| = |\{z \in P : y \le z \text{ and } \rho(z) = n\}|.
$$
This generalizes Stanley's upper homogeneous (*upho*) posets `[Sta24]`, which are graded with a least element $\hat{0}$ and satisfy $\{z \in P : z \ge x\} \cong P$ for every $x \in P$. To a wupho poset $P$ of quasi-rank $N \in \mathbb{N} \cup \{\infty\}$, `[BML26]` associates the lower unitriangular matrix $\overline{R}(P) = (\overline{r}_{n,k}(P))_{n,k=0}^N$ with
$$
\overline{r}_{n,k}(P) = |\{z \in P : x \le z \text{ and } \rho(z) = n\}| \qquad (x \in P_k,\; 0 \le k \le n \le N),
$$
and $\overline{r}_{n,k}(P) = 0$ for $k > n$. Motivated by `[FPZ24]`, which proved that every integer Pólya frequency sequence $(r_n)_{n=0}^\infty$ with $r_0 = 1$ is the rank sequence of an upho poset, Brändén and Maia Leite pose:

> **Problem 5.22 (`[BML26]`).** *Suppose $\overline{R} = (\overline{r}_{n,k})_{n,k=0}^N$ is a lower unitriangular matrix with nonnegative integer entries. If $\overline{R}$ is $\mathrm{TN}$ and $\overline{r}_{n,k} \ge \overline{r}_{n,k+1}$ for all $0 \le k < n \le N$, then does there exist a wupho poset $P$ such that $\overline{R}(P) = \overline{R}$?*

Our first three theorems characterize Problem 5.22 completely for every finite $N \in \mathbb{N}$ and establish sharp obstructions in the rooted, ranked, and infinite regimes:

**Theorem 1 (Complete finite characterization, without TN).** *Let $N \in \mathbb{N}$ be finite and let $\overline{R} = (\overline{r}_{n,k})_{n,k=0}^N$ be a lower unitriangular matrix with nonnegative integer entries. There exists a finite wupho poset $P$ of quasi-rank $N$ with $\overline{R}(P) = \overline{R}$ if and only if*
$$
\overline{r}_{n,k} \ge \overline{r}_{n,k+1} \qquad \text{for all } 0 \le k < n \le N.
$$
*In particular, `[BML26, Problem 5.22]` has an affirmative answer for every finite $N \in \mathbb{N}$ (even without the total nonnegativity hypothesis).*

A wupho poset $P$ is called *rooted* if it has a unique least element $\hat{0}$ (equivalently $|P_0| = 1$), and *ranked* (or *graded*) if $\rho(v) = \rho(u) + 1$ whenever $v$ covers $u$ in $P$. Whereas special matrices (such as $N = 0$, or the all-ones lower triangular matrix realized by a chain in any finite rank) admit rooted and ranked realizations, Theorem 1's general construction uses multiple minimal elements and direct cover relations skipping quasi-ranks; our second theorem shows that both features are unavoidable for certain totally nonnegative matrices starting sharply at $N = 3$.

**Theorem 2 (Sharp failure for rooted and ranked wupho posets, even with TN).**
1. *($N = 2$ exact characterization.) A $3 \times 3$ lower unitriangular nonnegative integer matrix $\overline{R} = (\overline{r}_{n,k})_{n,k=0}^2$ equals $\overline{R}(P)$ for a rooted wupho poset $P$ if and only if it equals $\overline{R}(P')$ for a ranked wupho poset $P'$, if and only if $\overline{R}$ is $\mathrm{TN}$ and row-decreasing, i.e., $1 \le \overline{r}_{2,1} \le \overline{r}_{2,0} \le \overline{r}_{1,0}\overline{r}_{2,1}$.*
2. *(Integrality-gap obstruction for $N \ge 3$ and $N = \infty$.) Suppose $P$ is a wupho poset of quasi-rank $N \in \{3, 4, \dots\} \cup \{\infty\}$ that is either rooted or ranked. If $\overline{r}_{n,k}(P) = \overline{r}_{n,k+1}(P)$ for some integers $1 \le k < n - 1$ with $n \le N$, then*
$$
\overline{r}_{n,0}(P) \le \left\lfloor \frac{\overline{r}_{k+1,0}(P)}{\overline{r}_{k+1,k}(P)} \right\rfloor \overline{r}_{n,k}(P).
$$
3. *(Explicit $\mathrm{TN}$ counterexample family.) For every $5$-tuple of integers $(a, b, c, m, d)$ satisfying $a \ge 2$, $c \ge 2$, $c < b < ac$, $c \nmid b$, $m \ge 2$, and*
$$
\max\!\left(\left\lfloor \frac{b}{c} \right\rfloor m + 1,\; (b + a - ac)m\right) \le d \le \left\lfloor \frac{bm}{c} \right\rfloor,
$$
*the infinite lower unitriangular integer matrix $\overline{R}^{(\infty)}(a,b,c,m,d)$ with row $0$ equal to $(1)$, row $1$ equal to $(a, 1)$, row $2$ equal to $(b, c, 1)$, and every row $n \ge 3$ equal to $(d, m, m, 1, \dots, 1)$ is totally nonnegative and row-decreasing, yet for every $N \in \{3, 4, \dots\} \cup \{\infty\}$ its leading $(N+1) \times (N+1)$ principal submatrix is realized by neither a rooted wupho poset nor a ranked wupho poset. The minimal instance $(a,b,c,m,d) = (2,3,2,2,3)$ gives*
$$
\overline{R}_{\min} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 2 & 1 & 0 & 0 \\ 3 & 2 & 1 & 0 \\ 3 & 2 & 2 & 1 \end{pmatrix}.
$$

In contrast to Theorem 1, removing total nonnegativity fails at $N = \infty$:

**Theorem 3 (Ratio-boundedness at $N = \infty$).** *If $P$ is an infinite wupho poset ($\rho(P) = \infty$, with $|P_k| < \infty$ for all $k \ge 0$), then for every $k \ge 0$,*
$$
\sup_{n \ge k} \frac{\overline{r}_{n,0}(P)}{\overline{r}_{n,k}(P)} \le |P_k| < \infty.
$$
*Consequently, the row-decreasing lower unitriangular matrix defined by $\overline{r}_{n,0} = n + 1$ and $\overline{r}_{n,k} = 1$ ($1 \le k \le n$) is realized on every finite prefix $N \in \mathbb{N}$ by Theorem 1, yet is not $\overline{R}(P)$ for any infinite wupho poset $P$. Conversely, every totally nonnegative lower unitriangular matrix with positive entries on and below the diagonal automatically satisfies $\overline{r}_{n,0}/\overline{r}_{n,k} \le \overline{r}_{k,0}$ for all $0 \le k \le n$.*

Thus Theorems 1–3 leave only the unrooted, non-ranked, non-stabilizing $N = \infty$ $\mathrm{TN}$ regime open in full generality (while every stabilizing $\mathrm{TN}$ tail such as $\overline{R}^{(\infty)}(a,b,c,m,d)$ is realized by an unrooted, non-ranked infinite wupho poset by attaching an infinite chain above each rank-$3$ element of a finite realization).

### 1.2. Main results on C-shellable partition posets (`[BML26, Problem 9.2]`)

Let $\Pi'_{n+1}$ denote the dual partition lattice of rank $n$ (all set partitions of $[n+1] = \{1, \dots, n+1\}$, ordered by coarsening: $\pi \le \sigma$ if every block of $\sigma$ is contained in a block of $\pi$), and let $\Pi'$ denote the infinite dual partition lattice of all partitions of $\{1, 2, \dots\}$ into finitely many blocks. Following `[BML26, Definition 6.1 and Section 9]`, a finite poset $Q$ of rank $n$ with a least element $\hat{0}$ is a *partition poset* ($\Pi'$-poset) if it is quasi-rank uniform and for every $x \in Q$ there is $y \in \Pi'$ such that $\langle x \rangle := \{z \in Q : z \le x\} \cong \langle y \rangle_{\Pi'}$ (equivalently, $\langle x \rangle \cong \Pi'_{\rho(x)+1}$). Its *$h$-vector* $(h_0(Q), \dots, h_n(Q)) \in \mathbb{Q}^{n+1}$ is the unique coefficient vector satisfying
$$
f_Q(t) := \sum_{x \in Q} t^{\rho(x)} = \sum_{k=0}^n h_k(Q)\, R_{n,k}(t),
$$
where $R_{n,k}(t) = \sigma_{B_{n+1,k+1}}(t)/t = \mathcal{S}(t^{n-k}(t)_{k+1})/t$ (`[BML26, Theorem 9.1]`), with $\mathcal{S} \colon \mathbb{R}[t] \to \mathbb{R}[t]$ the linear map $\mathcal{S}((t)_j) = t^j$ sending the chromatic polynomial $\chi_G(t) = \sum_{j=1}^N S_G(j)(t)_j$ to the $\sigma$-polynomial $\sigma_G(t) = \sum_{j=1}^N S_G(j)t^j$ (here $(t)_j = t(t-1)\cdots(t-j+1)$ and $S_G(j)$ is the number of partitions of $V(G)$ into $j$ independent sets). By `[BML26, Theorem 6.4]`, $h_k(Q) \ge 0$ for all $k$ if and only if $\widehat{Q} := Q \cup \{\hat{1}\}$ is a $\mathrm{TN}$-poset.

A pure poset $Q$ of rank $n$ with least element $\hat{0}$ is *C-shellable* (`[BML26, Definition 6.9]`, dual to the recursive atom orderings of Björner and Wachs `[BW83]`) if $n \le 1$, or $n \ge 2$ and there is a total ordering $y_1, \dots, y_m$ of its facets (maximal elements) such that:
- **(S1)** for each $j > 1$, $H_j := \langle y_j \rangle \cap \bigcup_{i < j} \langle y_i \rangle$ is pure of rank $n - 1$; and
- **(S2)** for each $j$, $[\hat{0}, y_j)$ has a C-shelling in which, when $j > 1$, the facets of $H_j$ come first.

Because every $\Pi'_{m+1}$ is a finite lower semimodular lattice, `(S1)` alone implies `(S2)` for pure partition posets (`[BML26, Remark 6.11 and Section 9]`). Under $\langle y_j \rangle \cong \Pi'_{n+1}$, each coatom $\pi_e$ merges a single pair $e = \{u, v\} \subseteq [n+1]$, so $H_j = \bigcup_{e \in E_j} \langle \pi_e \rangle$ corresponds to a simple graph $G_j = ([n+1], E_j)$ and the incremental contribution of $y_j$ to $f_Q(t)$ is $\sigma_{G_j}(t)/t = \mathcal{S}(\chi_{G_j}(t))/t$. Brändén and Maia Leite note in `[BML26, Section 9]` that every graph on at most $10$ vertices has a nonnegative expansion of $\chi_G(t)$ in $\{t^{n-k}(t)_{k+1}\}_{k=0}^n$, while Gordon Royle and Emeric Gioan (cited in `[BML26, Section 9]`, G. Royle, personal communication, 2024) found that $K_{7,7}$ fails to have a nonnegative expansion. Observing that this graph-level failure does not by itself construct a C-shellable partition poset with a negative $h$-vector, Brändén and Maia Leite ask:

> **Problem 9.2 (`[BML26]`).** *Do all C-shellable partition posets have nonnegative $h$-vectors?*

We answer Problem 9.2 in the negative and establish the exact arithmetic, minor, sharpness, and real-rootedness structure around it:

**Theorem 4 (Negative resolution of `[BML26, Problem 9.2]`, sharpness, and real-rootedness).**
1. *(Universal gluing construction.)* *For every $n \ge 1$, every simple graph $G = ([n+1], E)$ with $E \neq \emptyset$, and every integer $M \ge 1$, the glued poset*
$$
Q(G; M) := H(G) \;\sqcup\; \bigsqcup_{j=0}^M \bigl((\Pi'_{n+1} \setminus H(G)) \times \{j\}\bigr), \qquad H(G) := \bigcup_{e \in E} \langle \pi_e \rangle \subset \Pi'_{n+1},
$$
*is a pure, rank-$n$, C-shellable partition poset ($\Pi'$-poset) whose $h$-vector is*
$$
h_0\bigl(Q(G; M)\bigr) = 1, \qquad h_k\bigl(Q(G; M)\bigr) = M \cdot c_k(G) \quad (1 \le k \le n),
$$
*where $\chi_G(t) = \sum_{k=0}^n c_k(G)\,t^{n-k}(t)_{k+1}$.*
2. *(Closed-form $c_2$, exact $3 \times 3$ minor, and all ranks $n \ge 13$.)* *For every simple graph $G$ on $N = n + 1 \ge 3$ vertices with $E(G) \neq \emptyset$,*
$$
c_2(G) = \frac{2^{N-2}\bigl(S_G(3) + S_G(2)\bigr) - 3^{N-2} S_G(2)}{2^{N-2}\cdot 3^{N-3}} = \frac{\chi_G(3)}{2 \cdot 3^{N-2}} - \frac{3\,\chi_G(2)}{2^{N-1}},
$$
*and the contiguous $3 \times 3$ minor of $R(\widehat{Q(G;M)})$ on rows $(n-1, n, n+1)$ and columns $(0, 1, 2)$ satisfies*
$$
\Delta_{\{n-1, n, n+1\},\,\{0, 1, 2\}}\!\bigl(R(\widehat{Q(G; M)})\bigr) = M \cdot 2^{N-2}\cdot 3^{N-3}\cdot c_2(G).
$$
*In particular, taking $G = K_{7,7}$ (crediting Royle and Gioan `[BML26, Section 9]` for discovering that $\chi_{K_{7,7}}(t)$ has a negative expansion in $\{t^{13-k}(t)_{k+1}\}_{k=0}^{13}$), the two-facet C-shellable partition poset $Q(K_{7,7}; 1)$ of rank $13$ has*
$$
h_2\bigl(Q(K_{7,7}; 1)\bigr) = -\frac{11249}{725594112} < 0,
$$
*with $\Delta_{\{12, 13, 14\},\,\{0, 1, 2\}}(R(\widehat{Q(K_{7,7}; 1)})) = -11249$ as the unique negative $3 \times 3$ minor (while all $2 \times 2$ minors are nonnegative), and $h_2(Q(K_{7,7}; M)) = -\frac{11249M}{725594112} \to -\infty$ as $M \to \infty$. Moreover, $Q(K_{a,a}; M)$ and $Q(K_{a,a+1}; M)$ ($a \ge 7$) yield C-shellable partition posets with $h_2 < 0$ in every rank $n \ge 13$.*
3. *(Exact sharpness of $N = 14$ for $c_2 < 0$.)* *Every simple graph $G$ on $3 \le N \le 13$ vertices satisfies $c_2(G) \ge 0$. Among all simple graphs on $N = 14$ vertices, $c_2(G) < 0$ holds if and only if $G$ is isomorphic to $K_{7,7}$ ($c_2 = -11249/725594112$), $K_{7,7} - e$ ($c_2 = -7153/725594112$), or $K_{7,7} - 2K_2$ ($c_2 = -3057/725594112$).*
4. *(Real-rootedness beyond total nonnegativity.)* *Although $h_2(Q(K_{7,7}; 1)) < 0$ and $\widehat{Q(K_{7,7}; 1)}$ is not a $\mathrm{TN}$-poset, its chain polynomial $c_{Q(K_{7,7}; 1)}(t) = \sum_C t^{|C|} = (1+t)p_Q(t)$ has all $14$ zeros simple, real, and located in $[-1, 0)$ (one at $-1$ and $13$ strictly in $(-1, 0)$), and the limiting degree-$12$ factor $t^{-1}\sum_{k=0}^{13} S_{K_{7,7}}(k+1)p_k(t)$ likewise has all $12$ zeros simple, real, and strictly in $(-1, 0)$.*

---

## 2. Proof of Theorem 1: Finite Wupho Poset Realizability

*Proof of necessity.* Let $P$ be a wupho poset of quasi-rank $N \in \mathbb{N}$ with $\overline{R}(P) = (\overline{r}_{n,k})_{n,k=0}^N$. Fix $0 \le k < n \le N$. We first show that $\overline{r}_{k+1,k}(P) \ge 1$. Since $k + 1 \le N = \rho(P)$, any chain $z_0 < z_1 < \dots < z_N$ of length $N$ in $P$ has $\rho(z_i) = i$ for all $0 \le i \le N$ (because $z_0 < \dots < z_i$ gives $\rho(z_i) \ge i$, while $z_i < \dots < z_N$ forces $\rho(z_i) + (N - i) \le \rho(z_N) \le N$). In particular, $z_k \in P_k$ and $z_{k+1} \in P_{k+1}$ satisfy $z_k < z_{k+1}$, so $\overline{r}_{k+1,k}(P) = |\{w \in P_{k+1} : z_k \le w\}| \ge 1$.

Now let $x \in P_k$ be arbitrary ($0 \le k < n \le N$). Since $\overline{r}_{k+1,k}(P) \ge 1$, there exists $y \in P_{k+1}$ with $x < y$. By transitivity of $<$,
$$
\{z \in P_n : y \le z\} \subseteq \{z \in P_n : x \le z\}.
$$
Taking cardinalities yields $\overline{r}_{n,k+1}(P) \le \overline{r}_{n,k}(P)$ for all $0 \le k < n \le N$.

*Proof of sufficiency.* Let $\overline{R} = (\overline{r}_{n,k})_{n,k=0}^N$ be lower unitriangular with nonnegative integer entries satisfying $\overline{r}_{n,k} \ge \overline{r}_{n,k+1}$ for all $0 \le k < n \le N$. Since $\overline{r}_{n,n} = 1$, we have $\overline{r}_{n,0} \ge \overline{r}_{n,1} \ge \dots \ge \overline{r}_{n,n} = 1$ for every $0 \le n \le N$.

For integers $1 \le r \le M$ and $x \in \{0, 1, \dots, M - 1\}$, define the $r$-element subset
$$
S(r, x) := \begin{cases}
\{0, 1, \dots, r - 1\}, & \text{if } x < r, \\
\{0, 1, \dots, r - 2\} \cup \{x\}, & \text{if } x \ge r,
\end{cases}
$$
where $\{0, \dots, -1\} := \emptyset$ when $r = 1$. We record three elementary properties of $S(r, x)$:
- **(P1) Exact cardinality:** $|S(r, x)| = r$ (when $x \ge r$, $x \notin \{0, \dots, r - 2\}$, so $|\{0, \dots, r - 2\} \cup \{x\}| = r$).
- **(P2) Self-containment:** $x \in S(r, x)$ for every $1 \le r \le M$ and $x \in \{0, \dots, M - 1\}$.
- **(P3) Monotonicity in $r$:** if $1 \le r \le s \le M$, then $S(r, x) \subseteq S(s, x)$ for every $x \in \{0, \dots, M - 1\}$. Indeed:
  - if $x < r \le s$, then $\{0, \dots, r - 1\} \subseteq \{0, \dots, s - 1\}$;
  - if $r \le x < s$, then $\{0, \dots, r - 2\} \cup \{x\} \subseteq \{0, \dots, s - 1\}$;
  - if $r \le s \le x$, then $\{0, \dots, r - 2\} \cup \{x\} \subseteq \{0, \dots, s - 2\} \cup \{x\}$.

Now define the finite set $P = \bigsqcup_{k=0}^N P_k$, where for each $0 \le k \le N$,
$$
P_k := \{k\} \times \prod_{j=k}^N \{0, 1, \dots, \overline{r}_{j,0} - 1\}.
$$
Note that $|P_k| = \prod_{j=k}^N \overline{r}_{j,0}$ is finite and positive (at $j = 0$, $\overline{r}_{0,0} = 1$, so the coordinate $x_0$ takes the unique value $0$). Define a strict binary relation $<$ on $P$ by declaring, for $u = (k; x_k, \dots, x_N) \in P_k$ and $v = (n; y_n, \dots, y_N) \in P_n$,
$$
u < v \iff k < n,\quad y_n \in S(\overline{r}_{n,k}, x_n), \quad \text{and} \quad (y_{n+1}, \dots, y_N) = (x_{n+1}, \dots, x_N).
$$
Here $1 \le \overline{r}_{n,k} \le \overline{r}_{n,0}$ and $x_n \in \{0, \dots, \overline{r}_{n,0} - 1\}$, so $S(\overline{r}_{n,k}, x_n) \subseteq \{0, \dots, \overline{r}_{n,0} - 1\}$ is well-defined. Let $\le$ be the reflexive closure of $<$.

1. *Poset axioms.* Irreflexivity and antisymmetry are immediate because $u < v$ implies $k < n$. For transitivity, suppose $u = (k; x_k, \dots, x_N) < v = (m; y_m, \dots, y_N) < w = (n; z_n, \dots, z_N)$ with $0 \le k < m < n \le N$. From $u < v$, we have $(y_{m+1}, \dots, y_N) = (x_{m+1}, \dots, x_N)$; since $n \ge m + 1$, this gives $y_n = x_n$ and $(y_{n+1}, \dots, y_N) = (x_{n+1}, \dots, x_N)$. From $v < w$, we have $(z_{n+1}, \dots, z_N) = (y_{n+1}, \dots, y_N) = (x_{n+1}, \dots, x_N)$ and $z_n \in S(\overline{r}_{n,m}, y_n) = S(\overline{r}_{n,m}, x_n)$. Because $\overline{r}_{n,m} \le \overline{r}_{n,k}$, property (P3) gives $z_n \in S(\overline{r}_{n,k}, x_n)$, whence $u < w$.

2. *Quasi-rank equals first coordinate.* For every $w = (n; z_n, \dots, z_N) \in P_n$, any chain ending at $w$ has strictly increasing first coordinates in $\{0, \dots, n\}$, so $\rho(w) \le n$. If $n = 0$, this immediately gives $\rho(w) = 0$. For $n \ge 1$, define $u_k := (k; 0, \dots, 0, z_n, \dots, z_N) \in P_k$ for $0 \le k \le n$ (with $n - k$ leading zeros before $z_n, \dots, z_N$). For $0 \le k < n - 1$, the $(k+1)$-st coordinate of both $u_k$ and $u_{k+1}$ is $0 \in S(\overline{r}_{k+1,k}, 0)$ by (P2), and their trailing coordinates $(k+2, \dots, N)$ coincide, so $u_k < u_{k+1}$. For $k = n - 1$, the $n$-th coordinate of both $u_{n-1}$ and $u_n = w$ is $z_n \in S(\overline{r}_{n,n-1}, z_n)$ by (P2), and their trailing coordinates $(n+1, \dots, N)$ coincide, so $u_{n-1} < w$. Hence $u_0 < u_1 < \dots < u_n = w$ is a chain of length $n$, proving $\rho(w) = n$.

3. *Wupho counts.* Fix $u = (k; x_k, \dots, x_N) \in P_k$ and $n \in \{k, \dots, N\}$. If $n = k$, the unique $v \in P_k$ with $u \le v$ is $v = u$, giving count $1 = \overline{r}_{k,k}$. If $n > k$, an element $v = (n; y_n, \dots, y_N) \in P_n$ satisfies $u < v$ if and only if $(y_{n+1}, \dots, y_N) = (x_{n+1}, \dots, x_N)$ (uniquely determined) and $y_n \in S(\overline{r}_{n,k}, x_n)$. By (P1), there are exactly $|S(\overline{r}_{n,k}, x_n)| = \overline{r}_{n,k}$ such elements $v \in P_n$. Thus $P$ is a finite wupho poset of quasi-rank $N$ with $\overline{R}(P) = \overline{R}$. $\square$

---

## 3. Proof of Theorem 2: Rooted and Ranked Wupho Threshold

### 3.1. Exact characterization at $N = 2$

Let $\overline{R} = (\overline{r}_{n,k})_{n,k=0}^2$ be a $3 \times 3$ lower unitriangular nonnegative integer matrix, and write $a = \overline{r}_{1,0}$, $b = \overline{r}_{2,0}$, $c = \overline{r}_{2,1}$. Note that $\overline{R}$ is row-decreasing iff $a \ge 1$ and $b \ge c \ge 1$, and its only nontrivial minor is $\det \begin{pmatrix} a & 1 \\ b & c \end{pmatrix} = ac - b$, so $\overline{R}$ is $\mathrm{TN}$ and row-decreasing iff $1 \le c \le b \le ac$.

*Necessity (rooted or ranked).* Suppose $P$ is a wupho poset of quasi-rank $2$ with $\overline{R}(P) = \overline{R}$ that is either rooted or ranked. By Theorem 1, $a \ge 1$ and $b \ge c \ge 1$. Pick $x_0 \in P_0$ and set $A_1 = \{y \in P_1 : x_0 < y\}$ ($|A_1| = a$) and $A_2 = \{z \in P_2 : x_0 < z\}$ ($|A_2| = b$). Every $z \in A_2$ lies above some $y \in A_1$: if $P$ is rooted, then $P_0 = \{x_0\}$ and $A_1 = P_1$, so any length-$2$ chain ending at $z$ has its middle element in $A_1$; if $P$ is ranked, then any saturated chain of cover relations from $x_0$ to $z$ has length $\rho(z) - \rho(x_0) = 2$ and passes through an element $y \in A_1$. By transitivity, for every $y \in A_1$, the $c$-element set $U_2(y) := \{z \in P_2 : y < z\}$ is contained in $A_2$. Therefore $A_2 = \bigcup_{y \in A_1} U_2(y)$, giving
$$
b = |A_2| \le \sum_{y \in A_1} |U_2(y)| = ac.
$$

*Sufficiency (simultaneously rooted and ranked).* Suppose $1 \le c \le b \le ac$. Take $P_0 = \{\hat{0}\}$, $P_1 = \{y_0, \dots, y_{a-1}\}$, and $P_2 = \{z_0, \dots, z_{b-1}\}$. Set $\hat{0} < y_i$ for all $0 \le i < a$, $\hat{0} < z_j$ for all $0 \le j < b$, and for each $0 \le i < a$, connect $y_i < z_{(ic + t) \bmod b}$ for $t = 0, 1, \dots, c - 1$. Since $c \le b$, each $y_i$ has exactly $c$ distinct upper neighbors in $P_2$. Since $ac \ge b$, the union of the $a$ contiguous cyclic intervals $\{ic, ic + 1, \dots, ic + c - 1\} \pmod b$ covers all of $\{0, 1, \dots, b - 1\}$, so every $z_j \in P_2$ lies above at least one $y_i \in P_1$. Thus no relation $\hat{0} < z_j$ is a cover relation, every cover relation increases $\rho$ by $1$ ($P$ is ranked), $\hat{0}$ is the unique least element ($P$ is rooted), and $\overline{R}(P) = \overline{R}$.

### 3.2. Integrality-gap obstruction for $N \ge 3$ and $N = \infty$

Suppose $P$ is a wupho poset of quasi-rank $N \in \{3, 4, \dots\} \cup \{\infty\}$ that is either rooted or ranked, and suppose $\overline{r}_{n,k} = \overline{r}_{n,k+1} =: m$ for some integers $1 \le k < n - 1$ with $n \le N$. Note that $\overline{r}_{j,i}(P) \ge 1$ for all $0 \le i \le j \le N$ (since $P_j \neq \emptyset$, any $z \in P_j$ has a chain $w_0 < \dots < w_j = z$ of length $j$ with $\rho(w_i) = i$, giving $w_i \in P_i$ with $w_i \le z$, hence $\overline{r}_{j,i}(P) \ge 1$). Pick $x_0 \in P_0$ and define $A_j := \{u \in P_j : x_0 < u\}$ for each $j \ge 1$, so $|A_j| = \overline{r}_{j,0}$. For any $u \in P$ and $r > \rho(u)$, write $U_r(u) := \{v \in P_r : u < v\}$. By transitivity, $U_r(u) \subseteq A_r$ whenever $u \in A_j$ and $r > j$.

**Claim 1.** *Every $w \in A_n$ lies in $U_n(y)$ for some $y \in A_k$.*
*Proof.* If $P$ is rooted, then $A_j = P_j$ for all $j \ge 1$; since $\rho(w) = n$, any chain $w_0 < w_1 < \dots < w_n = w$ of length $n$ satisfies $\rho(w_i) = i$ for all $i$, so $w_k \in P_k = A_k$ satisfies $w \in U_n(w_k)$. If $P$ is ranked (and locally finite), then since $x_0 < w$ there is a saturated chain of cover relations $x_0 = u_0 \lessdot u_1 \lessdot \dots \lessdot u_t = w$; each cover increases $\rho$ by $1$, so $t = n$, $\rho(u_i) = i$, and $u_k \in A_k$ satisfies $w \in U_n(u_k)$. $\blacksquare$

Now consider the bipartite comparison graph $B$ with vertex bipartition $(A_k, A_{k+1})$ and an edge between $y \in A_k$ and $z \in A_{k+1}$ whenever $y < z$.
- Every $y \in A_k$ has degree $|U_{k+1}(y)| = \overline{r}_{k+1,k}$ in $B$ (since $U_{k+1}(y) \subseteq A_{k+1}$).
- Let $C_1, \dots, C_s$ be the connected components of $B$ that contain at least one vertex of $A_k$. Each $C_i$ contains some $y_i \in A_k$, and hence contains all $\overline{r}_{k+1,k}$ neighbors of $y_i$ in $A_{k+1}$. Since $C_1 \cap A_{k+1}, \dots, C_s \cap A_{k+1}$ are pairwise disjoint subsets of $A_{k+1}$, we have
$$
s \cdot \overline{r}_{k+1,k} \le \sum_{i=1}^s |C_i \cap A_{k+1}| \le |A_{k+1}| = \overline{r}_{k+1,0},
$$
and therefore $s \le \lfloor \overline{r}_{k+1,0} / \overline{r}_{k+1,k} \rfloor$.
- Whenever $y \in A_k$ and $z \in A_{k+1}$ are adjacent in $B$ (so $y < z$), transitivity gives $U_n(z) \subseteq U_n(y)$. Since $|U_n(z)| = \overline{r}_{n,k+1} = m = \overline{r}_{n,k} = |U_n(y)|$, we obtain $U_n(z) = U_n(y)$. By induction along paths in $B$, the $m$-element set $U_n(u)$ is constant for all vertices $u \in C_i$, equal to a single $m$-element set $W_i \subseteq A_n$.

Combining Claim 1 with $A_k = \bigcup_{i=1}^s (C_i \cap A_k)$ gives $A_n = \bigcup_{y \in A_k} U_n(y) = \bigcup_{i=1}^s W_i$, so
$$
\overline{r}_{n,0} = |A_n| \le \sum_{i=1}^s |W_i| = s \cdot m \le \left\lfloor \frac{\overline{r}_{k+1,0}}{\overline{r}_{k+1,k}} \right\rfloor \overline{r}_{n,k}.
$$

### 3.3. Planar-network proof of the 5-parameter $\mathrm{TN}$ counterexample family

Let $(a, b, c, m, d)$ satisfy the hypotheses of Theorem 2(3): $a \ge 2$, $c \ge 2$, $c < b < ac$, $c \nmid b$, $m \ge 2$, and
$$
\max\!\left(\left\lfloor \frac{b}{c} \right\rfloor m + 1,\; (b + a - ac)m\right) \le d \le \left\lfloor \frac{bm}{c} \right\rfloor.
$$
Notice that for any $(a, b, c)$ with $a \ge 2$, $c \ge 2$, $c < b < ac$, and $c \nmid b$, writing $b = qc + r$ ($q = \lfloor b/c \rfloor \ge 1$, $1 \le r \le c - 1$), we have
$$
\frac{bm}{c} - (b + a - ac)m = \frac{(c - 1)(ac - b)}{c}\,m > 0
$$
for every $m \ge 1$; since $(b + a - ac)m$ is an integer, $(b + a - ac)m \le \lfloor bm/c \rfloor$ holds automatically for all $m \ge 1$. Moreover, $\lfloor bm/c \rfloor = qm + \lfloor rm/c \rfloor \ge qm + 1$ for every $m \ge \lceil c/r \rceil$, so every $m \ge \max(2, \lceil c/r \rceil)$ admits valid integers $d$, and every such triple $(a, b, c)$ yields infinitely many valid pairs $(m, d)$.

Recall the directed planar network $\Gamma_\infty(\lambda)$ of `[BML26, Section 2]` on vertex set $\{(i, j) \in \mathbb{N}^2 : 0 \le j \le i\}$, with horizontal edges $(i, j) \to (i, j+1)$ of weight $1$ and vertical edges $(i+1, j) \to (i, j)$ of weight $\lambda_{i,j} \ge 0$. Define the edge weights:
$$
\lambda_{0,0} = a, \qquad \lambda_{1,0} = \frac{b}{a}, \qquad \lambda_{1,1} = \frac{ac - b}{a},
$$
$$
\lambda_{2,0} = \frac{d}{b}, \qquad \lambda_{2,1} = \frac{a(bm - cd)}{b(ac - b)}, \qquad \lambda_{2,2} = \frac{(ac - a - b)m + d}{ac - b},
$$
and for all $i \ge 3$:
$$
\lambda_{i,0} = 1, \qquad \lambda_{i,j} = 0 \quad (1 \le j \le i).
$$
Since $a, b > 0$, $ac - b > 0$, $d > 0$, $bm - cd \ge 0$, and $(ac - a - b)m + d \ge 0$, every weight $\lambda_{i,j}$ is nonnegative. Let $r_{n,k}(\Gamma_\infty, \lambda)$ be the weighted sum of all directed paths in $\Gamma_\infty$ from $(n, 0)$ to $(k, k)$. Direct path enumeration gives:
- $r_{0,0} = 1$; $r_{1,0} = \lambda_{0,0} = a$, $r_{1,1} = 1$;
- $r_{2,0} = \lambda_{1,0}\lambda_{0,0} = b$; $r_{2,1} = \lambda_{1,0} + \lambda_{1,1} = c$; $r_{2,2} = 1$;
- $r_{3,0} = \lambda_{2,0}\lambda_{1,0}\lambda_{0,0} = d$;
- $r_{3,1} = \lambda_{2,0}(\lambda_{1,0} + \lambda_{1,1}) + \lambda_{2,1}\lambda_{1,1} = c \cdot \frac{d}{b} + \frac{a(bm - cd)}{b(ac - b)} \cdot \frac{ac - b}{a} = \frac{cd + bm - cd}{b} = m$;
- $r_{3,2} = \lambda_{2,0} + \lambda_{2,1} + \lambda_{2,2} = \frac{d(ac - b) + a(bm - cd) + b((ac - a - b)m + d)}{b(ac - b)} = \frac{b(ac - b)m}{b(ac - b)} = m$; $r_{3,3} = 1$;
- For $n \ge 4$: because $\lambda_{i,j} = 0$ for all $i \ge 3$ and $1 \le j \le i$, any path of nonzero weight from $(n, 0)$ to $(k, k)$ with $0 \le k \le 2$ must travel vertically from $(n, 0)$ to $(3, 0)$ along $j = 0$ (weight $1$) and then from $(3, 0)$ to $(k, k)$, giving $r_{n,k} = r_{3,k}$; any path of nonzero weight from $(n, 0)$ to $(k, k)$ with $3 \le k \le n$ must travel vertically from $(n, 0)$ to $(k, 0)$ along $j = 0$ (weight $1$) and then horizontally to $(k, k)$ (weight $1$), giving $r_{n,k} = 1$.

Hence $(r_{n,k}(\Gamma_\infty, \lambda))_{n,k=0}^\infty = \overline{R}^{(\infty)}(a, b, c, m, d)$. Because $\Gamma_\infty(\lambda)$ is a planar acyclic directed network with nonnegative edge weights (with sources $(n, 0)$ and sinks $(k, k)$ ordered consistently along the boundary), the Lindström–Gessel–Viennot lemma (`[Lin73]`, `[GV85]`, `[BML26, Section 2]`) implies that every minor of $\overline{R}^{(\infty)}(a, b, c, m, d)$ is nonnegative; hence $\overline{R}^{(\infty)}(a, b, c, m, d)$ and every finite prefix $(N \ge 3)$ are totally nonnegative. Row-monotonicity holds because $a \ge 2 > 1$, $b > c \ge 2 > 1$, and $d \ge \lfloor b/c \rfloor m + 1 > m \ge 2 > 1$ (since $b > c \implies \lfloor b/c \rfloor \ge 1$). Finally, taking $k = 1, n = 3$ in Theorem 2(2), any rooted or ranked wupho realization would require $d = \overline{r}_{3,0} \le \lfloor \overline{r}_{2,0}/\overline{r}_{2,1} \rfloor \overline{r}_{3,1} = \lfloor b/c \rfloor m$, contradicting $d \ge \lfloor b/c \rfloor m + 1$. This completes the proof of Theorem 2. $\square$

*Remark.* Even though $\overline{R}_{\min} = \overline{R}^{(3)}(2,3,2,2,3)$ admits no rooted or ranked wupho realization, Theorem 1 realizes it by a finite unrooted poset of size $48$; in fact, there is a compact $13$-element unrooted realization with level sizes $(|P_0|, |P_1|, |P_2|, |P_3|) = (2, 4, 4, 3)$ (verified in `src/verify_wupho_partition_posets.py`, Check 1), and attaching an infinite chain above each of the three rank-$3$ elements realizes the full infinite matrix $\overline{R}_{\min}^{(\infty)}$ by an unrooted, non-ranked infinite wupho poset.

---

## 4. Proof of Theorem 3: Ratio-Boundedness at $N = \infty$

Let $P$ be an infinite wupho poset of quasi-rank $\infty$ with finite rank levels $P_k$ ($|P_k| < \infty$ for all $k \ge 0$). Fix $k \ge 0$ and any $n \ge k$.
- Pick any $x_0 \in P_0$. Since $\{z \in P_n : x_0 \le z\} \subseteq P_n$, we have $\overline{r}_{n,0}(P) \le |P_n|$.
- Every element $z \in P_n$ has $\rho(z) = n$, so there exists a chain $w_0 < w_1 < \dots < w_n = z$ in $P$ with $\rho(w_i) = i$ for all $0 \le i \le n$. In particular $w_k \in P_k$ satisfies $w_k \le z$, whence $P_n = \bigcup_{y \in P_k} \{z \in P_n : y \le z\}$. Taking cardinalities gives
$$
|P_n| \le \sum_{y \in P_k} |\{z \in P_n : y \le z\}| = |P_k| \cdot \overline{r}_{n,k}(P).
$$
Combining the two inequalities and noting $\overline{r}_{n,k}(P) \ge 1$ (since $P_n \neq \emptyset$, any $z \in P_n$ yields $w_k \in P_k$ with $w_k \le z$) gives
$$
\frac{\overline{r}_{n,0}(P)}{\overline{r}_{n,k}(P)} \le |P_k| \qquad \text{for all } n \ge k,
$$
proving $\sup_{n \ge k} (\overline{r}_{n,0}(P)/\overline{r}_{n,k}(P)) \le |P_k| < \infty$.

For the row-decreasing lower unitriangular matrix with $\overline{r}_{n,0} = n + 1$ and $\overline{r}_{n,k} = 1$ ($1 \le k \le n$), every finite prefix $N \in \mathbb{N}$ is realized by a finite wupho poset by Theorem 1, whereas at $N = \infty$ we have $\overline{r}_{n,0}/\overline{r}_{n,1} = n + 1 \to \infty$, so no infinite wupho poset realizes it.

Finally, if $\overline{R} = (\overline{r}_{n,k})_{n,k=0}^\infty$ is lower unitriangular, totally nonnegative, and has positive entries on and below the diagonal, then $\overline{r}_{n,0}/\overline{r}_{n,k} \le \overline{r}_{k,0}$ holds trivially with equality when $k = 0$ (both sides equal $1$) or $k = n$ (both sides equal $\overline{r}_{n,0}$), while for every $0 < k < n$ the $2 \times 2$ minor on rows $(k, n)$ and columns $(0, k)$ gives
$$
\det \begin{pmatrix} \overline{r}_{k,0} & \overline{r}_{k,k} \\ \overline{r}_{n,0} & \overline{r}_{n,k} \end{pmatrix} = \overline{r}_{k,0}\overline{r}_{n,k} - \overline{r}_{n,0} \ge 0 \implies \frac{\overline{r}_{n,0}}{\overline{r}_{n,k}} \le \overline{r}_{k,0}. \qquad \square
$$

---

## 5. Proof of Theorem 4: C-Shellable Partition Posets With Negative $h$-Vectors

### 5.1. Proof of Theorem 4(1): The universal gluing construction $Q(G; M)$

Let $n \ge 1$, let $G = ([n+1], E)$ be a simple graph with $E \neq \emptyset$, and let $M \ge 1$. Inside the dual partition lattice $\Pi'_{n+1}$ (of rank $n$, with least element $\hat{0} = \{[n+1]\}$ and greatest element $\hat{1} = \{\{1\}, \dots, \{n+1\}\}$), each edge $e = \{u, v\} \in E$ determines the coatom $\pi_e \in \Pi'_{n+1}$ of rank $n - 1$ whose blocks are $\{u, v\}$ and the $n - 1$ singletons $\{w\}$ ($w \notin e$). Define the lower order ideal (down-set)
$$
H(G) := \bigcup_{e \in E} \langle \pi_e \rangle \subset \Pi'_{n+1}.
$$
Note that $\pi \in H(G)$ if and only if some block of $\pi$ contains both endpoints of an edge $e \in E$; equivalently, $\Pi'_{n+1} \setminus H(G)$ consists precisely of the partitions of $[n+1]$ into independent sets of $G$. Since $E \neq \emptyset$, we have $\hat{0} \in H(G)$ and $\hat{1} \notin H(G)$.

Define the set
$$
Q(G; M) := H(G) \;\sqcup\; \bigsqcup_{j=0}^M \bigl((\Pi'_{n+1} \setminus H(G)) \times \{j\}\bigr),
$$
with partial order $\le$ inherited as follows:
- for $h, h' \in H(G)$: $h \le h'$ iff $h \le_{\Pi'_{n+1}} h'$;
- for $h \in H(G)$ and $(x, j) \in (\Pi'_{n+1} \setminus H(G)) \times \{j\}$: $h < (x, j)$ iff $h <_{\Pi'_{n+1}} x$ (and never $(x, j) \le h$);
- for $(x, j)$ and $(x', j')$: $(x, j) \le (x', j')$ iff $j = j'$ and $x \le_{\Pi'_{n+1}} x'$.

We verify every axiom in `[BML26, Definitions 6.1, 6.9 and Section 9]`:

1. *Poset axioms and least element.* Reflexivity and antisymmetry are immediate. For transitivity, the only cross-type chains are $h_1 \le h_2 < (x, j)$ (giving $h_1 \le_{\Pi'} h_2 <_{\Pi'} x \implies h_1 < (x, j)$) and $h < (x, j) \le (x', j')$ (forcing $j = j'$ and $h <_{\Pi'} x \le_{\Pi'} x' \implies h < (x', j')$); no element of the form $(x, j)$ can lie below any $h \in H(G)$ because $H(G)$ is a lower order ideal of $\Pi'_{n+1}$. Since $\hat{0} \in H(G)$ satisfies $\hat{0} \le_{\Pi'} x$ for all $x \in \Pi'_{n+1}$, $\hat{0}$ is the unique least element of $Q(G; M)$.

2. *Partition poset ($\Pi'$-poset).* Let $u \in Q(G; M)$.
   - If $u \in H(G)$, then no $(x, j)$ lies below $u$, so $\langle u \rangle_{Q(G;M)} = \{h \in H(G) : h \le_{\Pi'} u\} = \langle u \rangle_{\Pi'_{n+1}}$ (since $H(G)$ is a lower order ideal of $\Pi'_{n+1}$).
   - If $u = (x, j)$ with $x \in \Pi'_{n+1} \setminus H(G)$, then $\langle u \rangle_{Q(G;M)} = (H(G) \cap \langle x \rangle_{\Pi'_{n+1}}) \sqcup ((\langle x \rangle_{\Pi'_{n+1}} \setminus H(G)) \times \{j\})$, and the projection $h \mapsto h$, $(z, j) \mapsto z$ is an order isomorphism $\langle u \rangle_{Q(G;M)} \xrightarrow{\sim} \langle x \rangle_{\Pi'_{n+1}}$.

   For every $x \in \Pi'_{n+1}$ with $m + 1$ blocks, $\langle x \rangle_{\Pi'_{n+1}} \cong \Pi'_{m+1} \cong \langle y \rangle_{\Pi'}$ for any $(m+1)$-block partition $y \in \Pi'$. Thus $Q(G; M)$ is rank uniform of rank $n$ and is a $\Pi'$-poset (partition poset) in the exact sense of `[BML26, Definition 6.1 and Section 9]`.

3. *Purity and C-shellability.* Every $h \in H(G)$ satisfies $h < (\hat{1}, 0)$, and every $(x, j)$ satisfies $(x, j) \le (\hat{1}, j)$, so the facets (maximal elements) of $Q(G; M)$ are precisely $y_j := (\hat{1}, j)$ for $j = 0, 1, \dots, M$, each of rank $n$. Thus $Q(G; M)$ is pure of rank $n$. Consider the facet ordering $y_0, y_1, \dots, y_M$.
   - For **(S1)**: for every $j \in \{1, \dots, M\}$, $\langle y_j \rangle \cap \langle y_i \rangle = H(G)$ for all $i < j$, so
     $$
     H_j = \langle y_j \rangle \cap \bigcup_{i < j} \langle y_i \rangle = H(G) = \bigcup_{e \in E} \langle \pi_e \rangle,
     $$
     whose maximal elements are $\{\pi_e : e \in E\}$, each of rank $n - 1$. Hence $H_j$ is pure of rank $n - 1$.
   - For **(S2)**: for every $j \in \{0, \dots, M\}$, $[\hat{0}, y_j) \cong \Pi'_{n+1} \setminus \{\hat{1}\}$. Because every finite dual partition lattice $\Pi'_{m+1}$ is lower semimodular, if $a, b$ are distinct coatoms of $\Pi'_{m+1}$ then $a \vee b = \hat{1}$ covers both $a$ and $b$, so $a \wedge b$ is covered by both $a$ and $b$ and has rank $m - 2$. By induction on $m$, *every* total ordering of the coatoms of $\Pi'_{m+1}$ is a C-shelling of $[\hat{0}, \hat{1})$ (`[BML26, Remark 6.11]`; equivalently a recursive atom ordering of the dual geometric lattice `[BW83, Theorem 3.2]`). Choosing an ordering of the coatoms of $\Pi'_{n+1}$ in which $\{\pi_e : e \in E\}$ appear first establishes **(S2)**. Hence $Q(G; M)$ is C-shellable.

4. *Exact $h$-vector.* The elements of $Q(G; M)$ partition into $\langle y_0 \rangle \cong \Pi'_{n+1}$ together with $M$ disjoint copies of $\Pi'_{n+1} \setminus H(G)$. Since an element $\pi \in \Pi'_{n+1} \setminus H(G)$ of rank $k$ is a partition of $[n+1]$ into $k + 1$ independent sets of $G$, the number of such elements of rank $k$ is $S_G(k + 1)$. Therefore
$$
f_{Q(G;M)}(t) = \sum_{k=0}^n S(n+1, k+1)\,t^k + M \sum_{k=0}^n S_G(k+1)\,t^k = R_{n,0}(t) + M \cdot \frac{\sigma_G(t)}{t}.
$$
Expanding $\chi_G(t) = \sum_{k=0}^n c_k(G)\,t^{n-k}(t)_{k+1}$ and applying $t^{-1}\mathcal{S}$ gives
$$
\frac{\sigma_G(t)}{t} = \frac{\mathcal{S}(\chi_G(t))}{t} = \sum_{k=0}^n c_k(G)\,R_{n,k}(t),
$$
since $R_{n,k}(t) = \mathcal{S}(t^{n-k}(t)_{k+1})/t$ (`[BML26, Theorem 9.1]`). Because $E \neq \emptyset$, evaluating $\chi_G(t)$ at $t = 1$ gives $0 = \chi_G(1) = c_0(G) \cdot 1^{n} (1)_1 + \sum_{k=1}^n c_k(G) \cdot 0 = c_0(G)$, so $c_0(G) = 0$. Since $\{R_{n,k}(t)\}_{k=0}^n$ is a basis of $\mathbb{R}_n[t]$ (each $R_{n,k}(t)$ has lowest-degree term $t^k$ with positive coefficient $(k+1)^{n-k}$), it follows that
$$
h_0\bigl(Q(G; M)\bigr) = 1, \qquad h_k\bigl(Q(G; M)\bigr) = M \cdot c_k(G) \quad (1 \le k \le n). \qquad \square
$$

### 5.2. Proof of Theorem 4(2): Closed-form $c_2(G)$, exact $3 \times 3$ minor, and all ranks $n \ge 13$

Let $G$ be a simple graph on $N = n + 1 \ge 3$ vertices with $E(G) \neq \emptyset$. Compare the coefficients of $t^0, t^1, t^2$ in $\sigma_G(t)/t = \sum_{k=0}^n c_k(G)\,R_{n,k}(t)$. Recall $R_{n,k}(t) = \sigma_{B_{n+1,k+1}}(t)/t$, where $B_{n+1,k+1}$ is a clique $K_{k+1}$ plus $n - k$ isolated vertices:
- For $k \ge 3$, $B_{n+1,k+1}$ contains $K_4$, so $S_{B_{n+1,k+1}}(j) = 0$ for $j \in \{1, 2, 3\}$; hence $R_{n,k}(t)$ is divisible by $t^3$.
- For $k = 0$, $c_0(G) = 0$.
- For $k = 1$, $B_{n+1,2}$ has a single edge $\{1, 2\}$, so $S_{B_{n+1,2}}(j) = S(N, j) - S(N - 1, j)$:
  - $S_{B_{n+1,2}}(2) = (2^{N-1} - 1) - (2^{N-2} - 1) = 2^{N-2}$;
  - $S_{B_{n+1,2}}(3) = S(N, 3) - S(N - 1, 3) = 2 S(N - 1, 3) + S(N - 1, 2) = (3^{N-2} - 2^{N-1} + 1) + (2^{N-2} - 1) = 3^{N-2} - 2^{N-2}$.
- For $k = 2$, $B_{n+1,3}$ has a triangle on $\{1, 2, 3\}$ and $N - 3$ isolated vertices, so $S_{B_{n+1,3}}(2) = 0$ and $S_{B_{n+1,3}}(3) = 3^{N-3}$ (vertices $1, 2, 3$ must occupy the three distinct blocks, and each of the remaining $N - 3$ vertices chooses any of the $3$ blocks).

Equating coefficients of $t^1$ and $t^2$ gives
$$
2^{N-2} c_1(G) = S_G(2), \qquad (3^{N-2} - 2^{N-2}) c_1(G) + 3^{N-3} c_2(G) = S_G(3).
$$
Solving yields
$$
c_1(G) = \frac{S_G(2)}{2^{N-2}}, \qquad c_2(G) = \frac{2^{N-2}\bigl(S_G(3) + S_G(2)\bigr) - 3^{N-2} S_G(2)}{2^{N-2}\cdot 3^{N-3}}.
$$
Since $E(G) \neq \emptyset$, we have $S_G(1) = 0$, so $\chi_G(2) = 2 S_G(2)$ and $\chi_G(3) = 6 S_G(2) + 6 S_G(3)$, yielding the equivalent chromatic form
$$
c_2(G) = \frac{\chi_G(3)}{2 \cdot 3^{N-2}} - \frac{3\,\chi_G(2)}{2^{N-1}}.
$$

Next, compute the $3 \times 3$ contiguous minor $\Delta_{\{n-1, n, n+1\},\,\{0, 1, 2\}}(R(\widehat{Q(G;M)}))$. In $R(\widehat{Q(G;M)})$, rows $n - 1$ and $n$ have entries $(S(N-1, k+1))$ and $(S(N, k+1))$, while row $n + 1$ has entries $f_k(Q(G;M)) = S(N, k+1) + M S_G(k+1)$. Subtracting row $n$ from row $n + 1$, and then subtracting row $n - 1$ from row $n$ (using $S(m, 1) = 1$ and $S_G(1) = 0$), gives
$$
\begin{aligned}
\Delta_{\{n-1, n, n+1\},\,\{0, 1, 2\}}\!\bigl(R(\widehat{Q(G; M)})\bigr)
&= \det \begin{pmatrix}
1 & S(N-1, 2) & S(N-1, 3) \\
0 & 2^{N-2} & 3^{N-2} - 2^{N-2} \\
0 & M S_G(2) & M S_G(3)
\end{pmatrix} \\
&= M \cdot \Bigl(2^{N-2} S_G(3) - (3^{N-2} - 2^{N-2}) S_G(2)\Bigr) = M \cdot 2^{N-2}\cdot 3^{N-3}\cdot c_2(G).
\end{aligned}
$$

Now specialize to $G = K_{a, b}$ ($a, b \ge 1$, $N = a + b$, $n = N - 1$). Every independent set of $K_{a,b}$ is contained entirely in one part, so $S_{K_{a,b}}(2) = 1$ and $S_{K_{a,b}}(3) = S(a, 1) S(b, 2) + S(a, 2) S(b, 1) = 2^{a-1} + 2^{b-1} - 2$. Hence
$$
c_2(K_{a, b}) = \frac{2^{a+b-2}(2^{a-1} + 2^{b-1} - 1) - 3^{a+b-2}}{2^{a+b-2}\cdot 3^{a+b-3}}.
$$
- For $a = b = 7$ ($N = 14$, $n = 13$): $S_{K_{7,7}}(2) = 1$, $S_{K_{7,7}}(3) = 126$, $2^{12}(127) - 3^{12} = 520192 - 531441 = -11249$, and $2^{12} \cdot 3^{11} = 4096 \cdot 177147 = 725594112$. Thus $h_2(Q(K_{7,7}; 1)) = -11249/725594112 < 0$, and $\Delta_{\{12,13,14\},\{0,1,2\}}(R(\widehat{Q(K_{7,7}; 1)})) = -11249 < 0$.
- For all $a \ge 7$ with $b \in \{a, a + 1\}$, write $N = a + b$ and $X(a, b) := 2^{a-1} + 2^{b-1}$. We prove the stronger inequality $X(a, b) < (3/2)^{N - 2}$ by induction on $a \ge 7$:
  - Base cases ($a = 7$): for $(a, b) = (7, 7)$ ($N = 14$), $2^{12} \cdot X(7, 7) = 4096 \cdot 128 = 524288 < 531441 = 3^{12}$; for $(a, b) = (7, 8)$ ($N = 15$), $2^{13} \cdot X(7, 8) = 8192 \cdot 192 = 1572864 < 1594323 = 3^{13}$.
  - Inductive step ($a \to a + 1$): incrementing $(a, b) \mapsto (a + 1, b + 1)$ multiplies $X(a, b)$ by $2$ while multiplying $(3/2)^{a + b - 2}$ by $(3/2)^2 = 9/4 > 2$. Hence $2^{a-1} + 2^{b-1} - 1 < X(a, b) < (3/2)^{a + b - 2}$ for every $a \ge 7$ and $b \in \{a, a + 1\}$. Therefore $h_2(Q(K_{a,a}; M)) < 0$ (odd ranks $n = 2a - 1 \ge 13$) and $h_2(Q(K_{a,a+1}; M)) < 0$ (even ranks $n = 2a \ge 14$), covering every rank $n \ge 13$. $\square$

### 5.3. Proof of Theorem 4(3): Exact sharpness at $N \le 13$ and classification at $N = 14$

Let $G$ be any simple graph on $N \ge 3$ vertices. If $E(G) = \emptyset$, then $c_2(G) = 0$. If $G$ is non-bipartite, then $S_G(2) = 0$, so $c_2(G) = S_G(3)/3^{N-3} \ge 0$. Thus assume $G$ is bipartite with $E(G) \neq \emptyset$, so $\chi_G(2) > 0$. By the chromatic formula in Theorem 4(2),
$$
c_2(G) < 0 \iff \Phi(G) := \frac{\chi_G(3)}{\chi_G(2)} \left(\frac{2}{3}\right)^N < \frac{4}{3}.
$$
Decompose $G = G_1 \sqcup \dots \sqcup G_r$ into connected components with $|V(G_i)| = n_i$ ($\sum_{i=1}^r n_i = N$). Since $\chi_G(t) = \prod_{i=1}^r \chi_{G_i}(t)$, we have $\Phi(G) = \prod_{i=1}^r \Phi(G_i)$.
- For an isolated vertex $K_1$, $\Phi(K_1) = \frac{3}{2} \cdot \frac{2}{3} = 1$.
- For a connected bipartite component $G_i$ with bipartition sizes $a_i, b_i \ge 1$ ($a_i + b_i = n_i \ge 2$), we have $\chi_{G_i}(2) = 2$ and $G_i \subseteq K_{a_i,b_i}$, so $\chi_{G_i}(3) \ge \chi_{K_{a_i,b_i}}(3) = 6(2^{a_i - 1} + 2^{b_i - 1} - 1)$. Hence
$$
\Phi(G_i) \ge \phi(a_i, b_i) := 3(2^{a_i - 1} + 2^{b_i - 1} - 1)\left(\frac{2}{3}\right)^{a_i + b_i}.
$$
For fixed $n_i = a_i + b_i \ge 2$, strict convexity of $x \mapsto 2^{x-1}$ implies that $\phi(a_i, b_i)$ is minimized at $\{a_i, b_i\} = \{\lfloor n_i/2 \rfloor, \lceil n_i/2 \rceil\}$. Direct exact integer evaluation of $9(2^{a-1} + 2^{b-1} - 1)2^{a+b} \ge 4 \cdot 3^{a+b}$ for all $2 \le n_i \le 13$ (verified in `src/verify_wupho_partition_posets.py`, Check 6) shows:
$$
\phi(1, 1) = \frac{4}{3}, \qquad \phi(\lfloor n_i/2 \rfloor, \lceil n_i/2 \rceil) \ge \frac{28672}{19683} > \frac{4}{3} \quad (3 \le n_i \le 13).
$$
(The minimum over $3 \le n_i \le 13$ occurs at $n_i = 12$, where $\phi(6, 6) = 3 \cdot 63 \cdot 2^{12} / 3^{12} = 28672/19683 \approx 1.4567$.)

Consequently, if every connected component of $G$ has order at most $13$, then since $E(G) \neq \emptyset$ at least one component has $2 \le n_i \le 13$, giving $\Phi(G) \ge \frac{4}{3} \cdot 1^{r-1} = \frac{4}{3}$ and hence $c_2(G) \ge 0$. In particular, **no simple graph on $3 \le N \le 13$ vertices has $c_2(G) < 0$**.

Now suppose $N = 14$ and $c_2(G) < 0$. By the previous paragraph, $G$ cannot have all components of order $\le 13$, so $G$ must be connected bipartite with bipartition $(A, B)$, $|A| = a \le b = |B|$, $a + b = 14$. If $a \le 6$, then $2^{a-1} + 2^{b-1} - 1 \ge 2^5 + 2^7 - 1 = 159$, whereas $3^{12}/2^{12} = 531441/4096 < 130 < 159$, so $c_2(G) > 0$. Thus $a = b = 7$ and $G = K_{7,7} - F$ for some edge subset $F \subseteq E(K_{7,7})$. Since $S_G(2) = 1$,
$$
c_2(G) < 0 \iff 2^{12}(S_G(3) + 1) < 3^{12} \iff S_G(3) \le \left\lfloor \frac{531441}{4096} \right\rfloor - 1 = 128.
$$
Every $3$-block partition of $K_{7,7}$ into independent sets ($126$ of them) remains valid for $G$. In addition, for each missing edge $e = \{u, v\} \in F$ ($u \in A, v \in B$), the $3$-block partition $\{\{u, v\},\, A \setminus \{u\},\, B \setminus \{v\}\}$ has no edges of $G$ inside any block and is uniquely determined by $e$, so $S_G(3) \ge 126 + |F|$. Therefore $|F| \le 2$. Inspecting all isomorphism types of $F \subseteq E(K_{7,7})$ with $|F| \le 2$:
- $|F| = 0$ ($K_{7,7}$): $S_G(3) = 126 \le 128$, $c_2 = -11249/725594112 < 0$.
- $|F| = 1$ ($K_{7,7} - e$, $F = \{uv\}$): any mixed block $C$ meeting both $A$ and $B$ must have $(C \cap A) \times (C \cap B) \subseteq F$, forcing $C = \{u, v\}$; the remaining $K_{6,6}$ has a unique $2$-block partition, so $S_G(3) = 126 + 1 = 127 \le 128$, $c_2 = -7153/725594112 < 0$.
- $|F| = 2$ with $F = P_3 = \{u v_1, u v_2\}$ (incident edges): besides the two partitions $\{\{u, v_i\}, A \setminus \{u\}, B \setminus \{v_i\}\}$, the $3$-block partition $\{\{u, v_1, v_2\}, A \setminus \{u\}, B \setminus \{v_1, v_2\}\}$ is also valid, so $S_G(3) = 126 + 3 = 129 > 128$ and $c_2 = 1039/725594112 > 0$.
- $|F| = 2$ with $F = 2K_2 = \{u_1 v_1, u_2 v_2\}$ (disjoint edges): any mixed block must equal $\{u_1, v_1\}$ or $\{u_2, v_2\}$, and both cannot simultaneously appear in a $3$-block partition because $(A \setminus \{u_1, u_2\}) \cup (B \setminus \{v_1, v_2\})$ spans $K_{5,5} \subseteq G$. Thus $S_G(3) = 126 + 2 = 128 \le 128$, $c_2 = -3057/725594112 < 0$.

Hence $K_{7,7}$, $K_{7,7} - e$, and $K_{7,7} - 2K_2$ are the exact three isomorphism classes of $14$-vertex graphs with $c_2(G) < 0$. $\square$

### 5.4. Proof of Theorem 4(4): Exact Sturm certification of real-rootedness

For $Q = Q(K_{7,7}; 1)$ of rank $13$, `[BML26, Section 6]` expresses the chain polynomial $c_Q(t) = \sum_C t^{|C|}$ as
$$
c_Q(t) = t^{-1}(1 + t)\,p_{14}(t) = (1 + t)\,p_Q(t), \qquad p_Q(t) := \sum_{k=0}^{13} f_k(Q)\,p_k(t),
$$
where $p_0(t) = 1$, $p_m(t) = t \sum_{k=0}^{m-1} S(m+1, k+1)\,p_k(t)$ ($1 \le m \le 13$), and $f_k(Q) = S(14, k+1) + S_{K_{7,7}}(k+1)$. In exact rational arithmetic (`src/verify_wupho_partition_posets.py`, Check 7), $p_Q(t)$ has degree $13$, $p_Q(-1) = -116914351 \neq 0$, $p_Q(0) = 1 \neq 0$, its Sturm sequence terminates at a nonzero constant (proving $p_Q$ is square-free), and its sign variations at $-1$ and $0$ are $V(-1) = 13$ and $V(0) = 0$. By Sturm's theorem, $p_Q(t)$ has $13$ distinct real roots strictly inside $(-1, 0)$, so $c_Q(t) = (1 + t)p_Q(t)$ has all $14$ roots simple, real, and in $[-1, 0)$. Likewise, $p_{\mathrm{lim}}(t) := \sum_{k=0}^{13} S_{K_{7,7}}(k+1)\,p_k(t) = t\,p_{\mathrm{lim}}^{\circ}(t)$ has degree-$12$ quotient $p_{\mathrm{lim}}^{\circ}(t)$ with $p_{\mathrm{lim}}^{\circ}(-1) = 116914351 \neq 0$, $p_{\mathrm{lim}}^{\circ}(0) = 769129 \neq 0$, square-free Sturm sequence, and $V(-1) = 12$, $V(0) = 0$, certifying $12$ simple real roots strictly in $(-1, 0)$. $\square$

*Remark on meet-semilattice partition posets.* When $|E(G)| \ge 2$, the glued poset $Q(G; M)$ is a genuine $\Pi'$-poset satisfying `[BML26, Definition 6.1 and Section 9]` verbatim, but it is not a meet-semilattice (since two facets share the non-principal ideal $H(G)$). Whether there exists a C-shellable *order ideal of a single dual partition lattice $\Pi'_M$* (which is automatically a meet-semilattice) whose $h$-vector has a negative entry remains an interesting open refinement.

---

## 6. Computational Verification

All exact finite claims, planar-network verifications, minor checks, graph classifications, and Sturm sequences are certified in zero-float exact integer arithmetic by `src/verify_wupho_partition_posets.py` (invoked through `./verify.sh` using only Python standard-library `itertools` and `sys`):

1. **Check 1 (Theorem 1):** Verifies all poset axioms, exact quasi-ranks via longest-chain DP, and exact wupho counts for the coordinate-product poset $P(\overline{R})$ across all $40$ monotone $3 \times 3$ matrices with $\overline{r}_{1,0}, \overline{r}_{2,0} \le 4$, four representative $4 \times 4$ and $5 \times 5$ TN and non-TN matrices (sizes $48, 180, 7, 99$), and the compact $13$-element unrooted realization of $\overline{R}_{\min}$.
2. **Check 2 (Theorem 2):** Verifies the rooted and ranked cyclic-window realization for all $175$ TN row-decreasing $3 \times 3$ matrices with $1 \le a, c \le 5$; exhaustively tests all $243$ candidate rooted configurations for $\overline{R}_{\min}$ confirming $0$ realizations; verifies all $3431$ minors of sizes $1$ through $7$ of $\overline{R}_{\min}^{(\infty)}[0..6, 0..6]$ are nonnegative via exact determinants; and certifies all $204$ tuples $(a, b, c, m, d)$ with $a, c \in \{2, 3, 4\}$, $c < b < ac$, $c \nmid b$, $m \in \{2, 3, 4, 5\}$, and valid $d$ against the planar network $\Gamma_6(\lambda)$.
3. **Check 3 (Theorem 3):** Verifies finite wupho realizations of prefixes $N = 1, 2, 3, 4$ (sizes $4, 15, 64, 325$) of $\overline{r}_{n,0} = n + 1$, $\overline{r}_{n,k} = 1$ ($1 \le k \le n$), computes the negative $2 \times 2$ minor $-1$ on rows $(1, 2)$ and columns $(0, 1)$ directly from the generated $N = 4$ prefix matrix, and checks the finite ratio identities $\overline{r}_{n,0} = (n + 1)\overline{r}_{n,1}$ for $1 \le n \le 4$ (while asymptotic unboundedness as $n \to \infty$ is established analytically in Section 4).
4. **Check 4 (Theorem 4(1)):** Explicitly constructs $Q(G; M)$ on actual set partitions for $(K_2 \sqcup K_1, M=2)$ ($|Q| = 11$), $(C_4, M=1)$ ($|Q| = 19$), and $(K_{2,3}, M=1)$ ($|Q| = 62$), verifying all poset axioms, unique least element, principal ideal order isomorphisms $\langle u \rangle \cong \Pi'_{\rho(u)+1}$, C-shelling condition `(S1)`, and exact $h$-vector reconstruction.
5. **Check 5 (Theorem 4(2)):** Computes the full $14$-entry rational $h$-vector of $Q(K_{7,7}; 1)$ by two independent methods confirming $h_2 = -11249/725594112$ (and $h_k \ge 0$ for $k \neq 2$); checks all $11025$ $2 \times 2$ minors of $R(\widehat{Q(K_{7,7}; 1)})$ are nonnegative and all $207025$ $3 \times 3$ minors have the unique negative entry $\Delta_{\{12,13,14\},\{0,1,2\}} = -11249$; and certifies negative $c_2(K_{a,b})$ for $K_{a,a}$ and $K_{a,a+1}$ across $7 \le a \le 15$ (ranks $13$ through $30$).
6. **Check 6 (Theorem 4(3)):** Checks all $48$ integer inequalities for $2 \le a + b \le 13$ and unbalanced $N = 14$ ($1 \le a \le 6$), and computes exact $\chi_G(3)$ and $S_G(3)$ for $K_{7,7}$, $K_{7,7} - e$, $K_{7,7} - 2K_2$, $K_{7,7} - P_3$, and $K_{7,7} - 3K_2$.
7. **Check 7 (Theorem 4(4)):** Certifies via exact rational Sturm sequences that $p_Q(t)$ has $13$ simple roots in $(-1, 0)$ (so $c_Q(t) = (1+t)p_Q(t)$ has all $14$ roots in $[-1, 0)$) and $p_{\mathrm{lim}}^{\circ}(t)$ has $12$ simple roots in $(-1, 0)$.

---

## References

- **`[BML26]`** Petter Brändén and Leonardo Saud Maia Leite, *Totally nonnegative matrices, chain enumeration and zeros of polynomials*, Advances in Mathematics **487** (2026), 110760, `doi:10.1016/j.aim.2025.110760`, `arXiv:2412.06595`.
- **`[BW83]`** A. Björner and M. L. Wachs, *On lexicographically shellable posets*, Transactions of the American Mathematical Society **277**(1) (1983), 323–341, `doi:10.1090/S0002-9947-1983-0690055-6`.
- **`[BW08]`** F. Brenti and V. Welker, *$f$-vectors of barycentric subdivisions*, Mathematische Zeitschrift **259**(4) (2008), 849–865, `doi:10.1007/s00209-007-0251-z`.
- **`[FPZ24]`** Z. Fu, Y. Peng, and Y. Zhang, *The monoid representation of upho posets and total positivity*, Séminaire Lotharingien de Combinatoire **91B** (2024), Art. 104, 12 pp.; full version `arXiv:2411.04123` (2024).
- **`[GV85]`** I. Gessel and G. Viennot, *Binomial determinants, paths, and hook length formulae*, Advances in Mathematics **58**(3) (1985), 300–321, `doi:10.1016/0001-8708(85)90121-5`.
- **`[Lin73]`** B. Lindström, *On the vector representations of induced matroids*, Bulletin of the London Mathematical Society **5**(1) (1973), 85–90, `doi:10.1112/blms/5.1.85`.
- **`[Sta24]`** R. P. Stanley, *Theorems and conjectures on some rational generating functions*, European Journal of Combinatorics **119** (2024), 103814, `doi:10.1016/j.ejc.2023.103814`.
