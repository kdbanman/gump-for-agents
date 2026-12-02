#!/bin/sh
# run_big.sh: short living-state runs of the 108- and 135-cell hull faces (ORDER 3 histograms; no deaths expected).
S=research/scratch/blast/price
while [ -n "$PK_WAIT" ] && [ ! -f $S/run_wrap.done ]; do sleep 3; done
nice -n 10 $S/pk 15 15001 300000 $S/h3_R15.bin 0 3 > $S/pk_R15.txt
nice -n 10 $S/pk 17 17001 200000 $S/h3_R17.bin 0 3 > $S/pk_R17.txt
echo done > $S/run_big.done
