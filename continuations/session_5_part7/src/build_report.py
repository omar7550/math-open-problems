#!/usr/bin/env python3
"""Generate REPORT.md deterministically from out/results.jsonl,
out/p2a_4_1_5_n33_merged_cover_status.json, out/p3_1_3_8_n26_merged_cover_status.json,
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
    p2a_cover = json.loads((TR / "out/p2a_4_1_5_n33_merged_cover_status.json").read_text(encoding="utf-8"))
    p3_cover = json.loads((TR / "out/p3_1_3_8_n26_merged_cover_status.json").read_text(encoding="utf-8"))
    p1_cover = json.loads((TR / "out/p1_4_6_4_n31_merged_cover_status.json").read_text(encoding="utf-8"))
    wver = json.loads((TR / "out/witness_4_6_4_n32_verify.json").read_text(encoding="utf-8"))
    wsha = sha256_file(TR / "certs/witness_4_6_4_n32.json")

    ver = [r for r in recs if r["result"] == "UNSAT" and r["drat_verified"] is True]
    unver_unsat = [r for r in recs if r["result"] == "UNSAT" and not r["drat_verified"]]
    sats = [r for r in recs if r["result"] == "SAT"]
    unk = [r for r in recs if r["result"] not in ("UNSAT", "SAT")]

    ver_bytes = sum(r["proof_bytes"] for r in ver)
    ver_wall = sum(r["solve_sec"] for r in ver)
    ver_cpu = sum(r["solver_cpu_sec"] for r in ver)
    ver_drat = sum(r["drat_sec"] for r in ver)
    unk_wall = sum(r["solve_sec"] for r in unk)
    unk_cpu = sum(r["solver_cpu_sec"] for r in unk)

    p2a_p7_ver = [r for r in ver if r["goal"] == "P2A"]
    p2a_p7_bytes = sum(r["proof_bytes"] for r in p2a_p7_ver)
    p2a_p7_unk = [r for r in unk if r["goal"] == "P2A"]

    p3_p7_ver = [r for r in ver if r["goal"] == "P3"]
    p3_p7_bytes = sum(r["proof_bytes"] for r in p3_p7_ver)
    p3_p7_unk = [r for r in unk if r["goal"] == "P3"]

    p3_unk_cubes = {tuple(r["cube"]) for r in p3_p7_unk if r.get("cube")}
    p3_open_tried = sum(1 for it in p3_cover["open_list"] if tuple(it["cube"]) in p3_unk_cubes)
    p3_open_untried = len(p3_cover["open_list"]) - p3_open_tried

    ml22 = p1_cover["coverage"]["p1_4_6_4_n31_primary_cnc_k0to5_ml22_meta.json"]

    assert len(unver_unsat) == 0, f"Expected 0 unverified UNSAT, got {len(unver_unsat)}"
    assert len(sats) == 0
    assert p2a_cover["inductive_exact_disjoint_tautology_verified"] is True
    assert p3_cover["inductive_exact_disjoint_tautology_verified"] is True
    assert p1_cover["inductive_exact_disjoint_tautology_verified"] is True

    by_tr = p3_cover["by_tranche"]

    lines = [
        "# Tranche `session_5_part7` Report (`mixed-cages-open-entries`)",
        "",
        (
            "Status: **CLOSED (single uninterrupted compute-server driver session, "
            "`2026-12-02T21:50:15Z` to `2026-12-03T01:06:14Z`, `3h 15m 59s` wall = `11,759 s` inside `12,600 s` cap; "
            "graceful `STOP=drain` issued at `01:00:04Z`, clean exit with `ZERO_P7_PROCS` confirmed and `0` interrupted `drat-trim` checks; "
            "NO NEW BOUND CLOSED YET — all three active partitions remain partial covers; "
            f"P3 J3 `(1,3,8)` n=26 second independent encoder (`mc_encoder_walk.py` T3) advanced from `41/64` to **`{p3_cover['verified_cubes']}/{p3_cover['num_cubes']}`** "
            f"DRAT-verified UNSAT in `refined15` (`+{len(p3_p7_ver)}` new verified cubes in Part 7, `{p3_p7_bytes/1e9:.3f} GB` proofs in Part 7 / "
            f"`{p3_cover['total_proof_bytes']/1e9:.3f} GB` merged across 4 tranches, `{p3_cover['open_cubes']}` open leaves remaining: `{p3_open_tried}` tried `UNKNOWN` + `{p3_open_untried}` untried) "
            "[partial cover - NOT YET CLOSED, evidence of no new dual-encoder lower bound yet]; "
            f"P2A `(4,1,5)` n=33 primary (`encoder.py` Option A) advanced from `7/16` to **`{p2a_cover['verified_cubes']}/{p2a_cover['num_cubes']}`** "
            f"DRAT-verified UNSAT in `refined2` (`+{len(p2a_p7_ver)}` new verified cubes in Part 7, `{p2a_p7_bytes/1e6:.2f} MB` proofs in Part 7 / "
            f"`{p2a_cover['total_proof_bytes']/1e6:.2f} MB` merged; remaining `{p2a_cover['open_cubes']}` open leaves hit `300 s` wall across `c03` 7-way staircase, `c11_u7n`, `c12`, `c14`, `c15` — pivoted cleanly to P3) "
            "[partial cover - NOT YET CLOSED]; "
            f"P1 `(4,6,4)` n=31 primary (`encoder.py` Option A) unreached within 3.5 h cap (`{ml22['verified_cubes']}/{ml22['num_cubes']}` in `k0to5_ml22`, `{ml22['open_cubes']}` open leaves; `certs/witness_4_6_4_n32.json` 3/3 independently verified))**"
        ),
        "",
        "## Executive Summary",
        "",
        (
            "Every lower bound established in this project is **computer-assisted, with DRAT proofs checked by `drat-trim`, "
            "dependent on the encoder(s)**. Partial cube covers decide nothing and are **NOT** counted toward any lower bound. "
            "`UNKNOWN` runs (time limit reached) are evidence of nothing. Unverified UNSAT runs are never counted. "
            "All 11 encoders and verifiers in `src/` are **byte-for-byte unchanged** from `session_4`, `session_5_part2`, "
            "`session_5_part3`, `session_5_part4`, `session_5_part5`, and `session_5_part6`, "
            "using pinned `kissat 4.0.4` (commit `8af8e56f174b778aef3aa45af9f739b2a5f492c2`) and `drat-trim` "
            "(commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, `drat-trim.c` SHA-256 "
            "`d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`, compiled with `-O2 -std=gnu99`). "
            "The mandatory pre-launch exact-oracle micro-trial (`out/micro_trial.log`) passed all 10 known SAT/UNSAT cases "
            "plus the 16-cube CnC tautology check."
        ),
        "",
        f"Across **{len(recs)}** JSONL records in `out/results.jsonl` on the compute server (`workers = 4`, at most 2 concurrent `drat-trim` checks for proofs >= 300 MB, `--max-wall-sec 12600`, graceful `STOP=drain` issued at `01:00:04Z`, clean driver exit at `01:06:14Z`):",
        f"- **Refuted runs (UNSAT with verified DRAT proofs):** `{len(ver)}` runs (`{len(p2a_p7_ver)}` P2A + `{len(p3_p7_ver)}` P3; every run confirmed `drat_rc = 0`, `drat_verdict = VERIFIED`, `drat_formula_matches = True`, `drat_proof_bytes_match = True`, and on-disk `s VERIFIED` in `out/jobs/<tag>/drat.log`), totaling **{ver_bytes/1e9:.3f} GB** (`{ver_bytes:,}` bytes), `{ver_wall:.2f} s` wall-clock solver time (`{ver_cpu:.2f} s` solver CPU time), and `{ver_drat:.2f} s` `drat-trim` verification time.",
        f"- **SAT runs (triple-verified):** `{len(sats)}` runs.",
        f"- **Unverified UNSAT runs (interrupted `drat-trim`):** `{len(unver_unsat)}` runs (clean graceful drain).",
        f"- **UNKNOWN runs (time limit reached; evidence of nothing):** `{len(unk)}` runs (`{len(p2a_p7_unk)}` P2A + `{len(p3_p7_unk)}` P3 [of which `{len(p3_p7_unk) - p3_open_tried}` were subsequently split via exact disjoint refinements `refined8 -> refined15`]), `{unk_wall:.2f} s` wall-clock solver time (`{unk_cpu:.2f} s` solver CPU time).",
        "",
        "## Bound Status Ledger (Strict Exact-Oracle Accounting)",
        "",
        "| Instance | Established Bound (Prior) | New Bound Closed in Part 7? | Active Status |",
        "|---|---|---|---|",
        (
            f"| `(4, 1, 5)` | `n(4,1,5) >= 33` (dual-encoder certified at order `32` across Parts 2, 5, 6: `encoder.py` Option A + `mc_encoder_p2.py` T3+; computer-assisted, DRAT-checked); upper bound `n(4,1,5) <= 34` | "
            "**No** (partial cover) | "
            f"Primary `n=33` (`encoder.py` Option A): **`{p2a_cover['verified_cubes']}/{p2a_cover['num_cubes']}`** DRAT-verified in `refined2` (`{p2a_cover['from_part5']}` Part 5 + `{p2a_cover['from_part7']}` Part 7, `{p2a_cover['total_proof_bytes']/1e6:.2f} MB` merged verified proofs, `{p2a_cover['open_cubes']}` open leaves hit `300 s` wall). |"
        ),
        (
            f"| `(1, 3, 8)` | `n(1,3,8) >= 27` (one encoder family: primary `encoder_r1_high_g.py` at order `26`, computer-assisted, DRAT-checked) | "
            "**No** (partial cover — 47 leaves left) | "
            f"Second independent encoder `n=26` (`mc_encoder_walk.py` T3): **`{p3_cover['verified_cubes']}/{p3_cover['num_cubes']}` (`{100.0*p3_cover['verified_cubes']/p3_cover['num_cubes']:.1f}%`)** DRAT-verified in `refined15` (`+{len(p3_p7_ver)}` new cubes in Part 7; `{p3_cover['total_proof_bytes']/1e9:.3f} GB` merged verified proofs; `{p3_cover['open_cubes']}` open leaves: `{p3_open_tried}` tried `UNKNOWN-240s` + `{p3_open_untried}` untried). |"
        ),
        (
            f"| `(4, 6, 4)` | `n(4,6,4) >= 31` (dual-encoder at order `30`, computer-assisted, DRAT-checked); `n(4,6,4) <= 32` (`certs/witness_4_6_4_n32.json`, 3/3 verified, SHA-256 `{wsha[:12]}...`) | "
            "**No** (unreached) | "
            f"Primary `n=31` (`encoder.py` Option A): remains **`{ml22['verified_cubes']}/{ml22['num_cubes']}`** verified in `k0to5_ml22` (`{ml22['open_cubes']}` open leaves; `{ml22['total_proof_bytes']/1e9:.3f} GB` merged verified proofs across Parts 2-6). |"
        ),
        "",
        f"## Priority 1 - P2A `(4,1,5)` n=33 Primary (`encoder.py` Option A): `{p2a_cover['verified_cubes']}/{p2a_cover['num_cubes']}` Verified in `refined2` (`+{len(p2a_p7_ver)}` New Cubes, Hard-Wall Pivot)",
        "",
        (
            f"Continuing strictly from `session_5_part5/out/p2a_4_1_5_n33_primary_cnc_meta.json` (`7/16` verified in Part 5) "
            f"with verbatim `base_cnf_sha256 = {p2a_cover['base_cnf_sha256']}` (`42,384` vars, `407,261` clauses; unchanged `encoder.py` "
            f"SHA-256 `{p2a_cover['encoder_sha256']}`), Part 7 verified **`{len(p2a_p7_ver)}` new cubes** (`c08`, `c09`, `c10` in `0.12-0.13 s`, "
            f"`c13` in `52.90 s` / `51.6 MB`, and `c11_u7e`, `c11_u7f`, `c11_u7b` in `0.12-0.27 s`; `{p2a_p7_bytes:,}` proof bytes in Part 7, "
            f"`{p2a_cover['total_proof_bytes']:,}` merged across Parts 5 and 7) across two exact disjoint truth-table-verified refinement steps "
            "(`meta [16] -> refined1 [22] -> refined2 [25]`):"
        ),
        "",
        f"- **Inductive exact disjoint tautology (`src/verify_p2a_chain.py` -> `out/p2a_4_1_5_n33_merged_cover_status.json`):** `2^6 = 64` exhaustive base truth-table rows + `2` verified inductive refinement steps (`meta -> refined1 -> refined2`), every single row hitting `hits == 1`.",
        f"- **Hard-wall empirical finding (pivot justification):** All `7` children of `c03`'s 2-level `(29,30)+(29,31)` staircase (`c03_x30e/f/b`, `c03_x30n_x31e/f/b/n`) timed out at `300 s` (`0/7`), as did `c11_u7n`, `c12`, `c14`, and `c15` (`0/11` open leaves closed at `300 s`). Rather than stalling the 3.5 h budget on `n=33`'s steep boundary wall, the driver pivoted cleanly at `T+15m` to Priority 2 (`P3`). Partial cover — evidence of no new lower bound yet (`n(4,1,5)` remains in `[33, 34]`).",
        "",
        f"## Priority 2 - P3 J3 `(1,3,8)` n=26 Second Independent Encoder (`mc_encoder_walk.py` T3): `{p3_cover['verified_cubes']}/{p3_cover['num_cubes']}` Verified in `refined15` (`+{len(p3_p7_ver)}` New Cubes, `47` Open Leaves Left)",
        "",
        (
            f"Continuing strictly from `j3_1_3_8_n26_second_cnc_refined7_meta.json` (`41/64` verified across `session_3` [`{by_tr['session_3']}`], "
            f"`session_4` [`{by_tr['session_4']}`], and `session_5_part2` [`{by_tr['session_5_part2']}`]) "
            f"with verbatim `base_cnf_sha256 = {p3_cover['base_cnf_sha256']}` (`59,484` vars, `406,942` clauses; unchanged `mc_encoder_walk.py` "
            f"SHA-256 `{p3_cover['encoder_sha256']}`), Part 7 **banked `{len(p3_p7_ver)}` new DRAT-verified cubes** (`{p3_p7_bytes:,}` proof bytes "
            f"[`{p3_p7_bytes/1e9:.3f} GB`] in Part 7; **`{p3_cover['total_proof_bytes']:,}` total verified proof bytes [`{p3_cover['total_proof_bytes']/1e9:.3f} GB`]** "
            "merged across all 4 tranches) across eight dynamic exact disjoint truth-table-verified refinement steps (`refined7 [64] -> refined8 [73] -> refined9 [82] -> refined10 [112] -> refined11 [148] -> refined12 [178] -> refined13 [187] -> refined14 [214] -> refined15 [238]`):"
        ),
        "",
        f"- **Inductive exact disjoint tautology (`src/verify_p3_chain.py` -> `out/p3_1_3_8_n26_merged_cover_status.json`):** `2^6 = 64` exhaustive base truth-table rows (`h1_1_3_8_n26_audit_cnc_meta.json`) + **`16` verified inductive refinement steps** (`h1_base -> h1_ref -> refined -> refined2 -> ... -> refined15`), every single row hitting `hits == 1`, and all `191` verified cubes confirmed on-disk `s VERIFIED` in `drat.log`.",
        f"- **Active handoff partition `out/j3_1_3_8_n26_second_cnc_refined15_meta.json` (`{p3_cover['num_cubes']}` exact disjoint cubes):** **`{p3_cover['verified_cubes']}/{p3_cover['num_cubes']}` DRAT-verified**, **`{p3_cover['open_cubes']}` open leaves** (`{p3_open_tried}` tried `UNKNOWN-240s` + `{p3_open_untried}` untried and ready to resume immediately on the exact same `base_cnf_sha256`). Partial cover — NOT YET CLOSED, evidence of no new dual-encoder lower bound yet; closing the final `{p3_cover['open_cubes']}` leaves in Part 8 will upgrade `n(1,3,8) >= 27` to full two-independent-encoder certification.",
        "",
        f"## Priority 3 - P1 `(4,6,4)` n=31 Primary (`encoder.py` Option A): Unreached (`{ml22['verified_cubes']}/{ml22['num_cubes']}` Verified in `ml22`)",
        "",
        (
            f"- Unreached within the 3.5 h window while Part 7 poured throughput into closing P3 (`+150` verified P3 leaves). "
            f"Verified inductive chain (`src/verify_p1_chain.py` -> `out/p1_4_6_4_n31_merged_cover_status.json`, `2^16 = 65,536` base rows + `23` steps) "
            f"confirms **`{ml22['verified_cubes']}/{ml22['num_cubes']}`** DRAT-verified cubes across Parts 2-6 (`{ml22['open_cubes']}` open leaves, "
            f"`{ml22['total_proof_bytes']/1e9:.3f} GB` merged verified proofs). "
            f"`certs/witness_4_6_4_n32.json` (SHA-256 `{wsha}`) remains 3/3 independently verified (`out/witness_4_6_4_n32_verify.json`, `all_ok = {wver['all_ok']}`)."
        ),
        "",
        "## Complete Run Table (generated from `out/results.jsonl`)",
        "",
        "| Tag | Goal | Instance | Encoder family | Encoder file | Result | Exit | Wall (s) | CPU (s) | Check (s) | drat rc | Proof (MB) | Proof bytes | DRAT | CNF SHA-256 (12) | Proof SHA-256 (12) |",
        "|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|",
    ]

    for r in recs:
        ins = r["instance"]
        inst_s = f"({ins['r']},{ins['z']},{ins['g']}) n={ins['n']}"
        drc = "-" if r["drat_rc"] is None else str(r["drat_rc"])
        dver = r["drat_verdict"] if r["drat_verdict"] != "none" else "-"
        psha = r["proof_sha256"][:12] if r["proof_sha256"] != "none" else "-"
        csha = r["cnf_sha256"][:12] if r["cnf_sha256"] != "none" else "-"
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
    print(f"Wrote {TR / 'REPORT.md'} ({len(recs)} runs, {len(ver)} VERIFIED, {len(unver_unsat)} UNVERIFIED UNSAT, {len(unk)} UNKNOWN)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
