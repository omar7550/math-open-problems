# Breaking the $2/3$ Barrier and Tightening Sum–Difference Exponents for Leaf-to-Leaf Path Lengths in $1$–$3$ Trees

**Author:** Omar  
**Date:** December 2026

## Abstract

In *Leaf-to-leaf paths and cycles in degree-critical graphs* (*Combinatorica* **46**(2), 2026, Article 11), Di Braccio, Katsamaktsis, Ma, Malekshahian, and Zhao resolved several conjectures of Narins, Pokrovskiy, and Szabó on short leaf-to-leaf path lengths in $1$–$3$ trees, proving that the optimal exponent $c^* \in [0, 1]_{\mathbb{R}}$ (such that every sufficiently large even-order $1$–$3$ tree contains $\Omega(N^c)$ distinct leaf-to-leaf path lengths in $[0, N]$) satisfies $\frac{2}{3} \le c^* \le \bigl(2 - \frac{\ln 10}{\ln 13}\bigr)^{-1} \approx 0.9072$. In Section 5 (Problems D and E and the accompanying sum–difference question for Proposition 10), they asked to determine $c^*$, to improve the lower bound $c' \ge \frac{2}{3}$ on the additive sequence exponent $c'$ governing
$$S(a) \;=\; \{a_i + a_j + (j - i) : 1 \le i < j \le n\} \qquad (0 \le a_i \le n^c),$$
and to determine the optimal exponent $\beta$ attainable in their interval-covering construction (Proposition 10).

We break the $\frac{2}{3}$ lower-bound barrier for both $c'$ and $c^*$ all the way to $\frac{3}{4}$, prove an exact transfer equivalence equating the relaxed-range interval-covering exponent $\beta_{\mathrm{int}}^{\mathrm{rel}}$ with the unconstrained sum–difference exponent $\beta_{\mathrm{SD}} = \inf \frac{\ln |A + B|}{\ln |A - B|}$, and substantially tighten the upper bounds on both $c'$ and $c^*$, compressing the open interval from $[2/3, 0.9073]_{\mathbb{R}}$ (width $0.2406$) to $[0.7500, 0.8241]_{\mathbb{R}}$ (width $0.0741$):

1. **Three-Block Petridis–Ruzsa Telescoping Bound (Theorem 1 — Breaking $c' \ge 2/3$ to $c' \ge 3/4$ for Problem E).** Using a self-contained three-block Petridis–Ruzsa inequality $|X_1|\,|Y_3|\,|Y_2 - X_2| \le |X_1 + Y_2|\,|X_1 + Y_3|\,|X_2 + Y_3|$ (Lemma 1), we prove two unconditional bounds for every integer $n \ge 2$:
   - For **arbitrary unbounded** real sequences $(a_1, \dots, a_n) \in \mathbb{R}^n$, $|S(a)| = \Omega\!\bigl(n^{2/3} / (\ln(2n))^{2/3}\bigr)$ (improving the $\sqrt{n}$ Erdős–Szekeres bound of `[DKMMZ26, Lemma 9]` for $m > n/2$).
   - For **bounded** real sequences $(a_1, \dots, a_n) \in [0, m]_{\mathbb{R}}^n$ ($m \ge 1$), $|S(a)| = \Omega\!\bigl(\max\bigl\{\frac{n}{m^{1/3}\ln(2m)},\, \frac{n^{2/3}}{(\ln(2n))^{2/3}}\bigr\}\bigr)$. In particular, for every $c \in [0, 3/4)_{\mathbb{R}}$ and $m = n^c$, $|S(a)| = \omega(n^c)$, proving $c' \ge \frac{3}{4}$.
