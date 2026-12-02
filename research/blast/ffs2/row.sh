#!/bin/sh
# ffs2: one row = a pilot (adapts the RESTART factors r_j, output kept but not used in the estimate) and a
# production run of REPS independent replications with the pilot's last r_j frozen.
#   sh research/blast/ffs2/row.sh TAG R D TLIST SEED GENS REPS [PGENS] [PROUNDS]
# TLIST: thresholds, descending, comma separated. Biases from data/bias_R<R>.txt (gump's densities, bias.py).
# Live output goes to research/scratch/blast/ffs2/rows/; when the row has finished, the files are copied to
# data/rows/<TAG>_pilot.txt, data/rows/<TAG>.txt and data/rows/<TAG>.sum (collect.py).
cd "$(dirname "$0")/../../.." || exit 1
S=research/scratch/blast/ffs2; D=research/blast/ffs2/data; mkdir -p $D/rows $S/rows
TAG=$1; R=$2; DD=$3; T=$4; SEED=$5; GENS=$6; REPS=$7; PG=${8:-20000}; PR=${9:-8}
B="${RS_BIAS:-$(cat $D/bias_R$R.txt)}"   # RS_BIAS overrides the bias string
BIN=${RSBIN:-$S/rs}
nice -n 10 $BIN $R pilot $((SEED + 500000)) $PG $PR $DD $B $T > $S/rows/${TAG}_pilot.txt || exit 1
RL=$(grep '^PILOT' $S/rows/${TAG}_pilot.txt | tail -1 | sed 's/.* r //')
nice -n 10 $BIN $R run $SEED $GENS $REPS $DD $B $T $RL > $S/rows/$TAG.txt || exit 1
python3 research/blast/ffs2/collect.py $S/rows/$TAG.txt > $S/rows/$TAG.sum
cp $S/rows/${TAG}_pilot.txt $S/rows/$TAG.txt $S/rows/$TAG.sum $D/rows/
