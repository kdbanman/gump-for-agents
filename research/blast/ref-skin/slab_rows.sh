#!/bin/sh
# ref-skin: re-run density/data/slab rows with the instrumented copy of slab.c (slab_diag.py), one after another.
#   sh research/blast/ref-skin/slab_rows.sh 45     (or 63a, 63b)
# Output: research/blast/ref-skin/slab_diag_<tag>.txt (first line = slab.c's line + SETTLED fields).
S=/home/user/gump-for-agents/research/scratch/blast/ref-skin; O=/home/user/gump-for-agents/research/blast/ref-skin
cd $S || exit 1
[ -f slab_1_4_15.bin ] || python3 /home/user/gump-for-agents/research/blast/density/slabgeom.py 1 4 15 slab_1_4_15.bin
[ -f slab_1_4_21.bin ] || python3 /home/user/gump-for-agents/research/blast/density/slabgeom.py 1 4 21 slab_1_4_21.bin
run() { tag=$1; geo=$2; shift 2; nice -n 10 timeout 590 ./slab_diag $geo brute "$@" | head -1 > $O/slab_diag_$tag.txt; }
case $1 in
45) run gump45_s7002 slab_1_4_15.bin 7002 1000000 8 0
    run skin45_L3_s7403 slab_1_4_15.bin 7403 1000000 3 0.3781,0.3779,0.3728,0.40311,0.4767
    run skin45_L5_s7405 slab_1_4_15.bin 7405 1000000 5 0.3728,0.40311,0.4767
    run gump45L_s7003 slab_1_4_15.bin 7003 1000000 8 0 ;;
63a) run skin63_L4_s7504 slab_1_4_21.bin 7504 3000000 4 0.4157,0.4057,0.43449,0.5172 ;;
63b) run skin63_L5_s7505 slab_1_4_21.bin 7505 3000000 5 0.4057,0.43449,0.5172 ;;
63c) run gump63_s7001 slab_1_4_21.bin 7001 2000000 8 0 ;;
63d) run skin63_L3_s7503 slab_1_4_21.bin 7503 3000000 3 0.4157,0.4157,0.4057,0.43449,0.5172 ;;
esac
