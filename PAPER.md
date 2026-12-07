# Exact Rank-Three Zero-Sum Constants Modulo $n^2$, Prime-Modulus Separation from EGZ Constants, Affine Caps, and Coprime Constants

**Author:** Omar

## Abstract

For integers $r \ge 1$ and $n \ge 2$, Zhi-Wei Sun [Sun26] introduced three zero-sum constants modulo $n^2$: $w_r(n)$ (the least length forcing a nonempty subsequence of vectors in $\mathbb{Z}^r \setminus n\mathbb{Z}^r$ whose sum vanishes modulo $n$ but not modulo $n^2$), $s_r(n)$ (requiring the subsequence to have length $n$), and $t_r(n)$ (further requiring every coordinate of every vector to be coprime to $n$). Subsequently, Li, Ling, Sun, and Zhu [LLSZ26] proved $s_r(n) \ge (2^{r+1}-2)(n-1)+1$ via lattice polytopes (disproving Sun's conjecture $s_2(n)=4n+1$ for all $n \ge 4$), determined $w_r(2)=2r+1$ and $w_2(2^k 3^\ell p)=4\cdot 2^k 3^\ell p - 3$, and showed $w_r(n)/s(\mathbb{Z}_n^r) = O_n(r^2/2^r) \to 0$ (and $w_r(p) \le 2(p-1)r(\log_2 r + 1) + 1$ for primes $p$), where $s(\mathbb{Z}_n^r)$ is the classical Erdős–Ginzburg–Ziv (EGZ) constant.

We establish four theorems advancing beyond [Sun26], [LLSZ26], and subsequent November 2026 work [Ayr26, Lin26]:

1. **Injective-Lift Davenport Theorem (Theorem 1):** For any prime power $n = p^a$ and $1 \le r \le p$ (as well as $n = p$ prime with $r = p + 1$, and $n = 2$ with any $r \ge 1$), if $T = (\mathbf{b}_1,\dots,\mathbf{b}_t)$ is a sequence in $(\mathbb{Z}/n^2\mathbb{Z})^r \setminus n(\mathbb{Z}/n^2\mathbb{Z})^r$ on whose subset sums $\Sigma(T) \cup \{\mathbf{0}\}$ the canonical reduction $\pi: (\mathbb{Z}/n^2\mathbb{Z})^r \to (\mathbb{Z}/n\mathbb{Z})^r$ is injective, then $t \le r(n-1) = D(\mathbb{Z}_n^r) - 1$, and this bound is sharp. Because injectivity of $\pi$ implies that $T(-T)$ is $w$-bad (giving $2|T| \le w_r(n) - 1$), the rank-one case already follows from [Sun26, Theorem 1.1], all binary cases $n = 2$ (part (c)) and rank-two cases with $n = 2^k 3^\ell p$ from [LLSZ26, Theorem 1.2], and the remaining rank-two prime-power cases from Ayre [Ayr26]; the genuinely new cases are all higher-rank prime powers $3 \le r \le p$ ($n = p^a$, $a \ge 1$) and $r = p + 1$ ($n = p \ge 3$ prime), established via a unified direct group-algebra proof that also recovers the earlier cases without passing through $w_r(n)$.
2. **Exact Rank-Three Constant $w_3(p)$, Polynomial Bounds, and Complete Prime-Modulus EGZ Separation (Theorem 2 & Corollary 1):** Combining Theorem 1 with a self-contained Monomial-Colon Covering Lemma in $\mathbb{F}_p^r$, we give a self-contained proof of $w_2(p) = 4p - 3$, determine the exact rank-three constant $w_3(p) = 6p - 5$ for every prime $p \ge 2$ (answering [LLSZ26, Question 3.1] affirmatively for rank $3$ and all prime moduli), and prove the self-contained quadratic bound $w_r(p) \le \frac{r(r+1)}{2}(p-1) - (r-2)$ for every odd prime $p \ge 3$ and $4 \le r \le p+1$ (improving [LLSZ26, Remark 4.1] for all $4 \le r \le \min(14, p+1)$, notably $w_4(p) \le 10p - 12$). Prior work already gave $w_r(p) < s(\mathbb{Z}_p^r)$ for $p = 2, r \ge 3$ ([LLSZ26, Theorem 1.2(i)]), for odd $p$ and $r \ge 6$ ([LLSZ26, Remark 4.1] with [Har73]), and for $(r, p) = (5, 3)$ ([LLSZ26, Remark 4.1] with the $45$-cap [EFLS02, EEGKR07]); closing the remaining open prime-modulus cases ($r \in \{3, 4\}$ for all odd primes $p \ge 3$, and $r = 5$ for all primes $p \ge 5$) yields a complete prime-modulus resolution of Sun's equality question [Sun26, Remark 1.2]: for every prime $p \ge 2$ and every $r \ge 1$, $w_r(p) = s(\mathbb{Z}_p^r) \iff r \in \{1, 2\}$, and $w_r(p) < s(\mathbb{Z}_p^r)$ for all $r \ge 3$.
3. **Exact $s_2(3) = 13$ and Breaking the Lattice-Polytope Ceiling of [LLSZ26, Lemma 2.1] (Theorem 3):** We give a short, self-contained proof that $s_2(3) = 13$ (without the additional two-term condition of [LLSZ26, Lemma 3.7]), completing the classification $s_2(n) = 4n+1 \iff n = 3$ for all $n > 2$. For general $n$ and $r$, any $C \subseteq (\mathbb{Z}/n\mathbb{Z})^r \setminus \{\mathbf{0}\}$ whose $(n-1)$-fold multiset has no $n$-term zero-sum yields $s_r(n) \ge n|C| + 1$; at $n = 3$, this gives $s_r(3) \ge 3 c_3(r) + 1$, where $c_3(r)$ is the maximum size of a cap set in $\mathbb{F}_3^r$. Using an explicit self-contained hemi-icosahedron construction of Hill's $112$-cap in $\mathbb{F}_3^6 \setminus \{\mathbf{0}\}$ and the $45$-cap in $\mathbb{F}_3^5 \setminus \{\mathbf{0}\}$ obtained by deleting an $11$-point hyperplane intersection and normalizing its affine complement, we obtain $s_5(3) \ge 136 > 125$, $s_6(3) \ge 337 > 253$, and $s_r(3) \ge 3 \cdot 112^{\lfloor r/6 \rfloor} \cdot 2^{r \bmod 6} + 1 > 4 \cdot 2^r - 3$ for every $r \ge 6$ (thus surpassing $4 \cdot 2^r - 3$ for every $r \ge 5$), exponentially surpassing the $(2^{r+1}-2)(n-1)+1$ lower-bound ceiling for the lattice-polytope construction of [LLSZ26, Lemma 2.1 & Remark 2.1] (whose vertex count is bounded by $2^{r+1}-2$ via Nill's theorem [Nil05, Corollary 6.3]).
4. **Coprime Constants $t_r(n)$ and Disproof of $t_2(n) = 4n + 1$ (Theorem 4 & Proposition 4.1):** For every odd $n \ge 3$ and every $r \ge 1$, we prove $t_r(n) \ge 2^r n + 1$ (extending [Sun26, Theorem 1.3(ii) & Theorem 1.4(i)], which already established $r \in \{1, 2\}$ for odd $n$ and $n = 3$ for all $r \ge 1$, to the new range $r \ge 3$ and odd $n \ge 5$). Moreover, for every $r \ge 2$ and every integer $n \ge 2$ whose smallest prime divisor satisfies $p_{\min}(n) \ge 2^r$, an explicit circulant linear transformation $M_r \in \mathrm{GL}_r(\mathbb{Z}/n^2\mathbb{Z})$ with $\det(M_r) = (-1)^{r-1}(2^r-1)^{r-1}$ proves $t_r(n) \ge (2^{r+1}-2)(n-1) + 1$. In particular, $t_2(n) \ge 6n - 5 > 4n + 1$ for every $n \ge 5$ with $\gcd(n, 6) = 1$, disproving the rank-two coprime equality $t_2(n) = 4n + 1$ conjectured explicitly in [Sun26, v3, Conjecture 1.1] (and recorded conditionally on Conjecture 1.2 in [Sun26, v5, Remark 1.6]); we also prove that $\gcd(n, 6) = 1$ is sharp for $\mathrm{GL}_2$-linear images of the standard hexagonal vertex set $V_2$.

---

## 1. Introduction and Main Results

Let $r \ge 1$ and $n \ge 2$ be integers. Write $\mathbb{Z}_n = \mathbb{Z}/n\mathbb{Z}$, $\mathbb{F}_p = \mathbb{Z}_p$ for a prime $p$, and $[m] = \{1,\dots,m\}$. For a finite abelian group $G$, recall that the **Davenport constant** $D(G)$ is the least positive integer $k$ such that every sequence of $k$ elements in $G$ has a nonempty zero-sum subsequence, and the **Erdős–Ginzburg–Ziv (EGZ) constant** $s(G)$ is the least positive integer $k$ such that every sequence of $k$ elements in $G$ has a zero-sum subsequence of length $\exp(G)$. Classical results include $s(\mathbb{Z}_n) = 2n - 1$ [EGZ61], $s(\mathbb{Z}_n^2) = 4n - 3$ [Rei07], $s(\mathbb{Z}_n^r) \ge 2^r(n-1) + 1$ with equality for $n = 2$ [Har73], and $D(\mathbb{Z}_{p^a}^r) = r(p^a - 1) + 1$ for prime powers [Ols69].

Motivated by exact $p$-adic valuation zero-sum problems initiated by Gao et al. [GHJLW25, GJLLY26], Zhi-Wei Sun [Sun26] introduced three vector zero-sum constants modulo $n^2$. Call a finite sequence $A = (\mathbf{a}_1, \dots, \mathbf{a}_N)$ in $\mathbb{Z}^r$ **admissible** (modulo $n$) if $\mathbf{a}_i \not\equiv \mathbf{0} \pmod n$ for all $i \in [N]$, and **coprime-admissible** if $\gcd(a_{ij}, n) = 1$ for all $i \in [N]$ and $j \in [r]$. Write $\sigma(B) = \sum_{\mathbf{a} \in B} \mathbf{a}$ for the sum of a subsequence $B$ of $A$.

- **$w_r(n)$** ([Sun26, Definition 1.2]): the least $N$ such that every admissible sequence $A$ of length $N$ in $\mathbb{Z}^r$ contains a nonempty subsequence $B$ satisfying
  $$\sigma(B) \equiv \mathbf{0} \pmod n \qquad \text{and} \qquad \sigma(B) \not\equiv \mathbf{0} \pmod{n^2}. \tag{1.1}$$
- **$s_r(n)$** ([Sun26, Definition 1.3(i)]): the least $N$ such that every admissible sequence $A$ of length $N$ in $\mathbb{Z}^r$ contains an $n$-term subsequence $B$ satisfying (1.1).
- **$t_r(n)$** ([Sun26, Definition 1.3(ii)]): the least $N$ such that every coprime-admissible sequence $A$ of length $N$ in $\mathbb{Z}^r$ contains an $n$-term subsequence $B$ satisfying (1.1).

Following [LLSZ26], we call an admissible sequence **$w$-bad** if no nonempty subsequence satisfies (1.1), and **bad** if no $n$-term subsequence satisfies (1.1). For a sequence $T = (\mathbf{b}_1,\dots,\mathbf{b}_t)$ over an additive group $H$, we write $\Sigma_H(T) = \{\sum_{i \in I} \mathbf{b}_i : \emptyset \neq I \subseteq [t]\}$ for its set of nonempty subset sums, and $\mathbf{v}^{[m]}$ for $m$ copies of $\mathbf{v}$.

### Prior Work

In [Sun26], Sun proved $w_1(n) = 2n - 1$ (Theorem 1.1), classified scalar extremal $w$-bad sequences of coprime terms (Theorem 1.2), established $2rn + 1 \le s_r(n) \le n(n^r - 1) + 1$ for $n > 2$, $t_1(n) \ge 2n + 1$ and $t_2(n) \ge 4n + 1$ for odd $n$ (Theorem 1.3), and determined $s_r(2) = 2^{r+1}-1$, $t_r(2) = 3$, $t_r(3) = 3 \cdot 2^r + 1$, $t_1(n) = 2n - 1$ and $t_2(n) = 3n - 3$ for even $n$, together with $3 \cdot 2^r + 1 \le s_r(3) \le 2 \cdot 3^r - 1$ for $r \ge 2$ (Theorem 1.4). Sun further posed:
- Conjecture 1.1(ii): $w_2(n) = 4n - 3$ for all $n > 1$;
- Remark 1.2: whether $w_r(n) = s(\mathbb{Z}_n^r)$ for all $n > 1$ and $r \ge 1$;
- Conjecture 1.2: $s_1(n) = 2n + 1$ and $s_2(n) = 4n + 1$ for all $n > 2$, noting in v5 Remark 1.6 that Conjecture 1.2 together with $t_2(n) \ge 4n + 1$ would imply $t_1(n) = 2n + 1$ and $t_2(n) = 4n + 1$ for every odd $n > 2$ (earlier, [Sun26, v3, Conjecture 1.1] explicitly conjectured $t_2(n) = 4n + 1$ for odd $n > 2$). Concerning $s_2(3)$, [Sun26, v3–v4] conjectured $s_2(3) = 13$, and [Sun26, v5, Remark 1.5] asserted $s_2(3)$ without proof while printing the inconsistent formula `$2 \times 3^r + 1$` (which gives $19$ at $r = 2$, whereas Conjecture 1.2 in v5 still predicts $4 \cdot 3 + 1 = 13$); no proof of the unrestricted upper bound $s_2(3) \le 13$ appeared in [Sun26].

