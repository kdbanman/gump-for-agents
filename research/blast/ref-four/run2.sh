#!/bin/sh
# Like run.sh, with the hull radius in the line: sh research/blast/ref-four/run2.sh QUEUEFILE
# A queue line: TAG R SEED GENS [VAR=VALUE ...]
HERE=$(cd "$(dirname "$0")" && pwd); S=$HERE/../../scratch/blast/ref-four; mkdir -p $S/rows $HERE/data/rows
[ -x $S/rf ] || gcc -O3 -march=native -o $S/rf $HERE/rf.c -lm
while read -r TAG R SEED GENS ENVS; do
  case "$TAG" in ''|'#'*) continue;; esac
  OUT=$S/rows/$TAG.txt
  [ -f $HERE/data/rows/$TAG.txt ] && continue
  env $ENVS nice -n 10 $S/rf $R run $SEED $GENS 500000 > $OUT.part && mv $OUT.part $OUT && cp $OUT $HERE/data/rows/$TAG.txt
done < "$1"
