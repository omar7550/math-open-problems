#!/usr/bin/env python3
"""Backfill solver_cpu_sec in out/results.jsonl from out/jobs/<tag>/solver.log where
kissat's formatted duration column (e.g. '1s' or '2m 13s') caused the initial regex
to record null. Preserves all other fields verbatim."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


PROC_TIME_RE = re.compile(r"c\s+process-time:.*?\s([0-9]+(?:\.[0-9]+)?)\s+seconds")


def main() -> int:
    out_dir = Path(sys.argv[1])
    res_path = out_dir / "results.jsonl"
    jobs_dir = out_dir / "jobs"
    lines = [ln for ln in res_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    updated = 0
    new_lines = []
    for ln in lines:
        rec = json.loads(ln)
        if rec.get("solver_cpu_sec") is None:
            slog = jobs_dir / rec["tag"] / "solver.log"
            if slog.exists():
                m = PROC_TIME_RE.search(slog.read_text(encoding="utf-8", errors="replace"))
                if m:
                    rec["solver_cpu_sec"] = round(float(m.group(1)), 2)
                    updated += 1
        new_lines.append(json.dumps(rec))
    res_path.write_text("\n".join(new_lines) + "\n", encoding="utf-8")
    print(f"Backfilled solver_cpu_sec on {updated}/{len(lines)} records from solver.log")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