In [LLSZ26], Li, Ling, Sun, and Zhu made substantial progress on $s_r(n)$ and $w_r(n)$:
- They constructed a bad sequence $A_{r,n} = \prod_{\mathbf{v} \in V_r} \mathbf{v}^{[n-1]}$ from the lattice polytope $P_r = \operatorname{conv}([0,1]^r \cup [-1,0]^r)$, where $V_r = \{\pm \mathbf{1}_J : \emptyset \neq J \subseteq [r]\}$, proving $s_r(n) \ge (2^{r+1} - 2)(n - 1) + 1$ ([LLSZ26, Theorem 1.1]). For $r = 2$ and $n \ge 4$, this yields $s_2(n) \ge 6n - 5 > 4n + 1$, disproving Sun's conjecture $s_2(n) = 4n + 1$ for all $n \ge 4$. They also observed ([LLSZ26, Remark 2.1]) that by Nill's theorem on terminal Fano polytopes [Nil05, Corollary 6.3], $|\operatorname{Vert}(P)| \le 2^{r+1} - 2$ for every lattice polytope satisfying the hypotheses of [LLSZ26, Lemma 2.1] (having $\mathbf{0}$ as an interior lattice point and $P \cap L = \{\mathbf{0}\} \cup \operatorname{Vert}(P)$), so $A_{r,n}$ reaches the vertex ceiling for the lattice-polytope construction of [LLSZ26, Lemma 2.1].
- They proved $w_r(n) \ge 2r(n - 1) + 1$ ([LLSZ26, Lemma 3.1]), $w_r(2) = 2r + 1$ for all $r \ge 1$, and $w_2(2^k 3^\ell p) = 4 \cdot 2^k 3^\ell p - 3$ for every prime $p$ and $k, \ell \ge 0$ ([LLSZ26, Theorem 1.2]), using Matomäki's sumset bound [Mat13, Lemma 15] and Sun's scalar classification [Sun26, Theorem 1.2] for the prime case $w_2(p) = 4p - 3$, and asked whether $w_r(n) = 2r(n-1) + 1$ for all $r \ge 1$ and $n > 1$ ([LLSZ26, Question 3.1]). Note also that [LLSZ26, Lemma 3.7] bounded $|A| \le 12$ in $\mathbb{Z}^2$ modulo $3$ under the strictly stronger hypothesis that every subsequence $B$ with $2 \le |B| \le 3$ and $\sigma(B) \equiv \mathbf{0} \pmod 3$ satisfies $\sigma(B) \equiv \mathbf{0} \pmod 9$; it did not evaluate $s_2(3)$, where only $|B| = 3$ is constrained.
- For general $n$ and $r$, they proved $w_r(n) \le n \lceil r \log_2 n \rceil (\lceil r \log_2 n \rceil + 1) + 1$ and $w_r(n) < s(\mathbb{Z}_n^r)$ for $n = 2, r \ge 3$ and for $n \ge 3, r \ge \lceil 4\log_2(1 + \log_2 n) + 4 \rceil$ ([LLSZ26, Theorem 1.3]); for prime $p$, combining their reduction lemma with Letzter–Morrison [LM24, Theorem 2.1], they noted $w_r(p) \le 2(p - 1) r (\log_2 r + 1) + 1$ ([LLSZ26, Remark 4.1]). Combined with Harborth's lower bound $s(\mathbb{Z}_p^r) \ge 2^r(p - 1) + 1$ [Har73], [LLSZ26, Remark 4.1] already yields $w_r(p) < s(\mathbb{Z}_p^r)$ for all odd primes $p$ and all $r \ge 6$; moreover, at $(r, p) = (5, 3)$, combining [LLSZ26, Remark 4.1] ($w_5(3) < 91$) with the known $45$-cap in $\mathbb{F}_3^5$ [EFLS02, EEGKR07] ($s(\mathbb{Z}_3^5) \ge 91$) already gives $w_5(3) < s(\mathbb{Z}_3^5)$. However, at $r \in \{3, 4\}$ (for all odd primes $p \ge 3$) and $r = 5$ (for all primes $p \ge 5$), $2r(\log_2 r + 1) > 2^r$, leaving $w_3(p)$ for odd primes and strict separation $w_r(p) < s(\mathbb{Z}_p^r)$ in those cases open. Moreover, [LLSZ26] did not study the coprime constants $t_r(n)$.

In two subsequent November 2026 works, Ayre [Ayr26] proved $w_2(p^a) = 4p^a - 3$ for the remaining rank-two prime powers (with a Lean formalization), and Lin [Lin26, Corollary 1.2] independently settled the scalar odd-prime case $s_1(p) = t_1(p) = 2p + 1$ for every odd prime $p$ (while $s_1(2) = t_1(2) = 3$ by [Sun26, Theorem 1.4(i)]).

### Main Results

Our first theorem is a direct algebraic lifting strengthening of Olson's prime-power Davenport theorem [Ols69]. Note that whenever $\pi$ is injective on $\Sigma_{\widetilde{G}}(T) \cup \{\mathbf{0}\}$, the sequence $T(-T)$ of length $2|T|$ is $w$-bad modulo $n$ (every subset sum of $T(-T)$ is a difference of two subset sums of $T$, so vanishing modulo $n$ forces equality modulo $n$ and hence modulo $n^2$), giving $2|T| \le w_r(n) - 1$. Consequently, the bound $|T| \le r(n-1)$ in Theorem 1 already follows from $w_1(n) = 2n - 1$ ([Sun26, Theorem 1.1]) at $r = 1$, from $w_r(2) = 2r + 1$ ([LLSZ26, Theorem 1.2(i)]) in all binary cases (part (c)), from $w_2(2^k 3^\ell p) = 4\cdot 2^k 3^\ell p - 3$ ([LLSZ26, Theorem 1.2(iii)]) at $r = 2$ for primes and powers of $2$ and $3$, and from [Ayr26] at $r = 2$ for the remaining prime powers. The genuinely new cases of Theorem 1 are all higher-rank prime powers $3 \le r \le p$ ($n = p^a$, $a \ge 1$) and $r = p + 1$ ($n = p \ge 3$ prime); we state parts (a)–(c) together because our direct group-algebra proof over $\mathbb{F}_p[\widetilde{G}]$ establishes all cases uniformly without appealing to prior evaluations of $w_r(n)$.

> **Theorem 1 (Injective-Lift Davenport Theorem).** Let $p$ be a prime, let $a \ge 1$ and $r \ge 1$ be integers, set $n = p^a$, $\widetilde{G} = (\mathbb{Z}/n^2\mathbb{Z})^r$, and $G = (\mathbb{Z}/n\mathbb{Z})^r$, and let $\pi: \widetilde{G} \to G$ be the canonical reduction modulo $n$. Let $T = (\mathbf{b}_1, \dots, \mathbf{b}_t)$ be a sequence in $\widetilde{G} \setminus n\widetilde{G}$ such that $\pi$ is injective on $\Sigma_{\widetilde{G}}(T) \cup \{\mathbf{0}\}$. Assume that any one of the following holds:
> - **(a)** $1 \le r \le p$ (for arbitrary $a \ge 1$);
> - **(b)** $a = 1$ ($n = p$ prime) and $r = p + 1$;
> - **(c)** $n = 2$ ($p = 2, a = 1$) and $r \ge 1$ is arbitrary.
>
> Then
> $$t \le r(n - 1) = D(\mathbb{Z}_n^r) - 1,$$
> and this bound is sharp for every pair $(n, r)$, attained by $\mathbf{e}_1^{[n-1]} \cdots \mathbf{e}_r^{[n-1]}$.

Combining Theorem 1 with a self-contained polynomial covering lemma in $\mathbb{F}_p^r$ yields exact values of $w_2(p)$ and $w_3(p)$, sharper quadratic bounds for $4 \le r \le p + 1$, and a complete prime-modulus resolution of [Sun26, Remark 1.2].

> **Theorem 2 (Exact Rank-Three Constant $w_3(p)$ and Polynomial Bounds).**
> - **(a)** For every prime $p \ge 2$,
>   $$w_2(p) = 4p - 3 \qquad \text{and} \qquad w_3(p) = 6p - 5.$$
>   (The rank-two evaluation $w_2(p) = 4p - 3$ and the binary evaluation $w_3(2) = 7$ were previously proved in [LLSZ26, Theorem 1.2]; our proof is unified and completely self-contained, and the evaluation $w_3(p) = 6p - 5$ for all odd primes $p \ge 3$ resolves [LLSZ26, Question 3.1] affirmatively in rank $3$ for all prime moduli.)
> - **(b)** For every odd prime $p \ge 3$ and every integer $r$ with $4 \le r \le p + 1$,
>   $$w_r(p) \le \frac{r(r + 1)}{2}(p - 1) - (r - 2).$$
>   In particular, $w_4(p) \le 10p - 12$ for every odd prime $p \ge 3$, and the bound strictly improves upon $2(p - 1) r (\log_2 r + 1) + 1$ ([LLSZ26, Remark 4.1]) for all $4 \le r \le \min(14, p + 1)$.

> **Corollary 1 (Complete Prime-Modulus Classification of [Sun26, Remark 1.2]).** For every prime $p \ge 2$ and every integer $r \ge 1$,
> $$w_r(p) = s(\mathbb{Z}_p^r) \iff r \in \{1, 2\},$$
> and $w_r(p) < s(\mathbb{Z}_p^r)$ for every prime $p \ge 2$ and every rank $r \ge 3$.

Our third theorem closes the single remaining case $n = 3$ of Sun's rank-two fixed-length conjecture and breaks the lattice-polytope ceiling of [LLSZ26, Lemma 2.1] for $s_r(3)$ in every dimension $r \ge 5$.

> **Theorem 3 (Exact $s_2(3) = 13$ and Breaking the Lattice-Polytope Ceiling of [LLSZ26, Lemma 2.1] via Affine Caps).**
> - **(a)** We have $s_2(3) = 13$. Together with [LLSZ26, Theorem 1.1], for every integer $n > 2$,
>   $$s_2(n) = 4n + 1 \iff n = 3.$$
> - **(b)** Let $n \ge 2$ and $r \ge 1$, and let $C \subseteq (\mathbb{Z}/n\mathbb{Z})^r \setminus \{\mathbf{0}\}$ be any subset such that $\prod_{\mathbf{u} \in C} \mathbf{u}^{[n-1]}$ has no $n$-term zero-sum in $(\mathbb{Z}/n\mathbb{Z})^r$. Then
>   $$s_r(n) \ge n |C| + 1.$$
>   In particular, for $n = 3$ and every $r \ge 1$, letting $c_3(r)$ denote the maximum size of a cap set (set with no three distinct collinear points) in $\mathbb{F}_3^r$, we have
>   $$s_r(3) \ge 3 c_3(r) + 1.$$
>   By an explicit self-contained hemi-icosahedron construction of a $112$-cap $K_6 \subset \mathbb{F}_3^6 \setminus \{\mathbf{0}\}$ (Hill [Hil73]) and the $45$-cap $K_5 \subset \mathbb{F}_3^5 \setminus \{\mathbf{0}\}$ obtained by deleting an $11$-point hyperplane intersection and normalizing its affine complement (Edel–Ferret–Landjev–Storme [EFLS02]), we obtain
>   $$s_5(3) \ge 136 > 125 = 4 \cdot 2^5 - 3, \qquad s_6(3) \ge 337 > 253 = 4 \cdot 2^6 - 3,$$
>   and for every integer $r \ge 6$,
>   $$s_r(3) \ge 3 \cdot 112^{\lfloor r/6 \rfloor} \cdot 2^{r \bmod 6} + 1 > 4 \cdot 2^r - 3,$$
>   giving $s_r(3) = \Omega\bigl((112^{1/6})^r\bigr)$ (with $112^{1/6} > 2$) completely self-containedly, and $s_r(3) = \Omega(2.2173^r)$ via Edel's cap-set lower bound [Ede04], exponentially surpassing the lower-bound ceiling $4 \cdot 2^r - 3$ for the lattice-polytope construction of [LLSZ26, Lemma 2.1 & Remark 2.1].

