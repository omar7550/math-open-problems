# Complete Characterization of Edge-Colored Complete Graph Embeddings into the Power, Enhanced Power, and Commuting Graph Hierarchy

This repository contains a complete proof and exact integer computational verification establishing necessary and sufficient conditions for embedding finite 3-colored and 4-colored complete graphs into the power, enhanced power, and commuting graph hierarchy $\operatorname{Pow}(G) \subseteq \operatorname{EPow}(G) \subseteq \operatorname{Com}(G)$ of a finite group $G$—completely resolving **Question 11.3** of Biswas, Cameron, Das, and Dey [BCDD24] (*J. Combin. Theory Ser. A* **208** (2024), 105932) and simultaneously generalizing Cameron's three-color universality theorem [Cam22, Theorem 5.9].

## Problem and Prior Context

Following [AACNS17], [Cam22, Section 2.1 and Theorem 5.9], and [BCDD24, Definitions 1.1–1.3], every finite group $G$ carries the spanning chain of loopless simple graphs $\operatorname{Pow}(G) \subseteq \operatorname{EPow}(G) \subseteq \operatorname{Com}(G) \subseteq K_{|G|}$ (with difference graph edges $E(\operatorname{EPow}(G)) \setminus E(\operatorname{Pow}(G))$).

- For the difference graph alone, Biswas, Cameron, Das, and Dey proved universality in [BCDD24, Theorem 4.7] (every finite graph is an induced subgraph of $D(G)$ for some finite abelian group $G$).
- For the upper pair $(\operatorname{EPow}(G), \operatorname{Com}(G))$, Cameron proved in [Cam22, Theorem 5.9] that **every** finite 3-edge-colored complete graph embeds into some finite group $G$ with red edges in $\operatorname{EPow}(G)$, green edges in $\operatorname{Com}(G) - \operatorname{EPow}(G)$, and blue edges non-adjacent in $\operatorname{Com}(G)$.
- In [BCDD24, Question 11.3], Biswas, Cameron, Das, and Dey asked for necessary and sufficient conditions for a finite red/green/blue complete graph $(V, R, G, B)$ to embed into a finite group $G_0$ with red edges in $\operatorname{Pow}(G_0)$, green edges in $\operatorname{EPow}(G_0) - \operatorname{Pow}(G_0)$, and blue edges non-adjacent in $\operatorname{EPow}(G_0)$, asking in particular whether comparability of $R$ together with a common neighbor for every green edge is sufficient.

## Main Results (`PAPER.pdf`)

