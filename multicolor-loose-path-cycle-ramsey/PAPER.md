# Uniformity-Independent Linear Bounds for Multicolor Ramsey Numbers of Loose Hypergraph Paths and Cycles

## Abstract

For integers $r \ge 3$, $\ell \ge 3$, and $k \ge 2$, let $C_\ell^r$ and $P_\ell^r$ denote the $r$-uniform loose cycle and loose path of length $\ell$ (each with $\ell$ edges and transversal number $\lceil \ell/2 \rceil = t + 1$, where $t := \lfloor (\ell - 1)/2 \rfloor$), and let $R_k(C_\ell^r)$ and $R_k(P_\ell^r)$ be their $k$-color Ramsey numbers. Every previously known general upper bound for $\ell \ge 4$—including the Turán-based bound $(1 + o(1)) r t k$ from `[FJS14, FJ14, KMV15]` and the iterative bound $(r - 1)\ell k$ of Dudek and Ruciński `[DR19]` (see Radziszowski `[Rad26, §7.2.2(c)]`)—grows linearly in the uniformity $r$, whereas the universal star-coloring lower bound $t(k - 1) + \ell(r - 1)$ has leading coefficient $t$ independent of $r$.

We prove the first uniformity-independent linear upper bounds for all lengths $\ell \ge 4$ across all uniformities $r \ge 3$ (for both loose paths and loose cycles), while also tightening the length-$3$ uniformity-independent constant for both $C_3^r$ and $P_3^r$:

1. **(Asymptotic factor-2 bound for large uniformity, Theorem 1.1).** For every $\ell \ge 3$ and every $\varepsilon > 0$, there exist $r_0(\ell, \varepsilon)$ and $k_0(r, \ell, \varepsilon)$ such that for all $r \ge r_0(\ell, \varepsilon)$ and $k \ge k_0(r, \ell, \varepsilon)$,
   $$R_k(C_\ell^r) \le (2 + \varepsilon)\left\lfloor \frac{\ell - 1}{2} \right\rfloor k \qquad \text{and} \qquad R_k(P_\ell^r) \le (2 + \varepsilon)\left\lfloor \frac{\ell - 1}{2} \right\rfloor k,$$
   matching the universal star-coloring lower bound within a factor of $2 + \varepsilon$. For $A \in \{3, 4, 5, 10\}$ and $3 \le \ell \le 10$, we give the exact minimal uniformities $r_0(\ell, A)$ at which our Master Inequality (M) holds (for example, $R_k(C_4^r), R_k(P_4^r) \le 3k$ for all $r \ge 98$).
2. **(Uniformity-independent bound across all $r \ge 3$, Theorem 1.2).** For every $\ell \ge 3$ and every $r \ge 3$, there exists $k_0(r, \ell)$ such that for all $k \ge k_0(r, \ell)$,
   $$R_k(C_\ell^r) \le A(\ell)\left\lfloor \frac{\ell - 1}{2} \right\rfloor k \qquad \text{and} \qquad R_k(P_\ell^r) \le A(\ell)\left\lfloor \frac{\ell - 1}{2} \right\rfloor k,$$
   where $A(\ell)$ depends **only on $\ell$** (independent of $r$) and satisfies $A(\ell) = (1 + o(1)) \log_2 \ell$ as $\ell \to \infty$. Explicitly,
   $$A(\ell) := \lceil \log_2 \ell \rceil + 4\bigl\lceil \log_2(\lceil \log_2 \ell \rceil + 32) \bigr\rceil + 11$$
   suffices for all $\ell \ge 3$ and $r \ge 3$. For small lengths $3 \le \ell \le 10$, exact rational optimization yields $R_k(C_3^r), R_k(P_3^r) \le 29k$, $R_k(C_4^r), R_k(P_4^r) \le 31k$, $R_k(C_5^r), R_k(P_5^r) \le 60k$, $R_k(C_6^r), R_k(P_6^r) \le 62k$, $R_k(C_7^r), R_k(P_7^r) \le 93k$, $R_k(C_8^r), R_k(P_8^r) \le 93k$, $R_k(C_9^r), R_k(P_9^r) \le 124k$, and $R_k(C_{10}^r), R_k(P_{10}^r) \le 128k$ uniformly for all $r \ge 3$ and $k \ge k_0(r, \ell)$.

Our proof for large uniformity is completely self-contained and avoids hypergraph Turán stability black boxes. It combines three ingredients: (i) a sharp $d$-fullness edge-subdivision lemma establishing the exact integer thresholds $d = (\ell - 1)(r - 1)$ for $C_\ell^r$ and $d = (\ell - 1)(r - 1) + 1$ for $P_\ell^r$ across all $\ell, r \ge 3$; (ii) a deterministic balanced $\ell$-partition shadow-lifting argument with link-core cycle closing; and (iii) a Turán-free multi-hub extraction theorem isolating at most $t = \lfloor (\ell - 1)/2 \rfloor$ high-degree hubs per color class via parity-split path/cycle embeddings. Eliminating the density and degree thresholds yields a single exact master inequality verified by an independent zero-float Python script.

---

## 1. Introduction and Main Results

Let $r \ge 3$ and $\ell \ge 3$ be integers. An $r$-uniform **loose path** $P_\ell^r$ of length $\ell$ is an $r$-graph consisting of $\ell$ edges $e_1, \dots, e_\ell$ on $\ell(r - 1) + 1$ vertices such that $|e_i \cap e_j| = 1$ if $|i - j| = 1$ and $e_i \cap e_j = \emptyset$ if $|i - j| \ge 2$. An $r$-uniform **loose cycle** $C_\ell^r$ of length $\ell$ is an $r$-graph consisting of $\ell$ edges $e_1, \dots, e_\ell$ on $\ell(r - 1)$ vertices such that $|e_i \cap e_j| = 1$ if $i - j \equiv \pm 1 \pmod{\ell}$ and $e_i \cap e_j = \emptyset$ otherwise. For any $r$-graph $F$ and integer $k \ge 2$, the **$k$-color Ramsey number** $R_k(F)$ is the smallest integer $N$ such that every $k$-coloring of the edges of the complete $r$-graph $K_N^{(r)}$ contains a monochromatic copy of $F$.

Throughout this paper, set
$$t := \left\lfloor \frac{\ell - 1}{2} \right\rfloor \ge 1, \qquad \tau := \left\lceil \frac{\ell}{2} \right\rceil = t + 1.$$
Because every vertex of $C_\ell^r$ or $P_\ell^r$ has degree at most $2$, every vertex cover (transversal) of $C_\ell^r$ or $P_\ell^r$ has size at least $\tau = t + 1$. This gives an immediate lower bound whose leading coefficient in $k$ is independent of the uniformity $r$:

**Proposition 1.1 (Universal star-coloring lower bound).** *For all $r \ge 3$, $\ell \ge 3$, and $k \ge 2$,*
$$R_k(C_\ell^r) \ge t(k - 1) + \ell(r - 1) \qquad \text{and} \qquad R_k(P_\ell^r) \ge t(k - 1) + \ell(r - 1) + 1.$$

*Proof.* Let $F \in \{C_\ell^r, P_\ell^r\}$ and $N = t(k - 1) + |V(F)| - 1$. Partition $[N]$ into $k - 1$ pairwise disjoint hub sets $S_1, \dots, S_{k - 1}$ of size $t$ each and a residual set $U$ of size $|V(F)| - 1$. Color each $e \in \binom{[N]}{r}$ by the smallest $c \in [k - 1]$ such that $e \cap S_c \ne \emptyset$, and by color $k$ if $e \subseteq U$. Each color class $c \in [k - 1]$ admits $S_c$ as a vertex cover of size $t < \tau(F)$, hence is $F$-free; color class $k$ is supported on $U$ of size $|V(F)| - 1$, hence is also $F$-free. $\square$

*(Remark: This matches the matching-transversal lower bound in Bal–DeBiasio–Lo `[BDL24, Prop. 2.1]` up to an additive $O_{r,\ell}(1)$ term, where the authors note that asymptotically determining multicolor Ramsey numbers of loose paths is wide open.)*

### Prior upper bounds