Our fourth theorem establishes exponential lower bounds for the coprime constants $t_r(n)$ and disproves the rank-two coprime equality $t_2(n) = 4n + 1$.

> **Theorem 4 (Coprime Constants $t_r(n)$ and Disproof of $t_2(n) = 4n + 1$).**
> - **(a)** For every integer $r \ge 1$ and every odd integer $n \ge 3$,
>   $$t_r(n) \ge 2^r n + 1.$$
>   (The cases $r \in \{1, 2\}$ for odd $n \ge 3$ and $n = 3$ for all $r \ge 1$ were previously proved in [Sun26, Theorem 1.3(ii) & Theorem 1.4(i)], with the $n = 3$ proof using the same two-copy-plus-correcting-lift construction; the new range is $r \ge 3$ and odd $n \ge 5$.)
> - **(b)** For every integer $r \ge 2$ and every integer $n \ge 2$ whose smallest prime divisor satisfies $p_{\min}(n) \ge 2^r$,
>   $$t_r(n) \ge (2^{r+1} - 2)(n - 1) + 1.$$
>   In particular, for every integer $n \ge 5$ with $\gcd(n, 6) = 1$ (including every prime $p \ge 5$),
>   $$t_2(n) \ge 6n - 5 > 4n + 1,$$
>   disproving the rank-two coprime equality $t_2(n) = 4n + 1$ conjectured explicitly in [Sun26, v3, Conjecture 1.1] (and stated conditionally on Conjecture 1.2 in [Sun26, v5, Remark 1.6]).

> **Proposition 4.1 (Sharpness of $\gcd(n, 6) = 1$ for Linear Images of $V_2$).** Let $V_2 = \{\pm(1,0), \pm(0,1), \pm(1,1)\}$. There exists a matrix $M \in \mathrm{GL}_2(\mathbb{Z}/n^2\mathbb{Z})$ mapping $V_2$ into $((\mathbb{Z}/n\mathbb{Z})^\times)^2$ (modulo $n$) if and only if $\gcd(n, 6) = 1$.

---

## 2. Proof of Theorem 1 (Injective-Lift Davenport Theorem)

*Proof of Theorem 1.* Sharpness holds for every $(n, r)$: taking $T = \mathbf{e}_1^{[n-1]} \cdots \mathbf{e}_r^{[n-1]}$ of length $r(n - 1)$ in $\widetilde{G} \setminus n\widetilde{G}$, we have $\Sigma_{\widetilde{G}}(T) \cup \{\mathbf{0}\} = \{0, 1, \dots, n - 1\}^r \subset (\mathbb{Z}/n^2\mathbb{Z})^r$, on which $\pi: (\mathbb{Z}/n^2\mathbb{Z})^r \to (\mathbb{Z}/n\mathbb{Z})^r$ is bijective.

We first prove part **(c)** ($n = 2$, arbitrary $r \ge 1$). Suppose for contradiction that $t \ge r + 1$. Passing to a prefix, assume $t = r + 1$. Since $\pi(\mathbf{b}_1), \dots, \pi(\mathbf{b}_{r+1}) \in \mathbb{F}_2^r$ are linearly dependent over $\mathbb{F}_2$, there exists a nonempty $I \subseteq [r+1]$ with $\sum_{i \in I} \pi(\mathbf{b}_i) = \mathbf{0}$. Fix $i_0 \in I$ and put $J = I \setminus \{i_0\}$. Then
$$\pi\Bigl(\sum_{i \in I} \mathbf{b}_i\Bigr) = \pi(\mathbf{0}) \qquad \text{and} \qquad \pi\Bigl(\sum_{i \in J} \mathbf{b}_i\Bigr) = \pi(\mathbf{b}_{i_0}).$$
Because $\mathbf{0}$, $\mathbf{b}_{i_0}$, $\sum_{i \in J} \mathbf{b}_i$, and $\sum_{i \in I} \mathbf{b}_i$ all lie in $\Sigma_{\widetilde{G}}(T) \cup \{\mathbf{0}\}$, injectivity of $\pi$ forces $\sum_{i \in I} \mathbf{b}_i = \mathbf{0}$ and $\sum_{i \in J} \mathbf{b}_i = \mathbf{b}_{i_0}$ in $(\mathbb{Z}/4\mathbb{Z})^r$. Subtracting yields $2\mathbf{b}_{i_0} = \mathbf{0}$ in $(\mathbb{Z}/4\mathbb{Z})^r$, so $\mathbf{b}_{i_0} \in 2\widetilde{G}$, contradicting the hypothesis on $T$.

We now prove parts **(a)** and **(b)** together. Suppose for contradiction that $t \ge r(p^a - 1) + 1$. Passing to a prefix (which preserves injectivity of $\pi$ on subset sums), assume $t = r(p^a - 1) + 1$.

Consider the group algebra $\mathbb{F}_p[\widetilde{G}]$, with group basis $\{[\mathbf{y}] : \mathbf{y} \in \widetilde{G}\}$, and let $\mathbf{e}_1, \dots, \mathbf{e}_r$ be the standard basis of $\widetilde{G}$. The surjective ring homomorphism $\mathbb{F}_p[Y_1, \dots, Y_r] \to \mathbb{F}_p[\widetilde{G}]$ sending $Y_j \mapsto [\mathbf{e}_j]$ has kernel $(Y_1^{p^{2a}} - 1, \dots, Y_r^{p^{2a}} - 1)$. Under the ring automorphism $X_j = 1 - Y_j$ (so $Y_j = 1 - X_j$), characteristic $p$ gives
$$Y_j^{p^{2a}} - 1 = (1 - X_j)^{p^{2a}} - 1 = (1 - X_j^{p^{2a}}) - 1 = -X_j^{p^{2a}},$$
whence we obtain canonical $\mathbb{F}_p$-algebra isomorphisms
$$\mathbb{F}_p[\widetilde{G}] \cong \mathbb{F}_p[X_1, \dots, X_r] / (X_1^{p^{2a}}, \dots, X_r^{p^{2a}}), \qquad \mathbb{F}_p[G] \cong \mathbb{F}_p[X_1, \dots, X_r] / (X_1^{p^a}, \dots, X_r^{p^a}),$$
under which the induced map $\pi_*: \mathbb{F}_p[\widetilde{G}] \to \mathbb{F}_p[G]$ is the natural quotient modulo $(X_1^{p^a}, \dots, X_r^{p^a})$.

Define
$$P = \prod_{i=1}^t (1 - [\mathbf{b}_i]) \in \mathbb{F}_p[\widetilde{G}].$$

**Step 1 ($\pi_*(P) = 0$ in $\mathbb{F}_p[G]$).** Lift each $\mathbf{b}_i$ to a representative $(b_{i1}, \dots, b_{ir}) \in \{0, 1, \dots, p^{2a} - 1\}^r$, and set
$$f_i(X) = 1 - \prod_{j=1}^r (1 - X_j)^{b_{ij}} \in \mathbb{F}_p[X_1, \dots, X_r].$$
Since $f_i(0, \dots, 0) = 1 - 1 = 0$, every $f_i(X)$ lies in the maximal ideal $(X_1, \dots, X_r)$, so $f(X) = \prod_{i=1}^t f_i(X) \in (X_1, \dots, X_r)^t$. Every monomial $X_1^{u_1}\cdots X_r^{u_r}$ of total degree $\sum_{j=1}^r u_j \ge t = r(p^a - 1) + 1$ must have $u_j \ge p^a$ for at least one $j \in [r]$. Hence $(X_1, \dots, X_r)^t \subseteq (X_1^{p^a}, \dots, X_r^{p^a})$, which gives $\pi_*(P) = 0$ in $\mathbb{F}_p[G]$.

**Step 2 ($P = 0$ in $\mathbb{F}_p[\widetilde{G}]$).** Expanding $P$ in the group basis of $\mathbb{F}_p[\widetilde{G}]$ gives
$$P = \sum_{I \subseteq [t]} (-1)^{|I|} \Bigl[\sum_{i \in I} \mathbf{b}_i\Bigr] = \sum_{\mathbf{y} \in \Sigma_{\widetilde{G}}(T) \cup \{\mathbf{0}\}} \alpha_{\mathbf{y}} [\mathbf{y}]$$
for coefficients $\alpha_{\mathbf{y}} \in \mathbb{F}_p$. Applying $\pi_*$ yields
$$0 = \pi_*(P) = \sum_{\mathbf{y} \in \Sigma_{\widetilde{G}}(T) \cup \{\mathbf{0}\}} \alpha_{\mathbf{y}} [\pi(\mathbf{y})].$$
Because $\pi$ is injective on $\Sigma_{\widetilde{G}}(T) \cup \{\mathbf{0}\}$, the elements $[\pi(\mathbf{y})]$ for $\mathbf{y} \in \Sigma_{\widetilde{G}}(T) \cup \{\mathbf{0}\}$ are distinct basis vectors of $\mathbb{F}_p[G]$. Therefore $\alpha_{\mathbf{y}} = 0$ for all $\mathbf{y}$, so $P = 0$ in $\mathbb{F}_p[\widetilde{G}]$, which means
$$f(X) = \prod_{i=1}^t f_i(X) \in (X_1^{p^{2a}}, \dots, X_r^{p^{2a}}) \subset \mathbb{F}_p[X_1, \dots, X_r]. \tag{2.1}$$

**Step 3 (Initial-form contradiction).** Fix $i \in [t]$. Since $\mathbf{b}_i \notin p^a \widetilde{G}$, at least one coordinate $b_{ij}$ is not divisible by $p^a$. Set $e_i = \min_{1 \le j \le r} v_p(b_{ij})$ (with $v_p(0) = +\infty$); then $0 \le e_i \le a - 1$. Write $b_{ij} = p^{e_i} c_{ij}$ with $c_{ij} \in \mathbb{Z}_{\ge 0}$, so that $c_{ij} \not\equiv 0 \pmod p$ for at least one $j \in [r]$. In $\mathbb{F}_p[X_1, \dots, X_r]$, the Frobenius identity $(1 - X_j)^{p^{e_i}} = 1 - X_j^{p^{e_i}}$ gives
$$(1 - X_j)^{b_{ij}} = \bigl(1 - X_j^{p^{e_i}}\bigr)^{c_{ij}} = 1 - c_{ij} X_j^{p^{e_i}} + g_{ij}(X_j),$$
where every term of $g_{ij}(X_j)$ has degree at least $2 p^{e_i}$. Multiplying over $j = 1, \dots, r$ yields
$$f_i(X) = F_i(X) + h_i(X), \qquad F_i(X) = \sum_{j=1}^r (c_{ij} \bmod p) X_j^{p^{e_i}},$$
where $F_i(X)$ is a nonzero homogeneous polynomial of degree $p^{e_i}$ and every term of $h_i(X)$ has total degree at least $2 p^{e_i} > p^{e_i}$.

Since $\mathbb{F}_p[X_1, \dots, X_r]$ is an integral domain, the lowest-degree homogeneous component of $f(X) = \prod_{i=1}^t f_i(X)$ is
$$F(X) = \prod_{i=1}^t F_i(X) \neq 0,$$
of total degree
$$D = \sum_{i=1}^t p^{e_i} \le t \cdot p^{a-1} = \bigl(r(p^a - 1) + 1\bigr) p^{a-1}.$$
Because the ideal $(X_1^{p^{2a}}, \dots, X_r^{p^{2a}})$ is homogeneous and generated in degree $p^{2a}$, relation (2.1) forces $F(X) \in (X_1^{p^{2a}}, \dots, X_r^{p^{2a}})$ and hence $D \ge p^{2a}$.

- Under **(a)** ($1 \le r \le p$), we have
  $$D \le \bigl(p(p^a - 1) + 1\bigr) p^{a-1} = p^{2a} - (p - 1) p^{a-1} < p^{2a},$$
  an immediate contradiction.
