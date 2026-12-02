#!/bin/sh
# analyse.sh SET: ruin curves from the front files under research/scratch/audit_sweep (see run.sh) -> results/SET.txt.
# The HIST lines of each protocol are kept in results/hist/SET.PROTOCOL (so the tables can be refitted without the
# front files).  A protocol already counted is not recounted: delete its file to force it.
cd "$(dirname "$0")"
B=../../scratch/audit_sweep/bin; S=../../scratch/audit_sweep; mkdir -p results/hist
set=$1
full() { # complete files of a set only
  for f in $S/${set}_*.bin; do [ -e "$f" ] || continue; python3 - "$f" <<'PY'
import sys, os, struct
f = sys.argv[1]; h = struct.unpack("16i", open(f, "rb").read(64))
n = 64 + h[11] * (h[10] + 1) * 512 * (2 if h[0] == 0x53570002 else 1)
if os.path.getsize(f) == n: print(f)
PY
  done
}
F=$(full)
h() { # tag, an-arguments...: count once
  tag=$1; shift; [ -s results/hist/$set.$tag ] || $B/an "$@" $F > results/hist/$set.$tag; cat results/hist/$set.$tag
}
case "$set" in
c12|g12|o12|c12m)   # loop^2 12 front; 6 cells a unit
  {
  h a3 front 3 60 20 100 0 | python3 fit.py 6 3 8 "$set reviewed protocol: a=3, horizon 60, starts 20..100, window 18-48 cells"
  h a3 x | python3 fit.py 6 4 9 "$set the same, window 24-54 cells" | tail -2
  h a3 x | python3 fit.py 6 6 11 "$set the same, window 36-66 cells" | tail -2
  h a3 x | python3 fit.py 6 8 12 "$set the same, window 48-72 cells" | tail -2
  for a in 1 2 5 8; do h a${a}h100 front $a 100 20 100 0 | python3 fit.py 6 3 8 "$set barrier a=$a, horizon 100, starts 20..100"; done
  h a0h100 front 0 100 20 100 0 | python3 fit.py 6 3 8 "$set no barrier (deepest point within 100 generations), starts 20..100"
  h a8h100 x | python3 fit.py 6 6 11 "$set barrier a=8, window 36-66 cells" | tail -2
  h a0h100 x | python3 fit.py 6 6 11 "$set no barrier, window 36-66 cells" | tail -2
  h a3ladder front 3 100 20 100 1 | python3 fit.py 6 3 8 "$set a=3, ladder starts (front above its last 10 generations)"
  h a3retreat front 3 100 20 100 2 | python3 fit.py 6 3 8 "$set a=3, starts just after a retreat"
  h a3advance front 3 100 20 100 3 | python3 fit.py 6 3 8 "$set a=3, starts just after an advance"
  h a3still front 3 100 20 100 4 | python3 fit.py 6 3 8 "$set a=3, starts just after a standstill"
  h fresh3 front 3 100 0 0 5 | python3 fit.py 6 3 7 "$set a=3, the fresh cut (t0 = 0)"
  h a3t20 front 3 100 20 60 0 | python3 fit.py 6 3 8 "$set a=3, starts 20..60 after the cut"
  h a3t61 front 3 100 61 100 0 | python3 fit.py 6 3 8 "$set a=3, starts 61..100 after the cut"
  h pair3 pair 3 60 20 80 0 | python3 fit.py 6 3 8 "$set PAIR: two independent fronts, band width, a=3, starts 20..80"
  h pair3 x | python3 fit.py 6 5 10 "$set PAIR a=3, window 30-60 cells" | tail -2
  h pair6 pair 6 60 20 80 0 | python3 fit.py 6 3 8 "$set PAIR: a=6"
  [ -s results/hist/$set.onegen ] || $B/an onegen 20 180 $F > results/hist/$set.onegen; cat results/hist/$set.onegen
  } > results/$set.txt ;;
c16|c16m|g16|g16m)   # loop^2 16 front; 12 cells a unit
  {
  h a3 front 3 60 20 100 0 | python3 fit.py 12 2 5 "$set reviewed protocol: a=3, horizon 60, starts 20..100, window 24-60 cells"
  h a3 x | python3 fit.py 12 3 6 "$set the same, window 36-72 cells" | tail -2
  for a in 1 2 5; do h a${a}h100 front $a 100 20 100 0 | python3 fit.py 12 2 5 "$set barrier a=$a, horizon 100"; done
  h a0h100 front 0 100 20 100 0 | python3 fit.py 12 2 5 "$set no barrier"
  h a3ladder front 3 100 20 100 1 | python3 fit.py 12 2 5 "$set a=3, ladder starts"
  h fresh3 front 3 100 0 0 5 | python3 fit.py 12 2 4 "$set a=3, the fresh cut"
  h pair3 pair 3 60 20 80 0 | python3 fit.py 12 2 5 "$set PAIR: two independent fronts, a=3, starts 20..80"
  [ -s results/hist/$set.onegen ] || $B/an onegen 20 180 $F > results/hist/$set.onegen; cat results/hist/$set.onegen
  } > results/$set.txt ;;
