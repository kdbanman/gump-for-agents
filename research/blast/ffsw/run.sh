#!/bin/sh
# run.sh H K D L REPS G0 M [SEED=1] [ZA=1.0] [Z0=2.0] [DLAM=2] [DUMP]: gump's layer densities on the slab (once per
# lattice, data/dens_H_K_D.txt), then the splitting estimate of the L-layer skin chain (data/ffs_H_K_D_L<L>_s<SEED>.txt).
# Coin biases: layers L and L+1 of gump's own slab, mirror layers averaged (l and 7-l).
set -e
HERE=$(dirname "$0"); S=$HERE/../../scratch/blast/ffsw; mkdir -p "$S" "$HERE/data"
[ -x "$S/ffsw" ] || gcc -O3 -march=native -o "$S/ffsw" "$HERE/ffsw.c" -lm
H=$1; K=$2; D=$3; L=$4; REPS=$5; G0=$6; M=$7; SEED=${8:-1}; ZA=${9:-1.0}; Z0=${10:-2.0}; DL=${11:-2}; DUMP=${12:-}
DF=$HERE/data/dens_${H}_${K}_${D}.txt
[ -s "$DF" ] || nice -n 10 "$S/ffsw" $H $K $D dens 4242 ${DENSGENS:-20000} > "$DF"
B=$(awk -v L=$L '/^LAYERS/ { for (l = 0; l < 8; l++) d[l] = ($(l + 2) + $(9 - l)) / 2; printf "%.5f,%.5f", d[L], (L < 7 ? d[L + 1] : 0) }' "$DF")
[ -n "$BIAS" ] && B=$BIAS
OUT=$HERE/data/ffs_${H}_${K}_${D}_L${L}_s${SEED}${TAG}.txt
nice -n 10 "$S/ffsw" $H $K $D ffs $SEED $REPS $L $B $G0 $M $ZA $Z0 $DL $DUMP > "$OUT"
tail -1 "$OUT"
