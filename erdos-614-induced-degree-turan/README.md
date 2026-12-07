# Fixed-$k$ Asymptotics, Universal Bipartite Girth Bounds, and Infinite Polynomial Parity Oscillations for Erdős's Induced Maximum-Degree Problem

This repository contains the manuscript (`PAPER.pdf`) and standalone exact-integer verification suite (`src/verify_erdos614.py`) for Erdős Problem #614 (Erdős, Reid, Schelp, and Staton, 1996): estimating the minimum number of edges $f(n, k)$ in an $n$-vertex simple graph whose every $(k + 2)$-vertex induced subgraph has maximum degree at least $k$.

## Main Results

- **Infinite Polynomial Parity Oscillations (Theorem 4):** For every $\ell \ge 3$ with $\ell \not\equiv 2 \pmod 3$, $k = 2\ell - 1$ is a strict polynomial local minimum of $k \mapsto f(n, k)$ with jump $\Omega_\ell(n^{1 + 1/(\ell - 1)})$ below both $f(n, 2\ell - 2)$ and $f(n, 2\ell)$, proved by substituting the bipartite girth threshold $r(2\ell + 1)$ into the density denominators of Lazebnik–Ustimenko–Woldar (1995). Conditionally on Erdős's Girth Conjecture (Erdős 1964; Gerbner–Palmer 2026), $\binom{n}{2} - f(n, k) = \Theta_k(n^{1 + 1/r(k+2)})$ holds for all fixed $k \ge 2$ and the strict local minimum extends to all $\ell \ge 3$.
- **Sharpened $k = 5$ Bounds and $C_4$-Component Obstruction (Lemma 3.1, Theorem 3(2), Proposition 3.2):** Every connected component of the $K_{2,3}$-edge subgraph in an $\mathcal{F}_7$-free graph has at most $6$ vertices (Lemma 3.1), yielding the explicit finite-$n$ bound $\operatorname{ex}(n, \mathcal{F}_7) \le \frac{1}{\sqrt{2}} n^{3/2} + \frac{11}{4} n$ and, via Allen–Keevash–Sudakov–Verstraëte (2014, Theorem 1.5), the sharpened asymptotic window $\bigl(\frac{1}{2\sqrt{2}} - o(1)\bigr) n^{3/2} \le \binom{n}{2} - f(n, 5) \le \bigl(\frac{1}{2} + o(1)\bigr) n^{3/2}$ (constant ratio $\sqrt{2}$). Meanwhile, $I(\mathrm{PG}(2, q)) \square K_2$ obstructs deleting whole connected components of the $C_4$-edge subgraph (Proposition 3.2; deleting only its vertical matching removes every $C_4$ in $O(n)$ edge deletions).
- **Self-Contained Elementary Proofs and Finite-$n$ Bounds (Proposition 1, Theorems 1–2, Theorem 3(1),(3)):** Building on prior work—the high-girth complement observation of Erdős–Reid–Schelp–Staton (1996, $j = 2$), the complement reduction and $k = 3$ minimal forbidden family $\{C_5, K_{2,3}, K_1 \vee 2K_2\}$ of Tang (with Ma, January 2026), and asymptotic bounds from Bondy–Simonovits (1974), Bukh–Jiang (2017, with erratum), Allen–Keevash–Sudakov–Verstraëte (2014, Theorem 1.5), Liu–Yang (2023, Theorem 1.3), and the July 2026 *Erdős Problem a Day* working note—we provide a complete proof of the bipartite girth threshold $r(m)$ (Theorem 1), a self-contained explicit-constant BFS bound $\operatorname{ex}(n, \mathcal{F}_m) \le 12 (8m)^{r(m)-1} n^{1 + 1/r(m)}$ for all $m \ge 4, n \ge 1$ (Theorem 2), an elementary sparse-regularity-free finite-$n$ bound $\operatorname{ex}(n, \mathcal{F}_5) \le \frac{1}{2} n^{3/2} + n$ for all $n \ge 1$ matching Füredi's bipartite construction (Theorem 3(1)), and the generalized-polygon orders at $k \in \{4, 7, 8, 13\}$ (Theorem 3(3)).

## Verification

Run the self-contained verification script from the repository root (or from any other working directory via `/path/to/verify.sh`; Python 3 standard library only, zero floating-point arithmetic, deterministic):

```bash
./verify.sh
# or from any other working directory:
/path/to/verify.sh
```

`verify.sh` checks:
1. AST hygiene of `src/verify_erdos614.py` (no `assert`, no `float` literals or calls, no true-division `/` operators);
2. Deterministic execution under both `python3 -I -B` and `python3 -I -B -O` with byte-identical stdout and empty stderr;
3. Strict SHA-256 integrity of all tracked files via `CHECKSUMS.sha256`.

The general proofs of Proposition 1 and Theorems 1–4 are established analytically in `PAPER.pdf`; the script independently certifies the finite checks (Proposition 1 for $3 \le n \le 6$, Theorem 1 witnesses $4 \le m \le 40$ and exhaustive $4 \le m \le 7$, selected integer inequalities from Theorem 2's LCA-recursion and layer-growth algebra for $4 \le m \le 60$, Füredi's bipartite $K_{2,3}$-free graph for $p \in \{3, 5, 7, 11, 13, 17\}$ and cubic bound $1 \le n \le 500$, Lemma 3.1 pair/triple overlap enumeration, Heawood $\square K_2$ $\mathcal{F}_7$-freeness, and the Theorem 4 LUW95 exponent-denominator comparisons for $3 \le \ell \le 300$, confirming $d = \ell - 1 < \ell$ beating the even benchmark in 199 cases and $d = \ell$ matching the even benchmark in 99 cases with the comparison for $f$ undecided).

## License

MIT License. See `LICENSE`.
