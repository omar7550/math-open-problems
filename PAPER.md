# An Upper Bound $F(n) \le 5n - 1$ for Triangle Ramsey Goodness via Canonical Swap Tie-Breaking

## Abstract

For an integer $n \ge 3$, let $F(n)$ denote the largest integer $q \le \binom{n}{2}$ such that every connected graph $G$ on $n$ vertices with at most $q$ edges is $3$-good, meaning that the Ramsey number satisfies $R(K_3, G) = 2n - 1$ (Erdős Problem #1182). The best published asymptotic upper bound with a full proof is $F(n) < 50n$, proved by Nikiforov and Rousseau (*Combinatorica* **29** (2009), 227–262) via random $100$-regular graphs against the balanced blow-up of $C_5$ on $2n - 1$ vertices, improving Brandt's 1996 proved bound $F(n) \le 84n$ (alongside smaller announced bounds below $12n$). Brandt also conjectured that $2n < F(n) < 6n$ for all sufficiently large $n$.

While a plain first-moment count of embeddings of a random $d$-regular graph into the complement of the balanced $C_5$ blow-up fails at $d = 10$ (where the unconstrained exponential growth rate is strictly positive, exceeding $+0.003019$), we eliminate this overcounting by imposing a canonical vertex-label tie-breaker between a largest part $A_0$ and its larger cyclic neighbor $A_1$ in the $5$-partition. Expressing the resulting reciprocal binomial factor via Euler's Beta integral collapses the constrained half-edge count into explicit generating polynomials with nonnegative coefficients and strictly concave log-penalties, preserving exact Jensen convex duality over every sub-box of the $5$-simplex. A self-contained, zero-float scaled-integer interval verifier certifies that for $d = 10$, the constrained exponent is at most $-1/200 = -0.005$ across the entire enlarged fundamental domain covering every $n \ge 19{,}661$, and also verifies the $C_5$-blowup reduction, finite-$n$ capacity threshold, small-order combinatorial identities, interval-arithmetic invariants, and the positive unconstrained $d = 10$ witness. Consequently, almost every $10$-regular graph on $n$ vertices fails to embed in the complement of the balanced $C_5$ blow-up on $2n - 1$ vertices, proving that

$$F(n) \le 5n - 1$$

for all sufficiently large integers $n$ (both even and odd). This improves the published upper bound by a factor of $10$ and confirms Brandt's upper conjecture $F(n) < 6n$ with room to spare.

---

## 1. Introduction and Prior Art

For any connected graph $G$ on $n$ vertices, the complete graph $K_{2n-2}$ partitioned into two cliques of size $n - 1$ (red edges between them, blue edges inside them) contains neither a red $K_3$ nor a blue $G$, so $R(K_3, G) \ge 2n - 1$. Following Burr and Erdős, a connected $n$-vertex graph $G$ is called *$3$-good* if $R(K_3, G) = 2n - 1$.

In the setting of Erdős Problem #1182, Burr, Erdős, Faudree, Rousseau, and Schelp [BEFRS80] introduced the extremal threshold $F(n)$ (for $n \ge 3$, denoted $f(3, n)$ in [BEFRS80]): the largest integer $q \le \binom{n}{2}$ such that every connected graph $G$ on $n$ vertices with at most $q$ edges satisfies $R(K_3, G) = 2n - 1$. (For $n \in \{1, 2\}$, every connected $n$-vertex graph is $3$-good, so restricting to $n \ge 3$ ensures $F(n) < \binom{n}{2}$ is well-defined without an external cap.) They obtained $\lfloor \frac{17n + 1}{15} \rfloor \le F(n)$ for $n \ge 4$ (with $F(3) = 2$ since $R(K_3, K_3) = 6$, and with a gap in [BEFRS80, Lemma 1.4] later noted and repaired in [Ka26]) and $F(n) \le (\frac{27}{4} + o(1)) n (\log n)^2$, and asked whether $F(n) / n \to \infty$.

Brandt [Br96] answered this question in the negative, proving $F(n) \le 84n$ for sufficiently large $n$ via $168$-regular expanders, announcing without published proof that his method yields $F(n) < 11.75n$, and conjecturing that $2n < F(n) < 6n$ for all sufficiently large $n$. Brandt, Brinkmann, and Harmuth [BBH98] determined exact values for small orders and similarly remarked that Brandt's method can be sharpened below $12n$ for sufficiently large $n$. Among peer-reviewed papers with complete proofs, Nikiforov and Rousseau [NR09, §5] proved that almost every $100$-regular graph on $n$ vertices fails to embed in the complement of the balanced blow-up of $C_5$ on $2n - 1$ vertices, establishing the published proved upper bound $F(n) < 50n$ for sufficiently large $n$.

More recently, several unrefereed manuscripts circulated in November–December 2026 applying first-moment, entropy, and swap-tie-breaking analyses to random regular graphs against the balanced $C_5$ blow-up: Yu [Yu26] claims $F(n) < (6 - \delta)n$ via $12$-regular graphs; Kataria [Ka26] (v1 dated 14 November 2026, v2 dated 4 December 2026, superseding earlier September notes) claims $F(n) \le \frac{11}{2}n$ and $F(n) \le 5.03n$ via $11$-regular graphs and $10$-regular graphs augmented with random edges, while reporting that the unconstrained first-moment exponent for pure $10$-regular graphs is positive ($\approx +0.003$); and Pinho [Pi26] claims both $F(n) \le 5n - 1$ (via a Kempe-swap dichotomy at $d = 10$) and a stronger bound $F(n) \le \lfloor 99n/20 \rfloor - 1 < 4.95n$. All of [Ka26, Pi26, Yu26] are unrefereed preprints.

In this paper we overcome the $d = 10$ first-moment barrier directly for pure $10$-regular graphs.

**Theorem 1 (Main Theorem).** *Let $T_n$ be the balanced blow-up of $C_5$ on $2n - 1$ vertices. For every integer $n \ge 19{,}661$, a random $10$-regular configuration $P \sim \mathcal{G}_{\mathrm{cm}}(n, 10)$ satisfies*

$$\mathbb{P}\!\left(P \text{ admits an admissible } 5\text{-partition for } \overline{T_n}\right) \le \frac{e^{11}}{2} (n + 1)^5 (10n + 1)^5 (10n)^{11} \, e^{-n / 200}.$$

*In particular, the probability that $P$ realizes a simple graph embedding into $\overline{T_n}$ satisfies the same bound. Consequently, as $n \to \infty$, almost every simple $10$-regular graph $G$ on $n$ vertices is connected and fails to embed in $\overline{T_n}$, so $R(K_3, G) \ge 2n$. In particular,*

$$F(n) \le 5n - 1 \qquad \text{for all sufficiently large integers } n.$$

Because $d = 10$ is even, $dn = 10n$ is even for every integer $n \ge 1$, so Theorem 1 holds uniformly for both even and odd $n$ without parity adjustments.

### Overview of the Method

At $d = 10$, the unconstrained first-moment count of valid $5$-partitions $(A_0, A_1, A_2, A_3, A_4)$ peaks near $a \approx (\frac{2}{5}, \frac{2}{5}, 0.19, 0, 0.01)$ with exponent strictly above $+0.003019$ (certified in Section 6). The source of this positive peak is heavy overcounting of the *same* embeddable graph: at this unbalanced profile, roughly $78\%$ of vertices in $A_0$ have no neighbor in $A_4$ (call this set $S_0 \subseteq A_0$), and roughly $5\%$ of vertices in $A_1$ have no neighbor in $A_2$ (call this set $S_1 \subseteq A_1$). Any vertex in $S_0$ and any vertex in $S_1$ can be freely swapped between $A_0$ and $A_1$ without violating adjacency or changing any part size $|A_i|$, creating $\binom{|S_0| + |S_1|}{|S_0|}$ distinct valid partitions of the same graph.

Imposing the canonical tie-breaker $\min \sum_{x \in A_0} x$ among all valid partitions with the same part sizes forces $\max(S_0) < \min(S_1)$, which eliminates the exact factor $\binom{|S_0| + |S_1|}{|S_0|}$ from the first moment (Lemma 1). Writing

$$\frac{1}{\binom{m_0 + m_1}{m_0}} = (m_0 + m_1 + 1) \int_0^1 t^{m_0} (1 - t)^{m_1} \, dt$$

via Euler's Beta integral allows the double sum over $(m_0, m_1)$ to collapse *exactly* by the binomial theorem into the generating polynomials $Q_0(u, v, w; t) = (u + v + w)^d - (1 - t)(v + w)^d$ and $Q_1(u, v, w; t) = (u + v + w)^d - t(u + v)^d$ (Lemma 2). Both polynomials have nonnegative coefficients for every $t \in [0, 1]$ and induce smooth, strictly concave log-penalties $g_\gamma(p) = \ln(1 - \gamma(1 - p)^d)$ on $[0, 1]$ for $\gamma \in (0, 1)$. Replacing $g_\gamma(p)$ by a tangent upper bound converts the extra terms into exponential edge weights inside Jensen's inequality, preserving strict convexity in the part-size vector $a$ (Lemma 3). Exact zero-float scaled-integer branch-and-bound over the enlarged fundamental domain then certifies a uniform upper bound $\le -1/200$ (Lemma 4).

---

## 2. The Balanced $C_5$ Blow-Up and Canonical Swap Tie-Breaking

Let $n \ge 1$ and define the balanced blow-up $T_n := C_5[V_0, V_1, V_2, V_3, V_4]$ on $2n - 1$ vertices, where the five vertex classes $V_0, \dots, V_4$ (indices taken modulo $5$) have sizes $|V_j| \in \{\lfloor (2n - 1)/5 \rfloor, \lceil (2n - 1)/5 \rceil\}$ summing to $2n - 1$, and edges of $T_n$ are all pairs between $V_j$ and $V_{j+1}$ for $j \in \mathbb{Z}_5$.

Because $C_5$ is triangle-free, $T_n$ is triangle-free. In the complement $\overline{T_n}$, the edges consist of all pairs inside each $V_j$ together with all pairs between $V_j$ and $V_{j+2}$ ($j \in \mathbb{Z}_5$). Relabel the parts via the bijection $j \mapsto 2j \pmod 5$ on $\mathbb{Z}_5$ by setting $W_j := V_{2j \bmod 5}$ and $k_j := |W_j|$. Then:

- Every pair inside $W_j$ and every pair between adjacent parts $W_j$ and $W_{j+1}$ ($j \in \mathbb{Z}_5$) is an edge of $\overline{T_n}$.
- Every pair between non-adjacent parts $W_j$ and $W_{j+2}$ ($j \in \mathbb{Z}_5$) is a non-edge of $\overline{T_n}$ (an edge of $T_n$).
- For every $j \in \mathbb{Z}_5$,
  $$k_j \le \left\lceil \frac{2n - 1}{5} \right\rceil \le \frac{2n + 3}{5}.$$
  In particular, for every integer $n \ge 19{,}661$, we have $5n \ge 98{,}305 > 98{,}304 = 3 \cdot 32{,}768$, so $\frac{3}{5n} \le \frac{1}{32{,}768}$ and hence
  $$\frac{k_j}{n} \le \frac{2}{5} + \frac{1}{32{,}768} = \frac{131{,}082}{327{,}680}.$$

Now let $d \ge 2$ be an even integer ($d = 10$ in our main theorem) and consider the configuration model $\mathcal{G}_{\mathrm{cm}}(n, d)$ on vertex set $[n] := \{1, 2, \dots, n\}$: each vertex $v \in [n]$ owns $d$ distinct half-edges, and a configuration $P$ is a uniformly random perfect matching of the $dn$ half-edges into $dn/2$ unordered pairs, chosen from $(dn - 1)!! = \frac{(dn)!}{2^{dn/2} (dn/2)!}$ matchings.

We say a $5$-partition $A = (A_0, A_1, A_2, A_3, A_4)$ of $[n]$ is *admissible* for a configuration $P$ (at capacity bound $K := \lceil (2n - 1)/5 \rceil$) if:
1. $|A_i| \le K$ for all $i \in \mathbb{Z}_5$, and
2. no half-edge pair of $P$ connects a vertex in $A_i$ to a vertex in $A_{i+2}$ for any $i \in \mathbb{Z}_5$.

If a simple graph $G$ realized by $P$ embeds into $\overline{T_n}$, then the preimages $(A_0, \dots, A_4)$ of $(W_0, \dots, W_4)$ satisfy $|A_i| \le k_i \le K$ and condition (2), so $P$ admits an admissible $5$-partition.

**Lemma 1 (Dihedral Symmetry and Canonical Swap Tie-Breaking).** *Suppose a configuration $P$ on $[n]$ admits an admissible $5$-partition at capacity bound $K$. Then there exists an admissible $5$-partition $A = (A_0, A_1, A_2, A_3, A_4)$ of $[n]$ for $P$ satisfying:*
1. *(Fundamental domain)* $|A_0| \ge |A_j|$ for all $j \in \mathbb{Z}_5$, and $|A_1| \ge |A_4|$.
2. *(Canonical swap order)* Let
   $$S_0(P, A) := \{u \in A_0 : u \text{ has no half-edge paired in } P \text{ to any vertex of } A_4\},$$
   $$S_1(P, A) := \{v \in A_1 : v \text{ has no half-edge paired in } P \text{ to any vertex of } A_2\}.$$
   Then every $u \in S_0(P, A)$ and every $v \in S_1(P, A)$ satisfy $u < v$ (vacuously if $S_0(P, A) = \emptyset$ or $S_1(P, A) = \emptyset$).

*Proof.* The admissibility conditions $|A_i| \le K$ and "no pairing between $A_i$ and $A_{i+2}$" are invariant under the dihedral group $D_5$ acting on the cyclic indices $\mathbb{Z}_5$ (rotations $i \mapsto i + r$ and reflections $i \mapsto r - i$). Given any admissible partition, rotate so that a largest part has index $0$, and if $|A_4| > |A_1|$ reflect via $(0, 1, 2, 3, 4) \mapsto (0, 4, 3, 2, 1)$. This yields an admissible partition satisfying (1) with some size tuple $(n_0, n_1, n_2, n_3, n_4)$.

Among all admissible partitions of $P$ having this exact size tuple $(n_0, n_1, n_2, n_3, n_4)$, choose $A = (A_0, \dots, A_4)$ minimizing $\sum_{x \in A_0} x$. Suppose for contradiction that there exist $u \in S_0(P, A)$ and $v \in S_1(P, A)$ with $u > v$. Define
$$A'_0 := (A_0 \setminus \{u\}) \cup \{v\}, \qquad A'_1 := (A_1 \setminus \{v\}) \cup \{u\}, \qquad A'_j := A_j \quad (j \in \{2, 3, 4\}).$$
Then $|A'_j| = n_j \le K$ for all $j \in \mathbb{Z}_5$, and $\sum_{x \in A'_0} x = \sum_{x \in A_0} x - u + v < \sum_{x \in A_0} x$. To verify admissibility of $A'$, consider any half-edge pair of $P$ with endpoints $x, y \in [n]$:
- If $x, y \notin \{u, v\}$, neither endpoint changes part, so the pair remains admissible.
- If $x = u$ and $y \ne v$, admissibility of $A$ gives $y \in A_4 \cup A_0 \cup A_1$, and $u \in S_0(P, A)$ rules out $y \in A_4$, so $y \in A_0 \cup A_1$; hence in $A'$ we have $u \in A'_1$ and $y \in A'_0 \cup A'_1$, which is allowed (including if $y = u$ is a self-loop, where both endpoints lie in $A'_1$).
- Symmetrically, if $x = v$ and $y \ne u$, then $v \in S_1(P, A)$ forces $y \in A_0 \cup A_1$, so in $A'$ we have $v \in A'_0$ and $y \in A'_0 \cup A'_1$, which is allowed (including self-loops at $v$).
- If $\{x, y\} = \{u, v\}$, then the endpoints lie in $A'_1$ and $A'_0$, which are adjacent in $\mathbb{Z}_5$ and hence allowed.

Thus $A'$ is admissible for $P$ with the same size tuple $(n_0, \dots, n_4)$ and strictly smaller $\sum_{x \in A'_0} x$, contradicting the minimality of $A$. $\square$

