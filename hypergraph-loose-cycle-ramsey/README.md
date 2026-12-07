# Off-Diagonal Ramsey Numbers of Loose Cycles in Uniform Hypergraphs

This repository contains the manuscript (`PAPER.pdf`), which proves the Omidi–Shahsiah loose-cycle Ramsey conjecture $R(C_n^k, C_m^k) = (k - 1)n + \lfloor (m - 1)/2 \rfloor$ (Radziszowski DS1 rev. 18, §7.2.1(e)) in the off-diagonal regime across all uniformities $k \ge 4$ without the Hypergraph Regularity Lemma, together with a standalone zero-floating-point Python verification script (`src/verify_loose_cycles.py`) that checks the accompanying finite instances, constructive decompositions, auxiliary graph constructions, and threshold inequalities:

1. **Loose quadrangles ($m = 4$, all $k \ge 4$):** $R(C_n^k, C_4^k) = (k - 1)n + 1$ for all $n \ge 4(k - 1)\bigl(\binom{k}{2} + 1\bigr) + 5$.
2. **Even loose cycles ($4 \mid m$ or $m \ge 2k$, all $k \ge 4$):** $R(C_n^k, C_m^k) = (k - 1)n + \frac{m}{2} - 1$ for all $n \ge n_0(k, m)$.
3. **Odd loose cycles ($m \ge 2\lceil (k - 1)/2 \rceil + 3$, all $k \ge 5$):** $R(C_n^k, C_m^k) = (k - 1)n + \frac{m - 1}{2}$ for all $n \ge n_0(k, m)$.
4. **Full off-diagonal path–cycle formulas (Corollary 1.1):** For every $k \ge 5$, every $m \ge 2k$ (both even and odd), and all $n \ge \max(n_0(k, m), n_0(k, m + 1))$, $R(P_n^k, P_m^k) = R(P_n^k, C_m^k) = R(C_n^k, C_m^k) + 1 = (k - 1)n + \lfloor (m + 1)/2 \rfloor$.

## Files

- `PAPER.pdf` — Complete self-contained manuscript with proofs and verified references.
- `src/verify_loose_cycles.py` — Standalone Python 3 verification script (standard library only, exact integer arithmetic, zero floats, zero `assert` statements).
- `verify.sh` — Runs checksum verification and executes `src/verify_loose_cycles.py` under both `python3 -I -B` and `python3 -I -B -O`.
- `CHECKSUMS.sha256` — SHA-256 digests for all five package files.
- `LICENSE` — MIT License.

## Verification

```bash
./verify.sh
```
