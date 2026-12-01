#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

export PYTHONDONTWRITEBYTECODE=1

TMPDIR_WORK="$(mktemp -d)"
trap 'rm -rf "$TMPDIR_WORK"' EXIT

echo "=== Mixed Cages (Small Cases and Open Table Entries): Verification ==="
echo "Python: $(python3 --version)"
echo

echo "[1/7] Checking SHA-256 checksums and recorded encoder hashes..."
sha256sum -c --quiet CHECKSUMS.sha256
NUM_FILES="$(wc -l < CHECKSUMS.sha256)"
echo "  PASS: all ${NUM_FILES} files match CHECKSUMS.sha256."
( cd second-check && sha256sum -c --quiet out/own_encoder_hash_before_reading_bundle.txt )
echo "  PASS: second-check/src/mc_encoder.py and mc_graph.py match recorded pre-read SHA-256 hashes."
( cd second-check/table-entries/src && sha256sum -c --quiet ../out/mc_encoder_plus_hash.txt )
( cd second-check/table-entries/src && head -n 1 ../out/own_walk_encoder_hash_before_reading_bundle_r1.txt | sha256sum -c --quiet - )
echo "  PASS: second-check/table-entries/src/mc_encoder_plus.py and mc_encoder_walk.py match recorded SHA-256 hashes."
cmp -s src/encoder.py table-entries/src/encoder.py
echo "  PASS: src/encoder.py and table-entries/src/encoder.py are byte-for-byte identical."
echo

echo "[2/7] Verifying all 6 + 58 + 5 single-graph certificates and both 24-graph files with all three verifiers..."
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
echo

echo "[3/7] Regenerating the Z_24 circulant and 25-vertex (2,3,5)-graph, checking girth-5 proof ingredients and initial manifest..."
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

echo "[4/7] Checking table-entries proof manifests, follow-up results file, and regenerating 8 + 4 sample CNFs (no solver)..."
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

echo "[5/7] Checking circulant families (Theorem 4.1 for m=1..6; Theorem 4.2 for 10 pairs (g,z))..."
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

echo "[6/7] Checking summary ledger counts (table-entries/out/summary_ledger.json)..."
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

echo "[7/7] === ALL REQUIRED CHECKS PASSED ==="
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
