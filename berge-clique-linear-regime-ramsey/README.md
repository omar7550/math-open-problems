# Exact and Asymptotic Multicolor Berge-Clique Ramsey Numbers in the Linear Regime $c < r < 2c$

This repository contains the proof (`PAPER.pdf`) and standalone zero-float verification suite (`src/verify_berge_clique_linear_ramsey.py`) establishing exact formulas, sharp asymptotics, and universal upper/lower-bound improvements for multicolor $r$-uniform Berge-clique Ramsey numbers $R(\mathcal{B}^r K_{n_1}, \dots, \mathcal{B}^r K_{n_c})$ across the linear regime $c < r < 2c$ (Gerbner–Methuku–Omidi–Vizer, *SIAM J. Discrete Math.* **34**(1), 2020; Gerbner, *Electron. J. Combin.* **27**(2), 2020; Radziszowski DS1 rev. #18, §7.3(e)).

## Main Results

1. **Theorem 1 (Exact Formula at $r = 2c - 1$, all $c \ge 3$):**
   $$R\bigl(\mathcal{B}^{2c - 1} K_{n_1}, \dots, \mathcal{B}^{2c - 1} K_{n_c}\bigr) = \left\lfloor \frac{\sum_{i = 1}^c (n_i - 2)}{c - 1} \right\rfloor + 1$$
   above an explicit finite threshold (on the diagonal, $n - 1 + \lfloor (n - 2)/(c - 1) \rfloor$ for $n \ge (c - 1)(T(c, 2c - 1) + 1) + 2$, e.g., $n \ge 46$ at $c = 3, r = 5$), completely eliminating the $+c(2c - 1)(c - 2)\binom{2c - 1}{2}$ additive gap of Gerbner (*EJC* 2020, Theorem 1).
2. **Theorem 2 (Exact Asymptotics at $r = 2c - 2$, all $c \ge 3$):**
   $$\frac{2c - 3}{2c - 5} n - O(\log n) \le R_c\bigl(\mathcal{B}^{2c - 2} K_n\bigr) \le \frac{2c - 3}{2c - 5} n + O_c(1).$$
3. **Theorem 3 (Exact Asymptotics at $r = c + 1$, all $c \ge 3$):**
   $$R\bigl(\mathcal{B}^{c + 1} K_{n_1}, \dots, \mathcal{B}^{c + 1} K_{n_c}\bigr) = \sum_{i = 1}^c n_i - O_c\Bigl(\bigl(\max_j n_j\bigr)^{\frac{c - 2}{c - 1}}\Bigr)$$
   (sharpening to $-O(\log \max_j n_j)$ at $c = 3, r = 4$) whenever $\min_i n_i$ exceeds the error term, matching the upper bound $\sum n_i$ of Gerbner–Methuku–Omidi–Vizer (Theorem 3(ii)).
4. **Theorem 4 (General Linear Regime $c + 2 \le r \le 2c - 3$):**
   Sharpened universal upper bound $\lfloor \frac{1}{r - c} \sum (n_i - 2) \rfloor + 1$ (strictly beating $\frac{c}{r - c - 1} n$ everywhere), together with a master $s$-wise intersecting Gallai lower-bound framework ($s = r - c$) strictly beating $\frac{c}{c - 1} n$ everywhere and yielding $R_c(\mathcal{B}^{c + s} K_n) \ge \frac{q^{s + 1} - 1}{q^s - 1} n - o(n) = \Omega(c^{1/s}) n$ via the hyperplanes of $PG(s, q)$.

## Verification

Requires Python 3.10+ (standard library only, zero floating-point arithmetic):

```bash
chmod +x verify.sh
./verify.sh
sha256sum -c --strict CHECKSUMS.sha256
```

## License

MIT License (see `LICENSE`).
