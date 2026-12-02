#!/usr/bin/env python3
"""Render REPORT.md / RESEARCH_REPORT.md (via build_reports) or print verified
summary tables directly from out/results.jsonl, out/*_meta.json,
out/jobs/*/solver.log, and lint outputs for wording and path hygiene."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional

sys.dont_write_bytecode = True
import build_reports

TRANCHE_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = TRANCHE_DIR / "src"
OUT_DIR = TRANCHE_DIR / "out"
CERTS_DIR = TRANCHE_DIR / "certs"


def load_results() -> List[Dict[str, Any]]:
    p = OUT_DIR / "results.jsonl"
    if not p.exists():
        return []
    return [json.loads(line) for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]


def load_cnc_metas() -> Dict[str, Dict[str, Any]]:
    metas: Dict[str, Dict[str, Any]] = {}
    for p in sorted(OUT_DIR.glob("*_cnc_meta.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        metas[d["cnc_parent"]] = d
    return metas


def parse_cpu_sec(tag: str) -> float:
    p = OUT_DIR / "jobs" / tag / "solver.log"
    if not p.exists():
        return 0.0
    m = re.search(r"c process-time:\s+.*\s+([0-9.]+)\s+seconds", p.read_text(encoding="utf-8", errors="replace"))
    return float(m.group(1)) if m else 0.0


def summarize_cnc(recs: List[Dict[str, Any]], metas: Dict[str, Dict[str, Any]]) -> Dict[str, Dict[str, Any]]:
    by_parent: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for r in recs:
        cp = r.get("cnc_parent")
        if cp:
            by_parent[cp].append(r)
    out: Dict[str, Dict[str, Any]] = {}
    for cp, meta in metas.items():
        cubes = by_parent.get(cp, [])
        n_total = meta["num_cubes"]
        ver_set = {tuple(c["cube"]) for c in cubes if c["result"] == "UNSAT" and c.get("drat_verified") and c.get("cube") is not None}
        n_unsat_ver = sum(1 for cb in meta["cubes"] if tuple(cb) in ver_set)
        n_sat = sum(1 for c in cubes if c["result"] == "SAT")
        n_unk = sum(1 for c in cubes if c["result"] not in ("SAT", "UNSAT"))
        total_solve = round(sum(c["solve_sec"] for c in cubes), 2)
        total_cpu = round(sum(parse_cpu_sec(c["tag"]) for c in cubes), 2)
        total_drat = round(sum(c["drat_sec"] for c in cubes), 2)
        total_bytes = sum(c["proof_bytes"] for c in cubes if c.get("drat_verified"))
        if n_sat > 0:
            status = "SAT"
        elif n_unsat_ver == n_total:
            status = f"UNSAT ({n_unsat_ver}/{n_total} cubes)"
        else:
            status = "UNKNOWN"
        goal = cubes[0]["goal"] if cubes else ("H1" if cp.startswith("h1_") else ("H2" if cp.startswith("h2_") else "H3"))
        out[cp] = {
            "meta": meta,
            "goal": goal,
            "status": status,
            "completed_cubes": len(cubes),
            "num_cubes": n_total,
            "unsat_verified": n_unsat_ver,
            "sat": n_sat,
            "unknown": n_unk,
            "solve_sec": total_solve,
            "cpu_sec": total_cpu,
            "drat_sec": total_drat,
            "proof_bytes": total_bytes,
            "cubes": cubes,
        }
    return out


def fmt_mb(b: int) -> str:
    return f"{b / 1e6:.1f}" if b else "0.0"


def render_table(recs: List[Dict[str, Any]], cnc_summary: Dict[str, Dict[str, Any]]) -> str:
    lines = [
        "| Goal | Instance | Encoder family | Encoder / Tier | Result | Wall (s) | CPU (s) | Check (s) | Proof (MB) | Verified |",
        "|---|---|---|---|---|---:|---:|---:|---:|---|",
    ]
    for r in recs:
        if r.get("cnc_parent"):
            continue
        ins = r["instance"]
        inst_str = f"({ins['r']},{ins['z']},{ins['g']}) n={ins['n']}"
        res_str = r["result"] + (" (superseded)" if r.get("superseded") else "")
        fam_label = "second (variant)" if r["encoder_file"] == "mc_encoder_p2.py" else r["encoder_family"]
        ver = "YES" if r.get("drat_verified") else (
            "SAT (3/3 verifiers)" if (r["result"] == "SAT" and r.get("sat_verification", {}).get("all_ok")) else "no"
        )
        lines.append(
            f"| {r['goal']} | {inst_str} | {fam_label} | `{r['encoder_file']}` ({r['tier_or_options']}) "
            f"| {res_str} | {r['solve_sec']:.2f} | {parse_cpu_sec(r['tag']):.2f} | {r['drat_sec']:.2f} | {fmt_mb(r['proof_bytes'])} | {ver} |"
        )
    for cp, cs in sorted(cnc_summary.items()):
        m = cs["meta"]
        ins = m["instance"]
        inst_str = f"({ins['r']},{ins['z']},{ins['g']}) n={ins['n']}"
        ver = "YES (all cubes + tautology)" if cs["status"].startswith("UNSAT") else (
            "SAT" if cs["status"] == "SAT" else "no (incomplete cover)"
        )
        lines.append(
            f"| {cs['goal']} (CnC) | {inst_str} | {m['encoder_family']} | `{m['encoder_file']}` ({cs['num_cubes']} cubes) "
            f"| {cs['status']} | {cs['solve_sec']:.2f} | {cs['cpu_sec']:.2f} | {cs['drat_sec']:.2f} | {fmt_mb(cs['proof_bytes'])} | {ver} |"
        )
    return "\n".join(lines)


def lint_text(text: str, label: str) -> List[str]:
    return build_reports.lint_text(text, label)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lint-files", nargs="*", default=[])
    ap.add_argument("--print-table", action="store_true")
    ap.add_argument("--write-reports", action="store_true", help="Regenerate REPORT.md and RESEARCH_REPORT.md")
    args = ap.parse_args()

    if args.write_reports:
        rc = build_reports.main()
        if rc != 0:
            return rc

    recs = load_results()
    metas = load_cnc_metas()
    cnc_sum = summarize_cnc(recs, metas)

    if args.print_table:
        print(render_table(recs, cnc_sum))

    unsat_recs = [r for r in recs if r["result"] == "UNSAT" and r.get("drat_verified")]
    sat_recs = [r for r in recs if r["result"] == "SAT"]
    unk_recs = [r for r in recs if r["result"] not in ("SAT", "UNSAT")]
    total_bytes = sum(r["proof_bytes"] for r in unsat_recs)
    unsat_wall = sum(r["solve_sec"] for r in unsat_recs)
    unsat_cpu = sum(parse_cpu_sec(r["tag"]) for r in unsat_recs)
    unsat_drat = sum(r["drat_sec"] for r in unsat_recs)
    unk_wall = sum(r["solve_sec"] for r in unk_recs)
    unk_cpu = sum(parse_cpu_sec(r["tag"]) for r in unk_recs)
    print(
        f"Summary: {len(recs)} jsonl lines ({len(unsat_recs)} UNSAT verified, {len(sat_recs)} SAT, {len(unk_recs)} UNKNOWN), "
        f"unsat_solve={unsat_wall:.2f}s wall ({unsat_cpu:.2f}s CPU), drat={unsat_drat:.2f}s, "
        f"unknown_solve={unk_wall:.2f}s wall ({unk_cpu:.2f}s CPU), "
        f"verified_proof_bytes={total_bytes} ({total_bytes / 1e9:.3f} GB), cnc_sets={len(metas)}"
    )

    all_issues: List[str] = []
    for f in args.lint_files:
        p = Path(f)
        if p.exists():
            all_issues.extend(lint_text(p.read_text(encoding="utf-8"), p.name))
    if all_issues:
        print("LINT ISSUES:")
        for iss in all_issues:
            print("  -", iss)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
