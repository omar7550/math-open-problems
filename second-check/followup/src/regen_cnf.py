#!/usr/bin/env python3
"""
regen_cnf.py -- regenerate the formula of every record of out/results.jsonl (all 24, also the
runs without an answer) with the encoder file named in the record and compare
  * SHA-256 with the record's cnf_sha256,
  * the header with the record's variables / clauses,
  * the byte length with the number of bytes the worker's kissat reports having read
    ("c closing input after reading N bytes" in out/jobs/<tag>/solver.log).
The formula is deleted after hashing.  One JSON line per record.
"""
import argparse, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from replay import encode, header, sha256_file


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", required=True)
    ap.add_argument("--jobs", required=True, help="out/jobs of the bundle")
    ap.add_argument("--src", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.work, exist_ok=True)
    with open(a.out, "w") as fo:
        for line in open(a.results):
            if not line.strip():
                continue
            rec = json.loads(line)
            tag = rec["tag"]
            cnf = os.path.join(a.work, tag + ".cnf")
            mp = os.path.join(a.work, tag + ".map.json")
            rc, text, sec, cmd = encode(rec, a.src, cnf, mp, sys.executable)
            nv, nc = header(cnf)
            sha = sha256_file(cnf)
            size = os.path.getsize(cnf)
            s = open(os.path.join(a.jobs, tag, "solver.log"), errors="replace").read()
            m = re.search(r"c closing input after reading (\d+) bytes", s)
            row = {"tag": tag, "encoder_file": rec["encoder_file"], "result": rec["result"],
                   "encoder_sha256_equal_record": sha256_file(os.path.join(a.src, rec["encoder_file"])) == rec["encoder_sha256"],
                   "cnf_sha256": sha, "cnf_sha256_equal_record": sha == rec["cnf_sha256"],
                   "header_equal_record": nv == rec["variables"] and nc == rec["clauses"],
                   "cnf_bytes": size, "bytes_read_by_worker_solver": int(m.group(1)) if m else None,
                   "bytes_equal": bool(m) and int(m.group(1)) == size, "encode_sec": round(sec, 1)}
            fo.write(json.dumps(row) + "\n")
            fo.flush()
            for p in (cnf, mp):
                if os.path.exists(p):
                    os.remove(p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
