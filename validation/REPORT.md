# Double-Counting (Orbit-Stabiliser) Validation Without `nauty`

**Status:** **PASS** — completeness and irredundancy of all 1,220 seed classes ($k = 1, \dots, 13$), nonexistence at $k = 14$, and completeness and irredundancy of all 12 $\Gamma$-classes (6 up to negation/conjugation) of $19 \times 19$ projections are validated via exact rational orbit-stabiliser double counting **without `nauty`**.

---

## Definitions

- $V = \{ v \in \mathbb{Z}_3^{19} : \sum_{j=0}^{18} v_j \equiv 0 \pmod 3 \}$, $|V| = 3^{18} = 387{,}420{,}489$.
- $u, v \in V$ are *plus-compatible* if $v - u \pmod 3$ has entry counts $(13, 3, 3)$ for $(0, 1, 2)$, and *minus-compatible* if $v - u \pmod 3$ has counts $(3, 8, 8)$.
- $D_k$ is the set of $k$-subsets of $V$ whose elements are pairwise plus-compatible.
- $\Gamma = V \rtimes S_{19}$ acts faithfully on $V$ by $(\pi, t)(x) = \pi(x) + t$, with $|\Gamma| = 3^{18} \cdot 19! = 47{,}127{,}804{,}222{,}216{,}190{,}292{,}992{,}000$. No negation and no row scalings are included in $\Gamma$.

All 1,220 seed matrices in `../second-implementation/step3_seeds.txt` and all 24 raw $19 \times 19$ matrices in `../second-implementation/step3_representatives.txt` were validated structurally (entries in $\{0,1,2\}$, row sums $\equiv 0 \pmod 3$, distinct rows, pairwise plus-compatibility for seeds, and exact block-diagonal $(11,8)$ or $(10,9)$ Gram graphs for the 19-row matrices).

---

## T1. Stabiliser Orders Without `nauty`

### Proof of the Stabiliser Formula

Let $X \subseteq V$ be a nonempty $k$-subset viewed as a $k \times 19$ array with columns $c_0, \dots, c_{18} \in \mathbb{Z}_3^k$, and call two coordinates equivalent if their columns differ by a constant vector; let $[c_j]$ denote the equivalence class of $c_j$ modulo constants, with class multiplicities $m_\alpha$. Consider the row-action homomorphism $\Phi : \mathrm{Stab}_\Gamma(X) \to \mathrm{Sym}(X)$, $(\pi, t) \mapsto \sigma$ where $(\pi, t)(x_i) = x_{\sigma(i)}$. For any $\sigma \in \mathrm{Sym}(X)$ and $\pi \in S_{19}$, a translation $t \in \mathbb{Z}_3^{19}$ satisfies $\pi(x_i) + t = x_{\sigma(i)}$ for all $i$ if and only if $[c_{\pi^{-1}(j)}] = [\sigma^{-1} \cdot c_j]$ for every $j$, in which case $t_j = x_{\sigma(0), j} - x_{0, \pi^{-1}(j)}$ is uniquely forced and automatically satisfies $\sum_j t_j \equiv \sum_j x_{\sigma(0), j} - \sum_j x_{0, \pi^{-1}(j)} \equiv 0 \pmod 3$, so $t \in V$. Consequently $\ker(\Phi)$ consists of coordinate permutations preserving each column class (with forced $t$), giving $|\ker(\Phi)| = \prod_\alpha m_\alpha!$, and $\mathrm{im}(\Phi)$ consists precisely of the $N(X)$ row permutations preserving the multiset $\{[c_j]\}$; hence $|\mathrm{Stab}_\Gamma(X)| = N(X) \prod_\alpha m_\alpha!$. $\square$

### Computation and Checks (`validate_nonauty.py`)

We compute $N(X) = |\mathrm{im}(\Phi)|$ without `nauty` via exact stabilizer-chain Orbit-Stabiliser factoring $|H| = \prod_{d=0}^{k-1} |\mathrm{Orb}_{H^{(d)}}(p_d)|$, where each orbit membership test runs prefix column-class multiset backtracking over $\sigma$ with greedy column-splitting row order and $\Gamma$-invariant row/pair triple-profile pruning.

