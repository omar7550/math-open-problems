#!/bin/sh
# lane_after.sh SCRATCH HOSTLABEL LANE WAITPID TIMELIMIT TAG...
# Waits until process WAITPID has ended, then runs replay.py for the tags with the given
# wall-clock limit for the solver (second-encoder attempts on orders the tranche left
# without an answer).  The caller records the PID of this shell; stopped by PID only.
S="$1"; H="$2"; L="$3"; W="$4"; TL="$5"; shift 5
while kill -0 "$W" 2>/dev/null; do sleep 10; done
for t in "$@"; do
  echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) START $t (limit $TL s)" >> "$S/out/lane_$L.log"
  python3 -B "$S/src/replay.py" --results "$S/results.jsonl" --tag "$t" --src "$S/src" \
     --kissat "$S/tools/kissat/build/kissat" --drat "$S/tools/drat-trim/drat-trim" \
     --work "$S/work" --out "$S/out" --host "$H" --time-limit "$TL" --big-lock "$S/biglock" --big-slots 3 \
     >> "$S/out/lane_$L.out" 2>&1
  echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) END $t rc=$?" >> "$S/out/lane_$L.log"
done
echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) LANE_DONE" >> "$S/out/lane_$L.log"
