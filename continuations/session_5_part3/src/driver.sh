#!/usr/bin/env bash
set -euo pipefail
S="$HOME/.cache/mixedcage6-p3-scratch"
exec python3 "$S/src/run_tranche.py" \
  --kissat "$S/tools/kissat/build/kissat" \
  --drat-trim "$S/tools/drat-trim/drat-trim" \
  --scratch "$S" \
  --out "$S/out" \
  --certs "$S/certs" \
  --queue "$S/src/queue.jsonl" \
  --stop-file "$S/STOP" \
  --max-wall-sec 14400 \
  --keep-alive \
  --workers 4
