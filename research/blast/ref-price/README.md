# research/blast/ref-price: referee of `price` (claim set A) and `ffs2` A7 (claim set B), 2026-12-02

The review itself is `REVIEW.md` (claims, verdicts, defects, forecasts scored, not checked). This file lists what is
here and how to reproduce it.

## Files

- `hp.c`: an independent hull stepper written from `reference/oracle.py` (neighbourhood, rule) and
  `docs/AUTOMATON.md`; 512 bit-sliced lanes; gump, or a floor (ffs2's set N, or any `HP_D0`/`HP_DO`) that is dead,
  full or fresh coins; the anchors' life protocol; pair laws of all 8 faces and of face 0, start and censoring laws,
  age-resolved exposure and deaths, a settled-lane guard (period ≤ 256). Header = definitions.
- `validate.py`: `hp.c` against the oracle state for state (gump: every cell; floors: every real cell, the floor's
  law), with the negative control `HP_NEG=1` (one swapped neighbour) that must FAIL.
- `ana.py`: the population chain from `hp.c`'s pair laws or from `price/data/H2_*.txt`, own code: the own-size chain
  and the exact boundary identity (`ident`), rule P (`ruleP`), a law carried to other sizes and its V (`vee`; env
  `FLOORP`, `SMALLMAX` change the carrying map), the floor runs (`floors`).
- `PREDICTIONS.md`: forecasts, committed before the runs they forecast. `data/`: the summaries and pair laws used.

## Reproduce

```sh
gcc -O3 -march=native -o hp research/blast/ref-price/hp.c -lm      # hpa/hpc in scratch = this source at earlier stages
for a in "9 1000 gump" "11 1000 gump" "9 300 dead" "9 300 full" "9 300 p:0.4157" "11 300 dead"; do
  python3 research/blast/ref-price/validate.py ./hp $a; HP_NEG=1 python3 research/blast/ref-price/validate.py ./hp $a; done
HP_DO=0 python3 research/blast/ref-price/validate.py ./hp 9 200 dead
# gump laws (one core; minutes each, 84 cells 15-20 min)
./hp 7 run 3001 200000 gump g30a; ./hp 9 run 4501 400000 gump g45a
./hp 11 run 6301 2500000 gump g63a; ./hp 11 run 6302 2500000 gump g63b
./hp 13 run 8401 6000000 gump g84a; ./hp 13 run 8402 6000000 gump g84b; ./hp 13 run 8403 5000000 gump g84c
./hp 13 run 8404 6000000 gump g84d; ./hp 13 run 8405 6000000 gump g84e
./hp 15 run 15001 1000000 gump g108a
# floors: ffs2's N (default), the literal floor (HP_DO=0 HP_WATCH0=1), tight settle guard (HP_CHK=128 HP_PER=64)
for f in dead full p:0.2 p:0.4157 p:0.6 p:0.8; do ./hp 9 run 4600 400000 $f f45_$f; done
HP_NOGUARD=1 ./hp 9 run 4600 400000 dead f45_dead_noguard; HP_DO=4 ./hp 9 run 4601 400000 dead f45_dead_all4
./hp 11 run 6600 2000000 dead f63_dead; ./hp 11 run 6610 2000000 dead f63_deadA; HP_NOGUARD=1 ./hp 11 run 6610 2000000 dead f63_deadA_noguard
./hp 11 run 6601 1500000 p:0.4157 f63_p0.4157; ./hp 11 run 6602 1500000 full f63_full
for f in dead p:0.4157 full p:0.2 p:0.8; do HP_DO=0 HP_WATCH0=1 ./hp 9 run 4700 200000 $f w45_$f; done
for f in dead p:0.2; do HP_CHK=128 HP_PER=64 HP_DO=0 HP_WATCH0=1 ./hp 9 run 4710 40000 $f w45c_$f; done
HP_CHK=128 HP_PER=64 ./hp 9 run 4711 40000 dead f45c_dead
HP_DO=0 HP_WATCH0=1 ./hp 11 run 6710 800000 p:0.4157 w63_p0.4157; HP_CHK=128 HP_PER=64 HP_DO=0 HP_WATCH0=1 ./hp 11 run 6711 40000 dead w63c_dead
# analysis (reads research/scratch/blast/ref-price/, else data/ here; theirs:H2_xxx = research/blast/price/data/H2_xxx.txt)
A=research/blast/ref-price/ana.py
python3 $A ident g30a g45a g63a g63b g84a
python3 $A ruleP g45a g63b 11; python3 $A ruleP g45a g63b 11 g63b; python3 $A ruleP g63a+g63b g84a 11
python3 $A ruleP g84a+g84b+g84c+g84d+g84e g108a 18 g63a+g63b; python3 $A ruleP theirs:H2_R11 theirs:H2_R13 11
python3 $A ruleP theirs:H2_bR13 theirs:H2_R15 21 theirs:H2_R11; python3 $A ruleP theirs:H2_R7 theirs:H2_R9 9
python3 $A vee 'g84a+g84b+g84c+g84d+g84e|g63a+g63b' 84 108 135; python3 $A vee 'theirs:H2_oR13|theirs:H2_R11' 84 108 135
FLOORP=8 SMALLMAX=7 python3 $A vee 'theirs:H2_zR84|theirs:H2_wR63' 84 108
python3 $A floors f45_dead f45_full f63_dead w45_dead w45c_dead
```
