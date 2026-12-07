# Structure of Claw-Free Strongly Chordal Graphs and Koszul Binomial Edge Ideals

Complete resolution of both open questions in Section 5 of Adam LaClair, Matthew Mastroeni, Jason McCullough, and Irena Peeva, *Koszul binomial edge ideals*, *Forum of Mathematics, Sigma* **14** (2026), e3, `doi:10.1017/fms.2025.10153`, `arXiv:2601.15243` (`[LMMP26]`), characterizing all claw-free strongly chordal graphs (equivalently, all graphs with Koszul binomial edge ideals) via disjoint-branch clique trees and classifying the maximal $r$-connected closed-subgraph equivalence across all $(k, r) \in \mathbb{Z}_{\ge 2} \times \mathbb{Z}_{\ge 1}$.

## Main Results (`PAPER.pdf`)

1. **Theorem 1 (Disjoint-Branch Clique-Tree Characterization).** Building on classical chordal, strongly chordal, interval, proper-interval, and closed-graph theory (`[Dir61]`, `[FG65]`, `[Rob69]`, `[Far83]`, `[BP93]`, `[CR14]`), the earlier vertex-clique-partition orientation result of Confessore, Dell'Olmo, and Giordani `[CDG99]`, and Berit Grußien's clique-tree uniqueness and star/fork branching-clique classification for claw-free chordal graphs (`[Gru19, Lemmas 3.1–3.2, Corollary 3.6, Lemma 3.7]`), we give short self-contained proofs of Lemmas 1–2 (adjacent-separator incomparability as a consequence of `[Gru19, Lemmas 3.1–3.2]`, and clique-tree uniqueness `[Gru19, Corollary 3.6]`) and establish the complete if-and-only-if characterization directly inside all chordal graphs (without pre-assuming claw-freeness or clique-tree uniqueness): a connected graph $G$ is claw-free and strongly chordal (equivalently, its binomial edge ideal $J_G$ is Koszul by `[LMMP26, Theorem 1.2, Corollary 2.4]`) if and only if $G$ is chordal and admits a clique tree $T$ (necessarily unique) such that:
   - at every branching clique $C \in V(T)$ ($\deg_T(C) \ge 3$), the incident minimal separators $\{C \cap C' : C' \in N_T(C)\}$ are pairwise disjoint; and
   - every maximal branch-free path $P$ in $T$ induces a closed (proper interval) subgraph $G[P]$.
2. **Theorem 2 (Sharp Twin Connectivity-Clique Thresholds).** For any $r \ge 1$ and $k \ge 2$, let $G$ be an $r$-connected, claw-free, chordal graph with $\omega(G) \le k$ (under either standard vertex connectivity $\kappa(G) \ge r$ or the no-small-cutset convention of `[LMMP26, Section 5]`):
   - Counting separator incidences from `[Gru19, Lemma 3.1, Lemma 3.7]` and Theorem 1(i) shows that $r > 2k/3$ forces $G$ to be closed (and automatically strongly chordal), and $r > k/3$ forces $G$ to be closed when $G$ is strongly chordal.
   - Both thresholds are sharp for every $k \ge 3$, witnessed by the balanced $3$-sun blow-ups $S_3(\lfloor k/3 \rfloor, \lfloor (k+1)/3 \rfloor, \lfloor (k+2)/3 \rfloor)$ ($\omega = k$, $\kappa = \lfloor 2k/3 \rfloor$) and the padded generalized thick nets $TN_{\lfloor k/3 \rfloor, k}$ ($\omega = k$, $\kappa = \lfloor k/3 \rfloor$). In particular, the thick net $TN$ of `[LMMP26, Example 5.2]` has $\omega(TN) = 6$ and is isomorphic to $TN_{2,6}$.