- **Length $\ell = 3$.** For $3$-uniform loose triangles and paths, Gyárfás and Raeisi `[GR12]` proved $R_k(C_3^3) \le 3k$ for $k \ge 3$ (with $R_2(C_3^3) = 7$), while Bohman and Zhu `[BZ23]` proved $R_k(P_3^3) < 1.531k$ for large $k$. For arbitrary uniformity $r \ge 3$, Łuczak, Polcyn, and Ruciński `[LPR18]` proved the first uniformity-independent bound for length-$3$ loose paths: $R_k(P_3^r) \le 250k$ for $k \ge k_0(r)$.
- **General length $\ell \ge 4$.** For two colors, Omidi and Shahsiah `[OS17]` determined the exact diagonal Ramsey numbers $R_2(C_\ell^r) = (r - 1)\ell + \lfloor (\ell - 1)/2 \rfloor$ for $\ell \ge 2$ and $r \ge 8$. For arbitrary $k$, the hypergraph Turán numbers of loose paths and loose cycles were determined for large $n$ by Füredi, Jiang, and Seiver `[FJS14]` ($P_\ell^r, r \ge 4$), Füredi and Jiang `[FJ14]` ($C_\ell^r, r \ge 5$), and Kostochka, Mubayi, and Verstraëte `[KMV15, Thm. 1.1]` (all $r \ge 3, \ell \ge 4$), showing that
  $$\mathrm{ex}_r(n, P_\ell^r) = (1 + o_{r,\ell}(1))\, t \binom{n - 1}{r - 1}, \qquad \mathrm{ex}_r(n, C_\ell^r) = (1 + o_{r,\ell}(1))\, t \binom{n - 1}{r - 1}. \tag{1.1}$$
  By the pigeonhole principle, (1.1) implies $R_k(P_\ell^r), R_k(C_\ell^r) \le (1 + o_{r,\ell}(1))\, r t k$ for large $k$. Dudek and Ruciński `[DR19, Thm. 1.1]` (see also `[Rad26, §7.2.2(c)]`) proved the explicit non-asymptotic bound $R_k(P_\ell^r) \le (r - 1)\ell k$ for all $r, k \ge 2$ and $\ell \ge 3$ (along with algorithmic bounds). For $3$-uniform loose paths only, an unrefereed preprint of Cao and Wang `[CW26]` reports $R_k(P_\ell^3) \le (\frac{2000}{1307} + o(1)) t k$ as $k \to \infty$. However, for every length $\ell \ge 4$, no uniformity-independent linear bound on $R_k(P_\ell^r)$ or $R_k(C_\ell^r)$ was previously known.

### Main theorems

**Theorem 1.1 (Asymptotic $(2 + \varepsilon)\lfloor (\ell - 1)/2 \rfloor k$ bound for large uniformity).** *For every integer $\ell \ge 3$ and every real $\varepsilon > 0$, there exist $r_0 = r_0(\ell, \varepsilon) \ge 6$ and $k_0 = k_0(r, \ell, \varepsilon)$ such that for all $r \ge r_0$ and all $k \ge k_0$,*
$$R_k(C_\ell^r) \le \left\lfloor (2 + \varepsilon)\left\lfloor \frac{\ell - 1}{2} \right\rfloor k \right\rfloor \qquad \text{and} \qquad R_k(P_\ell^r) \le \left\lfloor (2 + \varepsilon)\left\lfloor \frac{\ell - 1}{2} \right\rfloor k \right\rfloor.$$
*More explicitly, for any integer $\ell \ge 3$, real $A > 2$, and integer $r \ge 6$, if the Master Inequality*
$$6 \ell (\ell - 1) r^3 (r - 1)^2 < 2^{r - 3} (A - 1) t \left(1 - \frac{1}{A}\right)^{r - 1} \tag{M}$$
*holds, then $R_k(C_\ell^r), R_k(P_\ell^r) \le \lfloor A t k \rfloor$ for all $k \ge k_0(r, \ell, A)$. For $A \ge 3$, once (M) holds at some $r_0 \ge 18$, it holds for every $r \ge r_0$. In particular, for $3 \le \ell \le 10$ and $A \in \{3, 4, 5, 10\}$, the bound $R_k(C_\ell^r), R_k(P_\ell^r) \le A t k$ holds for all $r \ge r_0(\ell, A)$ given in Table 1.*

| $\ell$ | $t = \lfloor(\ell-1)/2\rfloor$ | $r_0(\ell, 10)$ | $r_0(\ell, 5)$ | $r_0(\ell, 4)$ | $r_0(\ell, 3)$ |
|---:|---:|---:|---:|---:|---:|
| $3$ | $1$ | $37$ | $51$ | $62$ | $95$ |
| $4$ | $1$ | $38$ | $53$ | $64$ | $98$ |
| $5$ | $2$ | $38$ | $52$ | $63$ | $98$ |
| $6$ | $2$ | $39$ | $53$ | $65$ | $99$ |
| $7$ | $3$ | $39$ | $53$ | $64$ | $99$ |
| $8$ | $3$ | $39$ | $54$ | $65$ | $100$ |
| $9$ | $4$ | $39$ | $54$ | $65$ | $100$ |
| $10$ | $4$ | $40$ | $54$ | $66$ | $101$ |

*Table 1: Minimal uniformity $r_0(\ell, A)$ at which Master Inequality (M) holds (and hence holds for all $r \ge r_0$), giving $R_k(C_\ell^r), R_k(P_\ell^r) \le A t k$ for all $r \ge r_0$ and $k \ge k_0(r, \ell, A)$.*

**Theorem 1.2 (Uniformity-independent bound for all $r \ge 3$ and all $\ell \ge 3$).** *For every integer $\ell \ge 3$, let $L := \lceil \log_2 \ell \rceil$, $M := \lceil \log_2(L + 32) \rceil$, and*
$$A_{\mathrm{closed}}(\ell) := L + 4M + 11 = (1 + o(1)) \log_2 \ell \quad (\ell \to \infty).$$
*Then for every uniformity $r \ge 3$ and every $k \ge k_0(r, \ell)$,*
$$R_k(C_\ell^r) \le A_{\mathrm{closed}}(\ell)\left\lfloor \frac{\ell - 1}{2} \right\rfloor k \qquad \text{and} \qquad R_k(P_\ell^r) \le A_{\mathrm{closed}}(\ell)\left\lfloor \frac{\ell - 1}{2} \right\rfloor k.$$
*Moreover, for $3 \le \ell \le 10$, the exact minimal integer $A_{\mathrm{unif}}(\ell)$ satisfying (M) at $r = A_{\mathrm{unif}}(\ell)$ yields the sharper uniform bounds in Table 2 valid for **all** $r \ge 3$ and $k \ge k_0(r, \ell)$.*

| $\ell$ | $t = \lfloor(\ell-1)/2\rfloor$ | $A_{\mathrm{unif}}(\ell)$ | Uniform bound on $R_k(C_\ell^r)$ and $R_k(P_\ell^r)$ (all $r \ge 3$) |
|---:|---:|---:|---:|
| $3$ | $1$ | $29$ | $29k$ |
| $4$ | $1$ | $31$ | $31k$ |
| $5$ | $2$ | $30$ | $60k$ |
| $6$ | $2$ | $31$ | $62k$ |
| $7$ | $3$ | $31$ | $93k$ |
| $8$ | $3$ | $31$ | $93k$ |
| $9$ | $4$ | $31$ | $124k$ |
| $10$ | $4$ | $32$ | $128k$ |

*Table 2: Uniformity-independent bounds valid across every uniformity $r \ge 3$ and all $k \ge k_0(r, \ell)$, obtained from the exact minimal integer $A_{\mathrm{unif}}(\ell)$ satisfying Master Inequality (M) at $r = A_{\mathrm{unif}}(\ell)$ (combining Theorem 1.1 for $r \ge A_{\mathrm{unif}}(\ell)$ with asymptotic Turán numbers for $3 \le r \le A_{\mathrm{unif}}(\ell) - 1$).*

Note that in Theorem 1.2 the small-uniformity range $3 \le r \le A - 1$ requires only the asymptotic Turán density (1.1) (never extremal uniqueness), because $A \ge r + 1$ provides a strict multiplicative margin $\frac{A}{r} \ge 1 + \frac{1}{r}$ over $k \cdot \mathrm{ex}_r(N, F)$. Also note that for $\ell = 3$, Table 2 improves the uniformity-independent constant $250k$ of `[LPR18]` (for $P_3^r$) down to $29k$ for both $C_3^r$ and $P_3^r$.

---

## 2. Sharp Fullness Thresholds and Core Extraction

