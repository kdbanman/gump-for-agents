#!/bin/sh
# run_q3.sh (successor): after run_q2.sh, one process at a time: oracle validation of the slab stepper on the two
# lattices used here and not validated before ((1,4),(0,28) and (6,0),(0,6)); living rows of the wrapped 108-cell face
# (6,0),(0,6); a long run of the 108-cell hull face (rows below x = 0.19).   sh research/blast/price/run_q3.sh
S=research/scratch/blast/price
while [ ! -f $S/run_q2.done ]; do sleep 5; done
nice -n 10 python3 research/blast/price/validate_ffsw.py 1000 1,4,28:1 6,0,6:1 > $S/validate_ffsw_1000_q3.txt 2>&1
nice -n 10 $S/pkw 6 0 6 108001 3000000 $S/h3_wR108.bin 0 3 > $S/pk_wR108.txt
nice -n 10 $S/pk 15 15002 3000000 $S/h3_bR15.bin 0 3 > $S/pk_bR15.txt
echo done > $S/run_q3.done