3. **Theorem 3 (Complete $(k, r)$ Classification, Optimal $\omega \le 5$ Block Extension, and $r = k - 1$ Verdict).**
   - Extending `[LMMP26, Corollary 5.1]` (which built on `[EHH14, Theorem 2.6]`) optimally from $\omega(G) \le 3$ to $\omega(G) \le 5$: a connected graph $G$ with $\omega(G) \le 5$ is claw-free and strongly chordal if and only if $G$ is claw-free and every block of $G$ is closed (sharp at $\omega = 6$ via $TN_{2,6}$).
   - Across all $(k, r) \in \mathbb{Z}_{\ge 2} \times \mathbb{Z}_{\ge 1}$ on connected graphs with $\omega(G) \le k$, being claw-free and strongly chordal is equivalent to being claw-free, chordal, and having every maximal $r$-connected subgraph closed **if and only if** ($k = 2$ and $r \ge 1$) or ($k \in \{3, 4, 5\}$ and $r = 2$) — in particular, **never** for any $k \ge 6$ and $r \ge 1$ (forward fails for $k \ge 3r$ via $TN_{r,k}$; converse fails for $k \ge 3, r \ge 3$ via $S_3$ and $S_3(1, 1, k - 2)$). Without claw-freeness on the right-hand side, the equivalence holds **if and only if** $(k, r) = (2, 1)$ (broken for all $r \ge 2$ by $K_{1,3}$).
   - For $r = k - 1$ (`[LMMP26, Section 5]`): the equivalence holds at $k = 2$, fails verbatim at $k = 3$ without claw-freeness ($K_{1,3}$) while holding with claw-freeness, and for every $k \ge 4$ has a true forward implication (even for claw-free chordal graphs) and a false converse even under claw-freeness, $\omega(G) = k$, and $\lfloor 2k/3 \rfloor$-connectivity.
4. **Theorem 4 (Rigid Path-Power Classification).** For every $k \ge 2$, a graph $H$ with $\omega(H) \le k$ and $|V(H)| \ge k$ is $(k - 1)$-connected, claw-free, and strongly chordal (equivalently, $(k - 1)$-connected and closed) if and only if $H \cong K_k$ or $H \cong P_n^{k-1}$ for some $n \ge k + 1$ (with the small cliques $K_m$, $1 \le m < k$, additionally included under the no-small-cutset convention). For every $k \in \{2\} \cup \{4, 5, \dots\}$, strong chordality is automatic from chordality; at $k = 3$, the tent $S_3$ witnesses sharpness.

## Verification

Run the self-contained verification script from this directory (or from any working directory by invoking its path):

```bash
./verify.sh
```

`verify.sh` enforces three stages in strict order:
1. **Inventory, symlink, `.git`, and checksum gate (before executing any verifier code):** verifies the exact 6-file working-tree inventory, rejects any symlink (including inside `.git`), validates standard `.git` metadata/cleanliness/`git fsck` when run inside a git clone, checks the manifest structure of `CHECKSUMS.sha256`, and runs `sha256sum -c --strict CHECKSUMS.sha256`.
2. **Hardened AST gate on `src/verify_cfsc_structure.py`:** permits only `import itertools` (restricted to `combinations` and `combinations_with_replacement`), and bans `assert`, true division `/`, exponentiation `**`, `@`, float/complex literals, dunder names/attributes (other than `__name__`), and reflection/floating-point builtins.
3. **Dual execution gate:** runs `python3 -I -B` and `python3 -I -B -O` on `src/verify_cfsc_structure.py`, requiring empty `stderr` and byte-identical `stdout`.

`src/verify_cfsc_structure.py` executes 6 exact integer verification suites:
1. Exhaustive verification over all $27{,}476$ connected labeled graphs on $1 \le n \le 6$ vertices ($13{,}884$ connected chordal, $6{,}564$ connected claw-free chordal, $6{,}444$ connected claw-free strongly chordal, $11{,}270$ connected claw-free with $\omega \le 5$) for Lemmas 1–2, Theorem 1, and Theorem 3(1).
2. Exact verification of `[LMMP26, Example 5.2]`'s $21$-edge thick net $TN \cong TN_{2,6}$, its maximal $3$-connected subgraphs under both connectivity conventions, its successive claw-avoiding simplicial edge deletions (`e1 = {5, 9}` and `e2 = {4, 9}` per `[LMMP26, Definition 2.5]`), all $4{,}096$ subgraphs preserving its three pendant triangles, and all unordered triples of subsets of $\{0, \dots, k - 1\}$ of size $2 \le |S_i| \le k - 1$ for $k \in \{4, 5, 6\}$ (fixing central $K_k$ labels and treating the three leaves as interchangeable: $0$ valid for $k \in \{4, 5\}$ and $15 = \binom{6}{2}\binom{4}{2}/3!$ disjoint-pair partitions for $k = 6$, all isomorphic to $TN_{2,6}$).
3. Exact verification of Theorem 2's extremal families $TN_{\lfloor k/3 \rfloor, k}$ ($3 \le k \le 10$) and balanced $S_3(\lfloor k/3 \rfloor, \lfloor (k+1)/3 \rfloor, \lfloor (k+2)/3 \rfloor)$ ($3 \le k \le 9$).
4. Exact verification of Theorem 3's complete $(k, r)$ and $r = k - 1$ witnesses via exact recursive min-cut decomposition under both connectivity conventions: $K_{1,3}$ at $r \in \{2, 3\}$ (empty vs. exact three $K_2$ edges), $S_3$ at $k = 3, r \in \{3, 4\}$ (empty vs. exact four $K_3$ cliques), $11$ forward-failure witnesses $TN_{r,k}$ ($r = 1, 3 \le k \le 8$; $r = 2, 6 \le k \le 8$; $r = 3, 9 \le k \le 10$), $S_3(1, 1, k - 2)$ for $4 \le k \le 8$, and balanced $S_3$ for $4 \le k \le 8$.
5. Exact verification of five concrete multi-block and sharpness witnesses for Theorem 3(1) on $n = 8, 9, 10$ vertices ($\omega \in \{4, 5, 6\}$).
6. Exhaustive verification of Theorem 4 over all labeled graphs on $2 \le n \le 6$ vertices for $k \in \{2, 3, 4, 5\}$ (including the $120$ labeled copies of $S_3$ at $k = 3$) plus direct forward verification of all $30$ path powers $P_n^{k-1}$ for $2 \le k \le 6$, $k \le n \le k + 5$.

