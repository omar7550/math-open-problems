#!/bin/bash
# replay.sh -- regenerate three CNFs with the audited bundle's own commands (section 9
# of its report), compare with certs/proof_manifest.json, solve, and check the proof
# with the drat-trim built for this audit.
BASE=$(cd "$(dirname "$0")/.." && pwd)
B=$BASE/bundle
DT=$BASE/tools/drat-trim/drat-trim
R=$BASE/work/replay; mkdir -p "$R"
run() { # tag n r z g
  TAG=$1; shift
  W=$R/$TAG; mkdir -p "$W"
  ( cd "$B" && python3 src/solve_and_enum.py --n $1 --r $2 --z $3 --g $4 --use-reversal --card-method tot \
      --solver kissat --drat-trim "$DT" --keep-proof --work-dir "$W" --out-json "$W/result.json" ) > "$W/bundle_stdout.log" 2>&1
  echo "rc=$?" >> "$W/bundle_stdout.log"
  shasum -a 256 "$W/instance.cnf" | cut -d' ' -f1 > "$W/cnf.sha256"
  shasum -a 256 "$W/proof.drat" | cut -d' ' -f1 > "$W/proof.sha256"
  stat -f %z "$W/proof.drat" > "$W/proof.bytes"
  "$DT" "$W/instance.cnf" "$W/proof.drat" -t 40000 > "$W/own_drat.log" 2>&1
  echo "replayed $TAG"
}
run s165_24 24 1 6 5
run t235_23 23 2 3 5
run s236_29 29 2 3 6
echo "replay finished"
