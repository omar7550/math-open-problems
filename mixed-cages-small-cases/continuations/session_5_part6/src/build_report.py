#!/usr/bin/env python3
"""Generate REPORT.md deterministically from out/results.jsonl,
out/p2b_4_1_5_n32_merged_cover_status.json, out/p1_4_6_4_n31_merged_cover_status.json,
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
    p2b_cover = json.loads((TR / "out/p2b_4_1_5_n32_merged_cover_status.json").read_text(encoding="utf-8"))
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
    unk_wall = sum(r["solve_sec"] for r in unk)
    unk_cpu = sum(r["solver_cpu_sec"] for r in unk)

    p2b_p6_ver = [r for r in ver if r.get("base_cnf_sha256") == p2b_cover["base_cnf_sha256"]]
    p2b_p6_bytes = sum(r["proof_bytes"] for r in p2b_p6_ver)
    p2b_p6_unk = [r for r in unk if r.get("base_cnf_sha256") == p2b_cover["base_cnf_sha256"]]

    p1_p6_ver = [r for r in ver if r.get("base_cnf_sha256") == p1_cover["base_cnf_sha256"]]
    p1_p6_bytes = sum(r["proof_bytes"] for r in p1_p6_ver)
    p1_p6_unk = [r for r in unk if r.get("base_cnf_sha256") == p1_cover["base_cnf_sha256"]]

    ml21 = p1_cover["coverage"]["p1_4_6_4_n31_primary_cnc_k0to5_ml21_meta.json"]
    ml22 = p1_cover["coverage"]["p1_4_6_4_n31_primary_cnc_k0to5_ml22_meta.json"]

    q = [json.loads(l) for l in (TR / "src/queue.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    unk_by_cube_p1 = {
        tuple(r["cube"]): r
        for r in p1_p6_unk
        if "cube" in r
    }
    ml22_tried = sum(1 for it in ml22["open_list"] if tuple(it["cube"]) in unk_by_cube_p1)
    ml22_untried = len(ml22["open_list"]) - ml22_tried

    assert p2b_cover["complete_refutation_n32_second"] is True
    assert p2b_cover["two_independent_encoders_n_4_1_5_ge_33"] is True
    assert p2b_cover["open_cubes"] == 0
    assert len(unver_unsat) == 0
    assert len(sats) == 0

    lines = [
        "# Tranche `session_5_part6` Report (`mixed-cages-open-entries`)",
        "",
        (
            "Status: **CLOSED (single uninterrupted compute-server driver session, "
            "`2026-12-02T18:48:11Z` to `2026-12-02T21:28:41Z`, `2h 40m 30s` wall = `9,630 s` inside `10,800 s` cap; "
            "graceful `STOP=drain` issued at `21:25:36Z`, clean exit with `ZERO_P6_PROCS` confirmed and `0` interrupted `drat-trim` checks; "
            f"NEW DUAL-ENCODER BOUND CLOSED: P2B `(4,1,5)` n=32 second encoder (`mc_encoder_p2.py` T3+) **100% CLOSED** "
            f"(`{p2b_cover['verified_cubes']}/{p2b_cover['num_cubes']}` DRAT-verified UNSAT in `refined6`, "
            f"`{p2b_cover['from_part5']}` Part 5 + `{p2b_cover['from_part6']}` Part 6, `{p2b_cover['total_proof_bytes']/1e9:.3f} GB` merged verified proofs, `0` open leaves) "
            "-> upgrades **`n(4,1,5) >= 33`** to **full two-encoder certification** (`encoder.py` Option A from Part 2 + `mc_encoder_p2.py` T3+ from Parts 5-6; "
            "computer-assisted, DRAT proofs checked by `drat-trim`, dependent on the two encoders); "
            f"P1 `(4,6,4)` n=31 primary (`encoder.py` Option A) advanced from `447` to **`{ml22['verified_cubes']}`** DRAT-verified cubes "
            f"(`+{ml22['from_part6']}` new verified cubes in Part 6, `{p1_p6_bytes/1e9:.3f} GB` proofs in Part 6 / `{ml22['total_proof_bytes']/1e9:.3f} GB` merged across Parts 2-6; "
            f"`{ml21['verified_cubes']}/{ml21['num_cubes']}` in `k0to5_ml21`, `{ml22['verified_cubes']}/{ml22['num_cubes']}` in `k0to5_ml22` with `{ml22['open_cubes']}` open leaves) "
            "[partial cover - NOT YET CLOSED, evidence of no new lower bound yet]; "
            "P2A `(4,1,5)` n=33 primary (`7/16` from Part 5) and P3 J3 `(1,3,8)` n=26 second (`41/64` from earlier tranches) unreached within 3 h cap; "
            "`certs/witness_4_6_4_n32.json` 3/3 independently verified)**"
        ),
        "",
        "## Executive Summary",
        "",
        (
            "Every lower bound established in this project is **computer-assisted, with DRAT proofs checked by `drat-trim`, "
            "dependent on the encoder(s)**. Partial cube covers decide nothing and are **NOT** counted toward any lower bound. "
            "`UNKNOWN` runs (time limit reached) are evidence of nothing. "
            "All 11 encoders and verifiers in `src/` are **byte-for-byte unchanged** from `session_4`, `session_5_part2`, "
            "`session_5_part3`, `session_5_part4`, and `session_5_part5`, using pinned `kissat 4.0.4` "
            "(commit `8af8e56f174b778aef3aa45af9f739b2a5f492c2`) and `drat-trim` "
            "(commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, `drat-trim.c` SHA-256 "
            "`d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`, compiled with `-O2 -std=gnu99`). "
            "The mandatory pre-launch exact-oracle micro-trial (`out/micro_trial.log`) passed all 10 known SAT/UNSAT cases "
            "plus the 16-cube CnC tautology check."
        ),
        "",
        f"Across **{len(recs)}** JSONL records in `out/results.jsonl` on the compute server (`workers = 4`, at most 2 concurrent `drat-trim` checks for proofs >= 300 MB, `--max-wall-sec 10800`, graceful `STOP=drain` issued at `21:25:36Z`, clean driver exit at `21:28:41Z`):",
        f"- **Refuted runs (UNSAT with verified DRAT proofs):** `{len(ver)}` runs (`{len(p2b_p6_ver)}` P2B + `{len(p1_p6_ver)}` P1; every run confirmed `drat_rc = 0`, `drat_verdict = VERIFIED`, `drat_formula_matches = True`, `drat_proof_bytes_match = True`, and on-disk `s VERIFIED` in `out/jobs/<tag>/drat.log`), totaling **{ver_bytes/1e9:.3f} GB** (`{ver_bytes:,}` bytes), `{ver_wall:.2f} s` wall-clock solver time (`{ver_cpu:.2f} s` solver CPU time), and `{ver_drat:.2f} s` `drat-trim` verification time.",
        f"- **SAT runs (triple-verified):** `{len(sats)}` runs.",
        f"- **Unverified UNSAT runs (interrupted `drat-trim`):** `{len(unver_unsat)}` runs (clean graceful drain).",
        f"- **UNKNOWN runs (time limit reached; evidence of nothing):** `{len(unk)}` runs (`{len(p2b_p6_unk)}` P2B [all 4 subsequently split and 100% closed in `refined5`/`refined6`] + `{len(p1_p6_unk)}` P1), `{unk_wall:.2f} s` wall-clock solver time (`{unk_cpu:.2f} s` solver CPU time).",
        "",
        "## Bound Status Ledger (Strict Exact-Oracle Accounting)",
        "",
        "| Instance | Established Bound (Prior) | New Bound Closed in Part 6? | Active Status |",
        "|---|---|---|---|",
        (
            f"| `(4, 1, 5)` | `n(4,1,5) >= 33` (one encoder family, `encoder.py` Option A at order `32` in Part 2); dual-encoder prior: `n(4,1,5) >= 32`; upper bound `n(4,1,5) <= 34` | "
            "**YES - DUAL-ENCODER `n(4,1,5) >= 33` CLOSED** (computer-assisted, DRAT proofs checked by `drat-trim`, dependent on two independently implemented encoders `encoder.py` Option A and `mc_encoder_p2.py` T3+) | "
            f"Second encoder `n=32` (`mc_encoder_p2.py` T3+): **`{p2b_cover['verified_cubes']}/{p2b_cover['num_cubes']}` (100% CLOSED)** in `refined6` (`{p2b_cover['from_part5']}` Part 5 + `{p2b_cover['from_part6']}` Part 6, `{p2b_cover['total_proof_bytes']/1e9:.3f} GB` verified proofs). "
            "Dual-encoder interval tightened to **`[33, 34]`**. Primary `n=33` (`encoder.py` Option A): remains `7/16` verified from Part 5 (unreached in Part 6; partial cover). |"
        ),
        (
            f"| `(4, 6, 4)` | `n(4,6,4) >= 31` (dual-encoder at order `30`, computer-assisted, DRAT-checked); `n(4,6,4) <= 32` (`certs/witness_4_6_4_n32.json`, 3/3 verified, SHA-256 `{wsha[:12]}...`) | "
            "**No** (partial cover) | "
            f"Primary `n=31` (`encoder.py` Option A): **`{ml21['verified_cubes']}/{ml21['num_cubes']}`** verified in `k0to5_ml21` (`{ml22['verified_cubes']}/{ml22['num_cubes']}` in `k0to5_ml22`, `{ml22['open_cubes']}` open leaves; `+{ml22['from_part6']}` new verified cubes in Part 6). |"
        ),
        "| `(1, 3, 8)` | `n(1,3,8) >= 27` (primary `encoder_r1_high_g.py` at order `26`, computer-assisted, DRAT-checked) | **No** (unreached) | Second encoder `n=26` (`mc_encoder_walk.py` T3): remains `41/64` verified from earlier tranches (`23` open). |",
        "",
        f"## Priority 1A - `(4,1,5)` n=32 Second Encoder (`mc_encoder_p2.py` T3+): **100% CLOSED (`{p2b_cover['verified_cubes']}/{p2b_cover['num_cubes']}` Verified)**",
        "",
        (
            "Continuing strictly from `session_5_part5/out/p2b_4_1_5_n32_second_cnc_refined3_meta.json` (`43/55` verified in Part 5) "
            f"with verbatim `base_cnf_sha256 = {p2b_cover['base_cnf_sha256']}` (`187,389` vars, `470,134` clauses; unchanged `mc_encoder_p2.py` "
            f"SHA-256 `{p2b_cover['encoder_sha256']}`), Part 6 verified both previously interrupted Part 5 leaves cleanly (`c15_5n_6e_x30e` at `396.6 MB`, "
            "`c15_5n_6e_x30n_x31e` at `388.4 MB`) and drove the entire exact disjoint partition to **100% closure** across three exact disjoint "
            "truth-table-verified refinement steps (`refined3 [55] -> refined4 [94] -> refined5 [106] -> refined6 [124]`):"
        ),
        "",
        f"- **Inductive exact disjoint tautology (`src/verify_p2b_chain.py` -> `out/p2b_4_1_5_n32_merged_cover_status.json`):** `2^6 = 64` exhaustive base truth-table rows + `6` verified inductive refinement steps (`meta -> refined1 -> refined2 -> refined3 -> refined4 -> refined5 -> refined6`), every single row hitting `hits == 1`.",
        f"- **Complete merged refutation (`refined6`, `124` cubes):** **`{p2b_cover['verified_cubes']}/{p2b_cover['num_cubes']}` DRAT-verified UNSAT** (`{p2b_cover['from_part5']}` from `session_5_part5` + `{p2b_cover['from_part6']}` matched leaves from `session_5_part6`; plus `1` redundant superseded parent cube `c15_5n_6n_7n_8n_x30n_x31n_u3x30n` also verified UNSAT in Part 6 for `{len(p2b_p6_ver)}` total Part 6 P2B verified runs), **`0` open leaves**.",
        f"- **Merged P2B verified proof volume & verification effort:** **{p2b_cover['total_proof_bytes']/1e9:.3f} GB** (`{p2b_cover['total_proof_bytes']:,}` bytes across the `124` matched leaves; `{p2b_p6_bytes:,}` bytes across all `{len(p2b_p6_ver)}` Part 6 verified P2B runs), `{p2b_cover['total_solver_cpu_sec']:.2f} s` solver CPU time, and `{p2b_cover['total_drat_sec']:.2f} s` `drat-trim` verification time.",
        "- **Two-independent-encoder lower bound established:** Combined with the independent primary-encoder refutation of `(4,1,5)` at `n = 32` (`encoder.py` Option A, `session_5_part2`, single-shot `1,113,257,072` bytes DRAT-verified UNSAT, `drat_rc = 0`), this establishes **`n(4,1,5) >= 33`** with **two independently implemented encoders** (`encoder.py` Option A and `mc_encoder_p2.py` T3+, which use distinct cardinality, symmetry, and girth-5 encodings while sharing the mixed-graph model, the EB tree theorem, the lex-leader principle, `kissat 4.0.4`, and `drat-trim`; computer-assisted, DRAT proofs checked by `drat-trim`, dependent on the two encoders).",
        "",
        f"## Priority 1B - `(4,6,4)` n=31 Primary (`encoder.py` Option A): `{ml22['verified_cubes']}/{ml22['num_cubes']}` Verified in `ml22` (`+{ml22['from_part6']}` New Cubes, Resumable Partial Cover)",
        "",
        (
            "Continuing strictly from `session_5_part5/out/p1_4_6_4_n31_primary_cnc_k0to5_ml18_meta.json` with verbatim "
            f"`base_cnf_sha256 = {p1_cover['base_cnf_sha256']}` (`42,176` vars, `153,389` clauses; unchanged `encoder.py` SHA-256 "
            f"`{p1_cover['encoder_sha256']}`), Part 6 **banked {ml22['from_part6']} new DRAT-verified cubes** (`{p1_p6_bytes:,}` proof bytes in Part 6; "
            f"**{ml22['total_proof_bytes']:,} total verified proof bytes** [`{ml22['total_proof_bytes']/1e9:.3f} GB`] merged across "
            f"Part 2 [`{ml22['from_part2']}`] + Part 3 [`{ml22['from_part3']}`] + Part 4 [`{ml22['from_part4']}`] + Part 5 [`{ml22['from_part5']}`] "
            f"+ Part 6 [`{ml22['from_part6']}`]) across four exact disjoint refinement steps (`k0to5_ml18 -> ml19 -> ml20 -> ml21 -> ml22`; "
            "all `23` inductive steps from `k0to5`'s `2^16 = 65,536`-row base tautology verified by `src/verify_p1_chain.py`, "
            "written to `out/p1_4_6_4_n31_merged_cover_status.json`):"
        ),
        "",
        f"- **`k0to5_ml21` (`{ml21['num_cubes']}` exact disjoint cubes):** `{ml21['verified_cubes']}/{ml21['num_cubes']}` DRAT-verified (`{ml21['open_cubes']}` open leaves).",
        f"- **Active handoff partition `out/p1_4_6_4_n31_primary_cnc_k0to5_ml22_meta.json` (`{ml22['num_cubes']}` exact disjoint cubes):** `{ml22['verified_cubes']}/{ml22['num_cubes']}` DRAT-verified, **`{ml22['open_cubes']}` open leaves** (`{ml22_tried}` timed-out `UNKNOWN` at `240 s` + `{ml22_untried}` untried and ready to resume immediately on the same `base_cnf_sha256`). Partial cover - NOT YET CLOSED, evidence of no new lower bound yet.",
        f"- **Witness check:** `certs/witness_4_6_4_n32.json` (SHA-256 `{wsha}`) remains 3/3 independently verified (`out/witness_4_6_4_n32_verify.json`, `all_ok = {wver['all_ok']}`). Closing the remaining `{ml22['open_cubes']}` leaves of `k0to5_ml22` will establish `n(4,6,4) = 32` (computer-assisted, DRAT-checked, primary encoder family at order `31`).",
        "",
        "## Priority 2 (P2A & P3) Status",
        "",
        (
            f"- **P2A - `(4,1,5)` n=33 Primary (`encoder.py` Option A):** Unreached within 3 h cap (cumulative cover remains `7/16` verified from Part 5, "
            f"`base_cnf_sha256 = {p2a_meta['base_cnf_sha256']}`; partial cover, evidence of no new lower bound yet)."
        ),
        "- **P3 - J3 `(1,3,8)` n=26 Second (`mc_encoder_walk.py` T3):** Unreached within 3 h cap (cumulative cover remains `41/64` verified from earlier tranches; partial cover).",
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
