# Exact Multicolor Ramsey Numbers of $P_6$ and General Short Paths $P_t$

Self-contained mathematical proofs and an exact integer Python verifier for exact multicolor Ramsey numbers $R_r(P_6)$ and general fixed short paths $R_r(P_t)$ ($t \ge 5$, large $r$), where $P_t$ denotes the path on $t$ vertices.

## Summary of Main Results

- **Universal Upper Bounds & Extremal Uniqueness (Theorem 1.1):** For every $t \ge 5$ ($k = t - 1 \ge 4$) and every $a \ge 1$, $aK_k \sqcup K_1$ is the unique extremal $P_t$-free graph on $ak + 1$ vertices (proved uniformly for even and odd $t$ from Kopylov 1977), yielding $R_r(P_t) \le (k - 1)r$ for all $r \ge k - 1$ with $r \equiv -1 \pmod k$, as well as $R_r(P_8) \le 6r - 1$ for every $r \ge 1$ with $r \equiv 2, 3 \pmod 7$ (exact edge margin $+1$).
- **Exact $R_r(P_6)$ — Unconditional Published-Design Theorem (Theorem 1.2):**
  - $R_r(P_6) = 4r + 2$ for $r \equiv 1 \pmod 5$, $r \notin \{11, 86, 116, 161\}$ (from known $\mathrm{RB}(5, 4r + 1)$);
  - $R_r(P_6) = 4r$ for $r \equiv 2 \pmod 5$, $r \notin \{12, 87, 117, 162\}$;
  - $R_r(P_6) = 4r + 1$ for all sufficiently large $r \equiv 0 \pmod 5$;
  - $R_r(P_6) = 4r$ for all sufficiently large $r \equiv 3 \pmod 5$;
  - $R_r(P_6) = 4r$ for a natural-density-$1$ subset of $r \equiv 4 \pmod 5$ omitting at most $O(\log N)$ integers $r \le N$ (and explicitly $R_{(7 \cdot 5^s + 1)/4}(P_6) = 7 \cdot 5^s + 1$ for all $s \ge 1$);
  - Explicit exact small values: $R_6(P_6) = 26$, $R_7(P_6) = 28$, and $R_9(P_6) = 36$.
- **Complete Asymptotic Determination of $R_r(P_6)$ (Theorem 1.3, conditional on Keevash `arXiv:1802.05900v1` Theorem 7.9):** Closes all sufficiently large $r \equiv 4 \pmod 5$ with zero exceptions.
- **General Short Paths $P_t$ ($t \ge 5$, large $r$) (Theorem 1.4):** Proves $R_r(P_t) = (k - 1)r + 1$ ($r \equiv 0 \pmod k$, unconditional), $R_r(P_t) = (k - 1)r$ ($r \equiv -1 \pmod k$, unconditional when $(k - 2) \mid ((k - 1)r - 1)$ and for all large $r \equiv -1 \pmod k$ assuming Keevash Theorem 7.9), the exact sub-$(t - 2)r$ formula $R_r(P_8) = 6r - 1$ for all sufficiently large $r \equiv 2 \pmod 7$ plus the explicit affine-space family $r = (7^d - 1)/6 + 1$ ($d \ge 2$), beginning with $R_9(P_8) = 53$, and general RGDD hub-join lower bounds with explicit divisibility conditions $k \mid v$ and $g \mid v$ (Table 1).
- **Small-Case Obstruction (Proposition 6.1):** Four $K_5$-factors cover at most $102 < 105$ edges of $K_{15}$.

## Files

- `PAPER.pdf` — Complete mathematical paper with proofs, exact scope attribution, and primary references.
- `src/verify_short_path_ramsey.py` — Standalone Python 3 standard-library exact-integer verifier (zero floats, zero `assert` statements, zero true-division operators) verifying all finite algebraic checks, Table 1 divisibility conditions ($k \mid v$ and $g \mid v$), explicit colorings ($K_{25}, K_{27}, K_{35}, K_{52}$), and Proposition 6.1.
- `verify.sh` — CWD-independent verification runner executing the verifier under both `python3 -I -B` and `python3 -I -B -O`.
- `CHECKSUMS.sha256` — SHA-256 checksums for all tracked files.
- `LICENSE` — MIT License.

## Verification

```bash
sha256sum -c --strict CHECKSUMS.sha256
./verify.sh
```
