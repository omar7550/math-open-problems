# Exact Asymptotics for Multicolor Girth-5 and Linear Berge-$C_4$ 3-Uniform Hypergraph Ramsey Numbers

This repository contains the proof (`PAPER.pdf`) and standalone zero-float verification suite (`src/verify_girth5_berge_ramsey.py`) resolving the multicolor girth-$5$ $3$-uniform hypergraph Ramsey problem posed by DeStefano, Mahon, Simutis, and Tait (*Electron. J. Combin.* **29**(4), 2022, #P4.26, Section 5; cited in Radziszowski's Dynamic Survey DS1 rev. #18, §7.3(f)).

## Main Results

1. **Theorem 1 (Girth-5 $3$-Graphs):** For $\mathcal{G}_4 = \{\mathcal{B}(C_2), \mathcal{B}(C_3), \mathcal{B}(C_4)\}$,
   $$R_3(\mathcal{G}_4; k) = (1 + o(1)) \, k^{2/3},$$
   with explicit non-asymptotic bounds $R_3(\mathcal{G}_4; k) \le \lfloor k^{2/3} + k^{1/3} \rfloor + 2$ for all $k \ge 1$, $R_3(\mathcal{G}_4; q^3 + q + \lceil 45 q^{7/3} \rceil) \ge q^2 + 1$ for every odd prime power $q \ge 5$, and $R_3(\mathcal{G}_4; k) \ge k^{2/3} - O(k^{0.509})$ for all sufficiently large $k$.
2. **Theorem 2 (Linear Berge-$C_4$ $3$-Graphs):**
   $$R_3\bigl(\{\mathcal{B}(C_2), \mathcal{B}(C_4)\}; k\bigr) = (1 + o(1)) \, k^{2/3}.$$
3. **Theorem 3 (Unrestricted Berge-$C_4$ $3$-Graphs):**
   $$R_3\bigl(\mathcal{B}(C_4); k\bigr) \ge (1 - o(1)) \, k^{2/3},$$
   improving the previous best lower bound $\approx 0.63756 \, k^{2/3}$ of DeStefano–Mahon–Simutis–Tait (2022) by more than $56\%$.

## Verification

Requires Python 3.10+ (standard library only, zero floating-point arithmetic):

```bash
chmod +x verify.sh
./verify.sh
sha256sum -c --strict CHECKSUMS.sha256
```

## License

MIT License (see `LICENSE`).
