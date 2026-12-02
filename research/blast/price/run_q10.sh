#!/bin/sh
# run_q10.sh (successor): after run_q9.sh, a second pkr2 run at 84 cells (seed 13202): the rim mix 63 -> 84 re-measured.
S=research/scratch/blast/price
while [ ! -f $S/run_q9.done ]; do sleep 5; done
nice -n 10 $S/pkr2 13 13202 3000000 > $S/pkr2_R13b.txt
echo done > $S/run_q10.done
