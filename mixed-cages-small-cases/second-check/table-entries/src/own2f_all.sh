#!/bin/bash
# own2f_all.sh CERT.json OUT.jsonl : the 2-factor argument with the audit's own formula:
# first 4 C_6 with blocking clauses for the 24 graphs, then the 25 other partitions.
SRC=$(cd "$(dirname "$0")" && pwd)
CERT=$1; OUT=$2
python3 "$SRC/own_2factor.py" p_6_6_6_6 6,6,6,6 --block "$CERT" --time 2400 >> "$OUT" 2>> "$OUT.err"
for P in 9,5,5,5 8,6,5,5 7,7,5,5 7,6,6,5 8,8,8 9,8,7 9,9,6 10,7,7 10,8,6 10,9,5 11,7,6 11,8,5 12,6,6 12,7,5 13,6,5 14,5,5 12,12 13,11 14,10 15,9 16,8 17,7 18,6 19,5 24; do
  python3 "$SRC/own_2factor.py" p_$(echo $P | tr , _) $P --time 1200 >> "$OUT" 2>> "$OUT.err"
done
echo "own2f finished $(date -u +%H:%M:%S)" >> "$OUT.err"
