#!/bin/sh
# Cloned exponents of tube fronts and the lifetimes they are compared with (README, "the sweep price").
# One process at a time; output under research/scratch/blast/b2drift/. About 25 minutes.
cd "$(dirname "$0")"
o=../../scratch/blast/b2drift
python3 sweep.py clone 1 1 330 40 120 3000 11 0.30 0.45 0.55 0.60 0.64 0.68 0.72 > $o/clone_11.txt 2>&1
python3 sweep.py clone 1 0 330 40 120 3000 21 0.04 0.07 0.10 0.12 0.14 0.17 > $o/clone_10.txt 2>&1
python3 sweep.py clone 2 0 330 40 120 2000 22 0.8 1.1 1.3 1.45 1.6 1.75 > $o/clone_20.txt 2>&1
python3 sweep.py clone 3 0 330 40 120 1500 23 1.2 1.6 2.0 2.3 2.6 2.9 > $o/clone_30.txt 2>&1
: > $o/life_10.txt
for D in 8 12 16 20 24 32 40 56; do python3 life.py 1 0 $D 2000 300 6000 $D >> $o/life_10.txt 2>&1; done
python3 sweep.py tube 1 0 300 300 3000 5 > $o/tube_10.txt 2>&1
python3 sweep.py tube 1 1 420 300 3000 6 > $o/tube_11.txt 2>&1
echo DONE >> $o/life_10.txt
