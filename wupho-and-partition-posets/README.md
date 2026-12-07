# Wupho Poset Realizability and Negative $h$-Vectors of C-Shellable Partition Posets

This release resolves **Problem 9.2** in the negative and establishes a complete finite characterization (plus sharp rooted, ranked, and infinite boundaries) for **Problem 5.22** of Petter Brändén and Leonardo Saud Maia Leite, *Totally nonnegative matrices, chain enumeration and zeros of polynomials*, *Advances in Mathematics* **487** (2026), 110760, `doi:10.1016/j.aim.2025.110760`, `arXiv:2412.06595` (`[BML26]`), building on earlier work on upper homogeneous posets (`[Sta24]`, `[FPZ24]`), lexicographic shellability (`[BW83]`), barycentric chain polynomials (`[BW08]`), and totally nonnegative planar networks (`[Lin73]`, `[GV85]`). Only the unrestricted unrooted, non-ranked, non-stabilizing $N = \infty$ totally nonnegative regime of Problem 5.22 remains open.

## Main Results

1. **Finite wupho poset realizability (`[BML26, Problem 5.22]`, Theorem 1).** For every finite $N \in \mathbb{N}$, a lower unitriangular $(N+1) \times (N+1)$ nonnegative integer matrix $\overline{R} = (\overline{r}_{n,k})_{n,k=0}^N$ equals $\overline{R}(P)$ for a finite weak upper homogeneous (wupho) poset $P$ if and only if $\overline{r}_{n,k} \ge \overline{r}_{n,k+1}$ for all $0 \le k < n \le N$ — even without requiring total nonnegativity. Sufficiency is proved by an explicit finite coordinate-product poset on $P_k = \{k\} \times \prod_{j=k}^N \{0, \dots, \overline{r}_{j,0} - 1\}$.
2. **Sharp threshold for rooted and ranked wupho posets (Theorem 2).** When $P$ is required to have a unique least element $\hat{0}$ (rooted) or to be graded (ranked), realizability at $N = 2$ is equivalent to total nonnegativity plus row-monotonicity ($1 \le \overline{r}_{2,1} \le \overline{r}_{2,0} \le \overline{r}_{1,0}\overline{r}_{2,1}$), whereas for every $N \in \{3, 4, \dots\} \cup \{\infty\}$ total nonnegativity and row-monotonicity are insufficient. Whenever $\overline{r}_{n,k} = \overline{r}_{n,k+1}$ ($1 \le k < n - 1$), any rooted or ranked realization must satisfy $\overline{r}_{n,0} \le \lfloor \overline{r}_{k+1,0}/\overline{r}_{k+1,k}\rfloor\,\overline{r}_{n,k}$. An explicit five-parameter planar-network family $\overline{R}^{(\infty)}(a,b,c,m,d)$ (with minimal $4 \times 4$ matrix having rows $(1)$, $(2,1)$, $(3,2,1)$, $(3,2,2,1)$) yields infinitely many totally nonnegative counterexamples for every $N \ge 3$ and $N = \infty$.
3. **Infinite ratio-boundedness ($N = \infty$, Theorem 3).** Every infinite wupho poset $P$ (with finitely many elements per quasi-rank) must satisfy $\sup_{n \ge k} (\overline{r}_{n,0}/\overline{r}_{n,k}) \le |P_k| < \infty$ for all $k \ge 0$. Thus the TN-free characterization of Theorem 1 fails at $N = \infty$ (witnessed by $\overline{r}_{n,0} = n+1$, $\overline{r}_{n,k} = 1$ for $1 \le k \le n$), whereas every totally nonnegative matrix with positive entries on and below the diagonal automatically satisfies $\overline{r}_{n,0}/\overline{r}_{n,k} \le \overline{r}_{k,0}$ for all $0 \le k \le n$.
4. **Negative $h$-vectors of C-shellable partition posets (`[BML26, Problem 9.2]`, Theorem 4).**
   - *Universal gluing construction (Theorem 4(1)):* For every $n \ge 1$, every simple graph $G = ([n+1], E)$ with $E \neq \emptyset$, and every integer $M \ge 1$, gluing $M + 1$ copies of the dual partition lattice $\Pi'_{n+1}$ along $H(G) = \bigcup_{e \in E} \langle \pi_e \rangle$ produces a pure, rank-$n$, C-shellable partition poset $Q(G; M)$ with $h_0 = 1$ and $h_k = M \cdot c_k(G)$ ($1 \le k \le n$), where $\chi_G(t) = \sum_{k=0}^n c_k(G)\,t^{n-k}(t)_{k+1}$.
   - *Closed-form $c_2$, exact $3 \times 3$ minor, and all ranks $n \ge 13$ (Theorem 4(2)):* For every simple graph $G$ on $N = n + 1 \ge 3$ vertices with $E(G) \neq \emptyset$, $c_2(G) = (2^{N-2}(S_G(3) + S_G(2)) - 3^{N-2} S_G(2))/(2^{N-2}\cdot 3^{N-3})$ and $\Delta_{\{n-1,n,n+1\},\{0,1,2\}}(R(\widehat{Q(G;M)})) = M \cdot 2^{N-2}\cdot 3^{N-3}\cdot c_2(G)$. Using the $K_{7,7}$ chromatic expansion example of Gordon Royle and Emeric Gioan (cited in `[BML26, Section 9]`, G. Royle, personal communication, 2024), the two-facet C-shellable partition poset $Q(K_{7,7}; 1)$ of rank $13$ has $h_2 = -11249/725594112 < 0$ (and $h_2(Q(K_{7,7}; M)) \to -\infty$ as $M \to \infty$), with unique negative $3 \times 3$ minor $-11249$ and no negative $2 \times 2$ minors; $Q(K_{a,a}; M)$ and $Q(K_{a,a+1}; M)$ ($a \ge 7$) give negative $h_2$ in every rank $n \ge 13$.
   - *Sharpness and $N = 14$ classification (Theorem 4(3)):* Every simple graph on $3 \le N \le 13$ vertices has $c_2(G) \ge 0$, and at $N = 14$ the exact three isomorphism classes with $c_2(G) < 0$ are $K_{7,7}$, $K_{7,7} - e$, and $K_{7,7} - 2K_2$.
   - *Real-rootedness beyond total nonnegativity (Theorem 4(4)):* Exact Sturm sequences certify that $c_{Q(K_{7,7}; 1)}(t) = (1+t)p_Q(t)$ has all $14$ zeros simple, real, and in $[-1, 0)$ despite $\widehat{Q(K_{7,7}; 1)}$ failing total nonnegativity.

