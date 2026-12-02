# research/audit/blastsweep: outside check of `research/blast/b2drift/SWEEP.md` (the front of an empty band)

Reviewer's programs and small outputs, 2026-12-02. The report is `research/audit/REVIEW-blast-sweep.md`.
Nothing here is built from the reviewed session's source; its programs were read (after `sw.c` was written) only to
settle the definitions listed in §1 of the report. Bulk output (front files, binaries) is under
`research/scratch/audit_sweep/` (ignored by git); every number in the report can be regenerated from the commands
below and the seeds in `run.sh`, or refitted from the counts kept under `results/hist/`.

## Files

| file | what |
|---|---|
| `sw.c` | gump on a slab tube (H,K),(0,D), the skin chain with L real layers over coins (L = 8: gump itself), 512 lanes bit-sliced. Modes `front` (one front against a wall), `band` (two real fronts in one ring), `drop` (a living stretch left alone), `trace`/`btrace` (state dumps for the validation), `speed`. The head of the file states the vessel, the chain and every protocol. |
| `validate.py`, `validate.sh`, `validate_out.txt` | `sw.c` against `reference/oracle.py`, cell for cell, every generation lifted with its coins onto a covering cubic torus; wall, cut and the recorded fronts recomputed; three negative controls that must fail. |
| `an.c` | counts ruin depths from front files: `front` (barrier, horizon, range of starts, start law), `pair` (two lanes as one band), `band` (a real band), `onegen` (speed, variance, one-generation retreats). Output: `HIST file group nstart ncens nskip c_0 … c_40`, one line a group of lanes. |
| `check_an.py`, `check_an_out.txt` | the counting of `an.c` against a slow direct recount in Python. |
| `fit.py` | ruin curve, local slopes, window slopes (W weighted by counts as the reviewed session does, U unweighted, C chord) with a delete-one jackknife over 32 groups of lanes, and the file-by-file scatter. |
| `summary.py` | one line a protocol (starts, ln ψ at some depths, W over several windows) from HIST files. |
| `run.sh` | the production runs: every set, its command line and its seeds. `pipe.sh`: a long run counted at once and its front file deleted (sets `c12L`, `g12L`). `queue4.sh`: the order in which some sets were run. |
| `analyse.sh` | `./analyse.sh SET` → `results/SET.txt` (counts cached in `results/hist/SET.TAG`). `tables.sh` → the cross-set tables `results/protocols12.txt`, `protocols12_gump.txt`, `protocols16.txt`, `bands12.txt`, `deep12.txt`, `mirror12.txt`, from `results/hist/` alone. |
| `drop.sh`, `dropfit.py` | an isolated living stretch: runs and table (`results/drop_5.txt`). |
| `claim5.sh`, `wake.py` | the front's profile and the face density behind the front before a retreat (`results/claim5.txt`). |
| `results/` | the outputs quoted in the report. `results/hist/` holds the counts (HIST lines) of every set, including those whose front files were deleted after counting; the long runs are pooled in `c12L_all.*` and `g12L_all.*` (the second column of a HIST line names the run it came from). |

## Sets (see `run.sh` for the exact command of each)

| set | what | seeds |
|---|---|---|
| `c12` | the reviewed protocol: chain L = 5, tube (2,2),(0,200), wall 3, cut at 45, 70 generations of burn, 200 recorded | 1001–1024 |
| `g12` | the same in gump (8 layers, no coins) | 2001–2012 |
| `c12L`, `g12L` | the same on (2,2),(0,248), 340 recorded generations (starts 20 … 280) | 7001–7056; 7501–7530 |
| `c12m` | the mirror front (open towards smaller s) | 1101–1110 |
| `o12` | no new soup between cycles (an old tube) | 5001–5004 |
| `f12`, `fp12` | fresh cuts (the start is the generation of the cut); pairs of fresh edges | 8001–8012; 8201–8204 |
| `b12`, `bg12` | a band with two real fronts in a ring (2,2),(0,240): chain, gump | 4001–4012; 4101–4108 |
| `n12` | the nucleus: a band of 3 units cut into a ring of 60 | 4501–4504 |
| `c16`, `c16m` | loop² 16, tube (4,0),(0,120): the reviewed front, the other front | 3001–3010; 3101–3110 |
| `g16`, `g16m` | the same two fronts in gump itself | 3201–3206; 3301–3306 |
| `c13`, `c13m` | loop² 13, tube (1,3),(0,248), wall 12, barrier 6 units: the reviewed front, the other front | 9401–9406; 9501–9506 |
| `drop.sh 5` | isolated stretches of 3 … 9 units | 6011–6091 |
| `claim5.sh` | profile and wake | 9101 |

## Reproduce

    sh validate.sh                       # about 3 minutes; prints 12 (passed) and 3 (negative controls failed)
    B=../../scratch/audit_sweep/bin; S=../../scratch/audit_sweep
    $B/sw front 2 2 200 5 1660 1778 3 45 70 200 2 77 1 1 $S/small_front.bin
    $B/sw band 2 2 240 5 1660 1778 120 180 70 140 2 78 $S/small_band.bin
    python3 check_an.py $B/an $S/small_front.bin $S/small_band.bin
    ./run.sh c12 4 && ./analyse.sh c12   # the reviewed protocol on fresh seeds 1001..1024 (about 35 core-minutes, 5 GB)
    ./run.sh SET P [FIRST LAST]          # the other sets (P processes at a time); then ./analyse.sh SET
    ./drop.sh 5 3 small; python3 dropfit.py results/drop_5.txt 6 4 9
    ./tables.sh                          # the cross-set tables from results/hist/
    python3 fit.py 6 5 10 < results/hist/c12.a3      # any other window: CPU X1 X2 (units of s) on the kept counts

`validate.sh` compiles `sw.c` over the binary the runs use: do not start it while runs are going.
The long runs' counts are pooled in `results/hist/c12L_all.*` and `g12L_all.*`; `pipe.sh` writes one set of files a
seed beside them, so before running a seed again remove the pooled files (or the seed would be counted twice).
One front file of set `c12` (2000 cycles of 512 lanes, 201 recorded generations) takes about 80 s on one core and
206 MB. The rule is 4.6 million lane-generations a second on the 960-cell-a-layer tube.
