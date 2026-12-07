#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

export PYTHONDONTWRITEBYTECODE=1

TMPDIR_WORK="$(mktemp -d)"
trap 'rm -rf "$TMPDIR_WORK"' EXIT

echo "=== Mixed Cages (Small Cases and Open Table Entries): Verification ==="
echo "Python: $(python3 --version)"
echo

echo "[1/8] Checking SHA-256 checksums and recorded encoder hashes..."
sha256sum -c --quiet CHECKSUMS.sha256
NUM_FILES="$(wc -l < CHECKSUMS.sha256)"
echo "  PASS: all ${NUM_FILES} files match CHECKSUMS.sha256."
( cd second-check && sha256sum -c --quiet out/own_encoder_hash_before_reading_bundle.txt )
echo "  PASS: second-check/src/mc_encoder.py and mc_graph.py match recorded pre-read SHA-256 hashes."
( cd second-check/table-entries/src && sha256sum -c --quiet ../out/mc_encoder_plus_hash.txt )
( cd second-check/table-entries/src && head -n 1 ../out/own_walk_encoder_hash_before_reading_bundle_r1.txt | sha256sum -c --quiet - )
echo "  PASS: second-check/table-entries/src/mc_encoder_plus.py and mc_encoder_walk.py match recorded SHA-256 hashes."
cmp -s src/encoder.py table-entries/src/encoder.py
for sdir in continuations/session_3 continuations/session_4 continuations/session_5_part2 continuations/session_5_part3 continuations/session_5_part4 continuations/session_5_part5 continuations/session_5_part6 continuations/session_5_part7 continuations/session_5_part8 continuations/session_5_part9 continuations/session_5_part10 continuations/session_5_part11 continuations/session_5_part12 continuations/session_5_part13; do
  cmp -s table-entries/src/encoder.py "$sdir/src/encoder.py"
  cmp -s table-entries/src/encoder_r1_high_g.py "$sdir/src/encoder_r1_high_g.py"
  cmp -s table-entries/src/verifier.py "$sdir/src/verifier.py"
  cmp -s table-entries/src/verify_witness_bruteforce.py "$sdir/src/verify_witness_bruteforce.py"
  cmp -s table-entries/src/canon.py "$sdir/src/canon.py"
  cmp -s table-entries/src/cnc.py "$sdir/src/cnc.py"
  cmp -s second-check/src/mc_encoder.py "$sdir/src/mc_encoder.py"
  cmp -s second-check/src/mc_graph.py "$sdir/src/mc_graph.py"
  cmp -s second-check/table-entries/src/mc_encoder_plus.py "$sdir/src/mc_encoder_plus.py"
  cmp -s second-check/table-entries/src/mc_encoder_walk.py "$sdir/src/mc_encoder_walk.py"
  cmp -s followup/src/mc_encoder_p2.py "$sdir/src/mc_encoder_p2.py"
done
echo "  PASS: all 11 baseline encoder/verifier files are byte-for-byte identical across root/table-entries/second-check/followup and all 14 continuation sessions."
echo

echo "[2/8] Verifying all 6 + 58 + 5 + 7 single-graph certificates and both 24-graph files with all three verifiers..."
python3 -B src/verify_all_certs.py
python3 -B table-entries/src/verify_all_certs.py --root-dir table-entries --ref-encoder src/encoder.py
python3 -B - <<'PY'
import json
from pathlib import Path
import sys

sys.path.insert(0, "second-check/src")
import mc_graph as mg

# Initial 6 single-graph certificates + 24-graph collection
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
    assert ok, f"second-check verifier failed on certs/{name}: {msg}"

col = json.loads((certs / "mixed_2_3_5_n24_found24.json").read_text(encoding="utf-8"))
assert len(col["graphs"]) == 24
for idx, G in enumerate(col["graphs"]):
    ok, msg = mg.check(G, 2, 3, 5)
    assert ok, f"second-check verifier failed on certs/mixed_2_3_5_n24_found24.json[{idx}]: {msg}"

# Table-entries 58 single-graph certificates + 24-graph exact collection
te_certs = Path("table-entries/certs")
te_singles = sorted(
    p for p in te_certs.glob("*.json")
    if not p.name.startswith("proof_manifest") and not p.name.startswith("enum_235_")
)
assert len(te_singles) == 58, f"Expected 58 single-graph certificates in table-entries/certs/, found {len(te_singles)}"
for p in te_singles:
    G = json.loads(p.read_text(encoding="utf-8"))
    ok, msg = mg.check(G, G["r"], G["z"], G["g"])
    assert ok, f"second-check verifier failed on table-entries/certs/{p.name}: {msg}"

te_col = json.loads((te_certs / "enum_235_24_exact24.json").read_text(encoding="utf-8"))
assert len(te_col["graphs"]) == 24
for idx, G in enumerate(te_col["graphs"]):
    ok, msg = mg.check(G, 2, 3, 5)
    assert ok, f"second-check verifier failed on table-entries/certs/enum_235_24_exact24.json[{idx}]: {msg}"

print(f"  PASS: second-check/src/mc_graph.py verified all 6 initial + 58 table-entries single-graph certificates and both 24-graph collections.")

# Follow-up: 5 graphs for published upper bounds
fu_certs = Path("followup/certs")
fu_singles = sorted(fu_certs.glob("*.json"))
assert [p.name for p in fu_singles] == [
    "witness_Mzg_1_3_8_n28.json", "witness_Mzg_1_5_6_n30.json", "witness_adg3_5_8_4_n40.json",
    "witness_jj25_11_6_4_n46.json", "witness_jj25_6_7_4_n40.json",
], [p.name for p in fu_singles]
for p in fu_singles:
    G = json.loads(p.read_text(encoding="utf-8"))
    assert G["n"] == int(p.stem.rsplit("_n", 1)[1])
    ok, msg = mg.check(G, G["r"], G["z"], G["g"])
    assert ok, f"second-check verifier failed on followup/certs/{p.name}: {msg}"
