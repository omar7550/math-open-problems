#!/bin/sh
# lane.sh SCRATCH HOSTLABEL LANE TAG...   -- run replay.py for the tags one after the other.
# The caller records the PID of this shell; the lane is stopped by PID only.
S="$1"; H="$2"; L="$3"; shift 3
for t in "$@"; do
  echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) START $t" >> "$S/out/lane_$L.log"
  python3 -B "$S/src/replay.py" --results "$S/results.jsonl" --tag "$t" --src "$S/src" \
     --kissat "$S/tools/kissat/build/kissat" --drat "$S/tools/drat-trim/drat-trim" \
     --work "$S/work" --out "$S/out" --host "$H" --meta-dir "$S/meta" \
     --big-lock "$S/biglock" --big-slots 2 \
     >> "$S/out/lane_$L.out" 2>&1
  echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) END $t rc=$?" >> "$S/out/lane_$L.log"
done
echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) LANE_DONE" >> "$S/out/lane_$L.log"
