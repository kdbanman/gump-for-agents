#!/bin/sh
# run_q12.sh (successor): a second seed of the loop^2-12 tube (1,12),(0,28) of 84 cells (prefix j).
S=research/scratch/blast/price
while [ ! -f $S/run_q11.done ]; do sleep 5; done
nice -n 10 $S/pkw 1 12 28 84103 6000000 $S/h3_jR84.bin 0 3 > $S/pk_jR84.txt
echo done > $S/run_q12.done
