#!/bin/sh
# Plain-running ruin counts and one-generation retreats of the front (ruin.py plain), gump's skin chain L = 5.
# A, D: loop^2 12 tube (2,2),(0,160), runs of 20000 replicas x 140 generations.  C: loop^2 16 tube (4,0),(0,120).
cd "$(dirname "$0")"
o=../../scratch/blast/b2drift/s2
case "$1" in
A) for s in 101 102 103 104 105 106 107 108 109 110; do nice -n 10 python3 ruin.py plain 2 2 160 5 20000 140 60 3 $s 1660 1778 20 > $o/plain12_$s.txt 2>&1; done ;;
D) for s in 111 112 113 114 115 116 117 118; do nice -n 10 python3 ruin.py plain 2 2 160 5 20000 140 60 3 $s 1660 1778 20 > $o/plain12_$s.txt 2>&1; done ;;
C) for s in 201 202 203 204 205; do nice -n 10 python3 ruin.py plain 4 0 120 5 20000 140 60 3 $s 1660 1778 12 > $o/plain16_$s.txt 2>&1; done ;;
esac
