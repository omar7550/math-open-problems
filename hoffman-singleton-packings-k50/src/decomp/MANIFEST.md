# Manifest of decomposition-analysis programs (`src/decomp/`)

This directory holds the programs used for the 7-copy decomposition analysis (Theorem A, the `Aut(HoSi)` census underlying Lemma B, the order-5 subgroup classification, SAT instance generation and decoding, simulated annealing for type T7, and the 84 delete-1 SAT refutations).

| file | bytes | sha256 | purpose |
|---|---:|---|---|
| `aut_census.py` | 5431 | `75883a64af6659432d7a5f188abf0666e389f35b852e716d2304b0e7daeebaf8` | Exact census of all 252,000 automorphisms of HoSi |
| `decode.py` | 1573 | `2ca00d99e531a45d9036a39c2692b59441da6a48d2b0e666b2ef86eb67d2938b` | Decode a SAT model into a `.sol` packing file |
| `enum_copies.py` | 3758 | `4e67b2432f749ee2d18509e98efc6688f82c9249c05dadfc847eae6a908f917e` | Repeated single-colour SAT enumeration of HoSi subgraphs |
| `lns2_one.sh` | 385 | `3defb10fef88ce81a0694ad6f40e343552a0a9910578ddd607620d9ed3450c74` | Run one delete-1 / refit-2 SAT instance with `kissat` |
| `lns3_one.sh` | 650 | `616113e30fad754326e079f20033cc6d7b87ba38863200b97fdb2997bd0b7ccd` | Run one delete-2 / refit-3 SAT instance (with `mu` clauses) |
| `mkcnf.py` | 8218 | `beff94537078564ad480d61446d04260b201cb94b991465dbb67ffb96e6abbf2` | Generate DIMACS CNF and variable map from a JSON spec |
| `order5.py` | 3245 | `415c0074423ef2e247a9f717f4656531f3838476850ebec97137a1c2a4c98303` | Classify the 3,906 order-5 subgroups of `Aut(HoSi)` into 3 conjugacy classes |
| `prongs.py` | 4739 | `b44e84258dca2e12603fc2260c7cd0ee644c274317c7de52d3e9c30c68454f7a` | Build JSON specs for T7, order-5 symmetry classes, controls, and delete-1/2 |
| `runbg.sh` | 237 | `ac5792f13b389307e60bf9d07e0f83b5415eeee5a01d95c784e60f1eecd9066b` | Background-job helper script |
| `z7assign_anneal.c` | 5419 | `d9476610ee23a4b2d8b26ec800485a185d31e681ea731396c133ee1ecdf1efc1` | Simulated annealing over `Z_7`-orbit colourings for type T7 |
| `z7pattern.c` | 6335 | `f9c39f717b8bb3086281acdc90f1b48001b4fb5923aec8bcba001ffaa3dfa88d` | Depth-first search proving Theorem A (order-7 quotient equations) |
| `z7pattern_check.py` | 3358 | `ff248e47d83a4ae307c1747ba5cf5e5f0a230ff56b86d8262fe7d2e1108645ce` | Separate NumPy meet-in-the-middle check of Theorem A (without heptagon conditions) |
| `zeta_check.py` | 1515 | `79ca2aaee64d389cfa360d485f4376e7e98e784345d74598ebe9dbbc8e372264` | Checks that `zeta` maps `H_0` to `H_0` and conjugates `alpha` to `alpha^3` with multiplier 3 on every row |

## Shared files from `src/packings/`

Four programs from [`src/packings/`](../packings/) are shared with the decomposition scripts:

| file | sha256 |
|---|---|
| `hs_common.py` | `eb6a2ea8332975c9885c4643f95b2bc1f72cdb2c7b5c5174dd7502034411622d` |
| `verify.py` | `d6bba4ac7eb9a11e78d6c4d64c1882aed2919d9762adb54bea015f7d6384abb3` |
| `mk_general.py` | `1c7ec86ec9faf0062aa5528fe9bfd77974cec8d9d0519e12e9f57be379abe763` |
| `hs_anneal.c` | `79d3bfcf1431ddb2516f4dd0607aa997e316f811dd0abf19c0f1e0463282fe26` |

`aut_census.py`, `order5.py`, and `enum_copies.py` import `hs_common` from their own directory, and the reproduction commands call `verify.py`, `mk_general.py`, and `hs_anneal.c`. When running in a fresh working directory `WORK/src/`, copy both `src/decomp/*` and the four files above into `WORK/src/`.

For running the 84 delete-1 instances with CaDiCaL, the CaDiCaL variant of `lns2_one.sh` is obtained by:

```bash
sed -e 's/-q --time=120/-q -t 120/' -e 's/sat_\$s/cad_$s/g' lns2_one.sh > lns2_one_cadical.sh
```

## Rebuilding the 14 six-packing representatives (`P00`–`P13`)

The 14 six-packing representatives tested in the delete-1 SAT check are rebuilt from [`out/z7_extend2_classes.txt`](../../out/z7_extend2_classes.txt) using `mk_general.py` and verified with `verify.py` inside a scratch working directory `WORK/` containing `WORK/out/hosi_z7.edges` and an empty `WORK/packs/` directory:

```python
import re, subprocess
n = 0
for line in open("out/z7_extend2_classes.txt"):
    m = re.search(
        r"C3=(\d+) C4=(\d+).*beta: m=(\d) s=(\d+) t=(\d+) \| "
        r"extra: m=(\d) s=(\d+) t=(\d+) \| extra: m=(\d) s=(\d+) t=(\d+) \| "
        r"extra: m=(\d) s=(\d+) t=(\d+)",
        line,
    )
    if not m:
        continue
    g = m.groups()
    name = "P%02d_c3_%s_c4_%s" % (n, g[0], g[1])
    n += 1
    args = [
        "python3", "-O", "src/mk_general.py", "out/hosi_z7.edges", "packs/%s.sol" % name,
        "chain:%s:%s:%s:3" % (g[2], g[3], g[4]),
    ] + ["copy:%s:%s:%s" % (g[5 + 3 * i], g[6 + 3 * i], g[7 + 3 * i]) for i in range(3)]
    subprocess.run(args, capture_output=True, text=True, check=True)
    v = subprocess.run(["python3", "-O", "src/verify.py", "packs/%s.sol" % name], capture_output=True, text=True, check=True)
    print(name, "|", v.stdout.strip().splitlines()[-1][:60])
print("packings built:", n)
```

The `mu` variant of a JSON spec (`ctl3mu.json`, and the `*_mu.json` files inside `lns3_one.sh`) is the same JSON object with `"mu": true` added.
