# research/audit/blastsweep: outside check of `research/blast/b2drift/SWEEP.md` (the front of an empty band)

Reviewer's programs and small outputs, 2026-12-02. The report is `research/audit/REVIEW-blast-sweep.md`.
Nothing here is built from the reviewed session's source; its programs were read (after `sw.c` was written) only to
settle the definitions listed in the report. Bulk output (front files, binaries) is under
`research/scratch/audit_sweep/` (ignored by git); every number in the report can be regenerated from the commands
below and the seeds in `run.sh`.

## Files

| file | what |
|---|---|
| `sw.c` | gump on a slab tube (H,K),(0,D), the skin chain with L real layers over coins, 512 lanes bit-sliced. Modes `front` (one front against a wall), `band` (two real fronts in one ring), `drop` (a living stretch left alone), `trace`/`btrace` (for the validation). The head of the file states the vessel, the chain and every protocol. |
| `validate.py`, `validate.sh`, `validate_out.txt` | `sw.c` against `reference/oracle.py`, cell for cell, every generation lifted with its coins; wall, cut and the recorded fronts recomputed; three negative controls that must fail. |
| `an.c` | counts ruin depths from front files (`front`, `pair`, `band`, `onegen`); `check_an.py`, `check_an_out.txt`: the counting against a slow direct recount. |
| `fit.py` | ruin curve, local slopes, window slopes (W weighted by counts as the reviewed session does, U unweighted, C chord) with a delete-one jackknife over groups of lanes. |
| `run.sh`, `pipe.sh`, `drop.sh` | the production runs and their seeds. |
| `analyse.sh` | every table of the report from the front files; `results/*.txt`. |
| `dropfit.py`, `wake.py` | the living-stretch table; the face density behind the front before a retreat. |
| `results/` | outputs quoted in the report. `results/hist/` holds the HIST lines of the long runs whose front files were deleted after counting. |

## Reproduce

    sh validate.sh                       # about 2 minutes; prints 10 (passed) and 3 (negative controls failed)
    B=../../scratch/audit_sweep/bin; S=../../scratch/audit_sweep
    $B/sw front 2 2 200 5 1660 1778 3 45 70 200 2 77 1 1 $S/small_front.bin
    $B/sw band 2 2 240 5 1660 1778 120 180 70 140 2 78 $S/small_band.bin
    python3 check_an.py $B/an $S/small_front.bin $S/small_band.bin
    ./run.sh c12 4 && ./analyse.sh c12   # the reviewed protocol on fresh seeds 1001..1024 (about 35 core-minutes, 5 GB)
    ./run.sh SET P                       # the other sets: see the case list in run.sh; then ./analyse.sh SET
    ./drop.sh 5 4; python3 dropfit.py results/drop_5.txt 6

One front file of set `c12` (2000 cycles of 512 lanes, 201 recorded generations) takes about 80 s on one core and
206 MB. The rule is 4.6 million lane-generations a second on the 960-cell-a-layer tube.
