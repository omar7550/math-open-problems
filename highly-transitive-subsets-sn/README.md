# Maximally Partition-Transitive Subsets of the Symmetric Group, Sign-Twisted Juntas, and a Conjecture of Fang and Xia

## Problem Statement

In *Tiling the symmetric group by transpositions*, *Bulletin of the London Mathematical Society* **58** (2026), no. 5, e70366 (`doi:10.1112/blms.70366`; accepted manuscript `arXiv:2506.00360v3`, whose theorem numbering is cited below), Teng Fang and Binzhou Xia posed **Conjecture 4.2**:

> **Conjecture 4.2.** For sufficiently large $n$, there is no $\lfloor(n-2)/2\rfloor$-transitive subset of $S_n$ other than $A_n$ and $S_n$.

## Prior Context and Overview of Results

Literally read without normalizing $\mathrm{id} \in Y$, the odd coset $S_n \setminus A_n$ is $(n-2)$-transitive for every $n \ge 3$. Even after excluding $S_n \setminus A_n$, two prior sources already establish ordinary-transitivity counterexamples to Conjecture 4.2: the recursive product construction of Finucane, Peled, and Yaari (*Random Structures Algorithms* **46** (2015), 531--540, Proposition 1) applied to the $3$-transitive group $\mathrm{PGL}(2, 7) \subset S_8$ implies an infinite dyadic sequence $n = 8 \cdot 2^j$ of $(n/2 - 1)$-transitive subsets of density $1/120$, and a public Lean formalization (`the-omega-institute/trureturing`, PR #41354, merged December 7, 2026, `FangXiaTransitiveSubsets.lean`) proves ordinary $(n-3)$-transitivity for the singleton witness $Y_{\{p\}}$ for every $n \ge 4$.

The full proofs of the new results going beyond these prior results are presented in `paper.pdf`:

1. **Sharp upper transitivity threshold and full partition-transitivity for arbitrary $Y_A$ (Theorem 1.1):**
   - For every $n \ge 3$, the only $(n-2)$-transitive subsets of $S_n$ are $A_n$, $S_n \setminus A_n$, and $S_n$.
   - Extending the singleton ordinary-transitivity witness $Y_{\{p\}}$ of `trureturing` PR #41354 to arbitrary nonempty proper subsets $A \subsetneq [n]$ and non-hook partitions, for every $n \ge 4$ the sign-twisted $1$-dictatorship
     $$Y_A := \{\pi \in A_n : \pi(1) \in A\} \cup \{\pi \in S_n \setminus A_n : \pi(1) \notin A\}$$
     has size $n!/2$, contains $\mathrm{id}$ whenever $1 \in A$, is distinct from $A_n$, $S_n \setminus A_n$, and $S_n$, and is $\lambda$-transitive for every partition $\lambda \vdash n$ other than $(1^n)$ and $(2, 1^{n-2})$ (with multiplicity $\lambda_1! \cdots \lambda_\ell! / 2$). In particular, $Y_A$ is $(n-3)$-transitive (multiplicity $3$), $\lfloor(n-2)/2\rfloor$-transitive for every $n \ge 4$, and satisfies the entire partition-transitivity necessary condition of Fang--Xia Theorems 1.4 and 1.7.
2. **Complete classification of maximally partition-transitive subsets (Theorem 1.2):** For every $n \ge 4$, a nonempty subset $Y \subseteq S_n$ is $\lambda$-transitive for every $\lambda \notin \{(1^n), (2, 1^{n-2})\}$ (equivalently, both $(3, 1^{n-3})$-transitive and $(2, 2, 1^{n-4})$-transitive) if and only if $Y \in \{S_n, A_n, S_n \setminus A_n\}$ or $Y$ is a sign-twisted $1$-dictatorship (on $\pi(i_0)$ or $\pi^{-1}(j_0)$). There are precisely $2n(2^n - n - 2)$ such nontrivial subsets for each $n \ge 4$, all of size $n!/2$, of which $n(2^n - n - 2)$ contain $\mathrm{id}$. The proof includes a short self-contained elementary proof of the degree-$1$ Boolean dictatorship lemma on $S_n$ ($n \ge 4$), crediting Ellis--Friedgut--Pilpel (2011) and Filmus--Ihringer (2019).
3. **Spectral conjugation and doubly exponentially many sign-twisted juntas (Theorem 1.3):** Via the sign automorphism $\Phi_{\mathrm{sgn}}$ of $\mathbb{C}S_n$, any function $h \colon S_n \to \{-1, +1\}$ depending on $r \in \{1, \dots, n - 2\}$ coordinates yields a subset $Y_h = \{\pi \in S_n : \mathrm{sgn}(\pi)h(\pi) = +1\}$ of size $n!/2$ that is $\lambda$-transitive for every $\lambda \vdash n$ with $\ell(\lambda) \le n - r - 1$ (and hence $(n - r - 2)$-transitive whenever $1 \le r \le n - 3$). Setting $r = \lceil n/2 \rceil - 1$ ($n \ge 4$) produces at least $2^{(n)_r} - 2$ distinct nontrivial $\lfloor(n-2)/2\rfloor$-transitive subsets of $S_n$ (at least $2^{(n)_r - 1} - 1$ containing $\mathrm{id}$).
4. **Multi-block parity subsets of sub-half and vanishing density (Theorem 1.4):** While iterating the complete-selection block construction of Martin--Sagan (2006, Section 6) and Finucane--Peled--Yaari (2015, Section 1) with alternating groups at the leaves already yields the uniform-parity $q$-block family of density $2^{-q}$ and ordinary transitivity $m_{\min} - 2$ for arbitrary $q \ge 2$---and Martin--Sagan Section 6 already realizes every two-block image-dependent sign map at the level of ordinary transitivity via the independent choice of target bijections for each split---Theorem 1.4 proves full $\lambda$-transitivity for every partition $\lambda \vdash n$ with $\ell(\lambda) < m_{\min}$ across arbitrary $q \ge 2$ blocks and arbitrary image-dependent sign maps $\varepsilon$, proves exact sharpness at $\ell(\lambda) = m_{\min}$ for the uniform sign map $\varepsilon \equiv (+1, \dots, +1)$, yields balanced $(\lfloor n/q \rfloor - 2)$-transitive subsets of density $2^{-q}$ for every fixed $q \ge 2$ and $n \ge 3q$ (density $1/4$ at $\lfloor(n-4)/2\rfloor$ for $q = 2$, $n \ge 6$), and taking $q(n) = 3\lceil\log_2 n\rceil$ for all $n \ge 54$ yields explicit $\Omega(n / \log n)$-transitive subsets of density at most $n^{-3} < 1/|T_n|$, complementing the non-constructive vanishing-density existence theorem (size at most $(Cn)^{Ct}$) of Kuperberg, Lovett, and Peled (*Geom. Funct. Anal.* **27** (2017), Theorem 1.6).

## Files

- `paper.pdf` — Complete manuscript with self-contained proofs of Theorems 1.1--1.4.
- `verify_highly_transitive_sn.py` — Standalone zero-import, exact-integer Python 3 verification script checking the finite cases and ranges reported in Section 7 of `paper.pdf` ($n \in \{3, 4, 5\}$ for Theorem 1.1(a); $n \in \{4, 5, 6\}$ for Theorem 1.1(b); exhaustive $S_4$ classification and all $250$ nontrivial $S_5$ witnesses for Theorem 1.2; a genuine $2$-junta in $S_6$ for Theorem 1.3; density-$1/4$ witnesses in $S_6$ and $S_7$ plus the $54 \le n \le 1024$ cutoff check for Theorem 1.4).
- `verify.sh` — Reproducibility script checking file integrity, PDF structure, and running the Python verifier.
- `CHECKSUMS.sha256` — SHA-256 manifest for all release files.
- `LICENSE` — MIT License.

## Verification

### Prerequisites

- `Bash`, `awk`, `dirname`, `env`, `grep`, `sha256sum`
- Poppler utilities (`pdfinfo`, `pdftotext`)
- `Python 3` (no third-party packages required)

### Running Verification

From this directory:

```bash
./verify.sh
```

The script may also be invoked from any working directory via `/path/to/verify.sh`.
