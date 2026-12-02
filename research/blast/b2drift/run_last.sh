#!/bin/sh
# Last queue (process A, after the surrogate (3,0) seed 2): one loop^2 13 run on a long enough tube (D = 260 was too
# short: the front moves > 1.3 units of 3 cells a generation), then surrogate (6,0) by splitting, then (3,0) seed 3.
cd "$(dirname "$0")"
o=../../scratch/blast/b2drift/s2
nice -n 10 python3 ruin.py plain 1 3 420 5 20000 140 60 6 403 1660 1778 30 > $o/plain13_403.txt 2>&1
for s in 1 2; do nice -n 10 python3 ruin.py dice 6 0 110 5000 6 3 $s 2 6 > $o/ruin_d60_$s.txt 2>&1; done
nice -n 10 python3 ruin.py dice 3 0 110 5000 10 3 3 3 10 > $o/ruin_d30_3.txt 2>&1