- Under **(b)** ($a = 1$ and $r = p + 1$), we have $e_i = 0$ for all $i$, $t = (p + 1)(p - 1) + 1 = p^2$, and $D = p^2$. Thus $F(X) = \prod_{i=1}^{p^2} F_i(X)$ is a homogeneous polynomial of degree $p^2$ belonging to $(X_1^{p^2}, \dots, X_r^{p^2})$. Every such polynomial has the form
  $$\sum_{j=1}^r \gamma_j X_j^{p^2} = \Bigl(\sum_{j=1}^r \gamma_j X_j\Bigr)^{p^2} \qquad (\gamma_j \in \mathbb{F}_p),$$
  since $\gamma_j^{p^2} = \gamma_j$ in $\mathbb{F}_p$. Because $\mathbb{F}_p[X_1, \dots, X_r]$ is a unique factorization domain and each $F_i$ is a nonzero linear form, all $p^2$ linear forms $F_1, \dots, F_{p^2}$ must be nonzero scalar multiples of a single linear form $L(X) = \sum_{j=1}^r \gamma_j X_j$. Equivalently, all $p^2$ reductions $\pi(\mathbf{b}_1), \dots, \pi(\mathbf{b}_{p^2})$ lie in a single $1$-dimensional subspace of $\mathbb{F}_p^r$. Let $T' = (\mathbf{b}_1, \dots, \mathbf{b}_p)$ be the prefix of length $p$. Choosing a basis of $(\mathbb{Z}/p^2\mathbb{Z})^r$ whose first basis vector reduces to a generator of that line (or simply observing that $T'$ has $p = 1 \cdot (p - 1) + 1$ terms whose mod-$p$ reductions all lie in a $1$-dimensional subspace $W \cong \mathbb{F}_p$), note that in $\mathbb{F}_p[G]$, every $1 - [\pi(\mathbf{b}_i)]$ lies in the augmentation ideal of $\mathbb{F}_p[W]$, whose $p$-th power vanishes. Hence $\pi_*(\prod_{i=1}^p (1 - [\mathbf{b}_i])) = 0$, so by injectivity $\prod_{i=1}^p (1 - [\mathbf{b}_i]) = 0$ in $\mathbb{F}_p[\widetilde{G}]$, contradicting that its initial form $\prod_{i=1}^p F_i$ is nonzero of degree $p < p^2$. $\blacksquare$

---

## 3. Proof of Theorem 2 and Corollary 1

We first establish a self-contained polynomial covering lemma in $\mathbb{F}_p^r$.

> **Lemma 3.1 (Monomial-Colon Covering Lemma).** Let $p$ be a prime, let $r \ge 1$, and put $d = r(p - 1)$. Let $S = (\mathbf{v}_1, \dots, \mathbf{v}_m)$ be a sequence of length $m$ in $\mathbb{F}_p^r$ such that every hyperplane (subspace of dimension $r - 1$) $H < \mathbb{F}_p^r$ satisfies
> $$|S \cap H| \le m - d.$$
> Then $S$ contains a subsequence $J$ of length $d$ such that $\Sigma_{\mathbb{F}_p^r}(J) \cup \{\mathbf{0}\} = \mathbb{F}_p^r$.

*Proof.* Identify $\mathbb{F}_p[\mathbb{F}_p^r] \cong \mathbb{F}_p[X_1, \dots, X_r] / I_0$, where $I_0 = (X_1^p, \dots, X_r^p)$ and $X_j = 1 - [\mathbf{e}_j]$. For each $\mathbf{v} = (v_1, \dots, v_r) \in \mathbb{F}_p^r$,
$$1 - [\mathbf{v}] = 1 - \prod_{j=1}^r (1 - X_j)^{v_j} = L_{\mathbf{v}}(X) + R_{\mathbf{v}}(X), \qquad L_{\mathbf{v}}(X) = \sum_{j=1}^r v_j X_j,$$
where every term of $R_{\mathbf{v}}(X)$ has degree at least $2$. For any $d$-subset $J \subseteq [m]$, every monomial of degree at least $d + 1 = r(p - 1) + 1$ lies in $I_0$. Hence in $\mathbb{F}_p[X_1, \dots, X_r]/I_0$,
$$\prod_{i \in J} (1 - [\mathbf{v}_i]) = \prod_{i \in J} L_{\mathbf{v}_i}(X) = c_J X_1^{p-1} \cdots X_r^{p-1},$$
where $c_J = [X_1^{p-1}\cdots X_r^{p-1}] \prod_{i \in J} L_{\mathbf{v}_i}(X) \in \mathbb{F}_p$. Moreover, since $\binom{p-1}{t} \equiv (-1)^t \pmod p$ for all $0 \le t \le p - 1$, in $\mathbb{F}_p[\mathbb{F}_p^r]$ we have
$$X_1^{p-1} \cdots X_r^{p-1} = \prod_{j=1}^r (1 - [\mathbf{e}_j])^{p-1} = \prod_{j=1}^r \Bigl(\sum_{t=0}^{p-1} [t \mathbf{e}_j]\Bigr) = \sum_{\mathbf{g} \in \mathbb{F}_p^r} [\mathbf{g}].$$
Thus, if $c_J \neq 0$, then every $\mathbf{g} \in \mathbb{F}_p^r$ appears with nonzero coefficient $c_J$ in $\prod_{i \in J}(1 - [\mathbf{v}_i]) = \sum_{K \subseteq J} (-1)^{|K|} [\sum_{i \in K} \mathbf{v}_i]$, so $\Sigma_{\mathbb{F}_p^r}(J) \cup \{\mathbf{0}\} = \mathbb{F}_p^r$.

Suppose for contradiction that $c_J = 0$ for every $d$-subset $J \subseteq [m]$; equivalently, $\prod_{i \in J} L_{\mathbf{v}_i} \in I_0$ for every $d$-subset $J \subseteq [m]$. Define ideals $I_0 \subseteq I_1 \subseteq \dots \subseteq I_d$ in $\mathbb{F}_p[X_1, \dots, X_r]$ recursively by
$$I_k = \bigl(I_{k-1} : (X_1, \dots, X_r)\bigr) = \{Q \in \mathbb{F}_p[X_1, \dots, X_r] : X_j Q \in I_{k-1} \text{ for all } j \in [r]\}.$$
By induction on $k$, a polynomial $Q$ belongs to $I_k$ if and only if $M \cdot Q \in I_0$ for every monomial $M$ of degree $k$. In particular, $1 \notin I_d$, since the degree-$d$ monomial $M = X_1^{p-1} \cdots X_r^{p-1}$ satisfies $M \cdot 1 = X_1^{p-1} \cdots X_r^{p-1} \notin I_0$.

We claim by induction on $k = 0, 1, \dots, d$ that $\prod_{i \in J} L_{\mathbf{v}_i} \in I_k$ for every $(d - k)$-subset $J \subseteq [m]$. The base case $k = 0$ is our contradiction hypothesis. For the inductive step from $k - 1$ to $k$ ($1 \le k \le d$), fix a $(d - k)$-subset $J \subseteq [m]$. Then
$$|[m] \setminus J| = m - (d - k) \ge m - d + 1 > \max_{H < \mathbb{F}_p^r} |S \cap H|.$$
Hence $\{\mathbf{v}_i : i \in [m] \setminus J\}$ is not contained in any hyperplane of $\mathbb{F}_p^r$, so it spans $\mathbb{F}_p^r$; equivalently, $\{L_{\mathbf{v}_i} : i \in [m] \setminus J\}$ spans $\operatorname{span}_{\mathbb{F}_p}\{X_1, \dots, X_r\}$. For every $i \in [m] \setminus J$, the set $J \cup \{i\}$ has size $d - k + 1$, so $L_{\mathbf{v}_i} \prod_{j \in J} L_{\mathbf{v}_j} \in I_{k-1}$ by the induction hypothesis. By $\mathbb{F}_p$-linearity, $X_t \prod_{j \in J} L_{\mathbf{v}_j} \in I_{k-1}$ for all $t \in [r]$, so $\prod_{j \in J} L_{\mathbf{v}_j} \in I_k$. Setting $k = d$ and $J = \emptyset$ gives $1 \in I_d$, a contradiction. $\blacksquare$

> **Lemma 3.2 (Inductive Covering Lemma for $r \in \{1, 2, 3\}$).** Let $p \ge 2$ be a prime, and set
> $$f(1, p) = p - 1, \qquad f(2, p) = 3(p - 1), \qquad f(3, p) = 6(p - 1) - 1.$$
> For $r \in \{1, 2, 3\}$, let $S$ be a sequence in $\mathbb{F}_p^r \setminus \{\mathbf{0}\}$ of length $|S| \ge f(r, p)$ such that $|S \cap W| \le 2(\dim W)(p - 1)$ for every proper subspace $W < \mathbb{F}_p^r$. Then $S$ contains a subsequence $J$ of length $r(p - 1)$ with $\Sigma_{\mathbb{F}_p^r}(J) \cup \{\mathbf{0}\} = \mathbb{F}_p^r$.

*Proof.* We induct on $r \in \{1, 2, 3\}$. Note first a standard elementary fact for any sequence $u_1, \dots, u_{p-1}$ of nonzero elements in $\mathbb{F}_p$: defining $A_0 = \{0\}$ and $A_k = A_{k-1} \cup (A_{k-1} + u_k)$, whenever $A_{k-1} \neq \mathbb{F}_p$ we cannot have $A_{k-1} + u_k = A_{k-1}$ (as $u_k$ generates $\mathbb{F}_p$), so $|A_k| \ge |A_{k-1}| + 1$; hence $|A_{p-1}| = p$ and $\Sigma_{\mathbb{F}_p}(u_1, \dots, u_{p-1}) \cup \{0\} = \mathbb{F}_p$.

- **Base case $r = 1$:** Since $|S| \ge p - 1$ and every term of $S$ is nonzero in $\mathbb{F}_p$, any $(p - 1)$-term subsequence $J$ of $S$ covers $\mathbb{F}_p$.
- **Inductive step ($r \in \{2, 3\}$):** Suppose the lemma holds for $r - 1$, and let $S$ satisfy the hypotheses in $\mathbb{F}_p^r$.
  - **Case A:** Every hyperplane $H < \mathbb{F}_p^r$ satisfies $|S \cap H| \le f(r - 1, p) - 1$. Direct arithmetic gives
    $$|S| - r(p - 1) \ge f(r, p) - r(p - 1) = \begin{cases} p - 1 > (p - 1) - 1 = f(1, p) - 1 & (r = 2), \\ 3(p - 1) - 1 = f(2, p) - 1 & (r = 3). \end{cases}$$
    Thus $|S \cap H| \le |S| - r(p - 1)$ for every hyperplane $H$, and Lemma 3.1 produces a subsequence $J$ of length $r(p - 1)$ covering $\mathbb{F}_p^r$.
  - **Case B:** Some hyperplane $H < \mathbb{F}_p^r$ satisfies $|S \cap H| \ge f(r - 1, p)$. Every proper subspace $W < H$ is also a proper subspace of $\mathbb{F}_p^r$, so $|(S \cap H) \cap W| \le 2(\dim W)(p - 1)$. By the induction hypothesis on $H \cong \mathbb{F}_p^{r-1}$, there exists a subsequence $J_1$ of $S \cap H$ of length $(r - 1)(p - 1)$ with $\Sigma_H(J_1) \cup \{\mathbf{0}\} = H$. On the other hand, since $|S \cap H| \le 2(r - 1)(p - 1)$,
    $$|S \setminus H| \ge f(r, p) - 2(r - 1)(p - 1) = \begin{cases} p - 1 & (r = 2), \\ 2(p - 1) - 1 \ge p - 1 & (r = 3). \end{cases}$$
    Pick any $p - 1$ terms $J_2$ from $S \setminus H$. Their images in $\mathbb{F}_p^r / H \cong \mathbb{F}_p$ are nonzero, so by the cyclic covering fact above, the subset sums of $J_2$ (together with $\mathbf{0}$) hit every coset of $H$ in $\mathbb{F}_p^r$. Consequently, for every $\mathbf{g} \in \mathbb{F}_p^r$ there exists $K_2 \subseteq J_2$ with $\mathbf{g} - \sigma(K_2) \in H$, and then $K_1 \subseteq J_1$ with $\sigma(K_1) = \mathbf{g} - \sigma(K_2)$, so $J = J_1 J_2$ has length $r(p - 1)$ and satisfies $\Sigma_{\mathbb{F}_p^r}(J) \cup \{\mathbf{0}\} = \mathbb{F}_p^r$. $\blacksquare$

We also record the elementary bridge from covering to injective lifts, which specializes the common-completion argument of [LLSZ26, Lemma 3.2, eq. (3.2)] to a single covering subsequence $J$.

> **Lemma 3.3 (Covering-to-Injectivity Bridge; cf. [LLSZ26, eq. (3.2)]).** Let $n \ge 2$ and $r \ge 1$, and let $A$ be an admissible $w$-bad sequence in $\mathbb{Z}^r$ modulo $n$. Suppose $A = J T$ where the mod-$n$ reduction of $J$ satisfies $\Sigma_{(\mathbb{Z}/n\mathbb{Z})^r}(\bar{J}) \cup \{\mathbf{0}\} = (\mathbb{Z}/n\mathbb{Z})^r$. Then the canonical reduction $\pi: (\mathbb{Z}/n^2\mathbb{Z})^r \to (\mathbb{Z}/n\mathbb{Z})^r$ is injective on $\Sigma_{(\mathbb{Z}/n^2\mathbb{Z})^r}(T \bmod n^2) \cup \{\mathbf{0}\}$.

