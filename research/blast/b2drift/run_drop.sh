#!/bin/sh
# All droplet runs behind README's tables. Output: research/scratch/blast/b2drift/drop.txt (about 15-25 minutes, one core).
cd "$(dirname "$0")"
out=../../scratch/blast/b2drift/drop.txt
: > $out
python3 front.py drop 2 12 16 20000 11 empty half >> $out
python3 front.py drop 3 16 24 20000 12 empty half >> $out
for s in 1 2 3 4; do python3 front.py drop 4 20 32 10000 4$s empty half >> $out; done
for s in 1 2 3 4 5 6; do python3 front.py drop 5 24 40 10000 5$s empty half >> $out; done
for s in 1 2 3 4 5 6; do python3 front.py drop 6 28 48 10000 6$s empty half >> $out; done
for o in full p0.15 p0.3 p0.5 p0.7 p0.85 xy; do for s in 1 2; do python3 front.py drop 4 20 32 10000 7$s $o half >> $out; done; done
for i in qsd xy full; do for o in empty p0.5 full; do python3 front.py drop 4 20 32 10000 81 $o $i >> $out; done; done
echo DONE >> $out
