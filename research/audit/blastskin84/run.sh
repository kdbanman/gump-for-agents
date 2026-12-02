#!/bin/sh
# Rows of research/audit/REVIEW-skin-84.md: the authors' nzd.c (research/blast/density/nzd.c, commit 7c64966,
# unmodified) at R = 13 (84-cell hull), full replacement (NZD_FULL=1), DW = DO = d: d real layers under every face, every
# cell at depth >= d under all eight faces a fresh coin every generation; tau from all eight faces (lntau_any8).
#   sh research/audit/blastskin84/run.sh chunks TAG D BIAS SEED0 NCHUNK GENS
#       NCHUNK chunks of GENS generations (plus nzd's 200 warm-up), seeds SEED0, SEED0+1, ...; one core, one after
#       another; stops early if research/scratch/skin84/STOP exists or the clock passes $UNTIL (epoch seconds).
#       D = 0 is gump (no coins). Each finished chunk appends one line to rows.txt:  TAG D BIAS SEED GENS <BRUTE line>
#   python3 research/audit/blastskin84/collect.py      the table
cd "$(dirname "$0")/../../.." || exit 1
A=research/audit/blastskin84; S=research/scratch/skin84; mkdir -p $S/out
[ -x $S/nzd ] && [ $S/nzd -nt research/blast/density/nzd.c ] || gcc -O3 -march=native -o $S/nzd research/blast/density/nzd.c -lm
case "$1" in
chunks)
  TAG=$2; D=$3; BIAS=$4; seed=$5; k=0
  while [ $k -lt $6 ] && [ ! -f $S/STOP ] && [ $(date +%s) -lt ${UNTIL:-9999999999} ]; do
    O=$S/out/${TAG}_s$seed.txt
    if [ "$D" = 0 ]; then $S/nzd 13 brute $seed $7 0 6 3 f > $O.part
    else NZD_FULL=1 $S/nzd 13 brute $seed $7 0 $D $D $BIAS > $O.part; fi
    mv $O.part $O
    echo "$TAG $D $BIAS $seed $7 $(grep '^BRUTE' $O)" >> $A/rows.txt
    seed=$((seed + 1)); k=$((k + 1))
  done ;;
*) echo "usage: see the head of run.sh" ;;
esac