- **Sanity $k = 1$:** $|\mathrm{Stab}_\Gamma(X)| = 121{,}645{,}100{,}408{,}832{,}000 = 19!$ (exact match).
- **Sanity $k = 2$:** $|\mathrm{Stab}_\Gamma(X)| = 448{,}345{,}497{,}600 = 2 \cdot 13! \cdot 3! \cdot 3!$ (exact match).
- **Internal cross-checks:** 100% agreement against unoptimized brute-force $k!$ enumeration on all 194 seeds with $k \le 5$, and 100% agreement against full-DFS enumeration (counting every $\sigma \in \mathrm{im}(\Phi)$ explicitly) on all 805 seeds with $k \le 7$.
- **19-row matrices:** Deduplicating the 24 raw entries in `../second-implementation/step3_representatives.txt` purely without `nauty` yields exactly **12** $\Gamma$-classes (6 of type `(11, 8)` and 6 of type `(10, 9)`), each appearing once from its larger block ($a \in \{11, 10\}$) and once from its smaller block ($a \in \{8, 9\}$). All 19 columns of every 19-row matrix lie in distinct column classes ($\prod m_\alpha! = 1$, so $|\mathrm{Stab}| = N$). Furthermore, testing `../out/n19_projections.txt` without `nauty` confirms that the 6 matrices of the first implementation and their 6 negatives (`-M mod 3`) map bijectively onto these 12 $\Gamma$-classes.

| Class ID | Gram Type | $N(Y) = |\mathrm{Stab}_\Gamma(Y)|$ | Representatives in `../second-implementation/step3_representatives.txt` |
|---:|:---:|---:|---|
| 0 | `(11, 8)` | 7,920 | `(a=11, seed=13)`, `(a=8, seed=186)` |
| 1 | `(11, 8)` | 31,680 | `(a=11, seed=13)`, `(a=8, seed=189)` |
| 2 | `(11, 8)` | 7,920 | `(a=11, seed=13)`, `(a=8, seed=109)` |
| 3 | `(11, 8)` | 7,920 | `(a=11, seed=18)`, `(a=8, seed=109)` |
| 4 | `(11, 8)` | 7,920 | `(a=11, seed=18)`, `(a=8, seed=186)` |
| 5 | `(11, 8)` | 31,680 | `(a=11, seed=18)`, `(a=8, seed=189)` |
| 6 | `(10, 9)` | 4,320 | `(a=10, seed=12)`, `(a=9, seed=68)` |
| 7 | `(10, 9)` | 2,160 | `(a=10, seed=12)`, `(a=9, seed=90)` |
| 8 | `(10, 9)` | 2,160 | `(a=10, seed=12)`, `(a=9, seed=130)` |
| 9 | `(10, 9)` | 4,320 | `(a=10, seed=31)`, `(a=9, seed=68)` |
| 10 | `(10, 9)` | 2,160 | `(a=10, seed=31)`, `(a=9, seed=90)` |
| 11 | `(10, 9)` | 2,160 | `(a=10, seed=31)`, `(a=9, seed=130)` |

---

## T2. Cross-Check Against `nauty` (`crosscheck_nauty.py`)

For comparison only (not used in the proof), each $k \times 19$ matrix $X$ was encoded as a directed coloured graph on $k + 57$ vertices: $k$ row vertices $R_i$ (colour 0), 57 column-symbol vertices $C_{j, s}$ ($j \in \{0..18\}$, $s \in \mathbb{Z}_3$, colour 1), 19 disjoint directed 3-cycles $C_{j,0} \to C_{j,1} \to C_{j,2} \to C_{j,0}$, and directed edges $R_i \to C_{j, X_{i,j}}$. The automorphism group generators were computed with `pynauty` (`nauty2_8_8`) and their exact integer group order was computed via deterministic Schreier-Sims (avoiding IEEE-754 double rounding on orders above $2^{53}$, such as $19!$).

