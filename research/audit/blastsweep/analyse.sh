#!/bin/sh
# analyse.sh WHAT: ruin curves from the front files under research/scratch/audit_sweep (see run.sh); results/WHAT.txt.
cd "$(dirname "$0")"
B=../../scratch/audit_sweep/bin; S=../../scratch/audit_sweep; mkdir -p results
full() { # complete files of a set only (a file still being written is shorter than its header says)
  for f in $S/$1_*.bin; do python3 - "$f" <<'PY'
import sys, os, struct
f = sys.argv[1]; h = struct.unpack("16i", open(f, "rb").read(64))
n = 64 + h[11] * (h[10] + 1) * 512 * (2 if h[0] == 0x53570002 else 1)
if os.path.getsize(f) == n: print(f)
PY
  done
}
case "$1" in
c12|g12|o12)   # loop^2 12 front; 6 cells a unit
  F=$(full $1); {
  $B/an front 3 60 20 100 0 $F | python3 fit.py 6 3 8 "$1 reviewed protocol: a=3, horizon 60, starts 20..100, window 18-48 cells"
  $B/an front 3 60 20 100 0 $F | python3 fit.py 6 4 9 "$1 the same, window 24-54 cells"
  $B/an front 3 60 20 100 0 $F | python3 fit.py 6 6 11 "$1 the same, window 36-66 cells"
  $B/an front 3 60 20 100 0 $F | python3 fit.py 6 8 12 "$1 the same, window 48-72 cells"
  for a in 1 2 5 8 12; do $B/an front $a 100 20 100 0 $F | python3 fit.py 6 3 8 "$1 barrier a=$a, horizon 100, starts 20..100"; done
  $B/an front 0 100 20 100 0 $F | python3 fit.py 6 3 8 "$1 no barrier (deepest point within 100 generations), starts 20..100"
  $B/an front 12 100 20 100 0 $F | python3 fit.py 6 6 11 "$1 barrier a=12, window 36-66 cells"
  $B/an front 0 100 20 100 0 $F | python3 fit.py 6 6 11 "$1 no barrier, window 36-66 cells"
  $B/an front 3 100 20 100 1 $F | python3 fit.py 6 3 8 "$1 a=3, ladder starts (front above its last 10 generations)"
  $B/an front 3 100 20 100 2 $F | python3 fit.py 6 3 8 "$1 a=3, starts just after a retreat"
  $B/an front 3 100 20 100 3 $F | python3 fit.py 6 3 8 "$1 a=3, starts just after an advance"
  $B/an front 3 100 20 100 4 $F | python3 fit.py 6 3 8 "$1 a=3, starts just after a standstill"
  $B/an front 3 100 0 0 5 $F | python3 fit.py 6 3 7 "$1 a=3, the fresh cut (t0 = 0)"
  $B/an front 3 100 20 60 0 $F | python3 fit.py 6 3 8 "$1 a=3, starts 20..60 after the cut"
  $B/an front 3 100 61 100 0 $F | python3 fit.py 6 3 8 "$1 a=3, starts 61..100 after the cut"
  $B/an pair 3 60 20 80 0 $F | python3 fit.py 6 3 8 "$1 PAIR: two independent fronts, band width, a=3, starts 20..80"
  $B/an pair 6 60 20 80 0 $F | python3 fit.py 6 3 8 "$1 PAIR: a=6"
  $B/an onegen 20 180 $F
  } > results/$1.txt ;;
c16|c16m|g16|g16m)   # loop^2 16 front; 12 cells a unit
  F=$(full $1); {
  $B/an front 3 60 20 100 0 $F | python3 fit.py 12 2 5 "$1 reviewed protocol: a=3, horizon 60, starts 20..100, window 24-60 cells"
  $B/an front 3 60 20 100 0 $F | python3 fit.py 12 3 6 "$1 the same, window 36-72 cells"
  for a in 1 2 5 8; do $B/an front $a 100 20 100 0 $F | python3 fit.py 12 2 5 "$1 barrier a=$a, horizon 100"; done
  $B/an front 0 100 20 100 0 $F | python3 fit.py 12 2 5 "$1 no barrier"
  $B/an front 3 100 20 100 1 $F | python3 fit.py 12 2 5 "$1 a=3, ladder starts"
  $B/an front 3 100 0 0 5 $F | python3 fit.py 12 2 4 "$1 a=3, the fresh cut"
  $B/an pair 3 60 20 80 0 $F | python3 fit.py 12 2 5 "$1 PAIR: two independent fronts, a=3, starts 20..80"
  $B/an onegen 20 180 $F
  } > results/$1.txt ;;
b12|bg12)   # a band with two real fronts in one ring
  F=$(full $1); {
  $B/an band 3 60 20 80 0 $F | python3 fit.py 6 3 8 "$1 BAND: two real fronts, band width, a=3, starts 20..80"
  $B/an band 6 60 20 80 0 $F | python3 fit.py 6 3 8 "$1 BAND: a=6"
  $B/an band 3 60 20 80 0 $F | python3 fit.py 6 5 10 "$1 BAND: a=3, window 30-60 cells"
  } > results/$1.txt ;;
esac
