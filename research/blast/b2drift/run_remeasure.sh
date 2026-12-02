#!/bin/sh
# The last half hour: the weakest number (loop^2 13, two runs so far) gets two more runs, one per process.
cd "$(dirname "$0")"
o=../../scratch/blast/b2drift/s2
WALL=12 nice -n 10 python3 ruin.py plain 1 3 320 5 20000 140 60 6 $1 1660 1778 30 > $o/plain13_$1.txt 2>&1