*Proof.* Let $I_1, I_2$ be (possibly empty) subsequences of $T$ with $\sigma(I_1) \equiv \sigma(I_2) \pmod n$. Since $\bar{J}$ covers $(\mathbb{Z}/n\mathbb{Z})^r$, there exists a (possibly empty) subsequence $K$ of $J$ with $\sigma(K) \equiv -\sigma(I_1) \equiv -\sigma(I_2) \pmod n$. Then both $I_1 K$ and $I_2 K$ are subsequences of $A$ with sum $\equiv \mathbf{0} \pmod n$. If either subsequence is empty, its sum is $\mathbf{0} \equiv \mathbf{0} \pmod{n^2}$; if it is nonempty, $w$-badness of $A$ forces its sum to be $\equiv \mathbf{0} \pmod{n^2}$. Hence $\sigma(I_1) + \sigma(K) \equiv \mathbf{0} \equiv \sigma(I_2) + \sigma(K) \pmod{n^2}$, so $\sigma(I_1) \equiv \sigma(I_2) \pmod{n^2}$. $\blacksquare$

*Proof of Theorem 2.* The lower bound $w_r(p) \ge 2r(p - 1) + 1$ holds for all $r \ge 1$ and $p \ge 2$ via the $w$-bad sequence $E_{r,p} = \prod_{j=1}^r \mathbf{e}_j^{[p-1]} (-\mathbf{e}_j)^{[p-1]}$ of length $2r(p - 1)$ ([LLSZ26, Lemma 3.1]): if $u_j, v_j \in \{0, \dots, p-1\}$ count selected copies of $\mathbf{e}_j, -\mathbf{e}_j$, then $p \mid (u_j - v_j)$ forces $u_j = v_j$, so every mod-$p$ zero-sum subsequence has integer sum $\mathbf{0}$.

Recall also the basic subspace restriction fact: if $W < \mathbb{F}_p^r$ has dimension $k \ge 1$ and $A$ is an admissible $w$-bad sequence in $\mathbb{Z}^r$ modulo $p$, then choosing a matrix $U \in \mathrm{GL}_r(\mathbb{Z}/p^2\mathbb{Z})$ whose reduction modulo $p$ maps $W$ onto $\mathbb{F}_p^k \times \{\mathbf{0}\}^{r-k}$, every term of $U(A \cap \pi^{-1}(W))$ has its last $r - k$ coordinates divisible by $p$, so any nonempty subsequence whose first $k$ coordinates sum to $\mathbf{0} \pmod p$ has its full sum $\equiv \mathbf{0} \pmod p$ and hence $\equiv \mathbf{0} \pmod{p^2}$ by $w$-badness. Therefore the projection of $U(A \cap \pi^{-1}(W))$ to $\mathbb{Z}^k$ is admissible and $w$-bad modulo $p$, giving
$$|A \cap \pi^{-1}(W)| \le w_k(p) - 1. \tag{3.1}$$

**Part (a).** We prove $w_r(p) \le 2r(p - 1) + 1$ for $r = 1, 2, 3$ and every prime $p \ge 2$ by induction on $r$.
- For $r = 1$, $w_1(p) = 2p - 1$ ([Sun26, Theorem 1.1]); note that this also follows in three lines from Lemma 3.2 ($f(1, p) = p - 1$), Lemma 3.3, and Theorem 1(a) ($r = 1 \le p$): any $w$-bad sequence $A$ of length $2p - 1$ splits as $A = JT$ with $|J| = p - 1$ covering $\mathbb{F}_p$ and $|T| = p > p - 1$, contradicting Theorem 1(a).
- For $r \in \{2, 3\}$, suppose $w_k(p) = 2k(p - 1) + 1$ for $1 \le k < r$, and suppose for contradiction that $A$ is an admissible $w$-bad sequence in $\mathbb{Z}^r$ modulo $p$ of length $2r(p - 1) + 1$. By (3.1), its mod-$p$ reduction $S$ satisfies $|S \cap W| \le 2(\dim W)(p - 1)$ for every proper subspace $W < \mathbb{F}_p^r$. Since $|S| = 2r(p - 1) + 1 > f(r, p)$ (explicitly $4p - 3 > 3p - 3$ at $r = 2$, and $6p - 5 > 6p - 7$ at $r = 3$), Lemma 3.2 yields a subsequence $J$ of $A$ of length $r(p - 1)$ whose mod-$p$ reduction covers $\mathbb{F}_p^r$. Put $T = A \setminus J$; then $|T| = r(p - 1) + 1$. By Lemma 3.3, $\pi$ is injective on $\Sigma(T \bmod p^2) \cup \{\mathbf{0}\}$. For $p \ge 3$ we have $r \le 3 \le p$ so Theorem 1(a) gives $|T| \le r(p - 1)$, while for $p = 2$ Theorem 1(c) (or Theorem 1(b) at $r = 3 = p + 1$) likewise gives $|T| \le r(2 - 1) = r$, contradicting $|T| = r(p - 1) + 1$. Thus $w_2(p) = 4p - 3$ and $w_3(p) = 6p - 5$ for every prime $p \ge 2$.

**Part (b).** Let $p \ge 3$ be an odd prime, and define $g(r, p) = \frac{r(r + 1)}{2}(p - 1) - (r - 2)$ for $4 \le r \le p + 1$. We induct on $r$.
- **Base case $r = 4$** (valid for every odd prime $p \ge 3$, since $4 \le p + 1$). Note $g(4, p) = 10(p - 1) - 2 = 10p - 12$. Suppose for contradiction that $A$ is an admissible $w$-bad sequence in $\mathbb{Z}^4$ modulo $p$ of length $10p - 12$. By (3.1) and part (a), $|A \cap \pi^{-1}(W)| \le 2(\dim W)(p - 1)$ for every proper subspace $W < \mathbb{F}_p^4$. Let $S$ be the mod-$p$ reduction of $A$.
  - If every hyperplane $H < \mathbb{F}_p^4$ has $|S \cap H| \le f(3, p) - 1 = 6(p - 1) - 2$, then $|S| - 4(p - 1) = 6(p - 1) - 2 \ge |S \cap H|$, so Lemma 3.1 gives a subsequence $J$ of length $4(p - 1)$ covering $\mathbb{F}_p^4$.
  - If some hyperplane $H < \mathbb{F}_p^4$ has $|S \cap H| \ge f(3, p) = 6(p - 1) - 1$, then by Lemma 3.2 applied to $H \cong \mathbb{F}_p^3$, $A \cap \pi^{-1}(H)$ contains a subsequence $J_1$ of length $3(p - 1)$ covering $H$. Moreover, $|S \cap H| \le w_3(p) - 1 = 6(p - 1)$, so $|S \setminus H| \ge (10(p - 1) - 2) - 6(p - 1) = 4(p - 1) - 2 \ge p - 1$ (since $p \ge 3$). Choosing any $p - 1$ terms $J_2$ outside $H$ yields $J = J_1 J_2$ of length $4(p - 1)$ covering $\mathbb{F}_p^4$.
  In either case, $T = A \setminus J$ has length $|T| = 6(p - 1) - 2$. Since $p \ge 3$, we have $6(p - 1) - 2 - (4(p - 1) + 1) = 2p - 5 \ge 1$, so $|T| \ge 4(p - 1) + 1$. By Lemma 3.3 and Theorem 1(a) (if $p \ge 5$) or Theorem 1(b) (if $p = 3$, where $r = 4 = p + 1$), we obtain $|T| \le 4(p - 1)$, a contradiction. Hence $w_4(p) \le 10p - 12$.
- **Inductive step ($5 \le r \le p + 1$).** Assume $w_{r-1}(p) \le g(r - 1, p)$, and suppose for contradiction that $A$ is an admissible $w$-bad sequence in $\mathbb{Z}^r$ modulo $p$ of length $|A| = g(r, p)$. Observe the exact identity
  $$g(r, p) - r(p - 1) = g(r - 1, p) - 1.$$
  By (3.1), every hyperplane $H < \mathbb{F}_p^r$ satisfies $|A \cap \pi^{-1}(H)| \le w_{r-1}(p) - 1 \le g(r - 1, p) - 1 = |A| - r(p - 1)$. Therefore Lemma 3.1 directly produces a subsequence $J$ of $A$ of length $r(p - 1)$ whose mod-$p$ reduction covers $\mathbb{F}_p^r$. Its complement $T = A \setminus J$ has length
  $$|T| = g(r - 1, p) - 1 = \frac{(r - 1)r}{2}(p - 1) - (r - 2).$$
  Since $r \ge 5$ and $p \ge 3$,
  $$|T| - \bigl(r(p - 1) + 1\bigr) = \frac{r(r - 3)}{2}(p - 1) - (r - 1) \ge r(r - 3) - (r - 1) = r^2 - 4r + 1 \ge 6 > 0,$$
  so $|T| \ge r(p - 1) + 1$. By Lemma 3.3 and Theorem 1(a)–(b) (applicable since $r \le p + 1$), we have $|T| \le r(p - 1)$, a contradiction. Thus $w_r(p) \le g(r, p)$.

Finally, comparing with $2(p - 1) r (\log_2 r + 1) + 1$: we have $2^{r-3} < r^4$ for every $4 \le r \le 14$, since for $4 \le r \le 6$ we have $2^{r-3} \le 2^3 = 8 < 256 = 4^4 \le r^4$, while for $7 \le r \le 14$ we have $2^{r-3} \le 2^{11} = 2048 < 2401 = 7^4 \le r^4$. Taking base-$2$ logarithms gives $\frac{r+1}{4} - 1 < \log_2 r$ and hence $\frac{r(r+1)}{2} < 2r(\log_2 r + 1)$, which yields $g(r, p) < 2(p - 1) r (\log_2 r + 1) + 1$. $\blacksquare$

*Proof of Corollary 1.* We check every pair $(r, p)$ with $r \ge 1$ and $p \ge 2$ prime.
- **$r = 1$:** $w_1(p) = 2p - 1 = s(\mathbb{Z}_p)$ by [Sun26, Theorem 1.1] and [EGZ61].
- **$r = 2$:** $w_2(p) = 4p - 3 = s(\mathbb{Z}_p^2)$ by Theorem 2(a) (or [LLSZ26, Theorem 1.2(iii)]) and [Rei07].
- **$p = 2$, $r \ge 3$:** $w_r(2) = 2r + 1 < 2^r + 1 = s(\mathbb{Z}_2^r)$ by [LLSZ26, Theorem 1.2(i)] and [Har73].
- **$r = 3$, $p \ge 3$:** By Theorem 2(a) and Harborth's lower bound $s(\mathbb{Z}_p^r) \ge 2^r(p - 1) + 1$ [Har73],
  $$w_3(p) = 6(p - 1) + 1 < 8(p - 1) + 1 \le s(\mathbb{Z}_p^3).$$
- **$r = 4$, $p \ge 3$:** By Theorem 2(b) and [Har73],
  $$w_4(p) \le 10(p - 1) - 2 < 16(p - 1) + 1 \le s(\mathbb{Z}_p^4).$$
- **$r = 5$, $p \ge 5$:** Since $5 \le p + 1$, Theorem 2(b) and [Har73] give
  $$w_5(p) \le 15(p - 1) - 3 < 32(p - 1) + 1 \le s(\mathbb{Z}_p^5).$$
- **$r = 5$, $p = 3$:** This case already follows from prior results: by [LLSZ26, Remark 4.1] (combining [LLSZ26, Lemma 4.1] with Letzter–Morrison [LM24, Theorem 2.1]), $w_5(3) \le 2(3 - 1) \cdot 5(\log_2 5 + 1) + 1 = 20(\log_2 5 + 1) + 1$. Since $5^2 = 25 < 128 = 2^7$, we have $\log_2 5 < 7/2$ and hence $w_5(3) < 20(9/2) + 1 = 91$. On the other hand, taking $2$ copies of each element of a $45$-cap in $\mathbb{F}_3^5$ ([EFLS02, EEGKR07]; constructed explicitly as $K_5$ in Section 4) produces a sequence of length $90$ in $\mathbb{F}_3^5$ with no $3$-term zero-sum, so $s(\mathbb{Z}_3^5) \ge 91 > w_5(3)$.
- **$r \ge 6$, $p \ge 3$:** First observe by induction that $r^2 \le 2^r$ for all $r \ge 4$ (base $4^2 = 2^4$; step $(r+1)^2 \le 2 r^2 \iff r^2 - 2r - 1 \ge 0$ for $r \ge 3$), so $\log_2 r \le r/2$ for all $r \ge 4$. Next, $r^2 + 2r < 2^r$ for all $r \ge 6$ (base $6^2 + 12 = 48 < 64 = 2^6$; step $(r+1)^2 + 2(r+1) = r^2 + 4r + 3 < 2(r^2 + 2r) \iff r^2 > 3$). Hence for every $r \ge 6$,
  $$2r(\log_2 r + 1) \le 2r(r/2 + 1) = r^2 + 2r < 2^r.$$
  Applying [LLSZ26, Remark 4.1] and [Har73] yields
  $$w_r(p) \le 2(p - 1) r (\log_2 r + 1) + 1 < 2^r(p - 1) + 1 \le s(\mathbb{Z}_p^r). \quad \blacksquare$$

