# Unbounded Diameter of the Difference Graph for Finite Groups with Trivial Center

This repository contains a complete proof and exact integer computational verification showing that the diameter of the difference graph $D(G)$ is **unbounded** over finite groups $G$ with trivial center $Z(G) = 1$ and connected $D(G)$—even within finite metabelian $\{2, 3\}$-groups of exponent $6$, where every even diameter $2d + 2 \ge 6$ is realized.

## Problem and Prior Context

Following [AACNS17], [Cam22], and [BCDD24, Definitions 1.1–1.3 and Proposition 2.1], the *difference graph* $D(G)$ of a finite group $G$ is obtained from $\operatorname{EPow}(G) - \operatorname{Pow}(G)$ (edges between distinct elements generating a cyclic subgroup with neither a power of the other) by deleting all isolated vertices.

- For finite non-$p$-groups with nontrivial center $Z(G) \ne 1$, Biswas, Cameron, Das, and Dey proved that $D(G)$ is connected with $\operatorname{diam}(D(G)) \le 6$ ([BCDD24, Theorem 5.1]), sharp at the metacyclic group $\mathbb{Z}_7 \rtimes \mathbb{Z}_{12}$ of order $84$ (GAP ID `(84, 1)`, $|Z(G)| = 2$; [BCDD24, Remark 5.2]), and $\operatorname{diam}(D(G)) \le 4$ for finite nilpotent non-$p$-groups ([BCDD24, Theorem 5.3 and Remark 5.4], sharp at $\mathbb{Z}_4 \times \mathbb{Z}_4 \times \mathbb{Z}_6$).
- In [BCDD24, Question 11.1], they asked whether $\operatorname{diam}(D(G))$ can exceed $6$ when $Z(G) = 1$ and $D(G)$ is connected—a threshold already exceeded by the sporadic simple Mathieu group $M_{11}$ of order $7920$, whose twin-reduced difference graph on $385 = 165 + 220$ vertices with diameter $10$ and girth $10$ appears in [BCDD24, Section 10.5] (without being linked there to Question 11.1).
- By contrast, for the commuting graph $\operatorname{Com}(G)$, connected diameter is unbounded when $Z(G) \ne 1$ ([GP13, Theorem 1.1 and Lemma 2.2], finite special $2$-groups), yet bounded when $Z(G) = 1$: at most $10$ on every connected component in general ([MP13, Theorem 1.1]) and at most $8$ for finite soluble groups with connected $\operatorname{Com}(G)$ ([Par13, Theorem 1.1]).

## Main Results (`PAPER.pdf`)

1. **Affine-Incidence Framework (Theorem 1).** For any odd prime $p$, finite-dimensional $\mathbb{F}_p$-vector spaces $V, W$ ($\dim_{\mathbb{F}_p} V \ge 1$), and nonzero subspace $\mathcal{T} \le \operatorname{Hom}_{\mathbb{F}_p}(V, W)$ with $\bigcap_{T \in \mathcal{T}} \ker(T) = \{0\}$, the finite metabelian $\{2, p\}$-group $G(\mathcal{T}) = \big((V \oplus W) \rtimes \mathcal{T}\big) \rtimes \langle \tau \rangle$ ($\tau(v, w, T) = (v, -w, -T)$) has order $2|V||W||\mathcal{T}|$, exponent $2p$, and trivial center $Z(G(\mathcal{T})) = 1$. Its difference graph $D(G(\mathcal{T}))$ is bipartite and twin-reduces to the affine point–flat incidence graph $\mathcal{I}(\mathcal{T}, \mathcal{K})$ of $\mathcal{T}$ against cosets of $K_v = \{S \in \mathcal{T} : S(v) = 0\}$ ($v \in V \setminus \{0\}$). Moreover, $D(G(\mathcal{T}))$ is connected iff $\Sigma = \{S \in \mathcal{T} \setminus \{0\} : \ker(S) \ne \{0\}\}$ generates $(\mathcal{T}, +)$, with an exact diameter formula in terms of $\operatorname{Cay}(\mathcal{T}, \Sigma)$.
2. **Unbounded Diameter for Trivial-Center Groups (Theorem 2 and Corollary 2.1).** For every integer $d \ge 2$, every odd prime power $q = p^k \ge d$, and every subfield $\mathbb{F}_r \subseteq \mathbb{F}_q$, choosing $d$ pairwise distinct scalars $\lambda_1, \dots, \lambda_d \in \mathbb{F}_q$ defines a finite metabelian $\{2, p\}$-group $G_{q, r, d}$ of order $2 q^{d+2} r^d$, Fitting length $2$, derived length $2$, exponent $2p$, and $Z(G_{q, r, d}) = 1$ such that:
   - $D(G_{q, r, d})$ is connected and bipartite on $q^d r^d + (q - 1)(q + 1 - d) r^d + d(q - 1) r^{d - 1}$ vertices (twin-reducing to $\mathcal{I}_{r, d}$ on $2 r^d + d r^{d - 1}$ vertices) with exact diameter
     $$\operatorname{diam}\big(D(G_{q, r, d})\big) = 2d + 2;$$
   - $\operatorname{diam}\big(\operatorname{Com}(G_{q, r, d})\big) = 3$ for all $d \ge 2$, while the unique non-clique connected component of $\operatorname{EPow}(G_{q, r, d}) \setminus \{1\}$ also has exact diameter $2d + 2$.
   - Setting $p = 3$, $r = 3$, and $q = 3^{\lceil \log_3 d \rceil}$ realizes **every even integer $2d + 2 \ge 6$** among finite metabelian $\{2, 3\}$-groups of exponent $6$ with $Z(G) = 1$, establishing an exact inversion of the [GP13]/[MP13]/[Par13] commuting-graph dichotomy.
