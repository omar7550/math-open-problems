#!/usr/bin/env python3
"""
regen_cnf.py -- regenerate the formula of every record of out/results.jsonl (all 89, also the
runs without an answer) and compare
  * SHA-256 with the record's cnf_sha256,
  * the header with the record's variables / clauses,
  * the byte length with the number of bytes the worker's kissat reports having read
    ("c closing input after reading N bytes" in out/jobs/<tag>/solver.log).
Standalone records: the encoder file named in the record, command line of src/run_tranche.py.
Cube records: the base formula from the encoder file (SHA-256 compared with the partition file
named by the record's cnc_parent, or its parent partition), then header + base body + one unit
clause per literal of the record's cube (replay.write_cube).  Base formulas are generated once
per (encoder file, r, z, g, n).  Formulas are deleted after hashing.  One JSON line per record.
"""
import argparse, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from replay import encode, header, sha256_file, write_cube


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", required=True)
    ap.add_argument("--jobs", required=True, help="out/jobs of the bundle")
    ap.add_argument("--meta-dir", required=True, help="out/ of the bundle (partition files)")
    ap.add_argument("--src", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.work, exist_ok=True)
    metas = {}
    for fn in os.listdir(a.meta_dir):
        if fn.endswith("_meta.json"):
            m = json.load(open(os.path.join(a.meta_dir, fn)))
            metas[m["cnc_parent"]] = m
    bases = {}
    with open(a.out, "w") as fo:
        for line in open(a.results):
            if not line.strip():
                continue
            rec = json.loads(line)
            tag = rec["tag"]
            i = rec["instance"]
            key = (rec["encoder_file"], i["r"], i["z"], i["g"], i["n"])
            if key not in bases:
                base = os.path.join(a.work, "base_%s_%d_%d_%d_n%d.cnf" % ((key[0].replace(".py", ""),) + key[1:]))
                rc, text, sec, cmd = encode(rec, a.src, base, base + ".map.json", sys.executable)
                assert rc == 0, text
                bases[key] = (base, sha256_file(base), header(base), round(sec, 1))
            base, bsha, bhead, sec = bases[key]
            row = {"tag": tag, "encoder_file": rec["encoder_file"], "result": rec["result"],
                   "instance": i, "cube": rec.get("cube"),
                   "encoder_sha256_equal_record": sha256_file(os.path.join(a.src, rec["encoder_file"])) == rec["encoder_sha256"],
                   "base_cnf_sha256": bsha, "base_header": list(bhead), "base_encode_sec": sec}
            if rec.get("cube") is None:
                cnf = base
                rm = False
            else:
                par = rec["cnc_parent"]
                m = metas.get(par) or metas.get(re.sub(r"_r2$", "", par))
                row["partition_file_parent"] = m["cnc_parent"] if m else None
                row["base_sha256_equal_partition_file"] = bool(m) and m["base_cnf_sha256"] == bsha
                row["base_header_equal_partition_file"] = bool(m) and [m["base_vars"], m["base_clauses"]] == list(bhead)
                cnf = os.path.join(a.work, tag + ".cnf")
                write_cube(base, rec["cube"], cnf)
                rm = True
            nv, nc = header(cnf)
            sha = sha256_file(cnf)
            size = os.path.getsize(cnf)
            s = open(os.path.join(a.jobs, tag, "solver.log"), errors="replace").read()
            mm = re.search(r"c closing input after reading (\d+) bytes", s)
            row.update({"cnf_sha256": sha, "cnf_sha256_equal_record": sha == rec["cnf_sha256"],
                        "header_equal_record": nv == rec["variables"] and nc == rec["clauses"],
                        "cnf_bytes": size, "bytes_read_by_worker_solver": int(mm.group(1)) if mm else None,
                        "bytes_equal": bool(mm) and int(mm.group(1)) == size})
            fo.write(json.dumps(row) + "\n")
            fo.flush()
            if rm:
                os.remove(cnf)
    for base, _, _, _ in bases.values():
        for p in (base, base + ".map.json"):
            if os.path.exists(p):
                os.remove(p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
