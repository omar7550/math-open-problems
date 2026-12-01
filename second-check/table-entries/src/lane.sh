#!/bin/bash
# lane.sh JOBSFILE : (LANE_NICE: extra niceness per job, default 10) run the jobs of JOBSFILE one after the other (one core), each line
# "TAG N R Z G ROOT LEX TIMELIMIT [ENCODER]"; lines starting with # are skipped.
SRC=$(cd "$(dirname "$0")" && pwd)
while read -r TAG N R Z G ROOT LEX TL ENC; do
  case "$TAG" in ""|\#*) continue;; esac
  [ "$LEX" = "-" ] && LEX=""
  nice -n ${LANE_NICE:-10} "$SRC/run_unsat.sh" "$TAG" $N $R $Z $G $ROOT "$LEX" $TL ${ENC:-mc_encoder.py}
done < "$1"
echo "lane $1 finished $(date -u +%H:%M:%S)"
