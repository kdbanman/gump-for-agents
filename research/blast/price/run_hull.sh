#!/bin/sh
# run_hull.sh: the three brute-force rows of gump on hulls (one process at a time). Output under research/scratch/blast/price/.
#   sh research/blast/price/run_hull.sh
S=research/scratch/blast/price; mkdir -p $S
gcc -O3 -march=native -o $S/pk research/blast/price/pk.c -lm || exit 1
while [ -n "$PK_WAIT" ] && ! grep -q '^done' $S/validate_nzd_1200.txt 2>/dev/null; do sleep 3; done
nice -n 10 $S/pk 7 7001 400000 $S/h4_R7.bin > $S/pk_R7.txt
nice -n 10 $S/pk 9 9001 1500000 $S/h4_R9.bin > $S/pk_R9.txt
nice -n 10 $S/pk 11 11001 2000000 $S/h4_R11.bin > $S/pk_R11.txt
nice -n 10 $S/pk 13 13001 300000 $S/h3_R13.bin 0 3 > $S/pk_R13.txt
echo done > $S/run_hull.done
