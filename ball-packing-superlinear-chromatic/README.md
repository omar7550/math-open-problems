# Superlinear Lower Bounds for the Chromatic Number of Congruent-Ball Contact Graphs

This repository contains the paper and exact zero-float verification suite establishing the first superlinear lower bound $\chi_{\mathrm{ball}}(d) \ge \chi_{\mathrm{cong}}(d) > \frac{1}{11} d^{3/2}$ for every integer $d \ge 1$ on the chromatic number of congruent-ball contact graphs (the higher-dimensional ball-packing map-coloring problem of Bagchi–Datta, Chen, and Ismailescu–Lee–Lee), together with finite-dimensional lower bounds via Delsarte's spherical-code linear programming bound on kissing shells of integral lattices—recovering $\chi_{\mathrm{cong}}(8) \ge 16$ on $E_8$ (previously established via the $E_8$ Voronoi lattice graph in `[DMMV21]`), matching the simplex baseline at $d = 17$, and establishing new records in dimensions $d = 18\text{--}24$ and $48$ ($\Lambda_{18}\text{--}\Lambda_{24}$ and $P_{48p}$).

## Contents

- `PAPER.pdf` — Complete self-contained proofs of Theorems 1–3 and Corollary 4, including the explicit finite-field Kerdock construction of real mutually unbiased bases in $\mathbb{R}^{4^i}$.
- `src/verify_ball_packing_chromatic.py` — Standalone Python 3 verification script (standard library only, exact integer and `Fraction` arithmetic, zero floats, zero `/` division, zero `assert`).
- `verify.sh` — Reproducible verification driver checking SHA-256 checksums and executing the verifier under both `python3 -I -B` and `python3 -I -B -O`.
- `CHECKSUMS.sha256` — SHA-256 integrity manifest for all release files.
- `LICENSE` — MIT License.

## Verification

Run from the repository root (or from any other working directory via `/path/to/verify.sh`):

```bash
./verify.sh
# or from any other working directory:
/path/to/verify.sh
```

Expected runtime is under 2 seconds on a standard Python 3 interpreter with no third-party dependencies. The general proofs of Theorems 1–3 and Corollary 4 (including the universal $d \ge 1$ deduction in Theorem 2) are established analytically in `PAPER.pdf`; the script independently certifies the finite-field Kerdock sets ($i = 1, 2, 3$), the full MUB and GKMS Gram matrices at $i = 1, 2$ plus the first four trace MUBs at $i = 3$, the exact $d = 23$ Rankin 5-simplex witness, the finite universal-bound checks ($1 \le d \le 5000$, $i = 3$ base inequalities, four monotonicity samples, and decimal brackets), all eleven exact rational Gegenbauer expansions, the $E_8$ root system, the Golay/Leech laminated shell counts $\Lambda_{16}\text{--}\Lambda_{24}$, and the modular-form kissing number of $P_{48p}$.
