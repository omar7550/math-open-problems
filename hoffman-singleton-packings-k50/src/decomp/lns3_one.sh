#!/bin/bash
# one "delete 2 copies, refit 3" instance with the mu clauses: build CNF, solve with a time cap, print verdict
s=$(basename $1 .json)
python3 - "$1" cnf/${s}_mu.json <<'PY'
import json, sys
d = json.load(open(sys.argv[1])); d["mu"] = True; json.dump(d, open(sys.argv[2], "w"))
PY
python3 -O src/mkcnf.py cnf/${s}_mu.json cnf/${s}_mu.cnf cnf/${s}_mu.map > /dev/null || { echo "$s MKCNF_FAIL"; exit 1; }
nice -n 5 $2 -q --time=$3 cnf/${s}_mu.cnf > out/sat_${s}_mu.log 2>&1
echo "$s $(grep '^s ' out/sat_${s}_mu.log)"
grep -q '^s SATISFIABLE' out/sat_${s}_mu.log || rm -f cnf/${s}_mu.cnf cnf/${s}_mu.map cnf/${s}_mu.json out/sat_${s}_mu.log
