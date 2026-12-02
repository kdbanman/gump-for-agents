#!/bin/sh
# The 63-cell checks of REVIEW-skin-84.md (one core): nzd.c's gump (no coins) and eight faces with d = 3 and d = 4 real
# layers (full replacement, biases = the review's orbit densities averaged by depth under face 0; for d = 4 these are
# also the authors' own skinB_d4 biases 4:0.4171,5:0.4163,6:0.4164,7:0.4172 to 1e-4).  Appends to rows.txt.
#   sh research/audit/blastskin84/r11.sh
cd "$(dirname "$0")/../../.." || exit 1
A=research/audit/blastskin84; S=research/scratch/skin84; mkdir -p $S/out
one() {   # TAG D BIAS SEED GENS
  O=$S/out/$1_s$4.txt
  if [ "$2" = 0 ]; then $S/nzd 11 brute $4 $5 0 6 3 f > $O; else NZD_FULL=1 $S/nzd 11 brute $4 $5 0 $2 $2 $3 > $O; fi
  echo "$1 $2 $3 $4 $5 $(grep '^BRUTE' $O)" >> $A/rows.txt
}
one gump_R11 0 - 71001 6000000
one B11_d3 3 3:0.41490,4:0.41655,5:0.41564,6:0.41564,7:0.41655,8:0.41490 71301 8000000
one B11_d4 4 4:0.41717,5:0.41630,6:0.41630,7:0.41717 71401 12000000