## Repository Contents

- `PAPER.pdf` — Complete self-contained mathematical paper with full proofs of Theorems 1–4.
- `src/verify_wupho_partition_posets.py` — Standalone zero-float exact integer verifier (using only `itertools` and `sys`) running all 7 checks.
- `verify.sh` — Verification harness enforcing the AST gate, dual `python3 -I -B` / `python3 -I -B -O` byte-identical stdout and empty-stderr execution, strict 6-file inventory and `.git` validation, manifest structure, and `sha256sum -c --strict CHECKSUMS.sha256`.
- `CHECKSUMS.sha256` — SHA-256 manifest of the five release files.
- `LICENSE` — MIT License.
- `README.md` — Overview and reproduction instructions.

## Reproducing the Verification

Requirements: `/usr/bin/env`, `bash`, `python3`, `sha256sum`, `cmp`, `mktemp`, `cat`, `rm`, and `dirname` (`git` is invoked only if present in `PATH` and a top-level `.git` directory is being validated).

From the release root directory:

```bash
./verify.sh
```

Or from any other working directory:

```bash
/path/to/verify.sh
```

`verify.sh` runs seven exact integer checks in under one second:
1. **Check 1 (Theorem 1):** Coordinate-product wupho poset verification on all $40$ monotone $3 \times 3$ matrices ($\overline{r}_{1,0}, \overline{r}_{2,0} \le 4$), four $4 \times 4$/$5 \times 5$ TN and non-TN matrices, and the compact $13$-element unrooted realization of $\overline{R}_{\min}$.
2. **Check 2 (Theorem 2):** Rooted and ranked cyclic-window realizations for all $175$ TN row-decreasing $3 \times 3$ matrices ($1 \le a, c \le 5$), exhaustive ruling out of all $243$ rooted candidates for $\overline{R}_{\min}$, nonnegativity of all $3431$ minors of $\overline{R}_{\min}^{(\infty)}[0..6, 0..6]$, and planar-network $\Gamma_6(\lambda)$ certification of all $204$ parameter tuples with $a, c \in \{2, 3, 4\}$ and $m \in \{2, 3, 4, 5\}$.
3. **Check 3 (Theorem 3):** Finite prefix realizations ($N = 1..4$), $2 \times 2$ minor check (`det = -1` on rows `(1, 2)` and columns `(0, 1)`), and finite ratio identities $\overline{r}_{n,0} = (n+1)\overline{r}_{n,1}$ ($1 \le n \le 4$) computed directly from the generated $N = 4$ matrix of the $N = \infty$ non-TN witness (asymptotic unboundedness is proved in `PAPER.pdf`, Section 4).
4. **Check 4 (Theorem 4(1)):** Full set-partition construction and axiom/C-shelling/$h$-vector verification of $Q(G; M)$ for $(K_2 \sqcup K_1, M=2)$, $(C_4, M=1)$, and $(K_{2,3}, M=1)$.
5. **Check 5 (Theorem 4(2)):** Two independent computations of the full $14$-entry $h$-vector of $Q(K_{7,7}; 1)$ ($h_2 = -11249/725594112$), exhaustive check of all $11025$ $2 \times 2$ minors and all $207025$ $3 \times 3$ minors of $R(\widehat{Q(K_{7,7}; 1)})$, and negative $c_2$ across ranks $13..30$.
6. **Check 6 (Theorem 4(3)):** All $48$ sharpness inequalities ($N \le 13$ and unbalanced $N = 14$) and exact $3$-coloring counts for $K_{7,7}$, $K_{7,7} - e$, $K_{7,7} - 2K_2$, $K_{7,7} - P_3$, and $K_{7,7} - 3K_2$.
7. **Check 7 (Theorem 4(4)):** Exact rational Sturm sequence certification of $13$ simple roots in $(-1, 0)$ for $p_Q(t)$ and $12$ simple roots in $(-1, 0)$ for $p_{\mathrm{lim}}^{\circ}(t)$.

