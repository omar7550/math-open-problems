#!/bin/bash
# Separately written SAT + drat-trim run (single core, sequential); stdout saved as out/run_sat_t8.log.
# Needs drat-trim built in ./drat-trim (github.com/marijnheule/drat-trim) and kissat on PATH.
export PATH=/opt/homebrew/bin:$PATH
cd "$(dirname "$0")"
DT=./drat-trim/drat-trim
log() { echo "[$(date -u +%H:%M:%S)] $*"; }
gen() { python3 -I my_cnf.py "$@"; }
mkdir -p cnf
log "kissat $(kissat --version), cadical $(cadical --version), drat-trim commit $(cd drat-trim && git log -1 --format=%h)"

# 1. T(8), lambda1 = lambda2 = 3 (S^2 = 12 I), no normalisation at all
gen T8 0 cnf/t8_33_mine.cnf
kissat -q --no-binary cnf/t8_33_mine.cnf cnf/t8_33_mine.drat; log "t8_33_mine kissat exit=$?"
$DT cnf/t8_33_mine.cnf cnf/t8_33_mine.drat -t 3000 | tr -d '\r' | grep -E '^s |verification time|in core'
rm -f cnf/t8_33_mine.drat

# 2. T(8), (5,1): tree-normalised, find a model, block it, prove UNSAT
gen T8 4 cnf/t8_51_tree.cnf --tree
kissat -q cnf/t8_51_tree.cnf > cnf/t8_51_model1.txt; log "t8_51 first solve exit=$?"
python3 -I check_model.py cnf/t8_51_tree.cnf.edges cnf/t8_51_model1.txt 4
gen T8 4 cnf/t8_51_tree_blocked.cnf --tree --block cnf/t8_51_model1.txt
kissat -q --no-binary cnf/t8_51_tree_blocked.cnf cnf/t8_51_blocked.drat; log "t8_51 blocked kissat exit=$?"
$DT cnf/t8_51_tree_blocked.cnf cnf/t8_51_blocked.drat -t 3000 | tr -d '\r' | grep -E '^s |verification time|in core'
rm -f cnf/t8_51_blocked.drat

log "done A"
