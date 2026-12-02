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
gcc -O3 -march=native -o hp research/blast/ref-price/hp.c -lm
for a in "9 1000 gump" "11 1000 gump" "9 300 dead" "9 300 full" "9 300 p:0.4157" "11 300 dead"; do
  python3 research/blast/ref-price/validate.py ./hp $a; HP_NEG=1 python3 research/blast/ref-price/validate.py ./hp $a; done
# runs (output prefix under research/scratch/blast/ref-price; ana.py reads from there or from data/):
./hp 9 run 4501 400000 gump g45a; ./hp 11 run 6301 2500000 gump g63a; ./hp 11 run 6302 2500000 gump g63b
./hp 13 run 8401 6000000 gump g84a; ./hp 15 run 15001 1000000 gump g108a
for f in dead full p:0.2 p:0.4157 p:0.6 p:0.8; do ./hp 9 run 4600 400000 $f f45_$f; done
HP_DO=0 HP_WATCH0=1 ./hp 9 run 4700 200000 dead w45_dead      # the floor = every cell under four layers
python3 research/blast/ref-price/ana.py ident g45a g63a g63b
python3 research/blast/ref-price/ana.py ruleP g45a g63b 11
```
