#!/bin/sh
# Ruin curves of tube fronts by splitting (ruin.py). Process A: gump's loop^2 12 tube, independent replications.
# Process B: the surrogate's tubes (1,1) and (2,0), then gump's loop^2 16 tube. Output under research/scratch/blast/b2drift/s2/.
cd "$(dirname "$0")"
o=../../scratch/blast/b2drift/s2
case "$1" in
A) for s in 1 2 3 4 5 6 7 8; do nice -n 10 python3 ruin.py fast 2 2 84 5 5000 24 3 $s 1660 1778 > $o/ruin12_$s.txt 2>&1; done ;;
B) for s in 1 2 3 4; do nice -n 10 python3 ruin.py dice 1 1 110 5000 25 3 $s > $o/ruin_d11_$s.txt 2>&1; done ;;
esac