In particular, Lemma 1 implies directly that $\mathbb{P}(P \text{ admits an admissible partition}) = \mathbb{P}(P \text{ admits an admissible partition satisfying (1) and (2)})$, with no extra dihedral multiplicity factor needed.

---

## 3. Exact Beta-Integral Generating-Function Bound

Fix a size tuple $(n_0, n_1, n_2, n_3, n_4)$ of nonnegative integers summing to $n$ that satisfies the capacity bound $n_i \le K$ for all $i \in \mathbb{Z}_5$, and fix edge-type counts $E_0, \dots, E_4 \ge 0$ and $S_0, \dots, S_4 \ge 0$ (each $S_i$ even) satisfying the half-edge conservation laws
$$E_{i-1} + S_i + E_i = d n_i \qquad (i \in \mathbb{Z}_5).$$
Here $E_i$ denotes the number of half-edge pairs connecting $A_i$ to $A_{i+1}$, and $S_i$ denotes the number of half-edges in $A_i$ paired with half-edges in $A_i$ (so there are $S_i / 2$ internal pairs inside $A_i$). Summing the conservation laws gives
$$2 \sum_{i=0}^4 E_i + \sum_{i=0}^4 S_i = dn.$$

Define the normalized fractions $a_i := n_i / n$, $e_i := E_i / (dn)$, and $s_i := S_i / (dn)$, so that $\sum_{i=0}^4 a_i = 1$ and $e_{i-1} + s_i + e_i = a_i$ for all $i \in \mathbb{Z}_5$. For $\gamma \in [0, 1)$ and $p \in [0, 1]$, define
$$g_\gamma(p) := \ln\!\big(1 - \gamma(1 - p)^d\big),$$
and for $t \in (0, 1)$, define the exponent functional
$$\Psi_t(a; e, s) := (d - 1)\sum_{i=0}^4 a_i \ln a_i - d\sum_{i=0}^4 e_i \ln e_i - \frac{d}{2}\sum_{i=0}^4 s_i \ln s_i + a_0 g_{1-t}(p_{0,-}) + a_1 g_t(p_{1,+}),$$
with the standard conventions $0 \ln 0 := 0$, $p_{0,-} := e_4 / a_0$ (and $a_0 g_{1-t}(p_{0,-}) := 0$ when $a_0 = 0$), and $p_{1,+} := e_1 / a_1$ (and $a_1 g_t(p_{1,+}) := 0$ when $a_1 = 0$).

