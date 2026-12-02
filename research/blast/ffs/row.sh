#!/bin/sh
# One row of ffs replications, output to research/scratch/blast/ffs/rows/TAG_sSEED.txt (written as .part, moved when done).
#   sh research/blast/ffs/row.sh TAG R D K SEED NREP G0 M M1F BIAS [PT]     (DO = 3; other FFS_* env passes through)
# Binary: scratch ffs_prod (gcc -O3 -march=native -o ffs_prod research/blast/ffs/ffs.c -lm), or $FFS_BIN.
HERE=$(cd "$(dirname "$0")" && pwd); S=$HERE/../../scratch/blast/ffs; mkdir -p $S/rows
BIN=${FFS_BIN:-ffs_prod}; [ -x $S/$BIN ] || gcc -O3 -march=native -o $S/$BIN $HERE/ffs.c -lm
OUT=$S/rows/$1_s$5.txt
[ -s $OUT ] && { echo "have $OUT"; exit 0; }
MP=$(( $8 / 20 ))
FFS_K=$4 FFS_M1F=$9 nice -n 10 $S/$BIN $2 $3 3 ${10} $5 $6 $7 $8 $MP ${11:-0.1} > $OUT.part && mv $OUT.part $OUT
