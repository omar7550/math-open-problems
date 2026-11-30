# Four-Class Association Scheme Double Covers of $T(8) = \mathrm{SRG}(28,12,6,4)$ (First Part)

*Where this write-up overlaps with the main write-up (in particular the symmetric Seidel-matrix lemma and the non-existence proof for $T(8)$ and $T(12)$, as well as the prior-work accounting for $\overline{L_2(n)}$ and the $(5,1)$ cover of $T(8)$), [`paper/note.md`](note.md) is the governing reference.*

**Primary Source:** P. Cesarz and J. Williford, *Four class association scheme double covers of strongly regular graphs*, `arXiv:2610.05420` (v1, 4 Oct 2026).

---

## 1. Main Verdict

**NO.** The triangular graph $T(8) = \mathrm{SRG}(28, 12, 6, 4)$ admits **no** symmetric signing $S \in \{-1, 0, 1\}^{28 \times 28}$ supported on $E(T(8))$ with $S^2 = 12 I_{28}$. Together with the inconsistency of the $\mathbb{F}_2$ parity system on the three Chang graphs (the paper's own statement, "only T(8) gives a consistent linear system", reproduced here by computation), this resolves the open row

> `? | [28,12,6,4] | only T(8) feasible`

of Table 1 of `arXiv:2610.05420` negatively (`-`): **no $\mathrm{SRG}(28,12,6,4)$ admits a 4-class association scheme double cover with $\lambda_1 = \lambda_2 = 3$.**

Furthermore, the only other feasible parameter pair $(\lambda_1, \lambda_2)$ with $\lambda_1 \ge \lambda_2$ for $\mathrm{SRG}(28,12,6,4)$ is $(\lambda_1, \lambda_2) = (5, 1)$ (Table 2 of `arXiv:2610.05420`). Both computational methods of this part find that $T(8)$ admits **exactly one** switching class of symmetric signings for $(5, 1)$ (the ordered-pairs cover of Section 2.4 of `arXiv:2610.05420`), while the three Chang graphs have inconsistent $\mathbb{F}_2$ parity systems for $(5, 1)$ as well. Hence the ordered-pairs cover is the unique 4-class association scheme double cover of any $\mathrm{SRG}(28,12,6,4)$ across all feasible $(\lambda_1, \lambda_2)$, up to isomorphism and with $\lambda_1 \ge \lambda_2$. Within this first part, this uniqueness and the exclusion of the Chang graphs are computational results (two programs of this part, confirmed by the separately written CNF with DRAT proofs checked by `drat-trim` in `second-check/first-part/`, summarized in [`second-check/README.md`](../second-check/README.md)); a direct hand proof of uniqueness for all $T(n)$ ($n \ge 5$) is given in Theorem A.2 of [`paper/note.md`](note.md). The uniqueness goes beyond the paper, whose Table 2 lists the row as `+`. The signing itself is known: it is the paper's ordered-pairs cover, the signed graph $-\Lambda(K_8^+)$ of Proposition 3.1 of Ramezani (`arXiv:1909.06817`), and a rank-2 regular weight in Sankey (1997).

In addition (Section 6), the same $K_{n-1}$ symmetric Seidel-matrix obstruction proves nonexistence for $T(n)$ for **every** $n \equiv 0 \pmod 4$ with $n \ge 8$, settling Table 1 row `? | [66,20,10,4]` (the unique $T(12)$) negatively (`-`), while the Kronecker conference-matrix construction $S = C_n \otimes C_n$ settles three further open rows of Table 1 positively (`+`): `[36,25,16,20]` ($\overline{L_2(6)}$), `[64,49,36,42]` ($\overline{L_2(8)}$), and `[100,81,64,72]` ($\overline{L_2(10)}$). As documented in Section 4.3 and in [`paper/note.md`](note.md) Sections 1.2 and 5, the symmetric conference covers for $n = 6$ and $n = 10$ are already in A. D. Sankey (*Israel J. Math.* 95 (1996), §4.1–4.2), and the skew case $n = 8$ follows directly from classical Kronecker products of weighing matrices and Hong–Lai–Liu (2021, Cor. 3.5).

---

## 2. Background from `arXiv:2610.05420`

### 2.1 Definition of a 4-Class Double Cover and Theorem 1

Let $\Gamma = (V, E)$ be a primitive strongly regular graph with parameters $(v, k, \lambda, \mu)$ and adjacency matrix $A$. A double cover $\hat{\Gamma}$ of $\Gamma$ is encoded by an edge signing $\sigma: E \to \{+, -\}$ (equivalently, a symmetric signed adjacency matrix $S \in \{-1, 0, 1\}^{v \times v}$ with $|S| = A$, written $S = A^+ - A^-$ where $A = A^+ + A^-$). On the vertex set $\hat{V} = V \times \{1, 2\}$, define four symmetric graphs partitioning the edges of $K_{2v}$:
- $R_1 = \hat{\Gamma}$: $(x, i) \sim (y, i)$ if $S_{xy} = +1$, and $(x, i) \sim (y, 3-i)$ if $S_{xy} = -1$; adjacency matrix $A_1 = \begin{pmatrix} A^+ & A^- \\ A^- & A^+ \end{pmatrix}$.
- $R_2 = \overline{\Gamma}$: $(x, i) \sim (y, j)$ iff $x \neq y$ and $x \nsim y$ in $\Gamma$; adjacency matrix $A_2 = J_2 \otimes (J_v - I_v - A)$.
- $R_3 = \check{\Gamma}$: obtained from $\hat{\Gamma}$ by reversing all edge signs; adjacency matrix $A_3 = \begin{pmatrix} A^- & A^+ \\ A^+ & A^- \end{pmatrix}$.
- $R_4 = \Gamma^-$: the antipodal matching $(x, 1) \sim (x, 2)$; adjacency matrix $A_4 = (J_2 - I_2) \otimes I_v$.

**Theorem 1 (Cesarz–Williford, `arXiv:2610.05420`, Section 2.3).** *The graphs $\hat{\Gamma}, \overline{\Gamma}, \check{\Gamma}, \Gamma^-$ form the relations of a 4-class symmetric association scheme if and only if $p_{11}^1$ and $p_{11}^2$ are well-defined: every adjacent pair in $\hat{\Gamma}$ has the same number $\lambda_1 = p_{11}^1$ of common neighbors in $\hat{\Gamma}$, and every pair of vertices in $\hat{\Gamma}$ whose projections in $\Gamma$ are distinct and non-adjacent has the same number $p_{11}^2$ of common neighbors in $\hat{\Gamma}$.*

### 2.2 Exact Matrix Characterization for General $(\lambda_1, \lambda_2)$

Write $\lambda_2 = p_{11}^3 = \lambda - \lambda_1$. Compute:
$$A_1^2 = \begin{pmatrix} (A^+)^2 + (A^-)^2 & A^+ A^- + A^- A^+ \\ A^- A^+ + A^+ A^- & (A^+)^2 + (A^-)^2 \end{pmatrix},$$
while
$$((A^+)^2 + (A^-)^2) + (A^+ A^- + A^- A^+) = A^2 = k I_v + \lambda A + \mu \overline{A},$$
$$((A^+)^2 + (A^-)^2) - (A^+ A^- + A^- A^+) = (A^+ - A^-)^2 = S^2.$$
For distinct $x, y \in V$:
- If $x \nsim y$: both $(x,1) \sim_2 (y,1)$ and $(x,1) \sim_2 (y,2)$ lie in $R_2$, so $p_{11}^2$ is well-defined iff both $((A^+)^2 + (A^-)^2)_{xy}$ and $(A^+ A^- + A^- A^+)_{xy}$ equal $\mu/2$, i.e. $(S^2)_{xy} = 0$ (which requires $\mu$ even).
- If $x \sim y$ and $S_{xy} = +1$: $(x,1) \sim_1 (y,1)$ and $(x,1) \sim_3 (y,2)$, so we need $((A^+)^2 + (A^-)^2)_{xy} = \lambda_1$ and $(A^+ A^- + A^- A^+)_{xy} = \lambda_2$, i.e. $(S^2)_{xy} = \lambda_1 - \lambda_2 = (\lambda_1 - \lambda_2) S_{xy}$.
- If $x \sim y$ and $S_{xy} = -1$: $(x,1) \sim_1 (y,2)$ and $(x,1) \sim_3 (y,1)$, so we need $(A^+ A^- + A^- A^+)_{xy} = \lambda_1$ and $((A^+)^2 + (A^-)^2)_{xy} = \lambda_2$, i.e. $(S^2)_{xy} = \lambda_2 - \lambda_1 = (\lambda_1 - \lambda_2) S_{xy}$.
- Diagonal: $(S^2)_{xx} = k$ holds automatically for every signing $S$ of a $k$-regular graph.

Therefore, a symmetric signing $S$ of $\Gamma$ produces a 4-class double cover with parameters $(\lambda_1, \lambda_2)$ ($\lambda_1 + \lambda_2 = \lambda$) **if and only if**
$$S^2 = k I_v + (\lambda_1 - \lambda_2) S.$$
In the case $\lambda_1 = \lambda_2 = \lambda/2$ (Table 1 of `arXiv:2610.05420`), this reduces to $S^2 = k I_v$.

### 2.3 Feasible $(\lambda_1, \lambda_2)$ for $\mathrm{SRG}(28, 12, 6, 4)$

Without loss of generality (swapping $\hat{\Gamma}$ and $\check{\Gamma}$ if needed), take $\lambda_1 \ge \lambda_2 \ge 0$ with $\lambda_1 + \lambda_2 = 6$, so $l = \lambda_1 - \lambda_2 \in \{0, 2, 4, 6\}$.
- By Theorem 4 (Section 6 of `arXiv:2610.05420`), if $\lambda_1 \neq \lambda_2$, then $l^2 + 4k = l^2 + 48$ must be a perfect square:
  - $l = 2$: $4 + 48 = 52$ (not a square),
  - $l = 4$: $16 + 48 = 64 = 8^2 \implies (\lambda_1, \lambda_2) = (5, 1)$ (Table 2, `+`, Section 2.4),
  - $l = 6$: $36 + 48 = 84$ (not a square).
- For $l = 0$: $(\lambda_1, \lambda_2) = (3, 3)$, i.e. $S^2 = 12 I_{28}$ (Table 1, `?`).

Thus $(3, 3)$ and $(5, 1)$ are the **only** feasible parameter pairs for $\mathrm{SRG}(28, 12, 6, 4)$.

### 2.4 Theorem 2 ($\mathbb{F}_2$ Linear System) and the Authors' Method

Encoding $\sigma(e) = +$ as $x_e = 0 \in \mathbb{F}_2$ and $\sigma(e) = -$ as $x_e = 1 \in \mathbb{F}_2$, the bundle $B(u, v)$ is the set of $2 |N(u) \cap N(v)|$ edges on two-paths between $u$ and $v$, and $B^+(u, v) = B(u, v) \cup \{\{u, v\}\}$ for edges. Theorem 2 of `arXiv:2610.05420` states that any 4-class double cover satisfies:
- $S_1$: $\sum_{e \in B(u, v)} x_e \equiv \frac{\mu}{2} \pmod 2$ for every non-edge $\{u, v\}$;
- $S_2$ (if $\lambda$ is even): $\sum_{e \in B(u, v)} x_e \equiv \lambda_2 \pmod 2$ for every edge $\{u, v\}$;
- $S_3$ (if $\lambda$ is odd): $\sum_{e \in B^+(u, v)} x_e \equiv \lambda_2 \pmod 2$ for every edge $\{u, v\}$.

In Section 5 (Notes to Table 1), Cesarz and Williford fix all edges of a spanning tree to $0$ (by vertex switching), compute the $\mathbb{F}_2$ solution space in Magma/GAP, and exhaustively search the resulting affine space for $\mathrm{SRG}(16, 9, 4, 6)$ (dimension 14).

### 2.5 Inventory of Open (`?`) Rows in Tables 1 and 2 of `arXiv:2610.05420`

**Table 1 ($\lambda_1 = \lambda_2$, 25 open rows marked `?`, quoted from `arXiv:2610.05420` v1):**

| # | SRG $[v, k, \lambda, \mu]$ | Paper Note (quoted from `arXiv:2610.05420` v1; parentheses: added here) | # | SRG $[v, k, \lambda, \mu]$ | Paper Note (quoted from `arXiv:2610.05420` v1; parentheses: added here) |
|---|---|---|---|---|---|
| 1 | `[28, 12, 6, 4]` | only $T(8)$ feasible | 14 | `[96, 76, 60, 60]` | |
| 2 | `[36, 25, 16, 20]` | (unique $\overline{L_2(6)}$) | 15 | `[96, 20, 4, 4]` | |
| 3 | `[36, 21, 12, 12]` | | 16 | `[96, 60, 38, 36]` | SRG unknown |
| 4 | `[36, 20, 10, 12]` | 3900 feasible | 17 | `[100, 81, 64, 72]` | (unique $\overline{L_2(10)}$) |
| 5 | `[56, 45, 36, 36]` | (unique $\overline{\text{Gewirtz}}$) | 18 | `[100, 77, 60, 56]` | (unique $\overline{\text{Higman-Sims}}$) |
| 6 | `[64, 49, 36, 42]` | (unique $\overline{L_2(8)}$) | 19 | `[100, 72, 50, 56]` | |
| 7 | `[64, 45, 32, 30]` | | 20 | `[100, 33, 8, 12]` | SRG unknown |
| 8 | `[64, 21, 8, 6]` | | 21 | `[100, 66, 44, 42]` | SRG unknown |
| 9 | `[64, 42, 26, 30]` | no rank 3 | 22 | `[100, 36, 14, 12]` | |
| 10 | `[64, 36, 20, 20]` | | 23 | `[100, 44, 18, 20]` | |
| 11 | `[64, 28, 12, 12]` | | 24 | `[100, 45, 20, 20]` | |
| 12 | `[66, 20, 10, 4]` | (unique $T(12)$) | 25 | `[100, 54, 28, 30]` | |
| 13 | `[66, 45, 28, 36]` | (unique $\overline{T(12)}$) | | | |

*(Total: 25 open `?` rows in Table 1: `[28,12,6,4]`, `[36,25,16,20]`, `[36,21,12,12]`, `[36,20,10,12]`, `[56,45,36,36]`, `[64,49,36,42]`, `[64,45,32,30]`, `[64,21,8,6]`, `[64,42,26,30]`, `[64,36,20,20]`, `[64,28,12,12]`, `[66,20,10,4]`, `[66,45,28,36]`, `[96,76,60,60]`, `[96,20,4,4]`, `[96,60,38,36]`, `[100,81,64,72]`, `[100,77,60,56]`, `[100,72,50,56]`, `[100,33,8,12]`, `[100,66,44,42]`, `[100,36,14,12]`, `[100,44,18,20]`, `[100,45,20,20]`, `[100,54,28,30]`.)*

**Table 2 ($\lambda_1 \neq \lambda_2$, 14 open rows marked `?`, quoted from `arXiv:2610.05420` v1):**
`[40,27,18,18] [12,6,6,12]` (all feasible), `[45,32,22,24] [13,9,4,12]` (77 feasible), `[56,45,36,36] [20,16,4,14]` (Gewirtz, feasible), `[57,32,16,20] [10,6,4,12]`, `[63,32,16,16] [10,6,4,12]`, `[64,27,10,12] [8,2,6,12]`, `[81,50,31,30] [18,13,5,15]`, `[85,64,48,48] [30,18,12,20]`, `[85,54,33,36] [18,15,3,15]` (SRG unknown), `[96,75,58,60] [34,24,10,20]`, `[96,35,10,14] [6,4,2,12]` (SRG unknown), `[96,60,38,36] [21,17,4,16]` (SRG unknown), `[99,56,28,36] [19,9,10,18]` (SRG unknown), `[100,27,10,6] [8,2,6,12]`.

---

## 3. Controls

All four controls were verified in exact integer and $\mathbb{F}_2$ arithmetic (`src/verify_controls.py`, `src/method_a_gf2_search.py`, `src/method_b_sat_cnf.py`) before concluding on $T(8)$.

| Control | Graph & Parameters | Paper / Source Claim | Computed (Method A) | Computed (Method B) | Match |
|---|---|---|---|---|---|
| **(a)** | $\overline{L_2(4)} = \mathrm{SRG}(16,9,4,6)$, $(\lambda_1,\lambda_2)=(2,2)$ | Paper: $\dim = 14$, 3 covers, one of them Schurian with a group of order 1152. (The orders 72 and 48 are computed here; the paper does not state them.) | $\dim = 14$, 82 tree-norm signings $\to$ 3 orbits (sizes 2, 32, 48), $\|\mathrm{Aut}(\hat{\Gamma})\| = 1152, 72, 48$ | 82 tree-norm signings | Exact |
| **(a')** | $\overline{\text{Shrikhande}} = \mathrm{SRG}(16,9,4,6)$, $(2,2)$ | No covers | Parity system inconsistent | — | Exact |
| **(b1)** | Clebsch $\mathrm{SRG}(16,5,0,2)$, $(0,0)$ | Unique cover (`!`, Wells graph) | $\dim = 1$, 2 signings ($S, -S$) $\to$ unique Wells graph | 2 tree-norm signings | Exact |
| **(b2)** | $\overline{\text{Clebsch}}$ `[16,10,6,6]`, $L_2(4)$ & Shrikhande `[16,6,2,2]`, $\overline{T(8)}$ `[28,15,6,10]`, 3 Chang graphs `[28,12,6,4]` | `-` (Theorem 2 / Cor. 7 / only $T(8)$ feasible) | All 7 parity systems inconsistent (0 covers) | — | Exact |
| **(c)** | $T(8)$ `[28,12,6,4]`, $(5,1)$ | `+` (Section 2.4; $S^2 = 12I + 4S$, eigs $6, -2$) | $\dim = 35$, **1** tree-norm signing; $S^2 = 12I + 4S$, $\mathrm{tr}(S)=0 \implies 6^{(7)}, (-2)^{(21)}$ | **1** tree-norm signing | Exact |
| **(d)** | Figure 5 of `arXiv:2202.01369` ($W$) | $WW^T = 12I$, $|W| = T(8)$, not symmetric / not symmetrizable | Verified $WW^T = 12I$, explicit bijection $|W| \cong T(8)$, 92/168 asymmetric pairs, odd triangle $(0,16,17)$ | — | Exact |

**Notes on Controls (a) and (d):**
- In Control (a), antipodal pairs $\{(x,1),(x,2)\}$ are the unique distinct pairs with $0$ common neighbors in $\hat{\Gamma}$ (all other pairs have $\lambda_1 = \lambda_2 = 2$ or $\mu/2 = 3$ common neighbors), so $\mathrm{Aut}(\hat{\Gamma})$ preserves the fiber partition and projects onto $\mathrm{Stab}_{\mathrm{Aut}(\Gamma)}([S])$ with kernel of order $2$ (the fiber swap). Since $|\mathrm{Aut}(\overline{L_2(4)})| = 1152$, the three orbits of sizes $2, 32, 48$ give $|\mathrm{Aut}(\hat{\Gamma})| = 2 \cdot (1152/\text{orbit size}) = 1152, 72, 48$, which were also cross-checked via `nauty`/`dreadnaut` on the 32-vertex graphs. Moreover, $C_4 \otimes C_4$ (where $C_4$ is the skew-symmetric Paley conference matrix of order 4) lies in the unique order-1152 class.
- In Control (d), symmetrizability by diagonal sign matrices $D_1, D_2$ requires $(D_1 W D_2)_{ij} = (D_1 W D_2)_{ji}$, i.e. $z_i z_j = W_{ij} W_{ji}$ for all edges $\{i, j\}$ where $z_i = (D_1)_{ii}(D_2)_{ii} \in \{\pm 1\}$. In the transcribed matrix of Figure 5 (0-indexed, in `make_kps_fig5_matrix()` of `src/srg_library.py`), vertices $(0, 16, 17)$ form a triangle in $|W|$ with $W_{0,16} W_{16,0} = (+1)(+1) = +1$, $W_{0,17} W_{17,0} = (+1)(+1) = +1$, and $W_{16,17} W_{17,16} = (+1)(-1) = -1$. Multiplying around the triangle gives $(z_0 z_{16} z_{17})^2 = -1$, a contradiction.

---

## 4. Proofs of Reductions and the Elementary Obstruction Theorem

### 4.1 Justification of Spanning-Tree Switching Normalization

Let $T$ be any spanning tree of a connected graph $\Gamma = (V, E)$, rooted at vertex $0$. For any signing $S$ of $\Gamma$, define diagonal signs $d_v \in \{\pm 1\}$ uniquely by $d_0 = 1$ and $d_u d_v = S_{uv}$ along each tree edge $\{u, v\} \in T$ (walking BFS from $0$). Setting $D = \mathrm{diag}(d_v)$, the switched signing $S' = D S D$ satisfies $S'_{uv} = +1$ on every edge of $T$, $|S'| = |S|$, $(S')^T = S'$, and $(S')^2 = D S^2 D = k I + (\lambda_1 - \lambda_2) S'$ iff $S^2 = k I + (\lambda_1 - \lambda_2) S$. Conversely, two signings $S, S'$ with $+1$ on all edges of $T$ are switching-equivalent iff $S' = D S D$ with $d_u d_v = +1$ on all tree edges, hence $D = \pm I$ and $S' = S$. Thus tree-normalized signings are in exact bijection with switching classes of signings.

