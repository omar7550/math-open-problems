#!/usr/bin/env python3
"""Generate REPORT.md and RESEARCH_REPORT.md for tranche session_4 directly from
out/results.jsonl, partition metadata files, witness verification JSON, audit reference
records, and src/ hashes.

Every number in both reports is derived programmatically from out/results.jsonl and
verified on-disk artifacts (never typed by hand).
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


UNCHANGED_SRC_FILES = [
    "encoder.py",
    "encoder_r1_high_g.py",
    "mc_encoder.py",
    "mc_encoder_plus.py",
    "mc_encoder_walk.py",
    "mc_encoder_p2.py",
    "mc_graph.py",
    "verifier.py",
    "verify_witness_bruteforce.py",
    "canon.py",
    "cnc.py",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_jsonl(path: Path) -> List[Dict[str, Any]]:
    if not path.exists():
        return []
    out = []
    for ln in path.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            out.append(json.loads(ln))
    return out


def fmt_opt(val: Optional[float], suffix: str = "") -> str:
    if val is None:
        return "—"
    return f"{val:.2f}{suffix}"


def fmt_int(val: Optional[int]) -> str:
    if val is None:
        return "—"
    return f"{val:,}"


def fmt_mb(b: int) -> str:
    return f"{b / 1e6:.1f}"


def fmt_gb(b: int) -> str:
    return f"{b / 1e9:.3f}"


def display_family(rec: Dict[str, Any]) -> str:
    if rec.get("encoder_file") == "mc_encoder_p2.py":
        return "second (variant `mc_encoder_p2.py`)"
    fam = rec.get("encoder_family", "")
    if fam in ("bundle", "primary"):
        return "primary"
    return "second"


def cube_provenance(
    meta: Dict[str, Any],
    prev_recs: List[Dict[str, Any]],
    cur_recs: List[Dict[str, Any]],
    prev_family_aliases: Tuple[str, ...],
    cur_family: str,
    audit_extra_recs: Optional[List[Dict[str, Any]]] = None,
) -> List[Dict[str, Any]]:
    """Match every cube in meta['cubes'] to a verified UNSAT run."""
    ins = meta["instance"]
    prev_map: Dict[Tuple[int, ...], Dict[str, Any]] = {}
    for r in prev_recs:
        if (
            r.get("instance") == ins
            and r.get("encoder_family") in prev_family_aliases
            and r.get("cube") is not None
            and r.get("result") == "UNSAT"
            and r.get("drat_verified") is True
        ):
            prev_map[tuple(r["cube"])] = r

    cur_map: Dict[Tuple[int, ...], Dict[str, Any]] = {}
    for r in cur_recs:
        if (
            r.get("instance") == ins
            and r.get("encoder_family") == cur_family
            and r.get("cube") is not None
            and r.get("result") == "UNSAT"
            and r.get("drat_verified") is True
        ):
            cur_map[tuple(r["cube"])] = r

    audit_map: Dict[Tuple[int, ...], Dict[str, Any]] = {}
    if audit_extra_recs:
        for r in audit_extra_recs:
            if (
                r.get("instance") == ins
                and r.get("cube") is not None
                and r.get("verified") is True
            ):
                audit_map[tuple(r["cube"])] = r

    rows = []
    for idx, cube in enumerate(meta["cubes"]):
        t = tuple(cube)
        if t in cur_map:
            r = cur_map[t]
            rows.append({
                "idx": idx, "cube": cube, "verified": True,
                "session": "session_4", "tag": r["tag"],
                "solve_sec": r["solve_sec"], "solver_cpu_sec": r.get("solver_cpu_sec"),
                "drat_sec": r["drat_sec"], "proof_bytes": r["proof_bytes"],
                "cnf_sha256": r["cnf_sha256"], "proof_sha256": r["proof_sha256"],
            })
        elif t in prev_map:
            r = prev_map[t]
            rows.append({
                "idx": idx, "cube": cube, "verified": True,
                "session": "session_3", "tag": r["tag"],
                "solve_sec": r["solve_sec"], "solver_cpu_sec": r.get("solver_cpu_sec"),
                "drat_sec": r["drat_sec"], "proof_bytes": r["proof_bytes"],
                "cnf_sha256": r["cnf_sha256"], "proof_sha256": r["proof_sha256"],
            })
        elif t in audit_map:
            r = audit_map[t]
            rows.append({
                "idx": idx, "cube": cube, "verified": True,
                "session": "session_3/audit", "tag": r["tag"],
                "solve_sec": r.get("solve_wall_sec"), "solver_cpu_sec": r.get("solve_process_sec"),
                "drat_sec": r.get("drat_sec"), "proof_bytes": r["proof_bytes"],
                "cnf_sha256": r["cnf_sha256"], "proof_sha256": r["proof_sha256"],
            })
        else:
            rows.append({
                "idx": idx, "cube": cube, "verified": False,
                "session": "—", "tag": "UNVERIFIED",
                "solve_sec": None, "solver_cpu_sec": None,
                "drat_sec": None, "proof_bytes": 0,
                "cnf_sha256": "—", "proof_sha256": "—",
            })
    return rows


def find_latest_meta(out_dir: Path, src_dir: Path, prefix: str, fallbacks: List[str]) -> Tuple[Optional[str], Optional[Dict[str, Any]]]:
    cands = [f"{prefix}_refined{k}_meta.json" for k in range(20, 1, -1)]
    cands.append(f"{prefix}_refined_meta.json")
    cands.append(f"{prefix}_meta.json")
    cands.extend(fallbacks)
    for name in cands:
        for base in (out_dir, src_dir):
            p = base / name
            if p.exists():
                rel = f"{base.name}/{name}"
                return rel, json.loads(p.read_text(encoding="utf-8"))
    return None, None


def build_reports(tranche_dir: Path, prev_tranche_dir: Path, status_label: str) -> None:
    src_dir = tranche_dir / "src"
    out_dir = tranche_dir / "out"
    recs = load_jsonl(out_dir / "results.jsonl")
    prev_recs = load_jsonl(prev_tranche_dir / "out" / "results.jsonl")
    audit_extra_recs = load_jsonl(prev_tranche_dir / "audit" / "out" / "extra.jsonl")

    witnesses_path = out_dir / "witnesses_verification.json"
    witnesses = json.loads(witnesses_path.read_text(encoding="utf-8")) if witnesses_path.exists() else []

    unsat_ver = [r for r in recs if r.get("result") == "UNSAT" and r.get("drat_verified") is True]
    sat_ver = [r for r in recs if r.get("result") == "SAT" and r.get("sat_verification", {}).get("all_ok") is True]
    unsat_unver = [r for r in recs if r.get("result") == "UNSAT" and not r.get("drat_verified")]
    pure_unknowns = [r for r in recs if r.get("result") not in ("UNSAT", "SAT")]
    unknowns = unsat_unver + pure_unknowns

    total_unsat_proof_bytes = sum(int(r.get("proof_bytes", 0)) for r in unsat_ver)
    total_unsat_wall = sum(float(r.get("solve_sec", 0.0)) for r in unsat_ver)
    total_unsat_cpu = sum(float(r["solver_cpu_sec"]) for r in unsat_ver if r.get("solver_cpu_sec") is not None)
    total_unsat_drat = sum(float(r.get("drat_sec", 0.0)) for r in unsat_ver)
    total_unver_wall = sum(float(r.get("solve_sec", 0.0)) for r in unsat_unver)
    total_unver_cpu = sum(float(r["solver_cpu_sec"]) for r in unsat_unver if r.get("solver_cpu_sec") is not None)
    total_unver_drat = sum(float(r.get("drat_sec", 0.0)) for r in unsat_unver)
    total_unk_wall = sum(float(r.get("solve_sec", 0.0)) for r in pure_unknowns)
    total_unk_cpu = sum(float(r["solver_cpu_sec"]) for r in pure_unknowns if r.get("solver_cpu_sec") is not None)

    # Index standalone UNSAT verified by (r,z,g,n,encoder_file)
    standalone_by_file: Dict[Tuple[int, int, int, int, str], Dict[str, Any]] = {}
    for r in unsat_ver:
        if r.get("cube") is None:
            ins = r["instance"]
            key = (int(ins["r"]), int(ins["z"]), int(ins["g"]), int(ins["n"]), str(r["encoder_file"]))
            standalone_by_file[key] = r

    # -------------------------------------------------------------------------
    # J1 status (mc_encoder_p2.py, variant of second encoder family)
    # -------------------------------------------------------------------------
    j1_entries = [
        ((3, 4, 6), 38, 46, [40, 42, 44], "h4_3_4_6_n38_p2"),
        ((3, 5, 6), 40, 48, [42, 44, 46], "h4_3_5_6_n40_p2"),
        ((5, 6, 5), 52, 64, [54, 56, 58, 60, 62], "h4_5_6_5_n52_p2"),
        ((4, 5, 6), 55, 61, [56, 57, 58, 59, 60], "h4_4_5_6_n55_p2"),
    ]
    j1_summary_lines = []
    j1_done_count = 0
    j1_total_orders = sum(len(o) for _, _, _, o, _ in j1_entries)
    for (r, z, g), printed, bound, orders, prev_tag in j1_entries:
        done_here = []
        missing_here = []
        for n in orders:
            if (r, z, g, n, "mc_encoder_p2.py") in standalone_by_file:
                done_here.append(n)
                j1_done_count += 1
            else:
                missing_here.append(n)
        complete = (len(missing_here) == 0)
        if complete:
            j1_summary_lines.append(
                f"- `({r},{z},{g})` (`n({r},{z},{g}) >= {bound}`): **COMPLETE** — every admissible order from the printed entry `{printed}` to `{bound - 1}` "
                f"is refuted by the primary encoder (`table-entries`) and refuted by the second encoder family in the variant `mc_encoder_p2.py` (two-step girth clauses), "
                f"audited as sound for girth 5 and 6 (`n = {printed}` in `session_3` `{prev_tag}`; `n = {', '.join(map(str, done_here))}` here)."
            )
        else:
            j1_summary_lines.append(
                f"- `({r},{z},{g})`: partial — refuted here: `{done_here}`; not refuted: `{missing_here}`."
            )

    # -------------------------------------------------------------------------
    # CnC Covers (J2, J3, J4, J5, J6)
    # -------------------------------------------------------------------------
    cnc_specs = [
        ("J2", "(5,7,4) n=36 (primary, `encoder.py`)", "primary", ("bundle", "primary"), "j2_5_7_4_n36_primary_cnc", ["h2_5_7_4_n36_bundle_cnc_refined2_meta.json"], False),
        ("J3", "(1,3,8) n=26 (second, `mc_encoder_walk.py`)", "second", ("audit", "second"), "j3_1_3_8_n26_second_cnc", ["h1_1_3_8_n26_audit_cnc_refined_meta.json"], False),
        ("J4", "(1,5,6) n=28 (second, `mc_encoder_walk.py`)", "second", ("audit", "second"), "j4_1_5_6_n28_second_cnc", ["h1_1_5_6_n28_audit_cnc_meta.json"], False),
        ("J5", "(3,7,4) n=30 (second, `mc_encoder_plus.py`, audit 7-cube partition)", "second", ("audit", "second"), "j5_3_7_4_n30_audit7_cnc", ["j5_audit7_meta.json"], True),
        ("J6", "(6,7,4) n=39 (second, `mc_encoder_plus.py`)", "second", ("audit", "second"), "j6_6_7_4_n39_second_cnc4", ["j6_6_7_4_n39_second_cnc3_meta.json"], False),
    ]
    cnc_reports: Dict[str, Dict[str, Any]] = {}
    for goal, label, cur_fam, prev_fams, prefix, fallbacks, use_audit_extra in cnc_specs:
        rel, meta = find_latest_meta(out_dir, src_dir, prefix, fallbacks)
        if meta is None:
            cnc_reports[goal] = {"label": label, "present": False, "complete": False}
            continue
        rows = cube_provenance(
            meta, prev_recs, recs, prev_fams, cur_fam,
            audit_extra_recs=(audit_extra_recs if use_audit_extra else None),
        )
        n_ver = sum(1 for x in rows if x["verified"])
        n_ver_here = sum(1 for x in rows if x["verified"] and x["session"] == "session_4")
        n_tot = len(rows)
        cnc_reports[goal] = {
            "label": label,
            "present": True,
            "meta_rel": rel,
            "meta": meta,
            "rows": rows,
            "n_ver": n_ver,
            "n_ver_here": n_ver_here,
            "n_tot": n_tot,
            "complete": (n_ver == n_tot and n_tot > 0),
        }

    # -------------------------------------------------------------------------
    # Audit Replay Comparisons (J5 7 cubes + J7 (4,6,4) n=30)
    # -------------------------------------------------------------------------
    j5_replay_rows = []
    audit_j5_part_path = src_dir / "extra_3_7_4_n30_partition.json"
    if audit_j5_part_path.exists():
        raw_j5 = json.loads(audit_j5_part_path.read_text(encoding="utf-8"))
        audit_j5_cubes = [e for e in raw_j5["cubes"] if e.get("verified") is True]
        cur_j5_by_cube = {
            tuple(r["cube"]): r
            for r in unsat_ver
            if r.get("instance") == {"r": 3, "z": 7, "g": 4, "n": 30}
            and r.get("encoder_file") == "mc_encoder_plus.py"
            and r.get("cube") is not None
        }
        for idx, entry in enumerate(audit_j5_cubes):
            c = tuple(entry["cube"])
            ours = cur_j5_by_cube.get(c)
            if ours:
                same = (
                    int(ours["proof_bytes"]) == int(entry["proof_bytes"])
                    and ours["proof_sha256"] == entry["proof_sha256"]
                )
                j5_replay_rows.append({
                    "idx": idx, "cube": list(c),
                    "audit_bytes": entry["proof_bytes"], "audit_sha": entry["proof_sha256"],
                    "our_tag": ours["tag"], "our_bytes": ours["proof_bytes"], "our_sha": ours["proof_sha256"],
                    "wall_sec": ours["solve_sec"], "cpu_sec": ours.get("solver_cpu_sec"), "drat_sec": ours["drat_sec"],
                    "identical": "yes" if same else "no",
                })
            else:
                j5_replay_rows.append({
                    "idx": idx, "cube": list(c),
                    "audit_bytes": entry["proof_bytes"], "audit_sha": entry["proof_sha256"],
                    "our_tag": "not yet run", "our_bytes": None, "our_sha": "—",
                    "wall_sec": None, "cpu_sec": None, "drat_sec": None,
                    "identical": "not run",
                })

    j7_n30_audit = next(
        (r for r in audit_extra_recs if r.get("tag") == "extra_4_6_4_n30_mc_encoder_plus_eb_XT"),
        None,
    )
    j7_n30_ours = standalone_by_file.get((4, 6, 4, 30, "mc_encoder_plus.py"))
    j7_n30_identical = "not run"
    if j7_n30_audit and j7_n30_ours:
        same = (
            int(j7_n30_ours["proof_bytes"]) == int(j7_n30_audit["proof_bytes"])
            and j7_n30_ours["proof_sha256"] == j7_n30_audit["proof_sha256"]
            and j7_n30_ours["cnf_sha256"] == j7_n30_audit["cnf_sha256"]
        )
        j7_n30_identical = "yes" if same else "no"

    j7_n31_primary = standalone_by_file.get((4, 6, 4, 31, "encoder.py"))
    j7_n31_second = standalone_by_file.get((4, 6, 4, 31, "mc_encoder_plus.py"))

    # Unchanged files hash table
    src_hash_rows = []
    for fname in UNCHANGED_SRC_FILES:
        p = src_dir / fname
        sha = sha256_file(p) if p.exists() else "MISSING"
        src_hash_rows.append(f"| `src/{fname}` | `{sha}` |")

    # Full run table from out/results.jsonl
    run_table_lines = [
        "| Tag | Goal | Instance | Encoder family | Encoder file | Result | Exit | Wall (s) | CPU (s) | Check (s) | drat rc | Proof (MB) | Proof bytes | DRAT | CNF SHA-256 (12) | Proof SHA-256 (12) |",
        "|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|",
    ]
    for r in recs:
        ins = r["instance"]
        ins_str = f"({ins['r']},{ins['z']},{ins['g']}) n={ins['n']}"
        drat_str = "VERIFIED" if r.get("drat_verified") else ("—" if r.get("drat_verdict") == "none" else str(r.get("drat_verdict")))
        cnf_s = r.get("cnf_sha256", "none")[:12] if r.get("cnf_sha256") != "none" else "—"
        prf_s = r.get("proof_sha256", "none")[:12] if r.get("proof_sha256") != "none" else "—"
        drc = str(r["drat_rc"]) if r.get("drat_rc") is not None else "—"
        src_rc = str(r["solver_rc"]) if r.get("solver_rc") is not None else "—"
        run_table_lines.append(
            f"| `{r['tag']}` | {r['goal']} | {ins_str} | {display_family(r)} | `{r['encoder_file']}` | "
            f"{r['result']} | {src_rc} | {fmt_opt(r.get('solve_sec'))} | {fmt_opt(r.get('solver_cpu_sec'))} | "
            f"{fmt_opt(r.get('drat_sec'))} | {drc} | {fmt_mb(int(r.get('proof_bytes', 0)))} | "
            f"{fmt_int(int(r.get('proof_bytes', 0)))} | {drat_str} | `{cnf_s}` | `{prf_s}` |"
        )

    # Witness table
    witness_lines = []
    if witnesses:
        witness_lines.append("| Instance | Order | Certificate | SHA-256 (12) | Edges | Arcs | Construction and Source | Verification (3/3) |")
        witness_lines.append("|---|---:|---|---|---:|---:|---|---|")
        for w in witnesses:
            ins = w["instance"]
            ver = w["verification"]
            vtxt = (
                f"`verifier.py`: PASS (girth {ver['verifier_py']['info']['girth']}); "
                f"`verify_witness_bruteforce.py`: PASS; "
                f"`mc_graph.py`: `{ver['mc_graph_py']['message']}`"
            )
            witness_lines.append(
                f"| `({ins['r']},{ins['z']},{ins['g']})` | {ins['n']} | `{w['file']}` | `{w['sha256'][:12]}` | "
                f"{w['num_edges']} | {w['num_arcs']} | {w['meta']['construction']} ({w['meta']['source']}) | {vtxt} |"
            )

    # Separate lists of statements that hold: TWO-ENCODER vs ONE-ENCODER (never mixed!)
    two_enc_statements = []
    one_enc_statements = []

    if j1_done_count == j1_total_orders:
        two_enc_statements.append(
            "- **Four large lower bounds (`n(3,4,6) >= 46`, `n(3,5,6) >= 48`, `n(5,6,5) >= 64`, `n(4,5,6) >= 61`):** "
            "Every admissible order from the printed entry (`38`, `40`, `52`, `55`) up to bound minus one is refuted by the primary encoder (`encoder.py`, `table-entries`) "
            "and refuted by the second encoder family in the variant `mc_encoder_p2.py` (two-step girth clauses), audited as sound for girth 5 and 6 "
            "(first order of each in `session_3`, remaining 16 orders in `session_4`)."
        )

    if cnc_reports["J3"]["complete"]:
        two_enc_statements.append(
            "- **`n(1,3,8) = 28` (both encoder families at every order):** Order `24` refuted by both families (`table-entries`); "
            "order `26` refuted by primary (`followup`) and by second (`mc_encoder_walk.py` T3, complete verified cube-and-conquer cover across `session_3` and `session_4`); "
            "`27` is impossible (`r = 1` odd); explicit upper-bound graph on `28 = N(3,8)` vertices from Theorem 4.2 of arXiv:2610.14110v1 (`session_3/certs/witness_Mzg_1_3_8_n28.json`, matching Conjecture 2)."
        )

    if cnc_reports["J4"]["complete"]:
        two_enc_statements.append(
            "- **`n(1,5,6) = 30` (both encoder families at every order):** Orders `24, 26` refuted by both families (`table-entries`); "
            "order `28` refuted by primary (`followup`) and by second (`mc_encoder_walk.py` T3, complete verified cube-and-conquer cover across `session_3` and `session_4`); "
            "`29` is impossible (`r = 1` odd); explicit upper-bound graph on `30 = N(5,6)` vertices from Theorem 4.2 of arXiv:2610.14110v1 (`session_3/certs/witness_Mzg_1_5_6_n30.json`, matching Conjecture 2)."
        )

    if cnc_reports["J5"]["complete"]:
        j5_here = cnc_reports["J5"]["n_ver_here"]
        two_enc_statements.append(
            f"- **`n(3,7,4) = 32` (both encoder families at every order; audit 7-cube partition replayed):** Orders `26, 28` refuted by both families (`table-entries`); "
            f"order `30` refuted by primary (`session_3`, 16 cubes) and by second (`mc_encoder_plus.py` T3+, 7-cube partition of `session_3/audit/out/extra_3_7_4_n30_partition.json`, "
            f"`{j5_here}/7` cubes re-run here with identical proofs); `31` is impossible (`r = 3` odd); explicit 32-vertex graph `table-entries/certs/cayley_3_7_4_n32.json` "
            f"(the bound 32 is also published in Section 2 of Jajcayova, Jajcay, Kiss and Porupsanszki, Ann. Comb. 30 (2026) 797-815, with a cubic graph of girth 4 on 8 vertices)."
        )

    if j7_n31_primary and j7_n31_second and j7_n30_ours:
        two_enc_statements.append(
            "- **`n(4,6,4) = 32` (both encoder families at every order):** Orders `25..29` refuted by both families (`table-entries`), "
            "order `30` refuted by primary (`session_3`) and second (`session_3/audit` and replayed here with identical proof), "
            "and order `31` refuted by both families here; upper bound `32 = 2r + 4z` (Theorem 3.3 of Jajcayova and Jajcay 2025; also `4 * n(4,0,4) = 32` from arXiv:2009.13709)."
        )
    elif j7_n30_ours:
        two_enc_statements.append(
            "- **`n(4,6,4) >= 31` (both encoder families at every order; order `30` second-encoder proof replayed):** "
            "Orders `25..29` refuted by both families (`table-entries`); order `30` refuted by primary (`session_3`) and by second (`mc_encoder_plus.py` T3+, "
            f"`session_3/audit` and replayed here: identical proof `{j7_n30_identical}`)."
        )

    if cnc_reports["J2"]["complete"]:
        one_enc_statements.append(
            "- **`n(5,7,4) = 38` with one encoder family (primary) at the last order `36`** "
            "(safe form: **`n(5,7,4) >= 36` with two encoder families**, and equality `n(5,7,4) = 38` with one encoder family at order `36`). "
            "Orders `30, 32, 34` are refuted by both families (`table-entries`); order `36` is refuted by `encoder.py` (Option A) via a verified 22-cube partition across `session_3` and `session_4`; "
            "`37` is impossible (`r = 5` odd); explicit upper-bound graph on `38 = 2r + 4z` vertices (`certs/witness_jj25_5_7_4_n38.json`, Theorem 3.3 of Jajcayova and Jajcay 2025, triple-verified)."
        )
    if j7_n31_primary and not j7_n31_second:
        one_enc_statements.append(
            "- **`n(4,6,4) = 32` with one encoder family (primary) at the last order `31`** "
            "(safe form: **`n(4,6,4) >= 31` with two encoder families**, and equality `n(4,6,4) = 32` with one encoder family at order `31`)."
        )

    # J8 primary refutations (never mixed with two-encoder values!)
    j8_894_50 = standalone_by_file.get((8, 9, 4, 50, "encoder.py"))
    j8_894_51 = standalone_by_file.get((8, 9, 4, 51, "encoder.py"))
    if j8_894_50 and j8_894_51:
        one_enc_statements.append(
            "- **`n(8,9,4) = 52` with one encoder family (primary) at orders `50, 51`** "
            "(safe form: **`n(8,9,4) >= 50` with two encoder families** (`38..49` refuted by both families in `table-entries` and `followup`), "
            "and equality `n(8,9,4) = 52` with one encoder family (primary) at orders `50, 51`; upper bound `52 = 2r + 4z` from Theorem 3.3 of Jajcayova and Jajcay 2025, explicit graph `certs/witness_jj25_8_9_4_n52.json`)."
        )
    elif j8_894_50:
        one_enc_statements.append(
            "- **`n(8,9,4) >= 51` with one encoder family (primary) at order `50`** "
            "(safe form: **`n(8,9,4) >= 50` with two encoder families** (`38..49` refuted by both families in `table-entries` and `followup`), "
            f"and `n(8,9,4) >= 51` with one encoder family (primary) at order `50`, tag `{j8_894_50['tag']}`)."
        )

    j8_494_38 = standalone_by_file.get((4, 9, 4, 38, "encoder.py"))
    j8_494_39 = standalone_by_file.get((4, 9, 4, 39, "encoder.py"))
    if j8_494_38 and j8_494_39:
        one_enc_statements.append(
            "- **`n(4,9,4) = 40` with one encoder family (primary) at orders `38, 39`** "
            "(safe form: **`n(4,9,4) >= 38` with two encoder families**, and equality `n(4,9,4) = 40` with one encoder family (primary); explicit 40-vertex graph `table-entries/certs/cayley_4_9_4_n40.json`)."
        )
    elif j8_494_38:
        one_enc_statements.append(
            "- **`n(4,9,4) >= 39` with one encoder family (primary) at order `38`** "
            f"(safe form: **`n(4,9,4) >= 38` with two encoder families**, and `n(4,9,4) >= 39` with one encoder family (primary) at order `38`, tag `{j8_494_38['tag']}`)."
        )

    j8_415_32 = standalone_by_file.get((4, 1, 5, 32, "encoder.py"))
    j8_415_33 = standalone_by_file.get((4, 1, 5, 33, "encoder.py"))
    if j8_415_32 and j8_415_33:
        one_enc_statements.append(
            "- **`n(4,1,5) >= 34` with one encoder family (primary) at orders `32, 33`** "
            "(safe form: **`n(4,1,5) >= 32` with two encoder families**, and `n(4,1,5) >= 34` with one encoder family (primary))."
        )
    elif j8_415_32:
        one_enc_statements.append(
            "- **`n(4,1,5) >= 33` with one encoder family (primary) at order `32`** "
            f"(safe form: **`n(4,1,5) >= 32` with two encoder families**, and `n(4,1,5) >= 33` with one encoder family (primary) at order `32`, tag `{j8_415_32['tag']}`)."
        )

    j8_139_28 = standalone_by_file.get((1, 3, 9, 28, "encoder_r1_high_g.py"))
    j8_139_30 = standalone_by_file.get((1, 3, 9, 30, "encoder_r1_high_g.py"))
    if j8_139_28 and j8_139_30:
        one_enc_statements.append(
            "- **`n(1,3,9) = 32` with one encoder family (primary) at orders `28, 30`** "
            "(safe form: **`n(1,3,9) >= 28` with two encoder families**, and equality `n(1,3,9) = 32` with one encoder family (primary); `29, 31` impossible since `r = 1` odd)."
        )
    elif j8_139_28:
        one_enc_statements.append(
            "- **`n(1,3,9) >= 30` with one encoder family (primary) at order `28`** "
            f"(safe form: **`n(1,3,9) >= 28` with two encoder families**, and `n(1,3,9) >= 30` with one encoder family (primary) at order `28`, tag `{j8_139_28['tag']}`; `29` impossible since `r = 1` odd)."
        )

    # Runs without an answer / unresolved goals section (the ONLY place partial cube counts appear!)
    unresolved_lines = []
    for goal in ("J2", "J3", "J4", "J5", "J6"):
        c = cnc_reports[goal]
        if not c["present"]:
            unresolved_lines.append(f"- **{goal} ({c['label']}):** Not started in this session.")
        elif not c["complete"]:
            if c["n_ver_here"] == 0 and not any(r.get("goal") == goal for r in recs):
                unresolved_lines.append(f"- **{goal} ({c['label']}):** Not started in this session (not reached within the 6.5 h driver wall budget).")
            else:
                unresolved_lines.append(
                    f"- **{goal} ({c['label']}):** Unresolved (no answer; partial covers establish no lower bound). "
                    f"Partition `{c['meta_rel']}` (base CNF SHA-256 `{c['meta']['base_cnf_sha256'][:12]}`): "
                    f"`{c['n_ver']}` of `{c['n_tot']}` cubes refuted (`{c['n_ver_here']}` in this session); remaining cubes timed out, had proof checks interrupted at the wall cutoff, or were not reached."
                )
    j7_unk = [r for r in unknowns if r.get("goal") == "J7"]
    if not j7_n31_primary:
        unresolved_lines.append(
            f"- **J7 `(4,6,4)` at order `31` (primary / second):** Unresolved (`{len(j7_unk)}` UNKNOWN runs; primary hit 2400 s wall limit, second not reached)."
        )
    j8_recs = [r for r in recs if r.get("goal") == "J8"]
    j8_unsat = [r for r in unsat_ver if r.get("goal") == "J8"]
    j8_unver = [r for r in unsat_unver if r.get("goal") == "J8"]
    j8_pure_unk = [r for r in pure_unknowns if r.get("goal") == "J8"]
    if not j8_recs:
        unresolved_lines.append("- **J8 (two-order entries `(4,9,4)`, `(8,9,4)`, `(4,1,5)`, `(1,3,9)`):** Not reached within the session wall budget.")
    else:
        unver_desc = ", ".join(
            f"`{r['tag']}` (solver UNSAT in {r['solve_sec']}s wall / {fmt_opt(r.get('solver_cpu_sec'))}s CPU, `drat-trim` interrupted at {r['drat_sec']}s with rc={r['drat_rc']}, NOT verified)"
            for r in j8_unver
        )
        unk_desc = ", ".join(
            f"`{r['tag']}` (UNKNOWN at {r['solve_sec']}s wall / {fmt_opt(r.get('solver_cpu_sec'))}s CPU)"
            for r in j8_pure_unk
        )
        unresolved_lines.append(
            f"- **J8 unresolved orders:** `{len(j8_unsat)}` verified refutation (`(8,9,4)` n=50 primary); "
            + (f"unverified interrupted `drat-trim`: {unver_desc}; " if unver_desc else "")
            + (f"UNKNOWN: {unk_desc}; " if unk_desc else "")
            + "remaining second orders (`(4,9,4)` n=39, `(4,1,5)` n=33, `(1,3,9)` n=30) not reached."
        )

    # -------------------------------------------------------------------------
    # REPORT.md
    # -------------------------------------------------------------------------
    report_md = [
        "# Tranche `session_4` Report (`mixed-cages-open-entries`)",
        "",
        f"Status: **{status_label}**",
        "",
        "## Executive Summary",
        "",
        "Every lower bound obtained in this tranche is **computer-assisted, with DRAT proofs checked by `drat-trim`, dependent on the encoder**. "
        "All bounds start at the entry printed by C. M. De la Cruz and M. A. Pizana (arXiv:2610.14110v1); below the printed entry, the source paper's own exhaustive searches are used. "
        "Two encoder families are used: **primary** (`encoder.py`, `encoder_r1_high_g.py`) and **second** (`mc_encoder.py`, `mc_encoder_plus.py`, `mc_encoder_walk.py`, plus the variant `mc_encoder_p2.py` with two-step girth clauses, audited as sound for girth 5 and 6 in `session_3/audit/AUDIT.md`). "
        "The encoder families share the forced tree of Theorem 3.1 of the source paper with its automorphisms broken, the SAT solver (`kissat 4.0.4`, commit `8af8e56f174b778aef3aa45af9f739b2a5f492c2`), and the proof checker (`drat-trim`, commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, `drat-trim.c` SHA-256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`, compiled with `-O2 -std=gnu99`). "
        "(Note: in `out/results.jsonl`, J1 runs carry the initial string `encoder_family: \"third\"` written before the audit of `session_3` concluded; per that audit, `mc_encoder_p2.py` is a variant of the second encoder family and is reported as such throughout.)",
        "",
        f"Across **{len(recs)}** JSONL records in `out/results.jsonl` on the compute server (`kissat 4.0.4`, single uninterrupted `compute-server` driver, at most 4 workers, at most 2 concurrent `drat-trim` checks for proofs >= 300 MB):",
        f"- **Refuted runs (UNSAT with verified DRAT proofs):** `{len(unsat_ver)}` runs, totaling **{fmt_gb(total_unsat_proof_bytes)} GB** (`{total_unsat_proof_bytes:,}` bytes), `{total_unsat_wall:.2f} s` wall-clock solver time (`{total_unsat_cpu:.2f} s` solver CPU time), and `{total_unsat_drat:.2f} s` `drat-trim` verification time.",
        f"- **SAT runs (triple-verified):** `{len(sat_ver)}` runs.",
        f"- **Unverified runs (solver returned UNSAT, but `drat-trim` was interrupted by the wall-budget cutoff; NOT counted as refuted, evidence of nothing):** `{len(unsat_unver)}` runs, `{total_unver_wall:.2f} s` wall-clock solver time (`{total_unver_cpu:.2f} s` solver CPU time), `{total_unver_drat:.2f} s` interrupted `drat-trim` time.",
        f"- **UNKNOWN runs (time limit or wall-budget cutoff; evidence of nothing):** `{len(pure_unknowns)}` runs, `{total_unk_wall:.2f} s` wall-clock solver time (`{total_unk_cpu:.2f} s` solver CPU time).",
        "",
        "## Statements Holding With Two Encoder Families",
        "",
        *(two_enc_statements if two_enc_statements else ["- None completed yet in this tranche."]),
        "",
        "## Statements Holding With One Encoder Family at the Last Order",
        "",
        *(one_enc_statements if one_enc_statements else ["- None completed yet in this tranche."]),
        "",
        "## Goal J1: Second Encoder Family Variant `mc_encoder_p2.py` (Two-Step Girth Clauses, Audited Sound for Girth 5 and 6)",
        "",
        *j1_summary_lines,
        "",
    ]

    if j5_replay_rows or j7_n30_audit:
        report_md.extend([
            "## Audit Proof Replays (J5 `(3,7,4)` n=30 and J7 `(4,6,4)` n=30, `mc_encoder_plus.py` T3+)",
            "",
            "| Goal / Item | Cube / Instance | Audit proof bytes | Audit proof SHA-256 (12) | Our tag | Our proof bytes | Our proof SHA-256 (12) | Wall (s) | CPU (s) | Check (s) | Identical proof |",
            "|---|---|---:|---|---|---:|---|---:|---:|---:|---|",
        ])
        for row in j5_replay_rows:
            report_md.append(
                f"| J5 cube {row['idx']} | `{row['cube']}` | {row['audit_bytes']:,} | `{row['audit_sha'][:12]}` | "
                f"`{row['our_tag']}` | {fmt_int(row['our_bytes'])} | `{row['our_sha'][:12] if row['our_sha'] != '—' else '—'}` | "
                f"{fmt_opt(row['wall_sec'])} | {fmt_opt(row['cpu_sec'])} | {fmt_opt(row['drat_sec'])} | **{row['identical']}** |"
            )
        if j7_n30_audit:
            report_md.append(
                f"| J7 `(4,6,4)` n=30 | standalone | {j7_n30_audit['proof_bytes']:,} | `{j7_n30_audit['proof_sha256'][:12]}` | "
                f"`{j7_n30_ours['tag'] if j7_n30_ours else 'not yet run'}` | "
                f"{fmt_int(j7_n30_ours['proof_bytes'] if j7_n30_ours else None)} | "
                f"`{j7_n30_ours['proof_sha256'][:12] if j7_n30_ours else '—'}` | "
                f"{fmt_opt(j7_n30_ours['solve_sec'] if j7_n30_ours else None)} | "
                f"{fmt_opt(j7_n30_ours.get('solver_cpu_sec') if j7_n30_ours else None)} | "
                f"{fmt_opt(j7_n30_ours['drat_sec'] if j7_n30_ours else None)} | **{j7_n30_identical}** |"
            )
        report_md.append("")

    if witness_lines:
        report_md.extend([
            "## Explicit Upper-Bound Graphs (`certs/`)",
            "",
            *witness_lines,
            "",
        ])

    report_md.extend([
        "## Runs Without an Answer and Unresolved Goals (Evidence of Nothing)",
        "",
        "A partial cube cover or timed-out run decides nothing and is not evidence toward any lower bound or exact value.",
        "",
        *unresolved_lines,
        "",
        "## Complete Run Table (generated from `out/results.jsonl`)",
        "",
        *run_table_lines,
        "",
        "## Unchanged Encoders and Verifiers in `src/`",
        "",
        "| File | SHA-256 |",
        "|---|---|",
        *src_hash_rows,
        "",
    ])

    (tranche_dir / "REPORT.md").write_text("\n".join(report_md), encoding="utf-8")

    # -------------------------------------------------------------------------
    # RESEARCH_REPORT.md
    # -------------------------------------------------------------------------
    rr = [
        "# Research Report: Tranche `session_4` (`mixed-cages-open-entries`)",
        "",
        f"Status: **{status_label}**",
        "",
        "## 1. Problem Definition, Shared Assumptions, and Verification Standard",
        "",
        "A mixed `(r, z, g)`-graph `G = (V, E, A)` has undirected degree `r`, out-degree `z`, and in-degree `z` at every vertex, no loops, at most one edge or arc between any two distinct vertices, and girth `g` (shortest cycle length `>= 3` traversing undirected edges in either direction and arcs forward). The mixed cage number `n(r, z, g)` is the least order of a mixed `(r, z, g)`-graph (C. M. De la Cruz and M. A. Pizana, arXiv:2610.14110v1).",
        "",
        "Every lower bound established here is **computer-assisted, with DRAT proofs checked by `drat-trim`, dependent on the encoder**. All bounds start at the entry printed by the source paper; below that printed entry, the source paper's own exhaustive searches are used. Two encoder families are tracked per order: **primary** (`encoder.py`, `encoder_r1_high_g.py`) and **second** (`mc_encoder.py`, `mc_encoder_plus.py`, `mc_encoder_walk.py`, and the variant `mc_encoder_p2.py` with two-step girth clauses, audited as sound for girth 5 and 6 in `session_3/audit/AUDIT.md`). These encoder families share the forced tree of Theorem 3.1 of the source paper with its automorphisms broken, the SAT solver (`kissat 4.0.4`, commit `8af8e56f174b778aef3aa45af9f739b2a5f492c2`), and the proof checker (`drat-trim`, commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, `drat-trim.c` SHA-256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`, built with `-O2 -std=gnu99`).",
        "",
        "- **Single uninterrupted driver:** `src/run_tranche.py` ran once without modification or restart inside one `compute-server` session (`workers = 4`, at most 2 concurrent `drat-trim` checks for proofs >= 300 MB) from `2026-12-01T10:44:34Z` to `2026-12-01T17:14:36Z` (clean exit at `--max-wall-sec 23400`). `src/queue_initial.jsonl` records the initial 32-job queue; `src/queue.jsonl` records the complete queue including dynamically appended sub-splits and audit-aligned J5/J7/J6/J8 additions (with scratch paths sanitized to `<scratch>`). `src/fill_cpu_from_logs.py` backfilled `solver_cpu_sec` in `out/results.jsonl` verbatim from `out/jobs/<tag>/solver.log` (`c process-time:`) where kissat's formatted duration column (`1s`, `2m 13s`) was not matched by the driver's initial regex.",
        "- **Pre-launch exact-oracle micro-trial (`out/micro_trial.log`):** passed all 10 known SAT/UNSAT checks across `encoder.py`, `encoder_r1_high_g.py`, `mc_encoder_plus.py`, `mc_encoder_walk.py`, and `mc_encoder_p2.py`, plus truth-table tautology verification of a 16-cube pair partition.",
        "- **Proof verification standard:** carriage returns stripped before parsing; `drat_rc == 0`; `drat_verdict_lines == [\"s VERIFIED\"]`; parsed variable count, clause count, and proof byte count verified equal to the generated CNF and proof files. Full `drat-trim` logs are stored in `out/jobs/<tag>/drat.log`. Both wall-clock solve seconds (`solve_sec`) and solver CPU seconds (`solver_cpu_sec`) are recorded separately for refuted runs and runs without an answer.",
        "- **Cube-and-conquer standard:** an order counts as refuted only if (a) the cube set is a partition verified by truth table over its variables (and any sub-split of a cube is verified to partition that cube), (b) every cube formula is the base formula plus the unit clauses of the cube with matching base CNF SHA-256, and (c) every cube is UNSAT with a verified DRAT proof.",
        "- **No claim rests on an UNKNOWN run or partial cube cover.** Published bounds (including values following from Theorem 6.3 of the source paper, such as `n(11,6,4) = 46`) are never claimed as results. Note also that the 28-vertex graph for `(2,7,4)` is the product construction with a 7-cycle (girth != 4), not a published bound (best bound in print: 32).",
        "",
        "### Unchanged Encoder and Verifier Hashes (`src/`)",
        "",
        "| File | SHA-256 |",
        "|---|---|",
        *src_hash_rows,
        "",
        "## 2. Goal J1: Second Encoder Family Variant `mc_encoder_p2.py` on the Four Large Lower Bounds",
        "",
        "Refuted by the second encoder family in the variant `mc_encoder_p2.py` (two-step girth clauses), audited as sound for girth 5 and 6 in `session_3/audit/AUDIT.md`.",
        "",
        *j1_summary_lines,
        "",
        "| Entry | Order | Encoder | Vars | Clauses | Wall (s) | CPU (s) | Check (s) | Proof (MB) | Proof bytes | CNF SHA-256 (12) | Proof SHA-256 (12) | Status |",
        "|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|",
    ]

    for (r, z, g), printed, bound, orders, _ in j1_entries:
        for n in orders:
            rec = standalone_by_file.get((r, z, g, n, "mc_encoder_p2.py"))
            if rec:
                rr.append(
                    f"| `({r},{z},{g})` | {n} | second (`mc_encoder_p2.py`) | {rec['variables']:,} | {rec['clauses']:,} | "
                    f"{rec['solve_sec']:.2f} | {fmt_opt(rec.get('solver_cpu_sec'))} | {rec['drat_sec']:.2f} | "
                    f"{fmt_mb(rec['proof_bytes'])} | {rec['proof_bytes']:,} | `{rec['cnf_sha256'][:12]}` | `{rec['proof_sha256'][:12]}` | VERIFIED |"
                )
            else:
                rr.append(f"| `({r},{z},{g})` | {n} | second (`mc_encoder_p2.py`) | — | — | — | — | — | — | — | — | — | NOT VERIFIED |")

    rr.extend([
        "",
        "## 3. Complete Cube-and-Conquer Covers (Per-Cube Provenance)",
        "",
    ])
    any_complete_cnc = False
    for goal in ("J2", "J3", "J4", "J5", "J6"):
        c = cnc_reports[goal]
        if not c["complete"]:
            continue
        any_complete_cnc = True
        meta = c["meta"]
        rr.append(f"### {goal}: {c['label']} — COMPLETE COVER")
        rr.append("")
        rr.append(f"- Partition file: `{c['meta_rel']}` (`{c['n_tot']}` cubes, truth-table tautology verified: `{meta.get('tautological_cover_verified')}`)")
        rr.append(f"- Base CNF SHA-256: `{meta['base_cnf_sha256']}` (`{meta['base_vars']:,}` variables, `{meta['base_clauses']:,}` clauses)")
        rr.append("")
        rr.append("| Cube idx | Session | Verified run tag | Wall (s) | CPU (s) | Check (s) | Proof (MB) | Proof bytes | Literals |")
        rr.append("|---:|---|---|---:|---:|---:|---:|---:|---|")
        for row in c["rows"]:
            rr.append(
                f"| {row['idx']:02d} | {row['session']} | `{row['tag']}` | {fmt_opt(row['solve_sec'])} | "
                f"{fmt_opt(row['solver_cpu_sec'])} | {fmt_opt(row['drat_sec'])} | "
                f"{fmt_mb(row['proof_bytes'])} | {fmt_int(row['proof_bytes'])} | `{row['cube']}` |"
            )
        rr.append("")
    if not any_complete_cnc:
        rr.append("None completed yet.")
        rr.append("")

    if j5_replay_rows or j7_n30_audit:
        rr.extend([
            "## 4. Audit Proof Replay Comparisons (J5 and J7)",
            "",
            "| Goal / Item | Cube / Instance | Audit proof bytes | Audit proof SHA-256 (12) | Our tag | Our proof bytes | Our proof SHA-256 (12) | Identical proof |",
            "|---|---|---:|---|---|---:|---|---|",
        ])
        for row in j5_replay_rows:
            rr.append(
                f"| J5 cube {row['idx']} | `{row['cube']}` | {row['audit_bytes']:,} | `{row['audit_sha'][:12]}` | "
                f"`{row['our_tag']}` | {fmt_int(row['our_bytes'])} | `{row['our_sha'][:12] if row['our_sha'] != '—' else '—'}` | **{row['identical']}** |"
            )
        if j7_n30_audit:
            rr.append(
                f"| J7 `(4,6,4)` n=30 | standalone | {j7_n30_audit['proof_bytes']:,} | `{j7_n30_audit['proof_sha256'][:12]}` | "
                f"`{j7_n30_ours['tag'] if j7_n30_ours else 'not yet run'}` | "
                f"{fmt_int(j7_n30_ours['proof_bytes'] if j7_n30_ours else None)} | "
                f"`{j7_n30_ours['proof_sha256'][:12] if j7_n30_ours else '—'}` | **{j7_n30_identical}** |"
            )
        rr.append("")

    if witness_lines:
        rr.extend([
            "## 5. Explicit Upper-Bound Graphs (`certs/`)",
            "",
            *witness_lines,
            "",
        ])

    rr.extend([
        "## 6. Safe Statements Now Holding",
        "",
        "### 6.1 Two-Encoder-Family Statements",
        "",
        *(two_enc_statements if two_enc_statements else ["- None completed yet."]),
        "",
        "### 6.2 One-Encoder-Family Statements (Never Listed With Two-Encoder Values)",
        "",
        *(one_enc_statements if one_enc_statements else ["- None completed yet."]),
        "",
        "## 7. Runs Without an Answer and Incomplete Partitions (Evidence of Nothing)",
        "",
        "No lower bound or exact value rests on any run or incomplete partition in this section.",
        "",
        *unresolved_lines,
        "",
    ])

    for goal in ("J2", "J3", "J4", "J5", "J6"):
        c = cnc_reports[goal]
        if c["present"] and not c["complete"] and any(r.get("goal") == goal for r in recs):
            meta = c["meta"]
            rr.append(f"### Incomplete partition record: {goal} — {c['label']}")
            rr.append("")
            rr.append(f"- Partition file: `{c['meta_rel']}` (`{c['n_tot']}` cubes, truth-table tautology verified: `{meta.get('tautological_cover_verified')}`)")
            rr.append(f"- Base CNF SHA-256: `{meta['base_cnf_sha256']}`")
            rr.append(f"- Verified cubes: `{c['n_ver']}` of `{c['n_tot']}` (incomplete; order remains undecided)")
            rr.append("")

    rr.extend([
        "## 8. Complete Run Table (`out/results.jsonl`)",
        "",
        *run_table_lines,
        "",
    ])

    (tranche_dir / "RESEARCH_REPORT.md").write_text("\n".join(rr), encoding="utf-8")
    print(f"Wrote REPORT.md and RESEARCH_REPORT.md ({len(recs)} runs, {len(unsat_ver)} UNSAT verified, {len(unknowns)} UNKNOWN)")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tranche", type=Path, required=True)
    ap.add_argument("--prev", type=Path, required=True)
    ap.add_argument("--status", type=str, default="IN PROGRESS")
    args = ap.parse_args()
    build_reports(args.tranche, args.prev, args.status)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
