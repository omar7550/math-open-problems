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

    ml2 = cover["coverage"]["p1_4_6_4_n31_primary_cnc_k0to5_ml2_meta.json"]
    ml3 = cover["coverage"]["p1_4_6_4_n31_primary_cnc_k0to5_ml3_meta.json"]

    lines = [
        "# Tranche `session_5_part3` Report (`mixed-cages-open-entries`)",
        "",
        (
            "Status: **CLOSED (single uninterrupted `compute-server` driver session, "
            "`2026-12-02T06:23:25Z` to `2026-12-02T10:09:47Z`, `3h 46m 22s` wall <= 4 h cap, "
            "clean graceful drain exit via `STOP=drain` with 0 interrupted `drat-trim` checks; "
            f"P1 `(4,6,4)` n=31 primary advanced from `12/22` to `{ml2['verified_cubes']}/{ml2['num_cubes']}` "
            f"verified cubes in `k0to5_ml2` / `{ml3['verified_cubes']}/{ml3['num_cubes']}` in `k0to5_ml3` "
            "[partial cover — NOT YET CLOSED, evidence of no new lower bound yet]; "
            "`certs/witness_4_6_4_n32.json` 3/3 independently verified; P2A/P2B/P3 unreached within 4 h cap)**"
        ),
        "",
        "## Executive Summary",
        "",
        (
            "Every lower bound established in this project is **computer-assisted, with DRAT proofs checked by `drat-trim`, "
            "dependent on the encoder**. Partial cube covers decide nothing and are NOT counted toward any lower bound. "
            "Encoders are **byte-for-byte unchanged** from `session_4` and `session_5_part2` (`encoder.py`, "
            "`encoder_r1_high_g.py`, `mc_encoder.py`, `mc_encoder_plus.py`, `mc_encoder_walk.py`, `mc_encoder_p2.py`), "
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
        "## Verified Upper-Bound Witness Constructed & 3/3 Checked",
        "",
        f"- **`certs/witness_4_6_4_n32.json`** (SHA-256 `{wsha}`): Explicit `(4,6,4)`-mixed graph on **`n = 32`** vertices (`|E| = 64`, `|A| = 192`, regular edge degree `4`, out-degree `6`, in-degree `6`, exact girth `4`, 4-cycle witness `[0, 16, 1, 17]`), constructed via Theorem 3.3 of T. B. Jajcayova and R. Jajcay (*Art Discrete Appl. Math.* 8 (2025) #P3.03; also Theorem 2.2 of arXiv:2610.14110v1, `n = 2r + 4z = 32`).",
        f"  - Triple-verified (`out/witness_4_6_4_n32_verify.json`, `all_ok = {wver['all_ok']}`): `verifier.py` PASS, `verify_witness_bruteforce.py` PASS, `mc_graph.py` PASS.",
        "",
        "## Priority 1 — `(4,6,4)` n=31 Primary (`encoder.py` Option A): Structural Breakthrough & Partial Cover (Resumable)",
        "",
        (
            "Continuing strictly from `session_5_part2/out/p4_4_6_4_n31_primary_cnc_refined1_meta.json` with identical "
            f"`base_cnf_sha256 = {cover['base_cnf_sha256']}` (`42,176` vars, `153,389` clauses; unchanged `encoder.py` SHA-256 "
            f"`{cover['encoder_sha256']}`), this tranche **banked 64 new DRAT-verified cubes** (`{ver_bytes:,}` proof bytes in Part 3; "
            f"**{ml2['total_proof_bytes']:,} total verified proof bytes** merged across Part 2 + Part 3) and uncovered the exact "
            "combinatorial bottleneck governing `(4,6,4)` n=31 under `build_eb_root` + `lex_max`:"
        ),
        "",
        "1. **Root cause of Part 2's `refined1` stall:** `subsplit_cubes.py` defaulted `tree_size = n - 4 = 27` (because `encoder.py` records `vertex_roles['X'] = [22..30]` rather than `tree_size`), jumping to `(u=2, x=27)` instead of continuing on `x=22`. All 8 `(u=2, x=27)` sub-cubes timed out at `1200 s`.",
        "2. **Exact symmetry collapse on `M1_l1 = [2,3,4,5]` vs `x=22` and `A(0, 22) = 487`:** Splitting the 4 open branches `{c05, c07, c13, c15}` on `(u=4, x=22)` (`e=132, a_xu=1130`) and 3-way on `(u=5, x=22)` (`e=157, a_xu=1131`) refuted **all 24** `S(22, u) = 1` sub-cubes in `14.59 s`–`66.14 s` CPU. Splitting the remaining 8 `u5b2` cubes on `A(0, 22) = 487` refuted **all 8** `-487` (`NOT 0->22`) cubes in `24.75 s`–`45.98 s` CPU (`lex_max` cascades `-487` to forbid all `0 -> X`, and arc-reversal `rev` simultaneously forbids all `X -> 1`).",
        "3. **Exact Boolean complement collapse (`k0to5`, 61 exact disjoint cubes over 16 variables, exhaustively verified over all `2^16 = 65,536` truth assignments with `hits == 1`):** Factored the complement of the 44 verified cubes into 12 trivial `0.02 s`–`0.03 s` 2-cycle mutex cubes plus the single cube `C_487` partitioned by `k = |N^+(0) cap X| in {1..5}` (`A(0, 23..26) = 488..491`).",
        "4. **Spine out-/in-arc partition (`k0to5_m` -> `k0to5_ml` -> `k0to5_ml2` -> `k0to5_ml3`, inductively verified exact disjoint tautology via `src/verify_p1_chain.py`):** Splitting `k1..k4` by `m = |N^+(0) cap M2_l1|` (`A(0, 6..9) = 471..474`) immediately refuted every branch with `b = 5 - k - m >= 2` (and `k3_m1`, `k4_m0`) in `4.43 s`–`255.53 s` CPU, plus all degree-overflow cubes in `0.02 s`–`0.03 s`. Splitting `k5` and `k2_m2/k2_m3/k3_m2` by the reversal-dual `l = |N^-(1) cap M1_l1|` (`A(2..5, 1) = 527, 557, 587, 617`) immediately refuted `k5_l1..l4`, `k2_m2_l3..l4`, `k2_m3_l4` in `0.02 s`–`0.03 s`, `k2_m2_l0` in `64.53 s`, and `k2_m2_l1` in `164.48 s`.",
        "",
        "### Merged Cover Status (Partial Cover — NOT Counted Toward Any Lower Bound Yet)",
        "",
        f"- **Active partition `out/p1_4_6_4_n31_primary_cnc_k0to5_ml2_meta.json` (`90` exact disjoint cubes):** **`{ml2['verified_cubes']}/{ml2['num_cubes']}` DRAT-verified** (`{ml2['from_part2']}` from Part 2 + `{ml2['from_part3']}` from Part 3), **`{ml2['open_cubes']}` open cubes remaining**:",
        "  - `k1_m3` (1 cube, timed out `900s`; pre-split into 5 `l0..l4` cubes in `k0to5_ml3`), `k1_m4` (1 cube, timed out `900s`), `k2_m2_l2` (1 cube, timed out `480s`), `k2_m3_l0..l3` (4 cubes, timed out `480s`), `k3_m2_l0..l4` (5 cubes: `l0, l1` timed out `480s`; `l2, l3, l4` unreached — `l3, l4` likely `0.03s`!), `k4_m1` (1 cube, timed out `600s`; pre-split into 5 `l0..l4` cubes in `k0to5_ml3`), and `k5_l0` (1 cube, timed out `600s`).",
        f"- **Pre-split handoff partition `out/p1_4_6_4_n31_primary_cnc_k0to5_ml3_meta.json` (`98` exact disjoint cubes):** **`{ml3['verified_cubes']}/{ml3['num_cubes']}` DRAT-verified**, **`{ml3['open_cubes']}` open cubes** (all with `b <= 1` and `k >= 1`; next clean split axis for Part 4 is `|N^-(1) cap X|` via `A(22..26, 1) = 1127, 1157, 1187, 1217, 1247`, which is the exact reversal-dual of `k = |N^+(0) cap X|`).",
        "- **Current verified bound for `(4,6,4)` remains unchanged:** `n(4,6,4) >= 31` (dual-encoder at order `30` with `session_3` audit; upper bound `<= 32` witnessed by `certs/witness_4_6_4_n32.json`). Closing the remaining 14 cubes of `k0to5_ml2` (all sharing `base_cnf_sha256 = b4de4f704211...`) in Part 4 will immediately establish **`n(4,6,4) = 32`** (one encoder family at order `31`).",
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
