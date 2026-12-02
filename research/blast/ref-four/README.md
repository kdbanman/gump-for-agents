# research/blast/ref-four: referee of research/blast/four (commit 416014e)

Findings: `REVIEW.md` (when written). Forecasts: `PREDICTIONS.md` (committed before the rows they score).

- `rf.c`: independent stepper (rd.c's geometry, step, RNG, life protocol; written from `reference/oracle.py` and
  `research/blast/ref-density/rd.c`, not from `ec.c`/`nzd.c`), with full replacement of chosen core layers
  (`RF_FULL`), reader images (`RF_IMG` + `RF_SRC=coin|del:G`), and the joint-law diagnostic `RF_JT`. Header = exact law.
- `validate.py RF_BINARY 300` → `data/validate_300.txt` (`VALIDATION PASSED`): gump against the oracle bit for bit
  (negative control fails), and each replacement mode against a Python step written here (negative controls fail).
- `run.sh QUEUE` runs queue files `q*.txt` one row at a time; rows in `data/rows/`.
