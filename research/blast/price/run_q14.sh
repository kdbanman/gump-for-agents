#!/bin/sh
# run_q14.sh (successor): a third seed of the 84-cell hull face (prefix n).
S=research/scratch/blast/price
while [ ! -f $S/run_q13.done ]; do sleep 5; done
nice -n 10 $S/pk 13 13004 3000000 $S/h3_nR13.bin 0 3 > $S/pk_nR13.txt
echo done > $S/run_q14.done
