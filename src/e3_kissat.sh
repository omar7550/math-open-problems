#!/bin/bash
# usage: e3_kissat.sh DESIGNS.jsonl NAME ENC(E3) dual|nodual TIME OUTDIR
# Pure-CNF instance (GF(2)-eliminated parity system as clauses), kissat with a DRAT proof, drat-trim check.
# Prints one JSON result line.  KISSAT and DRAT_TRIM give the tool paths.
D=$1; NAME=$2; ENC=$3; DU=$4; TMO=$5; OUT=$6
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$OUT"
CNF="$OUT/$NAME.$ENC.$DU.cnf"; PRF="$OUT/$NAME.$ENC.$DU.drat"
python3 "$HERE/bw_sat.py" "$D" "$NAME" "$ENC" $([ "$DU" = nodual ] && echo nodual) > "$CNF"
SHA=$(sha256sum "$CNF" | cut -d" " -f1)
T0=$(date +%s)
${KISSAT:-kissat} -q --time=$TMO "$CNF" "$PRF" > "$OUT/$NAME.$ENC.$DU.kissat.out" 2>&1
RC=$?
T1=$(date +%s)
V=UNKNOWN; PROOF=none; DS=0
if [ $RC = 10 ]; then V=SAT; fi
if [ $RC = 20 ]; then
  V=UNSAT
  ${DRAT_TRIM:-drat-trim} "$CNF" "$PRF" -t 40000 > "$OUT/$NAME.$ENC.$DU.drat-trim.log" 2>&1
  if grep -q "s VERIFIED" "$OUT/$NAME.$ENC.$DU.drat-trim.log"; then PROOF=drat-verified; else PROOF=drat-failed; fi
  DS=$(( $(date +%s) - T1 ))
fi
BYTES=$(stat -c %s "$PRF" 2>/dev/null || echo 0)
echo "{\"design\": \"$NAME\", \"mode\": \"bal:Z2\", \"solver\": \"kissat\", \"enc\": \"$ENC\", \"dual\": $([ "$DU" = dual ] && echo true || echo false), \"verdict\": \"$V\", \"seconds\": $((T1-T0)), \"time_limit\": $TMO, \"proof\": \"$PROOF\", \"drat_s\": $DS, \"drat_bytes\": $BYTES, \"cnf_sha256\": \"$SHA\"}"
rm -f "$PRF"
[ "$V" = SAT ] || rm -f "$CNF"