1. **Complete 4-Color Hierarchy and Question 11.3 Characterization (Theorem 1 and Corollaries 1.1–1.2).** A finite 4-colored complete graph $(V, C_1, C_2, C_3, C_4)$ embeds into a finite group $G$ (with $C_1 \subset \operatorname{Pow}(G)$, $C_2 \subset \operatorname{EPow}(G) - \operatorname{Pow}(G)$, $C_3 \subset \operatorname{Com}(G) - \operatorname{EPow}(G)$, $C_4 \subset \overline{\operatorname{Com}(G)}$) **if and only if** there exists a partial order $(V, \le)$ whose comparability graph is $(V, C_1)$ such that both $C_3 \cup C_4$ and $C_4$ are upward-closed in $(V, \le)$ (equivalently, $x < y \implies N_{C_3 \cup C_4}(x) \subseteq N_{C_3 \cup C_4}(y)$ and $N_{C_4}(x) \subseteq N_{C_4}(y)$). Whenever this holds, an explicit direct product of prime-order cyclic groups $C_p$, elementary abelian groups $C_r^2$, and odd-prime Heisenberg groups $\operatorname{Heis}(s)$ of pairwise coprime orders realizes the embedding inside a finite **nilpotent group of class at most $2$** (and inside a **finite abelian group** whenever $C_4 = \emptyset$). Setting $C_4 = \emptyset$ resolves [BCDD24, Question 11.3]—identifying RGB embeddability with the poset-with-inconsistent-pairs structure of Ardila, Owen, and Sullivant [AOS12, Definition 2.2] and recovering [BCDD24, Theorem 4.7]—while setting $C_1 = \emptyset$ recovers [Cam22, Theorem 5.9].
2. **Refutation of Proposed Conditions and Complete Minimal Obstructions (Corollary 1.3 and Theorem 2).**
   - The second condition proposed in [BCDD24, Question 11.3] is not necessary (already failing for $K_2$ with a single green edge embedded as $\{2, 3\} \subset \mathbb{Z}/6\mathbb{Z}$, as already implicit in $D(C_6) = P_3$ noted in [Man26]).
   - Comparability of $R$ is not sufficient even when $G = \emptyset$: every $3$-vertex RGB complete graph ($27/27$; and all $64/64$ $3$-vertex $4$-colored complete graphs) is embeddable, whereas on $4$ vertices there are **exactly $9$ isomorphism types** ($105/729$ labeled graphs, $8$ local incomparable-$N_B$ types and $1$ pure Gallai-forcing type, including two green-free obstructions $R = C_4, B = 2K_2$ and $R = P_4, B = \overline{P_4}$) of minimal non-embeddable RGB graphs.
   - For every integer $k \ge 2$, the $(2k + 1)$-vertex graph $\Omega_{2k+1}$ with red forest $P_{2k} \sqcup K_1$ and two blue edges is minimally non-embeddable, ruling out any finite forbidden-induced-subgraph characterization even when $R$ is a forest.
3. **Reduction to Partial Transitive Orientation Extension and Deterministic $O(n^3)$ Recognition (Lemma 4.1 and Theorem 3).** Theorem 1 reduces group embeddability to partial transitive orientation extension on $R = (V, C_1)$ with the strictly forced arcs $D_0$. Applying the linear-time modular-decomposition algorithm of Münch, Rutter, and Stumpf [MRS24, Section 3 and Theorem 3] to $(R, D_0)$ gives deterministic $O(n^3)$ recognition and $O(n^3)$ coordinate construction of the group embedding (2); `PAPER.pdf` also credits the Gallai-forcing and transitivity closure criterion of Klavík, Kratochvíl, Krawczyk, and Walczak [KKKW12, Section 2 and Proposition 1], includes a self-contained modular-decomposition extension proof (Lemma 4.1, building on [Gal67], [Gol77]), and implements the $O(n^3)$ closure recognition plus $O(n^5)$ iterated greedy closure extension in the verifier.

## Verification

Run the self-contained exact verification suite (requires standard POSIX/GNU tools `bash`, `python3`, `sha256sum`, `cmp`, `mktemp`, `cat`, `rm`, and `dirname`; if `git` is present, `verify.sh` also uses `git rev-parse` when validating an existing `.git` directory):

```bash
./verify.sh
```

`verify.sh` enforces a strict AST gate (only `itertools` and `sys`, zero floats/complex/`/`/`**`/`assert`), runs `src/verify_rgb_embed.py` under both `python3 -I -B` and `python3 -I -B -O` checking empty `stderr` and byte-identical `stdout`, verifies the exact six-file repository inventory and five-entry `CHECKSUMS.sha256` manifest completeness, and runs `sha256sum -c --strict CHECKSUMS.sha256`. Specifically, `src/verify_rgb_embed.py` checks identity, explicit inverses, exponent $s$, centrality of $(0, 0, 1)$, commutator inclusion $[x, y] \in \langle (0, 0, 1) \rangle$ on all pairs, $[\alpha, \beta] = (0, 0, 1)$, and associativity (exhaustive over all $27^3$ triples for $\operatorname{Heis}(3)$ and on generator triples plus a $15$-element sample for $\operatorname{Heis}(5)$), verifies the $\{2, 3\} \subset \mathbb{Z}/6\mathbb{Z}$ green $K_2$ embedding, exhaustively verifies exact agreement between brute-force partial-order search and the $O(n^3)$ Gallai + transitivity closure algorithm on all $27$ ($n = 3$), $729$ ($n = 4$), and $59{,}049$ ($n = 5$) 3-color graphs and all $64$ ($n = 3$) and $4{,}096$ ($n = 4$) 4-color graphs, constructs and verifies concrete finite abelian or class-$\le 2$ nilpotent embeddings edge-by-edge via Lemma 2.1 for all embeddable $n = 3$ and $n = 4$ instances ($27$, $624$, $64$, $3{,}166$) and all $2k + 1$ single-vertex deletions $\Omega_{2k+1} - u$ ($k = 2, \dots, 6$; implying embeddability of every proper induced subgraph by heredity), and enforces all $9$ canonical $4$-vertex obstruction signatures and multiplicities.