---

## 4. Proof of Theorem 3 (Exact $s_2(3) = 13$ and Affine Cap Barrier Break)

### 4.1 Proof of Theorem 3(a)

*Proof of Theorem 3(a).* The lower bound $s_2(3) \ge 13$ follows from [Sun26, Theorem 1.3(ii)] (or from Theorem 3(b) using the $4$-cap $\{1, 2\}^2 \subset \mathbb{F}_3^2 \setminus \{\mathbf{0}\}$). To prove $s_2(3) \le 13$, let $A$ be any admissible bad sequence in $\mathbb{Z}^2$ modulo $3$; we prove $|A| \le 12$.

Let $S = \{\mathbf{a} \bmod 3 : \mathbf{a} \in A\} \subseteq \mathbb{F}_3^2 \setminus \{\mathbf{0}\}$, and for each $\mathbf{u} \in S$ let $m(\mathbf{u})$ be the number of terms of $A$ congruent to $\mathbf{u} \pmod 3$, so $|A| = \sum_{\mathbf{u} \in S} m(\mathbf{u})$. Call a $3$-element subset $\{\mathbf{u}, \mathbf{v}, \mathbf{w}\} \subseteq \mathbb{F}_3^2 \setminus \{\mathbf{0}\}$ with $\mathbf{u} + \mathbf{v} + \mathbf{w} = \mathbf{0}$ in $\mathbb{F}_3^2$ a **non-origin affine line**. Call a point $\mathbf{u} \in S$ **lined** if $\mathbf{u}$ belongs to at least one non-origin affine line contained in $S$.

We first record the local constraints forced solely by $3$-term zero-sums:
1. By [Sun26, Lemma 3.1], $m(\mathbf{u}) \le 3$ for every $\mathbf{u} \in S$ (if four terms shared residue $\mathbf{u} \pmod 3$, subtracting $3$-term sums modulo $9$ forces all four terms congruent modulo $9$, whence any three sum to $3\mathbf{a} \not\equiv \mathbf{0} \pmod 9$).
2. Suppose $\mathbf{u} \in S$ is lined, lying on a non-origin affine line $\{\mathbf{u}, \mathbf{v}, \mathbf{w}\} \subseteq S$. Fix one term $\mathbf{y} \in A$ with $\mathbf{y} \equiv \mathbf{v} \pmod 3$ and one term $\mathbf{z} \in A$ with $\mathbf{z} \equiv \mathbf{w} \pmod 3$. For every term $\mathbf{x} \in A$ with $\mathbf{x} \equiv \mathbf{u} \pmod 3$, the $3$-term subsequence $(\mathbf{x}, \mathbf{y}, \mathbf{z})$ satisfies $\mathbf{x} + \mathbf{y} + \mathbf{z} \equiv \mathbf{0} \pmod 3$, hence $\mathbf{x} + \mathbf{y} + \mathbf{z} \equiv \mathbf{0} \pmod 9$ by badness. Therefore:
   - all terms of $A$ in class $\mathbf{u}$ belong to a **unique** residue class $\tilde{\mathbf{u}} \pmod 9$;
   - $m(\mathbf{u}) \le 2$ (for if $m(\mathbf{u}) \ge 3$, three terms in class $\mathbf{u}$ would sum to $3\tilde{\mathbf{u}} \not\equiv \mathbf{0} \pmod 9$);
   - every non-origin affine line $\{\mathbf{u}, \mathbf{v}, \mathbf{w}\} \subseteq S$ satisfies $\tilde{\mathbf{u}} + \tilde{\mathbf{v}} + \tilde{\mathbf{w}} \equiv \mathbf{0} \pmod 9$.

Notice that $\mathbb{F}_3^2 \setminus \{\mathbf{0}\}$ contains $8$ points and $8$ non-origin affine lines. Each point $\mathbf{u} \in \mathbb{F}_3^2 \setminus \{\mathbf{0}\}$ lies on exactly $3$ non-origin affine lines (whose other $6$ points partition $\mathbb{F}_3^2 \setminus \{\mathbf{0}, \mathbf{u}, -\mathbf{u}\}$), and any two non-opposite distinct points $\mathbf{a}, \mathbf{b}$ ($\mathbf{b} \neq -\mathbf{a}$) determine a unique non-origin affine line $\{\mathbf{a}, \mathbf{b}, -\mathbf{a}-\mathbf{b}\}$. Let $k = |S|$ and $T = (\mathbb{F}_3^2 \setminus \{\mathbf{0}\}) \setminus S$ (so $|T| = 8 - k$).

- **Case 1 ($k \le 4$):** $|A| \le 3k \le 12$.
- **Case 2 ($k = 5$):** Here $|T| = 3$, say $T = \{\mathbf{a}, \mathbf{b}, \mathbf{c}\}$. If $\mathbf{a}, \mathbf{b}, \mathbf{c}$ form a non-origin affine line, they intersect $1 + 3(3 - 1) = 7 < 8$ non-origin affine lines. Otherwise, no non-origin affine line contains all three, and among the three pairs in $T$ at most one pair can be opposites $\{\mathbf{x}, -\mathbf{x}\}$, so at least two pairs determine distinct non-origin affine lines; by inclusion–exclusion, $T$ intersects at most $3 + 3 + 3 - 2 = 7 < 8$ non-origin affine lines. Thus at least one non-origin affine line is disjoint from $T$, hence contained in $S$. This makes at least $3$ points of $S$ lined, giving $|A| \le 3 \cdot 2 + 2 \cdot 3 = 12$.
- **Case 3 ($k = 6$):** Here $|T| = 2$. Every point $\mathbf{u} \in S$ lies on $3$ non-origin affine lines whose remaining $6$ points are pairwise disjoint; by the pigeonhole principle, at least $3 - 2 = 1$ of these lines is disjoint from $T$, hence contained in $S$. Thus all $6$ points of $S$ are lined, giving $|A| \le 6 \cdot 2 = 12$.
- **Case 4 ($k \ge 7$):** Here $|T| \le 1$. Because $\mathrm{GL}_2(\mathbb{F}_3)$ acts transitively on $\mathbb{F}_3^2 \setminus \{\mathbf{0}\}$ and lifts to $\mathrm{GL}_2(\mathbb{Z}/9\mathbb{Z})$ (preserving admissibility and badness), we may assume without loss of generality that $(-1, -1) \notin S$ (or simply ignore $(-1, -1)$ if $k = 8$), so $S$ contains all $7$ points of $(\mathbb{F}_3^2 \setminus \{\mathbf{0}\}) \setminus \{(-1, -1)\}$. Each of these $7$ points lies on at least $3 - 1 = 2$ non-origin affine lines in $S$, so each has a unique lift $\tilde{\mathbf{u}} \pmod 9$. Consider the five non-origin affine lines in $S$ (none of which contains $(-1, -1) = (2, 2)$):
  $$\begin{aligned}
  L_1 &: \tilde{\mathbf{u}}_{(0,1)} + \tilde{\mathbf{u}}_{(1,1)} + \tilde{\mathbf{u}}_{(2,1)} \equiv \mathbf{0} \pmod 9, \\
  L_2 &: \tilde{\mathbf{u}}_{(1,0)} + \tilde{\mathbf{u}}_{(1,1)} + \tilde{\mathbf{u}}_{(1,2)} \equiv \mathbf{0} \pmod 9, \\
  L_3 &: \tilde{\mathbf{u}}_{(0,1)} + \tilde{\mathbf{u}}_{(2,0)} + \tilde{\mathbf{u}}_{(1,2)} \equiv \mathbf{0} \pmod 9, \\
  L_4 &: \tilde{\mathbf{u}}_{(1,0)} + \tilde{\mathbf{u}}_{(0,2)} + \tilde{\mathbf{u}}_{(2,1)} \equiv \mathbf{0} \pmod 9, \\
  L_5 &: \tilde{\mathbf{u}}_{(0,2)} + \tilde{\mathbf{u}}_{(2,0)} + \tilde{\mathbf{u}}_{(1,1)} \equiv \mathbf{0} \pmod 9.
  \end{aligned}$$
  Forming the combination $L_1 + L_2 + L_5 - L_3 - L_4$ cancels every variable except $\tilde{\mathbf{u}}_{(1,1)}$, yielding
  $$3 \tilde{\mathbf{u}}_{(1,1)} \equiv \mathbf{0} \pmod 9,$$
  so $\tilde{\mathbf{u}}_{(1,1)} \equiv \mathbf{0} \pmod 3$, contradicting $\tilde{\mathbf{u}}_{(1,1)} \equiv (1, 1) \pmod 3$.

Therefore $|A| \le 12$, proving $s_2(3) = 13$. Combining with $s_2(n) \ge 6n - 5 > 4n + 1$ for all $n \ge 4$ ([LLSZ26, Theorem 1.1]) yields $s_2(n) = 4n + 1 \iff n = 3$ for all $n > 2$. $\blacksquare$

### 4.2 Proof of Theorem 3(b)

*Proof of Theorem 3(b).* Let $C \subseteq (\mathbb{Z}/n\mathbb{Z})^r \setminus \{\mathbf{0}\}$ be any subset such that the multiset $\prod_{\mathbf{u} \in C} \mathbf{u}^{[n-1]}$ has no $n$-term zero-sum in $(\mathbb{Z}/n\mathbb{Z})^r$. For each $\mathbf{u} \in C$, pick an arbitrary integer lift $\tilde{\mathbf{u}} \in \mathbb{Z}^r$ with $\tilde{\mathbf{u}} \equiv \mathbf{u} \pmod n$, and form the sequence
$$A(C) = \prod_{\mathbf{u} \in C} \Bigl(\tilde{\mathbf{u}}^{[n-1]} \, \bigl(-(n-1)\tilde{\mathbf{u}}\bigr)\Bigr)$$
of length $n|C|$. Since $-(n-1)\tilde{\mathbf{u}} \equiv \tilde{\mathbf{u}} \equiv \mathbf{u} \not\equiv \mathbf{0} \pmod n$, $A(C)$ is admissible. Let $B$ be any $n$-term subsequence of $A(C)$ with $\sigma(B) \equiv \mathbf{0} \pmod n$. If $B$ used at most $n - 1$ terms from each residue class $\mathbf{u} \in C$, then $B \bmod n$ would be an $n$-term zero-sum subsequence of $\prod_{\mathbf{u} \in C} \mathbf{u}^{[n-1]}$, contradicting the hypothesis on $C$. Hence $B$ must use all $n$ terms of a single class $\mathbf{u} \in C$, so $\sigma(B) = (n - 1)\tilde{\mathbf{u}} - (n - 1)\tilde{\mathbf{u}} = \mathbf{0} \equiv \mathbf{0} \pmod{n^2}$. Thus $A(C)$ is bad, proving $s_r(n) \ge n|C| + 1$.

Specialize to $n = 3$. Let $K \subseteq \mathbb{F}_3^r$ be any cap set of maximum size $|K| = c_3(r)$. Since $c_3(r) < 3^r$, pick $\mathbf{t} \in \mathbb{F}_3^r \setminus K$ and put $C = K - \mathbf{t} \subseteq \mathbb{F}_3^r \setminus \{\mathbf{0}\}$. Translation preserves the cap-set property because $(\mathbf{u} - \mathbf{t}) + (\mathbf{v} - \mathbf{t}) + (\mathbf{w} - \mathbf{t}) = \mathbf{u} + \mathbf{v} + \mathbf{w}$ in $\mathbb{F}_3^r$. Any $3$-term zero-sum $\mathbf{u}_1 + \mathbf{u}_2 + \mathbf{u}_3 = \mathbf{0}$ with $\mathbf{u}_i \in C$ cannot consist of three distinct elements (as $C$ is a cap set), nor of two equal and one distinct element (as $2\mathbf{u} + \mathbf{v} = \mathbf{0} \implies \mathbf{v} = \mathbf{u}$ in $\mathbb{F}_3^r$). Thus $\mathbf{u}_1 = \mathbf{u}_2 = \mathbf{u}_3$, so $\prod_{\mathbf{u} \in C} \mathbf{u}^{[2]}$ has no $3$-term zero-sum in $\mathbb{F}_3^r$. Applying the general bound gives $s_r(3) \ge 3 c_3(r) + 1$.

