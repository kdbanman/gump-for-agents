#!/bin/sh
# run_q6.sh (successor): after run_q5.sh, living rows of the loop^2-12 tube (1,16),(0,36) of 108 cells (prefix t), with
# the oracle validation of that lattice first.   sh research/blast/price/run_q6.sh
S=research/scratch/blast/price
while [ ! -f $S/run_q5.done ]; do sleep 5; done
nice -n 10 python3 research/blast/price/validate_ffsw.py 1000 1,16,36:1 > $S/validate_ffsw_1000_q6.txt 2>&1
nice -n 10 $S/pkw 1 16 36 108101 1500000 $S/h3_tR108.bin 0 3 > $S/pk_tR108.txt
echo done > $S/run_q6.done
