#!/bin/sh
# The front of an empty band on gump's loop^2 12 tube (2,2),(0,D), skin chain with 5 real layers. Two processes.
cd "$(dirname "$0")"
o=../../scratch/blast/b2drift
(for s in 1 2 3; do python3 skin.py clone 2 2 200 5 1500 100 30 100 $s 1660 1778 0.6 1.0 1.21 1.28 1.6 2.0 2.6 > $o/skin_clone_$s.txt 2>&1; done; echo DONE > $o/skin_clone_done) &
(for s in 11 12 13; do python3 skin.py tail 2 2 200 5 2000 100 220 $s 1660 1778 > $o/skin_tail_$s.txt 2>&1; done; echo DONE > $o/skin_tail_done) &
wait
