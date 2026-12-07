# Refutation of the Zhang–Chen Wheel–Clique Ramsey Conjecture and Explicit Asymmetric Local Lemma Bounds for All Wheels

## Abstract

Let $W_m := K_1 + C_{m - 1}$ denote the wheel graph on $m$ vertices ($m \ge 4$). Using a blow-up construction, Zhang and Chen (2026; recorded in Radziszowski's Dynamic Survey DS1 rev. #18, §5.8) proved that $R(W_5, K_n) \ge 2 R(K_3, K_n) - 1$ and $R(W_7, K_n) \ge 2 R(K_4 - e, K_n) - 1$ for every positive integer $n$, and conjectured (Conjecture 1) that equality holds for all $n \ge 1$ in both relations.

We refute both parts of this conjecture by polynomial factors in $n$ and establish explicit finite integer thresholds beyond which both equalities fail permanently. Specifically:

1. **Wheel combinatorics and strict $2$-balancedness (Theorem 1.1).** For every integer $m \ge 5$, $|\mathrm{Aut}(W_m)| = 2(m - 1)$, every fixed edge of $K_N$ lies in exactly $c_m(N) = 2(N - 2)_{m - 2}$ copies of $W_m$ (split equally between spoke and rim incidences), and $W_m$ is strictly $2$-balanced with $m_2(W_m) = \frac{2m - 3}{m - 2} = 2 + \frac{1}{m - 2}$, whereas every proper subgraph $F \subsetneq W_m$ on at least $3$ vertices satisfies $d_2(F) \le 2$.
2. **Self-contained explicit Asymmetric Lovász Local Lemma lower bound (Theorem 1.2).** For every $m \ge 5$ and every $n \ge 3$, we prove an explicit, non-asymptotic Local Lemma criterion yielding $R(W_m, K_n) = \Omega_m\!\left((n / \ln n)^{(2m - 3)/(m - 2)}\right)$ with explicit constants. We also note why standard first-moment alteration fails to separate $R(W_m, K_n)$ from $n^2$: every wheel satisfies $e(W_m)/(v(W_m) - 1) = 2$, placing it precisely on the quadratic threshold where alteration gives only $\Omega(n^2 / (\ln n)^2)$, whereas the $2$-density $m_2(W_m) > 2$ breaks through quadratically.
3. **Asymptotic polynomial refutation and certified finite thresholds (Theorems 1.3–1.4).** Combining Theorem 1.2 with Shearer's upper bound on $R(K_3, K_n)$ and Li–Rousseau's upper bound on $R(K_4 - e, K_n)$ gives
   $$\frac{R(W_5, K_n)}{2 R(K_3, K_n) - 1} = \Omega\!\left(\frac{n^{1/3}}{(\ln n)^{4/3}}\right), \qquad \frac{R(W_7, K_n)}{2 R(K_4 - e, K_n) - 1} = \Omega\!\left(\frac{n^{1/5}}{(\ln n)^{6/5}}\right),$$
   and more generally $R(W_m, K_n) / \max\{R(K_3, K_n), R(K_4 - e, K_n)\} \to \infty$ for every $m \ge 5$. Moreover, using exact zero-float rational arithmetic and verified monotonicity arguments, we certify explicit finite refutation thresholds:
   - $R(W_5, K_n) > 2 R(K_3, K_n) - 1$ for every integer $n \ge 10^{10}$ (via Theorem 1.2 and Shearer's 1983 bound), and for every $n \ge 10^{15}$ by a completely self-contained proof using only $R(K_3, K_n) \le \binom{n + 1}{2}$;
   - $R(W_7, K_n) > 2 R(K_4 - e, K_n) - 1$ for every integer $n \ge 10^{27}$ by a completely self-contained proof using only the elementary inductive bound $R(K_4 - e, K_n) \le n^2$.

---

## 1. Introduction and Main Results

For simple graphs $G$ and $H$, the two-color Ramsey number $R(G, H)$ is the least positive integer $N$ such that every graph on $N$ vertices contains either $G$ as a subgraph or an independent set of order $n$ when $H = K_n$ (equivalently, every red–blue edge-coloring of $K_N$ contains a red $G$ or a blue $H$). Throughout this paper we follow the convention of Radziszowski's Dynamic Survey DS1 [Rad26, §5.8] and Zhang–Chen [ZC26]: for $m \ge 4$, the wheel graph $W_m := K_1 + C_{m - 1}$ has $v(W_m) = m$ vertices (one *hub* vertex adjacent to all $m - 1$ *rim* vertices) and $e(W_m) = 2(m - 1)$ edges ($m - 1$ *spokes* and $m - 1$ *rim edges*). The diamond graph $K_4 - e$ (also denoted $B_2$, the two-page book) has $4$ vertices and $5$ edges.

In [ZC26, Theorem 7], Zhang and Chen introduced a blow-up construction proving that for every positive integer $n$,
$$R(W_5, K_n) \ge 2 R(K_3, K_n) - 1, \qquad R(W_6, K_n) \ge 2 R(K_3, K_n) - 1, \qquad R(W_7, K_n) \ge 2 R(K_4 - e, K_n) - 1.$$
Observing that the first inequality is tight for $1 \le n \le 5$ (giving $1, 5, 11, 17, 27$) and the third is tight for $1 \le n \le 4$ (giving $1, 7, 13, 21$), Zhang and Chen proposed the following conjecture (recorded in [Rad26, §5.8]).

**Conjecture 1 ([ZC26, Conjecture 1]).** *For all positive integers $n$,*
$$R(W_5, K_n) = 2 R(K_3, K_n) - 1 \qquad \text{and} \qquad R(W_7, K_n) = 2 R(K_4 - e, K_n) - 1.$$

Both halves of Conjecture 1 are false for all sufficiently large $n$, and indeed fail by polynomial factors in $n$. While the qualitative asymptotic separation follows from combining Spencer's asymmetric Lovász Local Lemma framework [Spe77] with the quadratic-over-logarithmic upper bounds of Shearer [She83] and Li–Rousseau [LR96], neither the wheel specialization nor any explicit constants or finite failure thresholds have been established in print. Our contribution here is a completely self-contained, fully explicit treatment: we determine the exact edge-incidence counts and strict $2$-balancedness of all wheels $W_m$ ($m \ge 5$), derive a closed-form non-asymptotic Local Lemma criterion with sharp explicit constants, and certify explicit finite integer thresholds beyond which both parts of Conjecture 1 fail permanently.

For a graph $H$ with $v(H) \ge 3$, define its $2$-density and maximum $2$-density by
$$d_2(H) := \frac{e(H) - 1}{v(H) - 2}, \qquad m_2(H) := \max_{\substack{F \subseteq H \\ v(F) \ge 3}} d_2(F).$$
A graph $H$ with $v(H) \ge 3$ is called *strictly $2$-balanced* if $d_2(F) < d_2(H)$ for every proper subgraph $F \subsetneq H$ with $v(F) \ge 3$. We write $(a)_k := \prod_{j=0}^{k - 1} (a - j)$ for the falling factorial and $e_{\mathrm{nat}} := \exp(1)$ for Euler's constant (to avoid collision with edge counts $e$).

**Theorem 1.1 (Exact wheel combinatorics and strict $2$-balancedness).** *Let $m \ge 5$ be an integer.*
1. *The automorphism group of $W_m$ is isomorphic to the dihedral group $D_{m - 1}$ of order $2(m - 1)$.*
2. *For every integer $N \ge m$, $K_N$ contains exactly $(N)_m / (2(m - 1))$ unlabeled copies of $W_m$, and each fixed edge $e_0 \in E(K_N)$ lies in exactly*
   $$c_m(N) = 2 (N - 2)_{m - 2} < 2 N^{m - 2}$$
   *copies of $W_m$, consisting of $(N - 2)_{m - 2}$ copies in which $e_0$ is a spoke and $(N - 2)_{m - 2}$ copies in which $e_0$ is a rim edge.*
3. *The wheel $W_m$ is strictly $2$-balanced with*
   $$m_2(W_m) = d_2(W_m) = \frac{2m - 3}{m - 2} = 2 + \frac{1}{m - 2} > 2,$$
   *and every proper subgraph $F \subsetneq W_m$ with $v(F) \ge 3$ satisfies $d_2(F) \le 2$.*

**Theorem 1.2 (Self-contained explicit Asymmetric LLL criterion for $R(W_m, K_n)$).** *Let $m \ge 5$, set $e := 2(m - 1)$, and let $N \ge n \ge 3$ be integers. Let $\alpha > 1$ and $\beta \in (0, 1)$, and define*
$$p := \left(2 e \alpha N^{m - 2}\right)^{-\frac{1}{e - 1}}, \qquad x := \alpha p^e, \qquad y := \frac{\beta}{\binom{N}{n}}.$$
*If $p < 1$, $x < 1$, $y < 1$, and*
$$\text{(LLL-1)} \qquad (1 - p)(1 - \beta) \ge \frac{1}{\alpha},$$
$$\text{(LLL-2)} \qquad \binom{n}{2} p \left(1 - \frac{1}{e(1 - x)}\right) \ge n \ln\!\left(\frac{e_{\mathrm{nat}} N}{n}\right) + \ln\!\left(\frac{1}{\beta}\right) + \frac{\beta}{1 - y},$$
*then $R(W_m, K_n) > N$. Consequently, for every fixed $m \ge 5$,*
$$R(W_m, K_n) \ge \left(c_m^* - o(1)\right) \left(\frac{n}{\ln n}\right)^{\frac{2m - 3}{m - 2}} \qquad (n \to \infty),$$
*where*
$$c_m^* := \big(4(m - 1)\big)^{-\frac{1}{m - 2}} \left(\frac{(2m - 3)(m - 2)}{4(m - 1)^2}\right)^{\frac{2m - 3}{m - 2}} > 0.$$

*Remark 1.1 (Comparison with the $H$-free process and with elementary alteration).* Because Theorem 1.1(3) proves that $W_m$ is strictly $2$-balanced for all $m \ge 5$, the $H$-free process minimum-degree and Turán theorem of Bohman and Keevash [BK10, Theorem 1.1] applies directly to $W_m$ (while [BK10, Theorems 1.2–1.3] establish the corresponding logarithmic improvements for $R(K_s, K_n)$ and $R(C_\ell, K_n)$). We do not rely on [BK10] for any proof below; Theorem 1.2 is completely self-contained and yields explicit finite thresholds. Conversely, standard first-moment alteration (deleting one vertex from each copy of $W_m$ in $G(N, p)$) relies on $e(W_m)/(v(W_m) - 1) = 2(m - 1)/(m - 1) = 2$ for every $m \ge 4$, yielding only $R(W_m, K_n) = \Omega(n^2 / (\ln n)^2)$, which cannot even separate $R(W_m, K_n)$ from $R(K_3, K_n) = \Theta(n^2 / \ln n)$. The Local Lemma's $2$-density exponent $m_2(W_m) = 2 + \frac{1}{m - 2}$ is therefore essential to breaking the quadratic barrier.

**Theorem 1.3 (Asymptotic polynomial refutation of Zhang–Chen Conjecture 1 and all wheels $W_m$).**
1. *For $W_5$ ($m_2(W_5) = 7/3$),*
   $$\frac{R(W_5, K_n)}{2 R(K_3, K_n) - 1} = \Omega\!\left(\frac{n^{1/3}}{(\ln n)^{4/3}}\right) \longrightarrow \infty \qquad (n \to \infty).$$
2. *For $W_7$ ($m_2(W_7) = 11/5$),*
   $$\frac{R(W_7, K_n)}{2 R(K_4 - e, K_n) - 1} = \Omega\!\left(\frac{n^{1/5}}{(\ln n)^{6/5}}\right) \longrightarrow \infty \qquad (n \to \infty).$$
3. *More generally, for every integer $m \ge 5$ and every constant $C > 0$,*
   $$R(W_m, K_n) > C \cdot \max\!\big\{R(K_3, K_n),\, R(K_4 - e, K_n)\big\}$$
   *for all sufficiently large $n$, with separation factor $\Omega_m\!\big(n^{1/(m - 2)} / (\ln n)^{(m - 1)/(m - 2)}\big)$.*

**Theorem 1.4 (Explicit certified finite thresholds).**
1. *(Via Shearer's 1983 upper bound on $R(K_3, K_n)$.) For every integer $n \ge 10^{10}$,*
   $$R(W_5, K_n) > 2 R(K_3, K_n) - 1.$$
2. *(Completely self-contained elementary proof, using only $R(K_3, K_n) \le \binom{n + 1}{2}$.) For every integer $n \ge 10^{15}$,*
   $$R(W_5, K_n) > 2 R(K_3, K_n) - 1.$$
3. *(Completely self-contained elementary proof, using only $R(K_4 - e, K_n) \le n^2$.) For every integer $n \ge 10^{27}$,*
   $$R(W_7, K_n) > 2 R(K_4 - e, K_n) - 1.$$

Table 1 summarizes the small exact values cited by Zhang–Chen [ZC26] alongside our refutation exponents and explicit thresholds.

| Graph $W_m$ | $m_2(W_m)$ | Conjectured formula [ZC26] | Small exact agreement | Proved asymptotic ratio | Certified threshold |
| :--- | :---: | :--- | :--- | :--- | :--- |
| $W_5$ | $7/3$ | $2 R(K_3, K_n) - 1$ | $1 \le n \le 5$ ($1, 5, 11, 17, 27$) | $\Omega(n^{1/3} / (\ln n)^{4/3})$ | $n \ge 10^{10}$ (Shearer); $n \ge 10^{15}$ (elem.) |
| $W_7$ | $11/5$ | $2 R(K_4 - e, K_n) - 1$ | $1 \le n \le 4$ ($1, 7, 13, 21$) | $\Omega(n^{1/5} / (\ln n)^{6/5})$ | $n \ge 10^{27}$ (elem.) |
| $W_m$ ($m \ge 5$) | $2 + \frac{1}{m - 2}$ | — | — | $\Omega_m\!\big(n^{1/(m - 2)} / (\ln n)^{(m - 1)/(m - 2)}\big)$ vs. $R(K_3, K_n), R(K_4 - e, K_n)$ | Explicit via Theorem 1.2 |

*Table 1. Summary of wheel $2$-densities, conjectured formulas, known small agreements [Rad26, ZC26], asymptotic separation factors, and certified finite refutation thresholds.*

Note that the smallest open values $R(W_5, K_6) \in \{35, 36\}$ and $R(W_5, K_7) \in [45, 50]$ [Rad26, §5.8], as well as $R(W_7, K_5) \ge 31$ [ZC26, Table 2], remain undetermined; finding the exact smallest counterexample $n$ for either part of Conjecture 1 is an interesting computational question left open here.

---

## 2. Wheel Automorphisms, Edge-Incidence Counts, and Strict $2$-Balancedness

*Proof of Theorem 1.1.* Let $m \ge 5$, and label the vertices of $W_m$ as $\{h, v_1, \dots, v_{m - 1}\}$ where $h$ is the hub and $(v_1, \dots, v_{m - 1})$ is the rim cycle $C_{m - 1}$.

**(1) Automorphisms.** The hub $h$ has degree $m - 1 \ge 4$, while every rim vertex $v_i$ has degree $3$. Hence every automorphism of $W_m$ fixes $h$ and restricts to an automorphism of the induced rim cycle $C_{m - 1}$. Conversely, every automorphism of $C_{m - 1}$ extends uniquely to an automorphism of $W_m$ fixing $h$. Thus $\mathrm{Aut}(W_m) \cong \mathrm{Aut}(C_{m - 1}) \cong D_{m - 1}$, which has order $2(m - 1)$.

**(2) Total copy count and edge-incidence count.** By the orbit–stabilizer theorem, the number of unlabeled subgraphs of $K_N$ ($N \ge m$) isomorphic to $W_m$ is
$$\frac{(N)_m}{|\mathrm{Aut}(W_m)|} = \frac{(N)_m}{2(m - 1)}.$$
Fix an edge $e_0 = \{u, v\} \in E(K_N)$. Because the hub $h$ is uniquely determined in every copy of $W_m$ ($m \ge 5$), any copy of $W_m$ containing $e_0$ uses $e_0$ either as a spoke or as a rim edge, and these two cases are disjoint:

- *Spoke incidence:* Choose which of $u, v$ is the hub ($2$ choices); the other endpoint is a rim vertex. Choose the remaining $m - 2$ rim vertices in cyclic order around $C_{m - 1}$ starting from that rim vertex in $(N - 2)_{m - 2}$ ways; reversing the orientation of the rim cycle produces the same unlabeled wheel, dividing by $2$. This yields $2 \cdot \frac{1}{2}(N - 2)_{m - 2} = (N - 2)_{m - 2}$ copies.
- *Rim incidence:* Choose the hub $h \in V(K_N) \setminus \{u, v\}$ in $N - 2$ ways, and choose the remaining $m - 3$ rim vertices in order along the path from $u$ to $v$ around $C_{m - 1} - e_0$ in $(N - 3)_{m - 3}$ ways. Because $u$ and $v$ are distinct labeled endpoints of the path, no orientation reversal identifies distinct sequences. This yields $(N - 2)(N - 3)_{m - 3} = (N - 2)_{m - 2}$ copies.

Summing the two orbits gives $c_m(N) = 2(N - 2)_{m - 2}$. (As a consistency check, $c_m(N) \cdot \binom{N}{2} = (N)_m = 2(m - 1) \cdot \frac{(N)_m}{2(m - 1)}$, matching double counting over pairs $(e_0, S)$ with $e_0 \in E(S)$.) Since $N - j < N$ for every $j \ge 2$ and $m - 2 \ge 3$, we have $c_m(N) < 2 N^{m - 2}$.

**(3) Strict $2$-balancedness.** For the full wheel, $v(W_m) = m$ and $e(W_m) = 2(m - 1)$, so
$$d_2(W_m) = \frac{2(m - 1) - 1}{m - 2} = \frac{2m - 3}{m - 2} = 2 + \frac{1}{m - 2} > 2.$$
Now let $F \subsetneq W_m$ be any proper subgraph with $k := v(F) \ge 3$. We consider three exhaustive cases:

- *Case 1: $k = m$.* Because $F$ is a proper subgraph of $W_m$, $e(F) \le e(W_m) - 1 = 2m - 3$, so
  $$d_2(F) = \frac{e(F) - 1}{m - 2} \le \frac{2m - 4}{m - 2} = 2.$$
- *Case 2: $3 \le k \le m - 1$ and $h \notin V(F)$.* Then $F$ is a subgraph of the rim cycle $C_{m - 1}$. If $k = m - 1$, then $e(F) \le m - 1$ and (using $m \ge 5$, so $m - 3 \ge 2$)
  $$d_2(F) \le \frac{m - 2}{m - 3} = 1 + \frac{1}{m - 3} \le \frac{3}{2} < 2.$$
  If $3 \le k \le m - 2$, then $F$ is a proper subgraph of $C_{m - 1}$ on fewer than $m - 1$ vertices, hence a forest, so $e(F) \le k - 1$ and $d_2(F) \le \frac{k - 2}{k - 2} = 1 < 2$.
- *Case 3: $3 \le k \le m - 1$ and $h \in V(F)$.* Then $F - h$ is a subgraph of $C_{m - 1}$ on $k - 1 \le m - 2$ vertices, hence a forest, so $e(F - h) \le (k - 1) - 1 = k - 2$. Since $h$ has at most $k - 1$ edges to $V(F) \setminus \{h\}$,
  $$e(F) = e(F - h) + d_F(h) \le (k - 2) + (k - 1) = 2k - 3,$$
  and therefore
  $$d_2(F) = \frac{e(F) - 1}{k - 2} \le \frac{2k - 4}{k - 2} = 2.$$

In every case $d_2(F) \le 2 < 2 + \frac{1}{m - 2} = d_2(W_m)$ (with equality $d_2(F) = 2$ attained, for example, by any triangle $K_3 \subset W_m$ or by $W_m$ minus a single edge). Hence $m_2(W_m) = d_2(W_m) = (2m - 3)/(m - 2)$ and $W_m$ is strictly $2$-balanced. $\square$

---

## 3. Self-Contained Explicit Asymmetric LLL and Upper Bounds

We recall the asymmetric form of the Lovász Local Lemma (Erdős–Lovász [EL75]; Spencer [Spe77, Theorem 1.1], restated with $z_i = 1 - x_i$): if $\{E_i\}_{i \in I}$ is a finite family of events in a probability space with dependency graph $\Gamma = (I, E(\Gamma))$ (meaning each $E_i$ is mutually independent of $\{E_j : j \notin N_\Gamma[i]\}$), and if there exist numbers $z_i \in [0, 1)$ such that
$$\Pr[E_i] \le z_i \prod_{j \in N_\Gamma(i)} (1 - z_j) \qquad \text{for every } i \in I,$$
then $\Pr\!\left[\bigcap_{i \in I} \overline{E_i}\right] \ge \prod_{i \in I} (1 - z_i) > 0$.

*Proof of Theorem 1.2.* Let $G \sim G(N, p)$ be the Erdős–Rényi random graph on vertex set $[N]$ in which each edge of $K_N$ is included independently with probability $p \in (0, 1)$. For each unlabeled copy $S$ of $W_m$ in $K_N$, let $A_S$ be the event $S \subseteq G$, so $\Pr[A_S] = p^e$ where $e = 2(m - 1)$. For each $n$-subset $T \in \binom{[N]}{n}$, let $B_T$ be the event that $T$ is an independent set in $G$, so $\Pr[B_T] = (1 - p)^{\binom{n}{2}}$.

Define the dependency graph $\Gamma$ by making two distinct events adjacent if and only if the edge sets on which they depend (respectively $E(S)$ for $A_S$ and $\binom{T}{2}$ for $B_T$) share at least one edge of $K_N$. Because edge indicators in $G(N, p)$ are mutually independent, each event is mutually independent of all events outside its closed neighborhood in $\Gamma$. By Theorem 1.1(2), the neighborhood sizes in $\Gamma$ satisfy:
- Each $A_S$ shares an edge with at most $d_{AA} \le e \cdot (c_m(N) - 1) < 2 e N^{m - 2}$ other events $A_{S'}$, and with at most $d_{AB} \le \binom{N}{n}$ events $B_T$.
- Each $B_T$ shares an edge with at most $d_{BA} \le \binom{n}{2} c_m(N) < n(n - 1) N^{m - 2}$ events $A_S$, and with at most $d_{BB} \le \binom{N}{n} - 1 < \binom{N}{n}$ other events $B_{T'}$.

Assign weight $x := \alpha p^e \in (0, 1)$ to every Type-$A$ event $A_S$, and weight $y := \beta / \binom{N}{n} \in (0, 1)$ to every Type-$B$ event $B_T$. By our choice $p = (2 e \alpha N^{m - 2})^{-1/(e - 1)}$, we have the exact identity
$$2 e \alpha N^{m - 2} p^{e - 1} = 1,$$
which yields the two cancellations
$$d_{AA} x < (2 e N^{m - 2})(\alpha p^e) = p, \qquad d_{BA} x < n(n - 1) N^{m - 2} (\alpha p^e) = \frac{\binom{n}{2}}{e} p.$$

**Verification of the Type-$A$ LLL inequality.** We require $p^e \le x (1 - x)^{d_{AA}} (1 - y)^{d_{AB}}$, which after dividing by $x = \alpha p^e$ is equivalent to $(1 - x)^{d_{AA}} (1 - y)^{d_{AB}} \ge 1/\alpha$. By Bernoulli's inequality ($(1 - u)^k \ge 1 - ku$ for $u \in [0, 1]$ and integer $k \ge 0$),
$$(1 - x)^{d_{AA}} \ge 1 - d_{AA} x > 1 - p > 0, \qquad (1 - y)^{d_{AB}} \ge 1 - d_{AB} y \ge 1 - \binom{N}{n}\frac{\beta}{\binom{N}{n}} = 1 - \beta > 0.$$
Multiplying these two positive lower bounds and invoking (LLL-1) gives $(1 - x)^{d_{AA}} (1 - y)^{d_{AB}} > (1 - p)(1 - \beta) \ge 1/\alpha$.

**Verification of the Type-$B$ LLL inequality.** We require $(1 - p)^{\binom{n}{2}} \le y (1 - x)^{d_{BA}} (1 - y)^{d_{BB}}$. Using the elementary inequalities $1 - p \le \exp(-p)$ (all $p \in \mathbb{R}$) and
$$1 - u = \exp\!\left(-\sum_{j = 1}^{\infty} \frac{u^j}{j}\right) \ge \exp\!\left(-\sum_{j = 1}^{\infty} u^j\right) = \exp\!\left(-\frac{u}{1 - u}\right) \qquad (u \in [0, 1)),$$
we obtain
$$(1 - p)^{\binom{n}{2}} \le \exp\!\left(-\binom{n}{2} p\right)$$
and
$$y (1 - x)^{d_{BA}} (1 - y)^{d_{BB}} \ge \frac{\beta}{\binom{N}{n}} \exp\!\left(-\frac{d_{BA} x}{1 - x} - \frac{d_{BB} y}{1 - y}\right).$$
Using $d_{BA} x < \frac{\binom{n}{2}}{e} p$, $d_{BB} y < \beta$, and the elementary binomial bound $\binom{N}{n} \le N^n / n! < (e_{\mathrm{nat}} N / n)^n$ (since $e_{\mathrm{nat}}^n = \sum_{j \ge 0} n^j / j! > n^n / n!$), taking negative natural logarithms shows that the Type-$B$ condition holds whenever
$$\binom{n}{2} p \ge n \ln\!\left(\frac{e_{\mathrm{nat}} N}{n}\right) + \ln\!\left(\frac{1}{\beta}\right) + \frac{\binom{n}{2} p}{e(1 - x)} + \frac{\beta}{1 - y},$$
which rearranges directly to (LLL-2). By the Asymmetric Lovász Local Lemma, there exists a $W_m$-free graph on $N$ vertices with independence number less than $n$, proving $R(W_m, K_n) > N$.

**Asymptotic corollary.** Fix $m \ge 5$, let $\varepsilon \in (0, 1/4)$ be arbitrarily small, set $\alpha = 1 + \varepsilon$ and $\beta = \varepsilon/2$, and choose
$$N = \left\lfloor c \left(\frac{n}{\ln n}\right)^{\frac{2m - 3}{m - 2}} \right\rfloor.$$
Then $p = (2 e \alpha N^{m - 2})^{-1/(e - 1)} \to 0$, $x = \alpha p^e \to 0$, and $y \to 0$ as $n \to \infty$, so (LLL-1) holds for all large $n$ since $(1 - p)(1 - \varepsilon/2) \to 1 - \varepsilon/2 > 1/(1 + \varepsilon)$. Dividing (LLL-2) by $n$, the left-hand side is
$$\left(\frac{1}{2} - o(1)\right)\left(1 - \frac{1}{e}\right) n p = \left(\frac{2m - 3}{4(m - 1)} - o(1)\right) (2 e \alpha)^{-1/(2m - 3)} c^{-(m - 2)/(2m - 3)} \ln n,$$
while the right-hand side is $\ln(e_{\mathrm{nat}} N / n) + o(1) = \left(\frac{m - 1}{m - 2} + o(1)\right) \ln n$. Thus (LLL-2) holds for all large $n$ whenever
$$c^{\frac{m - 2}{2m - 3}} < \frac{(2m - 3)(m - 2)}{4(m - 1)^2} \cdot \big(4(m - 1)\alpha\big)^{-\frac{1}{2m - 3}}.$$
Raising both sides to the power $\frac{2m - 3}{m - 2}$ and letting $\varepsilon \to 0^+$ (so $\alpha \to 1^+$) gives $R(W_m, K_n) > c (n / \ln n)^{(2m - 3)/(m - 2)}$ for every $0 < c < c_m^*$ and all sufficiently large $n$, where
$$c_m^* = \big(4(m - 1)\big)^{-\frac{1}{m - 2}} \left(\frac{(2m - 3)(m - 2)}{4(m - 1)^2}\right)^{\frac{2m - 3}{m - 2}}.$$
$\square$

---

### 3.1. Upper Bounds on $R(K_3, K_n)$ and $R(K_4 - e, K_n)$

We record both completely self-contained elementary upper bounds and the sharp $O(n^2 / \ln n)$ bounds from the literature.

**Lemma 3.1 (Self-contained elementary upper bounds).** *For every integer $n \ge 1$,*
$$R(K_3, K_n) \le \binom{n + 1}{2} \qquad \text{and} \qquad R(K_4 - e, K_n) \le n^2.$$

*Proof.* The first bound is the classical Erdős–Szekeres bound ($R(K_3, K_1) = 1$, and deleting any vertex together with its independent neighborhood in a triangle-free graph gives $R(K_3, K_n) \le R(K_3, K_{n - 1}) + n$).

For the second bound, we induct on $n \ge 1$. For $n = 1$, $R(K_4 - e, K_1) = 1 = 1^2$. Assume $n \ge 2$ and $R(K_4 - e, K_{n - 1}) \le (n - 1)^2$. Let $G$ be a $(K_4 - e)$-free graph on $N$ vertices with $\alpha(G) \le n - 1$. For any vertex $v \in V(G)$, the induced subgraph $G[N(v)]$ cannot contain a path $P_3$ on $3$ vertices, because any $P_3$ in $N(v)$ together with $v$ forms a copy of $K_4 - e$. Consequently, every connected component of $G[N(v)]$ is either an isolated vertex $K_1$ or an isolated edge $K_2$. In particular, $G[N(v)]$ is $2$-colorable, so $\alpha(G[N(v)]) \ge \lceil d(v) / 2 \rceil$. Since $\alpha(G) \le n - 1$, it follows that $d(v) \le 2(n - 1)$ for every $v \in V(G)$.

Pick any vertex $v_0 \in V(G)$ and set $G' := G - (\{v_0\} \cup N(v_0))$. Then $G'$ is $(K_4 - e)$-free, has order $|V(G')| \ge N - (1 + 2(n - 1)) = N - (2n - 1)$, and satisfies $\alpha(G') \le n - 2$ (adding $v_0$ to any independent set of $G'$ yields an independent set of $G$). By the induction hypothesis, $|V(G')| \le R(K_4 - e, K_{n - 1}) - 1 \le (n - 1)^2 - 1$, so
$$N \le (n - 1)^2 - 1 + (2n - 1) = n^2 - 1,$$
proving $R(K_4 - e, K_n) \le n^2$. $\square$

**Lemma 3.2 (Shearer's explicit upper bound for $R(K_3, K_n)$).** *For every integer $n \ge 4$,*
$$R(K_3, K_n) \le \left\lfloor \frac{(n - 2)^2}{\ln(n - 1) - 1} \right\rfloor + 1, \qquad 2 R(K_3, K_n) - 1 \le \left\lfloor \frac{2 n^2}{\ln(n - 1) - 1} \right\rfloor.$$

*Proof.* By Shearer [She83, Theorem 1], every triangle-free graph $G$ on $M$ vertices with average degree $d \ge 0$ satisfies $\alpha(G) \ge M f(d)$, where
$$f(d) := \frac{d \ln d - d + 1}{(d - 1)^2} \quad (d \neq 1), \qquad f(1) := \frac{1}{2}, \qquad f(0) := 1.$$
Observe that for every $d \ge 0$,
$$f(d) = \int_0^1 \frac{1 - t}{1 + (d - 1) t}\, dt.$$
(For $d \neq 1$, writing $\frac{1 - t}{1 + (d - 1)t} = \frac{d}{(d - 1)(1 + (d - 1)t)} - \frac{1}{d - 1}$ integrates directly to $\frac{d \ln d}{(d - 1)^2} - \frac{1}{d - 1} = f(d)$; for $d = 1$ it gives $\int_0^1 (1 - t)\,dt = \frac{1}{2}$, and for $d = 0$ it gives $\int_0^1 1\,dt = 1$.) For each $t \in (0, 1)$, the integrand is positive and strictly decreasing in $d$, so $f$ is strictly decreasing on $[0, \infty)$.

Now let $n \ge 4$ and let $G$ be a triangle-free graph on $M := R(K_3, K_n) - 1$ vertices with $\alpha(G) \le n - 1$. Because every vertex neighborhood in $G$ is independent, $\Delta(G) \le n - 1$ and hence $d \le n - 1$. Since $n - 1 \ge 3 > e_{\mathrm{nat}}$, we have $\ln(n - 1) - 1 > 0$. By monotonicity of $f$,
$$n - 1 \ge \alpha(G) \ge M f(n - 1) = M \frac{(n - 1)(\ln(n - 1) - 1) + 1}{(n - 2)^2} > M \frac{(n - 1)(\ln(n - 1) - 1)}{(n - 2)^2}.$$
Dividing by $n - 1$ gives $M < \frac{(n - 2)^2}{\ln(n - 1) - 1}$, so $R(K_3, K_n) = M + 1 \le \lfloor (n - 2)^2 / (\ln(n - 1) - 1) \rfloor + 1$. Consequently,
$$2 R(K_3, K_n) - 1 \le \frac{2(n - 2)^2}{\ln(n - 1) - 1} + 1 < \frac{2 n^2}{\ln(n - 1) - 1},$$
where the final strict inequality is equivalent to $\ln(n - 1) - 1 < 8n - 8$, which holds for every $n \ge 4$ since $\ln(n - 1) < n - 1 \le 8n - 7$. Because $2 R(K_3, K_n) - 1$ is an integer, $2 R(K_3, K_n) - 1 \le \lfloor 2 n^2 / (\ln(n - 1) - 1) \rfloor$. $\square$

For the sharper asymptotic ratio on $W_7$, we also cite the theorem of Li and Rousseau [LR96] (noting that $K_4 - e = B_2$):
$$R(K_4 - e, K_n) = R(B_2, K_n) \le (2 + o(1)) \frac{n^2}{\ln n} \qquad (n \to \infty).$$
We use [LR96] solely for the asymptotic logarithmic factor in Theorem 1.3(2)–(3); our finite threshold for $W_7$ in Theorem 1.4(3) uses only the self-contained Lemma 3.1.

---

## 4. Proofs of Theorems 1.3 and 1.4

*Proof of Theorem 1.3.* By Theorem 1.2, for every fixed $m \ge 5$,
$$R(W_m, K_n) = \Omega_m\!\left(\left(\frac{n}{\ln n}\right)^{\frac{2m - 3}{m - 2}}\right) = \Omega_m\!\left(\frac{n^{2 + \frac{1}{m - 2}}}{(\ln n)^{2 + \frac{1}{m - 2}}}\right).$$
By Lemma 3.2 (Shearer [She83]), $2 R(K_3, K_n) - 1 \le (2 + o(1)) n^2 / \ln n$, and by Li–Rousseau [LR96], $2 R(K_4 - e, K_n) - 1 \le (4 + o(1)) n^2 / \ln n$. Dividing the lower bound by the upper bound cancels $n^2$ and one factor of $\ln n$, giving
$$\frac{R(W_m, K_n)}{\max\{R(K_3, K_n),\, R(K_4 - e, K_n)\}} = \Omega_m\!\left(\frac{n^{\frac{1}{m - 2}}}{(\ln n)^{1 + \frac{1}{m - 2}}}\right) = \Omega_m\!\left(\frac{n^{\frac{1}{m - 2}}}{(\ln n)^{\frac{m - 1}{m - 2}}}\right) \longrightarrow \infty.$$
Setting $m = 5$ gives $\Omega(n^{1/3} / (\ln n)^{4/3})$ for Part 1, and setting $m = 7$ gives $\Omega(n^{1/5} / (\ln n)^{6/5})$ for Part 2. $\square$

*Proof of Theorem 1.4.* In all three parts we set $\alpha := 101/100$ and $\beta := 1/200$, and apply Theorem 1.2 to an explicit integer sequence $N(n)$ satisfying $2 R(H, K_n) - 1 \le N(n)$ for all $n \ge N_0$.

### Part (1): $R(W_5, K_n) > 2 R(K_3, K_n) - 1$ for all $n \ge N_0 := 10^{10}$

By Lemma 3.2, for every $n \ge 4$ we have $2 R(K_3, K_n) - 1 \le N(n) := \lfloor \phi(n) \rfloor$, where $\phi(x) := 2x^2 / (\ln(x - 1) - 1)$.

- *Strict monotonicity of $N(n)$, $p(n)$, $x(n)$, $y(n)$.* For real $x \ge 10^{10}$, we have $\ln(x - 1) - 1 > 22$ and $x / (x - 1) < 2$, so
  $$\phi'(x) = \frac{4x(\ln(x - 1) - 1) - 2x^2/(x - 1)}{(\ln(x - 1) - 1)^2} > \frac{4x(\ln(x - 1) - 2)}{(\ln(x - 1) - 1)^2} > \frac{2x}{\ln(x - 1) - 1} > 2 > 1.$$
  Hence $\phi(n + 1) - \phi(n) > 1$, so $N(n + 1) \ge N(n) + 1$ for every $n \ge N_0$. Consequently $p(n) = (16 \alpha N(n)^3)^{-1/7}$ and $x(n) = \alpha p(n)^8$ are strictly decreasing on $n \ge N_0$. Since $N(n) \ge 2n$ for $n \ge N_0$, we also have $\binom{N(n + 1)}{n + 1} \ge \binom{N(n) + 1}{n + 1} = \frac{N(n) + 1}{n + 1}\binom{N(n)}{n} > \binom{N(n)}{n}$, so $y(n) = \beta / \binom{N(n)}{n}$ is strictly decreasing on $n \ge N_0$ with $y(n) \le y(N_0) < \beta / 2 < 1/2$, giving $\beta / (1 - y(n)) < 2\beta$.
- *Verification of (LLL-1) for all $n \ge N_0$.* Since $p(n) \le p(N_0)$, it suffices to verify $(1 - p(N_0))(1 - \beta) \ge 1/\alpha$, which is certified in exact rational arithmetic by `src/verify_wheel_clique.py` (Check 4a).
- *Verification of (LLL-2) for all $n \ge N_0$.* Since $N(n) \le \phi(n) = 2 n^2 / (\ln(n - 1) - 1)$, we have $p(n) \ge (128 \alpha)^{-1/7} n^{-6/7} (\ln(n - 1) - 1)^{3/7}$. Dividing (LLL-2) by $n$ and using $(n - 1)/n \ge (N_0 - 1)/N_0$ and $x(n) \le x(N_0)$, we see that (LLL-2) holds for all $n \ge N_0$ provided
  $$C_{\mathrm{S}} \cdot h(n) \ge 1 \qquad \text{for all } n \ge N_0,$$
  where
  $$C_{\mathrm{S}} := \frac{N_0 - 1}{2 N_0}\left(1 - \frac{1}{8(1 - x(N_0))}\right)(128 \alpha)^{-1/7}, \qquad c_0 := \frac{\ln(1/\beta) + 2\beta}{N_0},$$
  and
  $$h(x) := \frac{x^{1/7} (\ln(x - 1) - 1)^{3/7}}{\ln\!\left(\frac{2 e_{\mathrm{nat}} x}{\ln(x - 1) - 1}\right) + c_0}.$$
  For $x \ge N_0 = 10^{10}$, the denominator $D(x) := \ln\!\left(\frac{2 e_{\mathrm{nat}} x}{\ln(x - 1) - 1}\right) + c_0$ is strictly increasing (since $\frac{d}{dx}\ln\frac{x}{\ln(x - 1) - 1} = \frac{1}{x} - \frac{1}{(x - 1)(\ln(x - 1) - 1)} \in (0, 1/x)$) and satisfies $D(x) \ge D(N_0) > 20 > 7$ (certified in Check 4a). Hence
  $$\frac{h'(x)}{h(x)} = \frac{1}{7x} + \frac{3}{7(x - 1)(\ln(x - 1) - 1)} - \frac{\frac{1}{x} - \frac{1}{(x - 1)(\ln(x - 1) - 1)}}{D(x)} > \frac{1}{7x} - \frac{1}{20x} > 0,$$
  so $h(x)$ is strictly increasing on $[N_0, \infty)$. Exact rational verification at $n = N_0 = 10^{10}$ (Check 4a) certifies $C_{\mathrm{S}} \cdot h(N_0) \ge 1.0195 > 1$ (using $N(N_0) < N_0^2 / 11$ so $\ln(e_{\mathrm{nat}} N(N_0) / N_0) < 1 + 10\ln 10 - \ln 11$). Hence (LLL-1) and (LLL-2) hold for every integer $n \ge 10^{10}$, yielding $R(W_5, K_n) > N(n) \ge 2 R(K_3, K_n) - 1$.

### Parts (2) and (3): Completely self-contained elementary thresholds for $W_5$ ($n \ge 10^{15}$) and $W_7$ ($n \ge 10^{27}$)

Set $(m, N_0, A) = (5, 10^{15}, 1001/1000)$ for Part (2) and $(m, N_0, A) = (7, 10^{27}, 2)$ for Part (3), and define $N(n) := \lfloor A n^2 \rfloor$. By Lemma 3.1:
- For Part (2), $2 R(K_3, K_n) - 1 \le n^2 + n - 1 \le \lfloor \frac{1001}{1000} n^2 \rfloor = N(n)$ for all $n \ge 1000$ (since $n - 1 \le n^2 / 1000$).
- For Part (3), $2 R(K_4 - e, K_n) - 1 \le 2 n^2 - 1 < 2 n^2 = N(n)$ for all $n \ge 1$.

In both parts, $n^2 \le N(n) \le A n^2$ and $N(n + 1) \ge N(n) + 1$ for all $n \ge N_0$, so $p(n)$, $x(n)$, and $y(n)$ are strictly decreasing on $n \ge N_0$ with $y(n) < 1/2$. Letting $e := 2(m - 1)$, we have $p(n) \ge (2 e \alpha A^{m - 2})^{-1/(e - 1)} n^{-2(m - 2)/(e - 1)}$. Dividing (LLL-2) by $n$, it suffices that
$$C_{\mathrm{L}} \cdot g(n) \ge 1 \qquad \text{for all } n \ge N_0,$$
where
$$C_{\mathrm{L}} := \frac{N_0 - 1}{2 N_0}\left(1 - \frac{1}{e(1 - x(N_0))}\right)(2 e \alpha A^{m - 2})^{-1/(e - 1)}, \qquad c_0 := \frac{\ln(1/\beta) + 2\beta}{N_0},$$
and
$$g(x) := \frac{x^{\frac{1}{e - 1}}}{\ln(e_{\mathrm{nat}} A x) + c_0}.$$
Differentiating $\ln g(x)$ gives
$$\frac{g'(x)}{g(x)} = \frac{1}{(e - 1) x} - \frac{1}{x(\ln(e_{\mathrm{nat}} A x) + c_0)} > 0 \quad \text{whenever } \ln(e_{\mathrm{nat}} A N_0) > e - 1 = 2m - 3.$$
Since $\ln(e_{\mathrm{nat}} A N_0) > 1 + 15 \ln 10 > 35 > 7$ for Part (2) and $\ln(e_{\mathrm{nat}} A N_0) > 1 + 27 \ln 10 > 63 > 11$ for Part (3), $g(x)$ is strictly increasing on $[N_0, \infty)$ in both cases. Exact zero-float rational verification in `src/verify_wheel_clique.py` certifies (LLL-1) and $C_{\mathrm{L}} \cdot g(N_0) > 1$ at $N_0$:
- Part (2) ($W_5$, $N_0 = 10^{15}$, Check 4b): $C_{\mathrm{L}} \cdot g(10^{15}) \ge 1.1489 > 1$;
- Part (3) ($W_7$, $N_0 = 10^{27}$, Check 4c): $C_{\mathrm{L}} \cdot g(10^{27}) \ge 1.1162 > 1$.

Thus Theorem 1.2 implies $R(W_5, K_n) > N(n) \ge 2 R(K_3, K_n) - 1$ for all $n \ge 10^{15}$ and $R(W_7, K_n) > N(n) \ge 2 R(K_4 - e, K_n) - 1$ for all $n \ge 10^{27}$. $\square$

---

## 5. Exact Zero-Float Verification Scope

The companion script `src/verify_wheel_clique.py` runs in under one second using only Python's standard library (`fractions`, `itertools`, `sys`), with zero floating-point literals or calls, zero true-division `/` operators, and zero `assert` statements. It performs five independent checks:

1. **Brute-force wheel combinatorics (Check 1).** Enumerates all permutations in $S_m$ and all unlabeled copies of $W_m$ in $K_N$ for $(m, N) \in \{(5, 5), (5, 6), (5, 7), (6, 6), (6, 7), (7, 7)\}$, verifying $|\mathrm{Aut}(W_m)| = 2(m - 1)$, total copy counts $(N)_m / (2(m - 1))$, and the exact spoke/rim edge-incidence split $c_m(N) = (N - 2)_{m - 2} + (N - 2)_{m - 2}$.
2. **Exhaustive strict $2$-balancedness (Check 2).** Enumerates all $2^{2(m - 1)} - 2$ proper non-empty edge-subsets of $W_5$ ($246$ with $v \ge 3$), $W_6$ ($1{,}012$ with $v \ge 3$), and $W_7$ ($4{,}082$ with $v \ge 3$), confirming $\max_{F \subsetneq W_m,\, v(F) \ge 3} d_2(F) = 2 < m_2(W_m)$.
3. **Exact rational logarithm intervals (Check 3).** Computes remainder-certified `Fraction` intervals for $\ln 2$, $\ln(5/4)$, $\ln(11/10)$, $\ln 10$, and $\ln 11$ of width $< 10^{-20}$ via the geometric-tail series $\ln\!\big(\frac{1 + z}{1 - z}\big) = 2 \sum_{k \ge 0} \frac{z^{2k + 1}}{2k + 1}$.
4. **Exact finite-threshold certification (Checks 4a–4c).** Uses exact integer $(2m - 3)$-th root bracketing (with explicit checks enforcing $k = e - 1 = 2m - 3$) and rational arithmetic to certify (LLL-1), (LLL-2), and the numerical threshold conditions ($D(N_0) > 20 > 7$ and $\ln(e_{\mathrm{nat}} A N_0) > 2m - 3$) entering Theorem 1.4(1) ($W_5$, $n \ge 10^{10}$), Theorem 1.4(2) ($W_5$, $n \ge 10^{15}$), and Theorem 1.4(3) ($W_7$, $n \ge 10^{27}$).
5. **Arithmetic consistency checks (Check 5).** Cross-checks the closed-form arithmetic sums for the recurrences of Lemma 3.1 up to $n = 199$, verifies $\ln 3 > 1$ for Lemma 3.2, checks the $2R - 1$ arithmetic on the published small values in Table 1 [Rad26, ZC26], and verifies the alteration-vs-LLL exponent gap $e(W_m)/(v(W_m) - 1) = 2 < m_2(W_m)$ for $4 \le m \le 100$.

The analytic proofs of Theorems 1.1–1.4 (including the Lovász Local Lemma, Shearer's integral monotonicity proof, and the derivative/monotonicity bounds $\phi'(x) > 1$, $N(n) \ge 2n$, $h'(x) > 0$, and $g'(x) > 0$) are established mathematically in Sections 2–4; the script certifies the finite combinatorial enumerations and every rational numerical inequality entering Theorem 1.4.

---

## References

- **[BK10]** T. Bohman and P. Keevash, *The early evolution of the $H$-free process*, Inventiones mathematicae **181** (2010), 291–336. DOI: `10.1007/s00222-010-0247-x`.
- **[EL75]** P. Erdős and L. Lovász, *Problems and results on $3$-chromatic hypergraphs and some related questions*, in: *Infinite and Finite Sets* (Colloq. Math. Soc. János Bolyai **10**), North-Holland, Amsterdam (1975), 609–627.
- **[LR96]** Y. Li and C. C. Rousseau, *On book-complete graph Ramsey numbers*, Journal of Combinatorial Theory, Series B **68**(1) (1996), 36–44. DOI: `10.1006/jctb.1996.0055`.
- **[Rad26]** S. P. Radziszowski, *Small Ramsey Numbers*, Electronic Journal of Combinatorics, Dynamic Survey **DS1**, revision #18 (April 24, 2026). DOI: `10.37236/21`.
- **[She83]** J. B. Shearer, *A note on the independence number of triangle-free graphs*, Discrete Mathematics **46**(1) (1983), 83–87. DOI: `10.1016/0012-365X(83)90273-X`.
- **[Spe77]** J. Spencer, *Asymptotic lower bounds for Ramsey functions*, Discrete Mathematics **20** (1977), 69–76. DOI: `10.1016/0012-365x(77)90044-9`.
- **[ZC26]** Y. Zhang and Y. Chen, *New bounds for Ramsey numbers involving graphs with a center*, arXiv:2604.13850v1 (April 15, 2026).
