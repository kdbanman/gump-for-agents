#!/bin/sh
# After queue.sh, about 37 min: a seven-row strip at L = 3 (does the row price go on rising with depth there?), two
# more seeds of (4 rows, L = 7) (this review's two seeds and theirs scatter with chi2 7.0 on 2), a third seed of
# (6 rows, L = 5); then the oracle check on the final binary, the python check of the bookkeeping, an example of a kinked wall.
cd "$(dirname "$0")/../../.." || exit 1
S=research/scratch/audit_strips
O=research/audit/blaststrips/runs.txt
until [ -f $S/queue.done ]; do sleep 5; done
v() { [ -s $S/$1.bin ] || python3 research/audit/blaststrips/vessel.py $(echo $1 | tr _ ' ') > /dev/null; }
r() { v $1; nice -n 5 $S/sf $S/$1.bin life $2 $3 100000000 $4 0.4 $5 >> $O; }
r prism_13_3 11 1000 45 0; r prism_13_3 12 1000 45 0
r prism_7_7 13 1000 480 0; r prism_7_7 14 1000 480 0
r prism_11_5 13 1000 840 0
echo done > $S/queue2.done
sh research/audit/blaststrips/validate_final.sh > research/audit/blaststrips/validate_final_log.txt 2>&1
( cd research/audit/blaststrips && python3 pycheck.py prism 5 4 300 9000 1000 1 > pycheck_log.txt 2>&1
  ../../../$S/sf ../../../$S/prism_5_4.bin life 21 300 100000000 20 0.4 0 | cut -c1-330 >> pycheck_log.txt
  python3 kink.py 5 6 2 > kink_log.txt 2>&1 )
echo done > $S/queue3.done
