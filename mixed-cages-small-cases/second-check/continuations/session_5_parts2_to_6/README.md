# Mixed-cages audit of Parts 2–6

Audit date 2026-12-02. Scope covers the five completed tranches and the historical files needed to establish provenance and match older results. The five tranches are archived under `continuations/session_5_part2/` through `continuations/session_5_part6/`. This review checked the mathematical encoding, rebuilt DIMACS formulas, reconciled records with the original job logs, and replayed selected jobs with pinned tools.

## Verdicts

| Tranche | Verdict | Evidence |
| --- | --- | --- |
| `session_5_part2` (Part 2) | **PASS_WITH_NITS** | The order-32 Option A CNF and archived verification agree. Its report gives the wrong variable and clause counts. P1 was partial at 12/22 and J3 reached 41/64 cumulatively. |
| `session_5_part3` | **PASS** | The order-32 witness is valid with exact mixed girth 4. P1 reached 76/90, preserved as 76/98 after refinement. |
| `session_5_part4` | **PASS** | P1 reached 310/346 with matching logged refutations. The witness bytes were preserved. |
| `session_5_part5` | **PASS** | P1 reached 447/477 and handed off 447/576. P2B was partial at 43/55 and P2A was partial at 7/16. Two interrupted P2B proof checks were excluded. |
| `session_5_part6` | **PASS_WITH_NITS** | P2B closed at 124/124 with one verified record per final leaf. P1 remained open at 488/665. The two encoders are independently implemented and use distinct cycle constraints while sharing the EB tree argument and a lex-leader principle. |

| Claim | Verdict | Evidence |
| --- | --- | --- |
| Order 32 for `(4,1,5)` is impossible under Option A | **PASS** | Base hash and dimensions, archived solver and DRAT logs, and clause soundness checked. |
| Dual-encoder lower bound `n(4,1,5) >= 33` | **PASS** | The two order-32 refutations are supported. All lower admissible orders are covered and the EB tree rules out orders below 29. |
| Upper bound `n(4,6,4) <= 32` | **PASS** | All four copies of the explicit witness pass direct verification and have identical bytes. The construction is credited to Jajcayová and Jajcay. |
| P1 accounting at order 31 for `(4,6,4)` | **PASS** as partial | 488 verified, 21 `UNKNOWN`, 156 untried, and zero unverified UNSAT leaves counted. |
| P2A accounting at order 33 for `(4,1,5)` | **PASS** as partial | 7 verified, one `UNKNOWN`, and eight untried. |
| J3 second-encoder accounting at order 26 for `(1,3,8)` | **PASS** as partial | 41 verified, three `UNKNOWN`, and 20 untried. |
| `n(4,6,4) >= 32`, `n(4,1,5) >= 34`, or second-encoder support for `n(1,3,8) >= 27` inferred from these partial covers | **FAIL** as inferences | The tranche reports withhold all three conclusions. The existing primary-only order-26 evidence is identified separately from the open J3 second-encoder cover. |

## Integrity and publication hygiene

| Part | Manifest rows | Byte-identical baseline files | Verified UNSAT | Interrupted UNSAT | UNKNOWN |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 141 | 11 | 21 | 0 | 23 |
| 3 | 333 | 11 | 64 | 0 | 49 |
| 4 | 893 | 11 | 234 | 0 | 70 |
| 5 | 750 | 11 | 187 | 2 | 64 |
| 6 | 526 | 11 | 123 | 0 | 46 |
| Total | 2,643 | 55 comparisons | 629 | 2 | 252 |

- Ran `sha256sum -c CHECKSUMS.sha256 --quiet` inside each of the five completed directories. Every command exited 0. Each manifest lists every regular file in its directory tree except itself and has no duplicate entries.
- Compared bytes directly against `session_4/src/` for `canon.py`, `cnc.py`, `encoder.py`, `encoder_r1_high_g.py`, `mc_encoder.py`, `mc_encoder_p2.py`, `mc_encoder_plus.py`, `mc_encoder_walk.py`, `mc_graph.py`, `verifier.py`, and `verify_witness_bruteforce.py`.
- Scanned all five sets of Markdown, JSON, JSONL, Python, shell, and log files for username, hostname, email, host-specific filesystem path, and attribution patterns. No concrete username, hostname, host-specific path, or explicit AI byline was found. All 883 result rows use the generic host label `the compute server`. The Linux path `/proc/loadavg` is a runtime interface. The internal `session_5_part2*` identifier does carry a model-derived label in paths and cross-references. For a zero-attribution public copy, use a neutral tranche identifier consistently and regenerate affected checksums.
- Each of the 629 verified rows in these tranches has an archived solver log with `s UNSATISFIABLE` and exit 20, plus a DRAT log with a unique `s VERIFIED` and matching formula dimensions and proof byte count. The two interrupted rows are excluded from the verified totals.