2. **Breaking the $2/3$ Barrier for $1$–$3$ Trees (Theorem 2 — Improving Problem D from $2/3$ to $3/4$).** Combining Theorem 1 with the binary-subtree dichotomy of `[DKMMZ26]` yields $c^* \ge c' \ge \frac{3}{4}$. Specifically, for every sufficiently large $N$ and every even $n \ge 2^{N/2}$, every $n$-vertex $1$–$3$ tree contains $\Omega\!\bigl(N^{3/4} / (\ln N)^{3/4}\bigr)$ distinct leaf-to-leaf path lengths in $[0, N]$, strictly surpassing the $O(N^{2/3})$ single-leaf witness barrier of `[DKMMZ26, Theorem 5(ii)]`.
3. **Interval-Covering Transfer Theorem and Upper Bounds (Theorem 3 — Optimal $\beta$ and Upper Bounds on $c', c^*$).** Allowing a constant-factor sumset range $U + V \subseteq [1, C m]$ with $[1, m] \subseteq U - V$ preserves the exact tree and sequence exponent $\frac{1}{2 - \beta}$ (Lemma 2). Adapting the random-projection-and-translates paradigm of Green and Ruzsa `[GR19, Proposition 2.1 and Appendix A]` to the full-sumset interval-covering setting via Cartesian powers, pairwise-independent linear hashing modulo a prime, deterministic greedy shift covering, and a signed-digit base-$p$ representation lemma (Lemmas 3 and 4), we prove that the relaxed-range interval-covering infimum equals the unconstrained sum–difference infimum: $\beta_{\mathrm{int}}^{\mathrm{rel}} = \beta_{\mathrm{SD}}$. Combining this full-sumset transfer with the Hennecart–Robert–Yudin lattice simplex `[HRY99]` gives $\beta_{\mathrm{int}}^{\mathrm{rel}} = \beta_{\mathrm{SD}} \le \beta_{\mathrm{HRY}} := \frac{\ln 2}{\ln(1 + \sqrt{2})} \approx 0.786440$, yielding the new upper bound for `[DKMMZ26, Problems D and E]`
   $$\frac{3}{4} \;=\; 0.75 \;\le\; c' \;\le\; c^* \;\le\; \frac{1}{2 - \beta_{\mathrm{HRY}}} \;=\; \frac{\ln(1 + \sqrt{2})}{\ln(3 + 2\sqrt{2}) - \ln 2} \;\approx\; 0.824022.$$
4. **Diameter Rigidity and Explicit Deterministic Constructions (Theorem 4).** For the literal unrelaxed condition $U + V \subseteq [1, m] \subseteq U - V$ ($C = 1$) of `[DKMMZ26, Proposition 10]`, diameter equality $\mathrm{diam}(U + V) = \mathrm{diam}(U - V)$ forces $U - V = [1, m]$ with zero slack. Even under literal $C = 1$, the explicit $5$-element base-$19$ difference basis $A = \{0, 1, 2, 6, 9\}$ achieves $\beta = \frac{\ln 14}{\ln 19} \approx 0.896285$ and $c' \le c^* \le 0.906031$, strictly improving `[DKMMZ26]`'s base-$13$ witness ($\frac{\ln 10}{\ln 13} \approx 0.897712$, $0.907204$). Under signed-digit base-$B$ expansion (Theorem 3 without probability), the explicit Singer difference set for $\mathrm{PG}(2, 7)$ ($B = 57$, $|A| = 8$, $|A + A| = 36$) yields finite-level exponents approaching $\beta_{57} = \frac{\ln 36}{\ln 57} \approx 0.886340$ and the deterministic bound $c' \le c^* \le 0.897940 < 0.90$. The exact values of $c'$, $c^*$, and $\beta_{\mathrm{SD}}$ (as well as `[DKMMZ26, Problem F]`) remain open.

---

## 1. Introduction and Background

A **$1$–$3$ tree** is a finite tree in which every vertex has degree either $1$ or $3$ (necessarily of even order $n \ge 2$). Motivated by a 1988 question of Erdős, Faudree, Gyárfás, and Schelp on cycle lengths in degree $3$-critical graphs, Narins, Pokrovskiy, and Szabó `[NPSz17]` constructed $1$–$3$ trees avoiding specific leaf-to-leaf path lengths and conjectured that every large $1$–$3$ tree still contains $\Omega(N)$ distinct leaf-to-leaf path lengths in $[0, N]$ (for all $N$ and all sufficiently large even $n$).

In `[DKMMZ26]`, Di Braccio, Katsamaktsis, Ma, Malekshahian, and Zhao disproved this linear conjecture in strong form (`[DKMMZ26, Theorem 3]`): for all $N \ge 1$ and all even $n \ge N$, there exists an $n$-vertex $1$–$3$ tree having $O(N^c)$ distinct leaf-to-leaf path lengths in $[0, N]$ with
$$c \;=\; \left(2 - \frac{\ln 10}{\ln 13}\right)^{-1} \;\approx\; 0.907204$$
(quoted as $0.9073$ in `[DKMMZ26]`). In the complementary direction, they proved (`[DKMMZ26, Theorem 4]`) that for all $N \ge 1$ and all even $n \ge 2^{N/2}$, every $n$-vertex $1$–$3$ tree contains $\Omega(N^{2/3})$ distinct leaf-to-leaf path lengths in $[0, N]$. Moreover, `[DKMMZ26, Theorem 5]` showed that $\Omega(N^{2/3})$ is tight when all path lengths must be witnessed by a *single* leaf.

In Section 5 of `[DKMMZ26]`, the authors posed two central open exponent problems together with an accompanying additive-combinatorics question:

- **Problem D (`[DKMMZ26, Section 5]`):** Determine the supremum $c^*$ over all $c \in [0, 1]_{\mathbb{R}}$ such that for all $N \ge 1$ and all sufficiently large even $n$ (as a function of $N$ and $c$), every $n$-vertex $1$–$3$ tree contains leaf-to-leaf paths of $\Omega(N^c)$ distinct lengths in $[0, N]$. (Previously known: $\frac{2}{3} \le c^* \le 0.907204$.)
- **Problem E (`[DKMMZ26, Section 5]`):** Determine the supremum $c'$ over all $c \in [0, 1]_{\mathbb{R}}$ such that for all sufficiently large $n$ and all sequences $(a_i)_{i=1}^n$ of non-negative integers with $a_i \le n^c$, the set
  $$S(a) \;:=\; \bigl\{a_i + a_j + (j - i) : 1 \le i < j \le n\bigr\}$$
  satisfies $|S(a)| = \Omega(n^c)$. (Previously known: $c' \ge \frac{2}{3}$, from the Erdős–Szekeres bound `[DKMMZ26, Lemma 9]`: $\max(|\{a_i + i\}|, |\{a_i - i\}|) \ge \frac{n}{4\sqrt{m}}$.)
- **Optimal $\beta$ for `[DKMMZ26, Proposition 10]`:** Determine the smallest exponent $\beta \in (0, 1)$ achievable by finite sets $U, V \subseteq \mathbb{Z}$ satisfying $U + V \subseteq [m] \subseteq U - V$ and $|U + V| = m^\beta$, where `[DKMMZ26, Proposition 10]` converts any such pair into a $1$–$3$ tree with $O(M^{\frac{1}{2 - \beta}})$ distinct leaf-to-leaf path lengths in $[M]$. (Previously known: $\frac{2}{3} \le \beta \le \frac{\ln 10}{\ln 13} \approx 0.897712$, via `[Ruz96]` and `[DKMMZ26]`; for unconstrained sets, recall `[FP73]`'s single-set bound $|A + A| \ge |A - A|^{3/4}$, `[Ruz92]`'s probabilistic constructions, `[HRY99]`'s lattice simplex exponent $\beta_{\mathrm{HRY}} = \frac{\ln 2}{\ln(1+\sqrt{2})}$, `[GMR10]`'s submultiplicativity theory, `[GR19, Proposition 2.1 and Appendix A]`'s random-projection-and-translates interval-covering technique in the arithmetic Kakeya setting, and `[CPS24]`'s $|A + A| \le |A - A|^{0.868}$ at the $|A - A| \ge |A|^{2-\varepsilon}$ endpoint, whereas `[DKMMZ26, Section 5]` did not transfer unconstrained sum–difference pairs to the full-sumset interval-covering setting or improve $\beta$ below $\frac{\ln 10}{\ln 13}$. Note also that `[DKMMZ26, Lemma 9]` relied on the Erdős–Szekeres theorem `[ES35]`.)

### Notation and Scope

For integers $a \le b$, we write $[a, b] := \{a, a + 1, \dots, b\}$ and $[m] := [1, m]$ for integer intervals; for real numbers $u \le v$, we write $[u, v]_{\mathbb{R}} := \{x \in \mathbb{R} : u \le x \le v\}$ (and similarly $[u, v)_{\mathbb{R}}, (u, v)$) for real intervals. Following `[DKMMZ26]`, a single leaf in a tree witnesses the trivial leaf-to-leaf path of length $0$ (from the leaf to itself), so $0$ is always counted among leaf-to-leaf path lengths in $[0, N]$. For finite sets $A, B$ in an abelian group, $A + B := \{a + b : a \in A, b \in B\}$ and $A - B := \{a - b : a \in A, b \in B\}$. For a finite nonempty $A \subset \mathbb{Z}$, its diameter is $\mathrm{diam}(A) := \max(A) - \min(A)$. Throughout, $\ln$ denotes the natural logarithm and $\log_2$ the base-$2$ logarithm.

**Summary of scope:** We resolve the $\frac{2}{3}$-barrier question for both Problem D and Problem E (proving $c^* \ge c' \ge \frac{3}{4}$), adapt the projection-and-translates paradigm of `[GR19]` to the full-sumset condition $U + V \subseteq [1, C m]$ of `[DKMMZ26, Proposition 10]` to prove the exact equivalence $\beta_{\mathrm{int}}^{\mathrm{rel}} = \beta_{\mathrm{SD}}$, combine this with `[HRY99]`'s simplex exponent to establish $c' \le c^* \le \frac{1}{2 - \beta_{\mathrm{HRY}}} \approx 0.824022$, characterize diameter rigidity at literal $C = 1$, and provide improved explicit deterministic constructions for both $C = 1$ (base $19$) and signed-digit expansions (Singer base $57$). Determining the exact values of $c'$, $c^*$, $\beta_{\mathrm{SD}}$, and literal-$C = 1$ $\beta_{\mathrm{int}}$ (as well as `[DKMMZ26, Problem F]` on consecutive even cycle lengths in degree $3$-critical graphs) remains open.

---

## 2. Three-Block Petridis–Ruzsa Inequality and Theorem 1 ($c' \ge 3/4$)

The reason `[DKMMZ26, Lemma 9]` stopped at $c' \ge \frac{2}{3}$ is that it bounded only $\max(|\{a_i + i\}|, |\{a_i - i\}|)$, which corresponds to holding one index fixed (i.e., counting leaf-to-leaf paths witnessed by a single leaf). Writing
$$x_i := a_i - i, \qquad y_j := a_j + j,$$
we have the exact identities
$$a_i + a_j + (j - i) \;=\; x_i + y_j \qquad (1 \le i < j \le n), \qquad y_i - x_i \;=\; 2i \qquad (1 \le i \le n).$$
Thus on any index block $B$, the difference set $Y_B - X_B$ contains $\{2i : i \in B\}$ and therefore has cardinality at least $|B|$, whereas $S(a)$ contains the *upper-triangular* sumsets $X_{B_1} + Y_{B_2}$ for all blocks $B_1 < B_2$. To leverage $|Y_B - X_B| \ge |B|$ using *only* upper-triangular sums ($t_1 < t_2 < t_3$), we prove the following three-block additive inequality.

### Lemma 1 (Three-Block Petridis–Ruzsa Inequality)

*Let $X_1, X_2, Y_2, Y_3$ be finite nonempty subsets of an abelian group $\Gamma$. Then*
$$|X_1| \cdot |Y_3| \cdot |Y_2 - X_2| \;\le\; |X_1 + Y_2| \cdot |X_1 + Y_3| \cdot |X_2 + Y_3|.$$

#### Proof

We prove both ingredients self-containedly.

**Step 1 (Petridis's inequality `[Pet12]`).** Choose a nonempty subset $U \subseteq X_1$ minimizing the ratio $K := |U + Y_2| / |U|$. Since $X_1$ itself is a candidate, $K \le |X_1 + Y_2| / |X_1|$. We show by induction on $|C|$ that for every finite nonempty $C \subseteq \Gamma$,
$$|U + Y_2 + C| \;\le\; K \cdot |U + C|.$$
For $|C| = 1$, writing $C = \{c\}$, both sides equal $|U + Y_2| = K|U|$. For the inductive step, write $C = C_0 \cup \{c\}$ with $C_0 \neq \emptyset$ and $c \notin C_0$, and define
$$U'' \;:=\; \{u \in U : u + c \in U + C_0\} \;\subseteq\; U.$$
Then $U + C = (U + C_0) \sqcup ((U \setminus U'') + c)$, so $|U + C| = |U + C_0| + |U| - |U''|$. Moreover, every element of $U'' + Y_2 + c$ already belongs to $U + Y_2 + C_0$: if $u \in U''$, then $u + c = u' + c'$ for some $u' \in U, c' \in C_0$, so $u + y + c = u' + y + c' \in U + Y_2 + C_0$ for all $y \in Y_2$. Hence
$$|U + Y_2 + C| \;\le\; |U + Y_2 + C_0| + |(U + Y_2 + c) \setminus (U'' + Y_2 + c)| \;=\; |U + Y_2 + C_0| + |U + Y_2| - |U'' + Y_2|.$$
If $U'' = \emptyset$, then $|U'' + Y_2| = 0 = K|U''|$; if $U'' \neq \emptyset$, then $|U'' + Y_2| \ge K|U''|$ by the minimality of $U$. In either case $|U + Y_2| - |U'' + Y_2| \le K(|U| - |U''|)$. Combining this with the induction hypothesis $|U + Y_2 + C_0| \le K|U + C_0|$ yields $|U + Y_2 + C| \le K|U + C|$, completing the induction.

Applying this with $C = Y_3$ and picking any $u_0 \in U$ gives
$$|Y_2 + Y_3| \;=\; |\{u_0\} + Y_2 + Y_3| \;\le\; |U + Y_2 + Y_3| \;\le\; K|U + Y_3| \;\le\; \frac{|X_1 + Y_2|}{|X_1|} \cdot |X_1 + Y_3|.$$

**Step 2 (Ruzsa's triangle inequality `[Ruz96]`).** For each $d \in Y_2 - X_2$, fix one pair $(y_d, x_d) \in Y_2 \times X_2$ such that $y_d - x_d = d$. Define the map
$$\Phi : (Y_2 - X_2) \times Y_3 \;\longrightarrow\; (Y_2 + Y_3) \times (X_2 + Y_3), \qquad \Phi(d, z) \;:=\; (y_d + z,\; x_d + z).$$
If $\Phi(d, z) = (u, v)$, then $u - v = y_d - x_d = d$, which uniquely recovers $d$ and hence the fixed pair $(y_d, x_d)$, and then $z = u - y_d$ is uniquely recovered. Thus $\Phi$ is injective, so
$$|Y_2 - X_2| \cdot |Y_3| \;\le\; |Y_2 + Y_3| \cdot |X_2 + Y_3|.$$
Substituting Step 1 into Step 2 and multiplying by $|X_1|$ yields the claimed inequality. $\square$

---

### Theorem 1 (Lower Bounds for $S(a)$ and $c' \ge 3/4$)

*Let $n \ge 2$ be an integer, $(a_1, \dots, a_n) \in \mathbb{R}^n$, and $S(a) := \{a_i + a_j + (j - i) : 1 \le i < j \le n\}$.*

1. **(Unbounded sequences)** *With no upper or lower bound on $(a_i)$,*
   $$|S(a)| \;\ge\; \frac{1}{12} \cdot \frac{n^{2/3}}{\bigl(\log_2(2n)\bigr)^{2/3}}.$$
2. **(Bounded sequences)** *If $0 \le a_i \le m$ for all $1 \le i \le n$ where $m \ge 1$ is real, then writing $M := \lceil m \rceil$ and $L_M := \max\bigl(1, \lceil \frac{1}{9}\ln M \rceil\bigr)$,*
   $$|S(a)| \;\ge\; \frac{1}{300} \cdot \max\!\left\{\frac{n}{M^{1/3} L_M},\;\; \frac{n^{2/3}}{\bigl(\log_2(2n)\bigr)^{2/3}}\right\}.$$
3. **(Resolution of the $2/3$ barrier for `[DKMMZ26, Problem E]`)** *For every $c \in [0, 3/4)_{\mathbb{R}}$ and every sequence of non-negative integers $(a_1, \dots, a_n)$ with $a_i \le n^c$, $|S(a)| = \Omega\bigl(n^{1 - c/3} / \ln(2n)\bigr) = \omega(n^c)$. Consequently, $c' \ge \frac{3}{4}$.*

#### Proof

**Proof of (1).** Put $K := 2\lfloor \log_2 n \rfloor + 3$. Since $n - (2\log_2 n + 3)$ is strictly increasing for $n \ge 3$ and $11 \ge 2\lfloor \log_2 11 \rfloor + 3 = 9$, the condition $n < K$ implies $n \le 10$ (indeed $n \in \{2, 3, 4, 5, 6, 8\}$), for which $n^{2/3} / (\log_2(2n))^{2/3} \le 10^{2/3} / (\log_2 20)^{2/3} < 2 < 12$, so the trivial bound $|S(a)| \ge 1$ already implies (1).

Assume now that $n \ge K$, and let $L := \lfloor n / K \rfloor \ge 1$. Partition the first $K L$ indices into $K$ contiguous blocks $B_t := [(t - 1)L + 1,\, tL]$ ($1 \le t \le K$), and define
$$X_t := \{a_i - i : i \in B_t\}, \qquad Y_t := \{a_i + i : i \in B_t\}.$$
For every $t \in [K]$, the map $i \mapsto (a_i + i) - (a_i - i) = 2i$ shows $|Y_t - X_t| \ge |B_t| = L$, whence $|X_t| \cdot |Y_t| \ge L$. For each odd index $t \in \{1, 3, \dots, K\}$ (of which there are $\frac{K + 1}{2} = \lfloor \log_2 n \rfloor + 2$ indices), the integer $b(t) := \lfloor \log_2 |X_t| \rfloor$ lies in $\{0, 1, \dots, \lfloor \log_2 L \rfloor\} \subseteq \{0, 1, \dots, \lfloor \log_2 n \rfloor\}$ (at most $\lfloor \log_2 n \rfloor + 1$ values). By the pigeonhole principle, there exist two odd indices $1 \le t_1 < t_3 \le K$ with $b(t_1) = b(t_3) = b$. Set $t_2 := t_1 + 1$; since $t_1, t_3$ are distinct odd integers, $t_1 < t_2 < t_3$.

Then $|X_{t_1}| \ge 2^b$ and $|X_{t_3}| < 2^{b + 1}$, so $|Y_{t_3}| \ge L / |X_{t_3}| > L / 2^{b + 1}$, giving $|X_{t_1}| \cdot |Y_{t_3}| > L / 2$. Because $t_1 < t_2 < t_3$, every pair $(i, j)$ in $(B_{t_1} \times B_{t_2}) \cup (B_{t_1} \times B_{t_3}) \cup (B_{t_2} \times B_{t_3})$ satisfies $i < j$, so $X_{t_1} + Y_{t_2}$, $X_{t_1} + Y_{t_3}$, and $X_{t_2} + Y_{t_3}$ are all subsets of $S(a)$. Applying Lemma 1 yields
$$|S(a)|^3 \;\ge\; |X_{t_1} + Y_{t_2}| \cdot |X_{t_1} + Y_{t_3}| \cdot |X_{t_2} + Y_{t_3}| \;\ge\; |X_{t_1}| \cdot |Y_{t_3}| \cdot |Y_{t_2} - X_{t_2}| \;>\; \frac{L^2}{2}.$$
Since $n \ge K$ implies $L = \lfloor n / K \rfloor > \frac{n}{2K}$ (for $1 \le x < 2$, $\lfloor x \rfloor = 1 > \frac{x}{2}$; for $x \ge 2$, $\lfloor x \rfloor > x - 1 \ge \frac{x}{2}$) and $K = 2\lfloor \log_2 n \rfloor + 3 \le 3 \log_2(2n)$ for all $n \ge 2$, we obtain $L > \frac{n}{6 \log_2(2n)}$, and therefore
$$|S(a)| \;>\; 2^{-1/3} L^{2/3} \;>\; \frac{1}{2^{1/3} \cdot 6^{2/3}} \cdot \frac{n^{2/3}}{\bigl(\log_2(2n)\bigr)^{2/3}} \;>\; \frac{1}{12} \cdot \frac{n^{2/3}}{\bigl(\log_2(2n)\bigr)^{2/3}},$$
since $2 \cdot 36 = 72 < 1728 = 12^3$. This proves (1).

**Proof of (2).** By (1), the second term inside the $\max$ already holds unconditionally with constant $\frac{1}{12} > \frac{1}{300}$. It remains to prove $|S(a)| \ge \frac{n}{300 M^{1/3} L_M}$.

Set $T := \lfloor n / M \rfloor$ and $K := L_M = \max(1, \lceil \frac{1}{9}\ln M \rceil)$. Suppose first that $T < 12 K$. We verify that the unbounded bound (1) (together with $|S(a)| \ge 1$) already implies $|S(a)| \ge \frac{n}{300 M^{1/3} K}$:
- If $n \le 300$, then $\frac{n}{300 M^{1/3} K} \le \frac{300}{300} = 1 \le |S(a)|$.
- Assume $n > 300$. If $M \ge n$, then $M^{1/3} \ge n^{1/3}$ and $K \ge \frac{1}{9}\ln M \ge \frac{1}{9}\ln n = \frac{\ln 2}{9}\log_2 n$. Since $n > 300 > 2^8$ implies $\log_2(2n) = \log_2 n + 1 < \frac{9}{8}\log_2 n$ and $(\log_2(2n))^{1/3} > 2$, we have $K > \frac{8\ln 2}{81}\log_2(2n) > \frac{1}{15}\log_2(2n)$ (as $120\ln 2 > 83 > 81$) and hence
  $$\frac{n}{300 M^{1/3} K} \;<\; \frac{15}{300} \cdot \frac{n^{2/3}}{\log_2(2n)} \;<\; \frac{1}{40} \cdot \frac{n^{2/3}}{\bigl(\log_2(2n)\bigr)^{2/3}} \;<\; \frac{1}{12} \cdot \frac{n^{2/3}}{\bigl(\log_2(2n)\bigr)^{2/3}} \;\le\; |S(a)|.$$
- Otherwise $1 \le T < 12 K$, so $M \le n < (T + 1)M \le 12 K M$, which gives
  $$\frac{n}{300 M^{1/3} K} \;=\; \frac{n^{2/3}}{300 K^{2/3}} \left(\frac{n}{K M}\right)^{1/3} \;<\; \frac{12^{1/3}}{300} \cdot \frac{n^{2/3}}{K^{2/3}}.$$
  If $K = 1$, then $\frac{1}{9}\ln M \le 1 \implies M \le e^9 < 8104$, so $n < 12 M < 10^5$, hence $\log_2(2n) < 18$. Since $12 \cdot 18^2 = 3888 < 15625 = 25^3$, we have $\frac{12^{1/3}}{300} < \frac{25}{300 \cdot 18^{2/3}} = \frac{1}{12 \cdot 18^{2/3}} < \frac{1}{12(\log_2(2n))^{2/3}}$.
  If $K \ge 2$, then $n \ge M > e^9 > 8103 > 2^9$, so $\log_2(2n) < \frac{10}{9}\log_2 n$ and $12 K \le 12\bigl(\frac{1}{9}\ln M + 1\bigr) < M^{1/2}$ (since $\frac{4}{3}\ln x + 12 < \sqrt{x}$ for all $x > 8103$: at $x = 8103$, $\frac{4}{3}(9) + 12 = 24 < 90 < \sqrt{8103}$, and the derivative $\frac{1}{2\sqrt{x}} - \frac{4}{3x} > 0$ for all $x > 8$). Hence $n < 12 K M < M^{3/2}$, so $\ln M > \frac{2}{3}\ln n$, and therefore $K \ge \frac{1}{9}\ln M > \frac{2}{27}\ln n = \frac{2\ln 2}{27}\log_2 n > \frac{9}{10} \cdot \frac{2\ln 2}{27}\log_2(2n) = \frac{\ln 2}{15}\log_2(2n) > \frac{1}{22}\log_2(2n)$. Since $12 \cdot 22^2 = 5808 < 5832 = 18^3$, it follows that
  $$\frac{12^{1/3}}{300} \cdot \frac{n^{2/3}}{K^{2/3}} \;<\; \frac{12^{1/3} \cdot 22^{2/3}}{300} \cdot \frac{n^{2/3}}{\bigl(\log_2(2n)\bigr)^{2/3}} \;<\; \frac{18}{300} \cdot \frac{n^{2/3}}{\bigl(\log_2(2n)\bigr)^{2/3}} \;<\; \frac{1}{12} \cdot \frac{n^{2/3}}{\bigl(\log_2(2n)\bigr)^{2/3}} \;\le\; |S(a)|.$$

Assume therefore that $T = \lfloor n / M \rfloor \ge 12 K \ge 12$. Set $q := \lfloor T / 6 \rfloor \ge 2 K \ge 2$, and partition the first $T M$ indices into $T$ contiguous blocks
$$B_t \;:=\; \bigl[(t - 1)M + 1,\; t M\bigr] \qquad (t = 1, 2, \dots, T),$$
with $X_t := \{a_i - i : i \in B_t\}$ and $Y_t := \{a_i + i : i \in B_t\}$. For every $t \in [T]$, $|Y_t - X_t| \ge M$ and hence $|X_t| \cdot |Y_t| \ge M$.

For every $1 \le t_1 < t_2 \le T$, let $d := t_2 - t_1 \in [1, T - 1]$. For any $i \in B_{t_1}$ and $j \in B_{t_2}$, we have $0 \le a_i + a_j \le 2 M$ and $(d - 1)M + 1 \le j - i \le (d + 1)M - 1$, so
$$X_{t_1} + Y_{t_2} \;\subseteq\; S_d \;:=\; S(a) \cap \bigl[(d - 1)M + 1,\; (d + 3)M - 1\bigr]_{\mathbb{R}}.$$
For any fixed real $x$, the inequalities $(d - 1)M + 1 \le x \le (d + 3)M - 1$ are equivalent to $\frac{x + 1}{M} - 3 \le d \le \frac{x - 1}{M} + 1$, an interval of length $4 - \frac{2}{M} < 4$, containing at most $4$ integers $d$. Therefore,
$$\sum_{d = 1}^{T - 1} |S_d| \;\le\; 4\, |S(a)|,$$
and for every $1 \le t_1 < t_2 \le T$, $|S_{t_2 - t_1}| \ge |X_{t_1} + Y_{t_2}| \ge \max(|X_{t_1}|, |Y_{t_2}|)$.

Now consider the middle range $J := [q + 1, 5q] \subseteq [1, 6q] \subseteq [1, T]$ (of length $4q$). Every $t \in J$ has all $q$ blocks $t_0 \in [1, q]$ strictly to its left, yielding $q$ distinct gaps $d = t - t_0$ with $|S_d| \ge |Y_t|$; symmetrically, $t$ has all $q$ blocks $t_4 \in [5q + 1, 6q]$ strictly to its right, yielding $q$ distinct gaps $d = t_4 - t$ with $|S_d| \ge |X_t|$. Consequently,
$$|S(a)| \;\ge\; \frac{q}{4} \max\bigl(|X_t|,\; |Y_t|\bigr) \qquad \text{for every } t \in J.$$

We split into two cases.

- **Case 1:** There exists $t \in J$ with $\max(|X_t|, |Y_t|) \ge M^{2/3}$. Then $|S(a)| \ge \frac{q}{4} M^{2/3}$.
- **Case 2:** Every $t \in J$ satisfies $|X_t| < M^{2/3}$ and $|Y_t| < M^{2/3}$. Since $|X_t| \cdot |Y_t| \ge M$, every $t \in J$ satisfies
  $$M^{1/3} \;<\; |X_t| \;<\; M^{2/3}.$$
  Set $A := \lfloor (2q - 1) / K \rfloor$. Since $q \ge 2 K$, we have $2q - 1 \ge 4K - 1 \ge 3K$, so $A \ge \frac{q}{K}$ (indeed, $\lfloor (2q - 1)/K \rfloor > \frac{2q - 1}{K} - 1 = \frac{q + (q - K - 1)}{K} \ge \frac{q + K - 1}{K} \ge \frac{q}{K}$).

  Fix any $a \in [1, A]$. For $j = 0, 1, \dots, K$, define $r_j := (q + 1) + 2 a j$. Since $r_K = q + 1 + 2aK \le q + 1 + 2(2q - 1) = 5q - 1$, all points $r_0, \dots, r_K$ lie in $J$. Telescoping the ratio of sizes gives
  $$\prod_{j = 0}^{K - 1} \frac{|X_{r_j}|}{|X_{r_{j + 1}}|} \;=\; \frac{|X_{r_0}|}{|X_{r_K}|} \;>\; \frac{M^{1/3}}{M^{2/3}} \;=\; M^{-1/3}.$$
  Hence there exists $j^* \in \{0, 1, \dots, K - 1\}$ with $|X_{r_{j^*}}| / |X_{r_{j^* + 1}}| > M^{-1/(3K)}$. Put
  $$t_1 := r_{j^*}, \qquad t_2 := r_{j^*} + a, \qquad t_3 := r_{j^*} + 2a = r_{j^* + 1}.$$
  Then $t_1 < t_2 < t_3$ all lie in $J$, with gaps $t_2 - t_1 = t_3 - t_2 = a$ and $t_3 - t_1 = 2a$. Using $|Y_{t_3}| \ge M / |X_{t_3}|$, we get
  $$|X_{t_1}| \cdot |Y_{t_3}| \;\ge\; \frac{|X_{t_1}|}{|X_{t_3}|} \cdot M \;>\; M^{1 - \frac{1}{3K}}.$$
  Applying Lemma 1 to $(X_{t_1}, X_{t_2}, Y_{t_2}, Y_{t_3})$ yields
  $$|S_a|^2 \cdot |S_{2a}| \;\ge\; |X_{t_1} + Y_{t_2}| \cdot |X_{t_2} + Y_{t_3}| \cdot |X_{t_1} + Y_{t_3}| \;\ge\; |X_{t_1}| \cdot |Y_{t_3}| \cdot |Y_{t_2} - X_{t_2}| \;>\; M^{2 - \frac{1}{3K}}.$$
  By the AM–GM inequality,
  $$2|S_a| + |S_{2a}| \;\ge\; 3\bigl(|S_a|^2 |S_{2a}|\bigr)^{1/3} \;>\; 3\, M^{\frac{2}{3} - \frac{1}{9K}}.$$
  Summing over all $a \in [1, A]$ (noting $2A \le 4q - 2 < T$, so each $|S_d|$ appears at most $2 + 1 = 3$ times on the left) gives
  $$12\, |S(a)| \;\ge\; 3 \sum_{d = 1}^{T - 1} |S_d| \;\ge\; \sum_{a = 1}^{A} (2|S_a| + |S_{2a}|) \;>\; 3 A\, M^{\frac{2}{3} - \frac{1}{9K}}.$$
  Because $K = \max(1, \lceil \frac{1}{9}\ln M \rceil)$, we have $M^{-\frac{1}{9K}} = e^{-\frac{\ln M}{9K}} \ge e^{-1}$, and since $A \ge \frac{q}{K}$,
  $$|S(a)| \;>\; \frac{q}{4 e K}\, M^{2/3}.$$

In both Case 1 and Case 2, $|S(a)| \ge \frac{q}{4 e K} M^{2/3}$. Finally, since $T \ge 12$, we have $q = \lfloor T / 6 \rfloor \ge \frac{T}{12}$ and $T = \lfloor n / M \rfloor \ge \frac{n}{2M}$ (as $n / M \ge 12$), so $q \ge \frac{n}{24 M}$. Hence
$$|S(a)| \;\ge\; \frac{n}{96 e\, M^{1/3} K} \;>\; \frac{n}{300 M^{1/3} L_M}$$
since $96 e < 261 < 300$. This completes the proof of (2).

**Proof of (3).** Fix any $c \in [0, 3/4)_{\mathbb{R}}$ and let $m = n^c$ ($n \ge 2$). Then $M = \lceil n^c \rceil \le 2 n^c$ and $L_M = O(\ln(2n))$, so by (2),
$$|S(a)| \;=\; \Omega\!\left(\frac{n}{n^{c/3} \ln(2n)}\right) \;=\; \Omega\!\left(\frac{n^{1 - c/3}}{\ln(2n)}\right).$$
Since $1 - \frac{c}{3} > c \iff c < \frac{3}{4}$, we have $|S(a)| / n^c \to \infty$ as $n \to \infty$. Taking the supremum over $c < \frac{3}{4}$ gives $c' \ge \frac{3}{4}$. $\square$

---

## 3. Breaking the $2/3$ Barrier for $1$–$3$ Trees (Theorem 2)

We now transfer Theorem 1 directly to leaf-to-leaf path lengths in $1$–$3$ trees, breaking the $2/3$ barrier of `[DKMMZ26, Theorem 4]` and proving $c^* \ge c' \ge \frac{3}{4}$.

### Theorem 2 (Leaf-to-Leaf Path Lengths in $1$–$3$ Trees and $c^* \ge c' \ge 3/4$)

1. *Let $T$ be any tree with no vertex of degree $2$ containing a path of length at least $N / 2$, where $N \ge 16$ is an integer. Under the `[DKMMZ26]` convention that a single leaf witnesses the trivial path of length $0$, $T$ contains at least*
   $$\frac{1}{1000} \cdot \frac{N^{3/4}}{(\ln N)^{3/4}}$$
   *distinct leaf-to-leaf path lengths in $[0, N]$. In particular, this holds for every $n$-vertex $1$–$3$ tree with $n \ge 2^{N/2}$ even.*
2. *In the notation of `[DKMMZ26, Problems D and E]`, $c^* \ge c' \ge \frac{3}{4}$.*

#### Proof

First note that a tree $T$ with maximum degree $\Delta(T) \le 3$ and diameter $D < N / 2$ has at most $3 \cdot 2^s - 2$ vertices if $D = 2s$ is even (measured from its center vertex, where every vertex has distance at most $s$), and at most $2(2^{s + 1} - 1) = 4 \cdot 2^s - 2 = 2\sqrt{2}\cdot 2^{D/2} - 2$ vertices if $D = 2s + 1$ is odd (measured from its center edge, where every vertex has distance at most $s$ from the closer endpoint of that edge). Since $2\sqrt{2} < 3$ and $D \le \lfloor (N - 1)/2 \rfloor \le (N - 1)/2$, in both cases we have
$$|V(T)| \;\le\; 3 \cdot 2^{D / 2} - 2 \;\le\; 3 \cdot 2^{(N - 1)/4} - 2 \;<\; 2^{N / 2}$$
for all $N \ge 6$ (indeed $3^4 = 81 < 128 = 2^7 \le 2^{N + 1}$, so $3 \cdot 2^{(N - 1)/4} < 2^{N/2}$). Thus every $n$-vertex $1$–$3$ tree with $n \ge 2^{N/2}$ ($N \ge 6$) contains a path of length at least $N / 2$.

Let $T$ be any tree with no vertex of degree $2$ containing a path of length at least $N / 2$ ($N \ge 16$). Let $P = v_0 v_1 \dots v_D$ be a longest path in $T$ (so $D \in \mathbb{Z}$ satisfies $D \ge \lceil N / 2 \rceil$ and $v_0, v_D$ are leaves of $T$), and set $k := \lceil N / 2 \rceil - 1$. Then $k < N / 2$ and every $i \in \{1, \dots, k\}$ satisfies $1 \le i \le D - 1$, so $v_i$ is an internal vertex of $P$ and therefore has $\deg_T(v_i) \ge 3$. For each $i \in \{1, \dots, k\}$, let $T_i$ be the connected component of $T \setminus E(P)$ containing $v_i$ (so $T_i \setminus \{v_i\} \neq \emptyset$). Because $P$ is a longest path in $T$, every leaf $x \in T_i \setminus \{v_i\}$ satisfies $d_T(x, v_i) \le i \le k < N / 2$ (otherwise the $x$–$v_D$ path would have length $d_T(x, v_i) + (D - i) > D$, contradicting maximality of $P$).

Let $M$ be any integer satisfying $1 \le M \le N / 4$. We distinguish two cases (following the dichotomy of `[DKMMZ26, Theorem 5(i)]`).

- **Case 1:** There exists $i \in \{1, \dots, k\}$ such that every leaf $x \in T_i \setminus \{v_i\}$ satisfies $d_T(x, v_i) > M$. Since $v_i$ has degree at least $3$ in $T$, it has a neighbor $u_i \in T_i \setminus \{v_i\}$. Because $M \ge 1$, $u_i$ is not a leaf of $T$, so $u_i$ has at least $2$ children in the rooted tree $(T_i - v_i, u_i)$; every non-leaf descendant of $u_i$ also has at least $2$ children. Choosing exactly $2$ children at every non-leaf vertex produces a rooted full binary subtree $T' \subseteq T_i - v_i$ rooted at $u_i$ whose leaves are all leaves of $T$. Every leaf $x$ of $T'$ satisfies $M \le d_{T'}(u_i, x) = d_T(v_i, x) - 1 \le k - 1 < N / 2$. By induction on depth, a rooted full binary tree whose leaves all have depth at least $M$ has at least $2^M$ leaves. By the pigeonhole principle over the at most $k \le N / 2$ possible depths $a \in \{M, \dots, k - 1\}$, there exists a depth $a \le k - 1$ containing at least $L \ge \frac{2^M}{k} \ge \frac{2^{M + 1}}{N}$ leaves of $T'$.

  We recall the short induction of `[DKMMZ26, Lemma 6]` (Case 1, $\Delta = 3$, root degree $2$): any rooted binary tree $B$ (every vertex has at most $2$ children) with $L \ge 1$ leaves at common depth $a$ contains a leaf witnessing at least $\log_2 L + 1$ distinct leaf-to-leaf path lengths in $[0, 2a]$. Indeed, for $L = 1$ length $0$ suffices; for $L \ge 2$, if all $L$ leaves lie in one child subtree we apply induction there, while otherwise the heavier child subtree contains $L_1 \ge L / 2$ leaves at depth $a - 1$ (giving $\ge \log_2(L / 2) + 1 = \log_2 L$ lengths in $[0, 2a - 2]$ witnessed by some leaf $x_1$) and any leaf $x_2$ in the other child subtree supplies the new length $2a$ witnessed by $x_1$.

  Applying this to $T'$ yields at least
  $$\log_2 L + 1 \;\ge\; M + 2 - \log_2 N$$
  distinct leaf-to-leaf path lengths in $[0, 2a] \subseteq [0, 2k - 2] \subseteq [0, N]$.

- **Case 2:** For every $i \in \{1, \dots, k\}$, there exists a leaf $x_i \in T_i \setminus \{v_i\}$ with $a_i := d_T(x_i, v_i) \le M$. For every $1 \le i < j \le k$, the unique path in $T$ between the leaves $x_i$ and $x_j$ has length
  $$d_T(x_i, x_j) \;=\; a_i + a_j + (j - i) \;\le\; 2M + k \;<\; \frac{N}{2} + \frac{N}{2} \;=\; N.$$
  Hence the set $S(a) = \{a_i + a_j + (j - i) : 1 \le i < j \le k\}$ consists entirely of leaf-to-leaf path lengths of $T$ in $[0, N]$. For $N > 10^5$, we have $k = \lceil N / 2 \rceil - 1 \ge \frac{4}{9} N$, so Theorem 1(2) applied to $(a_1, \dots, a_k)$ gives
  $$|S(a)| \;\ge\; \frac{k}{300 M^{1/3} L_M} \;\ge\; \frac{N}{675 M^{1/3} L_M}, \qquad L_M = \max\Bigl(1, \Bigl\lceil \frac{1}{9}\ln M \Bigr\rceil\Bigr).$$

To prove (1), set $M := \bigl\lfloor \frac{1}{4} N^{3/4} (\ln N)^{-3/4} \bigr\rfloor$. For $16 \le N \le 10^5$, observe that $\frac{N^{3/4}}{1000 (\ln N)^{3/4}} \le \frac{(10^5)^{3/4}}{1000 (\ln 10^5)^{3/4}} < 0.9 < 1$, while $v_1$ has degree at least $3$ and thus a neighbor $x_1 \in T_1 \setminus \{v_1\}$ which must be a leaf (as $d_T(x_1, v_1) \le 1$), giving the positive leaf-to-leaf path length $d_T(v_0, x_1) = 2 \in [0, N]$; hence (1) holds trivially for $N \le 10^5$.

For $N > 10^5$, we have $\ln N > 11.5$, so $1 \le M \le \frac{1}{4} N^{3/4} \le \frac{N}{4}$, and $M > \frac{1}{5} N^{3/4} (\ln N)^{-3/4} > 170$ while $\log_2 N < \frac{1}{10} M$, so:
- In Case 1: $M + 2 - \log_2 N > \frac{9}{10} M > \frac{9}{50} N^{3/4} (\ln N)^{-3/4} > \frac{1}{1000} N^{3/4} (\ln N)^{-3/4}$.
- In Case 2: since $M < N^{3/4}$, we have $L_M = \lceil \frac{1}{9}\ln M \rceil \le \frac{1}{12}\ln N + 1 < \frac{1}{5}\ln N$ (as $\ln N > 11.5 \implies \frac{1}{12} + \frac{1}{11.5} < 0.171 < \frac{1}{5}$), and $M^{1/3} \le 4^{-1/3} N^{1/4} (\ln N)^{-1/4}$. Therefore
  $$|S(a)| \;\ge\; \frac{N}{675 \cdot 4^{-1/3} N^{1/4} (\ln N)^{-1/4} \cdot \frac{1}{5}\ln N} \;=\; \frac{5 \cdot 4^{1/3}}{675} \cdot \frac{N^{3/4}}{(\ln N)^{3/4}} \;>\; \frac{1}{100} \cdot \frac{N^{3/4}}{(\ln N)^{3/4}} \;>\; \frac{1}{1000} \cdot \frac{N^{3/4}}{(\ln N)^{3/4}}.$$
This proves (1).

To prove (2), let $c \in (0, 1)$ be any exponent satisfying the condition of `[DKMMZ26, Problem E]`: there exist $\gamma > 0$ and $n_0 \ge 1$ such that $|S(a)| \ge \gamma n^c$ for all $n \ge n_0$ and all integer sequences $(a_1, \dots, a_n) \in [0, \lfloor n^c \rfloor]^n$. For all sufficiently large $N$ (so $k = \lceil N / 2 \rceil - 1 \ge n_0$ and $M := \lfloor k^c \rfloor \le N / 4$), Case 1 gives at least $M + 2 - \log_2 N = \Omega(N^c)$ distinct leaf-to-leaf path lengths in $[0, N]$, while Case 2 gives $|S(a)| \ge \gamma k^c = \Omega(N^c)$ distinct leaf-to-leaf path lengths in $[0, N]$. Hence $c \le c^*$. Taking the supremum over $c$ yields $c^* \ge c'$, and combining with Theorem 1(3) gives $c^* \ge c' \ge \frac{3}{4}$. $\square$

---

## 4. Interval-Covering Transfer Theorem and Upper Bounds (Theorem 3)

We now turn to the upper-bound direction and the optimal exponent $\beta$ in `[DKMMZ26, Proposition 10]`. Define the **unconstrained sum–difference infimum**
$$\beta_{\mathrm{SD}} \;:=\; \inf\left\{\frac{\ln |A + B|}{\ln |A - B|} : A, B \subset \mathbb{Z} \text{ finite, nonempty, } |A - B| \ge 2\right\},$$
and the **relaxed-range interval-covering infimum**
$$\beta_{\mathrm{int}}^{\mathrm{rel}} \;:=\; \inf\left\{\beta \in (0, 1) : \exists\, C \ge 1 \text{ and infinitely many } m \in \mathbb{N} \text{ with } U, V \subset \mathbb{Z},\; [m] \subseteq U - V,\; U + V \subseteq [C m],\; |U + V| \le m^\beta\right\}.$$
Note immediately that $\beta_{\mathrm{int}}^{\mathrm{rel}} \ge \beta_{\mathrm{SD}} \ge \frac{2}{3}$: any $(U, V)$ with $[m] \subseteq U - V$ and $|U + V| \le m^\beta$ satisfies $|U - V| \ge m$, so $\frac{\ln |U + V|}{\ln |U - V|} \le \beta$, and by Lemma 1 with $X_1 = X_2 = U$, $Y_2 = Y_3 = V$ together with $|U - V| \le |U||V|$, we have $|U - V|^2 \le |U||V||U - V| \le |U + V|^3$, i.e. $|U + V| \ge |U - V|^{2/3}$ (`[Ruz96]`).

### Lemma 2 (Generalized `[DKMMZ26, Proposition 10]` for Range $U + V \subseteq [1, C m]$)

*Let $C \ge 1$ be an integer, $m \in \mathbb{N}$, $\beta \in (0, 1)$, and $U, V \subseteq \mathbb{Z}$ satisfy*
$$[1, m] \;\subseteq\; U - V, \qquad U + V \;\subseteq\; [1, C m], \qquad |U + V| \;\le\; m^\beta.$$
1. *(Sequence bound)* *For every integer $n \ge 1$, there exists a sequence $(a_I)_{I = 1}^n$ of positive integers with $a_I \le C m$ such that*
   $$|S(a)| \;\le\; m^\beta \bigl(\lceil n / m \rceil + 1\bigr).$$
2. *(Tree bound)* *Let $M := \lfloor m^{2 - \beta} \rfloor$ and suppose $m^{1 - \beta} \ge 4$. Then for every even $n \ge M$, there exists an $n$-vertex $1$–$3$ tree $T$ with at most $(2C + 11)m \le (4C + 22) M^{\frac{1}{2 - \beta}}$ distinct leaf-to-leaf path lengths in $[M]$.*

#### Proof

Since $[1, m] \subseteq U - V$, for each $i \in [1, m]$ pick $(u_i, v_i) \in U \times V$ with $u_i - v_i = i$, and set $a_i := u_i + v_i \in U + V \subseteq [1, C m]$. Note that for every $i \in [1, m]$,
$$a_i + i \;=\; 2 u_i, \qquad a_i - i \;=\; 2 v_i.$$
Extend $(a_i)$ periodically with period $m$: for $I \ge 1$, write $I = (I)_m^* + \ell_I m$ with $(I)_m^* \in [1, m]$ and $\ell_I \in \mathbb{Z}_{\ge 0}$, and set $a_I := a_{(I)_m^*} \in [1, C m]$.

**Proof of (1).** For any $1 \le I < J \le n$, we have $0 \le \ell_J - \ell_I \le \lceil n / m \rceil$ and
$$a_I + a_J + (J - I) \;=\; \bigl(a_{(I)_m^*} - (I)_m^*\bigr) + \bigl(a_{(J)_m^*} + (J)_m^*\bigr) + (\ell_J - \ell_I)m \;=\; 2\bigl(u_{(J)_m^*} + v_{(I)_m^*}\bigr) + (\ell_J - \ell_I)m.$$
Hence $S(a) \subseteq 2(U + V) + m \cdot [0, \lceil n / m \rceil]$, which has cardinality at most $|U + V| (\lceil n / m \rceil + 1) \le m^\beta (\lceil n / m \rceil + 1)$.

**Proof of (2).** Construct the exact $n$-vertex $1$–$3$ tree $T = T_n((a_i)_{i = 1}^m)$ of `[DKMMZ26, Section 3.1]`: take a spine $v_0 v_1 \dots v_{t + 1}$ where $t \ge 1$ is minimal with $2 + \sum_{i = 1}^t 2^{a_i} \ge n$; attach a perfect binary tree $T_i$ of depth $a_i$ (all leaves at distance $a_i$ from $v_i$) to each $v_i$ ($1 \le i \le t - 1$), and attach an almost-perfect binary tree $T_t$ (all leaves at distance $a_t - r$ or $a_t - r - 1$ from $v_t$ for some $r \ge 0$) to $v_t$ so that $|V(T)| = n$.

We count leaf-to-leaf path lengths in $[M]$:
- *Same subtree $T_i$:* Since every leaf in $T_i$ has distance at most $a_i \le C m$ from $v_i$, any two leaves in $T_i$ have distance at most $2 C m$, contributing at most $2 C m$ positive lengths.
- *Different subtrees $u \in T_I, v \in T_J$ with $1 \le I < J < t$:* By the identity in (1), $d_T(u, v) = a_I + a_J + (J - I) = 2(u_{(J)_m^*} + v_{(I)_m^*}) + (\ell_J - \ell_I)m$. Since $d_T(u, v) \le M$ and $a_I, a_J \ge 1$, we have $J - I < M$, hence $0 \le \ell_J - \ell_I \le \lceil M / m \rceil$. Thus $d_T(u, v)$ belongs to $A := 2(U + V) + m \cdot [0, \lceil M / m \rceil]$, of size at most $m^\beta (M / m + 2) \le m^\beta (m^{1 - \beta} + 2) = m + 2 m^\beta \le 2m$ (using $m^{1 - \beta} \ge 4 \implies 2 m^\beta \le \frac{1}{2} m$).
- *One leaf in $T_t$ ($u \in T_I, 1 \le I < t, v \in T_t$):* Every leaf $v \in T_t$ has distance $a_t - r - \delta$ from $v_t$ for some $\delta \in \{0, 1\}$, and since $v$ is a leaf of the attached subtree $T_t$ strictly below $v_t$, we have $a_t - r - \delta \ge 1$. For any pair with *actual* truncated-tree distance $d_T(u, v) = a_I + (t - I) + (a_t - r - \delta) \le M$, positivity of both $a_I \ge 1$ and $a_t - r - \delta \ge 1$ forces $t - I < M$, and hence $0 \le \ell_t - \ell_I \le \lceil M / m \rceil$. Only now applying the periodic quotient identity gives $d_T(u, v) = \bigl(a_I + a_t + (t - I)\bigr) - r - \delta = 2\bigl(u_{(t)_m^*} + v_{(I)_m^*}\bigr) + (\ell_t - \ell_I)m - r - \delta \in (A - r) \cup (A - r - 1)$, giving at most $2|A| \le 4m$ lengths.
- *$u = v_0$ (or symmetrically $v = v_{t + 1}$):* Pairs with $v = v_{t + 1}$ or $v \in T_t$ give at most $3$ lengths. For $v \in T_J$ ($1 \le J < t$) with $d_T(v_0, v) = J + a_J \le M$, positivity $a_J \ge 1$ forces $J < M$, so $0 \le \ell_J \le \lceil M / m \rceil$ and $d_T(v_0, v) = 2 u_{(J)_m^*} + \ell_J m \in 2 U + m \cdot [0, \lceil M / m \rceil]$. Since $|U| \le |U + V| \le m^\beta$, this contributes at most $2m$ lengths (and symmetrically, writing $t + 1 = r_t + \ell_{t+1} m$, for $u \in T_I$ with $1 \le I < t$ and $d_T(u, v_{t+1}) = (t + 1 - I) + a_I \le M$, we have $d_T(u, v_{t+1}) \in r_t + 2V + m \cdot [0, \lceil M / m \rceil]$, contributing at most $2m + 2$ lengths for $v = v_{t + 1}$).

Summing all contributions gives at most $2 C m + 2m + 4m + (2m + 3) + (2m + 2) = (2C + 10)m + 5 \le (2C + 11)m$ lengths (noting $m^{1 - \beta} \ge 4$ with $\beta > 0$ implies $m > 4$, hence $m \ge 5$). Finally, since $m^{1 - \beta} \ge 4$ implies $m^{2 - \beta} \ge 4m \ge 2$, we have $M = \lfloor m^{2 - \beta} \rfloor \ge \frac{1}{2} m^{2 - \beta}$, so $m \le (2 M)^{\frac{1}{2 - \beta}} \le 2 M^{\frac{1}{2 - \beta}}$, yielding at most $(4C + 22) M^{\frac{1}{2 - \beta}}$ lengths. $\square$

---

### Lemma 3 (Signed-Digit Base-$B$ Interval-Covering Lemma)

*Let $B \ge 2$ be an integer, and let $U_0, V_0 \subseteq [0, B - 1]$ be nonempty sets such that*
1. *$(U_0 - V_0) \bmod B = \mathbb{Z} / B\mathbb{Z}$ (i.e., for every $r \in [0, B - 1]$, either $r \in U_0 - V_0$ or $r - B \in U_0 - V_0$), and*
2. *$\{0, 1\} \subseteq U_0 - V_0$.*

*For each integer $k \ge 2$, define*
$$U_k \;:=\; \left\{\sum_{i = 0}^{k - 1} u_i B^i : u_i \in U_0\right\} + 1, \qquad V_k \;:=\; \left\{\sum_{i = 0}^{k - 1} v_i B^i : v_i \in V_0\right\} + 1.$$
*Then, putting $m := B^{k - 1}$, we have $[1, m] \subseteq U_k - V_k$, $U_k + V_k \subseteq [1, 2 B m]$, and $|U_k + V_k| \le |U_0 + V_0|^k$.*

#### Proof

Set $\widetilde{U}_k := U_k - 1$ and $\widetilde{V}_k := V_k - 1$. We prove by induction on $k \ge 1$ that $[0, B^{k - 1}] \subseteq \widetilde{U}_k - \widetilde{V}_k$.

- *Base case $k = 1$:* $[0, 1] = \{0, 1\} \subseteq U_0 - V_0 = \widetilde{U}_1 - \widetilde{V}_1$ by hypothesis (2).
- *Inductive step ($k \to k + 1$):* Let $z \in [0, B^k]$ and write $z = q B + r$ with $r \in [0, B - 1]$ and $q = \lfloor z / B \rfloor \in [0, B^{k - 1}]$.
  - If $r \in U_0 - V_0$, set $d_0 := r$ and $z' := (z - d_0)/B = q \in [0, B^{k - 1}]$.
  - If $r \notin U_0 - V_0$, then $r \ge 1$ (since $0 \in U_0 - V_0$), so $q B + r \le B^k$ forces $q \le B^{k - 1} - 1$. By hypothesis (1), $d_0 := r - B \in U_0 - V_0$, and $z' := (z - d_0)/B = q + 1 \in [1, B^{k - 1}] \subseteq [0, B^{k - 1}]$.

  In both cases $z' \in [0, B^{k - 1}] \subseteq \widetilde{U}_k - \widetilde{V}_k$ by the induction hypothesis, so $z = d_0 + B z' \in (U_0 - V_0) + B(\widetilde{U}_k - \widetilde{V}_k) = \widetilde{U}_{k + 1} - \widetilde{V}_{k + 1}$.

Hence for every $k \ge 2$, $U_k - V_k = \widetilde{U}_k - \widetilde{V}_k \supseteq [0, B^{k - 1}] \supseteq [1, m]$. Next, since $\widetilde{U}_k, \widetilde{V}_k \subseteq [0, B^k - 1]$, we have $U_k + V_k = \widetilde{U}_k + \widetilde{V}_k + 2 \subseteq [2, 2 B^k] \subseteq [1, 2 B m]$. Finally, the surjection $(s_0, \dots, s_{k - 1}) \mapsto 2 + \sum_{i = 0}^{k - 1} s_i B^i$ maps $(U_0 + V_0)^k$ onto $U_k + V_k$, so $|U_k + V_k| \le |U_0 + V_0|^k$. $\square$

---

### Lemma 4 (Pairwise-Independent Linear Hash and Greedy Cover Transfer)

*Remark on prior method.* Green and Ruzsa `[GR19, Proposition 2.1 and Appendix A]` introduced the random-projection-and-translates paradigm for converting sets with large difference sets (or many distinct directions) into full interval coverage while absorbing logarithmic translate losses via Cartesian powers; in `[GR19, Proposition 2.1]`, their rounding map projects onto a modulus given by the interval length $N$ (without requiring primality) and combines $O(\log N)$ translates with correction sets depending on the progression length $k$. Adapting this paradigm to the *full-sumset* condition $U + V \subseteq [1, C m]$ of Lemma 2 and `[DKMMZ26, Proposition 10]` (for example, via a prime-modulus two-lift specialization of their rounding map, or via the self-contained finite-field linear-hash, greedy-cover, and signed-digit base-$p$ construction below) yields the exact transfer $\beta_{\mathrm{int}}^{\mathrm{rel}} = \beta_{\mathrm{SD}}$.

*Let $A, B \subset \mathbb{Z}^d$ be finite nonempty sets with $N := |A - B| \ge 2$, and set $\beta_0 := \frac{\ln |A + B|}{\ln N}$. Then for every $\varepsilon > 0$, there exist a prime $p \ge 3$ and nonempty sets $U_0, V_0 \subseteq [0, p - 1]$ satisfying hypotheses (1) and (2) of Lemma 3 with $B = p$ such that*
$$\frac{\ln |U_0 + V_0|}{\ln p} \;<\; \beta_0 + \varepsilon.$$

#### Proof

Let $R := \max\{\|z\|_\infty : z \in A - B\}$. For an integer $s \ge 2$ to be chosen sufficiently large, define the lifted sets in $\mathbb{Z}^{1 + d(s - 1)}$:
$$A_s \;:=\; \{1\} \times A^{s - 1}, \qquad B_s \;:=\; \{0\} \times B^{s - 1}.$$
Then $D_s := A_s - B_s = \{1\} \times (A - B)^{s - 1}$ has cardinality $|D_s| = N^{s - 1}$, while $|A_s + B_s| = |A + B|^{s - 1} = N^{\beta_0 (s - 1)}$. Choose $s$ large enough that $\lfloor \frac{1}{4} N^{s - 1} \rfloor > 2 R + 2$ (and in particular $\lfloor \frac{1}{4} N^{s - 1} \rfloor \ge 4$). Applying Bertrand's postulate to the integer $q_0 := \lfloor \frac{1}{4} N^{s - 1} \rfloor \ge 4$ yields a prime $p$ satisfying $q_0 + 1 \le p < 2 q_0$, and hence
$$2 R + 2 \;<\; \frac{1}{4} N^{s - 1} \;<\; p \;<\; \frac{1}{2} N^{s - 1}.$$

We claim that no two distinct vectors $v, w \in D_s$ are linearly dependent over $\mathbb{F}_p$. Indeed, if $\lambda v \equiv w \pmod p$ for some $\lambda \in \mathbb{F}_p$, comparing the first coordinate (which equals $1$ in both $v$ and $w$) gives $\lambda \equiv 1 \pmod p$, so $v_j \equiv w_j \pmod p$ for every coordinate $j$. Since $v_j, w_j \in [-R, R]$ and $p > 2 R$, it follows that $v_j = w_j$ for all $j$, so $v = w$.

Let $c \in \mathbb{F}_p^{1 + d(s - 1)}$ be chosen uniformly at random, and consider the linear map $\phi_c : \mathbb{Z}^{1 + d(s - 1)} \to \mathbb{F}_p$, $\phi_c(x) := c \cdot x \pmod p$. For every $v \in D_s$, since $v_1 = 1 \not\equiv 0 \pmod p$, $\phi_c(v)$ is uniform on $\mathbb{F}_p$; and for any two distinct $v, w \in D_s$, their $\mathbb{F}_p$-linear independence implies that $(\phi_c(v), \phi_c(w))$ is uniform on $\mathbb{F}_p^2$. For each $y \in \mathbb{F}_p$, let $Z_y := |\{v \in D_s : \phi_c(v) = y\}|$. Then $\mu := \mathbb{E}[Z_y] = |D_s| / p > 2$, and pairwise independence gives $\mathrm{Var}(Z_y) = |D_s| \frac{1}{p}\bigl(1 - \frac{1}{p}\bigr) < \mu$. By Chebyshev's inequality,
$$\mathbb{P}(Z_y = 0) \;\le\; \frac{\mathrm{Var}(Z_y)}{\mu^2} \;<\; \frac{1}{\mu} \;=\; \frac{p}{|D_s|} \;<\; \frac{1}{2}.$$
Summing over $y \in \mathbb{F}_p$ gives $\mathbb{E}[|\phi_c(D_s)|] > \frac{p}{2}$. Fix a deterministic $c^* \in \mathbb{F}_p^{1 + d(s - 1)}$ with $|\phi_{c^*}(D_s)| > \frac{p}{2}$.

Let $A_0' := \phi_{c^*}(A_s)$ and $B_0' := \phi_{c^*}(B_s)$ viewed as subsets of $[0, p - 1]$. Pick any $b_* \in B_0'$ and translate both sets modulo $p$ by $-b_*$:
$$A_0 \;:=\; \{(a - b_*) \bmod p : a \in A_0'\}, \qquad B_0 \;:=\; \{(b - b_*) \bmod p : b \in B_0'\}.$$
Then $0 \in B_0$, $S_0 := (A_0 - B_0) \bmod p = \phi_{c^*}(D_s)$ still satisfies $|S_0| > \frac{p}{2}$, and $|(A_0 + B_0) \bmod p| = |\phi_{c^*}(A_s + B_s)| \le |A_s + B_s| = N^{\beta_0(s - 1)}$.

Construct shifts $g_1, \dots, g_t \in \mathbb{F}_p$ greedily as follows: set $R_0 := \mathbb{F}_p$; as long as $R_j \neq \emptyset$, the average over $g \in \mathbb{F}_p$ of $|R_j \cap (S_0 + g)|$ equals $|R_j| \cdot |S_0| / p > \frac{1}{2} |R_j|$, so choose $g_{j + 1} \in \mathbb{F}_p$ such that $R_{j + 1} := R_j \setminus (S_0 + g_{j + 1})$ satisfies $|R_{j + 1}| < \frac{1}{2}|R_j|$. Since $p / 2^{\lfloor \log_2 p \rfloor + 1} < 1$, this terminates in $t \le \lfloor \log_2 p \rfloor + 1$ steps with $\bigcup_{j = 1}^t (S_0 + g_j) = \mathbb{F}_p$.

Now define
$$U_0 \;:=\; \{0, 1\} \;\cup\; \bigcup_{j = 1}^t \bigl\{(a + g_j) \bmod p : a \in A_0\bigr\} \;\subseteq\; [0, p - 1], \qquad V_0 \;:=\; B_0 \;\subseteq\; [0, p - 1].$$
Then:
1. $(U_0 - V_0) \bmod p \supseteq \bigcup_{j = 1}^t (S_0 + g_j) = \mathbb{F}_p$;
2. Since $0 \in V_0$ and $\{0, 1\} \subseteq U_0$, we have $\{0, 1\} \subseteq U_0 - V_0$ in $\mathbb{Z}$;
3. For each $j \in [1, t]$, every integer in $\{(a + g_j) \bmod p : a \in A_0\} + B_0$ lies in $[0, 2p - 2]$ and reduces modulo $p$ to an element of $(A_0 + B_0 + g_j) \bmod p$, so each residue class yields at most $2$ integers in $[0, 2p - 2]$. Together with $|\{0, 1\} + V_0| \le 2|V_0| \le 2|(A_0 + B_0) \bmod p|$, we obtain
   $$|U_0 + V_0| \;\le\; (2t + 2) \cdot |(A_0 + B_0) \bmod p| \;\le\; \bigl(2\lfloor \log_2 p \rfloor + 4\bigr) N^{\beta_0 (s - 1)}.$$
Since $\frac{1}{4} N^{s - 1} < p < \frac{1}{2} N^{s - 1}$, we have
$$\frac{\ln |U_0 + V_0|}{\ln p} \;\le\; \frac{\beta_0 (s - 1) \ln N + \ln\bigl(2\log_2(N^{s - 1}) + 4\bigr)}{(s - 1)\ln N - \ln 4} \;\xrightarrow{s \to \infty}\; \beta_0.$$
Choosing $s$ sufficiently large gives $\frac{\ln |U_0 + V_0|}{\ln p} < \beta_0 + \varepsilon$. $\square$

---

### Theorem 3 (Equivalence $\beta_{\mathrm{int}}^{\mathrm{rel}} = \beta_{\mathrm{SD}}$ and Sharpened Upper Bounds on $c'$ and $c^*$)

1. **Exact transfer equivalence:** $\beta_{\mathrm{int}}^{\mathrm{rel}} = \beta_{\mathrm{SD}}$.
2. **General upper bound:** $c' \le c^* \le \frac{1}{2 - \beta_{\mathrm{SD}}}$.
3. **Explicit Hennecart–Robert–Yudin bound:** Setting $\beta_{\mathrm{HRY}} := \frac{\ln 2}{\ln(1 + \sqrt{2})} \approx 0.786440$, we have $\beta_{\mathrm{int}}^{\mathrm{rel}} = \beta_{\mathrm{SD}} \le \beta_{\mathrm{HRY}}$, and therefore
   $$\frac{3}{4} \;=\; 0.75 \;\le\; c' \;\le\; c^* \;\le\; \frac{1}{2 - \beta_{\mathrm{HRY}}} \;=\; \frac{\ln(1 + \sqrt{2})}{\ln(3 + 2\sqrt{2}) - \ln 2} \;\approx\; 0.824022.$$

#### Proof

**Proof of (1) and (2).** We already observed $\beta_{\mathrm{int}}^{\mathrm{rel}} \ge \beta_{\mathrm{SD}}$. Conversely, let $0 < \varepsilon < 1 - \beta_{\mathrm{SD}}$ (so $\beta := \beta_{\mathrm{SD}} + \varepsilon \in (0, 1)$) and pick finite nonempty $A, B \subset \mathbb{Z}^d$ with $|A - B| \ge 2$ and $\beta_0 := \frac{\ln |A + B|}{\ln |A - B|} < \beta_{\mathrm{SD}} + \frac{\varepsilon}{3}$. (Any finite subsets of $\mathbb{Z}^d$ embed Freiman-isomorphically into $\mathbb{Z}$ via a sufficiently large base, so the infimum over $\mathbb{Z}^d$ equals $\beta_{\mathrm{SD}}$.) By Lemma 4, there exist a prime $p \ge 3$ and $U_0, V_0 \subseteq [0, p - 1]$ satisfying Lemma 3 with $\beta_1 := \frac{\ln |U_0 + V_0|}{\ln p} < \beta_0 + \frac{\varepsilon}{3}$. Put $C := 2p$. For every integer $k \ge 2$ sufficiently large that $\frac{k}{k - 1}\beta_1 \le \beta$, Lemma 3 produces sets $U_k, V_k \subset \mathbb{Z}$ with $m_k := p^{k - 1}$, $[1, m_k] \subseteq U_k - V_k$, $U_k + V_k \subseteq [1, C m_k]$, and
$$|U_k + V_k| \;\le\; |U_0 + V_0|^k \;=\; p^{\beta_1 k} \;=\; m_k^{\frac{k}{k - 1}\beta_1} \;\le\; m_k^\beta.$$
Thus $\beta \ge \beta_{\mathrm{int}}^{\mathrm{rel}}$; letting $\varepsilon \to 0$ proves $\beta_{\mathrm{int}}^{\mathrm{rel}} = \beta_{\mathrm{SD}}$.

Moreover, the scales $m_k = p^{k - 1}$ form a geometric progression with fixed ratio $p$. For any $N \ge 1$ large enough that the smallest $k$ with $M_k := \lfloor m_k^{2 - \beta} \rfloor \ge N$ satisfies $\frac{k}{k - 1}\beta_1 \le \beta$ and $m_k^{1 - \beta} \ge 4$, we have $N \le M_k \le p^{2 - \beta} N$ (for large $N$). Applying Lemma 2(2) to $m_k$ yields, for every even $n \ge M_k$, an $n$-vertex $1$–$3$ tree with at most
$$(4C + 22) M_k^{\frac{1}{2 - \beta}} \;\le\; (4C + 22) p\, N^{\frac{1}{2 - \beta}}$$
distinct leaf-to-leaf path lengths in $[N]$. Hence $c^* \le \frac{1}{2 - \beta}$. Letting $\varepsilon \to 0$ gives $c^* \le \frac{1}{2 - \beta_{\mathrm{SD}}}$, and Theorem 2(2) gives $c' \le c^*$. (Alternatively, Lemma 2(1) proves $c' \le \frac{1}{2 - \beta}$ directly for every sufficiently large $n$ by choosing $k$ with $C m_k \le n^c < C p m_k$.)

**Proof of (3).** For every even integer $d = 2r \ge 2$, consider the lattice simplex of Hennecart, Robert, and Yudin `[HRY99]`:
$$A_{d, r} \;:=\; \bigl\{x \in \mathbb{Z}_{\ge 0}^d : x_1 + x_2 + \dots + x_d \le r\bigr\}.$$
Its sumset is $A_{d, r} + A_{d, r} = \{x \in \mathbb{Z}_{\ge 0}^d : x_1 + \dots + x_d \le 2r = d\}$, so
$$|A_{d, r} + A_{d, r}| \;=\; \binom{2d}{d} \;<\; 4^d.$$
Its difference set is precisely
$$A_{d, r} - A_{d, r} \;=\; \left\{z \in \mathbb{Z}^d : \sum_{z_i > 0} z_i \le r \;\text{ and }\; \sum_{z_i < 0} (-z_i) \le r\right\},$$
since $z = x - y$ with $x_i = \max(z_i, 0)$, $y_i = \max(-z_i, 0)$ lies in $A_{d, r} - A_{d, r}$ if and only if both positive and negative parts sum to at most $r$.

We lower-bound $|A_{d, r} - A_{d, r}|$ elementarily by restricting to vectors with $\sum_{z_i > 0} z_i = r$ and $\sum_{z_i < 0} (-z_i) = r$ having exactly $j$ positive coordinates and $k$ negative coordinates ($j, k \ge 1$, $j + k \le d$). Since the number of compositions of $r$ into $j$ positive integers is $\binom{r - 1}{j - 1}$, we obtain
$$|A_{d, r} - A_{d, r}| \;\ge\; \sum_{\substack{j, k \ge 1 \\ j + k \le d}} \frac{d!}{j!\, k!\, (d - j - k)!} \binom{r - 1}{j - 1} \binom{r - 1}{k - 1}.$$
Take the single diagonal term $j = k = \lfloor \theta d \rfloor$ with $\theta := 1 - \frac{1}{\sqrt{2}} = \frac{2 - \sqrt{2}}{2} \approx 0.292893$. Note that $\theta = \frac{\sqrt{2} - 1}{\sqrt{2}}$, $1 - 2\theta = \sqrt{2} - 1 > 0$, and $\frac{1}{2} - \theta = \frac{\sqrt{2} - 1}{2} > 0$ (so $1 \le j < r$ and $2j < d$ for all $d \ge 8$). By Stirling's formula,
$$\begin{aligned}
&\lim_{r \to \infty} \frac{1}{2r} \ln\!\left(\frac{(2r)!}{j!\, j!\, (2r - 2j)!} \binom{r - 1}{j - 1}^2\right) \\
&\qquad= -2\theta\ln\theta - (1 - 2\theta)\ln(1 - 2\theta) + 2\left(\frac{1}{2}\ln\frac{1}{2} - \theta\ln\theta - \Bigl(\frac{1}{2} - \theta\Bigr)\ln\Bigl(\frac{1}{2} - \theta\Bigr)\right) \\
&\qquad= -4\theta\ln\theta - (1 - 2\theta)\ln(1 - 2\theta) - (1 - 2\theta)\ln\!\Bigl(\frac{1}{2} - \theta\Bigr) - \ln 2 \\
&\qquad= -4\theta\Bigl(\ln(\sqrt{2} - 1) - \frac{1}{2}\ln 2\Bigr) - (1 - 2\theta)\ln(\sqrt{2} - 1) - (1 - 2\theta)\bigl(\ln(\sqrt{2} - 1) - \ln 2\bigr) - \ln 2 \\
&\qquad= -\bigl(4\theta + 2(1 - 2\theta)\bigr)\ln(\sqrt{2} - 1) + \bigl(2\theta + (1 - 2\theta) - 1\bigr)\ln 2 \\
&\qquad= -2\ln(\sqrt{2} - 1) \;=\; 2\ln(1 + \sqrt{2}) \;=\; \ln(3 + 2\sqrt{2}).
\end{aligned}$$
All $\ln 2$ terms cancel identically. Therefore
$$\liminf_{r \to \infty} \frac{1}{2r} \ln |A_{2r, r} - A_{2r, r}| \;\ge\; 2\ln(1 + \sqrt{2}),$$
while $\frac{1}{2r}\ln |A_{2r, r} + A_{2r, r}| < \ln 4 = 2\ln 2$. Consequently,
$$\beta_{\mathrm{SD}} \;\le\; \limsup_{r \to \infty} \frac{\ln |A_{2r, r} + A_{2r, r}|}{\ln |A_{2r, r} - A_{2r, r}|} \;\le\; \frac{2\ln 2}{2\ln(1 + \sqrt{2})} \;=\; \frac{\ln 2}{\ln(1 + \sqrt{2})} \;=\; \beta_{\mathrm{HRY}}.$$
(In fact, this limit is exact, as $\sum_{a, b \le r} [x^a y^b] \bigl(1 + \frac{x}{1-x} + \frac{y}{1-y}\bigr)^{2r} \le (r+1)^2 t^{-2r} \bigl(\frac{1+t}{1-t}\bigr)^{2r} = (r+1)^2 (3 + 2\sqrt{2})^{2r}$ at $t = \sqrt{2} - 1$.)

To obtain the certified numerical bounds without floating-point approximation, note that $(1 + \sqrt{2})^{2k} = (3 + 2\sqrt{2})^k = P_k + Q_k\sqrt{2}$ with $P_k^2 - 2 Q_k^2 = 1$, so $2 P_k - 1 < (3 + 2\sqrt{2})^k < 2 P_k$. Exact integer exponentiation in $\mathbb{Z}[\sqrt{2}]$ certifies
$$2 P_{78643} \;\le\; 2^{200000} \;\le\; 2 P_{78644} - 1,$$
whence $\frac{78643}{100000} < \beta_{\mathrm{HRY}} < \frac{78644}{100000}$, and therefore
$$0.82401 \;<\; \frac{100000}{121357} \;<\; \frac{1}{2 - \beta_{\mathrm{HRY}}} \;<\; \frac{100000}{121356} \;<\; 0.82403.$$
Combining with Parts (1)–(2) and Theorem 2(2) completes the proof. $\square$

---

## 5. Diameter Rigidity and Explicit Deterministic Constructions (Theorem 4)

While Theorem 3 achieves $\beta \le \beta_{\mathrm{HRY}} \approx 0.786440$ via probabilistic linear hashing and relaxed sumset range $U + V \subseteq [1, C m]$, it is natural to ask what happens under the *literal* unrelaxed condition $U + V \subseteq [1, m] \subseteq U - V$ ($C = 1$) of `[DKMMZ26, Proposition 10]`, as well as what bounds can be achieved by completely explicit, zero-probability finite constructions.

### Theorem 4 (Diameter Rigidity at $C = 1$ and Explicit Deterministic Improvements)

1. **(Diameter rigidity for literal $C = 1$)** *If finite nonempty sets $U, V \subseteq \mathbb{Z}$ satisfy $U + V \subseteq [1, m] \subseteq U - V$, then necessarily $U - V = [1, m]$ (with zero elements outside $[1, m]$) and $\mathrm{diam}(U) + \mathrm{diam}(V) = m - 1$.*
2. **(Explicit literal $C = 1$ improvement over `[DKMMZ26]`)** *Let $A := \{0, 1, 2, 6, 9\}$, $X := A$, and $Y := A - 9 = \{-9, -8, -7, -3, 0\}$. For every even integer $k = 2j \ge 2$, define*
   $$U_k \;:=\; \left\{\sum_{i = 0}^{k - 1} x_i 19^i : x_i \in X\right\} + \frac{19^k - 1}{4} + 1, \qquad V_k \;:=\; \left\{\sum_{i = 0}^{k - 1} y_i 19^i : y_i \in Y\right\} + \frac{19^k - 1}{4}.$$
   *Then $U_k, V_k \subset \mathbb{Z}$ satisfy $U_k - V_k = [1, 19^k]$, $U_k + V_k \subseteq [1, 19^k]$, and $|U_k + V_k| = 14^k = (19^k)^{\beta_{19}}$ with*
   $$\beta_{19} \;=\; \frac{\ln 14}{\ln 19} \;\approx\; 0.896285 \;<\; \frac{897}{1000} \;<\; \frac{\ln 10}{\ln 13} \;\approx\; 0.897712,$$
   *yielding $c' \le c^* \le (2 - \beta_{19})^{-1} \approx 0.906031$ directly via `[DKMMZ26, Proposition 10]` verbatim.*
3. **(Explicit deterministic Singer bound below $0.90$)** *Let $B = 57$ and let $A_{\mathrm{S}} := \{0, 1, 3, 13, 32, 36, 43, 52\} \subset [0, 56]$ be the Singer difference set for $\mathrm{PG}(2, 7)$ `[Sin38]`. Then $(A_{\mathrm{S}} - A_{\mathrm{S}}) \bmod 57 = \mathbb{Z} / 57\mathbb{Z}$, $\{0, 1\} \subseteq A_{\mathrm{S}} - A_{\mathrm{S}}$, and $|A_{\mathrm{S}} + A_{\mathrm{S}}| = 36$. Applying Lemmas 2 and 3 with $U_0 = V_0 = A_{\mathrm{S}}$ gives an explicit, zero-probability family whose finite-level exponents $\frac{k}{k - 1}\beta_{57}$ approach*
   $$\beta_{57} \;=\; \frac{\ln 36}{\ln 57} \;\approx\; 0.886340 \;<\; \frac{887}{1000},$$
   *as $k \to \infty$, yielding $c' \le c^* \le \frac{1}{2 - \beta_{57}} \approx 0.897940 < 0.90$.*

#### Proof

**Proof of (1).** For any finite nonempty $U, V \subseteq \mathbb{Z}$,
$$\mathrm{diam}(U - V) \;=\; \bigl(\max U - \min V\bigr) - \bigl(\min U - \max V\bigr) \;=\; \mathrm{diam}(U) + \mathrm{diam}(V) \;=\; \mathrm{diam}(U + V).$$
Since $U + V \subseteq [1, m]$, we have $\mathrm{diam}(U + V) \le m - 1$, whereas $[1, m] \subseteq U - V$ implies $\mathrm{diam}(U - V) \ge m - 1$. Hence $\mathrm{diam}(U - V) = \mathrm{diam}(U) + \mathrm{diam}(V) = m - 1$, and because $[1, m] \subseteq U - V$ already spans diameter $m - 1$, no element of $U - V$ can lie outside $[1, m]$, so $U - V = [1, m]$.

**Proof of (2).** Direct inspection of $A = \{0, 1, 2, 6, 9\}$ gives:
- $A - A = [-9, 9]$ (with positive differences $1 = 1 - 0$, $2 = 2 - 0$, $3 = 9 - 6$, $4 = 6 - 2$, $5 = 6 - 1$, $6 = 6 - 0$, $7 = 9 - 2$, $8 = 9 - 1$, $9 = 9 - 0$), so $X - Y = A - (A - 9) = [0, 18]$;
- $A + A = \{0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 15, 18\} \subseteq [0, 18]$, of cardinality $14$.

For every even $k = 2j \ge 2$, since $19 \equiv 3 \pmod 4$, we have $19^k \equiv 1 \pmod 4$, so $\frac{19^k - 1}{4} \in \mathbb{Z}$. Moreover, $\sum_{i = 0}^{k - 1} 9 \cdot 19^i = \frac{19^k - 1}{2}$, so:
- $U_k - V_k = \left\{\sum_{i = 0}^{k - 1} (x_i - y_i) 19^i : x_i \in X, y_i \in Y\right\} + 1 = [0, 19^k - 1] + 1 = [1, 19^k]$;
- $U_k + V_k = \left\{\sum_{i = 0}^{k - 1} (x_i + y_i + 9) 19^i : x_i \in X, y_i \in Y\right\} + 1 = \left\{\sum_{i = 0}^{k - 1} s_i 19^i : s_i \in A + A\right\} + 1 \subseteq [1, 19^k]$.

Because $A + A \subseteq [0, 18]$, base-$19$ representations are unique, so $|U_k + V_k| = |A + A|^k = 14^k$. The strict inequalities $14^{1000} < 19^{897}$ and $10^{1000} > 13^{897}$ (verified in exact integer arithmetic) certify $\beta_{19} < \frac{897}{1000} < \frac{\ln 10}{\ln 13}$.

**Proof of (3).** For $A_{\mathrm{S}} = \{0, 1, 3, 13, 32, 36, 43, 52\}$ ($|A_{\mathrm{S}}| = 8$), the $8 \times 7 = 56$ ordered differences $a - b \pmod{57}$ ($a \neq b \in A_{\mathrm{S}}$) are pairwise distinct and exhaust $\{1, 2, \dots, 56\}$, while $0 = 0 - 0$ and $1 = 1 - 0$ lie in $A_{\mathrm{S}} - A_{\mathrm{S}}$ over $\mathbb{Z}$. Because $|A_{\mathrm{S}}| = 8$, $|A_{\mathrm{S}} + A_{\mathrm{S}}| \le \binom{9}{2} = 36$ (in fact equality holds). Applying Lemma 3 with $B = 57$, $U_0 = V_0 = A_{\mathrm{S}}$ gives $[1, 57^{k - 1}] \subseteq U_k - V_k$, $U_k + V_k \subseteq [1, 114 \cdot 57^{k - 1}]$, and $|U_k + V_k| \le 36^k$ for all $k \ge 2$. Applying Lemma 2 and taking $k \to \infty$ gives $c' \le c^* \le (2 - \beta_{57})^{-1}$. Exact integer arithmetic verifies $36^{1000} < 57^{887}$, proving $\beta_{57} < \frac{887}{1000}$ and $(2 - \beta_{57})^{-1} < \frac{1000}{1113} < 0.8985 < 0.90$. $\square$

---

## 6. Computational Verification Summary

The standalone pure-Python exact-integer script `src/verify_leaf_path_additive.py` (invoked via `./verify.sh`, using zero imports, zero floating-point arithmetic, zero true-division (`/`), and zero `assert` statements) independently verifies all concrete ingredients and exact arithmetic certificates across six suites:

1. **Suite 1 (Lemma 1):** Verifies Petridis's minimizer inequality, exact injectivity of Ruzsa's map $\Phi$, and $|X_1||Y_3||Y_2 - X_2| \le |X_1 + Y_2||X_1 + Y_3||X_2 + Y_3|$ across structured families and $300$ deterministic test $4$-tuples.
2. **Suite 2 (Theorem 1):** Verifies the $\le 4$ block-overlap bound, Case 1 / Case 2 telescoping inequalities in exact integer powers across adversarial and periodic sequences at $K = 1$ ($M \in \{1, 2, 3, 5, 8, 10, 13, 19\}$) and at $K = 2$ (an explicit $M = 8281 = 91^2$, $T = 24$, $n = 198{,}744$ periodic block-sawtooth sequence exercising Case 2 telescoping with $K = 2$), exercises all three $T < 12 K$ subcases ($n \le 300$; $n > 300, M \ge n$ at both $K = 1$ and $K = 2$; and $n > 300, 1 \le T < 12 K$ at both $K = 1$ and $K = 2$), and verifies the unbounded Theorem 1(1) dyadic pigeonhole bound on super-exponential and large-range sequences, plus all numeric constant checks ($72 < 12^3$, $3888 < 25^3$, $5808 < 18^3$, $120 \cdot 693 > 81 \cdot 1000$, $96 \cdot 272 < 300 \cdot 100$).
3. **Suite 3 (Theorem 2):** Explicitly builds $1$–$3$ trees $T_n((a_i))$ (including the `[DKMMZ26, Theorem 5(ii)]` single-leaf barrier trees at $r = 2, 3$ and a modest periodic tree), verifies exact $1$–$3$ degree structure and all-pairs BFS leaf-to-leaf distances (including strict multi-leaf separation over single-leaf witness counts), checks `[DKMMZ26, Lemma 6]` on equal-depth binary trees, and verifies the exact even/odd diameter vertex bound for $N = 6, \dots, 199$.
4. **Suite 4 (Lemmas 2–4):** Exhaustively checks Signed-Digit Base-$B$ interval coverage $[0, B^{k-1}] \subseteq \widetilde{U}_k - \widetilde{V}_k$ for $B \in \{5, 7, 13, 19, 21, 31\}$ (including $k = 3$ at $B = 7$), executes the full Lemma 4 linear-hash + greedy-shift-cover + base-$p$ pipeline on a concrete lifted pair $(A_s, B_s)$ (certifying zero $\mathbb{F}_p$-proportional pairs, Chebyshev density $> p / 2$, exact greedy cover in $\le \lfloor \log_2 p \rfloor + 1$ shifts, and exact interval coverage), and verifies Lemma 2(1)–(2) across three complementary fixtures: (a) a non-vacuous $C = 2, m = 13, |U + V| = 10, M = 1000$ fixture checking Lemma 2(1) and the inter-subtree $A$-set inclusion ($|A| < M$); (b) an explicit BFS $1$–$3$ tree with genuinely truncated final subtree $T_t$ ($r \ge 1$ with leaves at both depths $a_t - r$ and $a_t - r - 1$) checking all four structural case inclusions of Lemma 2(2) — same-subtree $\le 2 C m$, complete inter-subtree $T_I$–$T_J$ in $A$, truncated-subtree $T_I$–$T_t$ (including $t - I < M_{\mathrm{cut}}$ and exact membership in $(A - r) \cup (A - r - 1)$), and spine endpoints $v_0, v_{t+1}$; and (c) an exact-integer verification of the full Lemma 2(2) cardinality hypothesis $m^{1 - \beta} \ge 4$ and asymptotic bound $(2C + 11)m \le (4C + 22) M^{\frac{1}{2-\beta}}$ on the base-$19$ construction at $k = 6$ ($m = 19^6$, $|U_6 + V_6| = 14^6 < m / 6$).
5. **Suite 5 (Theorem 3 — HRY Simplex & Pell Certificates):** Computes exact integer cardinalities $|A_{d, d/2} + A_{d, d/2}| = \binom{2d}{d}$ and $|A_{d, d/2} - A_{d, d/2}|$ for $d = 2, 4, \dots, 16$ (cross-checked by brute-force pair enumeration for $d = 2, 4, 6$), verifies $|A_{12, 6} + A_{12, 6}|^{100} < |A_{12, 6} - A_{12, 6}|^{83}$, and certifies $\frac{78643}{100000} < \beta_{\mathrm{HRY}} < \frac{78644}{100000}$ and $0.82401 < \frac{1}{2 - \beta_{\mathrm{HRY}}} < 0.82403$ via exact $\mathbb{Z}[\sqrt{2}]$ exponentiation.
6. **Suite 6 (Theorem 4 — Explicit Witnesses & Diameter Rigidity):** Exhaustively enumerates all nonempty pairs $(U, V)$ satisfying $U + V \subseteq [1, m] \subseteq U - V$ for $m = 2, 3, 4, 5, 6, 7$ (certifying $U - V = [1, m]$ and $\mathrm{diam}(U) + \mathrm{diam}(V) = m - 1$ in every case), verifies $A = \{0, 1, 2, 6, 9\}$ ($B = 19$, $|A + A| = 14$, literal $C = 1$ exact check at $k = 2$: $U_2 - V_2 = [1, 361]$, $U_2 + V_2 \subseteq [1, 361]$, $|U_2 + V_2| = 196$, and exact integer certificates $14^{1000} < 19^{897}$ and $10^{1000} > 13^{897}$), and verifies the Singer $\mathrm{PG}(2, 7)$ set $A_{\mathrm{S}}$ ($B = 57$, $|A_{\mathrm{S}} + A_{\mathrm{S}}| = 36$, exact $k = 2$ signed-digit interval $[0, 57] \subseteq \widetilde{U}_2 - \widetilde{U}_2$, and $36^{1000} < 57^{887}$).

---

## References

- **`[CPS24]`** J. Cutler, L. Pebody, and A. Sarkar, *Sums, differences and dilates*, `arXiv:2402.18297` (2024).
- **`[DKMMZ26]`** F. Di Braccio, K. Katsamaktsis, J. Ma, A. Malekshahian, and Z. Zhao, *Leaf-to-leaf paths and cycles in degree-critical graphs*, *Combinatorica* **46**(2) (2026), Article 11, `doi:10.1007/s00493-026-00205-2`, `arXiv:2504.11656`.
- **`[ES35]`** P. Erdős and G. Szekeres, *A combinatorial problem in geometry*, *Compositio Mathematica* **2** (1935), 463–470.
- **`[FP73]`** G. A. Freiman and V. P. Pigarev, *The relation between the invariants $R$ and $T$*, in *Number-theoretic studies in the Markov spectrum and in the structural theory of set addition*, Kalinin. Gos. Univ., Moscow, 1973, 172–174 (in Russian).
- **`[GMR10]`** K. Gyarmati, M. Matolcsi, and I. Z. Ruzsa, *A superadditivity and submultiplicativity property for cardinalities of sumsets*, *Combinatorica* **30**(2) (2010), 163–174, `doi:10.1007/s00493-010-2413-6`.
- **`[GR19]`** B. Green and I. Z. Ruzsa, *On the arithmetic Kakeya conjecture of Katz and Tao*, *Periodica Mathematica Hungarica* **78**(2) (2019), 135–151, `doi:10.1007/s10998-018-0270-z`, `arXiv:1712.02108`.
- **`[HRY99]`** F. Hennecart, G. Robert, and A. Yudin, *On the number of sums and differences*, in *Structure theory of set addition*, *Astérisque* **258** (1999), 173–178.
- **`[NPSz17]`** L. Narins, A. Pokrovskiy, and T. Szabó, *Graphs without proper subgraphs of minimum degree 3 and short cycles*, *Combinatorica* **37**(3) (2017), 495–519, `doi:10.1007/s00493-015-3310-9`.
- **`[Pet12]`** G. Petridis, *New proofs of Plünnecke-type estimates for product sets in groups*, *Combinatorica* **32**(6) (2012), 721–733, `doi:10.1007/s00493-012-2818-5`, `arXiv:1101.3507`.
- **`[Ruz92]`** I. Z. Ruzsa, *On the number of sums and differences*, *Acta Mathematica Hungarica* **59**(3–4) (1992), 439–447, `doi:10.1007/BF00050906`.
- **`[Ruz96]`** I. Z. Ruzsa, *Sums of finite sets*, in *Number Theory: New York Seminar 1991–1995*, D. V. Chudnovsky, G. V. Chudnovsky, and M. B. Nathanson (eds.), Springer-Verlag, New York, 1996, 281–293.
- **`[Sin38]`** J. Singer, *A theorem in finite projective geometry and some applications to number theory*, *Transactions of the American Mathematical Society* **43**(3) (1938), 377–385, `doi:10.1090/S0002-9947-1938-1501951-4`.
