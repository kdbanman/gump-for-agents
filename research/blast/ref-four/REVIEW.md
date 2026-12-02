# Review of research/blast/four (commit 416014e): why four layers, and why a cliff

Referee `ref-four`, 2026-12-02. DRAFT: the table and the scores are filled in when the rows finish.

## Program

`rf.c` [measured]: written from `reference/oracle.py` and `research/blast/ref-density/rd.c` (geometry, step, RNG,
life protocol unchanged), not from `ec.c`/`nzd.c`. Gump mode equals the oracle bit for bit (R = 9, seeds 101, 202,
3 soups × 1,200 generations; `RF_NEGCTL=1` fails at generation 1) and equals rd.c's stored rows bit for bit (seed
9601, 500,000 generations: same exposure, deaths, maxage). Each replacement mode (full replacement of a core layer;
reader images of coins or of the state G generations back; the 3 central and the 6 other core cells of layer 4)
equals a Python step written here, with negative controls that fail (`data/validate_300.txt`,
`data/validate_core_300.txt`). Two routes to the same chain agree bit for bit: rd.c's full replacement of core ≥ 4
(`full9_A_d4_s9604`), rf's full replacement, and rf's "every reader reads a coin image" (`data/rows/x*`); a delay-0
image is gump bit for bit. `RF_DMG` leaves the run bit-identical and gives exact zeros inside the light cone.

```sh
S=research/scratch/blast/ref-four; gcc -O3 -march=native -o $S/rf research/blast/ref-four/rf.c -lm
python3 research/blast/ref-four/validate.py $S/rf 300; python3 research/blast/ref-four/validate.py $S/rf 300 core
```