## Order-32 encoder soundness

Both encoders project to simple mixed graphs. Each unordered vertex pair admits at most one undirected edge or one of the two possible directed arcs. The step variable in each direction is equivalent to the disjunction of the undirected edge and the forward arc. Per-vertex exact counts impose four edges, one outgoing arc and one incoming arc. The step-degree counts of five each way follow from these constraints and pair exclusivity.

- **Option A.** `encoder.py` uses the truncated totalizer for an upper bound on true literals and a second totalizer on their negations for a lower bound. Assign a totalizer output for threshold `j` to true exactly when its subtree contains at least `j` true inputs. Every merge implication holds under that assignment and overflow clauses hold when the input count meets the cap. Conversely, crossing a cap forces an overflow at a merge or violates a child cap. Its girth clauses enumerate cycles of lengths 3 and 4 on distinct vertices with the least vertex first and negate the corresponding steps. Every legal cycle orientation is included. The five-cycle code is disabled at this parameter.
- **T3+.** `mc_encoder_p2.py` inherits the Sinz counter, EB builder and lex implementation from `mc_encoder.py`. For the counter, take each auxiliary bit to mean its true-literal prefix has reached the specified threshold. A count within the cap extends to these auxiliaries, and a threshold-crossing next literal forces the overflow clause. Exact counts use the same complementary-bound argument as Option A. Distinct-intermediate two-step reachability is forced whenever the corresponding walk exists. Take the auxiliary bits to be the actual reachability and arc-containing reachability relations. A step followed by a two-step return is a triangle. An arc-containing two-step walk and an opposite two-step walk form a simple 4-cycle unless their intermediate vertices coincide. A coincident intermediate would require reciprocal steps on each pair, which can only be supplied by undirected edges under pair exclusivity. Thus it cannot witness an arc-containing walk. A pure-edge 4-cycle is equivalent to two distinct common undirected neighbors of some pair. The associated bits can be chosen as the actual common-neighbor indicators. These clauses therefore admit an extension of every graph of mixed girth at least 5. The special girth-6 clause block is disabled.

**The shared EB tree is safe under either implementation.** With one incoming and one outgoing arc per vertex, the arcs form permutation cycles of length at least five. Take four consecutive arcs, giving distinct positions 0 through 4. Grow undirected branches of radii 1, 2, and 1 from positions 1, 2, and 3. All branch vertices within a rooted tree are distinct because a collision between different nonbacktracking paths in a tree of depth at most two gives an undirected triangle or 4-cycle. For positions `i < j`, a collision gives a closed walk consisting of the directed spine segment and the return walks along undirected edges. Its length is at most `(j-i) + i + (4-j) = 4`. The walk uses at least one arc. Decompose it at repeated vertices into simple closed walks. At least one contains an arc, has length at least three by pair exclusivity, and contradicts the girth. The end positions are included by taking their branch radii as zero. Hence the fixed tree has `2 + 5 + 17 + 5 = 29` distinct vertices. Both builders fix a relabeling of this tree, with differing vertex numberings. The same argument under girth at least 6 uses a five-arc directed path and radii 1, 2, 2, 1, giving order at least 46. Thus a graph of order 32 in the encoded girth-at-least-5 class would have girth exactly 5.

**The symmetry breaks preserve existence.** The adjacent sibling or sibling-subtree swaps and excess-vertex swaps preserve the respective fixed trees. Option A additionally allows its spine-reversing involution combined with reversing all arcs. This preserves the fixed directed spine, undirected branches, and validity since the indegree and outdegree agree and all cycles reverse. The lexicographically maximal step vector in that orbit obeys every Option A comparison. For its involutions, omitting fixed coordinates and the second appearance of each swapped coordinate pair preserves the first difference. T3+ uses a single order on edge and arc bits. The lexicographically minimal vector in the orbit under its tree and excess-vertex swaps obeys all T3+ comparisons. In either encoding, setting prefix indicators to actual prefix equality satisfies their one-directional implications. These symmetry arguments require an extremal orbit representative only.

The implementations share the mixed-graph model, EB tree theorem, lex-leader principle and DRAT checker. They independently implement cardinality, tree labeling and symmetry constraints, and their girth-5 encodings differ substantially. (Applied in `continuations/session_5_part6/REPORT.pdf`: phrased as “two independently implemented encoders” sharing the EB tree theorem and lex-leader principle.)

## DIMACS and certificate evidence for the closed bound

