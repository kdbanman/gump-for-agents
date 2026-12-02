#!/bin/sh
# run_q7.sh (successor): after run_q6.sh, pkr2 (next population by population and live rim cells) at 45 and 63 cells,
# then a long run of the 108-cell hull face (seed 15003, 12,000,000 generations; prefix d) for its thin rows.
S=research/scratch/blast/price
while [ ! -f $S/run_q6.done ]; do sleep 5; done
gcc -O3 -march=native -o $S/pkr2 research/blast/price/pkr2.c -lm || exit 1
nice -n 10 $S/pkr2 9 9201 1500000 > $S/pkr2_R9.txt
nice -n 10 $S/pkr2 11 11201 1500000 > $S/pkr2_R11.txt
nice -n 10 $S/pk 15 15003 12000000 $S/h3_dR15.bin 0 3 > $S/pk_dR15.txt
echo done > $S/run_q7.done
