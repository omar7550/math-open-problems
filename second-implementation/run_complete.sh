#!/bin/bash
# launches the completion searches (6 processes), records PIDs
cd "$(dirname "$0")"
: > pids.txt
( nohup nice -n 5 bash -c './classify complete 13 levels.txt comp_a13.txt 0 1 > comp_a13.log 2>&1; ./classify complete 12 levels.txt comp_a12.txt 0 1 > comp_a12.log 2>&1; ./classify complete 11 levels.txt comp_a11.txt 0 1 > comp_a11.log 2>&1; ./classify complete 10 levels.txt comp_a10.txt 0 1 > comp_a10.log 2>&1' > /dev/null 2>&1 & echo $! >> pids.txt )
for p in 0 1; do ( nohup nice -n 5 ./classify complete 9 levels.txt comp_a9_p$p.txt $p 2 > comp_a9_p$p.log 2>&1 & echo $! >> pids.txt ); done
for p in 0 1 2; do ( nohup nice -n 5 ./classify complete 8 levels.txt comp_a8_p$p.txt $p 3 > comp_a8_p$p.log 2>&1 & echo $! >> pids.txt ); done
sleep 1; cat pids.txt