| Order-32 encoding | Variables | Clauses | Regenerated SHA-256 |
| --- | ---: | ---: | --- |
| `encoder.py` Option A | 39,626 | 364,606 | `fb59623c03e02fd128f49443b4d4836a7c2e41f9f3f754ed5df6c952ddeed6e7` |
| `mc_encoder_p2.py` T3+ | 187,389 | 470,134 | `4731b485cb8b621f66ee4e17da4c141f24d0b7aa50c804a6cd9b3be15d864d2e` |

Rebuilt both with Python 3 and `n=32,r=4,z=1,g=5`. The primary flags were `--root-mode eb --sym-break lex_max --use-reversal --card-method tot --lex-pair-order row_major`. The second flags were `--root eb --lex XT`.

- **Option A single shot.** Part 2's `out/jobs/p3_4_1_5_n32_primary_run/drat.log` has `s VERIFIED`, the regenerated dimensions, and **1,113,257,072** proof bytes. The record agrees on the dimensions, full CNF hash, verification flags and exits. Recorded proof SHA-256 `8e63b50b0373d24624a8e85aa24314acdecfb5a796761e1ad549246b8eb4ba0c` also agrees with the earlier interrupted attempt in `session_4`. (Applied in `continuations/session_5_part2/REPORT.pdf`: corrected from 29,880 variables and 181,389 clauses to 39,626 variables and 364,606 clauses, with exact CNF SHA-256 prefix `fb59623c03e02fd1...`.) The job artifacts and bound are consistent.
- **P2B exact cover.** The final `refined6` metadata contains **124** distinct, consistent cubes over 33 split variables. The independent checker compared all **7,626** unordered cube pairs and required an opposed literal in each pair. A cube with `k` distinct literals has Boolean measure `2^-k`, and the exact rational sum was **1**. This proves the disjunction is a tautology over arbitrary assignments, including assignments to DIMACS variables outside the split set. As a separate check on provenance, all six refinements from 16 to 28, 37, 55, 94, 106 and 124 cubes passed the parent/child cover test.
- **P2B row-to-leaf evidence.** The checker matched by sets of signed integer literals, then independently recalculated each run's CNF hash by updating the DIMACS clause count and appending unit clauses in the run's literal order. It checked the instance, encoder hash, base hash, formula dimensions and proof byte count against the archived logs, and required that the record had solver exit 20, DRAT exit 0, `VERIFIED`, both match flags, and one on-disk `s VERIFIED`. It found exactly one qualifying record per final leaf (**43 from Part 5 and 81 from Part 6**), with zero missing or unresolved leaves. Part 6's 82nd verified run belongs to a superseded parent and contributes zero to that count. The two Part 5 interrupted attempts each have a clean replacement in Part 6. The matched totals are **10,840,157,536** proof bytes, **9,690.60 s** solver CPU, and **24,627.94 s** DRAT checking. The independent match agrees with every indexed row in Part 6's merged-status JSON.

### Fresh proof replays

