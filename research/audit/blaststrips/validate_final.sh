#!/bin/sh
# The same check as validate.sh, shorter, run on the binary that made runs.txt (after the bookkeeping of the life
# mode was changed; the stepper, the three event primitives and the trace mode were not touched).
# sh research/audit/blaststrips/validate_final.sh > research/audit/blaststrips/validate_final_log.txt
cd "$(dirname "$0")/../../.." || exit 1
V="python3 research/audit/blaststrips/vessel.py check"
$V prism 5 6 20000 0.4 1; $V prism 5 6 20000 0.4 3; $V prism 5 7 12000 0.5 1
$V prism 7 6 3000; $V prism 7 7 3000; $V prism 9 5 2000; $V prism 9 6 2000; $V prism 11 5 2000; $V prism 13 3 2000
$V slab 7 0 3 6000 0.4 1; $V slab 4 0 4 3000; $V hull 9 3000
