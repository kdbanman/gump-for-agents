#!/bin/sh
# The lead's own chunks (2026-12-02), the same command as run.sh with other seeds, appended to rows_lead.txt so that
# the agent's rows.txt stays as it reported it.
#   sh research/audit/blastskin84/lead_chunks.sh TAG D BIAS SEED0 NCHUNK GENS      (UNTIL=<epoch> stops it early)
cd "$(dirname "$0")/../../.." || exit 1
A=research/audit/blastskin84; S=research/scratch/skin84; mkdir -p $S/out
[ -x $S/nzd ] || gcc -O3 -march=native -o $S/nzd research/blast/density/nzd.c -lm
TAG=$1; D=$2; BIAS=$3; seed=$4; k=0
while [ $k -lt $5 ] && [ $(date +%s) -lt ${UNTIL:-9999999999} ]; do
  O=$S/out/lead_${TAG}_s$seed.txt
  if [ "$D" = 0 ]; then $S/nzd 13 brute $seed $6 0 6 3 f > $O.part
  else NZD_FULL=1 $S/nzd 13 brute $seed $6 0 $D $D $BIAS > $O.part; fi
  mv $O.part $O
  echo "$TAG $D $BIAS $seed $6 $(grep '^BRUTE' $O)" >> $A/rows_lead.txt
  seed=$((seed + 1)); k=$((k + 1))
done