### 4.2 Elementary Linear-Algebra Proof of Nonexistence for $T(4s)$ ($s \ge 2$)

**Theorem (Symmetric Seidel-Matrix Obstruction for $m = 4t + 3 \ge 7$).** *Let $m = 4t + 3$ with integer $t \ge 1$. There is no $m \times m$ symmetric matrix $M$ with zero diagonal and off-diagonal entries in $\{-1, +1\}$ such that $(M^2)_{ij} \in \{-1, +1\}$ for all $i \neq j$.*

*Proof.* Suppose such a matrix $M$ exists. Switching $M \mapsto D M D$ with $D = \mathrm{diag}(\pm 1)$ conjugates $M^2 \mapsto D M^2 D$ and preserves $(M^2)_{ij} \in \{-1, +1\}$ for $i \neq j$. Switch so row $0$ and column $0$ have all off-diagonal entries $+1$:
$$M = \begin{pmatrix} 0 & \mathbf{1}^T \\ \mathbf{1} & N \end{pmatrix}, \qquad N = J - I - 2A,$$
where $A$ is the $(0, 1)$ symmetric adjacency matrix of a graph $G$ on $4t + 2$ vertices with degrees $d_i = (A\mathbf{1})_i$.

1. **Row 0 of $M^2$:** For $1 \le i \le 4t + 2$, $(M^2)_{0i} = \sum_{j \neq i} N_{ij} = (4t + 1) - 2 d_i \in \{-1, +1\}$, so $d_i \in \{2t, 2t + 1\}$. Define $u \in \{0, 1\}^{4t+2}$ by $u_i = d_i - 2t$, so $A\mathbf{1} = 2t \mathbf{1} + u$, and put $k = \mathbf{1}^T u \in \{0, 1, \dots, 4t + 2\}$.
2. **Off-diagonal of $M^2$:** For $1 \le i \neq j \le 4t + 2$, expanding $N^2 = (J - I - 2A)^2 = 4t J + I - 2(J-I)A - 2A(J-I) + 4A^2$ gives
   $$(M^2)_{ij} = 1 + (N^2)_{ij} = 1 + 4t - 2(d_i + d_j - 2 A_{ij}) + 4(A^2)_{ij} = 1 - 4t - 2(u_i + u_j) + 4(A^2 + A)_{ij}.$$
   Since $(M^2)_{ij} \in \{-1, +1\}$ and $4(A^2 + A)_{ij} - 4t \equiv 0 \pmod 4$:
   - if $u_i + u_j = 0$: $4(A^2 + A)_{ij} - 4t \in \{-2, 0\} \implies (A^2 + A)_{ij} = t = t + u_i u_j$;
   - if $u_i + u_j = 1$: $4(A^2 + A)_{ij} - 4t \in \{0, 2\} \implies (A^2 + A)_{ij} = t = t + u_i u_j$;
   - if $u_i + u_j = 2$: $4(A^2 + A)_{ij} - 4t \in \{2, 4\} \implies (A^2 + A)_{ij} = t + 1 = t + u_i u_j$.
   On the diagonal, $(A^2 + A)_{ii} = d_i = 2t + u_i = t + t + u_i^2$. Hence the exact matrix identity
   $$A^2 + A = t I + t J + u u^T$$
   holds on $\mathbb{R}^{4t+2}$.