**Lemma 2 (Exact Beta-Integral First-Moment Bound).** *Assume $n_i \le K$ for all $i \in \mathbb{Z}_5$, and let $X(n_i; E_i, S_i)$ be the number of canonical admissible $5$-partitions $A = (A_0, \dots, A_4)$ of $P \sim \mathcal{G}_{\mathrm{cm}}(n, d)$ (satisfying Lemma 1(2)) having part sizes $(n_i)$ and feasible pairing counts $(E_i, S_i)$. Then for every $n \ge 1$ and even $d \ge 2$,*
$$\mathbb{E}\big[X(n_i; E_i, S_i)\big] \le \frac{e^{11}}{2} (n + 1) (dn)^{11} \int_0^1 \exp\!\Big(n \, \Psi_t(a; e, s)\Big) \, dt.$$

*Proof.* For nonnegative integers $m_0 \in \{0, \dots, n_0\}$ and $m_1 \in \{0, \dots, n_1\}$, let $\mathcal{F}(n_0, \dots, n_4; m_0, m_1)$ denote the family of tuples $(A_0, A_1, A_2, A_3, A_4; S_0, S_1)$ such that $(A_0, \dots, A_4)$ is a $5$-partition of $[n]$ with $|A_i| = n_i$, $S_0 \subseteq A_0$ with $|S_0| = m_0$, $S_1 \subseteq A_1$ with $|S_1| = m_1$, and every $u \in S_0, v \in S_1$ satisfies $u < v$ (written $\max(S_0) < \min(S_1)$, vacuously satisfied whenever $m_0 = 0$ or $m_1 = 0$).