- **1,220 seed representatives:** `1,220 / 1,220` exact integer matches (0 mismatches).
- **12 unique 19-row classes:** `12 / 12` exact integer matches (0 mismatches).
- **24 raw 19-row entries:** `24 / 24` exact integer matches (0 mismatches).
- **Total T2 agreement:** **`1,232 / 1,232`** exact integer matches (`t2_nauty.out`, 35.46 s).

---

## T3. Level Identity (`count_ext.c`, `validate_nonauty.py`)

For every representative $X$ of size $k = 1, \dots, 13$, `count_ext.c` (standalone C, zero `nauty`) translates $X$ by $-X[0]$ and scans all $\binom{19}{3}\binom{16}{3} = 542{,}640$ vectors plus-compatible with $0$ to count $\mathrm{ext}(X)$ (`ext_counts.txt`, 2.52 s). Exact rational arithmetic (`fractions.Fraction`) verifies:
$$\sum_{X \in \mathrm{Rep}_k} \frac{\mathrm{ext}(X)}{|\mathrm{Stab}_\Gamma(X)|} = (k + 1) \sum_{Y \in \mathrm{Rep}_{k+1}} \frac{1}{|\mathrm{Stab}_\Gamma(Y)|} \qquad (k = 1, \dots, 13),$$
with the right-hand side $0$ at $k = 13$ (every $X \in \mathrm{Rep}_{13}$ has $\mathrm{ext}(X) = 0$). Every $|D_k| = |\Gamma| \sum_{X \in \mathrm{Rep}_k} 1/|\mathrm{Stab}_\Gamma(X)|$ is an exact integer:

| $k$ | Classes | Left Side | Right Side | Equal | $\|D_k\|$ |
|---:|---:|---:|---:|:---:|---:|
| 1 | 1 | `1/224172748800` | `1/224172748800` | Yes | `387,420,489` |
| 2 | 1 | `7757/149448499200` | `7757/149448499200` | Yes | `105,114,927,075,480` |
| 3 | 10 | `100091/2155507200` | `100091/2155507200` | Yes | `815,376,489,324,498,360` |
| 4 | 35 | `863719/156764160` | `863719/156764160` | Yes | `547,095,024,627,417,171,360` |
| 5 | 147 | `65962817/538876800` | `65962817/538876800` | Yes | `51,931,742,547,660,123,788,640` |
| 6 | 285 | `22246927/34214400` | `22246927/34214400` | Yes | `961,469,835,545,888,229,899,520` |
| 7 | 326 | `58480909/79833600` | `58480909/79833600` | Yes | `4,377,642,252,531,962,637,525,120` |
| 8 | 196 | `276822307/638668800` | `276822307/638668800` | Yes | `4,315,345,972,359,632,971,946,640` |
| 9 | 153 | `79649/362880` | `79649/362880` | Yes | `2,269,656,215,827,348,665,124,080` |
| 10 | 36 | `87011/1209600` | `87011/1209600` | Yes | `1,034,414,264,628,395,970,359,040` |
| 11 | 20 | `91/6480` | `91/6480` | Yes | `308,188,836,176,387,634,074,880` |
| 12 | 6 | `49/38880` | `49/38880` | Yes | `55,152,137,216,059,480,396,800` |
| 13 | 4 | `0` | `0` | Yes | `4,568,816,100,738,655,180,800` |

---

## T4. Irredundancy Without `nauty`

Across all 136,395 same-size pairs among the 1,220 seed representatives (plus all 66 pairs among the 12 unique 19-row classes), we partition each level by progressively stronger $\Gamma$-invariants:
- **Tier 0:** $(|\mathrm{Stab}_\Gamma(X)|, \mathrm{ext}(X), \text{sorted column-class multiplicities})$ — leaves 5,609 colliding seed pairs.
- **Tier 1:** Tier 0 plus the sorted multiset of canonical 3-row profiles over all unordered row triples — leaves only **15** colliding seed pairs (7 at $k = 6$ and 8 at $k = 8$), and **0** colliding pairs among the 12 19-row classes.
- **Direct backtracking search:** On all **15** Tier-1 colliding pairs, we ran both signature-pruned backtracking and pure prefix column-class multiset backtracking (without row/pair signature short-circuits); **0** isomorphic pairs exist.
- **Tier 2:** Adding the multiset of rooted row triple-profile signatures separates all 1,220 seeds and all 12 19-row classes into 100% singleton buckets (**0** colliding pairs).

