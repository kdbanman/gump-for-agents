# Review of `research/blast/b2drift/SWEEP.md`: is a tube's free front cheaper to sweep back than the tube is to kill?

Outside reviewer (subagent), 2026-12-02. Programs, commands and small outputs: `research/audit/blastsweep/`
(its `README.md` lists them). Every number marked **mine** comes from `sw.c`, which passed the validation of §2;
numbers marked **theirs** are quoted from SWEEP.md and were not recomputed from their files. Labels: **[proved]**,
**[measured]** (with the command), **[conjectured]**. Slopes are per face cell unless a unit is named; "±" is one
standard error.

DRAFT: sections 3 to 9 are written when the runs are in.

## 1. Definitions fixed, and the ambiguities settled

Written down before their programs were opened; the items marked (s) were then settled by reading
`research/blast/b2drift/ruin.py` (`run_plain`) and `compound.py` (`wslope`, `window`).

- **Vessel.** The 8 layers l = i+j+k = 0 … 7 of gump's lattice, periodic under the cube translations (x, y, −x−y)
  with (x, y) in the lattice spanned by (H,K) and (0,D); outside dead. "Loop²" of a lattice vector (x, y) is
  x² + xy + y² (half the squared length of (x, y, −x−y) in cubes): (2,2) → 12, (4,0) → 16.
- **Axial coordinate.** s = (jH − iK)/gcd(H,K) mod (DH/gcd): j − i on (2,2),(0,D) (6 face cells a unit), j on
  (4,0),(0,D) (12 cells a unit). It depends on the cube only, not on the layer or the orientation of the cell.
- **Skin chain, L = 5.** Layers 0 … 4 follow B45/S345; every generation each cell of layer 5 is a fresh coin of
  bias 1660/4096 and of layer 6 one of bias 1778/4096; layer 7 is dead. The face is layer 0. L = 8 is gump itself
  (no coins), which I also ran.
- **Protocol of the reviewed curve** (s): every real cell a 0.35 coin; the face is held dead on s < 3 (the wall)
  from the first generation; 70 generations; the face is emptied on s ≥ 45 (the layers beneath are left as they
  are); 20 generations later the starts begin. Front r_t = the largest s that carries a live face cell.
  A start is every generation t0 with 20 ≤ t0 ≤ 100 after the cut (theirs: 81 starts a replica); depth = the
  largest r_t0 − r_t over t0 < t before the first t with r_t ≥ r_t0 + a, a = 3 units, looked for up to 60
  generations; ψ(x) = share of starts with depth ≥ x.
- **"Slope over 18–48 cells"** (s): least squares of ln ψ on x = 3 … 8 units **weighted by the counts**, so the
  number is fixed almost entirely by x = 3, 4, 5 (18–30 cells); error by a delete-one jackknife over 10 groups of
  replicas. I give this estimator (W) with a jackknife over 32 groups of lanes, and beside it the unweighted fit (U)
  and the chord (C). Their column "local slope (x−1…x+1)" is not the central difference of their ln ψ column (at
  x = 2, 3 it reads 0.2669, 0.2363 where the column gives 0.2625, 0.2245): it is a count-weighted three-point fit,
  i.e. nearly the slope between x−1 and x. Mine are central differences.
- **Band of two independent fronts** (their PSI2) (s): lanes are paired; the width changes by −(r¹ + r²); depth =
  the largest widening before the width has shrunk by a = 3 units; x is the widening in units of s (6 cells each).
- **Fresh edge** (s): the start is the generation of the cut itself (t0 = 0), same a and horizon.
- **Ambiguity I settled myself.** Tube length: theirs is D = 160 with 140 recorded generations; mine D = 200 with
  200 recorded (D = 248 with 340 for the long runs), so that horizons of 100 and later starts are possible. The
  front never comes within 3 units of the far end in the D = 200 runs (0 lanes); in the D = 248 runs 0.09% of the
  lanes do at the last generation and are left out.

## 2. Programs and validation [measured]

