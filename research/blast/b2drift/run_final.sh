#!/bin/sh
# Re-measuring the weakest numbers in the last hour: more loop^2 16 runs (A); a second loop^2 13 run, then one more
# loop^2 16 run (B).
cd "$(dirname "$0")"
o=../../scratch/blast/b2drift/s2
case "$1" in
A) for s in 205 206; do nice -n 10 python3 ruin.py plain 4 0 120 5 20000 140 60 3 $s 1660 1778 12 > $o/plain16_$s.txt 2>&1; done ;;
B) WALL=12 nice -n 10 python3 ruin.py plain 1 3 320 5 20000 140 60 6 405 1660 1778 30 > $o/plain13_405.txt 2>&1
   nice -n 10 python3 ruin.py plain 4 0 120 5 20000 140 60 3 207 1660 1778 12 > $o/plain16_207.txt 2>&1 ;;
esac
