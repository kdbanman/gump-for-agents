#!/bin/sh
# run_q2.sh (successor of agent price): queued after the 84-cell long run (pk 13 13002 3000000, run_b13.done), one
# process at a time: my own re-run of the stepper validations, the rim/inner rows of block 9 (as run_rim.sh), then
# long wrapped runs (thin rows of wrapped faces at 84 cells).   sh research/blast/price/run_q2.sh
S=research/scratch/blast/price
while [ ! -f $S/run_b13.done ]; do sleep 5; done
nice -n 10 python3 research/blast/price/validate_nzd.py 1200 > $S/validate_nzd_1200_succ.txt 2>&1
gcc -O3 -march=native -o $S/pkr research/blast/price/pkr.c -lm || exit 1
nice -n 10 $S/pkr 7 7101 400000 > $S/pkr_R7.txt
nice -n 10 $S/pkr 9 9101 1500000 > $S/pkr_R9.txt
nice -n 10 $S/pkr 11 11101 1500000 > $S/pkr_R11.txt
echo done > $S/run_rim.done
nice -n 10 python3 research/blast/price/validate_ffsw.py 1000 1,4,21 4,0,4:1 > $S/validate_ffsw_1000_succ.txt 2>&1
gcc -O3 -march=native -o $S/pkw research/blast/price/pkw.c -lm || exit 1
nice -n 10 $S/pkw 1 4 28 84002 6000000 $S/h3_xR84.bin 0 3 > $S/pk_xR84.txt
echo done > $S/run_q2.done
