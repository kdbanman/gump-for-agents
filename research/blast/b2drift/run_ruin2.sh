#!/bin/sh
# More surrogate ruin curves (process B, after run_ruin.sh B): tube (1,1) to 30 levels, tube (2,0) to 16 levels.
cd "$(dirname "$0")"
o=../../scratch/blast/b2drift/s2
for s in 5 6 7 8 9 10 11 12; do nice -n 10 python3 ruin.py dice 1 1 110 5000 30 3 $s 8 20 > $o/ruin_d11_$s.txt 2>&1; done
for s in 1 2 3 4 5 6 7 8; do nice -n 10 python3 ruin.py dice 2 0 110 5000 16 3 $s 6 16 > $o/ruin_d20_$s.txt 2>&1; done
