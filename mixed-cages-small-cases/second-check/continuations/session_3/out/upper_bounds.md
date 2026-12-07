# Upper-bound graphs

## (3,7,4) on 32 vertices: the certificate

- file `../table-entries/certs/cayley_3_7_4_n32.json`, SHA-256 `bc91147b14b6b964cea4a729db3dc89b6b838a8b9df24846d3a92290cdec365b`, equal to the manifest of that bundle: True
- Cayley(Z32; SE=[7, 16, 25], SA=[3, 5, 12, 19, 21, 28, 30]); 48 edges, 224 arcs; the file equals the circulant rebuilt from the jumps (edges [7, 16, 25], arcs [3, 5, 12, 19, 21, 28, 30]): True
- mc_graph.check: True (ok: n=32, (3,7)-regular, girth 4)
- p2lib.own_check: True (ok n=32 (3,7)-regular girth 4)
- verifier.py: True (PASS: {"edge_degrees": [3], "girth": 4, "in_degrees": [7], "n": 32, "num_arcs": 224, "num_edges": 48, "out_degrees": [7], "witness_cycle": [0, 3, 1, 4]})
- verify_witness_bruteforce.py: True (BRUTEFORCE PASS: cayley_3_7_4_n32.json is a valid (3,7,4)-mixed graph on n=32 vertices (edges=48, arcs=224, no cycles of length 3..3, 4-cycle witness=[0, 3, 1, )

## Graphs built here from published constructions

| file | construction | parameters | order | four routines | SHA-256 (12) |
|---|---|---|---:|---|---|
| `ub_3_7_4_n32_jjkp_sec2_cube.json` | JJKP Section 2 with the cube Q_3 (order 8 >= z = 7) | (3,7,4) | 32 | all pass | `3c2c294a0359` |
| `ub_3_7_4_n32_jjkp_sec2_moebius.json` | JJKP Section 2 with the Moebius ladder on 8 vertices | (3,7,4) | 32 | all pass | `dd23b30d5bf5` |
| `ub_4_6_4_n32_dp_thm22.json` | source paper, Theorem 2.2 (2r + 4z = 32) | (4,6,4) | 32 | all pass | `1ed414416644` |
| `ub_4_6_4_n32_adg22_k44.json` | arXiv:2009.13709, upper-bound theorem with K_{4,4} (4 * 8 = 32, z = 6 <= 8) | (4,6,4) | 32 | all pass | `50ca98a9df6f` |

## The five files of this bundle's `certs/`

| file | parameters, order | four routines | SHA-256 (12) | earlier file | byte-identical | same graph | same graph as the second audit's |
|---|---|---|---|---|---|---|---|
| `cayley_2_7_4_n28.json` | (2,7,4), 28 | all pass | `533b68de920f` | `../table-entries/certs/cayley_2_7_4_n28.json` (`533b68de920f`) | True | True | {"cert_2_7_4_n28_as_filed.json": true} |
| `witness_Mzg_1_3_8_n28.json` | (1,3,8), 28 | all pass | `ffd19c5b81c5` | `../followup/certs/witness_Mzg_1_3_8_n28.json` (`10c38bc5ff5c`) | False | True | {"ub_1_3_8_n28_M.json": true} |
| `witness_Mzg_1_5_6_n30.json` | (1,5,6), 30 | all pass | `5576aa8e77a5` | `../followup/certs/witness_Mzg_1_5_6_n30.json` (`17eb0d7f3721`) | False | True | {"ub_1_5_6_n30_M.json": true} |
| `witness_adg3_5_8_4_n40.json` | (5,8,4), 40 | all pass | `b7ec2a284ed4` | `../followup/certs/witness_adg3_5_8_4_n40.json` (`5c3f73a39fac`) | False | True | {"ub_5_8_4_n40_adg22.json": true} |
| `witness_jj25_6_7_4_n40.json` | (6,7,4), 40 | all pass | `3da1cc1b53dd` | `../followup/certs/witness_jj25_6_7_4_n40.json` (`42b48b042299`) | False | True | {"ub_6_7_4_n40_jj25.json": false, "ub_6_7_4_n40_dp_thm22.json": true} |
