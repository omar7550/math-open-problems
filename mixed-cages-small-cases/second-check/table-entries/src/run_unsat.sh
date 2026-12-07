#!/bin/bash
# run_unsat.sh TAG N R Z G ROOT LEX [TIMELIMIT_SEC] [ENCODER]
# Encode with the audit encoder (mc_encoder.py, or mc_encoder_walk.py for r = 1 and girth >= 7),
# solve with kissat 4.0.4 writing a binary DRAT proof, check the proof with the drat-trim built
# for this audit (commit 2e3b2dc0), append one JSON line to $RES.  CNFs and proofs stay in scratch.
TAG=$1; N=$2; R=$3; Z=$4; G=$5; ROOT=$6; LEX=$7; TL=${8:-0}; ENC=${9:-mc_encoder.py}
SRC=$(cd "$(dirname "$0")" && pwd)
S=${MC_SCRATCH:-${TMPDIR:-/tmp}/mixedcage-second-check}
KISSAT=${KISSAT:-kissat}
DRAT=${DRATTRIM:-drat-trim}
RES=${RES:-$SRC/../out/results.jsonl}
SHA=${SHA:-sha256sum}
W=$S/work/$TAG
# one job per tag at a time: two lanes must never write the same CNF and proof files
mkdir -p "$S/work"; if ! mkdir "$S/work/$TAG.lock" 2>/dev/null; then echo "skip $TAG (already taken by another lane)"; exit 0; fi
mkdir -p "$W"
python3 "$SRC/$ENC" --n $N --r $R --z $Z --g $G --root $ROOT --lex "$LEX" --out "$W/f.cnf" --map "$W/map.json" > "$W/enc.log" 2>&1 || { echo "encode failed $TAG"; exit 1; }
CNFSHA=$($SHA "$W/f.cnf" | cut -d' ' -f1)
T0=$(python3 -c 'import time; print(time.time())')
if [ "$TL" != "0" ]; then KOPT="--time=$TL"; else KOPT=""; fi
"$KISSAT" -q $KOPT "$W/f.cnf" "$W/proof.drat" > "$W/solver.log" 2>&1
RC=$?
T1=$(python3 -c 'import time; print(time.time())')
STATUS=unknown; DV=none; PSHA=none; PBYTES=0; T2=$T1
if [ $RC -eq 10 ]; then STATUS=SAT; fi
if [ $RC -eq 20 ]; then
  STATUS=UNSAT
  PBYTES=$(wc -c < "$W/proof.drat" | tr -d ' ')
  PSHA=$($SHA "$W/proof.drat" | cut -d' ' -f1)
  "$DRAT" "$W/f.cnf" "$W/proof.drat" -t 40000 > "$W/drat.log" 2>&1
  T2=$(python3 -c 'import time; print(time.time())')
  # drat-trim writes "\rs VERIFIED": strip carriage returns before matching; its exit code is not a verdict.
  if tr '\r' '\n' < "$W/drat.log" | grep -q "^s NOT VERIFIED"; then DV=NOT_VERIFIED
  elif tr '\r' '\n' < "$W/drat.log" | grep -q "^s VERIFIED"; then DV=VERIFIED
  else DV=NO_VERDICT; fi
fi
python3 - "$TAG" $N $R $Z $G "$ROOT" "$LEX" $STATUS $DV $CNFSHA $PSHA $PBYTES $T0 $T1 $T2 "$W/enc.log" "$ENC" "$W/drat.log" >> "$RES" <<'PY'
import sys, json, re, os
a = sys.argv[1:]
d = {"tag": a[0], "n": int(a[1]), "r": int(a[2]), "z": int(a[3]), "g": int(a[4]),
  "root": a[5], "lex": a[6], "status": a[7], "drat": a[8], "cnf_sha256": a[9],
  "proof_sha256": a[10], "proof_bytes": int(a[11]),
  "solve_sec": round(float(a[13]) - float(a[12]), 2), "drat_sec": round(float(a[14]) - float(a[13]), 2),
  "encoder_file": a[16], "encoder": open(a[15]).read().strip(), "host": os.uname().nodename}
if d["status"] == "UNSAT" and os.path.exists(a[17]):
    log = open(a[17]).read().replace("\r", "\n")
    lines = [l.strip() for l in log.split("\n")]
    verdicts = [l for l in lines if l.startswith("s ")]
    m = re.search(r"parsing input formula with (\d+) variables and (\d+) clauses", log)
    b = re.search(r"read (\d+) bytes from proof file", log)
    e = re.search(r"vars (\d+) clauses (\d+)", d["encoder"])
    d["drat_log_formula_matches_encoder"] = bool(m and e and m.groups() == e.groups())
    d["drat_log_proof_bytes_match"] = bool(b and int(b.group(1)) == d["proof_bytes"])
    d["drat_log_verdict_lines"] = verdicts
    d["final"] = "VERIFIED" if (verdicts == ["s VERIFIED"] and d["drat_log_formula_matches_encoder"] and d["drat_log_proof_bytes_match"]) else "CHECK_LOG"
print(json.dumps(d))
PY
mkdir -p "$SRC/../out/jobs/$TAG"; cp "$W/enc.log" "$W/solver.log" "$SRC/../out/jobs/$TAG/" 2>/dev/null; [ -f "$W/drat.log" ] && tr '\r' '\n' < "$W/drat.log" | grep -v '^$' | tail -25 > "$SRC/../out/jobs/$TAG/drat.log"
rm -f "$W/proof.drat" "$W/f.cnf" "$W/map.json"
echo "done $TAG $STATUS $DV"
