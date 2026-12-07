#!/bin/bash
# run_unsat.sh TAG N R Z G ROOT LEX [TIMELIMIT_SEC]
# encode with mc_encoder.py, solve with kissat writing a DRAT proof, check the proof
# with the locally built drat-trim, append one JSON line to out/results.jsonl
TAG=$1; N=$2; R=$3; Z=$4; G=$5; ROOT=$6; LEX=$7; TL=${8:-0}
BASE=$(cd "$(dirname "$0")/.." && pwd)
W=$BASE/work/$TAG; mkdir -p "$W"
python3 "$BASE/src/mc_encoder.py" --n $N --r $R --z $Z --g $G --root $ROOT --lex "$LEX" --out "$W/f.cnf" --map "$W/map.json" > "$W/enc.log" 2>&1 || { echo "encode failed $TAG"; exit 1; }
CNFSHA=$(shasum -a 256 "$W/f.cnf" | cut -d' ' -f1)
T0=$(python3 -c 'import time; print(time.time())')
if [ "$TL" != "0" ]; then KOPT="--time=$TL"; else KOPT=""; fi
kissat -q $KOPT "$W/f.cnf" "$W/proof.drat" > "$W/solver.log" 2>&1
RC=$?
T1=$(python3 -c 'import time; print(time.time())')
STATUS=unknown; DRAT=none; PSHA=none; PBYTES=0; T2=$T1
if [ $RC -eq 10 ]; then STATUS=SAT; fi
if [ $RC -eq 20 ]; then
  STATUS=UNSAT
  PBYTES=$(stat -f %z "$W/proof.drat")
  PSHA=$(shasum -a 256 "$W/proof.drat" | cut -d' ' -f1)
  "$BASE/tools/drat-trim/drat-trim" "$W/f.cnf" "$W/proof.drat" -t 40000 > "$W/drat.log" 2>&1
  T2=$(python3 -c 'import time; print(time.time())')
  # drat-trim writes "\rs VERIFIED": strip carriage returns before matching.
  # Its exit code is not a verdict (several error paths exit 0), so only the log counts.
  if tr '\r' '\n' < "$W/drat.log" | grep -q "^s NOT VERIFIED"; then DRAT=NOT_VERIFIED
  elif tr '\r' '\n' < "$W/drat.log" | grep -q "^s VERIFIED"; then DRAT=VERIFIED
  else DRAT=NO_VERDICT; fi
fi
python3 - "$TAG" $N $R $Z $G "$ROOT" "$LEX" $STATUS $DRAT $CNFSHA $PSHA $PBYTES $T0 $T1 $T2 "$W/enc.log" >> "$BASE/out/results.jsonl" <<'PY'
import sys, json
a = sys.argv[1:]
print(json.dumps({"tag": a[0], "n": int(a[1]), "r": int(a[2]), "z": int(a[3]), "g": int(a[4]),
  "root": a[5], "lex": a[6], "status": a[7], "drat": a[8], "cnf_sha256": a[9],
  "proof_sha256": a[10], "proof_bytes": int(a[11]),
  "solve_sec": round(float(a[13]) - float(a[12]), 2), "drat_sec": round(float(a[14]) - float(a[13]), 2),
  "encoder": open(a[15]).read().strip()}))
PY
if [ "$STATUS" = "UNSAT" ] && [ "$DRAT" = "VERIFIED" ]; then rm -f "$W/proof.drat" "$W/f.cnf"; fi
echo "done $TAG $STATUS $DRAT"
