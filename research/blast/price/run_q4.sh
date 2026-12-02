#!/bin/sh
# run_q4.sh (successor): after run_q3.sh, the loop^2-12 tube (1,12),(0,28) of 84 cells for 6,000,000 generations (thin rows
# of a tube; prefix u).   sh research/blast/price/run_q4.sh
S=research/scratch/blast/price
while [ ! -f $S/run_q3.done ]; do sleep 5; done
nice -n 10 python3 research/blast/price/validate_ffsw.py 1000 1,12,28:1 > $S/validate_ffsw_1000_q4.txt 2>&1
nice -n 10 $S/pkw 1 12 28 84102 6000000 $S/h3_uR84.bin 0 3 > $S/pk_uR84.txt
echo done > $S/run_q4.done
