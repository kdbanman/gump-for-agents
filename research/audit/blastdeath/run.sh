#!/bin/sh
# One run of fd.c; appends ONE line to research/audit/blastdeath/rows.txt (tag | env | plan | the last RES line | AGE bins).
#   sh research/audit/blastdeath/run.sh TAG R DW DO BIAS SEED GENS [env assignments for fd, e.g. FD_K=64 FD_DUMP=1000 SK_ONLY0=1]
#   BIAS: dens | orbit | a number (mkplan.py).  Output files: research/scratch/audit_death/<TAG>_s<SEED>.{txt,sum,dump,rep}
#   sh research/audit/blastdeath/run.sh all      prints the list of every run of the review (jobs.txt … jobs4.txt), as run:
#       sh research/audit/blastdeath/run.sh all | xargs -P 4 -L 1 sh research/audit/blastdeath/run.sh     (about 6 core-hours)
cd "$(dirname "$0")/../../.." || exit 1
A=research/audit/blastdeath; D=research/scratch/audit_death; S=research/scratch/audit_skin
mkdir -p $D
if [ "$1" = all ]; then cat $A/jobs.txt $A/jobs2.txt $A/jobs3.txt $A/jobs4.txt; exit 0; fi
[ -x $D/fd ] && [ $D/fd -nt $A/fd.c ] || gcc -O3 -march=native -o $D/fd $A/fd.c -lm
TAG=$1; R=$2; DW=$3; DO=$4; BIAS=$5; SEED=$6; GENS=$7; shift 7
O=$D/${TAG}_s$SEED
python3 $A/mkplan.py $R $DW $DO $BIAS $O.plan > $O.txt || exit 1
env "$@" $D/fd $S/hull_$R.bin $O.plan run $SEED $GENS $O 200 ${REPORT:-2000000} >> $O.txt
python3 - "$TAG" "$O.txt" "$*" <<'EOF' >> research/audit/blastdeath/rows.txt
import sys
tag, f, env = sys.argv[1:]
L = [l.strip() for l in open(f) if l.strip()]
plan = [l for l in L if l.startswith('PLAN')][0]
i = max(k for k, l in enumerate(L) if l.startswith('RES'))
ages = ' '.join(':'.join(l.split()[1:]) for l in L[i + 1:] if l.startswith('AGE'))
opt = ' '.join(l for l in L[i + 1:] if l.startswith('OPT'))
print(f'ROW {tag} | {env} | {plan} | {L[i]} {opt} | AGE {ages}')
EOF