We now give a self-contained construction of a $112$-cap $K_6 \subset \mathbb{F}_3^6 \setminus \{\mathbf{0}\}$ (reconstructing Hill's $56$-cap in $\mathrm{PG}(5, 3)$ [Hil73]) and a $45$-cap $K_5 \subset \mathbb{F}_3^5 \setminus \{\mathbf{0}\}$ (cf. [EFLS02]). Let $\mathcal{T}$ be the $10$-element $2$-$(6, 3, 2)$ hemi-icosahedron design on $\{1, 2, 3, 4, 5, 6\}$:
$$\mathcal{T} = \{123,\, 124,\, 346,\, 345,\, 256,\, 135,\, 245,\, 236,\, 146,\, 156\}.$$
Direct inspection shows that (i) $\mathcal{T}$ contains exactly one triple from each of the $10$ complementary pairs $\{A, [6] \setminus A\}$ of $3$-subsets of $[6]$, and (ii) every pair $\{i, j\} \subset [6]$ lies in exactly $2$ triples of $\mathcal{T}$. Define $K_6 \subset \mathbb{F}_3^6 \setminus \{\mathbf{0}\}$ to consist of:
- all $32$ weight-$6$ vectors $\mathbf{x} \in \{1, 2\}^6$ with an even number of entries equal to $2$; and
- all $80$ weight-$3$ vectors $\mathbf{x} \in \{0, 1, 2\}^6$ whose support belongs to $\mathcal{T}$ ($10 \times 2^3 = 80$ vectors).

Then $|K_6| = 32 + 80 = 112$, $K_6 = -K_6$, and $\mathbf{0} \notin K_6$, so $K_6$ corresponds to a set $P_{56}$ of $56$ projective points lying on the elliptic quadric $Q^-(5, 3) = \{[\mathbf{x}] \in \mathrm{PG}(5, 3) : \sum_{j=1}^6 x_j^2 = 0\}$ (whose $112$ projective points are precisely the weight-$3$ and weight-$6$ projective points of $\mathrm{PG}(5, 3)$). We verify that $P_{56}$ is a projective cap (no three points collinear in $\mathrm{PG}(5, 3)$):
- Any line of $\mathrm{PG}(5, 3)$ not contained in $Q^-(5, 3)$ meets $Q^-(5, 3)$ in at most $2$ points.
- Any line $\ell$ contained in $Q^-(5, 3)$ consists of $4$ mutually orthogonal points of $Q^-(5, 3)$ (with respect to the standard dot product $\mathbf{u} \cdot \mathbf{v} = \sum_{j=1}^6 u_j v_j$ in $\mathbb{F}_3$).
  - If $\ell$ contains a weight-$6$ point $\mathbf{u}$, then since two weight-$6$ points of the same parity differ in an even number $d$ of coordinates and satisfy $\mathbf{u} \cdot \mathbf{v} \equiv 6 - 2d \not\equiv 0 \pmod 3$ unless $d \in \{0, 6\}$, $\ell$ cannot contain two weight-$6$ points of the same parity. Since $\ell$ has $4$ points, it contains an orthogonal weight-$3$ point $\mathbf{v}$ with some support $A$; the condition $\mathbf{u} \cdot \mathbf{v} = 0$ in $\mathbb{F}_3$ forces $v_j = \varepsilon u_j$ for all $j \in A$ with a single sign $\varepsilon \in \{1, 2\}$ (as the three products $u_j v_j \in \{1, 2\}$ sum to $0 \pmod 3$ iff they are equal), so $\mathbf{u} - \varepsilon\mathbf{v}$ has weight $3$ with complementary support $[6] \setminus A$ and $\mathbf{u} + \varepsilon\mathbf{v}$ has weight $6$ of opposite parity (changing $3$ coordinates of $\mathbf{u}$). Thus the $4$ points on $\ell$ consist of one even-parity weight-$6$ point (in $P_{56}$), one odd-parity weight-$6$ point (not in $P_{56}$), and two weight-$3$ points with complementary supports $A$ and $[6] \setminus A$. By property (i) of $\mathcal{T}$, exactly one of $A, [6] \setminus A$ lies in $\mathcal{T}$, so $|\ell \cap P_{56}| = 1 + 1 = 2$.
  - If all $4$ points on $\ell$ have weight $3$, then any two distinct orthogonal weight-$3$ points $\mathbf{u}, \mathbf{v}$ on $\ell$ must have supports $A, B$ with $|A \cap B| = 2$ (if $|A \cap B| = 0$ then $\mathbf{u} \pm \mathbf{v}$ have weight $6$; if $|A \cap B| = 1$ then $\mathbf{u} \cdot \mathbf{v} \neq 0$; if $A = B$ then $\mathbf{u} \cdot \mathbf{v} = 0$ forces $u_j v_j$ constant on $A$, hence $\mathbf{v} = \pm \mathbf{u}$, contradicting $[\mathbf{u}] \neq [\mathbf{v}]$), and the supports of $\mathbf{u}, \mathbf{v}, \mathbf{u}+\mathbf{v}, \mathbf{u}-\mathbf{v}$ are all four $3$-subsets of the $4$-element set $S_4 = A \cup B$. Their complements in $[6]$ are the four triples containing the $2$-element set $[6] \setminus S_4$; by properties (i) and (ii) of $\mathcal{T}$, exactly $2$ of those four complements lie in $\mathcal{T}$, so exactly $2$ of the four $3$-subsets of $S_4$ lie in $\mathcal{T}$, giving $|\ell \cap P_{56}| = 2$.

Thus $P_{56}$ is a projective $56$-cap in $\mathrm{PG}(5, 3)$, and consequently $K_6$ is a $112$-cap in $\mathbb{F}_3^6 \setminus \{\mathbf{0}\}$: if $\mathbf{u} + \mathbf{v} + \mathbf{w} = \mathbf{0}$ for distinct $\mathbf{u}, \mathbf{v}, \mathbf{w} \in K_6$, then no two of $\mathbf{u}, \mathbf{v}, \mathbf{w}$ can represent the same projective point in $\mathrm{PG}(5, 3)$ (two distinct vectors representing the same projective point are opposites $\mathbf{u}, -\mathbf{u}$, forcing the third summand to be $\mathbf{0} \notin K_6$), so $[\mathbf{u}], [\mathbf{v}], [\mathbf{w}]$ would be three distinct collinear points of $P_{56}$, contradicting that $P_{56}$ is a projective cap.

Next, intersect $P_{56}$ with the hyperplane $H: x_3 + x_4 + x_6 = 0$ in $\mathrm{PG}(5, 3)$.
- Among the $16$ even-parity weight-$6$ projective points (normalized with $x_1 = 1$), $x_3 + x_4 + x_6 = 0 \pmod 3$ holds if and only if $x_3 = x_4 = x_6 \in \{1, 2\}$, leaving $2$ choices for $(x_3, x_4, x_6)$ and $2$ parity-compatible choices for $(x_2, x_5)$: $4$ points.
- Among the $40$ weight-$3$ projective points with support $T \in \mathcal{T}$:
  - for $T = \{3, 4, 6\} \in \mathcal{T}$, $x_3 + x_4 + x_6 = 0$ holds only when $x_3 = x_4 = x_6 = 1$: $1$ point;
  - for the $3$ triples with $|T \cap \{3, 4, 6\}| = 2$ (namely $345$, $236$, and $146$), writing $T = \{i, j, k\}$ with $i, j \in \{3, 4, 6\}$ and $k \notin \{3, 4, 6\}$, the equation $x_i + x_j = 0$ fixes the ratio $x_j = -x_i$ while $x_k \in \{1, 2\}$ is free, giving $2$ projective points per triple and $3 \times 2 = 6$ points in total;
  - for the $6$ triples with $|T \cap \{3, 4, 6\}| = 1$ (namely $123, 124, 256, 135, 245, 156$), $x_3 + x_4 + x_6$ equals a single nonzero entry, contributing $0$ points.
Thus $|P_{56} \cap H| = 4 + 1 + 6 = 11$. Normalizing the remaining $56 - 11 = 45$ projective points of $P_{56} \setminus H$ to satisfy $x_3 + x_4 + x_6 = 1$ and dropping coordinate $x_3$ (which is uniquely determined by $x_3 = 1 - x_4 - x_6$) produces a $45$-cap $K_5 \subset \mathbb{F}_3^5$. Moreover, $\mathbf{0} \notin K_5$ because $(0, 0, 1, 0, 0, 0)$ has weight $1$ and does not lie on $Q^-(5, 3)$.

Applying $s_r(3) \ge 3 c_3(r) + 1$ immediately yields $s_5(3) \ge 3 \cdot 45 + 1 = 136 > 125 = 4 \cdot 2^5 - 3$ and $s_6(3) \ge 3 \cdot 112 + 1 = 337 > 253 = 4 \cdot 2^6 - 3$. For any $r \ge 6$, write $r = 6k + j$ with $k = \lfloor r/6 \rfloor \ge 1$ and $0 \le j \le 5$. Since the Cartesian product of cap sets is a cap set (three distinct product vectors summing to $\mathbf{0}$ must differ in some factor, forming a collinear triple in that factor) and $\{0, 1\} \subset \mathbb{F}_3$ is a $2$-cap, the product $K_6^k \times \{0, 1\}^j \subset \mathbb{F}_3^r \setminus \{\mathbf{0}\}$ (nonzero because $k \ge 1$ and $\mathbf{0} \notin K_6$) is a cap set of size $112^k \cdot 2^j$. Hence
$$s_r(3) \ge 3 \cdot 112^k \cdot 2^j + 1 = 3 \cdot \Bigl(\frac{7}{4}\Bigr)^k \cdot 2^r + 1 \ge \frac{21}{4} \cdot 2^r + 1 > 4 \cdot 2^r - 3$$
for every $r \ge 6$, with self-contained exponential growth $\Omega((112^{1/6})^r)$ ($112^{1/6} > 2$), and via Edel's theorem [Ede04] ($c_3(r) = \Omega(2.2173^r)$) we have $s_r(3) = \Omega(2.2173^r)$. $\blacksquare$

---

## 5. Proof of Theorem 4 and Proposition 4.1

*Proof of Theorem 4(a).* Let $r \ge 1$ and let $n \ge 3$ be odd. Put $C = \{1, 2\}^r \subset \mathbb{Z}^r$ ($|C| = 2^r$), and consider the sequence
$$A = \prod_{\mathbf{v} \in C} \Bigl(\mathbf{v}^{[n-1]} \, \bigl(-(n-1)\mathbf{v}\bigr)\Bigr)$$
of length $2^r n$. Every coordinate of every term of $A$ lies in $\{1, 2, -(n-1), -2(n-1)\}$; since $n$ is odd, $\gcd(1, n) = \gcd(2, n) = \gcd(n-1, n) = 1$, so $A$ is coprime-admissible.

Suppose $\mathbf{a}_1, \dots, \mathbf{a}_n$ are $n$ terms of $A$ with $\sum_{i=1}^n \mathbf{a}_i \equiv \mathbf{0} \pmod n$. Since $-(n-1)\mathbf{v} \equiv \mathbf{v} \pmod n$, each $\mathbf{a}_i$ satisfies $\mathbf{a}_i \equiv \mathbf{v}_i \pmod n$ for a unique $\mathbf{v}_i \in \{1, 2\}^r$. For each coordinate $j \in [r]$, we have $v_{ij} \in \{1, 2\}$, so
$$n \le \sum_{i=1}^n v_{ij} \le 2n.$$
Because $n \mid \sum_{i=1}^n v_{ij}$, we must have $\sum_{i=1}^n v_{ij} \in \{n, 2n\}$, which forces either $v_{1j} = \dots = v_{nj} = 1$ or $v_{1j} = \dots = v_{nj} = 2$. As this holds for every $j \in [r]$, we deduce $\mathbf{v}_1 = \dots = \mathbf{v}_n = \mathbf{v}$ for a single $\mathbf{v} \in C$. Since $A$ has exactly $n$ terms congruent to $\mathbf{v} \pmod n$, the selected subsequence must consist of all $n$ of them, whose sum is $(n-1)\mathbf{v} - (n-1)\mathbf{v} = \mathbf{0} \equiv \mathbf{0} \pmod{n^2}$. Hence $A$ is bad and $t_r(n) \ge 2^r n + 1$. $\blacksquare$

*Proof of Theorem 4(b).* Let $r \ge 2$ and let $n \ge 2$ satisfy $p_{\min}(n) \ge 2^r$. Recall from [LLSZ26, Theorem 1.1] the bad sequence $A_{r,n} = \prod_{\mathbf{v} \in V_r} \mathbf{v}^{[n-1]}$ of length $(2^{r+1} - 2)(n - 1)$, where $V_r = \{\pm \mathbf{1}_J : \emptyset \neq J \subseteq [r]\}$. For completeness, its badness follows in three lines: every $\mathbf{v} = (v_1, \dots, v_r) \in V_r$ satisfies $|v_j| \le 1$ and $|v_j - v_k| \le 1$ for all $j, k \in [r]$; if $\mathbf{x} = \sum_{i=1}^n \mathbf{a}_i \in n\mathbb{Z}^r$ for $n$ terms $\mathbf{a}_i$ of $A_{r,n}$, then $\mathbf{y} = \mathbf{x}/n \in \mathbb{Z}^r$ is an average of $n$ points of $V_r$, so $|y_j| \le 1$ and $|y_j - y_k| \le 1$, hence $\mathbf{y} \in \{\mathbf{0}\} \cup V_r$. If $\mathbf{y} \in V_r$, say $\mathbf{y} = \mathbf{1}_J$, then for $k = |J|$ the linear functional $\ell_J(\mathbf{z}) = (r - k + 1)\sum_{j \in J} z_j - k\sum_{j \notin J} z_j$ achieves its unique maximum on $V_r$ at $\mathbf{1}_J$ (since $\ell_J(\mathbf{1}_K) \le k(r-k+1)$ with equality iff $K = J$, and $\ell_J(-\mathbf{1}_K) \le k(r-k) < k(r-k+1)$), forcing $\mathbf{a}_1 = \dots = \mathbf{a}_n = \mathbf{1}_J$, impossible as each vertex has multiplicity $n - 1$ (and symmetrically for $-\mathbf{1}_J$). Thus $\mathbf{y} = \mathbf{0}$, so $\mathbf{x} = \mathbf{0} \in n^2\mathbb{Z}^r$.

Now define the $r \times r$ circulant integer matrix $M_r = (m_{ij})_{0 \le i, j \le r-1}$ with first row $(1, 2, 4, \dots, 2^{r-1})$, i.e., $m_{ij} = 2^{(j - i) \bmod r}$. Let $P$ be the $r \times r$ cyclic shift matrix with $(P \mathbf{x})_i = x_{(i+1) \bmod r}$. Entry $(i, j)$ of $(I_r - 2P) M_r$ is
$$m_{ij} - 2 m_{(i+1) \bmod r, j} = \begin{cases} 1 - 2 \cdot 2^{r-1} = -(2^r - 1) & \text{if } j = i, \\ 2^{(j-i) \bmod r} - 2 \cdot 2^{(j-i-1) \bmod r} = 0 & \text{if } j \neq i, \end{cases}$$
giving the exact matrix identity
$$(I_r - 2P) M_r = -(2^r - 1) I_r. \tag{5.1}$$
Expanding $\det(I_r - 2P)$ along its permutation expansion yields only two nonzero terms: the identity permutation ($1^r = 1$) and the single $r$-cycle (sign $(-1)^{r-1}$ times $(-2)^r = (-1)^r 2^r$, giving $-2^r$). Hence $\det(I_r - 2P) = 1 - 2^r = -(2^r - 1)$. Taking determinants in (5.1) gives
$$-(2^r - 1) \det(M_r) = (-1)^r (2^r - 1)^r \implies \det(M_r) = (-1)^{r-1} (2^r - 1)^{r-1}.$$
Because every prime divisor of $2^r - 1$ is at most $2^r - 1 < 2^r \le p_{\min}(n)$, we have $\gcd(\det(M_r), n) = 1$, so $M_r \in \mathrm{GL}_r(\mathbb{Z}/n^2\mathbb{Z})$.

Consider the transformed sequence $M_r A_{r, n} = \prod_{\mathbf{v} \in V_r} (M_r \mathbf{v})^{[n-1]}$ of length $(2^{r+1} - 2)(n - 1)$.
1. **Coprime-admissibility:** For any nonempty $J \subseteq [r]$, each coordinate of $M_r(\mathbf{1}_J)$ is a sum of a nonempty subset of $\{1, 2, 4, \dots, 2^{r-1}\}$, hence an integer in $\{1, 2, \dots, 2^r - 1\}$. Thus every coordinate of every vector in $M_r(V_r)$ belongs to $\pm\{1, 2, \dots, 2^r - 1\}$. Since $p_{\min}(n) \ge 2^r$, every integer in $\pm\{1, \dots, 2^r - 1\}$ is coprime to $n$.
2. **Badness:** Because $M_r$ is invertible modulo $n^2$ (and hence modulo $n$), for any $n$-term subsequence $B$ of $A_{r, n}$ we have $M_r \sigma(B) \equiv \mathbf{0} \pmod{n^k} \iff \sigma(B) \equiv \mathbf{0} \pmod{n^k}$ for $k \in \{1, 2\}$. Thus badness of $A_{r, n}$ transfers directly to $M_r A_{r, n}$.

Hence $t_r(n) \ge (2^{r+1} - 2)(n - 1) + 1$. Setting $r = 2$: $p_{\min}(n) \ge 4$ holds if and only if $\gcd(n, 6) = 1$, in which case $t_2(n) \ge 6(n - 1) + 1 = 6n - 5 > 4n + 1$ for every $n \ge 5$ with $\gcd(n, 6) = 1$, disproving the rank-two coprime equality $t_2(n) = 4n + 1$ ([Sun26, v3, Conjecture 1.1]; [Sun26, v5, Remark 1.6]). $\blacksquare$

*Proof of Proposition 4.1.* Sufficiency ($\gcd(n, 6) = 1$) is proved above using $M_2 = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$. For necessity, suppose $M \in \mathrm{GL}_2(\mathbb{Z}/n^2\mathbb{Z})$ maps $V_2$ into $((\mathbb{Z}/n\mathbb{Z})^\times)^2$ modulo $n$.
- If $2 \mid n$, then reducing modulo $2$ gives $M(1, 0) \equiv M(0, 1) \equiv (1, 1) \pmod 2$, so $M(1, 1) \equiv (0, 0) \pmod 2$, impossible.
- If $3 \mid n$, write $M(1, 0) \equiv (a, c) \pmod 3$ and $M(0, 1) \equiv (b, d) \pmod 3$ with $a, b, c, d \in \{1, 2\} \subset \mathbb{F}_3$. Since $M(1, 1) \equiv (a + b, c + d) \pmod 3$ must also have both coordinates in $\{1, 2\} \subset \mathbb{F}_3$, we must have $a = b$ and $c = d$ in $\mathbb{F}_3$ (since in $\mathbb{F}_3$, $1 + 2 = 0$). Therefore $\det M = ad - bc \equiv ac - ac = 0 \pmod 3$, contradicting $M \in \mathrm{GL}_2(\mathbb{Z}/n^2\mathbb{Z})$. $\blacksquare$

---

## 6. Computational Verification Summary

The standalone Python script `src/verify_zerosum_n2.py` (invoked via `./verify.sh` using only Python standard-library modules and exact integer arithmetic, with zero floating-point operations, zero true division, and zero `assert` statements) independently certifies:

1. **Theorem 1:** The degree inequality $(r(p^a - 1) + 1) p^{a-1} < p^{2a}$ for all primes $p \le 29$, $1 \le a \le 4$, $1 \le r \le p$; exact polynomial-ring computations in $\mathbb{F}_p[X_1,\dots,X_r]/(X_j^{p^{2a}})$ plus direct subset-sum injectivity checks confirming sharpness and lift nonvanishing; and an exhaustive check of the unique-factorization boundary at $(p, r) = (2, 3)$.
2. **Theorem 2 & Corollary 1:** All covering-lemma threshold inequalities for $r \in \{1, 2, 3\}$, the induction recurrence and complement sizes of Theorem 2(b) for all odd primes $p \le 97$ and $4 \le r \le p + 1$, the comparison $2^{r-3} < r^4$ ($4 \le r \le 14$) against [LLSZ26, Remark 4.1], the exact integer inequalities $5^2 < 2^7$ and $r^2 + 2r < 2^r$ ($6 \le r \le 100$) for Corollary 1, and exact subset-sum DP verification of the extremal $w$-bad sequences $E_{3,p}$ of length $6p - 6$ for $p \in \{2, 3, 5\}$.
3. **Theorem 3:** Exhaustive linear-algebraic verification over all $2^8 - 1 = 255$ nonempty supports in $\mathbb{F}_3^2 \setminus \{\mathbf{0}\}$ confirming $s_2(3) = 13$, explicit check of the $5$-line identity $L_1 + L_2 + L_5 - L_3 - L_4 = 3(1, 1)$ and a $12$-term extremal bad sequence; plus explicit construction and exhaustive collinearity-free verification of the $112$-cap $K_6 \subset \mathbb{F}_3^6 \setminus \{\mathbf{0}\}$ and $45$-cap $K_5 \subset \mathbb{F}_3^5 \setminus \{\mathbf{0}\}$, together with the Nill barrier break for $5 \le r \le 60$.
4. **Theorem 4 & Proposition 4.1:** Direct DP verification of coprime-admissibility and badness for Theorem 4(a) at $(r, n) \in \{(2, 3), (2, 5), (2, 7), (3, 3), (3, 5)\}$; exact verification of $(I_r - 2P)M_r = -(2^r - 1)I_r$, Bareiss integer determinant $\det(M_r) = (-1)^{r-1}(2^r - 1)^{r-1}$, and coordinate bounds on $V_r$ for $2 \le r \le 8$; direct DP verification of $t_2(n) \ge 6n - 5 > 4n + 1$ for $n \in \{5, 7, 11\}$; and an exhaustive check over all $81$ matrices in $M_2(\mathbb{F}_3)$ confirming Proposition 4.1.

---

## References

- **[Ayr26]** L. M. Ayre, *Lifted zero sums in rank two at prime powers*, manuscript and Lean formalization, November 2026 (`https://github.com/LuminaBench/solved-conjectures/blob/main/solves/rank-two-prime-power/README.md`).
- **[Ede04]** Y. Edel, *Extensions of generalized product caps*, Des. Codes Cryptogr. **31** (2004), 5–14. DOI: `10.1023/A:1027365901231`.
- **[EEGKR07]** Y. Edel, C. Elsholtz, A. Geroldinger, S. Kubertin, and L. Rackham, *Zero-sum problems in finite abelian groups and affine caps*, Q. J. Math. **58** (2007), 159–186. DOI: `10.1093/qmath/ham003`.
- **[EFLS02]** Y. Edel, S. Ferret, I. Landjev, and L. Storme, *The classification of the largest caps in $\mathrm{AG}(5,3)$*, J. Combin. Theory Ser. A **99** (2002), 95–110. DOI: `10.1006/jcta.2002.3261`.
- **[EGZ61]** P. Erdős, A. Ginzburg, and A. Ziv, *Theorem in the additive number theory*, Bull. Res. Council Israel Sect. F **10** (1961), 41–43.
- **[GHJLW25]** W. Gao, W. Hui, X. Jiang, Y. Li, and X. Wang, *On zero-sum subsequences of cross number $1$*, Acta Arith. **219** (2025), 347–363. DOI: `10.4064/aa240825-15-11`.
- **[GJLLY26]** W. Gao, X. Jiang, W. Lei, C. Lin, and W. Yang, *A new problem from zero-sum theory*, Acta Arith. **224** (2026), 71–79. DOI: `10.4064/aa251115-21-1`.
- **[Har73]** H. Harborth, *Ein Extremalproblem für Gitterpunkte*, J. Reine Angew. Math. **262/263** (1973), 356–360. DOI: `10.1515/crll.1973.262-263.356`.
- **[Hil73]** R. Hill, *On the largest size of cap in $S_{5,3}$*, Atti Accad. Naz. Lincei Rend. Cl. Sci. Fis. Mat. Nat. (8) **54** (1973), 378–384.
- **[Lin26]** C. Lin, *The zero-sum constant $\mathsf{s}_p^*$ and inverse problem*, preprint, arXiv:2611.14248v1, November 2026.
- **[LLSZ26]** Y. Li, S. Ling, Z. Sun, and S. Zhu, *Proofs and disproofs of some conjectures on zero-sum problems of new types*, preprint, arXiv:2610.19965, October 2026.
- **[LM24]** S. Letzter and N. Morrison, *Directed cycles with zero weight in $\mathbb{Z}_p^k$*, J. Combin. Theory Ser. B **168** (2024), 192–207. DOI: `10.1016/j.jctb.2024.05.002`.
- **[Mat13]** K. Matomäki, *On sumsets of multisets in $\mathbb{Z}_p^m$*, Electron. J. Combin. **20** (3) (2013), #P30, 10 pp. DOI: `10.37236/3269`.
- **[Nil05]** B. Nill, *Gorenstein toric Fano varieties*, Manuscripta Math. **116** (2005), 183–210. DOI: `10.1007/s00229-004-0532-3`.
- **[Ols69]** J. E. Olson, *A combinatorial problem on finite Abelian groups, I*, J. Number Theory **1** (1969), 8–10. DOI: `10.1016/0022-314X(69)90021-3`.
- **[Rei07]** C. Reiher, *On Kemnitz' conjecture concerning lattice-points in the plane*, Ramanujan J. **13** (2007), 333–337. DOI: `10.1007/s11139-006-0256-y`.
- **[Sun26]** Z.-W. Sun, *On zero-sum problems of new types*, preprint, arXiv:2606.18234 (June 2026; v5, July 2026).
