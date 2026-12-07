#!/usr/bin/env python3
"""Sizing run for the order-11 instance: a fixed sample of cubes with a per-cube time limit.
usage: sizing_driver.py OUT_PREFIX CUBE_INDICES(comma separated) SECONDS JOBS"""
import json, os, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "src"))
import zp_fixed as z

def main():
    prefix, idx, tlim, jobs = sys.argv[1], [int(x) for x in sys.argv[2].split(",")], int(sys.argv[3]), int(sys.argv[4])
    cubes = z.cube_list(11)
    args = dict(p=11, prefix=prefix, time=tlim, solver="kissat", proof=False, nosort=False, cubes=True, jobs=jobs, stride=0)
    tasks = [(11, i, cubes[i], args) for i in idx]
    print("cubes total %d, sample %s, limit %d s, jobs %d" % (len(cubes), idx, tlim, jobs), flush=True)
    t0 = time.time()
    with ProcessPoolExecutor(max_workers=jobs) as ex, open(prefix + ".cubes.jsonl", "a") as f:
        futs = [ex.submit(z.run_cube, t) for t in tasks]
        for fu in as_completed(futs):
            r = fu.result()
            f.write(json.dumps(r) + "\n"); f.flush()
            print("[%.0fs] cube %d %s %.1fs" % (time.time() - t0, r["cube"], r["verdict"], r["seconds"]), flush=True)
    print("done wall %.0fs" % (time.time() - t0), flush=True)

if __name__ == "__main__":
    main()
