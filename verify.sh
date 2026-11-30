#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

export PYTHONDONTWRITEBYTECODE=1

TMPDIR_WORK="$(mktemp -d)"
trap 'rm -rf "$TMPDIR_WORK"' EXIT

echo "=== Mixed Cages (Small Cases): Verification ==="
echo "Python: $(python3 --version)"
echo

echo "[1/4] Checking SHA-256 checksums (CHECKSUMS.sha256)..."
sha256sum -c --quiet CHECKSUMS.sha256
NUM_FILES="$(wc -l < CHECKSUMS.sha256)"
echo "  PASS: all ${NUM_FILES} files match CHECKSUMS.sha256."
( cd second-check && sha256sum -c --quiet out/own_encoder_hash_before_reading_bundle.txt )
echo "  PASS: second-check/src/mc_encoder.py and mc_graph.py match recorded pre-read SHA-256 hashes."
echo

echo "[2/4] Verifying all 6 graph certificates and all 24 graphs on 24 vertices with both bundled verifiers and second-check verifier..."
python3 -B src/verify_all_certs.py
python3 -B - <<'PY'
import json
from pathlib import Path
import sys
sys.path.insert(0, "second-check/src")
import mc_graph as mg

certs = Path("certs")
singles = [
    ("mixed_2_3_5_n24_circulant.json", 2, 3, 5),
    ("mixed_2_3_5_n24_witness1.json", 2, 3, 5),
    ("mixed_2_3_5_n24_witness2.json", 2, 3, 5),
    ("mixed_2_3_5_n25.json", 2, 3, 5),
    ("mixed_1_6_5_n26.json", 1, 6, 5),
    ("mixed_2_3_6_n30.json", 2, 3, 6),
]
for name, r, z, g in singles:
    G = json.loads((certs / name).read_text(encoding="utf-8"))
    ok, msg = mg.check(G, r, z, g)
    assert ok, f"second-check verifier failed on {name}: {msg}"

col = json.loads((certs / "mixed_2_3_5_n24_found24.json").read_text(encoding="utf-8"))
assert len(col["graphs"]) == 24
for idx, G in enumerate(col["graphs"]):
    ok, msg = mg.check(G, 2, 3, 5)
    assert ok, f"second-check verifier failed on found24[{idx}]: {msg}"

print("  PASS: second-check/src/mc_graph.py verified all 6 single-graph certificates and all 24 collection graphs.")
PY
echo

echo "[3/4] Regenerating the Z_24 circulant and 25-vertex (2,3,5)-graph into temporary directory and verifying..."
python3 -B src/construct_24_circulant.py --out "$TMPDIR_WORK/c24.json"
python3 -B src/verifier.py "$TMPDIR_WORK/c24.json" --r 2 --z 3 --g 5
python3 -B src/verify_witness_bruteforce.py "$TMPDIR_WORK/c24.json" --r 2 --z 3 --g 5
python3 -B src/construct_25.py --z 3 --out "$TMPDIR_WORK/g25.json"
python3 -B src/verifier.py "$TMPDIR_WORK/g25.json" --r 2 --z 3 --g 5
python3 -B src/verify_witness_bruteforce.py "$TMPDIR_WORK/g25.json" --r 2 --z 3 --g 5
python3 -B - "$TMPDIR_WORK" <<'PY'
import json
from pathlib import Path
import sys

td = Path(sys.argv[1])
for gen_name, cert_name in [
    ("c24.json", "certs/mixed_2_3_5_n24_circulant.json"),
    ("g25.json", "certs/mixed_2_3_5_n25.json"),
]:
    a = json.loads((td / gen_name).read_text(encoding="utf-8"))
    b = json.loads(Path(cert_name).read_text(encoding="utf-8"))
    assert a["n"] == b["n"] and a["r"] == b["r"] and a["z"] == b["z"] and a["g"] == b["g"]
    assert a["edges"] == b["edges"] and a["arcs"] == b["arcs"]
print("  PASS: regenerated graphs match stored certificates identically.")
PY
echo

echo "[4/4] Checking the four-line girth-5 proof ingredients for C_24(+/-4; 1, 9, 17) and proof manifest consistency..."
python3 -B - <<'PY'
import itertools, json
from pathlib import Path

# 1. Circulant girth-5 proof ingredients on Z_24
n = 24
edge_jumps = {4, 20}
out_jumps = {1, 9, 17}
in_jumps = {(-d) % n for d in out_jumps}