print("  PASS: second-check/src/mc_graph.py verified the 5 follow-up graphs in followup/certs/.")
PY
# The builder checks each graph with verifier.py and verify_witness_bruteforce.py before writing it.
python3 -B followup/src/build_upper_bound_graphs.py --certs-dir "$TMPDIR_WORK/fu_certs" > "$TMPDIR_WORK/fu_certs.log"
for f in followup/certs/*.json; do
  cmp -s "$f" "$TMPDIR_WORK/fu_certs/$(basename "$f")"
done
echo "  PASS: the 5 follow-up graphs were rebuilt, verified by both primary verifiers, and are byte-for-byte equal to followup/certs/."
python3 -B - <<'PY'
import json, subprocess, sys
from pathlib import Path

sys.path.insert(0, "table-entries/src")
sys.path.insert(0, "second-check/src")
from verifier import verify_mixed_graph
import mc_graph as mg

cont_certs = [
    ("continuations/session_3/certs/cayley_2_7_4_n28.json", 2, 7, 4, 28),
    ("continuations/session_3/certs/witness_Mzg_1_3_8_n28.json", 1, 3, 8, 28),
    ("continuations/session_3/certs/witness_Mzg_1_5_6_n30.json", 1, 5, 6, 30),
    ("continuations/session_3/certs/witness_adg3_5_8_4_n40.json", 5, 8, 4, 40),
    ("continuations/session_3/certs/witness_jj25_6_7_4_n40.json", 6, 7, 4, 40),
    ("continuations/session_4/certs/witness_jj25_5_7_4_n38.json", 5, 7, 4, 38),
    ("continuations/session_5_part6/certs/witness_4_6_4_n32.json", 4, 6, 4, 32),
]
for rel, r, z, g, n in cont_certs:
    G = json.loads(Path(rel).read_text(encoding="utf-8"))
    assert (G["n"], G["r"], G["z"], G["g"]) == (n, r, z, g), f"Metadata mismatch in {rel}"
    res1 = verify_mixed_graph(n, G["edges"], G["arcs"], r=r, z=z, g=g, exact_girth=True)
    assert res1["girth"] == g, f"verifier.py failed on {rel}"
    subprocess.run(
        [sys.executable, "-B", "table-entries/src/verify_witness_bruteforce.py", rel,
         "--r", str(r), "--z", str(z), "--g", str(g)],
        check=True, stdout=subprocess.DEVNULL,
    )
    ok3, msg3 = mg.check(G, r, z, g)
    assert ok3, f"mc_graph.py failed on {rel}: {msg3}"

w32 = Path("continuations/session_5_part6/certs/witness_4_6_4_n32.json").read_bytes()
for p in ("session_5_part3", "session_5_part4", "session_5_part5"):
    assert Path(f"continuations/{p}/certs/witness_4_6_4_n32.json").read_bytes() == w32
print("  PASS: all 7 continuation witness graphs (including (5,7,4) n=38 and (4,6,4) n=32) verified by all three verifiers (and (4,6,4) n=32 byte-identical across Parts 3-6).")
PY
echo

echo "[3/8] Regenerating the Z_24 circulant and 25-vertex (2,3,5)-graph, checking girth-5 proof ingredients and initial manifest..."
python3 -B src/construct_24_circulant.py --out "$TMPDIR_WORK/c24.json"
python3 -B src/verifier.py "$TMPDIR_WORK/c24.json" --r 2 --z 3 --g 5
python3 -B src/verify_witness_bruteforce.py "$TMPDIR_WORK/c24.json" --r 2 --z 3 --g 5
python3 -B src/construct_25.py --z 3 --out "$TMPDIR_WORK/g25.json"
python3 -B src/verifier.py "$TMPDIR_WORK/g25.json" --r 2 --z 3 --g 5
python3 -B src/verify_witness_bruteforce.py "$TMPDIR_WORK/g25.json" --r 2 --z 3 --g 5
python3 -B - "$TMPDIR_WORK" <<'PY'
import itertools, json, sys
from pathlib import Path

td = Path(sys.argv[1])
for gen_name, cert_name in [
    ("c24.json", "certs/mixed_2_3_5_n24_circulant.json"),
    ("g25.json", "certs/mixed_2_3_5_n25.json"),
]:
    a = json.loads((td / gen_name).read_text(encoding="utf-8"))
    b = json.loads(Path(cert_name).read_text(encoding="utf-8"))
    assert a["n"] == b["n"] and a["r"] == b["r"] and a["z"] == b["z"] and a["g"] == b["g"]
    assert a["edges"] == b["edges"] and a["arcs"] == b["arcs"]

# Circulant girth-5 proof ingredients on Z_24
n = 24
edge_jumps = {4, 20}
out_jumps = {1, 9, 17}
in_jumps = {(-d) % n for d in out_jumps}
assert {d % 4 for d in edge_jumps} == {0}
assert {d % 4 for d in out_jumps} == {1}
assert {d % 4 for d in in_jumps} == {3}
assert edge_jumps.isdisjoint(out_jumps) and edge_jumps.isdisjoint(in_jumps) and out_jumps.isdisjoint(in_jumps)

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

assert all(d % 8 == 1 for d in out_jumps)
for tup in itertools.product(out_jumps, repeat=4):
    s = sum(tup)
    assert s % 8 == 4 and s % n != 0

cyc = [0, 1, 2, 3, 4]
assert len(set(cyc)) == 5
for i in range(4):
    assert (cyc[i + 1] - cyc[i]) % n in out_jumps
assert (cyc[0] - cyc[4]) % n in edge_jumps

# Initial proof_manifest.json matches out/*.json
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

print("  PASS: regenerated Z_24 circulant and 25-vertex graph match stored certificates identically.")
print("  PASS: circulant mod-4/mod-8 girth-5 proof ingredients verified.")
print(f"  PASS: certs/proof_manifest.json matches all 44 logs in out/ ({unsat_count} UNSAT runs, all drat_verified=true).")
PY
echo

echo "[4/8] Checking table-entries proof manifests, follow-up results file, and regenerating 8 + 4 sample CNFs (no solver)..."
python3 -B - "$TMPDIR_WORK" <<'PY'
import hashlib, json, sys
from pathlib import Path

td = Path(sys.argv[1])
sys.path.insert(0, "table-entries/src")
from encoder import MixedCageEncoder
from encoder_r1_high_g import R1HighGEncoder
from enum_235_2factors import Fixed2FactorEncoder

DRAT_COMMIT = "2e3b2dc0ecf938addbd779d42877b6ed69d9a985"

def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""):
            h.update(ch)
    return h.hexdigest()

# 4a. table-entries/certs/proof_manifest.json
pm = json.loads(Path("table-entries/certs/proof_manifest.json").read_text(encoding="utf-8"))
assert pm["drat_trim_commit"] == DRAT_COMMIT
proofs = pm["proofs"]
assert len(proofs) == pm["total_verified_proofs"] == 318
cage_count = 0
tf_count = 0
for pr in proofs:
    for k in ("file", "r", "z", "g", "n", "encoder", "sym_break", "use_reversal", "card_method", "drat_verified", "cnf_sha256", "proof_sha256", "proof_bytes"):
        assert k in pr, f"Missing field {k} in proof_manifest.json entry"
    assert pr["drat_verified"] is True
    assert len(pr["cnf_sha256"]) == 64 and len(pr["proof_sha256"]) == 64
    assert pr["proof_bytes"] > 0
    if pr["encoder"] == "enum_235_2factors.py":
        tf_count += 1
    else:
        cage_count += 1
assert cage_count == 264 and tf_count == 54
print(f"  PASS: table-entries/certs/proof_manifest.json consistent (318 entries: {cage_count} cage + {tf_count} 2-factor, all drat_verified=true).")

# 4b. table-entries/certs/proof_manifest_gap_orders.json
gm = json.loads(Path("table-entries/certs/proof_manifest_gap_orders.json").read_text(encoding="utf-8"))
assert gm["drat_trim_commit"] == DRAT_COMMIT
gproofs = gm["proofs"]
assert len(gproofs) == gm["total_verified_proofs"] == 98
distinct_triples = {(p["r"], p["z"], p["g"]) for p in gproofs}
assert len(distinct_triples) == gm["distinct_triples"] == 41
for pr in gproofs:
    for k in ("r", "z", "g", "n", "theorem_6_3_plus_parity", "encoder", "root_mode", "sym_break", "use_reversal", "card_method", "status", "drat_verified", "cnf_sha256", "proof_bytes"):
        assert k in pr, f"Missing field {k} in proof_manifest_gap_orders.json entry"
    assert pr["status"] == "UNSAT" and pr["drat_verified"] is True
    assert len(pr["cnf_sha256"]) == 64 and pr["proof_bytes"] > 0
print(f"  PASS: table-entries/certs/proof_manifest_gap_orders.json consistent (98 gap orders across 41 triples, all drat_verified=true).")

# 4c. followup/results.jsonl
fu_lines = [json.loads(l) for l in Path("followup/results.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
assert len(fu_lines) == 24
fu_unsat = [x for x in fu_lines if x["result"] == "UNSAT"]
fu_unk = [x for x in fu_lines if x["result"] == "UNKNOWN"]
assert len(fu_unsat) == 15 and len(fu_unk) == 9
for rec in fu_lines:
    for k in ("tag", "goal", "instance", "encoder_family", "encoder_file", "encoder_sha256", "cnf_sha256", "variables", "clauses", "solver_version", "drat_trim_commit", "result", "drat_verified"):
        assert k in rec, f"Missing field {k} in followup/results.jsonl"
    assert rec["drat_trim_commit"] == DRAT_COMMIT
    assert len(rec["cnf_sha256"]) == 64
    assert (Path("followup/jobs") / rec["tag"] / "enc.log").exists()
    if rec["result"] == "UNSAT":
        assert rec["drat_verified"] is True
        assert rec["drat_verdict"] == "VERIFIED"
        assert rec["drat_verdict_lines"] == ["s VERIFIED"]
        assert rec["drat_formula_matches"] is True and rec["drat_proof_bytes_match"] is True
        assert len(rec["proof_sha256"]) == 64 and rec["proof_bytes"] > 0
        assert (Path("followup/jobs") / rec["tag"] / "drat.log").exists()
print(f"  PASS: followup/results.jsonl consistent (24 runs: {len(fu_unsat)} DRAT-verified UNSAT, {len(fu_unk)} UNKNOWN, all job logs present).")

# 4d. Fixed sample of 8 small instances: regenerate CNF and match manifest SHA-256
by_file = {p["file"]: p for p in proofs if p["encoder"] != "enum_235_2factors.py"}
sample_files = [
    "sat_3_4_4_n20.json",
    "encB_3_4_4_n20.json",
    "sat_1_5_5_n16.json",
    "r1_3_7_n22.json",
    "encB3_r1_3_7_n22.json",
    "encB_r1_4_7_n24.json",
]
matched = 0
for fn in sample_files:
    pr = by_file[fn]
    out_cnf = td / f"{fn}.cnf"
    if pr["encoder"] == "encoder.py":
        enc = MixedCageEncoder(
            n=pr["n"], r=pr["r"], z=pr["z"], g=pr["g"],
            root_mode=pr["root_mode"], sym_break=pr["sym_break"],
            use_reversal=pr["use_reversal"], card_method=pr["card_method"],
        )
    else:
        enc = R1HighGEncoder(
            n=pr["n"], z=pr["z"], g=pr["g"],
            sym_break=pr["sym_break"], use_reversal=pr["use_reversal"],
            card_method=pr["card_method"],
        )
    enc.cnf.write_dimacs(out_cnf)
    got = sha256_file(out_cnf)
    assert got == pr["cnf_sha256"], f"CNF SHA-256 mismatch on {fn}: {got} != {pr['cnf_sha256']}"
    matched += 1

# Sample 7: gap manifest (4,4,4) n=21
gpr = next(p for p in gproofs if (p["r"], p["z"], p["g"], p["n"]) == (4, 4, 4, 21))
out_cnf = td / "gap_444_21.cnf"
enc = MixedCageEncoder(
    n=gpr["n"], r=gpr["r"], z=gpr["z"], g=gpr["g"],
    root_mode=gpr["root_mode"], sym_break=gpr["sym_break"],
    use_reversal=gpr["use_reversal"], card_method=gpr["card_method"],
)
enc.cnf.write_dimacs(out_cnf)
got = sha256_file(out_cnf)
assert got == gpr["cnf_sha256"], f"CNF SHA-256 mismatch on gap (4,4,4)@21: {got} != {gpr['cnf_sha256']}"
matched += 1

# Sample 8: 2-factor encoder parts=[24] Option Set A
tfpr = next(p for p in proofs if p["encoder"] == "enum_235_2factors.py" and p.get("parts") == [24] and p["sym_break"] == "lex_max")
out_cnf = td / "tf_24.cnf"
enc = Fixed2FactorEncoder(
    parts=[24], z=3, sym_break=tfpr["sym_break"],
    use_reversal=tfpr["use_reversal"], card_method=tfpr["card_method"],
)
enc.cnf.write_dimacs(out_cnf)
got = sha256_file(out_cnf)
assert got == tfpr["cnf_sha256"], f"CNF SHA-256 mismatch on 2-factor [24]: {got} != {tfpr['cnf_sha256']}"
matched += 1

assert matched == 8
print(f"  PASS: regenerated CNFs for {matched}/8 sampled instances (encoder.py, encoder_r1_high_g.py, gap manifest, enum_235_2factors.py); all 8 SHA-256 hashes match manifests verbatim.")

# 4e. Follow-up records: regenerate (11,6,4) n=44 and (2,7,4) n=27 with both encoder families
# (in the job names, _bundle is the primary encoder family and _audit the separately written one)
import subprocess
fu_by_tag = {x["tag"]: x for x in fu_lines}
fu_matched = 0
for tag, (r, z, g, n) in {"g0_11_6_4_n44_bundle": (11, 6, 4, 44), "g3_2_7_4_n27_bundle": (2, 7, 4, 27)}.items():
    out_cnf = td / f"{tag}.cnf"
    enc = MixedCageEncoder(n=n, r=r, z=z, g=g, root_mode="eb", sym_break="lex_max", use_reversal=True, card_method="tot")
    enc.cnf.write_dimacs(out_cnf)
    got = sha256_file(out_cnf)
    assert got == fu_by_tag[tag]["cnf_sha256"], f"CNF SHA-256 mismatch on follow-up {tag}: {got}"
    fu_matched += 1
for tag, (r, z, g, n) in {"g0_11_6_4_n44_audit": (11, 6, 4, 44), "g3_2_7_4_n27_audit": (2, 7, 4, 27)}.items():
    out_cnf = td / f"{tag}.cnf"
    subprocess.run(
        [sys.executable, "-B", "second-check/table-entries/src/mc_encoder_plus.py",
         "--n", str(n), "--r", str(r), "--z", str(z), "--g", str(g), "--root", "eb", "--lex", "XT",
         "--out", str(out_cnf), "--map", str(td / f"{tag}.map.json")],
        check=True, stdout=subprocess.DEVNULL,
    )
    got = sha256_file(out_cnf)
    assert got == fu_by_tag[tag]["cnf_sha256"], f"CNF SHA-256 mismatch on follow-up {tag}: {got}"
    fu_matched += 1
assert fu_matched == 4
print("  PASS: regenerated CNFs for 4/4 sampled follow-up runs ((11,6,4) n=44 and (2,7,4) n=27, primary encoder and mc_encoder_plus.py); SHA-256 hashes match followup/results.jsonl.")
PY
echo

echo "[5/8] Checking continuation sessions (closed Boolean partitions, DRAT logs, and 11 regenerated CNFs; no solver)..."
python3 -B - "$TMPDIR_WORK" <<'PY'
import hashlib, json, subprocess, sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path

td = Path(sys.argv[1])
sys.path.insert(0, "table-entries/src")
from encoder import MixedCageEncoder

DRAT_COMMIT = "2e3b2dc0ecf938addbd779d42877b6ed69d9a985"

def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""):
            h.update(ch)
    return h.hexdigest()

def exact_partition(cubes):
    sets = []
    for c in cubes:
        assert len(c) > 0, "Empty cube"
        seen = set()
        for lit in c:
            assert isinstance(lit, int) and lit != 0
            v = abs(lit)
            assert v not in seen, f"Duplicate/contradictory variable {v} in cube {c}"
            seen.add(v)
        sets.append(frozenset(c))
    for left, right in combinations(sets, 2):
        if not any(-lit in right for lit in left):
            return False
    return sum((Fraction(1, 1 << len(c)) for c in sets), Fraction()) == 1

def check_refinement(parent_cubes, child_cubes, verify_both=True):
    if verify_both:
        assert exact_partition(parent_cubes) and exact_partition(child_cubes)
    p_sets = [frozenset(c) for c in parent_cubes]
    by_parent = {i: [] for i in range(len(p_sets))}
    for ch in child_cubes:
        cs = frozenset(ch)
        owners = [i for i, ps in enumerate(p_sets) if ps.issubset(cs)]
        assert len(owners) == 1, f"Child cube {ch} matches {len(owners)} parents"
        by_parent[owners[0]].append(cs - p_sets[owners[0]])
    for i, extras in by_parent.items():
        if extras == [frozenset()]:
            continue
        assert exact_partition([list(e) for e in extras]), f"Refinement of parent {i} is not exact"

def load_jsonl(path: Path):
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

def verify_drat_row(session_dir: Path, rec: dict):
    assert rec["result"] == "UNSAT" and rec["solver_rc"] == 20
    assert rec["drat_verified"] is True and rec["drat_verdict"] == "VERIFIED"
    assert rec["drat_verdict_lines"] == ["s VERIFIED"]
    assert rec["drat_formula_matches"] is True and rec["drat_proof_bytes_match"] is True
    assert rec["drat_trim_commit"] == DRAT_COMMIT
    if "drat_rc" in rec:
        assert rec["drat_rc"] == 0
    dlog = (session_dir / "out" / "jobs" / rec["tag"] / "drat.log").read_text(encoding="utf-8")
    assert dlog.count("s VERIFIED") == 1, f"Expected unique s VERIFIED in {session_dir}/out/jobs/{rec['tag']}/drat.log"

s3 = Path("continuations/session_3")
s4 = Path("continuations/session_4")
s5p2 = Path("continuations/session_5_part2")
s5p5 = Path("continuations/session_5_part5")
s5p6 = Path("continuations/session_5_part6")

r3 = load_jsonl(s3 / "out/results.jsonl")
r4 = load_jsonl(s4 / "out/results.jsonl")
r5p2 = load_jsonl(s5p2 / "out/results.jsonl")
r5p5 = load_jsonl(s5p5 / "out/results.jsonl")
r5p6 = load_jsonl(s5p6 / "out/results.jsonl")

assert len(r3) == 89 and len(r4) == 78 and len(r5p2) == 44 and len(r5p5) == 253 and len(r5p6) == 169
by3 = {x["tag"]: x for x in r3}
by4 = {x["tag"]: x for x in r4}
by5p2 = {x["tag"]: x for x in r5p2}

# 5a. Check standalone closed claims against on-disk drat.log
for sdir, rec in [
    (s3, by3["h1_5_8_4_n38_audit"]),
    (s3, by3["h2_4_6_4_n30_bundle"]),
    (s4, by4["j7_4_6_4_n30_second_replay"]),
    (s4, by4["j8_8_9_4_n50_primary_run"]),
    (s5p2, by5p2["p3_4_1_5_n32_primary_run"]),
]:
    verify_drat_row(sdir, rec)

# J1: 4 first orders in session_3 + 16 remaining orders in session_4
j1_s3 = [x for x in r3 if x["goal"] == "H4"]
j1_s4 = [x for x in r4 if x["goal"] == "J1"]
assert len(j1_s3) == 4 and len(j1_s4) == 16
for x in j1_s3:
    verify_drat_row(s3, x)
for x in j1_s4:
    verify_drat_row(s4, x)

# 5b. Exact Boolean partitions & 100% leaf coverage for all 4 closed CnC covers
# (i) (3,7,4) n=30 primary: 16 cubes in session_3
p_374_p = json.loads((s3 / "out/h2_3_7_4_n30_bundle_cnc_meta.json").read_text(encoding="utf-8"))
assert len(p_374_p["cubes"]) == 16 and exact_partition(p_374_p["cubes"])
s3_374_verified = {frozenset(x["cube"]): x for x in r3 if x["tag"].startswith("h2_3_7_4_n30_bundle_cnc_") and x["result"] == "UNSAT"}
assert len(s3_374_verified) == 16
for c in p_374_p["cubes"]:
    verify_drat_row(s3, s3_374_verified[frozenset(c)])

# (ii) (3,7,4) n=30 second: 7 cubes replayed in session_4
p_374_s = json.loads((s4 / "out/j5_3_7_4_n30_audit7_cnc_meta.json").read_text(encoding="utf-8"))
assert len(p_374_s["cubes"]) == 7 and exact_partition(p_374_s["cubes"])
s4_374_verified = {frozenset(x["cube"]): x for x in r4 if x["goal"] == "J5" and x["result"] == "UNSAT"}
assert len(s4_374_verified) == 7
for c in p_374_s["cubes"]:
    verify_drat_row(s4, s4_374_verified[frozenset(c)])

# (iii) (5,7,4) n=36 primary: 22 cubes across session_3 (18) + session_4 (4)
p_574_p = json.loads((s4 / "out/j2_5_7_4_n36_primary_cnc_meta.json").read_text(encoding="utf-8"))
assert len(p_574_p["cubes"]) == 22 and exact_partition(p_574_p["cubes"])
m_574 = {}
for sdir, rows in [(s3, r3), (s4, r4)]:
    for x in rows:
        if x["instance"] == {"r": 5, "z": 7, "g": 4, "n": 36} and x["encoder_file"] == "encoder.py" and x["result"] == "UNSAT" and x.get("drat_verified"):
            m_574[frozenset(x["cube"])] = (sdir, x)
for c in p_574_p["cubes"]:
    sdir, rec = m_574[frozenset(c)]
    verify_drat_row(sdir, rec)

# (iv) (4,1,5) n=32 second (mc_encoder_p2.py T3+): 124 cubes across session_5_part5 (43) + session_5_part6 (81) + 6 refinements
p2b_names = [
    "p2b_4_1_5_n32_second_cnc_meta.json",
    "p2b_4_1_5_n32_second_cnc_refined1_meta.json",
    "p2b_4_1_5_n32_second_cnc_refined2_meta.json",
    "p2b_4_1_5_n32_second_cnc_refined3_meta.json",
    "p2b_4_1_5_n32_second_cnc_refined4_meta.json",
    "p2b_4_1_5_n32_second_cnc_refined5_meta.json",
    "p2b_4_1_5_n32_second_cnc_refined6_meta.json",
]
p2b_metas = [json.loads((s5p6 / "out" / nm).read_text(encoding="utf-8")) for nm in p2b_names]
assert [len(m["cubes"]) for m in p2b_metas] == [16, 28, 37, 55, 94, 106, 124]
for a, b in zip(p2b_metas, p2b_metas[1:]):
    check_refinement(a["cubes"], b["cubes"])
m_p2b = {}
for sdir, rows in [(s5p5, r5p5), (s5p6, r5p6)]:
    for x in rows:
        if x["goal"] == "P2B" and x["result"] == "UNSAT" and x.get("drat_verified"):
            m_p2b[frozenset(x["cube"])] = (sdir, x)
p2b_bytes = 0
for c in p2b_metas[-1]["cubes"]:
    sdir, rec = m_p2b[frozenset(c)]
    verify_drat_row(sdir, rec)
    p2b_bytes += rec["proof_bytes"]
assert p2b_bytes == 10_840_157_536, f"Unexpected P2B proof bytes: {p2b_bytes}"

# (v) (1,3,8) n=26 second (mc_encoder_walk.py T3): 1,090 cubes across 10 sessions + 31 refinements
s5p7 = Path("continuations/session_5_part7")
s5p8 = Path("continuations/session_5_part8")
s5p9 = Path("continuations/session_5_part9")
s5p10 = Path("continuations/session_5_part10")
s5p11 = Path("continuations/session_5_part11")
s5p12 = Path("continuations/session_5_part12")
s5p13 = Path("continuations/session_5_part13")
p3_sessions = [
    (s3, r3),
    (s4, r4),
    (s5p2, r5p2),
    (s5p7, load_jsonl(s5p7 / "out/results.jsonl")),
    (s5p8, load_jsonl(s5p8 / "out/results.jsonl")),
    (s5p9, load_jsonl(s5p9 / "out/results.jsonl")),
    (s5p10, load_jsonl(s5p10 / "out/results.jsonl")),
    (s5p11, load_jsonl(s5p11 / "out/results.jsonl")),
    (s5p12, load_jsonl(s5p12 / "out/results.jsonl")),
    (s5p13, load_jsonl(s5p13 / "out/results.jsonl")),
]
p3_names = [
    "h1_1_3_8_n26_audit_cnc_meta.json",
    "h1_1_3_8_n26_audit_cnc_refined_meta.json",
    "j3_1_3_8_n26_second_cnc_refined_meta.json",
] + [f"j3_1_3_8_n26_second_cnc_refined{i}_meta.json" for i in range(2, 31)]
p3_metas = [json.loads((s5p13 / "out" / nm).read_text(encoding="utf-8")) for nm in p3_names]
assert len(p3_metas) == 32 and len(p3_metas[0]["cubes"]) == 16 and len(p3_metas[-1]["cubes"]) == 1090
assert exact_partition(p3_metas[0]["cubes"]), "Base 16-cube P3 partition failed exact_partition"
for a, b in zip(p3_metas, p3_metas[1:]):
    check_refinement(a["cubes"], b["cubes"], verify_both=False)
assert exact_partition(p3_metas[-1]["cubes"]), "Final 1,090-cube P3 partition failed exact_partition"
m_p3 = {}
for sdir, rows in p3_sessions:
    for x in rows:
        if (
            x.get("instance") == {"r": 1, "z": 3, "g": 8, "n": 26}
            and x.get("encoder_file") == "mc_encoder_walk.py"
            and x.get("result") == "UNSAT"
            and x.get("drat_verified") is True
            and x.get("drat_rc", 0) == 0
            and x.get("cube")
        ):
            m_p3[frozenset(x["cube"])] = (sdir, x)
p3_bytes = 0
for c in p3_metas[-1]["cubes"]:
    sdir, rec = m_p3[frozenset(c)]
    verify_drat_row(sdir, rec)
    p3_bytes += rec["proof_bytes"]
assert p3_bytes == 71_561_983_037, f"Unexpected P3 proof bytes: {p3_bytes}"
print("  PASS: all 5 closed continuation CnC partitions (16, 7, 22, 124 + 6-step chain, and 1,090 + 31-step chain) proved exact disjoint tautologies with 100% DRAT-verified leaf coverage, and all standalone closed claims verified against on-disk drat.log.")

# 5c. Regenerate 11 representative continuation CNFs (no solver) and match exact 64-hex SHA-256
reg_prim = [
    ("c3_374_30_p", 3, 7, 4, 30, p_374_p["base_cnf_sha256"]),
    ("c3_464_30_p", 4, 6, 4, 30, by3["h2_4_6_4_n30_bundle"]["cnf_sha256"]),
    ("c4_574_36_p", 5, 7, 4, 36, p_574_p["base_cnf_sha256"]),
    ("c4_894_50_p", 8, 9, 4, 50, by4["j8_8_9_4_n50_primary_run"]["cnf_sha256"]),
    ("c5_415_32_p", 4, 1, 5, 32, by5p2["p3_4_1_5_n32_primary_run"]["cnf_sha256"]),
]
for name, r, z, g, n, expected in reg_prim:
    out_cnf = td / f"{name}.cnf"
    enc = MixedCageEncoder(n=n, r=r, z=z, g=g, root_mode="eb", sym_break="lex_max", use_reversal=True, card_method="tot")
    enc.cnf.write_dimacs(out_cnf)
    got = sha256_file(out_cnf)
    assert got == expected, f"CNF SHA-256 mismatch on {name}: {got} != {expected}"

reg_sec = [
    ("c3_584_38_s", "second-check/table-entries/src/mc_encoder_plus.py", 5, 8, 4, 38, by3["h1_5_8_4_n38_audit"]["cnf_sha256"]),
    ("c3_374_30_s", "second-check/table-entries/src/mc_encoder_plus.py", 3, 7, 4, 30, p_374_s["base_cnf_sha256"]),
    ("c4_464_30_s", "second-check/table-entries/src/mc_encoder_plus.py", 4, 6, 4, 30, by4["j7_4_6_4_n30_second_replay"]["cnf_sha256"]),
    ("c4_346_44_p2", "continuations/session_5_part6/src/mc_encoder_p2.py", 3, 4, 6, 44, by4["j1_3_4_6_n44_third"]["cnf_sha256"]),
    ("c5_415_32_p2", "continuations/session_5_part6/src/mc_encoder_p2.py", 4, 1, 5, 32, p2b_metas[-1]["base_cnf_sha256"]),
    ("c5_138_26_w", "second-check/table-entries/src/mc_encoder_walk.py", 1, 3, 8, 26, p3_metas[-1]["base_cnf_sha256"]),
]
for name, script, r, z, g, n, expected in reg_sec:
    out_cnf = td / f"{name}.cnf"
    subprocess.run(
        [sys.executable, "-B", script, "--n", str(n), "--r", str(r), "--z", str(z), "--g", str(g),
         "--root", "eb", "--lex", "XT", "--out", str(out_cnf), "--map", str(td / f"{name}.map.json")],
        check=True, stdout=subprocess.DEVNULL,
    )
    got = sha256_file(out_cnf)
    assert got == expected, f"CNF SHA-256 mismatch on {name}: {got} != {expected}"
print("  PASS: regenerated 11/11 representative continuation CNFs (primary encoder.py, mc_encoder_plus.py, mc_encoder_p2.py, mc_encoder_walk.py); all 11 SHA-256 hashes match verbatim.")
PY
echo

echo "[6/8] Checking circulant families (Theorem 4.1 for m=1..6; Theorem 4.2 for 10 pairs (g,z))..."
python3 -B - <<'PY'
import math, sys
sys.path.insert(0, "table-entries/src")
sys.path.insert(0, "second-check/src")
from verifier import verify_mixed_graph
import mc_graph as mg

def build_circulant(n, su, sd):
    edges = set()
    arcs = []
    for u in range(n):
        for d in su:
            v = (u + d) % n
            if u < v:
                edges.add((u, v))
        for d in sd:
            v = (u + d) % n
            arcs.append((u, v))
    return sorted(edges), sorted(arcs)

# Theorem 4.1: m = 1..6
for m in range(1, 7):
    g = 2 * m + 1
    n = 3 * m * m + 3 * m + 1
    assert n == (3 * g * g + 1) // 4
    edges, arcs = build_circulant(n, [1, n - 1], [3 * m + 1, 3 * m + 2])
    res = verify_mixed_graph(n, edges, arcs, r=2, z=2, g=g, exact_girth=True)
    assert res["girth"] == g
    ok, msg = mg.check({"n": n, "edges": edges, "arcs": arcs}, 2, 2, g)
    assert ok, f"Theorem 4.1 m={m} failed mc_graph: {msg}"
print("  PASS: Theorem 4.1 verified for m = 1..6 (g = 3,5,7,9,11,13; n = 7,19,37,61,91,127) by both verifiers.")

# Theorem 4.2: 10 pairs (g, z)
pairs = [(4, 1), (4, 2), (5, 2), (5, 3), (6, 2), (6, 3), (7, 3), (7, 4), (8, 4), (9, 3)]
for g, z in pairs:
    hp = max(2 * math.ceil(g / 2), 2 * z)
    n = (g - 1) * hp
    su = [g - 1, n - (g - 1)]
    sd = [1 + 2 * (g - 1) * j for j in range(z)]
    edges, arcs = build_circulant(n, su, sd)
    res = verify_mixed_graph(n, edges, arcs, r=2, z=z, g=g, exact_girth=True)
    assert res["girth"] == g
    ok, msg = mg.check({"n": n, "edges": edges, "arcs": arcs}, 2, z, g)
    assert ok, f"Theorem 4.2 (g={g}, z={z}) failed mc_graph: {msg}"
print(f"  PASS: Theorem 4.2 verified for {len(pairs)} pairs (g,z) = {pairs} by both verifiers.")
PY
echo

echo "[7/8] Checking summary ledger counts (table-entries/out/summary_ledger.json)..."
python3 -B - <<'PY'
import collections, json
from pathlib import Path

ledger = json.loads(Path("table-entries/out/summary_ledger.json").read_text(encoding="utf-8"))
counts = ledger["counts"]
entries = ledger["entries"]
assert len(counts) == 9, f"Expected 9 categories, got {len(counts)}"
assert sum(counts.values()) == 233 == ledger["total_entries"] == len(entries)

recount = collections.Counter(e["outcome"] for e in entries)
assert dict(recount) == counts, f"Ledger recount mismatch: {dict(recount)} != {counts}"
assert sorted(counts.values()) == [1, 3, 3, 7, 9, 26, 34, 54, 96]

exact_count = sum(
    1 for e in entries
    if e["final_lb"] == e["final_ub"] and (e.get("decisive_unsat_n") is not None or (e["r"], e["z"], e["g"]) == (2, 6, 4))
)
raised_lb_count = counts["improved_both"] + counts["improved_lb_sat"]
ub_below_print = sum(1 for e in entries if e.get("ub_relation_to_print") == "below_print_12")
assert exact_count == 34
assert raised_lb_count == 27
assert ub_below_print == ledger["upper_bounds_below_print_count"] == 12
assert ledger["upper_bounds_equal_jjkp25_count"] == 3
assert ledger["upper_bounds_longer_cycle_product_count"] == 3
print(f"  PASS: summary_ledger.json consistent (9 categories summing to 233; 34 exact by computer, 27 raised lower bounds, 12 upper bounds below print).")
PY
echo

echo "[8/8] === ALL REQUIRED CHECKS PASSED ==="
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
    ("out/s_236_n29.json",
     "(2,3,6) n=29 UNSAT [Option set A: eb, lex_max, rev, tot] (~83s solve + ~78s drat-trim, 487.7 MB proof)",
     'python3 src/solve_and_enum.py --n 29 --r 2 --z 3 --g 6 --use-reversal --card-method tot --solver kissat --drat-trim drat-trim --work-dir "$TMPD/s236_29" --out-json "$TMPD/s236_29.json"'),
    ("out/t_235_n23_kissat.json",
     "(2,3,5) n=23 UNSAT [Option set A: eb, lex_max, rev, tot] (~47s solve + ~42s drat-trim, 323.8 MB proof)",
     'python3 src/solve_and_enum.py --n 23 --r 2 --z 3 --g 5 --use-reversal --card-method tot --solver kissat --drat-trim drat-trim --work-dir "$TMPD/t235_23" --out-json "$TMPD/t235_23.json"'),
]

print('TMPD="$(mktemp -d)"')
for log_file, desc, cmd in cases:
    r = by_log[log_file]
    print(f"# {desc}")
    print(f"#   expected cnf_sha256:   {r['cnf_sha256']}")
    if r["status"] == "UNSAT":
        print(f"#   expected proof_sha256: {r['proof_sha256']} ({r['proof_bytes']} bytes)")
    print(cmd)

te_m = json.loads(Path("table-entries/certs/proof_manifest.json").read_text(encoding="utf-8"))
te_by_file = {p["file"]: p for p in te_m["proofs"] if p["encoder"] != "enum_235_2factors.py"}
te_cases = [
    ("sat_2_6_5_n29.json",
     "Table entries: (2,6,5) n=29 UNSAT [Option set A: eb, lex_max, rev, tot]",
     'python3 table-entries/src/solve_and_enum.py --mode decide --r 2 --z 6 --g 5 --n 29 --root-mode eb --sym-break lex_max --use-reversal --card-method tot --solver kissat --drat-trim drat-trim --work-dir "$TMPD/te265_a" --out-json "$TMPD/te265_a.json"'),
    ("r1_4_7_n24.json",
     "Table entries: (1,4,7) n=24 UNSAT [Option set A: encoder_r1_high_g.py, lex_max, rev, tot]",
     'python3 table-entries/src/encoder_r1_high_g.py --z 4 --g 7 --n 24 --sym-break lex_max --use-reversal --card-method tot --solver kissat --drat-trim drat-trim --work-dir "$TMPD/ter147_a" --out-json "$TMPD/ter147_a.json"'),
    ("sat_3_4_4_n20.json",
     "Table entries: (3,4,4) n=20 UNSAT [Option set A: eb, lex_max, rev, tot]",
     'python3 table-entries/src/solve_and_enum.py --mode decide --r 3 --z 4 --g 4 --n 20 --root-mode eb --sym-break lex_max --use-reversal --card-method tot --solver kissat --drat-trim drat-trim --work-dir "$TMPD/te344_a" --out-json "$TMPD/te344_a.json"'),
]
for fn, desc, cmd in te_cases:
    r = te_by_file[fn]
    print(f"# {desc}")
    print(f"#   expected cnf_sha256:   {r['cnf_sha256']}")
    print(f"#   expected proof_sha256: {r['proof_sha256']} ({r['proof_bytes']} bytes)")
    print(cmd)

print('# Separately written second-check encoder examples:')
sc_rows = {json.loads(l)["tag"]: json.loads(l) for l in Path("second-check/out/results_final.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()}
r1 = sc_rows["s165_24_T1"]
print(f"#   (1,6,5) n=24 T1 expected cnf_sha256:   {r1['cnf_sha256']}")
print(f"#   (1,6,5) n=24 T1 expected proof_sha256: {r1['proof_sha256']} ({r1['proof_bytes']} bytes)")
print('python3 second-check/src/mc_encoder.py --n 24 --r 1 --z 6 --g 5 --root eb --lex "" --out "$TMPD/f1.cnf" --map "$TMPD/map1.json"')
print('kissat -q "$TMPD/f1.cnf" "$TMPD/p1.drat"; drat-trim "$TMPD/f1.cnf" "$TMPD/p1.drat"')
sc2_rows = {json.loads(l)["tag"]: json.loads(l) for l in Path("second-check/table-entries/out/results.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()}
r2 = sc2_rows["s265_29_T1"]
print(f"#   (2,6,5) n=29 T1 expected cnf_sha256:   {r2['cnf_sha256']}")
print(f"#   (2,6,5) n=29 T1 expected proof_sha256: {r2['proof_sha256']} ({r2['proof_bytes']} bytes)")
print('python3 second-check/table-entries/src/mc_encoder.py --n 29 --r 2 --z 6 --g 5 --root eb --lex "" --out "$TMPD/f2.cnf" --map "$TMPD/map2.json"')
print('kissat -q "$TMPD/f2.cnf" "$TMPD/p2.drat"; drat-trim "$TMPD/f2.cnf" "$TMPD/p2.drat"')
print('rm -rf "$TMPD"')
PY
