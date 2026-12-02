#!/bin/sh
# The runs of research/audit/REVIEW-blast-skin.md.  One core each.
#   sh research/audit/blastskin/run.sh check                       validate.py (2 minutes)
#   sh research/audit/blastskin/run.sh dens R SEED GENS            gump on hull R: the control row and dens/dens_R<R>.txt
#   sh research/audit/blastskin/run.sh row TAG R DW DO SEED GENS [plan options of skgeom.py: --key orbit, --shift X, --fair, --p P]
#       coins at depth >= DW under the watched face and >= DO under the other seven (DW = 0: gump), a fresh coin every
#       generation at gump's own density (dens/dens_R<R>.txt, or the file in DENS) unless the options say otherwise;
#       SK_M=<darts> for darts.
#   Each run appends ONE line to rows.txt: tag, the plan (region, groups key:cells:bias), the last RES line, the AGE bins.
#   The full output stays in research/scratch/audit_skin/out/<TAG>_s<SEED>.txt (a RES line every REPORT generations).
#   sh research/audit/blastskin/run.sh table                       collect.py: every number of the review
#   sh research/audit/blastskin/run.sh all                         every row, with its seed and length (the record of what was run)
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
  python3 $A/skgeom.py plan $R $DW $DO $S/out/${TAG}_s$SEED.plan --dens ${DENS:-$A/dens/dens_R$R.txt} "$@" > $O
  $S/sk $S/hull_$R.bin $S/out/${TAG}_s$SEED.plan run $SEED $GENS 200 ${REPORT:-2000000} >> $O
  line $TAG $SEED $O ;;
