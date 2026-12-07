#!/bin/bash
# usage: runbg.sh NAME command ...   run at nice 5 in the background, log to out/NAME.log, record the PID
name=$1; shift
nohup nice -n 5 "$@" > out/$name.log 2>&1 &
echo "$! $name" >> out/pids.txt
echo "started $name pid $!"
