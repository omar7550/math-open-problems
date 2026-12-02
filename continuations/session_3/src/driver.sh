#!/usr/bin/env bash
set -euo pipefail
S="$HOME/.cache/mixedcage4-scratch"
exec python3 "$S/src/run_tranche.py" \
  --kissat "$S/tools/kissat/build/kissat" \
  --drat-trim "$S/tools/drat-trim/drat-trim" \
  --scratch "$S" \
  --out "$S/out" \
  --certs "$S/certs" \
  --queue "$S/src/queue.jsonl" \
  --workers 4
