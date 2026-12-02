#!/bin/sh
# run_q9.sh (successor): after run_q8.sh, living rows of the wrapped 108-cell face (1,4),(0,36) (same family as the
# 63- and 84-cell faces (1,4),(0,21), (1,4),(0,28); prefix v), with the oracle validation of that lattice.
S=research/scratch/blast/price
while [ ! -f $S/run_q8.done ]; do sleep 5; done
nice -n 10 python3 research/blast/price/validate_ffsw.py 1000 1,4,36:1 > $S/validate_ffsw_1000_q9.txt 2>&1
nice -n 10 $S/pkw 1 4 36 108201 1500000 $S/h3_vR108.bin 0 3 > $S/pk_vR108.txt
echo done > $S/run_q9.done