**Step 1 (Exact $6$-partition count).** Specifying an element of $\mathcal{F}(n_0, \dots, n_4; m_0, m_1)$ is equivalent to partitioning $[n]$ into the six labeled disjoint sets $T := S_0 \cup S_1$ (size $m_0 + m_1$), $A_0 \setminus S_0$ (size $n_0 - m_0$), $A_1 \setminus S_1$ (size $n_1 - m_1$), $A_2$ (size $n_2$), $A_3$ (size $n_3$), and $A_4$ (size $n_4$): once $T$ is chosen, the condition $\max(S_0) < \min(S_1)$ uniquely determines $S_0$ as the $m_0$ smallest elements of $T$ and $S_1$ as the $m_1$ largest elements of $T$, and hence uniquely determines $A_0 = (A_0 \setminus S_0) \cup S_0$ and $A_1 = (A_1 \setminus S_1) \cup S_1$. Therefore,
$$\big|\mathcal{F}(n_0, \dots, n_4; m_0, m_1)\big| = \frac{n!}{(m_0 + m_1)! \, (n_0 - m_0)! \, (n_1 - m_1)! \, n_2! \, n_3! \, n_4!} = \frac{1}{\binom{m_0 + m_1}{m_0}} \binom{n}{n_0, n_1, n_2, n_3, n_4} \binom{n_0}{m_0} \binom{n_1}{m_1}.$$

**Step 2 (Exact configuration counting).** Fix a tuple $(A_0, \dots, A_4; S_0, S_1) \in \mathcal{F}(n_0, \dots, n_4; m_0, m_1)$. A configuration $P$ has pairing counts $(E_i, S_i)$, no forbidden pairs, $S_0(P, A) = S_0$, and $S_1(P, A) = S_1$ if and only if:
1. For each part $i \in \mathbb{Z}_5$, the $d n_i$ half-edges of $A_i$ are labeled with symbols $\{-, 0, +\}$ (indicating pairing to $A_{i-1}$, $A_i$, or $A_{i+1}$, respectively) with totals $(E_{i-1}, S_i, E_i)$, such that:
   - in $A_0$, each of the $m_0$ vertices in $S_0$ has zero half-edges labeled $-$, and each of the $n_0 - m_0$ vertices in $A_0 \setminus S_0$ has at least one half-edge labeled $-$;
   - in $A_1$, each of the $m_1$ vertices in $S_1$ has zero half-edges labeled $+$, and each of the $n_1 - m_1$ vertices in $A_1 \setminus S_1$ has at least one half-edge labeled $+$;
   - in $A_2, A_3, A_4$, there is no per-vertex restriction.
2. Given these labels, the $E_i$ half-edges labeled $+$ in $A_i$ are bijectively paired with the $E_i$ half-edges labeled $-$ in $A_{i+1}$ ($E_i!$ ways for each $i \in \mathbb{Z}_5$), and the $S_i$ half-edges labeled $0$ in $A_i$ are paired among themselves ($(S_i - 1)!! = \frac{S_i!}{2^{S_i/2} (S_i/2)!}$ ways for each $i \in \mathbb{Z}_5$).

In terms of formal variables $(u, v, w)$ tracking $(-, 0, +)$-labeled half-edges, the number of valid labelings in $A_0$, $A_1$, and $A_i$ ($i \in \{2, 3, 4\}$) are respectively:
$$N_0^{(m_0)} = [u^{E_4} v^{S_0} w^{E_0}] \Big((v + w)^{d m_0} \big((u + v + w)^d - (v + w)^d\big)^{n_0 - m_0}\Big),$$
$$N_1^{(m_1)} = [u^{E_0} v^{S_1} w^{E_1}] \Big((u + v)^{d m_1} \big((u + v + w)^d - (u + v)^d\big)^{n_1 - m_1}\Big),$$
$$N_i = [u^{E_{i-1}} v^{S_i} w^{E_i}] (u + v + w)^{d n_i} \qquad (i \in \{2, 3, 4\}).$$

Dividing by the total number of matchings $(dn - 1)!! = \frac{(dn)!}{2^{dn/2} (dn/2)!}$ and using $2^{dn/2} / \prod_{i=0}^4 2^{S_i/2} = 2^{\sum_{i=0}^4 E_i}$, linearity of expectation over all $(m_0, m_1)$ and all tuples in $\mathcal{F}(n_0, \dots, n_4; m_0, m_1)$ gives the exact identity
$$\mathbb{E}\big[X(n_i; E_i, S_i)\big] = \binom{n}{n_0, \dots, n_4} \frac{2^{\sum E_i} (dn/2)!}{(dn)!} \left(\prod_{i=0}^4 \frac{E_i! S_i!}{(S_i/2)!}\right) \left(\prod_{i=2}^4 N_i\right) \cdot \Sigma_{01},$$
where
$$\Sigma_{01} := \sum_{m_0=0}^{n_0} \sum_{m_1=0}^{n_1} \frac{1}{\binom{m_0 + m_1}{m_0}} \binom{n_0}{m_0} \binom{n_1}{m_1} N_0^{(m_0)} N_1^{(m_1)}.$$

**Step 3 (Euler Beta integral and binomial collapse).** By Euler's Beta function identity, for all integers $m_0, m_1 \ge 0$,
$$\frac{1}{\binom{m_0 + m_1}{m_0}} = (m_0 + m_1 + 1) \int_0^1 t^{m_0} (1 - t)^{m_1} \, dt \le (n + 1) \int_0^1 t^{m_0} (1 - t)^{m_1} \, dt,$$
since $m_0 + m_1 \le n_0 + n_1 \le n$. Substituting this into $\Sigma_{01}$ and pulling the finite sum inside the integral yields
$$\Sigma_{01} \le (n + 1) \int_0^1 \left(\sum_{m_0=0}^{n_0} \binom{n_0}{m_0} t^{m_0} N_0^{(m_0)}\right) \left(\sum_{m_1=0}^{n_1} \binom{n_1}{m_1} (1 - t)^{m_1} N_1^{(m_1)}\right) dt.$$
By linearity of coefficient extraction and the binomial theorem,
$$\sum_{m_0=0}^{n_0} \binom{n_0}{m_0} t^{m_0} N_0^{(m_0)} = [u^{E_4} v^{S_0} w^{E_0}] \, Q_0(u, v, w; t)^{n_0},$$
$$\sum_{m_1=0}^{n_1} \binom{n_1}{m_1} (1 - t)^{m_1} N_1^{(m_1)} = [u^{E_0} v^{S_1} w^{E_1}] \, Q_1(u, v, w; t)^{n_1},$$
where
$$Q_0(u, v, w; t) := t(v + w)^d + \big((u + v + w)^d - (v + w)^d\big) = (u + v + w)^d - (1 - t)(v + w)^d,$$
$$Q_1(u, v, w; t) := (1 - t)(u + v)^d + \big((u + v + w)^d - (u + v)^d\big) = (u + v + w)^d - t(u + v)^d.$$

