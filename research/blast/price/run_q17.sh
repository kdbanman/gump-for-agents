#!/bin/sh
# run_q17.sh (successor): a second seed of the 108-cell tube's living rows (1,16),(0,36) (prefix l).
S=research/scratch/blast/price
nice -n 10 $S/pkw 1 16 36 108102 1500000 $S/h3_lR108.bin 0 3 > $S/pk_lR108.txt
echo done > $S/run_q17.done
