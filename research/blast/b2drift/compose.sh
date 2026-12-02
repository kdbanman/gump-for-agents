#!/bin/sh
# Rebuild SWEEP.md sections 7.4-8 from the runs (fill74.py) and the static text kept under scratch.
cd "$(dirname "$0")"
S=../../scratch/blast/b2drift/s2
python3 - <<'PY'
s = open('SWEEP.md').read(); i = s.index('### 7.4 Gump: the front'); open('SWEEP.md', 'w').write(s[:i])
PY
F=$(for f in $S/plain12_1*.txt; do grep -q "^PSI " $f && echo $f; done)
python3 fill74.py $S/tmpl_74.md $F >> SWEEP.md
cat $S/tail76.md >> SWEEP.md
[ -f $S/tail77.md ] && cat $S/tail77.md >> SWEEP.md
cat $S/tail8.md >> SWEEP.md
