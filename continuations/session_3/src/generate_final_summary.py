#!/usr/bin/env python3
"""Generate verified Markdown tables and exact separated counts directly from
out/results.jsonl, out/*_meta.json, out/h0_verification.json, out/p2_equiv.log,
and out/jobs/*/solver.log for REPORT.md and RESEARCH_REPORT.md."""

from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Tuple

TRANCHE_DIR = Path(__file__).resolve().parent.parent
OUT_DIR = TRANCHE_DIR / "out"
SRC_DIR = TRANCHE_DIR / "src"


def fmt_mb(b: int) -> str:
    return f"{b / 1e6:.1f}" if b else "0.0"


def load_jsonl(path: Path) -> List[Dict[str, Any]]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def parse_cpu_sec(tag: str) -> float:
    p = OUT_DIR / "jobs" / tag / "solver.log"
    if not p.exists():
        return 0.0
    m = re.search(r"c process-time:\s+.*\s+([0-9.]+)\s+seconds", p.read_text(encoding="utf-8", errors="replace"))
    return float(m.group(1)) if m else 0.0


def main() -> int:
    recs = load_jsonl(OUT_DIR / "results.jsonl")
    h0 = json.loads((OUT_DIR / "h0_verification.json").read_text(encoding="utf-8")) if (OUT_DIR / "h0_verification.json").exists() else []
    metas = {}
    for p in sorted(OUT_DIR.glob("*meta.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        metas[p.name] = d

    print(f"=== TOTAL JSONL LINES: {len(recs)} ===")
    unsat_ver = [r for r in recs if r["result"] == "UNSAT" and r.get("drat_verified")]
    sat_recs = [r for r in recs if r["result"] == "SAT"]
    unk_recs = [r for r in recs if r["result"] not in ("UNSAT", "SAT")]
    unsat_wall = sum(r["solve_sec"] for r in unsat_ver)
    unsat_cpu = sum(parse_cpu_sec(r["tag"]) for r in unsat_ver)
    unsat_drat = sum(r["drat_sec"] for r in unsat_ver)
    unk_wall = sum(r["solve_sec"] for r in unk_recs)
    unk_cpu = sum(parse_cpu_sec(r["tag"]) for r in unk_recs)
    tot_bytes = sum(r["proof_bytes"] for r in unsat_ver)
    print(
        f"UNSAT verified: {len(unsat_ver)} (solve={unsat_wall:.2f}s wall / {unsat_cpu:.2f}s CPU, "
        f"drat={unsat_drat:.2f}s, verified_proof_bytes={tot_bytes:,} [{tot_bytes / 1e9:.3f} GB])"
    )
    print(
        f"SAT: {len(sat_recs)}, UNKNOWN: {len(unk_recs)} "
        f"(solve={unk_wall:.2f}s wall / {unk_cpu:.2f}s CPU; "
        f"time_limit={sum(1 for r in unk_recs if r.get('solver_rc') == 0)}, "
        f"sig15={sum(1 for r in unk_recs if r.get('solver_rc') == -15)})"
    )

    print("\n=== H0 VERIFICATION ===")
    for e in h0:
        ins = e["instance"]
        v = e["verification"]
        print(
            f"({ins['r']},{ins['z']},{ins['g']}) n={ins['n']} | {e['cert_file']} | sha256={e['cert_sha256'][:12]} "
            f"| E={e['num_edges']} A={e['num_arcs']} | all_ok={v['all_ok']} "
            f"| verifier={v['verifier_py'].get('ok')} | brute={v['verify_witness_bruteforce_py'].get('stdout')} "
            f"| mc_graph={v['mc_graph_py'].get('message')}"
        )

    print("\n=== ALL STANDALONE RUNS ===")
    print("| Goal | Instance | Encoder family | Tier / Options | Result | Wall (s) | CPU (s) | Check (s) | Proof (MB) | Proof bytes | Verified |")
    print("|---|---|---|---|---|---:|---:|---:|---:|---:|---|")
    for r in recs:
        if r.get("cnc_parent"):
            continue
        ins = r["instance"]
        inst = f"({ins['r']},{ins['z']},{ins['g']}) n={ins['n']}"
        fam_label = "second (variant)" if r["encoder_file"] == "mc_encoder_p2.py" else r["encoder_family"]
        ver = "YES" if r.get("drat_verified") else (
            "SAT (3/3)" if (r["result"] == "SAT" and r.get("sat_verification", {}).get("all_ok")) else "no"
        )
        print(
            f"| {r['goal']} | {inst} | {fam_label} | `{r['encoder_file']}` / {r['tier_or_options']} "
            f"| {r['result']} | {r['solve_sec']:.2f} | {parse_cpu_sec(r['tag']):.2f} | {r['drat_sec']:.2f} | {fmt_mb(r['proof_bytes'])} | {r['proof_bytes']:,} | {ver} |"
        )

    print("\n=== CNC SUMMARY BY BASE INSTANCE ===")
    cubes_by_inst: Dict[Tuple, List[Dict[str, Any]]] = defaultdict(list)
    for r in recs:
        if r.get("cnc_parent"):
            ins = r["instance"]
            key = (r["goal"], ins["r"], ins["z"], ins["g"], ins["n"], r["encoder_family"], r["encoder_file"])
            cubes_by_inst[key].append(r)

    for key, cs in sorted(cubes_by_inst.items()):
        goal, r, z, g, n, fam, enc = key
        ver_by_cube = {}
        for c in cs:
            ck = tuple(c["cube"])
            if c["result"] == "UNSAT" and c.get("drat_verified"):
                ver_by_cube[ck] = c
        matching = [
            (name, m) for name, m in metas.items()
            if (m["instance"]["r"], m["instance"]["z"], m["instance"]["g"], m["instance"]["n"], m["encoder_family"]) == (r, z, g, n, fam)
        ]
        unsat_cs = [c for c in cs if c["result"] == "UNSAT" and c.get("drat_verified")]
        unk_cs = [c for c in cs if c["result"] not in ("UNSAT", "SAT")]
        u_w = sum(c["solve_sec"] for c in unsat_cs)
        u_d = sum(c["drat_sec"] for c in unsat_cs)
        u_b = sum(c["proof_bytes"] for c in unsat_cs)
        k_w = sum(c["solve_sec"] for c in unk_cs)
        print(
            f"\nInstance ({r},{z},{g}) n={n} [{goal}, {fam}, {enc}]: {len(cs)} cube runs, "
            f"{len(ver_by_cube)} distinct verified cubes, unsat_solve={u_w:.2f}s, drat={u_d:.2f}s, "
            f"unknown_solve={k_w:.2f}s, verified_bytes={u_b:,} ({fmt_mb(u_b)} MB)"
        )
        for name, m in matching:
            need = [tuple(cb) for cb in m["cubes"]]
            have = sum(1 for cb in need if cb in ver_by_cube)
            missing_idx = [i for i, cb in enumerate(need) if cb not in ver_by_cube]
            if have == len(need):
                cov_recs = [ver_by_cube[cb] for cb in need]
                cs_s = sum(x["solve_sec"] for x in cov_recs)
                cs_c = sum(parse_cpu_sec(x["tag"]) for x in cov_recs)
                cs_d = sum(x["drat_sec"] for x in cov_recs)
                cs_b = sum(x["proof_bytes"] for x in cov_recs)
                print(
                    f"  META {name}: COMPLETE {have}/{len(need)} (tautology={m.get('tautological_cover_verified')}) "
                    f"covering solve={cs_s:.2f}s wall / {cs_c:.2f}s CPU drat={cs_d:.2f}s proof={fmt_mb(cs_b)} MB ({cs_b:,} bytes)"
                )
            else:
                print(f"  META {name}: UNKNOWN (incomplete cover: {have} of {len(need)} refuted; missing indices={missing_idx})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