| $k$ | Classes | Total Pairs | Tier 0 Collisions | Tier 1 Collisions (Direct Search) | Tier 2 Collisions | Isomorphic Pairs |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 1 | 0 | 0 | 0 | 0 | 0 |
| 3 | 10 | 45 | 4 | 0 | 0 | 0 |
| 4 | 35 | 595 | 15 | 0 | 0 | 0 |
| 5 | 147 | 10,731 | 140 | 0 | 0 | 0 |
| 6 | 285 | 40,470 | 1,043 | 7 | 0 | 0 |
| 7 | 326 | 52,975 | 2,394 | 0 | 0 | 0 |
| 8 | 196 | 19,110 | 1,085 | 8 | 0 | 0 |
| 9 | 153 | 11,628 | 897 | 0 | 0 | 0 |
| 10 | 36 | 630 | 16 | 0 | 0 | 0 |
| 11 | 20 | 190 | 10 | 0 | 0 | 0 |
| 12 | 6 | 15 | 3 | 0 | 0 | 0 |
| 13 | 4 | 6 | 2 | 0 | 0 | 0 |
| **Seeds total** | **1,220** | **136,395** | **5,609** | **15** | **0** | **0** |
| **19-row classes** | **12** | **66** | — | **0** | **0** | **0** |

### Why T3 + T4 Proves Completeness (and Why Irredundancy Is Required)

By induction on $k$, starting from $D_1 = V$ (which is a single $\Gamma$-orbit under translation), assume $\mathrm{Rep}_k$ is a complete irredundant set of $\Gamma$-orbit representatives of $D_k$; double-counting pairs $(X, Y) \in D_k \times D_{k+1}$ with $X \subset Y$ gives $(k+1)\sum_{\mathcal{O} \in D_{k+1}/\Gamma} 1/|\mathrm{Stab}(\mathcal{O})| = \sum_{X \in \mathrm{Rep}_k} \mathrm{ext}(X)/|\mathrm{Stab}(X)|$. Because T4 guarantees that $\mathrm{Rep}_{k+1}$ contains at most one representative per $\Gamma$-orbit, the sum over $Y \in \mathrm{Rep}_{k+1}$ is a sub-sum of the sum over all orbits in $D_{k+1}/\Gamma$, so exact equality in T3 forces every missing orbit's positive contribution $(k+1)/|\mathrm{Stab}|$ to be zero—proving $\mathrm{Rep}_{k+1}$ complete (and at $k = 13$, $\mathrm{ext} \equiv 0$ proves $D_{14} = \emptyset$). Without irredundancy (T4), a duplicated orbit and a missing orbit of equal stabiliser order would cancel in the right-hand sum of T3 (and if they also had equal $\mathrm{ext}$, in both adjacent levels, as confirmed in Test 6c below).

---

## T5. Completion Identity and Full Independent Clique Recount

For each $a \in \{13, 12, 11, 10, 9, 8\}$, double-counting pairs $(X, Y)$ where $X \in D_a$ and $Y = X \cup Z$ for a $(19-a)$-clique $Z$ in $\Gamma_-(X)$ gives:
$$\sum_{X \in \mathrm{Rep}_a} \frac{\mathrm{comp}(X)}{|\mathrm{Stab}_\Gamma(X)|} = \sum_{\substack{Y \in \mathrm{Rep}_{19} \\ Y \text{ has a block of size } a}} \frac{1}{|\mathrm{Stab}_\Gamma(Y)|},$$
since every representative in $\mathrm{Rep}_{19}$ has block structure `(11, 8)` or `(10, 9)` (block multiplicity 1 for each present size), and any missing 19-row class containing a block of size $a$ would add a strictly positive term $m_a(Y^*)/|\mathrm{Stab}_\Gamma(Y^*)|$.

