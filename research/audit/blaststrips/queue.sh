#!/bin/sh
# The runs of this review, one core, about 2 h 35 min.  sh research/audit/blaststrips/queue.sh  (appends one line a
# run to research/audit/blaststrips/runs.txt; vessels are built by vessel.py into research/scratch/audit_strips)
cd "$(dirname "$0")/../../.." || exit 1
S=research/scratch/audit_strips
O=research/audit/blaststrips/runs.txt
gcc -O3 -march=native -o $S/sf research/audit/blaststrips/sf.c -lm || exit 1
v() { [ -s $S/$1.bin ] || python3 research/audit/blaststrips/vessel.py $(echo $1 | tr _ ' ') > /dev/null; }
r() { v $1; nice -n 5 $S/sf $S/$1.bin life $2 $3 100000000 $4 0.4 $5 >> $O; }   # vessel seed T0 seconds PK
# 1. anchors and the cheap rows (no periodic sealed-set search)
r hull_9 1 1000 20 0;      r hull_9 2 1000 20 0
r prism_7_3 11 1000 20 0;  r prism_7_3 12 1000 20 0
r prism_7_4 11 1000 30 0;  r prism_7_4 12 1000 30 0
r prism_7_5 11 1000 45 0;  r prism_7_5 12 1000 45 0
r prism_9_3 11 1000 20 0;  r prism_9_3 12 1000 20 0
r prism_9_4 11 1000 60 0;  r prism_9_4 12 1000 60 0
r prism_11_3 11 1000 20 0; r prism_11_3 12 1000 20 0
r prism_11_4 11 1000 120 0; r prism_11_4 12 1000 120 0
r slab_4_0_4 11 1000 30 0
# 2. the rows with firewalls, sealed sets searched every 16 generations
for L in 3 4 5; do r prism_5_$L 11 1000 30 16; done
r prism_5_6 11 1000 45 16; r prism_5_7 11 1000 45 16; r prism_5_8 11 1000 90 16
r slab_4_0_3 11 1000 30 16; r slab_5_0_3 11 1000 30 16; r slab_7_0_3 11 1000 60 16
r prism_7_6 11 1000 210 16; r prism_7_6 12 1000 210 16
r prism_7_7 11 1000 600 16; r prism_7_7 12 1000 600 16
# 3. the long rows
r prism_9_5 11 1000 300 0;  r prism_9_5 12 1000 300 0
r prism_11_5 11 1000 1500 0
r prism_9_6 11 1000 1500 0
r prism_11_5 12 1000 1500 0
r prism_9_6 12 1000 1500 0
echo done > $S/queue.done