# Disjointness via mod-4 residues
assert {d % 4 for d in edge_jumps} == {0}
assert {d % 4 for d in out_jumps} == {1}
assert {d % 4 for d in in_jumps} == {3}
assert edge_jumps.isdisjoint(out_jumps) and edge_jumps.isdisjoint(in_jumps) and out_jumps.isdisjoint(in_jumps)

# Subgraph of +/-4 edges consists of 4 disjoint 6-cycles (girth 6)
visited = set()
comp_sizes = []
for start in range(n):
    if start in visited:
        continue
    cur = start
    size = 0
    while cur not in visited:
        visited.add(cur)
        cur = (cur + 4) % n
        size += 1
    comp_sizes.append(size)
assert comp_sizes == [6, 6, 6, 6], f"Unexpected +/-4 component sizes: {comp_sizes}"

# Mod-8 obstruction for 4-cycles using 4 arcs and 0 edges
assert all(d % 8 == 1 for d in out_jumps)
for tup in itertools.product(out_jumps, repeat=4):
    s = sum(tup)
    assert s % 8 == 4 and s % n != 0

# Explicit 5-cycle witness: 0 -> 1 -> 2 -> 3 -> 4 - 0
cyc = [0, 1, 2, 3, 4]
assert len(set(cyc)) == 5
for i in range(4):
    assert (cyc[i + 1] - cyc[i]) % n in out_jumps
assert (cyc[0] - cyc[4]) % n in edge_jumps

# 2. Check proof_manifest.json matches out/*.json and all UNSAT runs are drat_verified
manifest = json.loads(Path("certs/proof_manifest.json").read_text(encoding="utf-8"))
runs = manifest["runs"]
assert len(runs) == 44
unsat_count = 0
for rec in runs:
    raw = json.loads(Path(rec["log_file"]).read_text(encoding="utf-8"))
    if rec["kind"] == "decision":
        assert raw["status"] == rec["status"]
        assert raw.get("cnf_sha256") == rec.get("cnf_sha256")
        if rec["status"] == "UNSAT":
            assert rec["drat_verified"] is True and raw["drat_verified"] is True
            assert raw["proof_sha256"] == rec["proof_sha256"]
            assert raw["proof_bytes"] == rec["proof_bytes"]
            unsat_count += 1
print(f"  PASS: circulant mod-4/mod-8 girth-5 proof ingredients verified (81/81 4-arc sums == 4 mod 8; 4 disjoint C_6 fibers; 5-cycle 0->1->2->3->4-0).")
print(f"  PASS: certs/proof_manifest.json matches all 44 logs in out/ ({unsat_count} UNSAT runs, all drat_verified=true).")
PY
echo

echo "=== ALL REQUIRED CHECKS PASSED ==="
echo
echo "Optional solver/DRAT replay commands (not run here; require kissat 4.0.4, cadical 3.1.0,"
echo "and drat-trim commit 2e3b2dc0ecf938addbd779d42877b6ed69d9a985 on PATH; proof SHA-256 hashes"
echo "reproduce with kissat 4.0.4, while other solver versions generally produce different valid DRAT proofs):"
echo
python3 -B - <<'PY'
import json
from pathlib import Path

m = json.loads(Path("certs/proof_manifest.json").read_text(encoding="utf-8"))
by_log = {r["log_file"]: r for r in m["runs"]}