3. **Boundary cases ($k = 0$ and $k = 4t + 2$):**
   - If $k = 0$ ($u = 0$), $(A^2 + A)\mathbf{1} = (4t^2 + 2t)\mathbf{1}$ while $(tI + tJ)\mathbf{1} = (4t^2 + 3t)\mathbf{1}$, impossible for $t \ge 1$.
   - If $k = 4t + 2$ ($u = \mathbf{1}$), $(A^2 + A)\mathbf{1} = (4t^2 + 6t + 2)\mathbf{1}$ while $(tI + (t+1)J)\mathbf{1} = (4t^2 + 7t + 2)\mathbf{1}$, impossible for $t \ge 1$.
4. **Interior case ($0 < k < 4t + 2$):** Then $\mathbf{1}$ and $u$ are linearly independent. Applying $A^2 + A = tI + tJ + uu^T$ to $\mathbf{1}$ gives $(4t^2 + 3t)\mathbf{1} + ku = (A + I)(2t\mathbf{1} + u) = (4t^2 + 2t)\mathbf{1} + (2t+1)u + Au$, so
   $$A u = t \mathbf{1} + x u, \qquad x := k - 2t - 1.$$
   Thus $U = \mathrm{span}\{\mathbf{1}, u\}$ is $A$-invariant with matrix $B = \begin{pmatrix} 2t & t \\ 1 & x \end{pmatrix}$ in basis $(\mathbf{1}, u)$, of trace $\mathrm{tr}(B) = 2t + x$. Applying $A^2 + A$ to $u$ yields $t(2t + x + 1)\mathbf{1} + (t + x^2 + x)u = tk\mathbf{1} + (t + k)u$. Comparing $u$-coefficients gives $x^2 + x = k = x + 2t + 1$, hence
   $$x^2 = 2t + 1.$$
   *(Already impossible at $t = 1$ ($x^2 = 3$, covering $T(8)$) and $t = 2$ ($x^2 = 5$, covering $T(12)$)!)*