Built Kissat **4.0.4** at commit `8af8e56f174b778aef3aa45af9f739b2a5f492c2` and drat-trim at commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985` using `-O2 -std=gnu99` for the checker. The checker source SHA-256 was `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`. Replayed five final P2B leaves, taking the two fastest matched Part 5 leaves and the three fastest matched Part 6 leaves by archived solver plus checker time. Each regenerated CNF hash matched its archived row. Each fresh solver exited 20 and produced a proof whose byte count and SHA-256 matched the archived row. Each proof passed drat-trim with exit 0 and `s VERIFIED`. All tags below have the common prefix `p2b_4_1_5_n32_second_cnc_`.

| Part | Tag suffix | Proof bytes | Proof SHA-256 prefix |
| --- | --- | ---: | --- |
| 5 | `c00` | 490,898 | `1a116f3587d164c3` |
| 5 | `c01` | 492,085 | `0fa564d5775bb06d` |
| 6 | `c15_5n_6e_x30n_x31n_u3x30n_u4x30n_u3x31f` | 485,691 | `addb0bcfbe0ba991` |
| 6 | `c15_5n_6n_7e_x30n_x31n_u3x30n_u4x30n_u3x31f` | 485,679 | `679ec09b380d0635` |
| 6 | `c15_5n_6n_7e_x30n_x31e_u3x30n_u4x30n_u3x31f` | 487,487 | `058491534a3dbe1b` |

The audit also solved and DRAT-checked both encoder formulas afresh at each of orders 29, 30 and 31. All six solver exits were 20, with checker exit 0 and `s VERIFIED`. This independently covers the admissible lower orders above the analytical minimum of 29.

| Order | Option A CNF SHA-256 prefix | T3+ CNF SHA-256 prefix |
| --- | --- | --- |
| 29 | `9d39cb702703d707` | `cee30d36356dc6a` |
| 30 | `a5876b4c793005f` | `e180081071300aa` |
| 31 | `e9e0b5dc7efc74e` | `2ca64662fbcf3d9` |

Fresh replay covers these five order-32 leaves. The other order-32 claims rely on the archived check records and logs, with independent CNF regeneration and hash checks. The audited tranche directories retain proof metadata and logs, while the original raw DRAT proof files were deleted after checking.

## Witness and open orders

The standalone witness verifier loads `certs/witness_4_6_4_n32.json` directly and imports no project verifier. It validates labels from 0 to 31 and tracks a single unordered-pair occupancy set across edges and arcs, catching loops, duplicate edges, duplicate arcs, opposite arcs, and edge–arc overlap. Each vertex has exactly four undirected neighbors, six outgoing arcs and six incoming arcs. The verifier checks all 9,920 cyclically oriented candidate triples, allowing undirected edges in either direction and traversing arcs only forward. There are zero triangles. Edges `0–16–1–17–0` give a 4-cycle. The graph therefore has exact mixed girth 4, with 64 edges and 192 arcs. The four witness copies in Parts 3–6 have SHA-256 `1c9f5dc1352efe21ee1d9773012e73b1d70dc9260a9f4f8eab23d318687541f1`. The totally regular convention is the one used for the mixed-cage bounds in scope.

- **P1.** Regenerated the order-31 Option A base CNF with SHA-256 `b4de4f704211185ae2e69cb645a289b35f57717c954d55204a717a41bd8bfdaa`. Starting from `k0to5`, the standalone checker verified each of the 24 full partitions and all 23 consecutive refinements. It required each child to extend exactly one parent and verified that the additional literals partition the parent's assignment space using exact Boolean measure and pairwise conflict. The leaf counts were `61, 72, 78, 90, 98, 102, 132, 161, 172, 184, 190, 214, 245, 271, 289, 322, 346, 406, 477, 576, 600, 611, 641, 665`. The 488 matched leaves in `k0to5_ml22` came from Parts 2–6 in counts of **12, 64, 234, 137, and 41**. No duplicates or unverified records were counted. The matched proof size was **37,389,509,858** bytes. Rechecking the prior checkpoint gives the same 488 verified leaves among 641. The established bound still permits order 31.
- **P2A.** Regenerated the order-33 Option A base CNF with SHA-256 `16d0957a7711e99e7222adb507c83410785dc5f1f20f42f43bd681e9d2ac626f`. The 16 cubes are a full disjoint Boolean partition. Exactly seven had matching verified records, with **4,721,321** proof bytes. One timed out and eight were untried. The established bound still permits order 33.
- **P3 / J3.** Regenerated the order-26 `mc_encoder_walk.py` T3 base CNF with SHA-256 `92c007febc138762a7eff8b7f8263c63e41cccfc35a309ba1c89bc0a8e112111`. The 64 cubes form an exact disjoint partition. There were **17** verified leaves from `session_3`, **22** from `session_4`, and **2** from Part 2. The earliest JSONL schema omits `drat_rc` and base hash for the relevant rows. For those rows, the checker used the regenerated cube hash, solver exit 20, archived checker verdict and match flags, and the on-disk log's formula dimensions and byte count. The 23 open leaves preclude a second-encoder conclusion.

Reviewed the bound ledgers and status wording in all five reports. Part 2 explicitly makes the order-31 P1 conclusion conditional on refuting the remaining branches. Parts 3–6 keep P1 partial and distinguish the valid upper witness from an exact cage value. Parts 5–6 record P2A and J3 as partial. Their one-family J3 lower bound is credited to the earlier primary encoder.

## Independent verifier method

The temporary verifier uses only the Python standard library. For input cube literals, it rejects zero, out-of-range literals and repeated absolute variables, including contradictory pairs. Its core partition check is equivalent to the following.

```python
from fractions import Fraction
from itertools import combinations

def exact_partition(cubes):
    if any(not any(-literal in right for literal in left)
           for left, right in combinations(cubes, 2)):
        return False
    return sum((Fraction(1, 1 << len(cube)) for cube in cubes),
               Fraction()) == 1
```

For each consecutive partition it groups children by their unique containing parent and applies the same test to child literals outside the parent. For each candidate run, it reconstructs the DIMACS header as `p cnf <base_vars> <base_clauses + len(cube)>`, hashes the unchanged base clause bytes and the appended ordered unit clauses, then matches the record and archived verifier log. This verifies the Boolean cover and byte identity independently of the packaged chain verifiers and of the merged-status JSON.

All temporary code, solver builds, replay formulas, proofs and logs were confined to the designated scratch directory. Solver and checker jobs ran with niceness 15, with at most two concurrent replay workers. The tranche contents remained read-only during the audit.
