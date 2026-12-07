#!/bin/bash
# usage: run_drat.sh BUNDLE_DIR DRAT_TRIM LRAT_CHECK WORKDIR
B=$1; DT=$2; LC=$3; W=$4
for name in t8_33_notree seidel11_k5_0 seidel11_k5_2 seidel11_k5_4 seidel11_k5_6 seidel11_k5_8 seidel11_k5_10; do
  echo "=== $name ==="
  sha256sum $B/certs/$name.cnf $B/certs/$name.drat.gz $B/certs/$name.lrat.gz 2>/dev/null
  head -c 2000 $B/certs/$name.cnf | grep -E '^(c|p) ' | head -8
  gunzip -c $B/certs/$name.drat.gz > $W/$name.drat
  echo "drat lines: $(wc -l < $W/$name.drat); last line: $(tail -1 $W/$name.drat)"
  echo "-- drat-trim (backward check, default):"
  timeout 600 $DT $B/certs/$name.cnf $W/$name.drat 2>&1 | tr -d '\r' | grep -E '^s |in core|verification time|ERROR|WARNING|parsing'
  echo "-- drat-trim forward mode (-f):"
  timeout 600 $DT $B/certs/$name.cnf $W/$name.drat -f 2>&1 | tr -d '\r' | grep -E '^s |verification time|ERROR|WARNING'
  if [ -f $B/certs/$name.lrat.gz ]; then
    gunzip -c $B/certs/$name.lrat.gz > $W/$name.lrat
    echo "-- lrat-check on bundle LRAT:"
    timeout 600 $LC $B/certs/$name.cnf $W/$name.lrat 2>&1 | tr -d '\r' | grep -E '^s |c |ERROR|FAIL' | tail -3
  fi
  rm -f $W/$name.drat $W/$name.lrat
done
