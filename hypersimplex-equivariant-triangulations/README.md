# Dihedral Symmetry, Invariant Unimodular Triangulations, and Equivariant $H^*$-Polynomials of Hypersimplices

Self-contained mathematical paper and exact-integer verification suite resolving Conjecture 6.3, the dihedral DOSP question (Question 6.4, Part 3), the permutation-representation question of Section 6, and Question 6.4, Part 2 for $\Delta_{2, n}$—along with sharp obstructions, $n = 4, 5$ subgroup classifications, and exponential-order constructions for Question 6.4, Part 1—from Oliver Clarke and Max Kölbl (*Equivariant Ehrhart Theory of Hypersimplices*, *Forum of Mathematics, Sigma* **13**, 2025, e178, `doi:10.1017/fms.2025.10124`).

## Summary of Results

- **Theorem 1 (Complete Resolution of Conjecture 6.3).** The Stanley–Sturmfels–Lam–Postnikov alcove triangulation $\mathcal{T}_{k, n}$ of $\Delta_{k, n}$ is invariant under $\langle a, b \rangle \le S_n$ ($D_{2n}$ for $n \ge 3$, $S_2$ for $n = 2$) for all $0 < k < n$, and its full permutation symmetry group is $\mathrm{Aut}_{S_n}(\mathcal{T}_{k, n}) = D_{2n}$ for all $2 \le k \le n - 2$ ($n \ge 4$), whereas $\mathrm{Aut}_{S_n}(\mathcal{T}_{k, n}) = S_n \supsetneq D_{2n}$ at the boundary $k \in \{1, n - 1\}$ ($n \ge 4$) (extending the $\Delta_{2, 6}$ thrackle dihedral symmetry of Sturmfels–Yu, *Electron. J. Combin.* **11**(1) (2004), #R44, and settling the conjecture still open in Clarke, `arXiv:2610.17988`, Remark 4.9).
- **Theorem 2 (Complete Resolution of Question 6.4, Part 3).** For every $(k, n)$-DOSP $D$ and reflection $\tau \in D_{2n} \setminus C_n$, $w(\tau \cdot D) = s(D) - w(D)$. Hence hypersimplicial $(k, n)$-DOSPs of fixed winding number are $D_{2n}$-invariant **if and only if** $k \in \{1, 2, n - 2, n - 1\}$. For every $n \ge 6$ and $3 \le k \le n - 3$, the remark below Question 6.4 in `[CK25]` is false (explicit witness $((\{1,2\},1),(\{3,4\},1),(\{5,\dots,n\},k-2))$ has $w = 1 \mapsto 2$). Moreover, even $b$-fixed hypersimplicial DOSPs fail to match $H^*(\Delta_{k, n}; D_{2n})[t](b)$ in general (explicit counterexamples at $(3, 6)$ and $(3, 7)$). For $k \in \{1, 2, n - 2, n - 1\}$, Elia–Kim–Supina's cyclic DOSP theorem (`[EKS24, Theorem 3.36]`, quoted in `[CK25, Theorem 1.4]`) extends verbatim to $D_{2n}$; we also correct the even-$n$ diagonal remark after Conjecture 6.3 (for even $n \ge 4$, $H^*_1(\Delta_{2, n}; D_{2n})$ is the permutation character on non-adjacent edge pairs of $C_n$, not on diagonals of the $n$-gon).
- **Theorem 3 (Question 6.4, Part 2 for $\Delta_{2, n}$, and $n = 4, 5$ Classifications for Part 1).** Every subgroup $G \le S_n$ ($n \ge 4$) admitting a $G$-invariant lattice triangulation of $\Delta_{2, n}$ satisfies a stabilizer-pair obstruction ($G_i$ stabilizes a $2$-subset of $[n] \setminus \{i\}$), which forces $\langle H^*_m(\Delta_{2, n}; G), \mathbf{1}_G \rangle \ge 1$ for all $0 \le m \le \lfloor n / 2 \rfloor$, confirming `[CK25, Conjecture 1.5]` (`[Sta11, Conjecture 12.4]` / `[Sta23, Question 4.36]`) unconditionally for $(\Delta_{2, n}, G)$ (the higher-$k$ trivial-multiplicity question remains open). This yields complete subgroup classifications across all lattice triangulations for $\Delta_{2, 4}$ (max $D_8$) and $\Delta_{2, 5}$ (max $D_{10}$ and $C_2^2 = \langle (1\ 2), (3\ 4) \rangle$, complementing the earlier enumeration of the three regular triangulation classes of $\Delta_{2, 5}$ in De Loera–Sturmfels–Thomas, *Combinatorica* **15**(3) (1995), 409–424, and Sturmfels–Yu, *Electron. J. Combin.* **11**(1) (2004), #R44), while full subgroup classification for $n \ge 6$ remains open.
- **Theorem 4 (Exponential-Order Non-Dihedral Unimodular Triangulations & Negative Resolution of the Permutation-Representation Question).** For every $n \ge 4$, $G_n = C_2^{\lfloor n / 2 \rfloor}$ (non-conjugate to any subgroup of $D_{2n}$ for $n \ge 5$, order $2^{\lfloor n/2 \rfloor} > 2n$ for $n \ge 10$) admits an explicit $G_n$-invariant regular unimodular pulling triangulation of $\Delta_{2, n}$. While $H^*_m(\Delta_{2, n}; G_n)$ is a permutation representation for all $m \ne 1$, $H^*_1(\Delta_{2, n}; G_n)$ is a permutation representation of $G_n$ **if and only if** $n \not\equiv 2 \pmod 4$—producing an infinite family ($n = 6, 10, 14, \dots$) of negative answers to Clarke–Kölbl's Section 6 permutation-representation question.

## Repository Layout

- `PAPER.pdf` — Complete mathematical proofs of Theorems 1–4 and Lemmas 1–2.
- `src/verify_hypersimplex_equivariant.py` — Pure-Python exact-integer verifier (`itertools.{combinations, permutations, product}` only; zero floating-point operations or assertions) covering all six verification suites.
- `verify.sh` — Three-stage deterministic verification harness performing file-inventory/manifest/SHA-256 integrity checks (including read-only clean-checkout `.git` hygiene), exact-arithmetic AST lint on the verifier, and dual `python3 -I -B` / `python3 -I -B -O` reproducibility checks.
- `CHECKSUMS.sha256` — Strict SHA-256 manifest of the five release files.
- `LICENSE` — MIT License.

## Verification

Run the deterministic verification harness from any working directory:

```bash
./verify.sh
```

Requires only `bash`, `sha256sum`, `python3` (standard library only), and `git` when running inside a Git clone; completes in about 10 seconds.
