#!/bin/sh
# holes.sh H K D SEED GENS: gump on the 8-layer slab with band-hole statistics on both faces (ffsw ... dens ... holes).
# Live output under research/scratch/blast/ffsw/out/, copied into data/ when the run has finished.
HERE=$(dirname "$0"); S=$HERE/../../scratch/blast/ffsw; mkdir -p "$S/out" "$HERE/data"
F=holes_$1_$2_$3_s$4.txt
nice -n 10 "$S/ffsw" $1 $2 $3 dens $4 $5 holes | grep -v '^HIST' > "$S/out/$F" && cp "$S/out/$F" "$HERE/data/$F"
