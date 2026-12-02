#!/bin/sh
# pipe.sh NAME SEED CPU -- SW-ARGUMENTS (without OUT): run `sw front ...` to a scratch file, count it under a fixed list
# of protocols (one HIST file each under results/hist/), delete the scratch file.  Used for the long runs of run.sh.
cd "$(dirname "$0")"
B=../../scratch/audit_sweep/bin; S=../../scratch/audit_sweep; mkdir -p results/hist
name=$1; seed=$2; shift 2
[ -e results/hist/${name}_$seed.done ] && exit 0
f=$S/${name}_$seed.bin
$B/sw "$@" $f 2> $S/${name}_$seed.err || exit 1
# REC = 340: starts 20..280 with a horizon of 60
$B/an front 3 60 20 280 0 $f > results/hist/${name}_$seed.a3
$B/an front 3 60 20 100 0 $f > results/hist/${name}_$seed.a3early
$B/an front 3 60 101 280 0 $f > results/hist/${name}_$seed.a3late
$B/an front 0 60 20 280 0 $f > results/hist/${name}_$seed.a0
$B/an front 8 60 20 280 0 $f > results/hist/${name}_$seed.a8
$B/an front 3 60 20 280 1 $f > results/hist/${name}_$seed.a3ladder
$B/an pair 3 60 20 280 0 $f > results/hist/${name}_$seed.pair3
$B/an onegen 20 320 $f > results/hist/${name}_$seed.onegen
cat $S/${name}_$seed.err > results/hist/${name}_$seed.done
rm -f $f $S/${name}_$seed.err