b12|bg12)   # a band with two real fronts in one ring
  {
  h band3 band 3 60 20 80 0 | python3 fit.py 6 3 8 "$set BAND: two real fronts, band width, a=3, starts 20..80"
  h band3 x | python3 fit.py 6 5 10 "$set BAND a=3, window 30-60 cells" | tail -2
  h band6 band 6 60 20 80 0 | python3 fit.py 6 3 8 "$set BAND: a=6"
  } > results/$set.txt ;;
c12L|g12L)  # the long runs counted by pipe.sh
  {
  cat results/hist/${set}_*.a3 | python3 fit.py 6 3 8 "$set a=3, horizon 60, starts 20..280, window 18-48 cells"
  for w in "4 9" "6 11" "8 12" "9 13" "10 14"; do cat results/hist/${set}_*.a3 | python3 fit.py 6 $w "$set a=3, starts 20..280" | tail -2; done
  cat results/hist/${set}_*.a3early | python3 fit.py 6 3 8 "$set a=3, starts 20..100"
  cat results/hist/${set}_*.a3late | python3 fit.py 6 3 8 "$set a=3, starts 101..280"
  cat results/hist/${set}_*.a3late | python3 fit.py 6 8 12 "$set a=3, starts 101..280" | tail -2
  cat results/hist/${set}_*.a0 | python3 fit.py 6 3 8 "$set no barrier (deepest point within 60 generations), starts 20..280"
  cat results/hist/${set}_*.a0 | python3 fit.py 6 8 12 "$set no barrier" | tail -2
  cat results/hist/${set}_*.a8 | python3 fit.py 6 3 8 "$set a=8, horizon 60, starts 20..280"
  cat results/hist/${set}_*.a8 | python3 fit.py 6 8 12 "$set a=8" | tail -2
  cat results/hist/${set}_*.a3ladder | python3 fit.py 6 3 8 "$set a=3, ladder starts, 20..280"
  cat results/hist/${set}_*.pair3 | python3 fit.py 6 3 8 "$set PAIR a=3, starts 20..280"
  cat results/hist/${set}_*.pair3 | python3 fit.py 6 8 12 "$set PAIR a=3" | tail -2
  cat results/hist/${set}_*.done | sort | uniq -c
  } > results/$set.txt ;;
c13|c13m)   # loop^2 13 front; 3 cells a unit; their barrier is 6 units (18 cells)
  {
  h a6 front 6 60 20 80 0 | python3 fit.py 3 6 14 "$set reviewed protocol: a=6 units, horizon 60, starts 20..80, window 18-42 cells"
  h a6 x | python3 fit.py 3 6 16 "$set the same, window 18-48 cells" | tail -2
  h a6 x | python3 fit.py 3 8 16 "$set the same, window 24-48 cells" | tail -2
  h a6 x | python3 fit.py 3 10 20 "$set the same, window 30-60 cells" | tail -2
  h a6 x | python3 fit.py 3 12 22 "$set the same, window 36-66 cells" | tail -2
  h a0 front 0 60 20 80 0 | python3 fit.py 3 10 20 "$set no barrier, window 30-60 cells" | tail -2
  h a6ladder front 6 60 20 80 1 | python3 fit.py 3 10 20 "$set a=6, ladder starts, window 30-60 cells" | tail -2
  [ -s results/hist/$set.onegen ] || $B/an onegen 20 120 $F > results/hist/$set.onegen; head -1 results/hist/$set.onegen
  } > results/$set.txt ;;
n12|ng12)   # the nucleus: a fresh band of 3 units; depth = widening before the band has closed
  {
  h nuc3 band 3 60 0 0 5 | python3 fit.py 6 2 6 "$set NUCLEUS: a fresh band of 3 units in a ring, widening before it closes"
  cat results/hist/fp12_*.freshpair3 results/hist/c12.freshpair3 2>/dev/null | python3 fit.py 6 2 6 "two independent fresh edges (pairs of lanes of fresh cuts), same criterion"
  } > results/$set.txt ;;
f12|fg12)
  {
  cat results/hist/${set}_*.fresh3 | python3 fit.py 6 3 8 "$set the fresh cut into a 90-generation-old tube, a=3, horizon 60"
  cat results/hist/${set}_*.fresh3 | python3 fit.py 6 4 9 "$set the same" | tail -2
  cat results/hist/${set}_*.fresh0 | python3 fit.py 6 3 8 "$set the fresh cut, no barrier (deepest point within 60 generations)"
  } > results/$set.txt ;;
esac
