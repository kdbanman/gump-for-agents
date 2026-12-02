#!/bin/sh
# run.sh SET [P]: the production runs of the review (P processes at a time, default 2).  Bulk output:
# research/scratch/audit_sweep/SET_SEED.bin (front files of sw.c).  Seeds are the last number of each file name.
cd "$(dirname "$0")"
B=../../scratch/audit_sweep/bin; S=../../scratch/audit_sweep; P=${2:-2}
mkdir -p $B; [ -x $B/sw ] || gcc -O3 -march=native -o $B/sw sw.c; [ -x $B/an ] || gcc -O3 -march=native -o $B/an an.c
job() { # name seeds... ; the command template is in $CMD with SEED and OUT
  name=$1; shift
  for s in "$@"; do [ -s $S/${name}_$s.bin ] || echo "$CMD" | sed "s/SEED/$s/; s#OUT#$S/${name}_$s.bin#"; done | xargs -P $P -I{} sh -c "nice -n 5 {}"
}
case "$1" in
# loop^2 12, the reviewed protocol: chain L = 5, wall 3, cut at 45, 70 generations of burn, 200 recorded
c12)  CMD="$B/sw front 2 2 200 5 1660 1778 3 45 70 200 2000 SEED 1 1 OUT"; job c12 $(seq 1001 1024) ;;
c12b) CMD="$B/sw front 2 2 200 5 1660 1778 3 45 70 200 2000 SEED 1 1 OUT"; job c12 $(seq 1025 1048) ;;
# the same front in gump itself (8 layers, no coins)
g12)  CMD="$B/sw front 2 2 200 8 0 0 3 45 70 200 2000 SEED 1 1 OUT"; job g12 $(seq 2001 2016) ;;
# loop^2 16: (4,0),(0,120), the front open towards larger s (the reviewed one) and towards smaller s
c16)  CMD="$B/sw front 4 0 120 5 1660 1778 3 45 70 200 1500 SEED 1 1 OUT"; job c16 $(seq 3001 3012) ;;
c16m) CMD="$B/sw front 4 0 120 5 1660 1778 3 45 70 200 1500 SEED -1 1 OUT"; job c16m $(seq 3101 3112) ;;
g16)  CMD="$B/sw front 4 0 120 8 0 0 3 45 70 200 1500 SEED 1 1 OUT"; job g16 $(seq 3201 3206) ;;
g16m) CMD="$B/sw front 4 0 120 8 0 0 3 45 70 200 1500 SEED -1 1 OUT"; job g16m $(seq 3301 3306) ;;
# a band with two real fronts in one ring (no wall): chain and gump, loop^2 12
b12)  CMD="$B/sw band 2 2 240 5 1660 1778 120 180 70 140 2000 SEED OUT"; job b12 $(seq 4001 4016) ;;
bg12) CMD="$B/sw band 2 2 240 8 0 0 120 180 70 140 2000 SEED OUT"; job bg12 $(seq 4101 4108) ;;
# old bulk: no new soup between the cycles
o12)  CMD="$B/sw front 2 2 200 5 1660 1778 3 45 70 200 2000 SEED 1 0 OUT"; job o12 $(seq 5001 5008) ;;
*) echo "unknown set"; exit 1 ;;
esac
