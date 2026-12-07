# Sharp Non-Commutative Matrix-Trace Sum-of-Squares Bounds and Complete Classification of Rainbow Four-Cycles in Balanced Colorings of Complete Graphs

This repository contains the mathematical proofs (`PAPER.pdf`) and standalone exact-integer verification suite (`src/verify_balanced_rainbow_c4.py`) establishing a sharp universal non-commutative matrix-trace sum-of-squares identity and applying it to Erdős Problem #811 (Erdős–Tuza 1993). Building on prior work—Erdős–Tuza's asymptotic four-color rainbow $C_4$ bound $d(n, C_4) \le (\frac{1}{4} - c) n$ (`[ET93, Theorem 3]`, which settles eventual four-color rainbow $C_4$ existence, yields an existential near-uniform four-color minimum-degree region without regularity, and combines with the July 2026 *Erdős Problem a Day* working report `[EPAD26]` to give eventual positivity for all $m \le 4$ graphs and for $C_4$-core graphs with $4 \mid m$ by palette merging) and the classical scalar sample-kurtosis bound of Dalén (`[Dal87]`) and Sharma–Bhandari (`[SB15, eq. (5)]`, implying the commuting case of Theorem 1 via simultaneous diagonalization)—we determine the complete zero-exception admissible-order classification and explicit counts of rainbow $C_4$ across all $m \ge 4$, explicit finite degree thresholds for all $C_4$-core graphs across all $m \ge 4$ (and all $m \le 4$-edge graphs), and an explicit open density region with explicit $O_m(n^3)$ error terms for non-uniform regular colorings.

## Main Results

- **Sharp Universal Non-Commutative Matrix-Trace SOS Identity (Theorem 1):** For every integer $m \ge 4$ and every $m$-tuple of real symmetric $n \times n$ matrices $E_0, \dots, E_{m-1}$ with $\sum_{i=0}^{m-1} E_i = 0$,
  $$(m - 1)(m - 2)\Bigl(16(m^2 - 3m + 3)\, S_4^{(m)}(E) + 6(m - 2)(m - 3)\sum_{i=0}^{m-1} \operatorname{Tr}(E_i^4)\Bigr)$$
  $$= 3 \sum_{0 \le i < j \le m-1} \left\| (m - 1)(m - 2) X_{ij} + 2(m - 1)(E_i^2 + E_j^2) - 2 S \right\|_F^2 \;+\; m(m - 1)(m - 2)(m - 3) \sum_{0 \le i < j \le m-1} \|[E_i, E_j]\|_F^2 \;\ge\; 0,$$
  lifting the classical scalar sample-kurtosis bound of Dalén (`[Dal87]`) and Sharma–Bhandari (`[SB15, eq. (5)]`) (which gives the commuting case via simultaneous diagonalization) to non-commuting symmetric matrices with an explicit commutator term and giving $S_4^{(m)}(E) \ge -\frac{3(m - 2)(m - 3)}{8(m^2 - 3m + 3)} \sum_{i=0}^{m-1} \operatorname{Tr}(E_i^4)$ with exact equality characterization for every $m \ge 4$.
- **Complete Zero-Exception Classification and Explicit Counts of Rainbow $C_4$ (Theorem 2):** Strengthening the eventual $4$-color existence theorem of Erdős–Tuza (1993, Theorem 3), proves that for every $m \ge 4$ and every admissible $n = m d + 1$ ($d \ge 1$, $n d$ even), every completely balanced $m$-coloring of $K_n$ contains a rainbow $C_4$ **if and only if $(m, n) \neq (4, 9)$**. At $(m, n) = (4, 9)$, the four parallel classes of $\mathrm{AG}(2, 3)$ on $\mathbb{F}_3^2$ avoid rainbow $C_4$ and attain exact equality in Theorem 1. For every $(m, n) \neq (4, 9)$, $N_{\mathrm{rb}}(C_4) = \Omega_m(n^4)$ (for $m = 4$: $N_{\mathrm{rb}}(C_4) \ge \frac{3}{448} n^4 - O(n^3)$, already $\ge \frac{7701}{56} > 137$ at the exact sharp threshold $n = 17$).
- **Explicit Thresholds for All $C_4$-Core Graphs and All $m \le 4$-Edge Graphs (Theorem 3 & Corollary 3.1):** Every graph $G$ with $m \ge 4$ edges, $v$ vertices, and $2$-core $C_4$ appears rainbow in every completely balanced $m$-coloring of $K_{m d + 1}$ whenever $d \ge \max(v - 1, 4)$ ($d \ge v - 1$ for $m \ge 5$), covering all $m \ge 4$ (not only $4 \mid m$ via palette merging). Combined with known forest and $K_3$-core thresholds (Erdős–Tuza 1993; *Erdős Problem a Day* working report, July 2026), this yields explicit finite degree thresholds across all graphs with $m \le 4$ edges.
- **Non-Uniform Regular Colorings (Theorem 4):** Complementing the existential near-uniform $4$-color minimum-degree bound of `[ET93, Theorem 3]`, extends to arbitrary $d_c$-regular $m$-colorings with densities $p_c = d_c / (n - 1)$ with explicit $O_m(n^3)$ error bounds, forcing $\Omega(n^4)$ rainbow $C_4$'s **for all sufficiently large $n$** whenever $3 e_4(\mathbf{p}) > \frac{3(m - 2)(m - 3)}{8(m^2 - 3m + 3)} \sum_{c=0}^{m-1} p_c^3(1 - p_c)$ (for $m = 4$: $28\, p_0 p_1 p_2 p_3 > \sum_{c=0}^3 p_c^3(1 - p_c)$).

## Verification

Run the standalone verification script from the repository root or from any other working directory via `/path/to/verify.sh`:

```bash
./verify.sh
# or from any other working directory:
/path/to/verify.sh
```

`verify.sh` checks:
1. AST hygiene of `src/verify_balanced_rainbow_c4.py` (standard library only, zero floats, zero true-division `/` operators, zero `assert` statements);
2. Deterministic execution under both `python3 -I -B` and `python3 -I -B -O` with byte-identical stdout and empty stderr;
3. Strict SHA-256 integrity of all tracked files via `CHECKSUMS.sha256`.

The general proofs of Theorems 1–4, Lemmas 2.1, 3.1, and 3.2, and Corollary 3.1 are established analytically in `PAPER.pdf`; `src/verify_balanced_rainbow_c4.py` independently certifies the finite checks (Theorem 1 on non-commuting $4 \times 4$ integer matrices for $4 \le m \le 8$ and sharpness vectors for $4 \le m \le 30$; six explicit balanced colorings including $\mathrm{AG}(2, 3)$ on $K_9$; the exact polynomial $R(m, d)$ for $4 \le m \le 60$ and shifted expansion $R(7 + u, 1)$; exhaustive enumeration of all $19$ graphs without isolated vertices with $1 \le m \le 4$ edges; and four benchmark rational density tuples plus a non-uniform regular $4$-coloring of $K_{13}$).

## Files

- `PAPER.pdf` — Complete proofs of Theorems 1–4 and Lemmas 2.1, 3.1, and 3.2 (self-contained; Corollary 3.1 invokes `[ET93, EPAD26]` for $2$-cores $\emptyset$ and $K_3$) and verified references.
- `src/verify_balanced_rainbow_c4.py` — Standalone exact-integer Python verifier.
- `verify.sh` — CWD-independent verification runner.
- `CHECKSUMS.sha256` — SHA-256 manifest of all payload files.
- `LICENSE` — MIT License.
