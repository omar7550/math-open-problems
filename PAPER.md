# Subquadratic Ramsey Goodness of Fans and Generalized Fans

**Abstract.** Given graphs $G_1$ and $G_2$, the Ramsey number $r(G_1, G_2)$ is the smallest positive integer $N$ such that every red–blue edge-coloring of $K_N$ contains a red copy of $G_1$ or a blue copy of $G_2$. Following Burr and Erdős, a connected graph $G_2$ is $p$-good if $r(K_p, G_2) = (p - 1)(|V(G_2)| - 1) + 1$. For a graph $H$ of order $h \ge 2$, the generalized fan $K_1 + nH$ is the join of a single vertex with $n$ vertex-disjoint copies of $H$; the ordinary $n$-fan is $F_n = K_1 + nK_2$. Improving tower-type bounds of Nikiforov and Rousseau and the bound $n \ge 52.456\, p\ell/h$ of Chung and Lin (where $\ell = r(K_p, H)$), Zhang and Chen proved that $K_1 + nH$ is $p$-good whenever $n \ge 2p\ell/h$ or $n \ge \max\{(p + 2)\ell/h,\ \ell - h\}$ (proving inside their proof $n \ge \max\{((p + 2)(\ell - h) - 2)/h,\ \ell - h,\ p - 1\}$), and in particular that $F_n$ is $p$-good for $n \ge (p^2 - p - 2)/2$.

We break this $\Theta(p\ell/h)$ barrier for fixed $H$ (or $h = O(\sqrt{p})$)—and the quadratic $\Theta(p^2)$ barrier for ordinary fans $F_n$—by a full $\Theta(\sqrt{p})$ factor. Specifically, we prove that for every $p \ge 3$ and every graph $H$ of order $h \ge 2$ with $\ell = r(K_p, H)$:

1. **Generalized fans (Theorem 1):** If $\ell \le h$, then $r(K_p, K_1 + nH) = (p - 1)nh + 1$ for every $n \ge 1$. If $\ell \ge h + 1$, then $r(K_p, K_1 + nH) = (p - 1)nh + 1$ whenever
   $$n \ge \max\!\left\{\frac{\min\big(p + 2,\ \sqrt{6(p - 1)} + 4\big)(\ell - h) + 2}{h},\ \ \mathbf{1}_{h \ge 4}\frac{3(h - 1)(\ell - 1) + 4}{2h},\ \ p - 1\right\}.$$
   For fixed $H$ as $p$ grows (and whenever $h = O(\sqrt{p})$ with $p$ large), this improves the leading $\Theta(p\ell/h)$ term by a $\Theta(\sqrt{p})$ factor.
2. **Ordinary fans (Theorem 2):** For every $p \ge 3$, $r(K_p, F_n) = 2(p - 1)n + 1$ whenever
   $$n \ge \min\!\left\{\frac{p^2 - p - 2}{2},\ \sqrt{\frac{3}{2}}\,p^{3/2} + 2p\right\}.$$
   Moreover, an exact adaptive-deficit minimax refinement $n^*(p)$ strictly improves the $(p^2 - p - 2)/2$ threshold for every open clique order $p \ge 7$ (beginning with $r(K_7, F_n) = 12n + 1$ for $n \ge 19$, $r(K_8, F_n) = 14n + 1$ for $n \ge 25$, $r(K_9, F_n) = 16n + 1$ for $n \ge 32$, $r(K_{10}, F_n) = 18n + 1$ for $n \ge 37$, and $r(K_{100}, F_n) = 198n + 1$ for $n \ge 1348$ vs. $4949$).
3. **Disjoint unions (Corollary 3):** For every $t \ge 1$ and every graph $H$ of order $h \ge 2$ (not necessarily connected), $r(K_p, t(K_1 + nH)) = nh(p + t - 2) + t$ under the same threshold as Theorem 1.

The proof is completely self-contained and combines an adaptive multi-clique deficit minimax over the partition induced by a $(p - 1)$-independent set, a clique-matching cross-degree bound, and Haxell's independent transversal theorem (whose short self-contained proof we include).

---

## 1. Introduction

For graphs $G_1$ and $G_2$, the *Ramsey number* $r(G_1, G_2)$ is the smallest positive integer $N$ such that every red–blue coloring of the edges of $K_N$ contains a red copy of $G_1$ or a blue copy of $G_2$. When $G_1 = K_p$, it is convenient to work directly with the graph $B$ formed by the blue edges: $r(K_p, G_2) \le N$ if and only if every graph $B$ on $N$ vertices with independence number $\alpha(B) \le p - 1$ contains $G_2$ as a subgraph.

For any connected graph $G_2$ of order $|V(G_2)| \ge 1$, the disjoint union of $p - 1$ cliques of order $|V(G_2)| - 1$ has $(p - 1)(|V(G_2)| - 1)$ vertices, independence number $p - 1$, and no connected component large enough to contain $G_2$. This gives the Chvátal–Harary lower bound $r(K_p, G_2) \ge (p - 1)(|V(G_2)| - 1) + 1$. Burr and Erdős [BE83] called $G_2$ *$p$-good* when equality holds:
$$r(K_p, G_2) = (p - 1)(|V(G_2)| - 1) + 1.$$

For a graph $H$ of order $h = |V(H)| \ge 2$, let $nH$ denote the vertex-disjoint union of $n$ copies of $H$, and let the *generalized fan* $K_1 + nH$ be the join of a single hub vertex with $nH$ (so $|V(K_1 + nH)| = nh + 1$, and $K_1 + nH$ is connected even when $H$ is disconnected). When $H = K_2$, we obtain the ordinary *$n$-fan* $F_n = K_1 + nK_2$, consisting of $n$ triangles sharing a single hub vertex, with $|V(F_n)| = 2n + 1$.

For ordinary fans, exact goodness thresholds have been determined for small clique orders:
- $p = 3$: $r(K_3, F_n) = 4n + 1$ for all $n \ge 2$ (Li and Rousseau [LR96]);
- $p = 4$: $r(K_4, F_n) = 6n + 1$ for all $n \ge 3$ (Surahmat, Baskoro, and Broersma [SBB05]);
- $p = 5$: $r(K_5, F_n) = 8n + 1$ for all $n \ge 5$ (Zhang and Chen [ZC14]);
- $p = 6$: $r(K_6, F_n) = 10n + 1$ for all $n \ge 6$ (Kadota, Onozuka, and Suzuki [KOS19]).