In addition to verifying the identity with the per-seed completion counts from `../second-implementation/step3_completions.log`, we independently recounted $|R_-(X)|$ and $\mathrm{comp}(X)$ for **all 415 seeds across all six sizes $a = 13, 12, 11, 10, 9, 8$** using our standalone `nauty`-free C clique counter `recount_comp.c` (single pass over all $\binom{19}{3}\binom{16}{8} = 12{,}471{,}030$ vectors minus-compatible with $0$, followed by bitset greedy-coloring exact $q$-clique counting, self-tested against brute-force on 40 random graphs; runtime 25.28 s). Every single seed (`415 / 415`) matched `../second-implementation/step3_completions.log` identically in both $|R_-(X)|$ and $\mathrm{comp}(X)$ (`comp_recount_all.txt`).

| $a$ | Seeds | $\sum \|R_-(X)\|$ | Total $\mathrm{comp}(X)$ (Log & Recount) | Recount Match | Left Side | Right Side | Equal |
|---:|---:|---:|---:|:---:|---:|---:|:---:|
| 13 | 4 | 0 | 0 | `4 / 4` | `0` | `0` | Yes |
| 12 | 6 | 366 | 0 | `6 / 6` | `0` | `0` | Yes |
| 11 | 20 | 3,040 | 15,120 | `20 / 20` | `1/1760` | `1/1760` | Yes |
| 10 | 36 | 7,944 | 100,800 | `36 / 36` | `1/432` | `1/432` | Yes |
| 9 | 153 | 31,922 | 181,440 | `153 / 153` | `1/432` | `1/432` | Yes |
| 8 | 196 | 128,800 | 362,880 | `196 / 196` | `1/1760` | `1/1760` | Yes |

Cross-block consistency holds identically: `a = 11` and `a = 8` both equal `1/1760` ($4/7920 + 2/31680$), and `a = 10` and `a = 9` both equal `1/432` ($2/4320 + 4/2160$).

---

## T6. Planted Error Tests

To confirm that the validation detects both omissions and duplicates, four mutations were planted at level $k = 6$:

1. **Deletion of a nonzero-ext class** (`k = 6, idx = 1`, $|\mathrm{Stab}| = 17{,}280$, $\mathrm{ext} = 49$): **CAUGHT by T3** at both $k = 5$ (LHS `65962817/538876800` $\ne$ RHS `65775707/538876800`, diff `1/2880`) and $k = 6$ (LHS `22149907/34214400` $\ne$ RHS `22246927/34214400`, diff `-49/17280`).
2. **Deletion of a dead-end class** (`k = 6, idx = 0`, $|\mathrm{Stab}| = 33{,}592{,}320$, $\mathrm{ext} = 0$): **CAUGHT by T3** at $k = 5$ (LHS `65962817/538876800` $\ne$ RHS `263850883/2155507200`, diff `1/5598720`); level $k = 6$ is unchanged because $\mathrm{ext} = 0$, confirming that the incoming level $k - 1$ catches every deletion unconditionally.
3. **Replacement by a random $\Gamma$-transformed duplicate with different $|\mathrm{Stab}|$** (replace `idx = 1` by a random coordinate-permuted, translated, row-shuffled copy of `idx = 0`): **CAUGHT by both T3** at $k = 5$ (RHS becomes `87701071/718502400`) **and T4** (direct backtracking finds isomorphism `iso = 1`).
4. **Stealthy replacement by a random $\Gamma$-transformed duplicate with equal $|\mathrm{Stab}|$ and equal $\mathrm{ext}$** (replace `idx = 12` by a random $\Gamma$-copy of `idx = 159`, both having $|\mathrm{Stab}| = 480$ and $\mathrm{ext} = 39$): T3 at $k = 5$ and $k = 6$ is identically unchanged (demonstrating exact cancellation), and **CAUGHT by T4** (invariants collide and direct backtracking detects `iso = 1`).

---

## What Is Proved Without `nauty` and What Is Not

