#!/bin/sh
# run_rim.sh: rim/inner decomposition of thin hull faces at 30, 45, 63 cells (one process at a time).
S=research/scratch/blast/price
gcc -O3 -march=native -o $S/pkr research/blast/price/pkr.c -lm || exit 1
while [ -n "$PK_WAIT" ] && [ ! -f $S/run_b13.done ]; do sleep 3; done
nice -n 10 $S/pkr 7 7101 400000 > $S/pkr_R7.txt
nice -n 10 $S/pkr 9 9101 1500000 > $S/pkr_R9.txt
nice -n 10 $S/pkr 11 11101 1500000 > $S/pkr_R11.txt
echo done > $S/run_rim.done
