# Format of `.sol` packing files

Each file in `packings/` encodes a packing of $k$ pairwise edge-disjoint copies of the Hoffman–Singleton graph on the vertex set $\{0, 1, \dots, 49\}$ of $K_{50}$ in plain ASCII text:

- Blank lines and lines beginning with `#` are comments (they note the generating normaliser elements).
- The header line contains a single integer $k$ (here $k = 6$), the number of copies in the packing.
- Each of the next $k$ non-comment lines describes one copy as 350 space-separated integers `u_1 v_1 u_2 v_2 ... u_175 v_175`, giving its 175 undirected edges $\{u_j, v_j\}$ with $0 \le u_j, v_j \le 49$ and $u_j \ne v_j$.

## Archived packings

All seven archived packings consist of 6 pairwise edge-disjoint Hoffman–Singleton copies (covering $6 \times 175 = 1{,}050$ edges of $K_{50}$), all invariant under the common order-7 automorphism $\alpha : (r, x) \mapsto (r, x+1 \bmod 7)$ on vertices $7r + x$ ($r, x \in \mathbb{Z}_7$) with $\alpha(49) = 49$. In every case the leftover graph $K_{50} \setminus \bigcup_{i=0}^{5} G_i$ is 7-regular on 50 vertices (175 edges) and contains triangles, so none of these packings extends to 7 copies.

| File | Construction | Leftover triangles / 4-cycles | Leftover components | Notes |
|---|---|---:|---|---|
| `packing6_A.sol` | Cyclic chain $\beta^k(H_0)$, $k = 0, \dots, 5$ | 84 / 357 | 42 + 8 ($K_8$) | Certified in Lean ([`lean/HoffmanSingletonPacking.lean`](../lean/HoffmanSingletonPacking.lean)) |
| `packing6_B.sol` | Cyclic chain $\beta^k(H_0)$, $k = 0, \dots, 5$ | 56 / 567 | 42 + 8 ($K_8$) | |
| `packing6_C.sol` | Cyclic chain $\beta^k(H_0)$, $k = 0, \dots, 5$ | 98 / 651 | 42 + 8 ($K_8$) | |
| `packing6_D.sol` | Cyclic chain $\beta^k(H_0)$, $k = 0, \dots, 5$ | 56 / 525 | 42 + 8 ($K_8$) | |
| `packing6_E.sol` | 3-chain + 3 extra copies | 21 / 168 | 50 (connected) | Class `P00` in [`out/z7_extend2_classes.txt`](../out/z7_extend2_classes.txt) |
| `packing6_F.sol` | 3-chain + 3 extra copies | 63 / 126 | 50 (connected) | Class `P08` in [`out/z7_extend2_classes.txt`](../out/z7_extend2_classes.txt) |
| `packing6_G.sol` | 3-chain + 3 extra copies | 105 / 336 | 42 + 8 ($K_8$) | Class `P13` in [`out/z7_extend2_classes.txt`](../out/z7_extend2_classes.txt) |

The remaining 7 non-isomorphic leftover classes (out of the 14 found by extending 3-chains) are specified by their normaliser elements in [`out/z7_extend2_classes.txt`](../out/z7_extend2_classes.txt) and can be rebuilt with [`src/packings/mk_general.py`](../src/packings/mk_general.py).
