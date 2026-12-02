#!/bin/sh
# Second and third replications of the surrogate's cloned roots (tubes (1,1) and (2,0)); one process.
cd "$(dirname "$0")"
o=../../scratch/blast/b2drift
python3 sweep.py clone 1 1 330 40 120 3000 12 0.45 0.60 0.66 0.70 0.74 > $o/clone_11_s12.txt 2>&1
python3 sweep.py clone 2 0 330 40 120 2000 24 1.1 1.4 1.5 1.6 1.75 > $o/clone_20_s24.txt 2>&1
python3 sweep.py clone 1 1 330 40 120 3000 13 0.45 0.60 0.66 0.70 0.74 > $o/clone_11_s13.txt 2>&1
python3 sweep.py clone 2 0 330 40 120 2000 25 1.1 1.4 1.5 1.6 1.75 > $o/clone_20_s25.txt 2>&1
echo DONE > $o/rep_done
