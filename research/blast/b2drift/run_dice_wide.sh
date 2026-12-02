#!/bin/sh
# Surrogate tubes of girth 3 and 6 by splitting (ruin.py dice): (3,0),(0,110), 9 cells a unit, 10 levels;
# (6,0),(0,110), 18 cells a unit, 6 levels. Three replications each.
cd "$(dirname "$0")"
o=../../scratch/blast/b2drift/s2
# first: the fast stepper on a (1,3) slab wide enough for the covering cubic torus (N = HD >= 10; (1,3),(0,7) is too thin)
nice -n 10 python3 ruin.py fastvalidate 1 3 10 1000 > $o/validate_fast_13b.txt 2>&1
for s in 1 2 3; do nice -n 10 python3 ruin.py dice 3 0 110 5000 10 3 $s 3 10 > $o/ruin_d30_$s.txt 2>&1; done
for s in 1 2 3; do nice -n 10 python3 ruin.py dice 6 0 110 5000 6 3 $s 2 6 > $o/ruin_d60_$s.txt 2>&1; done