5. **General $t \ge 1$ via the trace of $A$:** Since $A$ is real symmetric, $W = U^\perp$ (dimension $4t$) is $A$-invariant and $(A^2 + A - tI)|_W = 0$. Every eigenvalue of $A|_W$ is $\theta_\pm = \frac{-1 \pm \sqrt{4t+1}}{2}$, with nonnegative integer multiplicities $a, b$ satisfying $a + b = 4t$. Since $\mathrm{tr}(A) = 0$:
   $$0 = \mathrm{tr}(B) + a \theta_+ + b \theta_- = (2t + x) - 2t + \frac{a - b}{2}\sqrt{4t + 1} = x + \frac{a - b}{2}\sqrt{4t + 1}.$$
   Squaring $(b - a)\sqrt{4t + 1} = 2x$ yields $(b - a)^2 (4t + 1) = 4 x^2 = 8t + 4$. Because $x^2 = 2t + 1 \ge 3$, $b - a \neq 0$, so $4t + 1$ must divide $8t + 4 = 2(4t + 1) + 2$, hence $4t + 1 \mid 2$, impossible for $t \ge 1$. $\blacksquare$

**Corollary.** *For every $n \equiv 0 \pmod 4$ with $n \ge 8$, the triangular graph $T(n)$ has no symmetric signing $S$ with $S^2 = 2(n-2) I_{\binom{n}{2}}$, hence no 4-class association scheme double cover with $\lambda_1 = \lambda_2 = (n-2)/2$.*

