#!/bin/sh
# Fourth queue (process A, after run_plain3.sh): the loop^2 13 tube (1,3),(0,260) (3 cells a unit of s, barrier
# a = 6 units = 18 cells as on the loop^2 12 tube): validation of the fast stepper on (1,3),(0,7), then two runs.
cd "$(dirname "$0")"
o=../../scratch/blast/b2drift/s2
nice -n 10 python3 ruin.py fastvalidate 1 3 7 1000 > $o/validate_fast_13.txt 2>&1   # N = 7 < 8 layers: the lift is invalid; see run_dice_wide.sh
for s in 401 402; do nice -n 10 python3 ruin.py plain 1 3 260 5 20000 140 60 6 $s 1660 1778 30 > $o/plain13_$s.txt 2>&1; done
