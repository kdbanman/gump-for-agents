# research/blast/ref-four: referee of research/blast/four (commit 416014e)

The findings are in `REVIEW.md`; forecasts in `PREDICTIONS.md` (each block committed before the rows it scores;
scores in `REVIEW.md` and `data/scores.md`).

Files:
- `rf.c`: independent stepper for the R-hull, 512 lanes bit-sliced; geometry, step, RNG and life protocol are
  `research/blast/ref-density/rd.c`'s (itself written from `reference/oracle.py`), so with no option rf is rd.c's gump
  run bit for bit. Options (header = exact law): `RF_FULL` (full replacement of core layers by coins), `RF_IMG` +
  `RF_SRC=coin|del:G|rnd:G:SPAN|cell:G:SPAN` (chosen readers read an image of a core cell, the cell goes on living), `RF_CORE` (which cells
  count as core: the 3 central and 6 other core cells of layer 4 at R = 9), `RF_JT` (joint law of reader, rest of its
  neighbourhood and one neighbour), `RF_DMG` (the face's answer to the flip of one cell, per cell; run undisturbed).
  Not written from `ec.c` or `nzd.c`.
- `validate.py RF 300` → `data/validate_300.txt`; `validate.py RF 300 core` → `data/validate_core_300.txt`;
  `validate.py RF 400 texture` → `data/validate_texture_400.txt`
  (`VALIDATION PASSED`: gump = oracle bit for bit, negative control fails; every replacement mode = a Python step
  written here, negative controls fail). Cross-checks of the coin routes and of delay 0: `q0.txt`, `data/rows/x*`.
- `run.sh QUEUE` (R = 9 lines `TAG SEED GENS ENV…`) and `run2.sh QUEUE` (lines `TAG R SEED GENS ENV…`) run the queues
  `q0.txt`, `q1b.txt` (`q1.txt` is its first, longer version), `q2.txt`, `q3.txt` one row at a time; finished rows in
  `data/rows/`, live output in `research/scratch/blast/ref-four/rows/`.
- `collect.py` (the table, `data/table.txt`), `delta.py` (δ and correlations from `RF_JT` rows, `data/delta_gump.txt`),
  `dmg.py` (the face's answer per cell, `data/dmg_R9.txt`, `data/dmg_R11.txt`), `fit.py` (exact walk counts from the
  oracle's offsets; fixed-factor-per-link fits to claims 1 and 4, `data/fit.txt`), `scale.py` (the d = 4 excess per
  layer-4 cell at 45 and 63 cells, `data/scale_*.txt`).
- `data/lean_four.txt`: `Four.lean` checked with `lake env lean` (nothing built), `#print axioms` of the four theorems.