For an $r$-graph $\mathcal{H}$ on vertex set $V$, its **shadow** is $\partial \mathcal{H} := \{S \in \binom{V}{r - 1} : \exists e \in \mathcal{H},\, S \subset e\}$. For $S \in \partial \mathcal{H}$, write $d_{\mathcal{H}}(S) := |\{v \in V \setminus S : S \cup \{v\} \in \mathcal{H}\}|$. An $r$-graph $\mathcal{G}$ is **$d$-full** if $d_{\mathcal{G}}(S) \ge d$ for every $S \in \partial \mathcal{G}$.

**Lemma 2.1 (Sharp fullness thresholds via edge subdivision).** *Let $r \ge 3$ and $\ell \ge 3$.*
1. *Every non-empty $d$-full $r$-graph $\mathcal{G}$ with $d = (\ell - 1)(r - 1)$ contains a copy of $C_\ell^r$.*
2. *Every non-empty $d$-full $r$-graph $\mathcal{G}$ with $d = (\ell - 1)(r - 1) + 1$ contains a copy of $P_\ell^r$.*
3. *Both thresholds are sharp to the single integer: $K_{\ell(r - 1) - 1}^{(r)}$ is $((\ell - 1)(r - 1) - 1)$-full and $C_\ell^r$-free, while $K_{\ell(r - 1)}^{(r)}$ is $((\ell - 1)(r - 1))$-full and $P_\ell^r$-free.*

*Proof.* Part (3) is immediate from $|V(C_\ell^r)| = \ell(r - 1)$ and $|V(P_\ell^r)| = \ell(r - 1) + 1$, since every $(r - 1)$-subset of $K_m^{(r)}$ has degree $m - (r - 1)$.

For Part (1), suppose $\mathcal{G}$ is non-empty and $d$-full with $d = (\ell - 1)(r - 1)$. We maintain the following inductive invariant for $1 \le j \le \ell - 1$:
- edges $e_1, \dots, e_j \in \mathcal{G}$ form a loose $j$-path with union $U_j := \bigcup_{i = 1}^j e_i$ of size $j(r - 1) + 1$;
- there are distinct vertices $u_\ell \in e_1 \setminus \bigcup_{i = 2}^j e_i$ and $u_j \in e_j \setminus \bigcup_{i = 1}^{j - 1} e_i$ (meaning simply two distinct vertices $u_1, u_\ell \in e_1$ when $j = 1$);
- there is a chord edge $g_j \in \mathcal{G}$ such that $g_j \cap U_j = \{u_j, u_\ell\}$.

*Base step ($j = 1$):* Choose any edge $e_1 = \{u_1, u_\ell, a_3, \dots, a_r\} \in \mathcal{G}$ and set $U_1 := e_1$. Starting with $h^{(0)} := e_1$, for $m = 1, \dots, r - 2$ let $S^{(m)} := h^{(m - 1)} \setminus \{a_{m + 2}\} \in \partial \mathcal{G}$. Because $\{u_1, u_\ell\} \subseteq S^{(m)} \cap U_1$, the set of forbidden vertices outside $S^{(m)}$ satisfies
$$|(U_1 \cup S^{(m)}) \setminus S^{(m)}| = |U_1 \setminus S^{(m)}| \le |U_1| - 2 = r - 2 < (\ell - 1)(r - 1) = d,$$
so by $d$-fullness there exists $y_m \notin U_1 \cup S^{(m)}$ such that $h^{(m)} := S^{(m)} \cup \{y_m\} \in \mathcal{G}$. After $r - 2$ replacements, $g_1 := h^{(r - 2)} = \{u_1, u_\ell, y_1, \dots, y_{r - 2}\} \in \mathcal{G}$ satisfies $g_1 \cap U_1 = \{u_1, u_\ell\}$.

*Subdivision step ($j \to j + 1$, for $1 \le j \le \ell - 2$):* Write $g_j = \{u_j, u_\ell, b_3, \dots, b_r\}$ (since $r \ge 3$, $b_3$ exists).
1. Set $S := g_j \setminus \{u_\ell\} \in \partial \mathcal{G}$. Then $(U_j \cup g_j) \setminus S = U_j \setminus \{u_j\}$ has size $j(r - 1) \le (\ell - 2)(r - 1) < d$. By $d$-fullness, there exists $c \notin U_j \cup g_j$ such that $e_{j + 1} := S \cup \{c\} \in \mathcal{G}$. Then $e_{j + 1} \cap U_j = \{u_j\}$, so $(e_1, \dots, e_{j + 1})$ is a loose $(j + 1)$-path with union $U_{j + 1} := U_j \cup e_{j + 1}$ of size $(j + 1)(r - 1) + 1$. Note that $u_\ell \notin e_{j + 1}$ and $u_{j + 1} := b_3 \in e_{j + 1} \setminus U_j$.
2. Starting from $h^{(0)} := g_j = \{u_j, u_\ell, u_{j + 1}, b_4, \dots, b_r\}$, sequentially replace the $r - 2$ vertices $x_1 := u_j, x_2 := b_4, \dots, x_{r - 2} := b_r$ (just $x_1 = u_j$ when $r = 3$). For $m = 1, \dots, r - 2$, let $S^{(m)} := h^{(m - 1)} \setminus \{x_m\} \in \partial \mathcal{G}$. Since $\{u_{j + 1}, u_\ell\} \subseteq S^{(m)} \cap U_{j + 1}$ and $x_1, \dots, x_{r - 2} \in U_{j + 1}$, we have
   $$|(U_{j + 1} \cup S^{(m)}) \setminus S^{(m)}| = |U_{j + 1} \setminus S^{(m)}| \le |U_{j + 1}| - 2 = (j + 1)(r - 1) - 1 \le (\ell - 1)(r - 1) - 1 = d - 1.$$
   Hence there exists $y_m \notin U_{j + 1} \cup S^{(m)}$ such that $h^{(m)} := S^{(m)} \cup \{y_m\} \in \mathcal{G}$. After $r - 2$ replacements, $g_{j + 1} := h^{(r - 2)} = \{u_{j + 1}, u_\ell, y_1, \dots, y_{r - 2}\} \in \mathcal{G}$ satisfies $g_{j + 1} \cap U_{j + 1} = \{u_{j + 1}, u_\ell\}$.

At $j = \ell - 1$, setting $e_\ell := g_{\ell - 1}$ gives $e_\ell \cap U_{\ell - 1} = \{u_{\ell - 1}, u_\ell\}$ with $u_\ell \in e_1 \setminus \bigcup_{i = 2}^{\ell - 1} e_i$ and $u_{\ell - 1} \in e_{\ell - 1} \setminus \bigcup_{i = 1}^{\ell - 2} e_i$, so $(e_1, \dots, e_\ell)$ is a copy of $C_\ell^r$.

For Part (2), suppose $\mathcal{G}$ is non-empty and $d$-full with $d = (\ell - 1)(r - 1) + 1$. By Part (1), $\mathcal{G}$ contains $C_\ell^r$, hence contains a loose $(\ell - 1)$-path $(e_1, \dots, e_{\ell - 1})$ with union $U_{\ell - 1}$ of size $(\ell - 1)(r - 1) + 1$. Fix $u_{\ell - 1} \in e_{\ell - 1} \setminus \bigcup_{i = 1}^{\ell - 2} e_i$ and write $e_{\ell - 1} \setminus \{u_{\ell - 1}\} = \{x_1, \dots, x_{r - 1}\}$. Starting from $h^{(0)} := e_{\ell - 1}$, for $m = 1, \dots, r - 1$ let $S^{(m)} := h^{(m - 1)} \setminus \{x_m\}$. Since $u_{\ell - 1} \in S^{(m)} \cap U_{\ell - 1}$, we have $|U_{\ell - 1} \setminus S^{(m)}| \le |U_{\ell - 1}| - 1 = (\ell - 1)(r - 1) = d - 1$, so there exists $y_m \notin U_{\ell - 1} \cup S^{(m)}$ with $h^{(m)} := S^{(m)} \cup \{y_m\} \in \mathcal{G}$. Setting $e_\ell := h^{(r - 1)}$ yields $e_\ell \cap U_{\ell - 1} = \{u_{\ell - 1}\}$, forming a copy of $P_\ell^r$. $\square$

