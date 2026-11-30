# Nonexistence of Butson Hadamard Matrices BH(19, 15): A Computer-Assisted Proof

**Result:** **NO $\mathrm{BH}(19, 15)$ EXISTS** (a computer-assisted proof).

---

## 1. Executive Summary

A Butson Hadamard matrix $H \in \mathrm{BH}(19, 15)$ is a $19 \times 19$ matrix with entries in the group $\Omega_{15} = \langle \zeta_{15} \rangle$ of 15th roots of unity satisfying $H H^* = 19 I_{19}$. In the live Aalto Butson Home table, $\mathrm{BH}(19, 15)$ is listed as Unknown (`U`).

Extending the power-projection, Gram-structure, and finite-field lifting method of Bruzda–Czifra–Nagy–Szöllősi (`arXiv:2611.24322`, 2026), we give a computer-assisted proof that **no $\mathrm{BH}(19, 15)$ exists**. A second, separately written implementation (`second-implementation/REPORT.md`) redid Steps 2, 3 and 4 and obtained the same numbers at every stage. Nothing is formalised in a proof assistant, and the argument has not been peer reviewed. A literature search on 2026-11-30 found no earlier proof, claim or announcement of this case (`paper/literature_search_2026-11-30.md`). The steps:

1. **Control ($n = 16$):** We reproduced `arXiv:2611.24322` Lemma 2.4 (9/9 Gram types), Table 1 (all seed counts, $|R(S)|$, $\omega$; the per-seed data agree as a multiset, the paper lists the seeds in another order), Proposition 2.6 (14 matrices / 1 equivalence class of type `(8, 7, 1)`), and Proposition 2.8 ($\mathbb{F}_5$ rank 240/240) (`0.59 s`).
2. **Admissible Gram Graphs ($n = 19$):** Using zero floating-point arithmetic, we proved that the Gram matrix $A A^* = 24 I_{19} - 5 J_{19} + 15 M$ of any cube-root projection $A = H^{\circ 5} \in \Omega_3^{19\times 19}$ has exactly **19** admissible 19-vertex graphs $M$ up to isomorphism — all block-diagonal ($K_a + K_b + K_c$ with $\alpha(M) \le 3$ and $a \ge 8$). Computed with two exact algorithms in the first implementation (rational $\mathrm{LDL}^\top$; Faddeev–LeVerrier characteristic polynomials with Descartes' rule of signs) and a third time by the second implementation (`second-implementation/step2_audit.py`). The structure lemma behind the enumeration (Lemma 3.4) rests on its written proof; as a test it was also run with `geng` on all 12,113 connected graphs of order $n \le 8$.
3. **Complete Projection Classification ($n = 19$):** Exhaustive generation of $+10$-cliques, by extension with isomorph rejection, proves $a_{\max} = 13$ ($K_{14} = 0$), eliminating the 6 admissible Gram types with $a \ge 14$. Exhaustive clique search over $R_-(S)$ across all seeds $a \in \{8, 9, 10, 11, 12, 13\}$ yields **exactly 6** unique $19 \times 19$ projection classes up to monomial equivalence and conjugation (12 up to monomial equivalence without conjugation): **3** of Gram type `(11, 8)` and **3** of Gram type `(10, 9)`, and **0** for all other 17 admissible Gram types. Computed by two programs in the first implementation, which share the canonical-form routine (C++17 Tomita MCQ on conjugation-reduced seeds, 420,840 raw cliques; and plain-C Östergård `nautycliquer` on non-conjugation seeds, 660,240 raw cliques, 0 unmatched), and reproduced by the separately written classifier of the second implementation (`second-implementation/classify.c`, a different canonical form): the same class counts at every level, 660,240 completions, 12 and 6 classes. That one representative per class suffices is Lemma 4.1 with Corollary 4.2. A double-counting validation without `nauty` (Section 4.3) confirms that the lists of classes are complete.
4. **$\mathbb{F}_5$ Lifting Obstruction ($n = 19$):** Every normal-form lift $H = \overline{A} \circ B$ ($B_{i,k} = \zeta_5^{b_{i,k}}$) satisfies a homogeneous 531-equation linear system over $\mathbb{F}_5$ in 342 variables (no column-product assumption needed).
   - **Classes 1–5** are eliminated directly by exact $\mathbb{F}_5$ dual certificates (`certs/step4_gf5_dual_certs.json`) via the Support-8 Lemma: on a certified $+10$ row pair $(i, j)$, at least 7 (Class 1) or all 13 (Classes 2–5) coordinates of $I(i, j, 0)$ are forced to $b_{i,k} - b_{j,k} \equiv 0 \pmod 5$, leaving at most $6 < 8$ non-zero entries where $\ge 8$ are mandatory.
   - **Class 6** (`(10, 9)`, $\mathbb{F}_5$ rank 304/342, nullity 38) has 50 certified forced-zero entries $b_{i,k} = 0$ ($1 \le i \le 5$, $9 \le k \le 18$) and 25 certified $\mathbb{F}_5$ linear relations cutting the top-left $5 \times 9$ block $b[1..5, 0..8]$ to a 20-dimensional subspace (`certs/class6_gf5_dual_certs.json`), while orthogonality forces every row and every pairwise difference in $b[1..5, 0..8]$ to have exact multiset $\{0^1, 1^2, 2^2, 3^2, 4^2\}$. This system has **0** solutions: (a) by exhaustive search over the 20D subspace (program and output archived in `second-implementation/step4_audit.py`, `second-implementation/step4_audit.out`; the first implementation's search program was not archived), (b) by a Kissat 4.0.4 refutation of `certs/class6_rows1to5.cnf` (zero symmetry breaking) with binary DRAT proof `certs/class6_rows1to5.drat.bin` verified by `drat-trim` (`s VERIFIED`, exit 0) (a CaDiCaL refutation of the same CNF was also verified; its proof file is not archived), and (c) by the second implementation's own CNF encoding of the same problem, refuted by both solvers with verified DRAT proofs.

---

## 2. Step 1: Control Verification ($n = 16$, `arXiv:2611.24322`)

Before touching $n = 19$, we implemented the full $n = 16$ pipeline in `src/step1_control_n16.cpp` (`out/step1_control_n16.txt`, runtime `0.59 s`) and matched the published numbers of `arXiv:2611.24322` (the per-seed triples as a multiset: the paper lists the seeds in another order and prints "−" where the control prints 0):

| Check | `arXiv:2611.24322` | Our `step1_control_n16` | Match |
|---|---:|---:|:---:|
| Lemma 2.4 admissible `(a,b,c)` count | 9 | 9 (`(14,1,1), (11,4,1), (11,3,2), (10,5,1), (10,4,2), (8,7,1), (8,5,3), (7,7,2), (6,5,5)`) | Exact |
| Table 1 `K_1..K_9` (no conjugation) | `1, 1, 6, 10, 10, 13, 7, 3, 0` | `1, 1, 6, 10, 10, 13, 7, 3, 0` | Exact |
| Table 1 `(6,1,0)` / `(6,1,1)` (no conj) | `24` / `18` | `24` / `18` | Exact |
| Table 1 `(6,1,1)` seeds (mod conj) | `10` | `10` | Exact |
| Table 1 `(\|R(S)\|, omega, #8-cliques)` multiset | `(0,0,0), (6,1,0), (9,2,0), (24,5,0), 5x(15,8,2), (21,8,4)` | Identical multiset | Exact |
| Prop. 2.6 total $16\times 16$ matrices / classes | `14` / `1` (`(8, 7, 1)`) | `14` / `1` (`(8, 7, 1)`) | Exact |
| Prop. 2.8 $\mathbb{F}_5$ linear system rank | `240 / 240` | `240 / 240` (375 non-trivial + 1 trivial = 376 eqs) | Exact |

---

## 3. Step 2: Algebraic Setup and Admissible Gram Graphs ($n = 19$)

### 3.1 Normal Form and Unique Vanishing-Sum Decomposition

**Lemma 3.1 (Row Normal Form).** *Every $H \in \mathrm{BH}(19, 15)$ is monomially equivalent to a matrix in normal form: row $0$ is $(1, \dots, 1)$ and $\prod_{k=0}^{18} H_{i,k} = 1$ for every $i \in \{0, \dots, 18\}$.*

*Proof.* Multiply column $k$ by $\overline{H_{0,k}} \in \Omega_{15}$ so row $0$ becomes all-ones. For each row $i \ge 1$, let $p_i = \prod_{k=0}^{18} H_{i,k} \in \Omega_{15}$. Since $19 \cdot 4 = 76 \equiv 1 \pmod{15}$, scaling row $i$ by $p_i^{-4} \in \Omega_{15}$ yields row product $p_i^{-76} p_i = p_i^{-75} = 1$. $\square$

Write $\Omega_{15} = \Omega_3 \times \Omega_5$ via $H = \overline{A} \circ B$, where $\omega = e^{2\pi i/3}$, $\zeta = e^{2\pi i/5}$, $A_{i,k} = \omega^{a_{i,k}} = H_{i,k}^5$ ($a_{i,k} \in \mathbb{Z}_3$), and $B_{i,k} = \zeta^{b_{i,k}} = H_{i,k}^{-9} = H_{i,k}^6$ ($b_{i,k} \in \mathbb{Z}_5$). Indeed $H_{i,k} = H_{i,k}^{16} = (H_{i,k}^{5})^{2} H_{i,k}^{6} = \omega^{-a_{i,k}} \zeta^{b_{i,k}}$. (The reference paper uses the same convention. Every statement below is unchanged if $a$ is replaced by $-a$.) Normal form gives $a_{0,k} = 0$, $b_{0,k} = 0$, $\sum_{k=0}^{18} a_{i,k} \equiv 0 \pmod 3$, and $\sum_{k=0}^{18} b_{i,k} \equiv 0 \pmod 5$ for all $i$.

**Lemma 3.2 (Unique Decomposition of Vanishing Sums of Length 19 in $\Omega_{15}$).** *Let $i \ne j$ be distinct rows of a normal-form $H \in \mathrm{BH}(19, 15)$, and for $r \in \mathbb{Z}_3$, $s \in \mathbb{Z}_5$, let $c_{r,s}$ be the number of indices $k \in \{0, \dots, 18\}$ with $a_{j,k} - a_{i,k} \equiv r \pmod 3$ and $b_{i,k} - b_{j,k} \equiv s \pmod 5$. Then there exist non-negative integers $m_0, \dots, m_4$ with $\sum_{s=0}^4 m_s = 3$ and non-negative integers $d_0, d_1, d_2$ with $d_0 + d_1 + d_2 = 2$ such that $c_{r,s} = m_s + d_r$ for all $r, s$. Moreover, the row-difference counts $(c_0, c_1, c_2)$ of $(a_{j,k} - a_{i,k}) \bmod 3$ satisfy either:*
- *Case A:* $(d_0, d_1, d_2) = (2, 0, 0)$, $(c_0, c_1, c_2) = (13, 3, 3)$, and $\langle A_i, A_j \rangle = +10$; *or*
- *Case B:* $(d_0, d_1, d_2) = (0, 1, 1)$, $(c_0, c_1, c_2) = (3, 8, 8)$, and $\langle A_i, A_j \rangle = -5$.

*Proof.* Since $H_{i,k} \overline{H_{j,k}} = \omega^{a_{j,k} - a_{i,k}} \zeta^{b_{i,k} - b_{j,k}}$, orthogonality $\langle H_i, H_j \rangle = 0$ reads $\sum_{r=0}^2 \omega^{r} f_r(\zeta) = 0$, where $f_r(x) = \sum_{s=0}^4 c_{r,s} x^s \in \mathbb{Z}_{\ge 0}[x]$. Since $[\mathbb{Q}(\zeta_{15}) : \mathbb{Q}(\zeta)] = 2$ with minimal polynomial $1 + \omega + \omega^2 = 0$, this holds iff $f_0(\zeta) = f_1(\zeta) = f_2(\zeta)$ in $\mathbb{Q}(\zeta)$. Since $\Phi_5(x) = 1 + x + x^2 + x^3 + x^4$ is irreducible over $\mathbb{Q}$, $f_r(x) - f_{r'}(x)$ must be an integer multiple of $\Phi_5(x)$, so $c_{r,s} - c_{r',s}$ is independent of $s$. Let $m_s = \min_r c_{r,s} \ge 0$ and $c'_{r,s} = c_{r,s} - m_s \ge 0$. Picking $r^*$ with $c'_{r^*,0} = 0$, independence of $s$ forces $c'_{r^*,s} = 0$ for all $s$, hence $c'_{r,s} = d_r := c'_{r,0} \ge 0$ for all $r, s$. Summing over all $(r, s)$ gives $19 = 3 \sum_{s=0}^4 m_s + 5(d_0 + d_1 + d_2)$. The unique non-negative integer solution to $3\alpha + 5\beta = 19$ is $\alpha = 3, \beta = 2$. Thus $\{d_0, d_1, d_2\}$ is either $\{2, 0, 0\}$ (giving $(c_0, c_1, c_2)$ a permutation of $(13, 3, 3)$) or $\{1, 1, 0\}$ (a permutation of $(8, 8, 3)$). Finally, normal form forces $\sum_k (a_{j,k} - a_{i,k}) \equiv c_1 + 2 c_2 \equiv 0 \pmod 3$. Testing all three permutations of $(13, 3, 3)$ gives $c_1 + 2c_2 \equiv 0, 1, 2 \pmod 3$, leaving only $(13, 3, 3)$ ($\langle A_i, A_j \rangle = 13 + 3\omega + 3\omega^2 = 10$); testing all three permutations of $(8, 8, 3)$ gives $c_1 + 2c_2 \equiv 0, 1, 2 \pmod 3$, leaving only $(3, 8, 8)$ ($\langle A_i, A_j \rangle = 3 + 8\omega + 8\omega^2 = -5$). $\square$

Consequently, the Gram matrix of $A = H^{\circ 5}$ has the exact form
$$G(M) := A A^* = 24 I_{19} - 5 J_{19} + 15 M,$$
where $M$ is the adjacency matrix of a simple 19-vertex graph (edge $i \sim j \iff \langle A_i, A_j \rangle = +10$). Two necessary conditions hold:
1. **Positive semidefiniteness:** $G(M) \succeq 0$ (and hence $G(M[U]) \succeq 0$ for every induced subgraph $M[U]$).
2. **Eisenstein norm determinant:** Since $A \in \mathbb{Z}[\omega]^{19\times 19}$, $\det(G(M)) = |\det A|^2 = N_{\mathbb{Q}(\omega)/\mathbb{Q}}(\det A) = x^2 - xy + y^2$ for some $x, y \in \mathbb{Z}$, which holds iff every prime $p \equiv 2 \pmod 3$ divides $\det(G(M))$ to an even exponent.

### 3.2 Forbidden Induced Subgraphs and Cotree Characterization

Write $J(r, p, q) := K_r \vee (K_p \cup K_q)$ for the join of a clique $K_r$ with the disjoint union of two cliques $K_p \cup K_q$ ($r, p, q \ge 1$).

**Lemma 3.3 (Exact Forbidden Induced Subgraphs).** *Every graph $M$ with $G(M) \succeq 0$ is $(I_5, P_4, C_4, K_{1,3}, J(1,2,2), J(3,1,1), J(2,2,1), J(1,4,1))$-free.*

*Proof.* Each of these 8 graphs has $\det(G(F)) < 0$, verified in exact integer arithmetic by both Bareiss elimination (`src/step2_gram_graphs_n19.py`) and Faddeev–LeVerrier characteristic polynomials (`src/verify_step2_independent.py`):

| Forbidden Subgraph $F$ | $\|V(F)\|$ | Exact $\det(G(F))$ | PSD |
|---|---:|---:|:---:|
| $I_5$ (ensures $\alpha(M) \le 4$) | 5 | $-331{,}776$ | False |
| $P_4$ | 4 | $-3{,}429$ | False |
| $C_4$ | 4 | $-117{,}504$ | False |
| $K_{1,3}$ (claw) | 4 | $-74{,}304$ | False |
| $J(1, 2, 2)$ | 5 | $-123{,}201$ | False |
| $J(3, 1, 1)$ | 5 | $-104{,}976$ | False |
| $J(2, 2, 1)$ | 5 | $-232{,}551$ | False |
| $J(1, 4, 1)$ | 6 | $-518{,}319$ | False |

**Lemma 3.4 (Cotree Characterization).** *Every connected $(P_4, C_4, K_{1,3})$-free graph $C$ is either a clique $K_a$ ($a \ge 1$) or a join $J(r, p, q) = K_r \vee (K_p \cup K_q)$ ($r, p, q \ge 1$).*

*Proof.* Since $C$ is $P_4$-free (a cograph) and connected with $|V(C)| \ge 2$, its complement $\overline{C}$ is disconnected, so $C = C_1 \vee C_2 \vee \dots \vee C_t$ ($t \ge 2$) where each $C_i$ is disconnected or a single vertex. If any $C_i$ has $\alpha(C_i) \ge 3$, then choosing an independent set of size 3 in $C_i$ and one vertex from $C_j$ ($j \ne i$) induces $K_{1,3}$, contradiction. If two distinct parts $C_i, C_j$ each contain a non-edge, choosing one non-edge from each induces $C_4$, contradiction. Thus at most one part $C_1$ is non-complete (and all other parts are $K_1$'s, whose join is $K_r$); and since $C_1$ is disconnected with $\alpha(C_1) = 2$, $C_1$ has exactly two connected components, each with $\alpha = 1$, i.e. $C_1 = K_p \cup K_q$. $\square$

*(Tested, not proved, with `src/verify_cotree_geng.py` against `geng -q -c n` on all 12,113 connected graphs of order $n = 1..8$: 42 $(P_4, C_4, K_{1,3})$-free graphs, 0 violations. For 19 vertices the lemma rests on the proof above.)*

By Lemma 3.3 and Lemma 3.4, any non-clique connected component $J(r, p, q)$ ($p \ge q \ge 1$) of $M$ must satisfy:
- $q = 1$ (since $q \ge 2$ contains $J(1, 2, 2)$),
- $r \le 2$ (since $r \ge 3$ contains $J(3, 1, 1)$),
- if $r = 2$, then $p = 1$ (since $p \ge 2$ contains $J(2, 2, 1)$),
- if $r = 1$, then $p \le 3$ (since $p \ge 4$ contains $J(1, 4, 1)$).

Thus the **only** possible connected components of $M$ are cliques $K_a$ ($\alpha = 1$) and the four non-clique graphs ($\alpha = 2$): $P_3 = J(1,1,1)$ ($\det = 1{,}584$), $K_4 - e = J(2,1,1)$ ($\det = 1{,}296$), Paw $= J(1,2,1)$ ($\det = 7{,}371$), and $J(1,3,1)$ ($\det = 4{,}374$).

### 3.3 Exhaustive Enumeration of All 19 Admissible Gram Graphs

Enumerating all 19-vertex disjoint unions of allowed components with $\alpha(M) \le 4$ produces exactly **127** candidates (`src/step2_gram_graphs_n19.py`, recomputed by `src/verify_step2_independent.py` in the first implementation and by `second-implementation/step2_audit.py` in the second implementation):
- **43** satisfy $G(M) \succeq 0$ (42 block-diagonal, plus 1 non-clique union $K_{16} + P_3$ whose $\det = 2^4 \cdot 3^{33} \cdot 353$ fails the Eisenstein norm condition since $353 \equiv 2 \pmod 3$).
- **19** pass both PSD and Eisenstein norm — **all 19 are block-diagonal** ($K_a + K_b + K_c$ with $\alpha \le 3$ and $a \ge 8$):

| # | Gram Graph $M$ | Blocks `(a,b,c)` | $\alpha(M)$ | Exact $\det(G(M))$ Factorization | Step 3 Status |
|---:|---|---:|---:|---|---|
| 1 | $K_{19}$ | `(19)` | 1 | $3^{36} \cdot 199$ | Eliminated ($a_{\max} = 13$) |
| 2 | $K_{18} + K_1$ | `(18, 1)` | 2 | $3^{36} \cdot 349$ | Eliminated ($a_{\max} = 13$) |
| 3 | $K_{17} + K_2$ | `(17, 2)` | 2 | $3^{35} \cdot 1447$ | Eliminated ($a_{\max} = 13$) |
| 4 | $K_{15} + K_3 + K_1$ | `(15, 3, 1)` | 3 | $2^2 \cdot 3^{36} \cdot 181$ | Eliminated ($a_{\max} = 13$) |
| 5 | $K_{15} + K_2 + K_2$ | `(15, 2, 2)` | 3 | $3^{35} \cdot 13^3$ | Eliminated ($a_{\max} = 13$) |
| 6 | $K_{14} + K_5$ | `(14, 5)` | 2 | $3^{35} \cdot 2347$ | Eliminated ($a_{\max} = 13$) |
| 7 | $K_{13} + K_6$ | `(13, 6)` | 2 | $3^{37} \cdot 283$ | **0 projections** ($\sum\|R\| = 0$) |
| 8 | $K_{12} + K_6 + K_1$ | `(12, 6, 1)` | 3 | $3^{36} \cdot 13 \cdot 73$ | **0 projections** ($\omega_{\max} = 3/7$) |
| 9 | $K_{12} + K_5 + K_2$ | `(12, 5, 2)` | 3 | $3^{35} \cdot 7 \cdot 421$ | **0 projections** ($\omega_{\max} = 3/7$) |
| 10 | $K_{12} + K_4 + K_3$ | `(12, 4, 3)` | 3 | $3^{39} \cdot 37$ | **0 projections** ($\omega_{\max} = 3/7$) |
| 11 | $K_{11} + K_8$ | `(11, 8)` | 2 | $3^{35} \cdot 2797$ | **3 classes** (Classes 1, 2, 3) |
| 12 | $K_{11} + K_6 + K_2$ | `(11, 6, 2)` | 3 | $3^{35} \cdot 19 \cdot 163$ | **0 projections** |
| 13 | $K_{11} + K_5 + K_3$ | `(11, 5, 3)` | 3 | $2^2 \cdot 3^{35} \cdot 13 \cdot 61$ | **0 projections** |
| 14 | $K_{10} + K_9$ | `(10, 9)` | 2 | $3^{36} \cdot 13 \cdot 73$ | **3 classes** (Classes 4, 5, 6) |
| 15 | $K_{10} + K_6 + K_3$ | `(10, 6, 3)` | 3 | $3^{36} \cdot 7 \cdot 157$ | **0 projections** |
| 16 | $K_9 + K_9 + K_1$ | `(9, 9, 1)` | 3 | $2^{10} \cdot 3^{36}$ | **0 projections** |
| 17 | $K_9 + K_5 + K_5$ | `(9, 5, 5)` | 3 | $2^4 \cdot 3^{35} \cdot 7 \cdot 31$ | **0 projections** |
| 18 | $K_8 + K_8 + K_3$ | `(8, 8, 3)` | 3 | $3^{35} \cdot 43 \cdot 79$ | **0 projections** |
| 19 | $K_8 + K_6 + K_5$ | `(8, 6, 5)` | 3 | $3^{35} \cdot 3547$ | **0 projections** |

---

## 4. Step 3: Complete Classification of Cube-Root Projections ($n = 19$)

Because every admissible Gram graph in Section 3.3 is block-diagonal $K_a + K_b + K_c$ with $a \ge 8$, every $19 \times 19$ projection matrix $A$ decomposes into:
- an $a \times 19$ normal-form $+10$-clique $S$ (representing $K_a$, where every pair of rows has difference profile $(13, 3, 3)$), and
- a $(19 - a)$-clique in the compatibility graph $\Gamma_-(S)$ on $R_-(S) = \{r \in \Omega_3^{19} : \langle r, s \rangle = -5 \ \forall s \in S\}$ with edges $r_1 \sim r_2 \iff \langle r_1, r_2 \rangle \in \{-5, +10\}$.

### 4.0 Which Matrices Are Classified, and Why One Representative per Class Suffices

Call $H \in \mathrm{BH}(19, 15)$ *normalised* if it has an all-ones row and every row product is $1$ (the normal form of Lemma 3.1, without insisting that the all-ones row is row $0$), and write $a(H) \in \mathbb{Z}_3^{19 \times 19}$ for the exponent matrix of $H^{\circ 5}$, that is, $H_{i,k}^5 = \omega^{a(H)_{i,k}}$.

Let $\mathcal{P}$ be the set of $19 \times 19$ matrices over $\mathbb{Z}_3$ that contain a zero row, have all row sums $0$, and in which every two distinct rows have difference profile $(13, 3, 3)$ or $(3, 8, 8)$. By Lemma 3.2, $a(H) \in \mathcal{P}$ for every normalised $H$. The rows of a matrix in $\mathcal{P}$ are pairwise distinct, so its zero row is unique; for $a(H)$ it is the row at the position of the all-ones row of $H$. Every $a \in \mathcal{P}$ has one of the 19 Gram graphs of Section 3.3, because the two necessary conditions of Section 3.1 hold for the cube-root matrix $\omega^{a}$ itself, whether or not it comes from a Butson matrix.

Consider the following four operations on $\mathcal{P}$:

1. a permutation of the columns;
2. a permutation of the rows;
3. for a row index $i$: subtraction of row $i$ from every row (change of base row);
4. negation $a \mapsto -a$.

Each operation maps $\mathcal{P}$ to itself: the profiles of row differences and the row sums are preserved, and after operation 3 row $i$ is the zero row. Operations 1, 2 and 4 are bijections of $\mathcal{P}$ whose inverses are of the same kind. Operation 3 is not a bijection of $\mathcal{P}$ (it forgets which row was zero), but each single application can be undone: if $a'$ is obtained from $a$ by subtracting row $i$, and $z$ is the index of the zero row of $a$, then row $z$ of $a'$ is $-a_i$, and subtracting row $z$ from every row of $a'$ gives back $a$. Hence the relation "$a'$ is obtained from $a$ by a finite sequence of operations 1–4" is an equivalence relation on $\mathcal{P}$, written $a \sim a'$. The relation defined in the same way with operations 1–3 only is written $a \sim_0 a'$.

**Lemma 4.1 (The equivalences lift).** *If $H \in \mathrm{BH}(19, 15)$ is normalised and $a(H) \sim a'$, then there is a normalised $H' \in \mathrm{BH}(19, 15)$ with $a(H') = a'$.*

*Proof.* By induction on the number of operations it suffices to treat one operation. For 1 and 2 apply the same permutation to $H$. For 3, multiply column $k$ of $H$ by $\overline{H_{i,k}}$, for every $k$. The result $H'$ is a Butson matrix whose row $i$ is all ones; every row product is multiplied by $\overline{\prod_k H_{i,k}} = 1$, so $H'$ is normalised; and $(H_{j,k} \overline{H_{i,k}})^5 = \omega^{a_{j,k} - a_{i,k}}$, so $a(H')$ is $a(H)$ with row $i$ subtracted from every row. For 4, take the entrywise complex conjugate $\overline{H}$: it is a Butson matrix with the same all-ones row and with row products $\overline{1} = 1$, and $a(\overline{H}) = -a(H)$. $\square$

**Corollary 4.2 (One representative per class suffices).** *Let $R \subset \mathcal{P}$ meet every $\sim$-class of $\mathcal{P}$, each $\rho \in R$ having its zero row first. If for no $\rho \in R$ there is a normalised $H$ with all-ones first row and $a(H) = \rho$, then no $\mathrm{BH}(19, 15)$ exists.*

*Proof.* If a Butson matrix exists, Lemma 3.1 gives a normalised $H$. Its exponent matrix satisfies $a(H) \sim \rho$ for some $\rho \in R$, so by Lemma 4.1 there is a normalised $H'$ with $a(H') = \rho$. The all-ones row of $H'$ is the unique zero row of $\rho$, which is the first. $\square$

Sections 4.1 and 4.2 produce such a set $R$ with six elements (`out/n19_projections.txt`; each of the six matrices lies in $\mathcal{P}$ and has its zero row first, checked directly in `second-implementation/step3_compare.log`). Section 5 shows that none of them is $a(H)$ for a normalised $H$ with all-ones first row: the systems of Section 5 are conditions on $b$ that every such $H$ satisfies ($b_{0,k} = 0$, row sums $0$, Proposition 5.1, Lemma 3.2).

*Why the search of Sections 4.1 and 4.2 meets every class.* Let $a \in \mathcal{P}$. Its Gram graph is a disjoint union of cliques with a largest block of some size $\alpha \ge 8$ (Section 3.3), and $\alpha \le 13$ by Section 4.1. By operations 2 and 3 we may assume that the rows of this block come first and that row $0$ is zero. These $\alpha$ rows then form a $+10$-clique $S$ containing the zero vector, and the other $19 - \alpha$ rows form a $(19 - \alpha)$-clique of $\Gamma_-(S)$. Sets of rows that are pairwise at inner product $+10$ are classified up to operations 1 and 3 (with $i$ in the set) and reordering, with or without operation 4. That classification is complete by induction on the size: if $T$ is a $+10$-clique of size $k$ and $T' \subset T$ has size $k - 1$, then some sequence of operations carries $T'$ to its stored representative and $T$ to that representative with one compatible row added, which the extension step generates. Applying to the whole matrix $a$ the operations that carry $S$ to its stored representative $S_0$ gives an equivalent matrix whose first $\alpha$ rows are $S_0$ and whose remaining rows form a $(19 - \alpha)$-clique of $\Gamma_-(S_0)$. Step 3B enumerates all such cliques for all stored representatives of sizes $8$ to $13$. So $a$ is equivalent to a matrix found there, hence to one of the representatives kept after the final isomorph rejection.

*Remark (relation to monomial equivalence; not used in the proof).* Two matrices $a, a' \in \mathcal{P}$ satisfy $a \sim_0 a'$ if and only if the cube-root matrices $\omega^{a}$ and $\omega^{a'}$ are monomially equivalent. Operations 1–3 are monomial equivalences (operation 3 scales column $k$ by $\omega^{-a_{i,k}}$). Conversely, a monomial equivalence acts on exponents by $a \mapsto P (a + r \mathbf{1}^\top + \mathbf{1} c^\top) Q$ with $r, c \in \mathbb{Z}_3^{19}$ and permutation matrices $P, Q$. If the zero row of the image comes from row $i$ of $a$, then $c^\top = -a_i - r_i \mathbf{1}^\top$, where $a_i$ is row $i$ of $a$, and the row sums of the image, which are $19 (r_j - r_i) \equiv r_j - r_i \pmod 3$, force $r_j = r_i$ for all $j$. So the equivalence is a change of base row followed by permutations. This is why the class counts below can be read as counts up to monomial equivalence ($\sim_0$) and up to monomial equivalence and conjugation ($\sim$).

*Canonical form used by the programs.* The three Step 3 programs of the first implementation compute, for a set of $r$ rows, the `nauty` canonical form of a coloured graph on $2r + 19$ vertices (two adjacent vertices per row, one vertex per column, three colour classes), built from the matrix after subtracting a base row. The form is minimised over all base rows (`src/step3b_classify_projections_n19.cpp`) or over an invariant subset of them, the rows whose $+10$-degree has the smallest multiplicity (`src/step3b_fast_and_save_n19.cpp`, `src/verify_step3_cliquer.c`), and optionally over negation. Inspection of these routines (documented in `second-implementation/REPORT.md`) confirms that the equivalence they realise is exactly $\sim_0$ (or $\sim$ with negation): no row scalings, no transposition, no other Galois maps.

### 4.1 Step 3A: Exact $+10$-Clique Classification ($K_1 \dots K_{14}$)

Two programs of the first implementation — C++17 (`src/step3b_classify_projections_n19.cpp`, classes under $\sim$, that is, with conjugation) and plain C (`src/verify_step3_cliquer.c`, classes under $\sim_0$, without conjugation) — computed all classes of $+10$-cliques by extension with isomorph rejection. They belong to the first implementation and share the canonical-form routine. The separately written classifier of the second implementation (`second-implementation/classify.c`: canonical form of a coloured digraph, no base row) reproduced both rows of the table (`second-implementation/step3_levels.log`):

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `#K_k` (equiv + conj) | 1 | 1 | 6 | 20 | 79 | 152 | 168 | 103 | 82 | 20 | 10 | 3 | 2 | **0** |
| `#K_k` (equiv only, no conj) | 1 | 1 | 10 | 35 | 147 | 285 | 326 | 196 | 153 | 36 | 20 | 6 | 4 | **0** |

Since $K_{14} = 0$, $a_{\max} = 13$, immediately eliminating Gram graphs #1–#6.

### 4.2 Step 3B: Exhaustive Clique Search and Cross-Check Across $a \in \{8..13\}$

| $a$ | Need $19-a$ | Prog 1 seeds (conj) | Prog 1 $\sum\|R\|$ | Prog 1 $\omega_{\max}$ | Prog 1 raw hits | Prog 2 seeds (no-conj) | Prog 2 raw hits (Cliquer) | Unmatched |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 13 | 6 | 2 | 0 | 0 / 6 | 0 | 4 | 0 | 0 |
| 12 | 7 | 3 | 183 | 3 / 7 | 0 | 6 | 0 | 0 |
| 11 | 8 | 10 | 1,520 | 8 / 8 | 7,560 | 20 | 15,120 | 0 |
| 10 | 9 | 20 | 4,406 | 9 / 9 | 50,400 | 36 | 100,800 | 0 |
| 9 | 10 | 82 | 20,001 | 10 / 10 | 120,960 | 153 | 181,440 | 0 |
| 8 | 11 | 103 | 71,757 | 11 / 11 | 241,920 | 196 | 362,880 | 0 |
| **Total** | — | **220** | **97,867** | — | **420,840** | **415** | **660,240** | **0** |

Deduplicating all 420,840 raw matrices in Program 1 (`src/step3b_classify_projections_n19.cpp`, full 19-row canonicalization, `341.27 s`) and `src/step3b_fast_and_save_n19.cpp` (`58.82 s`, 4 threads), as well as all 660,240 raw matrices in Program 2 (`src/verify_step3_cliquer.c`, plain C + Östergård `nautycliquer`, `188.17 s`), yields **exact agreement**:
- **12** unique $19 \times 19$ projection classes up to monomial equivalence without conjugation (6 conjugate pairs).
- **6** unique $19 \times 19$ projection classes up to monomial equivalence and conjugation (`out/n19_projections.txt`):
  - **Classes 1, 2, 3:** Gram type `(11, 8)` (all pass column-profile checks; all have block structure $11 + 8$ on disjoint column subsets of sizes 11 and 8).
  - **Classes 4, 5, 6:** Gram type `(10, 9)` (all pass column-profile checks; all have block structure $10 + 9$ on disjoint column subsets of sizes 10 and 9).
- All raw hits at $a = 9$ and $a = 8$ are equivalent to Classes 4–6 and Classes 1–3 respectively (recovered via their smaller block).

Program 2 reads the six representatives of Program 1 as its reference set, so "Unmatched = 0" in the table compares the two programs of the first implementation; it is not an independent classification. The independent one is the second implementation: its classifier, with its own clique enumeration, found the same numbers of completions for every $a$ (0, 0, 15,120, 100,800, 181,440, 362,880; total 660,240 from 415 seeds) and the same classes, 12 under $\sim_0$ and 6 under $\sim$, each the class of a matrix of `out/n19_projections.txt` or of its negative (`second-implementation/step3_completions.log`, `second-implementation/step3_compare.log`).

The archived outputs `out/step3b_classify_projections_n19.txt` and `out/verify_step3_cliquer.txt` begin with a stray progress line from a file transfer and have CR line ends; apart from that and the timings they equal the outputs of the re-runs in `second-implementation/rerun/`.

### 4.3 Validation by Double Counting, Without `nauty`

All three classification programs above use `nauty` to reject isomorphic copies. A separate validation (`validation/REPORT.md`) checks the result with exact rational arithmetic and no call to `nauty`. Let $V$ be the set of vectors of $\mathbb{Z}_3^{19}$ with sum $0$, let $D_k$ be the set of $k$-subsets of $V$ that are pairwise at inner product $+10$, and let $\Gamma = V \rtimes S_{19}$ act by coordinate permutations and translations. Its orbits on $D_k$ correspond to the $\sim_0$-classes of $+10$-cliques of size $k$.

- **Stabilisers.** $|\mathrm{Stab}_\Gamma(X)|$ is computed for the 1,220 class representatives of sizes 1 to 13 and for the 12 final classes from the formula $N(X) \prod_\tau m_\tau!$, where the $m_\tau$ are the multiplicities of the columns taken up to constants and $N(X)$ is the number of row permutations that preserve the multiset of these column classes; $N(X)$ is found by backtracking. As a comparison only, the orders agree with `nauty` on all 1,232 objects.
- **Level identity.** Let $\mathrm{ext}(X)$ be the number of vectors that extend $X \in D_k$ to an element of $D_{k+1}$. Counting pairs $X \subset Y$ in two ways gives $\sum_{X} \mathrm{ext}(X)/|\mathrm{Stab}(X)| = (k+1) \sum_{Y} 1/|\mathrm{Stab}(Y)|$, the sums running over the representatives of sizes $k$ and $k+1$. It holds exactly for $k = 1, \dots, 13$, with both sides $0$ for $k = 13$. For example $|D_2| = 105{,}114{,}927{,}075{,}480$ and $|D_{13}| = 4{,}568{,}816{,}100{,}738{,}655{,}180{,}800$.
- **Irredundancy.** No two representatives of the same size are equivalent: of 136,395 pairs all but 15 are separated by invariants, and for those 15 a direct search finds no isomorphism. Together with the level identity this proves that the lists are complete: a missing class lowers the right side, a duplicate raises it, and irredundancy excludes that the two cancel.
- **Completions.** The numbers of completions were recounted for all 415 seeds with a separate clique counter; all 415 equal those of the second implementation. The identity $\sum_X \mathrm{comp}(X)/|\mathrm{Stab}(X)| = \sum_Y 1/|\mathrm{Stab}(Y)|$, with the right side over the final classes that have a block of size $a$, holds for every $a$: both sides are $1/1760$ for $a = 11$ and $a = 8$, $1/432$ for $a = 10$ and $a = 9$, and $0$ for $a = 12$ and $a = 13$. So the list of 12 final classes is complete.
- **Planted errors.** Deleting a class, or replacing one by a copy of another (including one with the same stabiliser order and the same extension count), is detected.

The stabilisers of the final classes have orders 7,920 (four classes) and 31,680 (two classes) for type `(11, 8)`, and 4,320 (two classes) and 2,160 (four classes) for type `(10, 9)`.

---

## 5. Step 4: $\mathbb{F}_5$ Lifting Derivation and Non-Liftability Proof

### 5.1 Row-Only $\mathbb{F}_5$ Linear System and Support-8 / Support-4 Obstruction

Let $H = \overline{A} \circ B \in \mathrm{BH}(19, 15)$ be normalised with all-ones first row ($b_{0,k} = 0$, $\sum_{k=0}^{18} b_{i,k} \equiv 0 \pmod 5$ for $i = 1..18$). This yields $18 \times 19 = 342$ variables $b_{i,k} \in \mathbb{F}_5$.

**Proposition 5.1 ($\mathbb{F}_5$ Linear System for $n = 19$).** *For every pair of distinct rows $0 \le i < j \le 18$ and every $r \in \{0, 1, 2\}$, setting $I(i, j, r) = \{k \in \{0..18\} : a_{j,k} - a_{i,k} \equiv r \pmod 3\}$, we have:*
$$\sum_{k \in I(i, j, r)} (b_{i,k} - b_{j,k}) \equiv 0 \pmod 5.$$

*Proof.* By Lemma 3.2, the multiset $M_r = \{b_{i,k} - b_{j,k} \bmod 5 : k \in I(i, j, r)\}$ has multiplicities $c_{r,s} = m_s + d_r$. Since $\sum_{s=0}^4 s \equiv 10 \equiv 0 \pmod 5$, the element-sum $S_{i,j}(r) := \sum_{k \in I(i, j, r)} (b_{i,k} - b_{j,k}) \equiv \sum_{s=0}^4 s m_s \pmod 5$ is independent of $r$. Summing over $r \in \{0, 1, 2\}$ gives $3 S_{i,j}(r) \equiv \sum_{k=0}^{18} (b_{i,k} - b_{j,k}) \equiv 0 - 0 = 0 \pmod 5$, hence $S_{i,j}(r) \equiv 0 \pmod 5$. $\square$

Together with the 18 row-sum equations $\sum_{k=0}^{18} b_{i,k} \equiv 0 \pmod 5$, this defines an exact $531 \times 342$ homogeneous linear system $E_{\mathrm{row}} b \equiv 0 \pmod 5$ (requiring **no** column-product assumptions).

**Lemma 5.2 (Support-8 / Support-4 Obstruction).** *For any normalised lift $H = \overline{A} \circ B \in \mathrm{BH}(19, 15)$ with all-ones first row and any pair of distinct rows $0 \le i < j \le 18$:*
1. *If $\langle A_i, A_j \rangle = +10$ ($|I(i,j,0)| = 13$), then $c_{0,s} = m_s + 2 \ge 2$ for every $s \in \{1, 2, 3, 4\}$, so at least **8** indices $k \in I(i, j, 0)$ satisfy $b_{i,k} - b_{j,k} \not\equiv 0 \pmod 5$. In particular, if $E_{\mathrm{row}} b = 0$ forces $b_{i,k} - b_{j,k} = 0$ on at least 6 indices $k \in I(i, j, 0)$, then $A$ cannot lift.*
2. *If $\langle A_i, A_j \rangle = -5$ ($|I(i,j,1)| = |I(i,j,2)| = 8$), then at least **4** indices in $I(i, j, 1)$ (and 4 in $I(i, j, 2)$) satisfy $b_{i,k} - b_{j,k} \not\equiv 0 \pmod 5$.*

### 5.2 Elimination of Classes 1–5 via Exact $\mathbb{F}_5$ Dual Certificates

For each of Classes 1–5, exact RREF over $\mathbb{F}_5$ (`src/step4_lift_n19.py`) produces explicit dual vectors $y \in \mathbb{F}_5^{531}$ satisfying $y^\top E_{\mathrm{row}} \equiv e_{i,k} - e_{j,k} \pmod 5$ (`certs/step4_gf5_dual_certs.json`), checked by exact integer dot products in the standalone verifier `src/verify_all_certs.py` (part of the first implementation) and again by the second implementation's verifier `second-implementation/step4_audit.py`, which rebuilds the $531 \times 342$ systems from `out/n19_projections.txt` and obtains the same ranks:

| Class | Gram Type | Row-Only $\mathbb{F}_5$ Rank | Nullity | Obstructed Pair $(i, j)$ | Forced-Zero Cols in $I(i,j,0)$ | Max Non-Zeros (Need $\ge 8$) | Verdict |
|---:|---|---:|---:|:---:|---:|---:|:---:|
| 1 | `(11, 8)` | 318 / 342 | 24 | `(0, 1)` | 7 / 13 | 6 < 8 | **UNSAT** (7 dual certs) |
| 2 | `(11, 8)` | 338 / 342 | 4 | `(0, 1)` | 13 / 13 | 0 < 8 | **UNSAT** (13 dual certs) |
| 3 | `(11, 8)` | 326 / 342 | 16 | `(0, 1)` | 13 / 13 | 0 < 8 | **UNSAT** (13 dual certs) |
| 4 | `(10, 9)` | 330 / 342 | 12 | `(10, 15)` | 13 / 13 | 0 < 8 | **UNSAT** (13 dual certs) |
| 5 | `(10, 9)` | 330 / 342 | 12 | `(10, 14)` | 13 / 13 | 0 < 8 | **UNSAT** (13 dual certs) |

*(Adding the 342 column-orthogonality difference equations produces the identical ranks and nullities for all 6 classes.)*

### 5.3 Elimination of Class 6 via Certified $\mathbb{F}_5$ Reduction + Verified DRAT SAT Proofs

For Class 6 (`(10, 9)`, row-only $\mathbb{F}_5$ rank 304/342, nullity 38), exact $\mathbb{F}_5$ dual certificates (`certs/class6_gf5_dual_certs.json`, verified by `src/verify_all_certs.py` and by `second-implementation/step4_audit.py`) prove:
1. **50 forced-zero entries:** $b_{i,k} \equiv 0 \pmod 5$ for all $1 \le i \le 5$ and $9 \le k \le 18$.
   - Since rows $0..5$ of Class 6 are identically $0$ in $A$ on columns $0..8$, for every pair $0 \le i < j \le 5$ all six non-zero differences $a_{j,k} - a_{i,k} \in \{1, 2\}$ lie inside columns $9..18$, where $b_{i,k} - b_{j,k} = 0$.
   - By Lemma 3.2, $m_0 = 3, m_1 = m_2 = m_3 = m_4 = 0$, so on $I(i,j,0)$ (size 13) the multiset of $b_{i,k} - b_{j,k} \bmod 5$ must be $\{0^5, 1^2, 2^2, 3^2, 4^2\}$.
   - Removing the 4 zeros on columns $9..18$ inside $I(i, j, 0)$ leaves the **exact multiset condition $\{0^1, 1^2, 2^2, 3^2, 4^2\}$ on columns $0..8$** for every row $i \in \{1..5\}$ and every pairwise difference $(b_{i,k} - b_{j,k})_{k=0}^8$ ($1 \le i < j \le 5$).
2. **25 linear relations:** The 45 variables $(b_{i,k})_{1 \le i \le 5, \, 0 \le k \le 8}$ satisfy 25 independent sparse $\mathbb{F}_5$ linear equations (cutting them to a 20-dimensional subspace of $\mathbb{F}_5^{45}$), each backed by an explicit dual vector $y \in \mathbb{F}_5^{531}$ verified directly against $E_{\mathrm{row}}$.

This 45-variable system has **no solution**. It was refuted in three ways: by a search that uses no SAT solver (method 1) and through two different CNF encodings (methods 2 and 3):
1. **Direct exhaustive search** over the 20D $\mathbb{F}_5$ subspace. The first implementation reported 648 valid vectors for each of rows 1, 2, 3; 324 compatible `(row 2, row 3, row 4)` triples mod $\mathbb{F}_5^\times$; and **0** compatible `(row 1, row 2, row 3, row 4, row 5)` 5-tuples, but did not archive its program. The archived evidence is the second implementation's program (`second-implementation/step4_audit.py`, output `second-implementation/step4_audit.out`): 648 valid vectors for each of rows 1..5; 12,312 valid pairs for rows (1,2); 3,888 triples for rows (1,2,3); 1,296 triples for rows (2,3,4), which is $4 \times 324$; 1,296 4-tuples for rows 1..4; **0** 5-tuples, in three row orders. That search finds a planted 4-row solution, and model counting on the satisfiable sub-problem of rows 1..4 gives the same 1,296.
2. **Kissat 4.0.4 + `drat-trim`:** Encoded directly with zero symmetry breaking (`src/step4_class6_sat_drat.py`, positive sanity test on rows 2–4 confirmed `s SATISFIABLE`) into `certs/class6_rows1to5.cnf` (3,290 variables, 11,831 clauses, SHA-256 `a406161ecc86e590079465df0658146cc3f415b79fa93a57d7e286cbb7f769a1`). Kissat proved `s UNSATISFIABLE` (`6.06 s`, 316,593 conflicts), producing binary DRAT proof `certs/class6_rows1to5.drat.bin` (21 MB, SHA-256 `e7965fc9fc3f097d91e89476e3f92bd02e0ea87732dbb5c287b9d1cd4b782524`), verified by `drat-trim` (`s VERIFIED`, exit 0, `5.426 s`, 9,565 core clauses, 213,630 core lemmas, 7,610,047 resolution steps; `logs/class6_drat_trim.log`). The first implementation did not log the `drat-trim` revision. The second implementation verified the same proof file with a `drat-trim` built from github.com/marijnheule/drat-trim at commit `2e3b2dc0`, with the same statistics (`second-implementation/sat/archived_drat_check.log`), and its Kissat re-run reproduced the proof file byte for byte. A CaDiCaL run on the same CNF also produced a proof, pure RUP (`0` RAT lemmas in core, 157,012 core lemmas, 5,897,786 resolution steps), verified by `drat-trim` (`s VERIFIED`, exit 0, `4.442 s`; `logs/class6_cadical_drat_trim.log`). That proof file was not archived. The second implementation repeated the run (CaDiCaL 3.1.0, proof of 20,381,667 bytes, SHA-256 in `second-implementation/sat/SHA256`) and verified it with the same statistics (`second-implementation/sat/bundle_cnf_cadical_drat_trim.log`).
3. **A second encoding:** the second implementation's own CNF of the same 45-variable problem (`second-implementation/sat/audit_class6.cnf`, 1,355 variables, 14,311 clauses, SHA-256 `cd85636eda30904bc047bbe97e67c47886c464cd8255e63f0be8d6df9fef2525`) is unsatisfiable by Kissat 4.0.4 (234,976 conflicts) and by CaDiCaL 3.1.0 (378,366 conflicts). Both DRAT proofs were verified by `drat-trim`; the Kissat proof is archived (`second-implementation/sat/audit_class6.kissat.drat`).

Since none of the six representatives is $a(H)$ for a normalised $H$ with all-ones first row, Corollary 4.2 gives: **no $\mathrm{BH}(19, 15)$ exists**. $\square$

---

## 6. Verification Matrix, Reproduction Commands, and Compute Accounting

### 6.1 What is Proved vs. Computed vs. Trusted

- **Written proofs (above):** Lemmas 3.1, 3.2, 3.4 and 4.1 with Corollary 4.2; Proposition 5.1; Lemma 5.2. The stabiliser formula and the counting identities of Section 4.3 are proved in `validation/REPORT.md`.
- **Exact computations with certificates that a small separate program can check:**
  - Step 4 Classes 1–5: exact $\mathbb{F}_5$ dual certificates, checked by `src/verify_all_certs.py` and by `second-implementation/step4_audit.py`.
  - Step 4 Class 6: 50 + 25 exact $\mathbb{F}_5$ dual certificates (same two checkers), and DRAT refutations of two CNF encodings checked by `drat-trim`.
- **Exact recomputation without certificates:**
  - Step 2 (forbidden subgraphs, positive semidefiniteness, norm condition): integer and rational arithmetic only, two algorithms in the first implementation (rational $\mathrm{LDL}^\top$; Faddeev–LeVerrier with Descartes) and one in the second implementation. The three agree on the 127 candidates, the 43 positive semidefinite ones and the 19 admissible ones.
- **Exhaustive searches:**
  - Step 3A ($K_1..K_{14}$, $K_{14} = 0$) and Step 3B (completions for $a = 8..13$, six classes): two programs of the first implementation with a shared canonical-form routine (C++17 Tomita MCQ, `src/step3b_classify_projections_n19.cpp` + `src/step3b_fast_and_save_n19.cpp`; plain-C Östergård `nautycliquer` without conjugation, `src/verify_step3_cliquer.c`), and the separately written classifier of the second implementation with a different canonical form (`second-implementation/classify.c`). All three use `nauty` for isomorph rejection. The completeness of the resulting lists is validated without `nauty`: exact double counting, irredundancy by direct search, and a separate recount of all completions (Section 4.3, `validation/`).
- **Trusted:** the C and C++ compilers, integer and rational arithmetic in Python and numpy, and `drat-trim` (commit `2e3b2dc0` in the second implementation). `nauty` 2.9.3 is used by all three classification programs (with different graph encodings in the first and second implementations), but by Section 4.3 the completeness of the classification does not depend on it; `geng` and `cliquer` serve as cross-checks. Kissat 4.0.4 and CaDiCaL 3.1.0 are trusted only through their checked proofs.
- **Not done:** no part of the argument is formalised in a proof assistant, and it has not been peer reviewed.

### 6.2 Reproduction Commands

For one-command verification (checksums, linear certificates, exact Step 2 recomputation, and the `nauty`-free double-counting validation), run `./verify.sh` from the root directory.

To rerun the full first-implementation pipeline, run the commands below in a **copy** of the directory, not in place: `src/step3b_fast_and_save_n19.cpp` rewrites `out/n19_projections.txt`, and the Step 4 scripts rewrite files in `certs/` and `out/`. Afterwards compare the copy with `sha256sum -c CHECKSUMS.sha256`; the second implementation did this and reproduced the JSON, certificate and CNF files byte for byte. `src/step4_lift_n19.py` carries the six matrices in its source instead of reading `out/n19_projections.txt` (`src/step4_class6_sat_drat.py` imports them from there); the embedded matrices are identical to the file, and `src/verify_all_certs.py` and `second-implementation/step4_audit.py` read the file. The programs of the second implementation are listed in `second-implementation/REPORT.md`, section "Files".

```bash
# Step 1: n=16 control (requires nauty)
clang++ -O3 -std=c++17 -DMAXN=64 -I<nauty_inc> src/step1_control_n16.cpp <libnauty1.a> -o step1_control_n16
./step1_control_n16

# Step 2: n=19 admissible Gram graphs + second algorithm (Faddeev-LeVerrier) + geng test of the structure lemma
python3 src/step2_gram_graphs_n19.py
python3 src/verify_step2_independent.py
python3 src/verify_cotree_geng.py

# Step 3: n=19 projection classification (Program 1: C++17 MCQ; Program 2: plain C Cliquer)
clang++ -O3 -std=c++17 -pthread -DMAXN=64 -I<nauty_inc> src/step3b_fast_and_save_n19.cpp <libnauty1.a> -o step3b_fast_and_save_n19
./step3b_fast_and_save_n19 out/n19_projections.txt 4
clang -O3 -DMAXN=64 -I<nauty_inc> src/verify_step3_cliquer.c <libnauty1.a> -o verify_step3_cliquer
./verify_step3_cliquer out/n19_projections.txt

# Step 4: GF(5) lifting, dual certificates, Class 6 CNF + DRAT verification, standalone checker
python3 src/step4_lift_n19.py
python3 src/step4_class6_sat_drat.py
drat-trim certs/class6_rows1to5.cnf certs/class6_rows1to5.drat.bin -w
python3 src/verify_all_certs.py
```

### 6.3 Compute Accounting

Total wall time across all runs: ~12 minutes (CPU only, $\le 4$ cores). Key runtimes:
- `src/step1_control_n16.cpp`: `0.59 s`
- `src/step2_gram_graphs_n19.py`: `0.32 s`; `src/verify_step2_independent.py`: `~2 s`; `src/verify_cotree_geng.py`: `~2 s`
- `src/step3b_classify_projections_n19.cpp` (1 thread, full 19-row canon): `341.27 s` (`29.1 s` search + `312 s` dedup)
- `src/step3b_fast_and_save_n19.cpp` (4 threads, Gram-degree canon): `58.82 s`
- `src/verify_step3_cliquer.c` (1 thread, plain C, no-conj seeds + Östergård Cliquer): `188.17 s`
- `src/step4_lift_n19.py`: `~35 s`; `src/step4_class6_sat_drat.py`: `~4 s`; `src/verify_all_certs.py`: `~1 s`
- `kissat` on `certs/class6_rows1to5.cnf`: `6.06 s` + `drat-trim`: `5.43 s`
- `cadical` on `certs/class6_rows1to5.cnf`: `~5 s` + `drat-trim`: `4.44 s`
