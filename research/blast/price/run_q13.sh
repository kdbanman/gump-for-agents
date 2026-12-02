#!/bin/sh
# run_q13.sh (successor): a second seed of the wrapped 63-cell face (1,4),(0,21) (prefix m; order 3).
S=research/scratch/blast/price
while [ ! -f $S/run_q12.done ]; do sleep 5; done
nice -n 10 $S/pkw 1 4 21 63002 6000000 $S/h3_mR63.bin 0 3 > $S/pk_mR63.txt
echo done > $S/run_q13.done