**Corollary 2.2 (Shadow lower bound).** *Let $r \ge 3$, $\ell \ge 3$, and $d_\ell := (\ell - 1)(r - 1)$. Every $r$-graph $\mathcal{H}$ that is $C_\ell^r$-free or $P_\ell^r$-free satisfies*
$$|\partial \mathcal{H}| \ge \frac{|\mathcal{H}|}{d_\ell}.$$
*(For $C_\ell^r$-free hypergraphs, $d_\ell$ may even be sharpened to $d_\ell - 1$.)*

*Proof.* Iteratively delete from $\mathcal{H}$ any $(r - 1)$-set $S \in \partial \mathcal{H}$ with $d_{\mathcal{H}}(S) \le d_\ell$ together with all incident edges of $\mathcal{H}$. By Lemma 2.1, the process must terminate at the empty hypergraph (otherwise the surviving subhypergraph would be non-empty and $(d_\ell + 1)$-full, containing both $C_\ell^r$ and $P_\ell^r$). Each step removes at least one distinct $(r - 1)$-set of $\partial \mathcal{H}$ and at most $d_\ell$ edges of $\mathcal{H}$, so $|\mathcal{H}| \le d_\ell |\partial \mathcal{H}|$. $\square$

We also record the standard minimum-degree core extraction lemma (compare `[LPR18, Fact 5]`) with an exact finite-$n$ vertex bound.

