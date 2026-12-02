#!/bin/sh
# run_q11.sh (successor): after run_q10.sh, a second seed of the 63-cell hull face (prefix h; order-3 histogram), the
# base of P84.   sh research/blast/price/run_q11.sh
S=research/scratch/blast/price
while [ ! -f $S/run_q10.done ]; do sleep 5; done
nice -n 10 $S/pk 11 11002 2000000 $S/h3_hR11.bin 0 3 > $S/pk_hR11.txt
echo done > $S/run_q11.done