**Step 4 (Saddle-point bound and elementary factorial bounds).** For every $t \in (0, 1)$, both $Q_0(u, v, w; t)$ and $Q_1(u, v, w; t)$ have nonnegative coefficients (visible from the first displayed forms above). Set $Q_i(u, v, w; t) := (u + v + w)^d$ for $i \in \{2, 3, 4\}$. For each $i \in \mathbb{Z}_5$:
- If $n_i = 0$, then $E_{i-1} = S_i = E_i = 0$ and the coefficient equals $1$.
- If $n_i \ge 1$, set $p_{i,-} := E_{i-1}/(d n_i)$, $p_{i,0} := S_i/(d n_i)$, $p_{i,+} := E_i/(d n_i)$, which satisfy $p_{i,-} + p_{i,0} + p_{i,+} = 1$. Since $Q_i(\cdot; t)^{n_i}$ has nonnegative coefficients, dropping all monomials except $u^{E_{i-1}} v^{S_i} w^{E_i}$ (and setting any variable with zero exponent to $0$, with $0^0 := 1$) yields
  $$[u^{E_{i-1}} v^{S_i} w^{E_i}] \, Q_i(u, v, w; t)^{n_i} \le \frac{Q_i(p_{i,-}, p_{i,0}, p_{i,+}; t)^{n_i}}{p_{i,-}^{E_{i-1}} p_{i,0}^{S_i} p_{i,+}^{E_i}} = \frac{(d n_i)^{d n_i}}{E_{i-1}^{E_{i-1}} S_i^{S_i} E_i^{E_i}} \cdot Q_i(p_{i,-}, p_{i,0}, p_{i,+}; t)^{n_i}.$$
Note that $Q_0(p_{0,-}, p_{0,0}, p_{0,+}; t) = 1 - (1 - t)(1 - p_{0,-})^d = \exp(g_{1-t}(p_{0,-}))$, $Q_1(p_{1,-}, p_{1,0}, p_{1,+}; t) = 1 - t(1 - p_{1,+})^d = \exp(g_t(p_{1,+}))$, and $Q_i(p_{i,-}, p_{i,0}, p_{i,+}; t) = 1$ for $i \in \{2, 3, 4\}$.

For the multinomial coefficient, the multinomial theorem gives $1 = (\sum_{i=0}^4 a_i)^n \ge \binom{n}{n_0, \dots, n_4} \prod_{i=0}^4 a_i^{n_i}$, so
$$\binom{n}{n_0, \dots, n_4} \le \prod_{i=0}^4 a_i^{-n_i} = \exp\!\left(-n \sum_{i=0}^4 a_i \ln a_i\right).$$

For the remaining factorials, because $\ln x$ is strictly increasing on $[1, \infty)$, every integer $m \ge 1$ satisfies
$$m \ln m - m < \int_1^m \ln x \, dx \le \sum_{k=1}^m \ln k = \ln(m!) \le \int_1^m \ln x \, dx + \ln m = m \ln m - m + 1 + \ln m,$$
so $(m/e)^m \le m! \le e \max(m, 1) (m/e)^m$ holds for every integer $m \ge 0$ (including $m = 0$ via $0^0 := 1$). Applying these bounds to each factorial in $\frac{(dn/2)!}{(dn)!} \prod_{i=0}^4 \frac{E_i! S_i!}{(S_i/2)!}$ gives:
$$\frac{(dn/2)!}{(dn)!} \le \frac{e(dn/2)(dn/(2e))^{dn/2}}{(dn/e)^{dn}} = \frac{e \, dn}{2} \cdot 2^{-dn/2} e^{dn/2} (dn)^{-dn/2},$$
$$E_i! \le e \, dn \cdot E_i^{E_i} e^{-E_i}, \qquad \frac{S_i!}{(S_i/2)!} \le e \, dn \cdot 2^{S_i/2} e^{-S_i/2} S_i^{S_i/2} \qquad (i \in \mathbb{Z}_5).$$

Multiplying all factors together, the identity $\sum_{i=0}^4 E_i + \frac{1}{2}\sum_{i=0}^4 S_i = \frac{1}{2} dn$ causes all powers of $2$ and $e$ to cancel identically, and substituting $n_i = a_i n$, $E_i = dn e_i$, $S_i = dn s_i$ cancels $(dn)$ identically as well:
$$2^{\sum E_i} \cdot 2^{-dn/2 + \sum S_i/2} = 1, \qquad e^{dn/2 - \sum E_i - \sum S_i/2} = 1,$$
$$(dn)^{-dn/2} \frac{\prod_{i=0}^4 (d n_i)^{d n_i}}{\prod_{i=0}^4 E_i^{E_i} \prod_{i=0}^4 S_i^{S_i/2}} = \frac{\prod_{i=0}^4 a_i^{dn a_i}}{\prod_{i=0}^4 e_i^{dn e_i} \prod_{i=0}^4 s_i^{dn s_i / 2}}.$$
Collecting the polynomial prefactor $(n + 1) \cdot \frac{e \, dn}{2} \cdot (e \, dn)^{10} = \frac{e^{11}}{2} (n + 1) (dn)^{11}$ and combining the exponents gives the stated integral bound. $\square$

---

## 4. Concavity, Tangent Dualization, and Vertex Maximization

To eliminate the edge-flow variables $(e, s)$ and obtain a bound computable over continuous boxes of part-size vectors $a$, we combine the strict concavity of $g_\gamma$ with Jensen's inequality.

**Lemma 3 (Concavity and Strictly Convex Dual Upper Bound).** *Fix any sub-interval $[t_L, t_U] \subseteq [0, 1]$ with $0 \le t_L < t_U \le 1$, and set $\gamma_0 := 1 - t_U \in [0, 1)$ and $\gamma_1 := t_L \in [0, 1)$. For any $p_0^*, p_1^* \in (0, 1)$ and any positive vector $x = (x_0, x_1, x_2, x_3, x_4) \in \mathbb{R}_{>0}^5$, define*
$$\alpha_0 := g_{\gamma_0}(p_0^*) - p_0^* g_{\gamma_0}'(p_0^*), \qquad \alpha_1 := g_{\gamma_1}(p_1^*) - p_1^* g_{\gamma_1}'(p_1^*), \qquad \alpha_2 = \alpha_3 = \alpha_4 := 0,$$
$$c_4 := \frac{g_{\gamma_0}'(p_0^*)}{d}, \qquad c_1 := \frac{g_{\gamma_1}'(p_1^*)}{d}, \qquad c_0 = c_2 = c_3 := 0,$$
*and*
$$U_{x, p^*; \gamma_0, \gamma_1}(a) := (d - 1)\sum_{i=0}^4 a_i \ln a_i + \sum_{i=0}^4 (\alpha_i - d \ln x_i) a_i + \frac{d}{2} \ln\!\left(\sum_{i=0}^4 \big(x_i^2 + 2 e^{c_i} x_i x_{i+1}\big)\right).$$
*Then:*
1. *For every $t \in [t_L, t_U] \cap (0, 1)$, every $a \in [0, 1]^5$ with $\sum_{i=0}^4 a_i = 1$, and every feasible flow $(e, s) \ge 0$ satisfying $e_{i-1} + s_i + e_i = a_i$,*
   $$\Psi_t(a; e, s) \le U_{x, p^*; \gamma_0, \gamma_1}(a).$$