**Lemma 2.3 (Core extraction).** *Let $s \ge 2$ and $N_0 \ge s$ be integers, let $\mathcal{F}$ be an $s$-graph on at most $N_0$ vertices, and let $\gamma \in (0, 1]$. If $|\mathcal{F}| > N_0 \gamma \binom{N_0 - 1}{s - 1}$, then iteratively deleting vertices of degree $< \gamma \binom{N_0 - 1}{s - 1}$ terminates at a non-empty subhypergraph $\mathcal{F}' \subseteq \mathcal{F}$ whose non-isolated vertex set $V(\mathcal{F}')$ satisfies:*
1. $\deg_{\mathcal{F}'}(v) \ge \gamma \binom{N_0 - 1}{s - 1}$ *for every $v \in V(\mathcal{F}')$, and*
2. $|V(\mathcal{F}')| \ge \gamma^{\frac{1}{s - 1}} (N_0 - 1) + 1$.

*Proof.* At most $N_0$ vertices can be deleted, removing strictly fewer than $N_0 \gamma \binom{N_0 - 1}{s - 1} < |\mathcal{F}|$ edges in total, so $\mathcal{F}'$ is non-empty and satisfies (1). Pick any $v \in V(\mathcal{F}')$ and set $m := |V(\mathcal{F}')| - 1 \le N_0 - 1$. Then
$$\gamma \binom{N_0 - 1}{s - 1} \le \deg_{\mathcal{F}'}(v) \le \binom{m}{s - 1} = \binom{N_0 - 1}{s - 1} \prod_{j = 0}^{s - 2} \frac{m - j}{N_0 - 1 - j} \le \binom{N_0 - 1}{s - 1} \left(\frac{m}{N_0 - 1}\right)^{s - 1},$$
since $(m - j)(N_0 - 1) \le m(N_0 - 1 - j)$ for $0 \le j \le m \le N_0 - 1$. Taking $(s - 1)$-th roots gives (2). $\square$

---

## 3. High Density and Bounded Maximum Degree Force $C_\ell^r$ and $P_\ell^r$

**Proposition 3.1.** *Let $\ell \ge 3$ and $r \ge 4$ be integers, and let $d_\ell := (\ell - 1)(r - 1)$. Suppose positive reals $D_\alpha, D_\beta$ satisfy:*
- **(E2):** $6 \ell r d_\ell D_\beta < D_\alpha$,
- **(E3):** $6 \ell r^2 (r - 1) d_\ell < 2^{r - 3} D_\alpha$, and $\gamma := \frac{D_\alpha}{6 \ell r^2 d_\ell} \le 1$.

*Then there exists $n_0 = n_0(r, \ell, D_\alpha, D_\beta)$ such that every $r$-graph $\mathcal{H}$ on $n \ge n_0$ vertices with $|\mathcal{H}| \ge D_\alpha \binom{n - 1}{r - 1}$ and $\Delta(\mathcal{H}) < D_\beta \binom{n - 1}{r - 1}$ contains both $C_\ell^r$ and $P_\ell^r$.*

*Proof.* Suppose for contradiction that $\mathcal{H}$ is $F$-free for some $F \in \{C_\ell^r, P_\ell^r\}$. By Corollary 2.2, $|\partial \mathcal{H}| \ge \frac{D_\alpha}{d_\ell} \binom{n - 1}{r - 1}$. For each $f \in \partial \mathcal{H}$, fix one witness vertex $v_f \in V(\mathcal{H}) \setminus f$ such that $f \cup \{v_f\} \in \mathcal{H}$.

**Step 1 (Random bipartition).** Form a random partition $V(\mathcal{H}) = U_1 \sqcup U_2$ by placing each vertex independently into $U_1$ with probability $1/r$ and into $U_2$ with probability $1 - 1/r$. Call $f \in \partial \mathcal{H}$ *proper* if $f \subseteq U_2$ and $v_f \in U_1$. For every $r \ge 2$,
$$\mathbb{P}(f \text{ is proper}) = \frac{1}{r}\left(1 - \frac{1}{r}\right)^{r - 1} = \frac{1}{r}\left(1 + \frac{1}{r - 1}\right)^{-(r - 1)} > \frac{1}{e r} > \frac{1}{3r}.$$
Hence there exists a bipartition $V(\mathcal{H}) = U_1 \sqcup U_2$ whose $(r - 1)$-graph $\mathcal{C} \subseteq \binom{U_2}{r - 1}$ of proper sets satisfies
$$|\mathcal{C}| \ge S \binom{n - 1}{r - 1}, \qquad S := \frac{D_\alpha}{3 r d_\ell}.$$
In particular, $U_1 \ne \emptyset$ (as $|\mathcal{C}| > 0$), so $|U_2| \le n - 1$.

**Step 2 (Deterministic balanced $\ell$-partition of $U_1$).** Partition $U_1 = W_1 \sqcup \dots \sqcup W_\ell$ greedily: start with $W_1 = \dots = W_\ell = \emptyset$ and process each $v \in U_1$ one by one, assigning $v$ to a part $W_i$ minimizing the current size of $\mathcal{C}(W_i) := \{f \in \mathcal{C} : v_f \in W_i\}$. Each vertex $v \in U_1$ contributes at most $\deg_{\mathcal{H}}(v) \le \Delta(\mathcal{H}) < D_\beta \binom{n - 1}{r - 1}$ edges to $\mathcal{C}$, so by induction at every stage (and hence at termination),
$$\max_{1 \le i \le \ell} |\mathcal{C}(W_i)| - \min_{1 \le i \le \ell} |\mathcal{C}(W_i)| < D_\beta \binom{n - 1}{r - 1}.$$
Since $\sum_{i = 1}^\ell |\mathcal{C}(W_i)| = |\mathcal{C}| \ge S \binom{n - 1}{r - 1}$ and **(E2)** gives $D_\beta < \frac{D_\alpha}{6 \ell r d_\ell} = \frac{S}{2\ell}$, every part $\mathcal{C}_i := \mathcal{C}(W_i)$ ($1 \le i \le \ell$) satisfies
$$|\mathcal{C}_i| > \left(\frac{S}{\ell} - \frac{\ell - 1}{\ell} D_\beta\right) \binom{n - 1}{r - 1} > \left(\frac{S}{\ell} - D_\beta\right) \binom{n - 1}{r - 1} > \frac{S}{2\ell} \binom{n - 1}{r - 1}.$$

**Step 3 (Core extraction and link core).** Set $\gamma := \frac{S}{2\ell r} = \frac{D_\alpha}{6\ell r^2 d_\ell} \in (0, 1]$ and $\eta := \frac{\gamma}{r - 1} = \frac{D_\alpha}{6\ell r^2 (r - 1) d_\ell} \in (0, 1)$. For each $i \in \{1, \dots, \ell\}$, since $|U_2| \le n - 1$,
$$|\mathcal{C}_i| > \frac{S}{2\ell} \cdot \frac{n - 1}{r - 1} \binom{n - 2}{r - 2} = \frac{r}{r - 1} (n - 1) \gamma \binom{n - 2}{r - 2} > (n - 1) \gamma \binom{n - 2}{r - 2}.$$
Applying Lemma 2.3 with $s = r - 1$ and $N_0 = n - 1$ to each $\mathcal{C}_i$ yields a non-empty $(r - 1)$-graph core $G_i \subseteq \mathcal{C}_i$ on $U_2$ with $\delta(G_i) \ge \gamma \binom{n - 2}{r - 2}$ and
$$|V(G_i)| \ge \theta_G (n - 2) + 1, \qquad \theta_G := \gamma^{\frac{1}{r - 2}}.$$
By **(E3)**, $\eta > 2^{-(r - 3)}$, so $\theta_Z := \eta^{\frac{1}{r - 3}} > \frac{1}{2}$. Moreover, since $0 < \eta < \gamma \le 1$, we have $\theta_G = \gamma^{\frac{1}{r - 2}} \ge \gamma^{\frac{1}{r - 3}} > \eta^{\frac{1}{r - 3}} = \theta_Z > \frac{1}{2}$.

**Step 4 (Shadow embedding and lifting).**
- *Case $F = C_\ell^r$:* Since $|V(G_1)|, |V(G_\ell)| \ge \theta_G(n - 2) + 1 > n/2$ (for $n \ge n_0$), pick a vertex $w_1 \in V(G_1) \cap V(G_\ell)$. Consider the link $(r - 2)$-graph $L := \{h \in \binom{U_2 \setminus \{w_1\}}{r - 2} : h \cup \{w_1\} \in G_\ell\}$ on at most $n - 2$ vertices. We have
  $$|L| = \deg_{G_\ell}(w_1) \ge \gamma \binom{n - 2}{r - 2} = (n - 2) \frac{\gamma}{r - 2} \binom{n - 3}{r - 3} > (n - 2) \eta \binom{n - 3}{r - 3}.$$
  Applying Lemma 2.3 with $s = r - 2 \ge 2$ and $N_0 = n - 2$ produces a non-empty $(r - 2)$-graph core $M_\ell \subseteq L$ with $\delta(M_\ell) \ge \eta \binom{n - 3}{r - 3}$ and vertex set $Z_\ell := V(M_\ell) \subseteq U_2 \setminus \{w_1\}$ satisfying $|Z_\ell| \ge \theta_Z (n - 3) + 1$.

  Set target sets $T_j := V(G_{j + 1})$ for $1 \le j \le \ell - 2$ and $T_{\ell - 1} := Z_\ell$. Every $T_j$ satisfies $|T_j| \ge \theta_Z(n - 3) + 1$. Initialize $B_1 := \{w_1\}$. For $j = 1, \dots, \ell - 1$, given $w_j \in V(G_j) \cap B_j$ with $|B_j| \le 1 + (j - 1)(r - 2) < \ell r$, we select $f_j \in G_j$ containing $w_j$ such that:
  (i) $f_j \cap B_j = \{w_j\}$, and (ii) $f_j \cap (T_j \setminus B_j) \ne \emptyset$.
  The number of edges in $G_j$ through $w_j$ violating (i) is at most $|B_j| \binom{n - 3}{r - 3} = O_{r,\ell}(n^{r - 3})$. The number of $(r - 1)$-sets through $w_j$ violating (ii) is at most
  $$\binom{n - |T_j| + |B_j|}{r - 2} \le \bigl((1 - \theta_Z)^{r - 2} + o_{r,\ell}(1)\bigr)\binom{n - 2}{r - 2}.$$
  Since $\theta_Z > \frac{1}{2}$ and $\theta_G > \theta_Z$, we have $(1 - \theta_Z)^{r - 2} < 2^{-(r - 2)} < \theta_G^{r - 2} = \gamma$. Thus for $n \ge n_0$, strictly fewer than $\gamma \binom{n - 2}{r - 2} \le \deg_{G_j}(w_j)$ edges through $w_j$ fail (i) or (ii), so a valid $f_j \in G_j$ exists. Choose any $w_{j + 1} \in f_j \cap (T_j \setminus B_j)$ and set $B_{j + 1} := B_j \cup f_j$.

  After step $j = \ell - 1$, we have $w_\ell \in Z_\ell = V(M_\ell)$ with $w_\ell \in f_{\ell - 1} \setminus B_{\ell - 1}$ (in particular $w_\ell \notin f_1 \cup \dots \cup f_{\ell - 2}$ and $w_\ell \ne w_1$). Because $\deg_{M_\ell}(w_\ell) \ge \eta \binom{n - 3}{r - 3}$ whereas edges of $M_\ell$ through $w_\ell$ intersecting $B_\ell \setminus \{w_\ell\}$ number at most $|B_\ell| \binom{n - 4}{r - 4} = o_{r,\ell}(n^{r - 3})$ (with $\binom{n - 4}{0} = 1$ when $r = 4$), for $n \ge n_0$ there exists $h \in M_\ell$ with $h \cap B_\ell = \{w_\ell\}$. Set $f_\ell := h \cup \{w_1\} \in G_\ell$. Because $h \subseteq U_2 \setminus \{w_1\}$ meets $B_\ell$ only in $\{w_\ell\}$, we have $f_\ell \cap f_1 = \{w_1\}$, $f_\ell \cap f_{\ell - 1} = \{w_\ell\}$, and $f_\ell \cap f_j = \emptyset$ for $2 \le j \le \ell - 2$.

  Lifting each $f_j$ via its witness $v_{f_j} \in W_j \subset U_1$ produces edges $e_j := f_j \cup \{v_{f_j}\} \in \mathcal{H}$ ($1 \le j \le \ell$). Since $W_1, \dots, W_\ell$ are pairwise disjoint and disjoint from $U_2$, $(e_1, \dots, e_\ell)$ is an exact copy of $C_\ell^r$ in $\mathcal{H}$, a contradiction.

- *Case $F = P_\ell^r$:* Repeat the exact same walk starting from any $w_1 \in V(G_1)$ with $T_j := V(G_{j + 1})$ for all $1 \le j \le \ell - 1$, obtaining $f_1, \dots, f_{\ell - 1}$ and $w_\ell \in V(G_\ell) \cap (f_{\ell - 1} \setminus B_{\ell - 1})$. Finally, since $\deg_{G_\ell}(w_\ell) \ge \gamma \binom{n - 2}{r - 2} > |B_\ell| \binom{n - 3}{r - 3}$ for $n \ge n_0$, choose $f_\ell \in G_\ell$ with $f_\ell \cap B_\ell = \{w_\ell\}$. Lifting via $v_{f_j} \in W_j$ yields an exact copy of $P_\ell^r$ in $\mathcal{H}$, a contradiction. $\square$

---

## 4. Turán-Free Multi-Hub Extraction

**Proposition 4.1 (Multi-hub extraction).** *Let $\ell \ge 3$ and $r \ge 4$ be integers, $t := \lfloor (\ell - 1)/2 \rfloor$, and $d_\ell := (\ell - 1)(r - 1)$. Suppose $D_\alpha > 0$ and $D_\beta \in (0, 1)$ satisfy **(E2)**, **(E3)**, $\gamma := \frac{D_\alpha}{6\ell r^2 d_\ell} \le 1$, and*
- **(E4):** $r - 1 < 2^{r - 2} D_\beta$.

*Then there exists $n_1 = n_1(r, \ell, D_\alpha, D_\beta)$ such that every $r$-graph $\mathcal{H}$ on $n \ge n_1$ vertices that is $C_\ell^r$-free (respectively, $P_\ell^r$-free) contains a hub set $S \subseteq V(\mathcal{H})$ of size $|S| \le t$ such that*
$$|\mathcal{H} - S| < D_\alpha \binom{n - 1}{r - 1}.$$

*Proof.* Set $S_0 := \emptyset$. Inductively for $j = 0, 1, \dots$, as long as $|\mathcal{H} - S_j| \ge D_\alpha \binom{n - 1}{r - 1}$, the induced subhypergraph $\mathcal{H}' := \mathcal{H} - S_j$ on $n' := n - j$ vertices satisfies $|\mathcal{H}'| \ge D_\alpha \binom{n' - 1}{r - 1}$. Assuming $n - t \ge n_0(r, \ell, D_\alpha, D_\beta)$ from Proposition 3.1, $\mathcal{H}'$ cannot satisfy $\Delta(\mathcal{H}') < D_\beta \binom{n' - 1}{r - 1}$ (else $\mathcal{H}'$ would contain both $C_\ell^r$ and $P_\ell^r$). Hence there exists a vertex $v_{j + 1} \in V(\mathcal{H}) \setminus S_j$ with
$$\deg_{\mathcal{H} - S_j}(v_{j + 1}) \ge D_\beta \binom{n - j - 1}{r - 1}.$$
Set $S_{j + 1} := S_j \cup \{v_{j + 1}\}$.

