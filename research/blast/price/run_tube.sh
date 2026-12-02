#!/bin/sh
# run_tube.sh: living-state rows of the 84-cell tube (1,12),(0,28) (loop^2 12), prefix t; and a 60-cell tube (1,7),(0,20).
S=research/scratch/blast/price
while [ -n "$PK_WAIT" ] && [ ! -f $S/run_big.done ]; do sleep 3; done
nice -n 10 $S/pkw 1 12 28 84101 1000000 $S/h3_tR84.bin 0 3 > $S/pk_tR84.txt
echo done > $S/run_tube.done
