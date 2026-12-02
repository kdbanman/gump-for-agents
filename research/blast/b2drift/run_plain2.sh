#!/bin/sh
# Second queue of plain-running ruin counts (process B): four more loop^2 12 runs, three loop^2 16 runs, then the
# validation of the fast stepper on a (6,0) slab and two runs of the girth-6 tube (6,0),(0,110) (18 cells a unit).
cd "$(dirname "$0")"
o=../../scratch/blast/b2drift/s2
for s in 111 112 113 114; do nice -n 10 python3 ruin.py plain 2 2 160 5 20000 140 60 3 $s 1660 1778 20 > $o/plain12_$s.txt 2>&1; done
for s in 201 202 203; do nice -n 10 python3 ruin.py plain 4 0 120 5 20000 140 60 3 $s 1660 1778 12 > $o/plain16_$s.txt 2>&1; done
nice -n 10 python3 ruin.py fastvalidate 6 0 4 1000 > $o/validate_fast_60.txt 2>&1
for s in 301 302; do nice -n 10 python3 ruin.py plain 6 0 110 5 20000 140 60 3 $s 1660 1778 8 > $o/plain36_$s.txt 2>&1; done
