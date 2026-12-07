# Quadratic Multicolor Ramsey Lower Bounds for the Pasch Configuration and Even-Parity Octahedra

This repository contains the proof and exact zero-float verification code establishing quadratic multicolor Ramsey lower bounds for the Pasch configuration $P = \{abc, bde, cef, adf\}$ and, more generally, the $r$-uniform even-parity octahedron $O_r$ ($r \ge 3$):

$$r_k(O_r) \ge \left(\frac{3 - 2\sqrt{2}}{(r - 1)^2} - o(1)\right) k^2, \qquad r_k(P) \ge \left(\frac{3 - 2\sqrt{2}}{4} - o(1)\right) k^2 \approx 0.0428932 \, k^2,$$

together with the explicit non-asymptotic bound $r_k(O_r) \ge \lfloor ((k - 1 - 73(r - 1)) / (3(r - 1)))^2 \rfloor + 1$ for all $k \ge 73(r - 1) + 2$, removing the $(\log k)^2$ loss from Proposition 32 of Axenovich–Gyárfás–Liu–Mubayi (*Discrete Mathematics* **322** (2014), 69–77).

## Contents

- `PAPER.pdf` — Self-contained proof via symmetric finite-field $C_4$-free colorings of $K_{q^2 + 1}$, cut-alignment of $O_r$, two-smallest-elements projection, and balanced $2$-block recursion.
- `src/verify_pasch_octahedron_ramsey.py` — Standalone Python 3 verifier importing only `sys` (zero floats, zero true division `/`, zero `assert` statements).
- `verify.sh` — Reproducible verification script running `src/verify_pasch_octahedron_ramsey.py` under both `python3 -I -B` and `python3 -I -B -O` and checking byte-identical deterministic output.
- `CHECKSUMS.sha256` — SHA-256 digests of the repository files.
- `LICENSE` — MIT License.

## Verification

Run from the repository root (or from any other working directory via `/path/to/verify.sh`):

```bash
./verify.sh
# or from any other working directory:
/path/to/verify.sh
```

Verification completes in under 2 seconds total across both runs and certifies:
1. Finite-field axioms and zero monochromatic $C_4$ for $\chi_q$ on $K_{q^2 + 1}$ ($q \in \{2, 3, 4, 5, 7, 9, 11\}$);
2. Exhaustive Pasch-freeness for $6 \le N \le 18$ ($f_3(18) = 11$) and $O_4$-freeness for $8 \le N \le 12$ ($f_4(12) = 10$);
3. Exact prime-power bound $q(m) \le \frac{6}{5}\sqrt{m}$ on $368 \le m \le 650$, inclusive tail sum $73$, constant bound $2 \cdot 2944^2 < 4759^2$, and $\frac{3 - 2\sqrt{2}}{4} \in (0.0428932, 0.0428933)$;
4. Exact recurrence evaluation for $1 \le N \le 100{,}000$ and $r \in \{3, 4, 5\}$.

The general proofs of Lemmas 1–4, Proposition 1, and Theorem 1 (including the Prime Number Theorem, Nagura's theorem `[Na52]`, and the direct $q \in \{23, 25, 27\}$ cover on $368 \le m \le 650$) are established analytically in `PAPER.pdf`, while Check 3 independently verifies the finite prime-power range $368 \le m \le 650$, the finite tail sum $\sum_{j=0}^8 q(N_j(367)) = 73$, and the exact algebraic inequalities.
