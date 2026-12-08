# Mathematics Open Problems — Exact Certificates

Consolidated repository of standalone proofs, explicit counterexamples, and deterministic zero-float / Lean 4 verification artifacts addressing published open problems across combinatorics, extremal graph theory, algebraic combinatorics, and discrete geometry. Each subdirectory preserves its full original Git history, `CHECKSUMS.sha256` (where present), and standalone `./verify.sh`.

**Total modules:** `48` · **License:** MIT · **Verification:** enter any directory and run `./verify.sh` (and `sha256sum -c --strict CHECKSUMS.sha256` where included).

| Folder | Files | `verify.sh` | Source Commit | Summary |
| :--- | ---: | :---: | :--- | :--- |
| [`balanced-weighing-matrices-25-16-10/`](./balanced-weighing-matrices-25-16-10) | 97 | yes | `5cf4639ca7` | Balanced weighing matrices with parameters (25,16,10): Lean 4 existence certificate, computer classification over all 78 symmetric designs, data and one-command verification |
| [`ball-packing-superlinear-chromatic/`](./ball-packing-superlinear-chromatic) | 6 | yes | `d9830f0db8` | Proof and zero-float verification of superlinear lower bounds chi_cong(d) > (1/11) d^{3/2} for congruent-ball contact graphs |
| [`berge-clique-linear-regime-ramsey/`](./berge-clique-linear-regime-ramsey) | 6 | yes | `44d5e64fe6` | Exact formula at r=2c-1, exact asymptotics at r=2c-2 and r=c+1, and PG(s,q) Omega(c^{1/(r-c)})n lower bounds for multicolor Berge-clique Ramsey numbers |
| [`butson-bh-19-15-nonexistence/`](./butson-bh-19-15-nonexistence) | 87 | yes | `131bbc03ee` | Computer-assisted proof that no Butson Hadamard matrix BH(19,15) exists: note, certificates, two implementations, one-command verification |
| [`cfw-multicolor-book-size-ramsey/`](./cfw-multicolor-book-size-ramsey) | 6 | yes | `3cfe435eef` | Proof and zero-float verification refuting Conlon-Fox-Wigderson Conjecture 5.3 on multicolor book size Ramsey numbers |
| [`claw-free-strongly-chordal-structure/`](./claw-free-strongly-chordal-structure) | 6 | yes | `e03a1c273e` | Disjoint-branch clique trees, sharp connectivity thresholds, and the structure of claw-free strongly chordal graphs (resolving LaClair-Mastroeni-McCullough-Peeva, Forum Math. Sigma 2026, Section 5) |
| [`convex-kn-3faces/`](./convex-kn-3faces) | 6 | yes | `native` | Exact Euler deficit, stretched moment-curve face vector (3/2 n^2 - 15/2 n + 10), Levi-Diagonal 7/6 n^2 generic lower bound, non-generic D_n^* improvement, and quartic f_3(Reg_n) = Theta(n^4) phase separation (Balko et al., European J. Combin. 130 (2025), Problem 3) |
| [`difference-graph-unbounded-diameter/`](./difference-graph-unbounded-diameter) | 6 | yes | `eaedc65930` | Unbounded diameter of the difference graph D(G) for finite groups with trivial center (Biswas-Cameron-Das-Dey JCTA 2024 Question 11.1) |
| [`elliptic-semiplanes-k11/`](./elliptic-semiplanes-k11) | 111 | yes | `8c8d88d48d` | No elliptic semiplane with k = 11 on 115 points: none of the 1106 symmetric 2-(23,11,5) designs has a 5-fold girth-6 cover; DRAT-certified, with data and one-command verification |
| [`erdos-1182-triangle-ramsey-goodness-5n/`](./erdos-1182-triangle-ramsey-goodness-5n) | 6 | yes | `236a176d50` | Proof and zero-float verification of F(n) <= 5n - 1 for triangle Ramsey goodness (Erdos Problem #1182) |
| [`erdos-614-induced-degree-turan/`](./erdos-614-induced-degree-turan) | 6 | yes | `4a11078e91` | Infinite polynomial local minima, sharpened k=5 bounds, and self-contained finite-n proofs for Erdos Problem #614 |
| [`erdos-811-balanced-rainbow-c4/`](./erdos-811-balanced-rainbow-c4) | 6 | yes | `97eff35d7d` | Sharp universal non-commutative matrix-trace SOS bounds and complete zero-exception classification of rainbow 4-cycles in balanced colorings (Erdos Problem #811) |
| [`girth5-berge-c4-hypergraph-ramsey/`](./girth5-berge-c4-hypergraph-ramsey) | 6 | yes | `1bf283f648` | Exact asymptotics R_3({B(C_2),B(C_3),B(C_4)}; k) = (1+o(1))k^{2/3} and R_3({B(C_2),B(C_4)}; k) = (1+o(1))k^{2/3} (DeStefano-Mahon-Simutis-Tait 2022) |
| [`girth6-cages-symmetric-design-covers/`](./girth6-cages-symmetric-design-covers) | 172 | yes | `537a9f3274` | Elliptic semiplanes as covers of symmetric designs: exclusions for the (40,13,4) and (36,15,6) designs with DRAT and GF(2) certificates; the girth-6 cage records stand |
| [`grid-cut-complex-non-shellability/`](./grid-cut-complex-non-shellability) | 6 | yes | `6f7acb2e9b` | Refuting Bayer et al. Conjecture 5.9 on shellability of grid-graph cut complexes and determining the exact homotopy type at k = mn - 3 |
| [`grossman-unicyclic-ramsey/`](./grossman-unicyclic-ramsey) | 6 | yes | `59de463e61` | Exact diagonal Ramsey numbers for hairy odd cycles, odd sun graphs, and odd-girth tadpoles (Grossman's 1979 conjecture) |
| [`hoffman-singleton-packings-k50/`](./hoffman-singleton-packings-k50) | 51 | yes | `6c0ab0837d` | Six pairwise edge-disjoint Hoffman-Singleton graphs in K_50: explicit packings, a Lean 4 certificate, and constraints on 7-copy decompositions (prior unpublished work by M. Macaj is credited; no priority claim) |
| [`hypergraph-loose-cycle-ramsey/`](./hypergraph-loose-cycle-ramsey) | 6 | yes | `f133e8ecf8` | Off-diagonal Ramsey numbers of k-uniform hypergraph loose cycles across all uniformities k >= 4 (Omidi-Shahsiah conjecture) |
| [`hypersimplex-equivariant-triangulations/`](./hypersimplex-equivariant-triangulations) | 6 | yes | `93a93bc40c` | Dihedral symmetry, invariant unimodular triangulations, and equivariant H*-polynomials of hypersimplices (Clarke-Kolbl FMS 2025 Conjecture 6.3 & Question 6.4) |
| [`leaf-path-additive-exponents/`](./leaf-path-additive-exponents) | 6 | yes | `873e1795d3` | Breaking the 2/3 barrier to 3/4 and tightening sum-difference exponents (c' <= c* <= 0.824022) for leaf-to-leaf path lengths in 1-3 trees (Combinatorica 2026) |
| [`linear-forests-trees-uniform-ramsey/`](./linear-forests-trees-uniform-ramsey) | 6 | yes | `cf848e11fd` | Uniformity-independent linear multicolor Ramsey bounds for expanded hypergraph trees and forests across all r >= 3 |
| [`loose-triangle-3uniform-ramsey-upper-bound/`](./loose-triangle-3uniform-ramsey-upper-bound) | 6 | yes | `498be94a42` | A sub-3k asymptotic upper bound R_k(C_3^3) <= (c* + o(1))k (c* ~ 2.5405123) for the multicolor Ramsey number of the 3-uniform loose triangle, with exact integer/rational verification. |
| [`mixed-cages-small-cases/`](./mixed-cages-small-cases) | 9420 | yes | `95f2c8128e` | Mixed cages: computer-assisted exact values and bounds for open entries of the mixed-cage tables of arXiv:2610.14110 (n(1,6,5) = 26, n(2,3,6) = 30, 34 further values, 27 raised lower bounds, 12 upper bounds), with certificates and a one-command check |
| [`multicolor-bipartite-hypergraph-ramsey/`](./multicolor-bipartite-hypergraph-ramsey) | 6 | yes | `4be56e0792` | Improved upper and lower bounds for multicolor Ramsey numbers of K_{2,t+1} and complete r-partite hypergraphs H^{(r)}(2,t+1) |
| [`multicolor-girth-ramsey-even/`](./multicolor-girth-ramsey-even) | 6 | yes | `d8e0239fb1` | Exact multicolor girth Ramsey numbers R_l(C_{<=l+1}) = 2l + 3 for all even l >= 14 |
| [`multicolor-loose-path-cycle-ramsey/`](./multicolor-loose-path-cycle-ramsey) | 6 | yes | `db13a66ba7` | Uniformity-independent multicolor Ramsey bounds for loose hypergraph paths and cycles (ell >= 3, r >= 3) with exact rational verifier |
| [`multicolor-loose-triangle-ramsey/`](./multicolor-loose-triangle-ramsey) | 6 | yes | `0d717cf4c4` | Uniformity-independent linear upper bounds for multicolor hypergraph loose triangle Ramsey numbers R_k(C_3^r) |
| [`multicolor-path-ramsey/`](./multicolor-path-ramsey) | 6 | yes | `c3e36926db` | Refutation of the Omidi-Raeisi multicolor path Ramsey conjectures (t >= 4) and off-diagonal threshold bounds |
| [`multicolor-short-path-ramsey/`](./multicolor-short-path-ramsey) | 6 | yes | `90c1776989` | Exact multicolor Ramsey numbers of P_6 and general short paths P_t for large number of colors, with standalone exact integer verifier |
| [`nac-growth-minimally-rigid/`](./nac-growth-minimally-rigid) | 6 | yes | `native` | Strict sub-4^n upper bound (gamma < 3.8364), universal Matrix-Forest / spanning-tree bound, and (80+40*sqrt(3))^(1/5) > 2.72145 transfer-matrix lower bound for NAC-colourings of minimally rigid and sparse graphs (Clinch et al., J. Graph Theory 113(3) 2026, Section 6) |
| [`pasch-octahedron-multicolor-ramsey/`](./pasch-octahedron-multicolor-ramsey) | 6 | yes | `f217f42400` | Proof and zero-float verification of quadratic multicolor Ramsey lower bounds for the Pasch configuration and even-parity octahedra |
| [`power-enhanced-commuting-rgb-embeddings/`](./power-enhanced-commuting-rgb-embeddings) | 6 | yes | `e1778ffca8` | Complete characterization of 3-color and 4-color complete graph embeddings into Pow(G) <= EPow(G) <= Com(G) (Biswas-Cameron-Das-Dey JCTA 2024 Question 11.3) |
| [`ramsey-goodness-fans-subquadratic/`](./ramsey-goodness-fans-subquadratic) | 6 | yes | `27e8d9d676` | Subquadratic Ramsey goodness thresholds for generalized fans K_1 + nH and ordinary fans F_n versus complete graphs K_p |
| [`ramsey-unsaturated-diameter4-trees/`](./ramsey-unsaturated-diameter4-trees) | 6 | yes | `c9b0ecc2b3` | Refuting the Balister-Lehel-Schelp bipartite-chord conjecture at diameter four and classifying bipartite chords of high-degree diameter-four trees |
| [`sidorenko-triangle-ramsey/`](./sidorenko-triangle-ramsey) | 6 | yes | `e80c0fe52f` | Structural and extremal results toward Sidorenko's 1991 triangle-graph Ramsey conjecture R(K_3, G) <= n(G) + e(G) with exact zero-float verification |
| [`signed-graph-kp2-spherical-codes/`](./signed-graph-kp2-spherical-codes) | 6 | yes | `bd0c2fe426` | Complete determination of k_p(2) for all p >= 3, extremal signed graphs (L(K_{p,p}) and Shrikhande at p=4), and spherical two-distance set asymptotics at lambda = 2 |
| [`strongly-regular-graph-double-covers/`](./strongly-regular-graph-double-covers) | 122 | yes | `d8fb95d7e4` | Four-class association scheme double covers of strongly regular graphs: answers for 11 open rows of the tables of arXiv:2610.05420, each placed relative to earlier work, with explicit signings, proofs and a one-command check |
| [`surahmat-odd-wheel-3k-ramsey/`](./surahmat-odd-wheel-3k-ramsey) | 6 | yes | `34f23437ce` | Cycle-odd-wheel Ramsey numbers beyond n >= 3k+1: R(C_{3k}, W_{2k+1}) = 6k-1 (k >= 6) and R(C_{3k-1}, W_{2k+1}) = 6k-3 (odd k >= 7) |
| [`surahmat-w11-ramsey/`](./surahmat-w11-ramsey) | 7 | yes | `0c565da8d2` | Cycle-odd-wheel Ramsey numbers for W_11 = K_1 + C_10: R(C_12, W_11) = 23 and R(C_13, W_11) = 25 |
| [`surahmat-w9-ramsey/`](./surahmat-w9-ramsey) | 7 | yes | `1a76f22eb2` | Combinatorial proofs and verification for R(C_12, W_9)=23, R(C_11, W_9)=21, R(C_10, W_9)=19 (R(C_n, W_9)=2n-1 for all n > 9) |
| [`theta-rational-multicolor-ramsey/`](./theta-rational-multicolor-ramsey) | 6 | yes | `7fd8277f48` | Diagonal multicolor Ramsey numbers of generalized theta graphs, rational exponents, and complete r-partite hypergraphs via symmetric polynomial fiber-colorings |
| [`tournament-flashes-rainbows-k3-random/`](./tournament-flashes-rainbows-k3-random) | 6 | yes | `54a1cb5a7d` | Exact three-rainbow extremal number t(l,3) = l^2, strongly connected family S_l, and Hamming-ball transitive-number bounds for flashes and rainbows in tournaments |
| [`tripartite-3uniform-ramsey/`](./tripartite-3uniform-ramsey) | 6 | yes | `f00228f2ee` | Exact two-color and multicolor Ramsey numbers for 3-uniform complete tripartite hypergraphs K_{1,1,c}^{(3)} |
| [`volume-sampling-optimal-cssp/`](./volume-sampling-optimal-cssp) | 6 | yes | `native` | Complete equality dichotomy (k=1, k=n-1, spikes vs interior failure), constructive n/((k+1)(n-k)) spectral lower bound, MaxVol+1-swap universal separation and exact M(4,2)=3+sqrt(5) evaluation, and exact k-DPP variance/Frobenius identities (Simons Workshop arXiv:2602.05394v3, Section 4.2, Problem 4.7) |
| [`weighted-irrationality-thresholds/`](./weighted-irrationality-thresholds) | 6 | yes | `native` | Suffix-maximum Lyapunov thresholds, universal sub-2 irrationality, sharp d=5 positivity, Hausdorff-dimension phase transitions, and exponential-numerator sharpness for weighted Erdos-Graham series (Barreto et al., Bull. Lond. Math. Soc. 58(8) 2026, Section 5) |
| [`wheel-clique-ramsey/`](./wheel-clique-ramsey) | 6 | yes | `5a0164e518` | Refutation of Zhang-Chen Conjecture 1 on wheel-clique Ramsey numbers R(W_5, K_n) and R(W_7, K_n) with explicit Asymmetric LLL thresholds |
| [`wupho-and-partition-posets/`](./wupho-and-partition-posets) | 6 | yes | `f0160f3fef` | Wupho poset realizability and negative h-vectors of C-shellable partition posets (Branden-Maia Leite, Adv. Math. 487 (2026), Problems 5.22 & 9.2) |
| [`zerosum-mod-n2-rank3-caps/`](./zerosum-mod-n2-rank3-caps) | 6 | yes | `47a928c9cf` | Exact rank-three zero-sum constants modulo n^2, prime-modulus EGZ separation, affine caps breaking Nill's polytope ceiling, and coprime constants |

## Quick Integrity Check

```bash
# Verify SHA-256 checksums across every module containing CHECKSUMS.sha256
for f in */CHECKSUMS.sha256; do (cd "$(dirname "$f")" && sha256sum -c --strict CHECKSUMS.sha256 >/dev/null && echo "OK: $(dirname "$f")") || exit 1; done
```

## License

MIT — see [`LICENSE`](./LICENSE) and each module's directory.
