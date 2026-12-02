#!/bin/sh
# Rows of rf, one after another (one core): sh research/blast/ref-four/run.sh QUEUEFILE
# A queue line: TAG SEED GENS [VAR=VALUE ...]; output research/scratch/blast/ref-four/rows/TAG.txt (RESULT every 500,000
# generations); a finished row is copied to research/blast/ref-four/data/rows/. Rows already finished are skipped.
HERE=$(cd "$(dirname "$0")" && pwd); S=$HERE/../../scratch/blast/ref-four; mkdir -p $S/rows $HERE/data/rows
[ -x $S/rf ] || gcc -O3 -march=native -o $S/rf $HERE/rf.c -lm
while read -r TAG SEED GENS ENVS; do
  case "$TAG" in ''|'#'*) continue;; esac
  OUT=$S/rows/$TAG.txt
  [ -f $HERE/data/rows/$TAG.txt ] && continue
  env $ENVS nice -n 10 $S/rf 9 run $SEED $GENS 500000 > $OUT.part && mv $OUT.part $OUT && cp $OUT $HERE/data/rows/$TAG.txt
done < "$1"
