#!/bin/sh
# claim5.sh: the front's profile and the face density behind the front before a retreat (SWEEP.md 7.4, last bullets).
# One run of 600 cycles x 512 lanes on the reviewed protocol, seed 9101.  -> results/claim5.txt
cd "$(dirname "$0")"
B=../../scratch/audit_sweep/bin; S=../../scratch/audit_sweep
SW_PROF=$S/prof12.txt SW_WAKE=$S/wake12.bin $B/sw front 2 2 200 5 1660 1778 3 45 70 200 600 9101 1 1 $S/wk12.bin 2>/dev/null
{
echo "PROFILE (generations >= 20 after the cut): density of the unit k units behind the front, face and layer 1"
python3 - $S/prof12.txt <<'PY'
import sys
L = open(sys.argv[1]).read().split("\n"); n = float(L[0].split()[1]); cpu = int(L[0].split()[3])
for ln in L[1:]:
    t = ln.split()
    if t: print(f"  k = {int(t[1]):2d}: face {float(t[2]) / n / cpu:.4f}   layer 1 {float(t[3]) / n / cpu:.4f}")
PY
echo "WAKE"
python3 wake.py $S/wk12.bin $S/wake12.bin 6
} > results/claim5.txt
rm -f $S/wake12.bin $S/wk12.bin
