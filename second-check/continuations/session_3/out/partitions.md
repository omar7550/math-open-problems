# Partition files

All checks pass: True

## P1 exact partition by truth table

| file | cubes | split variables | assignments | each assignment satisfies exactly one cube |
|---|---:|---|---:|---|
| `h1_1_3_8_n26_audit_cnc_meta.json` | 16 | [147, 165, 493, 518, 782, 783] | 64 | True |
| `h1_1_3_8_n26_audit_cnc_refined_meta.json` | 22 | [147, 165, 182, 493, 518, 543, 782, 783, 784] | 512 | True |
| `h1_1_5_6_n28_audit_cnc_meta.json` | 16 | [116, 138, 504, 531, 869, 870] | 64 | True |
| `h1_6_7_4_n39_audit_cnc_meta.json` | 16 | [101, 136, 845, 883, 1808, 1809] | 64 | True |
| `h2_3_7_4_n30_bundle_cnc_meta.json` | 16 | [22, 50, 457, 486, 1074, 1075] | 64 | True |
| `h2_5_7_4_n36_bundle_cnc_meta.json` | 16 | [26, 60, 656, 691, 1541, 1542] | 64 | True |
| `h2_5_7_4_n36_bundle_cnc_refined2_meta.json` | 22 | [26, 60, 99, 131, 656, 691, 732, 767, 1541, 1542, 1753, 1754] | 4096 | True |
| `h2_5_7_4_n36_bundle_cnc_refined_meta.json` | 19 | [26, 60, 99, 656, 691, 732, 1541, 1542, 1753] | 512 | True |

## P2 refined files

| file | parent | cubes parent -> refined | cubes split (index: sub-cubes) | list is the parent's with blocks | each block is a partition of its cube | same base formula |
|---|---|---|---|---|---|---|
| `h1_1_3_8_n26_audit_cnc_refined_meta.json` | `h1_1_3_8_n26_audit_cnc_meta.json` | 16 -> 22 | {'14': 4, '15': 4} | True | True | True |
| `h2_5_7_4_n36_bundle_cnc_refined2_meta.json` | `h2_5_7_4_n36_bundle_cnc_refined_meta.json` | 19 -> 22 | {'7': 4} | True | True | True |
| `h2_5_7_4_n36_bundle_cnc_refined_meta.json` | `h2_5_7_4_n36_bundle_cnc_meta.json` | 16 -> 19 | {'7': 4} | True | True | True |

## P3 prepared files

- `h2_3_7_4_n30_bundle_cnc_meta.json` = `src/prebuilt_3_7_4_n30_bundle_cnc_meta.json` = earlier `g3_3_7_4_n30_bundle_cnc_meta.json`: True
- `h2_5_7_4_n36_bundle_cnc_meta.json` = `src/prebuilt_5_7_4_n36_bundle_cnc_meta.json` = earlier `g3_5_7_4_n36_bundle_cnc_meta.json`: True

## P4 cube records

77 cube records; cube of the record equal to the cube of the partition file at the index of the tag: 77; not equal: []

## P5 status per partition (a cube counts once)

| partition | instance | encoder | file | cubes | settled | open cubes (records that ran them) |
|---|---|---|---|---:|---:|---|
| `h1_1_3_8_n26_audit_cnc` | (1,3,8) n=26 | `mc_encoder_walk.py` | `h1_1_3_8_n26_audit_cnc_meta.json` | 16 | 14 | {"14": ["h1_1_3_8_n26_audit_cnc_c14_r2"], "15": ["h1_1_3_8_n26_audit_cnc_c15_r2"]} |
| `h1_1_3_8_n26_audit_cnc` | (1,3,8) n=26 | `mc_encoder_walk.py` | `h1_1_3_8_n26_audit_cnc_refined_meta.json` | 22 | 17 | {"17": ["h1_1_3_8_n26_audit_cnc_c14_s3"], "18": ["h1_1_3_8_n26_audit_cnc_c15_s0"], "19": ["h1_1_3_8_n26_audit_cnc_c15_s1"], "20": [], "21": []} |
| `h1_1_5_6_n28_audit_cnc` | (1,5,6) n=28 | `mc_encoder_walk.py` | `h1_1_5_6_n28_audit_cnc_meta.json` | 16 | 7 | {"5": ["h1_1_5_6_n28_audit_cnc_c05"], "7": ["h1_1_5_6_n28_audit_cnc_c07"], "9": ["h1_1_5_6_n28_audit_cnc_c09"], "10": [], "11": [], "12": [], "13": [], "14": [], "15": []} |
| `h1_6_7_4_n39_audit_cnc` | (6,7,4) n=39 | `mc_encoder_plus.py` | `h1_6_7_4_n39_audit_cnc_meta.json` | 16 | 0 | {"0": ["h1_6_7_4_n39_audit_cnc_c00"], "1": ["h1_6_7_4_n39_audit_cnc_c01"], "2": ["h1_6_7_4_n39_audit_cnc_c02"], "3": ["h1_6_7_4_n39_audit_cnc_c03"], "4": ["h1_6_7_4_n39_audit_cnc_c04"], "5": ["h1_6_7_4_n39_audit_cnc_c05"], "6": [], "7": [], "8": [], "9": [], "10": [], "11": [], "12": [], "13": [], "14": [], "15": []} |
| `h2_3_7_4_n30_bundle_cnc` | (3,7,4) n=30 | `encoder.py` | `h2_3_7_4_n30_bundle_cnc_meta.json` | 16 | 16 | none |
| `h2_5_7_4_n36_bundle_cnc` | (5,7,4) n=36 | `encoder.py` | `h2_5_7_4_n36_bundle_cnc_meta.json` | 16 | 15 | {"7": ["h2_5_7_4_n36_bundle_cnc_c07"]} |
| `h2_5_7_4_n36_bundle_cnc` | (5,7,4) n=36 | `encoder.py` | `h2_5_7_4_n36_bundle_cnc_refined_meta.json` | 19 | 18 | {"7": ["h2_5_7_4_n36_bundle_cnc_c07_s0"]} |
| `h2_5_7_4_n36_bundle_cnc` | (5,7,4) n=36 | `encoder.py` | `h2_5_7_4_n36_bundle_cnc_refined2_meta.json` | 22 | 18 | {"7": ["h2_5_7_4_n36_bundle_cnc_c07_s0_t0"], "8": [], "9": [], "10": []} |
