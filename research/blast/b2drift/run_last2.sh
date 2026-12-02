#!/bin/sh
# The loop^2 13 tube (1,3),(0,320) with a wall of 12 units (36 cells): on this lattice a unit of s holds 3 cells and
# in-layer neighbours differ by up to 4 units, so the default wall of 3 units let the living stretch reinfect the
# band across the wrap (both earlier attempts aborted on the check "front reached the end").
cd "$(dirname "$0")"
o=../../scratch/blast/b2drift/s2
WALL=12 nice -n 10 python3 ruin.py plain 1 3 320 5 20000 140 60 6 404 1660 1778 30 > $o/plain13_404.txt 2>&1