## Repository Contents

- `PAPER.pdf` — Full proofs of Theorems 1–3, Lemmas 2.1 and 4.1, and Corollaries 1.1–1.3.
- `README.md` — Summary, prior-art context, and verification instructions.
- `src/verify_rgb_embed.py` — Exact integer verifier for all exhaustive enumerations, $O(n^3)$ Gallai closure checks, concrete finite abelian and Heisenberg-product embeddings, and $\Omega_{2k+1}$ single-vertex-deletion checks.
- `verify.sh` — Reproducible verification and integrity gate.
- `CHECKSUMS.sha256` — SHA-256 checksums for the five other release files (`LICENSE`, `PAPER.pdf`, `README.md`, `src/verify_rgb_embed.py`, `verify.sh`).
- `LICENSE` — MIT License.

## References

- **[AACNS17]** G. Aalipour, S. Akbari, P. J. Cameron, R. Nikandish, and F. Shaveisi, *On the structure of the power graph and the enhanced power graph of a group*, Electron. J. Combin. **24**(3) (2017), P3.16. DOI: `10.37236/6497`.
- **[AOS12]** F. Ardila, M. Owen, and S. Sullivant, *Geodesics in $\operatorname{CAT}(0)$ cubical complexes*, Adv. in Appl. Math. **48**(1) (2012), 142–163. DOI: `10.1016/j.aam.2011.06.004` (arXiv:1101.2428).
- **[BCDD24]** S. Biswas, P. J. Cameron, A. Das, and H. K. Dey, *On the difference of the enhanced power graph and the power graph of a finite group*, J. Combin. Theory Ser. A **208** (2024), 105932. DOI: `10.1016/j.jcta.2024.105932` (arXiv:2206.12422).
- **[Cam22]** P. J. Cameron, *Graphs defined on groups*, Int. J. Group Theory **11**(2) (2022), 53–107. DOI: `10.22108/ijgt.2021.127679.1681` (arXiv:2102.11177).
- **[Gal67]** T. Gallai, *Transitiv orientierbare Graphen*, Acta Math. Acad. Sci. Hungar. **18**(1–2) (1967), 25–66. DOI: `10.1007/bf02020961`.
- **[Gol77]** M. C. Golumbic, *The complexity of comparability graph recognition and coloring*, Computing **18**(3) (1977), 199–208. DOI: `10.1007/bf02253207`.
- **[KKKW12]** P. Klavík, J. Kratochvíl, T. Krawczyk, and B. Walczak, *Extending partial representations of function graphs and permutation graphs*, in Algorithms — ESA 2012, Lecture Notes in Comput. Sci. **7501**, Springer, 2012, pp. 671–682. DOI: `10.1007/978-3-642-33090-2_58` (arXiv:1204.6391).
- **[Man26]** P. Manna, *Claw-free difference graphs of finite groups*, arXiv:2611.27414 (2026).
- **[MRS24]** M. Münch, I. Rutter, and P. Stumpf, *Partial and simultaneous transitive orientations via modular decompositions*, Algorithmica **86**(4) (2024), 1263–1292. DOI: `10.1007/s00453-023-01188-y` (arXiv:2209.13175).
