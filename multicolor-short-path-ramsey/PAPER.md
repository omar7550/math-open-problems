# Exact Multicolor Ramsey Numbers of $P_6$ and General Short Paths $P_t$ for Large Number of Colors

## Abstract

Let $P_t$ denote the path on $t$ vertices (length $t - 1$), and let $R_r(P_t)$ be the $r$-color Ramsey number of $P_t$. While exact formulas for $R_r(P_t)$ across all $r$ were previously known only for $t \in \{3, 4, 5\}$, we establish exact asymptotic determinations of $R_r(P_6)$ across all five residue classes modulo $5$ (explicit for all but finitely many $r \equiv 1, 2 \pmod 5$, asymptotic for $r \equiv 0, 3 \pmod 5$, and on a natural-density-$1$ subset of $r \equiv 4 \pmod 5$ unconditionally, with full asymptotic closure conditional on Keevash's preprint `arXiv:1802.05900v1`), together with exact asymptotic determinations for general fixed paths $P_t$ ($t \ge 5$). Throughout, we cleanly separate results that depend only on published theorems in design theory from those that invoke Keevash's resolvable hypergraph decomposition preprint (`arXiv:1802.05900v1`).

First, using Kopylov's theorem (1977) via a three-line universal-vertex reduction, we prove that for every $t \ge 5$ ($k := t - 1 \ge 4$) and every $a \ge 1$, the graph $aK_k \sqcup K_1$ is the *unique* extremal $P_t$-free graph on $n = ak + 1$ vertices—uniformly for both even and odd $t$, despite non-uniqueness of extremal graphs for even $t$ at other residues modulo $k$. This yields the universal sharp upper bound $R_r(P_t) \le (t - 2)r$ for all $r \ge t - 2$ with $r \equiv -1 \pmod{t - 1}$. Alongside an exact Faudree–Schelp edge-defect identity, this also establishes $R_r(P_8) \le 6r - 1$ for every $r \ge 1$ with $r \equiv 2, 3 \pmod 7$ (strictly below $(t - 2)r$ with exact edge margin $+1$).

Second, for $P_6$, using only published design-theory theorems (Ray-Chaudhuri–Wilson, Abel–Ge–Greig–Zhu, Abel, Chan–Dukes–Lamken–Ling, Chowla–Erdős–Straus, MacNeish), we prove:
- $R_r(P_6) = 4r + 2$ for all $r \equiv 1 \pmod 5$, $r \notin \{11, 86, 116, 161\}$ (immediate from known $\mathrm{RB}(5, 4r + 1)$ and Erdős–Gallai, recorded for completeness);
- $R_r(P_6) = 4r$ for all $r \equiv 2 \pmod 5$, $r \notin \{12, 87, 117, 162\}$;
- $R_r(P_6) = 4r + 1$ for all sufficiently large $r \equiv 0 \pmod 5$;
- $R_r(P_6) = 4r$ for all sufficiently large $r \equiv 3 \pmod 5$;
- $R_r(P_6) = 4r$ for a natural-density-$1$ subset of $r \equiv 4 \pmod 5$ omitting at most $O(\log N)$ integers $r \le N$ (including all sufficiently large $r$ with $3 \mid (4r - 1)$ or $7 \mid (4r - 1)$, and explicitly every $r = (7 \cdot 5^s + 1)/4$ for $s \ge 1$);
- the explicit exact small values $R_6(P_6) = 26$, $R_7(P_6) = 28$, and $R_9(P_6) = 36$.

Conditional on Theorem 7.9 of Keevash (`arXiv:1802.05900v1`), the remaining $O(\log N)$ values in $r \equiv 4 \pmod 5$ are closed completely, giving $R_r(P_6) = 4r + 1$ ($r \equiv 0$), $4r + 2$ ($r \equiv 1$), and $4r$ ($r \equiv 2, 3, 4 \pmod 5$) for *all* sufficiently large $r$.

Third, for every fixed $t \ge 5$ ($k = t - 1 \ge 4$) and all sufficiently large $r$, we prove unconditionally that $R_r(P_t) = (k - 1)r + 1$ for $r \equiv 0 \pmod k$, $R_r(P_t) = (k - 1)r$ for $r \equiv -1 \pmod k$ whenever $(k - 2) \mid ((k - 1)r - 1)$ (and for *all* sufficiently large $r \equiv -1 \pmod k$ assuming Keevash Theorem 7.9, via parity-adapted $(k - 3)$-regular leaves), and the exact sub-$(t - 2)r$ formula $R_r(P_8) = 6r - 1$ for all sufficiently large $r \equiv 2 \pmod 7$ together with the explicit affine-space family $r = (7^d - 1)/6 + 1$ ($d \ge 2$), beginning with $R_9(P_8) = 53$. Finally, we prove a small-case obstruction showing that four $K_5$-factors cover at most $102 < 105$ edges of $K_{15}$.

---

## 1. Introduction and Main Results

**Notation and conventions.** All graphs are finite and simple. Throughout this paper, **$P_t$ denotes the path on $t$ vertices** (length $t - 1$), following Radziszowski's Dynamic Survey DS1 (`[Rad26]`, §6.4.2) and Liu–Mohar–Shi (`[LMS21]`). We write $K_n$, $\overline{K}_n$, and $C_n$ for the complete, empty, and cycle graphs on $n$ vertices, $G \sqcup H$ for the vertex-disjoint union of $G$ and $H$, $aG$ for $a$ vertex-disjoint copies of $G$, and $G \vee H$ for the graph join of $G$ and $H$. For an integer $r \ge 1$, the multicolor Ramsey number $R_r(P_t)$ is the smallest positive integer $n$ such that every $r$-edge-coloring of $K_n$ contains a monochromatic copy of $P_t$. Whenever $t \ge 5$, we write $k := t - 1 \ge 4$.

In the regime of fixed path order $t$ and growing number of colors $r$, exact determinations of $R_r(P_t)$ across all $r$ have previously been completed only for $t \le 5$:
- $R_r(P_3) = r + 1 + (r \bmod 2)$ (from the chromatic index of $K_n$; `[Irv74]`);
- $R_r(P_4) = 2r + 2$ for $r \equiv 1 \pmod 3$, $2r + 1$ for $r \equiv 0, 2 \pmod 3$ ($r \neq 3$), and $R_3(P_4) = 6$ (`[Irv74]`, `[Wall81]`, `[Lind83]`, `[Bier86]`);
- $R_r(P_5) = 3r + 1$ for $r \equiv 0 \pmod 4$ ($r \neq 4$), $3r + 2$ for $r \equiv 1 \pmod 4$, $3r$ for $r \equiv 2, 3 \pmod 4$ (with $R_3(P_5) = 9$ due to Yang and Rowlinson `[YR92]`, and $R_4(P_5) = 11$ together with all $r \ge 5$ established by Liu, Mohar, and Shi `[LMS21]`).

For $t \ge 6$, no general formula for $R_r(P_t)$ across all residue classes modulo $t - 1$ has been established. One obstacle for even $t \ge 6$ is that—unlike odd $t$, where Faudree and Schelp (`[FS75]`) proved that $q K_{t-1} \sqcup K_s$ is the unique extremal $P_t$-free graph for every $n = q(t - 1) + s$—even $t$ admits additional extremal $P_t$-free graphs at certain residues $s \bmod (t - 1)$, complicating the tie-breaking argument at $r \equiv -1 \pmod{t - 1}$. A second obstacle is the absence of a uniform family of designs matching the exact degree-divisibility conditions across all five residues of $r \bmod 5$ (and all residues of $r \bmod (t - 1)$).

We resolve these obstacles in four main theorems and a small-case obstruction proposition.

### Theorem 1.1 (Universal Upper Bounds and Extremal Uniqueness at $n = ak + 1$)

Let $t \ge 5$ and $k := t - 1 \ge 4$.
1. **(Extremal uniqueness at $n = ak + 1$.)** For every integer $a \ge 1$, the graph $a K_k \sqcup K_1$ is the **unique** $P_t$-free graph on $n = ak + 1$ vertices with $\operatorname{ex}(ak + 1, P_t) = a\binom{k}{2}$ edges.
2. **(Exact Faudree–Schelp edge-defect identity.)** For every $r \ge 1$ and $c \in \mathbb{Z}$ with $n := (k - 1)r - c \ge 1$, writing $s := n \bmod k \in \{0, 1, \dots, k - 1\}$, we have
   $$\binom{n}{2} - r \cdot \operatorname{ex}(n, P_t) = \frac{r}{2}\Big(s(k - s) - (k - 1)(c + 1)\Big) + \frac{c(c + 1)}{2}.$$
3. **(Universal residue upper bounds.)**
   - For every $r \ge 1$: $R_r(P_t) \le (k - 1)r + 2$ if $r \equiv 1 \pmod k$; $R_r(P_t) \le (k - 1)r + 1$ if $r \equiv 0 \pmod k$; and $R_r(P_t) \le (k - 1)r$ if $2 \le (r \bmod k) \le k - 2$;
   - For every $r \ge k - 1$: $R_r(P_t) \le (k - 1)r$ if $r \equiv -1 \pmod k$ (by Part 1 and degree divisibility modulo $k - 1$);
   - More generally, $R_r(P_t) \le (k - 1)r - c$ whenever $s(k - s) > (k - 1)(c + 1)$ (for all sufficiently large $r$), or $s(k - s) = (k - 1)(c + 1)$ and $c \ge 1$ (for *every* $r \ge 1$ with $(k - 1)r - c \ge 1$). In particular, **$R_r(P_8) \le 6r - 1$ for every $r \ge 1$ with $r \equiv 2$ or $3 \pmod 7$**.

### Theorem 1.2 (Exact Values of $R_r(P_6)$ — Unconditional, Published Design Theory Only)

Relying exclusively on published theorems in design theory (`[RCW73]`, `[CZ87]`, `[ZCD87]`, `[ZDZ91]`, `[AG97]`, `[AGGZ01]`, `[Abe07]`, `[CDLL13]`, `[CES60]`, `[Mac22]`) together with Theorem 1.1:
1. *(Known $\mathrm{RB}(5, 4r + 1)$ baseline, credited for completeness.)* For every $r \equiv 1 \pmod 5$ with $r \notin \{11, 86, 116, 161\}$, $R_r(P_6) = 4r + 2$.
2. *(All $r \equiv 2 \pmod 5$, explicit.)* For every $r \equiv 2 \pmod 5$ with $r \notin \{12, 87, 117, 162\}$, $R_r(P_6) = 4r$.
3. *(All sufficiently large $r \equiv 0 \pmod 5$.)* There exists $r_0^{(0)}$ such that $R_r(P_6) = 4r + 1$ for all $r \ge r_0^{(0)}$ with $r \equiv 0 \pmod 5$.
4. *(All sufficiently large $r \equiv 3 \pmod 5$.)* There exists $r_0^{(3)}$ such that $R_r(P_6) = 4r$ for all $r \ge r_0^{(3)}$ with $r \equiv 3 \pmod 5$.
5. *(Density-$1$ coverage of $r \equiv 4 \pmod 5$.)* Write $4r - 1 = 5^s b$ with $s \ge 1$ and $5 \nmid b$. There exists a threshold $b_0$ such that $R_r(P_6) = 4r$ for every sufficiently large $r \equiv 4 \pmod 5$ satisfying any of: (a) $b \ge b_0$, (b) $3 \mid b$, or (c) $7 \mid b$. Consequently, the set of uncovered integers $r \le N$ with $r \equiv 4 \pmod 5$ has cardinality $O(\log N)$ (natural density $0$ inside $r \equiv 4 \pmod 5$). Moreover, for $b = 7$ the formula holds explicitly for *every* $s \ge 1$: $R_{(7 \cdot 5^s + 1)/4}(P_6) = 7 \cdot 5^s + 1$.
6. *(Explicit small exact values.)* $R_6(P_6) = 26$, $R_7(P_6) = 28$, and $R_9(P_6) = 36$.

### Theorem 1.3 (Complete Determination of $R_r(P_6)$ for All Large $r$, Conditional on `[Kee18]`)

Assuming Theorem 7.9 of Keevash (`[Kee18]`, preprint `arXiv:1802.05900v1`), there exists $r_0$ such that for **every** integer $r \ge r_0$,
$$R_r(P_6) = \begin{cases} 4r + 1 & \text{if } r \equiv 0 \pmod 5, \\ 4r + 2 & \text{if } r \equiv 1 \pmod 5, \\ 4r & \text{if } r \equiv 2, 3, 4 \pmod 5. \end{cases}$$

### Theorem 1.4 (Exact Multicolor Ramsey Numbers of General Paths $P_t$, $t \ge 5$)

Let $t \ge 5$ and $k := t - 1 \ge 4$.
1. *(Known `[RCW73]` baseline.)* For all sufficiently large $r \equiv 1 \pmod k$, $R_r(P_t) = (k - 1)r + 2$.
2. *(Unconditional, via `[CDLL13]`.)* For all sufficiently large $r \equiv 0 \pmod k$, $R_r(P_t) = (k - 1)r + 1$.
3. *(Unconditional congruence family + full closure via `[Kee18]`.)* For all sufficiently large $r \equiv -1 \pmod k$:
   - Unconditionally (via `[CDLL13]`), $R_r(P_t) = (k - 1)r$ whenever $(k - 2) \mid ((k - 1)r - 1)$, i.e., $r \equiv 1 \pmod{k - 2}$ and $r \equiv -1 \pmod k$ (always a nonempty congruence class modulo $\operatorname{lcm}(k, k - 2)$ since $\gcd(k, k - 2) \in \{1, 2\}$ divides $2$).
   - Assuming Theorem 7.9 of Keevash (`[Kee18]`), $R_r(P_t) = (k - 1)r$ for **all** sufficiently large $r \equiv -1 \pmod k$.
4. *(Unconditional sub-$(t - 2)r$ exact formula for $P_8$.)* For all sufficiently large $r \equiv 2 \pmod 7$ (via `[RCW73]`), and explicitly for every $r = (7^d - 1)/6 + 1$ ($d \ge 2$) via the affine space $AG(d, 7)$,
   $$R_r(P_8) = 6r - 1.$$
   In particular, **$R_9(P_8) = 53$**.
5. *(General hub-join bounds.)* For all $t \ge 5$, all $g \in \{1, \dots, k - 1\}$, and all sufficiently large $r$ satisfying both $k \mid v$ and $g \mid v$ where $v := (k - 1)(r - 1) + g$ (a nonempty congruence class modulo $\operatorname{lcm}(k, g / \gcd(g, k - 1))$ for every residue $\rho \in \{0, 2, \dots, k - 1\}$), we have unconditionally
   $$R_r(P_t) \ge v + \left\lfloor \frac{k - g}{g + 1} \right\rfloor + 1.$$
   On every residue class where $g \mid v$ is automatic (all residues $\rho \in \{0, 1, 2, 3\}$ of $P_6$; $\rho \in \{0, 1, 2, 3, 4\}$ of $P_7$ and $P_8$; $\rho \in \{0, 1, 2, 3, 5\}$ of $P_9$; and $\rho \in \{0, 1, 2, 3, 4, 5, 7\}$ of $P_{10}$), and on the explicit sub-congruences $r \equiv 1 \pmod{g / \gcd(g, k - 1)}$ in the remaining residues (listed explicitly in Table 1), this pins down $R_r(P_7)$ and $R_r(P_8)$ within additive gap $\le 1$, and $R_r(P_9)$ and $R_r(P_{10})$ within additive gap $\le 2$. For $r \equiv -1 \pmod k$, the sub-congruence restriction is removed completely conditional on `[Kee18]` by Part 3.

---

## 2. Universal Upper Bounds and Kopylov-Deficit Uniqueness (Proof of Theorem 1.1)

We recall two foundational extremal theorems. First, Faudree and Schelp (`[FS75]`, extending Erdős–Gallai `[EG59]`) proved that for all $n \ge 1$ and $k \ge 1$, writing $n = qk + s$ with $0 \le s < k$,
$$\operatorname{ex}(n, P_{k+1}) = q\binom{k}{2} + \binom{s}{2} = \frac{k - 1}{2} n - \frac{s(k - s)}{2}. \tag{2.1}$$
Second, Kopylov (`[Kop77]`; see also `[BGLS08]`) proved that if $G$ is a $2$-connected graph on $n' \ge k' \ge 5$ vertices containing no cycle of length at least $k'$, then
$$e(G) \le \max\big\{h(n', k', 2),\; h(n', k', \lfloor (k' - 1)/2 \rfloor)\big\}, \qquad h(n', k', a) := \binom{k' - a}{2} + a(n' - k' + a). \tag{2.2}$$

### Lemma 2.1 (Connected $P_{k+1}$-Free Bound and Strict Deficit Inequality)

Let $k \ge 4$. For any graph $H$ on $s$ vertices, define its *edge deficit* by
$$\Delta_k(H) := \frac{k - 1}{2} s - e(H).$$
If $H$ is a connected $P_{k+1}$-free graph on $s \ge 1$ vertices, then $\Delta_k(H) \ge 0$, and moreover:
1. $\Delta_k(H) = 0$ if and only if $H \cong K_k$;
2. If $s \neq k$, then $\Delta_k(H) \ge \frac{k - 1}{2}$, with equality if and only if $H \cong K_1$ or $H \cong K_{k - 1}$ (and strict inequality $\Delta_k(H) > \frac{k - 1}{2}$ for every $2 \le s \le k - 2$, every non-complete $H$ on $s = k - 1$ vertices, and every $s \ge k + 1$).

**Proof.** We treat each range of $s = |V(H)|$:
- If $s = 1$, then $e(H) = 0$ and $\Delta_k(K_1) = \frac{k - 1}{2}$.
- If $2 \le s \le k - 2$, then $e(H) \le \binom{s}{2}$, so
  $$\Delta_k(H) \ge \frac{k - 1}{2} s - \frac{s(s - 1)}{2} = \frac{s(k - s)}{2} = \frac{k - 1}{2} + \frac{(s - 1)(k - 1 - s)}{2} > \frac{k - 1}{2}.$$
- If $s = k - 1$, then $e(H) \le \binom{k - 1}{2}$ with equality iff $H \cong K_{k - 1}$, giving $\Delta_k(H) \ge \frac{k - 1}{2}$ with strict inequality if $H \not\cong K_{k - 1}$.
- If $s = k$, then $e(H) \le \binom{k}{2}$, so $\Delta_k(H) = \binom{k}{2} - e(H) \ge 0$, with equality iff $H \cong K_k$.
- If $s \ge k + 1$, form $H' := K_1 \vee H$ by adding a universal vertex $u$ adjacent to all $s$ vertices of $H$. Because $H$ is connected and $P_{k+1}$-free, $H'$ is $2$-connected on $n' = s + 1 \ge k + 2 =: k' \ge 6$ vertices and contains no cycle of length at least $k + 2$ (deleting $u$ from any cycle of length $\ge k + 2$ through $u$ gives a path of order $\ge k + 1$ in $H$, and any cycle avoiding $u$ already gives a path of the same order in $H$). Applying Kopylov's bound (2.2) to $H'$ with $b := a - 1 \in \{1, b_{\max}\}$ where $b_{\max} := \lfloor (k - 1)/2 \rfloor$ (so $a = b + 1 \in \{2, \lfloor (k' - 1)/2 \rfloor\}$), we have the exact identity
  $$h(s + 1, k + 2, b + 1) - s = \binom{k + 1 - b}{2} + (b + 1)(s - k + b) - s = \binom{k - b}{2} + b(s - k + b) = h(s, k, b). \tag{2.3}$$
  Since $e(H) = e(H') - s$, it follows that $e(H) \le \max\{h(s, k, 1), h(s, k, b_{\max})\}$. Comparing $\Delta_k$ against $\frac{k - 1}{2}$ for both values of $b$:
  - For $b = 1$: since $k \ge 4$ and $s \ge k + 1$,
    $$\frac{k - 1}{2} s - h(s, k, 1) = \frac{k - 3}{2}(s - k - 1) + \frac{3k - 7}{2} \ge \frac{3k - 7}{2} = \frac{k - 1}{2} + (k - 3) > \frac{k - 1}{2}.$$
  - For $b = b_{\max} = \lfloor (k - 1)/2 \rfloor$:
    - If $k = 2m + 1 \ge 5$ is odd, then $b_{\max} = m = \frac{k - 1}{2}$, so for every $s \ge k + 1$,
      $$\frac{k - 1}{2} s - h(s, k, m) = ms - \binom{m + 1}{2} - m(s - m - 1) = \frac{m(m + 1)}{2} = \frac{k^2 - 1}{8} = \frac{k - 1}{2} + \frac{(k - 1)(k - 3)}{8} > \frac{k - 1}{2}.$$
    - If $k = 2m \ge 4$ is even, then $b_{\max} = m - 1 = \frac{k - 2}{2}$, so for every $s \ge k + 1 = 2m + 1$,
      $$\frac{k - 1}{2} s - h(s, k, m - 1) = \frac{s}{2} - \binom{m + 1}{2} + (m - 1)(m + 1) \ge \frac{2m + 1}{2} + \frac{m^2 - m - 2}{2} = \frac{k - 1}{2} + \frac{m(m - 1)}{2} > \frac{k - 1}{2}.$$

Thus every connected $P_{k+1}$-free graph $H$ on $s \neq k$ vertices satisfies $\Delta_k(H) \ge \frac{k - 1}{2}$, with equality if and only if $H \cong K_1$ or $H \cong K_{k - 1}$. $\square$

### Proof of Theorem 1.1

**Part 1 (Uniqueness at $n = ak + 1$).** Let $G$ be any $P_{k+1}$-free graph on $n = ak + 1$ vertices ($a \ge 1$, $k \ge 4$) with $e(G) = \operatorname{ex}(ak + 1, P_{k+1}) = a\binom{k}{2}$. Its total deficit is
$$\sum_{C} \Delta_k(C) = \frac{k - 1}{2}(ak + 1) - a\binom{k}{2} = \frac{k - 1}{2},$$
where the sum runs over all connected components $C$ of $G$. Because $|V(G)| = ak + 1 \not\equiv 0 \pmod k$, at least one component $C_0$ has order $s_0 := |V(C_0)| \not\equiv 0 \pmod k$. By Lemma 2.1, every component has $\Delta_k(C) \ge 0$, and $C_0$ has $\Delta_k(C_0) \ge \frac{k - 1}{2}$, with equality if and only if $C_0 \in \{K_1, K_{k - 1}\}$. Hence:
- $\Delta_k(C_0) = \frac{k - 1}{2}$, so $C_0 \in \{K_1, K_{k - 1}\}$; and
- $\Delta_k(C) = 0$ for every other component $C \neq C_0$, so every $C \neq C_0$ is isomorphic to $K_k$.

Reducing $|V(G)| = |V(C_0)| + \sum_{C \neq C_0} k$ modulo $k$ gives $|V(C_0)| \equiv 1 \pmod k$. Since $k \ge 4$, $k - 1 \not\equiv 1 \pmod k$, forcing $C_0 \cong K_1$ and therefore $G \cong a K_k \sqcup K_1$. $\square$

**Part 2 (Exact edge-defect identity).** Substitute $n = (k - 1)r - c$ into (2.1):
$$\binom{n}{2} - r \cdot \operatorname{ex}(n, P_{k+1}) = \frac{n(n - 1)}{2} - \frac{(k - 1)r}{2} n + \frac{s(k - s)}{2} r = \frac{n(-(c + 1))}{2} + \frac{s(k - s)}{2} r$$
$$= \frac{-((k - 1)r - c)(c + 1) + s(k - s) r}{2} = \frac{r}{2}\Big(s(k - s) - (k - 1)(c + 1)\Big) + \frac{c(c + 1)}{2}. \quad \square$$

**Part 3 (Universal upper bounds).** If $\binom{n}{2} > r \cdot \operatorname{ex}(n, P_t)$, then by the pigeonhole principle no $r$-coloring of $K_n$ can be $P_t$-free, so $R_r(P_t) \le n$.
- Taking $c = -2$ ($n = (k - 1)r + 2$): $-(k - 1)(c + 1) = k - 1 > 0$ and $\frac{c(c + 1)}{2} = 1 > 0$, so $\binom{n}{2} - r \cdot \operatorname{ex}(n, P_t) \ge \frac{k - 1}{2} r + 1 > 0$, giving $R_r(P_t) \le (k - 1)r + 2$ for all $r \ge 1$.
- Taking $c = -1$ ($n = (k - 1)r + 1$): $\binom{n}{2} - r \cdot \operatorname{ex}(n, P_t) = \frac{r}{2} s(k - s) > 0$ whenever $s \neq 0$, i.e., whenever $r \not\equiv 1 \pmod k$. Thus $R_r(P_t) \le (k - 1)r + 1$ for all $r \not\equiv 1 \pmod k$.
- Taking $c = 0$ ($n = (k - 1)r$): $\binom{n}{2} - r \cdot \operatorname{ex}(n, P_t) = \frac{r}{2}(s - 1)(k - 1 - s)$.
  - If $2 \le (r \bmod k) \le k - 2$, then $s = (-r) \bmod k \in \{2, \dots, k - 2\}$, so $(s - 1)(k - 1 - s) > 0$, giving $R_r(P_t) \le (k - 1)r$ for all $r \ge 1$.
  - If $r \equiv -1 \pmod k$ and $r \ge k - 1$, then $s = 1$ and $n = (k - 1)r = ak + 1$ with $a = \frac{(k - 1)r - 1}{k} \ge 1$ (since $(k - 1)^2 - 1 = k(k - 2) \ge k$). Suppose for contradiction that $K_n$ has a $P_t$-free $r$-coloring with color classes $G_1, \dots, G_r$. Because $\binom{n}{2} = r \cdot \operatorname{ex}(n, P_t)$, every color class must satisfy $e(G_i) = \operatorname{ex}(n, P_t) = a\binom{k}{2}$. By Part 1, $G_i \cong a K_k \sqcup K_1$ for every $i \in \{1, \dots, r\}$, so every vertex $v \in V(K_n)$ has $\deg_{G_i}(v) \in \{0, k - 1\}$ for every $i$. Summing over $i$ yields
    $$n - 1 = \sum_{i = 1}^r \deg_{G_i}(v) \equiv 0 \pmod{k - 1},$$
    contradicting $n - 1 = (k - 1)r - 1 \equiv -1 \not\equiv 0 \pmod{k - 1}$ (as $k - 1 \ge 3$). Hence $R_r(P_t) \le (k - 1)r$.
- Taking $c \ge 1$ ($n = (k - 1)r - c$): Part 2 yields $\binom{n}{2} > r \cdot \operatorname{ex}(n, P_t)$ immediately whenever $s(k - s) > (k - 1)(c + 1)$ (for large $r$), or whenever $s(k - s) = (k - 1)(c + 1)$ and $c \ge 1$ (for *all* $r \ge 1$ with $n \ge 1$, because $\frac{c(c + 1)}{2} \ge 1 > 0$). For $P_8$ ($k = 7$) at $c = 1$ ($n = 6r - 1$), if $r \equiv 2 \pmod 7$ then $s = 4$, and if $r \equiv 3 \pmod 7$ then $s = 3$; in both cases $s(7 - s) = 12 = 2(7 - 1)$, giving the exact edge margin $\binom{6r - 1}{2} - r \cdot \operatorname{ex}(6r - 1, P_8) = +1 > 0$ for every $r \ge 1$, hence $R_r(P_8) \le 6r - 1$. $\square$

---

## 3. Hub-Join Lemma and Unconditional Constructions for $P_6$ (Proof of Theorem 1.2)

We first recall the design-theoretic objects used in our lower bounds. A **resolvable balanced incomplete block design** $\mathrm{RB}(k, v)$ is a partition of $E(K_v)$ into $(v - 1)/(k - 1)$ parallel classes, each a $K_k$-factor (a spanning disjoint union of $v/k$ copies of $K_k$). A **resolvable group divisible design** $\mathrm{RGDD}(g^u, k)$ on $v = gu$ vertices partitioned into $u$ groups of size $g$ is a decomposition of the complete $u$-partite graph $K_{g, \dots, g} = K_v \setminus u K_g$ into $g(u - 1)/(k - 1)$ parallel classes of $K_k$-factors. In particular, an **RTD** $\mathrm{RTD}(k, m) := \mathrm{RGDD}(m^k, k)$ decomposes $K_{m, \dots, m}$ ($k$ parts of size $m$) into $m$ parallel classes of $K_k$-factors and is equivalent to $k - 1$ mutually orthogonal Latin squares (MOLS) of order $m$ (`[DLL16]`, §1), i.e., $N(m) \ge k - 1$.

We rely on the following published design-theory theorems:
- **Theorem A (`[RCW73]`).** For every fixed $k \ge 2$, there exists $\mathrm{RB}(k, v)$ for all sufficiently large $v \equiv k \pmod{k(k - 1)}$.
- **Theorem B (`[CZ87]`, `[ZCD87]`, `[ZDZ91]`, `[AG97]`, `[AGGZ01]`, `[Abe07]`; summarized in `[MVA25]`, Lemma 5).** There exists $\mathrm{RB}(5, v)$ for every $v \equiv 5 \pmod{20}$ with $v \notin \{45, 345, 465, 645\}$. *(Note: the summary statement of Lemma 5 in `[MVA25]` reverses the implication wording; the existence theorem proved in `[CZ87]`–`[Abe07]` is the forward statement quoted here.)*
- **Theorem C (`[CDLL13]`, Theorem 1; quoted as Theorem 1 in `[DLL16]`).** Given fixed integers $g \ge 1$ and $k \ge 2$, there exists $\mathrm{RGDD}(g^u, k)$ for all sufficiently large $u$ satisfying $gu \equiv 0 \pmod k$ and $g(u - 1) \equiv 0 \pmod{k - 1}$.
- **Theorem D (`[CES60]`, `[Mac22]`).** The maximum number $N(m)$ of MOLS of order $m$ satisfies $N(m) \to \infty$ as $m \to \infty$ (`[CES60]`) and $N(m_1 m_2) \ge \min\{N(m_1), N(m_2)\}$ (`[Mac22]`); for every prime power $q$, $N(q) = q - 1$.

### Lemma 3.1 (Exact Longest Path in $K_h \vee (u K_g)$)

For integers $h \ge 0$, $g \ge 1$, and $u \ge h + 1$, the maximum number of vertices in a path in $H_{h, g, u} := K_h \vee (u K_g)$ is **exactly** $h + (h + 1)g$.

**Proof.** Let $A = V(K_h)$ ($|A| = h$). For any path $P$ in $H_{h, g, u}$, let $p := |V(P) \cap A| \le h$. Deleting $V(P) \cap A$ splits $P$ into at most $p + 1$ subpaths, each lying inside a single connected component of $H_{h, g, u} - A = u K_g$ and hence containing at most $g$ vertices. Therefore $|V(P)| \le p + (p + 1)g \le h + (h + 1)g$. Conversely, since $u \ge h + 1$, pick $h + 1$ distinct cliques $C_1, \dots, C_{h+1}$ of $u K_g$ and label $A = \{a_1, \dots, a_h\}$; traversing all $g$ vertices of $C_1$, then $a_1$, then $C_2$, then $a_2$, $\dots$, then $a_h$, and finally $C_{h+1}$ produces a path on exactly $h + (h + 1)g$ vertices. $\square$

### Lemma 3.2 (Iterative $\mathrm{RTD}(5, m)$ Lifting for $P_6$)

Suppose $K_m$ admits a $P_6$-free $r'$-edge-coloring where $m = 4r' - 1$, and suppose $N(m) \ge 4$. Then $K_{5m}$ admits a $P_6$-free $(r' + m)$-edge-coloring, and $5m = 4(r' + m) - 1$.

**Proof.** Take five vertex-disjoint copies of $K_m$ and place the given $P_6$-free $r'$-coloring inside each copy using colors $1, \dots, r'$; since the copies are vertex-disjoint, each of colors $1, \dots, r'$ remains $P_6$-free. Because $N(m) \ge 4$, an $\mathrm{RTD}(5, m)$ exists and decomposes the complete $5$-partite graph $K_{m, m, m, m, m}$ of all cross edges into $m$ parallel classes of $K_5$-factors. Assigning these $m$ parallel classes fresh colors $r' + 1, \dots, r' + m$ yields a $P_6$-free $(r' + m)$-coloring of $K_{5m}$ (each new color class is a disjoint union of $K_5$'s). Finally, $4(r' + m) - 1 = (4r' - 1) + 4m = 5m$. $\square$

### Proof of Theorem 1.2

All upper bounds follow from Theorem 1.1(3) with $k = 5$: for all $r \ge 1$, $R_r(P_6) \le 4r + 2$ ($r \equiv 1$), $4r + 1$ ($r \equiv 0$), and $4r$ ($r \equiv 2, 3 \pmod 5$; in particular $R_2(P_6) \le 8$, matching $R_2(P_6) = 8$ `[GG67]`), and for all $r \ge 4$, $R_r(P_6) \le 4r$ ($r \equiv 4 \pmod 5$). We prove the matching lower bounds:

1. **$r \equiv 1 \pmod 5$, $r \notin \{11, 86, 116, 161\}$.** Set $v = 4r + 1 \equiv 5 \pmod{20}$. The excluded $r$ correspond exactly to $v \in \{45, 345, 465, 645\}$. By Theorem B, $\mathrm{RB}(5, 4r + 1)$ exists, partitioning $E(K_{4r + 1})$ into $r$ $K_5$-factors (each $P_6$-free), so $R_r(P_6) \ge 4r + 2$.
2. **$r \equiv 2 \pmod 5$, $r \notin \{12, 87, 117, 162\}$.** Write $r' := r - 1 \equiv 1 \pmod 5$, so $v := 4r' + 1 = 4r - 3 \equiv 5 \pmod{20}$ and $v \notin \{45, 345, 465, 645\}$. By Theorem B, $\mathrm{RB}(5, 4r - 3)$ partitions $E(K_{4r - 3})$ into $r - 1$ $K_5$-factors (colors $1, \dots, r - 1$). Add $h = 2$ hub vertices $w_1, w_2$ and assign color $r$ to the edge between $w_1, w_2$ and all edges between $\{w_1, w_2\}$ and the $v$ design vertices. Color $r$ is $K_2 \vee \overline{K}_{4r - 3}$, whose longest path has order $2 + 3(1) = 5$ by Lemma 3.1 (for $r \ge 2$, $v = 4r - 3 \ge 5 \ge 3$). Thus $K_{4r - 1}$ is $P_6$-free $r$-colored, giving $R_r(P_6) \ge 4r$.
3. **$r \equiv 0 \pmod 5$, sufficiently large.** Apply Theorem C with $k = 5$, $g = 4$, and $u = r$. The necessary conditions $4r \equiv 0 \pmod 5$ (since $5 \mid r$) and $4(r - 1) \equiv 0 \pmod 4$ hold identically. For all sufficiently large $r \equiv 0 \pmod 5$, $\mathrm{RGDD}(4^r, 5)$ decomposes $K_{4r} \setminus r K_4$ into $r - 1$ $K_5$-factors. Assigning color $r$ to the leave $r K_4$ ($P_6$-free) yields a $P_6$-free $r$-coloring of $K_{4r}$, so $R_r(P_6) \ge 4r + 1$.
4. **$r \equiv 3 \pmod 5$, sufficiently large.** Apply Theorem C with $k = 5$, $g = 2$, and $u = 2r - 1$ on $v = 2(2r - 1) = 4r - 2$ vertices. Since $r \equiv 3 \pmod 5$, we have $v = 4r - 2 \equiv 10 \equiv 0 \pmod 5$, and $g(u - 1) = 2(2r - 2) = 4(r - 1) \equiv 0 \pmod 4$. For all sufficiently large $r \equiv 3 \pmod 5$, $\mathrm{RGDD}(2^{2r - 1}, 5)$ decomposes $K_{4r - 2} \setminus (2r - 1) K_2$ into $r - 1$ $K_5$-factors. Add $h = 1$ hub vertex $w$ and assign color $r$ to the union of the leave $(2r - 1) K_2$ and all edges incident to $w$. Color $r$ is $K_1 \vee ((2r - 1) K_2)$, whose longest path has order $1 + 2(2) = 5$ by Lemma 3.1. This $P_6$-free $r$-coloring of $K_{4r - 1}$ gives $R_r(P_6) \ge 4r$.
5. **$r \equiv 4 \pmod 5$, density-$1$ unconditional coverage.** Write $v := 4r - 1 = 5^s b$ with $s \ge 1$ and $5 \nmid b$. Since $5^s \equiv 1 \pmod 4$ and $v \equiv 3 \pmod 4$, we have $b \equiv 3 \pmod 4$, so $r' := (b + 1)/4 \in \mathbb{Z}_{\ge 1}$. Moreover, $5 \nmid b \implies 4r' = b + 1 \not\equiv 1 \pmod 5 \implies r' \not\equiv 4 \pmod 5$, i.e., $r' \in \{0, 1, 2, 3\} \pmod 5$. By Parts 1–4 and Theorem D, choose $r_0^*$ so that $R_{r'}(P_6) \ge 4r'$ for every $r' \ge r_0^*$ with $r' \in \{0, 1, 2, 3\} \pmod 5$, and $N(m) \ge 4$ for every $m \ge b_0 := 4r_0^* - 1$.
   - *(a) $b \ge b_0$:* Then $r' \ge r_0^*$ and $r' \not\equiv 4 \pmod 5$, so $K_b$ admits a $P_6$-free $r'$-coloring. Since $5^j b \ge b_0$ for all $j \ge 0$, we have $N(5^j b) \ge 4$ at every step, and applying Lemma 3.2 $s$ times lifts $K_b$ to a $P_6$-free coloring of $K_{5^s b} = K_{4r - 1}$ in $r' + \sum_{j=0}^{s-1} 5^j b = \frac{b + 1}{4} + b \frac{5^s - 1}{4} = \frac{5^s b + 1}{4} = r$ colors.
   - *(b) $3 \mid b$:* Then $3 \mid v = 4r - 1$; set $u := v/3$. We have $3u = v \equiv 0 \pmod 5$ and $3(u - 1) = v - 3 = 4(r - 1) \equiv 0 \pmod 4$. By Theorem C, $\mathrm{RGDD}(3^u, 5)$ exists for all sufficiently large $u$, giving $r - 1$ $K_5$-factors plus leave $u K_3$ (color $r$, $P_6$-free) on $K_{4r - 1}$.
   - *(c) $7 \mid b$:* Then $7 \mid v = 4r - 1$; set $u := v/7$. We have $7u = v \equiv 0 \pmod 5$ and $7(u - 1) = v - 7 = 4(r - 2) \equiv 0 \pmod 4$. By Theorem C, $\mathrm{RGDD}(7^u, 5)$ exists for all sufficiently large $u$, giving $r - 2$ $K_5$-factors plus leave $u K_7$. Partitioning each $K_7$ into red $K_5 \sqcup K_2$ and blue $K_{5, 2}$ (longest path $2(2) + 1 = 5$, $P_6$-free, matching $R_2(P_6) = 8 > 7$ `[GG67]`) uses $(r - 2) + 2 = r$ $P_6$-free colors on $K_{4r - 1}$.
   - *Count of omitted values:* Any $r \le N$ ($r \equiv 4 \pmod 5$) not covered by (a) has $5$-free part $b < b_0$ (finitely many choices of $b$), and for each such $b$ there are at most $\lfloor \log_5((4N - 1)/b) \rfloor = O(\log N)$ integers $s \ge 1$ with $5^s b \le 4N - 1$. Hence at most $O(\log N)$ integers $r \le N$ are omitted.
   - *Explicit infinite $b = 7$ tower:* Because $N(7) = 6 \ge 4$ and $N(5) = 4$, MacNeish's theorem (`[Mac22]`) gives $N(7 \cdot 5^j) \ge 4$ for *every* $j \ge 0$. Starting from the explicit $2$-coloring $K_7 = (K_5 \sqcup K_2) \cup K_{5, 2}$ and applying Lemma 3.2 $s$ times proves $R_{(7 \cdot 5^s + 1)/4}(P_6) = 7 \cdot 5^s + 1$ for *every* $s \ge 1$.
6. **Explicit small exact values.**
   - $R_6(P_6) = 26$: The affine plane $AG(2, 5)$ is an $\mathrm{RB}(5, 25)$ ($6$ parallel classes on $25$ vertices), matching $R_6(P_6) \le 26$.
   - $R_7(P_6) = 28$: Applying Part 2 to $AG(2, 5)$ gives a $P_6$-free $7$-coloring of $K_{27}$, matching $R_7(P_6) \le 28$.
   - $R_9(P_6) = 36$: Taking $s = 1$ in the $b = 7$ tower ($\mathrm{RTD}(5, 7)$ over $\mathbb{F}_7$ with blocks $\{(g, cg + b \bmod 7) : g \in \{0, 1, 2, 3, 4\}\}$ for $c, b \in \mathbb{F}_7$, lifting $K_7 = (K_5 \sqcup K_2) \cup K_{5, 2}$) gives an explicit $P_6$-free $9$-coloring of $K_{35}$, matching $R_9(P_6) \le 36$ from Theorem 1.1(3). $\square$

---

## 4. Complete Asymptotic Closure via Keevash Theorem 7.9 (Proof of Theorem 1.3 and Theorem 1.4(3))

To close all sufficiently large $r \equiv -1 \pmod k$ for every fixed $k \ge 4$ (in particular closing the remaining $O(\log N)$ values of $r \equiv 4 \pmod 5$ for $P_6$), we apply Theorem 7.9 of Keevash (`[Kee18]`, preprint `arXiv:1802.05900v1`). We state the specialization to simple $2$-graphs ($r_{\mathrm{hyp}} = 2$) and $H = K_k$ ($q = k$) and verify **every** hypothesis explicitly.

> **Theorem E (Keevash `[Kee18]`, Theorem 7.9, specialized to $r_{\mathrm{hyp}} = 2, H = K_k$).** Let $k \ge 3$ and let $G$ be a vertex-regular $K_k$-divisible simple graph on $v > v_0(k)$ vertices with $k \mid v$. Let $\Phi$ be an $S_k$-adapted $[k]$-complex on $V(G)$, and set $h := 250 k^3$, $\delta := 2^{-10^5 k^3}$. Suppose that for some $\omega$ with $v^{-\delta/(2h)} < \omega < \omega_0(k)$ and $c := \omega^{h^{22}}$, the graph $G$ is $(K_k, c, \omega)$-regular in $\Phi$ and $(\Phi, G)$ is $(\omega, h)$-extendable. Then $G$ has a resolvable $K_k$-decomposition (into $d_G / (k - 1)$ $K_k$-factors).

### Lemma 4.1 (Bounded-Degree Regular Leave Criterion)

Fix $k \ge 4$. Let $L$ be any $(k - 3)$-regular simple graph on $v = (k - 1)r - 1$ vertices where $r \equiv -1 \pmod k$ is sufficiently large. Then $G := K_v \setminus L$ satisfies every hypothesis of Theorem E and therefore admits a resolvable $K_k$-decomposition into $r - 1$ $K_k$-factors.

**Proof.** Let $\Phi$ be the complete $[k]$-complex on $V(G)$ (each $\Phi_B = \mathrm{Inj}(B, V(G))$); then $\Phi$ is exactly $S_k$-adapted. We check the remaining four hypotheses:
1. **Divisibility and vertex-regularity.** Since $r \equiv -1 \pmod k$, we have $v = (k - 1)r - 1 \equiv (-1)(-1) - 1 = 0 \pmod k$, so $k \mid v$. Because $L$ is $(k - 3)$-regular, $G = K_v \setminus L$ is vertex-regular of degree
   $$d_G = v - 1 - (k - 3) = (k - 1)r - k + 1 = (k - 1)(r - 1),$$
   which is divisible by $k - 1$. Its edge count $e(G) = \frac{v d_G}{2} = \frac{v}{k} \binom{k}{2}(r - 1)$ is divisible by $\binom{k}{2} = e(K_k)$. Thus $G$ is vertex-regular and $K_k$-divisible, and any resolvable $K_k$-decomposition has $d_G / (k - 1) = r - 1$ parallel classes.
2. **Choice of parameters.** Fix the constant $\omega := \min\big\{\frac{1}{2}\omega_0(k),\; \frac{1}{2k(k - 1)}\big\} > 0$, and let $c := \omega^{h^{22}} > 0$. Since $v^{-\delta/(2h)} \to 0$ as $v \to \infty$, we have $v^{-\delta/(2h)} < \omega < \omega_0(k)$ for all sufficiently large $v$.
3. **$(K_k, c, \omega)$-regularity in $\Phi$ (`[Kee18]`, Definition 7.1).** For every injection $\varphi \in \Phi_k$ with $\varphi(K_k) \subseteq G$, assign the constant weight
   $$y_\varphi := \frac{1}{k(k - 1) v^{k - 2}}.$$
   By our choice of $\omega \le \frac{1}{2k(k - 1)}$, we have $y_\varphi \in [\omega v^{2 - k}, \omega^{-1} v^{2 - k}]$. For any non-edge $e \notin E(G)$, no $\varphi$ with $\varphi(K_k) \subseteq G$ has $e \in \varphi(K_k)$, so $\sum_\varphi y_\varphi \mathbf{1}_{e \in \varphi(K_k)} = 0 = (1 \pm c) G_e$. For any edge $e = \{x, y\} \in E(G)$, let $N(e) := |\{\varphi \in \Phi_k : \varphi(K_k) \subseteq G,\; e \in \varphi(K_k)\}|$. There are $k(k - 1)$ ways to assign the two endpoints of $e$ to distinct elements of $[k]$, and $(v - 2)(v - 3)\cdots(v - k + 1) = v^{k - 2} - O_k(v^{k - 3})$ ways to map the remaining $k - 2$ indices into $V(G) \setminus \{x, y\}$. An injection fails to embed $K_k$ into $G$ only if some image vertex is $L$-adjacent to $x$ or $y$ (excluding at most $2(k - 3)(k - 2) v^{k - 3}$ injections) or two of the $k - 2$ remaining vertices span an edge of $L$ (excluding at most $\binom{k - 2}{2} \cdot 2 e(L) \cdot v^{k - 4} = \binom{k - 2}{2}(k - 3) v^{k - 3}$ injections). Thus $N(e) = k(k - 1) v^{k - 2}(1 - O_k(v^{-1}))$, whence
   $$\sum_{\varphi:\, e \in \varphi(K_k)} y_\varphi = \frac{N(e)}{k(k - 1) v^{k - 2}} = 1 - O_k(v^{-1}) \in [1 - c, 1 + c]$$
   for all sufficiently large $v$.
4. **$(\omega, h)$-extendability of $(\Phi, G)$ (`[Kee18]`, Definition 2.10).** Let $E = (J, F, \varphi)$ be any $(\Phi, G)$-extension of rank at most $h$ (so $|V(J)| \le kh$, with $v_E := |V(J) \setminus F| \le kh$ new vertices to embed injectively into $V(G)$ while placing all edges of $J' \subseteq J_2 \setminus J[F]$ inside $G$). Embedding the $v_E$ new vertices greedily one by one, at each step the chosen vertex must avoid at most $kh$ already-embedded vertices together with their $L$-neighborhoods (at most $kh(k - 3)$ vertices, since $\Delta(L) = k - 3$). Hence each step has at least $v - kh(k - 2)$ valid choices, giving
   $$X_{E, J'}(\Phi, G) \ge (v - kh(k - 2))^{v_E} = (1 - O_{k, h}(v^{-1})) v^{v_E} \ge \omega v^{v_E}$$
   for all sufficiently large $v$.

By Theorem E, $G = K_v \setminus L$ has a resolvable $K_k$-decomposition into $r - 1$ $K_k$-factors. $\square$

### Construction of Parity-Adapted $P_{k+1}$-Free $(k - 3)$-Regular Leaves

We now construct a $(k - 3)$-regular simple graph $L$ on $v = (k - 1)r - 1$ vertices ($r \equiv -1 \pmod k$ large) whose connected components all have order at most $k$ (and are therefore trivially $P_{k+1}$-free!):
- **Case 1: $k \ge 5$ odd.** Use the two $(k - 3)$-regular building blocks $B_1 := K_{k - 2}$ (order $k - 2$) and $B_2 := K_{k - 1} \setminus M$, where $M$ is a perfect matching of $K_{k - 1}$ (exists since $k - 1 \ge 4$ is even; order $k - 1$, degree $(k - 2) - 1 = k - 3$). Because $\gcd(k - 2, k - 1) = 1$, every integer $v \ge (k - 2)(k - 1)$ can be written as $v = a(k - 2) + b(k - 1)$ with $a, b \in \mathbb{Z}_{\ge 0}$, so $L := a K_{k - 2} \sqcup b(K_{k - 1} \setminus M)$ is simple, $(k - 3)$-regular, and $P_{k+1}$-free. *(For $P_6$, $k = 5$, this is $L = a C_3 \sqcup b C_4$, valid for every $v \ge 6$!)*
- **Case 2: $k \ge 4$ even.** Since $k \mid v$ and $k$ is even, $v$ is even (matching the handshaking parity requirement for odd regularity $k - 3$). Use the two $(k - 3)$-regular building blocks $B_1 := K_{k - 2}$ (even order $k - 2 \ge 2$) and $B_2 := K_k \setminus C_k$, where $C_k$ is a Hamiltonian cycle of $K_k$ (exists since $k \ge 4$; even order $k$, degree $(k - 1) - 2 = k - 3$; for $k = 4$, $K_4 \setminus C_4 = 2 K_2$). Because $\gcd(k - 2, k) = 2$, $\frac{k - 2}{2}$ and $\frac{k}{2}$ are coprime, so every even integer $v \ge \frac{(k - 2)k}{2}$ can be written as $v = a(k - 2) + bk$ with $a, b \in \mathbb{Z}_{\ge 0}$, and $L := a K_{k - 2} \sqcup b(K_k \setminus C_k)$ is simple, $(k - 3)$-regular, and has every component of order $\le k$, hence $P_{k+1}$-free.

Combining Lemma 4.1 with this leave $L$ (assigned color $r$) yields a $P_{k+1}$-free $r$-edge-coloring of $K_{(k - 1)r - 1}$, proving $R_r(P_t) \ge (k - 1)r$ for all sufficiently large $r \equiv -1 \pmod k$. Matching Theorem 1.1(3) completes the proofs of **Theorem 1.3** (combining with Theorem 1.2(1)–(4)) and the conditional part of **Theorem 1.4(3)**. $\square$

---

## 5. General Short Paths $P_t$ and the Exact Sub-$(t - 2)r$ Formula for $P_8$ (Proof of Theorem 1.4)

Let $t \ge 5$ and $k := t - 1 \ge 4$. All upper bounds are given by Theorem 1.1(3).
1. **$r \equiv 1 \pmod k$:** Set $v = (k - 1)r + 1$. Then $v \equiv 1 \pmod{k - 1}$ and $k \mid v$, so $v \equiv k \pmod{k(k - 1)}$. By Theorem A (`[RCW73]`), $\mathrm{RB}(k, v)$ exists for all sufficiently large $r \equiv 1 \pmod k$, partitioning $E(K_v)$ into $r$ $K_k$-factors and giving $R_r(P_t) \ge (k - 1)r + 2$.
2. **$r \equiv 0 \pmod k$:** Apply Theorem C (`[CDLL13]`) with $g = k - 1$ and $u = r$. Then $gu = (k - 1)r \equiv 0 \pmod k$ (since $k \mid r$) and $g(u - 1) = (k - 1)(r - 1) \equiv 0 \pmod{k - 1}$. Thus $\mathrm{RGDD}((k - 1)^r, k)$ exists for all sufficiently large $r \equiv 0 \pmod k$, yielding $r - 1$ $K_k$-factors plus leave $r K_{k - 1}$ (color $r$, $P_{k+1}$-free) on $K_{(k - 1)r}$, so $R_r(P_t) \ge (k - 1)r + 1$.
3. **$r \equiv -1 \pmod k$ (unconditional congruence family):** Assume $(k - 2) \mid ((k - 1)r - 1)$, which is equivalent to $r \equiv 1 \pmod{k - 2}$ (since $(k - 1)r - 1 = (k - 2)r + (r - 1)$). Since $\gcd(k, k - 2) = \gcd(k, 2) \in \{1, 2\}$ always divides $1 - (-1) = 2$, the simultaneous congruence $r \equiv -1 \pmod k$ and $r \equiv 1 \pmod{k - 2}$ always has a unique solution modulo $\operatorname{lcm}(k, k - 2)$. Set $g := k - 2$ and $u := ((k - 1)r - 1)/(k - 2)$. Then $gu = (k - 1)r - 1 \equiv 0 \pmod k$ and $g(u - 1) = (k - 1)r - 1 - (k - 2) = (k - 1)(r - 1) \equiv 0 \pmod{k - 1}$. By Theorem C, $\mathrm{RGDD}((k - 2)^u, k)$ exists for all sufficiently large such $r$, giving $r - 1$ $K_k$-factors plus leave $u K_{k - 2}$ (color $r$, $P_{k+1}$-free) on $K_{(k - 1)r - 1}$, so $R_r(P_t) \ge (k - 1)r$. The conditional full closure was proved in Section 4.
4. **$P_8$ ($k = 7$) at $r \equiv 2 \pmod 7$:** Theorem 1.1(3) gives $R_r(P_8) \le 6r - 1$ for *every* $r \ge 1$ with $r \equiv 2 \pmod 7$. For the lower bound, set $v := 6(r - 1) + 1 = 6r - 5$. Since $r \equiv 2 \pmod 7$, $v \equiv 7 \pmod{42}$. By Theorem A (`[RCW73]`), $\mathrm{RB}(7, 6r - 5)$ exists for all sufficiently large $r \equiv 2 \pmod 7$, decomposing $K_{6r - 5}$ into $r - 1$ $K_7$-factors. Adding $h = 3$ hub vertices with color $r = K_3 \vee \overline{K}_{6r - 5}$ (longest path $3 + 4(1) = 7$ by Lemma 3.1, hence $P_8$-free) yields a $P_8$-free $r$-coloring of $K_{6r - 2}$, proving $R_r(P_8) \ge 6r - 1$ and hence $R_r(P_8) = 6r - 1$.
   - *Explicit affine-space family:* For every $d \ge 2$, the lines of the affine space $AG(d, 7)$ form an $\mathrm{RB}(7, 7^d)$ with $(7^d - 1)/6$ parallel classes. Adding $3$ hubs gives $r = (7^d - 1)/6 + 1 \equiv 2 \pmod 7$ (since $7^d - 1 \equiv 6 \pmod{42}$ for all $d \ge 1$), establishing $R_r(P_8) = 6r - 1$ explicitly for all $r = (7^d - 1)/6 + 1$ ($r = 9, 58, 401, \dots$). At $d = 2$ ($r = 9$, $7^2 + 3 = 52$ vertices), this proves **$R_9(P_8) = 53$**.
5. **General hub-join lower bound:** Fix $g \in \{1, \dots, k - 1\}$ and $r$ large with $v := (k - 1)(r - 1) + g$ divisible by both $k$ and $g$. Note that for any residue $\rho \in \{0, 2, \dots, k - 1\}$, $k \mid v$ selects the unique $g \in \{1, \dots, k - 1\}$ with $g \equiv \rho - 1 \pmod k$ (so $g = k - 1$ when $\rho = 0$), while $g \mid v$ is equivalent to $g \mid (k - 1)(r - 1)$, i.e., $r \equiv 1 \pmod{s_g}$ where $s_g := g / \gcd(g, k - 1)$. Because $\gcd(k, s_g) \mid \gcd(k, g) \mid (\rho - 1)$, the simultaneous congruence $r \equiv \rho \pmod k$ and $r \equiv 1 \pmod{s_g}$ is always satisfiable (an infinite arithmetic progression modulo $\operatorname{lcm}(k, s_g)$); moreover, $g \mid v$ holds automatically for *every* $r \equiv \rho \pmod k$ whenever $s_g \mid k$ and $s_g \mid (\rho - 1)$. Set $u := v/g$; then $gu = v \equiv 0 \pmod k$ and $g(u - 1) = v - g = (k - 1)(r - 1) \equiv 0 \pmod{k - 1}$. By Theorem C (`[CDLL13]`, or Theorem A when $g = 1$), $\mathrm{RGDD}(g^u, k)$ exists for large $r$ and gives $r - 1$ $K_k$-factors with leave $u K_g$. Set $h := \lfloor (k - g)/(g + 1) \rfloor \ge 0$ and add $h$ hubs joined to all vertices in color $r$, forming $K_h \vee (u K_g)$. By Lemma 3.1, its longest path has order $h + (h + 1)g \le k$, so it is $P_{k+1}$-free on $v + h$ vertices, yielding $R_r(P_t) \ge v + h + 1$.

### Table 1: Asymptotic Upper vs. Hub-Join Lower Bounds for $R_r(P_t)$ ($5 \le t \le 10$, Large $r$)

Entries show the offset $c$ from $(t - 2)r$ (i.e., $(t - 2)r + c$). Lower bounds without a tag hold unconditionally for *all* sufficiently large $r \equiv \rho \pmod k$ ($g \mid v$ is automatic). Entries marked `${}^\dagger$` hold unconditionally on the explicit sub-congruence $g \mid v$ listed in the rightmost column; entries marked `${}^{\dagger,\mathrm{K}}$` ($r \equiv -1 \pmod k$) additionally close the *entire* residue class conditional on Keevash `[Kee18]` (Theorem 1.3 and Theorem 1.4(3)), and for $P_6$ at $\rho = 4$ also hold unconditionally on the density-$1$ set of Theorem 1.2(5). For $5 \le t \le 20$, the *only* interior pairs $(t, \rho)$ ($2 \le \rho \le k - 2$) with gap $0$ between Theorem 1.1(3) and Theorem 1.4(5) are $(P_5, 2)$, $(P_6, 2)$, $(P_6, 3)$, and $(P_8, 2)$—all four of which satisfy $g \mid v$ automatically.

| Path $P_t$ ($k = t - 1$) | Residue $\rho = r \bmod k$ | Upper bound offset | Lower bound offset (Theorem 1.4(5)) | Gap | Sub-congruence for unconditional `RGDD` (if not automatic) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| $P_5$ ($k = 4$) `[LMS21]` | $0, 1, 2, 3$ | $+1, +2, 0, 0$ | $+1, +2, 0, 0$ | $0, 0, 0, 0$ | None (all $4$ automatic) |
| **$P_6$ ($k = 5$)** | **$0, 1, 2, 3, 4$** | **$+1, +2, 0, 0, 0$** | **$+1, +2, 0, 0, 0^{\dagger,\mathrm{K}}$** | **$0, 0, 0, 0, 0^{\dagger,\mathrm{K}}$** | $\rho = 4$: $r \equiv 1 \pmod 3$ (density-$1$ uncond. Thm. 1.2(5); full class via `[Kee18]`) |
| $P_7$ ($k = 6$) | $0, 1, 2, 3, 4, 5$ | $+1, +2, 0, 0, 0, 0$ | $+1, +2, -1, -1, -1, 0^{\dagger,\mathrm{K}}$ | $0, 0, 1, 1, 1, 0^{\dagger,\mathrm{K}}$ | $\rho = 5$: $r \equiv 1 \pmod 4$ (full class via `[Kee18]`) |
| **$P_8$ ($k = 7$)** | **$0, 1, 2, 3, 4, 5, 6$** | **$+1, +2, -1, -1, 0, 0, 0$** | **$+1, +2, -1, -2, -1, -1^\dagger, 0^{\dagger,\mathrm{K}}$** | **$0, 0, 0, 1, 1, 1^\dagger, 0^{\dagger,\mathrm{K}}$** | $\rho = 5$: $r \equiv 1 \pmod 2$; $\rho = 6$: $r \equiv 1 \pmod 5$ (full $\rho = 6$ via `[Kee18]`) |
| $P_9$ ($k = 8$) | $0..7$ | $+1, +2, -1, -1, -1, 0, 0, 0$ | $+1, +2, -2, -2, -2^\dagger, -2, -1^\dagger, 0^{\dagger,\mathrm{K}}$ | $0, 0, 1, 1, 1^\dagger, 2, 1^\dagger, 0^{\dagger,\mathrm{K}}$ | $\rho = 4$: $r \equiv 1 \pmod 3$; $\rho = 6$: $r \equiv 1 \pmod 5$; $\rho = 7$: $r \equiv 1 \pmod 6$ (equiv. $r \equiv 1 \pmod 3$; full $\rho = 7$ via `[Kee18]`) |
| $P_{10}$ ($k = 9$) | $0..8$ | $+1, +2, -1, -1, -1, -1, 0, 0, 0$ | $+1, +2, -2, -3, -3, -2, -2^\dagger, -1, 0^{\dagger,\mathrm{K}}$ | $0, 0, 1, 2, 2, 1, 2^\dagger, 1, 0^{\dagger,\mathrm{K}}$ | $\rho = 6$: $r \equiv 1 \pmod 5$; $\rho = 8$: $r \equiv 1 \pmod 7$ (full $\rho = 8$ via `[Kee18]`) |

---

## 6. Small-Case Obstruction at $r = 4$ for $P_6$

At the first value of $r \equiv 4 \pmod 5$, namely $r = 4$ ($4r - 1 = 15$), one might ask whether four $K_5$-factors can cover $E(K_{15})$ (since $4 \cdot 3\binom{5}{2} = 120 \ge 105 = \binom{15}{2}$). The following elementary bound shows that they fall short by at least $3$ edges.

### Proposition 6.1

Any union of four $K_5$-factors on $15$ vertices contains at most $102 < 105 = \binom{15}{2}$ edges.

**Proof.** Let $F_1, F_2, F_3, F_4$ be four $K_5$-factors on $V$ ($|V| = 15$). Each $F_a$ partitions $V$ into three blocks of size $5$ and has $3\binom{5}{2} = 30$ edges. For any pair $1 \le a < b \le 4$, let $m_{ij} := |A_i \cap B_j|$ ($1 \le i, j \le 3$) be the intersection sizes of the blocks of $F_a$ and $F_b$. Then $\sum_{i, j} m_{ij} = 15$ across $9$ nonnegative integers. By convexity of $x \mapsto \binom{x}{2}$, the sum $|E(F_a) \cap E(F_b)| = \sum_{i, j} \binom{m_{ij}}{2}$ is minimized when six entries equal $2$ and three equal $1$, giving
$$|E(F_a) \cap E(F_b)| \ge 6\binom{2}{2} + 3\binom{1}{2} = 6.$$
For each $e \in E(K_{15})$, let $c(e) \in \{0, 1, 2, 3, 4\}$ be the number of factors containing $e$, and let $n_j := |\{e : c(e) = j\}|$ for $j \in \{1, 2, 3, 4\}$. Let $U := n_1 + n_2 + n_3 + n_4 = |E(F_1 \cup F_2 \cup F_3 \cup F_4)|$. Then
$$\sum_{e} c(e) = n_1 + 2 n_2 + 3 n_3 + 4 n_4 = 4 \cdot 30 = 120 \implies 120 - U = n_2 + 2 n_3 + 3 n_4,$$
while summing pairwise intersections over all $\binom{4}{2} = 6$ pairs of factors gives
$$n_2 + 3 n_3 + 6 n_4 = \sum_{e} \binom{c(e)}{2} = \sum_{1 \le a < b \le 4} |E(F_a) \cap E(F_b)| \ge 6 \cdot 6 = 36.$$
Since $n_2 + 3 n_3 + 6 n_4 \le 2(n_2 + 2 n_3 + 3 n_4)$ term by term ($1 \le 2$, $3 \le 4$, $6 \le 6$), we obtain $120 - U \ge 36 / 2 = 18$, and hence $U \le 102 < 105$. $\square$

---

## 7. Scope of Computational Verification

The accompanying standalone Python script `src/verify_short_path_ramsey.py` (invoked via `./verify.sh` under both `python3 -I -B` and `python3 -I -B -O`, using exact integer arithmetic only) provides independent mechanical verification of the finite and algebraic components of this paper:
1. **Check 1:** Verifies the Kopylov reduction identity (2.3) and strict deficit inequalities for all $t \in [5, 100]$ ($k \in [4, 99]$), and performs an exhaustive search over all $9{,}949$ simple graphs with $\ge 9$ edges among all $2^{15} = 32{,}768$ graphs on $6$ vertices using exact bitmask backtracking, confirming $\operatorname{ex}(6, P_6) = 10$ with unique extremal graph $K_5 \sqcup K_1$ ($6$ labeled copies) and $\operatorname{ex}_{\mathrm{conn}}(6, P_6) = 9$.
2. **Check 2:** Verifies the exact edge-defect identity of Theorem 1.1(2) for $t \in [5, 20]$, confirms the exact $+1$ margin for $R_r(P_8) \le 6r - 1$ for all $r \le 500$ with $r \equiv 2, 3 \pmod 7$, verifies every cell of Table 1 and $t \in [5, 20]$ while explicitly enforcing both $k \mid v$ and $g \mid v$ (confirming the exact list of $9$ non-automatic sub-congruence cells in $t \in [5, 10]$), and confirms that all four exact gap-$0$ interior pairs satisfy $g \mid v$ automatically.
3. **Check 3:** Explicitly constructs and verifies edge partitions and $P_t$-freeness (via exact backtracking and structural checks) for $R_6(P_6) = 26$ ($K_{25}$, $300$ edges), $R_7(P_6) = 28$ ($K_{27}$, $351$ edges), $R_9(P_6) = 36$ ($K_{35}$, $595$ edges), and $R_9(P_8) = 53$ ($K_{52}$, $1{,}326$ edges).
4. **Check 4:** Exhaustively checks Lemma 3.1 ($H_{h, g, u}$ longest path $= h + (h + 1)g$) on $9$ concrete small instances.
5. **Check 5:** Verifies all RGDD divisibility conditions, explicit $(k - 3)$-regular leave building blocks ($K_{k-1} \setminus M$ for odd $k$, $K_k \setminus C_k$ for even $k$), and Keevash Theorem 7.9 divisibility conditions across all $k \in [4, 30]$ and all $P_6$ constructions.
6. **Check 6:** Exhaustively enumerates all $231$ nonnegative integer $3 \times 3$ contingency tables with row and column sums $5$, confirming minimum pairwise overlap $6$ and $U \le 102 < 105$ for Proposition 6.1.

The asymptotic existence of the underlying designs for large $r$ rests on the cited theorems of Ray-Chaudhuri–Wilson (`[RCW73]`), Chen–Zhu / Zhu–Chen–Du / Zhu–Du–Zhang / Abel–Greig / Abel–Ge–Greig–Zhu / Abel (`[CZ87]`–`[Abe07]`), Chan–Dukes–Lamken–Ling (`[CDLL13]`), Chowla–Erdős–Straus (`[CES60]`), and—for Theorem 1.3 and the full $r \equiv -1 \pmod k$ closure in Theorem 1.4(3) only—Keevash's preprint (`[Kee18]`, `arXiv:1802.05900v1`).

---

## 8. References

- `[Abe07]` R. J. R. Abel, *Some new near resolvable BIBDs with $k = 7$ and resolvable BIBDs with $k = 5$*, Australas. J. Combin. **37** (2007), 141–146.
- `[AG97]` R. J. R. Abel and M. Greig, *Some new RBIBDs with block size $5$ and PBDs with block sizes $\equiv 1 \pmod 5$*, Australas. J. Combin. **15** (1997), 177–202.
- `[AGGZ01]` R. J. R. Abel, G. Ge, M. Greig, and L. Zhu, *Resolvable balanced incomplete block designs with block size $5$*, J. Statist. Plann. Inference **95** (2001), 49–65.
- `[BGLS08]` P. N. Balister, E. Győri, J. Lehel, and R. H. Schelp, *Connected graphs without long paths*, Discrete Math. **308**(19) (2008), 4487–4494. DOI: `10.1016/j.disc.2007.08.047`.
- `[Bier86]` J. Bierbrauer, *Ramsey numbers for the path with three edges*, European J. Combin. **7** (1986), 205–206. DOI: `10.1016/s0195-6698(86)80022-1`.
- `[CDLL13]` J. H. Chan, P. J. Dukes, E. R. Lamken, and A. C. H. Ling, *The asymptotic existence of resolvable group divisible designs*, J. Combin. Des. **21**(3) (2013), 112–126. DOI: `10.1002/jcd.21315`.
- `[CES60]` S. Chowla, P. Erdős, and E. G. Straus, *On the maximal number of pairwise orthogonal Latin squares of a given order*, Canad. J. Math. **12** (1960), 204–208. DOI: `10.4153/cjm-1960-017-2`.
- `[CZ87]` D. Chen and L. Zhu, *Existence of resolvable balanced incomplete block designs with $k = 5$ and $\lambda = 1$*, Ars Combin. **24** (1987), 185–192.
- `[DLL16]` P. J. Dukes, E. R. Lamken, and A. C. H. Ling, *Resolvable group divisible designs with large groups*, Electron. J. Combin. **23**(4) (2016), #P4.24. DOI: `10.37236/5435`.
- `[EG59]` P. Erdős and T. Gallai, *On maximal paths and circuits of graphs*, Acta Math. Acad. Sci. Hungar. **10** (1959), 337–356. DOI: `10.1007/bf02024498`.
- `[FS75]` R. J. Faudree and R. H. Schelp, *Path Ramsey numbers in multicolorings*, J. Combin. Theory Ser. B **19** (1975), 150–160. DOI: `10.1016/0095-8956(75)90080-5`.
- `[GG67]` L. Gerencsér and A. Gyárfás, *On Ramsey-type problems*, Ann. Univ. Sci. Budapest. Eötvös Sect. Math. **10** (1967), 167–170.
- `[Irv74]` R. W. Irving, *Generalised Ramsey numbers for small graphs*, Discrete Math. **9** (1974), 251–264. DOI: `10.1016/0012-365x(74)90008-9`.
- `[Kee18]` P. Keevash, *The existence of designs II*, preprint, `arXiv:1802.05900v1` (2018), Theorem 7.9.
- `[Kop77]` G. N. Kopylov, *On maximal paths and cycles in a graph*, Dokl. Akad. Nauk SSSR **234**(1) (1977), 19–21; English transl. in Soviet Math. Dokl. **18** (1977), 593–596.
- `[Lind83]` B. Lindström, *Undecided Ramsey-numbers for paths*, Discrete Math. **43** (1983), 111–112.
- `[LMS21]` H. Liu, B. Mohar, and Y. Shi, *Multicoloured Ramsey numbers of the path of length four*, preprint, `arXiv:2108.06477` (2021).
- `[Mac22]` H. F. MacNeish, *Euler squares*, Ann. of Math. **23** (1922), 221–227. DOI: `10.2307/1967920`.
- `[MVA25]` A. Miller, I. Valkov, and R. J. R. Abel, *Combinatorial solutions to the Social Golfer Problem and Social Golfer Problem with Adjacent Group Sizes*, preprint, `arXiv:2507.23376v2` (Nov 2025), Lemma 5.
- `[Rad26]` S. P. Radziszowski, *Small Ramsey numbers*, Electron. J. Combin., Dynamic Survey DS1, Revision #18 (April 24, 2026), §6.4.2.
- `[RCW73]` D. K. Ray-Chaudhuri and R. M. Wilson, *The existence of resolvable block designs*, in *A Survey of Combinatorial Theory* (J. N. Srivastava et al., eds.), North-Holland, Amsterdam (1973), 361–375. DOI: `10.1016/b978-0-7204-2262-7.50035-1`.
- `[Wall81]` W. D. Wallis, *On a Ramsey number for paths*, J. Combin. Inform. System Sci. **6** (1981), 295–296.
- `[YR92]` Y. Yang and P. Rowlinson, *On the third Ramsey numbers of graphs with five edges*, J. Combin. Math. Combin. Comput. **11** (1992), 213–222.
- `[ZCD87]` L. Zhu, D. Chen, and B. Du, *On the existence of $(v, 5, 1)$-resolvable BIBD*, J. Suzhou Univ. **3**(2) (1987), 115–129.
- `[ZDZ91]` L. Zhu, B. Du, and X. Zhang, *A few more RBIBDs with $k = 5$ and $\lambda = 1$*, Discrete Math. **97** (1991), 409–417.
