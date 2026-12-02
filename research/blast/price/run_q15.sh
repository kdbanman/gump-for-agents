#!/bin/sh
# run_q15.sh (successor): a third seed of the 84-cell tube (1,12),(0,28) (prefix q).
S=research/scratch/blast/price
nice -n 10 $S/pkw 1 12 28 84104 6000000 $S/h3_qR84.bin 0 3 > $S/pk_qR84.txt
echo done > $S/run_q15.done