3. **Small-Order Metacyclic and Solvable Witnesses (Theorem 3).**
   - For every odd prime $p$ and every prime $r \equiv 1 \pmod{4p}$, the metacyclic group $M_{p, r} = (\mathbb{Z}_p \times \mathbb{Z}_r) \rtimes \mathbb{Z}_{4p}$ of order $4 p^2 r$ has $Z(M_{p, r}) = 1$, $|V(D(M_{p, r}))| = r(p + 1)^2 + p - 2$ ($2 + 5r$ twin classes), and exact $\operatorname{diam}(D(M_{p, r})) = 8$ (smallest instance $M_{3, 13}$ of order $468$).
   - The solvable $\{2, 3\}$-group $G_{10} = \mathbb{F}_3^4 \rtimes H_2$ of Fitting length $2$ and order $5184 < 7920 = |M_{11}|$ ($|H_2| = 64$) has $Z(G_{10}) = 1$, $|V(D(G_{10}))| = 1154$ ($258$ twin classes), connected $D(G_{10})$, and exact $\operatorname{diam}(D(G_{10})) = 10$.

## Verification

Run the self-contained exact verification suite (requires only `bash`, `python3`, and `sha256sum`):

```bash
./verify.sh
```

`verify.sh` enforces a strict AST gate (only `itertools` and `sys`, zero floats/complex/`/`/`**`/`assert`), runs `src/verify_diffgraph_diam.py` under both `python3 -I -B` and `python3 -I -B -O` checking empty `stderr` and byte-identical `stdout`, verifies the exact six-file repository inventory and five-entry `CHECKSUMS.sha256` manifest completeness, and runs `sha256sum -c --strict CHECKSUMS.sha256`. On the concrete finite groups ($G_{3,3,2}$, $G_{3,3,3}$, $M_{3,13}$, $M_{3,37}$, $M_{5,41}$, $G_{10}$), `src/verify_diffgraph_diam.py` checks identity and inverses over all elements, closure on generator pairs and full generator closure over all $|G|$ elements, associativity on all generator triples plus a deterministic strided $24$-element sample, trivial center, cyclic-subgroup construction of $D(G)$, exact open-neighborhood twin counts, all-pairs BFS diameter on the twin quotient (transferred to $D(G)$ via Lemma 1.1), and enforced element-order / witness-path signatures.

## Repository Contents

- `PAPER.pdf` — Full proofs of Theorems 1–3, Lemma 1.1, and Corollary 2.1.
- `README.md` — Summary, prior-art context, and verification instructions.
- `src/verify_diffgraph_diam.py` — Exact integer verifier for concrete raw-group witnesses ($G_{3,3,2}$, $G_{3,3,3}$, $M_{3,13}$, $M_{3,37}$, $M_{5,41}$, $G_{10}$) and higher-diameter affine-incidence quotients ($\mathcal{I}_{5,4}$, $\mathcal{I}_{5,5}$, $\mathcal{I}_{3,4}$, $\mathcal{I}_{3,5}$, $\mathcal{I}_{3,6}$ up to diameter $14$).
- `verify.sh` — Reproducible verification and integrity gate.
- `CHECKSUMS.sha256` — SHA-256 checksums for the five other release files (`LICENSE`, `PAPER.pdf`, `README.md`, `src/verify_diffgraph_diam.py`, `verify.sh`).
- `LICENSE` — MIT License.

## References

- **[AACNS17]** G. Aalipour, S. Akbari, P. J. Cameron, R. Nikandish, and F. Shaveisi, *On the structure of the power graph and the enhanced power graph of a group*, Electron. J. Combin. **24**(3) (2017), P3.16. DOI: `10.37236/6497`.
- **[BCDD24]** S. Biswas, P. J. Cameron, A. Das, and H. K. Dey, *On the difference of the enhanced power graph and the power graph of a finite group*, J. Combin. Theory Ser. A **208** (2024), 105932. DOI: `10.1016/j.jcta.2024.105932` (arXiv:2206.12422).
- **[Cam22]** P. J. Cameron, *Graphs defined on groups*, Int. J. Group Theory **11**(2) (2022), 53–107. DOI: `10.22108/ijgt.2021.127679.1681` (arXiv:2102.11177).
- **[GP13]** M. Giudici and C. Parker, *There is no upper bound for the diameter of the commuting graph of a finite group*, J. Combin. Theory Ser. A **120**(7) (2013), 1600–1603. DOI: `10.1016/j.jcta.2013.05.008`.
- **[MP13]** G. L. Morgan and C. W. Parker, *The diameter of the commuting graph of a finite group with trivial centre*, J. Algebra **393** (2013), 41–59. DOI: `10.1016/j.jalgebra.2013.06.031`.
- **[Par13]** C. Parker, *The commuting graph of a soluble group*, Bull. London Math. Soc. **45**(4) (2013), 839–848. DOI: `10.1112/blms/bdt005`.
