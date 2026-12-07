# Complete Determination of $k_p(2)$ and Extremal Signed Graphs for Spherical Two-Distance Sets

This repository contains the paper ([PAPER.pdf](PAPER.pdf)) and deterministic exact integer verification script ([src/verify_kp2_e8.py](src/verify_kp2_e8.py)) completely resolving **Problem 5.4** of Jiang and Polyanskii (`[JP25]`, *Forum of Mathematics, Sigma* **13** (2025), e163), determining the signed-graph eigenvalue parameter $k_p(2)$ for all $p \in \{3, 4, \dots, 29\}$ (and hence all $p \ge 3$), classifying all extremal connected signed graphs attaining $k_p(2)$, and settling the asymptotic maximum size $N_{\alpha,\beta}(d)$ of spherical two-distance sets along the entire $\lambda = 2$ line.

## Prior Art and Context

- **Equiangular lines and signed-graph framework:** Building on the fixed-angle equiangular lines breakthrough (`[JP20]`, `[JTYZZ21]`), Jiang, Tidor, Yao, Zhang, and Zhao (`[JTYZZ23]`, *Combinatorica* **43** (2023), 203–232) introduced valid $p$-colorings of signed graphs (`[JTYZZ23, Definition 1.9]`, `[JP25, Definition 4.1]`) and the parameter $k_p(\lambda)$ (`[JTYZZ23, Definition 1.10]`), conjectured that $\lim_{d\to\infty} N_{\alpha,\beta}(d)/d = k_p(\lambda)/(k_p(\lambda)-1)$ when $k_p(\lambda) < \infty$ (`[JTYZZ23, Conjecture 1.11]`), and established this conjecture for $p \le 2$ (`[JTYZZ23, Theorem 1.12(a)]`, where $k_1(\lambda) = k_2(\lambda) = k(\lambda)$) and for $\lambda \in \{1, \sqrt{2}, \sqrt{3}\}$. In the remark following `[JTYZZ23, Corollary 4.2]`, they also recorded the upper bounds $k_3(2) \le 9/4$ (from the all-negative Paley graph of order $9$, i.e. $-L(K_{3,3})$) and $k_4(2) \le 16/9$ (from the all-negative Shrikhande graph), alongside $k_3(2) \ge 9/5$ and $k_4(2) \ge 3/2$, and left the determination of $k_p(2)$ for $p \ge 3$ open.
- **Forbidden subgraphs and $p \ge 30$ bound:** Jiang and Polyanskii (`[JP25]`) proved `[JTYZZ23, Conjecture 1.11]` (restated as `[JP25, Conjecture 1.8]`) for all $\lambda < \lambda^* := \rho^{1/2} + \rho^{-1/2} \approx 2.01980$ with $O_{\alpha,\beta}(1)$ error (`[JP25, Corollary 4.6]`) and proved achievability of $k_p(\lambda)$ (`[JP25, Theorem 4.2]`). Using the root-system classification of signed graphs with $\lambda_{\min}(G^\pm) \ge -2$ (`[Wit41]`, `[CGSS76]`, `[CV90]`; `[JP25, Theorem 4.7]`), they proved that every connected $G^\pm \in D_\infty^\pm$ with $\chi(-G^\pm) \le p$ and $\lambda_{\min}(G^\pm) = -2$ satisfies $|G^\pm|/\operatorname{mult}(-2, G^\pm) \ge p^2/(p-1)^2$ with equality if and only if $G^\pm$ is the all-positive line graph $L(K_{p,p})$ (`[JP25, Lemma 4.12]`), establishing $k_p(2) \le p^2/(p-1)^2$ for all $p \ge 3$. Using Stanić's maximal $E_8$ signed graph $M_8^\pm$ (`[Sta20]`, spectrum $28^8, (-2)^{112}$), they obtained the unrestricted lower bound $k^* = 120/112 = 15/14$ (`[JP25, Section 5]`), which for all $p \ge 30$ satisfies $p^2/(p-1)^2 < 15/14$ and thus—together with `[JP25, Lemma 4.12]`—already implied both $k_p(2) = p^2/(p-1)^2$ and uniqueness of all-positive $L(K_{p,p})$ among connected extremizers for $p \ge 30$; they left $p \in \{3, 4, \dots, 29\}$ as `[JP25, Problem 5.4]` (while `[JP25, Problems 5.1 and 5.3]` were subsequently resolved in `[AJ26]` and `[JW25]` respectively).

## Main Results

