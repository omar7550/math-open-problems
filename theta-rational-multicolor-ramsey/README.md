# Diagonal Multicolor Ramsey Numbers of Generalized Theta Graphs and Rational Exponents via Symmetric Polynomial Fiber-Colorings

This release accompanies the paper [PAPER.pdf](PAPER.pdf), establishing a symmetric polynomial fiber-coloring transfer theorem for diagonal multicolor Ramsey numbers $R_k(H; r)$ ($r \ge 2$) and deriving tight asymptotic orders of magnitude for generalized theta graphs $\theta_{t, \ell}$ (unifying all $\ell \ge 2$ with $t \ge t_0(\ell)$ and giving the first matching diagonal lower bounds for $\ell \ge 6$), finite-family and single-graph rational Ramsey exponents $\Theta(k^\gamma)$ (removing the logarithmic loss of the classical random-relabeling cover across the spectrum), and complete $r$-partite hypergraphs $K_{s_1, \dots, s_{r-1}, t}^{(r)}$ for all $S = \prod_{i=1}^{r-1} s_i \ge 2$ (extending the singleton-part theorem of Lazebnik–Mubayi 2002 and complementing Chen–Liu–Yang–Ye, September 2026, who give an explicit threshold on $t$ when $S$ is sufficiently large in terms of $r$).

## Files

- `PAPER.pdf`: Full mathematical manuscript with complete proofs and verified references.
- `src/verify_fiber_coloring.py`: Standard-library-only (`sys`), exact integer, zero-float deterministic verifier covering Lemma 1 interpolation rank, block-degree-$1$ separators $h_j$, and block-degree-at-most-$(M - 1)$ indicator products $g_i$; Lemma 2 balancedness and overlap-partition inequalities; three explicit finite-field symmetric fiber-colorings ($K_{25}$, $K_{27}$, $K_9^{(3)}$); and exact integer Bertrand and variety-complexity checks.
- `verify.sh`: CWD-independent runner executing both `python3 -I -B` and `python3 -I -B -O` and confirming byte-identical stdout, zero stderr, and `CHECKSUMS.sha256` integrity.
- `CHECKSUMS.sha256`: SHA-256 checksums for all release files.
- `LICENSE`: MIT license.

## Quick Verification

Run from the repository root or from any other working directory via `/path/to/verify.sh`:

```bash
./verify.sh
# or from any other working directory:
/path/to/verify.sh
```

The general proofs of all theorems and lemmas are established analytically in `PAPER.pdf`; `src/verify_fiber_coloring.py` independently certifies the finite interpolation rank/indicator cases, balancedness and overlap-partition enumerations, the three concrete finite-field fiber-colorings ($K_{25}$, $K_{27}$, $K_9^{(3)}$), and the exact integer Bertrand and variety-complexity checks over the reported finite parameter ranges.
