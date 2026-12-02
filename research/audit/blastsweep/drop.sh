#!/bin/sh
# drop.sh L [P] [big]: a living stretch of M units left on an otherwise emptied face (sw drop), loop^2 12 tube
# (2,2),(0,48), chain (L = 5) or gump (L = 8); 70 generations of burn, 30 after the cut.  One DROP line a job,
# appended to results/drop_L.txt.  Seeds 6000+M*10+k.  "big": M = 11 only; "small": M <= 9, fewer trials.
cd "$(dirname "$0")"
B=../../scratch/audit_sweep/bin; L=$1; P=${2:-1}; mkdir -p results
T="1660 1778"; [ "$L" = 8 ] && T="0 0"
# M:cycles a job (512 trials a cycle):jobs
SPEC="1:400:1 2:800:1 3:1500:1 4:2000:1 5:3000:1 6:5000:1 7:12000:1 8:20000:2 9:40000:3 10:100000:2"
[ "$3" = big ] && SPEC="11:100000:4"
[ "$3" = small ] && SPEC="1:400:1 2:800:1 3:1500:1 4:2000:1 5:3000:1 6:5000:1 7:12000:1 8:20000:2 9:40000:1"
for spec in $SPEC; do
  M=${spec%%:*}; r=${spec#*:}; n=${r%%:*}; j=${r#*:}
  for k in $(seq 1 $j); do echo "$B/sw drop 2 2 48 $L $T $M 70 30 $n $((6000 + M * 10 + k))"; done
done | xargs -P $P -I{} sh -c "nice -n 5 {}" >> results/drop_$L.txt