2. *For $d \ge 2$, the function $a \mapsto U_{x, p^*; \gamma_0, \gamma_1}(a)$ is strictly convex on $[0, \infty)^5$. Consequently, on any nonempty compact polytope $P = \big(\prod_{i=0}^4 [L_i, U_i]\big) \cap \big\{\sum_{i=0}^4 a_i = 1\big\}$, its maximum is attained at an extreme point of $P$, and every extreme point of $P$ has at least four coordinates in $\{L_j, U_j\}$.*

*Proof.* **Part 1.** For every $t \in [t_L, t_U] \cap (0, 1)$, we have $1 - t \ge 1 - t_U = \gamma_0$ and $t \ge t_L = \gamma_1$, so for all $p \in [0, 1]$,
$$1 - (1 - t)(1 - p)^d \le 1 - \gamma_0 (1 - p)^d, \qquad 1 - t(1 - p)^d \le 1 - \gamma_1 (1 - p)^d,$$
which yields $g_{1-t}(p) \le g_{\gamma_0}(p)$ and $g_t(p) \le g_{\gamma_1}(p)$.

Next, for any $\gamma \in (0, 1)$ and $p \in [0, 1]$, let $q := 1 - p \in [0, 1]$. Since $1 - \gamma q^d \ge 1 - \gamma > 0$, the function $g_\gamma(p) = \ln(1 - \gamma q^d)$ is smooth on $[0, 1]$ with derivatives
$$g_\gamma'(p) = \frac{\gamma d q^{d-1}}{1 - \gamma q^d} \ge 0, \qquad g_\gamma''(p) = -\frac{\gamma d q^{d-2} \big((d - 1) + \gamma q^d\big)}{(1 - \gamma q^d)^2} \le 0,$$
strictly negative on $[0, 1)$. (When $\gamma = 0$, $g_0 \equiv 0$ and the tangent bound holds with equality.) Hence for every $p \in [0, 1]$ and $p^* \in (0, 1)$,
$$g_\gamma(p) \le g_\gamma(p^*) + g_\gamma'(p^*)(p - p^*) = \big(g_\gamma(p^*) - p^* g_\gamma'(p^*)\big) + g_\gamma'(p^*) p.$$
Multiplying by $a_0 \ge 0$ (using $a_0 p_{0,-} = e_4$, valid even when $a_0 = 0$ since $e_4 = 0$ and $\alpha_0 \cdot 0 = 0$) and by $a_1 \ge 0$ (using $a_1 p_{1,+} = e_1$) gives
$$a_0 g_{1-t}(p_{0,-}) + a_1 g_t(p_{1,+}) \le \sum_{i=0}^4 \alpha_i a_i + d \sum_{i=0}^4 c_i e_i.$$
Therefore,
$$\Psi_t(a; e, s) \le (d - 1)\sum_{i=0}^4 a_i \ln a_i + \sum_{i=0}^4 \alpha_i a_i + d \left(\sum_{i=0}^4 c_i e_i - \sum_{i=0}^4 e_i \ln e_i - \frac{1}{2}\sum_{i=0}^4 s_i \ln s_i\right).$$

Now fix any $x \in \mathbb{R}_{>0}^5$. From $e_{i-1} + s_i + e_i = a_i$, we have the exact identity
$$\sum_{i=0}^4 e_i \ln(x_i x_{i+1}) + \frac{1}{2}\sum_{i=0}^4 s_i \ln(x_i^2) = \sum_{i=0}^4 (e_{i-1} + s_i + e_i) \ln x_i = \sum_{i=0}^4 a_i \ln x_i,$$
as well as $\sum_{i=0}^4 (2 e_i) + \sum_{i=0}^4 s_i = \sum_{i=0}^4 a_i = 1$. Rewriting the bracketed expression using the probability weights $\{2 e_i, s_i\}_{i=0}^4$ and applying Jensen's inequality to the concave function $\ln$ (dropping any zero-weight terms only removes positive summands from inside $\ln$ on the right-hand side) yields
$$\sum_{i=0}^4 c_i e_i - \sum_{i=0}^4 e_i \ln e_i - \frac{1}{2}\sum_{i=0}^4 s_i \ln s_i = -\sum_{i=0}^4 a_i \ln x_i + \frac{1}{2}\left[\sum_{i=0}^4 (2 e_i)\ln\!\left(\frac{2 e^{c_i} x_i x_{i+1}}{2 e_i}\right) + \sum_{i=0}^4 s_i \ln\!\left(\frac{x_i^2}{s_i}\right)\right]$$
$$\le -\sum_{i=0}^4 a_i \ln x_i + \frac{1}{2}\ln\!\left(\sum_{i=0}^4 \big(x_i^2 + 2 e^{c_i} x_i x_{i+1}\big)\right).$$
Multiplying by $d$ and substituting back establishes $\Psi_t(a; e, s) \le U_{x, p^*; \gamma_0, \gamma_1}(a)$.

**Part 2.** Since $d - 1 \ge 1 > 0$, each term $(d - 1) a_i \ln a_i$ is strictly convex on $[0, \infty)$, while all remaining terms in $U_{x, p^*; \gamma_0, \gamma_1}(a)$ are affine in $a$. Thus $U_{x, p^*; \gamma_0, \gamma_1}$ is strictly convex on $[0, \infty)^5$, so its maximum on the compact convex polytope $P$ is attained at an extreme point of $P$. Finally, if $a \in P$ had two distinct coordinates $j_1 \ne j_2$ satisfying $L_{j_1} < a_{j_1} < U_{j_1}$ and $L_{j_2} < a_{j_2} < U_{j_2}$, then for sufficiently small $\varepsilon > 0$ the distinct points $a \pm \varepsilon(\mathbf{e}_{j_1} - \mathbf{e}_{j_2})$ would both lie in $P$ with midpoint $a$, contradicting extremality. Hence every extreme point of $P$ has at least four coordinates in $\{L_j, U_j\}$, with the remaining coordinate uniquely fixed by $\sum_{i=0}^4 a_i = 1$. $\square$

---

## 5. Global Certification and Proof of Theorem 1

Define the enlarged fundamental domain
$$\Delta^+ := \left\{a \in \left[0, \frac{2}{5} + \frac{1}{32{,}768}\right]^5 : \sum_{i=0}^4 a_i = 1,\; a_0 \ge a_j \; (1 \le j \le 4),\; a_1 \ge a_4\right\}.$$
Note that $a_0 \ge \frac{1}{5}$ on $\Delta^+$ because $5 a_0 \ge \sum_{i=0}^4 a_i = 1$. By Section 2, for every integer $n \ge 19{,}661$, the normalized part-size vector $a = (n_0/n, \dots, n_4/n)$ of any partition satisfying Lemma 1(1) lies in $\Delta^+$.

**Lemma 4 (Global Negative Exponent at $d = 10$).** *For $d = 10$, every $a \in \Delta^+$, every $t \in (0, 1)$, and every feasible flow $(e, s) \ge 0$ with $e_{i-1} + s_i + e_i = a_i$,*
$$\Psi_t(a; e, s) \le -\frac{1}{200} = -0.005.$$