*Proof.* Fix $a \in \{1, \dots, n\}$ and let $C_a = \{\{a, b\} : b \neq a\} \cong K_{n-1}$ be the $(n-1)$-clique of size $m = n - 1 = 4t + 3$ ($t \ge 1$). Every pair of distinct vertices $\{a, b\}, \{a, c\} \in C_a$ has $n - 3$ common neighbors $\{a, d\}$ inside $C_a$ and exactly one common neighbor $\{b, c\}$ outside $C_a$. Letting $M$ be the $m \times m$ principal submatrix of $S$ on $C_a$, the condition $(S^2)_{\{a,b\},\{a,c\}} = 0$ becomes $(M^2)_{bc} = -S_{\{a,b\},\{b,c\}} S_{\{b,c\},\{a,c\}} \in \{-1, +1\}$ for all $b \neq c$, contradicting the Theorem. $\blacksquare$

*(Remark: the obstruction uses symmetry. A skew-symmetric $7 \times 7$ conference core $M^T = -M$ has $M M^T = 7 I_7 - J_7$, with all off-diagonal entries equal to $-1$, so the local condition on a clique can be met without symmetry. This is consistent with the existence of the non-symmetric matrix $W$ of Figure 5 of `arXiv:2202.01369`; it does not explain it.)*

As a computational check of the $m = 7$ case (same author as the proof), `src/verify_k7_obstruction.py` exhaustively inspects all $2^{15} = 32768$ normalized $7 \times 7$ symmetric Seidel matrices ($1760$ satisfy the row-0 degree condition; **$0$** satisfy all off-diagonal conditions). Separate enumerations agree, including an exhaustive enumeration over all $2^{21}$ symmetric $7 \times 7$ Seidel matrices without normalization in `second-check/first-part/local_checks.py` ([`second-check/README.md`](../second-check/README.md)).

### 4.3 Related Results, the Complete Statement for Triangular Graphs, and a Shorter Proof

**Related results.** Literature searches in the second check (see [`paper/note.md`](note.md) Section 5 and [`second-check/README.md`](../second-check/README.md)) establish the following context:

- G. Greaves, J. Koolen, A. Munemasa and F. Szöllősi, *Equiangular lines in Euclidean spaces*, J. Combin. Theory Ser. A 138 (2016) 208–235 (`arXiv:1403.2155`), Theorem 5.9: "There exists a Seidel matrix of order $n \ge 3$ with exactly three distinct eigenvalues if and only if $n \ne 4$ and $n$ is not a prime $p \equiv 3 \pmod 4$." A matrix $M$ as in the Theorem above switches to a Seidel matrix $T$ with $T^2 = (m-2)I + J$ (see the shorter proof below), which for $m \ge 7$ has exactly three distinct eigenvalues. So the cases $m = 7$ and $m = 11$, the ones needed for $T(8)$ and $T(12)$, already follow from their theorem. For general $t$ the statement follows from a result of G. Greaves (Linear Algebra Appl. 536 (2018) 31–51; known here only through the survey `arXiv:1907.04349`: a Seidel matrix with three distinct eigenvalues, one of them simple, has a strongly regular graph in its switching class) together with the feasibility conditions for strongly regular graphs. The Theorem of Section 4.2 is therefore an elementary lemma close to known results. It was not found stated in this form in the sources searched.
- F. Ramezani (`arXiv:1909.06817`), Proposition 3.1: the signed graph $-\Lambda(K_n^+)$ on the triangular graph has spectrum $(n-2)^{n-1}, (-2)^{\binom{n}{2}-n+1}$. For $n = 8$ this is the $(5,1)$ signing of Control (c).
- H. Kharaghani, T. Pender and S. Suda (`arXiv:2202.01369`), Figure 5: the non-symmetric matrix of Control (d). They do not discuss symmetric signings of $T(8)$.
- Hong et al. (`arXiv:2001.00730`; J. Graph Theory 98 (2021) 285–308), Corollary 3.5: the tensor product of two connected signed graphs with exactly two distinct eigenvalues $\pm\theta_1$ and $\pm\theta_2$, at least one of them non-bipartite, has exactly two distinct eigenvalues $\pm\theta_1\theta_2$. That a Kronecker product of weighing matrices is a weighing matrix is classical. The covers $C_n \otimes C_n$ of Section 6.2 are a direct application of this known construction to three rows that the paper lists as open. The paper contains no such construction; of its 16-vertex example it says "It is not clear if this example generalizes", and $C_4 \otimes C_4$ has a vertex-transitive group of order 1152, consistent with being that example (and verified via `labelg` in the second check to be isomorphic to the double cover on the 32 nonzero singular vectors of $Q^+(3,3)$ over $\mathbb{F}_3$).
- **Regular weights (Sankey 1996):** The signings studied here are the *regular weights* of D. G. Higman and A. D. Sankey, a literature that `arXiv:2610.05420` does not cite. A. D. Sankey, *Regular weights of full rank on strongly regular graphs*, Israel J. Math. 95 (1996) 1–23, Section 4.1, has the weight $(I + C) \otimes (I + C)$ on $L_2(6)$ for a conference matrix $C$ of order 6, whose part $C \otimes C$ on the complement satisfies $(C \otimes C)^2 = 25 I$; Section 4.2 proves that every non-trivial regular weight with values $\pm 1$ and full support on $L_2(n)$ is such a tensor product, with conference two-graphs for $n \equiv 2 \pmod 4$. So the covers of Section 6.2 for $n = 6$ and $n = 10$ (rows `[36,25,16,20]` and `[100,81,64,72]`) are already in that paper; the skew case $n = 8$ (row `[64,49,36,42]`) lies outside its framework. Details and quotes are in [`paper/note.md`](note.md) Sections 1.2 and 5 and [`second-check/README.md`](../second-check/README.md).
- Not found in the sources searched: any statement on symmetric signings of $T(n)$ with $S^2 = kI$, and any paper citing `arXiv:2610.05420`. The citation indexes could not be queried completely (rate limits), so the second negative is weak.

