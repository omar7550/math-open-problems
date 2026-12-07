#!/bin/bash
# one "delete 1 copy, refit 2" instance: build CNF, solve, print verdict
s=$(basename $1 .json)
python3 -O src/mkcnf.py $1 cnf/$s.cnf cnf/$s.map > /dev/null || { echo "$s MKCNF_FAIL"; exit 1; }
nice -n 5 $2 -q --time=120 cnf/$s.cnf > out/sat_$s.log 2>&1
echo "$s $(grep '^s ' out/sat_$s.log)"
grep -q '^s UNSAT' out/sat_$s.log && rm -f cnf/$s.cnf cnf/$s.map out/sat_$s.log