*Proof.* This is certified rigorously by the deterministic zero-float scaled-integer branch-and-bound verifier `src/verify_erdos_1182.py` described in Section 6. Working at integer scale $S = 10^{12}$ with box-grid denominator $\mathrm{DEN} = 5 \cdot 2^{16} = 327{,}680$ (so $\frac{2}{5} + \frac{1}{32{,}768} = \frac{131{,}082}{327{,}680}$ and $\frac{1}{5} = \frac{65{,}536}{327{,}680}$ are exact integers), the verifier starts from $[1/5, \mathrm{CAP}] \times [0, \mathrm{CAP}]^4$ and recursively partitions boxes along exact integer midpoints while tightening bounds solely by the defining inequalities of $\Delta^+$ ($a_j \le a_0$, $a_4 \le a_1$, $\sum a_i = 1$). On each remaining box $B$, it either certifies $U_{x; 0, 0}(v) \le -1/200$ at every extreme point $v$ of $B \cap \{\sum a_i = 1\}$ directly (unconstrained dual, $[t_L, t_U] = [0, 1]$), or recursively partitions $[0, 1]$ into dyadic sub-intervals $[t_L, t_U]$ ($T_{\mathrm{DEN}} = 1024$) covering $[0, 1]$ completely and certifies $U_{x, p^*; 1 - t_U, t_L}(v) \le -1/200$ at every extreme point $v$ on every sub-interval using sound outward-rounded integer bounds for $\ln$ and $\exp$.

The verifier completes with $3{,}288$ certified boxes ($2{,}167$ unconstrained and $1{,}121$ via canonical-swap $t$-partitioning), $2$ empty boxes pruned by tightening, $5{,}679$ certified leaf $t$-subintervals, $0$ uncertified boxes, and global worst certified upper bound $\le -0.00500011 < -1/200$. By Lemma 3, this proves $\Psi_t(a; e, s) \le -1/200$ everywhere on $\Delta^+ \times (0, 1)$. $\square$

**Proof of Theorem 1.** Let $n \ge 19{,}661$ and $d = 10$ (so $dn = 10n$ is even for all $n$). By Lemma 1, if a configuration $P \sim \mathcal{G}_{\mathrm{cm}}(n, 10)$ admits an admissible $5$-partition at capacity $K = \lceil (2n - 1)/5 \rceil$, then $P$ admits a canonical admissible $5$-partition whose normalized size vector $a$ lies in $\Delta^+$.

For each size tuple $(n_0, \dots, n_4)$ of nonnegative integers summing to $n$ that satisfies both the capacity bound $n_i \le K$ ($i \in \mathbb{Z}_5$) and the fundamental-domain ordering of Lemma 1(1) ($n_0 \ge n_j$ for all $j \in \mathbb{Z}_5$ and $n_1 \ge n_4$, so that $a = (n_0/n, \dots, n_4/n) \in \Delta^+$), and each feasible edge-count tuple $(E_0, \dots, E_4) \in \{0, \dots, 10n\}^5$ (meaning $S_i := 10 n_i - E_{i-1} - E_i$ is a nonnegative even integer for every $i \in \mathbb{Z}_5$), Lemmas 2 and 4 give
$$\mathbb{E}\big[X(n_i; E_i, S_i)\big] \le \frac{e^{11}}{2} (n + 1) (10n)^{11} \int_0^1 e^{-n / 200} \, dt = \frac{e^{11}}{2} (n + 1) (10n)^{11} e^{-n / 200}.$$
There are at most $(n + 1)^4$ such size tuples $(n_0, \dots, n_4)$ (since $n_0, n_1, n_2, n_3 \in \{0, \dots, n\}$ uniquely determine $n_4$) and at most $(10n + 1)^5$ feasible edge-count tuples $(E_0, \dots, E_4)$ for each size tuple. Summing over all such ordered, capacity-respecting size tuples and feasible edge-count tuples and applying Markov's inequality together with Lemma 1 gives
$$\mathbb{P}\!\left(P \text{ admits an admissible } 5\text{-partition for } \overline{T_n}\right) \le \frac{e^{11}}{2} (n + 1)^5 (10n + 1)^5 (10n)^{11} \, e^{-n / 200}.$$

Now condition $P \sim \mathcal{G}_{\mathrm{cm}}(n, 10)$ on the event $\mathcal{S}_n$ that $P$ realizes a simple graph. Because every simple $10$-regular graph on $[n]$ arises from exactly $(10!)^n$ distinct half-edge matchings, the conditional distribution of $P$ given $\mathcal{S}_n$ is the uniform distribution on all simple $10$-regular graphs on $[n]$. By the theorem of Bender and Canfield [BC78, Theorem 1] and Bollobás [Bo80, Theorem 1],
$$\lim_{n \to \infty} \mathbb{P}(\mathcal{S}_n) = \exp\!\left(-\frac{10^2 - 1}{4}\right) = e^{-99/4} > 0.$$
Since any simple graph embedding into $\overline{T_n}$ induces an admissible $5$-partition for $P$, a uniformly random simple $10$-regular graph $G_{\mathrm{simple}}$ on $[n]$ satisfies
$$\mathbb{P}\!\left(G_{\mathrm{simple}} \text{ embeds in } \overline{T_n}\right) \le \frac{\mathbb{P}\!\left(P \text{ admits an admissible } 5\text{-partition for } \overline{T_n}\right)}{\mathbb{P}(\mathcal{S}_n)} = O\!\left(n^{21} e^{-n / 200}\right) = o(1).$$
Moreover, by Wormald [Wo81], a uniformly random simple $10$-regular graph on $[n]$ is connected (in fact $10$-connected) with probability $1 - o(1)$. Hence for every sufficiently large integer $n$,
$$\mathbb{P}\!\left(G_{\mathrm{simple}} \text{ is connected and does not embed in } \overline{T_n}\right) = 1 - o(1) > 0.$$
Any such graph $G$ is connected, has $n$ vertices and $5n$ edges, and satisfies $R(K_3, G) \ge 2n$ (witnessed by coloring $E(T_n)$ red and $E(\overline{T_n})$ blue in $K_{2n-1}$). By definition of $F(n)$, this implies $F(n) < 5n$, i.e., $F(n) \le 5n - 1$ for all sufficiently large $n$. $\square$

---

## 6. Exact Zero-Float Verification Details

The standalone Python script `src/verify_erdos_1182.py` uses only `sys` from the Python standard library, with zero floating-point literals or operations, zero true division (`/`), and zero `assert` statements. All bounds are computed in exact arbitrary-precision integer arithmetic at scale $S = 10^{12}$ with outward rounding (`floor_div` for lower bounds, `ceil_div` for upper bounds):