We prove that this peeling process must stop at some $j \le t$. Suppose for contradiction that it reaches $j = t + 1$, producing $t + 1$ distinct hubs $T := \{v_1, \dots, v_{t + 1}\}$. For each $i \in \{1, \dots, t + 1\}$, define the restricted link $(r - 1)$-graph
$$L_i := \left\{f \in \binom{V(\mathcal{H}) \setminus T}{r - 1} : f \cup \{v_i\} \in \mathcal{H}\right\}.$$
At most $(t + 1 - i) \binom{n - 2}{r - 2}$ edges of $\mathcal{H} - S_{i - 1}$ containing $v_i$ intersect $\{v_{i + 1}, \dots, v_{t + 1}\}$, so
$$|L_i| \ge D_\beta \binom{n - t - 1}{r - 1} - t \binom{n - 2}{r - 2} = \bigl(D_\beta - o_{r,\ell}(1)\bigr) \frac{n - 1}{r - 1} \binom{n - 2}{r - 2}.$$
By **(E4)** and $D_\beta < 1$, we have $2^{-(r - 2)} < \frac{D_\beta}{r - 1} < 1$. Set $\eta_F := \frac{1}{2}\bigl(\frac{D_\beta}{r - 1} + 2^{-(r - 2)}\bigr) \in (2^{-(r - 2)}, \frac{D_\beta}{r - 1}) \subset (0, 1)$. For $n \ge n_1$, every $L_i$ satisfies $|L_i| > (n - 1) \eta_F \binom{n - 2}{r - 2}$. Since $|V(\mathcal{H}) \setminus T| \le n - 1$, applying Lemma 2.3 ($s = r - 1$, $N_0 = n - 1$) to each $L_i$ produces non-empty $(r - 1)$-graph cores $F_1, \dots, F_{t + 1}$ on $V(\mathcal{H}) \setminus T$ with $\delta(F_i) \ge \eta_F \binom{n - 2}{r - 2}$ and
$$|V(F_i)| \ge \theta_F (n - 2) + 1, \qquad \theta_F := \eta_F^{\frac{1}{r - 2}} > \frac{1}{2}.$$
In particular, for every pair $1 \le i, j \le t + 1$, $|V(F_i) \cap V(F_j)| \ge (2\theta_F - 1)(n - 2) - t = \Omega_{r,\ell,D_\beta}(n)$. We now embed both $C_\ell^r$ and $P_\ell^r$ in $\mathcal{H}$, splitting by the parity of $\ell$.

**Case 1: $\ell = 2t + 2$ is even ($t \ge 1$).**
- *Embedding $C_{2t + 2}^r$:* Choose $t + 1$ distinct connector vertices $w_1, \dots, w_{t + 1} \in V(\mathcal{H}) \setminus T$ such that $w_i \in V(F_i) \cap V(F_{i + 1})$ for $1 \le i \le t$ and $w_{t + 1} \in V(F_{t + 1}) \cap V(F_1)$. Set $w_0 := w_{t + 1}$ and $W := \{w_1, \dots, w_{t + 1}\}$. Greedily choose $(r - 1)$-edges $f_1, f_2, \dots, f_{2t + 2}$ where $f_{2i - 1}, f_{2i} \in F_i$ ($1 \le i \le t + 1$), $w_{i - 1} \in f_{2i - 1}$, $w_i \in f_{2i}$, and each chosen $f_a$ intersects $W \cup \bigcup_{b < a} f_b$ only in its prescribed connector vertex ($w_{i - 1}$ or $w_i$). At each of the $2t + 2$ steps, at most $\ell r$ vertices are forbidden, eliminating at most $\ell r \binom{n - 3}{r - 3} = o_{r,\ell}(n^{r - 2})$ edges out of $\ge \eta_F \binom{n - 2}{r - 2}$, so every step succeeds for $n \ge n_1$. Setting $e_{2i - 1} := \{v_i\} \cup f_{2i - 1}$ and $e_{2i} := \{v_i\} \cup f_{2i}$ gives $e_{2i - 1} \cap e_{2i} = \{v_i\}$, $e_{2i} \cap e_{2i + 1} = \{w_i\}$ (indices mod $2t + 2$), and all non-consecutive pairs disjoint—an exact copy of $C_{2t + 2}^r = C_\ell^r$.
- *Embedding $P_{2t + 2}^r$:* Choose $t + 2$ distinct vertices $w_0, w_1, \dots, w_{t + 1} \in V(\mathcal{H}) \setminus T$ with $w_0 \in V(F_1)$, $w_i \in V(F_i) \cap V(F_{i + 1})$ for $1 \le i \le t$, and $w_{t + 1} \in V(F_{t + 1})$. Performing the identical greedy selection of $f_1, \dots, f_{2t + 2}$ and setting $e_{2i - 1} := \{v_i\} \cup f_{2i - 1}$, $e_{2i} := \{v_i\} \cup f_{2i}$ yields an exact copy of $P_{2t + 2}^r = P_\ell^r$.

**Case 2: $\ell = 2t + 1$ is odd ($t \ge 1$).**
- *Embedding $P_{2t + 1}^r$:* Delete the last edge $e_{2t + 2}$ from the copy of $P_{2t + 2}^r$ constructed in Case 1.
- *Embedding $C_{2t + 1}^r$:* Pick $w_0 \in V(F_1) \cap V(F_{t + 1})$. The number of $(r - 1)$-sets through $w_0$ in $V(\mathcal{H}) \setminus T$ that are disjoint from $V(F_t) \setminus \{w_0\}$ is at most
  $$\binom{n - |V(F_t)|}{r - 2} \le \bigl((1 - \theta_F)^{r - 2} + o_{r,\ell}(1)\bigr) \binom{n - 2}{r - 2}.$$
  Because $\theta_F > \frac{1}{2}$, we have $(1 - \theta_F)^{r - 2} < \theta_F^{r - 2} = \eta_F$. Hence for $n \ge n_1$, since $\deg_{F_{t + 1}}(w_0) \ge \eta_F \binom{n - 2}{r - 2}$, there exists $f_{2t + 1} \in F_{t + 1}$ containing $w_0$ and at least one vertex $w_t \in V(F_t) \setminus \{w_0\}$. Set $e_{2t + 1} := \{v_{t + 1}\} \cup f_{2t + 1} \in \mathcal{H}$.
  If $t \ge 2$, choose $t - 1$ distinct vertices $w_1, \dots, w_{t - 1} \in V(\mathcal{H}) \setminus (T \cup f_{2t + 1})$ with $w_i \in V(F_i) \cap V(F_{i + 1})$ for $1 \le i \le t - 1$ (for $t = 1$, no extra connectors are needed). Set $W := f_{2t + 1} \cup \{w_1, \dots, w_{t - 1}\}$. Greedily choose $f_1, \dots, f_{2t}$ where $f_{2i - 1}, f_{2i} \in F_i$ ($1 \le i \le t$), $w_{i - 1} \in f_{2i - 1}$, $w_i \in f_{2i}$, and each $f_a$ meets $W \cup \bigcup_{b < a} f_b$ only in its prescribed connector vertex ($w_{i - 1}$ or $w_i$). Each step avoids at most $\ell r$ vertices ($\le \ell r \binom{n - 3}{r - 3}$ bad edges), so every step succeeds for $n \ge n_1$. Setting $e_{2i - 1} := \{v_i\} \cup f_{2i - 1}$ and $e_{2i} := \{v_i\} \cup f_{2i}$ for $1 \le i \le t$, together with $e_{2t + 1}$, produces $e_1 \cap e_2 = \{v_1\}$, $e_2 \cap e_3 = \{w_1\}$, $\dots$, $e_{2t - 1} \cap e_{2t} = \{v_t\}$, $e_{2t} \cap e_{2t + 1} = \{w_t\}$, $e_{2t + 1} \cap e_1 = \{w_0\}$, and all non-consecutive pairs disjoint—an exact copy of $C_{2t + 1}^r = C_\ell^r$.

In every case we reach a contradiction. Therefore the peeling process halts with $|S| \le t$ and $|\mathcal{H} - S| < D_\alpha \binom{n - 1}{r - 1}$. $\square$