cases = [
    ("out/s_165_n24.json",
     "(1,6,5) n=24 UNSAT [Option set A: eb, lex_max, rev, tot] (~0.6s solve + ~0.5s drat-trim, 3.2 MB proof)",
     'python3 src/solve_and_enum.py --n 24 --r 1 --z 6 --g 5 --use-reversal --card-method tot --solver kissat --drat-trim drat-trim --work-dir "$TMPD/s165_a" --out-json "$TMPD/s165_a.json"'),
    ("out/s_165_n24_encB_star.json",
     "(1,6,5) n=24 UNSAT [Option set B: vertex_star, lex_max, no-rev, seq] (~1.8s solve + ~0.8s drat-trim, 13.9 MB proof)",
     'python3 src/solve_and_enum.py --n 24 --r 1 --z 6 --g 5 --root-mode vertex_star --card-method seq --solver kissat --drat-trim drat-trim --work-dir "$TMPD/s165_b" --out-json "$TMPD/s165_b.json"'),
    ("out/s_165_n24_encC.json",
     "(1,6,5) n=24 UNSAT [Option set C: eb, lex_min, rev_row_major, no-rev, seq] (~2.6s solve + ~2.1s drat-trim, 14.4 MB proof)",
     'python3 src/solve_and_enum.py --n 24 --r 1 --z 6 --g 5 --sym-break lex_min --lex-pair-order rev_row_major --card-method seq --solver kissat --drat-trim drat-trim --work-dir "$TMPD/s165_c" --out-json "$TMPD/s165_c.json"'),
    ("out/s_236_n27.json",
     "(2,3,6) n=27 UNSAT [Option set A: eb, lex_max, rev, tot] (~2.9s solve + ~3.0s drat-trim, 16.1 MB proof)",
     'python3 src/solve_and_enum.py --n 27 --r 2 --z 3 --g 6 --use-reversal --card-method tot --solver kissat --drat-trim drat-trim --work-dir "$TMPD/s236_27" --out-json "$TMPD/s236_27.json"'),
    ("out/s_236_n28.json",
     "(2,3,6) n=28 UNSAT [Option set A: eb, lex_max, rev, tot] (~7.1s solve + ~8.9s drat-trim, 48.0 MB proof)",
     'python3 src/solve_and_enum.py --n 28 --r 2 --z 3 --g 6 --use-reversal --card-method tot --solver kissat --drat-trim drat-trim --work-dir "$TMPD/s236_28" --out-json "$TMPD/s236_28.json"'),
    ("out/s_236_n29.json",
     "(2,3,6) n=29 UNSAT [Option set A: eb, lex_max, rev, tot] (~83s solve + ~78s drat-trim, 487.7 MB proof)",
     'python3 src/solve_and_enum.py --n 29 --r 2 --z 3 --g 6 --use-reversal --card-method tot --solver kissat --drat-trim drat-trim --work-dir "$TMPD/s236_29" --out-json "$TMPD/s236_29.json"'),
    ("out/t_235_n23_kissat.json",
     "(2,3,5) n=23 UNSAT [Option set A: eb, lex_max, rev, tot] (~47s solve + ~42s drat-trim, 323.8 MB proof)",
     'python3 src/solve_and_enum.py --n 23 --r 2 --z 3 --g 5 --use-reversal --card-method tot --solver kissat --drat-trim drat-trim --work-dir "$TMPD/t235_23" --out-json "$TMPD/t235_23.json"'),
    ("out/t_235_n24_cadical_seq.json",
     "(2,3,5) n=24 SAT [eb, lex_max, rev, seq] (~14s solve with cadical 3.1.0)",
     'python3 src/solve_and_enum.py --n 24 --r 2 --z 3 --g 5 --use-reversal --card-method seq --solver cadical --work-dir "$TMPD/t235_24" --out-json "$TMPD/t235_24.json"'),
    ("out/s_236_n30.json",
     "(2,3,6) n=30 SAT [eb, lex_max, rev, tot] (~19s solve with cadical 3.1.0)",
     'python3 src/solve_and_enum.py --n 30 --r 2 --z 3 --g 6 --use-reversal --card-method tot --solver cadical --work-dir "$TMPD/s236_30" --out-json "$TMPD/s236_30.json"'),
]

print('TMPD="$(mktemp -d)"')
for log_file, desc, cmd in cases:
    r = by_log[log_file]
    print(f"# {desc}")
    print(f"#   expected cnf_sha256:   {r['cnf_sha256']}")
    if r["status"] == "UNSAT":
        print(f"#   expected proof_sha256: {r['proof_sha256']} ({r['proof_bytes']} bytes)")
    print(cmd)
print('rm -rf "$TMPD"')
print()
print("# Separately written second-check encoder (e.g. (1,6,5) n=24 tree-only tier T1, ~6s solve + ~4s drat-trim):")
sc_rows = {json.loads(l)["tag"]: json.loads(l) for l in Path("second-check/out/results_final.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()}
r1 = sc_rows["s165_24_T1"]
print(f"#   expected cnf_sha256:   {r1['cnf_sha256']}")
print(f"#   expected proof_sha256: {r1['proof_sha256']} ({r1['proof_bytes']} bytes)")
print('TMPD="$(mktemp -d)"')
print('python3 second-check/src/mc_encoder.py --n 24 --r 1 --z 6 --g 5 --root eb --lex "" --out "$TMPD/f.cnf" --map "$TMPD/map.json"')
print('kissat -q "$TMPD/f.cnf" "$TMPD/proof.drat"; drat-trim "$TMPD/f.cnf" "$TMPD/proof.drat"')
print('rm -rf "$TMPD"')
PY
