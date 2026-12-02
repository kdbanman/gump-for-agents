#!/bin/sh
# The runs of research/audit/REVIEW-blast-skin.md.  One core each.
#   sh research/audit/blastskin/run.sh check                       validate.py (2 minutes)
#   sh research/audit/blastskin/run.sh dens R SEED GENS            gump on hull R: the control row and dens/dens_R<R>.txt
#   sh research/audit/blastskin/run.sh row TAG R DW DO SEED GENS [plan options of skgeom.py: --key orbit, --shift X, --fair, --p P]
#       coins at depth >= DW under the watched face and >= DO under the other seven (DW = 0: gump), a fresh coin every
#       generation at gump's own density (dens/dens_R<R>.txt) unless the options say otherwise; SK_M=<darts> for darts.
#   Each run appends ONE line to rows.txt: tag, the plan (region, groups key:cells:bias), the last RES line, the AGE bins.
#   The full output stays in research/scratch/audit_skin/out/<TAG>_s<SEED>.txt (a RES line every REPORT generations).
#   sh research/audit/blastskin/run.sh table                       collect.py: every number of the review
cd "$(dirname "$0")/../../.." || exit 1
A=research/audit/blastskin; S=research/scratch/audit_skin
mkdir -p $S/out $A/dens
[ -x $S/sk ] && [ $S/sk -nt $A/sk.c ] || gcc -O3 -march=native -o $S/sk $A/sk.c -lm
line() {   # TAG SEED FILE: one line for rows.txt
  python3 - "$1" "$2" "$3" <<'EOF' >> research/audit/blastskin/rows.txt
import sys
tag, seed, f = sys.argv[1:]
L = [l.strip() for l in open(f) if l.strip()]
plan = [l for l in L if l.startswith('PLAN')][0]
i = max(k for k, l in enumerate(L) if l.startswith('RES'))
ages = ' '.join(':'.join(l.split()[1:]) for l in L[i + 1:] if l.startswith('AGE'))
opt = ' '.join(l for l in L[i + 1:] if l.startswith('OPT'))
print(f'ROW {tag} | {plan} | {L[i]} {opt} | AGE {ages}')
EOF
}
case "$1" in
check) python3 $A/validate.py ;;
dens)
  R=$2; SEED=$3; GENS=$4; O=$S/out/gump_R${R}_s$SEED.txt
  [ -f $S/hull_$R.bin ] || python3 $A/skgeom.py vessel $R > /dev/null
  python3 $A/skgeom.py plan $R 0 0 $S/out/gump_R${R}_s$SEED.plan > $O
  SK_DENS=4 SK_DENSOUT=$A/dens/dens_R$R.txt $S/sk $S/hull_$R.bin $S/out/gump_R${R}_s$SEED.plan run $SEED $GENS 200 ${REPORT:-2000000} >> $O
  line gump_R$R $SEED $O ;;
row)
  TAG=$2; R=$3; DW=$4; DO=$5; SEED=$6; GENS=$7; shift 7; O=$S/out/${TAG}_s$SEED.txt
  [ -f $S/hull_$R.bin ] || python3 $A/skgeom.py vessel $R > /dev/null
  python3 $A/skgeom.py plan $R $DW $DO $S/out/${TAG}_s$SEED.plan --dens $A/dens/dens_R$R.txt "$@" > $O
  $S/sk $S/hull_$R.bin $S/out/${TAG}_s$SEED.plan run $SEED $GENS 200 ${REPORT:-2000000} >> $O
  line $TAG $SEED $O ;;
table) python3 $A/collect.py ;;
*) echo "usage: see the head of run.sh" ;;
esac