## Repository Contents

- `PAPER.pdf` — Self-contained mathematical paper with complete proofs of Lemmas 1–2 and Theorems 1–4.
- `README.md` — Overview, main results, and verification instructions.
- `src/verify_cfsc_structure.py` — Exact integer, zero-floating-point Python verification script.
- `verify.sh` — Reproducible three-stage verification harness (inventory/symlink/`.git`/checksum gate, hardened AST gate, and dual `-B`/`-B -O` gate).
- `CHECKSUMS.sha256` — SHA-256 manifest for the five release files.
- `LICENSE` — MIT License.

## References

- `[BP93]` J. R. S. Blair and B. W. Peyton, *An introduction to chordal graphs and clique trees*, in *Graph Theory and Sparse Matrix Computation*, IMA Vol. Math. Appl. **56**, Springer, New York (1993), 1–29, `doi:10.1007/978-1-4613-8369-7_1`.
- `[CDG99]` G. Confessore, P. Dell'Olmo, and S. Giordani, *Partitioning cliques of claw-free strongly chordal graphs*, in *Operations Research Proceedings 1998* (P. Kall and H.-J. Lüthi, eds.), Springer, Berlin (1999), 142–151.
- `[CR14]` M. Crupi and G. Rinaldo, *Closed graphs are proper interval graphs*, Analele Ştiinţifice ale Universităţii "Ovidius" Constanţa, Seria Matematică **22**(3) (2014), 37–44, `doi:10.2478/auom-2014-0048`.
- `[Dir61]` G. A. Dirac, *On rigid circuit graphs*, Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg **25** (1961), 71–76, `doi:10.1007/BF02992776`.
- `[EHH14]` V. Ene, J. Herzog, and T. Hibi, *Koszul binomial edge ideals*, in *Bridging Algebra, Geometry, and Topology* (D. Ibadula and W. Veys, eds.), Springer Proceedings in Mathematics & Statistics **96**, Springer, Cham (2014), 125–136, `doi:10.1007/978-3-319-09186-0_8`.
- `[Far83]` M. Farber, *Characterizations of strongly chordal graphs*, Discrete Mathematics **43**(2–3) (1983), 173–189, `doi:10.1016/0012-365X(83)90154-1`.
- `[FG65]` D. R. Fulkerson and O. A. Gross, *Incidence matrices and interval graphs*, Pacific Journal of Mathematics **15**(3) (1965), 835–855, `doi:10.2140/pjm.1965.15.835`.
- `[Gru19]` B. Grußien, *Capturing logarithmic space and polynomial time on chordal claw-free graphs*, Logical Methods in Computer Science **15**(3) (2019), Paper No. 2, `doi:10.23638/LMCS-15(3:2)2019`, `arXiv:1802.10331`.
- `[LMMP26]` Adam LaClair, Matthew Mastroeni, Jason McCullough, and Irena Peeva, *Koszul binomial edge ideals*, Forum of Mathematics, Sigma **14** (2026), e3, `doi:10.1017/fms.2025.10153`, `arXiv:2601.15243`.
- `[Rob69]` F. S. Roberts, *Indifference graphs*, in *Proof Techniques in Graph Theory* (F. Harary, ed.), Academic Press, New York (1969), 139–146.
