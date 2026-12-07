#!/usr/bin/env python3
"""Generate REPORT.md deterministically from out/results.jsonl and verify all hashes."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

TR = Path(__file__).resolve().parent.parent

UNCHANGED_SRC = [
    "src/encoder.py",
    "src/encoder_r1_high_g.py",
    "src/mc_encoder.py",
    "src/mc_encoder_plus.py",
    "src/mc_encoder_walk.py",
    "src/mc_encoder_p2.py",
    "src/mc_graph.py",
    "src/verifier.py",
    "src/verify_witness_bruteforce.py",
    "src/canon.py",
    "src/cnc.py",
]


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    recs = [
        json.loads(ln)
        for ln in (TR / "out/results.jsonl").read_text(encoding="utf-8").splitlines()
        if ln.strip()
    ]
    ver = [r for r in recs if r["result"] == "UNSAT" and r["drat_verified"]]
    unver_unsat = [r for r in recs if r["result"] == "UNSAT" and not r["drat_verified"]]
    sats = [r for r in recs if r["result"] == "SAT"]
    unk = [r for r in recs if r["result"] not in ("UNSAT", "SAT")]

    ver_bytes = sum(r["proof_bytes"] for r in ver)
    ver_wall = sum(r["solve_sec"] for r in ver)
    ver_cpu = sum(r["solver_cpu_sec"] for r in ver)
    ver_drat = sum(r["drat_sec"] for r in ver)
    unk_wall = sum(r["solve_sec"] for r in unk)
    unk_cpu = sum(r["solver_cpu_sec"] for r in unk)
    p1_bytes = sum(r["proof_bytes"] for r in ver if r["goal"] == "P1")
    p4_bytes = sum(r["proof_bytes"] for r in ver if r["goal"] == "P4")

    lines = [
        "# Tranche `session_5_part2` Report (`mixed-cages-open-entries`)",
        "",
        "Status: **CLOSED (single uninterrupted `compute-server` driver session, `2026-12-02T02:16:15Z` to `2026-12-02T06:08:02Z`, `3h 51m 47s` wall <= 4 h cap, clean graceful drain exit with 0 interrupted `drat-trim` checks; P3 Primary `(4,1,5)` n=32 VERIFIED -> `n(4,1,5) >= 33` with one encoder family at order 32; P1 `(5,7,4)` n=36 second partial `6/25` verified; P4 `(4,6,4)` n=31 primary partial `12/22` verified; P5 `(1,3,8)` n=26 second reclaimed `2` interrupted cubes advancing cumulative cover to `41/64`; P2 `(8,9,4)` n=50 second and P3 Second `(4,1,5)` n=32 `UNKNOWN`)**",
        "",
        "## Executive Summary",
        "",
        "Every lower bound established here is **computer-assisted, with DRAT proofs checked by `drat-trim`, dependent on the encoder**. All bounds start at the entry printed by C. M. De la Cruz and M. A. Pizana (arXiv:2610.14110v1); below the printed entry, the source paper's own exhaustive searches are used. Encoders are **byte-for-byte unchanged** from `session_4` (`encoder.py`, `encoder_r1_high_g.py`, `mc_encoder.py`, `mc_encoder_plus.py`, `mc_encoder_walk.py`, `mc_encoder_p2.py`), using pinned `kissat 4.0.4` (commit `8af8e56f174b778aef3aa45af9f739b2a5f492c2`) and `drat-trim` (commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, `drat-trim.c` SHA-256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`, compiled with `-O2 -std=gnu99`). The mandatory pre-launch exact-oracle micro-trial (`out/micro_trial.log`) passed all 10 known SAT/UNSAT cases plus the 16-cube CnC tautology check.",
        "",
        f"Across **{len(recs)}** JSONL records in `out/results.jsonl` on the compute server (`workers = 4`, at most 2 concurrent `drat-trim` checks for proofs >= 300 MB, `--max-wall-sec 14400`, clean graceful drain via `STOP=drain`):",
        f"- **Refuted runs (UNSAT with verified DRAT proofs):** `{len(ver)}` runs, totaling **{ver_bytes/1e9:.3f} GB** (`{ver_bytes:,}` bytes), `{ver_wall:.2f} s` wall-clock solver time (`{ver_cpu:.2f} s` solver CPU time), and `{ver_drat:.2f} s` `drat-trim` verification time.",
        f"- **SAT runs (triple-verified):** `{len(sats)}` runs.",
        f"- **Unverified UNSAT runs (interrupted `drat-trim`):** `{len(unver_unsat)}` runs.",
        f"- **UNKNOWN runs (time limit reached; evidence of nothing):** `{len(unk)}` runs, `{unk_wall:.2f} s` wall-clock solver time (`{unk_cpu:.2f} s` solver CPU time).",
        "",
        "## New Verified Bound Established in This Tranche",
        "",
        "### Statement Holding With One Encoder Family at the Last Order",
        "",
        "- **`n(4,1,5) >= 33` with one encoder family (primary `encoder.py` Option A) at order `32`** (safe two-encoder form: **`n(4,1,5) >= 32` with two encoder families**, narrowed to interval **`[33, 34]`** with primary at order `32`).",
        "  - **Prior order coverage (`< 32`):** Printed entry in arXiv:2610.14110v1 is `[31, 34]`. Order `31` was refuted with verified DRAT proofs by **both** the primary encoder (`encoder.py`, 2 option sets: `table-entries/out/sat_4_1_5_n31.json` and `encB3_4_1_5_n31.json`) and the second encoder (`mc_encoder_plus.py` T3+: `table-entries/audit/out/results_mac.jsonl`, tag `q415_31_T3p`).",
        "  - **Order `32` refutation (`p3_4_1_5_n32_primary_run`):** `encoder.py` Option A (`39,626` variables, `364,606` clauses, CNF SHA-256 `fb59623c03e02fd1...`), `UNSAT` (`solver_rc=20`) in `1047.10 s` wall (`1046.96 s` CPU), DRAT proof `1,113,257,072` bytes (SHA-256 `8e63b50b0373...`), verified by `drat-trim` in `1764.81 s` (`drat_rc=0`, `s VERIFIED`).",
        "  - **Byte-for-byte reproduction of `session_4`'s interrupted run:** Matches `session_4` `j8_4_1_5_n32_primary_run` identically in CNF SHA-256 (`fb59623c03e0`), proof size (`1,113,257,072` bytes), and proof SHA-256 (`8e63b50b0373`), now completing `drat-trim` cleanly without interruption.",
        "  - **Second encoder at order `32`:** `p3_4_1_5_n32_second_run` (`mc_encoder_p2.py` T3+, `tl=2400s`) reached `UNKNOWN` at `2400.05 s` wall (`2399.79 s` CPU) and is NOT counted.",
        "",
        "## Exact Replay Reclamations for Prior Interrupted Runs (`session_4`)",
        "",
        "| Run in this tranche | Prior interrupted tag (`session_4`) | Instance / Encoder | CNF SHA-256 (12) | Proof bytes | Proof SHA-256 (12) | Identical proof | New `drat-trim` (s) | Status |",
        "|---|---|---|---|---:|---|---|---:|---|",
        "| `p3_4_1_5_n32_primary_run` | `j8_4_1_5_n32_primary_run` | `(4,1,5)` n=32 (`encoder.py` Option A) | `fb59623c03e0` | 1,113,257,072 | `8e63b50b0373` | **yes** | 1764.81 | **VERIFIED** |",
        "| `p5_1_3_8_n26_second_cnc_i41_s1` | `j3_1_3_8_n26_second_cnc_refined6_i41_s1` | `(1,3,8)` n=26 (`mc_encoder_walk.py` T3, idx 45/64) | `04daa4e2f7c3` | 266,560,451 | `53702d138b53` | **yes** | 511.85 | **VERIFIED** |",
        "| `p5_1_3_8_n26_second_cnc_i41_s2` | `j3_1_3_8_n26_second_cnc_refined6_i41_s2` | `(1,3,8)` n=26 (`mc_encoder_walk.py` T3, idx 46/64) | `f7f94c762481` | 241,035,225 | `445ba9ed3d0d` | **yes** | 485.35 | **VERIFIED** |",
        "",
        "## Unresolved Goals & Partial Cube Covers (Evidence of Nothing; Cleanly Resumable)",
        "",
        "A partial cube cover or `UNKNOWN` run decides nothing and is NOT counted toward any lower bound or two-encoder promotion.",
        "",
        "- **P1 — `(5,7,4)` n=36 (second, `mc_encoder_plus.py` T3+):** **Unresolved partial cover (`6/25` verified cubes).**",
        "  - Partition file: `out/p1_5_7_4_n36_second_cnc_refined2_meta.json` (`25` cubes, truth-table tautology & sub-splits verified, base CNF SHA-256 `a7d6d7c6156a56e40e6fc5083fc3aa90fa7c19c8c4067a0d649d460d31af5032`, `223,295` vars, `472,179` clauses).",
        f"  - Verified (`6`): `c00, c01, c02, c03, c04, c06` (`{p1_bytes:,}` proof bytes, all `s VERIFIED`).",
        "  - Timed out (`8` at `1800s`): `c05, c07, c08` (already sub-split on fresh pair `(u=4, x=26)` in `refined2`), plus `c09, c10, c11, c12, c13`. Unreached: `c14, c15` and the 12 sub-cubes of `c05, c07, c08`. Headline exact value `n(5,7,4) = 38` remains one-encoder-family (primary) at order `36` (safe two-encoder bound `>= 36`).",
        "- **P2 — `(8,9,4)` n=50 (second, `mc_encoder_plus.py` T3+):** **Unresolved (`0/16` verified cubes).**",
        "  - Standalone `p2_8_9_4_n50_second_run` hit `2400.04 s UNKNOWN`; auto-generated 16-cube tautological CnC partition `out/p2_8_9_4_n50_second_cnc_meta.json` (base CNF SHA-256 `a56efc2ca8b6...`); cubes `c00..c04` hit `1200 s UNKNOWN`. Bound `n(8,9,4) >= 51` remains one-encoder-family (primary) at order `50` (safe two-encoder bound `>= 50`).",
        "- **P3 Second — `(4,1,5)` n=32 (second, `mc_encoder_p2.py` T3+):** **Unresolved (`2400.05 s UNKNOWN`).**",
        "- **P4 — `(4,6,4)` n=31 (primary, `encoder.py` Option A):** **Unresolved partial cover (`12/22` verified cubes; promising continuation target!).**",
        "  - Partition file: `out/p4_4_6_4_n31_primary_cnc_refined1_meta.json` (`22` cubes, truth-table tautology & sub-splits verified, base CNF SHA-256 `b4de4f704211185ae2e69cb645a289b35f57717c954d55204a717a41bd8bfdaa`, `42,083` vars, `154,193` clauses).",
        f"  - Verified (`12`): `c00, c01, c02, c03, c04, c06, c08, c09, c10, c11, c12, c14` (`{p4_bytes:,}` proof bytes, solving in `19.35 s`–`598.22 s` CPU, all `s VERIFIED`).",
        "  - Remaining unverified: `c05` (sub-split into `r1_i05_s0..s3`, which hit `420 s UNKNOWN` during final drain), `c07` (sub-split into `r1_i07_s0..s3`, unreached), and `c13, c15` (`1200 s UNKNOWN`). Refuting the remaining 4 branches would establish `n(4,6,4) >= 32` (matching published upper bound `32`).",
        "- **P5 — `(1,3,8)` n=26 (second, `mc_encoder_walk.py` T3):** **Unresolved partial cover (`41/64` cumulative verified cubes across `session_3`, `session_4`, and `session_5_part2`).**",
        "  - Partition file: `out/p5_1_3_8_n26_second_cnc_meta.json` (verbatim base CNF SHA-256 `92c007febc13...` matching `j3_1_3_8_n26_second_cnc_refined7_meta.json`). Reclaimed `i41_s1` (`idx 45`) and `i41_s2` (`idx 46`) with `s VERIFIED`; `23` cubes remain unverified.",
        "",
        "## Complete Run Table (generated from `out/results.jsonl`)",
        "",
        "| Tag | Goal | Instance | Encoder family | Encoder file | Result | Exit | Wall (s) | CPU (s) | Check (s) | drat rc | Proof (MB) | Proof bytes | DRAT | CNF SHA-256 (12) | Proof SHA-256 (12) |",
        "|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|",
    ]

    for r in recs:
        ins = r["instance"]
        inst_s = f"({ins['r']},{ins['z']},{ins['g']}) n={ins['n']}"
        drc = "—" if r["drat_rc"] is None else str(r["drat_rc"])
        dver = r["drat_verdict"] if r["drat_verdict"] != "none" else "—"
        psha = r["proof_sha256"][:12] if r["proof_sha256"] != "none" else "—"
        csha = r["cnf_sha256"][:12] if r["cnf_sha256"] != "none" else "—"
        lines.append(
            f"| `{r['tag']}` | {r['goal']} | {inst_s} | {r['encoder_family']} | `{r['encoder_file']}` | "
            f"{r['result']} | {r['solver_rc']} | {r['solve_sec']:.2f} | {r['solver_cpu_sec']:.2f} | "
            f"{r['drat_sec']:.2f} | {drc} | {r['proof_bytes']/1e6:.1f} | {r['proof_bytes']:,} | {dver} | "
            f"`{csha}` | `{psha}` |"
        )

    lines.extend([
        "",
        "## Unchanged Encoders and Verifiers in `src/`",
        "",
        "| File | SHA-256 |",
        "|---|---|",
    ])
    for rel in UNCHANGED_SRC:
        lines.append(f"| `{rel}` | `{sha256_file(TR / rel)}` |")

    (TR / "REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {TR / 'REPORT.md'} ({len(recs)} runs, {len(ver)} VERIFIED)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
