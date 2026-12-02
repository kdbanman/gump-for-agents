#!/bin/sh
# sf.c against reference/oracle.py, state for state, and its three event primitives (empty face, T3 wall, dead
# sealed set) against python from the coordinates.  sh research/audit/blaststrips/validate.sh > research/audit/blaststrips/validate_log.txt
cd "$(dirname "$0")/../../.." || exit 1
V="python3 research/audit/blaststrips/vessel.py check"
for s in 1 2 3 4 5 6; do $V prism 5 6 20000 0.4 $s; done        # thin rods: walls form (README: 86% of lives)
for s in 1 2 3; do $V prism 5 7 12000 0.5 $s; done
$V prism 5 5 3000 0.2 1; $V prism 7 5 3000 0.25 1; $V prism 7 6 2000 0.7 1     # soups that die: faces empty, sealed sets
$V prism 7 5 3000; $V prism 7 6 3000; $V prism 7 7 3000; $V prism 9 3 3000; $V prism 9 5 2000; $V prism 9 6 2000
$V prism 11 4 2000; $V prism 11 5 2000
$V slab 7 0 3 12000 0.4 1; $V slab 7 0 3 12000 0.4 2; $V slab 4 0 4 3000
$V hull 9 3000
