#!/bin/sh
# run_wrap.sh: validation of the copied slab stepper, then gump on wrapped faces (one process at a time).
#   sh research/blast/price/run_wrap.sh          (PK_WAIT=1: wait for run_hull.sh to finish first)
S=research/scratch/blast/price; mkdir -p $S
gcc -O3 -march=native -o $S/pkw research/blast/price/pkw.c -lm || exit 1
while [ -n "$PK_WAIT" ] && [ ! -f $S/run_hull.done ]; do sleep 3; done
nice -n 10 python3 research/blast/price/validate_ffsw.py 1000 1,4,21 4,0,4:1 > $S/validate_ffsw_1000.txt 2>&1
nice -n 10 $S/pkw 4 0 4 48001 2000000 $S/h4_wR48.bin > $S/pk_wR48.txt
nice -n 10 $S/pkw 1 4 21 63001 6000000 $S/h4_wR63.bin > $S/pk_wR63.txt
nice -n 10 $S/pkw 1 4 28 84001 1000000 $S/h3_wR84.bin 0 3 > $S/pk_wR84.txt
echo done > $S/run_wrap.done
