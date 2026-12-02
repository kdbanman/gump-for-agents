#!/bin/sh
# Third queue (process A, after seed 106): the rest of the loop^2 12 runs, one more girth-6 run, one more loop^2 16 run.
cd "$(dirname "$0")"
o=../../scratch/blast/b2drift/s2
for s in 107 108 109 110; do nice -n 10 python3 ruin.py plain 2 2 160 5 20000 140 60 3 $s 1660 1778 20 > $o/plain12_$s.txt 2>&1; done
nice -n 10 python3 ruin.py plain 6 0 110 5 20000 140 60 3 303 1660 1778 8 > $o/plain36_303.txt 2>&1
nice -n 10 python3 ruin.py plain 4 0 120 5 20000 140 60 3 204 1660 1778 12 > $o/plain16_204.txt 2>&1