**The complete statement for triangular graphs.** No $T(n)$ with $n \ge 5$ has a symmetric signing $S$ with $S^2 = 2(n-2)I$. For odd $n$, $\lambda = n-2$ is odd. For $n \equiv 2 \pmod 4$ the number of vertices $\binom{n}{2}$ is odd, while $S^2 = kI$ and $\mathrm{tr}\,S = 0$ force equally many eigenvalues $\sqrt{k}$ and $-\sqrt{k}$ (the paper's Section 5 notes that the multiplicities force $v$ to be even). For $n \equiv 0 \pmod 4$ it is the Corollary of Section 4.2. The octahedron $T(4)$, which is imprimitive, has such a signing with $S^2 = 4I$.

**A shorter proof of the Theorem** (found in the second check; see also Lemma A.1 of [`paper/note.md`](note.md)). Let $M$ be a symmetric matrix of order $m$ with zero diagonal and off-diagonal entries $\pm 1$, and let $d_i$ be the number of entries $-1$ in row $i$. For $i \ne j$ the entry $(M^2)_{ij}$ is a sum of $m-2$ terms $M_{ik}M_{jk} = \pm 1$, so $(M^2)_{ij} = (m-2) - 2n_{ij}$, where $n_{ij}$ is the number of $k \ne i, j$ with $M_{ik} \ne M_{jk}$, and $n_{ij} \equiv d_i + d_j \pmod 2$ because $M_{ij} = M_{ji}$. Hence $(M^2)_{ij} \equiv (m-2) - 2(d_i + d_j) \pmod 4$. If $m \equiv 3 \pmod 4$ and all $(M^2)_{ij}$ are $\pm 1$, this gives $(M^2)_{ij} = v_i v_j$ with $v_i = (-1)^{d_i}$, that is, $M^2 = (m-2)I + vv^{\top}$. Switching with $D = \mathrm{diag}(v)$ gives $T = DMD$ with $T^2 = (m-2)I + J$. Then $T$ commutes with $J$, so the all-ones vector is an eigenvector of $T$ with eigenvalue $c$, $c^2 = 2m-2$, and the other eigenvalues are $\pm\sqrt{m-2}$ with multiplicities $a$ and $b$. From $\mathrm{tr}\,T = 0$ we get $c^2 = (a-b)^2 (m-2)$, so $(a-b)^2 = 2 + 2/(m-2)$, which is not an integer for $m \ge 5$. $\blacksquare$

The same reduction settles the other residues. For $m \equiv 1 \pmod 4$ it gives $T^2 = mI - J$ and $T\mathbf{1} = 0$, so $T$ is the core of a symmetric conference matrix of order $m+1$: such matrices $M$ exist exactly when a symmetric conference matrix of order $m+1$ exists. For even $m$ every $(M^2)_{ij}$ is even, so none exists.

---

## 5. Dual Computational Verification for $T(8)$

### 5.1 Method A: $\mathbb{F}_2$ Parity-Space Reduction + Exact Bundle-Pruned Search (`src/method_a_gf2_search.py`)

Method A forms the exact $\mathbb{F}_2$ linear system of Theorem 2 together with the spanning-tree gauge $x_e = 0$ ($e \in T$), computes its exact RREF over $\mathbb{F}_2$ (ordering vertices greedily by dense prefix so early cliques/bundles become free coordinates first), and parameterizes the entire $d$-dimensional affine solution space $x(t) = p \oplus \bigoplus_{r=0}^{d-1} t_r v_r$ ($t \in \mathbb{F}_2^d$). Every two-path parity $x_{e_1}(t) \oplus x_{e_2}(t)$ is a linear functional over $\mathbb{F}_2^d$ that becomes completely determined at its highest support bit depth. During depth-first traversal of $\mathbb{F}_2^d$, a branch is pruned **if and only if** some bundle already has strictly more determined $+1$ two-paths or strictly more determined $-1$ two-paths than its exact integer target allows—an exact, sound pruning condition requiring **no** symmetry assumptions beyond the spanning-tree gauge.

- On $T(8)$ with $(\lambda_1, \lambda_2) = (3, 3)$: $\dim = 35$, **$0$ solutions**, exhausting the entire $2^{35}$ affine space in **3,407 search nodes**.
- On $T(8)$ with $(\lambda_1, \lambda_2) = (5, 1)$: $\dim = 35$, **$1$ solution**, in **83 nodes**.
- On $\overline{L_2(4)}$ with $(2, 2)$: $\dim = 14$, **$82$ solutions**, in **2,419 nodes**.
- On Clebsch with $(0, 0)$: $\dim = 1$, **$2$ solutions**, in **3 nodes**.

### 5.2 Method B: Direct CNF Encoding + SAT Solvers + Verified LRAT Proofs (`src/method_b_sat_cnf.py`, `src/verify_lrat.py`)

Method B is written separately without any $\mathbb{F}_2$ linear algebra. For each edge $e \in E(\Gamma)$ it introduces a Boolean variable $x_e$ ($x_e = \text{False} \iff S_e = +1$, $x_e = \text{True} \iff S_e = -1$); for each unordered vertex pair $\{u, v\}$ and common neighbor $w$ it introduces an auxiliary variable $p_{u,v,w} \leftrightarrow (x_{\{u,w\}} \oplus x_{\{w,v\}})$ via 4 Tseitin clauses; and it enforces the exact two-path cardinality ($\sum p = \mu/2$ on non-edges, $\sum p = \lambda_2$ or $\lambda_1$ on edges) via direct binomial clauses.

- **Agreement on all positive controls (blocking-clause all-solutions enumeration with CaDiCaL 3.1.0, each model verified in exact integer arithmetic):**
  - Clebsch $(0, 0)$ (tree-fixed): **2** solutions (matches Method A: 2).
  - $\overline{L_2(4)}$ $(2, 2)$ (tree-fixed): **82** solutions (matches Method A: 82).
  - $T(8)$ $(5, 1)$ (tree-fixed): **1** solution (matches Method A: 1).
- **Verdict on $T(8)$ $(3, 3)$:**
  - `certs/t8_33_notree.cnf` (**no** spanning-tree fixing, **no** symmetry breaking: 2,016 vars, 14,112 clauses): **UNSAT** by CaDiCaL 3.1.0 and Kissat 4.0.4. CaDiCaL emits pure-RUP LRAT proof `certs/t8_33_notree.lrat.gz` (23,746 clause additions, 0 RAT steps, 4,909 deletions), verified by the bundled checker `src/verify_lrat.py`.
  - `certs/t8_33_tree.cnf` (tree-fixed: 2,016 vars, 14,139 clauses): **UNSAT** by CaDiCaL 3.1.0 and Kissat 4.0.4. Pure-RUP LRAT proof `certs/t8_33_tree.lrat` (3,186 additions, 0 RAT steps, 1,759 deletions), verified by `src/verify_lrat.py`.
  - Confirmation that does not depend on that checker (second check, [`second-check/README.md`](../second-check/README.md)): Kissat and CaDiCaL DRAT proofs for `certs/t8_33_notree.cnf` verified by `drat-trim`, and a separately written CNF of the same statement (`second-check/first-part/my_cnf.py`, no shared code, another vertex order, no normalization) also UNSAT with a `drat-trim`-verified proof.

---

## 6. Open Rows of Table 1 of `arXiv:2610.05420`

### 6.1 Parity-Space Dimensions of All 8 Unique Open SRGs in Table 1

Using exact $\mathbb{F}_2$ Gaussian elimination (`src/verify_stretch_table1.py`), we computed the spanning-tree-reduced parity-space dimension of every open row in Table 1 whose underlying SRG is unique:

| Table 1 Row | Unique SRG | $\|E\|$ | Parity Dim | Verdict (first part) | Justification |
|---|---|---|---|---|---|
| `[28, 12, 6, 4]` | $T(8)$ (3 Chang inconsistent) | 168 | **35** | **`-` (NO)** | Main target: Method A, Method B + LRAT, $m=4t+3$ theorem |
| `[36, 25, 16, 20]` | $\overline{L_2(6)}$ | 450 | **192** | **`+` (YES)** | Explicit signing $S = C_6 \otimes C_6$, $S^2 = 25 I_{36}$ (Sankey 1996, §4.1–4.2) |
| `[56, 45, 36, 36]` | $\overline{\text{Gewirtz}}$ | 1260 | **542** | Not attempted in first part (settled `+` in second part) | $\dim = 542 > 45$ (see [`paper/note.md`](note.md) §4.1) |
| `[64, 49, 36, 42]` | $\overline{L_2(8)}$ | 1568 | **870** | **`+` (YES)** | Explicit signing $S = C_8 \otimes C_8$, $S^2 = 49 I_{64}$ |
| `[66, 20, 10, 4]` | $T(12)$ | 660 | **165** | **`-` (NO)** | $m=4t+3$ theorem ($t=2$) + verified $K_{11}$ LRAT/DRAT proofs |
| `[66, 45, 28, 36]` | $\overline{T(12)}$ | 1485 | **882** | Not attempted | $\dim = 882 > 45$ |
| `[100, 81, 64, 72]` | $\overline{L_2(10)}$ | 4050 | **2576** | **`+` (YES)** | Explicit signing $S = C_{10} \otimes C_{10}$, $S^2 = 81 I_{100}$ (Sankey 1996, §4.2) |
| `[100, 77, 60, 56]` | $\overline{\text{Higman-Sims}}$ | 3850 | **2136** | Not attempted | $\dim = 2136 > 45$ |

*(Note: Chang (1959) and Hoffman (1960) proved $T(n)$ is the unique $\mathrm{SRG}(\binom{n}{2}, 2(n-2), n-2, 4)$ for all $n \neq 8$, so $T(12)$ is the unique $\mathrm{SRG}(66, 20, 10, 4)$. For $T(12)$, in addition to the theorem of Section 4.2, Method B also returned UNSAT for the normalized $K_{11}$ Seidel condition across all even $k_5 \in \{0, 2, 4, 6, 8, 10\}$ with 6 pure-RUP LRAT proofs `certs/seidel11_k5_*.lrat.gz`, all verified by `src/verify_lrat.py` and by `drat-trim` on `certs/seidel11_k5_*.drat.gz`.)*

### 6.2 Kronecker Conference-Matrix Covers for $\overline{L_2(n)}$

Let $C_n$ be an $n \times n$ conference matrix (zero diagonal, $\pm 1$ off-diagonal, $C_n C_n^T = (n-1) I_n$) that is either **symmetric** ($C_n^T = C_n$, $C_n^2 = (n-1) I_n$) or **skew-symmetric** ($C_n^T = -C_n$, $C_n^2 = -(n-1) I_n$). Set $S = C_n \otimes C_n$. Then:
1. $S^T = C_n^T \otimes C_n^T = (\pm C_n) \otimes (\pm C_n) = S$ (always symmetric);
2. $|S| = (J_n - I_n) \otimes (J_n - I_n) = A(\overline{L_2(n)})$;
3. $S^2 = C_n^2 \otimes C_n^2 = (\pm (n-1) I_n) \otimes (\pm (n-1) I_n) = (n-1)^2 I_{n^2}$.

Using Paley conference matrices ($C_4$ skew over $\mathbb{F}_3$, $C_6$ symmetric over $\mathbb{F}_5$, $C_8$ skew over $\mathbb{F}_7$, $C_{10}$ symmetric over $\mathbb{F}_9$), `src/verify_stretch_table1.py` verifies both $S^2 = (n-1)^2 I_{n^2}$ and directly verifies the 4-class association scheme intersection numbers on the full $2 n^2$-vertex double cover $\hat{\Gamma}$ in exact integer arithmetic:

| $n$ | Table 1 Row | $2v$ | $(\lambda_1, \lambda_2)$ | Multiplicities $[1, v/2, f, v/2, g]$ | $\|\mathrm{Aut}(\hat{\Gamma})\|$ (`dreadnaut`, 1 orbit) | Metric? | $Q$-poly wrt $E_1, E_3$? |
|---|---|---|---|---|---|---|---|
| $4$ | `[16, 9, 4, 6]` (control) | 32 | $(2, 2)$ | $[1, 8, 9, 8, 6]$ | $1152$ | No ($\lambda_2=2>0$) | No ($\deg_{L_1^*}(E_1)=3$) |
| $6$ | `[36, 25, 16, 20]` (`+`) | 72 | $(8, 8)$ | $[1, 18, 25, 18, 10]$ | $28800$ | No ($\lambda_2=8>0$) | No ($\deg_{L_1^*}(E_1)=3$) |
| $8$ | `[64, 49, 36, 42]` (`+`) | 128 | $(18, 18)$ | $[1, 32, 49, 32, 14]$ | $225792$ | No ($\lambda_2=18>0$) | No ($\deg_{L_1^*}(E_1)=3$) |
| $10$ | `[100, 81, 64, 72]` (`+`) | 200 | $(32, 32)$ | $[1, 50, 81, 50, 18]$ | $4147200$ | No ($\lambda_2=32>0$) | No ($\deg_{L_1^*}(E_1)=3$) |

### 6.3 Open Table 1 Rows Not Attempted in the First Part

The remaining 20 `?` rows of Table 1 were **not** attempted in the first part (two of them, `[36,20,10,12]` and `[56,45,36,36]`, were subsequently settled positively in the second part; see [`paper/note.md`](note.md) Section 4.1):
- 3 unique SRGs with parity dimension far above 45: `[56,45,36,36]` ($\dim=542$, settled in the second part), `[66,45,28,36]` ($\dim=882$), `[100,77,60,56]` ($\dim=2136$).
- 3 rows with `SRG unknown`: `[96,60,38,36]`, `[100,33,8,12]`, `[100,66,44,42]`.
- 14 rows with large or unclassified SRG families: `[36,21,12,12]` (180 SRGs), `[36,20,10,12]` (3,900 feasible SRGs, settled in the second part), `[64,45,32,30]` (167 SRGs), `[64,21,8,6]`, `[64,42,26,30]`, `[64,36,20,20]`, `[64,28,12,12]`, `[96,76,60,60]`, `[96,20,4,4]`, `[100,72,50,56]`, `[100,36,14,12]`, `[100,44,18,20]`, `[100,45,20,20]`, `[100,54,28,30]`.

---

## 7. Epistemic Accounting: What Is Proved, Computed, and Trusted

1. **Pure mathematical proof (zero software trust):**
   - The linear-algebra proof in Section 4.2 proving no symmetric $m \times m$ Seidel matrix ($m = 4t + 3 \ge 7$) has $(M^2)_{ij} \in \{\pm 1\}$ for all $i \neq j$, together with the elementary clique-neighborhood count in $T(n)$, gives a complete, self-contained human proof of nonexistence for $T(8)$ and $T(12)$ (and all $T(4s)$, $s \ge 2$). For the table row `[28,12,6,4]` one also needs the three Chang graphs, which are excluded by computation only.
   - The Kronecker identity $(C_n \otimes C_n)^2 = (n-1)^2 I_{n^2}$ gives a 3-line proof of existence for $\overline{L_2(n)}$ whenever a symmetric or skew-symmetric conference matrix of order $n$ exists.
   - The uniqueness of the 4 SRGs with parameters $(28, 12, 6, 4)$ ($T(8)$ and the three Chang graphs, Chang 1959/1960) and the uniqueness of $T(12)$ for $(66, 20, 10, 4)$ (Chang 1959 / Hoffman 1960) are standard literature theorems cited without re-proving.
2. **Checked proof certificates (minimal trusted base):**
   - For $T(8)$ $(3, 3)$, `certs/t8_33_notree.cnf` + `certs/t8_33_notree.lrat.gz` (and `certs/t8_33_tree.cnf` + `certs/t8_33_tree.lrat`) are 100% pure-RUP LRAT unsatisfiability certificates. Verification by `src/verify_lrat.py` trusts **neither** CaDiCaL **nor** Kissat **nor** Method A; it trusts only Python's standard library, the direct CNF encoding of $S^2 = 12 I_{28}$ in `src/method_b_sat_cnf.py`, and the checker `src/verify_lrat.py` (199 lines, including a RAT branch), which was written in this first part. The second check removed the dependence on that checker (`drat-trim` on DRAT proofs of both solvers, plus `lrat-check` on the LRAT proofs) and on the encoding (a separately written CNF in `second-check/first-part/my_cnf.py`).
   - For the positive Kronecker covers $C_n \otimes C_n$ ($n = 6, 8, 10$), the explicit integer matrices in `certs/Comp_L2_6_kron_signing.json`, `certs/Comp_L2_8_kron_signing.json`, and `certs/Comp_L2_10_kron_signing.json` are checked directly in exact integer arithmetic ($S = S^T$, $|S| = A(\overline{L_2(n)})$, $S^2 = (n-1)^2 I_{n^2}$, and direct verification of $A_1^2$ on the $2 n^2$-vertex double cover).
3. **Computed results and disclosure:**
   - Method A (`src/method_a_gf2_search.py`) and Method B (`src/method_b_sat_cnf.py`) use distinct algorithms (exact $\mathbb{F}_2$ affine-space backtracking vs. direct DIMACS CNF + CDCL SAT with LRAT proofs), and agree exactly on every control (`2`, `82`, `1`) and on $T(8)$ (`0`). Both scripts were written within this first part and are **not** claimed to be separate implementations.
   - Automorphism group orders for $n = 6, 8, 10$ Kronecker covers ($28800, 225792, 4147200$) were computed by `nauty`/`dreadnaut`; the three automorphism group orders for Control (a) (`1152, 72, 48`) were computed both in pure Python (`src/verify_controls.py`) and cross-checked with `dreadnaut`.

---

## 8. Reproduction Commands

Run from the repository root. All commands use pure Python 3 (standard library only) and write only to temporary directories:

```bash
# Full end-to-end verification of the first part (Controls a-d, Method A, CNF
# regeneration match, all 8 LRAT UNSAT proofs, K_7 obstruction, and Table 1 checks):
PYTHONDONTWRITEBYTECODE=1 python3 src/verify_first_part.py

# Individual module checks (writing only to a fresh temp dir):
TMP=$(mktemp -d)
PYTHONDONTWRITEBYTECODE=1 python3 src/method_a_gf2_search.py --out "$TMP"
PYTHONDONTWRITEBYTECODE=1 python3 src/verify_controls.py --out "$TMP"
PYTHONDONTWRITEBYTECODE=1 python3 src/verify_k7_obstruction.py --out "$TMP"
PYTHONDONTWRITEBYTECODE=1 python3 src/verify_lrat.py certs/t8_33_notree.cnf certs/t8_33_notree.lrat.gz
PYTHONDONTWRITEBYTECODE=1 python3 src/verify_lrat.py certs/t8_33_tree.cnf certs/t8_33_tree.lrat
PYTHONDONTWRITEBYTECODE=1 python3 src/verify_stretch_table1.py --out "$TMP"
rm -rf "$TMP"

# Optional: re-run Method B SAT solving & LRAT generation (requires cadical, optional kissat):
TMP=$(mktemp -d)
PYTHONDONTWRITEBYTECODE=1 python3 src/method_b_sat_cnf.py --work-dir "$TMP" --solve --out "$TMP"
rm -rf "$TMP"

# Verify repository checksums:
sha256sum -c CHECKSUMS.sha256
```

---

## 9. Second Check

The mathematics, programs, and certificates of this first part were checked separately (details and separately written programs in `second-check/first-part/`, summarized in [`second-check/README.md`](../second-check/README.md)):

- **Re-derived and recomputed separately:**
  - All steps of Sections 2.2–2.3, 4.1, and 4.2 were re-derived by hand, yielding the shorter mod-4 proof and the complete dichotomy ($m$ even, $m \equiv 1 \pmod 4$, $m \equiv 3 \pmod 4$) in Section 4.3 (and Lemma A.1 of [`paper/note.md`](note.md)).
  - Exhaustive enumeration of all $2^{21}$ symmetric $7 \times 7$ Seidel matrices without normalization (`second-check/first-part/local_checks.py`): 0 survivors; recount of 1,760 normalized graphs with degrees in $\{2,3\}$; Paley cores of orders 5, 9, 13 for $m \equiv 1 \pmod 4$; and an explicit signing for $T(4)$ with $S^2 = 4I_6$.
  - Separate construction of $T(8)$ and the three Chang graphs, confirming all four are $\mathrm{SRG}(28,12,6,4)$ and pairwise non-isomorphic via clique counts by size ($K_4, K_5, K_6, K_7$: $T(8)$ has $(280,168,56,8)$; matching-switched $(248,72,8,0)$; $C_8$-switched $(240,48,0,0)$; $(C_3+C_5)$-switched $(240,48,3,0)$).
  - Separately written direct-clause CNF generator (`second-check/first-part/my_cnf.py`, no shared code, no auxiliary variables, different vertex order, no normalization) plus `kissat` + `drat-trim` (commit `2e3b2dc`): confirmed UNSAT with `drat-trim`-verified proofs for $T(8)$ $(3,3)$, for the uniqueness of the tree-normalized $(5,1)$ signing on $T(8)$ (blocking the first verified model), and for all six Chang-graph cases ($(3,3)$ and $(5,1)$).
  - External `drat-trim` confirmation of both `kissat` and `CaDiCaL` DRAT proofs for `certs/t8_33_notree.cnf` (`second-check/first-part/out/bundle_cnf_drat.log`), plus code review and adversarial mutation testing of `src/verify_lrat.py` (`second-check/first-part/mutate_lrat.py`, rejecting 12 of 12 corrupted proofs).
  - Separate check of the Kronecker covers $C_n \otimes C_n$ for $n = 4, 6, 8, 10$ (symmetry, support, $S^2 = (n-1)^2 I$, full 25-product Bose–Mesner closure, and `dreadnaut` automorphism group orders $1152, 28800, 225792, 4147200$ with 1 orbit), and re-parsing of Figure 5 of `arXiv:2202.01369` confirming $WW^T = 12I$, $W \neq W^T$, and $|W| \cong T(8)$.
- **Not separately checked in the first-part second check:**
  - The code of `src/method_a_gf2_search.py`, `src/verify_controls.py`, and `src/verify_stretch_table1.py`; the parity-space dimensions ($35, 14, 192, 542, 870, 165, 882, 2576, 2136$); the 82 tree-normalized $(2,2)$ covers of $\mathrm{SRG}(16,9,4,6)$ and their orbit sizes $2, 32, 48$; and the "Metric?" / "$Q$-poly" columns of Section 6.2. (The $K_{11}$ LRAT and DRAT proofs were subsequently verified with `drat-trim` and `lrat-check` in the second check of the second part.)