table) python3 $A/collect.py ;;
all)   # every row of rows.txt, as it was run (about 9 core-hours; each line is independent of the others once the dens rows exist)
  r() { sh $A/run.sh row "$@"; }
  f() { SK_ONLY0=1 SK_RELEVANT=1 sh $A/run.sh row "$@" --key orbit; }       # the face and DW - 1 layers over a bath: DO = 0
  sh $A/run.sh dens 9 9001 6000000; sh $A/run.sh dens 11 11001 16000000; sh $A/run.sh dens 13 13001 10000000
  r gump_R9 9 0 0 9002 12000000; r gump_R9 9 0 0 9003 12000000; r gump_R11 11 0 0 11002 32000000; r gump_R13 13 0 0 13002 50000000
  r gump_R13 13 0 0 13003 60000000; r gump_R13 13 0 0 13006 60000000
  # column A (DO = 3, bias by depth under the watched face), 45 and 63 cells
  r A9_d1 9 1 3 9101 6000000; r A9_d2 9 2 3 9102 6000000; r A9_d3 9 3 3 9103 6000000
  r A9_d4 9 4 3 9104 6000000; r A9_d4 9 4 3 9114 6000000; r A9_d4 9 4 3 9124 12000000
  r A11_d1 11 1 3 11101 16000000; r A11_d2 11 2 3 11102 16000000; r A11_d3 11 3 3 11103 32000000
  r A11_d4 11 4 3 11104 32000000; r A11_d4 11 4 3 11114 32000000; r A11_d5 11 5 3 11105 32000000
  # all eight faces with DW real layers (DO = DW, bias by orbit): S = three layers, B = four and more
  r S9_d3 9 3 3 9203 6000000 --key orbit; r S11_d3 11 3 3 11203 16000000 --key orbit; r S13_d3 13 3 3 13203 40000000 --key orbit
  r B9_d4 9 4 4 9204 6000000 --key orbit; r B9_d4 9 4 4 9214 12000000 --key orbit; r B9_d4 9 4 4 9224 12000000 --key orbit
  r B11_d4 11 4 4 11204 24000000 --key orbit; r B11_d4 11 4 4 11214 32000000 --key orbit; r B11_d5 11 5 5 11205 24000000 --key orbit
  # 84 cells
  r A13_d4 13 4 3 13104 100000000; r A13_d4 13 4 3 13114 100000000; r A13_d4 13 4 3 13124 100000000; r A13_d5 13 5 3 13105 60000000
  r B13_d4 13 4 4 13204 60000000 --key orbit; r B13_d4 13 4 4 13214 60000000 --key orbit; r B13_d4 13 4 4 13224 60000000 --key orbit
  r B13_d5 13 5 5 13205 60000000 --key orbit; r B13_d5 13 5 5 13215 60000000 --key orbit; r B13_d5 13 5 5 13225 60000000 --key orbit
  r B13_d6 13 6 6 13206 60000000 --key orbit; r B13_d6 13 6 6 13216 60000000 --key orbit; r B13_d6 13 6 6 13226 60000000 --key orbit   # six cells at the centre of the 84-cell hull
  # the bias of the coins at d = 4
  r A9_d4m 9 4 3 9304 6000000 --shift -0.01; r A9_d4p 9 4 3 9314 6000000 --shift 0.01
  r A9_d4m5 9 4 3 9324 6000000 --shift -0.05; r A9_d4p5 9 4 3 9334 6000000 --shift 0.05; r A9_d4f 9 4 3 9404 6000000 --fair
  r A11_d4m 11 4 3 11304 32000000 --shift -0.01; r A11_d4p 11 4 3 11314 32000000 --shift 0.01; r A11_d4f 11 4 3 11404 32000000 --fair
  # the rim: fewer real layers under the other seven faces (DO = 2, 1), and none (F: only the watched face is real)
  r W9_d4_do2 9 4 2 9702 6000000 --key orbit; r W9_d4_do1 9 4 1 9701 6000000 --key orbit; r W9_d5_do1 9 5 1 9711 6000000 --key orbit
  f F9_d3 9 3 0 9603 6000000; f F9_d4 9 4 0 9604 6000000; f F9_d5 9 5 0 9605 6000000
  f F11_d4 11 4 0 11604 32000000; f F11_d5 11 5 0 11605 32000000; f F13_d4 13 4 0 13604 100000000; f F13_d5 13 5 0 13605 100000000
  # wrapped faces (slab tori of 8 layers, s<h>-<k>-<d>): gump with both faces looked at (SK_NF=2), then the face and
  # L - 1 layers over coins at gump's density of each layer, only the face looked at
  w() { SK_ONLY0=1 SK_RELEVANT=1 sh $A/run.sh row "$@"; }
  SK_NF=2 sh $A/run.sh dens s1-4-15 4501 12000000; SK_NF=2 sh $A/run.sh dens s1-4-21 6301 32000000
  w T45_L3 s1-4-15 3 0 4503 6000000; w T45_L4 s1-4-15 4 0 4524 12000000; w T45_L5 s1-4-15 5 0 4525 12000000
  w T45_L6 s1-4-15 6 0 4526 12000000; w T45_L7 s1-4-15 7 0 4527 12000000
  w T63_L4 s1-4-21 4 0 6304 32000000; w T63_L5 s1-4-21 5 0 6305 32000000; w T63_L7 s1-4-21 7 0 6307 32000000
  # the same without the guard against settled and frozen hulls (what research/blast/density/slab.c does):
  SK_NF=2 SK_NOGUARD=1 sh $A/run.sh row gump45w_noguard s1-4-15 0 0 4551 1000000
  SK_NF=2 SK_NOGUARD=1 sh $A/run.sh row gump45w_noguard s1-4-15 0 0 4552 1000000
  SK_NOGUARD=1 SK_ONLY0=1 SK_RELEVANT=1 sh $A/run.sh row T45_L4_kept s1-4-15 4 0 4504 12000000
  SK_NOGUARD=1 SK_ONLY0=1 SK_RELEVANT=1 sh $A/run.sh row T45_L5_kept s1-4-15 5 0 4505 12000000
  # their wrapped 45-cell rows as they were made: no guard, 1,000,000 generations, coins at the densities of the unguarded gump run
  # (dens/dens_Rs1-4-15_noguard.txt: SK_NF=2 SK_NOGUARD=1 SK_DENS=4, seed 4551, 1,000,000 generations)
  for L in 3 4 5; do DENS=$A/dens/dens_Rs1-4-15_noguard.txt SK_NOGUARD=1 SK_ONLY0=1 SK_RELEVANT=1 sh $A/run.sh row T45_L${L}_theirs s1-4-15 $L 0 456$L 1000000; done
  #   (the two _kept rows of rows.txt were made by an earlier build that counted the frozen hulls without replacing them;
  #    with SK_NOGUARD=1 the lifetimes are the same and the frozen column reads 0)
  # the density control: darts at eps = 1/4 (M = 256 on B = 1,024) from depth 1, 63 cells
  SK_M=256 sh $A/run.sh row D11_fair 11 1 3 11501 12000000 --fair; SK_M=256 sh $A/run.sh row D11_mean 11 1 3 11502 12000000
  ;;
*) echo "usage: see the head of run.sh" ;;
esac