Surahmat, Baskoro, and Broersma [SBB05] conjectured that $r(K_p, F_n) = 2(p - 1)n + 1$ holds for all $n \ge p \ge 4$ (see also Radziszowski's Dynamic Survey [Rad26, §5.7(e)]).

For general $p$ and generalized fans $K_1 + nH$, Li and Rousseau [LR96] and Nikiforov and Rousseau [NR09] proved $p$-goodness for sufficiently large $n$, with tower-type dependence on $p$ and $h$ arising from the Regularity Lemma. Let $\ell := r(K_p, H)$. Chung and Lin [CL25] achieved the first polynomial threshold, proving $p$-goodness of $K_1 + nH$ for $n \ge (3 + 3\sqrt{2})^2 p\ell / h \approx 52.456\, p\ell / h$ (and hence $n \ge 26.228\, p^2$ for $F_n$). Zhang and Chen [ZC26] substantially sharpened this via three structural arguments, reducing the constant from $52.456$ down to $1$: in Theorem 1.3 of [ZC26] (arXiv:2310.13204) they state that $K_1 + nH$ is $p$-good if either (1) $n \ge 2p\ell/h$ or (2) $n \ge \max\{(p + 2)\ell/h,\ \ell - h\}$ (proving inside Section 3.3 the slightly sharper second branch $n \ge \max\{((p + 2)(\ell - h) - 2)/h,\ \ell - h,\ p - 1\}$), and by a two-clique refinement they prove that $F_n$ is $p$-good for $n \ge (p^2 - p - 2)/2$ for all $p \ge 3$ (Theorem 1.4 of [ZC26]).

In both [CL25] and [ZC26], the threshold scales linearly in $p\ell/h$—and quadratically as $\Theta(p^2)$ for ordinary fans $F_n$. The barrier arises because an arbitrary $(p - 1)$-independent set $I = \{u_1, \dots, u_{p-1}\}$ in a counterexample $B$ partitions $V(B)$ into $p - 1$ cliques $U_1, \dots, U_{p-1}$ and an overlap set $U_p$ of size up to $(p - 1)(\ell - h) - 1$, while deleting one or two cliques forces an independent set of size $p - 1$ or $p - 2$ whose union of neighborhoods can eliminate up to $\Theta(p(\ell - h))$ vertices from any single clique $U_i$.

In this paper, we break this $\Theta(p\ell/h)$ barrier by an entire $\Theta(\sqrt{p})$ factor. Instead of deleting only $1$ or $2$ cliques, we delete an *adaptively chosen* number $k = p - s$ of the largest cliques $U_1, \dots, U_k$, leaving an independent set $S$ of size $s$ in the remainder. Because the sum of the deficits $d_i = (nh - 1) - |U_i|$ is bounded by $(p - 1)(\ell - h) - p - 1$, we can balance the $k$-th smallest deficit $d_k$ against the $O(s(\ell - h))$ vertices of each $U_i$ hit by $S$, and then extract an independent transversal of size $k$ across the surviving subsets $X_1 \subseteq U_1, \dots, X_k \subseteq U_k$ using Haxell's independent transversal theorem [Hax01]. Optimizing $s \approx \sqrt{6p}$ yields a subquadratic $\Theta(\sqrt{p}\,\ell/h)$ threshold for all generalized fans and $\sqrt{3/2}\,p^{3/2} + O(p)$ for ordinary fans.

### Main Results

Throughout the paper, for a graph $H$ of order $h \ge 2$ and an integer $p \ge 1$, write $\ell_p := r(K_p, H)$ and $\ell := \ell_p$. Let $\mathbf{1}_{h \ge 4}$ equal $1$ if $h \ge 4$ and $0$ if $h \in \{2, 3\}$.

**Theorem 1 (Subquadratic Ramsey goodness of generalized fans).** *Let $p \ge 3$ and let $H$ be any graph of order $h \ge 2$ with $\ell = r(K_p, H)$.*
- *(i) If $\ell \le h$, then $r(K_p, K_1 + nH) = (p - 1)nh + 1$ for every $n \ge 1$.*
- *(ii) If $\ell \ge h + 1$, then $r(K_p, K_1 + nH) = (p - 1)nh + 1$ whenever*
  $$n \ge F(p, H) := \max\!\left\{\ \frac{\min\!\big(p + 2,\ \sqrt{6(p - 1)} + 4\big)(\ell - h) + 2}{h},\ \ \mathbf{1}_{h \ge 4}\frac{3(h - 1)(\ell - 1) + 4}{2h},\ \ p - 1\ \right\}.$$

*Remark on comparison with [ZC26].* In Theorem 1, the leading coefficient of $(\ell - h)/h$ drops from $p + 2$ to $\sqrt{6(p - 1)} + 4$ for every $p \ge 9$, giving a $\Theta(\sqrt{p})$ asymptotic improvement over [ZC26] for any fixed graph $H$ (or whenever $h = O(\sqrt{p})$) as $p$ grows, and a $\Theta(p/h)$ improvement in the intermediate regime $\sqrt{p} \ll h \ll p$. Theorem 1 is not uniformly tighter than [ZC26] across all $(p, H)$: for $3 \le p \le 15$, the $+2$ additive numerator offset makes the first term of $F(p, H)$ exceed $((p + 2)(\ell - h) - 2)/h$ from Section 3.3 of [ZC26] precisely when $(p - 2 - \sqrt{6(p - 1)})(\ell - h) < 4$ (i.e., for all $\ell \ge h + 1$ when $3 \le p \le 8$, for $\ell - h \le 55$ at $p = 9$, and down to $\ell - h = 1$ for $13 \le p \le 15$, whereas for $p \ge 16$ it never exceeds it); and for $h \ge 4$, the secondary term $\frac{3(h - 1)(\ell - 1) + 4}{2h} \approx \frac{3}{2}\ell$ (from Lemma 3.4(b)) always exceeds the $\ell - h$ term of [ZC26], can dominate the first term of $F(p, H)$ when $h = \Omega(p)$ or when $\ell - h$ is small, and exceeds the $2p\ell/h$ branch of [ZC26] precisely when $3(h - 1)(\ell - 1) + 4 > 4p\ell$ (asymptotically $h > \frac{4}{3}p$). Combining Theorem 1 with the full disjunction of [ZC26] (namely $n \ge \min\{2p\ell/h,\ \max\{((p + 2)(\ell - h) - 2)/h,\ \ell - h,\ p - 1\}\}$) via their minimum yields the sharpest known bound across all parameter regimes.

For ordinary fans $F_n = K_1 + nK_2$ (where $h = 2$ and $\ell = r(K_p, K_2) = p$), a sharper clique-matching cross-degree bound (Lemma 3.6(b)) together with an exact two-clique join lemma (Lemma 5.1) yields both an explicit closed-form subquadratic threshold and a sharp adaptive-deficit minimax bound.

**Theorem 2 (Subquadratic Ramsey goodness of ordinary fans $F_n$).** *Let $p \ge 3$.*
- *(a) (Closed form.) We have $r(K_p, F_n) = 2(p - 1)n + 1$ whenever*
  $$n \ge \min\!\left\{\frac{p^2 - p - 2}{2},\ \sqrt{\frac{3}{2}}\,p^{3/2} + 2p\right\}.$$
  *In particular, $r(K_p, F_n) = 2(p - 1)n + 1$ for all $p \ge 15$ and $n \ge \lceil \sqrt{3/2}\,p^{3/2} + 2p \rceil$, strictly improving $(p^2 - p - 2)/2$ for all $p \ge 15$.*
- *(b) (Sharp adaptive-deficit minimax.) Define $n^*(p)$ recursively by $n^*(3) = 2$ and, for $p \ge 4$, $n^*(p) := \max\{n^*(p - 1),\ \tilde{n}(p)\}$, where $\tilde{n}(p)$ is the smallest integer $n \ge p - 1$ for which no integer sequence $0 \le d_1 \le d_2 \le \dots \le d_{p-1}$ with $\sum_{i=1}^{p-1} d_i \le p^2 - 4p + 1$ simultaneously defeats Conditions (K1), (K2), and (K3) of Section 5. Then $r(K_p, F_n) = 2(p - 1)n + 1$ for all $n \ge n^*(p)$. Moreover, $n^*(p) \le \min\{\frac{p^2 - p - 2}{2},\ \lceil \sqrt{3/2}\,p^{3/2} + 2p \rceil\}$ for all $p \ge 3$, and $n^*(p) < (p^2 - p - 2)/2$ for every open clique order $p \ge 7$.*

Representative exact values of $n^*(p)$ compared with Zhang and Chen's $(p^2 - p - 2)/2$ appear below (verified by exact integer arithmetic in `src/verify_fans.py`):

| $p$ | 7 | 8 | 9 | 10 | 12 | 15 | 20 | 30 | 50 | 100 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $(p^2 - p - 2)/2$ [ZC26] | 20 | 27 | 35 | 44 | 65 | 104 | 189 | 434 | 1224 | 4949 |
| $n^*(p)$ (Theorem 2(b)) | **19** | **25** | **32** | **37** | **52** | **76** | **120** | **224** | **483** | **1348** |

Iterating Theorem 1 immediately yields the corresponding threshold for disjoint unions of generalized fans (cf. Wang and Qian [WQ22] and Corollary 1.5 of [ZC26], which uses the same two-condition disjunction $n \ge 2p\ell/h$ or $n \ge \max\{(p + 2)\ell/h,\ \ell - h\}$ and assumes $H$ is connected; here connectivity of $H$ is not required because $K_1 + nH$ is itself connected):

**Corollary 3 (Disjoint unions of generalized fans).** *Let $p \ge 3$, $t \ge 1$, and let $H$ be any graph of order $h \ge 2$ with $\ell = r(K_p, H)$. Under the exact same hypothesis on $n$ as in Theorem 1 (namely $n \ge 1$ if $\ell \le h$, and $n \ge F(p, H)$ if $\ell \ge h + 1$), we have*
$$r\big(K_p,\ t(K_1 + nH)\big) = nh(p + t - 2) + t.$$

---

## 2. Preliminaries and Haxell's Independent Transversal Theorem

For a graph $G$ and $v \in V(G)$, let $N_G(v)$ denote the neighborhood of $v$, $d_G(v) = |N_G(v)|$ its degree, and $\overline{N}_G(v) = V(G) \setminus (\{v\} \cup N_G(v))$ its non-neighborhood. Write $\alpha(G)$ and $\omega(G)$ for the independence number and clique number of $G$, and $[k] := \{1, 2, \dots, k\}$. For disjoint vertex sets $A, B \subseteq V(G)$, $e_G(A, B)$ denotes the number of edges between $A$ and $B$.

We need the following classical theorem of Haxell [Hax01]. To keep this manuscript completely self-contained, we include a short proof using lexicographically minimal valid chains.

**Lemma 2.1 (Haxell [Hax01]).** *Let $F$ be a graph whose vertex set is partitioned into $k \ge 1$ non-empty parts $X_1, \dots, X_k$ such that each $X_i$ is an independent set in $F$. Suppose $\Delta(F) \le \Delta$ and $|X_i| \ge \max(1, 2\Delta)$ for every $i \in [k]$. Then $F$ contains an independent transversal—an independent set meeting every $X_i$ in exactly one vertex.*

*Proof.* If $\Delta = 0$, $F$ is edgeless and any choice of one vertex from each $X_i$ works. Assume $\Delta \ge 1$. Let $m^*$ be the maximum cardinality of an independent partial transversal of $F$ (an independent set containing at most one vertex from each $X_i$). Suppose for contradiction that $m^* < k$. Fix a maximum independent partial transversal $T_0$ and relabel the parts so that $T_0 \cap X_1 = \emptyset$.

Call a tuple $\mathcal{C} = (T;\ a_1, \dots, a_r)$ ($r \ge 0$) a *valid chain* if:
1. $T$ is an independent partial transversal of size $m^*$ with $T \cap X_1 = \emptyset$;
2. Setting $I_0 := \{1\}$ and recursively defining, for $q = 1, \dots, r$,
   $$I_q := I_{q-1} \cup \big\{\, i \in [k] : X_i \cap N_F(a_q) \cap T \ne \emptyset \,\big\}, \qquad T_q := T \cap \bigcup_{i \in I_q} X_i,$$
   the set $A_r := \{a_1, \dots, a_r\}$ is independent in $F$, and for every $q \in [r]$ we have $a_q \in \bigcup_{i \in I_{q-1}} X_i$, $N_F(a_q) \cap T_{q-1} = \emptyset$, and $N_F(a_q) \cap T \ne \emptyset$.

For any valid chain $\mathcal{C} = (T; a_1, \dots, a_r)$, we verify three immediate properties:
- Every $i \in I_r \setminus \{1\}$ satisfies $|T \cap X_i| = 1$ (since $i$ enters $I_q$ only via a vertex of $T \cap X_i$), while $T \cap X_1 = \emptyset$; hence $|T_r| = |I_r| - 1$.
- For each $q \in [r]$, since $N_F(a_q) \cap T_{q-1} = \emptyset$ and $N_F(a_q) \cap T \ne \emptyset$, at least one new index enters $I_q \setminus I_{q-1}$. Thus $|I_q| \ge |I_{q-1}| + 1$, giving $r \le |I_r| - 1 \le m^* < k$.
- The vertices $a_1, \dots, a_r$ are pairwise distinct (since $a_q$ has a neighbor in $T_q \setminus T_{q-1}$, whereas $a_1, \dots, a_{q-1}$ have all their $T$-neighbors in $T_{q-1}$), and $A_r \cap T = \emptyset$ (since each $a_q$ has a neighbor in $T$, while $T$ is independent).

Valid chains exist because $(T_0;)$ (with $r = 0$) is valid. For any valid chain $\mathcal{C} = (T; a_1, \dots, a_r)$, define its *signature*
$$\sigma(\mathcal{C}) := \big(\, |N_F(a_1) \cap T|,\ |N_F(a_2) \cap T|,\ \dots,\ |N_F(a_r) \cap T|,\ \infty \,\big).$$
Since $r \le k - 1$ and each entry $|N_F(a_q) \cap T|$ lies in $\{1, \dots, \Delta\}$, there are only finitely many signatures. Choose a valid chain $\mathcal{C} = (T; a_1, \dots, a_r)$ whose signature $\sigma(\mathcal{C})$ is lexicographically minimum (where a finite integer precedes $\infty$, so extending a prefix decreases the signature).

Let $X(I_r) := \bigcup_{i \in I_r} X_i$ and define the blocked set
$$B := A_r \cup T_r \cup \bigcup_{v \in A_r \cup T_r} N_F(v).$$
Every $t \in T_r$ belongs to $N_F(a_q)$ for some $q \in [r]$ (by definition of $I_r$), so $T_r \subseteq \bigcup_{a \in A_r} N_F(a)$. Conversely, every $a_q \in A_r$ has a neighbor in $T_q \subseteq T_r$, so $A_r \subseteq \bigcup_{t \in T_r} N_F(t)$. Consequently,
$$B = \bigcup_{a \in A_r} N_F(a) \cup \bigcup_{t \in T_r} N_F(t).$$
Since $\Delta(F) \le \Delta$, $|A_r| = r \le |I_r| - 1$, and $|T_r| = |I_r| - 1$, we obtain
$$|B| \le |A_r|\Delta + |T_r|\Delta \le 2(|I_r| - 1)\Delta < 2|I_r|\Delta \le \sum_{i \in I_r} |X_i| = |X(I_r)|.$$
Hence there exists a vertex $a \in X(I_r) \setminus B$. By construction, $a \notin A_r \cup T_r$ and $N_F(a) \cap (A_r \cup T_r) = \emptyset$.

If $N_F(a) \cap T \ne \emptyset$, then $(T; a_1, \dots, a_r, a)$ is a valid chain whose signature agrees with $\sigma(\mathcal{C})$ on the first $r$ entries and has $|N_F(a) \cap T| < \infty$ in entry $r + 1$, contradicting the lexicographic minimality of $\sigma(\mathcal{C})$.

Therefore $N_F(a) \cap T = \emptyset$. We now run a finite descent starting with the pair $(\mathcal{C}^{(0)}, w^{(0)}) := (\mathcal{C}, a)$, maintaining at step $j \ge 0$ a valid chain $\mathcal{C}^{(j)} = (T^{(j)}; a_1, \dots, a_{r_j})$ whose signature matches $\sigma(\mathcal{C})$ on its first $r_j$ coordinates, together with a vertex $w^{(j)} \in \bigcup_{i \in I^{(j)}_{r_j}} X_i$ satisfying $w^{(j)} \notin \{a_1, \dots, a_{r_j}\} \cup T^{(j)}$ and $N_F(w^{(j)}) \cap (\{a_1, \dots, a_{r_j}\} \cup T^{(j)}) = \emptyset$. Note that at $j = 0$, this holds since $a \in X(I_r) \setminus B$ (so $a \notin A_r \cup T_r$), $N_F(a) \cap (A_r \cup T) = \emptyset$, and $a \notin T \setminus T_r$ because every part of $I_r$ has its $T$-vertex (if any) in $T_r$.

At step $j$, let $q \in \{0, 1, \dots, r_j\}$ be the smallest index such that $w^{(j)} \in \bigcup_{i \in I^{(j)}_q} X_i$, and let $i^* \in I^{(j)}_q$ be the part containing $w^{(j)}$.
- If $q = 0$, then $i^* = 1$ (so $T^{(j)} \cap X_1 = \emptyset$) and $N_F(w^{(j)}) \cap T^{(j)} = \emptyset$, whence $T^{(j)} \cup \{w^{(j)}\}$ is an independent partial transversal of size $m^* + 1$, contradicting the maximality of $m^*$.
- If $q \ge 1$, then $i^* \in I^{(j)}_q \setminus I^{(j)}_{q-1}$, so the unique vertex $t^* \in T^{(j)} \cap X_{i^*}$ is adjacent to $a_q$ and non-adjacent to $a_1, \dots, a_{q-1}$. Set $T' := (T^{(j)} \setminus \{t^*\}) \cup \{w^{(j)}\}$. Since $w^{(j)} \in X_{i^*} \setminus T^{(j)}$ and $N_F(w^{(j)}) \cap T^{(j)} = \emptyset$, $T'$ is an independent partial transversal of size $m^*$ missing $X_1$. Moreover, for every $1 \le \nu \le q - 1$, $a_\nu$ is non-adjacent to both $w^{(j)}$ and $t^*$, so $N_F(a_\nu) \cap T' = N_F(a_\nu) \cap T^{(j)}$, and therefore the prefix sets $I'_0, \dots, I'_{q-1}$ and $T'_{q-1}$ coincide with $I^{(j)}_0, \dots, I^{(j)}_{q-1}$ and $T^{(j)}_{q-1}$. For $a_q$, since $a_q$ is non-adjacent to $w^{(j)}$ and adjacent to $t^*$, we have $N_F(a_q) \cap T' = (N_F(a_q) \cap T^{(j)}) \setminus \{t^*\}$.
  - If $N_F(a_q) \cap T' \ne \emptyset$, then $(T'; a_1, \dots, a_q)$ is a valid chain whose signature matches $\sigma(\mathcal{C})$ on coordinates $1, \dots, q - 1$ and is strictly smaller at coordinate $q$ (by $1$), contradicting the minimality of $\sigma(\mathcal{C})$.
  - If $N_F(a_q) \cap T' = \emptyset$, set $\mathcal{C}^{(j+1)} := (T'; a_1, \dots, a_{q-1})$ (of length $r_{j+1} = q - 1 < r_j$) and $w^{(j+1)} := a_q \in \bigcup_{i \in I'_{q-1}} X_i$. Since $a_1, \dots, a_{r_j}$ are pairwise distinct and independent, $a_q \notin T^{(j)}$ (as $A_{r_j} \cap T^{(j)} = \emptyset$), and $a_q \ne w^{(j)}$ (as $w^{(j)} \notin \{a_1, \dots, a_{r_j}\}$), we have $w^{(j+1)} \notin \{a_1, \dots, a_{q-1}\} \cup T'$ and $N_F(w^{(j+1)}) \cap (\{a_1, \dots, a_{q-1}\} \cup T') = \emptyset$, preserving the invariant with $r_{j+1} < r_j$.

Since $r_0 > r_1 > \dots \ge 0$, the descent must terminate in at most $r_0$ steps, yielding a contradiction in every branch. $\square$

---

## 3. Structure of a $(K_p, K_1 + nH)$-Ramsey Graph

Fix a graph $H$ of order $h \ge 2$ and an integer $p \ge 3$. Recall $\ell_q = r(K_q, H)$ and $\ell = \ell_p$. Note that $r(K_1, K_1 + nH) = 1$ and $r(K_2, K_1 + nH) = nh + 1$ hold for all $n \ge 1$.

In this section, we assume as our **inductive setup** that $n \ge 1$ is an integer such that:
$$r(K_q, K_1 + nH) = (q - 1)nh + 1 \qquad \text{for all } 1 \le q \le p - 1, \tag{IH}$$
and that $B$ is a $(K_1 + nH)$-free graph on $N := (p - 1)nh + 1$ vertices with $\alpha(B) \le p - 1$.

We begin with three standard structural propositions (cf. [ZC26, Section 2]), proved here in our blue-graph notation for completeness.

**Proposition 3.1 (Degree bounds).** *Under (IH), every vertex $v \in V(B)$ satisfies*
$$nh \le d_B(v) \le (n - 1)h + \ell - 1.$$
*In particular, $\ell \ge h + 1$; hence if $\ell \le h$, no counterexample $B$ exists.*

*Proof.* For any $v \in V(B)$, $\alpha(B[\overline{N}_B(v)]) \le p - 2$ (otherwise adding $v$ yields an independent set of size $p$ in $B$). Since $B[\overline{N}_B(v)]$ is $(K_1 + nH)$-free, (IH) with $q = p - 1$ gives $|\overline{N}_B(v)| \le (p - 2)nh$, so $d_B(v) = N - 1 - |\overline{N}_B(v)| \ge nh$.

For the upper bound, we first note by induction on $n \ge 1$ that $r(K_p, nH) \le (n - 1)h + \ell$: the base $n = 1$ is the definition of $\ell = r(K_p, H)$, and for $n \ge 2$, any graph on $(n - 1)h + \ell \ge \ell$ vertices with independence number at most $p - 1$ contains a copy of $H$, whose deletion leaves $(n - 2)h + \ell$ vertices containing $(n - 1)H$ by induction. Since $B[N_B(v)]$ has $\alpha \le p - 1$ and is $nH$-free (otherwise $v$ and $nH$ form $K_1 + nH$), we obtain $d_B(v) = |N_B(v)| \le (n - 1)h + \ell - 1$. Comparing the two inequalities gives $nh \le (n - 1)h + \ell - 1$, i.e., $\ell \ge h + 1$. $\square$

Hereafter we assume $\ell \ge h + 1$ and set
$$E := \ell - h \ge 1,$$
so Proposition 3.1 reads $nh \le d_B(v) \le nh + E - 1$ for every $v \in V(B)$.

**Proposition 3.2 (Clique number bound).** *Under (IH), if $nh \ge (p - 1)(h - 1) + 1$ (in particular, if $n \ge p - 1$), then $\omega(B) \le nh - 1$.*

*Proof.* Suppose $K \subseteq V(B)$ is a clique of order $nh$. Then $|V(B) \setminus K| = (p - 2)nh + 1 = r(K_{p-1}, K_1 + nH)$ by (IH), so $B - K$ contains an independent set $I = \{x_1, \dots, x_{p-1}\}$ of size $p - 1$. Every vertex of $K$ has at least one neighbor in $I$ (as $\alpha(B) \le p - 1$). By pigeonhole, some $x_i \in I$ satisfies $|N_B(x_i) \cap K| \ge \lceil nh / (p - 1) \rceil \ge h$. Choose $w \in N_B(x_i) \cap K$ and $h - 1$ other vertices of $N_B(x_i) \cap K$. Together with $x_i$, those $h - 1$ vertices induce a $K_h$ (hence a copy of $H$) inside $N_B(w)$. The remaining $nh - h = (n - 1)h$ vertices of $K \setminus \{w\}$ induce a clique $K_{(n-1)h} \subseteq N_B(w)$, which partitions into $n - 1$ disjoint copies of $K_h$ (hence $(n - 1)H$). Thus $B$ contains $K_1 + nH$ centered at $w$, a contradiction. $\square$

**Proposition 3.3 (Independent-set partition and deficit budget).** *Assume (IH) and $\omega(B) \le nh - 1$. Then there exist an independent set $I = \{u_1, \dots, u_{p-1}\}$ of size $p - 1$ in $B$ and a partition $V(B) = U_1 \sqcup \dots \sqcup U_{p-1} \sqcup U_p$ such that:*
1. *For each $i \in [p - 1]$, $U_i = \{u_i\} \cup \{v \in V(B) \setminus I : N_B(v) \cap I = \{u_i\}\}$ is a clique in $B$ of order $|U_i| \le nh - 1$, and $U_p = \{v \in V(B) \setminus I : |N_B(v) \cap I| \ge 2\}$.*
2. *Defining the non-negative deficits $d_i := (nh - 1) - |U_i| \ge 0$ and ordering the indices so that $0 \le d_1 \le d_2 \le \dots \le d_{p-1}$, we have*
   $$|U_p| \le (p - 1)E - 1 \qquad \text{and} \qquad \sum_{i=1}^{p-1} d_i = |U_p| - p \le (p - 1)E - p - 1.$$

*Proof.* Since $N = (p - 1)nh + 1 > (p - 2)nh + 1 = r(K_{p-1}, K_1 + nH)$, $B$ contains an independent set $I = \{u_1, \dots, u_{p-1}\}$. Because $\alpha(B) \le p - 1$, every vertex of $V(B) \setminus I$ has at least one neighbor in $I$, so $U_1, \dots, U_p$ partition $V(B)$. If two distinct vertices $x, y \in U_i$ ($i \in [p - 1]$) were non-adjacent, then $(I \setminus \{u_i\}) \cup \{x, y\}$ would be an independent set of size $p$ (note that $u_i$ is adjacent to every vertex of $U_i \setminus \{u_i\}$ by definition), a contradiction. Thus each $U_i$ is a clique, so $|U_i| \le \omega(B) \le nh - 1$ and $d_i \ge 0$.

Counting $e_B(I, V(B) \setminus I)$ in two ways: each vertex of $U_i \setminus \{u_i\}$ contributes $1$ edge and each vertex of $U_p$ contributes at least $2$ edges, whereas $I$ is independent and every $u_i$ has degree at most $nh + E - 1$ by Proposition 3.1. Hence
$$(p - 1)(nh - 1) + 1 + |U_p| = (N - (p - 1) - |U_p|) + 2|U_p| \le e_B(I, V(B) \setminus I) \le (p - 1)(nh + E - 1),$$
which yields $|U_p| \le (p - 1)E - 1$. Finally,
$$\sum_{i=1}^{p-1} d_i = (p - 1)(nh - 1) - (N - |U_p|) = |U_p| - p \le (p - 1)E - p - 1. \qquad \square$$

We now establish our three key structural lemmas on the cliques $U_1, \dots, U_{p-1}$.

**Lemma 3.4 (Clique-extension bound).** *Let $i \in [p - 1]$ and let $U_i' \subseteq V(B) \setminus U_i$ be any set of vertices each adjacent in $B$ to every vertex of $U_i$. Then $|U_i| + |U_i'| \le nh$ provided at least one of the following holds:*
- *(a) $n \ge d_i + 2$; or*
- *(b) $nh - d_i \ge (h - 1)(\ell - 1) + 2$.*

*Proof.* Suppose to the contrary that $|U_i| + |U_i'| \ge nh + 1$, i.e., $|U_i'| \ge nh + 1 - |U_i| = d_i + 2$. Pick a hub $w \in U_i$ (which exists since $u_i \in U_i$). Then $N_B(w)$ contains the clique $W := U_i \setminus \{w\}$ of size $|W| = nh - 2 - d_i$ and the disjoint set $U_i'$, with every edge between $U_i'$ and $W$ present in $B$.

*Under (a):* Take $d_i + 2$ vertices from $U_i'$. Since $|W| = nh - 2 - d_i = (h - 1)(d_i + 2) + (n - d_i - 2)h$ and $n - d_i - 2 \ge 0$, we can pair each of the $d_i + 2$ vertices of $U_i'$ with $h - 1$ distinct vertices of $W$ to form $d_i + 2$ vertex-disjoint copies of $K_h$ (each containing $H$), and partition the remaining $(n - d_i - 2)h$ vertices of the clique $W$ into $n - d_i - 2$ further copies of $K_h$. Together these give $nH \subseteq N_B(w)$, hence $K_1 + nH \subseteq B$, a contradiction.

*Under (b):* Greedily extract a maximum family of $t \ge 0$ vertex-disjoint copies of $H$ inside $B[U_i']$. If $t \ge n$, then $nH \subseteq U_i' \subseteq N_B(w)$, a contradiction. So assume $t \le n - 1$, and let $R' \subseteq U_i'$ be the set of $r' := |U_i'| - th$ vertices remaining in $U_i'$. Since $B[R']$ is $H$-free and $\alpha(B[R']) \le p - 1$, we have $r' \le \ell - 1$. Set $q := \min(r', n - t)$. By (b),
$$|W| = nh - 2 - d_i \ge (h - 1)(\ell - 1) \ge (h - 1)q.$$
Choose $q$ vertices of $R'$ and pair each with $h - 1$ distinct vertices of $W$ to obtain $q$ vertex-disjoint copies of $K_h$ (each containing $H$). If $q = n - t$, we already have $t + q = n$ disjoint copies of $H$ inside $N_B(w)$. If $q = r' < n - t$, then since $r' + |W| = (|U_i'| - th) + (|U_i| - 1) \ge (n - t)h$, the number of remaining vertices in the clique $W$ is
$$|W| - (h - 1)r' = (r' + |W|) - hr' \ge (n - t - r')h,$$
which yields $n - t - r'$ additional disjoint copies of $K_h$ inside $W$. In both cases $N_B(w)$ contains $nH$, giving $K_1 + nH \subseteq B$, a contradiction. $\square$

**Lemma 3.5 (Iterative common non-neighbor bound).** *Assume (IH). Fix $i \in [p - 1]$, an integer $s \in [1, p - 1]$, and an independent set $S = \{v_1, \dots, v_s\} \subseteq V(B) \setminus U_i$ such that each $v_j$ has at least one non-neighbor in $U_i$.*
- *(a) For any $r \in [1, \min(s, p - 2)]$, if $v_1, \dots, v_r$ have a common non-neighbor $w \in U_i$, then*
  $$\left| U_i \cap \bigcup_{j=1}^r N_B(v_j) \right| \le (r + 1)E - 1.$$
- *(b) If $s \le p - 2$, and either $s = 1$ or ($s \ge 2$ and $nh - d_i \ge (s + 2)E$), then $v_1, \dots, v_s$ have a common non-neighbor in $U_i$, and the set $X_i := U_i \setminus \bigcup_{j=1}^s N_B(v_j)$ satisfies*
  $$|X_i| \ge nh - d_i - (s + 1)E.$$
- *(c) If $s = p - 1$ and $nh - d_i \ge (p + 1)E$, then $v_1, \dots, v_{p-1}$ have a common non-neighbor in $U_i$ (yielding an independent set of size $p$ in $B$, a contradiction).*

*Proof.*
*(a)* Since $w \in U_i$ is non-adjacent to $v_1, \dots, v_r$, the set $J := \{v_1, \dots, v_r, w\}$ is an independent set of size $r + 1$ in $B$. Let $Z := V(B) \setminus (J \cup \bigcup_{z \in J} N_B(z))$ be the set of common non-neighbors of $J$. Then $\alpha(B[Z]) \le p - 1 - (r + 1) = p - r - 2$. Since $r \le p - 2$, we have $p - r - 1 \ge 1$, so by (IH) with $q = p - r - 1$ (note $q = 1$ gives $|Z| \le 0$ directly since $\alpha(B[Z]) = 0$), $|Z| \le (p - r - 2)nh$. Hence
$$\left| N_B(w) \cup \bigcup_{j=1}^r N_B(v_j) \right| = N - (r + 1) - |Z| \ge (r + 1)nh - r.$$
Because $U_i$ is a clique containing $w$, we have $U_i \setminus \{w\} \subseteq N_B(w)$, and since $w$ is non-adjacent to $v_1, \dots, v_r$, every vertex of $U_i \cap \bigcup_{j=1}^r N_B(v_j)$ belongs to $N_B(w) \cap \bigcup_{j=1}^r N_B(v_j)$ and is therefore counted at least twice in $d_B(w) + \sum_{j=1}^r d_B(v_j)$. By Proposition 3.1,
$$\left| U_i \cap \bigcup_{j=1}^r N_B(v_j) \right| \le d_B(w) + \sum_{j=1}^r d_B(v_j) - \left| N_B(w) \cup \bigcup_{j=1}^r N_B(v_j) \right| \le (r + 1)(nh + E - 1) - \big((r + 1)nh - r\big) = (r + 1)E - 1.$$

*(b) and (c)* By assumption, each single vertex $v_j$ has a non-neighbor in $U_i$, so part (a) with $r = 1$ gives $|U_i \cap N_B(v_j)| \le 2E - 1$. If $s = 1$, then $|X_i| = |U_i| - |U_i \cap N_B(v_1)| \ge (nh - 1 - d_i) - (2E - 1) = nh - d_i - 2E$. If $s \ge 2$, we prove by induction on $r = 1, 2, \dots, s$ that $v_1, \dots, v_r$ have a common non-neighbor in $U_i$. The base $r = 1$ holds by hypothesis. For the step $r \to r + 1$ ($1 \le r \le s - 1 \le p - 2$), part (a) gives $|U_i \cap \bigcup_{j=1}^r N_B(v_j)| \le (r + 1)E - 1$, while $|U_i \cap N_B(v_{r+1})| \le 2E - 1$. Hence the number of common non-neighbors of $v_1, \dots, v_{r+1}$ in $U_i$ is at least
$$|U_i| - \big((r + 1)E - 1\big) - (2E - 1) = nh - d_i - (r + 3)E + 1 \ge nh - d_i - (s + 2)E + 1 \ge 1.$$
When $s = p - 1$ this already yields a common non-neighbor of $v_1, \dots, v_{p-1}$ in $U_i$, proving (c). When $2 \le s \le p - 2$, applying part (a) once more at $r = s$ gives $|X_i| \ge |U_i| - ((s + 1)E - 1) = nh - d_i - (s + 1)E$, proving (b). $\square$

**Lemma 3.6 (Cross-degree bounds between cliques).** *Let $k \in [2, p - 1]$, $i \in [k]$, and $x \in U_i$.*
- *(a) (General $H$.) We have*
  $$\sum_{j \in [k] \setminus \{i\}} |N_B(x) \cap U_j| \le d_i + E + 1.$$
- *(b) (Ordinary fan $F_n = K_1 + nK_2$.) When $H = K_2$ ($h = 2$, $\ell = p$, $E = p - 2$), we have the sharper bound*
  $$\sum_{j \in [k] \setminus \{i\}} |N_B(x) \cap U_j| \le 2\left\lceil \frac{d_i}{2} \right\rceil + k - 1 \le d_i + k.$$

*Proof.*
*(a)* Since $U_i$ is a clique of order $nh - 1 - d_i$ containing $x$ and $U_1, \dots, U_k$ are pairwise disjoint, Proposition 3.1 gives
$$\sum_{j \in [k] \setminus \{i\}} |N_B(x) \cap U_j| \le d_B(x) - (|U_i| - 1) \le (nh + E - 1) - (nh - 2 - d_i) = d_i + E + 1.$$

*(b)* Let $a_j := |N_B(x) \cap U_j|$ for each $j \in [k] \setminus \{i\}$. Inside $B[N_B(x)]$, the set $U_i \setminus \{x\}$ is a clique of size $2n - 2 - d_i$, and the sets $N_B(x) \cap U_j$ ($j \in [k] \setminus \{i\}$) are pairwise disjoint cliques of sizes $a_j$, all disjoint from $U_i \setminus \{x\}$. Taking maximum matchings inside each of these cliques yields a matching in $B[N_B(x)]$ of size at least
$$\left\lfloor \frac{2n - 2 - d_i}{2} \right\rfloor + \sum_{j \in [k] \setminus \{i\}} \left\lfloor \frac{a_j}{2} \right\rfloor = n - 1 - \left\lceil \frac{d_i}{2} \right\rceil + \sum_{j \in [k] \setminus \{i\}} \left\lfloor \frac{a_j}{2} \right\rfloor.$$
Since $B$ is $F_n$-free, $B[N_B(x)]$ contains no $n$-matching, so $\sum_{j \in [k] \setminus \{i\}} \lfloor a_j / 2 \rfloor \le \lceil d_i / 2 \rceil$. Because $a_j \le 2\lfloor a_j / 2 \rfloor + 1$ for each of the $k - 1$ indices $j \in [k] \setminus \{i\}$, summing gives
$$\sum_{j \in [k] \setminus \{i\}} a_j \le 2\left\lceil \frac{d_i}{2} \right\rceil + k - 1 \le d_i + k. \qquad \square$$

---

## 4. Proof of Theorem 1 (Generalized Fans $K_1 + nH$)

*Proof of Theorem 1.* The lower bound $r(K_p, K_1 + nH) \ge (p - 1)nh + 1$ is witnessed by $(p - 1)K_{nh}$, which has $(p - 1)nh$ vertices, independence number $p - 1$, and connected components of order $nh < |V(K_1 + nH)|$.

For the upper bound, fix a graph $H$ of order $h \ge 2$ and proceed by induction on $p \ge 1$. For $p = 1$ and $p = 2$, $r(K_1, K_1 + nH) = 1$ and $r(K_2, K_1 + nH) = nh + 1$ hold for all $n \ge 1$.

Now let $p \ge 3$ and assume the theorem holds for all $1 \le q \le p - 1$. First observe that our threshold is monotone non-decreasing in $p$: since $K_{q-1} \subseteq K_q$, we have $\ell_q \le \ell_p$ for all $q \le p$.
- If $\ell_p \le h$, then $\ell_q \le h$ for all $3 \le q \le p$, so (IH) holds for every $n \ge 1$, and Proposition 3.1 immediately excludes any counterexample $B$ on $(p - 1)nh + 1$ vertices. This proves part (i).
- Now assume $\ell = \ell_p \ge h + 1$ ($E = \ell - h \ge 1$) and $n \ge F(p, H)$. Define
  $$C(q) := \min\!\big(q + 2,\ \sqrt{6(q - 1)} + 4\big) \qquad (q \ge 3).$$
  Both $q + 2$ and $\sqrt{6(q - 1)} + 4$ are strictly increasing in $q \ge 3$, so $C(q)$ is strictly increasing in $q \ge 3$. (Explicitly, $(q - 2)^2 - 6(q - 1) = (q - 5)^2 - 15$ is at most $9 - 15 = -6 < 0$ for every $3 \le q \le 8$, giving $C(q) = q + 2 < \sqrt{6(q - 1)} + 4$, whereas for every $q \ge 9$, $(q - 5)^2 - 15 \ge 16 - 15 = 1 > 0$, giving $C(q) = \sqrt{6(q - 1)} + 4 < q + 2$.) Since $\ell_q \le \ell_p$, every $q \in [3, p - 1]$ satisfies either $\ell_q \le h$ (so $r(K_q, K_1 + nH) = (q - 1)nh + 1$ by part (i)) or $\ell_q \ge h + 1$ and $F(q, H) \le F(p, H) \le n$. Thus (IH) holds for all $1 \le q \le p - 1$.

Suppose for contradiction that $B$ is a $(K_1 + nH)$-free graph on $N = (p - 1)nh + 1$ vertices with $\alpha(B) \le p - 1$. Since $n \ge F(p, H) \ge p - 1$, Propositions 3.1, 3.2, and 3.3 apply, giving cliques $U_1, \dots, U_{p-1}$ with ordered deficits $0 \le d_1 \le \dots \le d_{p-1}$ satisfying
$$\sum_{i=1}^{p-1} d_i \le (p - 1)E - p - 1. \tag{1}$$

**Case 1: $3 \le p \le 8$.**
Here $C(p) = p + 2$, so $nh \ge (p + 2)E + 2$. By (1), $(p - 1)d_1 \le (p - 1)E - p - 1$, so $d_1 \le E - 2$ (as $d_1$ is an integer and $\frac{p + 1}{p - 1} > 1$). Let $U_1' \subseteq V(B) \setminus U_1$ be the set of vertices complete to $U_1$ in $B$.
- If $h \in \{2, 3\}$, then $nh \ge (p + 2)E + 2 \ge 5E + 2 > hE \implies n \ge E \ge d_1 + 2$, so Lemma 3.4(a) gives $|U_1| + |U_1'| \le nh$.
- If $h \ge 4$, then $nh \ge \frac{3}{2}(h - 1)(\ell - 1) + 2$, and since $d_1 \le E - 2 < \ell - 1$ and $\frac{3}{2}(h - 1) - 1 \ge h - 1$ (as $h \ge 4 \implies \frac{h - 1}{2} \ge \frac{3}{2} > 1$), we have $nh - d_1 > (h - 1)(\ell - 1) + 2$, so Lemma 3.4(b) gives $|U_1| + |U_1'| \le nh$.

Hence $|V(B) \setminus (U_1 \cup U_1')| \ge (p - 2)nh + 1 = r(K_{p-1}, K_1 + nH)$, so $B - (U_1 \cup U_1')$ contains an independent set $S = \{v_1, \dots, v_{p-1}\}$ of size $p - 1$. Every $v_j \in S$ has a non-neighbor in $U_1$ (since $v_j \notin U_1 \cup U_1'$). Moreover,
$$nh - d_1 \ge (p + 2)E + 2 - (E - 2) = (p + 1)E + 4 > (p + 1)E,$$
so Lemma 3.5(c) yields a contradiction.

**Case 2: $p \ge 9$.**
Here $C(p) = \sqrt{6(p - 1)} + 4$, so $nh \ge (\sqrt{6(p - 1)} + 4)E + 2$. Set
$$x := \sqrt{6(p - 1)}, \qquad m := \lceil x \rceil.$$
Because $p \ge 9$, $(p - 2)^2 - 6(p - 1) = (p - 5)^2 - 15 \ge 1 > 0$, so $x < p - 2$ and thus $1 \le m \le p - 2$.

*Claim 4.1.* There exists $s \in \{1, 2, \dots, m\}$ such that (with $k := p - s \in [2, p - 1]$)
$$3 d_k + (s + 3)E + 2 \le nh. \tag{2}$$

*Proof of Claim 4.1.* Suppose to the contrary that $3 d_{p-s} + (s + 3)E + 2 \ge nh + 1$ for every $s \in [m]$, i.e., $3 d_{p-s} \ge nh - (s + 3)E - 1$. Summing over $s = 1, \dots, m$ and applying (1) gives
$$3\big((p - 1)E - p - 1\big) \ge 3 \sum_{s=1}^m d_{p-s} \ge m(nh - 3E - 1) - \frac{m(m + 1)}{2}E.$$
Dividing by $m$ and using $x \le m < x + 1$, we obtain
$$nh \le \left(\frac{3(p - 1)}{m} + \frac{m + 7}{2}\right)E + 1 - \frac{3(p + 1)}{m} < \left(\frac{3(p - 1)}{x} + \frac{x + 8}{2}\right)E + 1 = \big(\sqrt{6(p - 1)} + 4\big)E + 1 < nh,$$
a contradiction. This proves Claim 4.1. $\square$

Fix $s \in [m]$ and $k = p - s \in [2, p - 1]$ satisfying (2). For each $i \in [k]$, define
$$U_i' := \big\{\, v \in V(B) \setminus (U_1 \cup \dots \cup U_k) : U_i \subseteq N_B(v) \,\big\}.$$
We verify that $|U_i| + |U_i'| \le nh$ for every $i \in [k]$ (recall $d_i \le d_k$):
- If $h \in \{2, 3\}$, then (2) gives $nh \ge 3 d_k + (s + 3)E + 2 \ge 3 d_k + 6 \ge h d_k + 2h$, so $n \ge d_k + 2 \ge d_i + 2$, and Lemma 3.4(a) applies.
- If $h \ge 4$, then (2) gives $3 d_k \le nh - 6 < nh$, so $d_i \le d_k < nh/3$. Combined with $nh \ge \frac{3}{2}(h - 1)(\ell - 1) + 2$, we obtain
  $$nh - d_i > \frac{2}{3}nh \ge (h - 1)(\ell - 1) + \frac{4}{3},$$
  and since both $nh - d_i$ and $(h - 1)(\ell - 1)$ are integers, $nh - d_i \ge (h - 1)(\ell - 1) + 2$, so Lemma 3.4(b) applies.

Let $Y := \bigcup_{i=1}^k (U_i \cup U_i')$. Then $|Y| \le \sum_{i=1}^k (|U_i| + |U_i'|) \le knh$, so
$$|V(B) \setminus Y| \ge (p - 1 - k)nh + 1 = (s - 1)nh + 1 = r(K_s, K_1 + nH)$$
by (IH) (since $1 \le s \le p - 2$). Hence $B - Y$ contains an independent set $S = \{v_1, \dots, v_s\}$ of size $s$. By definition of $Y$, every $v_j \in S$ lies outside $U_i \cup U_i'$ for every $i \in [k]$, and therefore has at least one non-neighbor in each $U_i$.

For each $i \in [k]$, set $X_i := U_i \setminus \bigcup_{j=1}^s N_B(v_j)$. We verify the hypothesis of Lemma 3.5(b) when $s \ge 2$: since $nh \ge (x + 4)E + 2 > (m + 3)E + 2 \ge (s + 3)E + 2$, inequality (2) yields $3 d_i \le 3 d_k \le nh - (s + 3)E - 2$, whence
$$nh - d_i \ge \frac{2nh + (s + 3)E + 2}{3} > \frac{3(s + 3)E + 6}{3} > (s + 2)E.$$
Therefore Lemma 3.5(b) applies for every $i \in [k]$ (whether $s = 1$ or $s \ge 2$), giving
$$|X_i| \ge nh - d_i - (s + 1)E \ge nh - d_k - (s + 1)E.$$

Now let $F$ be the spanning subgraph of $B[X_1 \sqcup \dots \sqcup X_k]$ obtained by deleting all edges internal to each $X_i$ (so each $X_i$ is an independent set in $F$, and an independent set in $F$ meeting each $X_i$ in at most one vertex is also independent in $B$). By Lemma 3.6(a), every vertex $x \in X_i$ ($i \in [k]$) satisfies
$$d_F(x) \le \sum_{j \in [k] \setminus \{i\}} |N_B(x) \cap U_j| \le d_i + E + 1 \le d_k + E + 1 =: \Delta.$$
Note that $\Delta \ge 2$, and by (2), every $i \in [k]$ satisfies
$$|X_i| \ge nh - d_k - (s + 1)E \ge 2 d_k + 2E + 2 = 2\Delta = \max(1, 2\Delta).$$
By Lemma 2.1 (Haxell's Theorem), $F$ contains an independent transversal $T = \{x_1, \dots, x_k\}$ with $x_i \in X_i$. Since $T$ is independent in $B$ and every $x_i \in X_i$ is non-adjacent in $B$ to every vertex of $S$, the set $S \cup T$ is an independent set of size $s + k = p$ in $B$, contradicting $\alpha(B) \le p - 1$. This completes the proof of Theorem 1. $\square$

---

## 5. Proof of Theorem 2 (Ordinary Fans $F_n = K_1 + nK_2$)

Now specialize to $H = K_2$, where $h = 2$, $\ell_p = r(K_p, K_2) = p$, and $E = p - 2 \ge 1$ for $p \ge 3$. Under (IH) and $n \ge p - 1$, Proposition 3.3 yields ordered deficits $0 \le d_1 \le \dots \le d_{p-1}$ with
$$\sum_{i=1}^{p-1} d_i \le (p - 1)(p - 2) - p - 1 = p^2 - 4p + 1. \tag{3}$$

We first state the three sufficient contradiction conditions on a deficit sequence $(d_1, \dots, d_{p-1})$ for $p \ge 4$ and $n \ge p - 1$:

- **Condition (K1) ($k = 1$, $s = p - 1$):** $n \ge d_1 + 2$ and $2n - d_1 \ge (p + 1)(p - 2)$.
- **Condition (K2) ($k = 2$, $s = p - 2$):** $n \ge d_2 + 2$, $2n - d_2 \ge p(p - 2)$, $2n - d_1 - (p - 1)(p - 2) \ge 2$, and $2n - d_2 - (p - 1)(p - 2) \ge d_1 + 2$.
- **Condition (K3) ($k = p - s \in [3, p - 1]$, $s \in [1, p - 3]$):** There exists $s \in \{1, \dots, p - 3\}$ (with $k = p - s$) such that $n \ge d_k + 2$, (if $s \ge 2$) $2n - d_k \ge (s + 2)(p - 2)$, and
  $$2n - d_k - (s + 1)(p - 2) \ge 2\left(2\left\lceil \frac{d_k}{2} \right\rceil + k - 1\right).$$

**Lemma 5.1 (Sufficiency of Conditions (K1), (K2), (K3)).** *Let $p \ge 4$, assume (IH) for $H = K_2$, and suppose $n \ge p - 1$. If the ordered deficit sequence $(d_1, \dots, d_{p-1})$ of a counterexample $B$ satisfies any one of (K1), (K2), or (K3), then a contradiction follows.*

*Proof.*
- *Under (K1):* Define $U_1' := \{v \in V(B) \setminus U_1 : U_1 \subseteq N_B(v)\}$. Since $n \ge d_1 + 2$, Lemma 3.4(a) gives $|U_1| + |U_1'| \le 2n$, so $B - (U_1 \cup U_1')$ has at least $2(p - 2)n + 1$ vertices and hence contains an independent set $S = \{v_1, \dots, v_{p-1}\}$ by (IH). Since $2n - d_1 \ge (p + 1)(p - 2)$, Lemma 3.5(c) gives a contradiction.
- *Under (K2):* For $i \in \{1, 2\}$, define $U_i' := \{v \in V(B) \setminus (U_1 \cup U_2) : U_i \subseteq N_B(v)\}$. Since $n \ge d_2 + 2 \ge d_1 + 2$, Lemma 3.4(a) gives $|U_i| + |U_i'| \le 2n$ for $i = 1, 2$. Deleting $Y := U_1 \cup U_1' \cup U_2 \cup U_2'$ leaves at least $2(p - 3)n + 1 = r(K_{p-2}, F_n)$ vertices, so $B - Y$ contains an independent set $S = \{v_1, \dots, v_{p-2}\}$. Since $2n - d_1 \ge 2n - d_2 \ge p(p - 2)$ (note $s = p - 2 \ge 2$ as $p \ge 4$), Lemma 3.5(b) yields $X_i := U_i \setminus \bigcup_{j=1}^{p-2} N_B(v_j)$ with
  $$|X_1| \ge 2n - d_1 - (p - 1)(p - 2) \ge 2, \qquad |X_2| \ge 2n - d_2 - (p - 1)(p - 2) \ge d_1 + 2.$$
  If there exists a non-edge between $X_1$ and $X_2$ in $B$, its endpoints together with $S$ form an independent set of size $p$, a contradiction. Otherwise, every vertex of $X_1$ is adjacent in $B$ to every vertex of $X_2$. Fix $x \in X_1$. Inside $N_B(x)$, we have the clique $W := U_1 \setminus \{x\}$ (of size $2n - 2 - d_1$) and the disjoint clique $X_2$ (of size $|X_2| \ge d_1 + 2$), and since $|X_1| \ge 2$, at least one vertex $y \in X_1 \setminus \{x\} \subseteq W$ is complete to $X_2$.
  - If $2n - 2 - d_1$ and $|X_2|$ are not both odd, then taking maximum matchings separately inside the cliques $W$ and $X_2$ gives a matching of size
    $$\left\lfloor \frac{2n - 2 - d_1}{2} \right\rfloor + \left\lfloor \frac{|X_2|}{2} \right\rfloor \ge \frac{2n - 2 - d_1 + |X_2| - 1}{2} \ge \frac{2n - 1}{2},$$
    which, being an integer, is at least $n$.
  - If both $2n - 2 - d_1$ and $|X_2|$ are odd, match $y \in W$ with any vertex $z \in X_2$; the remaining cliques $W \setminus \{y\}$ and $X_2 \setminus \{z\}$ both have even sizes, giving a matching of size
    $$1 + \frac{2n - 3 - d_1}{2} + \frac{|X_2| - 1}{2} = n - 1 + \frac{|X_2| - d_1}{2} \ge n.$$
  In both cases $B[N_B(x)]$ contains an $n$-matching, yielding $F_n \subseteq B$, a contradiction.
- *Under (K3):* Fix $s \in [1, p - 3]$ and $k = p - s \ge 3$ satisfying (K3). Define $U_i' := \{v \in V(B) \setminus (U_1 \cup \dots \cup U_k) : U_i \subseteq N_B(v)\}$ for $i \in [k]$. Since $n \ge d_k + 2 \ge d_i + 2$, Lemma 3.4(a) gives $|U_i| + |U_i'| \le 2n$, so deleting $Y := \bigcup_{i=1}^k (U_i \cup U_i')$ leaves at least $2(s - 1)n + 1 = r(K_s, F_n)$ vertices and hence an independent set $S = \{v_1, \dots, v_s\}$ in $B - Y$. For each $i \in [k]$, since $d_i \le d_k$, Lemma 3.5(b) yields $X_i := U_i \setminus \bigcup_{j=1}^s N_B(v_j)$ with
  $$|X_i| \ge 2n - d_i - (s + 1)(p - 2) \ge 2n - d_k - (s + 1)(p - 2).$$
  Let $F$ be the cross-edge subgraph of $B[X_1 \sqcup \dots \sqcup X_k]$. By Lemma 3.6(b), $\Delta(F) \le 2\lceil d_k / 2 \rceil + k - 1 =: \Delta$ (and $\Delta \ge k - 1 \ge 2$). By (K3), $|X_i| \ge 2\Delta$ for every $i \in [k]$, so Lemma 2.1 produces an independent transversal $T$ of size $k$, and $S \cup T$ is an independent set of size $p$ in $B$, a contradiction. $\square$

*Proof of Theorem 2.* The lower bound $r(K_p, F_n) \ge 2(p - 1)n + 1$ is witnessed by $(p - 1)K_{2n}$. For $p = 3$ and any $n \ge 2$, (IH) holds trivially from $p = 1, 2$, and Proposition 3.3 gives $0 \le d_1 + d_2 \le 3^2 - 12 + 1 = -2$, an immediate contradiction; thus $r(K_3, F_n) = 4n + 1$ for all $n \ge 2$.

We first verify that for every $p \ge 4$ and $n \ge (p^2 - p - 2)/2$, Condition (K2) always holds (reproducing Theorem 1.4 of [ZC26] inside our framework). From (3), $(p - 1)d_1 \le p^2 - 4p + 1 = (p - 1)(p - 3) - 2$, so $d_1 \le p - 4$; and $(p - 2)d_2 \le \sum_{i=2}^{p-1} d_i \le p^2 - 4p + 1 = (p - 2)^2 - 3$, so $d_2 \le p - 3$. Hence $d_1 + d_2 \le 2p - 7$. Explicitly:
- $2n - d_2 \ge (p^2 - p - 2) - (p - 3) = p^2 - 2p + 1 > p(p - 2)$;
- $2n - d_1 - (p - 1)(p - 2) \ge (p^2 - p - 2) - (p - 4) - (p^2 - 3p + 2) = p \ge 4 > 2$;
- $2n - d_2 - (p - 1)(p - 2) - d_1 \ge (p^2 - p - 2) - (p^2 - 3p + 2) - (2p - 7) = 3 \ge 2$;
- $n \ge (p^2 - p - 2)/2 \ge p - 1 = (p - 3) + 2 \ge d_2 + 2$ for all $p \ge 4$ (at $p = 4$, $(16 - 4 - 2)/2 = 5 \ge 3$).
Thus Condition (K2) holds for all $p \ge 4$ and $n \ge (p^2 - p - 2)/2$.

Next we prove that for every $p \ge 8$ and $n \ge \sqrt{3/2}\,p^{3/2} + 2p$ (so $2n \ge \sqrt{6}\,p^{3/2} + 4p$), Condition (K3) always holds. Set $a := p - 4 \ge 4$ and $m := \lceil \sqrt{6a} \rceil$. Observe that for $p \ge 8$,
$$(p - 3)^2 - 6(p - 4) = p^2 - 12p + 33 = (p - 6)^2 - 3,$$
which is strictly positive for $p \ge 8$ (at $p = 8$, $5^2 - 24 = 1 > 0$), so $\sqrt{6a} < p - 3$, whence $1 \le m \le p - 3$.

Suppose for contradiction that for every $s \in \{1, \dots, m\}$, with $k = p - s \ge 3$, we have
$$3 d_{p-s} + s(p - 4) + 3p - 2 \ge 2n + 1,$$
i.e., $3 d_{p-s} \ge 2n - sa - 3p + 3$. Summing over $s = 1, \dots, m$ and applying (3) (noting $p^2 - 4p + 1 = a^2 + 4a + 1$):
$$3(a^2 + 4a + 1) \ge 3 \sum_{s=1}^m d_{p-s} \ge m(2n - 3p + 3) - a\frac{m(m + 1)}{2}.$$
Dividing by $m$ and using $\sqrt{6a} \le m < \sqrt{6a} + 1$, we obtain
$$2n \le \frac{3(a^2 + 4a + 1)}{m} + \frac{a(m + 1)}{2} + 3p - 3 < \frac{3a^2 + 12a + 3}{\sqrt{6a}} + \frac{a(\sqrt{6a} + 2)}{2} + 3p - 3 = \sqrt{6}\,a^{3/2} + 2\sqrt{6}\,\sqrt{a} + \frac{3}{\sqrt{6a}} + 4p - 7.$$
Now use the elementary algebraic identity
$$p^3 - \big(a^{3/2} + 6\sqrt{a}\big)^2 = (a + 4)^3 - (a^3 + 12a^2 + 36a) = 12a + 64 > 0,$$
which implies $p^{3/2} > a^{3/2} + 6\sqrt{a}$, and hence $\sqrt{6}\,a^{3/2} + 2\sqrt{6}\,\sqrt{a} < \sqrt{6}\,p^{3/2} - 4\sqrt{6}\,\sqrt{a}$. Since $a \ge 4$, we have $4\sqrt{6}\,\sqrt{a} \ge 8\sqrt{6} > 19$ and $3/\sqrt{6a} \le 3/\sqrt{24} < 1$, giving
$$2n < \sqrt{6}\,p^{3/2} + 4p - 25 < \sqrt{6}\,p^{3/2} + 4p \le 2n,$$
a contradiction.

Therefore, there exists $s \in [m] \subseteq [1, p - 3]$ (with $k = p - s \ge 3$) such that $3 d_k + s(p - 4) + 3p - 2 \le 2n$. We verify all three clauses of Condition (K3) for this $s$:
1. $2n \ge 3 d_k + s(p - 4) + 3p - 2 \ge 2 d_k + 4$, so $n \ge d_k + 2$.
2. Since $2\lceil d_k / 2 \rceil + k - 1 \le d_k + k = d_k + p - s$, we have
   $$d_k + (s + 1)(p - 2) + 2\left(2\left\lceil \frac{d_k}{2} \right\rceil + k - 1\right) \le 3 d_k + (s + 1)(p - 2) + 2(p - s) = 3 d_k + s(p - 4) + 3p - 2 \le 2n.$$
3. If $s \ge 2$, then $3 d_k \le 2n - s(p - 4) - 3p + 2$ gives $2n - d_k \ge \frac{4n + s(p - 4) + 3p - 2}{3}$. Since $s \le m < \sqrt{6(p - 4)} + 1 < \sqrt{6p} + 1$,
   $$2n \ge \sqrt{6}\,p^{3/2} + 4p > (\sqrt{6p} + 1)(p - 1) + \frac{3p - 10}{2} > s(p - 1) + \frac{3p - 10}{2},$$
   whence $4n + s(p - 4) + 3p - 2 > 3(s + 2)(p - 2)$, i.e., $2n - d_k > (s + 2)(p - 2)$.

Thus Condition (K3) holds.

*Proof of (a):* Let $g(p) := \min\big\{\frac{p^2 - p - 2}{2},\ \sqrt{\frac{3}{2}}\,p^{3/2} + 2p\big\}$. Since both arguments are strictly increasing for $p \ge 3$, $g(p)$ is strictly increasing for $p \ge 3$. For $p = 3$, $g(3) = 2$ and we proved $r(K_3, F_n) = 4n + 1$ for $n \ge 2$. For $p \ge 4$ and $n \ge g(p)$, induction on $p$ gives (IH), and either $n \ge (p^2 - p - 2)/2$ (so (K2) holds) or $p \ge 8$ and $n \ge \sqrt{3/2}\,p^{3/2} + 2p$ (note that for $p \le 14$, $\frac{p^2 - p - 2}{2} < \sqrt{\frac{3}{2}}\,p^{3/2} + 2p$, so the second branch only activates at $p \ge 15 > 8$, where (K3) holds). By Lemma 5.1, no counterexample $B$ exists.

*Proof of (b):* Observe first that for any fixed $p \ge 4$ and fixed sequence $(d_1, \dots, d_{p-1})$, every inequality in Conditions (K1), (K2), and (K3) is monotone increasing in $n$ (with $n$ or $2n$ on the left-hand side and no $n$ on the right-hand side). Consequently, if no valid deficit sequence satisfying (3) defeats all three conditions at $n = \tilde{n}(p)$, then none defeats all three at any integer $n \ge \tilde{n}(p)$.

By construction, $n^*(p)$ is non-decreasing in $p \ge 3$, with $n^*(3) = 2$. By induction on $p$, for any $p \ge 4$ and $n \ge n^*(p)$, we have $n \ge n^*(q)$ for all $3 \le q \le p - 1$, so (IH) holds; since $n \ge \tilde{n}(p)$, every deficit sequence $(d_1, \dots, d_{p-1})$ satisfying (3) satisfies at least one of (K1), (K2), or (K3), so Lemma 5.1 excludes any counterexample $B$.

Because our proofs above show that $\tilde{n}(p) \le \min\big\{\frac{p^2 - p - 2}{2},\ \lceil \sqrt{3/2}\,p^{3/2} + 2p \rceil\big\}$ for all $p \ge 4$ (and the right-hand side is non-decreasing in $p$), induction immediately gives $n^*(p) \le \min\big\{\frac{p^2 - p - 2}{2},\ \lceil \sqrt{3/2}\,p^{3/2} + 2p \rceil\big\}$ for all $p \ge 3$. For every $p \ge 15$, the polynomial identity
$$(p^2 - 5p - 4)^2 - 6p^3 = p^4 - 16p^3 + 17p^2 + 40p + 16 = p^2(p - 15)(p - 1) + 2p^2 + 40p + 16 > 0$$
together with $p^2 - 5p - 4 > 0$ implies $p^2 - 5p - 4 > \sqrt{6}\,p^{3/2}$, i.e., $\frac{p^2 - p - 2}{2} - 1 > \sqrt{\frac{3}{2}}\,p^{3/2} + 2p$, and therefore $\lceil \sqrt{3/2}\,p^{3/2} + 2p \rceil \le \frac{p^2 - p - 2}{2} - 1 < \frac{p^2 - p - 2}{2}$ for all $p \ge 15$. Hence $n^*(p) < (p^2 - p - 2)/2$ for all $p \ge 15$. For $7 \le p \le 14$, exact integer evaluation of $\tilde{n}(p)$ (verified exhaustively in `src/verify_fans.py`) yields:
- $p = 7$: $n^*(7) = 19 < 20$;
- $p = 8$: $n^*(8) = 25 < 27$;
- $p = 9$: $n^*(9) = 32 < 35$;
- $p = 10$: $n^*(10) = 37 < 44$;
- $p = 11$: $n^*(11) = 45 < 54$;
- $p = 12$: $n^*(12) = 52 < 65$;
- $p = 13$: $n^*(13) = 60 < 77$;
- $p = 14$: $n^*(14) = 68 < 90$.

To illustrate the finite verification at $p = 7$, $n = 19$ ($2n = 38$, deficit budget $7^2 - 28 + 1 = 22$): suppose $0 \le d_1 \le \dots \le d_6$ with $\sum_{i=1}^6 d_i \le 22$ defeats (K2) and (K3).
- Defeating (K2) ($2n = 38$, $p(p - 2) = 35$, $(p - 1)(p - 2) = 30$) requires violating at least one of $d_2 \le 17$, $38 - d_2 \ge 35$ (i.e., $d_2 \le 3$), $38 - d_1 - 30 \ge 2$ (i.e., $d_1 \le 6$), or $38 - d_2 - 30 \ge d_1 + 2$ (i.e., $d_1 + d_2 \le 6$). Since $d_1 \le d_2$, every one of these four violations forces $d_2 \ge 4$, and therefore $d_3 \ge d_2 \ge 4$.
- Defeating (K3) at $s = 1$ ($k = 6$): violating $n \ge d_6 + 2$ forces $d_6 \ge 18$, while violating the Haxell clause gives $d_6 + 2(5) + 2(2\lceil d_6/2 \rceil + 5) > 38 \implies d_6 + 4\lceil d_6/2 \rceil \ge 19 \implies d_6 \ge 7$ (since $d_6 = 6$ gives $6 + 12 = 18 < 19$).
- Defeating (K3) at $s = 2$ ($k = 5$): violating $n \ge d_5 + 2$ or $38 - d_5 \ge 20$ forces $d_5 \ge 18$ or $d_5 \ge 19$, while violating the Haxell clause gives $d_5 + 3(5) + 2(2\lceil d_5/2 \rceil + 4) > 38 \implies d_5 + 4\lceil d_5/2 \rceil \ge 16 \implies d_5 \ge 5$ (since $d_5 = 4$ gives $4 + 8 = 12 < 16$).
- Defeating (K3) at $s = 3$ ($k = 4$): violating $n \ge d_4 + 2$ or $38 - d_4 \ge 25$ forces $d_4 \ge 18$ or $d_4 \ge 14$, while violating the Haxell clause gives $d_4 + 4(5) + 2(2\lceil d_4/2 \rceil + 3) > 38 \implies d_4 + 4\lceil d_4/2 \rceil \ge 13 \implies d_4 \ge 5$ (since $d_4 = 4$ gives $4 + 8 = 12 < 13$).
Summing gives $\sum_{i=1}^6 d_i = d_1 + d_2 + d_3 + d_4 + d_5 + d_6 \ge 0 + 4 + 4 + 5 + 5 + 7 = 25 > 22$, a contradiction. Hence $\tilde{n}(7) \le 19$ (and $(d_1, \dots, d_6) = (2, 3, 3, 3, 5, 6)$ has sum $22$ and defeats (K1), (K2), (K3) at $n = 18$, so $n^*(7) = 19$). $\square$

---

## 6. Proof of Corollary 3 (Disjoint Unions $t(K_1 + nH)$)

*Proof of Corollary 3.* For the lower bound, consider the disjoint union $B_0 := K_{(nh + 1)t - 1} \cup (p - 2)K_{nh}$. It has order $((nh + 1)t - 1) + (p - 2)nh = nh(p + t - 2) + t - 1$ and independence number $1 + (p - 2) = p - 1$. Since $K_1 + nH$ is connected of order $nh + 1$, none of the $p - 2$ components of order $nh$ contains a copy of $K_1 + nH$, and the single component of order $(nh + 1)t - 1$ can contain at most $t - 1$ vertex-disjoint copies of $K_1 + nH$. Thus $r(K_p, t(K_1 + nH)) \ge nh(p + t - 2) + t$.

For the upper bound, we induct on $t \ge 1$. The base case $t = 1$ is Theorem 1. For $t \ge 2$, let $B$ be a graph of order $nh(p + t - 2) + t$ with $\alpha(B) \le p - 1$. Since $nh(p + t - 2) + t > (p - 1)nh + 1$, Theorem 1 guarantees a copy $F$ of $K_1 + nH$ in $B$. Deleting the $nh + 1$ vertices of $F$ leaves a graph $B - V(F)$ of order $nh(p + (t - 1) - 2) + (t - 1)$ with $\alpha(B - V(F)) \le p - 1$, which by the induction hypothesis contains $(t - 1)(K_1 + nH)$. Together with $F$, we obtain $t(K_1 + nH) \subseteq B$. $\square$

---

## 7. Computational Verification

The companion script `src/verify_fans.py` (invoked by `./verify.sh`, using exact integer arithmetic with zero floating-point operations and `check()` routines active under `python3 -O`) performs four independent verification passes:

1. **Pass 1 (Theorem 1 algebraic inequalities):** Verifies via exact integer squaring (no floating-point arithmetic) that for every $p \in [3, 5000]$, $C(p) = \min(p + 2, \sqrt{6(p - 1)} + 4)$ is strictly increasing, $C(p) = p + 2$ for $3 \le p \le 8$ and $C(p) = \sqrt{6(p - 1)} + 4$ for $p \ge 9$, $1 \le m = \lceil \sqrt{6(p - 1)} \rceil \le p - 2$ for all $p \ge 9$, the Claim 4.1 slope bound and Lemma 3.5(b) margin hold strictly, and the Lemma 3.4(a)/(b) inequalities hold for $h \in \{2, 3\}$ and $h \in [4, 50]$.
2. **Pass 2 (Theorem 2(a) closed-form inequalities):** Verifies via exact integer squaring for every $p \in [3, 5000]$ that $g(p) = \min(\frac{p^2 - p - 2}{2}, \sqrt{3/2}\,p^{3/2} + 2p)$ is strictly increasing, $1 \le m = \lceil \sqrt{6(p - 4)} \rceil \le p - 3$ for all $p \ge 8$, the zero-calculus identity $p^3 - ((p - 4)^{3/2} + 6\sqrt{p - 4})^2 = 12(p - 4) + 64$ and the Condition (K2)/(K3) inequalities hold, and $(p^2 - 5p - 4)^2 - 6p^3 > 0$ (implying $\lceil \sqrt{3/2}\,p^{3/2} + 2p \rceil < (p^2 - p - 2)/2$) for all $p \in [15, 5000]$.
3. **Pass 3 (Theorem 2(b) exact minimax $n^*(p)$):** Computes $\tilde{n}(p)$ and $n^*(p)$ exactly for every $p \in [3, 100]$ (cross-checked against an independent unoptimized brute-force double loop for $p \in [4, 15]$), confirms every value in the Section 1 table, checks every step of the explicit $p = 7, n = 19$ hand calculation ($d_2 \ge 4$, $d_4 \ge 5$, $d_5 \ge 5$, $d_6 \ge 7$, sum $25 > 22$) plus the $n = 18$ tightness witness $(2, 3, 3, 3, 5, 6)$, and verifies $n^*(p) < (p^2 - p - 2)/2$ for every $p \in [7, 100]$.
4. **Pass 4 (Constructive structure checks & Lemma 2.1 algorithm validation):** Performs structure checks on the lower-bound disjoint-clique constructions $(p - 1)K_{nh}$ and $K_{(nh+1)t-1} \cup (p - 2)K_{nh}$ across $432$ parameter tuples (verifying total vertex count, clique-component count $p - 1$, and component-order obstruction), and directly executes the lexicographic-chain augmentation algorithm of Lemma 2.1 on both structured adversarial graphs (disjoint $K_{\Delta,\Delta}$ blocks at the tight $|X_i| = 2\Delta$ threshold) and $60$ random graphs with $|X_i| = 2\Delta$, verifying an independent transversal in every trial.

---

## References

- **[BE83]** S. A. Burr and P. Erdős, *Generalizations of a Ramsey-theoretic result of Chvátal*, J. Graph Theory **7** (1983), 39–51.
- **[CL25]** F. Chung and Q. Lin, *Fan-complete Ramsey numbers*, Adv. Appl. Math. **171** (2025), 102939 (preprint `arXiv:2208.05829`).
- **[Hax01]** P. E. Haxell, *A note on vertex list colouring*, Combin. Probab. Comput. **10** (2001), 345–347.
- **[KOS19]** S. Kadota, T. Onozuka, and Y. Suzuki, *The graph Ramsey number $R(F_\ell, K_6)$*, Discrete Math. **342** (4) (2019), 1028–1037.
- **[LR96]** Y. Li and C. C. Rousseau, *Fan-complete graph Ramsey numbers*, J. Graph Theory **23** (1996), 413–420.
- **[NR09]** V. Nikiforov and C. C. Rousseau, *Ramsey goodness and beyond*, Combinatorica **29** (2009), 227–262.
- **[Rad26]** S. P. Radziszowski, *Small Ramsey Numbers*, Electron. J. Combin., Dynamic Survey **DS1**, revision #18 (April 24, 2026).
- **[SBB05]** Surahmat, E. T. Baskoro, and H. J. Broersma, *The Ramsey numbers of fans versus $K_4$*, Bull. Inst. Combin. Appl. **43** (2005), 96–102.
- **[WQ22]** M. Wang and J. Qian, *Ramsey numbers for complete graphs versus generalized fans*, Graphs Combin. **38** (2022), 186.
- **[ZC14]** Y. Zhang and Y. Chen, *The Ramsey numbers of fans versus a complete graph of order five*, Electron. J. Graph Theory Appl. **2** (1) (2014), 66–69.
- **[ZC26]** Y. Zhang and Y. Chen, *Ramsey goodness of fans*, Discrete Math. **349** (2) (2026), 114771 (preprint `arXiv:2310.13204`).
