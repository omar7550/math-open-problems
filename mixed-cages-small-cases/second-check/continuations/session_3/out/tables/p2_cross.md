| parameters | order | clauses: reference, p2 | labelled graphs of `mc_encoder.py` found | valid | accepted by `mc_encoder_p2.py` | labelled graphs of `mc_encoder_p2.py` found | valid | accepted by `mc_encoder.py` | enumerations complete | verdict |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---|
| (3,1,5) | 24 | 150,875, 193,375 | 40 (sample) | 40 | 40 | 40 (sample) | 40 | 40 | no | pass |
| (3,1,6) | 30 | 3,755,988, 392,274 | 3 (all there are) | 3 | 3 | 3 (all there are) | 3 | 3 | yes, and the two sets are identical | pass |
| (2,2,6) | 27 | 2,165,380, 281,806 | 1 (then a solver call reached its 600 s limit) | 1 | 1 | 0 (then a solver call reached its 600 s limit) | 0 | 0 | no | pass as far as it goes: one direction has no graph to test |
