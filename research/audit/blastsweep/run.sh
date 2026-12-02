#!/bin/sh
# run.sh SET [P] [FIRSTSEED LASTSEED]: the production runs of the review (P processes at a time, default 2).  Bulk output:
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
# the mirror front (open towards smaller s): by the symmetry i <-> j of the (2,2) tube it must have the same law
c12m) CMD="$B/sw front 2 2 200 5 1660 1778 3 45 70 200 2000 SEED -1 1 OUT"; job c12m $(seq ${3:-1101} ${4:-1104}) ;;
# the same front in gump itself (8 layers, no coins)
g12)  CMD="$B/sw front 2 2 200 8 0 0 3 45 70 200 2000 SEED 1 1 OUT"; job g12 $(seq 2001 2012) ;;
# loop^2 16: (4,0),(0,120), the front open towards larger s (the reviewed one) and towards smaller s
c16)  CMD="$B/sw front 4 0 120 5 1660 1778 3 45 70 200 1500 SEED 1 1 OUT"; job c16 $(seq 3001 3010) ;;
c16m) CMD="$B/sw front 4 0 120 5 1660 1778 3 45 70 200 1500 SEED -1 1 OUT"; job c16m $(seq 3101 3110) ;;
g16)  CMD="$B/sw front 4 0 120 8 0 0 3 45 70 200 1500 SEED 1 1 OUT"; job g16 $(seq 3201 3206) ;;
g16m) CMD="$B/sw front 4 0 120 8 0 0 3 45 70 200 1500 SEED -1 1 OUT"; job g16m $(seq 3301 3306) ;;
# a band with two real fronts in one ring (no wall): chain and gump, loop^2 12
b12)  CMD="$B/sw band 2 2 240 5 1660 1778 120 180 70 140 2000 SEED OUT"; job b12 $(seq 4001 4012) ;;
bg12) CMD="$B/sw band 2 2 240 8 0 0 120 180 70 140 2000 SEED OUT"; job bg12 $(seq 4101 4108) ;;
# old bulk: no new soup between the cycles
o12)  CMD="$B/sw front 2 2 200 5 1660 1778 3 45 70 200 2000 SEED 1 0 OUT"; job o12 $(seq ${3:-5001} ${4:-5008}) ;;
# long runs, counted and deleted at once (pipe.sh): tube (2,2),(0,248), 340 recorded generations, starts 20..280
c12L) for s in $(seq ${3:-7001} ${4:-7012}); do echo "./pipe.sh c12L $s front 2 2 248 5 1660 1778 3 45 70 340 1200 $s 1 1"; done | xargs -P $P -I{} sh -c "nice -n 5 {}" ;;
g12L) for s in $(seq ${3:-7501} ${4:-7512}); do echo "./pipe.sh g12L $s front 2 2 248 8 0 0 3 45 70 340 1200 $s 1 1"; done | xargs -P $P -I{} sh -c "nice -n 5 {}" ;;
# the fresh cut: a band cut into a 90-generation-old tube, the start is the generation of the cut; counted and deleted
f12|fg12) T="5 1660 1778"; [ "$1" = fg12 ] && T="8 0 0"; mkdir -p results/hist
  for s in $(seq ${3:-8001} ${4:-8012}); do
    echo "[ -e results/hist/$1_$s.fresh3 ] || { $B/sw front 2 2 120 $T 3 45 90 60 6000 $s 1 1 $S/$1_$s.bin 2>/dev/null && $B/an front 3 60 0 0 5 $S/$1_$s.bin > results/hist/$1_$s.fresh3.tmp && $B/an front 0 60 0 0 5 $S/$1_$s.bin > results/hist/$1_$s.fresh0 && mv results/hist/$1_$s.fresh3.tmp results/hist/$1_$s.fresh3; rm -f $S/$1_$s.bin; }"
  done | xargs -P $P -I{} sh -c "nice -n 5 {}" ;;
# the nucleus: a band of 3 units cut into a living ring of 60 units, both edges fresh, layers beneath shared
n12) CMD="$B/sw band 2 2 60 5 1660 1778 30 3 70 60 10000 SEED OUT"; job n12 $(seq 4501 4504) ;;
ng12) CMD="$B/sw band 2 2 60 8 0 0 30 3 70 60 10000 SEED OUT"; job ng12 $(seq 4601 4602) ;;
# two independent fresh edges for comparison with n12: pairs of lanes of fresh cuts, counted and deleted
fp12) mkdir -p results/hist
  for s in $(seq ${3:-8201} ${4:-8204}); do
    echo "[ -e results/hist/fp12_$s.freshpair3 ] || { $B/sw front 2 2 120 5 1660 1778 3 45 70 60 6000 $s 1 1 $S/fp12_$s.bin 2>/dev/null && $B/an pair 3 60 0 0 5 $S/fp12_$s.bin > results/hist/fp12_$s.freshpair3.tmp && mv results/hist/fp12_$s.freshpair3.tmp results/hist/fp12_$s.freshpair3; rm -f $S/fp12_$s.bin; }"
  done | xargs -P $P -I{} sh -c "nice -n 5 {}" ;;
# loop^2 13: (1,3),(0,248), 3 cells a unit, wall 12 units, 140 recorded generations (the front runs 1.08 units a generation)
c13) CMD="$B/sw front 1 3 248 5 1660 1778 12 45 70 140 2000 SEED 1 1 OUT"; job c13 $(seq ${3:-9401} ${4:-9406}) ;;
c13m) CMD="$B/sw front 1 3 248 5 1660 1778 12 45 70 140 2000 SEED -1 1 OUT"; job c13m $(seq ${3:-9501} ${4:-9506}) ;;
*) echo "unknown set"; exit 1 ;;
esac
