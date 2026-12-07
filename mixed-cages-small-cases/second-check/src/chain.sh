#!/bin/bash
# chain.sh JOBFILE -- run the jobs of JOBFILE one after another (one core).
# job line: TAG N R Z G ROOT LEX TIMELIMIT   (LEX "-" = none)
BASE=$(cd "$(dirname "$0")/.." && pwd)
while read -r TAG N R Z G ROOT LEX TL; do
  [ -z "$TAG" ] && continue
  [ "$LEX" = "-" ] && LEX=""
  "$BASE/src/run_unsat.sh" "$TAG" $N $R $Z $G "$ROOT" "$LEX" "$TL"
done < "$1"
echo "chain finished $1"
