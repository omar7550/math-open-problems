# On Sidorenko's Triangle–Graph Ramsey Conjecture

This repository contains the manuscript (`PAPER.pdf`), which proves four structural and extremal theorems toward Sidorenko's 1991 conjecture $R(K_3, G) \le n(G) + e(G)$ (Radziszowski DS1 rev. 18, §3.2(k)), together with a standalone, zero-floating-point Python verification script (`src/verify_sidorenko.py`) that checks the accompanying finite instances, algebraic identities, constructive embeddings, and exhaustive small-order enumerations:

1. **Independent-set join closure and complete multipartite graphs (Theorem 1 & Corollaries 1.1–1.2):** For any Sidorenko-valid graph $G'$ ($m = n(G') \ge 1$, $e' = e(G')$), the cone $K_1 + G'$ is Sidorenko-valid, and $\overline{K_t} + G'$ ($2 \le t \le m$) is Sidorenko-valid whenever $e' \le m(m - t)/2$. In particular, every complete multipartite graph $K_{a_1, \dots, a_r}$ ($r \ge 1$, $a_i \ge 1$), every threshold graph, every complete split graph, and every iterated cone over a Sidorenko-valid graph satisfies $R(K_3, G) \le n(G) + e(G)$.
2. **Universal Andrásfai-host theorem and high maximum degree (Theorem 2):** Every graph $G$ on $n \ge 3$ vertices with $e \ge n$ edges embeds in $\overline{H}$ for every host $H$ on $n + e$ vertices homomorphic to any Andrásfai graph $F_d$ ($d \ge 1$). Combined with Jin (1995) and Chen–Jin–Koh (1997), this rules out all triangle-free hosts with $\delta(H) > \frac{10}{29}(n + e)$ (and all $3$-chromatic triangle-free hosts with $\delta(H) > \frac{1}{3}(n + e)$), proves the conjecture unconditionally whenever $\Delta(G) > (39e - 19n + 29)/58$, and bounds any minimum counterexample by $\Delta(G) \le \lfloor \frac{10}{29}(n + e) \rfloor - 1$.
3. **Host obstructions and a short self-contained proof for $n \le 6$ (Lemmas 2.2–2.3 & Theorem 3):** Any critical triangle-free host $H$ on $n + e$ vertices for $G \neq K_n$ ($n \ge 4$, $e \ge n$) satisfies $\alpha(H) \le n - 2$ and $\alpha(H) \le 2\Delta(H) - 2$, giving a short proof for all graphs of order $n \le 6$ via five explicit embeddings into $\overline{C_{13}(1, 5)}$.
4. **Dense general and dense bipartite graphs (Theorem 4):** Proves the conjecture for all graphs of order $n \ge 4$ above the Shearer threshold $e > \frac{(n-2)(n-3)^2}{(n-2)\ln(n-2) - (n-3)} - n$ and for all bipartite graphs $G = (A, B, E)$ ($2 \le a \le b$) satisfying $(a + b + e)\binom{e}{a} > (b - 1)\binom{a + b + e}{a}$, in particular whenever $e \ge 3ab / \ln a$.

## Files

- `PAPER.pdf` — Full self-contained manuscript with proofs and verified references.
- `src/verify_sidorenko.py` — Standalone Python 3 verification script (standard library only, exact integer/`Fraction` arithmetic, zero floats, zero `assert` statements).
- `verify.sh` — Runs checksum verification and executes `src/verify_sidorenko.py` under both `python3 -I -B` and `python3 -I -B -O`.
- `CHECKSUMS.sha256` — SHA-256 digests for all five package files.
- `LICENSE` — MIT License.

## Verification

```bash
./verify.sh
```