## References

- **`[BML26]`** Petter Brändén and Leonardo Saud Maia Leite, *Totally nonnegative matrices, chain enumeration and zeros of polynomials*, Advances in Mathematics **487** (2026), 110760, `doi:10.1016/j.aim.2025.110760`, `arXiv:2412.06595`.
- **`[BW83]`** A. Björner and M. L. Wachs, *On lexicographically shellable posets*, Transactions of the American Mathematical Society **277**(1) (1983), 323–341, `doi:10.1090/S0002-9947-1983-0690055-6`.
- **`[BW08]`** F. Brenti and V. Welker, *$f$-vectors of barycentric subdivisions*, Mathematische Zeitschrift **259**(4) (2008), 849–865, `doi:10.1007/s00209-007-0251-z`.
- **`[FPZ24]`** Z. Fu, Y. Peng, and Y. Zhang, *The monoid representation of upho posets and total positivity*, Séminaire Lotharingien de Combinatoire **91B** (2024), Art. 104, 12 pp.; full version `arXiv:2411.04123` (2024).
- **`[GV85]`** I. Gessel and G. Viennot, *Binomial determinants, paths, and hook length formulae*, Advances in Mathematics **58**(3) (1985), 300–321, `doi:10.1016/0001-8708(85)90121-5`.
- **`[Lin73]`** B. Lindström, *On the vector representations of induced matroids*, Bulletin of the London Mathematical Society **5**(1) (1973), 85–90, `doi:10.1112/blms/5.1.85`.
- **`[Sta24]`** R. P. Stanley, *Theorems and conjectures on some rational generating functions*, European Journal of Combinatorics **119** (2024), 103814, `doi:10.1016/j.ejc.2023.103814`.
