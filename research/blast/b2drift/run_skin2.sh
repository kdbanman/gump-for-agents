#!/bin/sh
# Plain-running statistics of the front on gump's loop^2 12 and loop^2 16 tubes (skin chain, 5 real layers), six
# replications each, two processes; then lundberg.py pools them.
cd "$(dirname "$0")"
o=../../scratch/blast/b2drift
(for s in 21 22 23 24 25 26; do python3 skin.py tail 2 2 160 5 1500 70 140 $s 1660 1778 > $o/tail12_$s.txt 2>&1; done) &
(for s in 31 32 33 34 35 36; do python3 skin.py tail 4 0 120 5 1500 70 140 $s 1660 1778 > $o/tail16_$s.txt 2>&1; done) &
wait
echo DONE > $o/skin2_done