---

## 5. Proofs of Theorems 1.1 and 1.2

### 5.1 Reduction to the Master Inequality (M)

**Proposition 5.1 (Master criterion).** *Let $\ell \ge 3$ and $r \ge 6$ be integers, $t := \lfloor (\ell - 1)/2 \rfloor$, and $A > 2$ a real number. If Master Inequality (M) holds, namely*
$$6 \ell (\ell - 1) r^3 (r - 1)^2 < 2^{r - 3} (A - 1) t \left(1 - \frac{1}{A}\right)^{r - 1}, \tag{M}$$
*then there exist rationals $D_\alpha > 0$ and $D_\beta \in (0, 1)$ satisfying **(E2)**, **(E3)**, **(E4)**, $\gamma := \frac{D_\alpha}{6\ell r^2 d_\ell} < 1$, and*
- **(E1):** $D_\alpha < \frac{(A - 1) t}{r}\left(1 - \frac{1}{A}\right)^{r - 1}$.

*Consequently, for all sufficiently large $k \ge k_0(r, \ell, A)$,*
$$R_k(C_\ell^r) \le \lfloor A t k \rfloor \qquad \text{and} \qquad R_k(P_\ell^r) \le \lfloor A t k \rfloor.$$

*Proof.* Recall $d_\ell = (\ell - 1)(r - 1)$, so $6\ell r^3 (r - 1) d_\ell = 6\ell(\ell - 1) r^3 (r - 1)^2$. Thus (M) is equivalent to
$$\frac{6 \ell r^2 (r - 1) d_\ell}{2^{r - 3}} < \frac{(A - 1) t}{r}\left(1 - \frac{1}{A}\right)^{r - 1}.$$
Because $r \ge 6$, we have $\frac{r - 1}{2^{r - 3}} \le \frac{5}{8} < 1$ and $\frac{r - 1}{2^{r - 2}} \le \frac{5}{16} < 1$. Choose a rational $\delta > 0$ small enough that
$$(1 + \delta)\frac{6 \ell r^2 (r - 1) d_\ell}{2^{r - 3}} < \frac{(A - 1) t}{r}\left(1 - \frac{1}{A}\right)^{r - 1} \qquad \text{and} \qquad (1 + \delta)\frac{r - 1}{2^{r - 3}} < 1,$$
and set
$$D_\alpha := (1 + \delta)\frac{6 \ell r^2 (r - 1) d_\ell}{2^{r - 3}}, \qquad D_\beta := (1 + \delta)\frac{r - 1}{2^{r - 2}}.$$
Then **(E1)**, **(E3)**, **(E4)**, $D_\beta < 1$, and $\gamma = (1 + \delta)\frac{r - 1}{2^{r - 3}} < 1$ hold immediately, while **(E2)** holds automatically because $\frac{D_\alpha}{6\ell r d_\ell D_\beta} = 2r > 1$.

Now let $N := \lfloor A t k \rfloor$ and suppose for contradiction that $K_N^{(r)}$ admits a $k$-coloring into $F$-free color classes $\mathcal{H}_1, \dots, \mathcal{H}_k$ ($F \in \{C_\ell^r, P_\ell^r\}$). For $k$ large enough that $N \ge n_1(r, \ell, D_\alpha, D_\beta)$, Proposition 4.1 provides for each $c \in [k]$ a hub set $S_c$ of size $|S_c| \le t$ with $|\mathcal{H}_c - S_c| < D_\alpha \binom{N - 1}{r - 1}$. Let $R := \bigcup_{c = 1}^k S_c$ ($|R| \le t k$) and $W := [N] \setminus R$, so $|W| \ge N - t k \ge (A - 1) t k - 1$. Every edge in $\binom{W}{r}$ belongs to $\mathcal{H}_c - S_c$ for its color $c$, giving
$$\binom{|W|}{r} = \sum_{c = 1}^k |\mathcal{H}_c[W]| \le \sum_{c = 1}^k |\mathcal{H}_c - S_c| < k D_\alpha \binom{N - 1}{r - 1}.$$
On the other hand, as $k \to \infty$ (so $N = \lfloor A t k \rfloor \to \infty$ with $|W|/N \ge 1 - \frac{1}{A} - O(1/k)$),
$$\frac{\binom{|W|}{r}}{k \binom{N - 1}{r - 1}} = \frac{|W|}{r k} \prod_{j = 1}^{r - 1} \frac{|W| - j}{N - j} \ge \frac{(A - 1) t}{r}\left(1 - \frac{1}{A}\right)^{r - 1} - o_{r,\ell,A}(1).$$
By **(E1)**, this contradicts $\binom{|W|}{r} < k D_\alpha \binom{N - 1}{r - 1}$ for all sufficiently large $k \ge k_0(r, \ell, A)$. $\square$

### 5.2 Proof of Theorem 1.1

Rewrite Master Inequality (M) as
$$\frac{6 \ell (\ell - 1)}{(A - 1) t} < \Phi_A(r) := \frac{2^{r - 3}(1 - 1/A)^{r - 1}}{r^3 (r - 1)^2}. \tag{5.1}$$
For any $A = 2 + \varepsilon > 2$, the exponential base is $\lambda_A := 2(1 - 1/A) = 1 + \frac{\varepsilon}{2 + \varepsilon} > 1$, so $\Phi_A(r) \to +\infty$ as $r \to \infty$; hence (5.1) holds for all sufficiently large $r \ge r_0(\ell, \varepsilon)$, and Proposition 5.1 proves the first statement of Theorem 1.1.

For the monotonicity claim, observe that for every $r \ge 2$,
$$\frac{\Phi_A(r + 1)}{\Phi_A(r)} = \frac{2(1 - 1/A)}{\psi(r)}, \qquad \psi(r) := \frac{(r + 1)^3}{r (r - 1)^2}.$$
The function $\psi(r)$ is strictly decreasing for $r \ge 2$, because
$$(r + 1)^4 r^2 - (r + 2)^3 r (r - 1)^2 = r (5r^3 + 14r^2 + 5r - 8) > 0 \qquad (r \ge 1).$$
For $A \ge 3$, we have $2(1 - 1/A) \ge \frac{4}{3}$, while at $r = 18$,
$$\psi(18) = \frac{19^3}{18 \cdot 17^2} = \frac{6859}{5202} < \frac{4}{3} \qquad (3 \cdot 6859 = 20577 < 20808 = 4 \cdot 5202).$$
Therefore $\Phi_A(r + 1) > \Phi_A(r)$ for every $A \ge 3$ and every $r \ge 18$. Consequently, whenever (M) holds at some $r_0 \ge 18$ for $A \ge 3$, it holds for every $r \ge r_0$. Exact integer verification of (M) at each entry of Table 1 (together with failure at $r_0 - 1$) completes the proof of Theorem 1.1. $\square$

### 5.3 Proof of Theorem 1.2

Fix any integer $\ell \ge 3$ and any integer $A \ge 18$ such that Master Inequality (M) holds at $r = A$.
- **Large uniformities ($r \ge A$):** Since $A \ge 18$, the monotonicity established in Section 5.2 implies that (M) holds for every $r \ge A$, so Proposition 5.1 yields $R_k(C_\ell^r), R_k(P_\ell^r) \le A t k$ for all $k \ge k_0(r, \ell)$.
- **Small uniformities ($3 \le r \le A - 1$):** Set $N := A t k$. For every $(r, \ell)$ with $r \ge 3$ and $\ell \ge 3$, the asymptotic Turán density (1.1) holds:
  - for $\ell = 3, r = 3$: Csákány–Kahn `[CK99]` ($C_3^3$) and Jackowska–Polcyn–Ruciński `[JPR16]` ($P_3^3$);
  - for $\ell = 3, r \ge 4$: Frankl–Füredi `[FF87]` ($C_3^r$) and Füredi–Jiang–Seiver `[FJS14]` ($P_3^r$);
  - for $\ell \ge 4, r \ge 3$: Kostochka–Mubayi–Verstraëte `[KMV15, Thm. 1.1]` (extending `[FJS14, FJ14]`; note that for the exceptional case $(r, \ell) = (3, 4)$, $\mathrm{ex}_3(N, C_4^3) = \binom{N - 1}{2} + \max\{N - 3, 4\lfloor (N - 1)/4 \rfloor\} = (1 + o(1)) \binom{N - 1}{2}$ still satisfies (1.1)).
  Since $A \ge r + 1$, any $F$-free $k$-coloring of $K_N^{(r)}$ ($F \in \{C_\ell^r, P_\ell^r\}$) would satisfy
  $$\frac{r + 1}{r} t k \binom{N - 1}{r - 1} \le \frac{A}{r} t k \binom{N - 1}{r - 1} = \frac{N}{r} \binom{N - 1}{r - 1} = \binom{N}{r} \le k \cdot \mathrm{ex}_r(N, F) = (1 + o_{r,\ell}(1))\, t k \binom{N - 1}{r - 1},$$
  a contradiction for all sufficiently large $k \ge k_0(r, \ell)$. Thus $R_k(C_\ell^r), R_k(P_\ell^r) \le A t k$ for all $3 \le r \le A - 1$ as well.

