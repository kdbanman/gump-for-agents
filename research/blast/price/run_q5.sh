#!/bin/sh
# run_q5.sh (successor): after run_q4.sh, a second seed of the 84-cell hull face (prefix c), then a second seed of the
# wrapped 84-cell face (1,4),(0,28) (prefix y): the errors of the two 84-cell laws.   sh research/blast/price/run_q5.sh
S=research/scratch/blast/price
while [ ! -f $S/run_q4.done ]; do sleep 5; done
nice -n 10 $S/pk 13 13003 3000000 $S/h3_cR13.bin 0 3 > $S/pk_cR13.txt
nice -n 10 $S/pkw 1 4 28 84003 6000000 $S/h3_yR84.bin 0 3 > $S/pk_yR84.txt
echo done > $S/run_q5.done
