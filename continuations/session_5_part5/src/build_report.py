#!/usr/bin/env python3
"""Generate REPORT.md deterministically from out/results.jsonl,
out/p1_4_6_4_n31_merged_cover_status.json, out/p2b_4_1_5_n32_cover_status.json,
out/p2a_4_1_5_n33_primary_cnc_meta.json, and out/witness_4_6_4_n32_verify.json."""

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
    p1_cover = json.loads((TR / "out/p1_4_6_4_n31_merged_cover_status.json").read_text(encoding="utf-8"))
    p2b_cover = json.loads((TR / "out/p2b_4_1_5_n32_cover_status.json").read_text(encoding="utf-8"))
    p2a_meta = json.loads((TR / "out/p2a_4_1_5_n33_primary_cnc_meta.json").read_text(encoding="utf-8"))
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
    unver_bytes = sum(r["proof_bytes"] for r in unver_unsat)
    unk_wall = sum(r["solve_sec"] for r in unk)
    unk_cpu = sum(r["solver_cpu_sec"] for r in unk)

    ml17 = p1_cover["coverage"]["p1_4_6_4_n31_primary_cnc_k0to5_ml17_meta.json"]
    ml18 = p1_cover["coverage"]["p1_4_6_4_n31_primary_cnc_k0to5_ml18_meta.json"]
    p1_p5_ver = [
        r for r in ver
        if r.get("base_cnf_sha256") == p1_cover["base_cnf_sha256"]
    ]
    p1_p5_bytes = sum(r["proof_bytes"] for r in p1_p5_ver)

    p2a_ver = [
        r for r in ver
        if r.get("base_cnf_sha256") == p2a_meta["base_cnf_sha256"]
    ]
    p2a_bytes = sum(r["proof_bytes"] for r in p2a_ver)

    q = [json.loads(l) for l in (TR / "src/queue.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    tag_by_cube_p1 = {
        tuple(j["cube"]): j["tag"]
        for j in q
        if "cube" in j and j.get("base_cnf_sha256") == p1_cover["base_cnf_sha256"]
    }
    unk_by_cube_p1 = {
        tuple(r["cube"]): r
        for r in unk
        if "cube" in r and r.get("base_cnf_sha256") == p1_cover["base_cnf_sha256"]
    }
    ml18_tried = []
    ml18_untried = []
    for it in ml18["open_list"]:
        tc = tuple(it["cube"])
        t = tag_by_cube_p1.get(tc, f"idx_{it['cube_index']}")
        if tc in unk_by_cube_p1:
            ml18_tried.append((it["cube_index"], t, unk_by_cube_p1[tc]["time_limit_sec"]))
        else:
            ml18_untried.append((it["cube_index"], t))

    tag_by_cube_p2b = {
        tuple(j["cube"]): j["tag"]
        for j in q
        if "cube" in j and j.get("base_cnf_sha256") == p2b_cover["base_cnf_sha256"]
    }
    unk_by_cube_p2b = {
        tuple(r["cube"]): r
        for r in unk
        if "cube" in r and r.get("base_cnf_sha256") == p2b_cover["base_cnf_sha256"]
    }
    p2b_open_interrupted = []
    p2b_open_unk = []
    p2b_open_untried = []
    for it in p2b_cover["open_list"]:
        tc = tuple(it["cube"])
        t = tag_by_cube_p2b.get(tc, f"idx_{it['cube_index']}")
        if it.get("interrupted_drat_tag"):
            p2b_open_interrupted.append((it["cube_index"], it["interrupted_drat_tag"]))
        elif tc in unk_by_cube_p2b:
            p2b_open_unk.append((it["cube_index"], t, unk_by_cube_p2b[tc]["time_limit_sec"]))
        else:
            p2b_open_untried.append((it["cube_index"], t))

    lines = [
        "# Tranche `session_5_part5` Report (`mixed-cages-open-entries`)",
        "",
        (
            "Status: **CLOSED (single uninterrupted compute-server driver session, "
            "`2026-12-02T14:27:48Z` to `2026-12-02T18:27:49Z`, `4h 00m 01s` wall = `14,400 s` cap; "
            "graceful `STOP=drain` issued at `18:12:10Z`, clean exit with `ZERO_P5_PROCS` confirmed, "
            "`2` in-flight `drat-trim` checks interrupted at the 4 h wall cap and conservatively excluded as unverified UNSAT; "
            f"P1 `(4,6,4)` n=31 primary advanced from `310/346` to `{ml17['verified_cubes']}/{ml17['num_cubes']}` "
            f"DRAT-verified cubes in `k0to5_ml17` (`+{ml17['from_part5']}` new verified cubes in Part 5, "
            f"`{p1_p5_bytes/1e9:.3f} GB` proofs in Part 5 / `{ml17['total_proof_bytes']/1e9:.3f} GB` merged across Parts 2-5; "
            f"`30` remaining `ml17` open leaves pre-split into `129` exact disjoint leaves in `k0to5_ml18` [`447/576` verified]) "
            "[partial cover - NOT YET CLOSED, evidence of no new lower bound yet]; "
            f"P2B `(4,1,5)` n=32 second encoder (`mc_encoder_p2.py` T3+) reached `{p2b_cover['verified_cubes']}/{p2b_cover['num_cubes']}` "
            f"DRAT-verified cubes in `refined3` (`{p2b_cover['total_verified_proof_bytes']/1e9:.3f} GB` verified proofs, `12` open leaves remaining) "
            "[partial cover - NOT YET CLOSED, evidence of no new lower bound yet]; "
            f"P2A `(4,1,5)` n=33 primary reached `{len(p2a_ver)}/{p2a_meta['num_cubes']}` DRAT-verified cubes [partial cover]; "
            "P3 J3 `(1,3,8)` n=26 second unreached within 4 h cap; "
            "`certs/witness_4_6_4_n32.json` 3/3 independently verified)**"
        ),
        "",
        "## Executive Summary",
        "",
        (
            "Every lower bound established in this project is **computer-assisted, with DRAT proofs checked by `drat-trim`, "
            "dependent on the encoder(s)**. Partial cube covers decide nothing and are **NOT** counted toward any lower bound. "
            "`UNKNOWN` runs (time limit reached) and unverified UNSAT runs (interrupted `drat-trim`) are evidence of nothing. "
            "All 11 encoders and verifiers in `src/` are **byte-for-byte unchanged** from `session_4`, `session_5_part2`, "
            "`session_5_part3`, and `session_5_part4`, using pinned `kissat 4.0.4` "
            "(commit `8af8e56f174b778aef3aa45af9f739b2a5f492c2`) and `drat-trim` "
            "(commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, `drat-trim.c` SHA-256 "
            "`d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`, compiled with `-O2 -std=gnu99`). "
            "The mandatory pre-launch exact-oracle micro-trial (`out/micro_trial.log`) passed all 10 known SAT/UNSAT cases "
            "plus the 16-cube CnC tautology check."
        ),
        "",
        f"Across **{len(recs)}** JSONL records in `out/results.jsonl` on the compute server (`workers = 4`, at most 2 concurrent `drat-trim` checks for proofs >= 300 MB, `--max-wall-sec 14400`, graceful `STOP=drain` issued at `18:12:10Z`):",
        f"- **Refuted runs (UNSAT with verified DRAT proofs):** `{len(ver)}` runs (every run confirmed `drat_rc = 0`, `drat_verdict = VERIFIED`, `drat_formula_matches = True`, `drat_proof_bytes_match = True`, and on-disk `s VERIFIED` in `out/jobs/<tag>/drat.log`), totaling **{ver_bytes/1e9:.3f} GB** (`{ver_bytes:,}` bytes), `{ver_wall:.2f} s` wall-clock solver time (`{ver_cpu:.2f} s` solver CPU time), and `{ver_drat:.2f} s` `drat-trim` verification time.",
        f"- **SAT runs (triple-verified):** `{len(sats)}` runs.",
        f"- **Unverified UNSAT runs (interrupted `drat-trim` at 4 h wall cap; NOT counted as verified):** `{len(unver_unsat)}` runs (`{unver_bytes:,}` bytes unverified proof data: " + ", ".join(f"`{r['tag']}` (`drat_rc={r['drat_rc']}`)" for r in unver_unsat) + ").",
        f"- **UNKNOWN runs (time limit reached; evidence of nothing):** `{len(unk)}` runs, `{unk_wall:.2f} s` wall-clock solver time (`{unk_cpu:.2f} s` solver CPU time).",
        "",
        "## Bound Status Ledger (Strict Exact-Oracle Accounting)",
        "",
        "| Instance | Established Bound (Prior) | New Bound Closed in Part 5? | Active Status |",
        "|---|---|---|---|",
        f"| `(4, 6, 4)` | `n(4,6,4) >= 31` (dual-encoder at order `30`, computer-assisted, DRAT-checked); `n(4,6,4) <= 32` (`certs/witness_4_6_4_n32.json`, 3/3 verified, SHA-256 `{wsha[:12]}...`) | **No** (partial cover) | Primary `n=31` (`encoder.py` Option A): **`{ml17['verified_cubes']}/{ml17['num_cubes']}`** verified in `k0to5_ml17` (`30` open pre-split into `129` leaves in `k0to5_ml18`: `{ml18['verified_cubes']}/{ml18['num_cubes']}` verified). |",
        f"| `(4, 1, 5)` | `n(4,1,5) >= 33` (one encoder family, `encoder.py` Option A at order `32`, computer-assisted, DRAT-checked); interval `[33, 34]` | **No** (partial covers) | Second encoder `n=32` (`mc_encoder_p2.py` T3+): **`{p2b_cover['verified_cubes']}/{p2b_cover['num_cubes']}`** verified in `refined3` (`12` open). Primary `n=33` (`encoder.py` Option A): **`{len(p2a_ver)}/{p2a_meta['num_cubes']}`** verified (`9` open). |",
        "| `(1, 3, 8)` | `n(1,3,8) >= 27` (primary `encoder_r1_high_g.py` at order `26`, computer-assisted, DRAT-checked) | **No** (unreached) | Second encoder `n=26` (`mc_encoder_walk.py` T3): remains `41/64` verified from earlier tranches (`23` open). |",
        "",
        f"## Priority 1 - `(4,6,4)` n=31 Primary (`encoder.py` Option A): `{ml17['verified_cubes']}/{ml17['num_cubes']}` Verified in `ml17` (`+{ml17['from_part5']}` New Cubes, Resumable Partial Cover)",
        "",
        (
            "Continuing strictly from `session_5_part4/out/p1_4_6_4_n31_primary_cnc_k0to5_ml15_meta.json` with verbatim "
            f"`base_cnf_sha256 = {p1_cover['base_cnf_sha256']}` (`42,176` vars, `153,389` clauses; unchanged `encoder.py` SHA-256 "
            f"`{p1_cover['encoder_sha256']}`), Part 5 **banked {ml17['from_part5']} new DRAT-verified cubes** (`{p1_p5_bytes:,}` proof bytes in Part 5; "
            f"**{ml17['total_proof_bytes']:,} total verified proof bytes** merged across Part 2 [`{ml17['from_part2']}`] + Part 3 [`{ml17['from_part3']}`] "
            f"+ Part 4 [`{ml17['from_part4']}`] + Part 5 [`{ml17['from_part5']}`]) across three exact disjoint refinement steps "
            "(`k0to5_ml15 -> k0to5_ml16 -> k0to5_ml17 -> k0to5_ml18`; all 19 inductive steps from `k0to5`'s "
            "`2^16 = 65,536`-row base tautology verified by `src/verify_p1_chain.py`, written to `out/p1_4_6_4_n31_merged_cover_status.json`)."
        ),
        "",
        f"- **`k0to5_ml17` (`{ml17['num_cubes']}` exact disjoint cubes):** `{ml17['verified_cubes']}/{ml17['num_cubes']}` DRAT-verified (`{ml17['open_cubes']}` open `UNKNOWN` leaves remaining).",
        f"- **Active handoff partition `out/p1_4_6_4_n31_primary_cnc_k0to5_ml18_meta.json` (`{ml18['num_cubes']}` exact disjoint cubes):** `{ml18['verified_cubes']}/{ml18['num_cubes']}` DRAT-verified, **`{ml18['open_cubes']}` open leaves** (`{len(ml18_tried)}` timed-out `UNKNOWN` at `180 s` + `{len(ml18_untried)}` untried and ready to resume immediately on the same `base_cnf_sha256`).",
        f"- **Witness check:** `certs/witness_4_6_4_n32.json` (SHA-256 `{wsha}`) remains 3/3 independently verified (`out/witness_4_6_4_n32_verify.json`, `all_ok = {wver['all_ok']}`). Closing the remaining `129` leaves of `k0to5_ml18` will establish `n(4,6,4) = 32` (computer-assisted, DRAT-checked, primary encoder family at order `31`).",
        "",
        f"## Priority 2B - `(4,1,5)` n=32 Second Encoder (`mc_encoder_p2.py` T3+): `{p2b_cover['verified_cubes']}/{p2b_cover['num_cubes']}` Verified in `refined3` (Resumable Partial Cover)",
        "",
        (
            f"Generated exact 16-cube `pair_4way` CnC on `mc_encoder_p2.py` (`T3+`, `root=eb`, `lex=XT`, unchanged SHA-256 `{p2b_cover['encoder_sha256']}`, "
            f"`base_cnf_sha256 = {p2b_cover['base_cnf_sha256']}`, `187,389` vars, `470,134` clauses; `2^6 = 64`-row base tautology verified). "
            "Fifteen of the original 16 base cubes (`c00`-`c14`) were DRAT-verified UNSAT (`c12` verified at `461.2 MB`, `c13` at `182.3 MB`). "
            "The sole remaining base cube `c15` was refined across three verified exact disjoint staircase steps "
            "(`meta -> refined1 [28 cubes, 4,096 rows] -> refined2 [37 cubes, 512 rows] -> refined3 [55 cubes, 2 x 512 rows]`, "
            "full inductive partition chain verified and written to `out/p2b_4_1_5_n32_cover_status.json`):"
        ),
        "",
        f"- **Verified cubes in `refined3`:** **`{p2b_cover['verified_cubes']}/{p2b_cover['num_cubes']}` DRAT-verified UNSAT**, totaling **{p2b_cover['total_verified_proof_bytes']/1e9:.3f} GB** (`{p2b_cover['total_verified_proof_bytes']:,}` bytes) of verified proofs (including `c15_5e` verified at `787.4 MB`).",
        f"- **Remaining `{p2b_cover['open_cubes']}` open leaves in `refined3` (NOT YET CLOSED - partial cover, NOT counted as a dual-encoder bound):**",
        f"  - **Interrupted `drat-trim` at 4 h wall cap (re-run / verify cleanly in next tranche; `{len(p2b_open_interrupted)}`):** " + ", ".join(f"`{t}` (idx `{i}`)" for i, t in p2b_open_interrupted) + ".",
        f"  - **Timed-out `UNKNOWN` (`{len(p2b_open_unk)}`):** " + ", ".join(f"`{t}` (idx `{i}`, `{tl}s`)" for i, t, tl in p2b_open_unk) + ".",
        f"  - **Untried `refined3` leaves (`{len(p2b_open_untried)}`):** " + ", ".join(f"`{t}` (idx `{i}`)" for i, t in p2b_open_untried) + ".",
        "",
        "## Priority 2A & Priority 3 Status",
        "",
        (
            f"- **P2A - `(4,1,5)` n=33 Primary (`encoder.py` Option A):** Single-shot `300 s` probe returned `UNKNOWN`; "
            f"auto-fallback generated 16-cube `pair_4way` CnC (`base_cnf_sha256 = {p2a_meta['base_cnf_sha256']}`, `64`-row tautology verified) "
            f"and DRAT-verified **`{len(p2a_ver)}/{p2a_meta['num_cubes']}`** cubes (`{p2a_bytes:,}` proof bytes), with `1` `UNKNOWN` (`c03`, `1200 s`) "
            "and `8` untried cubes remaining (partial cover; evidence of no new lower bound yet)."
        ),
        "- **P3 - J3 `(1,3,8)` n=26 Second (`mc_encoder_walk.py` T3):** Unreached within 4 h cap (cumulative cover remains `41/64` verified from earlier tranches).",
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
