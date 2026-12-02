#!/bin/sh
# The front of an empty band on gump's loop^2 12 tube (2,2),(0,D), skin chain with 5 real layers (coins 1660/4096,
# 1778/4096). Two processes: three cloning replications, three plain-running replications. Sized for a busy machine.
cd "$(dirname "$0")"
o=../../scratch/blast/b2drift
(for s in 1 2 3; do BAND=60 python3 skin.py clone 2 2 120 5 1000 70 20 60 $s 1660 1778 0.9 1.1 1.21 1.28 1.4 1.6 > $o/skin_clone_$s.txt 2>&1; done; echo DONE > $o/skin_clone_done) &
(for s in 11 12 13; do python3 skin.py tail 2 2 160 5 1500 70 140 $s 1660 1778 > $o/skin_tail_$s.txt 2>&1; done; echo DONE > $o/skin_tail_done) &
wait