- **Natural logarithm (`ln_ratio_bounds(p, q)`):** Reduces $p / q = 2^k \cdot (p' / q')$ with $p' / q' \in [2/3, 4/3]$ so $t = (p' - q')/(p' + q') \in [-1/5, 1/7]$, sums $9$ odd-power terms of $2\sum_{m \ge 0} t^{2m+1}/(2m+1)$, and adds the exact geometric tail bound $\lceil 2 S |t|^{19} / (19 (1 - t^2)) \rceil$. The constant $\ln 2 = \ln(3/2) + \ln(4/3)$ is precomputed with $14$ terms each (certified interval width $28 / 10^{12}$).
- **Exponential (`exp_nonneg_bounds(c_lo, c_hi)`):** Repeatedly halves $[c_{\mathrm{lo}}, c_{\mathrm{hi}}]$ $m$ times until $c_{\mathrm{hi}} \le S / 2$, evaluates $15$ Taylor terms $\sum_{k=0}^{14} x^k / k!$ with the exact remainder bound $\lceil 2 x^{15} / 15! \rceil$ on $[0, 1/2]$, and squares $m$ times with outward rounding.
- **Dual witnesses:** For each box and $t$-subinterval, a pure-integer fixed-point Sinkhorn loop proposes positive integers $x \in \mathbb{Z}_{>0}^5$ and rationals $p_0^*, p_1^* \in (0, 1)$. Soundness does not depend on how these witnesses are found; Lemma 3 guarantees that *any* positive $x$ and $p_0^*, p_1^* \in (0, 1)$ yield a rigorous upper bound.

The script executes five independent checks in ~5.3 seconds and prints deterministic output across both `python3 -I -B` and `python3 -I -B -O`:

1. **Check 1 ($C_5$ blow-up and capacity):** Verifies $C_5$ is triangle-free, checks that $W_j = V_{2j \bmod 5}$ maps edges of $C_5$ to non-adjacent $W$-pairs and non-edges to adjacent $W$-pairs, checks the coarse boundary threshold inequality $5 \cdot 19{,}660 < 3 \cdot 32{,}768 \le 5 \cdot 19{,}661$, and enumerates $1 \le n \le 25{,}000$ to confirm $\max_j k_j \le (2n + 3)/5$ and $\max_j k_j \le (\frac{2}{5} + \frac{1}{32{,}768}) n$ for $19{,}661 \le n \le 25{,}000$. (The universal inequality $\lceil (2n - 1)/5 \rceil \le (2n + 3)/5$ for all $n \ge 1$, hence $\max_j k_j / n \le \frac{2}{5} + \frac{1}{32{,}768}$ for all $n \ge 19{,}661$, is proved analytically in Section 2.)
2. **Check 2 (Combinatorial identities):** Brute-forces the $6$-partition canonical-swap count on $6$ small tuples, verifies Euler's Beta integral identity in exact rational arithmetic for all $169$ pairs $0 \le m_0, m_1 \le 12$, checks multivariate polynomial equality for the binomial collapse in $6$ cases ($d \in \{3, 4\}$, $n_0 \in \{1, 2, 3\}$), and certifies the elementary factorial bounds $m \ln m - m \le \ln(m!) \le (m + 1) \ln m - (m - 1)$ for $1 \le m \le 200$ via outward-rounded integer intervals (non-strict upper inequality, attained at $m = 1$).
3. **Check 3 (Interval primitive invariants):** Verifies `ln(1) = 0`, `ln(a/b) + ln(b/a)` brackets $0$, product-law overlap, and `exp(ln(p/q))` brackets $p/q$ on test rationals.
4. **Check 4 (Unconstrained $d = 10$ failure witness):** At $a = (\frac{2}{5}, \frac{2}{5}, \frac{19}{100}, 0, \frac{1}{100})$ with feasible flows $e = (\frac{1682}{10000}, \frac{1044}{10000}, 0, 0, \frac{96}{10000})$ and $s = (\frac{2222}{10000}, \frac{1274}{10000}, \frac{856}{10000}, 0, \frac{4}{10000})$, certifies via exact lower-bound arithmetic that $\Psi_{\mathrm{un}, 10}(a; e, s) \ge +0.00301974 > 0$.
5. **Check 5 (Global certification of Lemma 4):** Certifies $\Psi_t(a; e, s) \le -0.00500011 < -1/200$ across all $3{,}288$ boxes ($2{,}167$ unconstrained, $1{,}121$ canonical-swap, $5{,}679$ leaf $t$-subintervals, $2$ empty pruned, $0$ uncertified) covering $\Delta^+ \times (0, 1)$.

The analytical derivations of Lemmas 1–3 and the universal capacity inequality of Section 2 are proved mathematically above rather than computationally, while the simplicity asymptotic [BC78, Bo80] and the connectivity theorem [Wo81] are invoked from the cited literature.

---

## References

- **[BC78]** E. A. Bender and E. R. Canfield, *The asymptotic number of labeled graphs with given degree sequences*, Journal of Combinatorial Theory, Series A **24** (1978), 296–307. DOI: `10.1016/0097-3165(78)90059-6`.
- **[BEFRS80]** S. A. Burr, P. Erdős, R. J. Faudree, C. C. Rousseau, and R. H. Schelp, *An extremal problem in generalized Ramsey theory*, Ars Combinatoria **10** (1980), 193–203. Zbl `0458.05045`, MR `598912`.
- **[Bo80]** B. Bollobás, *A probabilistic proof of an asymptotic formula for the number of labelled regular graphs*, European Journal of Combinatorics **1** (1980), 311–316. DOI: `10.1016/s0195-6698(80)80030-8`.
- **[Br96]** S. Brandt, *Expanding graphs and Ramsey numbers*, Preprint A 96-24, Freie Universität Berlin, 1996.
- **[BBH98]** S. Brandt, G. Brinkmann, and T. Harmuth, *All Ramsey numbers $r(K_3, G)$ for connected graphs of order $9$*, The Electronic Journal of Combinatorics **5** (1998), #R7. DOI: `10.37236/1345`.
- **[Ka26]** S. Kataria, *Erdős Problem #1182: improved bounds on $F(n)$, and an independent check of the small values*, unrefereed preprint, v1 (14 November 2026) and v2 (4 December 2026), `https://github.com/Sovi11/erdos-1182`.
- **[NR09]** V. Nikiforov and C. C. Rousseau, *Ramsey goodness and beyond*, Combinatorica **29** (2009), 227–262. DOI: `10.1007/s00493-009-2409-2`.
- **[Pi26]** R. Pinho, *Erdős #1182: the triangle Ramsey goodness threshold $F(n)$*, unrefereed manuscripts (November 2026), `https://github.com/rpinho/math-certificates` and `https://openversions.com/rpinho/math-certificates-paper`.
- **[Wo81]** N. C. Wormald, *The asymptotic connectivity of labelled regular graphs*, Journal of Combinatorial Theory, Series B **31** (1981), 156–167. DOI: `10.1016/s0095-8956(81)80021-4`.
- **[Yu26]** Y. Yu, *Erdős Problem 1182 (Ramsey numbers $R(K_3, G)$ of sparse connected graphs): an upper bound $F(n) < (6 - \delta)n$ for all large $n$*, unrefereed preprint (1 December 2026), Zenodo. DOI: `10.5281/zenodo.24703487`.
