#!/bin/sh
# run_q8.sh (successor): after run_q7.sh, pkr2 at 84 cells (the distribution of live rim cells of thin 84-cell faces).
S=research/scratch/blast/price
while [ ! -f $S/run_q7.done ]; do sleep 5; done
nice -n 10 $S/pkr2 13 13201 3000000 > $S/pkr2_R13.txt
echo done > $S/run_q8.done