1. **Theorem 1 (Complete Resolution of `[JP25, Problem 5.4]` and Extremal Classification):** Proving the matching lower bounds and complete connected extremal classification across the open range $p \in \{3, 4, \dots, 29\}$ (and combining with the $p \ge 30$ regime of `[JP25]`): for every integer $p \ge 3$,
   $$k_p(2) = \frac{p^2}{(p - 1)^2}.$$
   Among all connected signed graphs $G^\pm$ with $\chi(-G^\pm) \le p$ and $\lambda_{\min}(G^\pm) = -2$, equality is attained:
   - for all $p \ge 3$ with $p \ne 4$, **if and only if** $G^\pm$ is the all-positive line graph $L(K_{p,p})$;
   - for $p = 4$, **if and only if** $G^\pm$ is either all-positive $L(K_{4,4})$ or the all-positive **Shrikhande graph** (the unique strongly regular $\operatorname{srg}(16, 6, 2, 2)$ not isomorphic to $L(K_{4,4})$, echoing Shrikhande's uniqueness theorem `[Shr59]`), represented in $E_7 \setminus D_\infty$.
2. **Corollary 1 (Complete Asymptotics of $N_{\alpha,\beta}(d)$ on the Entire $\lambda = 2$ Line):** For every $-1 \le \beta < 0 \le \alpha < 1$ with $(1 - \alpha)/(\alpha - \beta) = 2$ (equivalently $0 \le \alpha < 1/3$ and $\beta = (3\alpha - 1)/2$) and $p = \lfloor -\alpha/\beta \rfloor + 1 = \lfloor 2\alpha/(1 - 3\alpha) \rfloor + 1$:
   - $N_{\alpha,\beta}(d) = \frac{3}{2} d + O_{\alpha,\beta}(1)$ for $p \in \{1, 2\}$ ($0 \le \alpha < 1/4$, from `[JTYZZ23, Theorem 1.12(a)]` and $k(2) = 3$);
   - $N_{\alpha,\beta}(d) = \frac{p^2}{2p - 1} d + O_{\alpha,\beta}(1)$ for all $p \ge 3$ ($1/4 \le \alpha < 1/3$, combining Theorem 1 with `[JP25, Corollary 4.6]`, previously known for $p \ge 30$ and now established for all $3 \le p \le 29$). In particular, for every $p \ge 3$ and $\alpha \in [\frac{p-1}{3p-1}, \frac{p}{3p+2})$ with $\beta = \frac{3\alpha-1}{2}$, the lower bound $N_{\alpha,\beta}(d) \ge \frac{p^2}{2p-1} d - O_{\alpha,\beta}(1)$ is realized via `[JTYZZ23, Proposition 2.2]` using disjoint copies of $-L(K_{p,p})$, and for $p = 4$ ($\alpha \in [3/11, 2/7)$) it is equally realized using disjoint copies of the sign-reversed Shrikhande graph $-\mathrm{Shrikhande}$ (or any mixture of $-L(K_{4,4})$ and $-\mathrm{Shrikhande}$ copies).
3. **Structural Results (Section 2 & Theorem 2):**
   - **Lemma 2.1 & Proposition 2.2:** Every color class of a connected $E_8$-represented candidate with ratio $< 3$ is linearly independent (a forest of finite ADE Dynkin trees whose component sums are roots in $E_8$), implying a sharp Bessel bound showing every vertex has at most $4$ positive neighbors in any single other color class.
   - **Lemma 2.3:** Every connected $E_8$-represented signed graph not in $D_\infty^\pm$ spans a saturated irreducible root subsystem isometric to $E_6, E_7$, or $E_8$.
   - **Proposition 2.4:** Every switching of the $120$-vertex maximal $E_8$ signed graph $M_8^\pm$ satisfies $\chi(-M_8^\pm) = \infty$, proved directly via an $A_3$-path obstruction and the $E_8$ tight-frame bound $\|S\|^2 \le 3600 < 6720$.
   - **Theorem 2:** Reflection-certified $W(E_r)$-orbit enumeration ($20$ orbits in $E_6$, $46$ in $E_7$, $76$ in $E_8$, certified exhaustive by $304 + 900 + 2238 = 3442$ replayed reflection sequences and exact via Steinberg's stabilizer theorem `[Ste64]`) yields one-class compatible-cone upper bounds $17$ ($E_6, k \ge 4$), $33$ ($E_7, k \ge 4$), and $53$ ($E_8, k \ge 5$), eliminating $E_6$ for $p \ge 6$, $E_7$ for $p \ge 9$, and $E_8$ for $p \ge 13$ analytically.
4. **Residual Exact Search & $p = 4$ Classification (Theorem 3):** Divisibility $(2p - 1) \mid r$ isolates $(E_7, p = 4, |V| = 16)$ as the sole arithmetic tie; exact branch-and-bound certifies $0$ strict beats across all residual cases ($E_6$: $p \le 5$; $E_7$: $p \le 8$; $E_8$: $p \le 12$) and exhaustively classifies all $336$ valid $4$-colorings $V = V_1 \sqcup V_2 \sqcup V_3 \sqcup V_4 \subseteq E_7$ with linearly independent color classes and $|V| = 16$ (normalized modulo fixing $V_1 \in \bigcup_{k=4}^7 \mathcal{O}_k(E_7)$ and ordering $|V_1| \ge |V_2| \ge |V_3| \ge |V_4|$) into $96$ copies of $L(K_{4,4})$ and $240$ copies of the Shrikhande graph ($0$ others).

## Verification

Run the deterministic exact-integer verification suite (requires Python 3.10 or later for `int.bit_count()`, standard library `itertools` and `sys` only, Bash, and `sha256sum` supporting `--strict`; no floating-point arithmetic; ~3.5 seconds per run, ~7 seconds total for `./verify.sh` running both standard and `-O` checks):

```bash
./verify.sh
```

`verify.sh` enforces a strict Python AST gate (banning floats, complex numbers, `/`, `**`, `assert`, and all non-`itertools`/`sys` imports), checks deterministic equality with empty `stderr` between standard and `-O` executions, enforces the exact 6-file repository inventory and complete 5-entry manifest, and verifies `CHECKSUMS.sha256` with `--strict`.

## Files

- `PAPER.pdf` — Complete paper with all proofs and references.
- `README.md` — Overview, prior-art attribution, and reproduction instructions.
- `src/verify_kp2_e8.py` — Pure exact integer verifier.
- `verify.sh` — AST-gated, determinism-checked verification driver.
- `CHECKSUMS.sha256` — SHA-256 manifest of all repository files.
- `LICENSE` — MIT License.
