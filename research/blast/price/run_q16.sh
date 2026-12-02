#!/bin/sh
# run_q16.sh (successor): a third seed of the wrapped 84-cell face (1,4),(0,28) (prefix s).
S=research/scratch/blast/price
nice -n 10 $S/pkw 1 4 28 84004 6000000 $S/h3_sR84.bin 0 3 > $S/pk_sR84.txt
echo done > $S/run_q16.done
