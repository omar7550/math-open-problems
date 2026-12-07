#!/usr/bin/env bash
# Run the second implementation (bw25_colsolve.c) across all 78 designs.
# Usage: run_check_d.sh [THREADS] [OUT_LOG]
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
THREADS="${1:-4}"
OUT_LOG="${2:-/tmp/bw25_colsolve_all78.log}"

TMPDIR_WORK="$(mktemp -d)"
trap 'rm -rf "$TMPDIR_WORK"' EXIT

gcc -O3 -pthread -Wall "$ROOT/second-implementation/src/bw25_colsolve.c" -lm -o "$TMPDIR_WORK/bw25_colsolve"

DESIGNS=(
  d25_01
  d25_60 d25_76 d25_38 d25_78 d25_31 d25_77 d25_58 d25_41 d25_44 d25_35
  d25_33 d25_56 d25_25 d25_59 d25_54 d25_51 d25_55 d25_47 d25_70 d25_73
  d25_67 d25_36 d25_61 d25_26 d25_64 d25_65 d25_52 d25_57 d25_42 d25_50
  d25_49 d25_28 d25_40 d25_48 d25_74 d25_39 d25_30 d25_37 d25_19 d25_71
  d25_34 d25_66 d25_69 d25_68 d25_29 d25_43 d25_46 d25_45 d25_27 d25_62
  d25_32 d25_75
  d25_02 d25_03 d25_04 d25_05 d25_06 d25_07 d25_08 d25_09 d25_10 d25_11
  d25_12 d25_13 d25_14 d25_15 d25_16 d25_17 d25_18 d25_20 d25_21 d25_22
  d25_23 d25_24 d25_53 d25_63 d25_72
)

: > "$OUT_LOG"
for nm in "${DESIGNS[@]}"; do
  line=$("$TMPDIR_WORK/bw25_colsolve" "$ROOT/data/d25.jsonl" --threads "$THREADS" --best-root "$nm")
  echo "$line" | tee -a "$OUT_LOG"
  if [[ "$nm" != "d25_02" && "$line" == *"verdict=SAT"* ]]; then
    echo "DISAGREEMENT DETECTED ON $nm!" | tee -a "$OUT_LOG"
    exit 42
  fi
done
echo "ALL_78_DONE" | tee -a "$OUT_LOG"
