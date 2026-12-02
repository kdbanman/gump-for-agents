#!/bin/sh
# After queue.sh: a seven-row strip at L = 3 (does the row price go on rising with depth there?) and a third seed of
# (6 rows, L = 5), the row on which "the 4-row strip is thin at L = 5" rests.  About 16 min.
cd "$(dirname "$0")/../../.." || exit 1
S=research/scratch/audit_strips
O=research/audit/blaststrips/runs.txt
until [ -f $S/queue.done ]; do sleep 5; done
v() { [ -s $S/$1.bin ] || python3 research/audit/blaststrips/vessel.py $(echo $1 | tr _ ' ') > /dev/null; }
r() { v $1; nice -n 5 $S/sf $S/$1.bin life $2 $3 100000000 $4 0.4 $5 >> $O; }
r prism_13_3 11 1000 45 0; r prism_13_3 12 1000 45 0
r prism_11_5 13 1000 840 0
echo done > $S/queue2.done
