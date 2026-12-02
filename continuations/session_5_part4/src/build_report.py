#!/usr/bin/env python3
"""Generate REPORT.md deterministically from out/results.jsonl,
out/p1_4_6_4_n31_merged_cover_status.json, and out/witness_4_6_4_n32_verify.json."""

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
    cover = json.loads((TR / "out/p1_4_6_4_n31_merged_cover_status.json").read_text(encoding="utf-8"))
    wver = json.loads((TR / "out/witness_4_6_4_n32_verify.json").read_text(encoding="utf-8"))
    wsha = sha256_file(TR / "certs/witness_4_6_4_n32.json")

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

    ml14 = cover["coverage"]["p1_4_6_4_n31_primary_cnc_k0to5_ml14_meta.json"]
    ml15 = cover["coverage"]["p1_4_6_4_n31_primary_cnc_k0to5_ml15_meta.json"]

    # Map queue tags to open ml15 leaves
    q = [json.loads(l) for l in (TR / "src/queue.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    tag_by_cube = {tuple(j["cube"]): j["tag"] for j in q if "cube" in j}
    unk_by_cube = {tuple(r["cube"]): r for r in unk if "cube" in r}
    open_tried = []
    open_untried = []
    for it in ml15["open_list"]:
        tc = tuple(it["cube"])
        t = tag_by_cube.get(tc, f"idx_{it['cube_index']}")
        if tc in unk_by_cube:
            open_tried.append((it["cube_index"], t, unk_by_cube[tc]["time_limit_sec"]))
        else:
            open_untried.append((it["cube_index"], t))

    lines = [
        "# Tranche `session_5_part4` Report (`mixed-cages-open-entries`)",
        "",
        (
            "Status: **CLOSED (single uninterrupted `compute-server` driver session, "
            "`2026-12-02T10:24:37Z` to `2026-12-02T14:15:21Z`, `3h 50m 44s` wall <= 4 h cap, "
            "clean graceful drain exit via `STOP=drain` at `14:11:08Z` with 0 interrupted `drat-trim` checks; "
            f"P1 `(4,6,4)` n=31 primary advanced from `76/98` to `{ml15['verified_cubes']}/{ml15['num_cubes']}` "
            f"DRAT-verified cubes in `k0to5_ml15` (`{ml14['verified_cubes']}/{ml14['num_cubes']}` in `k0to5_ml14`, "
            f"`+{ml15['from_part4']}` new verified cubes in Part 4, `{ver_bytes/1e9:.3f} GB` proofs in Part 4 / "
            f"`{ml15['total_proof_bytes']/1e9:.3f} GB` merged across Part 2 + Part 3 + Part 4) "
            "[partial cover — 36 open leaves remaining, NOT YET CLOSED, evidence of no new lower bound yet]; "
            "`certs/witness_4_6_4_n32.json` 3/3 independently verified; P2A/P2B/P3 unreached within 4 h cap)**"
        ),
        "",
        "## Executive Summary",
        "",
        (
            "Every lower bound established in this project is **computer-assisted, with DRAT proofs checked by `drat-trim`, "
            "dependent on the encoder**. Partial cube covers decide nothing and are NOT counted toward any lower bound. "
            "Encoders are **byte-for-byte unchanged** from `session_4`, `session_5_part2`, and `session_5_part3` "
            "(`encoder.py`, `encoder_r1_high_g.py`, `mc_encoder.py`, `mc_encoder_plus.py`, `mc_encoder_walk.py`, `mc_encoder_p2.py`), "
            "using pinned `kissat 4.0.4` (commit `8af8e56f174b778aef3aa45af9f739b2a5f492c2`) and `drat-trim` "
            "(commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, `drat-trim.c` SHA-256 "
            "`d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`, compiled with `-O2 -std=gnu99`). "
            "The mandatory pre-launch exact-oracle micro-trial (`out/micro_trial.log`) passed all 10 known SAT/UNSAT cases "
            "plus the 16-cube CnC tautology check."
        ),
        "",
        f"Across **{len(recs)}** JSONL records in `out/results.jsonl` on the compute server (`workers = 4`, at most 2 concurrent `drat-trim` checks for proofs >= 300 MB, `--max-wall-sec 14400`, clean graceful drain via `STOP=drain`):",
        f"- **Refuted runs (UNSAT with verified DRAT proofs):** `{len(ver)}` runs, totaling **{ver_bytes/1e9:.3f} GB** (`{ver_bytes:,}` bytes), `{ver_wall:.2f} s` wall-clock solver time (`{ver_cpu:.2f} s` solver CPU time), and `{ver_drat:.2f} s` `drat-trim` verification time.",
        f"- **SAT runs (triple-verified):** `{len(sats)}` runs.",
        f"- **Unverified UNSAT runs (interrupted `drat-trim`):** `{len(unver_unsat)}` runs.",
        f"- **UNKNOWN runs (time limit reached; evidence of nothing):** `{len(unk)}` runs, `{unk_wall:.2f} s` wall-clock solver time (`{unk_cpu:.2f} s` solver CPU time).",
        "",
        "## Priority 1 — `(4,6,4)` n=31 Primary (`encoder.py` Option A): `310/346` Verified (`+234` New Cubes, Resumable Partial Cover)",
        "",
        (
            "Continuing strictly from `session_5_part3/out/p1_4_6_4_n31_primary_cnc_k0to5_ml3_meta.json` with verbatim "
            f"`base_cnf_sha256 = {cover['base_cnf_sha256']}` (`42,176` vars, `153,389` clauses; unchanged `encoder.py` SHA-256 "
            f"`{cover['encoder_sha256']}`), this tranche **banked {len(ver)} new DRAT-verified cubes** (`{ver_bytes:,}` proof bytes in Part 4; "
            f"**{ml15['total_proof_bytes']:,} total verified proof bytes** merged across Part 2 + Part 3 + Part 4) across 12 dynamically "
            "verified exact disjoint refinement steps (`k0to5_ml3 -> k0to5_ml4 -> ... -> k0to5_ml15`, all 16 inductive steps from `k0to5`'s "
            "`2^16 = 65,536`-row base tautology verified by `src/verify_p1_chain.py`):"
        ),
        "",
        "1. **Reversal-dual `a = |N^-(1) cap A|` collapse (`A(10..15, 1) = 767..917`):** Every single `a >= 2` cube across `k1_m3`, `k1_m4`, `k2_m2`, `k2_m3`, `k3_m2`, and `k4_m1` refuted in `0.02 s`–`91 s` CPU (exact dual of Part 3's `b >= 2` collapse), while `m == l` with `b = 0` forced `a = 0` directly.",
        "2. **Reversal-dual `p = |N^-(1) cap X_out|` collapse (`A(22..26, 1) = 1127..1247`):** Refuted all `p >= 2` (and many `p = 1`) leaves in `1.3 s`–`227 s` CPU, completely closing `k1_m3`, `k1_m4_l0..l1`, `k2_m2`, `k2_m3_l0`, `k2_m3_l1_a1`, `k3_m2_l0`, and the **entire `k4` branch** (`k4_m0`, `k4_m1_l0..l4`, `k4_m2_ovf`).",
        "3. **Symmetry-root `|N^+(2) cap B|` and `|N^+(3) cap B|` collapse (`A(2,16..21) = 541..546`, `A(3,16..21) = 571..576`):** Whenever `b = 0` and `2 -> 1` (`l >= 1`), `A(2, 16..21)` is the exact first distinguishing prefix for `B = [16..21]`. Every `b2 >= 2` and `b3 >= 2` sub-cube refuted in `0.02 s`–`50 s` CPU, and almost every `b2 = 1` / `b3 = 1` refuted in `21 s`–`353 s`.",
        "4. **Symmetry-root 4-way pair splits `(2,6)` `[63,531,648]` and `(2,7)` `[64,532,678]` on `k5_l0`:** Collapsed all `26f`, `26b`, `26n`, `27f`, `27b`, and `27n` leaves of `k5_l0_p1..p3` in `15 s`–`385 s` CPU, leaving only the three `26e_27e` (`E(2,6)=1, E(2,7)=1`) corners (already pre-split on `(2,8)` `[65,533,708]` for `p1, p2` in `ml15`).",
        "",
        "### Merged Cover Status (Partial Cover — NOT Counted Toward Any Lower Bound Yet)",
        "",
        f"- **Active handoff partition `out/p1_4_6_4_n31_primary_cnc_k0to5_ml15_meta.json` (`{ml15['num_cubes']}` exact disjoint cubes):** **`{ml15['verified_cubes']}/{ml15['num_cubes']}` DRAT-verified** (`{ml15['from_part2']}` Part 2 + `{ml15['from_part3']}` Part 3 + `{ml15['from_part4']}` Part 4), **`{ml15['open_cubes']}` open leaves remaining** (`{len(open_tried)}` timed-out `UNKNOWN` at `240s`–`360s` + `{len(open_untried)}` untried):",
        "  - **Timed-out `UNKNOWN` leaves to split 1 more level in Part 5 (" + str(len(open_tried)) + "):** " + ", ".join(f"`{t.split('k0to5_')[-1]}` (`{tl}s`)" for _, t, tl in open_tried) + ".",
        "  - **Untried leaves ready to run directly in Part 5 (" + str(len(open_untried)) + "):** " + ", ".join(f"`{t.split('k0to5_')[-1]}`" for _, t in open_untried) + ".",
        "- **Recommended Part 5 split axes for the 15 `UNKNOWN` leaves:**",
        "  - `k5_l0_p3_26e_27e` -> 4-way pair `(2,8)` `[65, 533, 708]` (matching `p1/p2` in `ml15`).",
        "  - `b3_0` leaves with `l >= 3` (`k2_m3_l3_p0_d2/d3_b2_0_b3_0`) -> `A(4, 16..21) = [601..606]` (exact symmetry prefix for `B` on vertex `4`).",
        "  - `b3_0/b3_1` leaves without `d` fixed (`k1_m4_l2_a0_p0_b2_0_b3_0`, `k2_m3_l2_a0_p0_b2_0_b3_0/1`, `k3_m2_l2_p0/p1_b2_0_b3_0/1`) -> `A(2, 6..8) = [531..533]` (or `[531, 532]`).",
        "  - `d1/d2/d3` leaves (`k2_m3_l1_a0_p0_b2_0_d2/d3`, `k2_m3_l2_a0_p0_b2_1_d2/d3`, `k3_m2_l2_p0_b2_1_d1/d2`) -> `A(3, 6..8) = [561..563]` or `E(2, X_non)`.",
        f"- **Current verified bound for `(4,6,4)` remains unchanged:** `n(4,6,4) >= 31` (dual-encoder at order `30` with `session_3` audit; upper bound `<= 32` witnessed by `certs/witness_4_6_4_n32.json`, SHA-256 `{wsha}`, 3/3 verified `all_ok = {wver['all_ok']}`). Closing the final 36 tiny leaves of `k0to5_ml15` in Part 5 will immediately establish **`n(4,6,4) = 32`** (one encoder family at order `31`).",
        "",
        "## Unreached Lower-Priority Goals (Queued, Untouched Within 4 h Cap)",
        "",
        "- **P2A — `(4,1,5)` n=33 (primary, `encoder.py` Option A):** Unreached (priority 10). Bound remains `n(4,1,5) >= 33` (one encoder family at order 32; interval `[33, 34]`).",
        "- **P2B — `(4,1,5)` n=32 (second, `mc_encoder_p2.py` T3+):** Unreached (priority 20).",
        "- **P3 — J3 `(1,3,8)` n=26 (second, `mc_encoder_walk.py` T3):** Unreached (priority 30); cumulative cover remains `41/64` verified.",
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
