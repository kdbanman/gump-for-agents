#!/bin/sh
# validate.sh: sw.c against reference/oracle.py (see validate.py).  Writes validate_out.txt.  About three minutes.
cd "$(dirname "$0")"
B=../../scratch/audit_sweep/bin; mkdir -p $B
gcc -O3 -march=native -o $B/sw sw.c || exit 1
{
# the chain, L = 5, with the wall and the cut, 500 + 500 generations x 4 lanes
python3 validate.py $B/sw 2 2 20 5 1660 1778 3 10 500 500 11 1
python3 validate.py $B/sw 2 2 20 5 1660 1778 3 10 500 500 12 -1
python3 validate.py $B/sw 4 0 12 5 1660 1778 3 7 500 500 13 1
python3 validate.py $B/sw 4 0 12 5 1660 1778 3 7 500 500 14 -1
python3 validate.py $B/sw 1 3 20 5 1660 1778 12 16 500 500 15 1
python3 validate.py $B/sw 1 3 40 5 1660 1778 3 30 300 300 17 -1
python3 validate.py $B/sw 1 3 40 5 1660 1778 3 30 300 300 18 1
# gump itself (L = 8, no coins), with and without a wall and a cut
python3 validate.py $B/sw 2 2 20 8 0 0 3 10 500 500 21 1
python3 validate.py $B/sw 2 2 20 8 0 0 0 20 500 500 22 1
python3 validate.py $B/sw 4 0 12 8 0 0 3 7 500 500 23 1
# the band protocol (two fronts, no wall): chain and gump; the recorded A_t, B_t are recomputed too
python3 validate.py $B/sw 2 2 30 5 1660 1778 15 14 300 300 31 1 band
python3 validate.py $B/sw 2 2 30 8 0 0 15 14 300 300 32 1 band
# negative controls: one neighbour entry replaced; each must FAIL
python3 validate.py $B/sw 2 2 20 5 1660 1778 3 10 30 30 11 1 break
python3 validate.py $B/sw 2 2 20 8 0 0 3 10 30 30 21 1 break
python3 validate.py $B/sw 4 0 12 5 1660 1778 3 7 30 30 13 1 break
} > validate_out.txt 2>&1
grep -c 'VALIDATION PASSED' validate_out.txt
grep -c 'NEGATIVE CONTROL VALIDATION FAILED' validate_out.txt
