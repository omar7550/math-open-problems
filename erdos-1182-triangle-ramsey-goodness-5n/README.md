# An Upper Bound $F(n) \le 5n - 1$ for Triangle Ramsey Goodness (Erdős Problem #1182)

This repository contains the proof and exact zero-float verification code establishing that almost every simple $10$-regular graph on $n$ vertices fails to embed in the complement of the balanced blow-up of $C_5$ on $2n - 1$ vertices, proving

$$F(n) \le 5n - 1$$

for all sufficiently large integers $n$ (both even and odd), where for $n \ge 3$, $F(n)$ is the maximum integer $q \le \binom{n}{2}$ such that every connected $n$-vertex graph with at most $q$ edges satisfies $R(K_3, G) = 2n - 1$.

## Contents

- `PAPER.pdf` — Self-contained proof via canonical vertex-label swap tie-breaking, Euler's Beta integral generating-function collapse, Jensen convex duality, and certified branch-and-bound.
- `src/verify_erdos_1182.py` — Standalone Python 3 verifier using only `sys` from the standard library (zero floating-point operations, zero true division `/`, zero `assert` statements).
- `verify.sh` — Reproducible verification script running `src/verify_erdos_1182.py` under both `python3 -I -B` and `python3 -I -B -O` and checking byte-identical deterministic output.
- `CHECKSUMS.sha256` — SHA-256 digests of the repository files.
- `LICENSE` — MIT License.

## Verification

Run from the repository root (or from any other working directory via `/path/to/verify.sh`):

```bash
./verify.sh
# or from any other working directory:
/path/to/verify.sh
```

On a standard Python 3 installation, verification completes in roughly 10–12 seconds total across both runs and certifies:
1. $C_5$ blow-up triangle-freeness, $W_j = V_{2j \bmod 5}$ relabeling, coarse threshold arithmetic at $n = 19{,}660$ vs. $19{,}661$, and exhaustive enumeration over $1 \le n \le 25{,}000$ of the capacity bound $\max_j k_j \le (\frac{2}{5} + \frac{1}{32{,}768}) n$ for $19{,}661 \le n \le 25{,}000$ (the universal capacity bound for all $n \ge 19{,}661$ is proved analytically in `PAPER.pdf`, Section 2);
2. Small-order combinatorial identities ($6$-partition swap count, Euler Beta integral for $0 \le m_0, m_1 \le 12$, binomial collapse, and elementary factorial bounds for $1 \le m \le 200$);
3. Scaled-integer interval-arithmetic invariants ($S = 10^{12}$);
4. Explicit positive unconstrained $d = 10$ witness ($\ge +0.00301974 > 0$);
5. Global branch-and-bound certification of Lemma 4 over the enlarged fundamental domain $\Delta^+$ ($3{,}288$ certified boxes, $5{,}679$ certified leaf $t$-subintervals, $0$ uncertified boxes, worst certified upper bound $\le -0.00500011 < -1/200$).

The analytical proofs of Lemmas 1–3 and Section 2's universal capacity bound are given in `PAPER.pdf`, while the simplicity asymptotic (`[BC78, Bo80]`) and connectivity theorem (`[Wo81]`) used to deduce $F(n) \le 5n - 1$ for sufficiently large $n$ in Theorem 1 are invoked from the cited literature.