`sw.c` (512 lanes bit-sliced; geometry from doubled coordinates as in `reference/oracle.py`; the full-adder rule
and the coin generator are taken from the earlier reviewer's `research/audit/blastskin/sk.c`). Validation,
`sh research/audit/blastsweep/validate.sh` → `validate_out.txt`: at every generation the program's whole state
(real layers and the coins it drew) of 4 lanes is lifted onto a covering cubic torus, `reference/oracle.py` steps
once, the wall and the cut are applied, and layers 0 … L−1 are compared cell for cell with the program's next state;
the recorded fronts are recomputed from the dumped states; coin shares within 5σ; layers ≥ L+2 dead.

| vessel | L | protocol | generations × lanes | result |
|---|---|---|---|---|
| (2,2),(0,20) | 5 | wall 3, cut 10, both orientations of s | 1000 × 4 each | equal |
| (4,0),(0,12) | 5 | wall 3, cut 7, both orientations | 1000 × 4 each | equal |
| (1,3),(0,20) | 5 | wall 12, cut 16 | 1000 × 4 | equal |
| (2,2),(0,20), (4,0),(0,12) | 8 (gump) | with and without wall and cut | 1000 × 4 each | equal |
| (2,2),(0,30) | 5 and 8 | band of 14 units, two fronts (A_t, B_t recomputed) | 600 × 4 each | equal |
| negative controls (one neighbour entry replaced; `SW_BREAK=1`) | 5, 8, 5 | | 60 × 4 | **fail** at generations 3, 12, 15 |

The counting program `an.c` equals a slow direct recount in Python on small files for every protocol used below
(`check_an.py`, `check_an_out.txt`: 11 histograms equal). Not validated on the long tubes themselves (D = 120–248),
as theirs is not; the same geometry code builds them.
First sanity numbers against theirs [measured, `results/c12.txt`, last lines]: front speed 0.5183 units a generation
(theirs 0.5187), variance per generation 0.584 at lag 1 and 0.2112 at lag 20 (0.58, 0.2117), one-generation retreats
of ≥ 1 … 6 units with probability 0.0559, 0.00943, 0.001421, 0.000388, 0.000103, 0.0000299 (theirs 0.0556, 0.0092,
0.00147, 0.00042, 0.00010, 0.00003); bulk face density 0.5154 (0.5154).

## 3. Claim 1: the ruin curve of the free front on the loop² 12 tube [measured; reproduced]

Mine: the reviewed protocol (chain L = 5, coins 1660 and 1778, wall 3, cut at 45, 70 generations of burn, a = 3,
horizon 60, every start 20 … 100 generations after the cut) on fresh seeds 1001–1024, tube (2,2),(0,200):
**1,990,656,000 starts** (88 times theirs), no start censored. `./run.sh c12 4 && ./analyse.sh c12` →
`results/c12.txt`. Errors: delete-one jackknife over 32 groups of lanes (lanes are independent replicas).

| x (units) | cells | ln ψ theirs | ln ψ mine | ± | events (mine) | local slope per cell, mine (x−1 … x+1) |
|---|---|---|---|---|---|---|
| 1 | 6 | −2.515 | −2.5151 | 0.0001 | 160,960,868 | |
| 2 | 12 | −4.142 | −4.1405 | 0.0002 | 31,681,118 | 0.2626 |
| 3 | 18 | −5.665 | −5.6664 | 0.0007 | 6,888,356 | 0.2243 ± 0.0001 |
| 4 | 24 | −6.836 | −6.8322 | 0.0011 | 2,146,893 | 0.1941 ± 0.0002 |
| 5 | 30 | −8.011 | −7.9957 | 0.0025 | 670,684 | 0.1922 ± 0.0003 |
| 6 | 36 | −9.188 | −9.1386 | 0.0045 | 213,874 | 0.1915 ± 0.0006 |
| 7 | 42 | −10.377 | −10.2940 | 0.0079 | 67,357 | 0.1931 ± 0.0008 |
| 8 | 48 | −11.508 | −11.4553 | 0.0110 | 21,087 | 0.1930 ± 0.0014 |
| 9 | 54 | −12.732 | −12.6100 | 0.018 | 6,646 | 0.1918 ± 0.0026 |
| 10 | 60 | −13.801 | −13.7563 | 0.036 | 2,112 | 0.184 ± 0.006 |

- **Their estimator on my data: κ_R = 0.1936 ± 0.0002 per cell over 18–48 cells** (W; file by file: sd 0.0009 on 24
  files of 8.3·10⁷ starts, error of the mean 0.0002), against **theirs 0.1956 ± 0.0014**. The unweighted fit gives
  0.1927 ± 0.0004, the chord 0.1930 ± 0.0004. Theirs is 1.4 of its own errors above mine; their ln ψ is lower
  than mine by 1 to 2 of its errors at x = 5 … 9 (nested counts, so these are one fluctuation, not five). Their
  error bar is honest: my file-to-file scatter scaled to their 1.62·10⁶ starts a run is 0.0064 (theirs 0.0059).
- Their second window, 24–54 cells: mine 0.1926 ± 0.0003, theirs 0.1960 ± 0.0020 (1.7 errors).
- The band of two independent replicas (their PSI2; pairs of lanes, starts 20 … 100): mine ln ψ₂ = −2.6159,
  −4.0828, −5.5346, −6.7958, −8.0024, −9.1716, −10.3392, −11.4993 at x = 1 … 8 (12 files), theirs −2.616, −4.083,
  −5.532, −6.803, −8.012, −9.182, −10.344, −11.382; W over 18–48 cells 0.2044 ± 0.0003 against their 0.2049 ± 0.0020.
- The fresh edge: ratios fresh/free 0.495 and 0.586 at 1 and 2 units (theirs 0.49, 0.58); at 3 … 5 units mine are
  0.82, 0.83, 0.80 (6.1·10⁷ cuts), not "about 0.7"; see §4.3 for its slope, which is not "the same".

**Verdict: the measurement stands; the number should read 0.194 with their estimator and protocol** (their
0.1956 ± 0.0014 is a 1.4σ high draw), **and it is not yet a property of the front**: see §4.
