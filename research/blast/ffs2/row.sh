#!/bin/sh
# ffs2: one row = a pilot (adapts the RESTART factors r_j, output kept but not used in the estimate) and a
# production run of REPS independent replications with the pilot's last r_j frozen.
#   sh research/blast/ffs2/row.sh TAG R D T1 SEED GENS REPS [PGENS] [PROUNDS] [STEP]
# thresholds T1, T1-STEP, ... down to at least 3 (STEP default 3); biases from data/bias_R<R>.txt (gump's densities, bias.py).
# output: data/rows/<TAG>_pilot.txt and data/rows/<TAG>.txt; collect with collect.py.
cd "$(dirname "$0")/../../.." || exit 1
S=research/scratch/blast/ffs2; D=research/blast/ffs2/data; mkdir -p $D/rows
TAG=$1; R=$2; DD=$3; T1=$4; SEED=$5; GENS=$6; REPS=$7; PG=${8:-20000}; PR=${9:-8}; ST=${10:-3}
B="$(cat $D/bias_R$R.txt)"
T=$(python3 -c "print(','.join(str(t) for t in range($T1, 2, -$ST)))")
BIN=${RSBIN:-$S/rs}
nice -n 10 $BIN $R pilot $((SEED + 500000)) $PG $PR $DD $B $T > $D/rows/${TAG}_pilot.txt || exit 1
RL=$(grep '^PILOT' $D/rows/${TAG}_pilot.txt | tail -1 | sed 's/.* r //')
nice -n 10 $BIN $R run $SEED $GENS $REPS $DD $B $T $RL > $D/rows/$TAG.txt || exit 1
python3 research/blast/ffs2/collect.py $D/rows/$TAG.txt > $D/rows/$TAG.sum
