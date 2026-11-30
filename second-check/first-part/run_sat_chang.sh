#!/bin/bash
# Separately written SAT + drat-trim run for Chang graphs (single core, sequential); stdout saved as out/run_sat_chang.log.
# Needs drat-trim built in ./drat-trim (github.com/marijnheule/drat-trim) and kissat on PATH.
export PATH=/opt/homebrew/bin:$PATH
cd "$(dirname "$0")"
DT=./drat-trim/drat-trim
log() { echo "[$(date -u +%H:%M:%S)] $*"; }
gen() { python3 -I my_cnf.py "$@"; }
mkdir -p cnf
log "kissat $(kissat --version), cadical $(cadical --version), drat-trim commit $(cd drat-trim && git log -1 --format=%h)"

# 3. Chang graphs, (3,3) and (5,1), no normalisation
for g in chang1 chang2 chang3; do
  for L in 0 4; do
    gen $g $L cnf/${g}_$L.cnf
    kissat -q --no-binary cnf/${g}_$L.cnf cnf/${g}_$L.drat; log "$g L=$L kissat exit=$?"
    $DT cnf/${g}_$L.cnf cnf/${g}_$L.drat -t 3000 | tr -d '\r' | grep -E '^s |verification time'
    rm -f cnf/${g}_$L.drat cnf/${g}_$L.cnf
  done
done
log "done B"