It remains to verify that $A := A_{\mathrm{closed}}(\ell) = L + 4M + 11$ (where $L = \lceil \log_2 \ell \rceil \ge 2$ and $M = \lceil \log_2(L + 32) \rceil \ge 6$) satisfies (M) at $r = A$ for every $\ell \ge 3$:
1. For every $\ell \ge 3$, we have $\ell(\ell - 1) \le 3 \ell t$ (for odd $\ell = 2t + 1$, $\ell - 1 = 2t$; for even $\ell = 2t + 2$ with $t \ge 1$, $\ell - 1 = 2t + 1 \le 3t$).
2. For every integer $A \ge 2$, $\left(1 - \frac{1}{A}\right)^{A - 1} = \left(1 + \frac{1}{A - 1}\right)^{-(A - 1)} > e^{-1} > \frac{1}{3}$.
3. Substituting (1) and (2) into (M) at $r = A$:
   $$\text{LHS} = 6 \ell (\ell - 1) A^3 (A - 1)^2 \le 18 \ell t A^3 (A - 1)^2, \qquad \text{RHS} = 2^{A - 3} (A - 1) t \left(1 - \frac{1}{A}\right)^{A - 1} > \frac{2^A}{24} (A - 1) t.$$
   Hence (M) at $r = A$ follows whenever $432\, \ell A^3 (A - 1) \le 2^A$.
4. By definition of $M$, $L \le 2^M - 32$ and $M \ge 6$. By induction on $M \ge 6$, $4M - 21 \le 2^{M - 2}$ (base $M = 6$: $3 \le 16$; step: adding $4$ on the left vs at least $16$ on the right). Therefore
   $$A = L + 4M + 11 \le (2^M - 32) + 4M + 11 = 2^M + (4M - 21) \le \frac{5}{4} \cdot 2^M.$$
5. Since $\ell \le 2^L$, we obtain
   $$432\, \ell A^3 (A - 1) < 432\, \ell A^4 \le 432 \cdot 2^L \cdot \left(\frac{5}{4}\right)^4 2^{4M} = \frac{16875}{16}\, 2^{L + 4M} < 2^{11} \cdot 2^{L + 4M} = 2^A.$$

Thus (M) holds at $r = A_{\mathrm{closed}}(\ell) \ge 37 > 18$ for every $\ell \ge 3$. Finally, for $3 \le \ell \le 10$, exact integer verification of (M) at $r = A_{\mathrm{unif}}(\ell) \ge 29 > 18$ establishes Table 2. $\square$

---

## 6. Computational Verification

The standalone script `src/verify_loose_paths_cycles.py` (run via `./verify.sh` using Python standard library only, with zero floating-point arithmetic, zero `assert` statements, and zero `/` true-division operators) performs four exact checks:
1. Verifies the monotonicity base $r = 18$ for $A \ge 3$ and the exact polynomial decrease identity for $\psi(r) = (r + 1)^3/(r(r - 1)^2)$.
2. Verifies full minimality over the Proposition 5.1 domain ($r \ge 6$) and satisfaction of Master Inequality (M) for every entry of Tables 1 and 2, plus fractional samples $A \in \{5/2, 9/4, 21/10\}$, and constructs explicit exact rational witnesses $(D_\alpha, D_\beta) \in \mathbb{Q}_{>0}^2$ using both midpoint selection inside the admissible intervals and Proposition 5.1's explicit $(1 + \delta)$ construction, independently verified against all six original inequalities **(E1)–(E4)**, $D_\beta < 1$, and $\gamma < 1$ (52 parameter tuples total).
3. Verifies every numerical step in the analytic proof of $A_{\mathrm{closed}}(\ell) = L + 4M + 11$ and tests both $432 \ell A^3(A - 1) < 2^A$ and the full Master Inequality (M) across $506$ lengths up to $\ell = 10^{18}$.
4. Executes Lemma 2.1's exact edge-subdivision construction on sharp complete hypergraphs $K_{\ell(r-1)}^{(r)}$ and $K_{\ell(r-1)+1}^{(r)}$ for $10$ pairs $(\ell, r)$, verifies $\tau(F) = \lceil \ell/2 \rceil$ exhaustively on canonical copies of $C_\ell^r$ and $P_\ell^r$, and runs an exhaustive backtracking search confirming zero monochromatic copies of $C_\ell^r$ or $P_\ell^r$ in every color class of Proposition 1.1's star-coloring on $6$ small instances (both cycles and paths).

These scripts verify the finite rational inequalities, table entries, analytic reduction steps, and small finite-hypergraph constructions; the asymptotic theorems for arbitrary $n, k, r, \ell$ are established by the proofs in Sections 2–5.

---

## References

- **[BDL24]** D. Bal, L. DeBiasio, and A. Lo, *A lower bound on the multicolor size-Ramsey numbers of paths in hypergraphs*, European J. Combin. **120** (2024), 103969 (`arXiv:2308.13255`).
- **[BZ23]** T. Bohman and E. Zhu, *On multicolor Ramsey numbers of triple system paths of length 3*, SIAM J. Discrete Math. **37**(3) (2023), 1419–1435 (`arXiv:1907.05236`).
- **[CK99]** R. Csákány and J. Kahn, *A homological approach to two problems on finite sets*, J. Algebraic Combin. **9**(2) (1999), 141–149.
- **[CW26]** X. Cao and C. Wang, *Ramsey numbers of fixed-length cycles, paths and stars in set-colored triple systems*, preprint (`arXiv:2611.31290`, November 2026; unrefereed).
- **[DR19]** A. Dudek and A. Ruciński, *Monochromatic loose paths in multicolored $k$-uniform cliques*, Discrete Math. Theor. Comput. Sci. **21**(4) (2019), #7, 15 pp. (`arXiv:1803.05051`).
- **[FF87]** P. Frankl and Z. Füredi, *Exact solution of some Turán-type problems*, J. Combin. Theory Ser. A **45**(2) (1987), 226–262.
- **[FJ14]** Z. Füredi and T. Jiang, *Hypergraph Turán numbers of linear cycles*, J. Combin. Theory Ser. A **123**(1) (2014), 252–270.
- **[FJS14]** Z. Füredi, T. Jiang, and R. Seiver, *Exact solution of the hypergraph Turán problem for $k$-uniform linear paths*, Combinatorica **34**(3) (2014), 299–322.
- **[GR12]** A. Gyárfás and G. Raeisi, *The Ramsey number of loose triangles and quadrangles in hypergraphs*, Electron. J. Combin. **19**(2) (2012), #P30, 9 pp.
- **[JPR16]** E. Jackowska, J. Polcyn, and A. Ruciński, *Turán numbers for 3-uniform linear paths of length 3*, Electron. J. Combin. **23**(2) (2016), #P2.30, 18 pp.
- **[KMV15]** A. Kostochka, D. Mubayi, and J. Verstraëte, *Turán problems and shadows I: Paths and cycles*, J. Combin. Theory Ser. A **129** (2015), 57–79.
- **[LPR18]** T. Łuczak, J. Polcyn, and A. Ruciński, *On multicolor Ramsey numbers for loose $k$-paths of length three*, European J. Combin. **71** (2018), 43–50 (`arXiv:1703.09687`).
- **[OS17]** G. R. Omidi and M. Shahsiah, *Diagonal Ramsey numbers of loose cycles in uniform hypergraphs*, SIAM J. Discrete Math. **31**(3) (2017), 1634–1669.
- **[Rad26]** S. P. Radziszowski, *Small Ramsey Numbers*, Electron. J. Combin., Dynamic Survey DS1, Revision #18 (April 24, 2026).