**Proved without `nauty`:** Given only the lists of matrices in `../second-implementation/step3_seeds.txt`, `../second-implementation/step3_representatives.txt`, and `../out/n19_projections.txt`, this validation proves by exact integer/rational arithmetic and direct backtracking—with zero calls to `nauty` in the proof path—that: (1) `../second-implementation/step3_seeds.txt` is a complete and irredundant list of $\Gamma$-orbit representatives of $D_k$ for all $k = 1, \dots, 13$, and $D_{14} = \emptyset$; (2) for every seed $X$ of size $a \in \{8, 9, 10, 11, 12, 13\}$, our independent clique counter recovers the exact completion count $\mathrm{comp}(X)$ (415/415 matching the second implementation's log); and (3) the 12 pairwise $\Gamma$-inequivalent 19-row classes (bijectively matching the 6 matrices in `../out/n19_projections.txt` and their 6 negatives) form a complete and irredundant list of all 19-row cube-root projections whose $+10$-Gram graph has a connected component of size $a \in \{8, 9, 10, 11, 12, 13\}$ (and none exist with any $+10$-clique of size $\ge 14$).

**Not proved by this validation:** This validation does not re-prove Step 2 (that every $\mathrm{BH}(19, 15)$ projection has a block-diagonal Gram graph with largest block $a \ge 8$, checked in `../second-implementation/REPORT.md` Section B), nor Step 4 and the normal-form lifting reduction (that none of the 6 projection classes lifts over $\mathbb{F}_5$, checked in `../second-implementation/REPORT.md` Sections A and D). Its trusted computing base consists of the three short programs in this directory (`count_ext.c`, `recount_comp.c`, `validate_nonauty.py`), the `gcc` compiler, Python 3.14 exact integer/rational arithmetic, and the host OS/hardware; nothing is formalised in an interactive theorem prover.

---

## Files and Reproduction

All commands are run from this `validation/` directory (single-core, `nice -n 10`, `< 200 MB` RAM):

```bash
# 1. Count ext(X) for all 1,220 seeds (no nauty, ~2.5s)
gcc -O3 -Wall -Wextra count_ext.c -o /tmp/count_ext
nice -n 10 /tmp/count_ext ../second-implementation/step3_seeds.txt ext_counts.txt

# 2. Independently recount |R_-(X)| and comp(X) for all 415 seeds a=8..13 (no nauty, ~25s)
gcc -O3 -Wall -Wextra recount_comp.c -o /tmp/recount_comp
nice -n 10 /tmp/recount_comp ../second-implementation/step3_seeds.txt comp_recount_all.txt 13 12 11 10 9 8

# 3. Run T1, T3, T4, T5 (log + independent recount), T6, and bijection check (no nauty, ~4.3s)
nice -n 10 python3 validate_nonauty.py \
    --seeds ../second-implementation/step3_seeds.txt \
    --reps ../second-implementation/step3_representatives.txt \
    --comp-log ../second-implementation/step3_completions.log \
    --comp-recount comp_recount_all.txt \
    --ext ext_counts.txt \
    --bundle-reps ../out/n19_projections.txt \
    --out-json stabilisers.json | tee t1_t3_t4_t5_t6.out

# 4. Run T2 cross-check against pynauty (~35s; comparison only)
nice -n 10 uv run --no-project --with pynauty python crosscheck_nauty.py \
    --seeds ../second-implementation/step3_seeds.txt \
    --reps ../second-implementation/step3_representatives.txt \
    --nonauty-json stabilisers.json | tee t2_nauty.out
```

Directory contents:
- `REPORT.md` — this report.
- `count_ext.c` / `ext_counts.txt` — standalone `nauty`-free extension counter and outputs for all 1,220 seeds.
- `recount_comp.c` / `comp_recount_all.txt` — standalone `nauty`-free completion clique counter and outputs for all 415 seeds ($a = 8..13$).
- `validate_nonauty.py` / `t1_t3_t4_t5_t6.out` / `stabilisers.json` — main `nauty`-free validator for T1, T3, T4, T5, T6 and exact stabiliser archive.
- `crosscheck_nauty.py` / `t2_nauty.out` — T2 comparison against `pynauty` (`1,232 / 1,232` exact integer matches).
