# research/blast/four: why four layers, and why a cliff

Agent `four`, 2026-12-02 (04:14–08:45 UTC). Question: with every cell from depth d down a fresh coin each generation,
a hull face's ln τ exceeds gump's by +0.56, +0.34, +0.169, +0.004 (45 cells) for d = 1 … 4. Why does the fourth real
layer remove everything, and what do layers 1–3 give a face that coins do not?

Status of every claim: **[proved]**, **[measured]**, **[conjectured]**. All rows are the 45-cell face of the R = 9
hull unless said otherwise; Δ = ln τ − gump's on the same program (`gump` rows: 9.8173 ± 0.0020, 255,818 deaths;
density's 9.8177 ± 0.0036, the referee's 9.8190 ± 0.0026).

## Files

- `ec.c`: `research/blast/density/nzd.c` (copied, not edited there) plus **edge images**: for chosen (reader, read
  cell) pairs the reader's rule sees an image of the cell instead of its state, while the cell itself goes on being
  stepped and every other reader sees it as it is. The image is a fresh coin, the cell's own state g generations
  ago, a past state at a random time, each cell's own history shifted against the others, or the same cell in
  another hull (header comment = exact statement). Also `NZD_EPOP` (image only while the face's population is in a
  window) and `NZD_XC` (lagged correlations along links).
- `validate_base.py` (density's `validate.py` pointed at `ec.c`), `validate_edge.py` (the edge images against a
  Python step written from `reference/oracle.py`'s offsets and rule), outputs in `data/validate_*.txt`.
- `run.py BATCH` runs the rows of a batch file one after another (live output in scratch, finished rows copied to
  `data/rows/`); `collect.py` prints the table; `batch*.txt` are the rows as run. `structure.py`: the exact layer facts.
- `PREDICTIONS.md`: forecasts, each block committed before its rows were looked at; scores at the end of this file.

## Validation [measured]

- `python3 research/blast/four/validate_base.py 1200` → `VALIDATION PASSED` (`data/validate_base_1200.txt`): the
  stepper is `reference/oracle.py` bit for bit at R = 11 and 9 (3 soups × 1,200 generations; a swapped neighbour
  fails at generation 4 and 7), and every check of density's validator holds on `ec.c`.
- `python3 research/blast/four/validate_edge.py 300` (`data/validate_edge_300.txt`): one step with random states
  and random images equals the Python reference for nine edge specifications (negative controls: another
  specification, a swapped neighbour); a 120-generation run on the program's own coin images follows the reference
  cell for cell; the coin images have the stated bias per depth or per cell, are zero outside the listed cells and
  are independent between generations and cells; the delayed, shifted, other-lane and random-time images are the
  states they are said to be; a delay of 0 prints gump's own lines.
- In law: "every reader sees a coin at depth ≥ d of the core" is density's column A. `A3` = +0.164 ± 0.005 and
  `A4` = +0.003 ± 0.005 against the published +0.169 ± 0.008 (referee +0.169 ± 0.005) and +0.004 ± 0.007 (+0.007 ±
  0.004); dips and deadliness agree to the third decimal.

## Results so far (batch 1; `python3 research/blast/four/collect.py`)

"Core of layer j" = the cells at depth j under the watched face and ≥ 3 under the other seven: 3, 3, 9, 9, 9, 9
cells for j = 1 … 6. Coins have gump's mean density of their depth (0.42799, 0.41040, 0.41451, 0.41679, 0.41679,
0.41451). Every row 2 × 10⁶ generations, one seed, ± 0.005 unless given.

1. **The cliff is a property of layer 3 itself [measured].** Only the core of layer j is coins (everything deeper
   real): Δ = +0.364, +0.227, **+0.185**, **+0.010**, +0.003, +0.014 for j = 1 … 6 (`only1` … `only6`).
2. **It is what layers 0–2 see at layer 3 [measured].** Layers 0–2 see coins at the nine core cells of layer 3 while
   layer 3 itself and everything below stay real and read real cells: +0.199 (`U33`). By read: layer 1's one read of
   layer 3 alone +0.095 (`E13`), layer 2's two reads alone +0.168 (`E23`), layer 2's one read of layer 4 alone
   +0.031 ± 0.005 (`E24`).
3. **Gump's texture is worth nothing; only its being in step with the layers above counts [measured].** Layers 0–2
   see the core of layers ≥ 3 not as coins but as it really was g generations ago: Δ = +0.285, +0.141, +0.191,
   +0.183, +0.193, +0.192, +0.195 for g = 1, 2, 4, 8, 16, 64, 128 (`U3del*`); as it was at a random time 64–191
   generations ago, redrawn every generation: +0.188 (`U3rnd`); each cell's own history, the cells shifted against
   one another: +0.201 (`U3cell`); the same cells of another hull: +0.193 (`U3twin`); coins: +0.197 (`U3`).
   Seven images with gump's own space-time law, or parts of it, cost exactly what coins cost (mean +0.192 ± 0.003
   against +0.197 ± 0.005). What coins lack is not memory and not in-plane structure. A lag of one generation is
   worse than coins, a lag of two better: the coupling has a period-two signature.

(Sections on the mechanism, the proof and the scores follow as the rows come in.)

## Not checked (so far)

One seed per row; 63 cells; wrapped faces; the link correlations (`NZD_XC`) are checked by identities only.
