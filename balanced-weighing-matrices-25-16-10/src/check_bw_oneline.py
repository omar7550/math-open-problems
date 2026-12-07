#!/usr/bin/env python3
"""Second check of signed designs, written separately from verify_signing.py: one numpy expression per record.
usage: check_bw_oneline.py SIGNED.jsonl   (lines with "rows" and "z2" or "signing"); exit 0 iff all are true."""
import json, sys, numpy as np
ok = [(lambda M, k: bool((M @ M.T == k * np.eye(len(M), dtype=int)).all() and (M.T @ M == k * np.eye(len(M), dtype=int)).all() and (np.abs(M).sum(1) == k).all()))(np.array([[0 if ch == "0" else 1 - 2 * (r.get("z2") or r["signing"])["%d,%d" % (i, c)] for c, ch in enumerate(row)] for i, row in enumerate(r["rows"])]), r["rows"][0].count("1")) for r in map(json.loads, filter(str.strip, open(sys.argv[1])))]
print(len(ok), "records,", sum(ok), "satisfy M M^T = M^T M = k I")
sys.exit(0 if all(ok) and ok else 1)
